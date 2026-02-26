# Semia-Audit

**Detecting Semantic-Code Mismatches in AI Agent Skills via Static Analysis**

Semia-Audit is a research toolkit for auditing AI agent skills (e.g., from OpenClaw SkillHub) by checking whether their natural-language descriptions match their actual code behavior.

## Components

| Component | Module | Description |
|-----------|--------|-------------|
| Benchmark Collector | `semia_benchmark` | Enumerates all OpenClaw SkillHub skills and produces `output/benchmark.csv` |
| Labeler | *(planned)* | Assigns mismatch labels to collected skills |
| Analyzer | `semia_audit` | Static analysis engine for semantic-code mismatch detection |

## Benchmark CSV

The Collector produces a canonical CSV at **`output/benchmark.csv`**.

- One row per skill; columns defined in [`docs/benchmark-schema.md`](docs/benchmark-schema.md).
- Required columns: `skill_id`, `name`, `description`, `source_url`, `source_type`, `collected_at`.
- Optional downstream columns (populated by Labeler): `binary_label`, `multi_label`, `label_source_url`.
- UTF-8 encoded, comma-delimited, with header row.

See [`docs/benchmark-schema.md`](docs/benchmark-schema.md) for the full column reference and validation rules.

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
  benchmark.csv      # Canonical output (git-ignored)
tasks/               # Task definitions
scripts/             # Development scripts
```

## Development

```bash
uv sync
uv run python -m pytest
```
