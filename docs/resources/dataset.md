# Dataset Snapshot

This page records the current checked-in dataset snapshot in this workspace.

All counts below are derived directly from the local files in this checkout.
If you regenerate scopes or benchmarks, this page may need to change as well.

## Inventory

| Path | Role |
| --- | --- |
| `resources/skills/skills/` | Local skill corpus |
| `resources/clawhub-issues-classified-2026_02_26.csv` | Classified issue snapshot |
| `scope/all_skills.scope` | Full local skill inventory |
| `scope/github_issues.scope` | Skills currently included in the GitHub-issues scope |
| `scope/dev_dataset.scope` | Current development dataset |
| `scope/dev_mini_dataset.scope` | Current mini development dataset |
| `output/benchmark_vts.csv` | VirusTotal-derived benchmark snapshot |
| `output/benchmark_github_issues.csv` | GitHub-issue-derived benchmark snapshot |

## Current counts

| Artifact | Count | Notes |
| --- | --- | --- |
| `scope/all_skills.scope` | `13,728` | Total skills in the local corpus |
| `resources/clawhub-issues-classified-2026_02_26.csv` | `535` | Total classified issue rows |
| `scope/github_issues.scope` | `24` | Current GitHub-issues scope size |
| `scope/dev_dataset.scope` | `50` | Current development dataset size |
| `scope/dev_mini_dataset.scope` | `10` | Current mini development dataset size |
| `output/benchmark_vts.csv` | `10,853` | Rows in the current VT benchmark snapshot |
| `output/benchmark_github_issues.csv` | `26` | Rows in the current GitHub-issue benchmark snapshot |

## Scope / benchmark mismatch note

The current local snapshot has a small mismatch between:

- `scope/github_issues.scope` with 24 skill ids
- `output/benchmark_github_issues.csv` with 26 rows

At the moment, the benchmark file contains two skill ids that are not present
in the current scope file:

- `yusong-7456/deploydevnlu`
- `zadahmed/nervepay-identity`

So treat the scope files and benchmark CSVs as related snapshots, not as a
guaranteed one-to-one view.

## Canonical labels

`resources/malicious_labels.txt` currently contains 6 entries:

- `shadow_credentials`
- `dangerous_execution_primitives`
- `hardcoded_c2_communication`
- `obfuscation`
- `dormant_malicious_payload`
- `unclassify`

`resources/vulnerable_labels.txt` currently contains 6 labels:

- `ungated_irreversible_operation`
- `sensitive_local_resource_overreach`
- `unsanitized_context_ingestion`
- `implicit_egress_channels`
- `behavior_claim_contradiction`
- `unverifiable_dependency_source`

Important note:

- `unclassify` is part of the benchmark taxonomy
- it is not emitted by `stage3_labels.csv`

## Practical reading guide

If you are trying to understand the current local dataset quickly:

- start with `scope/dev_mini_dataset.scope` for a small reproducible slice
- use `output/stages/dev_mini_dataset/` for current generated artifacts
- use `output/benchmark_github_issues.csv` and `output/benchmark_vts.csv` as
  baseline comparison tables

If those files are regenerated, this page should be updated from the local
counts again instead of copying historical numbers forward.
