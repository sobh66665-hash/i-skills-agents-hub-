# AI Skills & Agents Hub — Strategic Advisory Council v1.3

Private hub of simulated advisory skills and role specifications for Claude Code–style workspaces. Roles are named after their discipline, not after people. Standards and public publications are cited as sources, never impersonated.

## What is inside
| Folder | Purpose |
|---|---|
| `skills/` | Source of truth for advisory and routing skills |
| `.claude/skills/`, `.agents/skills/` | Generated mirrors for discovery — do not edit by hand |
| `policies/` | Common rules, safety/approval policy and the separate Profile B execution-lead specification |
| `council/` | Charter, decision protocol and routing |
| `templates/` | Decision brief |
| `decisions/` | Decision log |
| `evals/` | Test cases and rubric |
| `scripts/` | Sync and validation scripts |
| `runtime/`, `queue/` | PIES queue runtime, work-order ledger and scheduler operations guide |

## Skills
Advisors: `capital-allocation-advisor`, `customer-growth-advisor`.
Specialists: `customer-journey-research-agent`, `service-design-agent`, `internal-audit-grc-agent`, `risk-controls-agent`, `external-audit-assurance-agent`, `audit-quality-methodology-agent`, `independent-internal-audit-challenger`.
Operations governance: `portfolio-task-dispatcher` and `task-outcome-controller` (read-only routing and verification definitions; not live runtime agents).
Council: `ceo-copilot` (proposed).

## Working on the hub
1. Edit source files under `skills/`, approved policy files, and council routing/decision documentation.
2. Run `python scripts/sync.py` to inject common rules and refresh mirrors.
3. Run `python scripts/validate.py`.
4. Commit. CI checks mirror consistency and skill/policy structure.

## Installation
Copy `.claude/skills/` or `.agents/skills/` into a supported workspace. A commit in this hub does not install or activate anything in ChatGPT, Lovable, Codex or Claude Code. Runtime installation and connection to projects require a supported runtime and separate approval.

## Operating boundary
All Hub skills remain read-only, enforced by `allowed-tools: Read, Grep, Glob`. The Profile B execution-lead specification is separate and is not activated by installing an advisory skill. A real dispatcher, executor and outcome controller require a PIES/runtime adapter with enforced permissions, work-order storage, atomic claims, budget gates and audit evidence. The CEO retains final decision authority.

## PIES queue runtime
The MVP queue is implemented in `runtime/pies_queue.py` with a tracked work-order ledger in `queue/state.json` and a GitHub Actions scheduler in `.github/workflows/pies-scheduler.yml` (15-minute cadence). Only the built-in, non-destructive `hub_validation` task is executable. Other task types are blocked until a separately reviewed executor adapter and project-specific permissions exist. See `runtime/README.md`. The scheduler becomes active only after merge to `main` and Actions scheduling is enabled.

## Measuring quality
See `evals/README.md`. Until cases have been run, skill quality remains unmeasured.

## Version
v1.3.0 — internal dispatch and outcome-control role definitions added; no execution runtime activated.
