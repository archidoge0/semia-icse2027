# Skill-level comparisons

Figure 8 uses [the five-baseline comparison](skillspector/metrics.csv) on 541 skills.
Run `python3 -B supplement13/rescore.py` and then `python3 -B skillspector/compare.py`
to verify the results offline. SkillSpector uses static analysis. SkillSieve has
two decision rules. The comparison includes the 13 additional SkillScan and
SkillSieve results and counts ClawScan's 15 HTTP 404 responses as no alert.
The archived matrix below preserves all missing observations for comparison.

## Source data

`predictions.csv` contains the original join by skill ID and document hash.
The supplemental verdicts supply the remaining 13 academic decisions.
`supplement13/predictions.csv` is the completed matrix. Entries from
ClawScan HTTP 404 responses have a dedicated indicator. SkillScan counts
vulnerable and static-preserved verdicts as alerts. SkillSieve uses its
first-layer escalation in the plot and the final verdict in the caption.
VirusTotal uses `is_malicious`. SkillSpector uses CAUTION or DO_NOT_INSTALL.
The historical direct judgment column supplies 530 observations to Figure 9.
The final 11 are archived in [the direct comparison](../direct_judge/README.md).
