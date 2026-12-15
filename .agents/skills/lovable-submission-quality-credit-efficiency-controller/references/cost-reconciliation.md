# Lovable pre-send forecast and post-run cost reconciliation

For each request, record before submission:
- `expected_cost_credits`: numeric only when supported by comparable measured tasks from the same project and similar scope; otherwise `UNAVAILABLE`.
- `expected_range_low/high` and `confidence`: only when evidence supports them; never invent values.
- `credit_intensity`: Low / Medium / High.
- `user_cap_credits`: separate field; a cap is not an estimate.
- `forecast_basis`: comparable task IDs, project, scope fingerprint, timestamp, and uncertainty drivers.

After completion:
- Record the Lovable completion-message cost, structured `cost_credits`, and project usage delta as separate source observations.
- Mark each `ACTUAL-REPORTED` until reconciled. Conflicting sources must remain visible; do not average or silently select one.
- Mark reconciled actual `UNRESOLVED` if sources disagree or the measurement window is unclear.
- Calculate variance and deviation only when both a supported pre-send estimate and reconciled actual exist. Otherwise use `NOT CALCULABLE`.
- Keep per-task actual separate from cumulative daily workspace usage.

## Reference case: Khidma, 2026-12-13
- Cap: 1.00 Credit (not an estimate).
- Pre-send estimate: UNAVAILABLE / not recorded.
- Completion message: 0.90 Credits (ACTUAL-REPORTED).
- Structured `cost_credits`: 1.00 Credit (ACTUAL-REPORTED).
- Reconciled actual: UNRESOLVED (reported range 0.90–1.00).
- Cap compliance: PASS; forecast variance: NOT CALCULABLE.
- Tests: 45/45 passed; typecheck and build clean; browser test not performed.
- Commit: `6c339e99b73f6599213b8a88b4516eda60d0ead4`.

Never claim the controller independently ran when its rubric was applied retrospectively by the execution operator.
