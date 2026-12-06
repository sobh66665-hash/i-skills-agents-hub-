# Advisory Agent Registry — v1.3 (2026-12-06)

## Status
Eleven skills live under `skills/`, mirrored to `.claude/skills/` and `.agents/skills/` by `scripts/sync.py`.

## Skills
| Skill | Role | Status |
|---|---|---|
| `capital-allocation-advisor` | Capital allocation, cash, downside | Active definition |
| `customer-growth-advisor` | Customer, growth, scale | Active definition |
| `ux-ui-design-agent` | UX Designer + UI Designer lenses in one shared workflow | Approved definition |
| `customer-journey-research-agent` | Journey maps, evidence, friction | Active definition |
| `service-design-agent` | Service blueprint, handoffs | Active definition |
| `internal-audit-grc-agent` | Risk-based internal audit design | Active definition |
| `risk-controls-agent` | Risk statements, control design/effectiveness | Active definition |
| `external-audit-assurance-agent` | Assertion-linked procedures | Active definition |
| `audit-quality-methodology-agent` | Documentation and traceability quality | Active definition |
| `independent-internal-audit-challenger` | Independence, coverage, value | Active definition |
| `ceo-copilot` | Decision synthesis | **Proposed** — pending separate D-001 approval |

## Role boundaries
- `ux-ui-design-agent` owns page-level UX/UI review, interaction design, visual systems, responsive behavior and RTL/LTR.
- `customer-journey-research-agent` owns evidence-led journey research and validation; it does not invent user evidence.
- `service-design-agent` owns end-to-end service blueprints, backstage processes and handoffs.
- `customer-growth-advisor` owns product/growth strategy and experiments, not detailed screen design.

## Activation boundary
Definitions are discoverable only when this repository is copied into a supported agent workspace. A GitHub commit alone installs nothing. Runtime installation and any connection to project repositories require separate explicit approval.

## Identity and attribution
Roles are independent simulations informed by public standards and publications. They are not the named professionals, do not speak for them, and are not endorsed by any referenced individual or organization.

## Budget and permissions
No new subscription or paid service is required. No credentials, secrets, external communications, deployments or production changes are authorized.
