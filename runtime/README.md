# PIES Queue Runtime — MVP

## Components
- `runtime/pies_queue.py`: standard-library Python queue manager with atomic state writes, OS file lock, idempotency and bounded task allow-list.
- `runtime/executor_adapter.py`: isolated GPT-6 Luna Responses API prototype and deterministic mock. It is not connected to the queue worker.
- `queue/state.json`: durable, append-only-by-convention work-order ledger; status transitions are recorded in-place.
- `.github/workflows/pies-scheduler.yml`: GitHub Actions scheduler every 15 minutes plus manual dispatch; processes at most one work order per run.
- `runtime/tests/`: unit tests for the queue and isolated adapter.

## Supported queue execution in this MVP
Only `task_type=hub_validation` is executable by the queue. It runs the repository's two non-destructive checks: mirror consistency and skill/policy validation. Any other task type is marked BLOCKED with no execution attempt. AMBER/RED work is blocked. Non-zero spend is rejected at enqueue. No shell command is accepted from a work-order payload.

## Enqueue a work order
Create a JSON file with the required fields, then run:
```bash
python runtime/pies_queue.py enqueue path/to/order.json
python runtime/pies_queue.py list
```
Required: `project`, `task_type`, `title`, `risk_tier`, `authorization_ref`, non-empty `acceptance_criteria`, unique stable `idempotency_key`, and `max_spend_usd: 0`.

Work orders must enter the tracked state file through a reviewed repository change. Do not put secrets or personal data in work orders.

## Isolated GPT-6 Luna adapter status
See `runtime/EXECUTOR_ADAPTER.md`. The adapter has an offline mock and a paid API implementation guarded by explicit environment flags, positive task/monthly budget settings, and a credential. Unit tests verify the mock and that the paid path blocks before network access when gates are absent.

Important limitations:
- The adapter is NOT integrated with `pies_queue.py` or the scheduler.
- The current monthly budget check is a per-request preflight comparison, not a cumulative monthly spend ledger. It is therefore insufficient for paid activation.
- No API key, billing, real request, project connector, or external action is configured.
- Do not set the paid approval flag or connect the adapter until a persistent, concurrency-safe usage ledger and independent end-to-end verification are reviewed and the owner approves a specific budget.

## Safety / current activation
The queue runtime still has no connected model executor, project connectors, or arbitrary agent execution. It cannot perform portfolio app changes. It is a real durable queue for the narrow built-in validation handler and a safe blocked-state ledger for other work types.

The scheduler is defined but is NOT active until separately authorized activation conditions are met. The workflow's token can write repository contents to persist queue state; it does not access project environments. It processes one item per run and uses a non-cancelling concurrency group.

## Operations
- Monitor Actions workflow `pies-queue-scheduler` and `queue/state.json`.
- Queue integration requires a reviewed change, explicit per-project allow-list, identity, a persistent usage ledger, sandbox tests, independent outcome verification and separate owner approval.
- Do not treat a green queue scheduler run as proof that portfolio executors are active.
