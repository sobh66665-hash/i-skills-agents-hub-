# Internal Agent Dispatch, Execution and Outcome Ownership

Status: proposed operating contract; not activated.
Scope: internal, non-production, non-publishing, non-external-communication work only.

## 1. Role separation

The operating model has three accountable layers. A role may be implemented by an existing agent, a workflow, or a human; this document does not claim that a new agent/runtime has already been created.

### A. Dispatcher — proposed role: `portfolio-task-dispatcher`
Accountable for intake and routing, not for doing the specialist work.
- Convert each request into one work order with a unique `work_order_id`.
- Classify project, task type, risk tier, reversibility, data sensitivity, dependencies, deadline, budget/credit ceiling and authorization source.
- Select exactly one accountable execution lead from the routing table.
- Invoke only specialists whose input can change the deliverable, decision, or risk outcome.
- Check for an existing open/completed work order with the same idempotency key before dispatch.
- Reject or quarantine work that is ambiguous, duplicate, out of scope, over budget, or crosses a guarded boundary.
- Never grant permissions, secrets, deployment access, or external-action authority.

### B. Execution lead — existing specialist role selected by task type
The lead owns the work from acceptance through evidence handoff. It must not delegate accountability.
- Work only within the approved work order and least-privilege tools.
- Produce the requested artifact/change in an isolated branch or draft area.
- Run the stated acceptance checks and attach reproducible evidence.
- Record actual resource use, failures, retries and unresolved risks.
- Stop at the authorization boundary; do not publish, merge, deploy, contact users/third parties, or move money.

### C. Outcome controller — proposed role: `task-outcome-controller`
Accountable for independent result tracking and closure; does not silently redo the executor's work.
- Track status transitions, deadlines, blocked dependencies and stale work orders.
- Verify that evidence matches each acceptance criterion.
- Compare estimated versus actual cost/credits and record variance; never infer savings without a baseline.
- Trigger a targeted independent QA/security review only when risk, materiality, or failure warrants it.
- Close only when all acceptance criteria are evidenced; otherwise return for a bounded correction or mark blocked/rejected.
- Produce one consolidated outcome record and update the portfolio log.

## 2. Specialist execution map

| Work category | Single accountable execution lead | Consult only when triggered |
|---|---|---|
| Lovable prompt review, duplicate prevention, credit estimate/reconciliation | `lovable-submission-quality-credit-efficiency-controller` | engineering, QA, capital-allocation-advisor, product-interface-visual-design-reviewer |
| Investment, spend, unit economics analysis | `capital-allocation-advisor` | customer-growth-advisor; risk-controls-agent |
| Product strategy, growth, retention analysis | `customer-growth-advisor` | customer-journey-research-agent; capital-allocation-advisor |
| Customer journey/research | `customer-journey-research-agent` | service-design-agent |
| Service design and handoffs | `service-design-agent` | customer-journey-research-agent |
| Internal control assessment | `internal-audit-grc-agent` | risk-controls-agent; targeted audit-quality review |
| Financial-statement audit procedures | `external-audit-assurance-agent` | risk-controls-agent; audit-quality-methodology-agent |
| UI/UX review | UX Designer for journey/IA/usability OR UI Designer for visual system/responsive/RTL-LTR | Product Interface & Visual Design Reviewer when a material design challenge is useful |
| Repository policy/skill validation | repository-maintenance lead (assign only if an existing configured agent is identified) | QA/security reviewer on failure or material policy change |

If no existing specialist is configured for a category, the dispatcher marks the work `UNASSIGNED`; it must not fabricate an agent identity or pretend a human/agent performed the work.

## 3. Risk and permission gates

### Green — eligible for bounded automation
- Internal research, summarization, classification and analysis.
- Draft documents, checklists, test plans, code suggestions and non-production artifacts.
- Read-only repository inspection and local/draft validation.
- Reversible documentation-only changes in an isolated branch/PR draft, when already authorized.

### Amber — pause the affected work order pending explicit approval
- Any spend or paid credits; any usage beyond an existing approved cap.
- Database/schema/migration/data changes; Auth, RLS, permission, secrets, keys, OAuth, integrations or webhook changes.
- Changes that could expose personal/customer data or affect production.
- Creating/deleting/disabling agents or materially changing a specialist's mandate.
- Merge, publish, deploy, release, production write, or public visibility/privacy change.
- Legal/tax/regulatory/contractual judgment.

### Red — never execute under this internal automation mandate
- External messages, outreach, social posts, customer/supplier contact.
- Payments, refunds, purchases, financial transfers or binding commitments.
- Publishing, merging, deployment or production activation.
- Any attempt to bypass limits, approvals, access controls or platform safeguards.

A guarded action pauses only that action. Unrelated Green work may continue if it has independent authorization and does not depend on the blocked action.

## 4. Work-order lifecycle

`PROPOSED -> VALIDATED -> QUEUED -> CLAIMED -> RUNNING -> EVIDENCE_READY -> VERIFYING -> CLOSED`

Alternative terminal/exception states: `BLOCKED`, `REJECTED`, `FAILED`, `CANCELLED`.

- Only the dispatcher creates/validates and routes the work order.
- Only one executor may hold an active claim for a given work order.
- A lease/claim must expire safely; expired work returns to queue only after checking whether the prior attempt completed.
- The outcome controller owns verification and closure.
- Reopen only for a new requirement, failed acceptance check, regression, or material new evidence. Do not rerun completed work merely to refresh status.

## 5. Reliability and cost controls

- Idempotency key: hash of project + normalized task + target artifact + approved scope/version.
- Duplicate key with a completed result: return the prior result; do not execute again.
- Duplicate key with a live claim: do not start a parallel copy.
- Retries: bounded, only for transient failures; exponential backoff with jitter; no retry for permission, validation, budget, or policy failures.
- Retry budget: maximum 2 automatic retries after the initial attempt; then `BLOCKED` for diagnosis.
- Every run records model/tool calls where available, credits/cost estimate, actual usage, duration, outcome and evidence links.
- Budget gate runs before any paid action. Unknown balance/cost means no paid request is sent.
- Prefer deterministic scripts and cached/reusable context for stable inputs; refresh context only when source/version changes.
- No new always-on polling loop. Use event-triggered execution where available; scheduled reconciliation should be low-frequency and bounded.

## 6. Required outcome record

Every work order must close with:
- `work_order_id`, project, request, scope and authorization reference.
- Dispatcher, one execution lead, outcome controller, and any specialists actually consulted.
- Risk tier, guarded-boundary checks and decision log.
- Artifact/commit/PR references and acceptance criteria with PASS/FAIL/NOT TESTED.
- Test evidence, timestamp, environment and limitations.
- Estimated cost, actual cost/credits, variance, or `UNAVAILABLE`.
- Retries, blockers, residual risks and next owner.
- Final status: `CLOSED` only when evidence supports acceptance.

## 7. Activation stages

1. **Design only:** approve this contract and identify which of the named roles are actually configured.
2. **Dry run:** dispatcher produces routing decisions and work orders without invoking executors or mutating systems.
3. **Sandbox pilot:** enable only read-only/internal draft tasks with synthetic or non-sensitive inputs.
4. **Bounded internal execution:** permit only Green tasks with least privilege, explicit resource ceilings, idempotency and outcome verification.
5. **Review:** compare duplicate rate, first-pass acceptance, retry rate, cost per accepted task, and escaped defects against a recorded baseline.

No stage automatically grants Amber or Red permissions. Moving between stages requires a recorded owner decision.
