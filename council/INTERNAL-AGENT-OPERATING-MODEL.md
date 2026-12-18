# Internal Agent Dispatch, Execution and Outcome Ownership

Status: proposed contract; documentation only; not activated.
Scope: internal, non-production work that does not publish or communicate externally.

## Three accountable layers

### Dispatcher — proposed role: portfolio-task-dispatcher
- Intake and normalize requests into one work order with a unique ID and idempotency key.
- Classify project, task type, risk, reversibility, data sensitivity, dependencies, authorization and resource ceiling.
- Assign exactly one configured execution lead. If none exists, mark UNASSIGNED; never invent an agent.
- Consult specialists only when their input can materially change the result.
- Check for duplicate, active or completed work before dispatch.
- Reject or quarantine out-of-scope, ambiguous, duplicate, over-budget or guarded work.
- Cannot grant permissions, secrets, deployment access or external-action authority.

### Executor — one accountable specialist lead per work order
- Accept only validated scope and use least-privilege tools.
- Produce an internal draft/artifact in an isolated branch or sandbox.
- Run the acceptance checks and attach reproducible evidence.
- Record actual cost/credits, duration, retries, failures and residual risks.
- Stop before merge, publish, deploy, production write, external contact or money movement.

### Outcome controller — proposed role: task-outcome-controller
- Track lifecycle, deadlines, blocked dependencies and stale work.
- Independently verify evidence against every acceptance criterion.
- Compare estimate with measured actual cost; use UNAVAILABLE when unmeasured.
- Trigger targeted QA/security review only for material risk, failure or uncertainty.
- Close only when all mandatory criteria have evidence; otherwise return once for bounded correction or mark BLOCKED/FAILED.
- Produce one consolidated outcome record and portfolio-log update.

## Existing specialist routing map

| Task | One execution lead | Conditional consultation |
|---|---|---|
| Lovable prompt review, duplicate prevention, credit efficiency | lovable-submission-quality-credit-efficiency-controller | engineering, QA, capital-allocation-advisor, product-interface-visual-design-reviewer |
| Investment, spend, unit economics | capital-allocation-advisor | customer-growth-advisor; risk-controls-agent |
| Product strategy, growth, retention | customer-growth-advisor | customer-journey-research-agent; capital-allocation-advisor |
| Customer journey/research | customer-journey-research-agent | service-design-agent |
| Service design/handoffs | service-design-agent | customer-journey-research-agent |
| Internal control assessment | internal-audit-grc-agent | risk-controls-agent; targeted audit-quality review |
| Financial-statement audit procedures | external-audit-assurance-agent | risk-controls-agent; audit-quality-methodology-agent |
| UX / UI | UX Designer for journey/IA/usability OR UI Designer for visual system/responsive/RTL-LTR | Product Interface & Visual Design Reviewer when materially useful |
| Repository policy/skill validation | assign only to an identified, configured repository-maintenance lead | QA/security reviewer on failure or material policy change |

The roles portfolio-task-dispatcher and task-outcome-controller are proposed responsibilities, not claims that configured agents with these names already exist. The dispatcher must verify actual agent inventory before assignment.

## Risk and authorization boundaries

- GREEN: internal research, summarization, classification, analysis, draft documents, test plans, read-only inspection, and reversible documentation-only changes in isolated draft branches when covered by an existing mandate.
- AMBER: paid usage/spend; DB/schema/migrations/data; Auth/RLS/permissions; secrets/keys/OAuth/integrations/webhooks; personal/customer data; agent creation/deletion/disablement or material mandate change; merge/publish/deploy/release/production write; privacy/visibility changes; legal/tax/regulatory/contractual judgment. Pause the affected work order pending explicit approval.
- RED: external outreach/messages/posts/customer or supplier contact; payments/refunds/purchases/transfers/binding commitments; publishing/merging/deployment/production activation; bypassing platform limits, safeguards or approvals. Never execute under this internal mandate.

A blocked guarded action pauses only that action. Independent authorized GREEN work may continue.

## Lifecycle and reliability

PROPOSED -> VALIDATED -> QUEUED -> CLAIMED -> RUNNING -> EVIDENCE_READY -> VERIFYING -> CLOSED.
Exception states: BLOCKED, REJECTED, FAILED, CANCELLED.

- One active claim per work order; use an expiring lease and check prior completion before reclaim.
- Idempotency key covers project + normalized task + target artifact + approved scope/version.
- A completed duplicate returns the prior result; an active duplicate is not started.
- Maximum two automatic retries after the first attempt, only for transient failures, with exponential backoff and jitter. Never retry authorization, policy, budget or validation failures automatically.
- Budget gate before paid action. Unknown balance/cost means no paid request is sent.
- Prefer deterministic checks and cached context when source/version has not changed.
- No always-on polling loop; prefer event-driven execution and bounded low-frequency reconciliation.

## Required closure record

Work order ID; project; authorization reference; dispatcher; one executor; outcome controller; actual consultations and reasons; risk tier; deliverable/commit/PR; acceptance checks (PASS/FAIL/NOT TESTED) and evidence; estimate and actual cost or UNAVAILABLE; retries; blockers/residual risk; next owner; final state.

## Staged activation

1. Design approval and inventory actual configured agents.
2. Dry run: dispatcher routes and creates work orders but invokes no executor and mutates nothing.
3. Sandbox pilot: read-only/internal drafts using synthetic or non-sensitive data.
4. Bounded GREEN execution with least privilege, hard resource ceilings, idempotency and outcome verification.
5. Measure duplicate rate, first-pass acceptance, retry rate, escaped defects and cost per accepted task against a baseline.

No stage grants AMBER or RED permissions. Moving stages requires a recorded owner decision.
