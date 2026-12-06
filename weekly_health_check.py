#!/usr/bin/env python3
"""PIES weekly health check (WO-001). Read-only against other repositories.

Writes reports/health-YYYY-MM-DD.md. Never uses credentials, never writes outside reports/.
Exit code: 0 = all checks passed, 1 = at least one check failed (the workflow then fails and
GitHub notifies the owner - this is the only time the owner is contacted).
"""
import datetime, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = "sobh66665-hash/i-skills-agents-hub-"
today = datetime.date.today().isoformat()
rows, failures = [], 0


def run(cmd, cwd=None, timeout=120):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout + p.stderr).strip()
    except Exception as e:  # timeout / missing binary
        return 99, str(e)


def record(name, ok, detail=""):
    global failures
    if not ok:
        failures += 1
    rows.append((name, "PASS" if ok else "FAIL", detail.replace("\n", " ")[:300]))


# 1. PIES registry validator (errors fail; warnings are reported)
rc, out = run([sys.executable, "scripts/validate_registry.py"], cwd=ROOT)
record("PIES registry validation", rc == 0, out)

# 2. Registry repositories: reachable without credentials?
reg = json.load(open(os.path.join(ROOT, "registry", "repositories.json"), encoding="utf-8"))
unverified = []
for r in reg.get("repositories", []):
    name = r["repository_full_name"]
    rc, _ = run(["git", "ls-remote", "--exit-code", "--heads", f"https://github.com/{name}.git"], timeout=30)
    reachable = rc == 0
    if reachable and r.get("visibility") == "private":
        record(f"visibility mismatch: {name}", False, "registry says private but it is publicly readable - owner review needed")
    if not reachable:
        unverified.append(name)
if unverified:
    rows.append(("Repos not verifiable without credentials", "INFO",
                 f"{len(unverified)} skipped (private or missing; a read token would need separate owner approval): " + ", ".join(unverified)))

# 3. Hub: run its own sync + validate checks on a throwaway clone
tmp = tempfile.mkdtemp()
try:
    rc, out = run(["git", "clone", "--depth", "1", f"https://github.com/{HUB}.git", tmp + "/hub"], timeout=120)
    if rc != 0:
        record("Hub clone", False, out)
    else:
        for label, cmd in (("Hub sync check", ["scripts/sync.py", "--check"]), ("Hub validate", ["scripts/validate.py"])):
            rc, out = run([sys.executable] + cmd, cwd=tmp + "/hub")
            record(label, rc == 0, out)
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# 4. Stale governance data
cost = open(os.path.join(ROOT, "costs", "cost_ledger.csv"), encoding="utf-8").read()
if "TO_FILL" in cost:
    rows.append(("Cost ledger", "INFO", "baseline still TO_FILL - owner input required"))

os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
path = os.path.join(ROOT, "reports", f"health-{today}.md")
with open(path, "w", encoding="utf-8") as f:
    f.write(f"# PIES weekly health report - {today}\n\nWork order: WO-001. Read-only checks. Result: "
            f"{'ALL PASSED' if failures == 0 else str(failures) + ' FAILED'}\n\n| Check | Status | Detail |\n|---|---|---|\n")
    for n, s, d in rows:
        f.write(f"| {n} | {s} | {d} |\n")
print(open(path, encoding="utf-8").read())
sys.exit(1 if failures else 0)
