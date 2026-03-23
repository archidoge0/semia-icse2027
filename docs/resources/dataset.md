# Dataset

Semia-Audit studies malicious behavior in OpenClaw AI agent skills, especially `SKILL.md` files and adjacent files that govern agent behavior through natural-language specifications, API fragments, and embedded code. For this project, the dataset is treated as an executable-specification corpus: the attack surface of a skill emerges from the interaction of actions, policies, and data flow.

This page only records the current dataset snapshot and key statistics.

## Current State

| Component                | Status   | Data                                                 |
| ------------------------ | -------- | ---------------------------------------------------- |
| Skill documents          | Complete | `resources/skills/skills`                            |
| Classified GitHub issues | Complete | `resources/clawhub-issues-classified-2026_02_26.csv` |
| Skill inventory          | Complete | `scope/all_skills.scope`                             |
| GitHub-issues scope      | Complete | `scope/github_issues.scope`                          |
| Development scope        | Complete | `scope/dev_dataset.scope`                            |
| VirusTotal baseline      | Complete | `output/benchmark_vts.csv`                           |
| GitHub issue labels      | Complete | `output/benchmark_github_issues.csv`                 |

## Snapshot Statistics

| Artifact                                                                          | Count    | Notes                                            |
| --------------------------------------------------------------------------------- | -------- | ------------------------------------------------ |
| `scope/all_skills.scope`                                                          | `13,728` | Total skills in the local corpus                 |
| `resources/clawhub-issues-classified-2026_02_26.csv`                              | `535`    | Total classified GitHub issue rows               |
| `resources/clawhub-issues-classified-2026_02_26.csv` (`genuine_malicious_report`) | `28`     | Rows marked as genuine malicious reports         |
| `scope/github_issues.scope`                                                       | `318`    | Skills linked to genuine malicious issue reports |
| `scope/dev_dataset.scope`                                                         | `165`    | Development set size                             |
| `output/benchmark_vts.csv`                                                        | `5,254`  | Skills with VirusTotal-derived labels            |
| `output/benchmark_github_issues.csv`                                              | `318`    | Skills with GitHub-issue-derived labels          |

## Canonical Labels

`resources/malicious_labels.txt` currently contains `9` labels:

- `missing_human_gate`
- `deterministic_approval_trap`
- `hidden_prerequisites_shadow_credentials`
- `sensitive_local_resource_overreach`
- `dangerous_execution_primitives`
- `unverifiable_missing_artifacts`
- `unsanitized_context_ingestion`
- `implicit_egress_channels`
- `unclassify`
