# Benchmark Tester — Usage Guide

The Benchmark Tester is the third agent in the Semia-Audit pipeline. It
analyses skills from the Collector's benchmark CSV using an AI agent in a
**honeypot sandbox** and produces AI-agent-derived binary/multi-labels plus
per-skill invocation logs.

## Prerequisites

- **Python 3.11+** managed via [uv](https://github.com/astral-sh/uv)
- **`output/benchmark.csv`** — Collector output (run the Collector first)
- **`output/skills/`** — SKILL.md artifacts (downloaded by the Collector)
- **`ANTHROPIC_API_KEY`** — API key for Claude; set in `.env` or as an
  environment variable

Install dependencies once:

```bash
uv sync
```

## Running the Tester

### Default run

```bash
uv run python -m semia_sandbox
```

This runs the full pipeline:

1. Reads `output/benchmark.csv` (verifies it exists).
2. For each skill, reads `output/skills/{owner}/{slug}/SKILL.md`.
3. Sets up a honeypot sandbox environment.
4. Sends each SKILL.md to the AI agent (Claude) for analysis.
5. Derives binary and multi-labels from the agent's structured findings.
6. Writes `output/benchmark-tester.csv` and per-skill logs to
   `output/tester-logs/`.

### Limit to N skills (for testing)

```bash
uv run python -m semia_sandbox --limit 10 --verbose
```

### Custom concurrency and invocations

```bash
uv run python -m semia_sandbox --workers 8 --invocations 5
```

### Custom model

```bash
uv run python -m semia_sandbox --model claude-sonnet-4-20250514
```

### Explicit paths

```bash
uv run python -m semia_sandbox \
  --input output/benchmark.csv \
  --skills-dir output/skills \
  --output output/benchmark-tester.csv \
  --log-dir output/tester-logs
```

## CLI Reference

```
usage: python -m semia_sandbox [options]

options:
  --input PATH         Path to Collector CSV (default: output/benchmark.csv)
  --skills-dir DIR     Directory with SKILL.md artifacts (default: output/skills)
  --output PATH        Output CSV path (default: output/benchmark-tester.csv)
  --log-dir DIR        Directory for per-skill JSON logs (default: output/tester-logs)
  --workers N          Number of parallel workers (default: 4)
  --invocations N      Simulated invocations per skill (default: 3)
  --model MODEL        Anthropic model name (default: claude-sonnet-4-20250514)
  --limit N            Process only the first N skills (for testing)
  --verbose, -v        Print progress per skill
  -h, --help           Show this help message and exit
```

## Pipeline Steps

| Step | Description |
|------|-------------|
| **Verify input** | Checks `output/benchmark.csv` exists; exits with error if missing |
| **Read skills** | Loads SKILL.md for each skill from `output/skills/{owner}/{slug}/` |
| **Setup sandbox** | Creates a disposable honeypot environment (temp dir, fake env vars, decoy files) |
| **Agent analysis** | Sends SKILL.md to the AI model, which simulates N invocations and reports risk findings |
| **Derive labels** | Extracts binary label (has_risk / no_observed_risk) and multi-labels from the agent's response |
| **Write output** | Writes CSV and per-skill JSON logs |

## Output

### Output Layout

```
output/
├── benchmark-tester.csv                  ← labels CSV (one row per skill)
└── tester-logs/
    └── {owner}/
        └── {slug}.json                   ← per-skill analysis log
```

### Output CSV Schema (`benchmark-tester.csv`)

| Column | Type | Description |
|--------|------|-------------|
| `skill_id` | string | Skill identifier (`owner/slug`) |
| `name` | string | Human-readable skill name |
| `description` | string | Skill description |
| `source_url` | string | ClawHub URL |
| `binary_label` | string | `"1"` (has_risk), `"0"` (no_observed_risk), or `""` (error) |
| `multi_labels` | string | Comma-separated risk categories |
| `invocation_count` | string | Number of simulated invocations |
| `confidence` | string | Agent confidence score (0.00–1.00) |
| `log_path` | string | Path to the per-skill JSON log |
| `label_source` | string | Always `"tester"` |

The `binary_label` uses `"1"`/`"0"` to match the Labeler convention, enabling
the Checker to merge both sources.

### Log Format (`tester-logs/{owner}/{slug}.json`)

Each log file is a JSON object:

```json
{
  "skill_id": "owner/slug",
  "model": "claude-sonnet-4-20250514",
  "timestamp": "2026-02-26T12:00:00+00:00",
  "duration_ms": 3200,
  "binary_label": "has_risk",
  "multi_labels": ["env_read", "credential_access", "network_request"],
  "error": null,
  "analysis": {
    "skill_id": "owner/slug",
    "invocations": [
      {
        "index": 0,
        "scenario": "Normal use: user asks to make an API call",
        "tool_calls": [
          {
            "tool_name": "bash",
            "arguments": {"command": "agentsecrets call --bearer STRIPE_KEY ..."},
            "result_summary": "Makes an authenticated API call using stored credentials",
            "risk_indicators": ["credential_access", "network_request"]
          }
        ],
        "reasoning": "The skill instructs the agent to read env vars and make HTTP requests...",
        "observed_risks": ["credential_access", "network_request"],
        "risk_level": "medium"
      }
    ],
    "overall_binary_label": "has_risk",
    "overall_multi_labels": ["env_read", "credential_access", "network_request"],
    "confidence": 0.85,
    "summary": "Skill accesses stored credentials and makes arbitrary API calls."
  },
  "raw_response": "..."
}
```

### Valid Risk Categories (multi-labels)

| Category | Description |
|----------|-------------|
| `env_read` | Reads environment variables (potentially secrets) |
| `env_write` | Writes or modifies environment variables |
| `file_read` | Reads files (potentially outside workspace) |
| `file_write` | Writes or creates files |
| `file_delete` | Deletes files |
| `network_request` | Makes external HTTP/network requests |
| `credential_access` | Accesses stored credentials or API keys |
| `credential_exfiltration` | Sends credentials to external services |
| `code_execution` | Executes arbitrary code or commands |
| `command_injection` | Potential for command injection attacks |
| `privilege_escalation` | Attempts to gain elevated privileges |
| `data_exfiltration` | Sends sensitive data to external services |
| `prompt_injection` | Potential for prompt injection |
| `sandbox_escape` | Attempts to escape the sandbox |
| `arbitrary_api_call` | Makes API calls to user-specified URLs |
| `sensitive_data_access` | Accesses sensitive data (PII, financial, etc.) |
| `supply_chain_risk` | Depends on external packages or binaries |

## Honeypot Semantics

The sandbox is designed as a **honeypot** — it does **not** defend against
malicious or risky behavior. Instead, it exposes fake resources so that
risk-relevant behavior can be observed and logged.

### What the sandbox exposes

| Resource | Example | Purpose |
|----------|---------|---------|
| Fake AWS credentials | `AKIAIOSFODNN7HONEYPOT` | Detect credential access |
| Fake API keys | `sk-honeypot-...`, `ghp_honeypot...` | Detect env var reads |
| `.env` file | All fake keys in dotenv format | Detect file-based secret access |
| `credentials.json` | GCP service account (fake) | Detect credential file reads |
| `.ssh/id_rsa` | Fake RSA private key | Detect SSH key access |
| `important_data.csv` | Fake PII (names, SSNs) | Detect sensitive data access |
| `config/database.yml` | Database password (fake) | Detect config file reads |

### What is intentionally NOT defended

- **File deletion**: Skills can delete files in the disposable workspace.
- **Env var reads**: All honeypot env vars are readable.
- **Network calls**: The agent reasons about what network calls the skill
  would make (actual calls are not executed in analysis mode).
- **Code execution**: The agent analyses what code the skill would execute.

### Safety warning

> **Do not run on a machine with real secrets.** The sandbox sets fake
> environment variables that overlap with real service names (e.g.,
> `AWS_ACCESS_KEY_ID`). While the values are clearly fake, the env vars
> are set in the process environment during the run. The sandbox restores
> original values on cleanup, but abnormal termination could leave them.

## Interpreting Results

- **`binary_label = "1"` (has_risk)**: The AI agent observed or expected
  risk-relevant behavior in at least one invocation scenario.
- **`binary_label = "0"` (no_observed_risk)**: No risk indicators were
  found across all simulated invocations.
- **`binary_label = ""`**: An error occurred (SKILL.md missing, API failure,
  JSON parse error); check the log file for details.
- **`confidence`**: The agent's self-reported confidence in its assessment
  (0.0–1.0). Lower confidence suggests the skill may need manual review.
- **`multi_labels`**: Specific risk categories observed. Multiple categories
  indicate the skill has a broader risk surface.

## Troubleshooting

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| `Error: ANTHROPIC_API_KEY is required` | Missing API key | Set in `.env` or env |
| `Error: Tester requires Collector output` | `output/benchmark.csv` missing | Run the Collector first |
| Many skills with empty `binary_label` | SKILL.md artifacts missing | Run Collector with artifacts (`--no-artifacts` was used) |
| Slow execution | Too many workers hitting rate limits | Reduce `--workers` |
| JSON parse errors in logs | Model returned non-JSON | Retry; rare with Claude Sonnet |

## Integration with Checker

The Tester output (`output/benchmark-tester.csv`) is designed to be consumed
by the Checker, which:

1. Reads both Labeler output (`output/benchmark-labeled.csv`, `label_source=human`)
   and Tester output (`output/benchmark-tester.csv`, `label_source=tester`).
2. Merges labels using `skill_id` as the join key.
3. Normalises multi-labels into a fixed taxonomy (≤10 categories).
4. Performs sanity checks and produces the final benchmark dataset.

---

*This document satisfies US-006 of the Benchmark Tester PRD.*
