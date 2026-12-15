# Initial Read-Only Technical Inventory — Portfolio

**Date:** 2026-12-15  
**Status:** Preliminary findings; metadata-only inspection.  
**Change scope:** No application code, database rows, permissions, RLS policies, schema, secrets, or production data were changed or read.

## 1. Method and limits

- Identified the five Lovable projects and confirmed that each reports a Supabase database enabled.
- Inspected database catalog metadata only: public-schema table/column names, RLS flags, policy definitions, and table-level SELECT grants.
- Did not SELECT customer/provider/business records.
- Did not open .env contents or inspect credentials.
- Did not run write statements, DDL, migrations, deployments, or permission changes.
- Counts below describe public-schema base tables and catalog metadata returned by the connected Lovable database query interface. They are not a penetration test or proof of end-to-end authorization behavior.

## 2. Project inventory

| Project | Database status | Public base tables | Public columns | RLS enabled | Anon SELECT grants | Anon grants with matching anon/public SELECT policy | Anon grants without matching anon/public SELECT policy |
|---|---|---:|---:|---:|---:|---:|---:|
| CFO Insight Website | Supabase enabled; database paused, catalog query unavailable | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE | UNAVAILABLE |
| Loqta Main | Supabase enabled; catalog query succeeded | 62 | 657 | 62/62 | 49 | 8 | 41 |
| Khidma Professional Compass | Supabase enabled; catalog query succeeded | 5 | 48 | 5/5 | 5 | 0 | 5 |
| San3a | Supabase enabled; catalog query succeeded | 50 | 442 | 50/50 | 46 | 17 | 29 |
| Loqta Modah | Supabase enabled; catalog query succeeded | 47 | 423 | 47/47 | 47 | 8 | 39 |

All inspected base tables in the four queryable databases had RLS enabled. None had FORCE ROW LEVEL SECURITY enabled. This does not itself prove a vulnerability: table owners and privileged roles can bypass RLS, and Supabase's service_role is privileged. It does mean an agent must never be given owner/service_role credentials and the inspection query interface must not be assumed to enforce customer-level RLS.

### Interpretation of anonymous grants

A table-level SELECT grant to anon does not, by itself, mean anonymous users can read rows when RLS is enabled. The counts above distinguish grants from policies that actually apply to anon/public. The 41/5/29/39 grants without a matching anonymous SELECT policy are currently blocked at the RLS-policy layer for anonymous access, based on catalog definitions. This conclusion still needs controlled positive/negative authorization tests using a non-privileged client role before relying on it.

## 3. Findings requiring attention

### F-01 — Loqta Modah: seller phone appears in a public-read table

**Severity:** High privacy exposure candidate; confirm intended disclosure before any change.

- The sellers table has a public SELECT policy named Public reads active sellers, filtered only by is_active = true.
- The sellers table includes phone and user_id columns.
- The table has an anonymous SELECT grant.
- Application code uses seller.phone in an authenticated admin messaging flow; the existence of that admin use does not establish that the phone should be public.
- Because RLS policies filter rows, not individual columns, the public policy can expose all selected columns of active seller rows through a direct anonymous table query, including phone, unless another control/view/API layer prevents it.

**Recommendation:** Do not expose the base sellers table to anonymous clients. Prefer a public-safe view/API returning only store display fields, and keep phone/email in a separately protected path. Any policy, grant, view, or schema change requires separate explicit approval and a tested migration.

### F-02 — Loqta Modah: public review records include user identifiers and comments

**Severity:** Medium privacy review.

- The reviews table has a public SELECT policy with USING (true).
- Its columns include user_id and free-text comment.
- Even without a direct name or phone field, comments may contain personal information and user_id is a linkable identifier.

**Recommendation:** Review whether public review text should be moderated/redacted and whether the public response should omit user_id. Consider a public-safe view. Do not read existing review rows as part of this inventory.

### F-03 — Loqta Modah: public product variants include stock and SKU

**Severity:** Low/Medium business-information exposure, subject to product requirements.

- product_variants has a public SELECT policy with USING (true).
- Columns include sku, stock, and price_override.

**Recommendation:** Confirm that exposing exact stock and SKU is intended. If not, expose only customer-facing variant attributes and availability through a public-safe view/API.

### F-04 — .gitignore does not consistently exclude environment files

**Severity:** High-priority preventive control gap.

