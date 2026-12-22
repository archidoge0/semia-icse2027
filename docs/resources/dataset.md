# Dataset map

| Input | Count | Purpose |
| --- | ---: | --- |
| `scope/all_skills.scope` | 13,728 | Corpus inventory |
| `scope/vt_dataset.scope` | 10,853 | VirusTotal sampling frame |
| `scope/dev_dataset.scope` | 199 | Issue pool excluded from evaluation |
| `scope/dev_benign50.scope` | 50 | Comparison group excluded from evaluation |
| `scope/dev_146.scope` | 146 | Development and taxonomy study |
| `scope/vt_stratified_sample.scope` | 541 | Frozen evaluation |
| `scope/fact_fidelity_54.scope` | 54 | Saved fact and witness studies |
| `scope/ext_markets.scope` | 100 | Cross-ecosystem validation study |

## Current labels

Use the [unified annotation guide](../annotation-guide.md) for independent
reviews and adjudication across all datasets. Two authors independently
labeled the development, evaluation and external skills across all eleven
categories, resolving disagreements by joint adjudication.

Development and evaluation use the respective
`resources/sample_data/<scope>_labels_adjudicated.csv` files, paired with
the independent rater sheets `<scope>_labels_A.csv` and `<scope>_labels_B.csv`.
Read `final_labels` by skill ID. `NONE` means no positive category. An empty
cell is invalid. Each adjudicated sheet records the two independent judgments
in `labels_A` and `labels_B` and the final adjudicated decision in
`final_labels`. Line references in `evidence` point to the frozen Stage 1
documents (`stage1_SKILLS_INLINED.md`).

The 199 issue IDs form the sampling exclusion pool. The 146 development IDs
cover 96 selected issue cases and 50 benign comparison skills. Table I patterns
come from a separate annotation of 1,010 operations and are not used as the
development labels. See the [study index](../../output/README.md).

## Reproduction

The seeded sampler reads the recorded semantic-unit counts under
`output/stages/vt_dataset/`, draws 5% in each size stratum, then excludes
the issue pool and comparison group in sequence with within-stratum replacements.
Run `make build-vt-stratified-scope` to regenerate the scope.
Run `make verify-paper` for offline verification of saved studies and
disjoint development and evaluation IDs.

The label names are defined in `resources/malicious_labels.txt` and
`resources/vulnerable_labels.txt`. The 100-skill cross-ecosystem validation
study uses `output/ext_markets/labels/`.
