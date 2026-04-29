---
name: soulforge
description: "Dispatch multi-step coding workflows to Claude Code CLI or Codex CLI from YAML definitions via a persistent background daemon. Use when: (1) implementing a feature end-to-end, (2) running bugfix workflows with human checkpoints, (3) delegating coding tasks in the background, (4) managing custom workflows (list/show/create). Requires @ghostwater/soulforge."
repository: "https://github.com/ghostwater-ai/soulforge"
metadata:
  {
    "openclaw":
      {
        "emoji": "🔥",
        "requires":
          {
            "bins": ["soulforge", "gh"],
            "env": ["GITHUB_TOKEN or gh auth login"],
            "optional_bins": ["claude", "codex"],
          },
        "install":
          [
            {
              "id": "npm",
              "kind": "npm",
              "package": "@ghostwater/soulforge",
              "global": true,
              "bins": ["soulforge"],
              "label": "Install Soulforge CLI (npm)",
            },
          ],
      },
  }
---

# Soulforge

Daemon-based workflow engine for coding workflows with optional human checkpoints.

## Key Updates (current behavior)

- `--workdir` is required for `soulforge run`.
- Built-in workflows: `feature-dev`, `bugfix`.
- Custom workflow management is available via:
  - `soulforge workflow list`
  - `soulforge workflow show <name>`
  - `soulforge workflow create <name> [--from <template>] [--force]`
- Workflow resolution supports built-ins + custom workflows + path fallback.
- Structured-output steps use schema-driven completion (`soulforge complete`) with runner-injected completion instructions.
- Legacy `expects` text gating is deprecated/removed from runtime behavior.
- Bugfix PR step prompt is idempotent (reuse existing PR if present before create).

## Quick Start

```bash
npm install -g @ghostwater/soulforge
soulforge daemon start
```

## Run a Workflow

```bash
soulforge run feature-dev "Implement issue #123" --workdir /path/to/repo
```

Common options:

```bash
--executor codex-cli|claude-code
--model <model-name>
--callback-url <url>
--callback-exec '<shell command>'
--no-callback
```

## Checkpoints

```bash
soulforge status
soulforge approve <run-id>
soulforge reject <run-id> --reason "..."
```

## Custom Workflows

```bash
soulforge workflow list
soulforge workflow show feature-dev
soulforge workflow create my-workflow --from feature-dev
```

Custom workflows live in `~/.soulforge/workflows/`.

## Structured Completion Contract

For structured steps, Soulforge injects completion instructions that require:

```bash
soulforge complete --run-id <id> --step-id <id> --data '<json>'
```

`<json>` must satisfy the step `output_schema`.

## Monitoring & Lifecycle

```bash
soulforge status [query]
soulforge runs
soulforge events --run <id>
soulforge logs 100

soulforge cancel <run-id>
soulforge resume <run-id>

soulforge daemon start
soulforge daemon stop
soulforge daemon status
```

## Security / External Effects

- Coding executors may send repository content to model providers.
- `gh` is used for PR operations.
- Callback endpoints receive run/step metadata you configure.

Only run on repos/endpoints you trust.

## References

- Workflow format: [references/workflow-format.md](references/workflow-format.md)

## [Additional Markdown]

### references/workflow-format.md

# Workflow YAML Format

Workflows live in `workflows/<name>/workflow.yml` inside the Soulforge install directory.

## Schema

```yaml
id: my-workflow           # unique identifier
name: My Workflow         # display name
version: 1
description: |
  What this workflow does.

defaults:                 # applied to all steps unless overridden
  executor: claude-code   # claude-code | codex | openclaw | self
  model: opus             # model passed to executor CLI
  timeout: 600            # seconds per step
  max_retries: 2

steps:
  - id: step-name
    executor: claude-code        # override default executor
    model: opus                  # override default model
    workdir: "{{workdir}}"       # working directory for this step
    type: single                 # single (default) or loop
    timeout: 300                 # override default timeout
    max_retries: 1
    input: |                     # prompt sent to executor
      Instructions with {{template_variables}}.
      Reply with:
      STATUS: done
    expects: "STATUS: done"      # string the output must contain
    on_reject:                   # for self (checkpoint) steps
      reset_to: plan             # reset pipeline to this step on reject
    on_fail:                     # optional failure handling
      retry_step: step-name      # which step to retry
      max_retries: 3
      escalate_to: review-step   # checkpoint on exhaustion
```

