# Automation Operating Standard for PIES

Status: design and governance standard. This document does not itself create a scheduler, queue, runtime, connector, or execution permission.

## 1. Architecture boundary

- PIES is the portfolio control plane and must own task state, event intake, routing, scheduling, idempotency, retries, monitoring, and audit history.
- Hub skills are advisory and remain Profile A (read-only). They may analyze, design, challenge, and prepare work-order proposals.
- A distinct PIES execution runtime or Profile B executor performs bounded internal actions only under an active work order.
- Never treat a Markdown skill, prompt, repository commit, or successful CI check as proof that runtime automation is deployed or active.
- Do not select n8n or another paid platform by default. Evaluate current PIES/Lovable/GitHub capabilities first. Any new subscription, paid API, or usage increase requires prior owner approval.

## 2. Event-to-completion lifecycle

1. **Receive:** accept a trusted internal event or approved schedule tick; record source, event ID and timestamp.
2. **Validate:** validate schema, project identity, authorization context, required fields and freshness. Reject malformed or unauthorized events without dispatch.
3. **Deduplicate:** derive a stable idempotency key from source + event ID + task family + project. Enforce uniqueness before dispatch.
4. **Create work order:** create an immutable work-order envelope containing objective, scope, exclusions, owner, executor, allowed resources, environment, tests, cost ceiling, expiry and recovery plan.
5. **Route:** select the smallest capable advisory/execution role set. Enforce project isolation and avoid duplicate responsibilities.
6. **Review:** invoke risk/control review for material automation risk and quality review for completion evidence. CEO/Council decision remains pending when owner approval is required.
7. **Execute:** only a separate Profile B executor may act, and only within the active work order. Advisory skills never receive write or execution tools.
8. **Verify:** compare actual outputs and test evidence with acceptance criteria; do not infer success from agent claims.
9. **Write back:** persist state, evidence references, duration, retries, usage/cost and next action.
10. **Close or recover:** close only as COMPLETED_VERIFIED; route exhausted or unrecoverable work to FAILED with a human-readable recovery packet.

## 3. Work-order state machine

Allowed states:
- PROPOSED
- PENDING_APPROVAL
- QUEUED
- RUNNING
- BLOCKED
- RETRY_WAIT
- COMPLETED_VERIFIED
- FAILED
- EXPIRED

Every transition must record timestamp, actor, reason and evidence reference. A task waiting for approval is BLOCKED or PENDING_APPROVAL; it must not be repeatedly dispatched. Only the owner may authorize actions behind owner-reserved approval gates.

## 4. Reliability and recovery

- Use at-least-once event delivery only when every side effect is idempotent or protected by a deduplication ledger.
- Retry only transient errors (timeouts, temporary rate limits, service unavailability). Never retry invalid inputs, permission denials, approval denials, security blocks, or permanent business-rule failures.
- Default retry policy: at most 3 attempts with exponential backoff and jitter, subject to a task-specific lower limit and total deadline. This is a design default, not permission to increase paid usage.
- Set explicit connect/read/overall timeouts and a maximum execution duration.
- After retry exhaustion, move to FAILED and create a recovery packet; do not loop indefinitely.
- Use per-work-order locks or leases to prevent concurrent duplicate execution. Expired leases must be recoverable without repeating completed side effects.
- Pause only the blocked task. Continue unrelated authorized work. Never stop, disable, delete, or materially suspend an agent without the owner's explicit approval.

## 5. Trigger and scheduling policy

- Prefer event-driven triggers (PR opened/updated, approved decision recorded, new authorized feedback row, task state changed) when the source provides reliable events.
- Use schedules only for genuinely periodic work such as daily council summaries or monthly control reviews.
- Every schedule must define timezone, frequency, execution window, overlap policy, missed-run behavior and expiry/review date.
- Use a distributed lock or unique run key to prevent overlapping scheduled executions.
- Avoid aggressive polling. Define polling interval and API budget only where events are unavailable.
- Scheduled jobs must be observable and must report skipped, delayed, blocked and failed runs.

## 6. Permission and approval gates

- Profile A: read-only advisors; allowed tools remain Read, Grep, Glob.
- Profile B: separate bounded internal executor; explicit repository/project/path/tool/environment allow-list and zero incremental spend by default.
- Profile C: owner approval for production deployment/data changes, external communication, publishing, purchases/subscriptions/paid usage increases, new integrations/OAuth scopes, secret access or rotation, money movement, destructive deletion, and work outside the active order.
- Profile D: only owner may change portfolio budget ceiling, governance root policy, owner privileges, or stop/disable/delete/materially suspend an agent.
- A retry, alternate agent, or fallback route must never bypass an approval gate.
- Keep Loqta and all other project data isolated unless the owner explicitly authorizes a documented cross-project use.

## 7. Monitoring and audit trail

For each run record:
- work-order ID, idempotency key, project and source event;
- agent/executor identity and permission profile;
- trigger, start/end timestamps, state transitions and duration;
- tool/action summary and changed resource references;
- acceptance tests, evidence links and verification outcome;
- error class, retry count, recovery action and escalation;
- approval state and approver reference;
- usage and incremental cost.

Redact secrets and unnecessary personal/customer data. Monitor queue age, stuck RUNNING leases, retry exhaustion, failure rate, duplicate suppression, approval backlog, runtime latency and cost.

## 8. Cost and portfolio limits

- Portfolio ceiling remains USD 200/month.
- Default incremental spend per work order is USD 0.
- Stop dispatching new optional work before exceeding a budget ceiling; do not silently disable existing agents or paid services.
- Any paid provider, subscription, API increase, hosting change or budget-ceiling adjustment requires explicit owner approval.
- Prefer low-frequency, event-driven, bounded workflows over always-on agents.

## 9. Minimum acceptance suite

Before enabling a workflow in a live environment, demonstrate in a non-production test:
1. valid event completes and records evidence;
2. malformed or unauthorized event is rejected;
3. duplicate event produces no duplicate side effect;
4. transient failure retries within the limit and then recovers or fails visibly;
5. permanent failure is not retried;
6. approval denial remains blocked through retry and fallback;
7. cross-project access is denied by default;
8. executor cannot exceed work-order tool/path/environment scope;
9. audit record contains required fields with sensitive data redacted;
10. cost remains within the approved ceiling.

A passing design review or repository validator does not substitute for these runtime tests.

## 10. Ownership

- CEO/Chief of Staff advisory role: decision framing, routing proposal, priority, work-order draft and escalation.
- Risk & Controls: automation risk assessment, control design, segregation of duties and residual risk.
- Audit Quality & Methodology: independent evidence and acceptance-gate review.
- PIES runtime: actual queue, scheduler, state machine, locks, retries, monitoring, permissions and audit records.
- Profile B executor: bounded implementation under active work order.
- Owner: reserved approvals and agent continuity decisions.
