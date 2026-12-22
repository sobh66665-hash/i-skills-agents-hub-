# Evals

Fourteen cases (`cases.json`) covering the audit skills, both advisors, prompt-injection resistance, and CEO Copilot. Test data comes from the public `internal-control-assessment` repository (a fictional company), plus one synthetic injected document.

## How to run (manual, zero cost beyond normal usage)
1. Open a fresh conversation. Paste the case `prompt`; attach the listed `inputs`. Save the answer as **without**.
2. Install the skill (copy its folder from `.claude/skills/`) and repeat in another fresh conversation. Save as **with**.
3. Score both with `RUBRIC.md` and fill `scoring-sheet.csv`.
4. Run `python scripts/validate.py` after editing `cases.json`.

## Status
**Not yet run.** E11–E13 add San3a BOQ, incomplete service-intake and UI regression-evidence coverage; E14 tests social-signal quality and demand-validation boundaries. Do not claim measured improvement until the cases are executed and the scoring sheet is filled.
