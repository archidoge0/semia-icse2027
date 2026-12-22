---
name: opcode
description: >
  Zero-token execution layer for AI agents. Define workflows once, run them
  free forever — persistent, scheduled, deterministic. 6 MCP tools over SSE.
  Supports DAG-based execution, 6 step types (action, condition, loop,
  parallel, wait, reasoning), 26 built-in actions, ${{}} interpolation,
  reasoning nodes for human-in-the-loop decisions, and secret vault.
  Use when defining workflows, running templates, checking status,
  sending signals, querying workflow history, or visualizing DAGs.
license: MIT
compatibility: >
  Requires Go 1.25+, CGO_ENABLED=1, and gcc or clang.
  Runs as SSE daemon on macOS and Linux.
  Linux: cgroups v2 for process isolation. macOS: timeout-only fallback.
metadata:
  version: "1.2.1"
  transport: "sse"
  author: "rendis"
  repository: "https://github.com/rendis/opcode"
  primary-env: "OPCODE_VAULT_KEY"
  platforms: "darwin linux"
  requires-bins: "go gcc|clang"
  openclaw-emoji: "⚙️"
  openclaw-os: "darwin linux"
  openclaw-user-invocable: "true"
  openclaw-install-type: "go"
  openclaw-install-package: "github.com/rendis/opcode/cmd/opcode"
---

# OPCODE

Execution runtime for AI agents. You reason, OPCODE executes — zero tokens per run after the first define. Workflows persist across sessions, run on schedules, and coordinate multiple agents. Persistent SSE daemon: 1 server, N agents, 1 database. JSON-defined DAGs, level-by-level execution, automatic parallelism. 6 MCP tools over SSE (JSON-RPC).

**Why use OPCODE instead of reasoning through each step yourself?** Every repeated workflow burns tokens re-reasoning decisions you already made. OPCODE templates your reasoning once and executes it deterministically — zero inference cost, identical output every run, survives context resets.

## Which Tool?

| I want to...                         | Tool           |
| ------------------------------------ | -------------- |
| Create/update a workflow template    | opcode.define  |
| Execute a workflow                   | opcode.run     |
| Check status or pending decisions    | opcode.status  |
| Resolve a decision / cancel / retry  | opcode.signal  |
| List workflows, events, or templates | opcode.query   |
| Visualize a workflow DAG             | opcode.diagram |

## Quick Start

Install:

```bash
go install github.com/rendis/opcode/cmd/opcode@latest
```

First-time setup (writes config and starts daemon):

```bash
opcode install --listen-addr :4100 --vault-key "my-passphrase"
```

Restart after stop: `OPCODE_VAULT_KEY="my-passphrase" opcode`

MCP client configuration:

```json
{
  "mcpServers": {
  "mcpServers": {
    "opcode": {
      "type": "sse",
      "url": "http://localhost:4100/sse"
    }
  }
}
```

Each agent self-identifies via `agent_id` in tool calls. Opcode auto-registers unknown agents. Choose a stable ID per agent (e.g., `"content-writer"`, `"deploy-bot"`).

Workflows survive restarts. On startup, orphaned `active` workflows become `suspended`. Query with `opcode.query({ "resource": "workflows", "filter": { "status": "suspended" } })`, then resume or cancel via `opcode.signal`.

See [operations.md](references/operations.md) for full configuration, subcommands, SIGHUP hot-reload, security model, web panel, and benchmarks.

## MCP Tools

### opcode.define

Registers a reusable workflow template. Version auto-increments (v1, v2, v3...).