## Executor Types

| Executor | What it does |
|----------|-------------|
| `claude-code` | Runs Claude Code CLI (`claude`) with the step's input as prompt. Passes `--model` flag. |
| `codex` | Runs Codex CLI with the step's input. |
| `openclaw` | Sends to an OpenClaw sub-agent session (stub — not yet implemented). |
| `self` | **Human checkpoint.** Pauses the run and waits for `soulforge approve` or `soulforge reject`. |

## Template Variables

Steps can use `{{variable}}` placeholders. Built-in variables:

| Variable | Source |
|----------|--------|
| `{{task}}` | The task string passed to `soulforge run` |
| `{{workdir}}` | The working directory for this run |
| `{{branch}}` | The git branch name |
| `{{build_cmd}}` | From `--var build_cmd=…` |
| `{{test_cmd}}` | From `--var test_cmd=…` |
| `{{run_id}}` | The unique run ID |
| `{{rejection_feedback}}` | Feedback from a rejected checkpoint (when looping back via `on_reject`) |

Custom variables are passed via `--var key=value` flags.

Step outputs are also available as variables in subsequent steps. For example, if the `plan` step outputs `STORIES_JSON: [...]`, later steps can reference `{{stories_json}}`.

## Loop Steps

For iterating over a list (e.g., implementing multiple stories):

```yaml
- id: implement
  type: loop
  loop:
    over: stories              # variable containing the array
    completion: all_done       # complete when all items done
    fresh_session: true        # new executor session per iteration
    verify_each: true          # run verify step after each iteration
    verify_step: verify        # which step to use for verification
  input: |
    CURRENT STORY: {{current_story}}
    COMPLETED: {{completed_stories}}
    REMAINING: {{stories_remaining}}
```

## Example: Feature Development

The built-in `feature-dev` workflow implements a full development pipeline:

1. **plan** (claude-code) — decompose task into ordered user stories
2. **review-plan** (self) — human reviews the plan; reject loops back to re-plan with feedback
3. **implement** (claude-code, loop) — implement each story, verified individually
4. **verify** (claude-code) — verify each story's acceptance criteria
5. **test** (claude-code) — run integration/E2E tests
6. **pr** (claude-code) — create pull request with `gh pr create`
7. **final-review** (self) — human reviews PR before merge

All steps use `model: opus` by default.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jamesrp13",
  "slug": "soulforge",
  "displayName": "Soulforge",
  "latest": {
    "version": "0.8.0",
    "publishedAt": 1771918919660,
    "commit": "https://github.com/openclaw/skills/commit/e891cf60475673e391d60b145d6faa6fa8c19dd5"
  },
  "history": [
    {
      "version": "0.7.0",
      "publishedAt": 1771655957835,
      "commit": "https://github.com/openclaw/skills/commit/2c8dc3d54286fe7a29aa7f8b792fbfe63097b6a1"
    },
    {
      "version": "0.6.0",
      "publishedAt": 1771480998363,
      "commit": "https://github.com/openclaw/skills/commit/d0c7034d583fdd506be2f9765c7140dd384eed73"
    },
    {
      "version": "0.5.2",
      "publishedAt": 1771306850398,
      "commit": "https://github.com/openclaw/skills/commit/a854136e30a4bcf1c593a8258ee5ed0d9e0e6009"
    },
    {
      "version": "0.2.1",
      "publishedAt": 1771276391289,
      "commit": "https://github.com/openclaw/skills/commit/7d762d6453769432b7e8d20b00397a82871c99ff"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1771214008479,
      "commit": "https://github.com/openclaw/skills/commit/409d7f1fbe4031de65ad456276a8a3ed8cd40e8f"
    }
  ]
}
```

