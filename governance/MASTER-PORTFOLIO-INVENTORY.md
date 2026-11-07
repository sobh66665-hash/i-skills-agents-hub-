# Master Portfolio Inventory — v1.0

**Purpose:** Maintain one source of truth for every independent project. A project must not disappear from prioritization merely because it is outside the current execution focus.

**Portfolio rule:** Inventory all projects; actively execute no more than two at a time. Read-only review and evidence gathering may continue for the others.

## Portfolio register

| Project | Independent business/product | Known scope | Last known evidence / status | Current gate | Immediate review focus |
|---|---|---|---|---|---|
| Loqta Food (لقطة للأكل) | Surplus-food marketplace | Restaurants, cafés, dessert shops, homemade-food sellers and food trucks; initial focus East Cairo, Fifth Settlement, Rehab and Madinaty | Private restaurant-growth-agent repository exists. Its README defines source-backed research and founder approval gates; it explicitly says no continuously running agent or sending integration exists by documentation alone. Lovable app last observed unpublished; latest recorded project edit 27 Oct 2026. | G0/G1 evidence refresh | App/backend status, restaurant lead dataset, supply validation, seller/customer journeys, unit economics |
| Khidma (خدمة) | Professional-services marketplace | Requesters and service providers; separate project seller/buyer roles and system admin | Lovable project exists. Supabase provisioning was previously enabled; a secure-auth/schema/RLS task timed out and must not be treated as completed. Earlier front-end checks passed, but demo state reset on reload and auth/database/payment/messaging were not proven end-to-end. | G0/G3 verification | Verify current schema, auth, RLS, five role journeys, data persistence, payments and operational controls |
| CFO Insight | Fractional CFO / financial advisory SaaS and website | Accounting offices and SMEs in Egypt and Gulf markets | Lovable audit workspace exists. AUDIT-MILESTONE-1.md explicitly describes a front-end prototype with synthetic data and memory-only state; no authentication, database, secure storage, access control, audit trail, integrations or deployment. Its reported 15 tests and browser workflow relate to the prototype only. | G2 prototype; G3 not ready | Test one real-safe end-to-end workflow with synthetic files; map backend/security requirements; validate target buyer and pricing |
| San3a (صنعة) | Service-booking marketplace | Connect customers with service providers; known workflows include approvals, chat, notifications, technician tracking, dues and withdrawal requests | Prior project review reported Supabase/RLS and payment gateway work (Paymob/PayTabs) awaiting merchant account and owner credentials. Test payment is not real payment. No independent GitHub repository was verified in the prior review. A .env/ignore-rule security concern was noted and needs re-verification. | G0/G3 verification | Identify canonical Lovable project and repository; inspect secrets handling, RLS, payment state machine, payouts and provider/customer journeys |
| Loqta Fashion (لقطة موضة) | Ready-to-wear fashion marketplace | Marketplace connecting clothing stores and shoppers; target Cairo, Alexandria and Lower Egypt governorates | Prior review identified a Lovable fashion marketplace project and a separate loqta-fashion-lead-agent repository. The lead-agent documentation reportedly included a README, data template, Excel generator and a scheduled GitHub Actions workflow definition; actual live collection and email delivery were not enabled/verified. A related fashion AI-design project was also mentioned in earlier work and must not be silently conflated with this marketplace. | G0/G1 evidence refresh | Confirm exact canonical app/project, current marketplace features, seller/catalog/order journeys, lead-agent workflow and distinguish any AI design product |

## Important identity and separation rules
- Loqta Food and Loqta Fashion are two separate businesses/products.
- San3a is an independent service marketplace; do not merge it into Khidma without an explicit owner decision.
- CFO Insight remains a separate B2B financial product.
- The earlier “Loqta Modah New3 Design” / AI fashion-design work may be a separate product from the ready-to-wear marketplace. Keep it as an unresolved identity item until its canonical app and purpose are verified; do not merge or discard it.

## Evidence labels
- **VERIFIED:** directly checked in the current project/repository during this review.
- **HISTORICAL:** recorded in previous reviews; must be refreshed before operational decisions.
- **UNKNOWN:** not verified; do not infer a green status.

The statuses above are deliberately conservative. They are not launch approvals and do not imply current production readiness.

