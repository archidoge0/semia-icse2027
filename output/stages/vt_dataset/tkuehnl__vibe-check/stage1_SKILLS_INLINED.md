---
name: vibe-check
version: 0.1.1
description: Audit code for "vibe coding sins" — patterns that indicate AI-generated code was accepted without proper review. Produces a scored report card with fix suggestions.
author: Anvil AI
tags: [code-quality, code-review, ai-audit, vibe-coding, linting, security, python, typescript, javascript, discord, discord-v2]
---

# 🎭 Vibe Check

Audit code for "vibe coding" — AI-generated code accepted without proper human review. Get a scored report card with specific findings and fix suggestions.

## Trigger

Activate when the user mentions any of:
- "vibe check"
- "vibe-check"
- "audit code"
- "code quality"
- "vibe score"
- "check my code"
- "review this code for vibe coding"
- "code review"
- "vibe audit"

## Instructions

### 1. Determine the Target

Ask the user what code to analyze. Accepted inputs:
- **Single file:** `app.py`, `src/utils.ts`
- **Directory:** `src/`, `.`, `my-project/`
- **Git diff:** last N commits, staged changes, or branch comparison

### 2. Run the Analysis

```bash
# Single file or directory
bash "$SKILL_DIR/scripts/vibe-check.sh" TARGET

# With fix suggestions
bash "$SKILL_DIR/scripts/vibe-check.sh" --fix TARGET

# Git diff (last 3 commits)
bash "$SKILL_DIR/scripts/vibe-check.sh" --diff HEAD~3

# Staged changes with fixes
bash "$SKILL_DIR/scripts/vibe-check.sh" --staged --fix

# Save to file
bash "$SKILL_DIR/scripts/vibe-check.sh" --fix --output report.md TARGET
```

### 3. Present the Report

The output is a Markdown report. Present it directly — it's designed to be screenshot-worthy.

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact summary first (grade, score, file count, top 3 findings), then ask if the user wants the full report.
- Keep the first message under ~1200 characters and avoid wide Markdown tables in the first response.
- If Discord components are available, include quick actions:
  - `Show Top Findings`
  - `Show Fix Suggestions`
  - `Run Diff Mode`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) when sending the full report.

### Quick Reference

| Command | Description |
|---------|-------------|
| `vibe-check FILE` | Analyze a single file |
| `vibe-check DIR` | Scan directory recursively |
| `vibe-check --diff` | Check last commit's changes |
| `vibe-check --diff HEAD~5` | Check last 5 commits |
| `vibe-check --staged` | Check staged changes |
| `vibe-check --fix DIR` | Include fix suggestions |
| `vibe-check --output report.md DIR` | Save report to file |

### Sin Categories (what it checks)

| Category | Weight | What It Catches |
|----------|:------:|-----------------|
| Error Handling | 20% | Missing try/catch, bare exceptions, no edge cases |
| Input Validation | 15% | No type checks, no bounds checks, trusting all input |
| Duplication | 15% | Copy-pasted logic, DRY violations |
| Dead Code | 10% | Unused imports, commented-out blocks, unreachable code |
| Magic Values | 10% | Hardcoded strings/numbers/URLs without constants |
| Test Coverage | 10% | No test files, no test patterns, no assertions |
| Naming Quality | 10% | Vague names (data, result, temp, x), misleading names |
| Security | 10% | eval(), exec(), hardcoded secrets, SQL injection |

### Scoring

- **A (90-100):** Pristine code, minimal issues
- **B (80-89):** Clean code with minor issues  
- **C (70-79):** Decent but lazy patterns crept in
- **D (60-69):** Needs human attention
- **F (<60):** Heavy vibe coding detected

### Notes for the Agent

- **The report is the star.** Present it in full — it's designed to look great.
- After presenting, offer to run `--fix` mode if they didn't already.
- Suggest the README badge: `![Vibe Score](https://img.shields.io/badge/vibe--score-XX%2F100-COLOR)`
- For large codebases, suggest focusing on specific directories or using `--diff` mode.
- If no LLM API key is set, the tool falls back to heuristic analysis (less accurate but still useful).
- **Supported languages (v1):** Python, TypeScript, JavaScript only.

## References

- `scripts/vibe-check.sh` — Main entry point
- `scripts/analyze.sh` — LLM code analysis engine (with heuristic fallback)
- `scripts/git-diff.sh` — Git diff file extractor
- `scripts/report.sh` — Markdown report generator
- `scripts/common.sh` — Shared utilities and constants

## Examples

### Example 1: Audit a Directory

**User:** "Vibe check my src directory"

**Agent runs:**
```bash
bash "$SKILL_DIR/scripts/vibe-check.sh" src/
```

**Output:** Full scorecard with per-file breakdown, category scores, and top findings.

### Example 2: Check with Fixes

**User:** "Review this code for vibe coding and suggest fixes"

**Agent runs:**
```bash
bash "$SKILL_DIR/scripts/vibe-check.sh" --fix src/
```

**Output:** Scorecard + unified diff patches for each finding.

### Example 3: Git Diff Mode

**User:** "Check the code quality of my last 3 commits"

**Agent runs:**
```bash
bash "$SKILL_DIR/scripts/vibe-check.sh" --diff HEAD~3
```

**Output:** Scorecard focused only on recently changed files.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Vibe Check skill will be documented in this file.

## [Unreleased]

### Fixed
- `analyze.sh`: `fix` field is now included in prompt schema only when `--fix` is enabled.
- `vibe-check.sh`: hard fail with clear errors when `--branch`, `--output`, or `--max-files` are missing values.
- `git-diff.sh`: hard fail with clear error when `--branch` is missing a value.
- `report.sh`: clearer message when `--fix` is enabled but no patch suggestions are present.

### Added
- `LICENSE`, `SECURITY.md`, and `TESTING.md` for publish parity with other CacheForge skills.

### Changed
- README footer now uses public-safe, non-numeric claims language aligned with claims SOT.

## [0.1.1] — 2026-02-16

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+ channels:
  - Compact first response for Discord
  - Component-style quick actions for follow-up workflows
  - Fallback numbered actions when components are unavailable

### Changed
- README: added "OpenClaw Discord v2 Ready" section and feature callout.
- `SKILL.md` metadata tags now include `discord` and `discord-v2`.

## [0.1.0] — 2026-02-15

### Added
- Initial release of Vibe Check — code quality auditor for vibe coding sins
- 8 sin categories: error handling, duplication, dead code, input validation, magic values, test coverage, naming quality, security
- Weighted scoring system (0-100) with letter grades (A-F)
- LLM-powered analysis via Anthropic Claude or OpenAI GPT-4o
- Heuristic fallback analysis when no LLM API key is available
- Single file analysis mode
- Recursive directory scanning (with smart exclusions for node_modules, dist, __pycache__, etc.)
- Git diff mode (`--diff HEAD~N`, `--staged`, `--branch`)
- Fix mode (`--fix`) — generates unified diff patches for each finding
- Beautiful Markdown report with:
  - Overall score and letter grade
  - Score breakdown table by category
  - ASCII bar charts
  - Top findings by severity (critical/warning/info)
  - Per-file breakdown table
  - Copy-pasteable shields.io badge
- Supported languages: Python, TypeScript, JavaScript
- SKILL.md with trigger keywords for agent integration

### README.md

# 🎭 Vibe Check

> Audit code for "vibe coding sins" — patterns that indicate AI-generated code was accepted without proper human review.

