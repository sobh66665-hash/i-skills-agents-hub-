# Marketing, Product Design & User Journey Playbook

## Marketing operating principles
1. Start with a defined segment, problem, and measurable behavior—not a campaign idea.
2. Distinguish awareness, acquisition, activation, retention, referral, and revenue.
3. Validate channel economics with small experiments before scaling.
4. Use truthful claims, clear pricing, consent-based communication, and compliant data handling.
5. Track source, campaign, cohort, conversion, and cost. No fabricated reach, leads, or attribution.
6. Do not contact prospects or publish campaigns without CEO approval.

## Experiment card
- Hypothesis:
- Segment:
- Problem / desired behavior:
- Channel:
- Message / offer:
- Sample and duration:
- Success threshold:
- Budget (default zero unless approved):
- Guardrails:
- Result and evidence:
- Decision: stop / iterate / scale.

## Light-first design system
Shared foundations, separate brand identities:
- Page background: warm off-white (#F8FAFC or #FAFAF7).
- Surfaces: white (#FFFFFF).
- Main text: deep ink (#172033).
- Secondary text: slate (#64748B).
- Borders: soft neutral (#E2E8F0).
- One primary brand accent per project; semantic colors only for success, warning, and error.
- Avoid pale text on pale backgrounds, excessive gradients, and decorative card overload.
- Meet WCAG AA contrast targets: 4.5:1 for normal text and 3:1 for large text and key UI components.
- Mobile-first responsive layouts, visible keyboard focus, accessible labels, clear empty/loading/error/success states.
- Arabic RTL and English LTR must be tested as real layouts, not just translated strings.
- Preserve brand distinction; do not force every project to use the same accent color.

## Journey design method
For each role, map: trigger → goal → steps → information needed → decision → confirmation → failure recovery → support → repeat use.
Measure time-to-first-value, abandonment at each step, task success, error rate, and support demand.

## Role journey prompts
- Loqta customer: discover → filter → inspect price/quantity/allergens/collection window → order → pay or COD if supported → pickup verification → feedback/support.
- Loqta seller: verify → branch profile → create surplus offer with photo, quantity, discount, allergens and collection deadline → accept/prepare → hand over → reconcile/report.
- Loqta ambassador: enroll → assigned area → referral link/code → track verified conversion → commission statement.
- Khidma requester/provider: profile and verification → request/proposal → agree scope → milestones → delivery/acceptance → review or dispute.
- Khidma project seller/buyer: listing and due diligence → inquiry → proposal and negotiation → agreed milestones → close; payments/escrow only if legally and technically verified.
- CFO client/accountant/reviewer: business setup → upload/connect supported source → mapping and validation → analysis → review/approval → export and action tracking.

## Evidence before redesign
Inspect current routes, screens, real role permissions, mobile states, and existing design tokens before proposing code changes. Do not assume a feature exists because a journey describes it.
