---
name: cron-worker-guardrails
slug: cron-worker-guardrails
version: 1.0.1
license: MIT
description: |
  Use when hardening OpenClaw cron workers (especially isolated agentTurn jobs) against quoting failures, brittle shell patterns, SIGPIPE false failures, and cwd/env drift.
  Output: a scripts-first hardening checklist + portable patterns.
metadata:
  openclaw:
    emoji: "🧯"
---

# Cron Worker Guardrails

A reliability-first checklist for **OpenClaw cron workers** (especially `sessionTarget="isolated"` + `payload.kind="agentTurn"`) and any automation that runs unattended.

## Why this skill exists
Cron failures are rarely “logic bugs.” They’re usually:
- brittle shell quoting (`bash -lc '...'` nested quotes)
- command substitution surprises (`$(...)`)
- cwd/env drift (“works locally, fails in cron”)
- pipelines that fail for the wrong reason (`pipefail` + `head` / SIGPIPE)

The fix is boring but effective: **scripts-first + deterministic execution + silent-on-success**.

## Quick Start

If your cron payload is getting long or fragile:
1) Move logic into a script (recommended location: `tools/` in the target repo)
2) Cron runs **one short command**
3) Script prints `NO_REPLY` on success

If you want a portable “contract” to standardize your cron workers, use the file included with this skill:
- `references/cron-agent-contract.md`

Also see:
- `references/pitfalls.md`

## Portability rule (important)

Do **not** hardcode deployment-specific absolute paths tied to one machine.

People install OpenClaw on different OSes and directory layouts (Linux/macOS/Windows; different home dirs; containers). Prefer:
- repo-relative paths
- environment variables you document
- minimal wrappers that `cd` into the repo

## Default stance (reliability-first)

- Prefer **scripts-first** over multi-line `bash -lc '...'`.
- Prefer **one command per cron job**.
- Prefer explicit interpreters (`python3`, `node`, etc.) rather than ambiguous shims.
- Keep success output silent: **`NO_REPLY`**.

## Common failure patterns → fixes

### 1) `unexpected EOF while looking for matching ')'`

Likely causes:
- unclosed `$(...)` from command substitution
- broken nested quotes in `bash -lc ' ... '`

Fix pattern:
- Replace the whole multi-line shell block with a small script.
- Cron calls exactly one short command, e.g.:
  - `python3 tools/<job>.py`

### 2) False failure from `pipefail` + `head` (SIGPIPE)

Symptom:
- command exits non-zero even though the output you wanted is fine

Fix pattern:
- avoid `pipefail` when piping into `head`
- or better: do the filtering in a script (read only what you need)

### 3) “Works locally, fails in cron”

Common causes:
- wrong working directory
- missing env vars
- different PATH

Fix pattern:
- `cd` into the repo (or have the script do it)
- keep dependencies explicit and documented

## Copy/paste hardening header (portable)

Use this near the top of a cron prompt (2 lines, low-noise):

- **Hardening (MUST):** follow `references/cron-agent-contract.md` (scripts-first, deterministic cwd, silent-on-success).
- Also apply `cron-worker-guardrails` (this skill). If parsing/multi-step logic is needed, write/run a small `tools/*.py` script.

## [Additional Markdown]

### references/cron-agent-contract.md

# Cron Agent Contract (Portable)

This file is a **portable contract** you can use for any OpenClaw cron worker (especially `sessionTarget="isolated"` + `payload.kind="agentTurn"`).

The goal: make scheduled jobs **reliable**, **low-noise**, and **safe-by-default**.

## 0) Core principles

1) **Scripts-first**
- If the job is more than a single short command, write a small script and have cron run **one command**.

2) **Deterministic working directory**
- Cron environments often start in an unexpected CWD.
- Always `cd` to the repo/work dir (or have the script do it).

3) **No destructive actions without explicit approval**
- Cron jobs must not delete data, patch persistent config, or mutate control-plane settings unless explicitly authorized.

4) **Silent on success**
- Default output should be exactly `NO_REPLY`.
- Only emit a short alert when something is wrong.

## 1) Payload design rules

- Keep the cron payload message **short**.
- Avoid multi-line shell with nested quotes.
- Avoid command substitution (`$(...)`), heredocs (`<<EOF`), and complex pipelines.

If you need parsing, branching, JSON, or retries → **use a script**.

## 2) Portable path rules (don’t hardcode `/root/...`)

