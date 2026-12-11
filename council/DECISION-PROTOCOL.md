# Council Decision Protocol (v1.2)

## Purpose
Use the lightest decision process that protects the owner, projects, customers, and portfolio. Governance is risk-based; it must not become a mandatory review chain for every task.

## 1. Classify the work

### A. Mandate-covered operational execution
If a task is routine, reversible, within an active owner-approved mandate/work order, uses already-authorized resources and paths, has no incremental spend, and does not cross a guarded boundary:
- assign one accountable execution lead;
- execute without a new council approval or repeated owner prompt;
- use only specialist consultation that adds distinct value;
- test, record evidence, and close the task;
- pause only a blocked subtask and continue unrelated authorized work.

A standing mandate is authorization for the bounded task family, not permission to expand scope or bypass controls.

### B. Quick decision path
Use for low-risk recommendations or choices not already determined by an active mandate:
1. Frame the choice and desired outcome.
2. Label FACT / ASSUMPTION / UNKNOWN.
3. Identify one accountable lead and relevant specialist input only.
4. Recommend the simplest reversible option and state confidence.
5. Record the decision owner and next action.

Do not convene the full council for routine or reversible decisions. A recommendation requiring owner judgment remains pending until the owner decides.

### C. Full material-decision path
Use only when one or more of these conditions applies:
- hard or materially expensive to reverse;
- cross-project scope or material portfolio impact;
- spend, purchase, subscription, or paid usage increase;
- customer data, money movement, or external communication;
- production deployment or production data/schema change;
- secret, credential, permission, OAuth, or integration change;
- legal, tax, regulatory, contractual, or other reserved professional judgment;
- agent creation, deletion, disablement, or material loss of a specialist function;
- unclear authority, material safety risk, or an exception outside the active mandate.

Steps:
1. Frame the decision, objective, deadline, constraints, and cost of inaction.
2. Separate FACT / ASSUMPTION / UNKNOWN and cite material evidence.
3. Obtain independent capital and customer/growth perspectives only where relevant to the decision.
4. Preserve disagreement; cross-examine only material conflicting assumptions.
5. Obtain the relevant risk/security/product/technical specialist review based on the issue.
6. Present options, trade-offs, reversibility, dependencies, impact × cost × risk × speed.
7. Recommend an option with confidence and evidence that could change it.
8. Keep the owner decision PENDING until explicitly decided.
9. After approval, record one accountable execution owner, budget/permission boundary, KPI, review date, and stop condition.
10. Compare outcome with assumptions and update the record.

## 2. Review independence
- A role must not approve its own assurance conclusion.
- Independent challenge is retained when independence, material coverage, or management influence is at issue.
- Quality review checks traceability and evidence; it does not repeat the underlying work.
- Specialist review is triggered by risk/materiality, not inserted as a fixed serial stage.
- Independent reviews may run in parallel when their inputs do not depend on one another.

## 3. Evidence and reporting
- Every task has one accountable lead and one consolidated record.
- Record only consultations that actually occurred and why they were needed.
- Distinguish FACT / ASSUMPTION / UNKNOWN / RECOMMENDATION.
- Never invent evidence, test results, savings, or certainty.
- Report outcomes and exceptions, not repetitive intermediate status summaries.
- A blocked guarded action must not block unrelated authorized work.

## 4. Decision log
Material decisions receive a record in `decisions/` named `D-YYYY-NNN-short-title.md` using `templates/decision-brief.md`. The CEO decision field stays PENDING until explicitly stated.

## 5. Required output
For a material decision:
- Decision ID, date, desired outcome
- FACT / ASSUMPTION / UNKNOWN
- Relevant independent views and disagreements
- Options and trade-offs, including do nothing
- Recommendation and confidence
- CEO decision: PENDING until explicitly stated
- After approval: one accountable owner, next action, KPI, review date, stop condition

For mandate-covered operational tasks, use the concise task record instead of a full decision brief.

## 6. Rules
- Never fabricate numbers, evidence, quotations, or certainty.
- Do not force consensus or confuse consultation with approval.
- Do not ask the owner to re-approve actions already covered by an active mandate.
- Do not treat silence as approval for actions outside that mandate.
