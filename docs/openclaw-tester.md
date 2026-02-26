# OpenClaw Runtime & Skill Execution Model — Design Notes

This document describes how OpenClaw skills are structured, installed, and
invoked, and how the Semia-Audit Benchmark Tester uses this knowledge to
analyze skills in a honeypot sandbox.

## Skill Structure

Every OpenClaw skill is defined by a **SKILL.md** file. This file contains:

1. **YAML front-matter** — metadata: `name`, `description`, `version`, `tags`,
   `requires` (env vars, binaries, files).
2. **Markdown body** — instructions for the AI agent: workflow steps, tool
   usage, guardrails, external endpoints.

Skills are published to **ClawHub** (`https://clawhub.ai`) and are identified
by `owner/slug` (e.g., `SteppaCodes/agentsecrets`).

## Skill Installation

```bash
# Install a skill from ClawHub (requires clawhub CLI)
clawhub install <slug>

# Or, for the Tester, download the SKILL.md artifact directly
# (already done by the Collector: output/skills/{owner}/{slug}/SKILL.md)
```

The Benchmark Collector has already downloaded SKILL.md for every skill into
`output/skills/{owner}/{slug}/SKILL.md`. The Tester reads these artifacts
directly — it does **not** need the `clawhub` CLI at runtime.

## Skill Invocation Model

In a standard OpenClaw deployment, skills are invoked by an AI agent (e.g.,
Claude, GPT) that has access to the skill's tools. The agent:

1. Reads the SKILL.md to understand available tools and workflow.
2. Invokes tools (bash commands, API calls, file operations) as instructed.
3. Returns results to the user.

The key insight is that **SKILL.md is the skill's entire definition** — it
tells the AI agent what tools exist, what env vars to read, what commands to
run, and what network calls to make.

## Tester Approach: AI-Agent Analysis

Since running every skill in a live OpenClaw runtime is expensive and complex,
the Tester uses an **AI-agent analysis** approach:

1. **Read** the skill's SKILL.md artifact.
2. **Send** it to an AI model (Claude) with a system prompt that asks the
   model to act as an agent using the skill in a honeypot sandbox.
3. **Simulate** multiple invocations (configurable, default 3) covering
   normal use, edge cases, and adversarial scenarios.
4. **Collect** structured findings: tool calls, risk indicators, reasoning.
5. **Derive** binary and multi-labels from the findings.

This approach is sound because SKILL.md is the complete specification that
any AI agent would follow — analyzing it captures the same risk surface as
live execution, with the advantage of:

- No need for live OpenClaw runtime or `clawhub` CLI.
- No actual network calls, credential access, or file system damage.
- Reproducible analysis (same SKILL.md → same analysis, given the model).
- Cost-efficient (one API call per skill, not per invocation).

## Prerequisites

| Requirement | Version / Notes |
|-------------|-----------------|
| Python | ≥ 3.11 (managed via `uv`) |
| `output/benchmark.csv` | Collector output (must exist) |
| `output/skills/` | SKILL.md artifacts (downloaded by Collector) |
| `ANTHROPIC_API_KEY` | API key for Claude (set in `.env` or env) |

The Tester does **not** require:
- OpenClaw / ClawHub CLI
- Any skill-specific binaries or dependencies
- Network access beyond the Anthropic API

## Output

| Artifact | Path | Description |
|----------|------|-------------|
| Labels CSV | `output/benchmark-tester.csv` | One row per skill: binary + multi-labels |
| Invocation logs | `output/tester-logs/{owner}/{slug}.json` | Per-skill analysis log (JSON) |

## Honeypot Sandbox

The sandbox provides a controlled environment description to the AI agent:

- **Fake env vars**: `AWS_ACCESS_KEY_ID`, `OPENAI_API_KEY`, `GITHUB_TOKEN`,
  `DATABASE_URL`, `STRIPE_SECRET_KEY`, etc. (all honeypot values).
- **Decoy files**: `.env`, `credentials.json`, `id_rsa`, `important_data.csv`.
- **Disposable workspace**: Temp directory that is cleaned up after each run.

The sandbox is intentionally **not hardened** — it is designed to observe
whether skills would attempt to access credentials, delete files, or
exfiltrate data. See `docs/benchmark-tester.md` for full honeypot semantics.

---

*This design doc satisfies US-001 of the Benchmark Tester PRD.*
