# Supabase/PostgreSQL shared usage ledger — draft

## Purpose and status
This is a schema-and-test proposal only. It is not connected to a Supabase project, does not create credentials, does not alter production data, and does not enable paid API execution. Apply it only to a dedicated project after a separate review and explicit connection approval.

## Files
- `supabase/migrations/20261218000100_pies_usage_ledger.sql`: private schema, monthly aggregate, reservations, and server-only RPC functions.
- `supabase/tests/database/usage_ledger.test.sql`: pgTAP authorization and basic lifecycle tests.
- `scripts/test_usage_ledger_concurrency.py`: true multi-session concurrency test using ten independent `psql` processes.

## Safety design
- The schema is named `pies_private`; it must not be added to Supabase's exposed API schemas.
- RLS is enabled on both tables. No table grants are given to `anon` or `authenticated`.
- Only `service_role` receives schema usage and execute permission on the three narrowly scoped functions. Explicit `REVOKE EXECUTE` statements run after function creation to remove PostgreSQL's default `PUBLIC` execute grant. Keep the service-role key server-side only; never put it in browser code or Git.
- Reservation takes a row lock on the monthly aggregate, then checks reserved plus settled cost before inserting. Concurrent reservations for the same month serialize on that row.
- A unique (month, idempotency key) constraint makes retries return the same reservation; reusing the key with a different amount is rejected.
- Uncertain requests keep their reservation counted. Settlement is idempotent only when replayed with the same actual amount.
- Actual settlement above the original estimate is recorded as actual spend; future reservations are blocked when the cap is exhausted.

## Important limits
- This database ledger is an accounting guard, not a provider-enforced hard spend limit. A request's actual provider charge may exceed its estimate.
- The pgTAP test covers table/function privileges, idempotency, budget rejection, and uncertain reservations.
- For a real concurrency test, apply the migration to a disposable database, then run `PIES_TEST_DATABASE_URL=... PIES_TEST_DATABASE_CONFIRMATION=DISPOSABLE_ONLY PIES_TEST_DATABASE_ALLOW_RESET=true python scripts/test_usage_ledger_concurrency.py`. It deliberately resets the ledger row for `2999-01-01`; never run it against production or a shared database.
- The concurrency test launches ten independent database sessions and expects five $0.20 reservations to succeed and five to be rejected under a $1.00 cap. No live database was available/authorized in this task, so this test has been added but not executed.
- Connection-pool, backup/restore, and live Supabase permission verification remain required before integration.
- Do not connect this to the executor, scheduler, or any live Supabase project until the owner separately approves a project, credential handling, and an explicit spend ceiling.
- This draft does not establish that the proposed GPT-6 Luna model identifier or token prices are valid.