People install OpenClaw on different OSes and with different home/workspace locations.

- **Do not hardcode absolute paths** tied to your machine.
- Prefer:
  - paths relative to the repo (best)
  - `$HOME` / `%USERPROFILE%` only when you truly need user-home paths
  - a config/env variable you document (e.g., `FINLIFE_DB_URL`, `WORKDIR`, etc.)

If you must use an absolute path, make it a **single well-known variable** and document it.

## 3) Recommended execution patterns

### Pattern A — One command calling a script (best)

- Put the logic in: `tools/<job_name>.py` (or `scripts/<job_name>.py`) inside the repo.
- Cron runs:

```bash
python3 tools/<job_name>.py
```

Your script should:
- validate inputs
- `chdir` to the correct directory if needed
- run subprocess calls with argv arrays (no shell)
- print `NO_REPLY` on success

### Pattern B — Minimal shell wrapper (only if needed)

```bash
bash -lc 'cd /path/to/repo && python3 tools/<job_name>.py'
```

Keep it short. If quoting gets tricky, you already crossed the line → move logic into the script.

## 4) Output contract

- **Success:** output exactly `NO_REPLY`
- **Failure:** <= 6 bullets:
  - what failed
  - where (file/command)
  - next action

## 5) Verification checklist

After changes, confirm:
- the job runs end-to-end without human intervention
- reruns are idempotent (no duplicated writes unless intended)
- success runs are silent
- failures are actionable and short

### references/pitfalls.md

# Cron exec pitfalls → safer replacements (portable)

## 1) Command substitution breaks quoting

**Bad (fragile):**
- `TODAY=$(date +%Y-%m-%d)`

**Better:**
- Don’t capture in shell; let a script compute the date.
- Or compute in Python and print JSON/text.

## 2) JSON arguments + nested quotes

**Bad (fragile):**
- `bash -lc '... --meta \'{"lane":"A-fast"}\''` (quotes inside quotes inside quotes)

**Better:**
- Avoid JSON args in shell when you can (omit `--meta`, or use a wrapper script).
- If you must: prefer **double quotes** around the JSON and avoid wrapping the whole command in another quoted `bash -lc '...'.`

## 3) `python3 -c '...'` with list literals / single quotes

A common self-own is:
- `python3 -c '... subprocess.check_output(['openclaw','cron','list',...]) ...'`

This breaks because the inner `['openclaw', ...]` terminates the outer single-quoted `-c` string.

**Better:**
- scripts-first (put the logic in `tools/*.py`)
- or wrap the `-c` string in **double quotes** if you need single quotes inside

## 4) Heredocs in generated shell

**Bad (fragile):**
- `python3 - <<"PY" ... PY` (easy to truncate / misquote)

**Better:**
- Put code in `tools/*.py` and run it.

## 5) `pipefail` + `head`

**Bad:**
- `set -o pipefail; big_command | head`

**Better:**
- Avoid `pipefail` if you’re piping into `head`.
- Or write a script that reads only what it needs.

## 6) Exec packing

**Bad:**
- One huge `bash -lc '...many steps...'`.

**Better:**
- Multiple short exec calls, or one deterministic script.
- Best: a single scripts-first wrapper that runs argv-list subprocess calls (no shell), and `chdir` to repo root.

## 7) `~` expansion and non-interactive shells

Some cron environments do not expand `~` the way you expect.

**Better:**
- Use an absolute path.
- Or use `$HOME` (POSIX) / `%USERPROFILE%` (Windows) if you must reference user-home.

## 8) Tooling optionality (uv/poetry/pip)

Not everyone uses the same Python toolchain.

- If you use **uv**, remember: `-m` is a **python** flag, not a `uv run` flag.
  - **Bad:** `uv run -m my_module`
  - **Good:** `uv run -- python -m my_module`

## 9) Output discipline

- Scheduled jobs should be silent by default: `NO_REPLY`.
- If failure: <= 6 bullets, include *what failed* + *next action*.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phenomenoner",
  "slug": "cron-worker-guardrails",
  "displayName": "Cron Worker Guardrails",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771447128052,
    "commit": "https://github.com/openclaw/skills/commit/eba83379ef1540d75f15acae8f96c911129a5dbe"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771446247199,
      "commit": "https://github.com/openclaw/skills/commit/7ba7ee412bcef8c385f29502cdca926e20e65d37"
    }
  ]
}
```

