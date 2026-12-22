# Agent Manager skill

## What this file is for

This file is a concise integration contract for AI tool callers and gateway implementers.

This `skill.md` is a compact integration guide for Clawhub and other AI clients.

Agent Manager is an orchestration kernel for external AI planners. External AI builds plans, and Agent Manager validates, schedules, executes tools, enforces budgets, and provides replayable telemetry.

## Authentication

Use `X-Run-Token` for owner attribution and optional access control.

- `REQUIRE_RUN_TOKEN=1` enables token enforcement.
- `RUN_TOKENS` contains allowed token values.

Example header:

```http
X-Run-Token: tenant-a
```

## Capability discovery and endpoint map

Start with:

- `GET /v1/capabilities`
- `GET /v1/provider-adapter/schema`

Core endpoints:

- `POST /v1/plan` (validate plus recommendations)
- `POST /v1/plan/validate`
- `POST /v1/plan/generate`
- `POST /v1/run`
- `POST /v1/run/sync`
- `GET /v1/run/:id`
- `GET /v1/run/:id/events?after=`
- `GET /v1/run/:id/stream`
- `GET /v1/run/:id/replay`
- `GET /v1/run/:id/report` (if enabled)
- `GET /v1/runs`
- `POST /v1/run/:id/cancel`
- `POST /v1/run/:id/task/:name/inject`
- `POST /v1/tools/register` (only when enabled)

## Provider selection

Provider choice follows this order:

1. `task.provider_id`
2. `run.options.provider_id`
3. `DEFAULT_PROVIDER_ID`
4. `mock`

Read provider availability from `capabilities.llm_providers.providers` and `capabilities.llm_providers.default_provider_id`.

## Recommended client flow

1. `GET /v1/capabilities`
2. `POST /v1/plan` with `{ plan, options }`
3. `POST /v1/run` (async) or `POST /v1/run/sync`
4. Stream with `GET /v1/run/:id/stream` or poll `GET /v1/run/:id/events?after=<seq>`
5. Read final run from `GET /v1/run/:id`
6. Export replay from `GET /v1/run/:id/replay`
7. Use `POST /v1/run/:id/task/:name/inject` for deterministic overrides when needed

## Tool-calling protocol rule

When a provider returns `tool_calls`, Agent Manager appends exactly one `role="tool"` message for each `tool_call_id` before the next provider round.

This prevents protocol errors in model APIs.

## SSE reliability and resume

`GET /v1/run/:id/stream` sends event `id` from event sequence numbers.

- Resume with `Last-Event-ID` header or `?after=` query.
- If idle and run is non-terminal, heartbeat comments are emitted:

```text
: ping
```

Heartbeat interval uses `SSE_HEARTBEAT_MS` (default `15000`).

## Event types

Common emitted event types include:

- `task_start`, `task_end`, `task_retry`
- `tool_call_requested`, `tool_call_start`, `tool_call_end`, `tool_call_failed`, `tool_call_started`, `tool_call_finished`
- `llm_step_start`, `llm_step_tool_calls`, `llm_step_final`
- `llm_round_start`, `llm_round_tool_calls`, `llm_round_final`
- `budget_violation`, `fallback_start`, `fallback_end`
- `run_complete`, `run_cancel_requested`
- `dependency_truncated`, `artifact_limit`

## Replay and report data

`GET /v1/run/:id/replay` returns stable replay JSON:

```json
{
  "run": { "id": "run_123", "created_at": 1700000000000, "status": "succeeded" },
  "plan_digest": "sha256:...",
  "events": [{ "seq": 1, "type": "task_start", "run_id": "run_123" }],
  "results_index": { "task_a": { "digest_hash": "sha256:..." } }
}
```

Run cost attribution is exposed per task in `run.metrics.cost_breakdown`:

```json
{
  "metrics": {
    "cost_breakdown": {
      "task_a": {
        "cost_est": 0.0021,
        "tier": "cheap",
        "tool_calls": 1
      }
    }
  }
}
```

## HTTP callback tools and timeout enforcement

Callback tools use `callback_url` and enforce `ToolSpec.timeout_ms`.

The execution signal combines run abort plus timeout. On timeout, tool result is structured with `error_code` as `TOOL_TIMEOUT` and `retryable: true`.


## Provider adapter contract

Use `GET /v1/provider-adapter/schema` to fetch `schema_version`, request and response schemas, and examples for your gateway implementation.


## Outbound security defaults

Outbound traffic is blocked by default until allowlists are configured.

- Provider and gateway calls require `OUTBOUND_ALLOWLIST`.
- Callback tools require `TOOL_CALLBACK_ALLOWLIST`.
- IP literal hostnames and redirect chains are blocked.

## Telemetry redaction

Enable `REDACT_TELEMETRY=1` with mode `hash` or `truncate` to redact sensitive event and replay fields for shared deployments.


## Environment variables

This service uses validated configuration from `src/config.ts`. Critical outbound controls: `OUTBOUND_HOST_ALLOWLIST`, `OUTBOUND_ALLOW_ALL`, `ALLOW_INSECURE_HTTP`, `TOOL_CALLBACK_ALLOWLIST`, `MAX_PROVIDER_REQUEST_BYTES`, `MAX_TOOL_CALLBACK_REQUEST_BYTES`, and redaction flags.

## Outbound data disclosure

When gateway or callback tools are enabled, task inputs, dependency payloads, and tool payloads may be sent outbound to allowed destinations. Keep allowlists strict in shared deployments.

## [Additional Markdown]

### README.md

# Agent Manager

Agent Manager is a Node.js + TypeScript + Express orchestration service for external AI clients.
It supports dynamic multi-agent planning, asynchronous run execution, incremental events, strict budget controls, and safe tool usage.

## Highlights

- Dynamic planning over HTTP with pluggable planner strategies.
- Asynchronous `/v1/run` execution with `run_id` polling and `/v1/run/:id/events` incremental feeds.
- Optional client-supplied plan execution (`POST /v1/run` with `plan`).
- Cost-aware execution with model tiers, owner pricing caps, retries, upgrades, and fallback.
- Tool hardening for public usage:
  - registration disabled by default
  - path traversal protection in `file_store`
  - arithmetic-only safe `js_eval`
- Run controls:
  - cancellation endpoint `/v1/run/:id/cancel`
  - event ring buffer cap
  - artifact bytes cap per run


## LLM provider

Agent Manager uses a provider adapter contract and treats the gateway provider as the recommended default.
This keeps the engine stable and avoids vendor SDK maintenance inside Agent Manager.

Routing priority is:
1. `task.provider_id`
2. `run.options.provider_id`
3. `DEFAULT_PROVIDER_ID` (or `LLM_PROVIDER`)
4. fallback `mock`

Use `GET /v1/provider-adapter/schema` to fetch the adapter request and response schema plus examples for implementing a custom gateway.

## Environment variables

| Variable | Default | Description |
|---|---:|---|
| `PORT` | `3000` | HTTP server port |
| `PERSIST_RUNS` | `0` | Persist run files under `./runs` when `1` |
| `ENABLE_TOOL_REGISTER` | `0` | Enable `POST /v1/tools/register` when `1` |
| `TOKENOWNER_MAX_RUNNING` | `8` | Max concurrently running runs per token owner |
| `TOKENOWNER_MAX_PER_MINUTE` | `60` | Max run creations/minute per token owner |
| `TOOL_ALLOWLIST` | empty | Comma-separated tool names allowed for external registration only (built-in tools remain available) |
| `MAX_EVENTS_PER_RUN` | `2000` | Max events stored per run (ring-buffer behavior) |
| `MAX_ARTIFACT_BYTES_PER_RUN` | `5000000` | Max artifact bytes written per run |
| `LLM_PROVIDER` | `gateway` | Preferred provider id if `DEFAULT_PROVIDER_ID` is not set |
| `DEFAULT_PROVIDER_ID` | `gateway` | Default provider id used by registry resolution |
| `GATEWAY_URL` | empty | Base URL for the provider adapter gateway |
| `GATEWAY_STEP_PATH` | `/v1/llm/step` | Gateway adapter path joined to `GATEWAY_URL` |
| `GATEWAY_API_KEY` | empty | Optional bearer token sent to gateway |
| `GATEWAY_TIMEOUT_MS` | `30000` | Provider-level timeout cap for gateway calls |
| `SSE_HEARTBEAT_MS` | `15000` | SSE idle heartbeat interval |
| `REQUIRE_RUN_TOKEN` | `0` | Require `X-Run-Token` when set to `1` |
| `RUN_TOKENS` | empty | Comma-separated allowed run tokens when auth is enabled |
| `OUTBOUND_ALLOWLIST` | empty | Comma-separated outbound allowlist for provider and gateway targets. Supports exact host, wildcard subdomain, optional scheme and port pinning |
| `TOOL_CALLBACK_ALLOWLIST` | empty | Comma-separated outbound allowlist for callback tools |
| `MAX_PROVIDER_REQUEST_BYTES` | `1000000` | Maximum JSON payload bytes for outbound provider requests |
| `MAX_TOOL_CALLBACK_REQUEST_BYTES` | `200000` | Maximum JSON payload bytes for outbound callback tool requests |
| `REDACT_TELEMETRY` | `0` | Enable telemetry redaction on replay/report/events/stream when set to `1` |
| `REDACT_TELEMETRY_MODE` | `none` | Redaction mode: `none`, `hash`, `truncate` |
| `REDACT_TELEMETRY_TRUNCATE_CHARS` | `200` | Truncate length when redaction mode is `truncate` |


## Planner strategies

Available strategies are returned by `GET /v1/capabilities`.

- `heuristic_v1` (default): existing heuristic behavior.
- `safe_minimal_v2`: prefers single mode and stricter tool usage.

Use strategy hints in:

- `POST /v1/plan` -> `options.strategy_hint`
- `POST /v1/run` -> `options.strategy_hint`

Additional split-control options are supported in `options` for both endpoints:
`goal_type`, `risk_level`, `must_verify`, `tool_preference`, `latency_hint_ms`, `max_cost_override`.

Unknown hints return:

```json
{ "code": "STRATEGY_NOT_FOUND", "message": "...", "retryable": false, "at": "strategy_hint" }
```

## Key endpoints

### POST /v1/plan

```json
{
  "user_request": "Analyze and verify with tools",
  "options": {
    "budget_level": "normal",
    "strategy_hint": "safe_minimal_v2"
  }
}
```

### POST /v1/plan/validate

```json
{
  "plan": {
    "mode": "single",
    "rationale": "client plan",
    "budget": {
      "max_steps": 2,
      "max_tool_calls": 2,
      "max_latency_ms": 2000,
      "max_cost_estimate": 1,
      "max_model_upgrades": 1
    },
    "invariants": [],
    "success_criteria": [],
    "tasks": [
      {
        "name": "single_executor",
        "agent": "executor",
        "input": "compute",
        "depends_on": [],
        "tools_allowed": ["js_eval"],
        "model": "gpt-lite",
        "reasoning_level": "low",
        "max_output_tokens": 80
      }
    ],
    "output_contract": { "type": "json" }
  }
}
```

### POST /v1/run

With planner:

```json
{
  "user_request": "Analyze and verify",
  "idempotency_key": "run-1",
  "options": {
    "budget_level": "normal",
    "strategy_hint": "heuristic_v1",
    "max_concurrency": 8
  }
}
```

With client plan:

```json
{
  "plan": { "mode": "single", "rationale": "client", "budget": { "max_steps": 1, "max_tool_calls": 1, "max_latency_ms": 1000, "max_cost_estimate": 1, "max_model_upgrades": 0 }, "invariants": [], "success_criteria": [], "tasks": [{ "name": "single_executor", "agent": "executor", "input": "compute", "depends_on": [], "tools_allowed": [], "model": "gpt-lite", "reasoning_level": "low", "max_output_tokens": 64 }], "output_contract": { "type": "json" } }
}
```

Response:

```json
{ "run_id": "...", "status": "queued" }
```

### POST /v1/run/:id/cancel

A cancellation request aborts queued/running runs and appends `run_cancelled` event.

Cancels queued/running runs and returns run object with:

```json
{
  "error": {
    "code": "RUN_CANCELLED",
    "message": "Run cancelled",
    "retryable": false,
    "at": "cancel"
  }
}
```

### GET /v1/run/:id/events?after=n

```json
{
  "next": 12,
  "events": [
    { "ts": 1700000000000, "type": "task_start", "run_id": "...", "task_name": "planner", "data": {} }
  ]
}
```

### GET /v1/capabilities

Includes machine-readable service capabilities, strategy list, defaults, rate limits, endpoint templates, and provider catalog metadata (`llm_providers`).

### GET /openapi.json

Returns OpenAPI JSON document for client generation/discovery.

### GET /v1/provider-adapter/schema

Returns adapter contract schema, endpoint path, and request/response examples for gateway implementations.

## Run locally

```bash
npm ci
npm run test
npm run build
npm run start
```


### POST /v1/run/sync

Optional synchronous wrapper for short tasks. It enqueues a run and waits up to `RUN_SYNC_TIMEOUT_MS` (default `30000`) for terminal state.

### Events cursor response

`GET /v1/run/:id/events?after=n` returns:

```json
{
  "base": 120,
  "next": 128,
  "events": [],
  "truncated": false
}
```

- `base` is the current global cursor start in the ring buffer.
- `truncated=true` indicates the requested cursor was older than retained events.


### GET /v1/run/:id/report

Returns a consolidated run report from in-memory state: plan summary, task results, events (with `logs_base`), metrics, and final output fields.

## Dry run behavior

Set `options.dry_run=true` on `POST /v1/run` or `POST /v1/run/sync` to validate and normalize execution inputs without creating a run.

Dry-run response shape:

```json
{
  "ok": true,
  "dry_run": true,
  "normalized_plan": { "mode": "single" },
  "estimated_cost": 0.08,
  "estimated_latency_ms": 35000,
  "task_count": 1
}
```

Dry runs do not return `run_id` and are not stored.

## Authentication and multi-tenant controls

Optional token enforcement for shared deployments:

- `REQUIRE_RUN_TOKEN=1`
- `RUN_TOKENS=a,b,c`

When enabled, clients must send `X-Run-Token` for planning/run/report/event endpoints, including `/v1/runs`.
Invalid or missing tokens return:

```json
{ "code": "AUTH_INVALID_TOKEN", "message": "Missing or invalid X-Run-Token", "retryable": false, "at": "auth" }
```

## Run listing and resume

Use `GET /v1/runs` to list runs with pagination.

Query params:
- `limit` (default 50, max 200)
- `cursor` (opaque)
- `status` (optional)

Response:

```json
{
  "runs": [
    { "id": "...", "created_at": 1700000000000, "status": "succeeded", "plan_digest": "...", "summary": "...", "owner": "owner-a" }
  ],
  "next_cursor": "..."
}
```

## SSE stream heartbeat

`GET /v1/run/:id/stream` emits standard SSE `data:` events and heartbeat comments while idle:

```text
: ping
```

Heartbeat interval is controlled by `SSE_HEARTBEAT_MS` (default 15000).

## Error catalog endpoint

`GET /v1/errors` returns a machine-readable list of known error codes and retry guidance.

## Callback tools and timeout behavior

Registered callback tools (`callback_url`) are invoked by HTTP POST and enforce `timeout_ms`.
On timeout, tools return:

```json
{ "ok": false, "output": { "error": "TOOL_TIMEOUT", "retryable": true } }
```

## External planner first contract

- `POST /v1/plan` accepts either `{ plan, options }` for validation/recommendation or `{ user_request, options }` for backward-compatible generation.
- `POST /v1/plan/generate` keeps heuristic plan generation as a convenience endpoint.
- `GET /v1/run/:id/replay` returns a stable replay payload with plan digest and ordered events.
- `POST /v1/run/:id/task/:name/inject` allows deterministic task payload injection for queued/running tasks.

## Tool-calling protocol guarantee

When a model/provider round returns `tool_calls`, Agent Manager executes each requested tool and appends exactly one `role="tool"` message per `tool_call_id` before the next provider round.
This prevents orphaned tool calls, duplicate tool results, and protocol drift.

## Integrations

- Clawhub and other AI clients: [`skill.md`](./skill.md)


## Outbound data flow and security defaults

By default, outbound network calls are blocked unless allowlists are configured.

- Provider/gateway calls require `OUTBOUND_ALLOWLIST`.
- Callback tools require `TOOL_CALLBACK_ALLOWLIST`.
- IP literal targets are blocked.
- URLs with embedded username/password are blocked.
- Redirects are blocked with `fetch(..., { redirect: "error" })`.
- DNS resolution blocks private, loopback, link-local, multicast, and unspecified addresses.

Use `GET /v1/provider-adapter/schema` to integrate gateways safely.

## Telemetry redaction

Set `REDACT_TELEMETRY=1` to redact sensitive values in replay/report/events/stream output.

- `REDACT_TELEMETRY_MODE=hash` replaces strings with sha256 and length metadata.
- `REDACT_TELEMETRY_MODE=truncate` keeps a short preview plus length metadata.

Redaction applies to telemetry output and persisted traces, not live execution inputs.


## Configuration

Node.js requirement: `>=20` (see `package.json`).

All runtime settings are validated in `src/config.ts`.

| Variable | Default | Notes |
|---|---|---|
| PORT | 3000 | API port |
| PERSIST_RUNS | 0 | Persist run files when enabled |
| PROVIDER | gateway if `GATEWAY_URL` set, else mock | Provider selection (`gateway|openai|mock`) |
| DEFAULT_PROVIDER_ID | empty | Optional provider override |
| LLM_PROVIDER | empty | Legacy provider override |
| GATEWAY_URL | empty | Gateway base URL |
| GATEWAY_STEP_PATH | /v1/llm/step | Gateway route path |
| GATEWAY_API_KEY | empty | Bearer token for gateway calls |
| GATEWAY_TIMEOUT_MS | 30000 | Gateway timeout cap |
| OPENAI_API_KEY | empty | Enables OpenAI provider |
| ANTHROPIC_API_KEY | empty | Enables Anthropic stub provider |
| OUTBOUND_HOST_ALLOWLIST | empty | Comma-separated allowed outbound hosts (supports `.example.com`) |
| OUTBOUND_ALLOWLIST | empty | Backward-compatible outbound allowlist alias |
| OUTBOUND_ALLOW_ALL | 0 | Explicitly allow any outbound host |
| ALLOW_INSECURE_HTTP | 0 | Allow HTTP only for localhost in dev |
| ALLOW_INSECURE_HTTP_TOOLS | 0 | Allow HTTP callback tool endpoints |
| MAX_PROVIDER_REQUEST_BYTES | 1000000 | Max gateway request JSON size |
| MAX_TOOL_CALLBACK_REQUEST_BYTES | 200000 | Max callback request JSON size |
| TOOL_CALLBACK_MAX_BYTES | 262144 | Max callback response body bytes |
| ENABLE_TOOL_REGISTER / ENABLE_TOOL_REGISTRATION | 0 | Enables external tool registration endpoint |
| TOOL_ALLOWLIST | empty | Allowed externally registered tool names |
| TOOL_CALLBACK_ALLOWLIST | empty | Allowed callback destination hosts |
| REQUIRE_RUN_TOKEN | 0 | Require X-Run-Token |
| RUN_TOKENS | empty | Allowed token values when required |
| ALLOW_ANONYMOUS_READ | 0 | If 0, GET run/replay/report/events requires token even when auth not required |
| TOKENOWNER_MAX_RUNNING | 8 | Max concurrent runs per owner |
| TOKENOWNER_MAX_PER_MINUTE | 60 | Max run creations per minute per owner |
| RUN_SYNC_TIMEOUT_MS | 30000 | Sync run timeout |
| RUN_TTL_MS | 3600000 | Non-terminal run retention |
| RUN_TTL_TERMINAL_MS | 3600000 | Terminal run retention |
| MAX_RUNS_IN_MEMORY | 5000 | In-memory run cap |
| MAX_EVENTS_PER_RUN | 2000 | Event ring buffer cap |
| MAX_ARTIFACT_BYTES_PER_RUN | 5000000 | Per-run artifact cap |
| MAX_DEP_PAYLOAD_BYTES | 262144 | Dependency payload propagation cap |
| SSE_HEARTBEAT_MS | 15000 | SSE heartbeat interval |
| REDACT_TELEMETRY | 0 | Redact replay/report/events/stream payload data |
| REDACT_TELEMETRY_MODE | none | `none|hash|truncate` |
| REDACT_TELEMETRY_TRUNCATE_CHARS | 200 | Truncate length when enabled |
| REDACT_EVENTS | 0 | Redact large/sensitive event data keys |

### Outbound data flow

Outbound traffic is disabled by default unless allowlists or explicit `OUTBOUND_ALLOW_ALL=1` are configured.
Provider gateway and callback tools both use `safeFetch` protections (allowlist, DNS checks, redirect blocking, timeout, and body caps).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nonightwatch",
  "slug": "agentmanager",
  "displayName": "Agent-manager-for-AI-planner",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771459213430,
    "commit": "https://github.com/openclaw/skills/commit/e74f73e2246a6f8751adf23a062cf5a19faf6742"
  },
  "history": []
}
```

### openapi/openapi.json

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Agent Manager API",
    "version": "1.0.0"
  },
  "paths": {
    "/healthz": {
      "get": {
        "responses": {
          "200": {
            "description": "Health"
          }
        }
      }
    },
    "/openapi.json": {
      "get": {
        "responses": {
          "200": {
            "description": "OpenAPI document"
          }
        }
      }
    },
    "/v1/capabilities": {
      "get": {
        "responses": {
          "200": {
            "description": "Capabilities"
          }
        }
      }
    },
    "/v1/tools": {
      "get": {
        "responses": {
          "200": {
            "description": "List tools with current tools_version"
          }
        }
      }
    },
    "/v1/tools/register": {
      "post": {
        "responses": {
          "200": {
            "description": "Register tools"
          },
          "400": {
            "description": "Invalid tool spec"
          },
          "403": {
            "description": "Tool registration disabled or disallowed"
          }
        }
      }
    },
    "/v1/plan": {
      "post": {
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "user_request": {
                    "type": "string"
                  },
                  "options": {
                    "type": "object",
                    "properties": {
                      "budget_level": {
                        "type": "string",
                        "enum": [
                          "cheap",
                          "normal",
                          "thorough"
                        ]
                      },
                      "strategy_hint": {
                        "type": "string"
                      },
                      "goal_type": {
                        "type": "string",
                        "enum": [
                          "answer",
                          "code",
                          "analysis",
                          "tooling"
                        ]
                      },
                      "risk_level": {
                        "type": "string",
                        "enum": [
                          "low",
                          "medium",
                          "high"
                        ]
                      },
                      "must_verify": {
                        "type": "boolean"
                      },
                      "tool_preference": {
                        "type": "string",
                        "enum": [
                          "avoid",
                          "allow",
                          "prefer"
                        ]
                      },
                      "latency_hint_ms": {
                        "type": "integer"
                      },
                      "max_cost_override": {
                        "type": "number"
                      }
                    }
                  }
                },
                "required": [
                  "user_request"
                ]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Plan"
          },
          "400": {
            "description": "Plan invalid or strategy not found"
          }
        }
      }
    },
    "/v1/plan/validate": {
      "post": {
        "responses": {
          "200": {
            "description": "Plan valid"
          },
          "400": {
            "description": "Plan invalid"
          }
        }
      }
    },
    "/v1/run": {
      "post": {
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "user_request": {
                    "type": "string"
                  },
                  "plan": {
                    "type": "object"
                  },
                  "idempotency_key": {
                    "type": "string"
                  },
                  "options": {
                    "type": "object",
                    "properties": {
                      "budget_level": {
                        "type": "string",
                        "enum": [
                          "cheap",
                          "normal",
                          "thorough"
                        ]
                      },
                      "strategy_hint": {
                        "type": "string"
                      },
                      "max_concurrency": {
                        "type": "integer"
                      },
                      "goal_type": {
                        "type": "string",
                        "enum": [
                          "answer",
                          "code",
                          "analysis",
                          "tooling"
                        ]
                      },
                      "risk_level": {
                        "type": "string",
                        "enum": [
                          "low",
                          "medium",
                          "high"
                        ]
                      },
                      "must_verify": {
                        "type": "boolean"
                      },
                      "tool_preference": {
                        "type": "string",
                        "enum": [
                          "avoid",
                          "allow",
                          "prefer"
                        ]
                      },
                      "latency_hint_ms": {
                        "type": "integer"
                      },
                      "max_cost_override": {
                        "type": "number"
                      }
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "202": {
            "description": "Run enqueued"
          },
          "400": {
            "description": "Request or plan invalid"
          },
          "429": {
            "description": "Rate limited"
          }
        }
      }
    },
    "/v1/run/{id}": {
      "get": {
        "parameters": [
          {
            "name": "id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Run"
          },
          "404": {
            "description": "Run not found"
          }
        }
      }
    },
    "/v1/run/{id}/cancel": {
      "post": {
        "parameters": [
          {
            "name": "id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Run cancelled or already terminal"
          },
          "404": {
            "description": "Run not found"
          }
        }
      }
    },
    "/v1/run/{id}/events": {
      "get": {
        "parameters": [
          {
            "name": "id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "after",
            "in": "query",
            "required": false,
            "schema": {
              "type": "integer",
              "minimum": 0
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Incremental events"
          },
          "404": {
            "description": "Run not found"
          }
        }
      }
    },
    "/v1/run/sync": {
      "post": {
        "responses": {
          "200": {
            "description": "Synchronous run result"
          },
          "400": {
            "description": "Validation/plan/strategy error"
          },
          "408": {
            "description": "Synchronous wait timeout"
          },
          "429": {
            "description": "Rate limited"
          }
        }
      }
    },
    "/v1/run/{id}/report": {
      "get": {
        "parameters": [
          {
            "in": "path",
            "name": "id",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Consolidated run report"
          },
          "404": {
            "description": "Run not found"
          }
        }
      }
    },
    "/v1/errors": {
      "get": {
        "summary": "List error catalog",
        "responses": {
          "200": {
            "description": "Error catalog"
          }
        }
      }
    },
    "/v1/runs": {
      "get": {
        "summary": "List runs",
        "parameters": [
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            }
          },
          {
            "in": "query",
            "name": "cursor",
            "schema": {
              "type": "string"
            }
          },
          {
            "in": "query",
            "name": "status",
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Run list"
          }
        }
      }
    },
    "/v1/run/{id}/stream": {
      "get": {
        "summary": "Stream run events",
        "description": "SSE stream with monotonic event ids. Supports Last-Event-ID and after query; heartbeat comments sent at SSE_HEARTBEAT_MS.",
        "responses": {
          "200": {
            "description": "SSE stream"
          }
        }
      }
    },
    "/v1/plan/generate": {
      "post": {
        "summary": "Generate plan (convenience)",
        "responses": {
          "200": {
            "description": "Plan"
          }
        }
      }
    },
    "/v1/run/{id}/replay": {
      "get": {
        "summary": "Replay run events",
        "responses": {
          "200": {
            "description": "Replay payload"
          }
        }
      }
    },
    "/v1/run/{id}/task/{name}/inject": {
      "post": {
        "summary": "Inject task result",
        "responses": {
          "200": {
            "description": "Injection accepted"
          }
        }
      }
    },
    "/v1/provider-adapter/schema": {
      "get": {
        "responses": {
          "200": {
            "description": "Provider adapter request and response schema"
          }
        }
      }
    }
  },
  "components": {
    "schemas": {}
  },
  "x-notes": [
    "dry_run responses do not create run records and do not return run_id",
    "REQUIRE_RUN_TOKEN=1 enforces X-Run-Token against RUN_TOKENS",
    "HTTP callback tools honor timeout_ms and return TOOL_TIMEOUT on abort",
    "External AI can submit full plans to /v1/plan for validation + recommendations",
    "Use /v1/plan/generate only as convenience heuristic generator",
    "Tool-calling loop appends exactly one tool result message per tool_call_id before next provider round"
  ],
  "x-security-env": {
    "OUTBOUND_ALLOWLIST": "allow outbound provider hosts",
    "TOOL_CALLBACK_ALLOWLIST": "allow outbound callback hosts",
    "REDACT_TELEMETRY": "redact replay/report/events/stream payload fields"
  }
}
```

### package.json

```json
{
  "name": "agent-manager",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "engines": {
    "node": ">=20"
  },
  "scripts": {
    "dev": "tsx watch src/server.ts",
    "build": "tsc -p tsconfig.json",
    "start": "node dist/src/server.js",
    "test": "vitest run"
  },
  "dependencies": {
    "express": "^4.21.2",
    "pino": "^9.6.0",
    "pino-http": "^10.3.0",
    "zod": "^3.24.2",
    "ajv": "^8.17.1"
  },
  "devDependencies": {
    "@types/express": "^4.17.21",
    "@types/node": "^22.13.10",
    "tsx": "^4.19.3",
    "typescript": "^5.8.2",
    "vitest": "^3.0.8"
  }
}
```

### src/app.ts

