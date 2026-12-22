# Witness rating guide

`cases.md` lists 92 witnesses: one per (skill, detector) pair that SEMIA reported
on the 54 fidelity-audit skills. Rate all 92 cases. Each case shows the derivation tree Soufflé's
provenance returns for the finding and the source lines its positive leaves cite.
Open the linked source file when the cited lines are not enough.

Rate each case in your own sheet (`ratings_A.csv` or `ratings_B.csv`) without
consulting the other rater or any ground-truth label.

| Column | Values | Question |
|---|---|---|
| `explains_risk` | yes / partial / no | Do the tree and cited lines show why this detector's risk applies to this skill? *partial*: the reasoning is right but a needed fact is missing or vague. |
| `localizes_source` | yes / no | Do the cited lines include the line(s) where the problem actually is? |
| `actionable_1to5` | 1–5 | From the witness alone, how easily can you decide whether to fix or dismiss this finding? 5 = immediately. |
| `note` | free text | Optional; required when `explains_risk` is *no*. |

Rate the witness, not the skill: a witness can explain a finding you consider a
false positive (then `explains_risk` is about whether it shows the detector's
reasoning, and `note` can say you would dismiss it).

When both sheets are filled, run:

```bash
python3 scripts/aggregate/witness_eval_score.py
```
