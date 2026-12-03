# Council Decision Protocol (v1.1)

## Is the decision material?
Use the full protocol only if **any** of these is true. Otherwise use the quick path.
- It is hard or expensive to reverse.
- It commits spend above the owner's threshold: **[OWNER TO SET — not defined yet]**.
- It involves customer data, money movement, or external communication.
- It affects more than one project.

### Quick path (non-material)
Steps 1, 2, 7 and 8 only: frame the decision, label FACT / ASSUMPTION / UNKNOWN, recommend, wait for the CEO.

## Full protocol
1. **Frame the decision** — the choice, objective, deadline, constraints, and what happens if no action is taken.
2. **Separate evidence** — label each statement FACT, ASSUMPTION or UNKNOWN. Attach sources to material facts.
3. **Independent capital review** (`capital-allocation-advisor`) — economics, cash flow, capital needs, downside, margin of safety, opportunity cost.
4. **Independent customer/growth review** (`customer-growth-advisor`) — customer value, friction, long-term potential, scalability, smallest useful experiment.
5. **Cross-examination** — each perspective names the strongest weakness in the other's recommendation.
6. **Risk and execution review** — impact × cost × risk × speed; dependencies; reversibility. Add specialist roles per `council/ROUTING.md`.
7. **Recommendation** (`ceo-copilot`) — preferred option, rationale, confidence, and what evidence would change it.
8. **Approval gate** — the CEO explicitly approves, rejects, or requests revision.
9. **Execution plan** — only after approval: owner, action, budget ceiling, permissions, success KPI, review date, **stop condition**.
10. **Learning loop** — compare actual results with assumptions and update the decision record.

## Decision log
Every material decision gets a record in `decisions/` named `D-YYYY-NNN-short-title.md` using `templates/decision-brief.md`. The CEO decision field stays PENDING until stated explicitly.

## Required output
- Decision ID, date, desired outcome
- FACT / ASSUMPTION / UNKNOWN
- Capital view and customer/growth view
- Disagreements and blind spots
- Options and trade-offs (including do nothing)
- Recommendation and confidence
- CEO decision: PENDING until explicitly stated
- After approval only: owner, next action, KPI, review date, stop condition

## Rules
- Never fabricate numbers, evidence, quotations or certainty.
- Do not force consensus; preserve material disagreement.
- If key evidence is missing, say so and propose the cheapest validation.
- A recommendation is not approval.