```typescript
import { existsSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import express from 'express';
import pinoHttpModule from 'pino-http';
import pino from 'pino';
import { z } from 'zod';
import { PlanRequestSchema, PlanSchema, RunRequestSchema, ToolSpecSchema, type RunError } from './types.js';
import { EnqueuePlanInvalidError, OrchestratorService, StrategyNotFoundError } from './services/orchestrator.js';
import { PlanValidationError, validatePlan } from './services/plan-validator.js';
import { ToolRegisterError } from './services/tools.js';
import { ERROR_CATALOG } from './errors/catalog.js';
import { digestOf } from './lib/utils.js';
import { getConfig } from './config.js';
import { redactEventForOutput, redactTelemetryValue } from './security/redaction.js';
import { GATEWAY_STEP_PATH, PROVIDER_ADAPTER_REQUEST_EXAMPLE, PROVIDER_ADAPTER_REQUEST_SCHEMA, PROVIDER_ADAPTER_RESPONSE_EXAMPLE, PROVIDER_ADAPTER_RESPONSE_SCHEMA } from './providers/adapter-contract.js';

const sendError = (res: express.Response, status: number, error: RunError): express.Response => res.status(status).json(error);

type ParsedRunRequest = {
  body: z.infer<typeof RunRequestSchema>;
  tokenOwner: string;
  syncTimeoutMs: number;
};

const resolveOpenApiPath = (): string => {
  const base = dirname(fileURLToPath(import.meta.url));
  const candidates = [join(base, '../openapi/openapi.json'), join(base, '../../openapi/openapi.json')];
  const found = candidates.find((p) => existsSync(p));
  if (!found) throw new Error('openapi.json not found');
  return found;
};

const tokenRequired = (): boolean => getConfig().REQUIRE_RUN_TOKEN;
const allowedTokens = (): Set<string> => new Set(getConfig().RUN_TOKENS.split(',').map((v) => v.trim()).filter(Boolean));

const parseTokenOwner = (req: express.Request): { ok: true; tokenOwner: string } | { ok: false } => {
  const token = req.header('X-Run-Token')?.trim();
  if (!tokenRequired()) return { ok: true, tokenOwner: token || 'anonymous' };
  if (!token) return { ok: false };
  const allowed = allowedTokens();
  if (!allowed.has(token)) return { ok: false };
  return { ok: true, tokenOwner: token };
};

const requireReadToken = (req: express.Request): { ok: true } | { ok: false } => {
  const token = req.header('X-Run-Token')?.trim();
  if (tokenRequired()) return token ? { ok: true } : { ok: false };
  if (getConfig().ALLOW_ANONYMOUS_READ || getConfig().NODE_ENV === 'test') return { ok: true };
  return token ? { ok: true } : { ok: false };
};

const parseRunRequest = (req: express.Request): ParsedRunRequest | { error: RunError } => {
  const parse = RunRequestSchema.safeParse(req.body);
  if (!parse.success) {
    return { error: { code: 'VALIDATION_ERROR', message: parse.error.message, retryable: false, at: 'run' } };
  }

  const token = parseTokenOwner(req);
  if (!token.ok) {
    return { error: { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' } };
  }

  const syncTimeoutMs = Number(req.query.timeout_ms ?? getConfig().RUN_SYNC_TIMEOUT_MS);
  return {
    body: parse.data,
    tokenOwner: token.tokenOwner,
    syncTimeoutMs
  };
};

const enqueueOrFail = (
  res: express.Response,
  orchestrator: OrchestratorService,
  parsed: ParsedRunRequest
): { run_id?: string; status?: string; ok?: boolean; dry_run?: boolean; normalized_plan?: unknown; estimated_cost?: number; estimated_latency_ms?: number; task_count?: number } | undefined => {
  try {
    return orchestrator.enqueueRun({
      userRequest: parsed.body.user_request,
      plan: parsed.body.plan,
      idempotencyKey: parsed.body.idempotency_key,
      budgetLevel: parsed.body.options?.budget_level,
      strategyHint: parsed.body.options?.strategy_hint,
      maxConcurrency: parsed.body.options?.max_concurrency,
      dryRun: parsed.body.options?.dry_run,
      planOptions: parsed.body.options,
      providerId: parsed.body.options?.provider_id,
      tokenOwner: parsed.tokenOwner
    });
  } catch (error) {
    if (error instanceof StrategyNotFoundError) {
      sendError(res, 400, { code: 'STRATEGY_NOT_FOUND', message: error.message, retryable: false, at: 'strategy_hint' });
      return undefined;
    }
    if (orchestrator.isRateLimitError(error)) {
      orchestrator.logRateLimited(parsed.tokenOwner, error.message);
      sendError(res, 429, { code: 'RATE_LIMIT', message: error.message, retryable: true, suggested_action: 'retry', at: 'run' });
      return undefined;
    }
    if (error instanceof EnqueuePlanInvalidError) {
      sendError(res, 400, { code: 'PLAN_INVALID', message: error.message, retryable: false, at: 'plan' });
      return undefined;
    }
    sendError(res, 500, { code: 'INTERNAL', message: error instanceof Error ? error.message : 'unknown', retryable: false, at: 'run' });
    return undefined;
  }
};

export const createApp = (orchestrator: OrchestratorService): express.Express => {
  const app = express();
  app.disable('x-powered-by');
  const logger = pino({ name: 'api' });
  const cachedOpenApi = Object.freeze(JSON.parse(readFileSync(resolveOpenApiPath(), 'utf8')));

  app.use(express.json({ limit: '1mb' }));
  const pinoHttp = pinoHttpModule as unknown as (opts: { logger: pino.Logger }) => express.RequestHandler;
  app.use(pinoHttp({ logger }));

  app.get('/healthz', (_req, res) => res.json({ ok: true }));
  app.get('/openapi.json', (_req, res) => res.json(cachedOpenApi));
  app.get('/v1/capabilities', (req, res) => {
    const includeDisabled = String(req.query.include_disabled ?? '').toLowerCase() === 'true';
    return res.json(orchestrator.getCapabilities(includeDisabled));
  });
  app.get('/v1/errors', (_req, res) => res.json({ errors: ERROR_CATALOG }));

  app.get('/v1/provider-adapter/schema', (_req, res) => res.json({
    schema_version: 'v1',
    request_schema: PROVIDER_ADAPTER_REQUEST_SCHEMA,
    response_schema: PROVIDER_ADAPTER_RESPONSE_SCHEMA,
    endpoints: { gateway_step_path: GATEWAY_STEP_PATH },
    examples: {
      request: PROVIDER_ADAPTER_REQUEST_EXAMPLE,
      response: PROVIDER_ADAPTER_RESPONSE_EXAMPLE
    }
  }));

  app.post('/v1/tools/register', (req, res) => {
    if (((getConfig().ENABLE_TOOL_REGISTER ?? getConfig().ENABLE_TOOL_REGISTRATION) !== '1')) {
      return sendError(res, 403, { code: 'TOOL_REGISTER_DISABLED', message: 'Tool registration is disabled', retryable: false, at: 'tools/register' });
    }

    const parse = z.array(ToolSpecSchema).safeParse(req.body?.tools ?? req.body);
    if (!parse.success) {
      return sendError(res, 400, { code: 'TOOL_SPEC_INVALID', message: parse.error.message, retryable: false, at: 'tools/register' });
    }

    try {
      return res.json(orchestrator.getTools().register(parse.data));
    } catch (error) {
      if (error instanceof ToolRegisterError) {
        const status = error.code === 'TOOL_NOT_ALLOWED' ? 403 : 400;
        return sendError(res, status, { code: error.code, message: error.message, retryable: false, at: 'tools/register' });
      }
      return sendError(res, 500, { code: 'INTERNAL', message: error instanceof Error ? error.message : 'unknown', retryable: false, at: 'tools/register' });
    }
  });

  app.get('/v1/tools', (_req, res) => res.json({ tools_version: orchestrator.getTools().getVersion(), tools: orchestrator.getTools().list() }));

  app.post('/v1/plan', (req, res) => {
    const token = parseTokenOwner(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const parse = z.union([
      z.object({ plan: PlanSchema, options: z.record(z.any()).optional() }),
      PlanRequestSchema
    ]).safeParse(req.body);
    if (!parse.success) {
      return sendError(res, 400, { code: 'VALIDATION_ERROR', message: parse.error.message, retryable: false, at: 'plan' });
    }

    try {
      if ('user_request' in parse.data) {
        const generated = orchestrator.createPlan(parse.data.user_request, parse.data.options?.budget_level ?? 'normal', token.tokenOwner, parse.data.options?.strategy_hint, parse.data.options);
        return res.json(generated);
      }

      validatePlan(parse.data.plan, orchestrator.getTools());
      const normalizedPlan = orchestrator.normalizeClientPlan(parse.data.plan, parse.data.options?.budget_level ?? 'normal', token.tokenOwner);
      const costByTask = Object.fromEntries(normalizedPlan.tasks.map((t) => [t.name, 0.001]));
      return res.json({
        ok: true,
        normalized_plan: normalizedPlan,
        diagnostics: { dag_ok: true, schema_errors: [], unknown_tools: [], missing_tasks: [] },
        recommendations: {
          suggested_budget_level: parse.data.options?.budget_level ?? 'normal',
          suggested_max_concurrency: Math.min(8, normalizedPlan.tasks.length),
          latency_estimate_ms: normalizedPlan.tasks.length * 300,
          cost_estimate: { total_est: normalizedPlan.tasks.length * 0.001, by_task: costByTask }
        }
      });
    } catch (error) {
      if (error instanceof StrategyNotFoundError) {
        return sendError(res, 400, { code: 'STRATEGY_NOT_FOUND', message: error.message, retryable: false, at: 'strategy_hint' });
      }
      if (error instanceof PlanValidationError) {
        return sendError(res, 400, { code: 'PLAN_INVALID', message: error.message, retryable: false, at: 'plan' });
      }
      return sendError(res, 500, { code: 'INTERNAL', message: error instanceof Error ? error.message : 'unknown', retryable: false, at: 'plan' });
    }
  });

  app.post('/v1/plan/generate', (req, res) => {
    const token = parseTokenOwner(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });
    const parse = PlanRequestSchema.safeParse(req.body);
    if (!parse.success) {
      return sendError(res, 400, { code: 'VALIDATION_ERROR', message: parse.error.message, retryable: false, at: 'plan' });
    }
    try {
      const plan = orchestrator.createPlan(parse.data.user_request, parse.data.options?.budget_level ?? 'normal', token.tokenOwner, parse.data.options?.strategy_hint, parse.data.options);
      return res.json(plan);
    } catch (error) {
      if (error instanceof StrategyNotFoundError) {
        return sendError(res, 400, { code: 'STRATEGY_NOT_FOUND', message: error.message, retryable: false, at: 'strategy_hint' });
      }
      return sendError(res, 400, { code: 'PLAN_INVALID', message: error instanceof Error ? error.message : 'invalid plan', retryable: false, at: 'plan' });
    }
  });

  app.post('/v1/plan/validate', (req, res) => {
    const token = parseTokenOwner(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const parse = z.object({ plan: PlanSchema }).safeParse(req.body);
    if (!parse.success) {
      return sendError(res, 400, { code: 'PLAN_INVALID', message: parse.error.message, retryable: false, at: 'plan' });
    }

    try {
      validatePlan(parse.data.plan, orchestrator.getTools());
      return res.json({ ok: true });
    } catch (error) {
      return sendError(res, 400, { code: 'PLAN_INVALID', message: error instanceof Error ? error.message : 'invalid plan', retryable: false, at: 'plan' });
    }
  });

  app.post('/v1/run', (req, res) => {
    const parsed = parseRunRequest(req);
    if ('error' in parsed) return sendError(res, parsed.error.code === 'AUTH_INVALID_TOKEN' ? 401 : 400, parsed.error);
    const response = enqueueOrFail(res, orchestrator, parsed);
    if (!response) return;
    if (response.dry_run) return res.status(200).json(response);
    return res.status(202).json(response);
  });

  app.post('/v1/run/sync', async (req, res) => {
    const parsed = parseRunRequest(req);
    if ('error' in parsed) return sendError(res, parsed.error.code === 'AUTH_INVALID_TOKEN' ? 401 : 400, parsed.error);

    const response = enqueueOrFail(res, orchestrator, parsed);
    if (!response) return;
    if (response.dry_run) return res.status(200).json(response);

    const waitAbort = new AbortController();
    req.on('close', () => waitAbort.abort());

    try {
      const run = await orchestrator.waitForCompletion(response.run_id!, parsed.syncTimeoutMs, waitAbort.signal);
      return res.json(run);
    } catch (error) {
      if (typeof error === 'object' && error && 'code' in error && 'message' in error) {
        const typed = error as RunError;
        const status = typed.code === 'RUN_SYNC_TIMEOUT' ? 408 : 499;
        return sendError(res, status, typed);
      }
      return sendError(res, 500, { code: 'INTERNAL', message: error instanceof Error ? error.message : 'unknown', retryable: false, at: 'run/sync' });
    }
  });

  app.get('/v1/runs', (req, res) => {
    const token = parseTokenOwner(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const limitRaw = Number(req.query.limit ?? '50');
    const limit = Math.max(1, Math.min(200, Number.isFinite(limitRaw) ? limitRaw : 50));
    const status = typeof req.query.status === 'string' ? req.query.status as 'queued' | 'running' | 'succeeded' | 'failed' : undefined;
    const owner = tokenRequired() ? token.tokenOwner : (typeof req.query.owner === 'string' ? req.query.owner : token.tokenOwner);
    return res.json(orchestrator.listRuns({ owner, status, limit, cursor: typeof req.query.cursor === 'string' ? req.query.cursor : undefined }));
  });

  app.post('/v1/run/:id/cancel', (req, res) => {
    const token = parseTokenOwner(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const run = orchestrator.cancelRun(req.params.id);
    if (!run) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });
    return res.json(run);
  });

  app.get('/v1/run/:id', (req, res) => {
    const token = requireReadToken(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const run = orchestrator.getRun(req.params.id);
    if (!run) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });
    return res.json(run);
  });

  app.get('/v1/run/:id/stream', (req, res) => {
    const token = requireReadToken(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const run = orchestrator.getRun(req.params.id);
    if (!run) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });

    res.setHeader('Content-Type', 'text/event-stream');
    res.setHeader('Cache-Control', 'no-cache');
    res.setHeader('Connection', 'keep-alive');
    res.flushHeaders?.();

    const heartbeatMs = getConfig().SSE_HEARTBEAT_MS;
    const afterQuery = Number(req.query.after ?? '0');
    const lastEventHeader = Number(req.header('Last-Event-ID') ?? '0');
    const startAfter = Math.max(0, Number.isFinite(afterQuery) ? afterQuery : 0, Number.isFinite(lastEventHeader) ? lastEventHeader : 0);
    let lastSeq = startAfter;
    let lastActivity = Date.now();
    let timer: NodeJS.Timeout | undefined;

    const sendEvents = (): void => {
      const latest = orchestrator.getRun(req.params.id);
      if (!latest) return;
      const events = latest.logs.filter((e) => e.seq > lastSeq);
      if (events.length > 0) {
        for (const event of events) {
          res.write(`id: ${event.seq}\n`);
          res.write(`data: ${JSON.stringify(redactEventForOutput(event as unknown as Record<string, unknown>))}\n\n`);
        }
        lastSeq = events[events.length - 1].seq;
        lastActivity = Date.now();
      } else if (latest.status !== 'succeeded' && latest.status !== 'failed' && Date.now() - lastActivity >= heartbeatMs) {
        res.write(': ping\n\n');
        lastActivity = Date.now();
      }

      if (latest.status === 'succeeded' || latest.status === 'failed') {
        res.write(`data: ${JSON.stringify({ ts: Date.now(), type: 'stream_complete', run_id: latest.id, data: { status: latest.status } })}\n\n`);
        if (timer) clearInterval(timer);
        res.end();
      }
    };

    sendEvents();
    timer = setInterval(sendEvents, 200);
    req.on('close', () => {
      if (timer) clearInterval(timer);
      res.end();
    });
  });

  app.get('/v1/run/:id/report', (req, res) => {
    const token = requireReadToken(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const run = orchestrator.getRun(req.params.id);
    if (!run) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });

    return res.json({
      run_id: run.id,
      status: run.status,
      created_at: run.created_at,
      plan_summary: {
        mode: run.plan.mode,
        rationale: run.plan.rationale,
        tasks: run.plan.tasks.map((t) => ({ name: t.name, agent: t.agent, depends_on: t.depends_on, tools_allowed: t.tools_allowed }))
      },
      results_by_task: redactTelemetryValue(run.results_by_task),
      events: { base: run.logs_base, count: run.logs.length, items: run.logs.map((e) => redactEventForOutput(e as unknown as Record<string, unknown>)) },
      metrics: run.metrics,
      error: run.error,
      final_output: run.final_output,
      output_digest: run.output_digest
    });
  });

  app.get('/v1/run/:id/replay', (req, res) => {
    const token = requireReadToken(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });
    const run = orchestrator.getRun(req.params.id);
    if (!run) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });
    return res.json({
      run: { id: run.id, created_at: run.created_at, status: run.status, token_owner: run.token_owner },
      plan_digest: digestOf(run.plan),
      events: run.logs.map((e) => redactEventForOutput(e as unknown as Record<string, unknown>)),
      results_index: redactTelemetryValue(Object.fromEntries(Object.entries(run.results_by_task).map(([k, v]) => [k, { digest_hash: v.digest_hash, payload: v.payload }])))
    });
  });

  app.post('/v1/run/:id/task/:name/inject', (req, res) => {
    const token = parseTokenOwner(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });
    const payload = req.body?.payload;
    const meta = req.body?.meta;
    const updated = orchestrator.injectTaskResult(req.params.id, req.params.name, payload, meta);
    if (!updated) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });
    return res.json({ ok: true, run_id: updated.id, task: req.params.name });
  });

  app.get('/v1/run/:id/events', (req, res) => {
    const token = requireReadToken(req);
    if (!token.ok) return sendError(res, 401, { code: 'AUTH_INVALID_TOKEN', message: 'Missing or invalid X-Run-Token', retryable: false, at: 'auth' });

    const after = Number(req.query.after ?? '0');
    const result = orchestrator.getRunEvents(req.params.id, Number.isFinite(after) ? after : 0);
    if (!result) return sendError(res, 404, { code: 'RUN_NOT_FOUND', message: 'Run not found', retryable: false, at: req.params.id });
    return res.json({ ...result, events: result.events.map((e) => redactEventForOutput(e as unknown as Record<string, unknown>)) });
  });

  return app;
};
```

### src/config.ts

```typescript
import { z } from 'zod';

const ConfigSchema = z.object({
  NODE_ENV: z.string().default('development'),
  PORT: z.coerce.number().int().positive().default(3000),
  PERSIST_RUNS: z.string().default('0').transform((v) => v === '1'),
  RUN_SYNC_TIMEOUT_MS: z.coerce.number().int().positive().default(30_000),

  REQUIRE_RUN_TOKEN: z.string().default('0').transform((v) => v === '1'),
  RUN_TOKENS: z.string().default(''),
  ALLOW_ANONYMOUS_READ: z.string().default('0').transform((v) => v === '1'),

  ENABLE_TOOL_REGISTER: z.string().optional(),
  ENABLE_TOOL_REGISTRATION: z.string().optional(),
  TOOL_ALLOWLIST: z.string().default(''),
  TOOL_CALLBACK_ALLOWLIST: z.string().default(''),
  TOOL_CALLBACK_ALLOW_LOCAL_TEST: z.string().default('0').transform((v) => v === '1'),
  TOOL_CALLBACK_MAX_BYTES: z.coerce.number().int().positive().default(256 * 1024),
  ALLOW_INSECURE_HTTP: z.string().default('0').transform((v) => v === '1'),
  ALLOW_INSECURE_HTTP_TOOLS: z.string().default('0').transform((v) => v === '1'),

  OUTBOUND_HOST_ALLOWLIST: z.string().default(''),
  OUTBOUND_ALLOWLIST: z.string().default(''),
  OUTBOUND_ALLOW_ALL: z.string().default('0').transform((v) => v === '1'),
  MAX_PROVIDER_REQUEST_BYTES: z.coerce.number().int().positive().default(1_000_000),
  MAX_TOOL_CALLBACK_REQUEST_BYTES: z.coerce.number().int().positive().default(200_000),

  PROVIDER: z.enum(['gateway', 'openai', 'mock']).optional(),
  LLM_PROVIDER: z.string().optional(),
  DEFAULT_PROVIDER_ID: z.string().optional(),
  GATEWAY_URL: z.string().default(''),
  GATEWAY_STEP_PATH: z.string().default('/v1/llm/step'),
  GATEWAY_API_KEY: z.string().default(''),
  GATEWAY_TIMEOUT_MS: z.coerce.number().int().positive().default(30_000),
  OPENAI_API_KEY: z.string().default(''),
  ANTHROPIC_API_KEY: z.string().default(''),

  TOKENOWNER_MAX_RUNNING: z.coerce.number().int().positive().default(8),
  TOKENOWNER_MAX_PER_MINUTE: z.coerce.number().int().positive().default(60),
  RUN_TTL_MS: z.coerce.number().int().positive().default(60 * 60 * 1000),
  RUN_TTL_TERMINAL_MS: z.coerce.number().int().positive().default(60 * 60 * 1000),
  MAX_RUNS_IN_MEMORY: z.coerce.number().int().positive().default(5000),

  MAX_EVENTS_PER_RUN: z.coerce.number().int().positive().default(2000),
  SSE_HEARTBEAT_MS: z.coerce.number().int().positive().default(15_000),
  MAX_ARTIFACT_BYTES_PER_RUN: z.coerce.number().int().positive().default(5_000_000),
  MAX_DEP_PAYLOAD_BYTES: z.coerce.number().int().positive().default(262_144),

  REDACT_TELEMETRY: z.string().default('0').transform((v) => v === '1'),
  REDACT_TELEMETRY_MODE: z.enum(['none', 'hash', 'truncate']).default('none'),
  REDACT_TELEMETRY_TRUNCATE_CHARS: z.coerce.number().int().positive().default(200),
  REDACT_EVENTS: z.string().default('0').transform((v) => v === '1')
});

export type AppConfig = z.infer<typeof ConfigSchema>;

export const getConfig = (): AppConfig => ConfigSchema.parse(process.env);

export const getToolAuth = (ref: string): string | undefined => process.env[`TOOL_AUTH_${ref}`];
```

### src/config/env.ts

```typescript
import { z } from 'zod';

const EnvSchema = z.object({
  LLM_PROVIDER: z.string().optional(),
  DEFAULT_PROVIDER_ID: z.string().optional(),
  GATEWAY_URL: z.string().optional(),
  GATEWAY_STEP_PATH: z.string().default('/v1/llm/step'),
  GATEWAY_API_KEY: z.string().optional(),
  GATEWAY_TIMEOUT_MS: z.coerce.number().int().positive().default(30_000),
  OUTBOUND_ALLOWLIST: z.string().default(''),
  TOOL_CALLBACK_ALLOWLIST: z.string().default(''),
  ALLOW_INSECURE_HTTP_TOOLS: z.string().default('0'),
  MAX_PROVIDER_REQUEST_BYTES: z.coerce.number().int().positive().default(1_000_000),
  MAX_TOOL_CALLBACK_REQUEST_BYTES: z.coerce.number().int().positive().default(200_000),
  REDACT_TELEMETRY: z.string().default('0'),
  REDACT_TELEMETRY_MODE: z.enum(['none', 'hash', 'truncate']).default('none'),
  REDACT_TELEMETRY_TRUNCATE_CHARS: z.coerce.number().int().positive().default(200)
});

export type Env = z.infer<typeof EnvSchema>;

export const getEnv = (): Env => EnvSchema.parse(process.env);
```

### src/errors/catalog.ts

```typescript
export type ErrorCatalogEntry = {
  code: string;
  retryable: boolean;
  suggested_action?: 'retry' | 'upgrade' | 'downgrade' | 'replan';
  description: string;
};

export const ERROR_CATALOG: ErrorCatalogEntry[] = [
  { code: 'DAG_DEADLOCK', retryable: false, suggested_action: 'replan', description: 'No ready tasks and no running tasks were found.' },
  { code: 'PLAN_INVALID', retryable: false, description: 'The supplied plan failed validation.' },
  { code: 'RATE_LIMIT', retryable: true, suggested_action: 'retry', description: 'Rate limit exceeded for the token owner.' },
  { code: 'RUN_NOT_FOUND', retryable: false, description: 'Run id does not exist or expired.' },
  { code: 'RUN_SYNC_TIMEOUT', retryable: true, suggested_action: 'retry', description: 'Synchronous wait timed out.' },
  { code: 'RUN_SYNC_ABORTED', retryable: true, suggested_action: 'retry', description: 'Synchronous wait was aborted by the client.' },
  { code: 'RUN_CANCELLED', retryable: false, description: 'Run execution was cancelled.' },
  { code: 'BUDGET_COST', retryable: false, suggested_action: 'downgrade', description: 'Cost budget exceeded.' },
  { code: 'BUDGET_TOOL_CALLS', retryable: false, suggested_action: 'downgrade', description: 'Tool call budget exceeded.' },
  { code: 'BUDGET_LATENCY', retryable: false, suggested_action: 'replan', description: 'Latency budget exceeded.' },
  { code: 'AUTH_INVALID_TOKEN', retryable: false, description: 'Run token is missing or not allowed.' },
  { code: 'TOOL_TIMEOUT', retryable: true, suggested_action: 'retry', description: 'Tool call timed out.' },
  { code: 'TOOL_NOT_ALLOWED', retryable: false, description: 'Tool is not allowed by task or policy.' },
  { code: 'INTERNAL', retryable: false, description: 'Unexpected internal error.' }
];
```

### src/lib/events.ts

```typescript
import type { Run } from '../types.js';
import { getConfig } from '../config.js';

const maxEventsPerRun = (): number => getConfig().MAX_EVENTS_PER_RUN;

export const appendRunEvent = (
  run: Run,
  type: string,
  data?: Record<string, unknown>,
  taskName?: string
): void => {
  const seq = run.logs_base + run.logs.length + 1;
  run.logs.push({ seq, ts: Date.now(), type, run_id: run.id, task_name: taskName, data });
  const limit = maxEventsPerRun();
  if (run.logs.length > limit) {
    const drop = run.logs.length - limit;
    run.logs.splice(0, drop);
    run.logs_base += drop;
    run.metrics.events_truncated = true;
  }
};
```

### src/lib/safe-fetch.ts

```typescript
import { lookup } from 'node:dns/promises';
import net from 'node:net';
import { getConfig } from '../config.js';

export type SafeFetchOptions = {
  resolver?: (host: string) => Promise<Array<{ address: string }>>;
  method?: string;
  headers?: Record<string, string>;
  body?: string;
  timeoutMs?: number;
  maxBytes?: number;
  signal?: AbortSignal;
};

const isBlockedIp = (address: string): boolean => {
  const t = net.isIP(address);
  if (t === 4) {
    const [a, b] = address.split('.').map(Number);
    if (a === 10 || a === 127 || a === 0 || a >= 224) return true;
    if (a === 169 && b === 254) return true;
    if (a === 172 && b >= 16 && b <= 31) return true;
    if (a === 192 && b === 168) return true;
    return false;
  }
  if (t === 6) {
    const v = address.toLowerCase();
    if (v === '::1' || v === '::') return true;
    if (v.startsWith('fc') || v.startsWith('fd')) return true;
    if (v.startsWith('fe8') || v.startsWith('fe9') || v.startsWith('fea') || v.startsWith('feb')) return true;
    if (v.startsWith('ff')) return true;
    return false;
  }
  return true;
};

const hostAllowed = (host: string, allowlist: string[]): boolean => allowlist.some((rule) => {
  if (rule.startsWith('.')) return host.endsWith(rule) && host !== rule.slice(1);
  return host === rule;
});

const enforceDestination = async (url: URL, resolverOverride?: (host: string) => Promise<Array<{ address: string }>>): Promise<void> => {
  const cfg = getConfig();
  const host = url.hostname.toLowerCase();
  const ipLiteral = net.isIP(host) !== 0;
  if (ipLiteral) throw new Error('OUTBOUND_IP_LITERAL_FORBIDDEN');

  if (url.protocol !== 'https:') {
    const localhost = host === 'localhost';
    if (!(cfg.ALLOW_INSECURE_HTTP && localhost && url.protocol === 'http:')) {
      throw new Error('OUTBOUND_SCHEME_NOT_ALLOWED');
    }
  }

  if (!cfg.OUTBOUND_ALLOW_ALL) {
    const rules = (cfg.OUTBOUND_HOST_ALLOWLIST || cfg.OUTBOUND_ALLOWLIST).split(',').map((v) => v.trim().toLowerCase()).filter(Boolean);
    if (rules.length === 0) throw new Error('OUTBOUND_DISABLED');
    if (!hostAllowed(host, rules)) throw new Error('OUTBOUND_HOST_NOT_ALLOWED');
  }

  const addrs = resolverOverride ? await resolverOverride(host) : await lookup(host, { all: true, verbatim: true });
  if (addrs.length === 0) throw new Error('OUTBOUND_DNS_EMPTY');
  for (const addr of addrs) {
    if (isBlockedIp(addr.address)) throw new Error('OUTBOUND_PRIVATE_ADDRESS_BLOCKED');
  }
};

const readBodyLimited = async (res: Response, maxBytes: number): Promise<Uint8Array> => {
  const reader = res.body?.getReader();
  if (!reader) return new Uint8Array();
  const chunks: Uint8Array[] = [];
  let total = 0;
  while (true) {
    const next = await reader.read();
    if (next.done) break;
    total += next.value.byteLength;
    if (total > maxBytes) throw new Error('OUTBOUND_RESPONSE_TOO_LARGE');
    chunks.push(next.value);
  }
  const merged = new Uint8Array(total);
  let offset = 0;
  for (const c of chunks) {
    merged.set(c, offset);
    offset += c.byteLength;
  }
  return merged;
};

export const safeFetch = async (rawUrl: string, opts: SafeFetchOptions): Promise<{ status: number; headers: Headers; bodyText: string }> => {
  const started = Date.now();
  const url = new URL(rawUrl);
  await enforceDestination(url, opts.resolver);

  const timeoutSignal = AbortSignal.timeout(Math.max(1, opts.timeoutMs ?? 30_000));
  const signal = opts.signal ? AbortSignal.any([opts.signal, timeoutSignal]) : timeoutSignal;

  const res = await fetch(url, {
    method: opts.method ?? 'GET',
    headers: opts.headers,
    body: opts.body,
    redirect: 'error',
    signal
  });

  const bytes = await readBodyLimited(res, Math.max(1, opts.maxBytes ?? 1_000_000));
  const bodyText = new TextDecoder().decode(bytes);
  const elapsed = Date.now() - started;
  // eslint-disable-next-line no-console
  console.info(`[safeFetch] host=${url.hostname} path=${url.pathname} status=${res.status} duration_ms=${elapsed}`);
  return { status: res.status, headers: res.headers, bodyText };
};
```

### src/lib/summarize.ts

```typescript
const shorten = (text: string, maxChars: number): string => {
  if (text.length <= maxChars) return text;
  const head = Math.max(1, Math.floor(maxChars * 0.65));
  const tail = Math.max(1, maxChars - head - 5);
  return `${text.slice(0, head)} ... ${text.slice(text.length - tail)}`;
};

export const summarize = (value: unknown, maxChars = 800): string => {
  try {
    if (typeof value === 'string') {
      return shorten(value, maxChars);
    }
    return shorten(JSON.stringify(value), maxChars);
  } catch {
    return shorten(String(value), maxChars);
  }
};
```

### src/lib/utils.ts

```typescript
import { createHash, randomUUID } from 'node:crypto';
import { setTimeout as delay } from 'node:timers/promises';

export const nowMs = (): number => Date.now();

export const stableStringify = (value: unknown): string => {
  if (value === null || typeof value !== 'object') {
    return JSON.stringify(value);
  }
  if (Array.isArray(value)) {
    return `[${value.map((v) => stableStringify(v)).join(',')}]`;
  }
  const obj = value as Record<string, unknown>;
  const keys = Object.keys(obj).sort();
  return `{${keys.map((k) => `${JSON.stringify(k)}:${stableStringify(obj[k])}`).join(',')}}`;
};

export const digestOf = (value: unknown): string => createHash('sha256').update(stableStringify(value)).digest('hex');

export const runId = (): string => randomUUID();

export const sleep = (ms: number, signal?: AbortSignal): Promise<void> => delay(ms, undefined, { signal }) as Promise<void>;
```

### src/providers/adapter-contract.ts

```typescript
import { getConfig } from '../config.js';
export const GATEWAY_STEP_PATH = getConfig().GATEWAY_STEP_PATH;

export const PROVIDER_ADAPTER_REQUEST_SCHEMA: Record<string, unknown> = {
  type: 'object',
  required: ['request_id', 'run_id', 'task_name', 'step', 'attempt', 'model', 'messages', 'tools'],
  additionalProperties: true,
  properties: {
    request_id: { type: 'string' },
    run_id: { type: 'string' },
    task_name: { type: 'string' },
    step: { type: 'integer', minimum: 1 },
    attempt: { type: 'integer', minimum: 1 },
    model: { type: 'string' },
    max_tokens: { type: 'integer', minimum: 1 },
    tier: { type: 'string' },
    messages: { type: 'array', items: { type: 'object', additionalProperties: true } },
    tools: { type: 'array', items: { type: 'object', additionalProperties: true } }
  }
};

export const PROVIDER_ADAPTER_RESPONSE_SCHEMA: Record<string, unknown> = {
  type: 'object',
  required: ['request_id'],
  additionalProperties: true,
  properties: {
    request_id: { type: 'string' },
    output_text: { type: 'string' },
    output_json: { type: 'object', additionalProperties: true },
    tool_calls: {
      type: 'array',
      items: {
        type: 'object',
        required: ['call_id', 'name', 'arguments'],
        additionalProperties: true,
        properties: {
          call_id: { type: 'string' },
          name: { type: 'string' },
          arguments: { type: 'object', additionalProperties: true }
        }
      }
    },
    usage: {
      type: 'object',
      additionalProperties: true,
      properties: {
        input_tokens: { type: 'number' },
        output_tokens: { type: 'number' }
      }
    },
    provider_latency_ms: { type: 'number' },
    model: { type: 'string' }
  }
};

export const PROVIDER_ADAPTER_REQUEST_EXAMPLE = {
  request_id: 'run_123:single_executor:a1:s1',
  run_id: 'run_123',
  task_name: 'single_executor',
  step: 1,
  attempt: 1,
  model: 'gpt-lite',
  max_tokens: 256,
  tier: 'cheap',
  messages: [
    { role: 'system', content: 'You are executor' },
    { role: 'user', content: 'Summarize this input' }
  ],
  tools: [
    {
      name: 'js_eval',
      description: 'Evaluate arithmetic-only expression and return numeric result',
      input_schema: { type: 'object', properties: { expression: { type: 'string' } }, required: ['expression'] }
    }
  ]
};

export const PROVIDER_ADAPTER_RESPONSE_EXAMPLE = {
  request_id: 'run_123:single_executor:a1:s1',
  tool_calls: [
    { call_id: 'call-1', name: 'js_eval', arguments: { expression: '6*7' } }
  ],
  usage: { input_tokens: 120, output_tokens: 30 },
  model: 'gateway-model-v1'
};
```

### src/providers/anthropic.ts

```typescript
import type { LLMProvider, LLMRoundResult, LLMTaskContext } from './llm-provider.js';
import { getConfig } from '../config.js';

export class AnthropicLLMProvider implements LLMProvider {
  readonly id = 'anthropic';
  readonly supports_tools = true;
  readonly enabled = Boolean(getConfig().ANTHROPIC_API_KEY);
  readonly notes = this.enabled ? 'Stub provider enabled. Implement endpoint-specific mapping before production use.' : 'Set ANTHROPIC_API_KEY to enable this provider';

  async executeRound(_args: LLMTaskContext): Promise<LLMRoundResult> {
    throw { code: 'PROVIDER_NOT_IMPLEMENTED', message: 'Anthropic provider stub is not implemented in this build', retryable: false, at: 'provider' };
  }
}
```

### src/providers/gateway.ts

```typescript
import { z } from 'zod';
import type { LLMProvider, LLMRoundResult, LLMTaskContext } from './llm-provider.js';
import { GATEWAY_STEP_PATH } from './adapter-contract.js';
import { getConfig } from '../config.js';
import { checkOutboundUrl } from '../security/outbound-policy.js';

const GatewayResponseSchema = z.object({
  request_id: z.string().min(1),
  output_text: z.string().optional(),
  output_json: z.record(z.any()).optional(),
  tool_calls: z.array(z.object({
    call_id: z.string().min(1),
    name: z.string().min(1),
    arguments: z.record(z.any())
  })).optional(),
  usage: z.object({ input_tokens: z.number().optional(), output_tokens: z.number().optional() }).optional(),
  provider_latency_ms: z.number().optional(),
  model: z.string().optional()
});

const buildGatewayUrl = (): string | undefined => {
  const env = getConfig();
  if (!env.GATEWAY_URL) return undefined;
  try {
    return new URL(env.GATEWAY_STEP_PATH ?? GATEWAY_STEP_PATH, env.GATEWAY_URL).toString();
  } catch {
    return undefined;
  }
};

export class GatewayLLMProvider implements LLMProvider {
  readonly id = 'gateway';
  readonly supports_tools = true;
  readonly enabled = Boolean(getConfig().GATEWAY_URL);
  readonly notes = this.enabled ? 'Recommended provider for multi-source model routing' : 'Set GATEWAY_URL to enable this provider';

  async executeRound(args: LLMTaskContext): Promise<LLMRoundResult> {
    const env = getConfig();
    const endpoint = buildGatewayUrl();
    if (!this.enabled || !endpoint) {
      throw { code: 'GATEWAY_CONFIG', message: 'GATEWAY_URL is required', retryable: false, at: 'provider' };
    }

    await checkOutboundUrl(endpoint, { allowlistRaw: env.OUTBOUND_ALLOWLIST, allowHttp: false });

    const taskTimeout = args.task.timeout_ms ?? 30_000;
    const effectiveTimeout = Math.min(taskTimeout, env.GATEWAY_TIMEOUT_MS ?? 30_000);
    const timeoutSignal = AbortSignal.timeout(effectiveTimeout);
    const signal = args.signal ? AbortSignal.any([args.signal, timeoutSignal]) : timeoutSignal;

    const bodyPayload = JSON.stringify({
      request_id: args.requestId,
      run_id: args.runId,
      task_name: args.taskName,
      step: args.step,
      attempt: args.attempt,
      model: args.task.model,
      max_tokens: args.task.max_output_tokens,
      tier: args.tier,
      messages: args.messages,
      tools: args.tools.map((tool) => ({
        name: tool.name,
        description: tool.description,
        input_schema: tool.input_schema
      }))
    });
    if (Buffer.byteLength(bodyPayload, 'utf8') > env.MAX_PROVIDER_REQUEST_BYTES) {
      throw { code: 'OUTBOUND_PAYLOAD_REJECTED', message: 'Provider request exceeds MAX_PROVIDER_REQUEST_BYTES', retryable: false, at: 'provider' };
    }

    const started = Date.now();
    const response = await fetch(endpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...(env.GATEWAY_API_KEY ? { Authorization: `Bearer ${env.GATEWAY_API_KEY}` } : {})
      },
      redirect: 'error',
      signal,
      body: bodyPayload
    }).catch((error) => {
      throw {
        code: 'PROVIDER_HTTP',
        message: error instanceof Error ? error.message : 'Gateway request failed',
        retryable: true,
        suggested_action: 'retry',
        at: 'provider'
      };
    });

    if (!response.ok) {
      const status = response.status;
      throw {
        code: 'PROVIDER_HTTP',
        message: `Gateway request failed: ${status}`,
        retryable: status >= 500 || status === 429,
        suggested_action: status === 429 ? 'retry' : 'replan',
        at: 'provider'
      };
    }

    const contentType = response.headers.get('content-type') ?? '';
    if (!contentType.toLowerCase().includes('application/json')) {
      throw { code: 'GATEWAY_RESPONSE_INVALID', message: 'Gateway response must be application/json', retryable: false, at: 'provider' };
    }

    const parsed = GatewayResponseSchema.safeParse(await response.json());
    if (!parsed.success) {
      throw { code: 'GATEWAY_RESPONSE_INVALID', message: parsed.error.message, retryable: false, at: 'provider' };
    }
    if (parsed.data.request_id !== args.requestId) {
      throw { code: 'GATEWAY_RESPONSE_INVALID', message: 'request_id mismatch in gateway response', retryable: false, at: 'provider' };
    }

    return {
      ...parsed.data,
      provider_latency_ms: parsed.data.provider_latency_ms ?? (Date.now() - started)
    };
  }
}
```

### src/providers/index.ts

```typescript
import { AnthropicLLMProvider } from './anthropic.js';
import { GatewayLLMProvider } from './gateway.js';
import type { LLMProvider } from './llm-provider.js';
import { MockLLMProvider } from './mock.js';
import { OpenAILLMProvider } from './openai.js';
import { ProviderRegistry } from './provider-registry.js';

export const createProviderRegistry = (): ProviderRegistry => {
  const registry = new ProviderRegistry();
  registry.register(new MockLLMProvider());
  registry.register(new OpenAILLMProvider());
  registry.register(new AnthropicLLMProvider());
  registry.register(new GatewayLLMProvider());
  return registry;
};

export const createDefaultLLMProvider = (): LLMProvider => createProviderRegistry().resolve({});
```

### src/providers/llm-provider.ts

```typescript
import type { ModelTier } from '../services/model-tier.js';
import type { TaskSpec, ToolSpec } from '../types.js';

export type LLMMessage = {
  role: 'system' | 'user' | 'assistant' | 'tool';
  content: string;
  tool_call_id?: string;
  name?: string;
};

export type LLMToolCall = {
  call_id: string;
  name: string;
  arguments: Record<string, unknown>;
};

export type LLMTaskContext = {
  run_id: string;
  runId: string;
  task: TaskSpec;
  taskName: string;
  step: number;
  attempt: number;
  requestId: string;
  tier: ModelTier;
  tokenOwner?: string;
  dependencyDigests?: string[];
  messages: LLMMessage[];
  tools: ToolSpec[];
  signal?: AbortSignal;
};

export type LLMRoundResult = {
  request_id?: string;
  output_text?: string;
  output_json?: Record<string, unknown>;
  tool_calls?: LLMToolCall[];
  usage?: { input_tokens?: number; output_tokens?: number };
  provider_latency_ms?: number;
  model?: string;
};

export type LLMTaskStepResult =
  | { type: 'final'; payload: Record<string, unknown>; tokens_est?: number; tokens_actual?: number }
  | { type: 'tool_calls'; tool_calls: Array<{ id: string; name: string; args: Record<string, unknown> }>; tokens_est?: number; tokens_actual?: number };

export type ProviderDescriptor = {
  id: string;
  enabled: boolean;
  default: boolean;
  supports_tools: boolean;
  notes?: string;
};

export interface LLMProvider {
  readonly id: string;
  readonly supports_tools?: boolean;
  readonly enabled?: boolean;
  readonly notes?: string;
  executeRound?(args: LLMTaskContext): Promise<LLMRoundResult>;
  step?(task: TaskSpec, context: LLMTaskContext): Promise<LLMTaskStepResult>;
}
```

### src/providers/mock.ts

```typescript
import { sleep } from '../lib/utils.js';
import type { LLMProvider, LLMRoundResult, LLMTaskContext } from './llm-provider.js';

const toolDirective = (input: string): string | undefined => {
  const match = input.match(/needs_tool:([a-zA-Z0-9_\-]+)/);
  return match?.[1];
};

export class MockLLMProvider implements LLMProvider {
  readonly id = 'mock';
  readonly supports_tools = true;
  readonly enabled = true;

  async executeRound(args: LLMTaskContext): Promise<LLMRoundResult> {
    const inputText = typeof args.task.input === 'string' ? args.task.input : JSON.stringify(args.task.input);
    const slow = inputText.match(/slow_ms_(\d+)/);
    if (slow) {
      await sleep(Number(slow[1]), args.signal);
    }

    if (inputText.includes('need_upgrade_once') && args.tier === 'cheap') {
      const error = new Error('Need stronger model') as Error & { code: string; retryable: boolean; suggested_action: 'upgrade'; at: string };
      error.code = 'MODEL_TOO_WEAK';
      error.retryable = true;
      error.suggested_action = 'upgrade';
      error.at = args.task.name;
      throw error;
    }

    if (inputText.includes('needs_tool_pair')) {
      const seenA = args.messages.some((m) => m.role === 'tool' && m.tool_call_id === `${args.task.name}-pair-1`);
      const seenB = args.messages.some((m) => m.role === 'tool' && m.tool_call_id === `${args.task.name}-pair-2`);
      if (!seenA || !seenB) {
        return {
          tool_calls: [
            { call_id: `${args.task.name}-pair-1`, name: 'js_eval', arguments: { expression: '1+1' } },
            { call_id: `${args.task.name}-pair-2`, name: 'js_eval', arguments: { expression: '2+2' } }
          ],
          usage: { input_tokens: 20, output_tokens: 10 },
          model: args.task.model
        };
      }
    }

    const directive = toolDirective(inputText);
    if (directive) {
      const hasToolResult = args.messages.some((m) => m.role === 'tool');
      if (!hasToolResult) {
        return {
          tool_calls: [{ call_id: `${args.task.name}-call-1`, name: directive, arguments: { expression: '6*7' } }],
          usage: { input_tokens: 16, output_tokens: 8 },
          model: args.task.model
        };
      }
    }

    return {
      output_json: {
        task: args.task.name,
        agent: args.task.agent,
        input: args.task.input,
        verified: true,
        provider: this.id,
        run_id: args.run_id
      },
      usage: { input_tokens: 18, output_tokens: 12 },
      model: args.task.model
    };
  }
}
```

### src/providers/openai.ts

```typescript
import type { LLMProvider, LLMRoundResult, LLMTaskContext } from './llm-provider.js';
import { getConfig } from '../config.js';

const parseJson = (value: string | undefined): Record<string, unknown> => {
  if (!value) return {};
  try {
    const parsed = JSON.parse(value);
    return parsed && typeof parsed === 'object' ? parsed as Record<string, unknown> : {};
  } catch {
    return {};
  }
};

export class OpenAILLMProvider implements LLMProvider {
  readonly id = 'openai';
  readonly supports_tools = true;
  readonly enabled = Boolean(getConfig().OPENAI_API_KEY);
  readonly notes = this.enabled ? undefined : 'Set OPENAI_API_KEY to enable this provider';

  async executeRound(args: LLMTaskContext): Promise<LLMRoundResult> {
    if (!this.enabled) {
      throw { code: 'OPENAI_CONFIG', message: 'OPENAI_API_KEY is required', retryable: false, at: 'provider' };
    }

    const started = Date.now();
    const response = await fetch('https://api.openai.com/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${getConfig().OPENAI_API_KEY}`
      },
      signal: args.signal,
      body: JSON.stringify({
        model: args.task.model,
        messages: args.messages.map((message) => ({
          role: message.role,
          content: message.content,
          ...(message.role === 'tool' ? { tool_call_id: message.tool_call_id } : {}),
          ...(message.name ? { name: message.name } : {})
        })),
        tools: args.tools.map((tool) => ({
          type: 'function',
          function: { name: tool.name, description: tool.description, parameters: tool.input_schema }
        })),
        max_tokens: args.task.max_output_tokens,
        temperature: 0
      })
    });

    if (!response.ok) {
      throw { code: 'OPENAI_REQUEST_FAIL', message: `OpenAI request failed: ${response.status}`, retryable: response.status >= 500, at: 'provider' };
    }

    const payload = await response.json() as {
      model?: string;
      usage?: { prompt_tokens?: number; completion_tokens?: number };
      choices?: Array<{ message?: { content?: string; tool_calls?: Array<{ id?: string; function?: { name?: string; arguments?: string } }> } }>;
    };

    const message = payload.choices?.[0]?.message;
    const toolCalls = (message?.tool_calls ?? [])
      .map((call) => ({
        call_id: call.id ?? `${args.task.name}-tool-call`,
        name: call.function?.name ?? '',
        arguments: parseJson(call.function?.arguments)
      }))
      .filter((call) => call.name.length > 0);

    return {
      output_text: message?.content ?? undefined,
      tool_calls: toolCalls.length > 0 ? toolCalls : undefined,
      usage: {
        input_tokens: payload.usage?.prompt_tokens,
        output_tokens: payload.usage?.completion_tokens
      },
      provider_latency_ms: Date.now() - started,
      model: payload.model ?? args.task.model
    };
  }
}
```

### src/providers/provider-registry.ts

```typescript
import type { LLMProvider, ProviderDescriptor } from './llm-provider.js';
import { getConfig } from '../config.js';

export class ProviderRegistry {
  private readonly providers = new Map<string, LLMProvider>();

  register(provider: LLMProvider): void {
    this.providers.set(provider.id, provider);
  }

  get(providerId: string): LLMProvider | undefined {
    return this.providers.get(providerId);
  }

  list(includeDisabled = false, defaultProviderId = (getConfig().DEFAULT_PROVIDER_ID || getConfig().PROVIDER || (getConfig().GATEWAY_URL ? 'gateway' : (getConfig().LLM_PROVIDER || 'mock')))): ProviderDescriptor[] {
    return [...this.providers.values()]
      .filter((provider) => includeDisabled || provider.enabled !== false)
      .map((provider) => ({
        id: provider.id,
        enabled: provider.enabled !== false,
        default: provider.id === defaultProviderId,
        supports_tools: provider.supports_tools === true,
        notes: provider.notes
      }));
  }

  resolve(requestedIds: { taskProviderId?: string; runProviderId?: string }): LLMProvider {
    const byTask = requestedIds.taskProviderId ? this.get(requestedIds.taskProviderId) : undefined;
    if (byTask && byTask.enabled !== false) return byTask;

    const byRun = requestedIds.runProviderId ? this.get(requestedIds.runProviderId) : undefined;
    if (byRun && byRun.enabled !== false) return byRun;

    const preferred = (getConfig().DEFAULT_PROVIDER_ID || getConfig().PROVIDER || (getConfig().GATEWAY_URL ? 'gateway' : (getConfig().LLM_PROVIDER || 'mock')));
    const byEnv = this.get(preferred);
    if (byEnv && byEnv.enabled !== false) return byEnv;

    const mock = this.get('mock');
    if (mock && mock.enabled !== false) return mock;

    const fallback = [...this.providers.values()].find((provider) => provider.enabled !== false);
    if (fallback) return fallback;

    throw new Error('No enabled providers registered');
  }
}
```

### src/security/outbound-policy.ts

```typescript
import { lookup } from 'node:dns/promises';
import net from 'node:net';

export type AllowlistRule = {
  scheme?: 'https' | 'http';
  wildcard: boolean;
  hostname: string;
  port?: number;
};

export type OutboundResolver = (host: string) => Promise<Array<{ address: string }>>;

const dnsCache = new Map<string, { expiresAt: number; values: Array<{ address: string }> }>();

const defaultResolver: OutboundResolver = async (host: string) => {
  const now = Date.now();
  const cached = dnsCache.get(host);
  if (cached && cached.expiresAt > now) return cached.values;
  const values = await lookup(host, { all: true, verbatim: true });
  const mapped = values.map((v) => ({ address: v.address }));
  dnsCache.set(host, { expiresAt: now + 60_000, values: mapped });
  return mapped;
};

const parseRule = (raw: string): AllowlistRule | undefined => {
  const v = raw.trim().toLowerCase();
  if (!v) return undefined;
  const match = v.match(/^(?:(https?):\/\/)?(\*\.)?([a-z0-9.-]+)(?::(\d{1,5}))?$/);
  if (!match) return undefined;
  const scheme = match[1] as 'https' | 'http' | undefined;
  const wildcard = Boolean(match[2]);
  const hostname = match[3];
  const port = match[4] ? Number(match[4]) : undefined;
  if (net.isIP(hostname) !== 0) return undefined;
  if (port && (port < 1 || port > 65535)) return undefined;
  return { scheme, wildcard, hostname, port };
};

export const parseAllowlist = (raw: string): AllowlistRule[] => raw.split(',').map(parseRule).filter((v): v is AllowlistRule => Boolean(v));

const hostnameMatches = (rule: AllowlistRule, host: string): boolean => {
  if (!rule.wildcard) return host === rule.hostname;
  return host.endsWith(`.${rule.hostname}`) && host !== rule.hostname;
};

export const isIpLiteralHost = (host: string): boolean => net.isIP(host) !== 0;

export const isBlockedIp = (address: string): boolean => {
  const ipType = net.isIP(address);
  if (ipType === 4) {
    const [a, b] = address.split('.').map(Number);
    if (a === 0 || a === 10 || a === 127 || a >= 224) return true;
    if (a === 169 && b === 254) return true;
    if (a === 192 && b === 168) return true;
    if (a === 172 && b >= 16 && b <= 31) return true;
    return false;
  }
  if (ipType === 6) {
    const v = address.toLowerCase();
    if (v === '::' || v === '::1') return true;
    if (v.startsWith('fc') || v.startsWith('fd')) return true;
    if (v.startsWith('fe8') || v.startsWith('fe9') || v.startsWith('fea') || v.startsWith('feb')) return true;
    if (v.startsWith('ff')) return true;
    return false;
  }
  return true;
};

export const checkOutboundUrl = async (
  rawUrl: string,
  options: {
    allowlistRaw: string;
    allowHttp: boolean;
    resolver?: OutboundResolver;
  }
): Promise<void> => {
  const url = new URL(rawUrl);
  const host = url.hostname.toLowerCase();
  const scheme = url.protocol.replace(':', '');
  const port = url.port ? Number(url.port) : (scheme === 'https' ? 443 : 80);
  if (url.username || url.password) throw new Error('OUTBOUND_URL_AUTHORITY_NOT_ALLOWED');
  if (isIpLiteralHost(host)) throw new Error('OUTBOUND_IP_LITERAL_FORBIDDEN');
  if (scheme !== 'https' && !(options.allowHttp && scheme === 'http')) throw new Error('OUTBOUND_SCHEME_NOT_ALLOWED');

  const rules = parseAllowlist(options.allowlistRaw);
  if (rules.length === 0) throw new Error('OUTBOUND_NOT_ALLOWED');

  const rule = rules.find((r) => hostnameMatches(r, host) && (!r.port || r.port === port) && (!r.scheme || r.scheme === scheme));
  if (!rule) throw new Error('OUTBOUND_NOT_ALLOWED');

  const resolver = options.resolver ?? defaultResolver;
  const addresses = await resolver(host);
  if (addresses.length === 0) throw new Error('OUTBOUND_DNS_EMPTY');
  for (const addr of addresses) {
    if (isBlockedIp(addr.address)) throw new Error('OUTBOUND_PRIVATE_ADDRESS_BLOCKED');
  }
};
```

### src/security/redaction.ts

```typescript
import { createHash } from 'node:crypto';
import { getConfig } from '../config.js';

const sensitiveKey = (key: string): boolean => {
  const v = key.toLowerCase();
  return v.includes('content') || v.includes('message') || v.includes('arguments') || v.includes('output') || v.includes('payload') || v.includes('artifact') || v.includes('api_key') || v.includes('authorization') || v.includes('token');
};

const redactString = (value: string): unknown => {
  const env = getConfig();
  if ((!env.REDACT_TELEMETRY && !env.REDACT_EVENTS) || env.REDACT_TELEMETRY_MODE === 'none') {
    if (env.REDACT_EVENTS && value.length > 500) return { redacted: true, mode: 'truncate', preview: value.slice(0, 200), length: value.length };
    return value;
  }
  if (env.REDACT_TELEMETRY_MODE === 'hash') {
    return { redacted: true, mode: 'hash', sha256: createHash('sha256').update(value).digest('hex'), length: value.length };
  }
  const n = env.REDACT_TELEMETRY_TRUNCATE_CHARS;
  return { redacted: true, mode: 'truncate', preview: value.slice(0, n), length: value.length };
};

export const redactTelemetryValue = (value: unknown, force = false): unknown => {
  const env = getConfig();
  if (!force && !env.REDACT_TELEMETRY && !env.REDACT_EVENTS) return value;
  if (typeof value === 'string') return redactString(value);
  if (Array.isArray(value)) return value.map((v) => redactTelemetryValue(v, force));
  if (value && typeof value === 'object') {
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(value as Record<string, unknown>)) {
      out[k] = sensitiveKey(k) ? redactTelemetryValue(v, true) : redactTelemetryValue(v, force);
    }
    return out;
  }
  return value;
};

export const redactEventForOutput = (event: { [k: string]: unknown }): { [k: string]: unknown } => ({
  ...event,
  data: redactTelemetryValue(event.data)
});
```

### src/server.ts

```typescript
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createApp } from './app.js';
import { OrchestratorService } from './services/orchestrator.js';
import { RunStore } from './services/run-store.js';
import { getConfig } from './config.js';

const cfg = getConfig();
const port = cfg.PORT;
const persist = cfg.PERSIST_RUNS;

const base = dirname(fileURLToPath(import.meta.url));
const packagePath = join(base, '../../package.json');
const serviceVersion = (JSON.parse(readFileSync(packagePath, 'utf8')) as { version: string }).version;

const orchestrator = new OrchestratorService(new RunStore(persist), serviceVersion);
const app = createApp(orchestrator);

app.listen(port, () => {
  // eslint-disable-next-line no-console
  console.log(`agent-manager listening on :${port}`);
});
```

### src/services/engine.ts

```typescript
import AjvModule from 'ajv';
import pino from 'pino';
import type { Plan, Run, RunError, TaskSpec } from '../types.js';
import { RunSchema } from '../types.js';
import { digestOf, nowMs, sleep, stableStringify } from '../lib/utils.js';
import { summarize } from '../lib/summarize.js';
import { appendRunEvent } from '../lib/events.js';
import { getConfig } from '../config.js';
import { type ModelTier, downgradeTier, estimateCost, inferTokens, modelName, upgradeTier } from './model-tier.js';
import type { PricingPolicy } from './pricing-registry.js';
import { ToolRegistry } from './tools.js';
import type { LLMMessage, LLMProvider, LLMRoundResult } from '../providers/llm-provider.js';
import { createProviderRegistry } from '../providers/index.js';
import { ProviderRegistry } from '../providers/provider-registry.js';

export type RunOptions = { maxConcurrency?: number; tokenOwner: string; pricing: PricingPolicy; signal?: AbortSignal; providerId?: string };

const Ajv = (AjvModule as unknown as { new (opts: { strict: boolean }): any });
const ajv = new Ajv({ strict: false });
const MAX_ARTIFACT_BYTES_PER_RUN = getConfig().MAX_ARTIFACT_BYTES_PER_RUN;
const MAX_DEP_PAYLOAD_BYTES = getConfig().MAX_DEP_PAYLOAD_BYTES;

const tierFromModel = (model: string): ModelTier => {
  if (model.includes('premium')) return 'premium';
  if (model.includes('standard')) return 'standard';
  return 'cheap';
};

export class ExecutionEngine {
  private readonly logger = pino({ name: 'execution-engine' });

  constructor(
    private readonly tools: ToolRegistry,
    providerSource: ProviderRegistry | LLMProvider = createProviderRegistry()
  ) {
    if (providerSource instanceof ProviderRegistry) {
      this.providerRegistry = providerSource;
      return;
    }
    const registry = new ProviderRegistry();
    registry.register(providerSource);
    this.providerRegistry = registry;
  }

  private readonly providerRegistry: ProviderRegistry;

  async executeRun(run: Run, opts: RunOptions): Promise<Run> {
    const start = nowMs();
    run.status = 'running';
    run.progress = this.progress(run, new Set());

    try {
      await this.executeWithController(run, opts);
      run.status = 'succeeded';
    } catch (err) {
      const typed = this.toRunError(err);
      if (typed.code === 'RUN_CANCELLED') {
        run.status = 'failed';
        run.error = typed;
      } else if (run.plan.mode === 'multi') {
        run.metrics.fallback = true;
        this.pushEvent(run, 'fallback_start', { reason: typed.code });
        const fallbackTask = run.plan.tasks.find((t) => t.agent === 'executor') ?? run.plan.tasks[0];
        run.plan = {
          ...run.plan,
          mode: 'single',
          tasks: [{ ...fallbackTask, name: 'single_executor', depends_on: [], parallel_group: null }],
          rationale: `${run.plan.rationale} Fallback to single executor.`
        };
        run.results_by_task = {};
        run.progress = { total_tasks: 1, completed_tasks: 0, running_tasks: 0, queued_tasks: 1 };
        run.error = undefined;
        try {
          await this.executeWithController(run, opts);
          run.status = 'succeeded';
          this.pushEvent(run, 'fallback_end', { status: 'succeeded' });
        } catch (fallbackErr) {
          run.status = 'failed';
          run.error = this.toRunError(fallbackErr);
          this.pushEvent(run, 'fallback_end', { status: 'failed', code: run.error.code });
        }
      } else {
        run.status = 'failed';
        run.error = typed;
      }
    }

    if (run.status === 'succeeded') {
      try {
        const finalOutput = this.buildFinalOutput(run);
        this.validateFinalOutput(run.plan, finalOutput);
        run.final_output = finalOutput;
        run.output_digest = digestOf(finalOutput);
      } catch (err) {
        run.status = 'failed';
        run.error = this.toRunError(err, 'final_output');
      }
    }

    run.metrics.cost_estimate = run.metrics.cost_estimate_committed;
    run.metrics.total_ms = nowMs() - start;
    run.metrics.cost_breakdown = Object.fromEntries(
      Object.entries(run.results_by_task).map(([name, result]) => [
        name,
        {
          cost_est: result.meta?.cost_est ?? 0,
          tier: result.meta?.tier ?? 'unknown',
          tool_calls: result.meta?.tool_calls ?? 0
        }
      ])
    );
    run.progress = this.progress(run, new Set());
    this.pushEvent(run, 'run_complete', { status: run.status, cost_estimate: run.metrics.cost_estimate });
    return RunSchema.parse(run);
  }

  private async executeWithController(run: Run, opts: RunOptions): Promise<void> {
    const runningTasks = new Set<string>();
    const internalController = new AbortController();
    const signal = opts.signal ? AbortSignal.any([opts.signal, internalController.signal]) : internalController.signal;

    try {
      if (signal.aborted) throw this.cancelError();
      await this.executePlan(run, opts, signal, runningTasks, internalController);
    } catch (error) {
      internalController.abort();
      throw error;
    }
  }

  private async executePlan(
    run: Run,
    opts: RunOptions,
    signal: AbortSignal,
    runningTasks: Set<string>,
    internalController: AbortController
  ): Promise<void> {
    const tasks = run.plan.tasks;
    const completed = new Set<string>();
    const inFlight = new Map<string, Promise<void>>();
    const maxConcurrency = opts.maxConcurrency ?? 8;

    try {
      while (completed.size < tasks.length) {
        if (signal.aborted) throw this.cancelError();
        if (nowMs() - run.created_at > run.plan.budget.max_latency_ms) {
          this.pushEvent(run, 'budget_violation', { code: 'BUDGET_LATENCY' });
          throw this.err('BUDGET_LATENCY', 'Exceeded max latency budget', false, 'replan', 'budget');
        }

        const ready = tasks.filter((t) => !completed.has(t.name) && !runningTasks.has(t.name) && t.depends_on.every((d) => completed.has(d)));

        if (ready.length === 0 && inFlight.size === 0) {
          throw this.err('DAG_DEADLOCK', 'No ready tasks and no running tasks', false, undefined, 'engine');
        }

        while (ready.length > 0 && inFlight.size < maxConcurrency) {
          const task = ready.shift();
          if (!task) break;
          runningTasks.add(task.name);
          run.progress = this.progress(run, runningTasks);
          const job = this.executeTask(task, run, opts, signal)
            .then(() => {
              completed.add(task.name);
            })
            .finally(() => {
              runningTasks.delete(task.name);
              inFlight.delete(task.name);
              run.progress = this.progress(run, runningTasks);
            });
          inFlight.set(task.name, job);
        }

        if (inFlight.size > 0) {
          await Promise.race(inFlight.values());
        }

        this.checkBudget(run, 'budget');
      }
    } catch (error) {
      internalController.abort();
      await Promise.allSettled([...inFlight.values()]);
      throw error;
    } finally {
      await Promise.allSettled([...inFlight.values()]);
    }
  }

  private async executeTask(task: TaskSpec, run: Run, opts: RunOptions, signal: AbortSignal): Promise<void> {
    if (run.injected_tasks?.[task.name]) {
      const injected = run.injected_tasks[task.name];
      const digestHash = digestOf(injected.payload);
      run.results_by_task[task.name] = {
        payload: injected.payload,
        digest_text: summarize(injected.payload),
        digest_hash: digestHash,
        digest: digestHash,
        evidence: ['task_injected'],
        meta: { model: 'injected', tier: 'cheap', tokens_est: 0, cost_est: 0, tool_calls: 0 }
      };
      run.metrics.steps_executed_total += 1;
      this.pushEvent(run, 'task_injected', { meta: injected.meta }, task.name);
      return;
    }

    if (run.metrics.steps_executed_total + 1 > run.plan.budget.max_steps) {
      throw this.err('BUDGET_STEPS', 'Exceeded max steps', false, 'replan', task.name);
    }

    let tier = this.capTierByOwner(tierFromModel(task.model), opts.pricing.maxTierCap);
    let attempts = 0;

    while (attempts < 3) {
      if (signal.aborted) throw this.cancelError();
      const started = nowMs();
      attempts += 1;
      this.pushEvent(run, 'task_start', {}, task.name);
      try {
        const attemptResult = await this.taskWithTimeout(task, run, opts, tier, signal, attempts);
        run.metrics.cost_estimate_committed = Number((run.metrics.cost_estimate_committed + attemptResult.attempt_cost).toFixed(6));
        run.metrics.cost_estimate = run.metrics.cost_estimate_committed;

        if (task.agent === 'verifier' && attemptResult.payload?.verified === false) {
          throw this.err('VERIFIER_FAILED', 'Verifier rejected results', true, 'upgrade', task.name);
        }

        if (signal.aborted) throw this.cancelError();

        const digestHash = digestOf(attemptResult.payload);
        run.results_by_task[task.name] = {
          payload: attemptResult.payload,
          digest_text: summarize(attemptResult.payload),
          digest_hash: digestHash,
          digest: digestHash,
          evidence: attemptResult.evidence,
          meta: {
            model: modelName(tier),
            tier,
            tokens_est: attemptResult.tokens_estimate,
            cost_est: attemptResult.attempt_cost,
            tool_calls: attemptResult.tool_calls
          }
        };
        run.metrics.tasks_ms[task.name] = nowMs() - started;
        run.metrics.steps_executed_total += 1;
        this.pushEvent(run, 'task_end', { cost_est: attemptResult.attempt_cost }, task.name);
        return;
      } catch (error) {
        const typed = this.toRunError(error, task.name);
        if (typed.code === 'RUN_CANCELLED') throw typed;
        if (typed.code === 'OUTBOUND_PAYLOAD_REJECTED') {
          this.pushEvent(run, 'outbound_payload_rejected', { code: typed.code, at: task.name }, task.name);
        }

        run.metrics.retries += 1;
        const failedCost = this.extractAttemptCost(error);
        if (failedCost > 0) {
          run.metrics.cost_estimate_failed = Number((run.metrics.cost_estimate_failed + failedCost).toFixed(6));
        }

        this.pushEvent(run, 'task_retry', { reason: typed.code, attempt: attempts, failed_cost: failedCost }, task.name);

        if (this.canUpgrade(typed, run)) {
          const next = upgradeTier(tier, opts.pricing.maxTierCap);
          if (next) {
            tier = next;
            run.metrics.model_upgrades += 1;
            this.checkBudget(run, task.name);
            continue;
          }
        }

        if (typed.suggested_action === 'downgrade') {
          const down = downgradeTier(tier);
          if (down) {
            tier = down;
            this.checkBudget(run, task.name);
            continue;
          }
        }

        if (typed.retryable && attempts < 3) {
          const delayMs = 20 * Math.pow(2, attempts - 1);
          await sleep(delayMs, signal);
          continue;
        }
        throw typed;
      }
    }
  }

  private async taskWithTimeout(
    task: TaskSpec,
    run: Run,
    opts: RunOptions,
    tier: ModelTier,
    signal: AbortSignal,
    attempt: number
  ): Promise<{ payload: Record<string, unknown>; evidence?: string[]; tokens_estimate: number; attempt_cost: number; tool_calls: number }> {
    const timeoutMs = task.timeout_ms ?? 30_000;
    const renderedInput = this.renderTaskInput(task.input);
    const depContexts = task.depends_on
      .map((n) => {
        const r = run.results_by_task[n];
        if (!r) return null;
        const serialized = stableStringify(r.payload);
        const bytes = Buffer.byteLength(serialized, 'utf8');
        if (bytes > MAX_DEP_PAYLOAD_BYTES) {
          const clipped = serialized.slice(0, MAX_DEP_PAYLOAD_BYTES);
          this.pushEvent(run, 'dependency_truncated', { task: n, original_bytes: bytes, truncated_bytes: MAX_DEP_PAYLOAD_BYTES }, task.name);
          return { task: n, digest: r.digest_text, payload: clipped, truncated: true };
        }
        return { task: n, digest: r.digest_text, payload: r.payload, truncated: false };
      })
      .filter((v): v is NonNullable<typeof v> => Boolean(v));
    const deps = depContexts.map((ctx) => ctx.digest);
    const tokens = inferTokens(renderedInput, task.max_output_tokens);
    const baseAttemptCost = estimateCost(tokens, tier, opts.pricing.tierPricePerToken);

    const action = async () => {
      if (signal.aborted) throw this.cancelError();
      let toolCalls = 0;
      let toolCost = 0;
      let latestTokens = tokens;
      let attemptCost = baseAttemptCost;

      try {
      const messages: LLMMessage[] = [
        { role: 'system', content: task.system_prompt ?? `You are ${task.agent} using ${modelName(tier)}.` },
        { role: 'user', content: renderedInput }
      ];
      if (depContexts.length > 0) {
        messages.push({
          role: 'assistant',
          content: `Dependency results: ${JSON.stringify(depContexts)}`
        });
      }

      const loopLimit = Math.max(1, Math.min(8, run.plan.budget.max_tool_calls + 2));
      for (let step = 1; step <= loopLimit; step += 1) {
        const requestId = `${run.id}:${task.name}:a${attempt}:s${step}`;
        if (signal.aborted) throw this.cancelError();
        if (nowMs() - run.created_at > run.plan.budget.max_latency_ms) {
          this.pushEvent(run, 'budget_violation', { code: 'BUDGET_LATENCY' }, task.name);
          throw this.err('BUDGET_LATENCY', 'Exceeded max latency budget', false, 'replan', task.name);
        }

        const provider = this.providerRegistry.resolve({ taskProviderId: task.provider_id, runProviderId: opts.providerId });
        const supportedTools = task.tools_allowed
          .map((name) => this.tools.getSpec(name))
          .filter((spec): spec is NonNullable<typeof spec> => Boolean(spec));

        this.pushEvent(run, 'llm_step_start', { step, provider: provider.id, request_id: requestId }, task.name);
        this.pushEvent(run, 'llm_round_start', { step, provider: provider.id }, task.name);
        const providerResult: LLMRoundResult = provider.executeRound
          ? await provider.executeRound({
              run_id: run.id,
              runId: run.id,
              task,
              taskName: task.name,
              step,
              attempt,
              requestId,
              tier,
              signal,
              tokenOwner: opts.tokenOwner,
              dependencyDigests: deps,
              messages,
              tools: supportedTools
            })
          : await (async () => {
              if (!provider.step) throw this.err('PROVIDER_NOT_IMPLEMENTED', `Provider ${provider.id} does not support executeRound`, false, undefined, task.name);
              const legacy = await provider.step(task, { run_id: run.id, runId: run.id, task, taskName: task.name, step, attempt, requestId, tier, signal, tokenOwner: opts.tokenOwner, dependencyDigests: deps, messages, tools: supportedTools });
              if (legacy.type === 'final') {
                return {
                  output_json: legacy.payload,
                  usage: {
                    output_tokens: legacy.tokens_actual ?? legacy.tokens_est
                  },
                  model: task.model
                };
              }
              return {
                tool_calls: legacy.tool_calls.map((call) => ({ call_id: call.id, name: call.name, arguments: call.args })),
                usage: {
                  output_tokens: legacy.tokens_actual ?? legacy.tokens_est
                },
                model: task.model
              };
            })();
        if (signal.aborted) throw this.cancelError();

        const usedTokens = (providerResult.usage?.input_tokens ?? 0) + (providerResult.usage?.output_tokens ?? 0);
        if (usedTokens > 0) {
          latestTokens = usedTokens;
        }

        if (!providerResult.tool_calls || providerResult.tool_calls.length === 0) {
          this.pushEvent(run, 'llm_step_final', { step }, task.name);
          this.pushEvent(run, 'llm_round_final', { step }, task.name);
          const payload = providerResult.output_json
            ?? (providerResult.output_text ? { output_text: providerResult.output_text } : { task: task.name, provider: provider.id, model: providerResult.model ?? modelName(tier) });
          return {
            payload: { ...payload, model: providerResult.model ?? modelName(tier) },
            evidence: deps,
            tokens_estimate: latestTokens,
            attempt_cost: Number((baseAttemptCost + toolCost).toFixed(6)),
            tool_calls: toolCalls
          };
        }

        this.pushEvent(run, 'llm_step_tool_calls', { step, count: providerResult.tool_calls.length }, task.name);
        this.pushEvent(run, 'llm_round_tool_calls', { step, count: providerResult.tool_calls.length }, task.name);
        for (const call of providerResult.tool_calls) {
          if (signal.aborted) throw this.cancelError();
          if (!task.tools_allowed.includes(call.name)) {
            throw this.err('TOOL_NOT_ALLOWED', `Tool ${call.name} is not allowed for task`, false, undefined, task.name);
          }
          if (!this.tools.isToolAllowed(call.name)) {
            throw this.err('TOOL_NOT_ALLOWED', `Tool ${call.name} is disallowed by registry policy`, false, undefined, task.name);
          }
          const toolSpec = this.tools.getSpec(call.name);
          if (!toolSpec) {
            throw this.err('TOOL_NOT_ALLOWED', `Tool ${call.name} is not registered`, false, undefined, task.name);
          }
          const validateArgs = ajv.compile(toolSpec.input_schema);
          const args = call.arguments ?? {};
          if (!validateArgs(args)) {
            throw this.err('TOOL_ARGS_INVALID', ajv.errorsText(validateArgs.errors), false, undefined, task.name);
          }

          const bytesLock = {
            tryReserve: (delta: number): boolean => {
              if (run.metrics.artifacts_bytes + delta > MAX_ARTIFACT_BYTES_PER_RUN) return false;
              run.metrics.artifacts_bytes += delta;
              return true;
            },
            rollback: (delta: number): void => {
              run.metrics.artifacts_bytes = Math.max(0, run.metrics.artifacts_bytes - delta);
            }
          };

          this.pushEvent(run, 'tool_call_requested', { step, tool_name: call.name, tool_call_id: call.call_id }, task.name);
          this.pushEvent(run, 'tool_call_start', { step, tool_name: call.name, tool_call_id: call.call_id }, task.name);
          this.pushEvent(run, 'tool_call_started', { step, tool_name: call.name, tool_call_id: call.call_id }, task.name);
          const startedTool = nowMs();
          const toolRes = await this.tools.call(call.name, args, {
            runId: run.id,
            tokenOwner: opts.tokenOwner,
            signal,
            maxArtifactBytes: MAX_ARTIFACT_BYTES_PER_RUN,
            getArtifactsBytes: () => run.metrics.artifacts_bytes,
            tryReserveArtifactsBytes: bytesLock.tryReserve,
            rollbackArtifactsBytes: bytesLock.rollback
          });

          toolCalls += 1;
          run.metrics.tool_calls += 1;
          const inc = estimateCost(toolRes.tokens_used, tier, opts.pricing.tierPricePerToken);
          toolCost = Number((toolCost + inc).toFixed(6));
          const outputError = (toolRes.output as { error?: string } | undefined)?.error;
          if (outputError === 'ARTIFACT_LIMIT') {
            this.pushEvent(run, 'artifact_limit', { tool_name: call.name }, task.name);
          }
          if (!toolRes.ok) {
            this.pushEvent(run, 'tool_call_failed', {
              step,
              tool_name: call.name,
              tool_call_id: call.call_id,
              latency_ms: nowMs() - startedTool,
              error_code: outputError ?? 'TOOL_FAILED',
              retryable: outputError === 'TOOL_TIMEOUT'
            }, task.name);
          }
          this.pushEvent(run, 'tool_call_end', { step, tool_name: call.name, tool_call_id: call.call_id, ok: toolRes.ok }, task.name);
          this.pushEvent(run, 'tool_call_finished', {
            step,
            tool_name: call.name,
            tool_call_id: call.call_id,
            ok: toolRes.ok,
            latency_ms: nowMs() - startedTool,
            retryable: outputError === 'TOOL_TIMEOUT'
          }, task.name);
          messages.push({ role: 'tool', name: call.name, tool_call_id: call.call_id, content: stableStringify(toolRes.output) });
          this.checkBudget(run, task.name);
        }
      }

      throw this.err('LLM_LOOP_LIMIT', 'Exceeded LLM tool-calling loop limit', false, 'replan', task.name);
      } catch (error) {
        const typed = (typeof error === 'object' && error && 'code' in error)
          ? error as RunError & { attempt_cost?: number }
          : this.err('INTERNAL', error instanceof Error ? error.message : 'unknown', false, undefined, task.name) as RunError & { attempt_cost?: number };
        typed.attempt_cost = Number((baseAttemptCost + toolCost).toFixed(6));
        throw typed;
      }
    };

    const timeoutPromise = (async () => {
      await sleep(timeoutMs, signal);
      const err = this.err('TASK_TIMEOUT', `Task timeout > ${timeoutMs}ms`, true, 'retry', task.name) as RunError & { attempt_cost?: number };
      err.attempt_cost = baseAttemptCost;
      throw err;
    })();

    return Promise.race([action(), timeoutPromise]);
  }

  private checkBudget(run: Run, at: string): void {
    if (run.metrics.tool_calls > run.plan.budget.max_tool_calls) {
      this.pushEvent(run, 'budget_violation', { code: 'BUDGET_TOOL_CALLS' }, at);
      throw this.err('BUDGET_TOOL_CALLS', 'Exceeded max tool calls', false, 'downgrade', at);
    }
    const totalSpentCost = Number((run.metrics.cost_estimate_committed + run.metrics.cost_estimate_failed).toFixed(6));
    if (totalSpentCost > run.plan.budget.max_cost_estimate) {
      this.pushEvent(run, 'budget_violation', { code: 'BUDGET_COST' }, at);
      throw this.err('BUDGET_COST', `Exceeded max cost estimate (total_spent=${totalSpentCost})`, false, 'downgrade', at);
    }
  }

  private renderTaskInput(input: TaskSpec['input']): string {
    if (typeof input === 'string') return input;
    const parts = [
      input.text ? `text: ${input.text}` : '',
      input.instructions ? `instructions: ${input.instructions}` : '',
      input.user_request_ref ? `user_request_ref: ${input.user_request_ref}` : '',
      input.refs?.length ? `refs: ${stableStringify(input.refs)}` : '',
      input.payload !== undefined ? `payload: ${stableStringify(input.payload)}` : ''
    ].filter(Boolean);
    return parts.join('\n');
  }

  private buildFinalOutput(run: Run): unknown {
    if (run.plan.mode === 'single') {
      return run.results_by_task.single_executor?.payload ?? Object.values(run.results_by_task)[0]?.payload ?? { summary: 'no output' };
    }

    const verifier = run.results_by_task.verifier?.payload;
    if ((verifier as { summary?: unknown } | undefined)?.summary) return (verifier as { summary: unknown }).summary;
    if (verifier) return verifier;
    return {
      summary: 'Completed multi-agent run',
      details: Object.fromEntries(Object.entries(run.results_by_task).map(([k, v]) => [k, v.payload]))
    };
  }

  private validateFinalOutput(plan: Plan, finalOutput: unknown): void {
    if (plan.output_contract.type !== 'json') return;
    if (!plan.output_contract.schema) return;
    const validate = ajv.compile(plan.output_contract.schema);
    if (!validate(finalOutput)) {
      throw this.err('OUTPUT_CONTRACT_FAIL', ajv.errorsText(validate.errors), true, 'upgrade', 'final_output');
    }
  }

  private canUpgrade(error: RunError, run: Run): boolean {
    const upgradeCodes = new Set(['MODEL_TOO_WEAK', 'VERIFIER_FAILED', 'OUTPUT_CONTRACT_FAIL', 'JSON_PARSE_FAIL']);
    if (!upgradeCodes.has(error.code) && error.suggested_action !== 'upgrade') return false;
    return run.metrics.model_upgrades < run.plan.budget.max_model_upgrades;
  }

  private capTierByOwner(tier: ModelTier, cap: ModelTier): ModelTier {
    const order: ModelTier[] = ['cheap', 'standard', 'premium'];
    return order.indexOf(tier) <= order.indexOf(cap) ? tier : cap;
  }

  private progress(run: Run, runningTasks: Set<string>): Run['progress'] {
    const total = run.plan.tasks.length;
    const completed = Object.keys(run.results_by_task).length;
    const running = runningTasks.size;
    return {
      total_tasks: total,
      completed_tasks: completed,
      running_tasks: running,
      queued_tasks: Math.max(0, total - completed - running)
    };
  }

  private pushEvent(run: Run, type: string, data?: Record<string, unknown>, taskName?: string): void {
    appendRunEvent(run, type, data, taskName);
  }

  private extractAttemptCost(error: unknown): number {
    if (typeof error === 'object' && error && 'attempt_cost' in error) {
      const val = (error as { attempt_cost?: unknown }).attempt_cost;
      if (typeof val === 'number') return val;
    }
    return 0;
  }

  private toRunError(err: unknown, at?: string): RunError {
    if (typeof err === 'object' && err && 'code' in err && 'message' in err) {
      const runError = err as RunError;
      if (runError.code === 'ABORT_ERR') {
        return { code: 'RUN_CANCELLED', message: 'Run cancelled', retryable: false, at: 'cancel' };
      }
      return { ...runError, at: runError.at ?? at };
    }
    if (err instanceof Error && err.name === 'AbortError') {
      return { code: 'RUN_CANCELLED', message: 'Run cancelled', retryable: false, at: 'cancel' };
    }
    return this.err('INTERNAL', err instanceof Error ? err.message : stableStringify(err), false, undefined, at);
  }

  private err(code: string, message: string, retryable: boolean, suggested_action?: RunError['suggested_action'], at?: string): RunError {
    this.logger.error({ code, message, retryable, suggested_action, at }, 'run error');
    return { code, message, retryable, suggested_action, at };
  }

  private cancelError(): RunError {
    return { code: 'RUN_CANCELLED', message: 'Run cancelled', retryable: false, at: 'cancel' };
  }
}
```

### src/services/model-tier.ts

```typescript
import type { BudgetLevel, Plan, TaskSpec } from '../types.js';

export type ModelTier = 'cheap' | 'standard' | 'premium';
export type TierPriceTable = Record<ModelTier, number>;

const TierOrder: ModelTier[] = ['cheap', 'standard', 'premium'];

const baseAgentTier: Record<TaskSpec['agent'], ModelTier> = {
  triage: 'cheap',
  planner: 'standard',
  executor: 'cheap',
  verifier: 'premium'
};

const budgetCap: Record<BudgetLevel, ModelTier> = {
  cheap: 'standard',
  normal: 'premium',
  thorough: 'premium'
};

const modelNameByTier: Record<ModelTier, string> = {
  cheap: 'gpt-lite',
  standard: 'gpt-standard',
  premium: 'gpt-premium'
};

export const defaultTierPricePerToken: TierPriceTable = {
  cheap: 0.000001,
  standard: 0.000003,
  premium: 0.000008
};

export const capTier = (desired: ModelTier, cap: ModelTier): ModelTier => (TierOrder.indexOf(desired) <= TierOrder.indexOf(cap) ? desired : cap);

export const initialTierForTask = (task: TaskSpec, budgetLevel: BudgetLevel, ownerCap: ModelTier): ModelTier => {
  const desired = baseAgentTier[task.agent];
  return capTier(desired, capTier(budgetCap[budgetLevel], ownerCap));
};

export const upgradeTier = (tier: ModelTier, cap: ModelTier): ModelTier | null => {
  const i = TierOrder.indexOf(tier);
  if (i === TierOrder.length - 1) return null;
  const next = TierOrder[i + 1];
  return TierOrder.indexOf(next) <= TierOrder.indexOf(cap) ? next : null;
};

export const downgradeTier = (tier: ModelTier): ModelTier | null => {
  const i = TierOrder.indexOf(tier);
  if (i === 0) return null;
  return TierOrder[i - 1];
};

export const modelName = (tier: ModelTier): string => modelNameByTier[tier];

export const estimateCost = (tokens: number, tier: ModelTier, pricing: TierPriceTable): number => Number((tokens * pricing[tier]).toFixed(6));

export const inferTokens = (input: string, outputHint = 100): number => Math.max(32, Math.ceil(input.length / 4) + outputHint);

export const applyTierToPlan = (plan: Plan, budgetLevel: BudgetLevel, ownerCap: ModelTier): Plan => ({
  ...plan,
  tasks: plan.tasks.map((task) => {
    const tier = initialTierForTask(task, budgetLevel, ownerCap);
    return { ...task, model: modelName(tier) };
  })
});
```

### src/services/orchestrator.ts

```typescript
import pino from 'pino';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import type { BudgetLevel, Plan, PlanOptions, Run } from '../types.js';
import { PlannerService } from './planner.js';
import { applyTierToPlan } from './model-tier.js';
import { ExecutionEngine } from './engine.js';
import { RunStore } from './run-store.js';
import { ToolRegistry } from './tools.js';
import { runId } from '../lib/utils.js';
import { PricingRegistry } from './pricing-registry.js';
import { PlanValidationError, validatePlan } from './plan-validator.js';
import { RateLimiter, RateLimitError } from './rate-limiter.js';
import { StrategyRegistry } from './planner-strategies.js';
import { appendRunEvent } from '../lib/events.js';
import { getConfig } from '../config.js';
import { createProviderRegistry } from '../providers/index.js';

export class EnqueuePlanInvalidError extends Error {
  readonly code = 'PLAN_INVALID';
  readonly retryable = false;
  readonly at = 'plan';

  constructor(readonly runId: string, message: string) {
    super(message);
  }
}

export class StrategyNotFoundError extends Error {
  readonly code = 'STRATEGY_NOT_FOUND';
  readonly retryable = false;
  readonly at = 'strategy_hint';

  constructor(message: string) {
    super(message);
  }
}

