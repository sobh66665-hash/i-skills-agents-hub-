# Project Data Access Matrix

**Status:** Initial control design — proposed, not a live permissions inventory.
**Rule:** "Allowed" below describes the intended minimum workflow, not proof that a technical control is already configured.

| Project | Typical C2 operational data | C3 personal / sensitive data to protect | Default agent access | When C3 might be necessary |
|---|---|---|---|---|
| Loqta Main | Offers, order states, outlet/merchant IDs, aggregate redemption and transaction metrics | Customer names, phone numbers, addresses, precise location, order notes, payment identifiers | A0/A1; A2 scoped and read-only | A specific identity, account-support, or privacy incident investigation |
| Khidma Professional Compass | Journey states, service categories, aggregate usage, pseudonymous provider/client IDs | Client/provider contact details, identity documents, addresses, employment or verification records | A0/A1; A2 scoped and read-only | A documented verification, access, or safety incident requiring a specific record |
| San3a | Booking lifecycle, service categories, aggregate job/fee metrics, pseudonymous IDs | Identity documents, criminal-record documents, home addresses, care-related information, phone numbers | A0/A1; A2 scoped and read-only | A narrowly scoped verification, safeguarding, or dispute investigation |
| Loqta Modah | Offer/order workflow and aggregate usage, pseudonymous IDs | Customer/provider identifiers, addresses, contact details, order notes | A0/A1; A2 scoped and read-only | A specific account-support or privacy incident investigation |
| CFO Insights Website | Synthetic financial datasets, audit procedure metadata, aggregate control results | Client/employee identifiers, payroll/bank details, financial documents, audit evidence containing personal data | A0/A1; A2 scoped and read-only | A specifically approved audit or troubleshooting task that cannot be completed with redacted evidence |

## Required per-project inventory before enabling access

For each project, record:
1. Supabase project/environment identifiers (never credentials).
2. Tables, views, storage buckets, and relevant columns.
3. Whether each field is C0–C4.
4. Whether row-level security (RLS) is enabled and tested for each exposed table.
5. A dedicated read-only role and its effective grants.
6. Row/column filters and masking strategy.
7. Retention, logging, export, and revocation controls.
8. Evidence of a negative test proving writes and out-of-scope reads are denied.

## Unknowns — do not assume

The actual table names, live data fields, RLS status, database grants, storage policies, and production/staging separation have not been verified in this document. Mark them **UNAVAILABLE** until inspected through an authorized, read-only review. Do not infer that RLS is effective merely because it is enabled.

## Access request template

- Request ID:
- Project / environment:
- Task and acceptance criteria:
- Why synthetic or masked data is insufficient:
- Data classes and exact tables/columns/row filters:
- Named principal / agent:
- Read-only mechanism:
- Start / expiry:
- Approver:
- Output destination and redaction:
- Post-task revocation and verification:
