# Project Data Access and Privacy Governance

**Status:** Proposed policy — documentation only; not an access grant or technical implementation.
**Applies to:** CFO Insights Website, Loqta Main, Khidma Professional Compass, San3a, and Loqta Modah, plus agents and automation handling their project material.

## 1. Purpose and governing principles

Allow proportionate analysis, testing, and troubleshooting while protecting customers, providers, financial records, and production systems.

Apply:
- **Least privilege:** grant only the minimum table, column, row, operation, and duration needed.
- **Purpose limitation:** every access request must name one task and its acceptance criteria.
- **Read-only by default:** data inspection never implies permission to create, update, delete, export, or administer.
- **Data minimization:** prefer synthetic data; otherwise use masked or pseudonymized data.
- **No onward disclosure:** customer-level data must not be copied into GitHub, prompts, agent memory, Notion, issue comments, logs, or reports.
- **Accountability:** record approvals, access scope, actor, time, purpose, and outcome without logging personal-data values.

## 2. Data classification

| Class | Examples | Default handling |
|---|---|---|
| C0 — Public | Published pages, public product descriptions | Normal access |
| C1 — Internal project data | Source code, non-secret configuration, test results | Authorized read access |
| C2 — Operational / pseudonymized | Orders, bookings, transactions, audit records with direct identifiers removed | Scoped read-only access when needed |
| C3 — Personal / sensitive | Names, phone numbers, email, addresses, identity documents, criminal records, care-related details, precise location, customer communications | Denied by default; task-specific explicit approval and safeguards |
| C4 — Secrets / credentials | API keys, passwords, tokens, private keys, service-role keys, recovery codes | Never expose to agents or include in outputs |

Removing names alone does not guarantee anonymization. Treat data as C3 if a person can reasonably be re-identified by linking fields or external information.

## 3. Access tiers

| Tier | Scope | Authorization |
|---|---|---|
| A0 | Public and internal project artifacts, source code, non-secret settings, test reports | Standing read-only access within assigned project |
| A1 | Synthetic or properly anonymized data | Standing read-only access in approved test workflows |
| A2 | Pseudonymized operational records | Task-scoped, read-only access after purpose and fields are documented |
| A3 | Identifiable customer/provider data (C3) | Explicit approval for each task, limited fields/rows/time, documented necessity |
| A4 | Secrets, credentials, bulk exports, external sharing | Prohibited under this policy |
| A5 | Production writes, schema changes, Auth/RLS/permission changes, integrations, deployments | Separate explicit authorization and change-control process; not granted by data-read approval |

## 4. Required controls before A2/A3 access

1. Identify the project, environment (production/staging), data owner, task, and business necessity.
2. Explain why synthetic or masked data is insufficient.
3. Specify exact tables, columns, row filters, operation, access window, and named agent/operator.
4. Use a dedicated read-only identity; never use an owner, admin, or service-role credential for inspection.
5. Enforce database-side row and column restrictions where supported; do not rely only on agent instructions.
6. Exclude direct identifiers and sensitive fields unless specifically necessary and approved.
7. Disable write privileges, bulk export, file download, and access to storage buckets unless separately approved.
8. Keep secrets outside prompts, code, logs, and agent-visible context.
9. Record access metadata and review the result for accidental disclosure.
10. Revoke temporary credentials and sessions when the task ends; confirm no local or generated copies remain.

If the platform cannot technically enforce the approved scope, do not grant the access. Use a sanitized extract or synthetic reproduction instead.

## 5. Output and handling rules

- Return aggregate metrics, validation outcomes, and redacted examples rather than customer-level records.
- Never include names, contact details, identity numbers, addresses, document images, tokens, or full record payloads in GitHub artifacts or agent outputs.
- Do not train, fine-tune, or create reusable agent memory from customer records.
- Do not use customer data for marketing, profiling, outreach, or unrelated product work.
- On suspected exposure: stop access, preserve minimal audit metadata, notify the responsible owner, revoke the access path, and follow the applicable incident process and legal obligations.

## 6. Approval and audit record

Each A2/A3 request must have a record containing:
- Request ID and date
- Project and environment
- Task and necessity statement
- Data classification and exact scope
- Named principal / agent and read-only mechanism
- Approver and approval evidence
- Start and expiry time
- Output destination and redaction method
- Verification result and revocation confirmation

No approval is implied by repository access, a general project-access approval, or permission to read code.

## 7. Relationship to production change control

Reading production data is not permission to alter production. Any write, schema migration, pricing or business-rule change, Auth/RLS/permission change, integration, webhook, deployment, or live operational action requires a separate explicit approval under the portfolio change-control rules.

## 8. Legal and compliance gate

Before identifiable data is accessed, the project owner must confirm the applicable legal basis, notices/consents where required, processor/subprocessor arrangements, cross-border transfer requirements, retention limits, and incident obligations for the jurisdictions and people concerned. This policy is an internal control standard, not a legal opinion or substitute for statutory compliance.

## 9. Initial operating decision

The user's approval authorizes documenting this governance model and preparing project-specific access matrices. It does **not** authorize connecting to production databases, reading identifiable customer records, changing permissions, exposing secrets, exporting data, or changing production systems. Those actions remain separately gated.
