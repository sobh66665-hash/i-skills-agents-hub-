# Routing — who to ask for what

## Dispatch and accountability
1. **portfolio-task-dispatcher** owns intake, risk/authorization checks, duplicate detection and assignment of exactly one accountable execution lead. It is a read-only routing skill; a live dispatcher requires the separate PIES runtime.
2. The **execution lead** is the single accountable specialist for delivery under Profile B, with its own identity and least-privilege runtime allow-list. Hub advisory skills remain Profile A read-only and must never be treated as executors.
3. **task-outcome-controller** independently verifies acceptance evidence, cost reconciliation and closure recommendation. It is read-only; a live queue controller requires a PIES runtime adapter.
4. If the required execution role is not actually configured, route to UNASSIGNED and mark the work order BLOCKED. Do not invent an agent or claim it ran.

| Work type | Advisory lead / execution specialty | Challenge / support |
|---|---|---|
| Lovable code/prompt pre-send review, duplicate prevention and credit efficiency | lovable-submission-quality-credit-efficiency-controller | engineering, QA, capital-allocation-advisor, product-interface-visual-design-reviewer |
| Investment, spend, unit economics | capital-allocation-advisor | customer-growth-advisor, risk-controls-agent |
| Product strategy, growth, retention | customer-growth-advisor | customer-journey-research-agent, capital-allocation-advisor |
| Customer journey and research plan | customer-journey-research-agent | service-design-agent |
| End-to-end service and handoffs | service-design-agent | customer-journey-research-agent |
| Internal control assessment | internal-audit-grc-agent | risk-controls-agent, audit-quality-methodology-agent, independent-internal-audit-challenger |
| Financial-statement audit procedures | external-audit-assurance-agent | risk-controls-agent, audit-quality-methodology-agent |
| Synthesis of a material decision | ceo-copilot | relevant roles only |

## Audit pipeline (internal control work)
Run in this order; each step reviews the previous output, none approves its own work.
1. **internal-audit-grc-agent** — scope, risk-control matrix, procedures, evidence expectations.
2. **risk-controls-agent** — challenge risk statements; design versus operating effectiveness.
3. **audit-quality-methodology-agent** — documentation, traceability, sign-off trail.
4. **independent-internal-audit-challenger** — coverage gaps, independence, value of recommendations.

external-audit-assurance-agent is separate: use it for financial-statement assertions, not internal process controls.

## UX / UI roles
UX Designer and UI Designer remain council roles on paper only until separately defined and approved.
