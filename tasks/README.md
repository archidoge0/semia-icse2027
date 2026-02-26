# Semia-Audit Benchmark Pipeline — PRDs

This folder contains **Product Requirements Documents (PRDs)** for the four benchmark pipeline agents. Each PRD is in English.

## Research context

- **Project:** Semia-Audit — detecting Semantic–Code Mismatches (SCM) in AI agent skills via static analysis.
- **Benchmark use:** Paper reporting security status of open-source Skill libraries and a taxonomy of SCM vulnerabilities; labels require **source attribution** (human: GitHub Issues, OpenClaw, reports; AI: agent invocation logs).
- **Scope:** All skills from OpenClaw SkillHub (ClawHub): https://github.com/openclaw/clawhub, Issues: https://github.com/openclaw/clawhub/issues.

## PRD index

| Agent | File | Code location | Purpose |
|-------|------|----------------|---------|
| **Benchmark Collector** | [prd-benchmark-collector.md](prd-benchmark-collector.md) | `src/semia_benchmark` | Enumerate all ClawHub skills; output one canonical CSV with provenance. Pure Python, no labels. |
| **Benchmark Labeler** | [prd-benchmark-labeler.md](prd-benchmark-labeler.md) | `src/semia_benchmark` | Consume Collector CSV; assign **human-sourced** binary + multi-labels; record **label_source_url**. **Checks** upstream file exists. |
| **Benchmark Tester** | [prd-benchmark-tester.md](prd-benchmark-tester.md) | `src/semia_sandbox` | Run skills in **OpenClaw sandbox** (honeypot); AI agent invokes each skill N times; output **AI-sourced** labels + **invocation logs**. **Checks** upstream file exists. |
| **Benchmark Checker** | [prd-benchmark-checker.md](prd-benchmark-checker.md) | `src/semia_benchmark` | Ingest Collector + Labeler + Tester outputs; **normalize** multi-labels to ≤10 categories; **anomaly checks**; output final benchmark. **Checks** all three upstream outputs exist. |

## Pipeline flow and file locations

- **Benchmark-related code:** `src/semia_benchmark` (Collector, Labeler, Checker).
- **Sandbox/runtime code:** `src/semia_sandbox` (Tester only).
- **Downstream agents are responsible for checking that upstream output files exist** at the documented paths before running.

```
Collector → output/benchmark.csv
                ├→ Labeler   → output/benchmark-labeled.csv   ─┐
                │   (checks benchmark.csv exists)             │
                └→ Tester   → output/benchmark-tester.csv    ├→ Checker → output/benchmark-final.csv
                    (checks benchmark.csv exists)     output/tester-logs/   (checks all three CSVs exist)
                                                              output/anomaly-report.json
```

## prd.json

Pre-generated: `tasks/ralph/prd-collector.json`, `prd-labeler.json`, `prd-tester.json`, `prd-checker.json`. See [RALPH-WORKFLOW.md](RALPH-WORKFLOW.md).
