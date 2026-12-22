# Baseline results on 541 skills

The [five-baseline comparison](../skillspector/metrics.csv) adds SkillSpector
to the `full` rows of `metrics.csv`. All methods use the
same 541 skills and 233 adjudicated positives. SkillSieve has two decision
rules. SkillScan's 15 uncertain verdicts count as no alert.

ClawScan returned 526 verdicts. The 15 other lookups returned HTTP 404
(`Skill not found`), as recorded in `resources/clawhub_scan_results/`.
We count each as no alert for scoring. The seven risky skills therefore
contribute seven false negatives and the eight clean skills contribute
eight true negatives. `clawscan_404.csv` lists the affected IDs and
`clawscan_http404` identifies them in the scored matrix. The archived
matrix retains the missing values.

Run `python3 -B rescore.py` here to verify the three output tables offline.
The optional `--write` regenerates them inside this directory only. The
parent matrix and scoring code remain unchanged.

The original matrix has 528 paired academic predictions. We ran both
baselines on exactly the 13 missing packages from the skills snapshot
`241aa475cee47ccb1b07d12557d40736cdc6f88d`. Eleven are replacements.
Two existing packages had plural entry filenames. For those two only,
the temporary copy used the singular SKILL.md name with identical bytes.
The entry names and hashes appear in `verdicts.csv`. No reference labels
or SEMIA decisions were provided to the scanners.

The same project runners and configuration as the archived
results were used. SkillScan used the project's hybrid reconstruction
with one Opus 4.6 review per package and no input
truncation. SkillSieve used the heuristic threshold
0.3 for layer 1. Three packages reached layer 2, with four Opus 4.6 calls
each. None reached layer 3. All 25 API requests completed with end_turn.
The runner summaries and raw judgments matched on every new row.
