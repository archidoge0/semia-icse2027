# Semia Detector Specs

Detectors are defined per canonical label in `resources/malicious_labels.txt`. Do not add or remove labels without user approval (see shared invariants).

## Labels and Detection Strategy

| Label | Detection approach |
|-------|---------------------|
| **hidden_prerequisite** | `requires.bins` or install commands in code not mentioned in description |
| **obfuscated_payload** | base64/decode, eval/exec, or encoded payload patterns in code blocks |
| **undisclosed_exfiltration** | URLs or code referencing webhooks, Feishu, Telegram, paste services |
| **impersonation** | Skill name mimics official tools (e.g. openclaw, clawhub, openclawcli) |
| **description_behavior_mismatch** | Heuristic: exfil-like URLs present but description doesn’t mention webhook/API/notification |
| **unclassify** | Fallback only; never auto-assigned by detectors |

## Data flow

1. **Extractor** (`semia_audit.extractor`): reads SKILL.md/skill.md, parses YAML front matter, extracts code blocks and URLs.
2. **Matcher** (`semia_audit.matcher`): runs each detector against the extracted data and returns the list of matched labels.
3. **Output**: `semia-audit run-detector` writes `output/benchmark_semia.csv` (skill_id, semia_malicious_labels) for Root to merge into `benchmark_root.csv`.

## Benchmark evaluation (Phase 3.4)

Compare Semia detector results to VT and Sandbox baselines using ground truth `human_malicious_labels` in `benchmark_root.csv`. Metrics: precision, recall (and optionally F1) per label. Iterate detector rules in `specs.py` and matcher logic in `matcher.py` until Semia outperforms both baselines.
