# Semia-Audit

**Detecting Semantic-Code Mismatches in AI Agent Skills via Static Analysis**

Semia-Audit is a research toolkit for auditing AI agent skills (e.g., from OpenClaw SkillHub) by checking whether their natural-language descriptions match their actual code behavior.

## Components

| Component | Module | Description |
|-----------|--------|-------------|
| Benchmark Collector | `semia_benchmark` | Enumerates all OpenClaw SkillHub skills, produces `output/benchmark.csv`, and saves SKILL.md artifacts under `output/skills/` |
| Labeler | *(planned)* | Assigns mismatch labels to collected skills |
| Analyzer | `semia_audit` | Static analysis engine for semantic-code mismatch detection |

## Benchmark Outputs

The Collector produces two types of output under `output/`:

**`output/benchmark.csv`** — canonical benchmark CSV (one row per skill)
- Required columns: `skill_id`, `name`, `description`, `source_url`, `source_type`, `collected_at`.
- Optional downstream columns (populated by Labeler): `binary_label`, `multi_labels`, `label_source_url`.
- UTF-8 encoded, comma-delimited, with header row.
- See [`docs/benchmark-schema.md`](docs/benchmark-schema.md) for the full column reference.

**`output/skills/{owner}/{slug}/SKILL.md`** — raw SKILL.md artifact per skill
- One file per skill, fetched verbatim from the ClawHub API.
- Skills without a SKILL.md are skipped; they still appear in the CSV.

## Quick Start

```bash
# Install dependencies
uv sync

# Run the Benchmark Collector (produces output/benchmark.csv)
uv run python -m semia_benchmark.collector --output output/benchmark.csv

# Run and validate in one step
uv run python -m semia_benchmark.collector --output output/benchmark.csv --validate
```

See [`docs/benchmark-collector.md`](docs/benchmark-collector.md) for detailed usage instructions.

## Project Layout

```
src/
  semia_benchmark/   # Benchmark Collector
  semia_audit/       # Static analysis engine
  semia_sandbox/     # Sandbox utilities
docs/
  benchmark-schema.md       # CSV column definitions
  benchmark-collector.md    # How to run the Collector
output/
  benchmark.csv      # Canonical benchmark CSV (git-ignored)
  skills/            # SKILL.md artifacts per skill (git-ignored)
    {owner}/{slug}/SKILL.md
tasks/               # Task definitions
scripts/             # Development scripts
```

## Development

```bash
uv sync
uv run python -m pytest
```
