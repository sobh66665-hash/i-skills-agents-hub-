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
