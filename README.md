# AI Skills & Agents Hub — Strategic Advisory Council v1.3

Repository of **11 simulated advisory skills** for supported coding-agent workspaces. Roles are named after their lens or discipline, not after people. Standards and public publications are cited as sources, never impersonated.

> **Visibility notice:** GitHub currently marks this repository public. Do not store secrets, customer data, private project findings or unpublished business information here. Changing repository visibility requires a separate owner decision.

## What is inside
| Folder | Purpose |
|---|---|
| `skills/` | **Source of truth** for all skills (one `SKILL.md` each + `references/`) |
| `.claude/skills/`, `.agents/skills/` | Generated mirrors for discovery — do not edit by hand |
| `policies/` | `COMMON-RULES.md` (injected into every skill) and `SAFETY-AND-APPROVALS.md` |
| `council/` | Charter, decision protocol, routing |
| `templates/` | Decision brief |
| `decisions/` | Decision log (`D-YYYY-NNN`) |
| `evals/` | Test cases and rubric to measure skills with vs. without |
| `scripts/` | `sync.py` (inject + mirror), `validate.py` |

## Skills
Advisors: `capital-allocation-advisor`, `customer-growth-advisor`.
Product and experience specialists: `ux-ui-design-agent` (combined UX Designer + UI Designer lenses), `customer-journey-research-agent`, `service-design-agent`.
Assurance specialists: `internal-audit-grc-agent`, `risk-controls-agent`, `external-audit-assurance-agent`, `audit-quality-methodology-agent`, `independent-internal-audit-challenger`.
Council: `ceo-copilot` (proposed — see `decisions/D-001-council-roster.md`).

## Working on the hub
1. Edit source files under `skills/`; update registry, decision and changelog documents when roles or scope change. Do not edit generated mirrors by hand.
2. Run `python scripts/sync.py` (injects common rules, refreshes mirrors).
3. Run `python scripts/validate.py`.
4. Commit. CI runs `sync.py --check` and `validate.py` on every push.

## Installation
Copy `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex-style) into a supported workspace. A commit in this hub does not install or activate anything in ChatGPT, Lovable, Codex or Claude Code. Runtime installation and any connection to production projects need separate explicit approval.

## Operating boundary
All skills are read-only: enforced by prose (`COMMON-RULES.md`) **and** by `allowed-tools: Read, Grep, Glob`. They analyze only supplied or authorized material. The CEO retains final decision authority.

## Measuring quality
See `evals/README.md`. Until the cases have been run, treat the skills' usefulness as **unmeasured**.

## Version
v1.3.0 — see `CHANGELOG.md`.