## Portfolio focus proposal
1. **Primary execution:** Loqta Food — market/supply evidence and operational readiness.
2. **Secondary execution:** Khidma — security, roles and data persistence verification.
3. **Read-only audits:** CFO Insight, San3a, Loqta Fashion.
4. Re-rank after current evidence and cost-to-complete are collected. A strong readiness case may replace a lower-priority active project, subject to CEO approval.

## Required fields for the next refresh
Canonical app URL/project ID; repository and branch; latest commit/edit timestamp; publish/deploy state; stack; backend/database/auth; RLS/roles; test evidence; known defects; owner; recurring and one-time costs; customer evidence; current lifecycle gate; next measurable deliverable.


## Current technical verification — 2026-11-07

This dated snapshot supersedes older "unknown canonical app" statements where the app has now been located. It does not replace the evidence labels or authorize launch.

### San3a (صنعة) — VERIFIED app identity and backend footprint
- Canonical Lovable project: `San3a`, project ID `dda8acb5-d5e1-46aa-b670-a2d7888fab49`, workspace `300-16`.
- Editor: https://lovable.dev/projects/dda8acb5-d5e1-46aa-b670-a2d7888fab49
- Preview: https://id-preview--dda8acb5-d5e1-46aa-b670-a2d7888fab49.lovable.app
- Last edit: 2026-10-05 17:05 UTC. Project scaffold ready; not published.
- Supabase database is enabled. Read-only inspection found 50 public tables and RLS enabled on all 50. This is a positive configuration signal, not proof that every policy is correct or that role isolation has passed adversarial testing.
- The roadmap records completed implementation/testing for approvals, chat, subscriptions, payouts/withdrawals, technician tracking and payment data structures. It explicitly leaves real Paymob/PayTabs gateway integration pending merchant credentials. Therefore payment infrastructure is present, but real payment processing is not verified.
- Security follow-up: the project file tree contains a `.env` file, while the inspected `.gitignore` does not include an explicit `.env` ignore rule. The contents were intentionally not opened. This is a **high-priority exposure check**, not evidence that a secret was leaked. Confirm whether the file is tracked and whether it contains secrets; rotate any exposed credentials if confirmed.
- Canonical GitHub repository was not established in this pass.

### Loqta Fashion / Loqta Modah (لقطة موضة) — VERIFIED app identity and backend footprint
- Canonical Lovable project located: `Loqta Modah Style`, project ID `57ceb3dc-b63e-4c09-99b5-edfd2a425930`, workspace `300-16`.
- Editor: https://lovable.dev/projects/57ceb3dc-b63e-4c09-99b5-edfd2a425930
- Preview: https://id-preview--57ceb3dc-b63e-4c09-99b5-edfd2a425930.lovable.app
- Last edit: 2026-10-05 06:11 UTC. Project scaffold ready; not published.
- Supabase database is enabled. Read-only inspection found 40 public tables and RLS enabled on all 40. The database includes seller, product, cart, order, courier, ambassador, payout, review and subscription structures. This is not proof of end-to-end checkout, fulfillment, payouts or role security.
- The roadmap records completed QA work for reviews, admin, notifications, seller withdrawals, chat and finance dashboard. It still lists the app's mobile push notifications on real devices as unverified and an intended database alignment with the Loqta brand as pending.
- The inspected `drizzle/schema.ts` file is intentionally blank while 25 Drizzle migration files and snapshots exist. The app also has Supabase migrations. Confirm which migration system is authoritative and prevent schema drift before further feature work.
- Security follow-up: the project file tree contains a `.env` file, while the inspected `.gitignore` does not include an explicit `.env` ignore rule. The contents were intentionally not opened. Treat as a **high-priority exposure check**, not evidence of a leak.
- Canonical GitHub repository was not established in this pass. The separate fashion AI-design concept remains a separate unresolved identity until its own app/repository is verified.

### Cross-project interpretation
- Both projects have real database footprints and broad RLS coverage; neither is published. Database presence and RLS flags alone do not equal production readiness.
- Immediate security priority: verify whether either `.env` file is committed or contains credentials, without copying secrets into reports or chat.
- Next technical gate: review sensitive server functions and test role-based access with non-production test accounts; then validate checkout/payment and payout state transitions. No production writes or live payment calls were performed during this review.


## Deeper security review — 2026-11-07 (read-only)

