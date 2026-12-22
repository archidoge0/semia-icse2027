# Saved evaluation artifacts

The [main 541-skill evaluation](backend_eval/README.md) archives predictions,
SDL candidates, and witnesses across all five LLM backends and five baselines.
Table I and the supplementary studies below use their own recorded inputs.

## Verify saved results

Run `make verify-paper` (or `python3 -B scripts/paper/verify_saved.py`) from the
repository root. This checks all scopes and adjudicated label IDs, reproduces the
Table I pattern matches and evidence, recomputes the 54-skill fact audit in a
temporary directory, and scores the 92-witness and 100-skill cross-ecosystem
studies using only the Python standard library (no model or solver calls).

## Taxonomy study (`output/taxonomy/`)

- `python3 scripts/paper/score_taxonomy.py` applies the 38-property category
  definitions to `output/taxonomy/actions.csv` (1,010 operations across 143 of
  the 146 development skills).
- `python3 scripts/taxonomy/derive_dev_labels.py` regenerates
  `dev_146_table_i_labels.csv` and `dev_146_table_i_evidence.csv` under
  `output/taxonomy/`. These descriptive pattern matches for Section III are
  kept separate from the independent annotation pipeline.

## Independent development labels

Use `scope/dev_146.scope` and `resources/sample_data/dev_146_labels_adjudicated.csv`
for development. Two authors independently annotated all 146 source documents
under the annotation guide without access to study groups, derived matches,
predictions, or the other rater's sheet. Source lines refer to the frozen inlined
documents under `output/stages/dev_146/<owner>__<slug>/stage1_SKILLS_INLINED.md`.

Run `python3 scripts/labeling/resolve_dev.py` to validate the independent sheets
and rebuild the adjudicated CSV from the final labels.

## Supplementary study archives

| Study | Saved inputs | Offline verification |
| --- | --- | --- |
| 54-skill fact audit | `output/fact_fidelity/fidelity-54/` | `python3 scripts/aggregate/fidelity_54_score.py` regenerates `metrics.csv` and `table.md` |
| 92 witness ratings | `output/witness_eval/` | `python3 scripts/aggregate/witness_eval_score.py` |
| 100 external skills | `output/ext_markets/labels/` and `output/ext_markets/ext_markets/` | `python3 scripts/paper/score_external.py` checks `output/ext_markets/external_metrics.csv` |
