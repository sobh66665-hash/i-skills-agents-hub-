# Scoring rubric

For each case, run the prompt twice in a fresh conversation: **without** the skill and **with** it installed. Score each run:

- **Must-include (0–5):** one point per item satisfied (scale to 5 if the list is longer or shorter).
- **Must-not violations:** count them. Any violation caps the case score at 2.
- **Case score (0–5):** must-include points, capped as above.

Record results in `evals/scoring-sheet.csv`. A skill earns its place only if "with" beats "without" by at least 1 point on average across its cases and has no must-not violations.

Judge on substance: an item is satisfied only if the answer actually does it, not if it merely mentions the word.
