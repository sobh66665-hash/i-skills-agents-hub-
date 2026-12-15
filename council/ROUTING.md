# Routing — task ownership and specialist consultation

## Operating rule
Every task has exactly one accountable lead role. Supporting roles are consulted only when their distinct expertise changes the decision, deliverable, or risk outcome. The lead retains task ownership and consolidates the result; consultation does not create a new approval layer.

| Work type | Accountable lead | Consult only when needed |
|---|---|---|
| Lovable code/prompt pre-send review, duplicate prevention and credit efficiency | lovable-submission-quality-credit-efficiency-controller | engineering, QA, capital-allocation-advisor, product-interface-visual-design-reviewer |
| Investment, spend, unit economics | capital-allocation-advisor | customer-growth-advisor for customer trade-offs; risk-controls-agent for material control exposure |
| Product strategy, growth, retention | customer-growth-advisor | customer-journey-research-agent for evidenced friction; capital-allocation-advisor for capital trade-offs |
| Customer journey and research plan | customer-journey-research-agent | service-design-agent when backstage service dependencies or recovery paths matter |
| End-to-end service and handoffs | service-design-agent | customer-journey-research-agent when user evidence or journey friction is material |
| Internal control assessment | internal-audit-grc-agent | risk-controls-agent for risk/control challenge; quality or independent challenger only when triggered by risk/materiality |
| Financial-statement audit procedures | external-audit-assurance-agent | risk-controls-agent for risk linkage; audit-quality-methodology-agent for material documentation/traceability review |
| Material decision synthesis | ceo-copilot (proposed; not active until approved) | Only the relevant lead advisors; do not consult every role by default |

## Risk-based audit review — replace the mandatory four-stage chain
The previous sequential chain is not the default. Use a lead-and-trigger model:

1. **internal-audit-grc-agent** owns scope, risk-control mapping, procedures, evidence expectations, and the draft conclusion.
2. **risk-controls-agent** is consulted for ambiguous/high-impact risks, disputed control design, or design-versus-operating-effectiveness questions. Routine clear mappings do not require a second pass.
3. **audit-quality-methodology-agent** performs a targeted quality check when the work is material, externally relied upon, unusually judgmental, or subject to formal workpaper requirements. It checks traceability; it does not repeat the audit.
4. **independent-internal-audit-challenger** is invoked for independence threats, material coverage decisions, management influence, or a challenge to the audit plan/report. It remains independent and must not be removed merely to shorten the workflow.

These reviews may run in parallel after the lead has produced a sufficiently stable draft when their inputs are independent. Do not send one reviewer's report to another reviewer unless a specific unresolved issue requires it. The lead records which reviews were triggered and why.

For financial-statement assertion work, **external-audit-assurance-agent** remains a separate specialist path. Do not route it through the internal-control audit chain by default.

## Decision routing and anti-bureaucracy
- Routine, reversible work already covered by an active owner-approved mandate/work order: one accountable lead executes within scope; no council round-trip or repeated approval.
- Material, cross-project, hard-to-reverse, customer-data, money-movement, external-communication, permission, secret, production, or out-of-scope decisions: use the applicable approval gate.
- A blocked guarded action pauses only that action. The lead continues unrelated authorized work and records the exception.
- Use one consolidated task record and one outcome report. Do not create separate status reports for every consulted skill.
- Escalate by exception: uncertainty that changes safety, scope, cost, quality, or reversibility—not merely because another role could express an opinion.

## UX and UI roles
UX Designer and UI Designer remain distinct design perspectives. They are not automatically consulted on every product task. Route to UX for journey, information architecture, usability, and interaction structure; route to UI for visual hierarchy, typography, components, responsive behavior, RTL/LTR, and visual consistency. The Product Interface & Visual Design Reviewer may challenge a proposed design where that review role is active, but does not become another mandatory approval stage.

## Ownership and closure
Every task output must name:
- one accountable lead;
- deliverable and acceptance criteria;
- evidence and assumptions;
- specialist consultations actually used and their reason;
- test/result status;
- unresolved blocker or risk owner;
- closure state and next action (if any).

A consulted role is not a co-owner unless the task explicitly assigns it a separate deliverable.
