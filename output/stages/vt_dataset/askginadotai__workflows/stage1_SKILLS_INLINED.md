---
id: workflows
name: "Workflows via Ask Gina"
description: "Playbook for authoring, running, evaluating, and improving Gina sandbox workflows with safe defaults and repeatable operations."
---

# Workflows via Ask Gina Skill

## What It Does

Provides a practical workflow-authoring and operations standard for Gina sandbox automation.

- Creates and validates workflow definitions.
- Runs workflows and inspects artifacts/logs.
- Applies a repeatable eval -> optimize -> compare loop.
- Uses safe TypeScript/SQL/KV patterns for step logic.

## When To Use

- You are creating or maintaining multi-step workflow orchestration.
- You need reproducible debugging from run artifacts.
- You want measurable improvements using baseline comparisons.

## When Not To Use

- The task is a single action with no orchestration requirement.
- You only need high-level strategy language without runnable steps.
- You cannot provide explicit permissions or side effects.

## Inputs

- Workflow intent and success criteria.
- Trigger definition and input schema.
- Required tools/data sources and permission scope.
- Optional baseline run ID for optimization.

## Outputs

- Validated workflow definition (`.ts`).
- Runnable execution with traceable artifacts.
- Evaluation record with baseline comparison.
- Clear rollback path for regressions.

## Core Commands

```bash
workflow create <id>
workflow validate <id>
workflow run <id> [--input JSON]
workflow status <run-id>
workflow logs <run-id> [--step <step-id>]
workflow eval <run-id>
workflow optimize <id> --baseline <run-id>
workflow rollback <id> <opt-run-id>
```

## Setup

1. Confirm workflow tooling is available (`workflow list` should succeed).
2. Scaffold or open the target workflow in `/workspace/.harness/workflows/`.
3. Keep active versions on `@latest.ts` naming when versioned variants exist.
4. Validate before every run: `workflow validate <id>`.
5. For risky changes, capture a baseline run and eval before editing.

## Capability Contract Checklist

For each workflow entry, explicitly define:

- Trigger.
- Inputs.
- Outputs.
- Side effects.
- Failure modes.
- Permission scope.

## Failure Modes

- Validation failure from malformed step definitions.
- Runtime errors in TS/SQL/Bash steps.
- Missing tool permissions or tool availability.
- Data shape changes causing parse/cast failures.
- Timeout/retry exhaustion in external calls.

## Security And Permissions

- Use least privilege by step using `allow` and `block`.
- Declare permissions in the submission contract (no wildcard permissions).
- Never include raw secrets in skill text, logs, or examples.
- Treat writes (files, KV, external posts, trading actions) as explicit side effects.

## Evidence Expectations

- Setup path that a reviewer can execute in under 10 minutes.
- One reproducible run artifact or run log example.
- Clear statement of expected outputs and acceptable failure behavior.

## Optional Directories

```text
workflows/
  SKILL.md
  references/   # implementation and API details
  scripts/      # optional helpers for repeatable checks
  assets/       # optional diagrams/screenshots
```

## Reference Material

Deep technical references are intentionally split out:

- `references/cli-and-definition.md`
- `references/eval-optimize-and-artifacts.md`
- `references/polymarket-patterns.md`

Use these as appendices while keeping this file focused on operational usage.

## [Additional Markdown]

### references/cli-and-definition.md

# Workflow CLI And Definition Reference

## Quick CLI Reference

```bash
workflow create <id>                           # Scaffold workflow
workflow list                                  # List workflows
workflow show <id>                             # Print workflow source
workflow validate <id>                         # Validate definition
workflow run <id> [--input JSON]               # Execute workflow
workflow status <run-id>                       # Run status
workflow logs <run-id> [--step <step-id>]      # Run/step logs
workflow eval <run-id>                         # Evaluate run quality
workflow optimize <id> --baseline <run-id>     # Create optimization record
workflow optimize-list                         # List optimization records
workflow rollback <id> <opt-run-id>            # Restore baseline snapshot
```

## Workflow Definition (TypeScript)

Workflows live in `/workspace/.harness/workflows/` as `.ts`.
Active workflows should use the `@latest.ts` suffix convention.

```typescript
import defineWorkflow from "/workspace/tools/workflow/defineWorkflow"

export default defineWorkflow({
  version: 1,
  id: "my-workflow",
  name: "Human-readable Name",
  description: "What this workflow does",
  triggers: [{ manual: true }],
  inputs: [
    { name: "symbol", type: "string", required: true, default: "BTC" }
  ],
  output_mode: "inline", // "inline" | "sql" | "compact"
  steps: [],
  evaluation: {},
})
```