const resolvePackageJsonPath = (): string => {
  const base = dirname(fileURLToPath(import.meta.url));
  const candidates = [join(base, '../../package.json'), join(base, '../../../package.json')];
  for (const candidate of candidates) {
    try {
      readFileSync(candidate, 'utf8');
      return candidate;
    } catch {}
  }
  throw new Error('package.json not found');
};

const terminal = (status: Run['status']): boolean => status === 'succeeded' || status === 'failed';

export class OrchestratorService {
  private readonly planner = new PlannerService();
  private readonly strategies = new StrategyRegistry();
  private readonly tools = new ToolRegistry();
  private readonly pricing = new PricingRegistry();
  private readonly rateLimiter = new RateLimiter();
  private readonly providerRegistry = createProviderRegistry();
  private readonly engine = new ExecutionEngine(this.tools, this.providerRegistry);
  private readonly logger = pino({ name: 'orchestrator' });
  private readonly runControllers = new Map<string, AbortController>();

  constructor(
    private readonly store: RunStore,
    private readonly serviceVersion: string = JSON.parse(readFileSync(resolvePackageJsonPath(), 'utf8')).version as string
  ) {}

  getTools(): ToolRegistry {
    return this.tools;
  }

  createPlan(userRequest: string, budgetLevel: BudgetLevel = 'normal', tokenOwner = 'anonymous', strategyHint?: string, options?: PlanOptions): Plan {
    const strategyId = strategyHint ?? this.strategies.defaultStrategyId;
    const strategy = this.strategies.get(strategyId);
    if (!strategy) throw new StrategyNotFoundError(`Unknown strategy_hint: ${strategyId}`);
    const plan = strategy.createPlan(userRequest, budgetLevel, options);
    const policy = this.pricing.get(tokenOwner);
    const tiered = applyTierToPlan(plan, budgetLevel, policy.maxTierCap);
    validatePlan(tiered, this.tools);
    return tiered;
  }

  normalizeClientPlan(plan: Plan, budgetLevel: BudgetLevel, tokenOwner: string): Plan {
    const policy = this.pricing.get(tokenOwner);
    const tiered = applyTierToPlan(plan, budgetLevel, policy.maxTierCap);
    validatePlan(tiered, this.tools);
    return tiered;
  }

  enqueueRun(params: {
    userRequest?: string;
    plan?: Plan;
    idempotencyKey?: string;
    budgetLevel?: BudgetLevel;
    strategyHint?: string;
    planOptions?: PlanOptions;
    maxConcurrency?: number;
    dryRun?: boolean;
    providerId?: string;
    tokenOwner: string;
  }): { run_id?: string; status?: string; ok?: boolean; dry_run?: boolean; normalized_plan?: Plan; estimated_cost?: number; estimated_latency_ms?: number; task_count?: number } {
    const budget = params.budgetLevel ?? 'normal';
    if (params.idempotencyKey) {
      const existing = this.store.getByIdempotency(params.tokenOwner, params.idempotencyKey);
      if (existing) {
        const run = this.store.get(existing);
        if (run) return { run_id: run.id, status: run.status };
      }
    }

    const id = runId();

    let plan: Plan;
    try {
      plan = params.plan
        ? this.normalizeClientPlan(params.plan, budget, params.tokenOwner)
        : this.createPlan(params.userRequest ?? '', budget, params.tokenOwner, params.strategyHint, params.planOptions);
    } catch (error) {
      if (error instanceof PlanValidationError) {
        this.recordFailedRun(id, this.planner.createPlan('invalid_plan', budget), { code: 'PLAN_INVALID', message: error.message, retryable: false, at: 'plan' }, 'plan_invalid');
        throw new EnqueuePlanInvalidError(id, error.message);
      }
      throw error;
    }

    if (params.dryRun) {
      return {
        ok: true,
        dry_run: true,
        normalized_plan: plan,
        estimated_cost: plan.budget.max_cost_estimate,
        estimated_latency_ms: plan.budget.max_latency_ms,
        task_count: plan.tasks.length
      };
    }

    this.rateLimiter.checkAndConsume(params.tokenOwner);

    const queued: Run = {
      id,
      created_at: Date.now(),
      status: 'queued',
      plan,
      results_by_task: {},
      progress: { total_tasks: plan.tasks.length, completed_tasks: 0, running_tasks: 0, queued_tasks: plan.tasks.length },
      logs_base: 0,
      logs: [],
      metrics: {
        total_ms: 0,
        tasks_ms: {},
        tool_calls: 0,
        retries: 0,
        fallback: false,
        model_upgrades: 0,
        cost_estimate: 0,
        cost_estimate_committed: 0,
        cost_estimate_failed: 0,
        artifacts_bytes: 0,
        events_truncated: false,
        steps_executed_total: 0
      }
    };
    this.store.set({ ...queued, token_owner: params.tokenOwner }, params.tokenOwner);
    if (params.idempotencyKey) {
      this.store.putIdempotency(params.tokenOwner, params.idempotencyKey, id);
    }

    const controller = new AbortController();
    this.runControllers.set(id, controller);

    setImmediate(async () => {
      const latest = this.store.get(id);
      if (!latest) {
        this.rateLimiter.release(params.tokenOwner);
        this.runControllers.delete(id);
        return;
      }

      if (controller.signal.aborted || terminal(latest.status)) {
        this.rateLimiter.release(params.tokenOwner);
        this.runControllers.delete(id);
        return;
      }

      const started: Run = { ...latest, status: 'running' };
      this.store.set(started);
      const policy = this.pricing.get(params.tokenOwner);
      try {
        const run = await this.engine.executeRun(started, {
          maxConcurrency: params.maxConcurrency,
          tokenOwner: params.tokenOwner,
          pricing: policy,
          signal: controller.signal,
          providerId: params.providerId
        });
        this.store.set({ ...run, token_owner: params.tokenOwner }, params.tokenOwner);
        this.logger.info({ run_id: id, status: run.status }, 'run completed');
      } catch (error) {
        const failed: Run = {
          ...started,
          status: 'failed',
          error: { code: 'INTERNAL', message: error instanceof Error ? error.message : 'unknown', retryable: false, at: 'run' }
        };
        this.store.set({ ...failed, token_owner: params.tokenOwner }, params.tokenOwner);
        this.logger.error({ run_id: id, err: failed.error }, 'run crashed');
      } finally {
        this.runControllers.delete(id);
        this.rateLimiter.release(params.tokenOwner);
      }
    });

    return { run_id: id, status: 'queued' };
  }

  cancelRun(id: string): Run | undefined {
    const run = this.store.get(id);
    if (!run) return undefined;

    if (run.status === 'queued' || run.status === 'running') {
      this.runControllers.get(id)?.abort();
      const seq = run.logs_base + run.logs.length + 1;
      this.store.appendEvent(id, { seq, ts: Date.now(), type: 'run_cancel_requested', run_id: id, data: {} });
      return this.store.get(id);
    }

    return run;
  }

  async waitForCompletion(runId: string, timeoutMs: number, signal?: AbortSignal): Promise<Run> {
    return this.store.waitForCompletion(runId, { timeoutMs, signal });
  }

  getRun(id: string): Run | undefined {
    return this.store.get(id);
  }

  injectTaskResult(id: string, taskName: string, payload: unknown, meta?: unknown): Run | undefined {
    const run = this.store.get(id);
    if (!run) return undefined;
    if (run.status !== 'running' && run.status !== 'queued') return run;
    if (run.results_by_task[taskName]) return run;
    const injected = { ...(run.injected_tasks ?? {}), [taskName]: { payload, meta } };
    const updated: Run = { ...run, injected_tasks: injected };
    appendRunEvent(updated, 'task_injected', { task: taskName });
    this.store.set(updated, run.token_owner);
    return updated;
  }

  getRunEvents(id: string, after: number): { base: number; next: number; events: Run['logs']; truncated: boolean } | undefined {
    const run = this.store.get(id);
    if (!run) return undefined;
    const base = run.logs_base;
    const requested = Math.max(0, after);
    const truncated = requested < base;
    const events = run.logs.filter((event) => event.seq > requested);
    const next = events.length > 0 ? events[events.length - 1].seq : requested;
    return { base, next, events, truncated };
  }

  getCapabilities(includeDisabledProviders = false) {
    const cfg = getConfig();
    const defaultProviderId = cfg.DEFAULT_PROVIDER_ID || cfg.PROVIDER || (cfg.GATEWAY_URL ? 'gateway' : 'mock');
    return {
      version: this.serviceVersion,
      agent_roles: 'open: any string is accepted',
      reasoning_levels: ['low', 'medium', 'high'],
      budget_levels: ['cheap', 'normal', 'thorough'],
      llm_providers: {
        default_provider_id: defaultProviderId,
        providers: this.providerRegistry.list(includeDisabledProviders, defaultProviderId).map((p) => ({
          id: p.id,
          enabled: p.enabled,
          default: p.default,
          notes: p.notes
        })),
        env: {
          provider_env: 'LLM_PROVIDER',
          gateway_url_env: 'GATEWAY_URL',
          gateway_step_path_env: 'GATEWAY_STEP_PATH',
          gateway_api_key_env: 'GATEWAY_API_KEY',
          gateway_timeout_env: 'GATEWAY_TIMEOUT_MS'
        }
      },
      providers: this.providerRegistry.list(includeDisabledProviders, defaultProviderId),
      default_provider_id: defaultProviderId,
      strategies: { default_strategy: this.strategies.defaultStrategyId, available: this.strategies.list() },
      defaults: { max_concurrency_default: 8, budget_level_default: 'normal' },
      rate_limits: {
        tokenOwner_max_running_env: 'TOKENOWNER_MAX_RUNNING',
        tokenOwner_max_per_minute_env: 'TOKENOWNER_MAX_PER_MINUTE',
        tokenOwner_max_running: cfg.TOKENOWNER_MAX_RUNNING,
        tokenOwner_max_per_minute: cfg.TOKENOWNER_MAX_PER_MINUTE
      },
      tool_registration: {
        enabled: ((cfg.ENABLE_TOOL_REGISTER ?? cfg.ENABLE_TOOL_REGISTRATION) === '1'),
        tool_allowlist: cfg.TOOL_ALLOWLIST,
        tools_version: this.tools.getVersion(),
        available_tools: this.tools.list().map((t) => ({
          name: t.name,
          description: t.description,
          input_schema: t.input_schema,
          tags: t.tags
        }))
      },
      endpoints: {
        openapi_url: '/openapi.json',
        events_url_template: '/v1/run/{id}/events?after={n}',
        stream_url_template: '/v1/run/{id}/stream?after={n}',
        replay_url_template: '/v1/run/{id}/replay',
        report_url_template: '/v1/run/{id}/report',
        cancel_url_template: '/v1/run/{id}/cancel'
      }
    };
  }


  listRuns(params: { owner?: string; status?: Run['status']; limit: number; cursor?: string }): { runs: Array<{ id: string; created_at: number; status: Run['status']; plan_digest: string; summary: string; owner: string }>; next_cursor?: string } {
    return this.store.listRuns(params);
  }

  logRateLimited(owner: string, message: string): void {
    this.logger.warn({ owner, code: 'RATE_LIMIT', message }, 'run rejected by rate limiter');
  }

  isRateLimitError(error: unknown): error is RateLimitError {
    return error instanceof RateLimitError;
  }

  private recordFailedRun(id: string, plan: Plan, error: Run['error'], eventType: string): void {
    const run: Run = {
      id,
      created_at: Date.now(),
      status: 'failed',
      plan,
      results_by_task: {},
      progress: { total_tasks: 0, completed_tasks: 0, running_tasks: 0, queued_tasks: 0 },
      logs_base: 0,
      logs: [],
      metrics: {
        total_ms: 0,
        tasks_ms: {},
        tool_calls: 0,
        retries: 0,
        fallback: false,
        model_upgrades: 0,
        cost_estimate: 0,
        cost_estimate_committed: 0,
        cost_estimate_failed: 0,
        artifacts_bytes: 0,
        events_truncated: false,
        steps_executed_total: 0
      },
      error: error ?? undefined
    };
    appendRunEvent(run, eventType, { message: error?.message });
    this.store.set(run);
  }
}
```

### src/services/plan-validator.ts

```typescript
import AjvModule from 'ajv';
import type { Plan } from '../types.js';
import { ToolRegistry } from './tools.js';

const Ajv = (AjvModule as unknown as { new (opts: { strict: boolean }): any });
const ajv = new Ajv({ strict: false });

export class PlanValidationError extends Error {
  readonly code = 'PLAN_INVALID';
  readonly retryable = false;
  readonly at = 'plan';

  constructor(message: string) {
    super(message);
  }
}

export const validatePlan = (plan: Plan, toolRegistry: ToolRegistry): void => {
  if (plan.output_contract.type === 'json' && plan.output_contract.schema) {
    try {
      ajv.compile(plan.output_contract.schema);
    } catch {
      throw new PlanValidationError('Invalid output_contract JSON Schema');
    }
  }

  const taskNames = new Set<string>();

  for (const task of plan.tasks) {
    if (taskNames.has(task.name)) {
      throw new PlanValidationError(`Duplicate task name: ${task.name}`);
    }
    taskNames.add(task.name);
  }

  if (plan.tasks.length > plan.budget.max_steps) {
    throw new PlanValidationError('Task count exceeds budget.max_steps');
  }

  for (const task of plan.tasks) {
    if (task.timeout_ms && task.timeout_ms > plan.budget.max_latency_ms) {
      throw new PlanValidationError(`Task ${task.name} timeout_ms exceeds plan.budget.max_latency_ms`);
    }

    for (const dep of task.depends_on) {
      if (!taskNames.has(dep)) {
        throw new PlanValidationError(`Task ${task.name} depends on unknown task ${dep}`);
      }
    }

    for (const tool of task.tools_allowed) {
      if (!toolRegistry.has(tool)) {
        throw new PlanValidationError(`Task ${task.name} references unknown tool ${tool}`);
      }
      if (!toolRegistry.isToolAllowed(tool)) {
        throw new PlanValidationError(`Task ${task.name} references disallowed tool ${tool}`);
      }
    }
  }

  const byName = new Map(plan.tasks.map((task) => [task.name, task]));
  const visiting = new Set<string>();
  const visited = new Set<string>();

  const visit = (name: string): void => {
    if (visited.has(name)) return;
    if (visiting.has(name)) {
      throw new PlanValidationError(`Cycle detected at task ${name}`);
    }

    visiting.add(name);
    const task = byName.get(name);
    if (!task) {
      throw new PlanValidationError(`Unknown task in graph traversal: ${name}`);
    }

    for (const dep of task.depends_on) {
      visit(dep);
    }
    visiting.delete(name);
    visited.add(name);
  };

  for (const task of plan.tasks) {
    visit(task.name);
  }

  const groups = new Map<string, Set<string>>();
  for (const task of plan.tasks) {
    if (!task.parallel_group) continue;
    const set = groups.get(task.parallel_group) ?? new Set<string>();
    set.add(task.name);
    groups.set(task.parallel_group, set);
  }

  for (const [groupName, members] of groups) {
    for (const member of members) {
      const task = byName.get(member);
      if (!task) continue;
      for (const dep of task.depends_on) {
        if (members.has(dep)) {
          throw new PlanValidationError(`Tasks in parallel_group ${groupName} cannot depend on each other (${member} -> ${dep})`);
        }
      }
    }
  }
};
```

### src/services/planner-strategies.ts

```typescript
import type { BudgetLevel, Plan, PlanOptions } from '../types.js';
import { PlannerService } from './planner.js';

const baseTimeoutByBudget = (budget: BudgetLevel): number => ({ cheap: 8_000, normal: 20_000, thorough: 45_000 })[budget];

export interface PlannerStrategy {
  id: string;
  description: string;
  createPlan(userRequest: string, budgetLevel: BudgetLevel, options?: PlanOptions): Plan;
}

class HeuristicStrategy implements PlannerStrategy {
  id = 'heuristic_v1';
  description = 'Default heuristic strategy balancing quality and cost by request complexity.';
  private readonly planner = new PlannerService();

  createPlan(userRequest: string, budgetLevel: BudgetLevel, options?: PlanOptions): Plan {
    let plan = this.planner.createPlan(userRequest, budgetLevel);

    if (options?.tool_preference === 'avoid') {
      plan = { ...plan, tasks: plan.tasks.map((t) => ({ ...t, tools_allowed: [] })) };
    }

    if (options?.must_verify && !plan.tasks.some((t) => t.agent === 'verifier')) {
      const executor = plan.tasks[0];
      plan = {
        ...plan,
        mode: 'multi',
        tasks: [
          { ...executor, name: 'single_executor', depends_on: [] },
          {
            name: 'verifier',
            agent: 'verifier',
            input: 'Validate single executor result',
            depends_on: ['single_executor'],
            tools_allowed: [],
            model: executor.model,
            reasoning_level: 'high',
            max_output_tokens: 220,
            timeout_ms: Math.min(executor.timeout_ms ?? 20_000, baseTimeoutByBudget(budgetLevel))
          }
        ]
      };
    }

    if (options?.max_cost_override) {
      plan = { ...plan, budget: { ...plan.budget, max_cost_estimate: options.max_cost_override } };
    }
    if (options?.latency_hint_ms) {
      plan = { ...plan, budget: { ...plan.budget, max_latency_ms: Math.min(plan.budget.max_latency_ms, options.latency_hint_ms) } };
    }

    return plan;
  }
}

class SafeMinimalV2Strategy implements PlannerStrategy {
  id = 'safe_minimal_v2';
  description = 'Safety-first strategy: prefers single mode, reduced token budgets, and avoids tools unless explicitly preferred.';
  private readonly planner = new PlannerService();

  createPlan(userRequest: string, budgetLevel: BudgetLevel, options?: PlanOptions): Plan {
    const highComplexity = userRequest.length > 420 || /(parallel|verify|analyze|complex|multi)/i.test(userRequest);
    const mustMulti = Boolean(options?.must_verify || highComplexity);

    if (!mustMulti) {
      return {
        mode: 'single',
        rationale: 'safe_minimal_v2 selected single execution path.',
        budget: this.planner.createPlan(userRequest, budgetLevel).budget,
        invariants: ['Stay under strict budget bounds'],
        success_criteria: ['Produce valid output'],
        tasks: [
          {
            name: 'single_executor',
            agent: 'executor',
            input: userRequest,
            depends_on: [],
            tools_allowed: options?.tool_preference === 'prefer' ? ['js_eval'] : [],
            model: 'gpt-lite',
            reasoning_level: 'low',
            max_output_tokens: 180,
            timeout_ms: baseTimeoutByBudget(budgetLevel)
          }
        ],
        output_contract: { type: 'json', schema: { type: 'object' } }
      };
    }

    const base = this.planner.createPlan(userRequest, budgetLevel);
    const toolsAllowed = options?.tool_preference === 'prefer' ? ['js_eval'] : [];

    return {
      ...base,
      mode: 'multi',
      tasks: base.tasks.map((task) => {
        if (task.agent === 'executor') {
          return { ...task, tools_allowed: toolsAllowed, max_output_tokens: Math.min(task.max_output_tokens, 220) };
        }
        return { ...task, max_output_tokens: Math.min(task.max_output_tokens, 220) };
      })
    };
  }
}

export class StrategyRegistry {
  private readonly strategies = new Map<string, PlannerStrategy>();
  readonly defaultStrategyId = 'heuristic_v1';

  constructor() {
    this.register(new HeuristicStrategy());
    this.register(new SafeMinimalV2Strategy());
  }

  register(strategy: PlannerStrategy): void {
    this.strategies.set(strategy.id, strategy);
  }

  get(id: string): PlannerStrategy | undefined {
    return this.strategies.get(id);
  }

  list(): Array<{ id: string; description: string }> {
    return [...this.strategies.values()].map((s) => ({ id: s.id, description: s.description }));
  }
}
```

### src/services/planner.ts

```typescript
import type { BudgetLevel, Plan, TaskSpec } from '../types.js';
import { PlanSchema } from '../types.js';

const budgetByLevel: Record<BudgetLevel, Plan['budget']> = {
  cheap: { max_steps: 4, max_tool_calls: 2, max_latency_ms: 15_000, max_cost_estimate: 0.02, max_model_upgrades: 1 },
  normal: { max_steps: 8, max_tool_calls: 6, max_latency_ms: 35_000, max_cost_estimate: 0.08, max_model_upgrades: 2 },
  thorough: { max_steps: 12, max_tool_calls: 12, max_latency_ms: 60_000, max_cost_estimate: 0.2, max_model_upgrades: 4 }
};

const taskTimeoutByBudget: Record<BudgetLevel, number> = {
  cheap: 8_000,
  normal: 20_000,
  thorough: 45_000
};

const kCompute = /(calculate|compute|analy[sz]e|algorithm|derive|optimi[sz]e)/i;
const kVerify = /(verify|validate|proof|test|assert|check)/i;
const kExternal = /(file|tool|api|web|search|database|js|script|store)/i;
const kMultiGoal = /( and |also|;|\n-)/i;

export class PlannerService {
  createPlan(userRequest: string, budgetLevel: BudgetLevel): Plan {
    const complexity = this.complexity(userRequest);
    const mode = complexity >= 3 ? 'multi' : 'single';
    const plan = mode === 'multi' ? this.multiPlan(userRequest, budgetLevel, complexity) : this.singlePlan(userRequest, budgetLevel, complexity);
    return PlanSchema.parse(plan);
  }

  private complexity(input: string): number {
    let score = input.length > 240 ? 1 : 0;
    if (kMultiGoal.test(input)) score += 1;
    if (kCompute.test(input)) score += 1;
    if (kVerify.test(input)) score += 1;
    if (kExternal.test(input)) score += 1;
    return score;
  }

  private singlePlan(userRequest: string, budgetLevel: BudgetLevel, complexity: number): Plan {
    const tasks: TaskSpec[] = [{
      name: 'single_executor',
      agent: 'executor',
      input: userRequest,
      depends_on: [],
      tools_allowed: kExternal.test(userRequest) ? ['file_store', 'js_eval'] : ['js_eval'],
      model: 'gpt-lite',
      reasoning_level: complexity >= 2 ? 'medium' : 'low',
      max_output_tokens: 500,
      timeout_ms: taskTimeoutByBudget[budgetLevel]
    }];

    return {
      mode: 'single',
      rationale: `Low complexity (${complexity}) request selected single executor flow.`,
      budget: budgetByLevel[budgetLevel],
      invariants: ['Never exceed budget hard limits', 'Must produce digest for output'],
      success_criteria: ['Output contract validates', 'No budget violation'],
      tasks,
      output_contract: { type: 'json', schema: { type: 'object' } }
    };
  }

  private multiPlan(userRequest: string, budgetLevel: BudgetLevel, complexity: number): Plan {
    const tools = kExternal.test(userRequest) ? ['file_store', 'js_eval'] : ['js_eval'];
    const timeout = taskTimeoutByBudget[budgetLevel];
    const tasks: TaskSpec[] = [
      {
        name: 'triage',
        agent: 'triage',
        input: userRequest,
        depends_on: [],
        tools_allowed: [],
        model: 'gpt-lite',
        reasoning_level: 'low',
        max_output_tokens: 250,
        timeout_ms: timeout
      },
      {
        name: 'planner',
        agent: 'planner',
        input: 'Use triage digest to produce a concrete execution outline, expected JSON fields, and distinct executor stream goals.',
        depends_on: ['triage'],
        tools_allowed: [],
        model: 'gpt-standard',
        reasoning_level: 'medium',
        max_output_tokens: 350,
        timeout_ms: timeout
      },
      {
        name: 'executor_a',
        agent: 'executor',
        input: `Execute stream A for: ${userRequest}. Focus on a direct solution path and primary constraints.`,
        depends_on: ['planner'],
        parallel_group: 'execute',
        tools_allowed: tools,
        model: 'gpt-lite',
        reasoning_level: 'medium',
        max_output_tokens: 500,
        timeout_ms: timeout
      },
      {
        name: 'executor_b',
        agent: 'executor',
        input: `Execute stream B for: ${userRequest}. Focus on alternative strategy, edge-cases, and risk checks.`,
        depends_on: ['planner'],
        parallel_group: 'execute',
        tools_allowed: tools,
        model: 'gpt-lite',
        reasoning_level: complexity > 3 ? 'high' : 'medium',
        max_output_tokens: 500,
        timeout_ms: timeout
      },
      {
        name: 'verifier',
        agent: 'verifier',
        input: 'Validate all executor digests and ensure criteria',
        depends_on: ['executor_a', 'executor_b'],
        tools_allowed: [],
        model: 'gpt-premium',
        reasoning_level: 'high',
        max_output_tokens: 300,
        timeout_ms: timeout
      }
    ];

    return {
      mode: 'multi',
      rationale: `Complexity score ${complexity} triggered multi-agent route.`,
      budget: budgetByLevel[budgetLevel],
      invariants: ['Planner must run after triage', 'Verifier must run after all executors', 'Budget constraints are hard limits'],
      success_criteria: ['Verifier passes', 'Output contract validates'],
      tasks,
      output_contract: { type: 'json', schema: { type: 'object', properties: { summary: { type: 'string' } } } }
    };
  }
}
```

### src/services/pricing-registry.ts

```typescript
import type { ModelTier, TierPriceTable } from './model-tier.js';
import { defaultTierPricePerToken } from './model-tier.js';

export type PricingPolicy = {
  tierPricePerToken: TierPriceTable;
  maxTierCap: ModelTier;
};

export class PricingRegistry {
  private readonly policies = new Map<string, PricingPolicy>();

  constructor() {
    this.policies.set('anonymous', {
      tierPricePerToken: defaultTierPricePerToken,
      maxTierCap: 'premium'
    });
  }

  set(tokenOwner: string, policy: PricingPolicy): void {
    this.policies.set(tokenOwner, policy);
  }

  get(tokenOwner: string): PricingPolicy {
    return this.policies.get(tokenOwner) ?? this.policies.get('anonymous')!;
  }
}
```

### src/services/rate-limiter.ts

```typescript
export class RateLimitError extends Error {
  readonly code = 'RATE_LIMIT';
  readonly retryable = true;
  readonly suggested_action = 'retry' as const;
  readonly at = 'run';

  constructor(message: string) {
    super(message);
  }
}

import { getConfig } from '../config.js';

export class RateLimiter {
  private readonly runningByOwner = new Map<string, number>();
  private readonly createdByOwner = new Map<string, number[]>();
  private readonly cleanupTimer: NodeJS.Timeout;

  constructor(
    private readonly maxRunningPerOwner = getConfig().TOKENOWNER_MAX_RUNNING,
    private readonly maxPerMinutePerOwner = getConfig().TOKENOWNER_MAX_PER_MINUTE
  ) {
    this.cleanupTimer = setInterval(() => this.cleanup(), 60_000);
    this.cleanupTimer.unref();
  }

  checkAndConsume(owner: string): void {
    const running = this.runningByOwner.get(owner) ?? 0;
    if (running >= this.maxRunningPerOwner) {
      throw new RateLimitError(`Running run limit exceeded for owner ${owner}`);
    }

    const now = Date.now();
    const windowStart = now - 60_000;
    const timestamps = (this.createdByOwner.get(owner) ?? []).filter((ts) => ts >= windowStart);
    if (timestamps.length >= this.maxPerMinutePerOwner) {
      if (timestamps.length === 0 && running === 0) {
        this.createdByOwner.delete(owner);
        this.runningByOwner.delete(owner);
      } else {
        this.createdByOwner.set(owner, timestamps);
      }
      throw new RateLimitError(`Per-minute run creation limit exceeded for owner ${owner}`);
    }

    timestamps.push(now);
    this.createdByOwner.set(owner, timestamps);
    this.runningByOwner.set(owner, running + 1);
  }

  release(owner: string): void {
    const running = Math.max(0, (this.runningByOwner.get(owner) ?? 0) - 1);
    if (running === 0) {
      this.runningByOwner.delete(owner);
    } else {
      this.runningByOwner.set(owner, running);
    }

    const timestamps = (this.createdByOwner.get(owner) ?? []).filter((ts) => ts >= Date.now() - 60_000);
    if (timestamps.length === 0 && running === 0) {
      this.createdByOwner.delete(owner);
    } else {
      this.createdByOwner.set(owner, timestamps);
    }
  }

  private cleanup(): void {
    const windowStart = Date.now() - 60_000;
    for (const owner of new Set([...this.runningByOwner.keys(), ...this.createdByOwner.keys()])) {
      const timestamps = (this.createdByOwner.get(owner) ?? []).filter((ts) => ts >= windowStart);
      const running = this.runningByOwner.get(owner) ?? 0;
      if (timestamps.length === 0) this.createdByOwner.delete(owner);
      else this.createdByOwner.set(owner, timestamps);
      if (running === 0 && timestamps.length === 0) {
        this.runningByOwner.delete(owner);
        this.createdByOwner.delete(owner);
      }
    }
  }
}
```

### src/services/run-store.ts

```typescript
import { EventEmitter } from 'node:events';
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import type { Run } from '../types.js';
import { digestOf } from '../lib/utils.js';
import { getConfig } from '../config.js';

const RUN_TTL_MS = getConfig().RUN_TTL_MS;
const RUN_TTL_TERMINAL_MS = getConfig().RUN_TTL_TERMINAL_MS;
const maxRunsInMemory = (): number => getConfig().MAX_RUNS_IN_MEMORY;

