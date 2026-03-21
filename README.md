# Semia-Audit

Semia-Audit studies malicious behavior in AI agent skills with two complementary approaches:

- **Static analysis** via the `semia-audit` pipeline
- **Agent-native fuzzing** via the OpenClaw sandbox and honeypot workflow

## Repository layout

| Path                 | Purpose                                                                                       |
| -------------------- | --------------------------------------------------------------------------------------------- |
| `output/`            | Generated artifacts: benchmark CSVs, sandbox exports, comparison outputs, and stage outputs   |
| `resources/`         | Input assets and snapshots: crawled HTML, fetched issue JSON, skills corpus, canonical labels |
| `scope/`             | Scope files listing `owner/slug` skill IDs for evaluation or sampling                         |
| `scripts/resources/` | Data collection and inventory scripts                                                         |
| `scripts/scope/`     | Scope-generation scripts                                                                      |
| `scripts/labeling/`  | Label generation scripts for VT and GitHub issues                                             |
| `scripts/sandbox/`   | Honeypot runner and sandbox log processing/export scripts                                     |
| `scripts/aggregate/` | Final benchmark aggregation and comparison scripts                                            |
| `src/semia_sandbox/` | Sandbox client/orchestration code and `honeypot/SKILL.md`                                     |
| `src/semia_audit/`   | Static-analysis implementation                                                                |
| `Makefile`           | Main entrypoint for common workflows                                                          |

## Setup

### Install dependencies

This repo uses [uv](https://docs.astral.sh/uv/):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
cd /path/to/semia-audit
uv sync
```

All Python commands are expected to run through `uv run`.

### Configure sandbox

OpenClaw runs in Docker. You do not need a separate local OpenClaw install.

1. Copy the env file:

```bash
cp .env.example .env
```

2. Set at least:

- `OPENCLAW_GATEWAY_TOKEN`
- `OPENCLAW_CONFIG_DIR`
- `OPENCLAW_WORKSPACE_DIR`
- LLM credentials such as `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` when needed

3. Start and validate the sandbox:

```bash
make sandbox-start
make sandbox-validate
```

Useful sandbox commands:

```bash
make sandbox-status
make sandbox-stop
make sandbox-restart
```

## Common workflows

### Dataset preparation

```bash
make ensure-submodule
make build-all-skills-scope
make fetch-clawhub-htmls
make fetch-github-issues-content
make parse-clawhub-virustotal
make build-github-issues-scope
make build-pass-samples-scope
```

### Labeling

```bash
make label-virustotal
make label-github-issues
```

### Sandbox execution

```bash
make sandbox-runner
make sandbox-runner LIMIT=5 WORKERS=4 VERBOSE=1
make sandbox-clean-error-logs
make sandbox-export-csv-from-logs
```

### Static analysis

```bash
make audit-all
make audit-all SKILL=owner/slug
make audit-clawnads
```

### Aggregate outputs

```bash
make agg-benchmark-root
make agg-benchmark-github-issues-comp
```

## Makefile

Run:

```bash
make help
```

This prints all documented targets grouped by:

- dataset preparation
- labeling
- sandbox run + export
- static analysis
- aggregate

In normal use, you usually do **not** need to rerun every preparation or labeling target; they are mainly for rebuilding artifacts from scratch.