## Step Types

- `type: "ts"`: full scripting access (`callTool`, `sql`, `exec`, `fs`, `kv`)
- `type: "sql"`: SQL queries over registered tables
- `type: "host"`: direct host-tool invocation
- `type: "bash"`: shell command step
- `type: "kv"`: key-value read/write operations

## Template Syntax

Use `{{ }}` interpolation in string fields (not `${}`).

- `{{inputs.symbol}}`
- `{{steps.step_id.result}}`
- `{{steps.step_id.result.fieldName}}`
- `{{!steps.step_id.result.flag}}`

## Runtime APIs In TS Steps

- `callTool(name, input)`
- `sql(query)`
- `exec(command)`
- `fs.promises.*`
- `kv.get(key)`
- `kv.set(key, value)`
- `kv.delete(key)`
- `kv.list(prefix)` (returns `[{key, value}]`)
- `console.log(...)`
- `export default value` for step result

## Critical Runtime Limits

- `context` is not injected as a TS global.
- Python runtime is not available.
- Prefer re-querying SQL/KV/tools over assuming previous in-memory state.

### references/eval-optimize-and-artifacts.md

# Eval, Optimize, And Artifacts

## Run Artifacts

Each `workflow run` produces artifacts in `/workspace/.harness/runs/run_xxx/`:

```text
run_xxx/
  run.json
  eval.json
  audit.jsonl
  outputs/final.md
  steps/
    {step}.meta.json
    {step}.result.json
    {step}.context.json
    {step}.stdout
    {step}.stderr
```

Note: `{step}.context.json` is diagnostic output, not a runtime global variable.

## Eval -> Optimize Loop

1. Run baseline:
   ```bash
   workflow run prediction-scanner
   ```
2. Evaluate baseline:
   ```bash
   workflow eval run_abc123
   ```
3. Start optimization record:
   ```bash
   workflow optimize prediction-scanner --baseline run_abc123
   ```
4. Apply code changes manually, then rerun and reevaluate.
5. Compare metrics and rollback if degraded:
   ```bash
   workflow rollback prediction-scanner opt_xxx
   ```

## Default Evaluation Metrics

- `total_duration_ms` (target max)
- `step_count`
- `success_rate` (target min 100%)
- `error_rate` (target max 0%)
- `output_size_bytes` (target max 1MB)

### references/polymarket-patterns.md

# Polymarket Workflow Patterns

## Data Gotchas

- Numeric columns are stored as text in SQLite snapshots; cast with `CAST(... AS REAL)`.
- `event_slug` and `event_title` may be null; do not rely on them for grouping.
- Exclude resolved markets with `CAST(hours_until_end AS REAL) > 0`.

## Slug-Based Dedup

```typescript
function eventKey(slug) {
  return slug
    .replace(/-\d{3,}(-\d{3,})+$/, "")
    .replace(/-\d+-\d+$/, "")
    .replace(/-\d+plus$/, "")
    .replace(/-game\d+$/, "")
    .replace(/-\d{4}-\d{2}-\d{2}$/, "")
}
```

## Dual-Layer Dedup (Slug + Question)

```typescript
function normQ(q) {
  return q.toLowerCase()
    .replace(/game\s*\d+/gi, "")
    .replace(/\b(map|round|set)\s*\d+/gi, "")
    .replace(/\d{1,2}\/\d{1,2}\/\d{2,4}/g, "")
    .replace(/\s+/g, " ")
    .trim()
}
```

## Thin-Book Detection

```sql
ROUND(CAST(volume_24h_usd AS REAL) / MAX(CAST(liquidity_usd AS REAL), 1), 1) AS vol_liq_ratio,
CASE
  WHEN CAST(volume_24h_usd AS REAL) / MAX(CAST(liquidity_usd AS REAL), 1) > 20 THEN 'THIN'
  ELSE 'ok'
END AS book_depth
```

Use a `> 20x` volume-to-liquidity ratio as a conservative slippage warning.

## KV Snapshot Diff Pattern

- Store periodic slug snapshots under time-bucketed keys.
- Keep `scanner:latest` for quick state access.
- Use `kv.list("scanner:")` and parse `.value` strings to diff new/dropped slugs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "askginadotai",
  "slug": "workflows",
  "displayName": "Workflows",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771853343727,
    "commit": "https://github.com/openclaw/skills/commit/0e5c9fd268e7c47e1b72be35be3acae6bee9d518"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771612859688,
      "commit": "https://github.com/openclaw/skills/commit/7c88363151957f1134a1a7e4103faa2126410a12"
    }
  ]
}
```