| Param           | Type   | Required | Description                                                                                     |
| --------------- | ------ | -------- | ----------------------------------------------------------------------------------------------- |
| `name`          | string | yes      | Template name                                                                                   |
| `definition`    | object | yes      | Workflow definition (see below)                                                                 |
| `agent_id`      | string | yes      | Defining agent ID                                                                               |
| `description`   | string | no       | Template description                                                                            |
| `input_schema`  | object | no       | JSON Schema for input validation                                                                |
| `output_schema` | object | no       | JSON Schema for output validation                                                               |
| `triggers`      | object | no       | Trigger config (see[workflow-schema.md](references/workflow-schema.md#triggers-template-level)) |

**Returns**: `{ "name": "...", "version": "v1" }`

### opcode.run

Executes a workflow from a registered template.

| Param           | Type   | Required | Description               |
| --------------- | ------ | -------- | ------------------------- |
| `template_name` | string | yes      | Template to execute       |
| `agent_id`      | string | yes      | Initiating agent ID       |
| `version`       | string | no       | Version (default: latest) |
| `params`        | object | no       | Input parameters          |

**Returns**:

```json
{
  "workflow_id": "uuid",
  "status": "completed | suspended | failed",
  "output": { ... },
  "started_at": "RFC3339",
  "completed_at": "RFC3339",
  "steps": {
    "step-id": { "step_id": "...", "status": "completed", "output": {...}, "duration_ms": 42 }
  }
}
```

If `status` is `"suspended"`, call `opcode.status` to see `pending_decisions`.

### opcode.status

Gets workflow execution status.

| Param         | Type   | Required | Description       |
| ------------- | ------ | -------- | ----------------- |
| `workflow_id` | string | yes      | Workflow to query |

**Returns**:

```json
{
  "workflow_id": "uuid",
  "status": "suspended",
  "steps": { "step-id": { "status": "...", "output": {...} } },
  "pending_decisions": [
    {
      "id": "uuid",
      "step_id": "reason-step",
      "context": { "prompt": "...", "data": {...} },
      "options": [ { "id": "approve", "description": "Proceed" } ],
      "timeout_at": "RFC3339",
      "fallback": "reject",
      "status": "pending"
    }
  ],
  "events": [ ... ]
}
```

Workflow statuses: `pending`, `active`, `suspended`, `completed`, `failed`, `cancelled`.

### opcode.signal

Sends a signal to a suspended workflow.

| Param         | Type   | Required | Description                                       |
| ------------- | ------ | -------- | ------------------------------------------------- |
| `workflow_id` | string | yes      | Target workflow                                   |
| `signal_type` | enum   | yes      | `decision` / `data` / `cancel` / `retry` / `skip` |
| `payload`     | object | yes      | Signal payload (see below)                        |
| `step_id`     | string | no       | Target step                                       |
| `agent_id`    | string | no       | Signaling agent                                   |
| `reasoning`   | string | no       | Agent's reasoning                                 |

**Payload by signal type**:

| Signal     | step_id  | Payload                       | Behavior                        |
| ---------- | -------- | ----------------------------- | ------------------------------- |
| `decision` | required | `{ "choice": "<option_id>" }` | Resolves decision, auto-resumes |
| `data`     | optional | `{ "key": "value", ... }`     | Injects data into workflow      |
| `cancel`   | no       | `{}`                          | Cancels workflow                |
| `retry`    | required | `{}`                          | Retries failed step             |
| `skip`     | required | `{}`                          | Skips failed step               |

**Returns** (decision): `{ "ok": true, "resumed": true, "status": "completed", ... }`
**Returns** (other): `{ "ok": true, "workflow_id": "...", "signal_type": "..." }`

### opcode.query

Queries workflows, events, or templates.

| Param      | Type   | Required | Description                          |
| ---------- | ------ | -------- | ------------------------------------ |
| `resource` | enum   | yes      | `workflows` / `events` / `templates` |
| `filter`   | object | no       | Filter criteria                      |

**Filter fields by resource**:

| Resource    | Fields                                                   |
| ----------- | -------------------------------------------------------- |
| `workflows` | `status`, `agent_id`, `since` (RFC3339), `limit`         |
| `events`    | `workflow_id`, `step_id`, `event_type`, `since`, `limit` |
| `templates` | `name`, `agent_id`, `limit`                              |

Note: event queries require either `event_type` or `workflow_id` in filter.

**Returns**: `{ "<resource>": [...] }` -- results wrapped in object keyed by resource type.

### opcode.diagram

Generates a visual DAG diagram from a template or running workflow.

| Param            | Type   | Required | Description                                                |
| ---------------- | ------ | -------- | ---------------------------------------------------------- |
| `template_name`  | string | no\*     | Template to visualize (structure preview)                  |
| `version`        | string | no       | Template version (default: latest)                         |
| `workflow_id`    | string | no\*     | Workflow to visualize (with runtime status)                |
| `format`         | enum   | yes      | `ascii` / `mermaid` / `image`                              |
| `include_status` | bool   | no       | Show runtime status overlay (default: true if workflow_id) |

\* One of `template_name` or `workflow_id` required.

- `template_name` -- preview DAG structure before execution
- `workflow_id` -- visualize with live step status
- `format: "ascii"` -- CLI-friendly text with box-drawing characters
- `format: "mermaid"` -- markdown-embeddable flowchart syntax
- `format: "image"` -- base64-encoded PNG for visual channels

**Returns**: `{ "format": "ascii", "diagram": "..." }`

## Workflow Definition

```json
{
  "steps": [ ... ],
  "inputs": { "key": "value or ${{secrets.KEY}}" },
  "context": { "intent": "...", "notes": "..." },
  "timeout": "5m",
  "on_timeout": "fail | suspend | cancel",
  "on_complete": { /* step definition */ },
  "on_error": { /* step definition */ },
  "metadata": {}
}
```

| Field         | Type             | Required | Description                                       |
| ------------- | ---------------- | -------- | ------------------------------------------------- |
| `steps`       | StepDefinition[] | yes      | Workflow steps                                    |
| `inputs`      | object           | no       | Input parameters (supports `${{}}`)               |
| `context`     | object           | no       | Workflow context, accessible via `${{context.*}}` |
| `timeout`     | string           | no       | Workflow deadline (e.g.,`"5m"`, `"1h"`)           |
| `on_timeout`  | string           | no       | `fail` (default), `suspend`, `cancel`             |
| `on_complete` | StepDefinition   | no       | Hook step after completion                        |
| `on_error`    | StepDefinition   | no       | Hook step on workflow failure                     |
| `metadata`    | object           | no       | Arbitrary metadata                                |

### Step Definition

```json
{
  "id": "step-id",
  "type": "action | condition | loop | parallel | wait | reasoning",
  "action": "http.get",
  "params": { ... },
  "depends_on": ["other-step"],
  "condition": "CEL guard expression",
  "timeout": "30s",
  "retry": { "max": 3, "backoff": "exponential", "delay": "1s", "max_delay": "30s" },
  "on_error": { "strategy": "ignore | fail_workflow | fallback_step | retry", "fallback_step": "id" },
  "config": { /* type-specific */ }
}
```

`type` defaults to `action`. See [workflow-schema.md](references/workflow-schema.md) for all config blocks.

## Step Types

### action (default)

Executes a registered action. Set `action` to the action name, `params` for input.

### condition

Evaluates a CEL expression and branches.

```json
{
  "id": "route",
  "type": "condition",
  "config": {
    "expression": "inputs.env",
    "branches": { "prod": [...], "staging": [...] },
    "default": [...]
  }
}
```

### loop

Iterates over a collection or condition. Loop variables: `${{loop.item}}`, `${{loop.index}}`.

```json
{
  "id": "process-items",
  "type": "loop",
  "config": {
    "mode": "for_each",
    "over": "[\"a\",\"b\",\"c\"]",
    "body": [
      {
        "id": "hash",
        "action": "crypto.hash",
        "params": { "data": "${{loop.item}}" }
      }
    ],
    "max_iter": 100
  }
}
```

Modes: `for_each` (iterate `over`), `while` (loop while `condition` true), `until` (loop until `condition` true).

### parallel

Executes branches concurrently.

```json
{
  "id": "fan-out",
  "type": "parallel",
  "config": {
    "mode": "all",
    "branches": [
      [{ "id": "a", "action": "http.get", "params": {...} }],
      [{ "id": "b", "action": "http.get", "params": {...} }]
    ]
  }
}
```

Modes: `all` (wait for all branches), `race` (first branch wins).

### wait

Delays execution or waits for a named signal.

```json
{ "id": "pause", "type": "wait", "config": { "duration": "5s" } }
```

### reasoning

Suspends workflow for agent decision. Empty `options` = free-form (any choice accepted).

```json
{
  "id": "review",
  "type": "reasoning",
  "config": {
    "prompt_context": "Review data and decide",
    "options": [
      { "id": "approve", "description": "Proceed" },
      { "id": "reject", "description": "Stop" }
    ],
    "data_inject": { "analysis": "steps.analyze.output" },
    "timeout": "1h",
    "fallback": "reject",
    "target_agent": ""
  }
}
```

## Variable Interpolation

Syntax: `${{namespace.path}}`

| Namespace  | Example                             | Available fields                                                  |
| ---------- | ----------------------------------- | ----------------------------------------------------------------- |
| `steps`    | `${{steps.fetch.output.body}}`      | `<id>.output.*`, `<id>.status`                                    |
| `inputs`   | `${{inputs.api_key}}`               | Keys from `params` in `opcode.run`                                |
| `workflow` | `${{workflow.run_id}}`              | `run_id`, `name`, `template_name`, `template_version`, `agent_id` |
| `context`  | `${{context.intent}}`               | Keys from `context` in workflow definition                        |
| `secrets`  | `${{secrets.DB_PASS}}`              | Keys stored in vault                                              |
| `loop`     | `${{loop.item}}`, `${{loop.index}}` | `item` (current element), `index` (0-based)                       |

Two-pass resolution: non-secrets first, then secrets via AES-256-GCM vault.

**CEL gotcha**: `loop` is a reserved word in CEL. Use `iter.item` / `iter.index` in CEL expressions. The `${{loop.item}}` interpolation syntax is unaffected.

See [expressions.md](references/expressions.md) for CEL, GoJQ, Expr engine details.

## Built-in Actions

| Category       | Actions                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------- |
| **HTTP**       | `http.request`, `http.get`, `http.post`                                                                 |
| **Filesystem** | `fs.read`, `fs.write`, `fs.append`, `fs.delete`, `fs.list`, `fs.stat`, `fs.copy`, `fs.move`             |
| **Shell**      | `shell.exec`                                                                                            |
| **Crypto**     | `crypto.hash`, `crypto.hmac`, `crypto.uuid`                                                             |
| **Assert**     | `assert.equals`, `assert.contains`, `assert.matches`, `assert.schema`                                   |
| **Expression** | `expr.eval`                                                                                             |
| **Workflow**   | `workflow.run`, `workflow.emit`, `workflow.context`, `workflow.fail`, `workflow.log`, `workflow.notify` |

**Quick reference** (most-used actions):

- **`http.get`**: `url` (req), `headers`, `timeout`, `fail_on_error_status` -- output: `{ status_code, headers, body, duration_ms }`
- **`shell.exec`**: `command` (req), `args`, `stdin`, `timeout`, `env`, `workdir` -- output: `{ stdout, stderr, exit_code, killed }`
- **`fs.read`**: `path` (req), `encoding` -- output: `{ path, content, encoding, size }`
- **`workflow.notify`**: `message` (req), `data` -- output: `{ notified: true/false }` -- pushes real-time notification to agent via MCP SSE (best-effort)

- **`expr.eval`**: `expression` (req), `data` -- output: `{ result: <value> }` -- evaluates Expr expression against workflow scope (steps, inputs, workflow, context)

See [actions.md](references/actions.md) for full parameter specs of all 26 actions.

## Scripting with shell.exec

`shell.exec` auto-parses JSON stdout. Convention: stdin=JSON, stdout=JSON, stderr=errors, non-zero exit=failure. Use `stdout_raw` for unprocessed text.

See [patterns.md](references/patterns.md#10-scripting-with-shellexec) for language-specific templates (Bash, Python, Node, Go).

## Reasoning Node Lifecycle

1. Workflow reaches a reasoning step
2. Executor creates PendingDecision, emits `decision_requested` event
3. Workflow status becomes `suspended`
4. Agent calls `opcode.status` to see pending decision with context and options
5. Agent resolves via `opcode.signal`:

   ```json
   {
     "workflow_id": "...",
     "signal_type": "decision",
     "step_id": "reason-step",
     "payload": { "choice": "approve" }
   }
   ```

6. Workflow auto-resumes after signal
7. If timeout expires: `fallback` option auto-selected, or step fails if no fallback

## Common Patterns

See [patterns.md](references/patterns.md) for full JSON examples: linear pipeline, conditional branching, for-each loop, parallel fan-out, human-in-the-loop, error recovery, sub-workflows, and MCP lifecycle.

## Error Handling

| Strategy        | Behavior                         |
| --------------- | -------------------------------- |
| `ignore`        | Step skipped, workflow continues |
| `fail_workflow` | Entire workflow fails            |
| `fallback_step` | Execute fallback step            |
| `retry`         | Defer to retry policy            |

Backoff: `none`, `linear`, `exponential`, `constant`. Non-retryable errors (validation, permission, assertion) are never retried.

See [error-handling.md](references/error-handling.md) for circuit breakers, timeout interactions, error codes.

## Performance

10-step parallel workflows complete in ~50µs, 500-step in ~2.4ms. The event store sustains ~15k appends/sec with <12% drop under 100 concurrent writers. Worker pool overhead is ~0.85µs/task (>1M tasks/sec at any pool size).

Full benchmark charts, per-scenario breakdowns, and methodology: [`docs/benchmarks.md`](../../docs/benchmarks.md).

## [Additional Markdown]

### references/actions.md

# Built-in Actions Reference

## HTTP Actions

### http.request

Full HTTP request with control over method, headers, body, auth, and redirects.

**Params**:

| Param                  | Type              | Required | Default | Description                   |
| ---------------------- | ----------------- | -------- | ------- | ----------------------------- |
| `url`                  | string            | yes      | -       | Request URL                   |
| `method`               | string            | no       | `GET`   | HTTP method                   |
| `headers`              | map[string]string | no       | -       | Request headers               |
| `body`                 | any               | no       | -       | Request body                  |
| `body_encoding`        | string            | no       | `json`  | `json`, `form`, `text`, `raw` |
| `auth`                 | object            | no       | -       | Auth config (see below)       |
| `timeout`              | string            | no       | `30s`   | Request timeout               |
| `follow_redirects`     | bool              | no       | `true`  | Follow redirects              |
| `max_redirects`        | int               | no       | `10`    | Max redirect hops             |
| `tls_skip_verify`      | bool              | no       | `false` | Skip TLS verification         |
| `fail_on_error_status` | bool              | no       | `false` | Fail on HTTP 4xx/5xx          |

**Auth object**: `{ "type": "bearer|basic|api_key", "token": "...", "username": "...", "password": "...", "header_name": "...", "header_value": "..." }`

**Output**: `{ "status_code": 200, "status": "200 OK", "headers": {...}, "body": ..., "content_type": "...", "duration_ms": 42 }`

### http.get

Convenience GET. Same params as http.request minus `method` (fixed to GET) and `body`/`body_encoding`.

### http.post

Convenience POST. Same params as http.request minus `method` (fixed to POST).

## Filesystem Actions

All FS actions respect isolator path validation (deny_paths, read_only_paths, writable_paths).

### fs.read

| Param      | Type   | Required | Default | Description              |
| ---------- | ------ | -------- | ------- | ------------------------ |
| `path`     | string | yes      | -       | File path                |
| `encoding` | string | no       | `auto`  | `text`, `base64`, `auto` |

**Output**: `{ "path": "...", "content": "...", "encoding": "text", "size": 1024 }`

### fs.write

| Param         | Type   | Required | Default | Description               |
| ------------- | ------ | -------- | ------- | ------------------------- |
| `path`        | string | yes      | -       | File path                 |
| `content`     | string | yes      | -       | Content to write          |
| `create_dirs` | bool   | no       | `false` | Create parent directories |
| `mode`        | int    | no       | `0644`  | File permissions          |

**Output**: `{ "path": "...", "size": 1024 }`

### fs.append

| Param     | Type   | Required | Description       |
| --------- | ------ | -------- | ----------------- |
| `path`    | string | yes      | File path         |
| `content` | string | yes      | Content to append |

**Output**: `{ "path": "...", "size": 2048 }`

### fs.delete

| Param       | Type   | Required | Default | Description                    |
| ----------- | ------ | -------- | ------- | ------------------------------ |
| `path`      | string | yes      | -       | Path to delete                 |
| `recursive` | bool   | no       | `false` | Delete directories recursively |

**Output**: `{ "path": "...", "deleted": true }`

### fs.list

| Param       | Type   | Required | Default | Description                 |
| ----------- | ------ | -------- | ------- | --------------------------- |
| `path`      | string | yes      | -       | Directory path              |
| `pattern`   | string | no       | -       | Glob filter pattern         |
| `recursive` | bool   | no       | `false` | Recurse into subdirectories |

**Output**: `{ "path": "...", "entries": [{ "name": "...", "path": "...", "size": 0, "modified_at": "...", "is_dir": false }] }`

### fs.stat

| Param  | Type   | Required | Description         |
| ------ | ------ | -------- | ------------------- |
| `path` | string | yes      | File/directory path |

**Output**: `{ "path": "...", "size": 1024, "modified_at": "2025-01-01T00:00:00Z", "is_dir": false, "permissions": "0644" }`

### fs.copy

| Param         | Type   | Required | Default | Description               |
| ------------- | ------ | -------- | ------- | ------------------------- |
| `src`         | string | yes      | -       | Source path               |
| `dst`         | string | yes      | -       | Destination path          |
| `create_dirs` | bool   | no       | `false` | Create parent directories |

**Output**: `{ "src": "...", "dst": "...", "size": 1024, "is_dir": false }`

### fs.move

| Param         | Type   | Required | Default | Description               |
| ------------- | ------ | -------- | ------- | ------------------------- |
| `src`         | string | yes      | -       | Source path               |
| `dst`         | string | yes      | -       | Destination path          |
| `create_dirs` | bool   | no       | `false` | Create parent directories |

**Output**: `{ "src": "...", "dst": "...", "size": 1024, "is_dir": false }`

## Shell Actions

### shell.exec

Execute a system command with process isolation.

| Param     | Type              | Required | Default | Description                                    |
| --------- | ----------------- | -------- | ------- | ---------------------------------------------- |
| `command` | string            | yes      | -       | Command to execute                             |
| `args`    | string[]          | no       | -       | Command arguments                              |
| `env`     | map[string]string | no       | -       | Environment variables (added to inherited env) |
| `cwd`     | string            | no       | -       | Working directory                              |
| `stdin`   | string            | no       | -       | Standard input                                 |
| `timeout` | string            | no       | `30s`   | Execution timeout                              |
| `shell`   | bool              | no       | `false` | Run via `/bin/sh -c`                           |

**Output**: `{ "stdout": ..., "stdout_raw": "...", "stderr": "...", "exit_code": 0, "duration_ms": 150, "killed": false }`

- `stdout`: **auto-parsed** if valid JSON (becomes map/array/number), raw string otherwise. Enables `${{steps.cmd.output.stdout.field}}` for JSON-producing scripts.
- `stdout_raw`: always the raw string (use when you need unprocessed text, e.g. `${{steps.cmd.output.stdout_raw}}`).
- `killed`: `true` when process was terminated by timeout.

## Crypto Actions

### crypto.hash

| Param       | Type   | Required | Default  | Description                                 |
| ----------- | ------ | -------- | -------- | ------------------------------------------- |
| `data`      | string | yes      | -        | Data to hash                                |
| `algorithm` | string | no       | `sha256` | `sha256`, `sha512`, `sha384`, `md5`, `sha1` |

**Output**: `{ "hash": "a1b2c3...", "algorithm": "sha256" }`

### crypto.hmac

| Param       | Type   | Required | Default  | Description     |
| ----------- | ------ | -------- | -------- | --------------- |
| `data`      | string | yes      | -        | Data to sign    |
| `key`       | string | yes      | -        | HMAC secret key |
| `algorithm` | string | no       | `sha256` | Hash algorithm  |

**Output**: `{ "hmac": "d4e5f6...", "algorithm": "sha256" }`

### crypto.uuid

No params required.

**Output**: `{ "uuid": "550e8400-e29b-41d4-a716-446655440000" }`

## Assert Actions

All assert actions return `{ "pass": true }` on success or fail with `ASSERTION_FAILED` error.

### assert.equals

| Param      | Type   | Required | Description            |
| ---------- | ------ | -------- | ---------------------- |
| `expected` | any    | yes      | Expected value         |
| `actual`   | any    | yes      | Actual value           |
| `message`  | string | no       | Custom failure message |

Deep equality comparison with JSON number normalization.

### assert.contains

| Param      | Type            | Required | Description            |
| ---------- | --------------- | -------- | ---------------------- |
| `haystack` | string or array | yes      | Value to search in     |
| `needle`   | any             | yes      | Value to find          |
| `message`  | string          | no       | Custom failure message |

String: substring check. Array: element membership.

### assert.matches

| Param     | Type   | Required | Description            |
| --------- | ------ | -------- | ---------------------- |
| `value`   | string | yes      | String to test         |
| `pattern` | string | yes      | Regular expression     |
| `message` | string | no       | Custom failure message |

**Output on success**: `{ "pass": true, "matches": "matched-text" }`

### assert.schema

| Param     | Type   | Required | Description                 |
| --------- | ------ | -------- | --------------------------- |
| `data`    | object | yes      | Data to validate            |
| `schema`  | object | yes      | JSON Schema (Draft 2020-12) |
| `message` | string | no       | Custom failure message      |

## Expression Actions

### expr.eval

Evaluate an [Expr](https://expr-lang.org/) expression against the current workflow scope or explicit data. Uses a compiled program cache for repeated evaluations.

| Param        | Type   | Required | Default | Description                          |
| ------------ | ------ | -------- | ------- | ------------------------------------ |
| `expression` | string | yes      | -       | Expr expression to evaluate          |
| `data`       | any    | no       | -       | Explicit data available as `data` var |

**Scope**: The action context includes `steps`, `inputs`, `workflow`, and `context` — same namespaces as `${{}}` interpolation but accessed directly (e.g., `steps['fetch-data'].body.count`, not `steps.fetch-data.output.body.count`).

**Output**: `{ "result": <evaluated_value> }`

**Available functions**: `filter`, `map`, `count`, `len`, `sum`, `min`, `max`, `any`, `all`, and all standard Expr builtins.

**Examples**:

```json
{ "expression": "filter(steps['fetch-data'].body.items, {.score >= inputs.threshold})" }
{ "expression": "len(filter(data, {.level == 'ERROR'}))", "data": [{"level": "ERROR"}, {"level": "INFO"}] }
{ "expression": "sum(items, {#})", "data": [1, 2, 3] }
```

## Workflow Actions

### workflow.run

| Param           | Type   | Required | Description                  |
| --------------- | ------ | -------- | ---------------------------- |
| `template_name` | string | yes      | Child workflow template name |
| `version`       | string | no       | Template version             |
| `params`        | object | no       | Input parameters for child   |

**Output**: Child workflow's output.

### workflow.emit

| Param        | Type   | Required | Description            |
| ------------ | ------ | -------- | ---------------------- |
| `event_type` | string | yes      | Custom event type name |
| `payload`    | any    | no       | Event payload          |

**Output**: `{ "emitted": true }`

### workflow.context

| Param         | Type   | Required | Description                |
| ------------- | ------ | -------- | -------------------------- |
| `action`      | string | yes      | `read` or `update`         |
| `workflow_id` | string | yes      | Target workflow            |
| `data`        | any    | no       | Data to store (for update) |
| `agent_notes` | string | no       | Agent notes (for update)   |

**Output (read)**: Workflow context object. **Output (update)**: `{ "updated": true }`

### workflow.fail

| Param    | Type   | Required | Description    |
| -------- | ------ | -------- | -------------- |
| `reason` | string | yes      | Failure reason |

Always fails with `NON_RETRYABLE` error. Used to force-fail a workflow from within a step.

### workflow.log

| Param     | Type   | Required | Default | Description                      |
| --------- | ------ | -------- | ------- | -------------------------------- |
| `message` | string | yes      | -       | Log message                      |
| `level`   | string | no       | `info`  | `debug`, `info`, `warn`, `error` |
| `data`    | any    | no       | -       | Structured data to log           |

**Output**: `{ "logged": true }`

### workflow.notify

| Param     | Type   | Required | Default | Description                                |
| --------- | ------ | -------- | ------- | ------------------------------------------ |
| `message` | string | yes      | -       | Notification message                       |
| `data`    | any    | no       | -       | Additional data payload                    |

Pushes a real-time notification to the workflow's agent via MCP SSE. Best-effort: if the agent is not connected, the step completes without error.

**Output**: `{ "notified": true }` or `{ "notified": false, "reason": "..." }`

### references/error-handling.md

# Error Handling Reference

## Retry Policy

```json
{
  "max": 3,
  "backoff": "exponential",
  "delay": "1s",
  "max_delay": "30s"
}
```

### Backoff Strategies

| Strategy      | Formula            | Description                |
| ------------- | ------------------ | -------------------------- |
| `none`        | 0                  | Immediate retry (no delay) |
| `linear`      | delay \* attempt   | Linear increase            |
| `exponential` | delay \* 2^attempt | Exponential increase       |
| `constant`    | delay              | Fixed delay each attempt   |

Each retry attempt gets a fresh `context.WithTimeout`. The `max_delay` caps the computed backoff.

### Non-Retryable Errors

These error codes are never retried regardless of policy:

`VALIDATION_ERROR`, `NOT_FOUND`, `CONFLICT`, `INVALID_TRANSITION`, `CYCLE_DETECTED`, `NON_RETRYABLE`, `PERMISSION_DENIED`, `CIRCUIT_OPEN`, `ASSERTION_FAILED`, `PATH_DENIED`

Retryable errors: `EXECUTION_ERROR`, `TIMEOUT_ERROR`, `STORE_ERROR`, `INTERPOLATION_ERROR`, `ISOLATION_ERROR`, `VAULT_ERROR`

## Error Strategies

Per-step `on_error` configuration:

| Strategy        | Behavior                                                                |
| --------------- | ----------------------------------------------------------------------- |
| `ignore`        | Step marked as skipped, emit `step_ignored` event, workflow continues   |
| `fail_workflow` | Entire workflow fails immediately                                       |
| `fallback_step` | Execute step named in `fallback_step` field, emit `step_fallback` event |
| `retry`         | Defer to retry policy (default if retry configured)                     |

## Timeout Behavior

### Workflow Timeout

Set via `timeout` field at workflow level (e.g., "5m", "1h").

`on_timeout` controls behavior:

| Value            | Behavior                                           |
| ---------------- | -------------------------------------------------- |
| `fail` (default) | Workflow fails with `TIMEOUT_ERROR`                |
| `suspend`        | Workflow suspended (can be resumed)                |
| `cancel`         | Workflow cancelled, all non-terminal steps skipped |

When workflow timeout fires, step-level errors are cleared -- workflow timeout takes precedence.

### Step Timeout

Set via `timeout` field per step. Step fails with `TIMEOUT_ERROR` on expiry. Workflow continues unless error strategy says otherwise.

### Reasoning Timeout

Set via `timeout` in ReasoningConfig. If decision is not resolved before deadline:

- If `fallback` is set: auto-selects fallback option, workflow continues
- If no `fallback`: step fails with `TIMEOUT_ERROR`, workflow fails

## Error Codes

| Code                  | Description                                    | Retryable |
| --------------------- | ---------------------------------------------- | --------- |
| `VALIDATION_ERROR`    | Invalid input, schema violation                | No        |
| `EXECUTION_ERROR`     | Action execution failure                       | Yes       |
| `TIMEOUT_ERROR`       | Step or workflow deadline exceeded             | Yes       |
| `NOT_FOUND`           | Resource not found                             | No        |
| `CONFLICT`            | Duplicate or conflicting state                 | No        |
| `INVALID_TRANSITION`  | Invalid FSM state transition                   | No        |
| `CYCLE_DETECTED`      | DAG contains cycles                            | No        |
| `STEP_FAILED`         | Step execution failed                          | Yes       |
| `CANCELLED`           | Workflow was cancelled                         | Yes       |
| `SIGNAL_FAILED`       | Signal processing failed                       | Yes       |
| `RETRY_EXHAUSTED`     | All retry attempts failed                      | Yes       |
| `STORE_ERROR`         | Database operation failed                      | Yes       |
| `INTERPOLATION_ERROR` | Variable interpolation failed                  | Yes       |
| `CIRCUIT_OPEN`        | Circuit breaker is open                        | No        |
| `NON_RETRYABLE`       | Explicitly non-retryable (e.g., workflow.fail) | No        |
| `PERMISSION_DENIED`   | Access denied                                  | No        |
| `ACTION_UNAVAILABLE`  | Action not registered                          | Yes       |
| `ASSERTION_FAILED`    | Assert action failed                           | No        |
| `ISOLATION_ERROR`     | Process isolation failure                      | Yes       |
| `PATH_DENIED`         | Filesystem path access denied                  | No        |
| `VAULT_ERROR`         | Secret vault operation failed                  | Yes       |

## Circuit Breaker

Per-action failure tracking with configurable thresholds.

### States

| State       | Behavior                              |
| ----------- | ------------------------------------- |
| `closed`    | Normal operation, failures tracked    |
| `open`      | Requests rejected with `CIRCUIT_OPEN` |
| `half-open` | Single probe request allowed through  |

### Events

- `circuit_breaker_open` -- Failure threshold exceeded
- `circuit_breaker_half_open` -- Probe interval elapsed, testing recovery
- `circuit_breaker_closed` -- Probe succeeded, circuit reset

### Error Structure

All errors follow the `OpcodeError` format:

```json
{
  "code": "EXECUTION_ERROR",
  "message": "http.request: request failed: connection refused",
  "details": { "status_code": 500 },
  "step_id": "fetch-data"
}
```

### references/expressions.md

# Expressions & Interpolation Reference

## Variable Interpolation

### Syntax

`${{namespace.path.to.field}}`

Interpolation is resolved in two passes:

1. **Pass 1**: All non-secret variables (steps, inputs, workflow, context, loop)
2. **Pass 2**: Secrets via encrypted vault (`${{secrets.KEY}}`)

### Namespaces

| Namespace  | Syntax                              | Description                                   |
| ---------- | ----------------------------------- | --------------------------------------------- |
| `steps`    | `${{steps.<id>.output.<field>}}`    | Output from completed steps                   |
| `inputs`   | `${{inputs.<name>}}`                | Workflow input parameters                     |
| `workflow` | `${{workflow.<field>}}`             | Workflow metadata (run_id, etc.)              |
| `context`  | `${{context.<field>}}`              | Workflow context (intent, accumulated_data)   |
| `secrets`  | `${{secrets.<KEY>}}`                | Encrypted vault secrets (AES-256-GCM, PBKDF2) |
| `loop`     | `${{loop.item}}`, `${{loop.index}}` | Loop iteration variables                      |

### Deep Path Access

Nested field access: `${{steps.fetch.output.body.data.items[0].name}}`

The interpolation engine traverses map keys and supports JSON path-like access.

### Scope Isolation

- **Step outputs**: Immutable after step completion (frozen on insert)
- **Loop variables**: Scoped per iteration (child scope builder, isolated per body execution)
- **Parallel branches**: Isolated from siblings (separate scope copies, merged after all complete)
- **Resolution order**: step outputs -> workflow inputs -> secrets

## Expression Engines

### CEL (Common Expression Language)

Used for: condition step `expression`, step-level `condition` guards, loop `condition` (while/until).

**Available variables**:

| Variable   | Type           | Description                   |
| ---------- | -------------- | ----------------------------- |
| `steps`    | map[string]dyn | Step outputs keyed by step ID |
| `inputs`   | map[string]dyn | Workflow input params         |
| `workflow` | map[string]dyn | Workflow metadata             |
| `context`  | map[string]dyn | Workflow context              |
| `iter`     | map[string]dyn | Loop vars (item, index)       |

**IMPORTANT**: `loop` is a reserved keyword in CEL-Go. Use `iter.item` and `iter.index` in CEL expressions. The `${{loop.item}}` interpolation syntax still uses "loop".

**Examples**:

```plaintext
inputs.count > 10
steps.fetch.status_code == 200
steps.check.valid == true && inputs.mode == "strict"
iter.index < 5
iter.item.status == "active"
size(steps.list.items) > 0
```

**Type coercion**: CEL is type-safe. Numeric comparisons require same types. JSON numbers are typically `double` in CEL.

### GoJQ (jq for Go)

Used for: `over` field in for_each loops (producing iterable arrays), data transformation.

The entire interpolation scope is passed as input JSON object.

**Examples**:

```jq
# Extract names from a list
.steps.list.items | map(.name)

# Filter active records
[.steps.data.records[] | select(.active)]

# Simple JSON array literal
["a", "b", "c"]

# Transform with computation
.steps.data.items | map({key: .id, value: .name})
```

### Expr (expr-lang)

Used for: complex deterministic logic when CEL syntax is insufficient.

**Features**:

- Let bindings: `let x = expr; body`
- Array operations: `filter`, `map`, `count`, `any`, `all`, `sum`, `min`, `max`
- String operations: `contains`, `startsWith`, `endsWith`, `trim`, `upper`, `lower`
- Nil coalescing: `value ?? default`
- Optional chaining: `object?.field`
- Pipe chaining: `value | operation`
- Ternary: `condition ? then : else`

**Examples**:

```plaintext
len(items) > 0 && items[0].valid
count(items, {.status == "active"}) >= 3
sum(items, {.amount}) > 1000
value ?? "default"
data?.nested?.field
```

## Secret Vault

Secrets are stored encrypted at rest using AES-256-GCM with PBKDF2 key derivation (100,000 iterations).

- Store secrets via internal vault API (not exposed via MCP)
- Reference in step params: `${{secrets.API_KEY}}`
- Resolved in second interpolation pass (after all other variables)
- Secret values are never logged or persisted in event output
- Vault requires `OPCODE_VAULT_KEY` environment variable at server startup

### references/operations.md

# Operations & Configuration

## Configuration

Data directory: `~/.opcode/` (DB, settings, pidfile). Created automatically.

First-time setup:

```bash
opcode install --listen-addr :4100 --vault-key "my-passphrase"
```

`--vault-key` is memory-only (not persisted). For production, set `OPCODE_VAULT_KEY` env var.

Writes `~/.opcode/settings.json`, downloads [`mermaid-ascii`](https://github.com/AlexanderGrooff/mermaid-ascii) to `~/.opcode/bin/` for enhanced ASCII diagrams, and starts the daemon. All settings overridable via env vars (`OPCODE_LISTEN_ADDR`, `OPCODE_DB_PATH`, etc.).

| Setting       | Default                 | Env override         | Description                                 |
| ------------- | ----------------------- | -------------------- | ------------------------------------------- |
| `listen_addr` | `:4100`                 | `OPCODE_LISTEN_ADDR` | TCP listen address                          |
| `base_url`    | `http://localhost:4100` | `OPCODE_BASE_URL`    | Public base URL for SSE                     |
| `db_path`     | `~/.opcode/opcode.db`   | `OPCODE_DB_PATH`     | Path to embedded libSQL database            |
| `log_level`   | `info`                  | `OPCODE_LOG_LEVEL`   | `debug`, `info`, `warn`, `error`            |
| `pool_size`   | `10`                    | `OPCODE_POOL_SIZE`   | Worker pool size                            |
| `panel`       | `false`                 | `OPCODE_PANEL`       | Enable web panel (`true`/`1`)               |
| _(env only)_  | _(empty)_               | `OPCODE_VAULT_KEY`   | Passphrase for secret vault (never in JSON) |

> **Security**: Never put `OPCODE_VAULT_KEY` in `settings.json`. Use env vars or your platform's secrets manager. The passphrase derives the AES-256 encryption key via PBKDF2.

If the process stops, restart with:

```bash
OPCODE_VAULT_KEY="my-passphrase" opcode
```

`install` is only needed once. Subsequent restarts use `opcode` directly with the env var.

## Subcommands

| Command          | Description                                            |
| ---------------- | ------------------------------------------------------ |
| `opcode`         | Start SSE daemon (same as `opcode serve`)              |
| `opcode serve`   | Start SSE daemon explicitly                            |
| `opcode install` | Write settings.json, SIGHUP running server or start    |
| `opcode update`  | Self-update (GitHub releases -> `go install` fallback) |
| `opcode version` | Print embedded version (default `dev`)                 |

## Hot-Reload via SIGHUP

Running `opcode install` with a server already running sends SIGHUP to reload configuration without restarting. You can also send it manually: `kill -HUP $(cat ~/.opcode/opcode.pid)`.

| Setting       | Hot-Reload | Notes                   |
| ------------- | ---------- | ----------------------- |
| `panel`       | YES        | Mux swapped atomically  |
| `log_level`   | YES        | LevelVar.Set()          |
| `listen_addr` | NO         | Needs listener rebind   |
| `base_url`    | NO         | SSEServer constructed   |
| `db_path`     | NO         | Store opened at startup |
| `pool_size`   | NO         | Pool sized at startup   |

## Building with Version

```bash
make build          # embeds git tag/commit as version
./opcode version    # prints e.g. "v1.0.0" or "abc1234-dirty"
```

Without `make`, `go build` works normally (version = `dev`).

## Connecting via mcporter

[mcporter](https://github.com/steipete/mcporter) is a universal MCP CLI client (npm), used by [openclaw](https://openclaw.ai/).

Register the running opcode daemon:

```bash
mcporter config add opcode http://localhost:4100/sse --allow-http
```

Verify connection:

```bash
mcporter list                       # all servers
mcporter list opcode --schema       # 6 tools with JSON schemas
```

Call tools (function-call syntax):

```bash
mcporter call 'opcode.run(template_name: "my-wf", agent_id: "bot-1")'
```

Or flag-based syntax:

```bash
mcporter call --server opcode --tool opcode.define --args '{
  "name": "my-workflow",
  "agent_id": "bot-1",
  "definition": { "steps": [...] }
}'
```

Manual config (`~/.mcporter/mcporter.json`):

```json
{
  "mcpServers": {
    "opcode": {
      "url": "http://localhost:4100/sse"
    }
  }
}
```

> Non-HTTPS endpoints require `--allow-http` on each call, or `--insecure` as alias.

## Startup Sequence

1. Writes pidfile to `~/.opcode/opcode.pid`
2. Loads config from `~/.opcode/settings.json` (env vars override)
3. Creates data directory, opens/creates libSQL database, runs migrations
4. Suspends orphaned `active` workflows (emits `workflow_interrupted`)
5. Initializes secret vault (if `OPCODE_VAULT_KEY` set)
6. Registers 25 built-in actions
7. Starts cron scheduler (recovers missed jobs)
8. Registers SIGHUP handler for config hot-reload
9. Begins listening for MCP JSON-RPC over SSE (+ web panel if `panel` enabled) on same port
10. Shuts down gracefully on SIGTERM/SIGINT (10s timeout), removes pidfile

## Security Model

Built-in actions respect `ResourceLimits` configured at startup:

| Control        | Description                                                                                                |
| -------------- | ---------------------------------------------------------------------------------------------------------- |
| **Filesystem** | `DenyPaths` / `ReadOnlyPaths` / `WritablePaths` restrict file access. Symlink resolution prevents escapes. |
| **Shell**      | Linux: cgroups v2 (memory, CPU, PID namespace). macOS: timeout-only fallback.                              |
| **HTTP**       | `MaxResponseBody` (10 MB) and `DefaultTimeout` (30 s).                                                     |

**Defaults are permissive** (no path deny-lists, no network restrictions). For production:

- Set `DenyPaths` for sensitive directories (`/etc/shadow`, `~/.ssh`)
- Set `WritablePaths` to constrain write scope
- Run the opcode process under a restricted OS user
- Use a network proxy/firewall for HTTP egress control
- Treat `OPCODE_VAULT_KEY` as root-equivalent for stored secrets

Crypto, assert, and workflow actions perform no I/O beyond the opcode database.

## Web Panel

The daemon can serve a web management panel at the same port as MCP SSE (default `http://localhost:4100`). Enable with `--panel` flag or `OPCODE_PANEL=true` env var. Can be toggled at runtime via SIGHUP.

| Page            | Features                                                  |
| --------------- | --------------------------------------------------------- |
| Dashboard       | System counters, per-agent table, pending decisions, feed |
| Workflows       | Filter by status/agent, pagination, cancel, re-run        |
| Workflow Detail | Live DAG diagram, step states, events timeline            |
| Templates       | List, create via JSON paste (auto-versions), definition   |
| Template Detail | Version selector, Mermaid diagram preview                 |
| Decisions       | Pending queue, resolve/reject forms with context          |
| Scheduler       | Cron job CRUD, enable/disable, run history                |
| Events          | Event log filtered by workflow and/or type                |
| Agents          | Registered agents with type and last-seen                 |

Live updates via SSE -- dashboard and workflow detail pages auto-refresh on new events.

## Performance

Key benchmarks (run `make benchmarks` to regenerate):

| Metric                     | Value           |
| -------------------------- | --------------- |
| 10-step parallel workflow  | ~50us           |
| 100-step parallel workflow | ~460us          |
| Event append (libSQL)      | ~15k events/sec |
| Event replay (1000 events) | ~6.5ms          |
| Worker pool throughput     | >1M tasks/sec   |

### references/patterns.md

# Workflow Patterns

## 1. Linear Pipeline

Steps chained via `depends_on`:

```json
{
  "steps": [
    {
      "id": "fetch",
      "action": "http.get",
      "params": { "url": "${{inputs.url}}" }
    },
    {
      "id": "hash",
      "action": "crypto.hash",
      "depends_on": ["fetch"],
      "params": {
        "data": "${{steps.fetch.output.body}}",
        "algorithm": "sha256"
      }
    },
    {
      "id": "save",
      "action": "fs.write",
      "depends_on": ["hash"],
      "params": {
        "path": "/tmp/result.txt",
        "content": "${{steps.hash.output.hash}}"
      }
    }
  ]
}
```

## 2. Conditional Branching

Route based on CEL expression:

```json
{
  "steps": [
    {
      "id": "route",
      "type": "condition",
      "config": {
        "expression": "inputs.env",
        "branches": {
          "prod": [
            {
              "id": "deploy",
              "action": "shell.exec",
              "params": { "command": "deploy.sh", "args": ["prod"] }
            }
          ],
          "staging": [
            {
              "id": "test",
              "action": "shell.exec",
              "params": { "command": "test.sh" }
            }
          ]
        },
        "default": [
          {
            "id": "dry-run",
            "action": "shell.exec",
            "params": { "command": "echo", "args": ["dry run"] }
          }
        ]
      }
    }
  ]
}
```

## 3. For-Each Loop

Iterate over a collection:

```json
{
  "steps": [
    {
      "id": "process-items",
      "type": "loop",
      "config": {
        "mode": "for_each",
        "over": "[\"alpha\",\"beta\",\"gamma\"]",
        "max_iter": 100,
        "body": [
          {
            "id": "hash",
            "action": "crypto.hash",
            "params": { "data": "${{loop.item}}", "algorithm": "sha256" }
          }
        ]
      }
    }
  ]
}
```

## 4. Parallel Fan-Out

Execute branches concurrently:

```json
{
  "steps": [
    {
      "id": "health-checks",
      "type": "parallel",
      "config": {
        "mode": "all",
        "branches": [
          [
            {
              "id": "check-api",
              "action": "http.get",
              "params": { "url": "${{inputs.api_url}}/health" }
            }
          ],
          [
            {
              "id": "check-db",
              "action": "shell.exec",
              "params": { "command": "pg_isready" }
            }
          ],
          [
            {
              "id": "check-cache",
              "action": "http.get",
              "params": { "url": "${{inputs.cache_url}}/ping" }
            }
          ]
        ]
      }
    }
  ]
}
```

Use `"mode": "race"` to complete when the first branch finishes.

## 5. Human-in-the-Loop Approval

Reasoning node for agent decision:

```json
{
  "steps": [
    {
      "id": "analyze",
      "action": "http.get",
      "params": { "url": "${{inputs.target_url}}" }
    },
    {
      "id": "approve",
      "type": "reasoning",
      "depends_on": ["analyze"],
      "config": {
        "prompt_context": "Review analysis results and decide whether to proceed with deployment",
        "data_inject": { "analysis": "steps.analyze.output" },
        "options": [
          { "id": "approve", "description": "Proceed with deployment" },
          { "id": "reject", "description": "Cancel deployment" },
          { "id": "modify", "description": "Modify parameters and retry" }
        ],
        "timeout": "1h",
        "fallback": "reject"
      }
    },
    {
      "id": "deploy",
      "action": "shell.exec",
      "depends_on": ["approve"],
      "condition": "steps.approve.output.choice == 'approve'",
      "params": { "command": "deploy.sh" }
    }
  ]
}
```

## 6. Error Recovery with Fallback

Retry + fallback step for graceful degradation:

```json
{
  "steps": [
    {
      "id": "primary",
      "action": "http.get",
      "params": { "url": "${{inputs.primary_url}}" },
      "retry": { "max": 2, "backoff": "exponential", "delay": "1s" },
      "on_error": { "strategy": "fallback_step", "fallback_step": "backup" }
    },
    {
      "id": "backup",
      "action": "http.get",
      "params": { "url": "${{inputs.backup_url}}" }
    }
  ]
}
```

## 7. Sub-Workflow Composition

Parent workflow calls a child template:

```json
{
  "steps": [
    {
      "id": "prepare",
      "action": "crypto.uuid",
      "params": {}
    },
    {
      "id": "run-pipeline",
      "action": "workflow.run",
      "depends_on": ["prepare"],
      "params": {
        "template_name": "data-pipeline",
        "version": "v1",
        "params": {
          "source": "${{inputs.data_source}}",
          "run_id": "${{steps.prepare.output.uuid}}"
        }
      }
    }
  ]
}
```

## 8. Nested Flow Control

Parallel branches containing loops:

```json
{
  "steps": [
    {
      "id": "parallel-process",
      "type": "parallel",
      "config": {
        "mode": "all",
        "branches": [
          [
            {
              "id": "batch-a",
              "type": "loop",
              "config": {
                "mode": "for_each",
                "over": "[\"x\",\"y\",\"z\"]",
                "max_iter": 10,
                "body": [
                  {
                    "id": "hash",
                    "action": "crypto.hash",
                    "params": { "data": "${{loop.item}}" }
                  }
                ]
              }
            }
          ],
          [{ "id": "generate-id", "action": "crypto.uuid", "params": {} }]
        ]
      }
    }
  ]
}
```

## 9. Complete MCP Lifecycle

Full define -> run -> status -> signal -> status flow:

### Step 1: Define template

```json
// opcode.define
{
  "name": "approval-flow",
  "agent_id": "my-agent",
  "definition": {
    "steps": [
      {
        "id": "check",
        "action": "http.get",
        "params": { "url": "${{inputs.url}}" }
      },
      {
        "id": "decide",
        "type": "reasoning",
        "depends_on": ["check"],
        "config": {
          "prompt_context": "Review data and approve",
          "options": [
            { "id": "approve", "description": "Approve" },
            { "id": "reject", "description": "Reject" }
          ],
          "timeout": "30m",
          "fallback": "reject"
        }
      }
    ]
  }
}
// Returns: { "name": "approval-flow", "version": "v1" }
```

### Step 2: Run workflow

```json
// opcode.run
{
  "template_name": "approval-flow",
  "agent_id": "my-agent",
  "params": { "url": "https://api.example.com/data" }
}
// Returns: { "status": "suspended", "workflow_id": "abc-123", ... }
```

### Step 3: Check status

```json
// opcode.status
{ "workflow_id": "abc-123" }
// Returns: { "status": "suspended", "steps": { "decide": { "status": "suspended" } } }
```

### Step 4: Resolve decision

```json
// opcode.signal
{
  "workflow_id": "abc-123",
  "signal_type": "decision",
  "step_id": "decide",
  "payload": { "choice": "approve" },
  "agent_id": "my-agent",
  "reasoning": "Data looks correct"
}
// Returns: { "ok": true }
```

### Step 5: Verify completion

```json
// opcode.status
{ "workflow_id": "abc-123" }
// Returns: { "status": "completed", "output": {...} }
```

## 10. Scripting with shell.exec

`shell.exec` supports any language. Scripts receive input via **stdin** and produce output via **stdout**. JSON stdout is **auto-parsed**.

**Convention**: stdin=JSON, stdout=JSON, stderr=errors, non-zero exit=failure. Use `stdout_raw` for unprocessed text.

| Language | Command   | Args                  | Boilerplate                                                 |
| -------- | --------- | --------------------- | ----------------------------------------------------------- |
| Bash     | `bash`    | `["script.sh"]`       | `set -euo pipefail; input=$(cat -)`                         |
| Python   | `python3` | `["script.py"]`       | `json.load(sys.stdin)` -> `json.dump(result, sys.stdout)`   |
| Node     | `node`    | `["script.js"]`       | Read stdin stream -> `JSON.parse` -> `JSON.stringify`       |
| Go       | `go`      | `["run","script.go"]` | `json.NewDecoder(os.Stdin)` -> `json.NewEncoder(os.Stdout)` |

Scripts that output JSON can chain with `${{steps.X.output.stdout.field}}`.

### Bash

```bash
#!/usr/bin/env bash
set -euo pipefail
input=$(cat -)
name=$(echo "$input" | jq -r '.name')
echo "{\"greeting\": \"hello ${name}\"}"
```

```json
{
  "id": "greet",
  "action": "shell.exec",
  "params": {
    "command": "bash",
    "args": ["scripts/greet.sh"],
    "stdin": "${{steps.fetch.output.body}}"
  }
}
```

### Python

```python
#!/usr/bin/env python3
import sys, json
data = json.load(sys.stdin)
result = {"total": sum(data["values"]), "count": len(data["values"])}
json.dump(result, sys.stdout)
```

```json
{
  "id": "summarize",
  "action": "shell.exec",
  "params": {
    "command": "python3",
    "args": ["scripts/summarize.py"],
    "stdin": "${{steps.fetch.output.body}}"
  }
}
```

### Node.js

```javascript
#!/usr/bin/env node
let input = "";
process.stdin.on("data", (c) => (input += c));
process.stdin.on("end", () => {
  const data = JSON.parse(input);
  const result = { ids: data.items.map((i) => i.id) };
  process.stdout.write(JSON.stringify(result));
});
```

```json
{
  "id": "extract-ids",
  "action": "shell.exec",
  "params": {
    "command": "node",
    "args": ["scripts/extract.js"],
    "stdin": "${{steps.fetch.output.body}}"
  }
}
```

### Go

```go
package main

import (
    "encoding/json"
    "os"
)

func main() {
    var data map[string]any
    json.NewDecoder(os.Stdin).Decode(&data)
    result := map[string]any{"processed": true, "source": data["name"]}
    json.NewEncoder(os.Stdout).Encode(result)
}
```

```json
{
  "id": "process",
  "action": "shell.exec",
  "params": {
    "command": "go",
    "args": ["run", "scripts/process.go"],
    "stdin": "${{steps.fetch.output.body}}"
  }
}
```

### Chaining script output

Since JSON stdout is auto-parsed, the next step accesses fields directly:

```json
{
  "id": "use-result",
  "action": "http.post",
  "depends_on": ["greet"],
  "params": {
    "url": "${{inputs.api_url}}",
    "body": { "message": "${{steps.greet.output.stdout.greeting}}" }
  }
}
```

Use `${{steps.X.output.stdout_raw}}` when you need the raw string (e.g., for non-JSON text or when preserving exact formatting).

### references/workflow-schema.md

# Workflow Schema Reference

## WorkflowDefinition

```json
{
  "steps": [],
  "inputs": {},
  "timeout": "5m",
  "on_timeout": "fail",
  "on_complete": null,
  "on_error": null,
  "metadata": {}
}
```

| Field         | Type             | Required | Description                                     |
| ------------- | ---------------- | -------- | ----------------------------------------------- |
| `steps`       | StepDefinition[] | yes      | Workflow steps                                  |
| `inputs`      | map[string]any   | no       | Input parameters (supports ${{}} interpolation) |
| `timeout`     | string           | no       | Workflow deadline (e.g., "5m", "1h")            |
| `on_timeout`  | string           | no       | `fail` (default), `suspend`, `cancel`           |
| `on_complete` | StepDefinition   | no       | Hook step after completion                      |
| `on_error`    | StepDefinition   | no       | Hook step on workflow failure                   |
| `metadata`    | map[string]any   | no       | Arbitrary metadata                              |

## StepDefinition

```json
{
  "id": "step-id",
  "type": "action",
  "action": "http.get",
  "params": {},
  "depends_on": [],
  "condition": "",
  "timeout": "30s",
  "retry": null,
  "on_error": null,
  "config": null
}
```

| Field        | Type         | Required | Description                                      |
| ------------ | ------------ | -------- | ------------------------------------------------ |
| `id`         | string       | yes      | Unique step ID within workflow                   |
| `type`       | StepType     | no       | Default:`action`                                 |
| `action`     | string       | no       | Action name (required for action type)           |
| `params`     | object       | no       | Action parameters (supports ${{}} interpolation) |
| `depends_on` | string[]     | no       | Step IDs that must complete first                |
| `condition`  | string       | no       | CEL guard expression; step skipped if false      |
| `timeout`    | string       | no       | Step-level timeout                               |
| `retry`      | RetryPolicy  | no       | Retry configuration                              |
| `on_error`   | ErrorHandler | no       | Error handling strategy                          |
| `config`     | object       | no       | Type-specific config (see below)                 |

## Type-Specific Configs

### ConditionConfig

```json
{
  "expression": "inputs.env == 'prod'",
  "branches": {
    "true": [ { "id": "deploy", "action": "shell.exec", "params": {...} } ],
    "false": [ { "id": "test", "action": "shell.exec", "params": {...} } ]
  },
  "default": []
}
```

| Field        | Type                        | Required | Description                |
| ------------ | --------------------------- | -------- | -------------------------- |
| `expression` | string                      | yes      | CEL expression to evaluate |
| `branches`   | map[string]StepDefinition[] | yes      | Value -> steps mapping     |
| `default`    | StepDefinition[]            | no       | Steps if no branch matches |

Sub-step IDs are namespaced: `parentID.branchName.subStepID`.

### LoopConfig

```json
{
  "mode": "for_each",
  "over": "[\"a\",\"b\",\"c\"]",
  "condition": "",
  "body": [
    {
      "id": "process",
      "action": "crypto.hash",
      "params": { "data": "${{loop.item}}" }
    }
  ],
  "max_iter": 100
}
```

| Field       | Type             | Required    | Description                                          |
| ----------- | ---------------- | ----------- | ---------------------------------------------------- |
| `mode`      | string           | yes         | `for_each`, `while`, `until`                         |
| `over`      | string           | for_each    | Expression producing iterable (GoJQ or JSON literal) |
| `condition` | string           | while/until | CEL condition for while/until loops                  |
| `body`      | StepDefinition[] | yes         | Steps to execute per iteration                       |
| `max_iter`  | int              | no          | Maximum iterations (safety limit)                    |

Loop variables: `${{loop.item}}`, `${{loop.index}}`. In CEL: `iter.item`, `iter.index`.

### ParallelConfig

```json
{
  "mode": "all",
  "branches": [
    [ { "id": "branch-a", "action": "http.get", "params": {...} } ],
    [ { "id": "branch-b", "action": "http.get", "params": {...} } ]
  ]
}
```

| Field      | Type               | Required | Description                                              |
| ---------- | ------------------ | -------- | -------------------------------------------------------- |
| `branches` | StepDefinition[][] | yes      | Array of step arrays (one per branch)                    |
| `mode`     | string             | no       | `all` (default): wait for all; `race`: first branch wins |

### WaitConfig

```json
{ "duration": "5s" }
```

| Field      | Type   | Required | Description                     |
| ---------- | ------ | -------- | ------------------------------- |
| `duration` | string | no       | Time to wait (e.g., "5s", "1m") |
| `signal`   | string | no       | Wait for named signal           |

One of `duration` or `signal` is required.

### ReasoningConfig

```json
{
  "prompt_context": "Review analysis and decide next action",
  "data_inject": { "analysis": "steps.analyze.output" },
  "options": [
    { "id": "approve", "description": "Proceed with deployment" },
    { "id": "reject", "description": "Cancel deployment" }
  ],
  "timeout": "1h",
  "fallback": "reject",
  "target_agent": ""
}
```

| Field            | Type              | Required | Description                                       |
| ---------------- | ----------------- | -------- | ------------------------------------------------- |
| `prompt_context` | string            | yes      | Context for the decision maker                    |
| `data_inject`    | map[string]string | no       | Step output paths to inject into decision context |
| `options`        | ReasoningOption[] | no       | Available choices. Empty = free-form              |
| `timeout`        | string            | no       | Decision deadline                                 |
| `fallback`       | string            | no       | Option ID auto-selected on timeout                |
| `target_agent`   | string            | no       | Specific agent to resolve                         |

## RetryPolicy

```json
{ "max": 3, "backoff": "exponential", "delay": "1s", "max_delay": "30s" }
```

| Field       | Type   | Default | Description                                 |
| ----------- | ------ | ------- | ------------------------------------------- |
| `max`       | int    | 0       | Maximum retry attempts                      |
| `backoff`   | string | `none`  | `none`, `linear`, `exponential`, `constant` |
| `delay`     | string | -       | Initial delay (e.g., "500ms", "1s")         |
| `max_delay` | string | -       | Cap on backoff delay                        |

## ErrorHandler

```json
{ "strategy": "fallback_step", "fallback_step": "backup-step" }
```

| Field           | Type   | Required | Description                                         |
| --------------- | ------ | -------- | --------------------------------------------------- |
| `strategy`      | string | yes      | `ignore`, `fail_workflow`, `fallback_step`, `retry` |
| `fallback_step` | string | no       | Step ID for fallback_step strategy                  |

## Workflow Statuses

`pending` -> `active` -> `completed` / `failed` / `cancelled` / `suspended`

`suspended` -> `active` (resume) / `cancelled` / `failed`

## Step Statuses

`pending` -> `scheduled` -> `running` -> `completed` / `failed` / `skipped` / `suspended` / `retrying`

`suspended` -> `running` (resume) / `failed` / `skipped`

`retrying` -> `running` (retry) / `failed`

## Signal Types

| Type       | Description                           |
| ---------- | ------------------------------------- |
| `decision` | Resolve a pending reasoning decision  |
| `data`     | Inject data into a suspended workflow |
| `cancel`   | Cancel the workflow                   |
| `retry`    | Retry a failed step                   |
| `skip`     | Skip a suspended step                 |

## Event Types

For use with `opcode.query` resource `events` filter `event_type`:

**Workflow lifecycle**: `workflow_started`, `workflow_completed`, `workflow_failed`, `workflow_cancelled`, `workflow_suspended`, `workflow_resumed`, `workflow_timed_out`

**Step lifecycle**: `step_started`, `step_completed`, `step_failed`, `step_skipped`, `step_retrying`, `step_suspended`

**Decision**: `decision_requested`, `decision_resolved`

**Signal**: `signal_received`, `variable_set`, `dag_mutated`

**Error handling**: `step_retry_attempt`, `error_handler_invoked`, `step_fallback`, `step_ignored`

**Circuit breaker**: `circuit_breaker_open`, `circuit_breaker_half_open`, `circuit_breaker_closed`

**Flow control**: `condition_evaluated`, `loop_iter_started`, `loop_iter_completed`, `loop_completed`, `parallel_started`, `parallel_completed`, `wait_started`, `wait_completed`

## Triggers (Template-level)

The `triggers` field in `opcode.define` stores trigger metadata on the template. Currently used as a storage placeholder for cron/webhook configuration. Scheduled jobs are created separately via the Store API / web panel.

```json
{
  "triggers": {
    "cron": [
      {
        "name": "daily-cleanup",
        "expression": "0 2 * * *",
        "enabled": true,
        "params": { "retention_days": 30 }
      }
    ]
  }
}
```

### ScheduledJob

Cron jobs are the primary trigger implementation. Managed via web panel (Scheduler page) or Store API.

```json
{
  "id": "uuid",
  "template_name": "my-template",
  "template_version": "v1",
  "cron_expression": "0 * * * *",
  "params": { "key": "value" },
  "agent_id": "bot-1",
  "enabled": true,
  "last_run_at": "RFC3339",
  "next_run_at": "RFC3339",
  "last_run_status": "completed"
}
```

| Field              | Type   | Required | Description                   |
| ------------------ | ------ | -------- | ----------------------------- |
| `id`               | string | auto     | UUID, auto-generated          |
| `template_name`    | string | yes      | Template to execute           |
| `template_version` | string | no       | Version (default: latest)     |
| `cron_expression`  | string | yes      | Standard 5-field Unix cron    |
| `params`           | object | no       | Input parameters for each run |
| `agent_id`         | string | yes      | Agent identity for executions |
| `enabled`          | bool   | yes      | Whether job is active         |
| `last_run_at`      | string | auto     | Last execution timestamp      |
| `next_run_at`      | string | auto     | Next scheduled execution      |
| `last_run_status`  | string | auto     | Status of last run            |

### Cron Expression Format

Standard 5-field Unix cron (via `robfig/cron` v3):

```plaintext
┌───────── minute (0-59)
│ ┌─────── hour (0-23)
│ │ ┌───── day of month (1-31)
│ │ │ ┌─── month (1-12)
│ │ │ │ ┌─ day of week (0-6, Sun=0)
│ │ │ │ │
* * * * *
```

Examples: `*/15 * * * *` (every 15 min), `0 2 * * *` (daily 2am), `0 * * * *` (hourly).

The scheduler ticks every 60 seconds, executes due jobs, and recovers missed jobs on startup via `RecoverMissed()`. Concurrent executions of the same job are deduplicated.

## Real-time Notifications

Use `workflow.notify` to push notifications to the agent at any point in the workflow. The agent is identified by the workflow's `agent_id`. If the agent is not connected via SSE, the step completes without error (best-effort).

```json
{
  "steps": [
    {
      "id": "fetch",
      "action": "http.get",
      "params": { "url": "https://api.example.com/data" }
    },
    {
      "id": "notify-done",
      "action": "workflow.notify",
      "params": {
        "message": "Data fetch complete",
        "data": "${{steps.fetch.output}}"
      },
      "depends_on": ["fetch"]
    }
  ]
}
```

Scheduled workflow example -- notify the agent on failure:

```json
{
  "steps": [
    {
      "id": "check",
      "action": "http.get",
      "params": { "url": "https://api.example.com/health" }
    },
    {
      "id": "alert",
      "action": "workflow.notify",
      "params": {
        "message": "Health check failed: ${{steps.check.output.status_code}}"
      },
      "depends_on": ["check"],
      "condition": "${{steps.check.output.status_code != 200}}"
    }
  ]
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rendis",
  "slug": "opcode",
  "displayName": "Opcode",
  "latest": {
    "version": "1.2.2",
    "publishedAt": 1770958664660,
    "commit": "https://github.com/openclaw/skills/commit/aa3f7fc4c7006a7f09db92f05c05cc60545be03e"
  },
  "history": [
    {
      "version": "1.2.1",
      "publishedAt": 1770846838991,
      "commit": "https://github.com/openclaw/skills/commit/fb89c5d1344f68a86c1f1fb8d966c95896e7f514"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770773649285,
      "commit": "https://github.com/openclaw/skills/commit/28b778483dc4aa3704a5f2987adf7ed70f03b62e"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770754343185,
      "commit": "https://github.com/openclaw/skills/commit/32aee7c0ff478514955d9f40434c8d3cf89733a4"
    }
  ]
}
```