![Vibe Score](https://img.shields.io/badge/vibe--score-73%2F100-yellow)

**Vibe Check** scans your Python, TypeScript, and JavaScript code for 8 categories of "vibe coding" sins — the telltale patterns of AI-generated code that was accepted without proper review. It produces a scored report card with specific line-level findings and optional fix suggestions.

## Features

- 🔍 **8 sin categories** — error handling, duplication, dead code, input validation, magic values, test coverage, naming, security
- 📊 **Scored report card** — 0-100 score with letter grades (A-F)
- 📁 **Flexible input** — single file, directory (recursive), or git diff
- 🔧 **Fix mode** — generates unified diff patches for each finding
- 🏷️ **README badge** — copy-pasteable shields.io badge for your repo
- 🤖 **LLM-powered** — uses Claude or GPT for deep analysis, with heuristic fallback
- 💬 **Discord v2-ready delivery** — compact first response + quick follow-up actions for OpenClaw Discord channels

## Quick Start

```bash
# Install from ClawHub
clawhub install vibe-check

# Analyze a directory
./scripts/vibe-check.sh src/

# Analyze a single file
./scripts/vibe-check.sh app.py

# Check your last 3 commits
./scripts/vibe-check.sh --diff HEAD~3

# With fix suggestions
./scripts/vibe-check.sh --fix src/

# Save report to file
./scripts/vibe-check.sh --fix --output report.md src/
```

## OpenClaw Discord v2 Ready

Tested against OpenClaw Discord channel capabilities documented for v2026.2.14+:
- Sends a compact first response (score + top findings), then expands on demand
- Avoids dumping full wide tables into the first Discord message
- Supports component-style follow-ups when available (`Show Top Findings`, `Show Fix Suggestions`, `Run Diff Mode`)

## Requirements

- **bash** (4.0+)
- **python3** (stdlib only — no pip installs)
- **curl** (for LLM API calls)
- **ANTHROPIC_API_KEY** or **OPENAI_API_KEY** environment variable (recommended; falls back to heuristic analysis)

## Security

- **Read-only by default.** The skill reads source files and generates a report. It never auto-applies code changes.
- **Fixes are suggestions only.** `--fix` outputs unified diffs for human review.
- **LLM usage is explicit.** If an API key is configured, file content may be sent to that provider for analysis.
- See **[SECURITY.md](SECURITY.md)** for the full security model and abuse-case mitigations.

## Testing

- Run syntax checks and smoke tests before publishing.
- Full test plan: **[TESTING.md](TESTING.md)**.

## Sin Categories

| # | Category | Weight | Description |
|:-:|----------|:------:|-------------|
| 1 | 🛡️ Error Handling | 20% | Missing try/catch, bare exceptions, no edge cases |
| 2 | 📋 Duplication | 15% | Copy-pasted logic, DRY violations |
| 3 | 💀 Dead Code | 10% | Unused imports, commented-out blocks, unreachable code |
| 4 | 🔍 Input Validation | 15% | No type checks, no bounds checks, trusting all input |
| 5 | 🔮 Magic Values | 10% | Hardcoded numbers/strings/URLs without named constants |
| 6 | 🧪 Test Coverage | 10% | No test files, no assertions, no test patterns |
| 7 | 📛 Naming Quality | 10% | Vague names (data, result, temp, x), misleading names |
| 8 | 🔒 Security | 10% | eval(), exec(), hardcoded secrets, SQL injection |

## Scoring

| Grade | Range | Meaning |
|:-----:|:-----:|---------|
| A | 90-100 | Pristine code. Ship it! 🚀 |
| B | 80-89 | Clean code with minor issues |
| C | 70-79 | Decent but some lazy patterns |
| D | 60-69 | Needs human attention |
| F | <60 | Heavy vibe coding detected 🚨 |

## Example Output

```
# 🎭 Vibe Check Report

**Project:** `src/`
**Score:** 42/100 (Grade: F)
**Files analyzed:** 5
**Total lines:** 847
**Verdict:** Heavy vibe coding detected. This codebase needs serious human review. 🚨

![Vibe Score](https://img.shields.io/badge/vibe--score-42%2F100-red)

## 📊 Score Breakdown

| Category | Score | Weight | Issues |
|----------|:-----:|:------:|:------:|
| 🛡️ Error Handling | 25 | 20% | 8 |
| 📋 Duplication | 50 | 15% | 4 |
| 💀 Dead Code | 65 | 10% | 3 |
| 🔍 Input Validation | 20 | 15% | 7 |
| 🔮 Magic Values | 45 | 10% | 5 |
| 🧪 Test Coverage | 0 | 10% | 0 test files |
| 📛 Naming Quality | 55 | 10% | 3 |
| 🔒 Security | 30 | 10% | 4 |

## 📈 Category Bars

\`\`\`
Error Handling       █████░░░░░░░░░░░░░░░  25/100
Duplication          ██████████░░░░░░░░░░  50/100
Dead Code            █████████████░░░░░░░  65/100
Input Validation     ████░░░░░░░░░░░░░░░░  20/100
Magic Values         █████████░░░░░░░░░░░  45/100
Test Coverage        ░░░░░░░░░░░░░░░░░░░░   0/100
Naming Quality       ███████████░░░░░░░░░  55/100
Security             ██████░░░░░░░░░░░░░░  30/100
\`\`\`

## 🔍 Top Findings

### 🔴 Critical
1. **api/handler.py:42** — `eval(user_input)` — Remote code execution vulnerability
2. **utils/db.py:88** — `f"SELECT * FROM users WHERE id={user_id}"` — SQL injection via f-string
3. **auth/login.py:15** — `password = "admin123"` — Hardcoded credential

### 🟡 Warning
4. **api/handler.py:15-67** — Entire function has no error handling (53 lines)
5. **utils/helpers.py:23** — `data = process(x)` — Vague variable names throughout
6. **api/handler.py:90** — `# result = old_function(data)` — Commented-out code block

### 🔵 Info
7. **utils/helpers.py:1** — `import os, sys, json, re` — Unused imports: os, re
8. **api/handler.py:30** — `timeout = 30` — Magic number without named constant

## 📁 Per-File Breakdown

| File | Score | Grade | Lines | Top Issue |
|------|:-----:|:-----:|------:|-----------|
| `api/handler.py` | 22 | F | 203 | eval() with user input — RCE vuln... |
| `utils/db.py` | 35 | F | 156 | SQL string concatenation with f-stri... |
| `auth/login.py` | 45 | F | 89 | Hardcoded credentials found... |
| `utils/helpers.py` | 62 | D | 234 | Vague variable names throughout... |
| `models/user.py` | 78 | C | 165 | Missing input validation on email... |

## 🔧 Suggested Fixes

### Fix #1: api/handler.py:42
> Use of eval() — potential code injection vulnerability

\`\`\`diff
--- a/api/handler.py
+++ b/api/handler.py
@@ -41,2 +41,3 @@
-    result = eval(user_input)
+    import ast
+    result = ast.literal_eval(user_input)
\`\`\`

### Fix #2: utils/db.py:88
> SQL injection via f-string concatenation

\`\`\`diff
--- a/utils/db.py
+++ b/utils/db.py
@@ -87,2 +87,2 @@
-    query = f"SELECT * FROM users WHERE id={user_id}"
+    query = "SELECT * FROM users WHERE id=%s"
-    cursor.execute(query)
+    cursor.execute(query, (user_id,))
\`\`\`

---

*🎭 Vibe Check v0.1.1 — 34 findings across 5 files*
*Badge for your README:* `![Vibe Score](https://img.shields.io/badge/vibe--score-42%2F100-red)`
```

## Badge for Your README

After running a vibe check, copy the badge Markdown into your README:

```markdown
![Vibe Score](https://img.shields.io/badge/vibe--score-73%2F100-yellow)
```

Color mapping:
- 🟢 **brightgreen** — A (90-100)
- 🟢 **green** — B (80-89)
- 🟡 **yellow** — C (70-79)
- 🟠 **orange** — D (60-69)
- 🔴 **red** — F (<60)

## How It Works

1. **File Discovery** — Finds all `.py`, `.ts`, `.tsx`, `.js`, `.jsx` files (skips `node_modules`, `dist`, `__pycache__`, etc.)
2. **LLM Analysis** — Sends each file to an LLM with a structured audit prompt targeting the 8 sin categories
3. **Scoring** — Each file gets a 0-100 score per category; overall score is a weighted average across files (weighted by line count)
4. **Report** — Generates a Markdown scorecard with tables, bar charts, findings, and optional fix patches

### Without an LLM API Key

The tool falls back to heuristic analysis using regex patterns and code structure checks. It's less accurate but still catches common issues like:
- Missing try/catch blocks
- `eval()` / `exec()` usage
- Magic numbers
- Vague variable names
- Commented-out code blocks
- Missing test patterns

## Supported Languages (v1)

- **Python** (`.py`)
- **TypeScript** (`.ts`, `.tsx`)
- **JavaScript** (`.js`, `.jsx`, `.mjs`, `.cjs`)

## Environment Variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | Anthropic API key for Claude (recommended) |
| `OPENAI_API_KEY` | OpenAI API key for GPT-4o |
| `VIBE_CHECK_BATCH_SIZE` | Files per LLM batch (default: 3) |

## More from Anvil AI

This skill is part of the **Anvil AI** open-source skill suite.

| Skill | What it does |
|-------|-------------|
| **[vibe-check](https://clawhub.com/skills/vibe-check)** | This skill — AI code quality + security review scorecard. |
| **[rug-checker](https://clawhub.com/skills/rug-checker)** | Solana token rug-pull risk analysis. |
| **[dep-audit](https://clawhub.com/skills/dep-audit)** | Dependency vulnerability auditing across npm/pip/cargo/go. |
| **[prom-query](https://clawhub.com/skills/prom-query)** | Prometheus metrics + alert triage from natural language. |


## License

MIT

---

Built by **[Anvil AI](https://anvil-ai.io)**.


### SECURITY.md

# Security Policy — vibe-check

## Design Principles

1. **Read-only by default.** The skill reads source files and produces findings. It does not auto-edit project files.
2. **Human-in-the-loop fixes.** `--fix` only emits suggested unified diffs in the report.
3. **Explicit target scope.** The tool analyzes only files under the provided file/directory/diff target.
4. **Safe shell behavior.** Scripts use `set -euo pipefail`, quote file paths, and avoid `eval`.

## Data This Skill Touches

| Data | Access | Notes |
|------|--------|-------|
| Source files (`.py`, `.ts`, `.tsx`, `.js`, `.jsx`, `.mjs`, `.cjs`) | **Read-only** | Parsed for scoring and findings |
| Git metadata (`git diff`, staged files) | **Read-only** | Used only in `--diff` / `--staged` / `--branch` mode |
| LLM API keys (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`) | **Read-only** | Used only for outbound API auth; never printed intentionally |
| Report output file (`--output`) | **Write** (optional) | Written only when the user requests it |

## Network Behavior

- If `ANTHROPIC_API_KEY` is set, source content is sent to `https://api.anthropic.com` for analysis.
- If `OPENAI_API_KEY` is set, source content is sent to `https://api.openai.com` for analysis.
- If neither key is set and `openclaw` CLI is available, analysis can run through `openclaw llm`.
- If no LLM is available, the tool falls back to local heuristic analysis (no outbound API call).

## Abuse Cases & Mitigations

| Abuse Case | Risk | Mitigation |
|------------|------|------------|
| Scanning files that contain secrets and sending them to an LLM API | **Medium** | Run in heuristic mode (unset API keys) for sensitive repos, or scope analysis to safe paths |
| Applying generated patch suggestions without review | **Medium** | Fixes are emitted as text only; no automatic patch application |
| Command injection via path arguments | **Low** | Paths are quoted and not executed as shell code |
| Large-file denial of service | **Low** | Files above max size are skipped (`MAX_FILE_SIZE=50000`) |

## What This Skill Does Not Do

- Does not execute project code
- Does not auto-commit, push, or open pull requests
- Does not auto-apply suggested fixes
- Does not guarantee security/vulnerability completeness


### TESTING.md

# TESTING.md — vibe-check Test Plan

Run all commands from `studio/skills/vibe-check/`.

## Prerequisites

```bash
bash --version
python3 --version
git --version
curl --version
```

## 1. Syntax Validation

```bash
bash -n scripts/common.sh
bash -n scripts/git-diff.sh
bash -n scripts/analyze.sh
bash -n scripts/report.sh
bash -n scripts/vibe-check.sh
```

Expected: no output and zero exit status for all commands.

## 2. Help Output

```bash
bash scripts/vibe-check.sh --help
```

Expected: usage/help text renders and exits 0.

## 3. Smoke Test (Heuristic Mode)

```bash
unset ANTHROPIC_API_KEY OPENAI_API_KEY
bash scripts/vibe-check.sh test_samples
```

Expected:
- Non-empty Markdown report
- Includes `# 🎭 Vibe Check Report`
- Includes a numeric score and grade

## 4. Fix Mode Smoke Test

```bash
unset ANTHROPIC_API_KEY OPENAI_API_KEY
bash scripts/vibe-check.sh --fix test_samples
```

Expected:
- Report contains `## 🔧 Suggested Fixes`
- If no patches are generated, report shows the fallback explanatory message

## 5. Output File Mode

```bash
rm -f /tmp/vibe-check-report.md
bash scripts/vibe-check.sh --output /tmp/vibe-check-report.md test_samples
test -s /tmp/vibe-check-report.md && echo "PASS: report file written"
```

Expected: `/tmp/vibe-check-report.md` exists and is non-empty.

## 6. Diff Mode (Temp Git Repo)

```bash
TMP_REPO="$(mktemp -d)"
cd "$TMP_REPO"
git init
git config user.email "test@example.com"
git config user.name "Vibe Check Test"
cat > app.py <<'PY'
print("hello")
PY
git add app.py
git commit -m "init"
cat >> app.py <<'PY'
eval("1+1")
PY
git add app.py
git commit -m "introduce risky pattern"
cd - >/dev/null
bash scripts/vibe-check.sh --diff HEAD~1 --output /tmp/vibe-check-diff.md "$TMP_REPO"
test -s /tmp/vibe-check-diff.md && echo "PASS: diff report written"
rm -rf "$TMP_REPO"
```

Expected: diff-mode report file is generated.

## 7. Flag Validation (Regression Guards)

```bash
bash scripts/vibe-check.sh --branch 2>&1 | grep -q "Missing value for --branch" && echo "PASS: --branch validation"
bash scripts/vibe-check.sh --output 2>&1 | grep -q "Missing value for --output" && echo "PASS: --output validation"
bash scripts/vibe-check.sh --max-files 2>&1 | grep -q "Missing value for --max-files" && echo "PASS: --max-files validation"
bash scripts/git-diff.sh --branch 2>&1 | grep -q "Missing value for --branch" && echo "PASS: git-diff --branch validation"
```

Expected: each command fails with a clear missing-value error.

## Cleanup

```bash
rm -f /tmp/vibe-check-report.md /tmp/vibe-check-diff.md
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "vibe-check",
  "displayName": "vibe-check",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771717042117,
    "commit": "https://github.com/openclaw/skills/commit/572742a59e0f527eafbba65e4b98ba9360c8e425"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1771471486464,
      "commit": "https://github.com/openclaw/skills/commit/2fd380ec37253781bdd921a4ccf62407348ecdf3"
    },
    {
      "version": "0.1.4",
      "publishedAt": 1771314744388,
      "commit": "https://github.com/openclaw/skills/commit/50964d1d8537ba71ad0436ed52102dd97aaec9fb"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1771229361809,
      "commit": "https://github.com/openclaw/skills/commit/84b5851139de74e4351f2b98432afb4ae7b135bd"
    }
  ]
}
```

### scripts/analyze.sh

```shell
#!/usr/bin/env bash
# analyze.sh — LLM-powered code analysis for vibe coding sins
# Reads source files and produces JSON findings via LLM
#
# Usage: ./analyze.sh FILE [FILE...] [--fix]
#   Outputs JSON lines: one object per file with findings
#
# Environment:
#   ANTHROPIC_API_KEY or OPENAI_API_KEY — required for analysis

set -euo pipefail
source "$(dirname "$0")/common.sh"

FIX_MODE="false"
FILES=()

# Parse args
for arg in "$@"; do
  case "$arg" in
    --fix) FIX_MODE="true" ;;
    *)     FILES+=("$arg") ;;
  esac
done

if [ ${#FILES[@]} -eq 0 ]; then
  err "No files provided to analyze."
  exit 1
fi

# ─── Build the analysis prompt ────────────────────────────────────────
build_prompt() {
  local file_path="$1"
  local file_content="$2"
  local language="$3"
  local fix_flag="$4"

  local fix_instruction=""
  local fix_field=""
  if [ "$fix_flag" = "true" ]; then
    fix_instruction='
For each finding, also include a "fix" field with a unified diff patch that fixes the issue.
The diff should be minimal and applicable. Format:
"fix": "--- a/FILE\n+++ b/FILE\n@@ -LINE,COUNT +LINE,COUNT @@\n context\n-old line\n+new line\n context"'
    fix_field=',
      "fix": "<unified diff patch or null>"'
  fi

  cat <<PROMPT_EOF
You are a code auditor specializing in detecting "vibe coding" — patterns that indicate AI-generated code accepted without proper human review.

Analyze this ${language} file for the following sin categories:

1. **error_handling** (weight 20%): Missing try/catch, no edge case handling, bare except/catch clauses, no error propagation
2. **duplication** (weight 15%): Copy-pasted logic, repeated patterns that should be abstracted, DRY violations
3. **dead_code** (weight 10%): Unused imports, unreachable code, commented-out blocks, unused variables
4. **input_validation** (weight 15%): No type checks, no bounds checks, trusting all input, missing null/undefined checks
5. **magic_values** (weight 10%): Hardcoded strings/numbers/URLs without named constants, magic numbers
6. **test_coverage** (weight 10%): No test patterns, no assertions, no test files referenced
7. **naming_quality** (weight 10%): Vague names like data/result/temp/x/foo, single-letter vars in non-trivial contexts, misleading names
8. **security** (weight 10%): eval(), exec(), hardcoded secrets/passwords, SQL string concat, unsafe deserialization, path traversal

**File:** \`${file_path}\`
**Language:** ${language}

\`\`\`${language}
${file_content}
\`\`\`

Respond with ONLY a JSON object (no markdown fences, no explanation) in this exact format:
{
  "file": "${file_path}",
  "language": "${language}",
  "line_count": <number of lines>,
  "scores": {
    "error_handling": <0-100>,
    "duplication": <0-100>,
    "dead_code": <0-100>,
    "input_validation": <0-100>,
    "magic_values": <0-100>,
    "test_coverage": <0-100>,
    "naming_quality": <0-100>,
    "security": <0-100>
  },
  "findings": [
    {
      "severity": "critical|warning|info",
      "category": "<sin_category_slug>",
      "line": <line_number_or_null>,
      "line_end": <end_line_or_null>,
      "code_snippet": "<the offending code, max 120 chars>",
      "message": "<human-readable explanation>"${fix_field}
    }
  ],
  "summary": "<one-sentence assessment of this file>"
}

Scoring guide:
- 100 = no issues found in this category
- 80-99 = minor issues only
- 50-79 = moderate issues, needs attention
- 20-49 = significant problems
- 0-19 = severe/pervasive issues

Be specific. Reference exact line numbers. The code snippet should be the actual offending code.
For test_coverage: score 0 if there are no test patterns in the file AND it's not a test file itself. Score 50 if it has some defensive patterns. Score 100 only for actual test files.
For files that are genuinely well-written, give high scores — don't manufacture issues.${fix_instruction}
PROMPT_EOF
}

# ─── Call LLM ─────────────────────────────────────────────────────────
call_llm() {
  local prompt="$1"
  local result=""

  # Escape prompt for JSON
  local escaped_prompt
  escaped_prompt=$(python3 -c "
import json, sys
prompt = sys.stdin.read()
print(json.dumps(prompt))
" <<< "$prompt" 2>/dev/null)

  # Method 1: Anthropic API
  if [ -z "$result" ] && [ -n "${ANTHROPIC_API_KEY:-}" ]; then
    result=$(curl -sf --max-time 60 \
      -H "x-api-key: ${ANTHROPIC_API_KEY}" \
      -H "anthropic-version: 2023-06-01" \
      -H "content-type: application/json" \
      -d "{\"model\":\"claude-sonnet-4-20250514\",\"max_tokens\":4096,\"messages\":[{\"role\":\"user\",\"content\":${escaped_prompt}}]}" \
      https://api.anthropic.com/v1/messages 2>/dev/null | python3 -c "
import json, sys
resp = json.load(sys.stdin)
print(resp['content'][0]['text'])
" 2>/dev/null) || result=""
  fi

  # Method 2: OpenAI API
  if [ -z "$result" ] && [ -n "${OPENAI_API_KEY:-}" ]; then
    result=$(curl -sf --max-time 60 \
      -H "Authorization: Bearer ${OPENAI_API_KEY}" \
      -H "content-type: application/json" \
      -d "{\"model\":\"gpt-4o\",\"messages\":[{\"role\":\"user\",\"content\":${escaped_prompt}}],\"max_tokens\":4096}" \
      https://api.openai.com/v1/chat/completions 2>/dev/null | python3 -c "
import json, sys
resp = json.load(sys.stdin)
print(resp['choices'][0]['message']['content'])
" 2>/dev/null) || result=""
  fi

  # Method 3: openclaw llm
  if [ -z "$result" ] && command -v openclaw &>/dev/null; then
    result=$(echo "$prompt" | openclaw llm --raw 2>/dev/null) || result=""
  fi

  if [ -z "$result" ]; then
    err "No LLM available. Set ANTHROPIC_API_KEY or OPENAI_API_KEY."
    return 1
  fi

  echo "$result"
}

# ─── Parse LLM response to clean JSON ────────────────────────────────
parse_response() {
  local response="$1"
  python3 -c "
import json, sys, re

text = sys.stdin.read().strip()

# Strip markdown code fences if present
if text.startswith('\`\`\`'):
    # Remove first line (```json or ```)
    text = text.split('\n', 1)[1] if '\n' in text else text[3:]
if text.endswith('\`\`\`'):
    text = text[:text.rfind('\`\`\`')]
text = text.strip()

# Try direct parse
try:
    obj = json.loads(text)
    print(json.dumps(obj))
    sys.exit(0)
except json.JSONDecodeError:
    pass

# Try to find JSON object in text
match = re.search(r'\{[\s\S]*\}', text)
if match:
    try:
        obj = json.loads(match.group())
        print(json.dumps(obj))
        sys.exit(0)
    except json.JSONDecodeError:
        pass

# Failed — output error marker
print(json.dumps({'error': 'Failed to parse LLM response', 'raw': text[:500]}))
sys.exit(1)
" <<< "$response" 2>/dev/null
}

# ─── Fallback analysis (no LLM available) ────────────────────────────
fallback_analyze() {
  local file_path="$1"
  local language="$2"

  FILE_PATH_ENV="$file_path" LANGUAGE_ENV="$language" python3 -c "
import json, sys, re, os

file_path = os.environ['FILE_PATH_ENV']
language = os.environ['LANGUAGE_ENV']

with open(file_path, 'r', errors='replace') as f:
    content = f.read()
    lines = content.split('\n')

line_count = len(lines)
findings = []

# Simple heuristic analysis
scores = {
    'error_handling': 70,
    'duplication': 80,
    'dead_code': 80,
    'input_validation': 70,
    'magic_values': 80,
    'test_coverage': 0,
    'naming_quality': 70,
    'security': 90
}

# Check for try/except or try/catch
has_try = bool(re.search(r'\btry\s*[:{]', content))
if not has_try and line_count > 20:
    scores['error_handling'] = 30
    findings.append({
        'severity': 'warning',
        'category': 'error_handling',
        'line': None,
        'line_end': None,
        'code_snippet': '',
        'message': f'No try/catch blocks found in {line_count}-line file'
    })

# Check for bare except
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    if language == 'python' and stripped in ('except:', 'except Exception:'):
        scores['error_handling'] = max(scores['error_handling'] - 20, 0)
        findings.append({
            'severity': 'warning',
            'category': 'error_handling',
            'line': i,
            'line_end': i,
            'code_snippet': stripped,
            'message': 'Bare except clause — catches all exceptions indiscriminately'
        })

# Check for eval/exec
for i, line in enumerate(lines, 1):
    if re.search(r'\beval\s*\(', line):
        scores['security'] = max(scores['security'] - 40, 0)
        findings.append({
            'severity': 'critical',
            'category': 'security',
            'line': i,
            'line_end': i,
            'code_snippet': line.strip()[:120],
            'message': 'Use of eval() — potential code injection vulnerability'
        })
    if re.search(r'\bexec\s*\(', line) and language == 'python':
        scores['security'] = max(scores['security'] - 30, 0)
        findings.append({
            'severity': 'critical',
            'category': 'security',
            'line': i,
            'line_end': i,
            'code_snippet': line.strip()[:120],
            'message': 'Use of exec() — potential code injection vulnerability'
        })

# Check for magic numbers (not 0, 1, 2, common ports)
common_numbers = {0, 1, 2, -1, 100, 1000, 10, 80, 443, 8080, 3000, 5000}
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    if stripped.startswith('#') or stripped.startswith('//'):
        continue
    nums = re.findall(r'\b(\d{2,})\b', stripped)
    for n in nums:
        if int(n) not in common_numbers and 'import' not in stripped:
            scores['magic_values'] = max(scores['magic_values'] - 5, 0)
            findings.append({
                'severity': 'info',
                'category': 'magic_values',
                'line': i,
                'line_end': i,
                'code_snippet': stripped[:120],
                'message': f'Magic number {n} — consider using a named constant'
            })
            break  # One per line is enough

# Check for test patterns (match against basename only, not directory path)
basename = os.path.basename(file_path)
is_test_file = bool(re.search(r'(test_|_test\.|\.test\.|\.spec\.)', basename)) or '/tests/' in file_path
has_assert = bool(re.search(r'\b(assert|expect|should|test|describe|it\(|pytest)', content))
if is_test_file or has_assert:
    scores['test_coverage'] = 80
elif line_count > 10:
    scores['test_coverage'] = 0
    findings.append({
        'severity': 'info',
        'category': 'test_coverage',
        'line': None,
        'line_end': None,
        'code_snippet': '',
        'message': 'No test patterns found in this file'
    })

# Check for vague names
vague_names = {'data', 'result', 'temp', 'tmp', 'foo', 'bar', 'baz', 'x', 'y', 'val', 'obj', 'item', 'stuff', 'thing'}
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    if stripped.startswith('#') or stripped.startswith('//') or stripped.startswith('*'):
        continue
    # Look for variable assignments
    if language == 'python':
        m = re.match(r'(\w+)\s*=', stripped)
    else:
        m = re.match(r'(?:let|const|var)\s+(\w+)', stripped)
    if m:
        name = m.group(1)
        if name.lower() in vague_names and len(stripped) > 10:
            scores['naming_quality'] = max(scores['naming_quality'] - 10, 0)
            findings.append({
                'severity': 'info',
                'category': 'naming_quality',
                'line': i,
                'line_end': i,
                'code_snippet': stripped[:120],
                'message': f'Vague variable name \"{name}\" — consider a more descriptive name'
            })

# Check for commented-out code blocks
comment_block_count = 0
in_comment_block = False
for i, line in enumerate(lines, 1):
    stripped = line.strip()
    is_comment = stripped.startswith('#') or stripped.startswith('//')
    if is_comment and len(stripped) > 5:
        # Looks like commented-out code (has code-like patterns)
        if re.search(r'[=\(\)\[\]{};]', stripped):
            if not in_comment_block:
                comment_block_count += 1
                in_comment_block = True
        else:
            in_comment_block = False
    else:
        in_comment_block = False

if comment_block_count > 2:
    scores['dead_code'] = max(scores['dead_code'] - 15 * comment_block_count, 0)
    findings.append({
        'severity': 'info',
        'category': 'dead_code',
        'line': None,
        'line_end': None,
        'code_snippet': '',
        'message': f'{comment_block_count} commented-out code blocks found'
    })

summary = f'Heuristic analysis of {file_path} ({line_count} lines, {language})'

result = {
    'file': file_path,
    'language': language,
    'line_count': line_count,
    'scores': scores,
    'findings': findings[:30],  # Cap findings
    'summary': summary
}

print(json.dumps(result))
" 2>/dev/null
}

# ─── Main analysis loop ──────────────────────────────────────────────
TOTAL=${#FILES[@]}
ANALYZED=0
HAS_LLM="false"

# Check if LLM is available
if [ -n "${ANTHROPIC_API_KEY:-}" ] || [ -n "${OPENAI_API_KEY:-}" ] || command -v openclaw &>/dev/null; then
  HAS_LLM="true"
fi

for file_path in "${FILES[@]}"; do
  ANALYZED=$((ANALYZED + 1))

  # Validate file exists and is readable
  if [ ! -f "$file_path" ]; then
    warn "File not found: $file_path"
    continue
  fi

  if [ ! -r "$file_path" ]; then
    warn "File not readable: $file_path"
    continue
  fi

  # Check file size
  FILE_SIZE=$(wc -c < "$file_path" 2>/dev/null || echo "0")
  if [ "$FILE_SIZE" -gt "$MAX_FILE_SIZE" ]; then
    warn "Skipping $file_path (${FILE_SIZE} bytes > ${MAX_FILE_SIZE} max)"
    continue
  fi

  # Skip empty files
  if [ "$FILE_SIZE" -eq 0 ]; then
    warn "Skipping empty file: $file_path"
    continue
  fi

  LANGUAGE=$(detect_language "$file_path")
  FILE_CONTENT=$(cat "$file_path" 2>/dev/null || echo "")

  if [ "$HAS_LLM" = "true" ]; then
    # Build prompt and call LLM
    PROMPT=$(build_prompt "$file_path" "$FILE_CONTENT" "$LANGUAGE" "$FIX_MODE")
    
    LLM_RESPONSE=$(call_llm "$PROMPT" 2>/dev/null) || {
      warn "LLM call failed for $file_path, falling back to heuristics"
      fallback_analyze "$file_path" "$LANGUAGE"
      continue
    }

    # Parse and validate
    PARSED=$(parse_response "$LLM_RESPONSE" 2>/dev/null) || {
      warn "Failed to parse LLM response for $file_path, falling back to heuristics"
      fallback_analyze "$file_path" "$LANGUAGE"
      continue
    }

    # Validate it has the required fields
    VALID=$(echo "$PARSED" | python3 -c "
import json, sys
try:
    obj = json.load(sys.stdin)
    assert 'scores' in obj
    assert 'findings' in obj
    print('ok')
except:
    print('fail')
" 2>/dev/null)

    if [ "$VALID" = "ok" ]; then
      echo "$PARSED"
    else
      warn "Invalid LLM response structure for $file_path, falling back"
      fallback_analyze "$file_path" "$LANGUAGE"
    fi
  else
    # No LLM — use fallback heuristics
    if [ "$ANALYZED" -eq 1 ]; then
      warn "No LLM available. Using heuristic analysis (set ANTHROPIC_API_KEY or OPENAI_API_KEY for better results)."
    fi
    fallback_analyze "$file_path" "$LANGUAGE"
  fi

  progress "$ANALYZED" "$TOTAL" "files" >&2
done

progress_done >&2
info "Analyzed ${ANALYZED}/${TOTAL} files" >&2
```

### scripts/common.sh

```shell
#!/usr/bin/env bash
# common.sh — Shared utilities for vibe-check skill
# Part of the vibe-check Agent Skill (v0.1.0)

set -euo pipefail

# ─── Resolve SKILL_DIR ───────────────────────────────────────────────
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPTS_DIR="${SKILL_DIR}/scripts"

# ─── Constants ────────────────────────────────────────────────────────
VERSION="0.1.0"
MAX_FILE_SIZE=50000        # Skip files larger than 50KB (probably not hand-written)
MAX_FILES=50               # Max files to analyze in one run
BATCH_SIZE="${VIBE_CHECK_BATCH_SIZE:-3}"  # Files per LLM call (smaller = better analysis)
SUPPORTED_EXTENSIONS="py|ts|tsx|js|jsx|mjs|cjs"

# ─── Sin Categories with Weights ─────────────────────────────────────
# Format: "slug|label|weight|emoji"
SIN_CATEGORIES=(
  "error_handling|Error Handling|20|🛡️"
  "duplication|Copy-Paste Duplication|15|📋"
  "dead_code|Dead Code|10|💀"
  "input_validation|Input Validation|15|🔍"
  "magic_values|Magic Values|10|🔮"
  "test_coverage|Test Coverage|10|🧪"
  "naming_quality|Naming Quality|10|📛"
  "security|Security Smells|10|🔒"
)

# ─── Severity Levels ─────────────────────────────────────────────────
SEVERITY_CRITICAL="critical"
SEVERITY_WARNING="warning"
SEVERITY_INFO="info"

# ─── Color / Grade helpers ───────────────────────────────────────────
letter_grade() {
  local score="$1"
  if [ "$score" -ge 90 ]; then echo "A"
  elif [ "$score" -ge 80 ]; then echo "B"
  elif [ "$score" -ge 70 ]; then echo "C"
  elif [ "$score" -ge 60 ]; then echo "D"
  else echo "F"
  fi
}

grade_color() {
  local grade="$1"
  case "$grade" in
    A) echo "brightgreen" ;;
    B) echo "green" ;;
    C) echo "yellow" ;;
    D) echo "orange" ;;
    F) echo "red" ;;
    *) echo "lightgrey" ;;
  esac
}

verdict_text() {
  local score="$1"
  if [ "$score" -ge 90 ]; then echo "Pristine code. Minimal vibe coding detected. Ship it! 🚀"
  elif [ "$score" -ge 80 ]; then echo "Clean code with minor issues. A few human touches needed."
  elif [ "$score" -ge 70 ]; then echo "Decent code but some lazy patterns crept in. Worth a review pass."
  elif [ "$score" -ge 60 ]; then echo "Noticeable vibe coding. This code needs human attention."
  else echo "Heavy vibe coding detected. This codebase needs serious human review. 🚨"
  fi
}

# ─── Bar chart helper ────────────────────────────────────────────────
bar_chart() {
  local score="${1:-0}"
  local max_width="${2:-10}"
  local blocks
  blocks=$(SCORE_ENV="$score" MAX_WIDTH_ENV="$max_width" python3 -c "import os; print(int(round(int(os.environ['SCORE_ENV']) / 100.0 * int(os.environ['MAX_WIDTH_ENV']))))" 2>/dev/null)
  local bar=""
  for ((i = 0; i < blocks; i++)); do bar+="█"; done
  local remaining=$((max_width - blocks))
  for ((i = 0; i < remaining; i++)); do bar+="░"; done
  echo "$bar"
}

# ─── File discovery ──────────────────────────────────────────────────
# Find supported source files in a directory
discover_files() {
  local target="$1"
  local max_files="${2:-$MAX_FILES}"

  if [ -f "$target" ]; then
    # Single file — just validate extension
    if echo "$target" | grep -qE "\.(${SUPPORTED_EXTENSIONS})$"; then
      echo "$target"
    else
      err "Unsupported file type. Supported: .py, .ts, .tsx, .js, .jsx, .mjs, .cjs"
      return 1
    fi
    return 0
  fi

  if [ -d "$target" ]; then
    find "$target" -type f \( \
      -name "*.py" -o -name "*.ts" -o -name "*.tsx" \
      -o -name "*.js" -o -name "*.jsx" -o -name "*.mjs" -o -name "*.cjs" \
    \) \
      ! -path "*/node_modules/*" \
      ! -path "*/.git/*" \
      ! -path "*/dist/*" \
      ! -path "*/build/*" \
      ! -path "*/__pycache__/*" \
      ! -path "*/.venv/*" \
      ! -path "*/venv/*" \
      ! -path "*/.tox/*" \
      ! -path "*/coverage/*" \
      ! -path "*/.next/*" \
      ! -size +${MAX_FILE_SIZE}c \
      2>/dev/null | sort | head -n "$max_files"
    return 0
  fi

  err "Target not found: $target"
  return 1
}

# ─── Detect language from filename ────────────────────────────────────
detect_language() {
  local file="$1"
  case "$file" in
    *.py)                    echo "python" ;;
    *.ts|*.tsx)              echo "typescript" ;;
    *.js|*.jsx|*.mjs|*.cjs) echo "javascript" ;;
    *)                       echo "unknown" ;;
  esac
}

# ─── Safe JSON extraction (no jq — uses python3) ─────────────────────
json_get() {
  local json="$1"
  local key="$2"
  echo "$json" | KEY_ENV="$key" python3 -c "
import json, sys, os
try:
    data = json.load(sys.stdin)
    val = data.get(os.environ['KEY_ENV'], '')
    if isinstance(val, (list, dict)):
        print(json.dumps(val))
    else:
        print(val if val is not None else '')
except:
    print('')
" 2>/dev/null
}

# ─── Logging ──────────────────────────────────────────────────────────
err() {
  echo "❌ Error: $*" >&2
}

info() {
  echo "ℹ️  $*" >&2
}

warn() {
  echo "⚠️  $*" >&2
}

progress() {
  local current="$1"
  local total="$2"
  local label="${3:-files}"
  if [ -t 2 ]; then
    printf "\r  ⏳ Analyzing %s... %d/%d" "$label" "$current" "$total" >&2
  fi
}

progress_done() {
  if [ -t 2 ]; then
    printf "\r  ✅ Analysis complete!                              \n" >&2
  fi
}

# ─── URL-encode for badge ────────────────────────────────────────────
url_encode_score() {
  local score="$1"
  # shields.io expects %2F for /
  echo "${score}%2F100"
}
```

### scripts/git-diff.sh

```shell
#!/usr/bin/env bash
# git-diff.sh — Extract changed files from git diff for vibe-check analysis
# Parses git diff output and writes individual changed files to a temp directory
#
# Usage: ./git-diff.sh [HEAD~N] [--staged] [--branch BRANCH]
#   Outputs: list of file paths (one per line) that were changed
#
# The script extracts the CURRENT version of changed files (not the diff itself)
# so they can be analyzed by analyze.sh

set -euo pipefail
source "$(dirname "$0")/common.sh"

DIFF_REF="HEAD~1"
STAGED="false"
BRANCH=""

# Parse args
while [[ $# -gt 0 ]]; do
  case "$1" in
    --staged)       STAGED="true"; shift ;;
    --branch)
      if [[ $# -lt 2 || -z "${2:-}" || "${2:-}" =~ ^-- ]]; then
        err "Missing value for --branch"
        exit 1
      fi
      BRANCH="$2"
      shift 2
      ;;
    HEAD~*)         DIFF_REF="$1"; shift ;;
    *)              DIFF_REF="$1"; shift ;;
  esac
done

# Verify we're in a git repo
if ! git rev-parse --is-inside-work-tree &>/dev/null; then
  err "Not inside a git repository."
  exit 1
fi

REPO_ROOT=$(git rev-parse --show-toplevel 2>/dev/null)

# Get list of changed files
CHANGED_FILES=""
if [ "$STAGED" = "true" ]; then
  info "Analyzing staged changes..."
  CHANGED_FILES=$(git diff --cached --name-only --diff-filter=ACMR 2>/dev/null)
elif [ -n "$BRANCH" ]; then
  info "Analyzing changes vs branch: $BRANCH..."
  CHANGED_FILES=$(git diff "$BRANCH"...HEAD --name-only --diff-filter=ACMR 2>/dev/null)
else
  info "Analyzing changes since: $DIFF_REF..."
  CHANGED_FILES=$(git diff "$DIFF_REF" --name-only --diff-filter=ACMR 2>/dev/null)
fi

if [ -z "$CHANGED_FILES" ]; then
  warn "No changed files found for the given diff range."
  exit 0
fi

# Filter to supported languages only
SUPPORTED_COUNT=0
TOTAL_COUNT=0

while IFS= read -r file; do
  [ -z "$file" ] && continue
  TOTAL_COUNT=$((TOTAL_COUNT + 1))
  
  FULL_PATH="${REPO_ROOT}/${file}"
  
  # Check if file still exists (might have been deleted)
  if [ ! -f "$FULL_PATH" ]; then
    continue
  fi

  # Check if it's a supported extension
  if echo "$file" | grep -qE "\.(${SUPPORTED_EXTENSIONS})$"; then
    echo "$FULL_PATH"
    SUPPORTED_COUNT=$((SUPPORTED_COUNT + 1))
  fi
done <<< "$CHANGED_FILES"

info "Found ${SUPPORTED_COUNT} supported files out of ${TOTAL_COUNT} changed files"
```

### scripts/report.sh

```shell
#!/usr/bin/env bash
# report.sh — Generate the vibe-check Markdown report from analysis JSON
# Reads JSON lines (one per analyzed file) from stdin
# Outputs a beautiful Markdown scorecard
#
# Usage: cat analysis_results.jsonl | ./report.sh [--target PATH] [--fix]

set -euo pipefail
source "$(dirname "$0")/common.sh"

TARGET="${1:-.}"
FIX_MODE="false"

# Parse args
for arg in "$@"; do
  case "$arg" in
    --fix)     FIX_MODE="true" ;;
    --target)  : ;;  # handled positionally
    *)         TARGET="$arg" ;;
  esac
done

# Read all analysis results from stdin
RESULTS_FILE=$(mktemp)
trap "rm -f '$RESULTS_FILE'" EXIT
cat > "$RESULTS_FILE"

# Validate we have results
LINE_COUNT=$(wc -l < "$RESULTS_FILE" | tr -d ' ')
if [ "$LINE_COUNT" -eq 0 ]; then
  err "No analysis results to report on."
  exit 1
fi

# Generate report using Python
RESULTS_FILE_ENV="$RESULTS_FILE" TARGET_ENV="$TARGET" FIX_MODE_ENV="$FIX_MODE" python3 -c "
import json, sys, os

results_file = os.environ['RESULTS_FILE_ENV']
target = os.environ['TARGET_ENV']
fix_mode = os.environ.get('FIX_MODE_ENV', 'false') == 'true'

# Read analysis results
results = []
with open(results_file) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if 'error' not in obj:
                results.append(obj)
        except json.JSONDecodeError:
            pass

if not results:
    print('❌ No valid analysis results found.')
    sys.exit(0)

# ═══════════════════════════════════════════════════════════════════
# COMPUTE SCORES
# ═══════════════════════════════════════════════════════════════════

category_weights = {
    'error_handling': 0.20,
    'duplication': 0.15,
    'dead_code': 0.10,
    'input_validation': 0.15,
    'magic_values': 0.10,
    'test_coverage': 0.10,
    'naming_quality': 0.10,
    'security': 0.10,
}

category_labels = {
    'error_handling': 'Error Handling',
    'duplication': 'Duplication',
    'dead_code': 'Dead Code',
    'input_validation': 'Input Validation',
    'magic_values': 'Magic Values',
    'test_coverage': 'Test Coverage',
    'naming_quality': 'Naming Quality',
    'security': 'Security',
}

category_emoji = {
    'error_handling': '🛡️',
    'duplication': '📋',
    'dead_code': '💀',
    'input_validation': '🔍',
    'magic_values': '🔮',
    'test_coverage': '🧪',
    'naming_quality': '📛',
    'security': '🔒',
}

# Compute per-file weighted scores
file_scores = []
for r in results:
    scores = r.get('scores', {})
    line_count = r.get('line_count', 1)
    # Weighted score for this file
    ws = 0
    for cat, weight in category_weights.items():
        ws += scores.get(cat, 50) * weight
    file_scores.append({
        'file': r['file'],
        'language': r.get('language', 'unknown'),
        'line_count': line_count,
        'weighted_score': round(ws),
        'scores': scores,
        'findings': r.get('findings', []),
        'summary': r.get('summary', ''),
    })

# Overall score: weighted average by line count (complexity proxy)
total_lines = sum(f['line_count'] for f in file_scores)
if total_lines > 0:
    overall_score = round(sum(f['weighted_score'] * f['line_count'] for f in file_scores) / total_lines)
else:
    overall_score = round(sum(f['weighted_score'] for f in file_scores) / len(file_scores))

overall_score = max(0, min(100, overall_score))

# Letter grade
if overall_score >= 90: grade = 'A'
elif overall_score >= 80: grade = 'B'
elif overall_score >= 70: grade = 'C'
elif overall_score >= 60: grade = 'D'
else: grade = 'F'

# Grade color for badge
grade_colors = {'A': 'brightgreen', 'B': 'green', 'C': 'yellow', 'D': 'orange', 'F': 'red'}
badge_color = grade_colors.get(grade, 'lightgrey')

# Verdict
if overall_score >= 90: verdict = 'Pristine code. Minimal vibe coding detected. Ship it! 🚀'
elif overall_score >= 80: verdict = 'Clean code with minor issues. A few human touches needed.'
elif overall_score >= 70: verdict = 'Decent code but some lazy patterns crept in. Worth a review pass.'
elif overall_score >= 60: verdict = 'Noticeable vibe coding. This code needs human attention.'
else: verdict = 'Heavy vibe coding detected. This codebase needs serious human review. 🚨'

# Aggregate category scores across all files (weighted by line count)
agg_scores = {}
agg_issues = {}
for cat in category_weights:
    if total_lines > 0:
        agg_scores[cat] = round(sum(f['scores'].get(cat, 50) * f['line_count'] for f in file_scores) / total_lines)
    else:
        agg_scores[cat] = round(sum(f['scores'].get(cat, 50) for f in file_scores) / len(file_scores))
    # Count findings in this category
    agg_issues[cat] = sum(len([fn for fn in f['findings'] if fn.get('category') == cat]) for f in file_scores)

# Collect all findings sorted by severity
all_findings = []
for f in file_scores:
    for fn in f['findings']:
        fn['_file'] = f['file']
        all_findings.append(fn)

severity_order = {'critical': 0, 'warning': 1, 'info': 2}
all_findings.sort(key=lambda x: severity_order.get(x.get('severity', 'info'), 3))

critical_findings = [f for f in all_findings if f.get('severity') == 'critical']
warning_findings = [f for f in all_findings if f.get('severity') == 'warning']
info_findings = [f for f in all_findings if f.get('severity') == 'info']

# ═══════════════════════════════════════════════════════════════════
# RENDER REPORT
# ═══════════════════════════════════════════════════════════════════

print()
print('# 🎭 Vibe Check Report')
print()
print(f'**Project:** \`{target}\`')
print(f'**Score:** {overall_score}/100 (Grade: {grade})')
print(f'**Files analyzed:** {len(results)}')
print(f'**Total lines:** {total_lines:,}')
print(f'**Verdict:** {verdict}')
print()

# Badge
badge_score = str(overall_score)
badge_url = f'https://img.shields.io/badge/vibe--score-{badge_score}%2F100-{badge_color}'
print(f'![Vibe Score]({badge_url})')
print()
print(f'\`\`\`markdown')
print(f'![Vibe Score]({badge_url})')
print(f'\`\`\`')
print()

# ─── Score Breakdown Table ────────────────────────────────────────
print('## 📊 Score Breakdown')
print()
print('| Category | Score | Weight | Issues |')
print('|----------|:-----:|:------:|:------:|')

for cat in ['error_handling', 'duplication', 'dead_code', 'input_validation', 'magic_values', 'test_coverage', 'naming_quality', 'security']:
    label = category_labels[cat]
    emoji = category_emoji[cat]
    score = agg_scores[cat]
    weight = int(category_weights[cat] * 100)
    issues = agg_issues[cat]
    print(f'| {emoji} {label} | {score} | {weight}% | {issues} |')

print()

# ─── Category Bars ───────────────────────────────────────────────
print('## 📈 Category Bars')
print()
print('\`\`\`')
for cat in ['error_handling', 'duplication', 'dead_code', 'input_validation', 'magic_values', 'test_coverage', 'naming_quality', 'security']:
    label = category_labels[cat]
    score = agg_scores[cat]
    bar_width = 20
    blocks = round(score / 100 * bar_width)
    bar = '█' * blocks + '░' * (bar_width - blocks)
    print(f'{label:<20s} {bar} {score:>3d}/100')
print('\`\`\`')
print()

# ─── Top Findings ────────────────────────────────────────────────
print('## 🔍 Top Findings')
print()

finding_num = 0

if critical_findings:
    print('### 🔴 Critical')
    print()
    for f in critical_findings[:10]:
        finding_num += 1
        file_ref = f.get('_file', '?')
        line = f.get('line')
        line_end = f.get('line_end')
        snippet = f.get('code_snippet', '')
        msg = f.get('message', '')
        
        loc = file_ref
        if line:
            if line_end and line_end != line:
                loc = f'{file_ref}:{line}-{line_end}'
            else:
                loc = f'{file_ref}:{line}'
        
        snippet_display = f' — \`{snippet}\`' if snippet else ''
        print(f'{finding_num}. **{loc}**{snippet_display} — {msg}')
    print()

if warning_findings:
    print('### 🟡 Warning')
    print()
    for f in warning_findings[:15]:
        finding_num += 1
        file_ref = f.get('_file', '?')
        line = f.get('line')
        line_end = f.get('line_end')
        snippet = f.get('code_snippet', '')
        msg = f.get('message', '')
        
        loc = file_ref
        if line:
            if line_end and line_end != line:
                loc = f'{file_ref}:{line}-{line_end}'
            else:
                loc = f'{file_ref}:{line}'
        
        snippet_display = f' — \`{snippet}\`' if snippet else ''
        print(f'{finding_num}. **{loc}**{snippet_display} — {msg}')
    print()

if info_findings and finding_num < 20:
    print('### 🔵 Info')
    print()
    remaining = 20 - finding_num
    for f in info_findings[:remaining]:
        finding_num += 1
        file_ref = f.get('_file', '?')
        line = f.get('line')
        snippet = f.get('code_snippet', '')
        msg = f.get('message', '')
        
        loc = f'{file_ref}:{line}' if line else file_ref
        snippet_display = f' — \`{snippet}\`' if snippet else ''
        print(f'{finding_num}. **{loc}**{snippet_display} — {msg}')
    print()

if finding_num == 0:
    print('✨ No significant findings! This code looks clean.')
    print()

# ─── Per-File Breakdown ──────────────────────────────────────────
if len(file_scores) > 1:
    print('## 📁 Per-File Breakdown')
    print()
    print('| File | Score | Grade | Lines | Top Issue |')
    print('|------|:-----:|:-----:|------:|-----------|')
    
    sorted_files = sorted(file_scores, key=lambda x: x['weighted_score'])
    for f in sorted_files:
        fs = f['weighted_score']
        fg = 'A' if fs >= 90 else 'B' if fs >= 80 else 'C' if fs >= 70 else 'D' if fs >= 60 else 'F'
        top_issue = ''
        if f['findings']:
            top = f['findings'][0]
            top_issue = top.get('message', '')[:50]
            if len(top.get('message', '')) > 50:
                top_issue += '...'
        
        # Shorten file path for display
        file_display = f['file']
        if len(file_display) > 40:
            file_display = '...' + file_display[-37:]
        
        print(f'| \`{file_display}\` | {fs} | {fg} | {f[\"line_count\"]} | {top_issue} |')
    print()

# ─── Fix Mode ────────────────────────────────────────────────────
if fix_mode:
    fixes = [f for f in all_findings if f.get('fix')]
    if fixes:
        print('## 🔧 Suggested Fixes')
        print()
        for i, f in enumerate(fixes[:15], 1):
            file_ref = f.get('_file', '?')
            line = f.get('line', '?')
            msg = f.get('message', '')
            fix = f.get('fix', '')
            
            print(f'### Fix #{i}: {file_ref}:{line}')
            print(f'> {msg}')
            print()
            print('\`\`\`diff')
            # Clean up the fix string (handle escaped newlines)
            fix_clean = fix.replace('\\\\n', '\n') if '\\\\n' in fix else fix
            print(fix_clean)
            print('\`\`\`')
            print()
    else:
        print('## 🔧 Suggested Fixes')
        print()
        print('No automated fixes were generated for this run.')
        print('Tip: this can happen in heuristic fallback mode or when the model returned findings without patch output.')
        print()

# ─── Summary ─────────────────────────────────────────────────────
total_findings = len(all_findings)
print('---')
print()
print(f'*🎭 Vibe Check v{\"0.1.0\"} — {total_findings} findings across {len(results)} files*')
print(f'*Badge for your README:* \`![Vibe Score]({badge_url})\`')
print()
" 2>/dev/null
```

### scripts/vibe-check.sh

```shell
#!/usr/bin/env bash
# vibe-check.sh — Main entry point for the Vibe Check skill
# Audits code for "vibe coding sins" — patterns that indicate AI-generated
# code was accepted without proper review. Produces a scored report card.
#
# Usage:
#   ./vibe-check.sh FILE                    Analyze a single file
#   ./vibe-check.sh DIRECTORY               Scan directory recursively
#   ./vibe-check.sh --diff [HEAD~N]         Analyze git diff changes
#   ./vibe-check.sh --staged                Analyze staged changes
#   ./vibe-check.sh --fix FILE|DIRECTORY    Include fix suggestions
#
# Environment:
#   ANTHROPIC_API_KEY or OPENAI_API_KEY — for LLM-powered analysis
#   VIBE_CHECK_BATCH_SIZE — files per LLM call (default: 3)

set -euo pipefail
source "$(dirname "$0")/common.sh"

# ─── Argument parsing ────────────────────────────────────────────────
TARGET=""
DIFF_MODE="false"
DIFF_REF="HEAD~1"
STAGED_MODE="false"
BRANCH=""
FIX_MODE="false"
OUTPUT_FILE=""
MAX_FILES_ARG="$MAX_FILES"

show_help() {
  cat <<'EOF'

  🎭 Vibe Check v0.1.0 — Audit Code for Vibe Coding Sins
  ═══════════════════════════════════════════════════════

  USAGE:
    vibe-check FILE                 Analyze a single Python/JS/TS file
    vibe-check DIRECTORY            Scan directory recursively
    vibe-check --diff [HEAD~N]      Analyze files changed in git diff
    vibe-check --staged             Analyze git staged changes
    vibe-check --fix FILE|DIR       Include suggested fixes (unified diff)

  OPTIONS:
    --diff [REF]       Analyze changed files since REF (default: HEAD~1)
    --staged           Analyze staged changes only
    --branch BRANCH    Compare against branch
    --fix              Generate fix suggestions for each finding
    --output FILE      Write report to file instead of stdout
    --max-files N      Max files to analyze (default: 50)
    --help             Show this help

  EXAMPLES:
    vibe-check src/                        # Scan entire src directory
    vibe-check app.py                      # Check a single file
    vibe-check --diff HEAD~5              # Check last 5 commits
    vibe-check --fix src/utils/           # With fix suggestions
    vibe-check --diff --fix --output report.md

  LANGUAGES (v1):
    Python (.py), TypeScript (.ts, .tsx), JavaScript (.js, .jsx, .mjs, .cjs)

  ENVIRONMENT:
    ANTHROPIC_API_KEY   For LLM-powered analysis (recommended)
    OPENAI_API_KEY      Alternative LLM provider
    (Falls back to heuristic analysis if neither is set)

  SCORING:
    A (90-100)  Pristine       B (80-89)  Clean
    C (70-79)   Decent         D (60-69)  Needs Work
    F (<60)     Heavy Vibe Coding

EOF
}

require_option_value() {
  local flag="$1"
  local value="${2:-}"
  if [[ -z "$value" || "$value" =~ ^-- ]]; then
    err "Missing value for ${flag}"
    exit 1
  fi
}

# Parse arguments
while [[ $# -gt 0 ]]; do
  case "$1" in
    --help|-h)
      show_help
      exit 0
      ;;
    --diff)
      DIFF_MODE="true"
      shift
      # Check if next arg looks like a ref (not a flag)
      if [[ $# -gt 0 && ! "$1" =~ ^-- ]]; then
        DIFF_REF="$1"
        shift
      fi
      ;;
    --staged)
      DIFF_MODE="true"
      STAGED_MODE="true"
      shift
      ;;
    --branch)
      DIFF_MODE="true"
      require_option_value "--branch" "${2:-}"
      BRANCH="$2"
      shift 2
      ;;
    --fix)
      FIX_MODE="true"
      shift
      ;;
    --output|-o)
      require_option_value "--output" "${2:-}"
      OUTPUT_FILE="$2"
      shift 2
      ;;
    --max-files)
      require_option_value "--max-files" "${2:-}"
      if [[ ! "$2" =~ ^[1-9][0-9]*$ ]]; then
        err "--max-files must be a positive integer, got: $2"
        exit 1
      fi
      MAX_FILES_ARG="$2"
      shift 2
      ;;
    -*)
      warn "Unknown option: $1"
      shift
      ;;
    *)
      TARGET="$1"
      shift
      ;;
  esac
done

# ─── Validate inputs ─────────────────────────────────────────────────
if [ "$DIFF_MODE" = "false" ] && [ -z "$TARGET" ]; then
  err "No target specified. Provide a file, directory, or use --diff."
  echo "" >&2
  show_help >&2
  exit 1
fi

# ─── Discover files to analyze ───────────────────────────────────────
FILES_LIST=$(mktemp)
trap "rm -f '$FILES_LIST'" EXIT

if [ "$DIFF_MODE" = "true" ]; then
  # Git diff mode
  DIFF_ARGS=()
  if [ "$STAGED_MODE" = "true" ]; then
    DIFF_ARGS+=("--staged")
  elif [ -n "$BRANCH" ]; then
    DIFF_ARGS+=("--branch" "$BRANCH")
  else
    DIFF_ARGS+=("$DIFF_REF")
  fi
  
  bash "${SCRIPTS_DIR}/git-diff.sh" "${DIFF_ARGS[@]}" > "$FILES_LIST" 2>/dev/null || {
    err "Failed to get git diff files. Are you in a git repository?"
    exit 1
  }
  
  # Use target as display path or fallback to git root
  if [ -z "$TARGET" ]; then
    TARGET=$(git rev-parse --show-toplevel 2>/dev/null || echo ".")
  fi
else
  # File or directory mode
  discover_files "$TARGET" "$MAX_FILES_ARG" > "$FILES_LIST" 2>/dev/null || {
    err "Failed to discover files in: $TARGET"
    exit 1
  }
fi

FILE_COUNT=$(wc -l < "$FILES_LIST" | tr -d ' ')

if [ "$FILE_COUNT" -eq 0 ]; then
  err "No supported files found (Python, TypeScript, JavaScript)."
  info "Supported extensions: .py, .ts, .tsx, .js, .jsx, .mjs, .cjs"
  exit 1
fi

info "Found ${FILE_COUNT} file(s) to analyze"

# ─── Run analysis ────────────────────────────────────────────────────
ANALYSIS_FILE=$(mktemp)
trap "rm -f '$FILES_LIST' '$ANALYSIS_FILE'" EXIT

ANALYZE_ARGS=()
if [ "$FIX_MODE" = "true" ]; then
  ANALYZE_ARGS+=("--fix")
fi

# Read files and pass to analyzer
while IFS= read -r file; do
  [ -z "$file" ] && continue
  ANALYZE_ARGS+=("$file")
done < "$FILES_LIST"

bash "${SCRIPTS_DIR}/analyze.sh" "${ANALYZE_ARGS[@]}" > "$ANALYSIS_FILE" 2>/dev/null || {
  # analyzer may have partial results — continue if we have any
  if [ ! -s "$ANALYSIS_FILE" ]; then
    err "Analysis failed and produced no results."
    exit 1
  fi
  warn "Analysis completed with some errors (partial results)"
}

RESULT_COUNT=$(wc -l < "$ANALYSIS_FILE" | tr -d ' ')
if [ "$RESULT_COUNT" -eq 0 ]; then
  err "Analysis produced no results."
  exit 1
fi

info "Analyzed ${RESULT_COUNT} file(s), generating report..."

# ─── Generate report ─────────────────────────────────────────────────
REPORT_ARGS=("$TARGET")
if [ "$FIX_MODE" = "true" ]; then
  REPORT_ARGS+=("--fix")
fi

if [ -n "$OUTPUT_FILE" ]; then
  cat "$ANALYSIS_FILE" | bash "${SCRIPTS_DIR}/report.sh" "${REPORT_ARGS[@]}" > "$OUTPUT_FILE"
  info "Report written to: $OUTPUT_FILE"
  
  # Print summary to stderr
  SCORE=$(cat "$ANALYSIS_FILE" | python3 -c "
import json, sys
results = [json.loads(l) for l in sys.stdin if l.strip()]
weights = {'error_handling':0.20,'duplication':0.15,'dead_code':0.10,'input_validation':0.15,'magic_values':0.10,'test_coverage':0.10,'naming_quality':0.10,'security':0.10}
total_lines = sum(r.get('line_count',1) for r in results)
if total_lines > 0:
    score = sum(sum(r.get('scores',{}).get(c,50)*w for c,w in weights.items()) * r.get('line_count',1) for r in results) / total_lines
else:
    score = 50
print(round(max(0,min(100,score))))
" 2>/dev/null || echo "??")
  info "🎭 Vibe Score: ${SCORE}/100"
else
  cat "$ANALYSIS_FILE" | bash "${SCRIPTS_DIR}/report.sh" "${REPORT_ARGS[@]}"
fi
```

### test_samples/bad_api.py

```python
"""API handler for user management."""
import os, sys, json, re, time, random
import sqlite3

password = "admin123"
API_URL = "http://localhost:8080"

def process(data):
    result = eval(data["query"])
    return result

def get_user(x):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {x}"
    cursor.execute(query)
    result = cursor.fetchone()
    return result

def handle_request(data):
    # result = old_handler(data)
    # if result:
    #     return result
    
    temp = data.get("action")
    if temp == "login":
        val = data["username"]
        result = get_user(val)
        if result:
            return {"status": 200, "data": result}
        return {"status": 404}
    elif temp == "signup":
        val = data["email"]
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute(f"INSERT INTO users (email) VALUES ('{val}')")
        conn.commit()
        return {"status": 200}
    elif temp == "delete":
        val = data["id"]
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM users WHERE id = {val}")
        conn.commit()
        return {"status": 200}

def process_batch(items):
    results = []
    for item in items:
        temp = item.get("type")
        if temp == "a":
            data = item.get("payload")
            result = handle_request(data)
            results.append(result)
        elif temp == "b":
            data = item.get("payload")
            result = handle_request(data)
            results.append(result)
        elif temp == "c":
            data = item.get("payload")
            result = handle_request(data)
            results.append(result)
    return results

def send_email(data):
    import smtplib
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.login("admin@example.com", "secretpass123")
    server.sendmail("admin@example.com", data["to"], data["body"])
    
token = "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

def calculate_score(x):
    if x > 90:
        return "A"
    if x > 80:
        return "B"
    if x > 70:
        return "C"
    if x > 60:
        return "D"
    return "F"
```

### test_samples/decent_utils.py

```python
"""Utility functions for data processing."""
from typing import List, Optional, Dict, Any
import logging
import hashlib

logger = logging.getLogger(__name__)

MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
HASH_ALGORITHM = "sha256"


class ValidationError(Exception):
    """Raised when input validation fails."""
    pass


def validate_email(email: str) -> bool:
    """Validate an email address format.
    
    Args:
        email: The email address to validate.
        
    Returns:
        True if the email is valid, False otherwise.
    """
    if not isinstance(email, str):
        raise ValidationError(f"Expected string, got {type(email).__name__}")
    
    if not email or len(email) > 254:
        return False
    
    parts = email.split("@")
    if len(parts) != 2:
        return False
    
    local_part, domain = parts
    if not local_part or not domain:
        return False
    
    if "." not in domain:
        return False
    
    return True


def hash_password(password: str, salt: Optional[str] = None) -> Dict[str, str]:
    """Hash a password with a salt using SHA-256.
    
    Args:
        password: The plaintext password to hash.
        salt: Optional salt. Generated if not provided.
        
    Returns:
        Dict with 'hash' and 'salt' keys.
        
    Raises:
        ValidationError: If password is empty or too short.
    """
    if not password:
        raise ValidationError("Password cannot be empty")
    
    if len(password) < 8:
        raise ValidationError("Password must be at least 8 characters")
    
    if salt is None:
        salt = hashlib.sha256(str(id(password)).encode()).hexdigest()[:16]
    
    salted = f"{salt}{password}".encode("utf-8")
    hashed = hashlib.sha256(salted).hexdigest()
    
    return {"hash": hashed, "salt": salt}


def retry_operation(
    func,
    max_retries: int = MAX_RETRIES,
    timeout: int = DEFAULT_TIMEOUT,
) -> Any:
    """Retry an operation with exponential backoff.
    
    Args:
        func: Callable to retry.
        max_retries: Maximum number of retry attempts.
        timeout: Timeout per attempt in seconds.
        
    Returns:
        The result of the function call.
        
    Raises:
        Exception: The last exception if all retries fail.
    """
    last_error = None
    
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as exc:
            last_error = exc
            logger.warning(
                "Attempt %d/%d failed: %s",
                attempt + 1,
                max_retries,
                str(exc),
            )
            if attempt < max_retries - 1:
                import time
                wait_time = 2 ** attempt
                time.sleep(wait_time)
    
    raise last_error


def safe_parse_json(raw: str) -> Optional[Dict]:
    """Safely parse a JSON string.
    
    Args:
        raw: The raw JSON string to parse.
        
    Returns:
        Parsed dict or None if parsing fails.
    """
    if not isinstance(raw, str):
        logger.error("Expected string input, got %s", type(raw).__name__)
        return None
    
    try:
        import json
        return json.loads(raw)
    except (json.JSONDecodeError, ValueError) as exc:
        logger.warning("Failed to parse JSON: %s", str(exc))
        return None
```

