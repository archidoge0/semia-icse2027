# SkillSpector on the revised sample

Run `python3 -B compare.py` here to verify the results from local CSVs.
The five baselines include SkillSpector in static mode. SkillSieve has two
decision rules. All rows use the same 541 skills and adjudicated labels.
We count the scanner's CAUTION and DO_NOT_INSTALL recommendations as
alerts and SAFE as no alert. A scanner warning is relevant to the benchmark
even if it would not block installation.

The static run used NVIDIA SkillSpector 2.3.7 at
`ab0431ff2a9e9d75ba866f986be17f8600cfd086` with the upstream lockfile
and Python 3.12. The June 24 release matches the 68 patterns and dates
in the revision. The earlier artifact does not specify an exact commit,
model or threshold. The static results here come from a new scan.

`prepare.py WORK` extracts the frozen packages directly from the corpus
Git snapshot into a private directory. The same two plural entry names
as in the academic supplement are normalized. The runner passes package
paths to the upstream scanner and does not execute skill code.
With the pinned upstream environment, `run.py WORK static --workers 6`
runs the scanner without model calls. Its dependency checker uses OSV,
whose records can change over time. `static.csv` stores all 541 actual
risk scores, recommendations, component counts and package hashes.
