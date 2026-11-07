# Portfolio Baseline — 7 November 2026

## Executive status
This is an evidence snapshot of the three Lovable projects visible in workspace `1f68ecd347c2353265e6`, plus the private Loqta lead-research repository. It is not a claim that any project is live or commercially validated.

| Project | Current evidence-based state | Gate recommendation | Execution priority |
|---|---|---|---|
| Loqta app | Extensive marketplace/admin code and database migrations exist; unpublished. Paymob credentials remain pending. CEO command center and several DB-dependent security items remain open. Live environment, active users, sellers, order volume and unit economics were not verified in this review. | G2/G3 — evidence incomplete; do not pilot yet | Active 1 |
| Khidma Professional Compass | Closed test backend implemented with five roles, RLS and scoped persisted journeys; unpublished. Test report records 37/37 unit tests and 39 live backend assertions. Hosted public sign-up remains enabled; permanent test accounts are not provisioned. Several legacy journeys remain local preview only. | G3 — near controlled internal test after owner hardening | Active 2 |
| CFO Insight Website | Bilingual marketing site plus interactive audit and startup-intake prototypes. Audit workflow state is in browser memory; no real auth, persistent database, secure evidence storage, or verified accounting integrations. Unpublished. | G2 — functional prototype, not SaaS-ready | Read-only / maintain |

## Evidence register

### Loqta
- Lovable project: `loqta app`, project ID `c9890b61-2ae3-4333-b166-5f13b41ca54e`.
- Preview: https://id-preview--c9890b61-2ae3-4333-b166-5f13b41ca54e.lovable.app
- Editor: https://lovable.dev/projects/c9890b61-2ae3-4333-b166-5f13b41ca54e
- Latest project snapshot inspected: 2026-10-27; commit `1edf181e4db5822ca985f67adf8760123682c2f8`; not published.
- `roadmap.md` records withdrawal ledger/workflow, order cancellation/refund logic, merchant order handling, COD, and payment-provider/Paymob scaffolding. Paymob credentials are explicitly pending account setup.
- `roadmap.md` still lists CEO command center, budget/commission/risk reports, and several database-dependent security items as incomplete.
- The project contains migration files and Supabase integration code. This review did not verify current production database connectivity, current RLS state, webhook configuration, live payment settlement, or data integrity.
- Private research repository: https://github.com/sobh66665-hash/loqta-restaurant-growth-agent
- Its README states the repository documents a research workflow; it does not itself run a background agent or connect to a sending channel. It requires founder approval before outreach. Commits dated 2026-10-14 refer to lead batches and a cumulative register, but the underlying lead rows and current verified lead count were not independently inspected in this baseline. Therefore do not report a verified lead total or ongoing automated collection.
- **Next work:** read-only security and runtime audit; verify data/RLS/webhooks and payment state without changing them; inspect the actual lead register and deduplicate/score it; then produce a pilot-readiness gap list.

### Khidma
- Lovable project: `Khidma Professional Compass`, project ID `2afcd143-b8de-4259-9bbb-fdd6b706769f`.
- Preview: https://id-preview--2afcd143-b8de-4259-9bbb-fdd6b706769f.lovable.app
- Editor: https://lovable.dev/projects/2afcd143-b8de-4259-9bbb-fdd6b706769f
- Latest commit inspected: `1da5691e090d451288da3e1a30b038e994ceb8c7`; unpublished.
- `TEST_ENVIRONMENT.md` records five roles, five tables, RLS enabled on all five tables, 12 policies, server-trusted role enrollment, and database-enforced workflow transitions.
- The same report records 37/37 unit tests, 39 live backend assertions, and browser checks for sign-in, profile update, request persistence after refresh, sign-out denial, five role views, and Arabic RTL mobile layout. The complete project negotiation journey was tested against the database, not end-to-end through browser forms.
- Temporary verification accounts and records were deleted. No permanent test accounts exist.
- Hosted auth setting `disable_signup` was read as false. The project documentation explicitly requires the owner to disable public sign-up before the closed test is treated as hardened.
- Existing full demo journeys, listings, chats, reviews and detailed admin tools remain local/in-memory; only the scoped profile/request/project/offer journeys persist.
- No deployment, payment, external messaging, or production launch occurred.
- **Next work:** owner disables public sign-up; owner provisions five dedicated test accounts with unique new passwords; role enrollment is performed using UUID + role only through the trusted server-side setup script. Then complete role-by-role UAT and record residual risks.

### CFO Insight
- Lovable project: `CFO Insight Website`, project ID `90bbaa61-57d7-459c-9d3d-51a37fa6f68d`.
- Preview: https://id-preview--90bbaa61-57d7-459c-9d3d-51a37fa6f68d.lovable.app
- Editor: https://lovable.dev/projects/90bbaa61-57d7-459c-9d3d-51a37fa6f68d
- Latest project snapshot inspected: 2026-11-02; commit `092e62ca9b6de808bac4bd22008b6daee99a5dbe`; unpublished.
- `AUDIT-MILESTONE-1.md` records an interactive audit workspace with synthetic clients/engagements, risks, procedures, sample plans, workpapers, findings and draft reports.
- The audit workspace is React-memory-only and resets on reload or leaving/re-entering. All clients, transactions and staff are synthetic. Evidence attachments are filename-only; there is no secure upload/storage, authentication, database, access control, audit trail, or export.
- The startup intake is a prototype; its “save and return” affordance does not persist or send data. Real integrations and sensitive client-data handling are not ready.
- The audit report records 15 passing tests and a browser workflow check; it explicitly states the product is not production-ready audit software.
- **Next work:** freeze new feature development; conduct a read-only capability and claims audit; define the smallest paid service offer that can be delivered manually and lawfully before building SaaS functionality.

## Portfolio controls
- Maximum two projects in active execution: Loqta and Khidma for this 30-day cycle.
- CFO Insight stays in read-only maintenance/discovery. No new build sprint until its revenue path and the portfolio capacity are reviewed.
- No paid tools, subscriptions, contracts, hiring, outreach, public publishing, production deployment, or irreversible security/database changes without separate CEO approval.
- Portfolio budget ceiling remains USD 200/month total. Actual current monthly spend and committed liabilities are UNKNOWN in this snapshot and must be reconciled from billing records before any new commitment.
- KPI baselines for real users, active sellers/providers, orders, completed transactions, revenue, retention, acquisition cost and contribution margin are UNKNOWN. Prototype/demo records must never be counted as real business outcomes.

## First execution queue
1. **Loqta — P0:** inspect current security-sensitive functions, migrations/RLS, payment webhooks, order/refund/reward/withdrawal logic and actual database status read-only. Inspect the actual lead register; verify source coverage, duplicates, district, category and date. No outreach.
2. **Khidma — P0 owner dependency:** disable public sign-up in hosted auth settings; create five dedicated test users; enroll roles via the documented trusted path; then run a structured five-role UAT. Do not ask for or store passwords in chat or GitHub.
3. **CFO Insight — P1 discovery:** map all routes and claims; separate working local prototypes from any real external capability; produce a manual-service MVP and revenue validation brief. No real client financial data.
4. **Portfolio PMO:** reconcile current subscriptions and spend against the USD 200/month cap; identify unused subscriptions only for CEO review, never cancel automatically.

## Status vocabulary
- **VERIFIED:** directly observed in current project metadata, file content, or test report.
- **REPORTED:** recorded by a project agent/report but not independently rerun in this baseline.
- **UNKNOWN:** no sufficient evidence; do not infer zero or success.
- **BLOCKED:** progress depends on an owner decision or external prerequisite.