Scope: source inspection, database metadata/policies and function definitions for San3a and Loqta Modah Style. No secrets were opened, no user records were queried, no writes or live payment actions were performed. This is a code/configuration review, not a penetration test.

### San3a — security observations
- Authentication plumbing is present: global function middleware attaches the Supabase bearer token; server middleware validates JWT claims before returning a user ID. This is a positive implementation signal, not a proof of all routes being protected.
- The inspected withdrawal admin RPCs `admin_list_withdrawals`, `admin_withdrawal_audit`, `decide_withdrawal` and `grant_withdrawal_exception` are SECURITY DEFINER but include explicit role checks in their function bodies. The inspected `request_withdrawal` checks an authenticated user, ownership of the ledger, positive/minimum/available amount, open requests and cooldown.
- The selected RLS policies restrict profile and role reads to the owner, payout ledger and withdrawal request reads to the beneficiary or finance/admin roles, and audit visibility to the beneficiary or staff. The reviewed sample is not the complete policy set.
- **High-priority configuration risk:** `.env` appears in the Lovable project file listing; the inspected `.gitignore` does not ignore `.env` or `.env.*`. File listing does not prove the file is committed to a remote repository or contains secrets. Verify tracking and contents in the secure project environment; do not paste secrets into chat. If credentials were committed, rotate them.
- **Unverified:** role separation across every route/RPC, service-role call paths, and real payment gateway processing. The server client uses a service-role key and bypasses RLS; it must remain confined to trusted server handlers.

### Loqta Modah Style — security observations
- Authentication middleware and global bearer-token attachment are present. Selected RLS policies constrain buyer orders/order items to the buyer, seller access to seller-owned items, and admin management of roles, orders, products and commissions.
- The inspected `decide_withdrawal` function checks authenticated identity and finance/manager role before changing payout status. The inspected `request_withdrawal` checks login, beneficiary role, positive amount, available ledger balance, duplicate open request and cooldown.
- **High-priority database privilege finding:** `sync_payout_ledger(payee_type, payee_id)` is SECURITY DEFINER and its database ACL includes PUBLIC/anon execution. Its body recalculates and upserts a payout ledger for the supplied payee ID, without checking that the caller owns that payee ID or is staff. The arithmetic preserves locked and paid totals, but an unauthenticated caller may still trigger recalculation for arbitrary payees. Recommended fix: revoke execute from PUBLIC/anon and grant only to trusted server/service roles or a narrowly scoped authenticated wrapper; then test the intended caller paths. Do not apply the privilege change until reviewed and approved.
- **Additional privilege hygiene:** the inspected SECURITY DEFINER `decide_withdrawal` function also has PUBLIC/anon execute grants, although its body checks auth and staff role before allowing changes. Remove unnecessary public/anon grants as defense-in-depth after confirming intended callers.
- **High-priority configuration risk:** `.env` appears in the Lovable project file listing; the inspected `.gitignore` does not ignore `.env` or `.env.*`. This is not proof of a committed secret. Verify securely and rotate credentials if exposure is confirmed.
- **Schema governance:** 25 Drizzle migrations/snapshots coexist with Supabase migrations while `drizzle/schema.ts` is blank. Identify the authoritative migration workflow before making schema changes; do not run both paths speculatively.
- **Unverified:** complete RLS coverage correctness, live-device notifications, payment/checkout state transitions, payout settlement reconciliation and role-isolation testing.

### Security priorities before pilot
1. San3a and Loqta Modah: verify whether `.env` is tracked and contains secrets; rotate only if exposure is confirmed.
2. Loqta Modah: remove unnecessary PUBLIC/anon execution from `sync_payout_ledger` and `decide_withdrawal` after validating service and authenticated call paths.
3. Both apps: perform controlled role-isolation tests using dedicated non-production accounts and synthetic data; include buyer, seller/provider, finance and admin roles.
4. Reconcile payment provider callbacks, order/payment status transitions, ledger entries and payout settlement using test credentials only.
5. Keep both apps unpublished until these checks pass and an owner explicitly approves pilot readiness.

**Audit conclusion:** Both apps have substantial implementation and database structures, but neither is cleared for pilot. Loqta Modah has a specific database privilege issue requiring remediation; both projects have unresolved `.env` handling. These are prioritized findings, not claims of confirmed credential compromise or successful exploitation.
