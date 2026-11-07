# Governance, RACI & Decision Rights

## RACI meanings
- **A — Accountable:** one role ultimately answerable for the outcome.
- **R — Responsible:** performs the work.
- **C — Consulted:** gives input before the decision.
- **I — Informed:** receives the outcome.

## Default responsibility matrix

| Activity | CEO | Portfolio Delivery Lead | Operations Advisor Lens | Project Owner / Specialist |
|---|---|---|---|---|
| Portfolio strategy and priority | A | R | C | C |
| Draft project plan | I / approves material plan | A/R | C | R |
| Daily task coordination | I on exceptions | A | C | R |
| Operating process design | A for policy | R | C | R |
| Product/technical implementation | A for reserved changes | coordinates/reviews | C | R |
| Marketing research and campaign plan | A for public campaign approval | coordinates | C | R |
| Customer contact / outreach | A | prepares only | C | R only after approval |
| Spend / subscription / contract | A | recommends | C | I |
| Public publishing / launch / deploy | A | prepares and verifies | C | R only after approval |
| Security / privacy incident | A for external response | coordinates containment proposal | C | R for technical investigation |
| Legal / tax / regulated advice | A to engage qualified professional | flags and coordinates | C | qualified professional R |

## Reserved matters — CEO approval required
- Any payment, subscription, paid API, contract, hiring, or financial commitment.
- Publishing, marketing distribution, outbound contact, or sharing private data.
- Production deployment, public launch, or enabling a customer-facing service.
- Changing access permissions, inviting collaborators, rotating credentials, or handling secrets.
- Material schema, security, privacy, or data-retention changes.
- Merging to protected/default branch when impact is not explicitly pre-approved.
- Legal, tax, regulatory, or contractual commitments.

## Delegated low-risk work
Within a clearly authorized task scope, the delivery lead may research, draft, compare, prepare documentation, create non-production plans, run permitted read-only checks, and prepare isolated draft changes on a feature branch. Report what actually ran and its evidence.

## Escalation triggers
Escalate immediately if there is:
- suspected credential exposure, unauthorized access, data loss, or privacy incident;
- legal/regulatory uncertainty affecting launch;
- forecast spend exceeding the approved cap;
- a critical dependency or deadline likely to slip;
- evidence contradicting the business case;
- a proposed irreversible action.

## Decision record
Every material decision records: ID, date, project, question, options, FACT/ASSUMPTION/UNKNOWN, impact × cost × risk × speed, recommendation, dissent, CEO decision, owner, deadline, KPI, review date, evidence link.

Never interpret silence, a general instruction, or approval of one task as approval for a different reserved action.
