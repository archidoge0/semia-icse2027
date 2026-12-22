# Figure 9

Run `python3 -B compare.py` in this directory to verify both CSVs offline.
The three rows use the same 541 IDs and adjudicated reference. No missing
direct judgments are imputed.

* Direct judgment uses the 530 overlapping binary predictions extracted
  from the archived `pipeline` column. For the other 11 skills,
  `supplement.jsonl` records the model, usage, hashes and all positive
  category keys. The inputs were the frozen Stage 1 documents. We used
  the direct-judgment system and user templates and label definitions, an
  owner__slug ID, the Anthropic Messages API, `claude-opus-4-6`, temperature
  zero, thinking disabled. No reference labels or SDL were provided.
  One invalid JSON response was retried once. The parser reads the whole
  JSON object, allowing code fences inside string values. All 11 accepted
  JSON objects contained all 11 Boolean judgments.
* Single-pass uses `opus_components.csv` column `single_pass`. Only
  the first model response is eligible, as in
  `scripts/ablation/prepare_iteration_detector_input.py`. The 125 invalid
  responses contribute no alerts. The repaired seed is a separate
  diagnostic and is excluded here.
* Full uses the same detectors on the selected CGRS programs. The
  54-skill fact audit in the lower panel uses its own fact-level reference.
