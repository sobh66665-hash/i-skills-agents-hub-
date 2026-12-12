# Advisory Agent Registry — v1.2 (2026-11-29)

## Status
Eleven skills live under `skills/`, mirrored to `.claude/skills/` and `.agents/skills/` by `scripts/sync.py`.

## Skills
| Skill | Role | Status |
|---|---|---|
| `capital-allocation-advisor` | Capital allocation, cash, downside (renamed from `warren-buffett-advisor`) | Active definition |
| `customer-growth-advisor` | Customer, growth, scale (renamed from `jeff-bezos-advisor`) | Active definition |
| `customer-journey-research-agent` | Journey maps, evidence, friction | Active definition |
| `service-design-agent` | Service blueprint, handoffs | Active definition |
| `internal-audit-grc-agent` | Risk-based internal audit design | Active definition |
| `risk-controls-agent` | Risk statements, control design/effectiveness | Active definition |
| `external-audit-assurance-agent` | Assertion-linked procedures | Active definition |
| `audit-quality-methodology-agent` | Documentation and traceability quality | Active definition |
| `independent-internal-audit-challenger` | Independence, coverage, value | Active definition |
| `ceo-copilot` | Decision synthesis | **Proposed** — pending `D-001` |\n| `lovable-submission-quality-credit-efficiency-controller` | Lovable submission quality, duplicate prevention and credit efficiency | Active definition |

## Council roles without skill files
UX Designer and UI Designer — see `decisions/D-001-council-roster.md`. Product Interface & Visual Design Reviewer and Lovable Submission Quality & Credit Efficiency Controller have council role definitions under `council/roles/`.

## Activation boundary
Definitions are discoverable only when this repository is copied into a supported agent workspace. A GitHub commit alone installs nothing. Runtime installation and any connection to project repositories require separate explicit approval.

## Identity and attribution
Roles are independent simulations informed by public standards and publications. They are not the named professionals, do not speak for them, and are not endorsed by any referenced individual or organization.

## Budget and permissions
No new subscription or paid service is required. No credentials, secrets, external communications, deployments or production changes are authorized.
