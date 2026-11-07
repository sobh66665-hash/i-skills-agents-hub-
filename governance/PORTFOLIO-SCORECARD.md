# Portfolio Scorecard — Master Template

Update one row per project; do not invent missing values.

| Field | Required value |
|---|---|
| Project | Exact project name |
| Lifecycle gate | G0–G6 |
| Status | NOT_STARTED / IN_PROGRESS / BLOCKED / EVIDENCE_READY / APPROVED / PAUSED |
| Accountable owner | Named person or UNASSIGNED |
| Target user | Specific role / segment |
| Core problem | Evidence-backed problem |
| Current deliverable | One measurable output |
| Due date | Date or UNSCHEDULED |
| Acceptance criteria | Observable pass conditions |
| Evidence | URL, commit, test, interview note, or source |
| North-star KPI | One primary outcome |
| Leading indicators | Up to three |
| Cost | Monthly committed / actual / forecast |
| Top risk | Risk, likelihood, impact, mitigation |
| Next decision | Exact question and approver |

## KPI tree by project type

### Marketplace (e.g., Loqta)
Supply: qualified merchants, active branches, live offers, offer accuracy.
Demand: qualified visits, conversion to order, repeat purchase.
Operations: fill rate, cancellations, pickup completion, complaints/refunds.
Economics: gross order value, net revenue, contribution per order, merchant retention, customer acquisition cost.
Do not count scraped prospects as onboarded merchants or listed offers.

### Professional services marketplace (e.g., Khidma)
Demand: qualified requests, request-to-proposal rate, proposal acceptance.
Supply: verified providers, response time, provider activation.
Trust: milestone completion, disputes, resolution time, repeat usage.
Economics: revenue per completed transaction, service cost, contribution margin.
Do not count demo users or seeded data as real customers.

### B2B SaaS / CFO platform
Acquisition: qualified leads, demos, trial starts.
Activation: first successful data import, first usable report, time-to-value.
Engagement: weekly active accounts, repeated report usage.
Quality: import error rate, reconciliation exceptions, reviewer corrections.
Economics: paid conversion, recurring revenue, gross margin, churn.
Do not claim integrations are live until an end-to-end test proves them.

## Portfolio decision rule
A project may advance only when its current gate's evidence is complete and the required approver has approved it. Missing data is a visible gap, not a green status.
