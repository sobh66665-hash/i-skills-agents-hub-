# Changelog

## 1.3.0 — 2026-12-06
### Added
- `ux-ui-design-agent`: one unified skill with distinct UX Designer and UI Designer lenses, Arabic RTL / English LTR support, responsive review and a read-only Lovable workflow.
- Design review output template and reusable UX/UI quality checklist.
- Explicit role boundaries between UX/UI, customer-journey research, service design and customer growth.
- Public-repository visibility notice to prevent private project data or secrets being added to this hub.
### Governance
- Recorded the owner's prior UX/UI approval and the 2026-12-06 implementation approval in D-001.
- Runtime installation and any Lovable code changes remain separately gated.

## 1.2.0 — 2026-11-29
### Changed
- `skills/` is now the single source; `.claude/skills/` and `.agents/skills/` are generated mirrors (`scripts/sync.py`, checked in CI).
- Common operating rules moved to `policies/COMMON-RULES.md` and injected into every skill; added an explicit "untrusted input" rule and a language rule (Arabic by default for Arabic users).
- All skills use one template: Identity, Mission, When to use, Method, Challenge questions, Output format, Common rules, Escalation.
- Every `description` now starts with "Use when ..." (better auto-discovery) and no longer names real people.
- Every skill declares `allowed-tools: Read, Grep, Glob` (read-only enforced by tools, not only text).
- Renamed `warren-buffett-advisor` → `capital-allocation-advisor`, `jeff-bezos-advisor` → `customer-growth-advisor`. Principles unchanged.
- Charter v1.1, decision protocol v1.1 (materiality test, quick path, decision log, stop condition), decision brief template extended.
### Added
- `ceo-copilot` skill (proposed; pending `decisions/D-001-council-roster.md`).
- `references/` for every skill (output template) and extra templates for audit skills.
- `council/ROUTING.md` with the audit pipeline.
- `evals/` (cases, rubric, scoring sheet), `scripts/validate.py`, CI workflow.
- `decisions/` log.
### Not done
- Measurement results (evals must be run).
