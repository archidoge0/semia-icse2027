---
name: openai-codex-operator
description: Run OpenAI Codex CLI from OpenClaw for coding tasks in a target project directory. Use when the user asks OpenClaw to use Codex for implementation, debugging, refactoring, review, or scripted coding workflows.
---

# OpenAI Codex Operator

Use this skill to reliably call Codex CLI from OpenClaw.

## Core rules

1. Verify Codex CLI exists (`codex --version`) before first task.
2. Always run Codex through OpenClaw `exec` with `pty:true`.
3. Always set explicit `workdir` to the target repository.
4. For long tasks, use `background:true` and track via `process`.
5. Report clear milestones: started, waiting-input, finished/failed.

## Execution patterns

### One-shot coding task

Use:
- `exec.command`: `codex exec "<task>"`
- `exec.pty`: `true`
- `exec.workdir`: `<repo path>`

### Interactive session

Use:
- `exec.command`: `codex`
- `exec.pty`: `true`
- `exec.workdir`: `<repo path>`

### Long-running background task

1. Start with `exec(background:true, pty:true, workdir, command:"codex exec ...")`
2. Record returned `sessionId`.
3. Poll with `process action:poll`.
4. Read output with `process action:log`.
5. If Codex asks for input, use `process action:submit`.

## Recommended prompts

- "Implement <feature> with tests, run tests, and summarize changed files."
- "Find root cause for failing CI in this repo and propose minimal fix."
- "Review current branch diff and list high-risk issues first."

## Guardrails

- Do not claim files were changed unless logs show completion.
- If `codex` is missing or auth fails, return exact remediation steps.
- Keep OpenClaw tool config (`pty/workdir/background`) separate from CLI args.

## References

- `references/codex-doc-summary.md`
- `references/codex-usage-recipes.md`
- `scripts/run-codex-example.sh`

## [Additional Markdown]

### references/codex-doc-summary.md

# OpenAI Codex docs summary (from developers.openai.com/codex)

Reviewed pages:
- https://developers.openai.com/codex
- https://developers.openai.com/codex/cli
- https://developers.openai.com/codex/quickstart

## Confirmed points

- Codex is OpenAI's coding agent for software development.
- Codex can write code, understand unfamiliar codebases, review code, debug/fix issues, and automate repetitive engineering tasks.
- Codex CLI runs locally in terminal and can read/change/run code in selected directory.
- Install command: `npm i -g @openai/codex`
- Run command: `codex`
- One-shot scripting path is supported via `codex exec`.
- First run requires sign-in (ChatGPT account or API key).
- CLI docs mention interactive mode, model/reasoning controls, image input, local review, web search, Codex Cloud tasks, MCP, approval modes.

## Operational implication for OpenClaw

When OpenClaw invokes Codex:
1. set `workdir` to target repo,
2. keep `pty:true`,
3. choose foreground/background mode per task length,
4. stream/check logs for verifiable completion.

### references/codex-usage-recipes.md

# Codex usage recipes in OpenClaw

## 1) Quick implementation

- Tool: `exec`
- Params:
  - `pty:true`
  - `workdir:/path/to/repo`
  - `command:"codex exec \"Implement X and add tests\""`

## 2) Code review pass

- Tool: `exec`
- Params:
  - `pty:true`
  - `workdir:/path/to/repo`
  - `command:"codex exec \"Review current changes and list critical issues\""`

## 3) Long task with monitoring

- Start:
  - `exec(background:true, pty:true, workdir, command:"codex exec \"...\"")`
- Monitor:
  - `process list`
  - `process poll <sessionId>`
  - `process log <sessionId>`
- Interact:
  - `process submit <sessionId> "yes"`
- Stop if needed:
  - `process kill <sessionId>`

## Common failures

- `codex: command not found`
  - Install: `npm i -g @openai/codex`
- auth/login errors
  - Re-run `codex` and complete login flow (ChatGPT account or API key).
- wrong repo modified
  - Ensure `exec.workdir` points to intended project.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cecwxf",
  "slug": "openai-codex-operator",
  "displayName": "OpenAI Codex Operator",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771303840016,
    "commit": "https://github.com/openclaw/skills/commit/c946834747f270e69128675a54c787f01ea7bfdd"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771303624786,
      "commit": "https://github.com/openclaw/skills/commit/9782099b7310abe6cb2cf6279211b8c2a6ac56ab"
    }
  ]
}
```

### scripts/run-codex-example.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
# ./scripts/run-codex-example.sh /path/to/repo "Implement X and add tests"

PROJECT_DIR="${1:-}"
TASK="${2:-}"

if [[ -z "$PROJECT_DIR" || -z "$TASK" ]]; then
  echo "Usage: $0 <project_dir> <task>"
  exit 1
fi

if ! command -v codex >/dev/null 2>&1; then
  echo "Error: codex not found. Install with: npm i -g @openai/codex"
  exit 1
fi

cd "$PROJECT_DIR"
codex exec "$TASK"
```

