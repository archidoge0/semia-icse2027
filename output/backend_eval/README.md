# Main benchmark evaluation (`output/backend_eval/`)

The main evaluation uses the same 541 stratified skills for every system.
The 146-skill development set is disjoint. All five LLM backends (`opus46/`,
`sonnet/`, `gpt54/`, `gpt53/`, `dpsk/`), baseline comparisons (`baselines/`),
and direct LLM-as-judge runs (`direct_judge/`) are archived here.

| Paper | Result | Population |
| --- | --- | --- |
| Table I | [Taxonomy](../taxonomy/dev_146_table_i_labels.csv) | 146 development skills |
| Figure 8 | [Five baselines](baselines/skillspector/metrics.csv) | 541 skills |
| Table II | [Per-category detection](opus46/metrics.csv) | 416 positive skill–category pairs |
| RQ1 and RQ2 | [Detector contributions](detector_groups.csv) | 541 skills |
| Figure 9 | [Direct judgment, single pass and CGRS](direct_judge/metrics.csv) | 541 skills |
| Figure 10 | [Five backends](figure10.csv) | 541 skills |
| Figures 9–10 and RQ4 | [Supplementary studies](../README.md) | 54 audited skills, 92 witnesses and 100 external skills |

## Reference and scoring

Two authors independently annotated each skill and category. A final
adjudication resolved disagreements, and all systems use the same
[adjudicated labels](../../resources/sample_data/vt_stratified_sample_labels_adjudicated.csv).
The `final` columns refer to these adjudicated labels.

A skill is positive if any category is positive. Missing or inconclusive
results contribute no alerts. The [unavailable records](unavailable.csv)
distinguish the three failed backend requests from actual negative decisions.
Mean distance uses valid SDL programs. Figure 10 plots the 541-skill detection
F1, mean semantic distance, prompt-cached API cost per skill (`cost_usd`), and
synthesis latency (`seconds`, including logged retries and excluding scheduler
waits) alongside the 54-skill fact audit.

## Offline checks

From the repository root, `make verify-paper` checks all saved results using
only the Python standard library. You can also verify an individual backend's
candidate digests directly via `python3 -B output/backend_eval/unpack.py output/backend_eval/opus46`.
The [baseline notes](baselines/README.md) and [direct judge notes](direct_judge/README.md)
describe the individual decision rules. Single-pass SDL uses only a valid first response.

For optional detector replay with Soufflé installed, run
`python3 -B output/backend_eval/replay.py` in the project environment.
This replays selected SDL programs and finding tuples for all five backends.
`components.py` rebuilds the first-response comparison from cached SDL.
Neither operation contacts a model.
