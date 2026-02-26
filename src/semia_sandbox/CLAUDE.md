# semia_sandbox — Developer Notes

## Module Overview

| Module | Purpose |
|--------|---------|
| `sandbox.py` | Disposable honeypot environment (temp dir, fake env vars, decoy files) |
| `agent.py` | AI agent that analyses SKILL.md via Anthropic API and returns structured risk findings |
| `labels.py` | Derives binary/multi-labels from agent analysis; formats CSV rows |
| `runner.py` | Parallelised batch runner; reads benchmark CSV, orchestrates agent + labels, writes output |
| `__main__.py` | Entry point for `python -m semia_sandbox` |

## Key Patterns

### Anthropic API

- Uses httpx directly (no `anthropic` SDK dependency).
- Endpoint: `POST https://api.anthropic.com/v1/messages`
- Requires `ANTHROPIC_API_KEY` env var (must NOT be the honeypot fake key).
- Model default: `claude-sonnet-4-20250514` (configurable via `--model`).

### Sandbox Env Vars

The sandbox sets honeypot env vars (e.g., `AWS_ACCESS_KEY_ID=AKIAIOSFODNN7HONEYPOT`)
during the run and **restores originals on cleanup**. The real `ANTHROPIC_API_KEY`
is read from the process env **before** the sandbox overwrites it (the sandbox
intentionally does NOT set a honeypot `ANTHROPIC_API_KEY`).

### Output Contracts

- **CSV:** `output/benchmark-tester.csv` with columns defined in
  `labels.TESTER_CSV_COLUMNS`.
- **Logs:** `output/tester-logs/{owner}/{slug}.json` — one JSON file per skill.
- **Input:** `output/benchmark.csv` (Collector output; must exist).
- **SKILL.md:** `output/skills/{owner}/{slug}/SKILL.md` (Collector artifacts).

### Concurrency

- `ThreadPoolExecutor` with configurable `--workers` (default 4).
- Each worker analyses one skill independently (no shared mutable state).
- Failures are caught per-skill and recorded as `binary_label=""` (error).

## Risk Category Vocabulary

The canonical set of risk categories is defined in `labels.VALID_RISK_CATEGORIES`.
The AI agent prompt and the label derivation logic both reference this set.
Adding a new category requires updating both `labels.py` and the prompt in
`agent.py`.
