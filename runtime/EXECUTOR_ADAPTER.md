# PIES GPT-6 Luna Executor Adapter (proposal)

## Scope
This branch adds an isolated provider adapter, deterministic mock, and a
concurrency-safe cumulative usage ledger. It does not connect the adapter to
the queue worker, activate GitHub Actions, change project permissions, or call
the OpenAI API during tests.

## Model and pricing
The proposed API model ID is `gpt-6-luna`. The adapter's configurable estimate
uses USD 0.10 / 1M input tokens and USD 0.50 / 1M output tokens. Verify current
provider pricing and model availability before any paid activation.

## Safety gates
A real request is refused unless all of the following are present:
- `PIES_OPENAI_API_ENABLED=true`
- `PIES_PAID_API_APPROVED=true` (explicit owner-controlled gate)
- `PIES_TASK_BUDGET_USD` is a finite positive amount
- `PIES_MONTHLY_BUDGET_USD` is a finite positive amount
- `PIES_USAGE_LEDGER_PATH` points to a persistent SQLite file
- `OPENAI_API_KEY` is present

The adapter estimates the maximum request cost and reserves that amount in the
monthly ledger **before** any network request. SQLite `BEGIN IMMEDIATE`
serializes concurrent reservations sharing the same database file. A successful
response reconciles the reservation to provider-reported actual token cost.
A timeout, HTTP error, or unusable response retains the reservation as
`uncertain` rather than releasing it, because provider-side execution may
already have occurred. Output is capped at 4096 tokens. Provider error bodies,
credentials, and prompts are not logged. The ledger file is restricted to
owner read/write permissions on POSIX systems.

The estimate is intentionally conservative but is not a cryptographic or
provider-enforced hard cap: tokenization and final provider billing are external.
If actual reported cost exceeds the reservation, the ledger records actual cost;
subsequent reservations are blocked once the cumulative total reaches the cap.

## Persistence limitation — important
The ledger is safe against concurrent processes sharing one durable SQLite
file. A GitHub-hosted Actions runner has ephemeral storage, so a local SQLite
file on that runner does **not** persist between workflow runs. Do not connect
this adapter to the scheduler or claim a portfolio-wide monthly cap until a
durable shared store with appropriate concurrency guarantees is selected,
configured, and independently tested. The adapter remains isolated and paid
execution remains disabled.

## Testing
Run:
```bash
python -m unittest discover -s runtime/tests -v
```

Tests cover the mock, missing safety gates, cumulative reservations, uncertain
requests, and concurrent reservation races. No API key, billing setup, paid
request, production deployment, or real customer data is required.

## Not yet authorized
Do not set the paid approval flag, add a credential, enable billing, or connect
this adapter to the queue scheduler until the owner explicitly approves a
specific budget and activation scope. Durable shared storage, queue integration,
and independent end-to-end verification are separate follow-up work.
