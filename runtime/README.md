# PIES Queue Runtime — MVP

## Components
- `runtime/pies_queue.py`: standard-library Python queue manager with atomic state writes, OS file lock, idempotency and bounded task allow-list.
- `queue/state.json`: durable, append-only-by-convention work-order ledger; status transitions are recorded in-place.
- `.github/workflows/pies-scheduler.yml`: GitHub Actions scheduler every 15 minutes plus manual dispatch; processes at most one work order per run.
- `runtime/tests/test_pies_queue.py`: unit tests.

## Supported execution in this MVP
Only `task_type=hub_validation` is executable. It runs the repository's two non-destructive checks: mirror consistency and skill/policy validation. Any other task type is marked BLOCKED with no execution attempt. AMBER/RED work is blocked. Non-zero spend is rejected at enqueue. No shell command is accepted from a work-order payload.

## Enqueue a work order
Create a JSON file with the required fields, then run:
```bash
python runtime/pies_queue.py enqueue path/to/order.json
python runtime/pies_queue.py list
```
Required: `project`, `task_type`, `title`, `risk_tier`, `authorization_ref`, non-empty `acceptance_criteria`, unique stable `idempotency_key`, and `max_spend_usd: 0`.

Work orders must enter the tracked state file through a reviewed repository change. Do not put secrets or personal data in work orders.

## Safety / current activation
This implementation has no model/API adapter, project connectors, credential access or arbitrary agent execution. It cannot perform portfolio app changes. It is a real durable queue for the narrow built-in validation handler and a safe blocked-state ledger for other work types.

The scheduler is defined but is NOT active until this branch is merged to `main` and GitHub Actions scheduling is enabled for the repository. The workflow's token can write only repository contents to persist queue state; it does not access secrets or project environments. It processes one item per run and uses a non-cancelling concurrency group.

## Operations
- Monitor Actions workflow `pies-queue-scheduler` and `queue/state.json`.
- A future executor adapter requires its own reviewed PR, explicit per-project allow-list, identity, budget gate, sandbox tests, independent outcome verification and separate owner approval before activation.
- Do not treat a green queue scheduler run as proof that portfolio executors are active.