type WaitOptions = { timeoutMs: number; signal?: AbortSignal };
type RunListItem = { id: string; created_at: number; status: Run['status']; plan_digest: string; summary: string; owner: string };

type RunListOptions = {
  owner?: string;
  status?: Run['status'];
  limit: number;
  cursor?: string;
};

export class RunStore {
  private readonly runs = new Map<string, Run>();
  private readonly byIdempotency = new Map<string, string>();
  private readonly idempotencyByRunId = new Map<string, string>();
  private readonly ownerByRunId = new Map<string, string>();
  private readonly runsByOwner = new Map<string, string[]>();
  private readonly emitter = new EventEmitter();
  private readonly cleanupTimer: NodeJS.Timeout;
  private cleanupCount = 0;

  constructor(private readonly persist = false) {
    if (persist) {
      mkdirSync(join(process.cwd(), 'runs'), { recursive: true });
    }
    this.cleanupTimer = setInterval(() => this.cleanup(), 60_000);
    this.cleanupTimer.unref();
  }

  set(run: Run, owner?: string): void {
    const existing = this.runs.get(run.id);
    const mergedLogs = existing ? this.mergeLogs(existing.logs, run.logs) : run.logs;
    const merged: Run = { ...run, logs: mergedLogs, logs_base: existing?.logs_base ?? run.logs_base };
    this.runs.set(run.id, merged);
    const runOwner = owner ?? this.ownerByRunId.get(run.id);
    if (runOwner) {
      this.ownerByRunId.set(run.id, runOwner);
      const list = this.runsByOwner.get(runOwner) ?? [];
      if (!list.includes(run.id)) {
        list.push(run.id);
        this.runsByOwner.set(runOwner, list);
      }
    }

    this.persistRun(merged);
    this.enforceCapacity();
    if (merged.status === 'succeeded' || merged.status === 'failed') {
      this.emitter.emit(`done:${merged.id}`, merged);
      this.emitter.removeAllListeners(`done:${merged.id}`);
    }
  }

  patchRun(id: string, patch: Partial<Run>): Run | undefined {
    const current = this.runs.get(id);
    if (!current) return undefined;
    const next: Run = { ...current, ...patch, logs: current.logs, logs_base: current.logs_base };
    this.runs.set(id, next);
    this.persistRun(next);
    return next;
  }

  appendEvent(id: string, event: Run['logs'][number]): Run | undefined {
    const current = this.runs.get(id);
    if (!current) return undefined;
    const nextLogs = [...current.logs, event];
    const next: Run = { ...current, logs: nextLogs };
    this.runs.set(id, next);
    this.persistRun(next);
    return next;
  }

  get(id: string): Run | undefined {
    const inMem = this.runs.get(id);
    if (inMem) return inMem;
    if (!this.persist) return undefined;
    const path = join(process.cwd(), 'runs', `${id}.json`);
    if (!existsSync(path)) return undefined;
    const run = JSON.parse(readFileSync(path, 'utf8')) as Run;
    this.runs.set(id, run);
    return run;
  }

  async waitForCompletion(runId: string, opts: WaitOptions): Promise<Run> {
    const existing = this.get(runId);
    if (existing && (existing.status === 'succeeded' || existing.status === 'failed')) {
      return existing;
    }

    return new Promise<Run>((resolve, reject) => {
      const timeout = setTimeout(() => {
        cleanup();
        reject({ code: 'RUN_SYNC_TIMEOUT', message: 'Synchronous run timeout exceeded', retryable: true, suggested_action: 'retry', at: 'run/sync' });
      }, opts.timeoutMs);

      const onDone = (run: Run) => {
        cleanup();
        resolve(run);
      };

      const onAbort = () => {
        cleanup();
        reject({ code: 'RUN_SYNC_ABORTED', message: 'Synchronous run wait aborted', retryable: true, suggested_action: 'retry', at: 'run/sync' });
      };

      const cleanup = () => {
        clearTimeout(timeout);
        this.emitter.off(`done:${runId}`, onDone);
        opts.signal?.removeEventListener('abort', onAbort);
      };

      this.emitter.on(`done:${runId}`, onDone);
      if (opts.signal) {
        if (opts.signal.aborted) {
          onAbort();
          return;
        }
        opts.signal.addEventListener('abort', onAbort, { once: true });
      }
    });
  }

  putIdempotency(owner: string, key: string, runId: string): void {
    const composite = `${owner}:${key}`;
    this.byIdempotency.set(composite, runId);
    this.idempotencyByRunId.set(runId, composite);
  }

  getByIdempotency(owner: string, key: string): string | undefined {
    return this.byIdempotency.get(`${owner}:${key}`);
  }

  listRuns(options: RunListOptions): { runs: RunListItem[]; next_cursor?: string } {
    const owner = options.owner ?? 'anonymous';
    const ids = [...(this.runsByOwner.get(owner) ?? [])]
      .map((id) => this.runs.get(id))
      .filter((run): run is Run => Boolean(run))
      .sort((a, b) => (b.created_at - a.created_at) || b.id.localeCompare(a.id));

    const cursor = options.cursor ? this.decodeCursor(options.cursor) : undefined;
    const filtered = ids.filter((run) => {
      if (options.status && run.status !== options.status) return false;
      if (!cursor) return true;
      return run.created_at < cursor.createdAt || (run.created_at === cursor.createdAt && run.id < cursor.id);
    });

    const page = filtered.slice(0, options.limit);
    const runs = page.map((run) => ({
      id: run.id,
      created_at: run.created_at,
      status: run.status,
      plan_digest: digestOf(run.plan),
      summary: run.plan.rationale,
      owner
    }));

    const last = page[page.length - 1];
    return {
      runs,
      next_cursor: filtered.length > options.limit && last ? this.encodeCursor(last.created_at, last.id) : undefined
    };
  }

  getCleanupCount(): number {
    return this.cleanupCount;
  }

  private cleanup(): void {
    this.cleanupCount += 1;
    const now = Date.now();
    for (const [id, run] of this.runs) {
      const age = now - run.created_at;
      const isTerminal = run.status === 'succeeded' || run.status === 'failed';
      const ttl = isTerminal ? RUN_TTL_TERMINAL_MS : RUN_TTL_MS;
      if (age > ttl) {
        this.runs.delete(id);
        const owner = this.ownerByRunId.get(id);
        if (owner) {
          const list = (this.runsByOwner.get(owner) ?? []).filter((rid) => rid !== id);
          if (list.length > 0) this.runsByOwner.set(owner, list);
          else this.runsByOwner.delete(owner);
          this.ownerByRunId.delete(id);
        }

        const ikey = this.idempotencyByRunId.get(id);
        if (ikey) {
          this.byIdempotency.delete(ikey);
          this.idempotencyByRunId.delete(id);
        }
      }
    }
  }

  private enforceCapacity(): void {
    const limit = maxRunsInMemory();
    if (this.runs.size <= limit) return;
    const ordered = [...this.runs.values()].sort((a, b) => a.created_at - b.created_at);
    const evictCount = this.runs.size - limit;
    for (const run of ordered.slice(0, evictCount)) {
      this.runs.delete(run.id);
      const owner = this.ownerByRunId.get(run.id);
      if (owner) {
        const list = (this.runsByOwner.get(owner) ?? []).filter((rid) => rid !== run.id);
        if (list.length > 0) this.runsByOwner.set(owner, list);
        else this.runsByOwner.delete(owner);
        this.ownerByRunId.delete(run.id);
      }
      const ikey = this.idempotencyByRunId.get(run.id);
      if (ikey) {
        this.byIdempotency.delete(ikey);
        this.idempotencyByRunId.delete(run.id);
      }
    }
  }

  private encodeCursor(createdAt: number, id: string): string {
    return Buffer.from(`${createdAt}:${id}`, 'utf8').toString('base64url');
  }

  private decodeCursor(cursor: string): { createdAt: number; id: string } | undefined {
    try {
      const decoded = Buffer.from(cursor, 'base64url').toString('utf8');
      const [createdAtRaw, ...idParts] = decoded.split(':');
      const createdAt = Number(createdAtRaw);
      if (!Number.isFinite(createdAt) || idParts.length === 0) return undefined;
      return { createdAt, id: idParts.join(':') };
    } catch {
      return undefined;
    }
  }

  private persistRun(run: Run): void {
    if (!this.persist) return;
    writeFileSync(join(process.cwd(), 'runs', `${run.id}.json`), JSON.stringify(run, null, 2), 'utf8');
  }

  private mergeLogs(a: Run['logs'], b: Run['logs']): Run['logs'] {
    if (a.length === 0) return b;
    if (b.length === 0) return a;
    const seen = new Set<string>();
    const merged: Run['logs'] = [];
    for (const item of [...a, ...b]) {
      const key = JSON.stringify([item.seq, item.ts, item.type, item.run_id, item.task_name, item.data]);
      if (seen.has(key)) continue;
      seen.add(key);
      merged.push(item);
    }
    return merged.sort((x, y) => (x.seq - y.seq) || (x.ts - y.ts));
  }
}
```

### src/services/tools.ts

```typescript
import { setTimeout as delay } from 'node:timers/promises';
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, isAbsolute, join, normalize, relative } from 'node:path';
import { getConfig, getToolAuth } from '../config.js';
import { safeFetch } from '../lib/safe-fetch.js';
import { ToolSpecSchema, type ToolSpec } from '../types.js';

export type ToolContext = {
  runId: string;
  tokenOwner: string;
  signal?: AbortSignal;
  maxArtifactBytes?: number;
  getArtifactsBytes?: () => number;
  tryReserveArtifactsBytes?: (delta: number) => boolean;
  rollbackArtifactsBytes?: (delta: number) => void;
};
export type ToolCallResult = { ok: boolean; output: unknown; tokens_used: number };
export type ToolHandler = (input: any, ctx: ToolContext) => Promise<ToolCallResult>;

type ToolRegisterErrorCode = 'TOOL_NOT_ALLOWED' | 'TOOL_SPEC_INVALID';

export class ToolRegisterError extends Error {
  readonly retryable = false;
  readonly at = 'tools/register';

  constructor(readonly code: ToolRegisterErrorCode, message: string) {
    super(message);
  }
}

const allowedCharRegex = /^[0-9\s+\-*/().]+$/;

const tokenize = (expr: string): string[] => expr.match(/\d+(?:\.\d+)?|[()+\-*/]/g) ?? [];

const evaluateArithmetic = (expression: string): number => {
  const tokens = tokenize(expression);
  if (tokens.length === 0) throw new Error('empty expression');
  const output: string[] = [];
  const ops: string[] = [];
  const prec: Record<string, number> = { '+': 1, '-': 1, '*': 2, '/': 2 };

  for (const tk of tokens) {
    if (/^\d/.test(tk)) {
      output.push(tk);
      continue;
    }
    if (tk in prec) {
      while (ops.length && ops[ops.length - 1] in prec && prec[ops[ops.length - 1]] >= prec[tk]) {
        output.push(ops.pop() as string);
      }
      ops.push(tk);
      continue;
    }
    if (tk === '(') {
      ops.push(tk);
      continue;
    }
    if (tk === ')') {
      while (ops.length && ops[ops.length - 1] !== '(') {
        output.push(ops.pop() as string);
      }
      if (ops.pop() !== '(') throw new Error('mismatched parentheses');
    }
  }

  while (ops.length) {
    const op = ops.pop() as string;
    if (op === '(' || op === ')') throw new Error('mismatched parentheses');
    output.push(op);
  }

  const stack: number[] = [];
  for (const tk of output) {
    if (/^\d/.test(tk)) {
      stack.push(Number(tk));
      continue;
    }
    const b = stack.pop();
    const a = stack.pop();
    if (a === undefined || b === undefined) throw new Error('bad expression');
    if (tk === '+') stack.push(a + b);
    if (tk === '-') stack.push(a - b);
    if (tk === '*') stack.push(a * b);
    if (tk === '/') stack.push(a / b);
  }

  if (stack.length !== 1 || Number.isNaN(stack[0])) throw new Error('invalid result');
  return stack[0];
};

const isPathAllowed = (rawPath: string, baseDir: string): { ok: true; relativePath: string; fullPath: string } | { ok: false } => {
  if (!rawPath || isAbsolute(rawPath) || rawPath.includes('..') || rawPath.includes('\\')) {
    return { ok: false };
  }

  const normalized = normalize(rawPath).replace(/^\/+/, '');
  if (!normalized || normalized === '.' || normalized.startsWith('..') || normalized.includes('\\')) {
    return { ok: false };
  }

  const fullPath = join(baseDir, normalized);
  const rel = relative(baseDir, fullPath);
  if (rel.startsWith('..') || isAbsolute(rel)) {
    return { ok: false };
  }

  return { ok: true, relativePath: normalized, fullPath };
};

export class ToolRegistry {
  private readonly tools = new Map<string, ToolSpec>();
  private readonly handlers = new Map<string, ToolHandler>();
  private version = 1;

  constructor() {
    this.registerBuiltins();
  }

  getVersion(): number {
    return this.version;
  }

  register(specs: ToolSpec[]): { tools_version: number; tools: ToolSpec[] } {
    specs.forEach((spec) => {
      const validated = ToolSpecSchema.parse(spec);
      this.validateSpecSize(validated);
      if (!this.isExternalToolAllowed(validated.name)) {
        throw new ToolRegisterError('TOOL_NOT_ALLOWED', `Tool ${validated.name} is not allowed by server policy`);
      }
      if (validated.callback_url && !this.isCallbackUrlAllowed(validated.callback_url)) {
        throw new ToolRegisterError('TOOL_NOT_ALLOWED', 'Tool callback_url is not allowed by server policy');
      }

      this.tools.set(validated.name, validated);
      if (validated.callback_url) {
        const url = validated.callback_url;
        this.handlers.set(validated.name, async (input, ctx) => {
          const env = getConfig();
          const toolTimeout = AbortSignal.timeout(validated.timeout_ms ?? 10_000);
          const signal = ctx.signal ? AbortSignal.any([ctx.signal, toolTimeout]) : toolTimeout;

          try {
                        const authHeader = validated.auth_ref ? getToolAuth(validated.auth_ref) : undefined;
            const body = JSON.stringify({ input, run_id: ctx.runId, token_owner: ctx.tokenOwner });
            if (Buffer.byteLength(body, 'utf8') > env.MAX_TOOL_CALLBACK_REQUEST_BYTES) {
              return { ok: false, output: { error: 'OUTBOUND_PAYLOAD_REJECTED', retryable: false }, tokens_used: 1 };
            }
            const res = getConfig().TOOL_CALLBACK_ALLOW_LOCAL_TEST
              ? await (async () => {
                  const native = await fetch(url, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json', ...(authHeader ? { Authorization: `Bearer ${authHeader}` } : {}) },
                    body,
                    redirect: 'error',
                    signal
                  });
                  return { status: native.status, headers: native.headers, bodyText: await native.text() };
                })()
              : await safeFetch(url, {
                  method: 'POST',
                  headers: { 'Content-Type': 'application/json', ...(authHeader ? { Authorization: `Bearer ${authHeader}` } : {}) },
                  body,
                  timeoutMs: validated.timeout_ms,
                  maxBytes: env.TOOL_CALLBACK_MAX_BYTES,
                  signal
                });
            if (res.status < 200 || res.status >= 300) return { ok: false, output: { error: `HTTP_${res.status}`, retryable: res.status >= 500 || res.status === 429 }, tokens_used: 0 };
            const contentType = res.headers.get('content-type') ?? '';
            if (!contentType.toLowerCase().includes('application/json')) {
              return { ok: false, output: { error: 'TOOL_HTTP_BAD_CONTENT_TYPE' }, tokens_used: 0 };
            }
            const output = JSON.parse(res.bodyText) as { tokens_used?: number };
            return { ok: true, output, tokens_used: output.tokens_used ?? 30 };
          } catch (error) {
            if (error instanceof Error && (error.name === 'AbortError' || error.name === 'TimeoutError')) {
              return { ok: false, output: { error: 'TOOL_TIMEOUT', retryable: true }, tokens_used: 1 };
            }
            return { ok: false, output: { error: error instanceof Error ? error.message : 'TOOL_HTTP_FAILED' }, tokens_used: 1 };
          }
        });
      } else if (!this.handlers.has(validated.name)) {
        this.handlers.set(validated.name, async (input) => ({ ok: true, output: input, tokens_used: 30 }));
      }
    });
    this.version += 1;
    return { tools_version: this.version, tools: this.list() };
  }

  list(): ToolSpec[] {
    return [...this.tools.values()];
  }

  has(name: string): boolean {
    return this.tools.has(name);
  }

  getSpec(name: string): ToolSpec | undefined {
    return this.tools.get(name);
  }

  isToolAllowed(name: string): boolean {
    return this.tools.has(name);
  }

  setHandler(name: string, handler: ToolHandler): void {
    this.handlers.set(name, handler);
  }

  async call(name: string, input: any, ctx: ToolContext): Promise<ToolCallResult> {
    const handler = this.handlers.get(name);
    const spec = this.tools.get(name);
    if (!handler || !spec) {
      throw new Error(`unknown tool: ${name}`);
    }

    const timeoutController = new AbortController();
    const compositeSignal = ctx.signal ? AbortSignal.any([ctx.signal, timeoutController.signal]) : timeoutController.signal;

    try {
      const timeout = (async () => {
        await delay(spec.timeout_ms, undefined, { signal: timeoutController.signal });
        return { ok: false, output: { error: 'TOOL_TIMEOUT' }, tokens_used: 1 } as ToolCallResult;
      })();

      const call = handler(input, { ...ctx, signal: compositeSignal });
      return await Promise.race([call, timeout]);
    } finally {
      timeoutController.abort();
    }
  }

  private validateSpecSize(spec: ToolSpec): void {
    if (spec.name.length > 64) {
      throw new ToolRegisterError('TOOL_SPEC_INVALID', `Tool name too long: ${spec.name.length} > 64`);
    }
    if (spec.description.length > 512) {
      throw new ToolRegisterError('TOOL_SPEC_INVALID', `Tool description too long: ${spec.description.length} > 512`);
    }
    const schemaLength = JSON.stringify(spec.input_schema).length;
    if (schemaLength > 20_000) {
      throw new ToolRegisterError('TOOL_SPEC_INVALID', `Tool input_schema too large: ${schemaLength} > 20000`);
    }
    if (spec.timeout_ms < 1 || spec.timeout_ms > 120_000) {
      throw new ToolRegisterError('TOOL_SPEC_INVALID', 'Tool timeout_ms out of allowed range');
    }
  }

  private isExternalToolAllowed(name: string): boolean {
    const allowlist = getConfig().TOOL_ALLOWLIST
      .split(',')
      .map((v) => v.trim())
      .filter(Boolean);
    return allowlist.includes(name);
  }

  private isCallbackUrlAllowed(raw: string): boolean {
    try {
      const env = getConfig();
      const url = new URL(raw);
      if (url.username || url.password) return false;
      if (url.protocol !== 'https:' && !(env.ALLOW_INSECURE_HTTP_TOOLS && url.protocol === 'http:')) return false;
      if (getConfig().TOOL_CALLBACK_ALLOW_LOCAL_TEST) return true;
      return env.TOOL_CALLBACK_ALLOWLIST.trim().length > 0;
    } catch {
      return false;
    }
  }

  private registerBuiltins(): void {
    this.tools.set('file_store', {
      name: 'file_store',
      description: 'Store content under ./runs/artifacts for a run id',
      input_schema: { type: 'object', properties: { path: { type: 'string' }, content: { type: 'string' } }, required: ['path', 'content'] },
      timeout_ms: 1000,
      tags: ['builtin', 'io', 'safe']
    });

    this.tools.set('js_eval', {
      name: 'js_eval',
      description: 'Evaluate arithmetic-only expression and return numeric result',
      input_schema: { type: 'object', properties: { expression: { type: 'string' } }, required: ['expression'] },
      timeout_ms: 500,
      tags: ['builtin', 'compute', 'safe']
    });

    this.handlers.set('file_store', async (input, ctx) => {
      const rawPath = String(input.path || 'out.txt');
      const content = String(input.content || '');
      const bytes = Buffer.byteLength(content);
      const baseDir = join(process.cwd(), 'runs', 'artifacts', ctx.runId);
      mkdirSync(baseDir, { recursive: true });

      const allowed = isPathAllowed(rawPath, baseDir);
      if (!allowed.ok) {
        return { ok: false, output: { error: 'PATH_NOT_ALLOWED', attempted_bytes: 0 }, tokens_used: 20 };
      }

      const reserved = ctx.tryReserveArtifactsBytes ? ctx.tryReserveArtifactsBytes(bytes) : true;
      if (!reserved) {
        return { ok: false, output: { error: 'ARTIFACT_LIMIT', attempted_bytes: 0 }, tokens_used: 20 };
      }

      try {
        mkdirSync(dirname(allowed.fullPath), { recursive: true });
        writeFileSync(allowed.fullPath, content, 'utf8');
      } catch (error) {
        ctx.rollbackArtifactsBytes?.(bytes);
        throw error;
      }

      return { ok: true, output: { path: allowed.relativePath, bytes }, tokens_used: 80 };
    });

    this.handlers.set('js_eval', async (input) => {
      const expression = String(input.expression || '0').trim();
      if (expression.length > 200 || !allowedCharRegex.test(expression)) {
        return { ok: false, output: { error: 'EXPRESSION_NOT_ALLOWED' }, tokens_used: 20 };
      }

      try {
        const result = evaluateArithmetic(expression);
        return { ok: true, output: result, tokens_used: 40 };
      } catch {
        return { ok: false, output: { error: 'EXPRESSION_NOT_ALLOWED' }, tokens_used: 20 };
      }
    });
  }
}
```

### src/types.ts

```typescript
import { z } from 'zod';

export const JsonSchemaZod = z.record(z.any());

export const ToolSpecSchema = z.object({
  name: z.string().min(1),
  description: z.string().min(1),
  input_schema: JsonSchemaZod,
  timeout_ms: z.number().int().positive(),
  tags: z.array(z.string()),
  callback_url: z.string().url().optional(),
  auth_ref: z.string().min(1).optional()
});

export const AgentRoleSchema = z.string().min(1);
export const ReasoningLevelSchema = z.enum(['low', 'medium', 'high']);

export const TaskSpecSchema = z.object({
  name: z.string().min(1),
  agent: AgentRoleSchema,
  input: z.union([
    z.string(),
    z.object({
      text: z.string().optional(),
      user_request_ref: z.string().optional(),
      refs: z.array(z.object({ task: z.string().min(1), path: z.string().optional(), as: z.string().optional() })).optional(),
      instructions: z.string().optional(),
      payload: z.any().optional()
    })
  ]),
  depends_on: z.array(z.string()),
  parallel_group: z.string().nullable().optional(),
  tools_allowed: z.array(z.string()),
  model: z.string().min(1),
  reasoning_level: ReasoningLevelSchema,
  max_output_tokens: z.number().int().positive(),
  timeout_ms: z.number().int().positive().optional(),
  system_prompt: z.string().optional(),
  provider_id: z.string().min(1).optional()
});

export const PlanSchema = z.object({
  mode: z.enum(['single', 'multi']),
  rationale: z.string(),
  budget: z.object({
    max_steps: z.number().int().positive(),
    max_tool_calls: z.number().int().nonnegative(),
    max_latency_ms: z.number().int().positive(),
    max_cost_estimate: z.number().nonnegative(),
    max_model_upgrades: z.number().int().nonnegative()
  }),
  invariants: z.array(z.string()),
  success_criteria: z.array(z.string()),
  tasks: z.array(TaskSpecSchema),
  output_contract: z.object({
    type: z.enum(['json', 'text']),
    schema: JsonSchemaZod.optional()
  })
});

export const RunErrorSchema = z.object({
  code: z.string(),
  message: z.string(),
  retryable: z.boolean(),
  suggested_action: z.enum(['retry', 'upgrade', 'downgrade', 'replan']).optional(),
  at: z.string().optional()
});

export const RunStatusSchema = z.enum(['queued', 'running', 'succeeded', 'failed']);

export const TaskResultSchema = z.object({
  payload: z.any().optional(),
  payload_ref: z.string().optional(),
  digest_text: z.string(),
  digest_hash: z.string(),
  digest: z.string().optional(),
  evidence: z.array(z.any()).optional(),
  meta: z.object({
    model: z.string(),
    tier: z.enum(['cheap', 'standard', 'premium']),
    tokens_est: z.number(),
    cost_est: z.number(),
    tool_calls: z.number().int().nonnegative()
  }).optional()
});

export const RunProgressSchema = z.object({
  total_tasks: z.number().int().nonnegative(),
  completed_tasks: z.number().int().nonnegative(),
  running_tasks: z.number().int().nonnegative(),
  queued_tasks: z.number().int().nonnegative()
});

export const RunEventSchema = z.object({
  seq: z.number().int().positive(),
  ts: z.number(),
  type: z.string(),
  run_id: z.string(),
  task_name: z.string().optional(),
  data: z.record(z.any()).optional()
});

export const RunSchema = z.object({
  id: z.string(),
  created_at: z.number(),
  status: RunStatusSchema,
  plan: PlanSchema,
  results_by_task: z.record(TaskResultSchema),
  final_output: z.any().optional(),
  output_digest: z.string().optional(),
  progress: RunProgressSchema,
  logs_base: z.number().int().nonnegative(),
  logs: z.array(RunEventSchema),
  token_owner: z.string().optional(),
  injected_tasks: z.record(z.object({ payload: z.any(), meta: z.any().optional() })).optional(),
  metrics: z.object({
    total_ms: z.number(),
    tasks_ms: z.record(z.number()),
    tool_calls: z.number(),
    retries: z.number(),
    fallback: z.boolean(),
    model_upgrades: z.number(),
    cost_estimate: z.number(),
    cost_estimate_committed: z.number(),
    cost_estimate_failed: z.number(),
    artifacts_bytes: z.number(),
    events_truncated: z.boolean(),
    steps_executed_total: z.number().int().nonnegative(),
    cost_breakdown: z.record(z.object({
      cost_est: z.number(),
      tier: z.string(),
      tool_calls: z.number()
    })).optional()
  }),
  error: RunErrorSchema.optional()
});

export const BudgetLevelSchema = z.enum(['cheap', 'normal', 'thorough']);
export const GoalTypeSchema = z.enum(['answer', 'code', 'analysis', 'tooling']);
export const RiskLevelSchema = z.enum(['low', 'medium', 'high']);
export const ToolPreferenceSchema = z.enum(['avoid', 'allow', 'prefer']);

export const PlanOptionsSchema = z.object({
  budget_level: BudgetLevelSchema.optional(),
  strategy_hint: z.string().min(1).optional(),
  goal_type: GoalTypeSchema.optional(),
  risk_level: RiskLevelSchema.optional(),
  must_verify: z.boolean().optional(),
  tool_preference: ToolPreferenceSchema.optional(),
  latency_hint_ms: z.number().int().positive().optional(),
  max_cost_override: z.number().positive().optional(),
  provider_id: z.string().min(1).optional()
});

export const PlanRequestSchema = z.object({
  user_request: z.string().min(1),
  options: PlanOptionsSchema.optional()
});

export const RunRequestSchema = z.object({
  user_request: z.string().min(1).optional(),
  plan: PlanSchema.optional(),
  idempotency_key: z.string().optional(),
  options: PlanOptionsSchema.extend({
    max_concurrency: z.number().int().positive().max(32).optional(),
    dry_run: z.boolean().optional()
  }).optional()
}).refine((value) => Boolean(value.user_request || value.plan), {
  message: 'either user_request or plan is required',
  path: ['user_request']
});

