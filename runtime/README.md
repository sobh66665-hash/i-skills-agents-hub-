# PIES Queue Runtime — MVP

## Components
- `runtime/pies_queue.py`: standard-library Python queue manager with atomic state writes, OS file lock, idempotency and bounded task allow-list.
- `runtime/executor_adapter.py`: isolated GPT-6 Luna Responses API prototype and deterministic mock. It is not connected to the queue worker.
- `runtime/usage_ledger.py`: SQLite reservation ledger with serialized cumulative monthly budget checks.
- `queue/state.json`: durable, append-only-by-convention work-order ledger; status transitions are recorded in-place.
- `.github/workflows/pies-scheduler.yml`: GitHub Actions scheduler every 15 minutes plus manual dispatch; processes at most one work order per run.
- `runtime/tests/`: unit tests for the queue, adapter, and usage ledger.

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
See `runtime/EXECUTOR_ADAPTER.md`. The adapter has an offline mock and a paid API implementation guarded by explicit owner flags, task budget, monthly budget, a persistent ledger path, and a credential. Before a network request it reserves estimated cost in SQLite; successful responses reconcile to provider usage, while uncertain failures retain the reservation.

Important limitations:
- The adapter is NOT integrated with `pies_queue.py` or the scheduler.
- SQLite reservations are concurrency-safe only for workers sharing the same durable database file.
- GitHub-hosted Actions runners have ephemeral local storage. A local SQLite ledger on a runner does not persist between workflow runs; a durable shared store must be selected and independently tested before scheduler integration.
- Cost estimation is conservative but is not a provider-enforced hard cap. Actual provider usage is reconciled after a response and may exceed the reservation.
- No API key, billing, real request, project connector, or external action is configured.
- Do not set the paid approval flag or connect the adapter until durable storage, independent verification, and a specific owner-approved budget and activation scope are in place.

## Supabase shared usage-ledger draft
See `runtime/SUPABASE_USAGE_LEDGER.md` and the SQL migration/tests under `supabase/`. These files are an unconnected proposal only; no Supabase project, credentials, production schema, or paid execution is configured. The PostgreSQL ledger serializes monthly reservations on a locked aggregate row and exposes only narrowly scoped RPC functions to `service_role`.

## Safety / current activation
The queue runtime still has no connected model executor, project connectors, or arbitrary agent execution. It cannot perform portfolio app changes. It is a real durable queue for the narrow built-in validation handler and a safe blocked-state ledger for other work types.

The scheduler is defined but is NOT active until separately authorized activation conditions are met. The workflow's token can write repository contents to persist queue state; it does not access project environments. It processes one item per run and uses a non-cancelling concurrency group.

## Operations
- Monitor Actions workflow `pies-queue-scheduler` and `queue/state.json`.
- Queue integration requires a reviewed change, explicit per-project allow-list, identity, durable shared usage ledger, sandbox tests, independent outcome verification and separate owner approval.
- Do not treat a green queue scheduler run as proof that portfolio executors are active.
