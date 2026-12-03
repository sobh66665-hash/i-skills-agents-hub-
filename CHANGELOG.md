# Changelog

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
- UX/UI skills (owner decision), license, measurement results (evals must be run).