- CFO Insight Website and Loqta Main .gitignore files include .env, .env.*, and an exception for .env.example.
- Khidma Professional Compass, San3a, and Loqta Modah .gitignore files inspected do not contain equivalent environment-file exclusions.
- The Lovable source-file listing includes a path named .env for CFO Insight Website and Loqta Main. Its contents were not opened. Whether either file is tracked in Git history is UNAVAILABLE from this inspection.

**Recommendation:** Add .env, .env.*, and !.env.example to the three missing .gitignore files. Separately verify Git tracking/history for CFO Insight Website and Loqta Main without printing or copying file contents. If any secret was committed, rotate it through the provider's secret-management process; deleting the file alone is insufficient.

### F-05 — San3a contains high-sensitivity booking fields

**Severity:** High data-classification requirement; no direct exposure proven.

- cleaning_bookings includes address_instructions, medical_notes, children_count, and children_ages.
- Its public-role policies are constrained by auth.uid() matching the customer/provider identity; the catalog does not show an unconditional public SELECT policy on this table.
- The table has an anonymous SELECT grant, but no matching anonymous SELECT policy was found.

**Recommendation:** Classify these fields as C3. Validate customer/provider isolation with separate non-privileged test identities and deny-by-default tests. Avoid reading these fields in routine agent diagnostics.

### F-06 — Loqta Main contains financial, contact, location, and integration-sensitive fields

**Severity:** High data classification; no anonymous row access proven by this metadata review.

Examples of schema fields include customer delivery phone/address, courier phone/location, IBAN and bank-account fields, email tokens, IP addresses, and a webhook secret field in configuration. All inspected base tables had RLS enabled. Public-role policies found in the catalog were service-role-gated, not unrestricted public-read policies.

**Recommendation:** Classify these tables/columns as C3 or C4 as appropriate. Keep service-role credentials and webhook secrets outside agent context. Confirm that private tables have no unintended anonymous/authenticated access using controlled role tests before any agent reads operational records.

### F-07 — Khidma free-text fields may contain personal information

**Severity:** Medium data-classification requirement.

The inspected schema includes free-text fields such as offers.message, projects.description, and service_requests.description. No unconditional public SELECT policy was found; the five tables have RLS enabled and authenticated SELECT policies.

**Recommendation:** Treat free-text operational content as potentially C3. Use synthetic/redacted samples for agent analysis and verify user isolation with separate test accounts.

### F-08 — CFO Insight Website database inspection blocked

**Status:** UNAVAILABLE, not PASS.

The database metadata query returned database_paused; no database query was executed. The project has Drizzle migrations in source. Do not resume the database or run migrations as part of this read-only inventory without a separate operational decision. Source-level review can continue without database access.

## 4. Required controls before any agent data access

1. Do not use a database owner or service_role identity for agent inspection.
2. Create or designate a dedicated read-only principal with narrowly scoped table/column access and no BYPASSRLS capability; validate its effective privileges.
3. For sensitive data, use synthetic or masked records first. Do not make customer-level access a standing permission.
4. Test using anonymous and separate customer/provider test identities: own-row access succeeds where intended; cross-user reads and all writes fail.
5. For public endpoints, verify the exact columns returned, not just row-level policies.
6. Keep secrets out of agent tools, prompts, GitHub, logs, and reports.
7. Record task purpose, approved scope, operator, access window, and revocation evidence.
8. Revoke temporary credentials after the task and verify that the agent path cannot reuse them.

## 5. Actions deliberately not taken

- No customer, seller, provider, employee, or transaction rows were queried.
- No .env or secret values were read.
- No RLS policies, grants, database roles, schema, or application files were changed.
- No database was resumed.
- No deployment or publication occurred.

## 6. Recommended remediation queue — approval required for code/database changes

1. Loqta Modah: restrict public exposure of sellers.phone; design public-safe seller fields.
2. Loqta Modah: review public review comments and remove user identifiers from public responses if not required.
3. All five projects: add missing environment-file exclusions; verify whether existing .env paths are tracked without reading contents.
4. San3a: verify strict isolation for medical notes, child details, and address instructions.
5. Loqta Main: verify no access path exposes contact, bank, location, token, or webhook-secret fields.
6. Khidma: classify free-text records and verify customer/provider row isolation.
7. CFO Insight Website: arrange a separate approved read-only inspection when the database is available; do not resume it automatically.

**Approval boundary:** This report documents findings and recommendations only. It does not grant identifiable-data access or authorize application, permission, schema, or production changes.
