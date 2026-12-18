# PIES GPT-6 Luna Executor Adapter (proposal)

## Scope
This branch adds an isolated provider adapter and a deterministic mock. It does
not connect the adapter to the queue worker, activate GitHub Actions, change
project permissions, or call the OpenAI API during tests.

## Model
The proposed API model ID is `gpt-6-luna`. Standard text-token pricing is
currently documented as USD 0.10 / 1M input tokens and USD 0.50 / 1M output
tokens. Verify current pricing before any paid activation.

## Safety gates
A real request is refused unless all of the following are present:
- `PIES_OPENAI_API_ENABLED=true`
- `PIES_PAID_API_APPROVED=true` (explicit owner-controlled gate)
- `PIES_TASK_BUDGET_USD` is a finite positive amount
- `PIES_MONTHLY_BUDGET_USD` is a finite positive amount
- `OPENAI_API_KEY` is present

A conservative per-request preflight estimate must fit both configured
amounts. Output is capped at 4096 tokens. HTTP errors are sanitized;
credentials, prompts, and response bodies are not written to logs. Returned
usage and estimated actual token cost form a compact audit record.

**Known limitation:** `PIES_MONTHLY_BUDGET_USD` is currently checked against
each request's estimate only. There is no cumulative, concurrency-safe monthly
usage ledger yet. This is not sufficient to enforce a true monthly cap, so the
paid adapter must remain disabled until that ledger is implemented and tested.

## Testing
Run:
```bash
python -m unittest discover -s runtime/tests -v
```

All tests use the mock or assert that the paid path blocks before networking.
No API key, billing setup, paid request, production deployment, or real customer
data is required.

## Not yet authorized
Do not set the paid approval flag, add a credential, enable billing, or connect
this adapter to the queue scheduler until the owner explicitly approves a
specific budget and activation scope. A persistent usage ledger, queue
integration, and independent end-to-end verification are separate follow-up
work.