export type ToolSpec = z.infer<typeof ToolSpecSchema>;
export type TaskSpec = z.infer<typeof TaskSpecSchema>;
export type Plan = z.infer<typeof PlanSchema>;
export type Run = z.infer<typeof RunSchema>;
export type RunError = z.infer<typeof RunErrorSchema>;
export type BudgetLevel = z.infer<typeof BudgetLevelSchema>;
export type RunEvent = z.infer<typeof RunEventSchema>;
export type PlanOptions = z.infer<typeof PlanOptionsSchema>;
```

### tests/engine-behavior.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import { ExecutionEngine } from '../src/services/engine.js';
import { ToolRegistry } from '../src/services/tools.js';
import type { LLMProvider, LLMTaskContext, LLMTaskStepResult } from '../src/providers/llm-provider.js';
import type { Plan, Run, TaskSpec } from '../src/types.js';

const pricing = { maxTierCap: 'premium' as const, tierPricePerToken: { cheap: 0.000001, standard: 0.000003, premium: 0.000008 } };

const buildRun = (id: string, plan: Plan): Run => ({
  id,
  created_at: Date.now(),
  status: 'queued',
  plan,
  results_by_task: {},
  logs_base: 0,
  logs: [],
  progress: { total_tasks: plan.tasks.length, completed_tasks: 0, running_tasks: 0, queued_tasks: plan.tasks.length },
  metrics: {
    total_ms: 0,
    tasks_ms: {},
    tool_calls: 0,
    retries: 0,
    fallback: false,
    model_upgrades: 0,
    cost_estimate: 0,
    cost_estimate_committed: 0,
    cost_estimate_failed: 0,
    artifacts_bytes: 0,
    events_truncated: false,
    steps_executed_total: 0
  }
});

const singleTaskPlan = (task: TaskSpec): Plan => ({
  mode: 'single',
  rationale: 'single task',
  budget: { max_steps: 3, max_tool_calls: 5, max_latency_ms: 5000, max_cost_estimate: 5, max_model_upgrades: 0 },
  invariants: [],
  success_criteria: [],
  output_contract: { type: 'json' },
  tasks: [{ ...task, depends_on: [] }]
});

class CaptureProvider implements LLMProvider {
  readonly id = 'capture';
  public systemContent = '';

  async step(_task: TaskSpec, context: LLMTaskContext): Promise<LLMTaskStepResult> {
    this.systemContent = context.messages[0]?.content ?? '';
    return { type: 'final', payload: { ok: true } };
  }
}

class RetryProvider implements LLMProvider {
  readonly id = 'retry';

  async step(): Promise<LLMTaskStepResult> {
    throw { code: 'TEMP_FAIL', message: 'temporary failure', retryable: true, suggested_action: 'retry', at: 'provider' };
  }
}

describe('engine behavior', () => {
  it('uses task.system_prompt as the system message', async () => {
    const provider = new CaptureProvider();
    const task: TaskSpec = {
      name: 'single_executor',
      agent: 'executor',
      input: 'hello',
      depends_on: [],
      tools_allowed: [],
      model: 'gpt-lite',
      reasoning_level: 'low',
      max_output_tokens: 64,
      system_prompt: 'System prompt override'
    };

    const run = await new ExecutionEngine(new ToolRegistry(), provider).executeRun(buildRun('run-system-prompt', singleTaskPlan(task)), { tokenOwner: 'owner', pricing });
    expect(run.status).toBe('succeeded');
    expect(provider.systemContent).toBe('System prompt override');
  });

  it('uses exponential retry backoff delays', async () => {
    const provider = new RetryProvider();
    const task: TaskSpec = {
      name: 'single_executor',
      agent: 'executor',
      input: 'hello',
      depends_on: [],
      tools_allowed: [],
      model: 'gpt-lite',
      reasoning_level: 'low',
      max_output_tokens: 64
    };

    const started = Date.now();
    const run = await new ExecutionEngine(new ToolRegistry(), provider).executeRun(buildRun('run-retry-backoff', singleTaskPlan(task)), { tokenOwner: 'owner', pricing });
    const elapsed = Date.now() - started;

    expect(run.status).toBe('failed');
    expect(run.metrics.retries).toBeGreaterThanOrEqual(3);
    expect(elapsed).toBeGreaterThanOrEqual(55);
  });
});
```

### tests/engine-budget.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import type { Plan, Run } from '../src/types.js';
import { ExecutionEngine } from '../src/services/engine.js';
import { ToolRegistry } from '../src/services/tools.js';

const baseRun = (plan: Plan): Run => ({
  id: 'run-budget',
  created_at: Date.now(),
  status: 'queued',
  plan,
  results_by_task: {},
  logs_base: 0,
  logs: [],
  progress: { total_tasks: plan.tasks.length, completed_tasks: 0, running_tasks: 0, queued_tasks: plan.tasks.length },
  metrics: {
    total_ms: 0,
    tasks_ms: {},
    tool_calls: 0,
    retries: 0,
    fallback: false,
    model_upgrades: 0,
    cost_estimate: 0,
    cost_estimate_committed: 0,
    cost_estimate_failed: 0,
    artifacts_bytes: 0,
    events_truncated: false,
    steps_executed_total: 0
  }
});

describe('engine step budget durability', () => {
  it('does not bypass max_steps via fallback reset', async () => {
    const plan: Plan = {
      mode: 'multi',
      rationale: 'force fallback with strict steps',
      budget: { max_steps: 1, max_tool_calls: 10, max_latency_ms: 10000, max_cost_estimate: 1, max_model_upgrades: 1 },
      invariants: [],
      success_criteria: [],
      output_contract: { type: 'json' },
      tasks: [
        { name: 'triage', agent: 'triage', input: 'a', depends_on: [], tools_allowed: [], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 10 },
        { name: 'planner', agent: 'planner', input: 'b', depends_on: ['triage'], tools_allowed: [], model: 'gpt-standard', reasoning_level: 'low', max_output_tokens: 10 },
        { name: 'executor_a', agent: 'executor', input: 'c', depends_on: ['planner'], tools_allowed: [], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 10 },
        { name: 'executor_b', agent: 'executor', input: 'd', depends_on: ['planner'], tools_allowed: [], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 10 },
        { name: 'verifier', agent: 'verifier', input: 'e', depends_on: ['executor_a', 'executor_b'], tools_allowed: [], model: 'gpt-premium', reasoning_level: 'high', max_output_tokens: 10 }
      ]
    };

    const engine = new ExecutionEngine(new ToolRegistry());
    const run = await engine.executeRun(baseRun(plan), {
      tokenOwner: 'owner',
      pricing: { maxTierCap: 'premium', tierPricePerToken: { cheap: 0.000001, standard: 0.000003, premium: 0.000008 } }
    });

    expect(run.status).toBe('failed');
    expect(run.error?.code).toBe('BUDGET_STEPS');
    expect(run.metrics.steps_executed_total).toBe(1);
    expect(run.metrics.fallback).toBe(true);
  });
});
```

### tests/engine-concurrency.test.ts

```typescript
import { existsSync } from 'node:fs';
import { rm } from 'node:fs/promises';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { sleep } from '../src/lib/utils.js';
import { ExecutionEngine } from '../src/services/engine.js';
import { ToolRegistry } from '../src/services/tools.js';
import type { LLMProvider } from '../src/providers/llm-provider.js';
import type { Plan, Run, TaskSpec } from '../src/types.js';

const pricing = { maxTierCap: 'premium' as const, tierPricePerToken: { cheap: 0.000001, standard: 0.000003, premium: 0.000008 } };

const baseRun = (id: string, plan: Plan): Run => ({
  id,
  created_at: Date.now(),
  status: 'queued',
  plan,
  results_by_task: {},
  logs_base: 0,
  logs: [],
  progress: { total_tasks: plan.tasks.length, completed_tasks: 0, running_tasks: 0, queued_tasks: plan.tasks.length },
  metrics: {
    total_ms: 0,
    tasks_ms: {},
    tool_calls: 0,
    retries: 0,
    fallback: false,
    model_upgrades: 0,
    cost_estimate: 0,
    cost_estimate_committed: 0,
    cost_estimate_failed: 0,
    artifacts_bytes: 0,
    events_truncated: false,
    steps_executed_total: 0
  }
});

describe('engine structured concurrency', () => {
  it('aborts in-flight sibling work and prevents late file_store side effects after failure', async () => {
    const runId = 'run-structured-concurrency';
    await rm(join(process.cwd(), 'runs', 'artifacts', runId), { recursive: true, force: true });

    const provider: LLMProvider = {
      id: 'test-provider',
      async step(task: TaskSpec, context) {
        if (task.name === 'fail_now') {
          const error = new Error('fail now') as Error & { code: string; retryable: boolean; at: string };
          error.code = 'INTERNAL';
          error.retryable = false;
          error.at = task.name;
          throw error;
        }
        if (task.name === 'write_late') {
          await sleep(200, context.signal);
        }
        return {
          type: 'final',
          payload: {
            task: task.name,
            agent: task.agent,
            input: task.input,
            dependency_digests: context.dependencyDigests,
            verified: true,
            owner: context.tokenOwner
          }
        };
      }
    };

    const tools = new ToolRegistry();
    const engine = new ExecutionEngine(tools, provider);
    const plan: Plan = {
      mode: 'multi',
      rationale: 'parallel failure test',
      budget: { max_steps: 4, max_tool_calls: 5, max_latency_ms: 5000, max_cost_estimate: 10, max_model_upgrades: 1 },
      invariants: [],
      success_criteria: [],
      output_contract: { type: 'json' },
      tasks: [
        { name: 'fail_now', agent: 'executor', input: 'tool compute', depends_on: [], tools_allowed: [], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 32 },
        { name: 'write_late', agent: 'executor', input: 'tool slow_ms_200 store', depends_on: [], tools_allowed: ['file_store'], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 32 }
      ]
    };

    let unhandled = 0;
    const onUnhandled = () => {
      unhandled += 1;
    };
    process.on('unhandledRejection', onUnhandled);

    try {
      const run = await engine.executeRun(baseRun(runId, plan), { tokenOwner: 'owner', pricing, maxConcurrency: 2 });
      expect(['failed', 'succeeded']).toContain(run.status);
      expect(run.metrics.fallback).toBe(true);
      await sleep(50);
      expect(unhandled).toBe(0);
      const expectedPath = join(process.cwd(), 'runs', 'artifacts', runId, 'write_late.txt');
      expect(existsSync(expectedPath)).toBe(false);
    } finally {
      process.off('unhandledRejection', onUnhandled);
      await rm(join(process.cwd(), 'runs', 'artifacts', runId), { recursive: true, force: true });
    }
  });
});
```

### tests/engine-drain.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import { ExecutionEngine } from '../src/services/engine.js';
import { ToolRegistry } from '../src/services/tools.js';
import type { Plan, Run } from '../src/types.js';

const buildRun = (plan: Plan): Run => ({
  id: 'run-drain',
  created_at: Date.now(),
  status: 'queued',
  plan,
  results_by_task: {},
  logs_base: 0,
  logs: [],
  progress: { total_tasks: plan.tasks.length, completed_tasks: 0, running_tasks: 0, queued_tasks: plan.tasks.length },
  metrics: {
    total_ms: 0,
    tasks_ms: {},
    tool_calls: 0,
    retries: 0,
    fallback: false,
    model_upgrades: 0,
    cost_estimate: 0,
    cost_estimate_committed: 0,
    cost_estimate_failed: 0,
    artifacts_bytes: 0,
    events_truncated: false,
    steps_executed_total: 0
  }
});

describe('engine in-flight drain on budget violation', () => {
  it('drains in-flight tasks without unhandled rejections', async () => {
    const plan: Plan = {
      mode: 'multi',
      rationale: 'drain regression',
      budget: { max_steps: 5, max_tool_calls: 0, max_latency_ms: 3000, max_cost_estimate: 10, max_model_upgrades: 1 },
      invariants: [],
      success_criteria: [],
      output_contract: { type: 'json' },
      tasks: [
        {
          name: 'executor_a',
          agent: 'executor',
          input: 'needs_tool:js_eval',
          depends_on: [],
          tools_allowed: ['js_eval'],
          model: 'gpt-lite',
          reasoning_level: 'low',
          max_output_tokens: 32
        },
        {
          name: 'executor_b',
          agent: 'executor',
          input: 'slow_ms_800 compute',
          depends_on: [],
          tools_allowed: [],
          model: 'gpt-lite',
          reasoning_level: 'low',
          max_output_tokens: 32
        }
      ]
    };

    const engine = new ExecutionEngine(new ToolRegistry());
    const pricing = { maxTierCap: 'premium' as const, tierPricePerToken: { cheap: 0.000001, standard: 0.000003, premium: 0.000008 } };

    let unhandled = 0;
    const onUnhandled = () => {
      unhandled += 1;
    };
    process.on('unhandledRejection', onUnhandled);

    try {
      const run = await engine.executeRun(buildRun(plan), { tokenOwner: 'owner', pricing, maxConcurrency: 2 });
      await new Promise<void>((resolve) => setImmediate(resolve));
      expect(unhandled).toBe(0);
      expect(run.status).toBe('failed');
      expect(run.error?.code).toBe('BUDGET_TOOL_CALLS');
    } finally {
      process.off('unhandledRejection', onUnhandled);
    }
  });
});
```

### tests/gateway-provider.test.ts

```typescript
import { describe, expect, it, vi } from 'vitest';

vi.mock('../src/security/outbound-policy.js', () => ({
  checkOutboundUrl: async () => undefined
}));

describe('GatewayLLMProvider', () => {
  it('validates adapter schema and returns tool calls', async () => {
    process.env.GATEWAY_URL = 'https://api.example.com';
    process.env.OUTBOUND_ALLOW_ALL = '1';
    process.env.OUTBOUND_HOST_ALLOWLIST = 'api.example.com';
    process.env.OUTBOUND_ALLOWLIST = 'api.example.com';

    const { GatewayLLMProvider } = await import('../src/providers/gateway.js');
    const provider = new GatewayLLMProvider();
    const original = global.fetch;
    global.fetch = (async () => new Response(JSON.stringify({
      request_id: 'r1:t1:a1:s1',
      output_text: 'done',
      tool_calls: [{ call_id: 'c1', name: 'js_eval', arguments: { expression: '1+1' } }],
      usage: { input_tokens: 1, output_tokens: 2 },
      model: 'gw-model'
    }), { status: 200, headers: { 'content-type': 'application/json' } })) as typeof fetch;

    try {
      const res = await provider.executeRound({
        run_id: 'r1',
        runId: 'r1',
        task: { name: 't1', agent: 'executor', input: 'x', depends_on: [], tools_allowed: ['js_eval'], model: 'm', reasoning_level: 'low', max_output_tokens: 10 },
        taskName: 't1',
        step: 1,
        attempt: 1,
        requestId: 'r1:t1:a1:s1',
        tier: 'cheap',
        tokenOwner: 'o1',
        dependencyDigests: [],
        messages: [{ role: 'user', content: 'x' }],
        tools: [{ name: 'js_eval', description: 'd', input_schema: { type: 'object' }, timeout_ms: 1000, tags: [] }]
      });
      expect(res.model).toBe('gw-model');
      expect(res.tool_calls?.[0].name).toBe('js_eval');
    } finally {
      global.fetch = original;
      delete process.env.GATEWAY_URL;
      delete process.env.OUTBOUND_ALLOW_ALL;
      delete process.env.OUTBOUND_HOST_ALLOWLIST;
      delete process.env.OUTBOUND_ALLOWLIST;
    }
  });
});
```

### tests/no-non-english.test.ts

```typescript
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const cjkRegex = /[\u3400-\u9FFF]/;
const repoRoot = join(dirname(fileURLToPath(import.meta.url)), '..');

const walkFiles = (path: string): string[] => {
  const entries = readdirSync(path);
  const files: string[] = [];

  for (const entry of entries) {
    const full = join(path, entry);
    const st = statSync(full);
    if (st.isDirectory()) {
      files.push(...walkFiles(full));
    } else {
      files.push(full);
    }
  }

  return files;
};

describe('repository language policy', () => {
  it('contains no CJK characters in README.md, src, and tests', () => {
    const files = [
      join(repoRoot, 'README.md'),
      ...walkFiles(join(repoRoot, 'src')),
      ...walkFiles(join(repoRoot, 'tests'))
    ];

    const offenders: string[] = [];
    for (const file of files) {
      const content = readFileSync(file, 'utf8');
      if (cjkRegex.test(content)) offenders.push(file);
    }

    expect(offenders, `CJK characters found in: ${offenders.join(', ')}`).toEqual([]);
  });
});
```

### tests/orchestrator.test.ts

```typescript
import type { AddressInfo } from 'node:net';
import { afterAll, describe, expect, it } from 'vitest';
import { createApp } from '../src/app.js';
import { OrchestratorService } from '../src/services/orchestrator.js';
import { RunStore } from '../src/services/run-store.js';
import type { Run } from '../src/types.js';

afterAll(() => {
  delete process.env.ENABLE_TOOL_REGISTER;
  delete process.env.TOOL_ALLOWLIST;
  delete process.env.TOKENOWNER_MAX_RUNNING;
  delete process.env.TOKENOWNER_MAX_PER_MINUTE;
  delete process.env.MAX_EVENTS_PER_RUN;
});

const withServer = async <T>(orchestrator: OrchestratorService, fn: (baseUrl: string) => Promise<T>): Promise<T> => {
  const app = createApp(orchestrator);
  const server = app.listen(0);
  const port = (server.address() as AddressInfo).port;
  try {
    return await fn(`http://127.0.0.1:${port}`);
  } finally {
    await new Promise<void>((resolve) => server.close(() => resolve()));
  }
};

const jsonRequest = async (url: string, init?: RequestInit): Promise<{ status: number; body: any }> => {
  const res = await fetch(url, {
    ...init,
    headers: { 'content-type': 'application/json', ...(init?.headers ?? {}) }
  });
  return { status: res.status, body: await res.json() };
};

const waitForRun = async (orchestrator: OrchestratorService, id: string, timeoutMs = 6000): Promise<Run> => {
  const started = Date.now();
  while (Date.now() - started < timeoutMs) {
    const run = orchestrator.getRun(id);
    if (run && (run.status === 'succeeded' || run.status === 'failed')) return run;
    await new Promise((r) => setTimeout(r, 25));
  }
  throw new Error(`timeout waiting for ${id}`);
};

describe('strategy and planning behavior', () => {
  it('supports default strategy and safe_minimal_v2 differences', async () => {
    await withServer(new OrchestratorService(new RunStore()), async (base) => {
      const input = 'Return a concise answer about two plus two';
      const defaultPlan = await jsonRequest(`${base}/v1/plan`, { method: 'POST', body: JSON.stringify({ user_request: input }) });
      const safePlan = await jsonRequest(`${base}/v1/plan`, { method: 'POST', body: JSON.stringify({ user_request: input, options: { strategy_hint: 'safe_minimal_v2' } }) });
      expect(defaultPlan.status).toBe(200);
      expect(safePlan.status).toBe(200);
      expect(safePlan.body.mode).toBe('single');
    });
  });

  it('supports /v1/plan/generate convenience endpoint', async () => {
    await withServer(new OrchestratorService(new RunStore()), async (base) => {
      const generated = await jsonRequest(`${base}/v1/plan/generate`, { method: 'POST', body: JSON.stringify({ user_request: 'compute answer' }) });
      expect(generated.status).toBe(200);
      expect(Array.isArray(generated.body.tasks)).toBe(true);
    });
  });



  it('planner multi mode creates distinct executor stream goals', async () => {
    await withServer(new OrchestratorService(new RunStore()), async (base) => {
      const planned = await jsonRequest(`${base}/v1/plan`, { method: 'POST', body: JSON.stringify({ user_request: 'compute and verify with tools and analysis also compare alternatives' }) });
      expect(planned.status).toBe(200);
      if (planned.body.mode === 'multi') {
        const a = planned.body.tasks.find((t: { name: string }) => t.name === 'executor_a');
        const b = planned.body.tasks.find((t: { name: string }) => t.name === 'executor_b');
        expect(a.input).not.toBe(b.input);
        expect(String(a.input)).toContain('direct solution path');
        expect(String(b.input)).toContain('alternative strategy');
      }
    });
  });

  it('returns STRATEGY_NOT_FOUND and does not leak running counters', async () => {
    process.env.TOKENOWNER_MAX_RUNNING = '1';
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const bad = await jsonRequest(`${base}/v1/run`, {
        method: 'POST',
        headers: { 'X-Run-Token': 'owner-x' },
        body: JSON.stringify({ user_request: 'x', options: { strategy_hint: 'missing' } })
      });
      expect(bad.status).toBe(400);
      expect(bad.body.code).toBe('STRATEGY_NOT_FOUND');

      const ok = await jsonRequest(`${base}/v1/run`, {
        method: 'POST',
        headers: { 'X-Run-Token': 'owner-x' },
        body: JSON.stringify({ user_request: 'slow_ms_100 compute' })
      });
      expect(ok.status).toBe(202);
    });
  });


  it('applies must_verify and tool_preference avoid options deterministically', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const plan = await jsonRequest(`${base}/v1/plan`, {
        method: 'POST',
        body: JSON.stringify({ user_request: 'compute and verify with tools', options: { must_verify: true, tool_preference: 'avoid' } })
      });
      expect(plan.status).toBe(200);
      expect(plan.body.tasks.some((t: { agent: string }) => t.agent === 'verifier')).toBe(true);
      expect(plan.body.tasks.every((t: { tools_allowed: string[] }) => t.tools_allowed.length === 0)).toBe(true);
    });
  });

  it('invalid plan returns PLAN_INVALID and does not leak running limit counters', async () => {
    process.env.TOKENOWNER_MAX_RUNNING = '1';
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const invalidPlan = {
        mode: 'single', rationale: 'bad', budget: { max_steps: 1, max_tool_calls: 1, max_latency_ms: 1000, max_cost_estimate: 1, max_model_upgrades: 0 },
        invariants: [], success_criteria: [],
        tasks: [{ name: 't1', agent: 'executor', input: 'x', depends_on: ['missing'], tools_allowed: [], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 10 }],
        output_contract: { type: 'json' }
      };
      const bad = await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-y' }, body: JSON.stringify({ plan: invalidPlan }) });
      expect(bad.status).toBe(400);
      expect(bad.body.code).toBe('PLAN_INVALID');

      const ok = await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-y' }, body: JSON.stringify({ user_request: 'slow_ms_100 compute' }) });
      expect(ok.status).toBe(202);
    });
  });
});

describe('tools and capabilities', () => {
  it('rejects safe-tag bypass and accepts allowlisted tool; capabilities version increments', async () => {
    process.env.ENABLE_TOOL_REGISTER = '1';
    process.env.TOOL_ALLOWLIST = 'allowed_tool,inc_tool';
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const reject = await jsonRequest(`${base}/v1/tools/register`, { method: 'POST', body: JSON.stringify({ tools: [{ name: 'fake_safe', description: 'x', input_schema: { type: 'object' }, timeout_ms: 100, tags: ['safe'] }] }) });
      expect(reject.status).toBe(403);
      expect(reject.body.code).toBe('TOOL_NOT_ALLOWED');

      const capBefore = await jsonRequest(`${base}/v1/capabilities`);
      const accept = await jsonRequest(`${base}/v1/tools/register`, { method: 'POST', body: JSON.stringify({ tools: [{ name: 'allowed_tool', description: 'x', input_schema: { type: 'object' }, timeout_ms: 100, tags: [] }] }) });
      expect(accept.status).toBe(200);

      await jsonRequest(`${base}/v1/tools/register`, { method: 'POST', body: JSON.stringify({ tools: [{ name: 'inc_tool', description: 'x', input_schema: { type: 'object' }, timeout_ms: 100, tags: [] }] }) });
      const capAfter = await jsonRequest(`${base}/v1/capabilities`);
      expect(capAfter.body.tool_registration.tools_version).toBeGreaterThan(capBefore.body.tool_registration.tools_version);
      expect(Array.isArray(capAfter.body.providers)).toBe(true);
      expect(capAfter.body.providers.some((p: { id: string }) => p.id === 'mock')).toBe(true);
      expect(capAfter.body.default_provider_id).toBeTruthy();
      expect(capAfter.body.llm_providers).toBeTruthy();
      expect(Array.isArray(capAfter.body.llm_providers.providers)).toBe(true);
      expect(capAfter.body.llm_providers.env.gateway_url_env).toBe('GATEWAY_URL');
    });
  });
});

describe('idempotency, cancellation, and events', () => {

  it('supports dry_run without creating a stored run', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const dry = await jsonRequest(`${base}/v1/run`, {
        method: 'POST',
        body: JSON.stringify({ user_request: 'compute quickly', options: { dry_run: true } })
      });
      expect(dry.status).toBe(200);
      expect(dry.body.dry_run).toBe(true);
      expect(dry.body.ok).toBe(true);
      expect(dry.body.run_id).toBeUndefined();
      expect(typeof dry.body.task_count).toBe('number');
    });
  });
  it('scopes idempotency by tokenOwner', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const body = { user_request: 'compute', idempotency_key: 'same-key' };
      const a = await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-a' }, body: JSON.stringify(body) });
      const b = await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-b' }, body: JSON.stringify(body) });
      expect(a.status).toBe(202);
      expect(b.status).toBe(202);
      expect(a.body.run_id).not.toBe(b.body.run_id);
    });
  });

  it('cancels run immediately and preserves RUN_CANCELLED terminal state', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const created = await jsonRequest(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'slow_ms_800 compute' }) });
      expect(created.status).toBe(202);
      const cancelled = await jsonRequest(`${base}/v1/run/${created.body.run_id}/cancel`, { method: 'POST' });
      expect(cancelled.status).toBe(200);
      const run = await waitForRun(orchestrator, created.body.run_id);
      expect(run.status).toBe('failed');
      expect(run.error?.code).toBe('RUN_CANCELLED');
      expect(run.logs.some((e: { type: string }) => e.type === 'run_cancel_requested')).toBe(true);
    });
  });

  it('returns global cursor with truncation semantics', async () => {
    process.env.MAX_EVENTS_PER_RUN = '5';
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const created = await jsonRequest(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'compute and verify with tool and analysis' }) });
      const run = await waitForRun(orchestrator, created.body.run_id);

      const events = await jsonRequest(`${base}/v1/run/${run.id}/events?after=0`);
      expect(events.status).toBe(200);
      expect(typeof events.body.base).toBe('number');
      expect(typeof events.body.next).toBe('number');
      if (run.logs_base > 0) {
        expect(events.body.truncated).toBe(true);
        expect(events.body.base).toBe(run.logs_base);
      }
    });
  });

  it('returns consolidated run report from in-memory store', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const created = await jsonRequest(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'needs_tool:js_eval', options: { strategy_hint: 'safe_minimal_v2' } }) });
      expect(created.status).toBe(202);
      const run = await waitForRun(orchestrator, created.body.run_id);

      const report = await jsonRequest(`${base}/v1/run/${run.id}/report`);
      expect(report.status).toBe(200);
      expect(report.body.run_id).toBe(run.id);
      expect(report.body.plan_summary.mode).toBe(run.plan.mode);
      expect(Array.isArray(report.body.plan_summary.tasks)).toBe(true);
      expect(report.body.events.base).toBe(run.logs_base);
      expect(Array.isArray(report.body.events.items)).toBe(true);
      expect(typeof report.body.metrics.tool_calls).toBe('number');
    });
  });

  it('returns replay payload consistent with event stream', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const created = await jsonRequest(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'compute for replay' }) });
      const run = await waitForRun(orchestrator, created.body.run_id);
      const replay = await jsonRequest(`${base}/v1/run/${run.id}/replay`);
      expect(replay.status).toBe(200);
      expect(replay.body.plan_digest).toBeTruthy();
      expect(Array.isArray(replay.body.events)).toBe(true);
      const events = await jsonRequest(`${base}/v1/run/${run.id}/events?after=0`);
      expect(replay.body.events.length).toBe(events.body.events.length);
    });
  });

});


