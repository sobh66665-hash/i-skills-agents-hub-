#!/usr/bin/env python3
"""PIES minimal durable queue runtime.

Only the built-in 'hub_validation' handler is executable. All portfolio or
external tasks are BLOCKED until a separately reviewed executor adapter exists.
No arbitrary shell commands, model calls, secrets, or project credentials.
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "queue" / "state.json"
LOCK = ROOT / "queue" / ".queue.lock"
MAX_ATTEMPTS = 3
LEASE_TIMEOUT_MINUTES = 10
ALLOWED_TASKS = {"hub_validation"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def empty_state() -> dict:
    return {"schema_version": 1, "work_orders": []}


def read_state() -> dict:
    if not STATE.exists():
        return empty_state()
    data = json.loads(STATE.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("work_orders"), list):
        raise ValueError("Unsupported or malformed queue state")
    return data


def write_state(data: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".state-", suffix=".json", dir=STATE.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, sort_keys=True)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, STATE)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


class QueueLock:
    def __enter__(self):
        LOCK.parent.mkdir(parents=True, exist_ok=True)
        self.handle = LOCK.open("a+")
        fcntl.flock(self.handle.fileno(), fcntl.LOCK_EX)
        return self

    def __exit__(self, *_):
        fcntl.flock(self.handle.fileno(), fcntl.LOCK_UN)
        self.handle.close()


def enqueue(order: dict) -> str:
    required = ("project", "task_type", "title", "acceptance_criteria", "authorization_ref")
    missing = [k for k in required if not order.get(k)]
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))
    if order.get("risk_tier") not in {"GREEN", "AMBER", "RED"}:
        raise ValueError("risk_tier must be GREEN, AMBER or RED")
    if not isinstance(order["acceptance_criteria"], list) or not order["acceptance_criteria"]:
        raise ValueError("acceptance_criteria must be a non-empty list")
    if order.get("max_spend_usd", 0) != 0:
        raise ValueError("This runtime accepts USD 0 spend only")
    if order["task_type"] == "hub_validation" and order["acceptance_criteria"] != ["sync and skill validation pass"]:
        raise ValueError("hub_validation requires the exact supported acceptance criterion")
    idem = order.get("idempotency_key")
    if not idem or not isinstance(idem, str):
        raise ValueError("A caller-supplied idempotency_key is required")
    with QueueLock():
        data = read_state()
        for existing in data["work_orders"]:
            if existing["idempotency_key"] == idem:
                return existing["id"]
        record = {
            "id": order.get("id") or str(uuid.uuid4()),
            "idempotency_key": idem,
            "project": order["project"],
            "task_type": order["task_type"],
            "title": order["title"],
            "risk_tier": order["risk_tier"],
            "authorization_ref": order["authorization_ref"],
            "acceptance_criteria": order["acceptance_criteria"],
            "max_spend_usd": 0,
            "status": "PENDING",
            "attempts": 0,
            "created_at": now(),
            "updated_at": now(),
            "evidence": [],
            "result": None,
        }
        data["work_orders"].append(record)
        write_state(data)
        return record["id"]


def run_hub_validation() -> dict:
    commands = [
        [sys.executable, "scripts/sync.py", "--check"],
        [sys.executable, "scripts/validate.py"],
    ]
    results = []
    for command in commands:
        proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=90)
        results.append({
            "command": command[1:],
            "returncode": proc.returncode,
            "stdout": proc.stdout[-4000:],
            "stderr": proc.stderr[-4000:],
        })
        if proc.returncode != 0:
            return {"ok": False, "checks": results}
    return {"ok": True, "checks": results}


def recover_stale_claims(data: dict) -> None:
    cutoff = datetime.now(timezone.utc) - timedelta(minutes=LEASE_TIMEOUT_MINUTES)
    for item in data["work_orders"]:
        if item["status"] != "CLAIMED":
            continue
        try:
            claimed = datetime.fromisoformat(item["claimed_at"])
        except (KeyError, ValueError):
            item["status"] = "FAILED"
            item["result"] = "Invalid or missing claim lease timestamp; manual review required."
            item["updated_at"] = now()
            continue
        if claimed < cutoff:
            if item["attempts"] < MAX_ATTEMPTS:
                item["status"] = "PENDING"
                item["result"] = "Recovered expired worker lease; safe bounded retry queued."
            else:
                item["status"] = "FAILED"
                item["result"] = "Worker lease expired after maximum attempts; manual review required."
            item["updated_at"] = now()
            item.pop("claimed_at", None)


def process_one() -> dict:
    with QueueLock():
        data = read_state()
        recover_stale_claims(data)
        order = next((x for x in data["work_orders"] if x["status"] == "PENDING"), None)
        if order is None:
            write_state(data)
            return {"status": "IDLE", "message": "No pending work orders"}
        order["status"] = "CLAIMED"
        order["attempts"] += 1
        order["updated_at"] = now()
        order["claimed_at"] = now()
        write_state(data)
        order_id = order["id"]
        task_type = order["task_type"]
        risk = order["risk_tier"]
        criteria = order["acceptance_criteria"]

    # No general executor: this is an intentionally closed allow-list.
    if risk != "GREEN":
        outcome = {"status": "BLOCKED", "reason": "AMBER/RED work requires separate owner approval and a dedicated executor."}
    elif task_type not in ALLOWED_TASKS:
        outcome = {"status": "BLOCKED", "reason": "No executor adapter configured for this task_type. No action was attempted."}
    else:
        result = run_hub_validation()
        if result["ok"] and len(criteria) > 0:
            outcome = {"status": "COMPLETED", "reason": "Built-in repository validation passed.", "evidence": result["checks"]}
        else:
            outcome = {"status": "FAILED", "reason": "Built-in repository validation failed.", "evidence": result["checks"]}

    with QueueLock():
        data = read_state()
        current = next(x for x in data["work_orders"] if x["id"] == order_id)
        current["status"] = outcome["status"]
        current["result"] = outcome["reason"]
        current["evidence"] = outcome.get("evidence", [])
        current["updated_at"] = now()
        current.pop("claimed_at", None)
        write_state(data)
    return {"id": order_id, **outcome}



def verify_result(order_id: str, status: str) -> dict:
    """Independently verify the worker outcome against durable queue state."""
    if status not in {"IDLE", "COMPLETED"}:
        raise ValueError(f"Worker outcome is not successful: {status}")
    with QueueLock():
        data = read_state()
        claimed = [x["id"] for x in data["work_orders"] if x.get("status") == "CLAIMED"]
        if claimed:
            raise ValueError("A work order remains CLAIMED after worker execution: " + ", ".join(claimed))
        if status == "IDLE":
            if order_id:
                raise ValueError("IDLE outcome must not include a work-order id")
            pending = [x["id"] for x in data["work_orders"] if x.get("status") == "PENDING"]
            if pending:
                raise ValueError("Worker reported IDLE while pending work remains: " + ", ".join(pending))
            return {"status": "VERIFIED_IDLE", "pending": 0}
        if not order_id:
            raise ValueError("COMPLETED outcome requires a work-order id")
        matches = [x for x in data["work_orders"] if x.get("id") == order_id]
        if len(matches) != 1:
            raise ValueError("Expected exactly one matching work order")
        item = matches[0]
        if item.get("status") != "COMPLETED":
            raise ValueError("Durable work-order status does not match COMPLETED")
        if item.get("task_type") != "hub_validation":
            raise ValueError("Only the built-in hub_validation task can be verified")
        evidence = item.get("evidence", [])
        expected = {
            ("scripts/sync.py", "--check"),
            ("scripts/validate.py",),
        }
        actual = {tuple(x.get("command", [])) for x in evidence}
        if actual != expected or len(evidence) != 2:
            raise ValueError("Validation evidence is missing or does not match the two approved checks")
        if any(int(x.get("returncode", 1)) != 0 for x in evidence):
            raise ValueError("One or more validation checks did not pass")
        return {"status": "VERIFIED_COMPLETED", "id": order_id, "checks": len(evidence)}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("run-once")
    sub.add_parser("list")
    add = sub.add_parser("enqueue")
    add.add_argument("json_file")
    verify = sub.add_parser("verify")
    verify.add_argument("--id", default="")
    verify.add_argument("--status", required=True)
    args = parser.parse_args()

    if args.command == "enqueue":
        order = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        print(enqueue(order))
        return 0
    if args.command == "list":
        with QueueLock():
            print(json.dumps(read_state(), indent=2))
        return 0
    if args.command == "verify":
        print(json.dumps(verify_result(args.id, args.status), indent=2))
        return 0
    result = process_one()
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            handle.write(f"status={result.get('status', '')}\n")
            handle.write(f"id={result.get('id', '')}\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"QUEUE ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
