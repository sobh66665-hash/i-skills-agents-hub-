# WO-001 - Weekly repository health check (pilot)

**Status:** DRAFT - NOT ACTIVE until the owner signs below. Silence is not approval.
**Permission profile:** B - internal executor (bounded)

| # | Envelope field | Value |
|---|---|---|
| 1 | Approved project / repository | PIES (`sobh66665-hash/portfolio-intelligence-execution-system`) |
| 2 | Execution agent and role | `pies-health-bot` (GitHub Actions). New role; no overlap with the read-only Hub advisors, which it does not use or inherit from |
| 3 | Task family / expected outcome | Weekly read-only health check of registered repositories; one report per run |
| 4 | Allowed paths / resources / operations | READ: PIES, and other repos only if publicly readable without credentials. WRITE: `reports/` in PIES only, on branch `auto/health-YYYY-MM-DD`. Operations: run validators, push task branch, open DRAFT PR |
| 5 | Environment | GitHub-hosted runner. Production excluded. No other project's code or memory touched |
| 6 | Validation / acceptance | A run completes on schedule; report lists every check as PASS/FAIL/INFO; a failing check turns the run red; a deliberately broken registry entry is detected in a test run |
| 7 | Rollback / recovery | Close the draft PR and delete the `auto/health-*` branch; disable the workflow file |
| 8 | Max incremental spend | USD 0 (public-repo Actions minutes; if PIES is private, free-tier minutes only; run is capped at 10 minutes) |
| 9 | Start / review / expiry | Start: owner signature date. Review: after 4 runs. Expiry: 90 days after start |
| 10 | Audit destination / evidence | Report files in `reports/` + GitHub Actions run logs |

## Explicitly NOT permitted (Profile C/D - separate approval)
Merging any PR, deploying, messaging anyone, creating tokens/secrets/PATs, reading `.env` or any secret, writing to any repo other than PIES, changing permissions or settings, any spend, stopping or deleting any agent.

## Stop and escalation conditions
- Any check FAILS: the run turns red and GitHub notifies the owner. This is the only notification.
- A repository cannot be read without credentials: reported as INFO and skipped; no token is requested by the agent.
- Two consecutive failed runs or any attempted out-of-scope action: pause this work order and escalate.
- Expiry reached: workflow must be disabled until the owner renews.

## Known findings this order will surface on its first run
- Registry lists `i-skills-agents-hub-` as private, but it is publicly readable on GitHub (flagged automatically as a visibility mismatch).
- Cost ledger baseline is still TO_FILL.

## Owner approval
Owner decision: PENDING
Name / date: ____________________