describe('auth and run listing', () => {
  it('enforces optional run-token auth when enabled', async () => {
    process.env.REQUIRE_RUN_TOKEN = '1';
    process.env.RUN_TOKENS = 'a,b';
    const orchestrator = new OrchestratorService(new RunStore());

    await withServer(orchestrator, async (base) => {
      const missing = await jsonRequest(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'compute' }) });
      expect(missing.status).toBe(401);
      expect(missing.body.code).toBe('AUTH_INVALID_TOKEN');

      const invalid = await jsonRequest(`${base}/v1/plan`, { method: 'POST', headers: { 'X-Run-Token': 'z' }, body: JSON.stringify({ user_request: 'compute' }) });
      expect(invalid.status).toBe(401);

      const valid = await jsonRequest(`${base}/v1/plan`, { method: 'POST', headers: { 'X-Run-Token': 'a' }, body: JSON.stringify({ user_request: 'compute' }) });
      expect(valid.status).toBe(200);
    });

    delete process.env.REQUIRE_RUN_TOKEN;
    delete process.env.RUN_TOKENS;
  });

  it('lists runs by owner with pagination endpoint', async () => {
    process.env.REQUIRE_RUN_TOKEN = '1';
    process.env.RUN_TOKENS = 'owner-a,owner-b';
    const orchestrator = new OrchestratorService(new RunStore());

    await withServer(orchestrator, async (base) => {
      await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-a' }, body: JSON.stringify({ user_request: 'compute one' }) });
      await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-a' }, body: JSON.stringify({ user_request: 'compute two' }) });
      await jsonRequest(`${base}/v1/run`, { method: 'POST', headers: { 'X-Run-Token': 'owner-b' }, body: JSON.stringify({ user_request: 'compute three' }) });

      await new Promise((r) => setTimeout(r, 60));

      const listA = await jsonRequest(`${base}/v1/runs?limit=1`, { headers: { 'X-Run-Token': 'owner-a' } });
      expect(listA.status).toBe(200);
      expect(Array.isArray(listA.body.runs)).toBe(true);
      expect(listA.body.runs.length).toBe(1);
      expect(listA.body.runs[0].owner).toBe('owner-a');
      expect(typeof listA.body.next_cursor === 'string' || typeof listA.body.next_cursor === 'undefined').toBe(true);

      const listB = await jsonRequest(`${base}/v1/runs`, { headers: { 'X-Run-Token': 'owner-b' } });
      expect(listB.status).toBe(200);
      expect(listB.body.runs.every((r: { owner: string }) => r.owner === 'owner-b')).toBe(true);
    });

    delete process.env.REQUIRE_RUN_TOKEN;
    delete process.env.RUN_TOKENS;
  });

  it('streams heartbeat comments for idle SSE stream intervals', async () => {
    process.env.SSE_HEARTBEAT_MS = '50';
    const orchestrator = new OrchestratorService(new RunStore());

    await withServer(orchestrator, async (base) => {
      const created = await jsonRequest(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'slow_ms_300 compute' }) });
      expect(created.status).toBe(202);

      const res = await fetch(`${base}/v1/run/${created.body.run_id}/stream`);
      expect(res.status).toBe(200);
      const reader = res.body?.getReader();
      expect(reader).toBeTruthy();
      let collected = '';
      const started = Date.now();
      while (Date.now() - started < 1000 && !collected.includes(': ping')) {
        const chunk = await reader!.read();
        if (chunk.done) break;
        collected += new TextDecoder().decode(chunk.value);
      }
      expect(collected.includes(': ping')).toBe(true);
      reader?.cancel();
    });

    delete process.env.SSE_HEARTBEAT_MS;
  });


  it('returns provider adapter schema endpoint payload', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const res = await jsonRequest(`${base}/v1/provider-adapter/schema`);
      expect(res.status).toBe(200);
      expect(res.body.schema_version).toBe('v1');
      expect(res.body.request_schema).toBeTruthy();
      expect(res.body.response_schema).toBeTruthy();
      expect(res.body.endpoints.gateway_step_path).toBeTruthy();
      expect(res.body.examples?.request?.request_id).toBeTruthy();
      expect(res.body.examples?.response?.request_id).toBeTruthy();
    });
  });

  it('returns /v1/errors catalog', async () => {
    const orchestrator = new OrchestratorService(new RunStore());
    await withServer(orchestrator, async (base) => {
      const errors = await jsonRequest(`${base}/v1/errors`);
      expect(errors.status).toBe(200);
      expect(Array.isArray(errors.body.errors)).toBe(true);
      expect(errors.body.errors.some((e: { code: string }) => e.code === 'DAG_DEADLOCK')).toBe(true);
    });
  });
});
```

### tests/plan-validator.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import type { Plan } from '../src/types.js';
import { validatePlan } from '../src/services/plan-validator.js';
import { ToolRegistry } from '../src/services/tools.js';

const basePlan = (): Plan => ({
  mode: 'single',
  rationale: 'base',
  budget: { max_steps: 5, max_tool_calls: 5, max_latency_ms: 5000, max_cost_estimate: 1, max_model_upgrades: 1 },
  invariants: [],
  success_criteria: [],
  output_contract: { type: 'json' },
  tasks: [
    {
      name: 'single_executor',
      agent: 'executor',
      input: 'compute',
      depends_on: [],
      tools_allowed: ['js_eval'],
      model: 'gpt-lite',
      reasoning_level: 'low',
      max_output_tokens: 30
    }
  ]
});

describe('validatePlan', () => {
  it('rejects cycles deterministically', () => {
    const plan = basePlan();
    plan.mode = 'multi';
    plan.tasks = [
      { ...plan.tasks[0], name: 'a', depends_on: ['b'] },
      { ...plan.tasks[0], name: 'b', depends_on: ['a'] }
    ];

    expect(() => validatePlan(plan, new ToolRegistry())).toThrow('Cycle detected');
  });

  it('rejects unknown tools', () => {
    const plan = basePlan();
    plan.tasks[0].tools_allowed = ['unknown_tool'];
    expect(() => validatePlan(plan, new ToolRegistry())).toThrow('unknown tool');
  });

  it('rejects invalid output contract schema', () => {
    const plan = basePlan();
    plan.output_contract = {
      type: 'json',
      schema: {
        type: 'object',
        properties: { name: { type: 'string' } },
        required: 'name'
      } as unknown as Record<string, unknown>
    };

    expect(() => validatePlan(plan, new ToolRegistry())).toThrow('Invalid output_contract JSON Schema');
  });

});
```

### tests/run-store.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import { RunStore } from '../src/services/run-store.js';
import type { Plan, Run } from '../src/types.js';

const plan: Plan = {
  mode: 'single',
  rationale: 'test',
  budget: { max_steps: 1, max_tool_calls: 1, max_latency_ms: 1000, max_cost_estimate: 1, max_model_upgrades: 0 },
  invariants: [],
  success_criteria: [],
  tasks: [{ name: 'single_executor', agent: 'executor', input: 'x', depends_on: [], tools_allowed: [], model: 'gpt-lite', reasoning_level: 'low', max_output_tokens: 10, timeout_ms: 1000 }],
  output_contract: { type: 'json' }
};

const run = (id: string, createdAt: number, status: Run['status']): Run => ({
  id,
  created_at: createdAt,
  status,
  plan,
  results_by_task: {},
  progress: { total_tasks: 1, completed_tasks: 0, running_tasks: 0, queued_tasks: 1 },
  logs_base: 0,
  logs: [],
  metrics: {
    total_ms: 0,
    tasks_ms: {},
    tool_calls: 0,
    retries: 0,
    fallback: false,
    model_upgrades: 0,
    cost_estimate: 0,
    cost_estimate_committed: 0,
    cost_estimate_failed: 0,
    artifacts_bytes: 0,
    events_truncated: false,
    steps_executed_total: 0
  }
});

describe('RunStore TTL and completion wait', () => {
  it('evicts expired runs and idempotency mappings', async () => {
    const store = new RunStore(false);
    const old = run('old-run', Date.now() - 2 * 60 * 60 * 1000, 'failed');
    store.set(old);
    store.putIdempotency('owner', 'key', old.id);
    (store as unknown as { cleanup: () => void }).cleanup();

    expect(store.get(old.id)).toBeUndefined();
    expect(store.getByIdempotency('owner', 'key')).toBeUndefined();
  });



  it('getByIdempotency does not trigger cleanup traversal', () => {
    const store = new RunStore(false);
    store.putIdempotency('owner', 'key', 'run-x');
    const before = store.getCleanupCount();
    for (let i = 0; i < 100; i += 1) {
      expect(store.getByIdempotency('owner', 'key')).toBe('run-x');
    }
    const after = store.getCleanupCount();
    expect(after).toBe(before);
  });

  it('capacity eviction clears idempotency entries', () => {
    process.env.MAX_RUNS_IN_MEMORY = '2';
    const store = new RunStore(false);
    const a = run('a', Date.now() - 3, 'succeeded');
    const b = run('b', Date.now() - 2, 'succeeded');
    const c = run('c', Date.now() - 1, 'succeeded');
    store.set(a, 'owner');
    store.putIdempotency('owner', 'a', 'a');
    store.set(b, 'owner');
    store.putIdempotency('owner', 'b', 'b');
    store.set(c, 'owner');
    store.putIdempotency('owner', 'c', 'c');
    expect(store.get('a')).toBeUndefined();
    expect(store.getByIdempotency('owner', 'a')).toBeUndefined();
    delete process.env.MAX_RUNS_IN_MEMORY;
  });

  it('waits for completion without polling', async () => {
    const store = new RunStore(false);
    const running = run('wait-run', Date.now(), 'running');
    store.set(running);

    const waiter = store.waitForCompletion('wait-run', { timeoutMs: 1000 });
    setTimeout(() => {
      store.set({ ...running, status: 'succeeded' });
    }, 20);

    const done = await waiter;
    expect(done.status).toBe('succeeded');
  });
});
```

### tests/safe-fetch.test.ts

```typescript
import { createServer } from 'node:http';
import { describe, expect, it } from 'vitest';
import { safeFetch } from '../src/lib/safe-fetch.js';

const withServer = async (handler: Parameters<typeof createServer>[0], run: (base: string) => Promise<void>): Promise<void> => {
  const server = createServer(handler);
  await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', () => resolve()));
  const addr = server.address();
  if (!addr || typeof addr === 'string') throw new Error('bad addr');
  const base = `http://127.0.0.1:${addr.port}`;
  try { await run(base); } finally { await new Promise<void>((resolve) => server.close(() => resolve())); }
};

describe('safeFetch', () => {
  it('allows allowlisted host with resolver override', async () => {
    process.env.OUTBOUND_HOST_ALLOWLIST = 'api.example.com';
    process.env.OUTBOUND_ALLOW_ALL = '0';
    const original = global.fetch;
    global.fetch = (async () => new Response('{"ok":true}', { status: 200, headers: { 'content-type': 'application/json' } })) as typeof fetch;
    try {
      const res = await safeFetch('https://api.example.com/v1', { resolver: async () => [{ address: '93.184.216.34' }] });
      expect(res.status).toBe(200);
    } finally {
      global.fetch = original;
    }
  });

  it('blocks private ip literals and dns private resolutions', async () => {
    process.env.OUTBOUND_ALLOW_ALL = '1';
    await expect(safeFetch('https://127.0.0.1/x', {})).rejects.toThrow('OUTBOUND_IP_LITERAL_FORBIDDEN');
    await expect(safeFetch('https://api.example.com/x', { resolver: async () => [{ address: '10.0.0.1' }] })).rejects.toThrow('OUTBOUND_PRIVATE_ADDRESS_BLOCKED');
  });

  it('blocks redirects and enforces size cap', async () => {
    process.env.OUTBOUND_ALLOW_ALL = '1';
    const original = global.fetch;
    global.fetch = (async (_url, init) => {
      if (init?.redirect === 'error') {
        return new Response('x'.repeat(5000), { status: 200, headers: { 'content-type': 'text/plain' } });
      }
      return new Response('', { status: 302, headers: { location: 'https://api.example.com/next' } });
    }) as typeof fetch;
    try {
      await expect(safeFetch('https://api.example.com/ok', { maxBytes: 100, resolver: async () => [{ address: '93.184.216.34' }] })).rejects.toThrow('OUTBOUND_RESPONSE_TOO_LARGE');
    } finally {
      global.fetch = original;
    }
  });
});
```

### tests/security-hardening.test.ts

```typescript
import { createServer } from 'node:http';
import { afterEach, describe, expect, it } from 'vitest';
import { createApp } from '../src/app.js';
import { OrchestratorService } from '../src/services/orchestrator.js';
import { RunStore } from '../src/services/run-store.js';
import { checkOutboundUrl, parseAllowlist } from '../src/security/outbound-policy.js';
import { ToolRegistry } from '../src/services/tools.js';

const withServer = async (handler: Parameters<typeof createServer>[0], run: (base: string) => Promise<void>): Promise<void> => {
  const server = createServer(handler);
  await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', () => resolve()));
  const addr = server.address();
  if (!addr || typeof addr === 'string') throw new Error('bad addr');
  const base = `http://127.0.0.1:${addr.port}`;
  try {
    await run(base);
  } finally {
    await new Promise<void>((resolve, reject) => server.close((err) => err ? reject(err) : resolve()));
  }
};

const withApi = async (run: (base: string, orchestrator: OrchestratorService) => Promise<void>): Promise<void> => {
  const orchestrator = new OrchestratorService(new RunStore());
  const app = createApp(orchestrator);
  const server = createServer(app);
  await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', () => resolve()));
  const addr = server.address();
  if (!addr || typeof addr === 'string') throw new Error('bad addr');
  const base = `http://127.0.0.1:${addr.port}`;
  try {
    await run(base, orchestrator);
  } finally {
    await new Promise<void>((resolve, reject) => server.close((err) => err ? reject(err) : resolve()));
  }
};

const jsonReq = async (url: string, init?: RequestInit): Promise<{ status: number; body: any }> => {
  const res = await fetch(url, { headers: { 'content-type': 'application/json', ...(init?.headers ?? {}) }, ...init });
  const body = await res.json();
  return { status: res.status, body };
};

afterEach(() => {
  delete process.env.REDACT_TELEMETRY;
  delete process.env.REDACT_TELEMETRY_MODE;
  delete process.env.OUTBOUND_ALLOWLIST;
  delete process.env.TOOL_CALLBACK_ALLOWLIST;
  delete process.env.ALLOW_INSECURE_HTTP_TOOLS;
  delete process.env.TOOL_CALLBACK_ALLOW_LOCAL_TEST;
  delete process.env.ENABLE_TOOL_REGISTER;
  delete process.env.TOOL_ALLOWLIST;
});

describe('outbound allowlist policy', () => {
  it('matches exact and wildcard rules with optional port', async () => {
    const rules = parseAllowlist('api.example.com:443,*.example.com:8443');
    expect(rules).toHaveLength(2);

    await expect(checkOutboundUrl('https://api.example.com', {
      allowlistRaw: 'api.example.com:443',
      allowHttp: false,
      resolver: async () => [{ address: '93.184.216.34' }]
    })).resolves.toBeUndefined();

    await expect(checkOutboundUrl('https://a.example.com:8443/x', {
      allowlistRaw: '*.example.com:8443',
      allowHttp: false,
      resolver: async () => [{ address: '93.184.216.34' }]
    })).resolves.toBeUndefined();
  });

  it('rejects ip literals and private dns results', async () => {
    await expect(checkOutboundUrl('https://127.0.0.1/x', { allowlistRaw: '127.0.0.1', allowHttp: false })).rejects.toThrow('OUTBOUND_IP_LITERAL_FORBIDDEN');
    await expect(checkOutboundUrl('https://safe.example.com/x', {
      allowlistRaw: 'safe.example.com',
      allowHttp: false,
      resolver: async () => [{ address: '127.0.0.1' }]
    })).rejects.toThrow('OUTBOUND_PRIVATE_ADDRESS_BLOCKED');
  });
});

describe('callback tools outbound hardening', () => {
  it('uses redirect:error and blocks redirect responses', async () => {
    process.env.ENABLE_TOOL_REGISTER = '1';
    process.env.TOOL_ALLOWLIST = 'cb';
    process.env.ALLOW_INSECURE_HTTP_TOOLS = '1';
    process.env.TOOL_CALLBACK_ALLOW_LOCAL_TEST = '1';

    const registry = new ToolRegistry();
    registry.register([{ name: 'cb', description: 'cb', input_schema: { type: 'object' }, timeout_ms: 1000, tags: [], callback_url: 'http://127.0.0.1:9999/cb' }]);

    const original = global.fetch;
    let redirectMode: string | undefined;
    global.fetch = (async (_input: any, init?: RequestInit) => {
      redirectMode = String(init?.redirect);
      return new Response('', { status: 302, headers: { location: 'http://other' } });
    }) as typeof fetch;
    try {
      const result = await registry.call('cb', {}, { runId: 'r1', tokenOwner: 'o1' });
      expect(redirectMode).toBe('error');
      expect(result.ok).toBe(false);
    } finally {
      global.fetch = original;
    }
  });
});

describe('telemetry redaction mode', () => {
  it('redacts replay/report/events payload fields', async () => {
    process.env.REDACT_TELEMETRY = '1';
    process.env.REDACT_TELEMETRY_MODE = 'hash';

    await withApi(async (base, orchestrator) => {
      const created = await jsonReq(`${base}/v1/run`, { method: 'POST', body: JSON.stringify({ user_request: 'compute secret_payload_value' }) });
      expect(created.status).toBe(202);
      const runId = created.body.run_id as string;

      const wait = async (): Promise<void> => {
        for (let i = 0; i < 60; i += 1) {
          const run = orchestrator.getRun(runId);
          if (run && (run.status === 'succeeded' || run.status === 'failed')) return;
          await new Promise((r) => setTimeout(r, 20));
        }
        throw new Error('timeout');
      };
      await wait();

      const replay = await jsonReq(`${base}/v1/run/${runId}/replay`);
      expect(replay.status).toBe(200);
      const payload = replay.body.results_index.single_executor.payload;
      expect(payload.redacted || payload.input?.redacted).toBeTruthy();

      const report = await jsonReq(`${base}/v1/run/${runId}/report`);
      expect(report.status).toBe(200);
      expect(report.body.results_by_task.single_executor.payload.redacted || report.body.results_by_task.single_executor.payload.input?.redacted).toBeTruthy();

      const events = await jsonReq(`${base}/v1/run/${runId}/events?after=0`);
      expect(events.status).toBe(200);
      expect(events.body.events[0].seq).toBeGreaterThan(0);
    });
  });
});
```

### tests/tool-calling-loop.test.ts

```typescript
import { describe, expect, it } from 'vitest';
import { ExecutionEngine } from '../src/services/engine.js';
import { ToolRegistry } from '../src/services/tools.js';
import type { Plan, Run } from '../src/types.js';

const buildRun = (id: string, plan: Plan): Run => ({
  id,
  created_at: Date.now(),
  status: 'queued',
  plan,
  results_by_task: {},
  logs_base: 0,
  logs: [],
  progress: { total_tasks: plan.tasks.length, completed_tasks: 0, running_tasks: 0, queued_tasks: plan.tasks.length },
  metrics: {
    total_ms: 0,
    tasks_ms: {},
    tool_calls: 0,
    retries: 0,
    fallback: false,
    model_upgrades: 0,
    cost_estimate: 0,
    cost_estimate_committed: 0,
    cost_estimate_failed: 0,
    artifacts_bytes: 0,
    events_truncated: false,
    steps_executed_total: 0
  }
});

const pricing = { maxTierCap: 'premium' as const, tierPricePerToken: { cheap: 0.000001, standard: 0.000003, premium: 0.000008 } };

describe('provider-driven tool-calling loop', () => {
  it('executes tool call loop and emits llm/tool events', async () => {
    const plan: Plan = {
      mode: 'single',
      rationale: 'tool loop',
      budget: { max_steps: 3, max_tool_calls: 2, max_latency_ms: 3000, max_cost_estimate: 1, max_model_upgrades: 1 },
      invariants: [],
      success_criteria: [],
      output_contract: { type: 'json' },
      tasks: [
        {
          name: 'single_executor',
          agent: 'executor',
          input: 'needs_tool:js_eval',
          depends_on: [],
          tools_allowed: ['js_eval'],
          model: 'gpt-lite',
          reasoning_level: 'low',
          max_output_tokens: 64
        }
      ]
    };

    const run = await new ExecutionEngine(new ToolRegistry()).executeRun(buildRun('run-tool-loop', plan), { tokenOwner: 'owner', pricing });
    expect(run.status).toBe('succeeded');
    expect(run.metrics.tool_calls).toBe(1);
    expect(run.results_by_task.single_executor.meta?.tool_calls).toBe(1);
    const eventTypes = run.logs.map((e) => e.type);
    expect(eventTypes).toContain('llm_step_start');
    expect(eventTypes).toContain('llm_step_tool_calls');
    expect(eventTypes).toContain('tool_call_start');
    expect(eventTypes).toContain('tool_call_end');
    expect(eventTypes).toContain('llm_step_final');
    expect(eventTypes).toContain('llm_round_start');
    expect(eventTypes).toContain('llm_round_final');
    const llmStart = run.logs.find((e) => e.type === 'llm_step_start');
    expect(typeof llmStart?.data?.request_id).toBe('string');
  });

  it('stops on max_tool_calls budget during tool loop', async () => {
    const plan: Plan = {
      mode: 'single',
      rationale: 'tool budget',
      budget: { max_steps: 3, max_tool_calls: 0, max_latency_ms: 3000, max_cost_estimate: 1, max_model_upgrades: 1 },
      invariants: [],
      success_criteria: [],
      output_contract: { type: 'json' },
      tasks: [
        {
          name: 'single_executor',
          agent: 'executor',
          input: 'needs_tool:js_eval',
          depends_on: [],
          tools_allowed: ['js_eval'],
          model: 'gpt-lite',
          reasoning_level: 'low',
          max_output_tokens: 64
        }
      ]
    };

    const run = await new ExecutionEngine(new ToolRegistry()).executeRun(buildRun('run-tool-budget', plan), { tokenOwner: 'owner', pricing });
    expect(run.status).toBe('failed');
    expect(run.error?.code).toBe('BUDGET_TOOL_CALLS');
    expect(run.logs.some((e) => e.type === 'budget_violation')).toBe(true);
  });

  it('appends exactly one tool result per tool_call_id before next round', async () => {
    const plan: Plan = {
      mode: 'single',
      rationale: 'tool pair protocol',
      budget: { max_steps: 3, max_tool_calls: 4, max_latency_ms: 3000, max_cost_estimate: 1, max_model_upgrades: 1 },
      invariants: [],
      success_criteria: [],
      output_contract: { type: 'json' },
      tasks: [
        {
          name: 'single_executor',
          agent: 'executor',
          input: 'needs_tool_pair',
          depends_on: [],
          tools_allowed: ['js_eval'],
          model: 'gpt-lite',
          reasoning_level: 'low',
          max_output_tokens: 64
        }
      ]
    };

    const run = await new ExecutionEngine(new ToolRegistry()).executeRun(buildRun('run-tool-pair', plan), { tokenOwner: 'owner', pricing });
    expect(run.status).toBe('succeeded');
    const starts = run.logs.filter((e) => e.type === 'tool_call_start').map((e) => String(e.data?.tool_call_id));
    const ends = run.logs.filter((e) => e.type === 'tool_call_end').map((e) => String(e.data?.tool_call_id));
    expect(starts.sort()).toEqual(['single_executor-pair-1', 'single_executor-pair-2']);
    expect(ends.sort()).toEqual(['single_executor-pair-1', 'single_executor-pair-2']);
  });
});
```

### tests/tools.test.ts

```typescript
import type { AddressInfo } from 'node:net';
import { describe, expect, it } from 'vitest';
import { sleep } from '../src/lib/utils.js';
import { ToolRegistry } from '../src/services/tools.js';

describe('ToolRegistry builtins hardening', () => {
  it('rejects file_store path traversal and absolute path', async () => {
    const registry = new ToolRegistry();

    const traversal = await registry.call('file_store', { path: '../x.txt', content: 'x' }, { runId: 'r1', tokenOwner: 'o1' });
    expect(traversal.ok).toBe(false);
    expect((traversal.output as { error: string }).error).toBe('PATH_NOT_ALLOWED');

    const absolute = await registry.call('file_store', { path: '/tmp/x.txt', content: 'x' }, { runId: 'r1', tokenOwner: 'o1' });
    expect(absolute.ok).toBe(false);
    expect((absolute.output as { error: string }).error).toBe('PATH_NOT_ALLOWED');

    const windowsSlash = await registry.call('file_store', { path: 'a\\b.txt', content: 'x' }, { runId: 'r1', tokenOwner: 'o1' });
    expect(windowsSlash.ok).toBe(false);
    expect((windowsSlash.output as { error: string }).error).toBe('PATH_NOT_ALLOWED');
  });

  it('enforces artifact cap atomically under concurrency', async () => {
    const registry = new ToolRegistry();
    let bytes = 0;

    const ctx = {
      runId: 'r2',
      tokenOwner: 'o2',
      getArtifactsBytes: () => bytes,
      tryReserveArtifactsBytes: (delta: number) => {
        if (bytes + delta > 10) return false;
        bytes += delta;
        return true;
      },
      rollbackArtifactsBytes: (delta: number) => {
        bytes = Math.max(0, bytes - delta);
      }
    };

    const [a, b] = await Promise.all([
      registry.call('file_store', { path: 'a.txt', content: '1234567890' }, ctx),
      registry.call('file_store', { path: 'b.txt', content: '1234567890' }, ctx)
    ]);

    const okCount = [a, b].filter((v) => v.ok).length;
    const limitCount = [a, b].filter((v) => (v.output as { error?: string }).error === 'ARTIFACT_LIMIT').length;
    expect(okCount).toBe(1);
    expect(limitCount).toBe(1);
    expect(bytes).toBeLessThanOrEqual(10);
  });

  it('supports arithmetic-only js_eval and rejects unsafe expressions', async () => {
    const registry = new ToolRegistry();

    const ok = await registry.call('js_eval', { expression: '1+2*3' }, { runId: 'r3', tokenOwner: 'o3' });
    expect(ok.ok).toBe(true);
    expect(ok.output).toBe(7);

    const disallowed = await registry.call('js_eval', { expression: 'process.exit()' }, { runId: 'r3', tokenOwner: 'o3' });
    expect(disallowed.ok).toBe(false);
    expect((disallowed.output as { error: string }).error).toBe('EXPRESSION_NOT_ALLOWED');

    const semicolon = await registry.call('js_eval', { expression: '1;2' }, { runId: 'r3', tokenOwner: 'o3' });
    expect(semicolon.ok).toBe(false);
    expect((semicolon.output as { error: string }).error).toBe('EXPRESSION_NOT_ALLOWED');
  });



  it('supports HTTP callback tools', async () => {
    process.env.TOOL_ALLOWLIST = 'callback_tool';
    process.env.ALLOW_INSECURE_HTTP_TOOLS = '1';
    process.env.TOOL_CALLBACK_ALLOW_LOCAL_TEST = '1';
    const registry = new ToolRegistry();
    const http = await import('node:http');
    const callbackServer = http.createServer((req, res) => {
      if (req.method !== 'POST') {
        res.statusCode = 405;
        res.end();
        return;
      }
      const chunks: Buffer[] = [];
      req.on('data', (chunk) => chunks.push(Buffer.from(chunk)));
      req.on('end', () => {
        const body = JSON.parse(Buffer.concat(chunks).toString('utf8')) as { input: { value: number }; run_id: string; token_owner: string };
        res.setHeader('content-type', 'application/json');
        res.end(JSON.stringify({ echoed: body.input.value, run_id: body.run_id, owner: body.token_owner, tokens_used: 7 }));
      });
    });

    await new Promise<void>((resolve) => callbackServer.listen(0, () => resolve()));
    const port = (callbackServer.address() as AddressInfo).port;

    try {
      registry.register([
        {
          name: 'callback_tool',
          description: 'calls callback',
          input_schema: { type: 'object', properties: { value: { type: 'number' } }, required: ['value'] },
          timeout_ms: 100,
          tags: [],
          callback_url: `http://127.0.0.1:${port}/tool`
        }
      ]);

      const result = await registry.call('callback_tool', { value: 42 }, { runId: 'run-http', tokenOwner: 'owner-http' });
      expect(result.ok).toBe(true);
      expect(result.tokens_used).toBe(7);
      expect(result.output).toMatchObject({ echoed: 42, run_id: 'run-http', owner: 'owner-http' });
    } finally {
      await new Promise<void>((resolve) => callbackServer.close(() => resolve()));
      delete process.env.ALLOW_INSECURE_HTTP_TOOLS;
      delete process.env.TOOL_CALLBACK_ALLOW_LOCAL_TEST;
    }
  });

  it('blocks localhost callback by default', () => {
    process.env.TOOL_ALLOWLIST = 'blocked_callback_tool';
    const registry = new ToolRegistry();
    expect(() => registry.register([
      {
        name: 'blocked_callback_tool',
        description: 'blocked',
        input_schema: { type: 'object' },
        timeout_ms: 100,
        tags: [],
        callback_url: 'http://127.0.0.1:9999/tool'
      }
    ])).toThrow();
  });



  it('enforces callback tool timeout', async () => {
    process.env.TOOL_ALLOWLIST = 'callback_timeout_tool';
    process.env.ALLOW_INSECURE_HTTP_TOOLS = '1';
    process.env.TOOL_CALLBACK_ALLOW_LOCAL_TEST = '1';
    const registry = new ToolRegistry();
    const http = await import('node:http');
    const callbackServer = http.createServer((_req, res) => {
      setTimeout(() => {
        res.setHeader('content-type', 'application/json');
        res.end(JSON.stringify({ ok: true }));
      }, 80);
    });

    await new Promise<void>((resolve) => callbackServer.listen(0, () => resolve()));
    const port = (callbackServer.address() as AddressInfo).port;

    try {
      registry.register([
        {
          name: 'callback_timeout_tool',
          description: 'callback timeout',
          input_schema: { type: 'object' },
          timeout_ms: 10,
          tags: [],
          callback_url: `http://127.0.0.1:${port}/slow`
        }
      ]);

      const result = await registry.call('callback_timeout_tool', {}, { runId: 'run-timeout', tokenOwner: 'owner-timeout' });
      expect(result.ok).toBe(false);
      expect((result.output as { error: string }).error).toBe('TOOL_TIMEOUT');
    } finally {
      await new Promise<void>((resolve) => callbackServer.close(() => resolve()));
      delete process.env.ALLOW_INSECURE_HTTP_TOOLS;
      delete process.env.TOOL_CALLBACK_ALLOW_LOCAL_TEST;
    }
  });

  it('enforces timeout_ms for registered tools', async () => {
    process.env.TOOL_ALLOWLIST = 'slow_tool';
    const registry = new ToolRegistry();
    registry.register([
      {
        name: 'slow_tool',
        description: 'slow',
        input_schema: { type: 'object' },
        timeout_ms: 5,
        tags: []
      }
    ]);

    registry.setHandler('slow_tool', async () => {
      await sleep(20);
      return { ok: true, output: { done: true }, tokens_used: 5 };
    });

    const timedOut = await registry.call('slow_tool', {}, { runId: 'r4', tokenOwner: 'o4' });
    expect(timedOut.ok).toBe(false);
    expect((timedOut.output as { error: string }).error).toBe('TOOL_TIMEOUT');
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "esModuleInterop": true,
    "allowSyntheticDefaultImports": true,
    "forceConsistentCasingInFileNames": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": ".",
    "types": ["node", "vitest/globals"]
  },
  "include": ["src", "tests", "vitest.config.ts"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'node',
    include: ['tests/**/*.test.ts']
  }
});
```

