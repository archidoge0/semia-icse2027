---
name: openclaw-logfire
description: Pydantic Logfire observability — OTEL GenAI traces, tool call spans, token metrics, distributed tracing
version: 0.1.2
homepage: https://github.com/Ultrathink-Solutions/openclaw-logfire
metadata:
  openclaw:
    primaryEnv: LOGFIRE_TOKEN
    requires:
      env:
        - LOGFIRE_TOKEN
---

# OpenClaw Logfire Plugin

Pydantic [Logfire](https://pydantic.dev/logfire) observability plugin for OpenClaw. Traces the full agent lifecycle with [OTEL GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) — tool calls, token usage, errors, and optional distributed tracing across services.

## Install

```bash
openclaw plugins install @ultrathink-solutions/openclaw-logfire
```

Set your Logfire write token:

```bash
export LOGFIRE_TOKEN="your-token"
```

Add to `openclaw.json`:

```json
{
  "plugins": {
    "entries": {
      "openclaw-logfire": {
        "enabled": true,
        "config": {}
      }
    }
  }
}
```

Restart OpenClaw. Traces appear in your Logfire dashboard.

## What It Traces

Every agent invocation produces a span tree:

```
invoke_agent chief-of-staff          (root span)
  |-- execute_tool Read              (file read)
  |-- execute_tool exec              (shell command)
  |-- execute_tool Write             (file write)
```

Spans follow OTEL GenAI semantic conventions: `gen_ai.agent.name`, `gen_ai.tool.name`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, etc.

## Metrics

- `gen_ai.client.token.usage` — token count histogram (input/output)
- `gen_ai.client.operation.duration` — agent invocation latency

## Key Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| `environment` | `development` | Deployment environment label |
| `serviceName` | `openclaw-agent` | OTEL service name |
| `providerName` | — | GenAI provider (e.g. `anthropic`) |
| `captureToolInput` | `true` | Record tool arguments |
| `redactSecrets` | `true` | Strip API keys and JWTs |
| `distributedTracing.enabled` | `false` | W3C traceparent propagation |

## Security & Privacy

- **Secret redaction** (on by default): Strips API keys, platform tokens, JWTs, and credentials from recorded tool arguments before export
- **Tool output** is not captured by default (`captureToolOutput: false`)
- **Message content** is not captured by default (`captureMessageContent: false`)
- **Data destination**: Traces are exported via OTLP HTTP to Pydantic Logfire (US or EU region). No other external endpoints are contacted.
- **No local persistence**: All data is streamed to Logfire; nothing is written to disk

## External Endpoints

| URL | Data Sent |
|-----|-----------|
| `https://logfire-api.pydantic.dev` (US) | OTLP traces + metrics |
| `https://logfire-api-eu.pydantic.dev` (EU) | OTLP traces + metrics |

By using this plugin, trace and metric data is sent to Pydantic Logfire. Only install if you trust this destination.

## Links

- [GitHub](https://github.com/Ultrathink-Solutions/openclaw-logfire)
- [npm](https://www.npmjs.com/package/@ultrathink-solutions/openclaw-logfire)
- [Logfire](https://pydantic.dev/logfire)
- [Blog: We Put OpenClaw Into Production](https://ultrathinksolutions.com/the-signal/openclaw-to-production/)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to `@ultrathink-solutions/openclaw-logfire` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.2] - 2026-02-16

### Fixed

- Read plugin config from `api.pluginConfig` instead of `api.config` — OpenClaw passes the full application config as `api.config` and the plugin-specific config as `api.pluginConfig`. Reading from `api.config` caused all settings (environment, providerName, etc.) to silently fall through to defaults.

## [0.1.1] - 2026-02-16

### Fixed

- Removed JSON Schema `$schema` declaration (draft 2020-12) from `openclaw.plugin.json` — OpenClaw's bundled Ajv only supports draft-07 and crashes on any CLI command when an incompatible `$schema` is present
- Changed plugin manifest `id` from `"logfire"` to `"openclaw-logfire"` — OpenClaw resolves plugin config by manifest `id`, and the mismatch caused config entries to silently not pass through to the plugin

### Changed

- **Breaking:** Config entry key must now be `"openclaw-logfire"` (was `"logfire"`) to match the corrected manifest `id`

### Added

- `SKILL.md` for ClawHub registry listing

## [0.1.0] - 2026-02-15

### Added

- Initial release
- Full agent lifecycle tracing with OTEL GenAI semantic conventions
- `invoke_agent` root spans with agent name, session key, workspace, and channel attribution
- `execute_tool` child spans with tool arguments, duration, and result size
- Error tracing with OTEL exception events (type, message, stack trace)
- Token usage metrics (`gen_ai.client.token.usage` histogram)
- Operation duration metrics (`gen_ai.client.operation.duration` histogram)
- Pydantic Logfire OTLP HTTP export (US and EU regions)
- Clickable Logfire trace URLs in agent logs
- Secret redaction for API keys, platform tokens, JWTs, and credentials
- W3C traceparent injection into HTTP commands for distributed tracing
- W3C trace context extraction from inbound webhook headers
- Configurable trace depth (tool input/output capture, message content, inference events)
- Batch and simple span processor modes
- Zero-config quickstart (just set `LOGFIRE_TOKEN`)

[0.1.2]: https://github.com/Ultrathink-Solutions/openclaw-logfire/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/Ultrathink-Solutions/openclaw-logfire/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Ultrathink-Solutions/openclaw-logfire/releases/tag/v0.1.0

### CONTRIBUTING.md

# Contributing to @ultrathink/openclaw-logfire

Thanks for your interest in contributing! This guide covers how to set up, develop, test, and submit changes.

## Prerequisites

- **Node.js** >= 20
- **npm** (ships with Node.js)
- **Git** with GPG signing configured

## Setup

```bash
git clone https://github.com/Ultrathink-Solutions/openclaw-logfire
cd openclaw-logfire
npm install
```

Verify everything works:

```bash
npm run typecheck   # TypeScript strict mode
npm run lint        # ESLint 9 flat config
npm test            # Vitest
```

## Project Structure

```text
src/
  index.ts                  Plugin entry point — hook wiring and lifecycle
  config.ts                 Typed configuration with env var fallbacks
  otel.ts                   OTEL SDK initialization (Logfire OTLP HTTP)
  util.ts                   JSON serialization, truncation, secret redaction
  trace-link.ts             Logfire trace URL builder
  hooks/
    before-agent-start.ts   Root invoke_agent span creation
    before-tool-call.ts     Child execute_tool span + context propagation
    tool-result-persist.ts  Tool span close + error recording
    agent-end.ts            Agent span close + metrics emission
    message-received.ts     Channel attribution enrichment
  context/
    span-store.ts           Session -> active spans (LIFO tool stack)
    propagation.ts          W3C traceparent inject/extract
  metrics/
    genai-metrics.ts        Token usage + operation duration histograms
  events/
    inference-details.ts    Opt-in inference operation event
docs/
  worktracking/             Implementation plans and architecture docs
  guides/                   Technical guides
  fixes/                    Bug fix documentation
```

## Development Workflow

### Branch Strategy

We use branch protection on `main` with required CI checks. All changes go through pull requests.

```bash
# Create a feature branch
git checkout -b feat/my-change

# Make changes, then verify
npm run typecheck
npm run lint
npm test

# Commit with GPG signature
git commit -S -m "feat: description of change"

# Push and open PR
git push -u origin feat/my-change
gh pr create
```

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/) with a Linear ticket suffix:

Format: `<type>: <summary> (ULT-###)`

| Prefix | Use for | Example |
|--------|---------|---------|
| `feat:` | New functionality | `feat: add webhook context extraction (ULT-123)` |
| `fix:` | Bug fixes | `fix: prevent span leak on timeout (ULT-124)` |
| `chore:` | Build, CI, config changes | `chore: update OTEL SDK to 1.31 (ULT-125)` |
| `refactor:` | Code restructuring without behavior change | `refactor: simplify span store lookup (ULT-126)` |
| `test:` | Test additions or fixes | `test: add redaction edge cases (ULT-127)` |
| `docs:` | Documentation only | `docs: update config reference (ULT-128)` |

### CI Checks

Every PR must pass on **both Node 20 and Node 22**:

1. `npm run typecheck` — TypeScript strict mode compilation
2. `npm run lint` — ESLint with typescript-eslint rules
3. `npm test` — Vitest test suite

## Writing Code

### OTEL Semantic Conventions

This plugin follows the [OTEL GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/). When adding or modifying span attributes:

- Use `gen_ai.*` namespace for standard GenAI attributes
- Use `openclaw.*` namespace for OpenClaw-specific attributes
- Reference the spec before inventing new attribute names

Key conventions:

| Attribute | Convention |
|-----------|-----------|
| `gen_ai.operation.name` | `invoke_agent` or `execute_tool` |
| `gen_ai.agent.name` | Agent identifier |
| `gen_ai.tool.name` | Tool being called |
| `gen_ai.usage.input_tokens` | Prompt token count |
| `gen_ai.usage.output_tokens` | Completion token count |
| `error.type` | Error class name |

### Span Lifecycle

Every span must be properly closed. The span store uses a LIFO (stack) discipline:

1. `before_agent_start` opens the root span
2. `before_tool_call` opens a child span (pushed to stack)
3. `tool_result_persist` closes the tool span (popped from stack)
4. `agent_end` closes the root span

If a span is opened, it **must** be closed — even on error. Use try/finally patterns.

### Error Isolation

**Plugin errors must never crash the OpenClaw host process.** Every hook handler is wrapped in try/catch at registration. If you add new hooks or modify existing ones, maintain this pattern:

```typescript
api.on('hook_name', ((event: never) => {
  try {
    handleHook(event, config);
  } catch (err) {
    api.logger.warn(`Logfire hook_name error: ${err}`);
  }
}) as (event: never) => void);
```

### Privacy Controls

The plugin has several privacy flags (`captureToolInput`, `captureToolOutput`, `captureMessageContent`, `redactSecrets`). When recording data from hook events:

- Always check the relevant config flag before recording
- Use `redactSecrets()` from `util.ts` when `config.redactSecrets` is true
- Use `truncate()` to respect `config.toolInputMaxLength`

## Writing Tests

Tests live alongside source files as `*.test.ts` (co-located pattern).

### What to Test

- **Config resolution** — defaults, env var overrides, user config merges
- **Utility functions** — serialization edge cases, truncation, redaction patterns
- **Span store** — concurrent sessions, LIFO ordering, TTL cleanup
- **Trace link generation** — URL format correctness

### What NOT to Test

- OpenTelemetry SDK internals (trust the library)
- Exact OTLP wire format (integration-test territory)
- OpenClaw hook event shapes (they're external contracts)

### Running Tests

```bash
npm test              # Single run
npm run test:watch    # Watch mode during development
```

## Local Testing with OpenClaw

To test against a real OpenClaw instance:

```bash
# Symlink into OpenClaw extensions
ln -s $(pwd) ~/.openclaw/extensions/openclaw-logfire

# Or add to openclaw.json
# "plugins": { "load": { "paths": ["./path/to/openclaw-logfire"] } }

export LOGFIRE_TOKEN="your-write-token"
openclaw restart
openclaw plugins list  # Should show "logfire" as enabled
```

## Code Review

We use [CodeRabbit](https://coderabbit.ai/) for automated AI code review. It checks:

- OTEL semantic convention compliance
- Span lifecycle correctness
- Error isolation patterns
- Privacy control adherence
- TypeScript type safety

CodeRabbit will comment on your PR automatically. Address any issues it flags before requesting human review.

## Documentation

When documenting fixes or significant changes, add files to `docs/` following the naming convention:

```text
docs/fixes/YYYY-MM-DD-short-description.md
docs/guides/YYYY-MM-DD-short-description.md
```

## Questions?

Open an issue on the [GitHub repo](https://github.com/Ultrathink-Solutions/openclaw-logfire/issues).

### README.md

# @ultrathink-solutions/openclaw-logfire

[![npm version](https://img.shields.io/npm/v/@ultrathink-solutions/openclaw-logfire)](https://www.npmjs.com/package/@ultrathink-solutions/openclaw-logfire)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Pydantic [Logfire](https://pydantic.dev/logfire) observability plugin for [OpenClaw](https://openclaw.ai).

Full agent lifecycle tracing aligned with [OTEL GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) — tool calls, token metrics, error stack traces, and optional distributed tracing across services.

> **Real-world context:** We built this plugin as part of deploying OpenClaw into production on the [Ultrathink Axon platform](https://ultrathinksolutions.com/the-signal/openclaw-to-production/). The architecture and design decisions are detailed in that post.

## Quickstart

```bash
npm install @ultrathink-solutions/openclaw-logfire
```

Set your Logfire write token:

```bash
export LOGFIRE_TOKEN="your-token"
```

Add to `openclaw.json`:

```json
{
  "plugins": {
    "entries": {
      "openclaw-logfire": {
        "enabled": true,
        "config": {}
      }
    }
  }
}
```

Restart OpenClaw. That's it — traces appear in your Logfire dashboard.

## What You Get

### Span Hierarchy

Every agent invocation produces a trace tree:

```
invoke_agent chief-of-staff          (root span)
  |-- execute_tool Read              (file read)
  |-- execute_tool exec              (shell command)
  |-- execute_tool Write             (file write)
  |-- execute_tool web_search        (web search)
```

### Attributes (OTEL GenAI Semantic Conventions)

| Attribute | Example | Description |
|-----------|---------|-------------|
| `gen_ai.operation.name` | `invoke_agent` | Operation type |
| `gen_ai.agent.name` | `chief-of-staff` | Agent identifier |
| `gen_ai.conversation.id` | `session_abc123` | Session key |
| `gen_ai.tool.name` | `Read` | Tool being called |
| `gen_ai.tool.call.arguments` | `{"path": "/..."}` | Tool input (opt-in) |
| `gen_ai.usage.input_tokens` | `1024` | Prompt tokens |
| `gen_ai.usage.output_tokens` | `512` | Completion tokens |
| `error.type` | `ToolExecutionError` | Error classification |
| `exception.stacktrace` | `Error: ...` | Full stack trace |
| `openclaw.workspace` | `chief-of-staff` | Workspace name |
| `openclaw.channel` | `slack` | Message source |

### Metrics

| Metric | Type | Description |
|--------|------|-------------|
| `gen_ai.client.token.usage` | Histogram | Token counts by type (input/output) |
| `gen_ai.client.operation.duration` | Histogram | Agent invocation latency (seconds) |

### Error Tracing

Tool failures include full OTEL exception events:

- `exception.type` — Error class name
- `exception.message` — Error description
- `exception.stacktrace` — Full stack trace

Errors propagate up the span tree so the root `invoke_agent` span is marked as errored.

## Configuration

All settings are optional. Sensible defaults work out of the box.

```jsonc
{
  "plugins": {
    "entries": {
      "openclaw-logfire": {
        "enabled": true,
        "config": {
          // Logfire project (enables clickable trace links in logs)
          "projectUrl": "https://logfire.pydantic.dev/myorg/myproject",
          "region": "us",           // "us" or "eu"
          "environment": "production",
          "serviceName": "openclaw-agent",

          // GenAI provider name for OTEL compliance
          "providerName": "anthropic",

          // Trace depth controls
          "captureToolInput": true,       // Record tool arguments
          "captureToolOutput": false,     // Record tool results (verbose)
          "toolInputMaxLength": 2048,     // Truncation limit
          "captureStackTraces": true,     // Stack traces on errors
          "captureMessageContent": false, // Record message text (privacy)
          "redactSecrets": true,          // Strip API keys from tool args

          // Distributed tracing (opt-in)
          "distributedTracing": {
            "enabled": false,
            "urlPatterns": ["https://api.mycompany.com/*"]
          },

          // Metrics
          "enableMetrics": true,

          // Trace links
          "enableTraceLinks": true
        }
      }
    }
  }
}
```

### Environment Variables

| Variable | Description |
|----------|-------------|
| `LOGFIRE_TOKEN` | Logfire write token (required) |
| `LOGFIRE_ENVIRONMENT` | Deployment environment fallback |
| `LOGFIRE_PROJECT_URL` | Project URL fallback |
| `LOGFIRE_PROVIDER_NAME` | Provider name fallback |

### Secret Redaction

When `redactSecrets: true` (default), the plugin strips values matching common patterns before recording tool arguments:

- API keys (`api_key: sk_live_...`)
- Platform tokens (`ghp_`, `gho_`, `glpat_`, `xoxb-`, etc.)
- JWTs (`eyJ...`)
- Bearer tokens, passwords, credentials

## Distributed Tracing

Connect OpenClaw traces to your backend services. When enabled, the plugin injects `traceparent` headers into HTTP calls made by exec/Bash tools.

```jsonc
{
  "distributedTracing": {
    "enabled": true,
    "injectIntoCommands": true,      // Add traceparent to curl/wget/httpie
    "extractFromWebhooks": true,     // Extract traceparent from inbound webhooks
    "urlPatterns": [                 // Only inject for matching URLs
      "https://api.mycompany.com/*",
      "http://localhost:8000/*"
    ]
  }
}
```

This produces connected traces across services:

```
OpenClaw: invoke_agent chief-of-staff
  |-- execute_tool exec (curl POST /v1/api)
       |-- [Backend] FastAPI: POST /v1/api
            |-- database query
            |-- LLM call
```

Your backend must support W3C trace context extraction (most frameworks do: FastAPI with Logfire, Express with OTEL, etc.).

## Architecture

```
openclaw-logfire/src/
  index.ts              Plugin entry point + hook wiring
  config.ts             Typed configuration with defaults
  otel.ts               OTEL SDK initialization (Logfire OTLP)
  hooks/
    before-agent-start  invoke_agent span creation
    before-tool-call    execute_tool span + context propagation
    tool-result-persist Tool span close + errors + stack traces
    agent-end           Span close + metrics + trace link
    message-received    Channel attribution + inbound context
  context/
    span-store          Session -> active spans (LIFO tool stack)
    propagation         W3C traceparent inject/extract
  metrics/
    genai-metrics       Token usage + operation duration histograms
  events/
    inference-details   Opt-in inference operation event
```

### OpenClaw Hooks Used

| Hook | Purpose |
|------|---------|
| `before_agent_start` | Create root `invoke_agent` span |
| `before_tool_call` | Create `execute_tool` child span |
| `tool_result_persist` | Close tool span, record errors |
| `agent_end` | Close spans, emit metrics |
| `message_received` | Enrich with channel info |

Requires OpenClaw >= 2026.2.1 (`before_tool_call` was wired in that version).

## Development

```bash
git clone https://github.com/Ultrathink-Solutions/openclaw-logfire
cd openclaw-logfire
npm install
npm run typecheck
npm test
```

### Local testing with OpenClaw

```bash
# Symlink into OpenClaw extensions
ln -s $(pwd) ~/.openclaw/extensions/openclaw-logfire

# Or add to openclaw.json
# "plugins": { "load": { "paths": ["./path/to/openclaw-logfire"] } }

export LOGFIRE_TOKEN="your-write-token"
openclaw restart
openclaw plugins list  # Should show "openclaw-logfire" as enabled
```

## Built By

[Ultrathink Solutions](https://ultrathinksolutions.com) — production-grade AI agent infrastructure. We help teams close the gap between AI demos and production systems.

- [We Put OpenClaw Into Production in a Weekend](https://ultrathinksolutions.com/the-signal/openclaw-to-production/) — the architecture behind this plugin
- [The AI Execution Gap](https://ultrathinksolutions.com/the-signal/ai-execution-gap/) — why most AI projects stall between POC and production

## License

MIT

### docs/worktracking/2025-12-04-logfire-pubsub-observability-plan.md

# Logfire Observability Enhancement Plan for Pub/Sub Architecture

**Date:** 2025-12-04
**Linear Issue:** To be created (related to ULT-288, ULT-337)
**Status:** DRAFT - Awaiting Review

---

## Executive Summary

The new Multiplexed Event Bus architecture (ULT-337 Phases 1-4) introduces Redis Pub/Sub for real-time event streaming. While our core infrastructure (FastAPI, Temporal, Pydantic AI) is well-instrumented with Logfire, the **pub/sub event flow has zero observability**. This creates a blind spot in our trace chains.

---

## Current State Analysis

### What IS Instrumented (Working Well)

| Component | Instrumentation | Service Name |
|-----------|-----------------|--------------|
| FastAPI endpoints | `logfire.instrument_fastapi()` | `marketing-agent-api` |
| Pydantic AI agents | `logfire.instrument_pydantic_ai(version=3)` | `marketing-agent-*` |
| HTTP clients | `logfire.instrument_httpx(capture_all=True)` | `marketing-agent-*` |
| SQLAlchemy | `logfire.instrument_sqlalchemy(engine)` | `marketing-agent-api` |
| Temporal workflows | `LogfirePlugin` (ULT-332) | `marketing-agent-worker` |
| LiteLLM calls | Via httpx instrumentation | `marketing-agent-*` |

### What is NOT Instrumented (Gaps)

| Component | Current State | Impact |
|-----------|---------------|--------|
| **Redis Pub/Sub publish** | No spans in `publish_event_activity` | Cannot trace event publishing latency or failures |
| **Redis Pub/Sub subscribe** | No spans in `_event_generator` | SSE subscriptions invisible in traces |
| **SSE connections** | No spans in `/events/stream` | Cannot monitor connection lifecycle |
| **Qdrant operations** | Not instrumented | Vector storage latency invisible |
| **State recovery endpoints** | Spans exist but minimal attributes | Missing workflow_id, agent_type context |

---

## Proposed Solution

### Phase 1: Core Pub/Sub Instrumentation (Priority: HIGH)

Add Logfire spans to the critical paths in our event bus:

#### 1.1 Instrument `publish_event_activity`

**File:** `apps/marketing-agent/backend/app/activities/event_activities.py`

```python
import logfire

@activity.defn
async def publish_event_activity(
    user_id: str,
    agent_id: str,
    agent_type: str,
    event_type: str,
    payload: dict[str, object],
) -> bool:
    """Publish an agent event to the user's event channel."""
    channel = f"user:{user_id}:events"

    with logfire.span(
        "redis:publish_event",
        user_id=user_id,
        agent_id=agent_id,
        agent_type=agent_type,
        event_type=event_type,
        channel=channel,
    ) as span:
        # ... existing code ...

        num_subscribers = await redis.publish(channel, event.model_dump_json())

        # Add result attributes
        span.set_attribute("subscribers", num_subscribers)
        span.set_attribute("success", True)

        return True
```

**Benefit:** Every event published will appear in Logfire as a child span of the workflow, with:
- `user_id`, `agent_id`, `agent_type` for filtering
- `subscribers` count to detect when no SSE clients are connected
- Timing data for publish latency

#### 1.2 Instrument SSE Event Generator

**File:** `apps/marketing-agent/backend/app/routers/events.py`

```python
import logfire

async def _event_generator(user_id: str) -> AsyncGenerator[dict[str, str], None]:
    channel = f"user:{user_id}:events"

    with logfire.span(
        "sse:connection",
        user_id=user_id,
        channel=channel,
    ) as connection_span:
        # ... Redis connect and subscribe ...

        connection_span.set_attribute("status", "subscribed")

        while True:
            # Each message received gets its own span
            if message is not None and message["type"] == "message":
                with logfire.span(
                    "sse:event_received",
                    user_id=user_id,
                    channel=channel,
                ) as event_span:
                    # Parse and log event metadata
                    event_data = json.loads(message["data"])
                    event_span.set_attribute("agent_id", event_data.get("agent_id"))
                    event_span.set_attribute("event_type", event_data.get("type"))

                    yield {"event": "agent_event", "data": message["data"]}
```

**Benefit:** Complete visibility into:
- SSE connection lifecycle (connect/disconnect)
- Events received per connection
- Latency from Redis → SSE yield

#### 1.3 Add SSE Endpoint Span

**File:** `apps/marketing-agent/backend/app/routers/events.py`

```python
@router.get("/stream")
async def stream_events(
    user_id: str = Query(..., description="User ID for event channel subscription"),
) -> EventSourceResponse:
    with logfire.span(
        "api:sse_stream",
        user_id=user_id,
    ):
        return EventSourceResponse(
            _event_generator(user_id),
            media_type="text/event-stream",
        )
```

**Note:** The span will be short-lived (just the response setup), but the generator spans inside will show the full connection duration.

### Phase 2: Enable Redis Auto-Instrumentation (Priority: MEDIUM)

Add Logfire's built-in Redis instrumentation for all Redis operations:

**File:** `apps/marketing-agent/backend/app/main.py`

```python
# Add to existing Logfire configuration
logfire.instrument_redis(
    capture_statement=False,  # Don't capture commands (may contain sensitive data)
)
```

**Benefit:** All Redis operations (GET, SET, PUBLISH, SUBSCRIBE) will automatically get spans without manual instrumentation.

### Phase 3: Qdrant Instrumentation (Priority: MEDIUM)

Add custom spans for vector operations since there's no built-in Qdrant instrumentation:

**File:** `apps/marketing-agent/backend/app/qdrant_repository.py`

```python
import logfire

async def upsert_point(self, collection: str, point: models.PointStruct) -> str:
    with logfire.span(
        "qdrant:upsert",
        collection=collection,
        point_id=str(point.id),
    ) as span:
        result = await self.client.upsert(collection, [point])
        span.set_attribute("status", result.status)
        return str(point.id)

async def search(self, collection: str, vector: list[float], limit: int = 10):
    with logfire.span(
        "qdrant:search",
        collection=collection,
        limit=limit,
    ) as span:
        results = await self.client.search(collection, vector, limit=limit)
        span.set_attribute("results_count", len(results))
        return results
```

### Phase 4: Enhanced State Recovery Spans (Priority: LOW)

Improve the spans in the new state recovery endpoints (ULT-341):

**File:** `apps/marketing-agent/backend/app/routers/agents.py`

Current spans have minimal context. Enhance with:
- `workflow_count` on `/agents/active`
- `workflow_status` on `/agents/{workflow_id}/state`
- Query timing for Temporal operations

---

## Implementation Order

| Phase | Description | Effort | Impact |
|-------|-------------|--------|--------|
| **1.1** | Instrument publish_event_activity | 30 min | HIGH - Core visibility |
| **1.2** | Instrument SSE event generator | 45 min | HIGH - Connection visibility |
| **1.3** | SSE endpoint span | 15 min | MEDIUM - Entry point |
| **2** | Enable logfire.instrument_redis() | 10 min | MEDIUM - Auto coverage |
| **3** | Qdrant custom spans | 1 hour | MEDIUM - Vector ops visibility |
| **4** | State recovery enhancements | 30 min | LOW - Polish |

**Total Estimated Effort:** ~3 hours

---

## Expected Trace Flow After Implementation

```text
HTTP Request: POST /v1/search/query
└── api:initiate_web_search (FastAPI span)
    └── temporal:start_workflow
        └── SearchWorkflow.run (Temporal span)
            ├── search_agent:run (Pydantic AI span)
            │   └── POST litellm.svc (httpx span)
            ├── redis:publish_event [NEW] (event_type="searching")
            │   └── subscribers=1
            ├── redis:publish_event [NEW] (event_type="candidates_found")
            │   └── subscribers=1
            └── redis:publish_event [NEW] (event_type="completed")
                └── subscribers=1

SSE Connection: GET /events/stream
└── sse:connection [NEW] (user_id="dev-user")
    ├── sse:event_received [NEW] (agent_id="search-abc", event_type="searching")
    ├── sse:event_received [NEW] (agent_id="search-abc", event_type="candidates_found")
    └── sse:event_received [NEW] (agent_id="search-abc", event_type="completed")
```

---

## Metrics & Alerts (Future Enhancement)

Once instrumentation is in place, we can set up:

1. **Event publish latency** - Alert if Redis publish > 100ms
2. **SSE connection count** - Track concurrent connections
3. **Zero subscribers** - Alert when events published with 0 listeners
4. **Event throughput** - Events/second per user

---

## Questions for Review

1. **Capture statements?** Should we enable `capture_statement=True` for Redis pub/sub? Events are already logged, but this would add command details to spans.

2. **Qdrant priority?** Is vector operation visibility important for this iteration, or defer to Phase 5?

3. **Frontend Logfire?** Should we add browser-side Logfire traces via the existing `/v1/client-traces` proxy endpoint?

4. **Alert thresholds?** What latency thresholds should trigger alerts for pub/sub operations?

---

## References

- [Logfire Redis Documentation](https://logfire.pydantic.dev/docs/integrations/databases/redis/)
- [Logfire Custom Spans](https://logfire.pydantic.dev/docs/reference/api/logfire/)
- [ULT-332: Fix Logfire trace grouping](https://linear.app/ultrathink-solutions/issue/ULT-332)
- [ULT-337: Multiplexed Event Bus Architecture](https://linear.app/ultrathink-solutions/issue/ULT-337)
- [ULT-288: Complete observability instrumentation](https://linear.app/ultrathink-solutions/issue/ULT-288)

### docs/worktracking/2026-02-12-openclaw-chief-of-staff-deployment.md

# OpenClaw + Axon Platform Convergence Plan

**Date:** 2026-02-12 (updated 2026-02-13)
**Status:** Architecture Finalized — Ready for Implementation
**Linear Epic:** TBD (create before starting work)
**Project:** Axon Platform Infrastructure

---

## Table of Contents

- [Vision: Three-Layer Convergence](#vision-three-layer-convergence)
- [Requirements](#requirements)
- [What is OpenClaw?](#what-is-openclaw)
- [Why OpenClaw for Ultrathink Solutions](#why-openclaw-for-ultrathink-solutions)
- [Infrastructure Fit: Dev Server Assessment](#infrastructure-fit-dev-server-assessment)
- [Convergence Architecture](#convergence-architecture)
- [Bidirectional Webhook Bridge](#bidirectional-webhook-bridge)
- [Shared Memory Bridge](#shared-memory-bridge)
- [Dual-Interface Design Pattern](#dual-interface-design-pattern)
- [Agent Design](#agent-design)
- [LiteLLM Integration & Cost Management](#litellm-integration-cost-management)
- [Claude Code Max Subscription Strategy](#claude-code-max-subscription-strategy)
- [MCP Tool Integration](#mcp-tool-integration)
- [External Service Integrations](#external-service-integrations)
- [Claude Code Rules & Skills Portability](#claude-code-rules-skills-portability)
- [Proactive Behavior: Cron & Heartbeat System](#proactive-behavior-cron-heartbeat-system)
- [Security Hardening](#security-hardening)
- [Implementation Phases](#implementation-phases)
- [Gaps & Open Questions](#gaps-open-questions)
- [References & Sources](#references-sources)

---

## Vision: Three-Layer Convergence

This plan deploys OpenClaw as the **channel layer** for Ultrathink's Axon platform, creating a unified system where AI agents are reachable from messaging surfaces (Slack, WhatsApp) AND the web UI — with the same orchestration backbone (Temporal), the same memory (Mem0), the same tools (MCP servers), and the same observability (Langfuse/LiteLLM).

The key architectural insight: **OpenClaw owns channels. Axon owns orchestration. Neither subsumes the other.** They communicate through a well-defined contract — REST for commands, webhooks for events, Mem0 REST API for shared memory.

```text
┌─────────────────────────────────────────────────────────────────┐
│  CHANNEL LAYER (OpenClaw Gateway)                                │
│  Slack, WhatsApp, iMessage, Voice — always-on, proactive         │
│                                                                   │
│  Owns: channel management, session routing, cron triggers,       │
│        conversational interface, delivery of workflow events      │
│  Does NOT own: orchestration, durable execution, memory          │
└──────────────────────────┬──────────────────────────────────────┘
                           │ REST + Webhooks (bidirectional)
┌──────────────────────────▼──────────────────────────────────────┐
│  ORCHESTRATION LAYER (Axon Platform)                             │
│  Temporal workflows, DAPERL, MCP tools, Langfuse                 │
│                                                                   │
│  Owns: durable workflow execution, approval gates, tool          │
│        execution via MCP, memory (Mem0), observability,          │
│        cost control, webhook callbacks to channel layer          │
│  Does NOT own: channels, messaging surfaces, voice               │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│  WEB UI LAYER (Next.js)                                          │
│  Rich plan review, campaign dashboards, document management      │
│                                                                   │
│  Owns: structured forms, AG-UI streaming chat, visual plan       │
│        review, campaign analytics dashboards                     │
│  Parallel channel to OpenClaw, not subordinate to it             │
└─────────────────────────────────────────────────────────────────┘
```

This is **composition, not extraction** — we run OpenClaw as a whole process to get free upgrades, community skills (5,700+ on ClawHub), and security patches, then integrate at the API layer.

---

## Requirements

### Business Goals

The founder of Ultrathink Solutions needs a proactive AI assistant ("Chief of Staff") that:

1. **Coordinates across domains** — marketing, engineering, sales, operations
2. **Learns priorities** over time and proactively suggests actions based on business goals
3. **Is always-on** — available via messaging (Slack, WhatsApp) 24/7, not just during active coding sessions
4. **Has access to all business tools** — Google Drive, Gmail, Calendar, HubSpot, Apollo, LinkedIn, Google Analytics, Search Console, Linear
5. **Can delegate coding tasks** to Claude Code (preserving existing plugins, skills, and rules)
6. **Manages marketing workflows** — blog posts, campaign landing pages, LinkedIn/Google Ads, email sequences, analytics queries
7. **Bridges to Axon orchestration** — can trigger DAPERL workflows, receive approval requests, and relay results back through messaging channels

### Technical Requirements

1. **Use Claude Code Max subscription** for coding work (not API keys — subscription covers heavy coding usage)
2. **Route non-coding LLM calls through LiteLLM** for centralized cost tracking, budgeting via virtual keys, and Langfuse observability
3. **Reuse existing MCP servers** deployed in k8s (Apollo, LinkedIn, Google Analytics) without duplicating infrastructure
4. **No per-agent OAuth** — MCP servers handle auth server-side via Kubernetes secrets
5. **Maintain all existing Claude Code configuration** — CLAUDE.md rules, AGENTS.md, feature-dev plugin, frontend-design plugin, pyright-lsp, Linear MCP, tessl library docs
6. **Deploy on existing dev-server** (Hetzner AX41-NVMe, NixOS, 64GB RAM) — no new infrastructure
7. **Bidirectional integration with Axon** — OpenClaw triggers Temporal workflows AND receives workflow events (approval requests, completion notifications) via webhooks
8. **Shared memory** — OpenClaw agents access the same Mem0 memory store used by Axon agents, enabling cross-system context continuity

### Desired Agent Capabilities

| Capability | Priority | Agent | Integration |
|-----------|----------|-------|-------------|
| Morning briefing (email, calendar, deals, issues) | P0 | Chief of Staff | Direct (OpenClaw tools) |
| Proactive lead monitoring (HubSpot + email) | P0 | Chief of Staff | Direct (OpenClaw tools) |
| Weekly strategy memo | P0 | Chief of Staff | Direct (OpenClaw tools) |
| Company research (Apollo enrichment, job postings) | P0 | Marketing | MCP + Axon REST API |
| Google Analytics reporting | P0 | Marketing | MCP (GA server) |
| **ABM campaign orchestration** | **P0** | **Marketing** | **Axon webhook bridge** |
| **Workflow approval via Slack/WhatsApp** | **P0** | **Chief of Staff** | **Axon webhook bridge** |
| Blog post generation | P1 | Content | Direct (OpenClaw tools) |
| LinkedIn ad campaign management | P1 | Marketing | MCP (LinkedIn server) |
| Landing page creation | P1 | Content | Direct (OpenClaw tools) |
| Email sequence generation | P1 | Content | Direct (OpenClaw tools) |
| Feature development (via Claude Code) | P0 | Coding | Claude Code subprocess |
| PR reviews (via Claude Code) | P1 | Coding | Claude Code subprocess |
| Google Ads campaign management | P2 | Marketing | MCP (future server) |
| Search Console analysis | P2 | Marketing | MCP (future server) |

---

## What is OpenClaw?

OpenClaw is an open-source AI agent framework (formerly "Clawdbot", then "Moltbot") that runs locally and connects to messaging platforms. Created by Peter Steinberger (PSPDFKit founder), it launched November 2025 and has 145,000+ GitHub stars as of February 2026 ([Creati.ai, Feb 2026](https://creati.ai/ai-news/2026-02-11/openclaw-open-source-ai-agent-viral-145k-github-stars/)).

**Key differentiators from chatbots:**
- **Always-on daemon** — runs as a gateway process, not per-session
- **Persistent memory** — remembers context across days/weeks/months via SOUL.md, USER.md, memory.md, and daily session logs
- **Multi-channel** — Slack, WhatsApp, Discord, Telegram, iMessage, email
- **Multi-agent** — isolated agents with separate workspaces, tools, and memory ([OpenClaw Multi-Agent Docs](https://docs.openclaw.ai/concepts/multi-agent))
- **Proactive** — cron jobs trigger scheduled tasks without user prompting ([OpenClaw Cron Docs](https://docs.openclaw.ai/automation/cron-jobs))
- **Bring your own model** — supports any OpenAI-compatible API, including LiteLLM proxies ([OpenClaw LiteLLM Provider](https://docs.openclaw.ai/providers/litellm))
- **Skill ecosystem** — 5,700+ skills on ClawHub registry ([ClawHub](https://github.com/openclaw/clawhub))
- **Webhook ingress** — external systems can trigger agent actions via authenticated HTTP endpoints ([OpenClaw Webhook Docs](https://docs.openclaw.ai/automation/webhook))

**Architecture:** OpenClaw runs a "Gateway" process that connects to messaging apps, routes inbound messages to agents via bindings (most-specific match wins), invokes tools, and sends responses. Each agent has its own workspace, state directory, auth profiles, and session store.

---

## Why OpenClaw for Ultrathink Solutions

### The Convergence Thesis

OpenClaw and Axon solve **different halves of the same problem**:

| Dimension | OpenClaw | Axon Platform |
|-----------|----------|---------------|
| **Strength** | Channel accessibility (Slack, WhatsApp, voice) | Workflow orchestration (Temporal, DAPERL) |
| **Interface** | Chat (messaging surfaces) | Web UI (Next.js + AG-UI) |
| **Execution model** | Conversational, ad-hoc, fire-and-forget | Durable, phased, human-in-the-loop |
| **Memory** | Per-agent session files (JSONL) | Mem0 hybrid (Qdrant + Neo4j + Redis) |
| **Tool access** | MCP adapter plugin | PydanticAI MCPServerStreamableHTTP |
| **Scheduling** | Cron jobs | Temporal schedules |
| **Approval flow** | Chat-based (no durability guarantee) | Temporal signals (survives crashes) |

**The convergence makes both systems stronger:**

- OpenClaw gains **durable orchestration** — when you say "research Nordstrom for ABM" in Slack, a Temporal workflow handles the multi-phase execution with retries and crash recovery
- Axon gains **channel reach** — approval requests and campaign results are delivered to wherever you are (Slack, WhatsApp, phone), not just the web UI
- Both systems share **unified memory** — what the ABM agent learns about a company is available to the chief-of-staff agent in Slack
- Both systems share **unified observability** — every LLM call from either system appears in the same Langfuse dashboard

### Why Composition, Not Extraction

OpenClaw's gateway cannot be cleanly extracted from its codebase — channels, sessions, and the agent runtime are deeply coupled across ~70 interdependent source directories. Running OpenClaw as a **whole process** (systemd service) and integrating via REST/webhooks provides:

1. **Free upgrades** — `npm update -g openclaw@latest` brings new features, security patches, and channel improvements
2. **Community ecosystem** — 5,700+ ClawHub skills (Google Workspace, HubSpot, coding-agent)
3. **Active security maintenance** — critical given CVE-2026-25253 and the 42,900 exposed instances found in February 2026
4. **Clean separation of concerns** — OpenClaw doesn't need to understand Temporal; Axon doesn't need to understand Baileys

### Cost Model

OpenClaw itself is free and open-source. Costs come from:
- LLM API usage (routed through LiteLLM with per-agent budget caps)
- Claude Code Max subscription (for coding tasks — already paid for)
- No additional infrastructure (runs on existing dev-server)

---

## Infrastructure Fit: Dev Server Assessment

### Server Specifications

| Component | Specification |
|-----------|---------------|
| Server | Hetzner AX41-NVMe (Finland) |
| CPU | AMD Ryzen 5 3600 (6c/12t) |
| RAM | 64GB DDR4 ECC |
| Storage | 2x 512GB NVMe (RAID1) |
| Network | 1 Gbit/s + Tailscale mesh |
| OS | NixOS (fully declarative) |
| Cost | ~EUR 50/month |

### Resource Budget

OpenClaw recommends ~8GB RAM per concurrent agent ([OpenClaw Multi-Agent Docs](https://docs.openclaw.ai/concepts/multi-agent)).

| Consumer | Estimated RAM |
|----------|--------------|
| Existing k8s workloads (all pods) | ~15-20GB |
| OpenClaw Gateway + 4 agents | ~32GB |
| **Available headroom** | ~12-17GB |
| **Total server RAM** | 64GB |

Comfortable fit. No new infrastructure needed.

### Security Posture

The dev-server is already hardened beyond what 93% of OpenClaw deployments have ([Security Boulevard, Feb 2026](https://securityboulevard.com/2026/02/42900-openclaw-exposed-control-panels-and-why-you-should-care/)):

- **SSH is Tailscale-only** — port 22 blocked on public IP
- **NixOS firewall** — only UDP 41641 (WireGuard) open publicly
- **k3s CNI trusted** — `cni0`, `flannel.1` in `trustedInterfaces`
- **SOPS secrets** — no plaintext credentials on disk
- **No public-facing services** — all access via Tailscale MagicDNS

OpenClaw bound to `loopback` on this server means it's only accessible via Tailscale SSH tunnel — completely invisible to the public internet.

### Deployment Approach: Standalone Systemd Service

**Decision:** Run OpenClaw directly on the dev-server as a systemd service, **outside k3s**.

**Reasoning:**
- OpenClaw is designed as a long-running local daemon, not a containerized microservice
- NixOS systemd integration is clean — declare it like k3s and Tailscale
- Simpler than containerizing (OpenClaw's Docker mode has quirks with volume mounts)
- Can still reach k8s services via ClusterIP (same machine)

```text
Dev Server (NixOS)
├── k3s (systemd) ← existing app workloads
│   ├── marketing-agent (backend/frontend/worker)
│   ├── Temporal, Langfuse, LiteLLM, etc.
│   ├── MCP servers (Apollo, LinkedIn, GA)
│   └── Mem0 REST API (new — exposes shared memory)
│
├── OpenClaw Gateway (systemd) ← NEW
│   ├── Agent: chief-of-staff
│   ├── Agent: marketing
│   ├── Agent: content
│   └── Agent: coding
│
└── Tailscale (systemd) ← secures everything
```

---

## Convergence Architecture

### System Interaction Diagram

```text
┌──────────────────────────────────────────────────────────────────────┐
│  YOUR DEVICES (Laptop/Phone)                                          │
│                                                                        │
│  Slack ─────┐                          ┌─── Web UI (localhost:3000)   │
│  WhatsApp ──┤  Proactive alerts,       │    Plan review, dashboards,  │
│  Email ─────┘  approvals, briefings    │    AG-UI chat, analytics     │
└──────────────────────┬─────────────────┼────────────────────────────┘
                       │                  │
     ┌─────────────────▼──────┐   ┌──────▼──────────────────┐
     │  OPENCLAW GATEWAY       │   │  NEXT.JS FRONTEND       │
     │  (systemd, port 18789)  │   │  (k8s, port 3000)       │
     │                         │   │                          │
     │  Chief of Staff agent   │   │  AG-UI streaming chat    │
     │  Marketing agent        │   │  Campaign management     │
     │  Content agent          │   │  Document ingestion      │
     │  Coding agent           │   │  Plan review UI          │
     └────────┬───────┬────────┘   └──────┬──────────────────┘
              │       │                    │
              │       │ POST /hooks/agent  │
              │       │ (webhook callback) │
              │       ▲                    │
     ┌────────▼───────┼────────────────────▼──────────────────────────┐
     │  AXON PLATFORM BACKEND (k8s)                                    │
     │                                                                  │
     │  ┌──────────────────────────────────────────────────────────┐   │
     │  │  FastAPI (port 8000)                                      │   │
     │  │  POST /v1/abm/campaigns         ← start workflow         │   │
     │  │  GET  /v1/abm/campaigns/:id     ← check progress         │   │
     │  │  GET  /v1/abm/campaigns/:id/plan ← get plan for review   │   │
     │  │  POST /v1/abm/campaigns/:id/approve ← send approval      │   │
     │  │  POST /v1/chat/completions      ← AG-UI chat endpoint    │   │
     │  │  GET  /v1/events/stream         ← SSE event bus          │   │
     │  └──────────────────────┬───────────────────────────────────┘   │
     │                         │                                        │
     │  ┌──────────────────────▼───────────────────────────────────┐   │
     │  │  Temporal Workers                                         │   │
     │  │  DAPERL Workflow: Detection → Analysis → Planning →       │   │
     │  │    Plan Review → [APPROVAL GATE] → Execution → Reporting │   │
     │  │                        │                                  │   │
     │  │                   On approval gate:                       │   │
     │  │                   1. Persist to Postgres                  │   │
     │  │                   2. Emit SSE event (web UI)              │   │
     │  │                   3. POST to OpenClaw webhook (Slack)     │   │
     │  │                   4. Wait for signal                      │   │
     │  └──────────────────────────────────────────────────────────┘   │
     │                                                                  │
     │  ┌──────────────────────────────────────────────────────────┐   │
     │  │  Shared Infrastructure                                    │   │
     │  │  LiteLLM (unified model gateway + cost tracking)         │   │
     │  │  Langfuse (observability for both Axon and OpenClaw)     │   │
     │  │  Mem0 REST API (shared memory for all agents)            │   │
     │  │  MCP Servers (Apollo, LinkedIn, GA, HubSpot, Linear)     │   │
     │  │  Postgres, Qdrant, Neo4j, Redis                          │   │
     │  └──────────────────────────────────────────────────────────┘   │
     └─────────────────────────────────────────────────────────────────┘
```

### Integration Contracts

The two systems communicate through three well-defined contracts:

| Contract | Direction | Protocol | Purpose |
|----------|-----------|----------|---------|
| **REST API** | OpenClaw → Axon | HTTP POST/GET | Trigger workflows, query status, send approvals |
| **Webhook Bridge** | Axon → OpenClaw | HTTP POST to `/hooks/agent` | Deliver approval requests, completion events, alerts |
| **Mem0 REST API** | OpenClaw → Mem0 | HTTP POST/GET | Search and add shared memories |

---

## Bidirectional Webhook Bridge

### The Problem

Without a bridge, these two systems are disconnected islands:

```text
User (Slack) → "Research Nordstrom for ABM"
    → OpenClaw → POST /v1/abm/campaigns → Temporal workflow starts
    → Workflow runs Detection → Analysis → Planning
    → Workflow reaches approval gate
    → ??? How does the user in Slack find out?
    → ??? How does their Slack reply become a Temporal signal?
```

### The Solution: Webhook Bridge via Temporal Activity + OpenClaw `/hooks/agent`

OpenClaw's webhook API ([OpenClaw Webhook Docs](https://docs.openclaw.ai/automation/webhook)) exposes `POST /hooks/agent` which runs an isolated agent turn and delivers the response to a specified messaging channel. This is the key integration point.

When a Temporal workflow reaches an approval gate, it:
1. Persists the plan to Postgres (for the web UI)
2. Emits an SSE event (for the web UI's real-time updates)
3. **Calls a Temporal activity that POSTs to OpenClaw's webhook** (for Slack/WhatsApp delivery)
4. Waits for a Temporal signal (from either the web UI or OpenClaw)

When the user responds in Slack, OpenClaw's chief-of-staff agent:
1. Recognizes the approval intent from the conversational context
2. Calls the `approve_campaign` tool (which POSTs to Axon's REST API)
3. Axon's REST API sends the Temporal signal, resuming the workflow
4. The workflow completion triggers another webhook back to OpenClaw for result delivery

### Architecture

```text
                    APPROVAL REQUEST FLOW
                    ─────────────────────

Temporal Workflow                    OpenClaw Gateway
┌─────────────────┐                 ┌─────────────────┐
│ Planning phase   │                │                  │
│ completes        │                │                  │
│                  │                │                  │
│ ┌──────────────┐ │  HTTP POST     │ ┌──────────────┐ │    Slack
│ │ notify_       │─┼──────────────►│ │ /hooks/agent │─┼───► DM
│ │ channel_      │ │ /hooks/agent  │ │              │ │
│ │ activity      │ │               │ │ agent:       │ │
│ └──────────────┘ │               │ │ chief-of-    │ │
│                  │               │ │ staff        │ │
│ ┌──────────────┐ │               │ └──────────────┘ │
│ │ wait_        │ │               │                  │
│ │ condition()  │ │               │                  │
│ │ (paused)     │ │               └─────────────────┘
│ └──────────────┘ │
└─────────────────┘

                    APPROVAL RESPONSE FLOW
                    ──────────────────────

User (Slack)                OpenClaw Agent              Axon REST API
┌──────────┐               ┌──────────────┐            ┌──────────────┐
│ "Approve  │               │ Chief of     │            │              │
│  the plan │──────────────►│ Staff agent  │            │              │
│  for      │               │              │  POST      │ approve_     │
│  Nordstrom│               │ Calls        │──────────►│ campaign()   │
│  "        │               │ approve_     │            │              │
│           │               │ campaign     │            │ Sends        │
│           │               │ tool         │            │ Temporal     │
│           │               │              │            │ signal       │
└──────────┘               └──────────────┘            └──────┬───────┘
                                                              │
                                                              ▼
                                                       Workflow resumes
                                                       Execution phase
                                                              │
                                                              ▼
                                                       notify_channel_
                                                       activity (again)
                                                              │
                                                              ▼
                                                       OpenClaw webhook
                                                              │
                                                              ▼
                                                       Slack: "Campaign
                                                       complete. 3 accounts
                                                       enrolled."
```

### Implementation: Temporal Notification Activity

This activity sends workflow events to OpenClaw's webhook endpoint for delivery to messaging channels. It follows Temporal best practices for external notifications: idempotent, retriable, with circuit breaker protection ([Temporal Workflow Orchestration](https://james-carr.org/posts/2026-01-29-temporal-workflow-orchestration/), [Webhook Best Practices](https://notigrid.com/blog/webhooks-for-custom-integrations)).

```python
# apps/marketing-agent/backend/app/activities/channel_notification.py

import httpx
from temporalio import activity
from pydantic import BaseModel

class ChannelNotificationInput(BaseModel):
    """Input for notifying an external messaging channel via OpenClaw webhook."""
    message: str
    agent_id: str = "chief-of-staff"
    channel: str = "slack"
    to: str  # Slack channel ID, phone number, etc.
    workflow_id: str  # For correlation
    event_type: str  # "approval_required", "execution_complete", "error"
    model: str = "sonnet"
    thinking: str = "low"

@activity.defn
async def notify_channel_activity(input: ChannelNotificationInput) -> dict:
    """
    Send a notification to a messaging channel via OpenClaw's webhook API.

    This activity is idempotent — OpenClaw's /hooks/agent returns 202 and
    processes asynchronously, so retries are safe.

    References:
    - OpenClaw Webhook Docs: https://docs.openclaw.ai/automation/webhook
    - Temporal Activity Best Practices: https://docs.temporal.io/activities
    """
    openclaw_url = activity.info().heartbeat_details or settings.openclaw_webhook_url
    hook_token = settings.openclaw_hook_token

    payload = {
        "message": input.message,
        "agentId": input.agent_id,
        "deliver": True,
        "channel": input.channel,
        "to": input.to,
        "model": input.model,
        "thinking": input.thinking,
        "wakeMode": "now",
        # Include workflow context so the agent can reference it
        "sessionKey": f"hook:workflow:{input.workflow_id}",
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            f"{openclaw_url}/hooks/agent",
            json=payload,
            headers={
                "Authorization": f"Bearer {hook_token}",
                "Content-Type": "application/json",
                "X-Idempotency-Key": f"{input.workflow_id}:{input.event_type}",
            },
        )
        response.raise_for_status()

    return {"status": "accepted", "workflow_id": input.workflow_id}
```

### Integration into DAPERL Workflow

Add the notification call at the approval gate in the existing `_handle_plan_review` method:

```python
# In daperl_workflow.py, after setting _awaiting_plan_approval = True

# Notify external channels (Slack/WhatsApp via OpenClaw)
if input_data.notify_channel:
    plan_summary = self._format_plan_for_chat(self._plan)
    await workflow.execute_activity(
        notify_channel_activity,
        args=[ChannelNotificationInput(
            message=(
                f"Campaign '{input_data.campaign_name}' needs your approval.\n\n"
                f"**{len(self._plan.actions)} actions** planned for "
                f"{len(input_data.targets)} target(s).\n\n"
                f"{plan_summary}\n\n"
                f"Reply 'approve', 'reject', or 'replan with [feedback]'.\n"
                f"Or review in detail at {settings.frontend_url}/campaigns/{workflow_id}"
            ),
            workflow_id=workflow.info().workflow_id,
            event_type="approval_required",
            channel=input_data.notify_channel,
            to=input_data.notify_to,
        )],
        start_to_close_timeout=datetime.timedelta(seconds=30),
        retry_policy=RetryPolicy(
            initial_interval=datetime.timedelta(seconds=2),
            maximum_interval=datetime.timedelta(seconds=30),
            backoff_coefficient=2.0,
            maximum_attempts=3,
        ),
    )
```

### OpenClaw Skill: Axon API Bridge

The OpenClaw agent needs tools to interact with the Axon REST API. This is implemented as an OpenClaw workspace skill:

```markdown
# ~/.openclaw/workspace-chief-of-staff/skills/axon-api/SKILL.md
---
name: axon-api-bridge
description: Bridge to Axon Platform REST API for ABM campaigns and workflow management
metadata:
  openclaw:
    emoji: 🔗
---

# Axon Platform API Bridge

You have access to the Axon Platform backend for ABM campaign orchestration.

## Available Operations

### Start a Campaign
```bash
curl -X POST "${AXON_API_URL}/v1/abm/campaigns" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["nordstrom.com", "macys.com"],
    "campaign_name": "Retail Q1 2026",
    "user_id": "nick",
    "require_approval": true,
    "notify_channel": "slack",
    "notify_to": "SLACK_USER_ID"
  }'
```

### Check Campaign Progress
```bash
curl "${AXON_API_URL}/v1/abm/campaigns/${WORKFLOW_ID}?user_id=nick"
```

### Get Plan for Review
```bash
curl "${AXON_API_URL}/v1/abm/campaigns/${WORKFLOW_ID}/plan?user_id=nick"
```

### Approve/Reject Plan
```bash
curl -X POST "${AXON_API_URL}/v1/abm/campaigns/${WORKFLOW_ID}/approve" \
  -H "Content-Type: application/json" \
  -d '{
    "decision": "approve",
    "approver_id": "nick",
    "feedback": "Looks good, proceed"
  }'
```

## Approval Handling

When you receive a message about a campaign needing approval:
1. Parse the workflow_id from the message context
2. Fetch the plan with the "Get Plan for Review" endpoint
3. Present a clear summary to the user
4. When the user responds with their decision, call the approve endpoint
5. Confirm the action was taken

Valid decisions: "approve", "reject", "replan"
If "replan", include the user's feedback in the feedback field.

### Webhook Configuration in OpenClaw

```json5
// ~/.openclaw/openclaw.json — hooks section
{
  hooks: {
    enabled: true,
    token: "${OPENCLAW_HOOK_TOKEN}",
    path: "/hooks",
    defaultSessionKey: "hook:ingress",
    allowRequestSessionKey: true,
    allowedSessionKeyPrefixes: ["hook:workflow:"],
    allowedAgentIds: ["chief-of-staff"],
  },
}
```

### DAPERLInput Extension

Add notification fields to the workflow input so callers can specify where to deliver events:

```python
class DAPERLInput(BaseModel):
    domain: str
    targets: list[str]
    user_id: str
    require_approval: bool = True
    config: dict[str, Any] = {}

    # Channel notification (new fields for convergence)
    notify_channel: str | None = None  # "slack", "whatsapp", "telegram"
    notify_to: str | None = None  # Channel-specific recipient ID
    campaign_name: str | None = None  # Human-readable name for notifications
```

---

## Shared Memory Bridge

### The Problem

Without shared memory, the two systems develop **context amnesia**:

- OpenClaw's chief-of-staff learns you care about retail vertical → stores in `memory.md`
- Axon's ABM agent scores retail accounts → stores in Mem0 (Qdrant + Neo4j)
- Neither system knows what the other learned
- The chief-of-staff can't reference last week's ABM research in a morning briefing
- The ABM agent can't leverage strategic priorities discussed in Slack

### The Solution: Mem0 REST API as Shared Memory Layer

Mem0 provides a [REST API](https://docs.mem0.ai/open-source/features/rest-api) with CRUD endpoints for memories filtered by `user_id` and `agent_id`. By deploying the Mem0 REST server in k8s (pointing at the existing Qdrant + Neo4j infrastructure) and writing an OpenClaw skill that queries it, both systems share the same memory.

**Key design decision:** Mem0 becomes the **system of record** for cross-agent memory. OpenClaw's native `memory.md` still handles agent-local session notes, but anything that should persist across systems goes through Mem0.

### Architecture

```text
OpenClaw Agent                     Mem0 REST API                    Axon Agent
┌──────────────┐                  ┌──────────────┐                ┌──────────────┐
│ "What do we  │    GET /memories │              │                │ ABM workflow  │
│  know about  │    /search?      │   Qdrant     │  POST /memories│ researches    │
│  Nordstrom?" │────────────────►│   (vectors)  │◄───────────────│ Nordstrom     │
│              │                  │              │                │              │
│ Gets:        │◄────────────────│   Neo4j      │                │ Stores:       │
│ - ICP score  │  Memory results  │   (graph)    │                │ - Enrichment  │
│ - AI signals │                  │              │                │ - Score: 87   │
│ - Contacts   │                  │   Redis      │                │ - AI signals  │
│              │                  │   (cache)    │                │              │
│ POST /memories                  │              │                │              │
│ "Nick prefers │────────────────►│              │────────────────►│ Gets:         │
│  retail"      │  Add memory     │              │  Search query   │ "Focus on     │
│              │                  │              │                │  retail"       │
└──────────────┘                  └──────────────┘                └──────────────┘
```

### Mem0 REST API Deployment

Deploy the Mem0 REST server as a k8s service pointing at the existing infrastructure:

```yaml
# charts/custom/mem0-api/values.yaml
replicaCount: 1
image:
  repository: mem0ai/rest-server
  tag: "latest"
env:
  MEM0_VECTOR_STORE_PROVIDER: qdrant
  MEM0_VECTOR_STORE_URL: http://qdrant.qdrant.svc.cluster.local:6333
  MEM0_GRAPH_STORE_PROVIDER: neo4j
  MEM0_GRAPH_STORE_URL: bolt://neo4j.neo4j.svc.cluster.local:7687
  MEM0_LLM_PROVIDER: openai
  MEM0_LLM_BASE_URL: http://dev-stack-litellm.litellm.svc.cluster.local:4000
  MEM0_LLM_API_KEY: ${LITELLM_MEM0_KEY}
service:
  port: 8000
  clusterIP: mem0-api.mem0.svc.cluster.local
```

**Important:** The Mem0 REST API has no built-in auth ([Mem0 REST API Docs](https://docs.mem0.ai/open-source/features/rest-api)). Since it's only accessible within the k8s cluster and via the loopback network (OpenClaw runs on the same machine), this is acceptable for internal use. Add a network policy restricting access to the `marketing-agent` and `default` namespaces.

### OpenClaw Skill: Shared Memory

```markdown
# ~/.openclaw/workspace-chief-of-staff/skills/shared-memory/SKILL.md
---
name: shared-memory
description: Access the shared Axon memory system (Mem0) for cross-agent context
metadata:
  openclaw:
    emoji: 🧠
---

# Shared Memory (Mem0)

You have access to Ultrathink's shared memory system. Use it to recall
context from previous interactions, ABM research, campaign results,
and strategic decisions — regardless of which agent or system created
the memory.

## Search memories

```bash
curl -s "${MEM0_API_URL}/memories/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "your search query", "user_id": "nick", "limit": 10}'
```

## Add a memory

When you learn something important about the business, a client, a
strategy, or a preference, store it for future reference:

```bash
curl -s -X POST "${MEM0_API_URL}/memories" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "the context"},
      {"role": "assistant", "content": "the insight or fact to remember"}
    ],
    "user_id": "nick",
    "agent_id": "chief-of-staff"
  }'
```

## When to use shared memory

- **Always search** before answering questions about companies, campaigns,
  or strategic context
- **Always store** significant business decisions, user preferences,
  campaign outcomes, and ICP learnings
- Memories from ABM research (scored companies, contact mappings) are
  stored by the marketing-agent backend — search for them here
- Your local memory.md is for session-specific notes; Mem0 is for
  durable cross-system knowledge
```

### Memory Scoping Strategy

| Memory Type | Store | Scope | Example |
|-------------|-------|-------|---------|
| Business context, preferences | Mem0 | `user_id: "nick"` | "Prefers retail vertical for ABM" |
| ABM research results | Mem0 | `user_id: "nick", agent_id: "abm-agent"` | "Nordstrom scored 87/100" |
| Campaign outcomes | Mem0 | `user_id: "nick", agent_id: "abm-agent"` | "Q4 campaign: 12% reply rate" |
| Agent session notes | OpenClaw `memory.md` | Per-agent workspace | "Last conversation about hiring" |
| Tool usage patterns | OpenClaw `memory.md` | Per-agent workspace | "User prefers Sonnet for research" |

---

## Dual-Interface Design Pattern

### Principle: Two First-Class Frontends, One Backend

Both the web UI (Next.js) and messaging channels (OpenClaw) are **equal-status interfaces** to the same Axon backend. Neither is subordinate to the other.

This follows the emerging pattern described in the AG-UI specification: "any client that understands the protocol can talk to any agent that follows it — web app, CLI, Slack bot, mobile app" ([AG-UI Protocol Docs](https://docs.ag-ui.com/), [CopilotKit AG-UI Blog](https://webflow.copilotkit.ai/blog/introducing-ag-ui-the-protocol-where-agents-meet-users)).

| Scenario | Best Interface | Why |
|----------|---------------|-----|
| Review a 15-action ABM plan with per-account scoring | **Web UI** | Rich tables, expandable sections, inline editing |
| Quick approval of a low-risk campaign | **Slack** | "Approve" is one word; no context switch |
| Morning briefing while commuting | **WhatsApp** | Phone-native, voice possible |
| Deep campaign analytics review | **Web UI** | Charts, filters, date ranges |
| "What companies did we research last week?" | **Either** | Both can query the same Postgres + Mem0 data |
| Proactive lead alert at 2am | **Slack/WhatsApp** | You're not at your desk |
| Feature development delegation | **Slack** | "Build the landing page for Q1 campaign" → Claude Code |

### Event Routing Matrix

When a workflow state change occurs, the system decides where to deliver notifications:

| Event | Web UI (SSE) | OpenClaw Webhook | Reasoning |
|-------|-------------|-----------------|-----------|
| Workflow started | Yes | No | User just triggered it; they know |
| Phase transition (Detection → Analysis) | Yes | No | Progress visible in UI; low urgency |
| **Plan ready for approval** | **Yes** | **Yes** | Critical gate — reach user wherever they are |
| Plan approved/rejected | Yes | No | User initiated; they know |
| **Execution complete** | **Yes** | **Yes** | User wants to know results landed |
| Action failed (non-critical) | Yes | No | Visible in UI; skip-on-failure handles it |
| **Action failed (critical)** | **Yes** | **Yes** | Needs human intervention |
| Cron-triggered briefing | No | **Yes** | Only meaningful in messaging |

### Implementation: Event Router

Add a lightweight router that fans out workflow events to both surfaces:

```python
# apps/marketing-agent/backend/app/events/router.py

WEBHOOK_EVENTS = {
    AgentEventType.AWAITING_APPROVAL,
    AgentEventType.EXECUTION_COMPLETE,
    AgentEventType.CRITICAL_FAILURE,
}

async def route_workflow_event(
    user_id: str,
    agent_id: str,
    event_type: AgentEventType,
    payload: dict,
    notification_config: ChannelNotificationConfig | None = None,
) -> None:
    """
    Route a workflow event to all relevant surfaces.

    Always emits to SSE (web UI). Conditionally sends to OpenClaw
    webhook for events that warrant messaging channel delivery.
    """
    # 1. Always emit to SSE (existing pattern)
    await emit_event(user_id, agent_id, "daperl", event_type, payload)

    # 2. Conditionally notify messaging channels via OpenClaw
    if (
        notification_config
        and notification_config.enabled
        and event_type in WEBHOOK_EVENTS
    ):
        message = format_event_for_chat(event_type, payload)
        await notify_channel_activity(ChannelNotificationInput(
            message=message,
            workflow_id=payload.get("workflow_id", ""),
            event_type=event_type.value,
            channel=notification_config.channel,
            to=notification_config.to,
        ))
```

---

## Agent Design

### Agent Roster

| Agent ID | Role | Model | Sandbox | MCP Access | Key Tools |
|----------|------|-------|---------|------------|-----------|
| `chief-of-staff` | Coordinator, proactive assistant, approval relay | Sonnet 4.5 (LiteLLM) | `ro` workspace | All via delegation | read, sessions, fetch, axon-api, shared-memory |
| `marketing` | Research, analytics, ads | Sonnet 4.5 (LiteLLM) | `rw` workspace | Apollo, LinkedIn, GA, HubSpot | read, write, fetch, mcp-adapter, axon-api, shared-memory |
| `content` | Blog posts, landing pages, copy | Sonnet 4.5 (LiteLLM) | `rw` workspace | None (delegates data needs) | read, write, fetch, shared-memory |
| `coding` | Delegates to Claude Code | Sonnet 4.5 (LiteLLM) | `rw` workspace | None (Claude Code has its own) | exec, read, process |

### Agent Identity Files

Each agent gets its own workspace with identity and instruction files:

```text
~/.openclaw/
├── openclaw.json                          # Main config
├── cron/jobs.json                         # Scheduled tasks
├── workspace-chief-of-staff/
│   ├── SOUL.md                            # Identity: proactive business partner
│   ├── AGENTS.md                          # Operating instructions
│   ├── USER.md                            # Founder context, priorities
│   ├── HEARTBEAT.md                       # What to monitor proactively
│   ├── memory.md                          # Agent-local session notes
│   └── skills/
│       ├── axon-api/SKILL.md              # REST API bridge to Axon platform
│       └── shared-memory/SKILL.md         # Mem0 memory bridge
├── workspace-marketing/
│   ├── SOUL.md                            # Identity: marketing specialist
│   ├── AGENTS.md                          # Tool usage patterns, ICP criteria
│   └── skills/
│       ├── axon-api/SKILL.md              # REST API bridge (campaign operations)
│       └── shared-memory/SKILL.md         # Mem0 memory bridge
├── workspace-content/
│   ├── SOUL.md                            # Identity: content creator, brand voice
│   ├── AGENTS.md                          # Brand guidelines, content standards
│   └── skills/
│       └── shared-memory/SKILL.md         # Mem0 memory bridge
└── workspace-coding/
    ├── SOUL.md                            # Identity: delegation coordinator
    └── AGENTS.md                          # How to invoke Claude Code
```

### OpenClaw Configuration

```json5
// ~/.openclaw/openclaw.json
{
  gateway: {
    bind: "loopback",
    port: 18789,
    auth: { mode: "token", token: "${OPENCLAW_GATEWAY_TOKEN}" },
  },

  hooks: {
    enabled: true,
    token: "${OPENCLAW_HOOK_TOKEN}",
    path: "/hooks",
    defaultSessionKey: "hook:ingress",
    allowRequestSessionKey: true,
    allowedSessionKeyPrefixes: ["hook:workflow:"],
    allowedAgentIds: ["chief-of-staff"],
  },

  models: {
    providers: {
      litellm: {
        baseUrl: "http://dev-stack-litellm.litellm.svc.cluster.local:4000",
        apiKey: "${LITELLM_OPENCLAW_KEY}",
        api: "openai-completions",
        models: [
          { id: "claude-opus-4-6", name: "Claude Opus 4.6", reasoning: true,
            contextWindow: 200000, maxTokens: 64000 },
          { id: "claude-sonnet-4-5-20250929", name: "Claude Sonnet 4.5",
            contextWindow: 200000, maxTokens: 8192 },
          { id: "gpt-4o", name: "GPT-4o",
            contextWindow: 128000, maxTokens: 8192 },
          { id: "gpt-4o-mini", name: "GPT-4o Mini",
            contextWindow: 128000, maxTokens: 4096 },
        ],
      },
    },
  },

  plugins: {
    entries: {
      "mcp-adapter": {
        enabled: true,
        config: {
          toolPrefix: true,
          servers: [
            // Existing k8s MCP servers
            { name: "apollo", transport: "http",
              url: "http://apollo-mcp-mcp-server.mcp-servers.svc.cluster.local:8080/mcp" },
            { name: "linkedin", transport: "http",
              url: "http://linkedin-mcp-mcp-server.mcp-servers.svc.cluster.local:8080/mcp" },
            { name: "google_analytics", transport: "http",
              url: "http://google-analytics-mcp-server.mcp-servers.svc.cluster.local:8080/mcp" },
            // External MCP servers
            { name: "linear", transport: "http",
              url: "https://mcp.linear.app/mcp",
              headers: { "Authorization": "Bearer ${LINEAR_API_KEY}" } },
            { name: "hubspot", transport: "http",
              url: "https://mcp.hubspot.com/sse",
              headers: { "Authorization": "Bearer ${HUBSPOT_ACCESS_TOKEN}" } },
          ],
        },
      },
    },
  },

  agents: {
    list: [
      {
        id: "chief-of-staff",
        default: true,
        workspace: "~/.openclaw/workspace-chief-of-staff",
        model: { primary: "litellm/claude-sonnet-4-5-20250929" },
        sandbox: { mode: "all", scope: "agent", workspaceAccess: "ro" },
        tools: {
          allow: ["read", "exec", "sessions_list", "sessions_history", "fetch", "mcp-adapter"],
          deny: ["write", "browser"],
        },
      },
      {
        id: "marketing",
        workspace: "~/.openclaw/workspace-marketing",
        model: { primary: "litellm/claude-sonnet-4-5-20250929" },
        sandbox: { mode: "all", scope: "agent", workspaceAccess: "rw" },
        tools: {
          allow: ["read", "write", "exec", "mcp-adapter", "fetch"],
          deny: ["process"],
        },
      },
      {
        id: "content",
        workspace: "~/.openclaw/workspace-content",
        model: { primary: "litellm/claude-sonnet-4-5-20250929" },
        sandbox: { mode: "all", scope: "agent", workspaceAccess: "rw" },
        tools: {
          allow: ["read", "write", "exec", "fetch"],
          deny: ["process", "mcp-adapter"],
        },
      },
      {
        id: "coding",
        workspace: "~/.openclaw/workspace-coding",
        model: { primary: "litellm/claude-sonnet-4-5-20250929" },
        tools: {
          allow: ["exec", "read", "process"],
          deny: ["mcp-adapter"],
        },
      },
    ],
  },

  channels: {
    slack: {
      dmPolicy: "allowlist",
      groups: { "*": { requireMention: true } },
    },
  },

  discovery: { mdns: { mode: "off" } },
}
```

---

## LiteLLM Integration & Cost Management

### Why LiteLLM

The existing LiteLLM proxy at `http://dev-stack-litellm.litellm.svc.cluster.local:4000` is already the central gateway for all model calls in the marketing-agent backend. Routing OpenClaw through the same proxy provides:

1. **Unified cost tracking** — one dashboard for both marketing-agent app and OpenClaw agents
2. **Model fallback/routing** — if Claude is down, LiteLLM routes to GPT-4o
3. **Langfuse observability** — every LLM call appears in traces (already wired)
4. **Per-agent budget caps** — virtual keys with monthly spend limits

### Virtual Key Setup

Generate spend-limited keys per agent via LiteLLM API:

```bash
LITELLM_URL="http://dev-stack-litellm.litellm.svc.cluster.local:4000"
MASTER_KEY="sk-litellm-master-key"

# Chief of Staff — medium budget (coordination + briefing generation)
curl -X POST "$LITELLM_URL/key/generate" \
  -H "Authorization: Bearer $MASTER_KEY" \
  -d '{"key_alias": "openclaw-chief-of-staff", "max_budget": 75.00, "budget_duration": "monthly"}'

# Marketing — medium budget (research, analytics queries)
curl -X POST "$LITELLM_URL/key/generate" \
  -H "Authorization: Bearer $MASTER_KEY" \
  -d '{"key_alias": "openclaw-marketing", "max_budget": 100.00, "budget_duration": "monthly"}'

# Content — higher budget (heavy text generation: blogs, ads, emails)
curl -X POST "$LITELLM_URL/key/generate" \
  -H "Authorization: Bearer $MASTER_KEY" \
  -d '{"key_alias": "openclaw-content", "max_budget": 200.00, "budget_duration": "monthly"}'

# Coding — low budget (just delegation prompts; Claude Code uses Max sub)
curl -X POST "$LITELLM_URL/key/generate" \
  -H "Authorization: Bearer $MASTER_KEY" \
  -d '{"key_alias": "openclaw-coding", "max_budget": 25.00, "budget_duration": "monthly"}'

# Mem0 REST API — separate key for memory operations
curl -X POST "$LITELLM_URL/key/generate" \
  -H "Authorization: Bearer $MASTER_KEY" \
  -d '{"key_alias": "mem0-api", "max_budget": 50.00, "budget_duration": "monthly"}'
```

### Cost Attribution

To distinguish OpenClaw calls from Axon calls in Langfuse, configure LiteLLM metadata tagging:

| Virtual Key Alias | System | Langfuse Tag |
|-------------------|--------|-------------|
| `openclaw-chief-of-staff` | OpenClaw | `source:openclaw, agent:chief-of-staff` |
| `openclaw-marketing` | OpenClaw | `source:openclaw, agent:marketing` |
| `openclaw-content` | OpenClaw | `source:openclaw, agent:content` |
| `openclaw-coding` | OpenClaw | `source:openclaw, agent:coding` |
| `mem0-api` | Shared | `source:mem0, agent:memory` |
| `marketing-agent-*` | Axon | `source:axon, agent:*` |

**References:**
- [LiteLLM Virtual Keys](https://docs.litellm.ai/docs/proxy/virtual_keys)
- [LiteLLM Budgets & Rate Limits](https://docs.litellm.ai/docs/proxy/users)
- [OpenClaw LiteLLM Provider](https://docs.openclaw.ai/providers/litellm)

---

## Claude Code Max Subscription Strategy

### The Problem

Claude Code Max is a subscription (not API keys). Anthropic [tightened restrictions in January 2026](https://www.answeroverflow.com/m/1467147858607341712) on third-party tools using subscription auth tokens. The OpenClaw FAQ states: "you must verify with Anthropic that this usage is allowed" ([OpenClaw FAQ](https://docs.openclaw.ai/help/faq)).

### The Solution: Separation of Concerns

| LLM Consumer | Auth Method | Cost |
|-------------|-------------|------|
| **Claude Code** (subprocess via coding-agent skill) | Max subscription | Included in Max |
| **OpenClaw agents** (chief-of-staff, marketing, content) | LiteLLM with Anthropic API key | Pay per token |

**Reasoning:**
- Claude Code IS Anthropic's official tool — using Max subscription with it is explicitly supported
- Coding work is the most expensive (feature-dev parallel sub-agents, deep analysis) — Max covers this unlimited
- Marketing/content/strategy calls are shorter and cheaper — Sonnet 4.5 at ~$3/M input tokens via API is cost-effective
- The coding agent in OpenClaw itself is cheap (just delegation prompts); the heavy work happens in the Claude Code subprocess

### Claude Code as Subprocess

The official [`steipete/coding-agent`](https://github.com/openclaw/skills/blob/main/skills/steipete/coding-agent/SKILL.md) skill (by OpenClaw's creator) runs Claude Code as a background process:

```bash
# Non-interactive coding task
bash workdir:~/src/axon-internal-apps background:true command:"claude -p 'Fix the type error in chat_agent.py'"

# Interactive session via tmux
bash command:"tmux new-session -d -s coding 'cd ~/src/axon-internal-apps && claude'"

# Check progress
process action:log sessionId:SESSION_ID
```

**What Claude Code retains when spawned as subprocess:**
- CLAUDE.md + AGENTS.md rules (Graphite workflow, Python standards, etc.)
- feature-dev plugin (7-phase workflow with parallel sub-agents)
- frontend-design plugin (distinctive UI generation)
- pyright-lsp plugin (Python type checking)
- Linear MCP server
- tessl library docs (Pydantic, FastAPI, Temporal, etc.)
- Project auto-memory (MEMORY.md)
- GPG-signed commits via Graphite

**References:**
- [steipete/coding-agent Skill](https://github.com/openclaw/skills/blob/main/skills/steipete/coding-agent/SKILL.md)
- [openclaw-claude-code-skill MCP Bridge](https://github.com/Enderfga/openclaw-claude-code-skill)
- [OpenClaw vs Claude Code Comparison](https://www.getaiperks.com/en/blogs/10-openclaw-vs-claude-code)

---

## MCP Tool Integration

### Architecture

OpenClaw does **not** have native MCP support — [GitHub issue #4834 was closed as "not planned"](https://github.com/openclaw/openclaw/issues/4834) on Feb 1, 2026. Integration is via the community [`openclaw-mcp-adapter`](https://github.com/androidStern-personal/openclaw-mcp-adapter) plugin.

**How it works:**
1. Plugin connects to configured MCP servers at startup
2. Discovers tools via `listTools()` on each server
3. Registers discovered tools as native OpenClaw tools with prefix namespacing
4. Proxies agent tool calls to the appropriate MCP server
5. Auto-reconnects on connection failure

```text
OpenClaw Agent → MCP Adapter Plugin → HTTP → Apollo MCP Pod (has APOLLO_API_KEY)
                                            → LinkedIn MCP Pod (has LINKEDIN_TOKENS)
                                            → GA MCP Pod (has GOOGLE_OAUTH_CREDS)
                                            → Linear MCP (has LINEAR_API_KEY)
                                            → HubSpot MCP (has HUBSPOT_TOKEN)
```

### No Per-Agent OAuth Required

MCP servers handle authentication **server-side**. Each MCP server pod has API keys injected via Kubernetes secrets (from SOPS). The adapter just makes HTTP calls. Agents don't need individual OAuth tokens.

Agent access to MCP tools is controlled via OpenClaw's `tools.allow`/`tools.deny` sandbox lists — not at the MCP protocol level.

### Existing MCP Servers (Already Deployed)

| Server | k8s Endpoint | Tools | Auth | Status |
|--------|-------------|-------|------|--------|
| Apollo | `apollo-mcp-mcp-server.mcp-servers.svc.cluster.local:8080/mcp` | `organization_enrichment`, `organization_job_postings`, `employees_of_company` | API key (SOPS) | Active |
| LinkedIn | `linkedin-mcp-mcp-server.mcp-servers.svc.cluster.local:8080/mcp` | Ad campaigns, creatives, targeting, analytics, social posts | OAuth tokens (SOPS) | Deployed, disabled (empty URL) |
| Google Analytics | `google-analytics-mcp-server.mcp-servers.svc.cluster.local:8080/mcp` | Account summaries, property details, real-time reports, custom dimensions | OAuth2 (SOPS) | Deployed, disabled (empty URL) |

### External MCP Servers (New)

| Server | Endpoint | Tools | Auth |
|--------|----------|-------|------|
| Linear | `https://mcp.linear.app/mcp` | Issues, projects, documents, comments, cycles | OAuth (existing Claude Code config) |
| HubSpot | `https://mcp.hubspot.com/sse` | Contacts, companies, deals, CMS pages | API key / OAuth |

**References:**
- [OpenClaw MCP Adapter Plugin](https://github.com/androidStern-personal/openclaw-mcp-adapter)
- [OpenClaw Native MCP Issue #4834 (Closed)](https://github.com/openclaw/openclaw/issues/4834)
- [HubSpot MCP Server (Official)](https://developers.hubspot.com/mcp)

---

## External Service Integrations

### Integration Map

| Service | Integration Method | Skill/Plugin | Auth Type | Status |
|---------|-------------------|-------------|-----------|--------|
| **Gmail** | `gog` skill (Google Workspace CLI) | `clawhub install gog` | OAuth 2.0 (local tokens) | New |
| **Google Calendar** | `gog` skill | Same as above | OAuth 2.0 | New |
| **Google Drive** | `gog` skill | Same as above | OAuth 2.0 | New |
| **Google Docs/Sheets** | `gog` skill | Same as above | OAuth 2.0 | New |
| **HubSpot CRM** | `kwall1/hubspot` skill + HubSpot MCP | `clawhub install hubspot` + MCP adapter | API key | New |
| **Apollo** | MCP adapter (existing k8s server) | Already deployed | API key (server-side) | Existing |
| **LinkedIn Ads** | MCP adapter (existing k8s server) | Already deployed | OAuth (server-side) | Existing (enable URL) |
| **Google Analytics** | MCP adapter (existing k8s server) | Already deployed | OAuth (server-side) | Existing (enable URL) |
| **Linear** | MCP adapter (external) | `mcp.linear.app/mcp` | OAuth | Existing in Claude Code |
| **Slack** | Built-in OpenClaw channel | OpenClaw onboarding | Bot token | New |
| **Claude Code** | `steipete/coding-agent` skill | `clawhub install coding-agent` | Max subscription | New |
| **Axon Platform** | Custom REST API bridge skill | Workspace skill | Internal (loopback) | New |
| **Mem0 Memory** | Custom REST API skill | Workspace skill | Internal (loopback) | New |

### Google Workspace (`gog` Skill)

The `gog` skill is the Google Workspace CLI that connects to 13 Google services with OAuth 2.0. Data stays local — never passes through third-party cloud services ([Medium: Google Brain for OpenClaw](https://drlee.io/give-openclaw-moltbot-clawdbot-a-google-brain-how-to-connect-13-free-google-services-to-openclaw-52cdf13954e2)).

Capabilities: email summarization, draft replies, smart search, batch inbox operations, calendar management, event creation, daily briefings, Google Drive file access, Docs/Sheets manipulation.

### HubSpot CRM

Two integration paths available:
1. **HubSpot Skill** ([ClawHub](https://github.com/openclaw/skills/blob/main/skills/kwall1/hubspot/SKILL.md)) — REST API wrapper for contacts, companies, deals, CMS
2. **HubSpot MCP Server** ([Official](https://developers.hubspot.com/mcp)) — standardized MCP protocol access

Both can run simultaneously — the skill for CMS operations, the MCP server for CRM queries.

---

## Claude Code Rules & Skills Portability

### Current Claude Code Setup

| Component | Type | Status |
|-----------|------|--------|
| `~/.claude/CLAUDE.md` | Global rules (implementation principles, Graphite workflow) | Active |
| `AGENTS.md` | Project rules (dev tools, Python standards, testing, CI/CD) | Active |
| `frontend-design` plugin | Prompt-based UI design skill | Enabled |
| `feature-dev` plugin | 7-phase dev workflow (3 sub-agent types) | Enabled |
| `hookify` plugin | Runtime safety hooks (Python scripts) | Disabled |
| `pyright-lsp` plugin | Python type checking LSP | Enabled |
| Linear MCP | Streamable HTTP MCP server | Active |
| `.tessl/tiles/*` | Vendored library docs (Pydantic, FastAPI, Temporal, etc.) | Active |
| Project memory (`MEMORY.md`) | Working notes on dev patterns, gotchas | Active |

### Portability Assessment

**Nothing needs to move.** The Claude Code subprocess approach means all rules, plugins, and skills stay where they are:

| Component | Ports to OpenClaw? | Reasoning |
|-----------|-------------------|-----------|
| CLAUDE.md rules | **No — stays in Claude Code** | Claude Code subprocess reads them automatically |
| AGENTS.md | **No — stays in Claude Code** | Same — read by subprocess |
| feature-dev plugin | **No — stays in Claude Code** | Invoked via `claude /feature-dev` in subprocess |
| frontend-design plugin | **No — stays in Claude Code** | Invoked via `claude /frontend-design` in subprocess |
| pyright-lsp | **No — stays in Claude Code** | LSP runs within Claude Code process |
| Linear MCP | **Shared** — both Claude Code and OpenClaw access it | MCP adapter adds it for OpenClaw; Claude Code already has it |
| tessl tiles | **No — stays in Claude Code** | Only relevant for coding tasks |
| Project memory | **Separate** — each system has its own + shared Mem0 | OpenClaw uses memory.md (local); both share Mem0 (cross-system) |

### What OpenClaw Gets Instead

OpenClaw agents get their own identity/instruction files purpose-built for their roles:

- **Chief of Staff**: SOUL.md (proactive coordinator), USER.md (business context), HEARTBEAT.md (monitoring schedule), axon-api skill, shared-memory skill
- **Marketing**: SOUL.md (research specialist), AGENTS.md (ICP criteria, tool patterns), axon-api skill, shared-memory skill
- **Content**: SOUL.md (brand voice), AGENTS.md (content standards, guidelines access), shared-memory skill
- **Coding**: AGENTS.md (delegation instructions for Claude Code subprocess)

**References:**
- [OpenClaw Identity Architecture (MMNTM)](https://www.mmntm.net/articles/openclaw-identity-architecture)
- [SOUL.md Framework](https://github.com/aaronjmars/soul.md)
- [OpenClaw Skills Documentation](https://docs.openclaw.ai/tools/skills)

---

## Proactive Behavior: Cron & Heartbeat System

### How Proactive Behavior Works

OpenClaw becomes proactive through three mechanisms:

1. **Cron-triggered analysis** — scheduled jobs check sources and surface insights without prompting ([OpenClaw Cron Docs](https://docs.openclaw.ai/automation/cron-jobs))
2. **Main-session memory** — using `sessionTarget: "main"` accumulates context over days/weeks/months so the agent remembers business state
3. **HEARTBEAT.md + USER.md** — encode priorities and monitoring patterns; updates shift agent focus automatically

The real-world pattern from [24 Hours with OpenClaw (Substack)](https://sparkryai.substack.com/p/24-hours-with-openclaw-the-ai-setup): an agent independently detected a dental appointment email, created a calendar event with driving buffers, and sent confirmation — without being asked. This emerges from cron-scanned email + SOUL.md instructions to "default to action."

### Cron Job Configuration

```json
[
  {
    "name": "Morning briefing",
    "schedule": { "kind": "cron", "expr": "0 7 * * 1-5", "tz": "America/Los_Angeles" },
    "agentId": "chief-of-staff",
    "sessionTarget": "main",
    "wakeMode": "now",
    "payload": {
      "kind": "agentTurn",
      "message": "Good morning. Run the daily briefing: check email, calendar, HubSpot deals, Linear issues, and campaign metrics. Search shared memory for any overnight campaign completions or pending approvals. Summarize and recommend top 3 priorities for today.",
      "model": "sonnet",
      "thinking": "medium"
    },
    "delivery": {
      "mode": "announce",
      "channel": "slack",
      "to": "dm:SLACK_USER_ID"
    }
  },
  {
    "name": "Lead monitor",
    "schedule": { "kind": "every", "everyMs": 7200000 },
    "agentId": "chief-of-staff",
    "sessionTarget": "isolated",
    "payload": {
      "kind": "agentTurn",
      "message": "Check for new inbound leads in HubSpot and email. If any match our ICP, alert me with a brief summary and recommended next action. Store any significant findings in shared memory."
    },
    "delivery": {
      "mode": "announce",
      "channel": "slack",
      "to": "dm:SLACK_USER_ID",
      "bestEffort": true
    }
  },
  {
    "name": "Weekly strategy memo",
    "schedule": { "kind": "cron", "expr": "0 8 * * 1", "tz": "America/Los_Angeles" },
    "agentId": "chief-of-staff",
    "sessionTarget": "main",
    "payload": {
      "kind": "agentTurn",
      "message": "Prepare the weekly strategy memo: pipeline status from HubSpot, campaign performance from Google Analytics, engineering progress from Linear, ABM campaign results from Axon (check shared memory for recent campaign completions), and any competitive signals. Recommend priorities for the week and flag any risks.",
      "model": "opus",
      "thinking": "high"
    },
    "delivery": {
      "mode": "announce",
      "channel": "slack",
      "to": "channel:leadership"
    }
  },
  {
    "name": "Campaign performance check",
    "schedule": { "kind": "cron", "expr": "0 12 * * 1-5", "tz": "America/Los_Angeles" },
    "agentId": "chief-of-staff",
    "sessionTarget": "isolated",
    "payload": {
      "kind": "agentTurn",
      "message": "Pull today's campaign metrics from Google Analytics. Compare to yesterday and last week. Only alert if there are significant changes (>20% deviation) or if any campaign is underperforming targets."
    },
    "delivery": {
      "mode": "announce",
      "channel": "slack",
      "to": "dm:SLACK_USER_ID",
      "bestEffort": true
    }
  }
]
```

### Cron Limitations to Note

- **One concurrent run** — `maxConcurrentRuns: 1` prevents parallel cron jobs (increase if needed)
- **Isolated jobs have no conversation history** — use `main` session for tasks that need accumulated context
- **Exponential backoff on failure** — 30s, 1m, 5m, 15m, 60m
- **Gateway must be running** — cron runs inside the Gateway process

---

## Security Hardening

### Critical Context

- 42,900+ exposed OpenClaw control panels found across 82 countries ([Security Boulevard, Feb 2026](https://securityboulevard.com/2026/02/42900-openclaw-exposed-control-panels-and-why-you-should-care/))
- CVE-2026-25253 (CVSS 8.8) — remote code execution via stolen auth tokens ([Adversa AI, Feb 2026](https://adversa.ai/blog/openclaw-security-101-vulnerabilities-hardening-2026/))
- 93.4% of exposed instances had authentication bypasses
- Our Tailscale-only access model sidesteps this entire attack surface

### Hardening Checklist

| Control | Configuration | Reference |
|---------|--------------|-----------|
| **Network binding** | `gateway.bind: "loopback"` (never `0.0.0.0`) | [OpenClaw Security Docs](https://docs.openclaw.ai/gateway/security) |
| **Gateway auth** | `auth.mode: "token"` with generated token | `openclaw doctor --generate-gateway-token` |
| **Webhook auth** | Separate `hooks.token` from gateway token | [OpenClaw Webhook Docs](https://docs.openclaw.ai/automation/webhook) |
| **Webhook scope** | `allowedAgentIds: ["chief-of-staff"]` | Restrict which agents webhooks can invoke |
| **Session key policy** | `allowedSessionKeyPrefixes: ["hook:workflow:"]` | Prevent session hijacking via webhooks |
| **File permissions** | `700` on dirs, `600` on files | `openclaw security audit --fix` |
| **mDNS discovery** | `discovery.mdns.mode: "off"` | Prevents network presence broadcast |
| **DM policy** | `dmPolicy: "allowlist"` or `"pairing"` | Requires explicit approval for contacts |
| **Group chat** | `requireMention: true` for all groups | Agent only responds when @mentioned |
| **Per-agent sandboxing** | `sandbox.mode: "all"` per agent | Container isolation per agent |
| **Tool restrictions** | `tools.deny` lists per agent | Principle of least privilege |
| **API key isolation** | Separate LiteLLM virtual key per agent | Budget caps prevent runaway costs |
| **Skill vetting** | Review all ClawHub skills before install | VirusTotal scanning enabled since Feb 2026 |
| **Agent-to-agent messaging** | Disabled by default | Only enable between specific pairs if needed |
| **Regular audits** | `openclaw security audit --deep` weekly | Automated posture check |
| **Mem0 API network policy** | Restrict to `marketing-agent` and `default` namespaces | No auth on Mem0 REST API |

### Tailscale Advantage

Since the dev-server is only accessible via Tailscale:
- OpenClaw's control panel is **never exposed** to the public internet
- CVE-2026-25253 requires network access to the gateway — impossible via our firewall
- SSH tunnel or Tailscale Serve provides authenticated HTTPS access from laptops
- OpenClaw webhook endpoint is only reachable from k8s services on the same machine (loopback)

**References:**
- [OpenClaw Security Docs](https://docs.openclaw.ai/gateway/security)
- [CSO Online: What CISOs Need to Know](https://www.csoonline.com/article/4129867/what-cisos-need-to-know-about-clawdbot-i-mean-moltbot-i-mean-openclaw.html)
- [Fortune: OpenClaw Security Risks](https://fortune.com/2026/02/12/openclaw-ai-agents-security-risks-beware/)
- [DigitalOcean Hardened 1-Click Deploy](https://www.digitalocean.com/blog/technical-dive-openclaw-hardened-1-click-app)
- [OpenClaw Security Hardening Guide (Medium)](https://alirezarezvani.medium.com/openclaw-security-my-complete-hardening-guide-for-vps-and-docker-deployments-14d754edfc1e)

---

## Implementation Phases

### Phase 1: Foundation — OpenClaw Install & Base Configuration (~2 hours)

**Goal:** OpenClaw running as a systemd service on dev-server, connected to LiteLLM.

**Tasks:**
- [ ] Install OpenClaw on dev-server (`npm install -g openclaw@latest`)
- [ ] Run `openclaw onboard --install-daemon` (installs systemd service)
- [ ] Generate gateway token (`openclaw doctor --generate-gateway-token`)
- [ ] Generate separate webhook token for `/hooks` endpoint
- [ ] Configure `openclaw.json` with LiteLLM provider and loopback binding
- [ ] Enable webhook endpoint with security constraints (`allowedAgentIds`, `allowedSessionKeyPrefixes`)
- [ ] Generate LiteLLM virtual keys for each agent + Mem0 API
- [ ] Run `openclaw security audit --fix`
- [ ] Verify: `openclaw doctor`, `openclaw status`

**Acceptance Criteria:**
- Gateway running as systemd service on dev-server
- LiteLLM connection verified (model list returned)
- Webhook endpoint responds to authenticated `POST /hooks/agent`
- Security audit passes with no critical findings
- Dashboard accessible via SSH tunnel

### Phase 2: Agent Identity & Skills (~3 hours)

**Goal:** Four agents with complete identity files, workspace skills, and MCP access.

**Tasks:**
- [ ] Write SOUL.md for each agent (chief-of-staff, marketing, content, coding)
- [ ] Write USER.md with founder context and business priorities
- [ ] Write HEARTBEAT.md with monitoring schedule
- [ ] Write AGENTS.md for coding agent (Claude Code delegation instructions)
- [ ] Write axon-api bridge skill for chief-of-staff and marketing workspaces
- [ ] Write shared-memory skill for chief-of-staff, marketing, and content workspaces
- [ ] Install community skills: `gog` (Google), `hubspot`, `coding-agent`
- [ ] Install `mcp-adapter` plugin with existing k8s MCP server endpoints
- [ ] Seed `memory.md` for each agent with initial context
- [ ] Test each skill manually (curl Axon API, curl Mem0 API)

**Acceptance Criteria:**
- Each agent has complete identity files
- Skills installed and verified (`openclaw plugins list`)
- MCP adapter discovers tools from Apollo, LinkedIn, GA servers
- Axon API bridge skill can hit `/v1/abm/campaigns` endpoints
- Shared memory skill can search and add memories via Mem0 REST API

### Phase 3: Shared Memory Bridge (~2 hours)

**Goal:** Mem0 REST API deployed in k8s, accessible from both Axon and OpenClaw.

**Tasks:**
- [ ] Deploy Mem0 REST server as k8s service (chart or manifest)
- [ ] Configure Mem0 to use existing Qdrant, Neo4j, and LiteLLM infrastructure
- [ ] Create k8s network policy restricting access to authorized namespaces
- [ ] Generate dedicated LiteLLM virtual key for Mem0 API (`mem0-api`)
- [ ] Verify Mem0 REST API responds: `GET /docs`, `POST /memories`, `GET /memories/search`
- [ ] Test from OpenClaw: shared-memory skill searches and adds memories
- [ ] Test from Axon: existing `MemoryManager` writes; OpenClaw skill reads
- [ ] Verify cross-system memory: Axon agent stores → OpenClaw agent retrieves

**Acceptance Criteria:**
- Mem0 REST API running at `mem0-api.mem0.svc.cluster.local:8000`
- OpenClaw agents can search memories by `user_id` and `query`
- OpenClaw agents can add memories that are retrievable by Axon agents
- ABM research results stored by Axon are searchable from OpenClaw
- Network policy prevents unauthorized access

### Phase 4: Bidirectional Webhook Bridge (~3 hours)

**Goal:** Temporal workflows can notify OpenClaw, and OpenClaw agents can trigger/approve workflows.

**Tasks:**
- [ ] Implement `notify_channel_activity` Temporal activity (POST to OpenClaw webhook)
- [ ] Add `notify_channel` and `notify_to` fields to `DAPERLInput`
- [ ] Integrate notification call at approval gate in `_handle_plan_review`
- [ ] Integrate notification call at workflow completion
- [ ] Implement `route_workflow_event` helper for dual-surface event routing
- [ ] Add `format_plan_for_chat` helper to format rich plans as readable chat messages
- [ ] Test end-to-end: start campaign via OpenClaw → workflow runs → approval request appears in Slack → approve via Slack → completion notification in Slack
- [ ] Add circuit breaker for OpenClaw webhook calls (fail gracefully if gateway is down)
- [ ] Add idempotency key header to prevent duplicate notifications on retry

**Acceptance Criteria:**
- Approval requests are delivered to Slack via OpenClaw webhook
- User can approve/reject campaigns from Slack conversation
- Workflow completion results are delivered to Slack
- Webhook failures don't break the Temporal workflow (graceful degradation)
- All webhook calls have idempotency keys and retry with exponential backoff

### Phase 5: Channel & Messaging Setup (~1 hour)

**Goal:** Slack connected, routing configured, DM and group policies set.

**Tasks:**
- [ ] Connect Slack workspace (create bot, configure channel)
- [ ] Configure routing bindings (DMs → chief-of-staff by default)
- [ ] Set DM policy to allowlist
- [ ] Set group `requireMention` to true
- [ ] Test sending a message and receiving a response
- [ ] Test approval flow via Slack (trigger campaign → approve → result)

**Acceptance Criteria:**
- Slack DM to bot gets routed to chief-of-staff agent
- Agent responds with context from SOUL.md identity
- @mention in channel triggers response
- Full approval flow works end-to-end via Slack

### Phase 6: Claude Code Integration (~30 min)

**Goal:** Coding agent delegates to Claude Code preserving all existing configuration.

**Tasks:**
- [ ] Install `coding-agent` skill
- [ ] Configure coding agent AGENTS.md with delegation instructions
- [ ] Test: ask coding agent to make a simple code change
- [ ] Verify Claude Code subprocess uses Max subscription (not API key)
- [ ] Verify Claude Code reads project CLAUDE.md and AGENTS.md rules

**Acceptance Criteria:**
- OpenClaw coding agent spawns Claude Code successfully
- Claude Code follows Graphite workflow, GPG signs commits
- Feature-dev and frontend-design skills accessible via delegation
- Max subscription billed (not API key)

### Phase 7: Google Workspace & HubSpot (~1 hour)

**Goal:** Chief-of-staff has access to email, calendar, and CRM.

**Tasks:**
- [ ] Set up Google OAuth for `gog` skill (Gmail, Calendar, Drive)
- [ ] Configure HubSpot API key/OAuth for HubSpot skill + MCP
- [ ] Test Gmail reading and search
- [ ] Test Calendar event creation
- [ ] Test HubSpot deal/contact queries
- [ ] Enable LinkedIn MCP URL in k8s config (currently disabled)
- [ ] Enable Google Analytics MCP URL in k8s config (currently disabled)

**Acceptance Criteria:**
- Chief-of-staff can read email, check calendar, query HubSpot deals
- Marketing agent can query GA reports, LinkedIn ad stats, Apollo enrichment
- All data flows through existing k8s infrastructure

### Phase 8: Proactive Behavior & Cron (~1 hour)

**Goal:** Scheduled agent runs with cross-system context.

**Tasks:**
- [ ] Configure morning briefing cron job (7am weekdays) — includes Mem0 search for overnight events
- [ ] Configure lead monitor cron job (every 2 hours)
- [ ] Configure weekly strategy memo (Monday 8am) — includes Axon campaign results
- [ ] Configure campaign performance check (noon weekdays)
- [ ] Test each cron job manually (`openclaw cron run <jobId>`)
- [ ] Verify Slack delivery for all cron outputs
- [ ] Verify shared memory integration (cron jobs reference cross-system context)

**Acceptance Criteria:**
- Morning briefings are actionable and include Axon campaign status
- Lead monitor correctly identifies ICP-matching leads
- Weekly memo includes pipeline, campaign, engineering, and ABM data
- All outputs delivered to correct Slack channels
- Shared memory provides cross-system context enrichment

### Phase 9: Validation, Tuning & Hardening (~ongoing, 2 weeks)

**Goal:** Production-quality integration with verified end-to-end flows.

**Tasks:**
- [ ] Run for 2 weeks with all cron jobs active
- [ ] Tune SOUL.md/USER.md based on quality of suggestions
- [ ] Tune axon-api bridge skill based on actual approval flow usage
- [ ] Adjust cron schedules based on actual usage patterns
- [ ] Review LiteLLM cost dashboard — adjust virtual key budgets
- [ ] Verify shared memory quality (are memories useful? too noisy?)
- [ ] Review Langfuse traces — verify cost attribution tags work correctly
- [ ] Run `openclaw security audit --deep`
- [ ] Verify webhook circuit breaker behavior under failure conditions
- [ ] Document any issues and resolutions

**Acceptance Criteria:**
- Morning briefings are actionable and accurate
- Agent proactively surfaces relevant insights from shared memory
- Approval flow via Slack works reliably (>95% success rate)
- No security audit findings
- Monthly cost within acceptable range
- Cross-system memory is coherent and useful

---

## Gaps & Open Questions

### Must Resolve Before Implementation

| Gap | Impact | Effort | Notes |
|-----|--------|--------|-------|
| **Enable LinkedIn MCP URL** | Marketing agent can't manage LinkedIn ads | 5 min | Set `LINKEDIN_MCP_URL` env var in `values-local.yaml` |
| **Enable Google Analytics MCP URL** | Marketing agent can't query GA | 5 min | Set `GOOGLE_ANALYTICS_MCP_URL` env var in `values-local.yaml` |
| **HubSpot API credentials** | Chief-of-staff can't query CRM | 30 min | Need HubSpot private app or OAuth setup |
| **Google OAuth for gog** | No email/calendar/drive access | 30 min | Need Google Cloud Console OAuth client |
| **Mem0 REST API deployment** | No shared memory bridge | 1-2 hours | Deploy container in k8s, configure network policy |
| **`notify_channel_activity` implementation** | No webhook bridge | 2-3 hours | Temporal activity + DAPERL integration |

### Architecture Decisions to Validate

| Decision | Options | Recommendation | Reasoning |
|----------|---------|---------------|-----------|
| **Webhook vs polling for approval delivery** | Webhook (push) vs cron poll (pull) | Webhook (push) | Lower latency, no wasted cycles; OpenClaw's `/hooks/agent` is purpose-built for this ([OpenClaw Webhook Docs](https://docs.openclaw.ai/automation/webhook)) |
| **Mem0 access pattern** | REST API vs direct Qdrant/Neo4j queries | REST API | Mem0 handles embedding, deduplication, and graph extraction automatically; direct queries bypass these ([Mem0 REST API Docs](https://docs.mem0.ai/open-source/features/rest-api)) |
| **Session key for webhook-triggered conversations** | Shared session vs isolated | Isolated (`hook:workflow:{id}`) | Prevents webhook payloads from polluting the main conversation session; each workflow gets its own context window ([OpenClaw Webhook Docs](https://docs.openclaw.ai/automation/webhook)) |
| **Event routing strategy** | All events to all surfaces vs selective | Selective (matrix-based) | Only high-priority events (approval, completion, critical failure) warrant messaging delivery; avoids notification fatigue |

### Future Enhancements (Post-Convergence)

| Enhancement | Impact | Effort | Notes |
|-------------|--------|--------|-------|
| **Google Search Console MCP server** | Search performance analysis | 1-2 days | Same OAuth pattern as GA MCP |
| **Google Ads MCP server** | Google Ads campaign management | 2-3 days | Needs Google Ads developer token |
| **WhatsApp channel** | Mobile approval flow | 1-2 hours | OpenClaw built-in; needs phone number |
| **Landing page deployment skill** | Content agent can generate but not deploy | 1-2 days | Push HTML to git/Vercel/static host |
| **Email sequence integration** | Automated outreach sequences | 1-2 days | Depends on ESP (Apollo sequences, SendGrid) |
| **NixOS module for OpenClaw** | Declarative config like k3s/Tailscale | 1 day | Would make config reproducible via nix |
| **A2A protocol support** | External agent interop | Deferred | See [10-multi-agent-coordination.md](./daperl-agent-pattern/10-multi-agent-coordination.md) |

### Open Questions

1. **Anthropic ToS for Max subscription + Claude Code subprocess**: The coding-agent skill spawning Claude Code should be fine (it IS Anthropic's tool), but should verify explicitly with Anthropic support.

2. **OpenClaw update cadence**: Given CVE-2026-25253, how quickly do we want to track OpenClaw releases? Weekly? Pin to specific versions?

3. **Mem0 memory quality**: How do we prevent memory noise? Strategy: aggressive `agent_id` scoping + periodic memory review via cron job that summarizes and prunes low-value memories.

4. **Cost monitoring threshold**: What monthly LLM spend is acceptable across all OpenClaw agents? Need to set LiteLLM virtual key budgets accordingly.

5. **Webhook reliability SLA**: What's acceptable for the Axon→OpenClaw webhook? If OpenClaw is down, Temporal retries 3 times then fails gracefully. User can still approve via web UI. Is this sufficient?

---

## References & Sources

### OpenClaw Documentation
- [OpenClaw Official Install Docs](https://docs.openclaw.ai/install)
- [OpenClaw Multi-Agent Routing](https://docs.openclaw.ai/concepts/multi-agent)
- [OpenClaw Cron Jobs](https://docs.openclaw.ai/automation/cron-jobs)
- [OpenClaw Webhook API](https://docs.openclaw.ai/automation/webhook)
- [OpenClaw Security Docs](https://docs.openclaw.ai/gateway/security)
- [OpenClaw LiteLLM Provider](https://docs.openclaw.ai/providers/litellm)
- [OpenClaw Skills Documentation](https://docs.openclaw.ai/tools/skills)
- [OpenClaw FAQ](https://docs.openclaw.ai/help/faq)
- [OpenClaw Default AGENTS.md Reference](https://docs.openclaw.ai/reference/AGENTS.default)
- [OpenClaw Configuration Guide (Molt Founders)](https://moltfounders.com/openclaw-configuration)
- [OpenClaw Architecture Overview (Substack)](https://ppaolo.substack.com/p/openclaw-system-architecture-overview)
- [OpenClaw Custom API Integration Guide (LumaDock)](https://lumadock.com/tutorials/openclaw-custom-api-integration-guide)

### Skills & Integrations
- [steipete/coding-agent Skill (Official)](https://github.com/openclaw/skills/blob/main/skills/steipete/coding-agent/SKILL.md)
- [openclaw-claude-code-skill MCP Bridge](https://github.com/Enderfga/openclaw-claude-code-skill)
- [OpenClaw MCP Adapter Plugin](https://github.com/androidStern-personal/openclaw-mcp-adapter)
- [HubSpot Skill (ClawHub)](https://github.com/openclaw/skills/blob/main/skills/kwall1/hubspot/SKILL.md)
- [HubSpot MCP Server (Official)](https://developers.hubspot.com/mcp)
- [Google Workspace gog Skill](https://drlee.io/give-openclaw-moltbot-clawdbot-a-google-brain-how-to-connect-13-free-google-services-to-openclaw-52cdf13954e2)
- [ClawHub Skills Marketplace](https://github.com/openclaw/clawhub)
- [SOUL.md Framework](https://github.com/aaronjmars/soul.md)

### Protocol Standards
- [AG-UI Protocol Overview](https://docs.ag-ui.com/)
- [AG-UI: Agent-User Interaction Protocol (CopilotKit)](https://webflow.copilotkit.ai/blog/introducing-ag-ui-the-protocol-where-agents-meet-users)
- [AG-UI Protocol Multi-Channel Architecture (DataCamp)](https://www.datacamp.com/tutorial/ag-ui)
- [A2A, MCP, AG-UI Protocol Stack (Medium)](https://medium.com/@visrow/a2a-mcp-ag-ui-a2ui-the-essential-2026-ai-agent-protocol-stack-ee0e65a672ef)
- [Top 5 Open Protocols for Multi-Agent Systems (OneReach)](https://onereach.ai/blog/power-of-multi-agent-ai-open-protocols/)

### Temporal & Workflow Patterns
- [Temporal Workflow Orchestration (James Carr)](https://james-carr.org/posts/2026-01-29-temporal-workflow-orchestration/)
- [Temporal Slack Alert Workflow (GitHub)](https://github.com/rachfop/slack-alert-workflow)
- [Temporal Python SDK](https://github.com/temporalio/sdk-python)
- [Slack Approval Workflows Tutorial](https://api.slack.com/tutorials/tracks/building-approval-workflows)

### Memory & RAG
- [Mem0 REST API Docs](https://docs.mem0.ai/open-source/features/rest-api)
- [Mem0 REST API Reference (DeepWiki)](https://deepwiki.com/mem0ai/mem0/7.2-rest-api-reference)
- [Mem0 Graph Memory for AI Agents (2026)](https://mem0.ai/blog/graph-memory-solutions-ai-agents)
- [AWS: Persistent Memory with Mem0](https://aws.amazon.com/blogs/database/build-persistent-memory-for-agentic-ai-applications-with-mem0-open-source-amazon-elasticache-for-valkey-and-amazon-neptune-analytics/)
- [OpenMemory MCP Server Setup](https://apidog.com/blog/openmemory-mcp-server/)

### Webhook Best Practices
- [Webhooks for Custom Integrations (NotiGrid)](https://notigrid.com/blog/webhooks-for-custom-integrations)
- [Webhook Triggers for Event-Driven APIs (DreamFactory)](https://blog.dreamfactory.com/webhook-triggers-for-event-driven-apis)
- [Understanding Webhooks (Theneo)](https://www.theneo.io/blog/understanding-webhooks-what-they-are-and-how-to-use-them)

### Security
- [42,900 Exposed Control Panels (Security Boulevard)](https://securityboulevard.com/2026/02/42900-openclaw-exposed-control-panels-and-why-you-should-care/)
- [CVE-2026-25253 & Hardening (Adversa AI)](https://adversa.ai/blog/openclaw-security-101-vulnerabilities-hardening-2026/)
- [CSO Online: What CISOs Need to Know](https://www.csoonline.com/article/4129867/what-cisos-need-to-know-about-clawdbot-i-mean-moltbot-i-mean-openclaw.html)
- [Fortune: OpenClaw Security Risks](https://fortune.com/2026/02/12/openclaw-ai-agents-security-risks-beware/)
- [DigitalOcean Hardened 1-Click Deploy](https://www.digitalocean.com/blog/technical-dive-openclaw-hardened-1-click-app)
- [OpenClaw Security Hardening Guide (Medium)](https://alirezarezvani.medium.com/openclaw-security-my-complete-hardening-guide-for-vps-and-docker-deployments-14d754edfc1e)

### LiteLLM & Cost Management
- [LiteLLM Virtual Keys](https://docs.litellm.ai/docs/proxy/virtual_keys)
- [LiteLLM Budgets & Rate Limits](https://docs.litellm.ai/docs/proxy/users)
- [OpenClaw + LiteLLM Setup (Medium)](https://gdsks.medium.com/how-to-use-openclaw-with-azure-openai-using-litellm-proxy-7b7d05cddf13)

### Background & Context
- [OpenClaw Wikipedia](https://en.wikipedia.org/wiki/OpenClaw)
- [CNBC: From Clawdbot to OpenClaw](https://www.cnbc.com/2026/02/02/openclaw-open-source-ai-agent-rise-controversy-clawdbot-moltbot-moltbook.html)
- [Creati.ai: OpenClaw 145k+ Stars](https://creati.ai/ai-news/2026-02-11/openclaw-open-source-ai-agent-viral-145k-github-stars/)
- [OpenClaw vs Claude Code Comparison](https://www.getaiperks.com/en/blogs/10-openclaw-vs-claude-code)
- [OpenClaw Identity Architecture (MMNTM)](https://www.mmntm.net/articles/openclaw-identity-architecture)
- [24 Hours as Chief of Staff (Substack)](https://sparkryai.substack.com/p/24-hours-with-openclaw-the-ai-setup)
- [OpenClaw Marketing Playbook 2026](https://marketingagent.blog/2026/01/31/how-to-use-openclaw-ai-for-marketing-in-2026-a-complete-playbook/)
- [OpenClaw for Marketing Agencies (Serif)](https://www.serif.ai/openclaw/marketing-agencies)
- [OpenClaw Proactive Cron Guide](https://zenvanriel.nl/ai-engineer-blog/openclaw-cron-jobs-proactive-ai-guide/)
- [Anthropic Subscription Policy Discussion](https://www.answeroverflow.com/m/1467147858607341712)

---

*Last updated: 2026-02-13*

### docs/worktracking/2026-02-14-openclaw-ops-os-redesign.md

# OpenClaw Chief of Staff: Ops OS Redesign

**Date:** 2026-02-14
**Status:** Phases 1–6 Complete — Phase 7 (Validation & Tuning) Remaining
**Linear Project:** [OpenClaw Ops OS](https://linear.app/ultrathink-solutions/project/openclaw-ops-os-630ed09f8aff)
**Builds on:** [2026-02-12 OpenClaw + Axon Convergence Plan](./2026-02-12-openclaw-chief-of-staff-deployment.md)

## Linear Issues

| Phase | Issue | Priority | Status |
|-------|-------|----------|--------|
| Phase 1: Goal Framework & Workspace Files | [ULT-629](https://linear.app/ultrathink-solutions/issue/ULT-629) | P0 / Urgent | Done |
| Phase 2: Agent Config & Shared Skills | [ULT-630](https://linear.app/ultrathink-solutions/issue/ULT-630) | P0 / Urgent | Done |
| Phase 3: Cron Jobs & Scheduling | [ULT-631](https://linear.app/ultrathink-solutions/issue/ULT-631) | P0 / Urgent | Done |
| Phase 4: Content Pipeline & Multi-Model Review | [ULT-632](https://linear.app/ultrathink-solutions/issue/ULT-632) | P0 / Urgent | Done |
| Brand Guidelines Semantic Search | See [separate plan](./2026-02-14-brand-guidelines-semantic-search.md) | P0 / High | Done (Phases A-C) |
| Phase 5: Proactive Follow-Ups & Meeting Prep | [ULT-633](https://linear.app/ultrathink-solutions/issue/ULT-633) | P1 / High | Done |
| Phase 6: Email Triage (MVP Cron) | [ULT-634](https://linear.app/ultrathink-solutions/issue/ULT-634) | P2 / Medium | Done |
| Phase 7: Validation & Tuning | [ULT-635](https://linear.app/ultrathink-solutions/issue/ULT-635) | P1 / High | Backlog |

**Dependency chain:** ULT-629 + ULT-630 (parallel) → ULT-631 + ULT-632 + ULT-633 → ULT-635
**Completed:** 2026-02-14 (Phases 1–6 + brand guidelines A–C in a single day)
**Repo:** axon-internal-apps

---

## Table of Contents

- [Problem Statement](#problem-statement)
- [Requirements](#requirements)
- [Design Principles](#design-principles)
- [Architecture: Four Operating Loops](#architecture-four-operating-loops)
- [Goal Framework](#goal-framework)
- [Daily Standup](#daily-standup)
- [Delegation via Cross-Agent Sub-Agents](#delegation-via-cross-agent-sub-agents)
- [Content Pipeline with Multi-Model Review](#content-pipeline-with-multi-model-review)
- [Proactive Follow-Ups](#proactive-follow-ups)
- [Shared Skills & Memory Architecture](#shared-skills--memory-architecture)
- [Guidelines API Integration (Semantic Search)](#guidelines-api-integration-semantic-search)
- [Agent Roster Changes](#agent-roster-changes)
- [Scheduling Strategy: Cron vs Heartbeat](#scheduling-strategy-cron-vs-heartbeat)
- [Security Considerations](#security-considerations)
- [Implementation Plan](#implementation-plan)
- [Open Questions](#open-questions)
- [References & Sources](#references--sources)

---

## Problem Statement

The initial OpenClaw deployment (ULT-578 through ULT-611) established the **infrastructure layer** — a working NixOS systemd service with 4 agents, MCP adapters, Slack channel, Google Workspace integration, SOPS secrets, and systemd hardening. The convergence plan defined the three-layer architecture (Channel + Orchestration + Web UI) and integration contracts (REST, webhooks, Mem0).

What's missing is the **operating layer** — the system that turns infrastructure into a daily workflow. Today we have an **agent org chart** (clear roles for chief-of-staff, marketing, content, coding) but not an **operating system** (goals -> work items -> delegation -> execution -> reporting -> accountability).

### Specific gaps

1. **No goal framework.** Agents have no concept of monthly/weekly targets. Morning briefings report "what happened" instead of "are we on track."
2. **No daily standup.** The cron job config (`cron/jobs.json`) hasn't been created. The planned briefing prompt is a generic "check email, calendar, deals, issues."
3. **Delegation is theoretical.** SOUL.md says "delegate to marketing agent" but no cross-agent spawning is configured. `subagents.allowAgents` is not set.
4. **Content cadence is untracked.** "2 blog posts + 2 LinkedIn posts per week" isn't encoded anywhere. No content calendar, no pipeline state, no multi-model review workflow.
5. **No multi-model content review.** 6 models are available in LiteLLM but the content agent is fixed to Sonnet 4.5. The Opus <-> GPT review loop the founder uses manually isn't systematized.
6. **Brand voice is thin.** The Guidelines API (`/v1/guidelines`) exists in Postgres with typed categories but OpenClaw agents don't query it. Content SOUL.md has a 4-line brand voice section.
7. **Skills are duplicated.** `shared-memory/SKILL.md` is copy-pasted across 3 workspaces. `axon-api/SKILL.md` is duplicated in 2.
8. **No cross-repo awareness.** The chief-of-staff doesn't know about the 7 Ultrathink repos. It can't check PRs or recent commits across repos.
9. **Follow-ups are manual.** No meeting prep before prospect calls, no follow-up email drafts after meetings, no proactive CRM task hygiene.
10. **Coding agent has no memory.** Unlike the other three agents, it lacks shared-memory access and can't store/retrieve context about technical decisions.

### What we want

A daily operating rhythm where:

1. Monthly goals are set with the chief-of-staff (manually).
2. Every Monday, the system proposes a weekly plan derived from goals + current state. The founder approves/adjusts.
3. Every weekday morning, a standup pulls status from Linear, GitHub PRs, calendar, email, HubSpot/Apollo, and running campaigns — scored against weekly targets.
4. Work gets delegated: content writing (multi-model review), ABM campaigns (Temporal), coding tasks (Claude Code), outreach (LinkedIn/email).
5. The founder does some work manually (review email drafts, answer questions, adjust priorities) while agents handle execution.
6. Proactive follow-ups happen automatically — meeting prep before calls, draft emails after meetings, CRM task reminders.
7. Friday afternoon, a weekly scorecard summarizes progress against goals.

---

## Requirements

### Business Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| BR-1 | Monthly goal-setting with measurable targets (content count, campaigns, outreach, engineering) | P0 |
| BR-2 | Daily standup with goal-relative progress, actionable priorities, and meeting prep | P0 |
| BR-3 | Content cadence: 2 blog posts + 2 LinkedIn posts per week with multi-model review | P0 |
| BR-4 | 1-2 ABM campaigns per month with Slack-based approval flow | P0 |
| BR-5 | LinkedIn outreach targets tracked and reported | P1 |
| BR-6 | Proactive meeting prep and follow-up email drafts | P1 |
| BR-7 | Cross-repo awareness (PRs, commits, deploys across 7 repos) | P1 |
| BR-8 | Friday weekly scorecard summarizing progress vs goals | P1 |
| BR-9 | Brand voice and messaging guidelines consistently applied to all content | P0 |
| BR-10 | CRM pipeline hygiene (overdue tasks, aging deals, stale follow-ups) | P2 |

### Technical Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| TR-1 | Cross-agent sub-agent spawning via `subagents.allowAgents` | P0 |
| TR-2 | Shared skills directory via `skills.load.extraDirs` (dedup shared-memory, axon-api, google-workspace) | P0 |
| TR-3 | Memory search over worktracking docs via `memorySearch.extraPaths` | P1 |
| TR-4 | Cron jobs for daily standup, weekly planning, and weekly scorecard | P0 |
| TR-5 | Multi-model content review via sub-agent critique chain (Opus draft -> GPT review -> Opus refine) | P0 |
| TR-6 | Guidelines skill for content agent querying `POST /v1/guidelines/search` (semantic search) | P0 |
| TR-7 | Gmail PubSub for event-driven email triage | P2 |
| TR-8 | Cost optimization: use Sonnet/Haiku for cron collection, Opus for interactive judgment | P1 |

---

## Design Principles

### 1. Separate aggregation from decision-making

Don't burn Opus tokens on clerical work (listing tasks, fetching statuses, pulling metrics). Reserve Opus for judgment calls (prioritization, tradeoffs, strategic advice). Cron jobs run with cheaper models for collection; interactive Slack conversations use Opus for decisions.

### 2. Goals are first-class artifacts

Monthly goals, weekly plans, and sources of truth live as files in the agent workspace — queryable, version-controlled, and referenced by every scheduled job. Without goals, standups are noise.

### 3. Delegation is real, not theoretical

Cross-agent sub-agent spawning ([`subagents.allowAgents`](https://docs.openclaw.ai/tools/subagents)) makes delegation an actual system feature. The chief-of-staff can spawn a marketing sub-agent that runs with marketing's tools and workspace, gets results back, and makes decisions.

### 4. Composition over configuration

Use OpenClaw's existing primitives (cron, heartbeat, sub-agents, skills, memory search) rather than building custom infrastructure. The operating system lives in workspace files and config, not new Python code.

### 5. Event-driven over polling where possible

Gmail PubSub for email triggers, Temporal webhooks for campaign events, and calendar-aware heartbeat checks are better than "check every 2 hours." Polling is the fallback, not the default.

### 6. Security by systemd, not Docker

The dev server uses NixOS with systemd hardening (`ProtectSystem=strict`, `BindPaths`, `NoNewPrivileges`, etc.) instead of Docker sandboxing. Loopback binding + Tailscale provides network isolation. All sandbox recommendations assume this model.

---

## Architecture: Four Operating Loops

The operating system consists of four interlocking loops:

```text
+-----------------------------------------------------------------+
|                    PLANNING LOOP (Weekly)                        |
|                                                                 |
|  Monthly GOALS.md -> Monday Cron generates WEEKLY_PLAN.md       |
|  Founder reviews/adjusts -> System tracks against plan          |
|  Friday Cron generates WEEKLY_SCORECARD                         |
|                                                                 |
|  Input: GOALS.md, Linear state, campaign state, content state   |
|  Output: WEEKLY_PLAN.md (proposed), WEEKLY_SCORECARD (actual)   |
+-------------------------------+---------------------------------+
                                |
+-------------------------------v---------------------------------+
|                   EXECUTION LOOP (Daily)                        |
|                                                                 |
|  7am Cron: Daily standup (Sonnet collects, Opus decides)        |
|  Pulls: Linear, PRs, Calendar, Email, HubSpot, Campaigns       |
|  Reports: Goal progress, priorities, blockers, meeting prep     |
|                                                                 |
|  Founder responds -> interactive Opus conversation              |
|  Delegates tasks -> sub-agents execute in parallel              |
+-------------------------------+---------------------------------+
                                |
+-------------------------------v---------------------------------+
|                  DELEGATION LOOP (On-demand)                    |
|                                                                 |
|  Chief-of-staff spawns sub-agents:                              |
|                                                                 |
|  +---------------+  +---------------+  +---------------+       |
|  | Marketing     |  | Content       |  | Coding        |       |
|  | sub-agent     |  | sub-agent     |  | sub-agent     |       |
|  |               |  |               |  |               |       |
|  | Apollo, GA,   |  | Multi-model   |  | Claude Code   |       |
|  | LinkedIn MCP  |  | review loop   |  | subprocess    |       |
|  | HubSpot, etc  |  | Guidelines    |  | Full repo     |       |
|  +------+--------+  +------+--------+  +------+--------+       |
|         | results          | drafts          | PRs              |
|         +------------------+-----------------+                  |
|                            |                                    |
|  Chief-of-staff merges results -> presents to founder           |
+-------------------------------+---------------------------------+
                                |
+-------------------------------v---------------------------------+
|                PROACTIVE LOOP (Continuous)                       |
|                                                                 |
|  Heartbeat (every 30m, business hours):                         |
|  - Calendar: prep for meetings in next 2h                       |
|  - Email: flag VIP/urgent threads                               |
|  - Campaigns: alert on anomalies or completions                 |
|  - CRM: overdue tasks, aging deals                              |
|                                                                 |
|  Gmail PubSub (event-driven):                                   |
|  - VIP email arrives -> instant triage + draft reply            |
|                                                                 |
|  Temporal Webhooks (event-driven):                              |
|  - Campaign approval needed -> Slack notification               |
|  - Campaign complete -> results summary                         |
|                                                                 |
|  Output: Suppress if nothing matters (HEARTBEAT_OK)             |
+-----------------------------------------------------------------+
```

### How the loops connect

1. **Planning** sets targets. **Execution** reports against them.
2. **Execution** identifies work. **Delegation** assigns it.
3. **Delegation** produces outputs. **Proactive** monitors them.
4. **Proactive** surfaces exceptions that feed back into **Execution**.

---

## Goal Framework

### File structure in chief-of-staff workspace

```text
workspace-chief-of-staff/
+-- SOUL.md               # Identity (updated with orchestrator role)
+-- USER.md               # Founder context (existing)
+-- GOALS.md              # Monthly goals with measurable targets (NEW)
+-- WEEKLY_PLAN.md         # Auto-generated Monday, human-approved (NEW)
+-- SOURCES.md            # Repos, Linear projects, CRM segments (NEW)
+-- HEARTBEAT.md          # Proactive monitoring (REWRITTEN)
+-- memory/               # Daily session logs (OpenClaw native)
+-- MEMORY.md             # Curated long-term memory (OpenClaw native)
+-- skills/               # Agent-specific skill overrides
```

### GOALS.md structure

The monthly goals file is **manually authored by the founder** at the start of each month (or updated mid-month). The system reads it but never writes it — human authority over goals is non-negotiable.

```markdown
# GOALS.md -- [Month] [Year]

## Monthly Objectives
1. **Content:** Publish N blog posts, N LinkedIn posts
2. **ABM:** Run N campaigns targeting [verticals]
3. **Outreach:** N LinkedIn connections, N outreach messages
4. **Engineering:** Ship [features], close N issues on [projects]
5. **Pipeline:** N qualified meetings booked

## Weekly Targets (derived from monthly)
- [Specific weekly breakdown]

## KPIs to Track
- [Metrics with data sources]

## Current Priorities (ranked)
1. [Highest priority with reasoning]
2. [...]
```

### SOURCES.md structure

Documents all systems of record so the standup knows where to look:

```markdown
# SOURCES.md -- Systems of Record

## Repositories
| Repo | Path | Check for | Linear Project |
|------|------|-----------|----------------|
| axon-internal-apps | ~/src/axon-internal-apps | PRs, deploys | Internal Apps Monorepo |
| ultrathink-site | ~/src/ultrathink-site | Blog posts | Ultrathink Website |
| axon-mcp-servers | ~/src/axon-mcp-servers | MCP updates | Axon MCP Servers |
| axon-platform-infrastructure | ~/src/axon-platform-infrastructure | Infra changes | Axon Platform Infrastructure |
| linkedin-campaign-manager-mcp | ~/src/linkedin-campaign-manager-mcp | LinkedIn MCP | Axon MCP Servers |
| axon-platform-manifests | ~/src/axon-platform-manifests | Deploy configs | Axon Platform Services |
| axon-platform-aws-infrastructure | ~/src/axon-platform-aws-infrastructure | AWS infra | Axon Platform Infrastructure |

## Linear
- Team: UltraThink Solutions (1cc2e21d-7e89-4545-a576-1cd394672156)
- Key projects: Internal Apps Monorepo, Marketing Agent, Ultrathink Website, Axon MCP Servers

## CRM
- HubSpot: deal pipeline, contact activities, task management
- Apollo: company enrichment, outreach sequences

## Content
- Blog: ultrathink-site repo, /src/content/blog/
- LinkedIn: manual posting (track count in GOALS.md)
- Brand guidelines: Axon API POST /v1/guidelines/search (semantic search)
```

### Auto-generated plans

The Monday morning cron job generates `WEEKLY_PLAN.md` by:
1. Reading `GOALS.md` for monthly targets
2. Checking Linear for in-progress/backlog issues
3. Checking content pipeline state (what's drafted, what's published this month)
4. Checking campaign state
5. Proposing a weekly plan with specific deliverables per day

The founder reviews the plan in Slack and approves/adjusts. The daily standup then tracks against this plan.

---

## Daily Standup

### Design

The daily standup runs as a cron job at 7am PT weekdays. It uses **Sonnet** for the collection phase (cheaper, sufficient for data aggregation) and delivers to Slack. When the founder responds interactively, the conversation uses **Opus** (the chief-of-staff's primary model) for judgment and decision-making.

### Standup output structure

```markdown
## [Date] Daily Standup

### Goal Progress (vs WEEKLY_PLAN.md)
- Content: X/2 blog posts, X/2 LinkedIn posts this week
- Engineering: X issues closed, Y PRs merged
- Outreach: X/N messages sent this week
- Campaigns: [status of running campaigns]

### Today's Calendar
- [Time] [Event] [Prep needed?]
- [Meeting prep briefs for prospect/investor meetings]

### Priority Actions Today
1. [Highest priority with reasoning -- tied to weekly plan]
2. [...]
3. [...]

### Blockers & Decisions Needed
- [Anything requiring human input]

### Delegation Proposals
- Marketing: [research tasks to delegate]
- Content: [content to draft/review]
- Coding: [issues to assign to Claude Code]

### Ops Hygiene
- Stale PRs: [PRs open > 3 days]
- Overdue tasks: [Linear issues past due]
- CRM: [Aging deals, overdue follow-ups]
```

### Data sources queried

| Source | Query method | What to pull |
|--------|-------------|--------------|
| GOALS.md, WEEKLY_PLAN.md | Read workspace files | Targets to track against |
| SOURCES.md | Read workspace file | Which repos/projects to check |
| Linear | MCP adapter (linear) | In-progress issues, backlog, blockers |
| GitHub | `exec` + `git log` across repos in SOURCES.md | Open PRs, recent merges |
| Google Calendar | `gog calendar events --today` | Today's meetings |
| Gmail | `gog gmail search 'is:unread newer_than:1d'` | Urgent/VIP emails |
| HubSpot | MCP adapter (hubspot) | Deal pipeline, tasks due today |
| Apollo | MCP adapter (apollo) | Outreach sequence status |
| Axon API | `curl /v1/abm/campaigns?user_id=nick` | Campaign status/metrics |
| Mem0 | Shared memory search | Overnight events, campaign completions |

---

## Delegation via Cross-Agent Sub-Agents

### How it works

OpenClaw's sub-agent system ([Sub-Agents Docs](https://docs.openclaw.ai/tools/subagents)) allows the chief-of-staff to spawn isolated sub-agents that run under other agent IDs. This means:

1. The CoS invokes `sessions_spawn` with `agentId: "marketing"`
2. A new session is created in the marketing agent's workspace, with marketing's tools and model
3. The sub-agent executes the task and returns results
4. The CoS merges results and presents to the founder

### Configuration

```nix
# In openclaw.nix, chief-of-staff agent definition:
{
  id = "chief-of-staff";
  subagents = {
    allowAgents = [ "marketing" "content" "coding" ];
    maxConcurrent = 4;
    archiveAfterMinutes = 120;
  };
}
```

### Delegation patterns

| Task type | Delegated to | Model | Example |
|-----------|-------------|-------|---------|
| Company research | Marketing sub-agent | Sonnet | "Research Nordstrom for ABM targeting" |
| Analytics query | Marketing sub-agent | Sonnet | "Pull GA traffic for last 7 days" |
| Blog post draft | Content sub-agent | Opus | "Write a blog post about AI in ABM" |
| LinkedIn post | Content sub-agent | Sonnet | "Write a LinkedIn post about [topic]" |
| Content review (GPT) | Content sub-agent | GPT-5.1 | "Review this draft for clarity and gaps" |
| Feature development | Coding sub-agent | Sonnet | "Implement the guidelines skill (ULT-XXX)" |
| Bug fix | Coding sub-agent | Sonnet | "Fix the type error in chat_agent.py" |

---

## Content Pipeline with Multi-Model Review

### The problem

The founder currently does multi-round content review manually: draft in Claude, review in ChatGPT, refine in Claude, repeat. This should be systematized as a skill that the content agent orchestrates.

### Architecture

```text
Content agent receives brief (from CoS delegation or direct request)
    |
    v
Step 1: Query Guidelines API
    |   POST /v1/guidelines/search -> brand voice, messaging, positioning (semantic)
    |
    v
Step 2: Search Mem0 for context
    |   Previous content on this topic, company intel, audience insights
    |
    v
Step 3: Draft with Opus 4.6
    |   Primary model, deep reasoning, creative generation
    |   Output: full draft + rationale for key choices
    |
    v
Step 4: Adversarial review with GPT-5.1 (sub-agent)
    |   Content agent spawns sub-agent: model=gpt-5.1
    |   Prompt: "Review this draft against the brand guidelines. Identify:
    |            weak arguments, missing perspectives, tone inconsistencies,
    |            factual gaps, SEO issues. Be specific and constructive."
    |   Output: structured critique with line-by-line feedback
    |
    v
Step 5: Refine with Opus (back to primary model)
    |   Integrate GPT critique, revise problem sections
    |   Optionally: spawn another GPT sub-agent for final check
    |
    v
Step 6: Present to founder for human review
    |   Deliver via Slack with summary of review rounds
    |   Founder approves, requests changes, or adjusts
    |
    v
Step 7: Store brand decisions in Mem0
    |   New terminology choices, tone decisions, content patterns
    |
    v
Ready for publication
```

### Cost model

| Step | Model | Est. tokens | Cost per run |
|------|-------|------------|--------------|
| Draft | Opus 4.6 | ~4K in / ~2K out | ~$0.15 |
| Review | GPT-5.1 | ~4K in / ~1K out | ~$0.02 |
| Refine | Opus 4.6 | ~6K in / ~2K out | ~$0.18 |
| **Total per content piece** | | | **~$0.35** |

At 4 pieces/week (2 blog + 2 LinkedIn), that's ~$1.40/week or ~$6/month for multi-model content review.

---

## Proactive Follow-Ups

### Redesigned HEARTBEAT.md

The heartbeat runs every 30 minutes during business hours. It reads `HEARTBEAT.md` and suppresses output when nothing needs attention (`HEARTBEAT_OK`).

Key changes from current version:
- **Calendar-aware**: Prep for meetings in the next 2 hours
- **Post-meeting follow-up**: After a meeting ends, suggest follow-up actions
- **VIP email triage**: Flag high-priority unread emails from prospects/investors
- **Pipeline hygiene**: Overdue HubSpot tasks, aging deals, stale follow-ups

### Email Triage (Phase 6 — MVP Cron)

The original plan called for Gmail PubSub real-time triage. We implemented an **hourly cron MVP** instead (`cron/jobs.json`, `email-triage` job) to validate the triage logic before investing in PubSub infrastructure. The cron:

1. Runs hourly during business hours (Sonnet, isolated session)
2. Reads `email-triage:last_run` from Mem0 for gapless lookback window
3. Fetches unread emails via `gog gmail search`
4. Gates on VIP senders (post-retrieval filtering against HubSpot/Apollo/Mem0)
5. Triages VIP emails: read, summarize, draft reply (NEVER send)
6. Delivers to Slack for founder review
7. Updates Mem0 timestamp on success

**Future:** Upgrade to Gmail PubSub ([docs](https://docs.openclaw.ai/automation/gmail-pubsub)) once MVP triage logic is validated (ULT-634 follow-up).

### Meeting prep flow

```text
Heartbeat detects meeting in 90 minutes
    |
    v
Is it a prospect/investor meeting? (check calendar metadata)
    |
    +-- Yes -> Generate meeting prep brief:
    |         1. Search Mem0 for previous interactions
    |         2. Search email for recent thread with attendee
    |         3. If company: pull Apollo enrichment via marketing sub-agent
    |         4. Compile: attendee context, discussion topics,
    |            open items, suggested talking points
    |         5. Deliver to Slack
    |
    +-- No -> Suppress (HEARTBEAT_OK)
```

---

## Shared Skills & Memory Architecture

### Shared skills directory

Move duplicated skills to `~/.openclaw/skills/` and configure `skills.load.extraDirs` ([Skills Config Docs](https://docs.openclaw.ai/tools/skills-config)):

```text
~/.openclaw/skills/               # Shared (lowest precedence)
+-- shared-memory/SKILL.md        # Mem0 access (all agents)
+-- axon-api/SKILL.md             # Axon platform API (CoS + marketing read, CoS write)
+-- google-workspace/SKILL.md     # Gmail + Calendar
```

Per-workspace skills remain for agent-specific overrides (highest precedence, per [Skills Docs](https://docs.openclaw.ai/tools/skills)):
```text
workspace-content/skills/
+-- content-pipeline/SKILL.md     # Multi-model review workflow (NEW)
+-- guidelines/SKILL.md           # Guidelines API access (NEW)
```

### Configuration in openclaw.nix

```nix
skills = {
  load = {
    extraDirs = [ "${openclawHome}/skills" ];
  };
};
```

### Memory architecture

Two complementary memory systems:

**OpenClaw native memory** — workspace files indexed by `memorySearch`:
- `memory/YYYY-MM-DD.md` — daily session logs
- `MEMORY.md` — curated long-term facts
- `memorySearch.extraPaths: ["/home/dev/src/axon-internal-apps/docs/"]` — worktracking docs, architecture docs, guides
- Supports hybrid search (vector + BM25) per [Memory Docs](https://docs.openclaw.ai/concepts/memory)

**Mem0 shared memory** — cross-system context:
- Qdrant (vectors) + Neo4j (graph) + Redis (cache)
- Business context, campaign results, strategic decisions, company research, brand choices
- Accessible from all 4 OpenClaw agents + Axon backend

---

## Guidelines API Integration (Semantic Search)

> **Detailed implementation plan:** [2026-02-14 Brand Guidelines Semantic Search](./2026-02-14-brand-guidelines-semantic-search.md)

### Architecture (Revised)

The original plan assumed a simple CRUD API with `GET /active/all` dumping all guidelines. After auditing the actual brand content across `ultrathink-site`, this repo, and Google Drive, the requirements are significantly different:

- **Hundreds of branded chunks** (terms, phrases, solution positioning, offering descriptions) — not 5 flat documents
- **Semantic retrieval** — content agent asks "how do we describe our engagement model?" and gets the specific Outcome Partnership positioning with exact branded phrases
- **Consistency enforcement** — branded terms (Synapse Cycle, Pilot Purgatory, The AI Execution Gap) must be used consistently across all content

### Final State

- **Two-tier storage**: Postgres (CRUD admin) + Qdrant (semantic search via `brand_guidelines` collection)
- **New endpoint**: `POST /v1/guidelines/search` — semantic search with category filtering
- **Existing Qdrant infra reused**: `QdrantRepository` (1,025 lines), `EmbeddingService` (LiteLLM ada-002, 1536D)
- **Ingestion pipeline**: Chunks content from ultrathink-site, this repo's brand docs, and Google Drive into Qdrant
- **Content agent skill**: `guidelines/SKILL.md` calls semantic search, not bulk fetch
- **Google Drive access**: Via existing `google-docs` MCP server in `axon-mcp-servers` (currently disabled, needs enabling)

### Brand Content Sources

| Source | Location | Content |
|--------|----------|---------|
| ultrathink-site | `../ultrathink-site/src/content/` | 9 solutions, 2 offerings (Synapse Cycle, Axon), positioning, blog posts, case studies, engagement model |
| This repo | `infrastructure/openclaw/workspaces/content/` | Voice & tone, content templates, brand voice rules |
| This repo | `packages/marketing-templates/` | Color reference, whitepaper spec, visual design system |
| This repo | `ultrathink-complete-style-guide.html` | 284KB visual style guide (colors, typography, components) |
| Google Drive | TBD (via MCP) | Pitch decks, brand docs, positioning materials |

---

## Agent Roster Changes

### Summary of changes to `openclaw.nix`

| Agent | Change | Reasoning |
|-------|--------|-----------|
| **chief-of-staff** | Add `subagents.allowAgents: ["marketing", "content", "coding"]` | Enable real delegation |
| **chief-of-staff** | Add workspace files: GOALS.md, SOURCES.md, WEEKLY_PLAN.md | Goal framework |
| **chief-of-staff** | Rewrite HEARTBEAT.md for calendar/pipeline awareness | Proactive follow-ups |
| **content** | Add `content-pipeline/SKILL.md` + `guidelines/SKILL.md` | Multi-model review + brand voice |
| **coding** | Gains `shared-memory` via shared skills dir | Technical decision memory |
| **all** | Add `skills.load.extraDirs` pointing to shared skills | Dedup |
| **all** | Add `memorySearch.extraPaths` pointing to docs/ | Contextual search |

### Model strategy by context

| Context | Model | Reasoning |
|---------|-------|-----------|
| Daily standup cron (collection) | Sonnet 4.5 | Cheaper, sufficient for data aggregation |
| Interactive Slack conversation | Opus 4.6 | Judgment, priorities, strategic advice |
| Marketing research sub-agent | Sonnet 4.5 | Data-driven, structured output |
| Content draft | Opus 4.6 | Deep reasoning, creative generation |
| Content review (adversarial) | GPT-5.1 | Different perspective, independent critique |
| Content refinement | Opus 4.6 | Integration and polish |
| Coding delegation | Sonnet 4.5 | Task description; Claude Code does heavy lifting |
| Weekly planning cron | Opus 4.6 | Strategic, needs judgment for prioritization |
| Heartbeat monitoring | Haiku 4.5 | Cheapest, sufficient for status checks |

---

## Scheduling Strategy: Cron vs Heartbeat

### When to use Cron

Cron is for **predictable, time-based jobs** with guaranteed delivery. Use isolated sessions to avoid polluting the main conversation ([Cron Docs](https://docs.openclaw.ai/automation/cron-jobs)).

| Job | Schedule | Agent | Model | Session | Delivery |
|-----|----------|-------|-------|---------|----------|
| Daily standup | `0 7 * * 1-5` (7am PT) | chief-of-staff | sonnet | isolated | Slack DM |
| Monday weekly plan | `0 7 * * 1` (7am PT, Mon) | chief-of-staff | opus | main | Slack DM |
| Friday scorecard | `0 16 * * 5` (4pm PT, Fri) | chief-of-staff | opus | main | Slack DM |
| Content cadence check | `0 9 * * 1,4` (9am PT, Mon+Thu) | content | sonnet | isolated | Slack DM |

### When to use Heartbeat

Heartbeat is for **continuous monitoring with suppression**. Reads `HEARTBEAT.md` every 30 minutes and only alerts when something needs attention ([Heartbeat Docs](https://docs.openclaw.ai/gateway/heartbeat)).

| Check | Frequency | Suppress when |
|-------|-----------|---------------|
| Calendar meeting prep | Every 30m | No meetings in next 2h |
| VIP email triage | Every 30m | No unread VIP emails |
| Campaign anomaly detection | Every 30m | All campaigns nominal |
| CRM task hygiene | Every 30m | No overdue tasks |

### When to use Webhooks/Hooks

Event-driven triggers for immediate response:

| Trigger | Source | Response |
|---------|--------|----------|
| Campaign needs approval | Temporal -> OpenClaw `/hooks/agent` | Present plan in Slack |
| Campaign complete | Temporal -> OpenClaw `/hooks/agent` | Summarize results |
| VIP email arrives | Gmail PubSub -> OpenClaw hook | Triage + draft reply |

---

## Security Considerations

### Existing hardening (no changes needed)

The systemd service config in `openclaw.nix` already provides:
- `ProtectSystem = "strict"` — read-only filesystem except explicit BindPaths
- `ProtectHome = "tmpfs"` — empty home except BindPaths
- `PrivateTmp`, `NoNewPrivileges`, `RestrictNamespaces`, `LockPersonality`
- Explicit `BindPaths` for OpenClaw home, repos, npm prefix, gogcli config
- Loopback binding (invisible to public internet)
- Tailscale-only SSH access

### Memory safety

- **Trusted writers only**: Only agent interactions and Axon backend write to Mem0. External webhook content is treated as untrusted ([OpenClaw Security](https://docs.openclaw.ai/gateway/security)).
- **Session isolation**: Webhook-triggered sessions use `hook:workflow:{id}` keys, preventing payload pollution of main conversation.
- **memorySearch.extraPaths**: Read-only indexing of docs/ directory. Agents can search but not modify indexed files.

### Sub-agent isolation

Cross-agent sub-agents run in isolated sessions with the target agent's tool restrictions. A marketing sub-agent can only use marketing's allowed tools. The chief-of-staff's broader permissions don't cascade.

---

## Implementation Plan

### Phase 1: Goal Framework & Workspace Files

**Priority:** P0
**Effort:** 2-3 hours
**PR:** #346

**Goal:** Chief-of-staff has queryable goals, sources, and planning structure.

**Tasks:**
- [x] Create `GOALS.md` template with February 2026 targets
- [x] Create `SOURCES.md` with repo list, Linear projects, CRM segments
- [x] Rewrite `SOUL.md` to include orchestrator role and sub-agent delegation instructions
- [x] Update `USER.md` with current priorities
- [x] Rewrite `HEARTBEAT.md` for calendar/pipeline-aware proactive monitoring

**Acceptance Criteria:**
- GOALS.md has measurable monthly targets
- SOURCES.md covers all 7 repos, Linear projects, and CRM
- Agent identity reflects orchestrator role with decision framework

### Phase 2: Agent Config & Shared Skills

**Priority:** P0
**Effort:** 3-4 hours
**PR:** #347

**Goal:** Cross-agent delegation works, skills are deduplicated, memory search covers docs.

**Tasks:**
- [x] Add `subagents.allowAgents` to chief-of-staff agent config in `openclaw.nix`
- [x] Add `skills.load.extraDirs` to openclaw.nix config template
- [x] Add `memorySearch.extraPaths` to openclaw.nix config template
- [x] Create `~/.openclaw/skills/` directory structure in Nix preStart
- [x] Move shared-memory, axon-api, google-workspace to shared skills source in repo
- [x] Remove duplicated skills from individual workspace source directories
- [x] Coding agent gains shared-memory via shared dir (no config change needed)
- [ ] Deploy config changes to dev server (`nixos-rebuild switch`)
- [ ] Verify sub-agent spawning works (CoS -> marketing test)

**Acceptance Criteria:**
- CoS can spawn sub-agents as marketing/content/coding
- Shared skills visible to all agents
- `memorySearch` indexes docs/ directory
- Coding agent has Mem0 access

### Phase 3: Cron Jobs & Scheduling

**Priority:** P0
**Effort:** 4-5 hours
**PR:** #348

**Goal:** Daily standup, weekly planning, and weekly scorecard run on schedule.

**Tasks:**
- [x] Create `cron/jobs.json` with daily standup job (7am PT, Sonnet, isolated)
- [x] Create Monday weekly planning job (7am PT, Opus, main session)
- [x] Create Friday scorecard job (4pm PT, Opus, main session)
- [x] Create content cadence check job (Mon+Thu 9am, Sonnet, isolated)
- [x] Write detailed standup prompt that references GOALS.md, SOURCES.md
- [x] Write weekly planning prompt that generates WEEKLY_PLAN.md
- [x] Write Friday scorecard prompt that scores week against plan
- [ ] Deploy cron config to dev server
- [ ] Test each job manually (`openclaw cron run <jobId>`)
- [ ] Verify Slack delivery for all outputs

**Acceptance Criteria:**
- Daily standup runs at 7am PT with goal-relative progress
- Monday plan generates actionable weekly plan for approval
- Friday scorecard summarizes actual vs planned
- All outputs delivered to Slack DM

### Phase 4: Content Pipeline & Multi-Model Review

**Priority:** P0
**Effort:** 2-3 hours (content pipeline skill only — guidelines work is separate)
**PR:** #349

**Goal:** Multi-model content review works end-to-end. Guidelines integration is a separate workstream.

**Tasks:**
- [x] Create `content-pipeline/SKILL.md` with multi-model review workflow
- [ ] Test multi-model review: Opus draft -> GPT-5.1 review (sub-agent) -> Opus refine
- [ ] Verify sub-agent model override works (content agent spawning GPT sub-agent)
- [ ] Test content cadence tracking in conjunction with Phase 3 cron jobs

**Acceptance Criteria:**
- Multi-model review produces structured critique + refined output
- Review rounds are visible in the agent's output (transparency)
- Content agent can spawn GPT-5.1 sub-agent for adversarial review

> **Note:** Brand guidelines semantic search is a separate workstream with its own implementation plan and Linear issues. See [2026-02-14 Brand Guidelines Semantic Search](./2026-02-14-brand-guidelines-semantic-search.md). Guidelines integration is now complete (ULT-636, ULT-637, ULT-638).

### Phase 5: Proactive Follow-Ups

**Priority:** P1
**Effort:** 2-3 hours
**PR:** #355

**Goal:** Calendar-aware meeting prep and post-meeting follow-ups work automatically.

**Tasks:**
- [x] Implement meeting prep in HEARTBEAT.md (detect meetings in next 2h)
- [x] Implement post-meeting follow-up suggestions (Mem0 state tracking)
- [x] Implement VIP email triage in heartbeat (post-retrieval gating)
- [x] Implement CRM pipeline hygiene checks (HubSpot MCP)
- [x] Implement infrastructure health checks (scoped to critical namespaces)
- [ ] Test heartbeat suppression (HEARTBEAT_OK when nothing needs attention)
- [ ] Verify meeting prep quality for prospect/investor meetings

**Acceptance Criteria:**
- Meeting prep briefs delivered before prospect meetings (external = non-@ultrathink.com attendee)
- Post-meeting follow-up suggestions with draft emails (Mem0 state lifecycle: prepped → followup_suggested)
- VIP emails flagged within 30 minutes
- Heartbeat silent when nothing needs attention

### Phase 6: Email Triage (MVP Cron)

**Priority:** P2
**Effort:** 1-2 hours
**PR:** #353

**Goal:** Hourly VIP email triage via cron job. Full Gmail PubSub deferred until triage logic is validated.

**Scope change:** Punted on full PubSub architecture (GCP topic, `gog gmail watch serve`, webhook wiring) in favor of an hourly cron MVP. The cron uses Mem0-backed `email-triage:last_run` timestamps for a gapless lookback window and post-retrieval VIP filtering against HubSpot/Apollo/Mem0 contacts.

**Tasks:**
- [x] Add `email-triage` cron job to `cron/jobs.json` (hourly, business hours, Sonnet, isolated)
- [x] Implement Mem0-backed lookback window (`email-triage:last_run` key)
- [x] Implement VIP sender gating (post-retrieval filtering via HubSpot/Apollo/Mem0)
- [x] Add safety boundaries for untrusted external email content
- [ ] Test end-to-end: cron fires -> agent triages -> Slack notification
- [ ] Validate VIP filtering accuracy (false positives/negatives)

**Acceptance Criteria:**
- Hourly cron triages unread VIP emails with Mem0-backed lookback
- Non-VIP emails suppressed (no spam)
- External content handled with safety boundaries (prompt injection mitigation)
- Future: upgrade to Gmail PubSub for real-time triage once MVP is validated

### Phase 7: Validation & Tuning (Ongoing, 2 weeks)

**Priority:** P1
**Effort:** Ongoing

**Goal:** System runs reliably for 2 weeks with real usage.

**Tasks:**
- [ ] Run daily standups for 2 weeks, tune prompt based on output quality
- [ ] Run weekly planning for 2 cycles, tune based on plan quality
- [ ] Tune HEARTBEAT.md based on signal-to-noise ratio
- [ ] Tune content pipeline based on content quality
- [ ] Review LiteLLM cost dashboard -- adjust model selection if needed
- [ ] Verify shared memory quality (useful signals vs noise)
- [ ] Verify cross-repo awareness (are PR/commit summaries accurate?)
- [ ] Document any issues and resolutions

**Acceptance Criteria:**
- Daily standups are actionable (founder acts on >50% of priorities)
- Weekly plans are realistic (>70% of planned items completed)
- Content pipeline produces publish-ready content in <3 review rounds
- Heartbeat noise ratio acceptable (< 2 false alerts per day)
- Monthly cost within budget

---

## Open Questions

1. **Content publishing workflow**: After content is approved, how does it get published? Blog posts need to land in the `ultrathink-site` repo as Astro content files. LinkedIn posts are manual. Should the coding agent handle blog post commits?

2. **WEEKLY_PLAN.md lifecycle**: Should the weekly plan be a persistent file that accumulates, or overwritten each Monday? Recommendation: overwrite, but store previous plans in memory for trend analysis.

3. **Cross-repo git access**: The coding agent has repo access via BindPaths, but the chief-of-staff's `exec` tool running `git log` across repos requires those paths too. Current BindPaths include `/home/dev/src` which covers all repos.

4. **HubSpot MCP readiness**: The HubSpot MCP server pod is defined but credentials may not be populated. Need to verify before enabling CRM pipeline hygiene.

5. **Cron timezone handling**: The dev server runs UTC. OpenClaw cron supports `tz` field per job. Need to verify this works correctly with `America/Los_Angeles` for all scheduled jobs.

---

## References & Sources

### OpenClaw Documentation
- [Sub-Agents](https://docs.openclaw.ai/tools/subagents) — Cross-agent spawning via `subagents.allowAgents`
- [Cron Jobs](https://docs.openclaw.ai/automation/cron-jobs) — Scheduled task configuration
- [Heartbeat](https://docs.openclaw.ai/gateway/heartbeat) — Periodic monitoring with suppression
- [Skills](https://docs.openclaw.ai/tools/skills) — Skill loading and precedence
- [Skills Config](https://docs.openclaw.ai/tools/skills-config) — `skills.load.extraDirs` for shared skills
- [Memory](https://docs.openclaw.ai/concepts/memory) — `memorySearch.extraPaths` for additional indexing
- [Agent Workspace](https://docs.openclaw.ai/concepts/agent-workspace) — Workspace file structure
- [Hooks](https://docs.openclaw.ai/automation/hooks) — Built-in hooks including `bootstrap-extra-files`
- [Gmail PubSub](https://docs.openclaw.ai/automation/gmail-pubsub) — Event-driven email triggers
- [Webhooks](https://docs.openclaw.ai/automation/webhook) — External system triggers
- [Broadcast Groups](https://docs.openclaw.ai/channels/broadcast-groups) — Multi-agent message routing
- [Security](https://docs.openclaw.ai/gateway/security) — Security hardening checklist
- [Multi-Agent Routing](https://docs.openclaw.ai/concepts/multi-agent) — Agent isolation and routing
- [Creating Skills](https://docs.openclaw.ai/tools/creating-skills) — Skill authoring format

### Prior Art
- [2026-02-12 OpenClaw + Axon Convergence Plan](./2026-02-12-openclaw-chief-of-staff-deployment.md) — Foundation architecture
- [Memory Poisoning Issue #12524](https://github.com/openclaw/openclaw/issues/12524) — Security consideration for persistent memory
- [Mem0 OpenClaw Integration](https://docs.mem0.ai/integrations/openclaw) — Cross-system memory bridge

### Existing Infrastructure
- `infrastructure/modules/openclaw.nix` — NixOS module (systemd service, agents, config)
- `infrastructure/openclaw/workspaces/` — Agent identity and skill files
- `proto/marketing/guideline/v1/guideline.proto` — Guidelines data model
- `apps/marketing-agent/backend/app/routers/guideline.py` — Guidelines CRUD API
- `apps/marketing-agent/backend/app/db/models/guideline.py` — Guidelines SQLAlchemy model

---

*Last updated: 2026-02-14 (post-implementation update — Phases 1–6 complete)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "namabile",
  "slug": "openclaw-logfire",
  "displayName": "OpenClaw Logfire",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771225599331,
    "commit": "https://github.com/openclaw/skills/commit/a62e9e4f2959bed5eba17d0f1f4d80bc9157e120"
  },
  "history": []
}
```

### eslint.config.js

```javascript
import eslint from '@eslint/js';
import tseslint from 'typescript-eslint';
import { fileURLToPath } from 'node:url';
import { dirname } from 'node:path';

const __dirname = dirname(fileURLToPath(import.meta.url));

export default tseslint.config(
  eslint.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files: ['src/**/*.ts'],
    languageOptions: {
      parserOptions: {
        projectService: true,
        tsconfigRootDir: __dirname,
      },
    },
    rules: {
      '@typescript-eslint/no-unused-vars': [
        'error',
        { argsIgnorePattern: '^_', varsIgnorePattern: '^_' },
      ],
      '@typescript-eslint/no-explicit-any': 'warn',
    },
  },
  {
    ignores: ['dist/', 'node_modules/', '**/*.test.ts'],
  },
);
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-logfire",
  "kind": "observability",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "token": {
        "type": "string",
        "description": "Logfire write token. Falls back to LOGFIRE_TOKEN env var."
      },
      "projectUrl": {
        "type": "string",
        "description": "Logfire project URL for clickable trace links."
      },
      "region": {
        "type": "string",
        "enum": ["us", "eu"],
        "default": "us",
        "description": "Logfire region (US or EU endpoint)."
      },
      "environment": {
        "type": "string",
        "default": "development",
        "description": "Deployment environment label."
      },
      "serviceName": {
        "type": "string",
        "default": "openclaw-agent",
        "description": "OTEL service name for resource identification."
      },
      "providerName": {
        "type": "string",
        "description": "GenAI provider name (e.g. 'anthropic', 'openai')."
      },
      "captureToolInput": {
        "type": "boolean",
        "default": true,
        "description": "Record tool call arguments as span attributes."
      },
      "captureToolOutput": {
        "type": "boolean",
        "default": false,
        "description": "Record tool results as span attributes (verbose)."
      },
      "toolInputMaxLength": {
        "type": "integer",
        "default": 2048,
        "description": "Max character length for captured tool input."
      },
      "toolOutputMaxLength": {
        "type": "integer",
        "default": 512,
        "description": "Max character length for captured tool output."
      },
      "captureStackTraces": {
        "type": "boolean",
        "default": true,
        "description": "Include stack traces in error spans."
      },
      "captureMessageContent": {
        "type": "boolean",
        "default": false,
        "description": "Record message text (privacy-sensitive)."
      },
      "captureToolDefinitions": {
        "type": "boolean",
        "default": false,
        "description": "Record tool schemas in inference events."
      },
      "captureInferenceEvents": {
        "type": "boolean",
        "default": false,
        "description": "Emit gen_ai.client.inference.operation.details events."
      },
      "redactSecrets": {
        "type": "boolean",
        "default": true,
        "description": "Strip API keys, tokens, and JWTs from recorded data."
      },
      "distributedTracing": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "enabled": {
            "type": "boolean",
            "default": false,
            "description": "Enable W3C traceparent injection/extraction."
          },
          "injectIntoCommands": {
            "type": "boolean",
            "default": true,
            "description": "Inject traceparent into curl/wget/httpie commands."
          },
          "extractFromWebhooks": {
            "type": "boolean",
            "default": true,
            "description": "Extract traceparent from inbound webhook headers."
          },
          "urlPatterns": {
            "type": "array",
            "items": { "type": "string" },
            "default": ["*"],
            "description": "Glob patterns for URLs to inject traceparent into."
          }
        }
      },
      "enableMetrics": {
        "type": "boolean",
        "default": true,
        "description": "Emit token usage and operation duration histograms."
      },
      "metricsIntervalMs": {
        "type": "integer",
        "default": 60000,
        "description": "Metrics export interval in milliseconds."
      },
      "enableTraceLinks": {
        "type": "boolean",
        "default": true,
        "description": "Log clickable Logfire trace URLs."
      },
      "logLevel": {
        "type": "string",
        "enum": ["debug", "info", "warn", "error"],
        "default": "info",
        "description": "Plugin log verbosity."
      },
      "resourceAttributes": {
        "type": "object",
        "additionalProperties": { "type": "string" },
        "description": "Additional OTEL resource attributes."
      },
      "spanProcessorType": {
        "type": "string",
        "enum": ["batch", "simple"],
        "default": "batch",
        "description": "Span processor type. Use 'simple' for debugging."
      },
      "batchConfig": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "maxQueueSize": { "type": "integer", "default": 2048 },
          "maxExportBatchSize": { "type": "integer", "default": 512 },
          "scheduledDelayMs": { "type": "integer", "default": 5000 }
        }
      }
    }
  },
  "uiHints": {
    "token": {
      "label": "Write Token",
      "placeholder": "Set via LOGFIRE_TOKEN env var",
      "sensitive": true
    },
    "projectUrl": {
      "label": "Project URL",
      "placeholder": "https://logfire.pydantic.dev/org/project"
    },
    "region": {
      "label": "Region"
    },
    "environment": {
      "label": "Environment",
      "placeholder": "production"
    },
    "serviceName": {
      "label": "Service Name",
      "placeholder": "openclaw-agent"
    }
  }
}
```

### package.json

```json
{
  "name": "@ultrathink-solutions/openclaw-logfire",
  "version": "0.1.2",
  "description": "Pydantic Logfire observability plugin for OpenClaw — OTEL GenAI semantic conventions, distributed tracing, token metrics, trace links",
  "license": "MIT",
  "author": "Ultrathink Solutions <engineering@ultrathink.dev>",
  "repository": {
    "type": "git",
    "url": "https://github.com/Ultrathink-Solutions/openclaw-logfire"
  },
  "keywords": [
    "openclaw",
    "logfire",
    "pydantic",
    "opentelemetry",
    "otel",
    "observability",
    "genai",
    "llm",
    "tracing",
    "agent"
  ],
  "type": "module",
  "main": "./dist/index.js",
  "types": "./dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js"
    }
  },
  "files": [
    "dist/",
    "openclaw.plugin.json",
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CHANGELOG.md"
  ],
  "homepage": "https://github.com/Ultrathink-Solutions/openclaw-logfire#readme",
  "bugs": {
    "url": "https://github.com/Ultrathink-Solutions/openclaw-logfire/issues"
  },
  "openclaw": {
    "extensions": [
      "./dist/index.js"
    ]
  },
  "scripts": {
    "build": "tsc -p tsconfig.build.json",
    "typecheck": "tsc --noEmit",
    "lint": "eslint src/",
    "test": "vitest run",
    "test:watch": "vitest",
    "prepublishOnly": "npm run build"
  },
  "dependencies": {
    "@opentelemetry/api": "^1.9.0",
    "@opentelemetry/core": "^1.30.0",
    "@opentelemetry/exporter-metrics-otlp-proto": "^0.57.0",
    "@opentelemetry/exporter-trace-otlp-proto": "^0.57.0",
    "@opentelemetry/resources": "^1.30.0",
    "@opentelemetry/sdk-metrics": "^1.30.0",
    "@opentelemetry/sdk-node": "^0.57.0",
    "@opentelemetry/sdk-trace-base": "^1.30.0",
    "@opentelemetry/semantic-conventions": "^1.30.0",
    "picomatch": "^4.0.0"
  },
  "peerDependencies": {
    "openclaw": ">=2026.2.1"
  },
  "peerDependenciesMeta": {
    "openclaw": {
      "optional": true
    }
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "@types/picomatch": "^3.0.0",
    "eslint": "^9.0.0",
    "typescript": "^5.7.0",
    "typescript-eslint": "^8.55.0",
    "vitest": "^3.0.0"
  },
  "engines": {
    "node": ">=20"
  }
}
```

### src/config.test.ts

```typescript
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { resolveConfig } from './config.js';

describe('resolveConfig', () => {
  const originalEnv = process.env;

  beforeEach(() => {
    process.env = { ...originalEnv };
  });

  afterEach(() => {
    process.env = originalEnv;
  });

  it('returns sensible defaults when no config provided', () => {
    const config = resolveConfig(undefined);
    expect(config.serviceName).toBe('openclaw-agent');
    expect(config.region).toBe('us');
    expect(config.environment).toBe('development');
    expect(config.captureToolInput).toBe(true);
    expect(config.captureToolOutput).toBe(false);
    expect(config.captureMessageContent).toBe(false);
    expect(config.redactSecrets).toBe(true);
    expect(config.distributedTracing.enabled).toBe(false);
    expect(config.enableMetrics).toBe(true);
    expect(config.spanProcessorType).toBe('batch');
  });

  it('reads LOGFIRE_TOKEN from env', () => {
    process.env.LOGFIRE_TOKEN = 'test-token-123';
    const config = resolveConfig({});
    expect(config.token).toBe('test-token-123');
  });

  it('explicit config overrides env vars', () => {
    process.env.LOGFIRE_TOKEN = 'env-token';
    const config = resolveConfig({ token: 'explicit-token' });
    expect(config.token).toBe('explicit-token');
  });

  it('reads LOGFIRE_ENVIRONMENT from env', () => {
    process.env.LOGFIRE_ENVIRONMENT = 'production';
    const config = resolveConfig({});
    expect(config.environment).toBe('production');
  });

  it('merges partial distributedTracing config with defaults', () => {
    const config = resolveConfig({
      distributedTracing: { enabled: true },
    });
    expect(config.distributedTracing.enabled).toBe(true);
    expect(config.distributedTracing.injectIntoCommands).toBe(true);
    expect(config.distributedTracing.urlPatterns).toEqual(['*']);
  });

  it('validates enum values and falls back to defaults', () => {
    const config = resolveConfig({
      region: 'invalid',
      logLevel: 'verbose',
      spanProcessorType: 'turbo',
    });
    expect(config.region).toBe('us');
    expect(config.logLevel).toBe('info');
    expect(config.spanProcessorType).toBe('batch');
  });

  it('accepts valid enum values', () => {
    const config = resolveConfig({
      region: 'eu',
      logLevel: 'debug',
      spanProcessorType: 'simple',
    });
    expect(config.region).toBe('eu');
    expect(config.logLevel).toBe('debug');
    expect(config.spanProcessorType).toBe('simple');
  });

  it('merges batchConfig with defaults', () => {
    const config = resolveConfig({
      batchConfig: { maxQueueSize: 4096 },
    });
    expect(config.batchConfig.maxQueueSize).toBe(4096);
    expect(config.batchConfig.maxExportBatchSize).toBe(512);
    expect(config.batchConfig.scheduledDelayMs).toBe(5000);
  });

  it('accepts resourceAttributes as string record', () => {
    const config = resolveConfig({
      resourceAttributes: { 'custom.team': 'platform', 'custom.version': '2.0' },
    });
    expect(config.resourceAttributes).toEqual({
      'custom.team': 'platform',
      'custom.version': '2.0',
    });
  });
});
```

### src/config.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Plugin configuration with sensible defaults.
 *
 * Every option can be left unset for a zero-config quickstart —
 * just export LOGFIRE_TOKEN and enable the plugin.
 */

export interface DistributedTracingConfig {
  enabled: boolean;
  injectIntoCommands: boolean;
  extractFromWebhooks: boolean;
  urlPatterns: string[];
}

export interface BatchConfig {
  maxQueueSize: number;
  maxExportBatchSize: number;
  scheduledDelayMs: number;
}

export interface LogfirePluginConfig {
  // Authentication
  token: string;

  // Logfire project
  projectUrl: string;
  region: 'us' | 'eu';
  environment: string;
  serviceName: string;

  // GenAI provider
  providerName: string;

  // Trace depth
  captureToolInput: boolean;
  captureToolOutput: boolean;
  toolInputMaxLength: number;
  toolOutputMaxLength: number;
  captureStackTraces: boolean;
  captureMessageContent: boolean;
  captureToolDefinitions: boolean;
  captureInferenceEvents: boolean;
  redactSecrets: boolean;

  // Distributed tracing
  distributedTracing: DistributedTracingConfig;

  // Metrics
  enableMetrics: boolean;
  metricsIntervalMs: number;

  // Output
  enableTraceLinks: boolean;
  logLevel: 'debug' | 'info' | 'warn' | 'error';

  // Advanced
  resourceAttributes: Record<string, string>;
  spanProcessorType: 'batch' | 'simple';
  batchConfig: BatchConfig;
}

const DEFAULTS: LogfirePluginConfig = {
  token: '',
  projectUrl: '',
  region: 'us',
  environment: '',
  serviceName: 'openclaw-agent',
  providerName: '',

  captureToolInput: true,
  captureToolOutput: false,
  toolInputMaxLength: 2048,
  toolOutputMaxLength: 512,
  captureStackTraces: true,
  captureMessageContent: false,
  captureToolDefinitions: false,
  captureInferenceEvents: false,
  redactSecrets: true,

  distributedTracing: {
    enabled: false,
    injectIntoCommands: true,
    extractFromWebhooks: true,
    urlPatterns: ['*'],
  },

  enableMetrics: true,
  metricsIntervalMs: 60_000,

  enableTraceLinks: true,
  logLevel: 'info',

  resourceAttributes: {},
  spanProcessorType: 'batch',
  batchConfig: {
    maxQueueSize: 2048,
    maxExportBatchSize: 512,
    scheduledDelayMs: 5000,
  },
};

/**
 * Merge user-provided config with defaults and env vars.
 * Env vars serve as fallbacks when explicit config is not set.
 */
export function resolveConfig(
  userConfig: Record<string, unknown> | undefined,
): LogfirePluginConfig {
  const raw = userConfig ?? {};

  const distributedTracingRaw =
    (raw.distributedTracing as Record<string, unknown>) ?? {};
  const batchConfigRaw = (raw.batchConfig as Record<string, unknown>) ?? {};

  return {
    token:
      asString(raw.token) ||
      process.env.LOGFIRE_TOKEN ||
      '',
    projectUrl:
      asString(raw.projectUrl) ||
      process.env.LOGFIRE_PROJECT_URL ||
      DEFAULTS.projectUrl,
    region: asEnum(raw.region, ['us', 'eu']) ?? DEFAULTS.region,
    environment:
      asString(raw.environment) ||
      process.env.LOGFIRE_ENVIRONMENT ||
      'development',
    serviceName: asString(raw.serviceName) || DEFAULTS.serviceName,
    providerName:
      asString(raw.providerName) ||
      process.env.LOGFIRE_PROVIDER_NAME ||
      DEFAULTS.providerName,

    captureToolInput: asBool(raw.captureToolInput) ?? DEFAULTS.captureToolInput,
    captureToolOutput:
      asBool(raw.captureToolOutput) ?? DEFAULTS.captureToolOutput,
    toolInputMaxLength:
      asInt(raw.toolInputMaxLength) ?? DEFAULTS.toolInputMaxLength,
    toolOutputMaxLength:
      asInt(raw.toolOutputMaxLength) ?? DEFAULTS.toolOutputMaxLength,
    captureStackTraces:
      asBool(raw.captureStackTraces) ?? DEFAULTS.captureStackTraces,
    captureMessageContent:
      asBool(raw.captureMessageContent) ?? DEFAULTS.captureMessageContent,
    captureToolDefinitions:
      asBool(raw.captureToolDefinitions) ?? DEFAULTS.captureToolDefinitions,
    captureInferenceEvents:
      asBool(raw.captureInferenceEvents) ?? DEFAULTS.captureInferenceEvents,
    redactSecrets: asBool(raw.redactSecrets) ?? DEFAULTS.redactSecrets,

    distributedTracing: {
      enabled:
        asBool(distributedTracingRaw.enabled) ??
        DEFAULTS.distributedTracing.enabled,
      injectIntoCommands:
        asBool(distributedTracingRaw.injectIntoCommands) ??
        DEFAULTS.distributedTracing.injectIntoCommands,
      extractFromWebhooks:
        asBool(distributedTracingRaw.extractFromWebhooks) ??
        DEFAULTS.distributedTracing.extractFromWebhooks,
      urlPatterns:
        asStringArray(distributedTracingRaw.urlPatterns) ??
        DEFAULTS.distributedTracing.urlPatterns,
    },

    enableMetrics: asBool(raw.enableMetrics) ?? DEFAULTS.enableMetrics,
    metricsIntervalMs:
      asInt(raw.metricsIntervalMs) ?? DEFAULTS.metricsIntervalMs,

    enableTraceLinks: asBool(raw.enableTraceLinks) ?? DEFAULTS.enableTraceLinks,
    logLevel:
      asEnum(raw.logLevel, ['debug', 'info', 'warn', 'error']) ??
      DEFAULTS.logLevel,

    resourceAttributes:
      asStringRecord(raw.resourceAttributes) ?? DEFAULTS.resourceAttributes,
    spanProcessorType:
      asEnum(raw.spanProcessorType, ['batch', 'simple']) ??
      DEFAULTS.spanProcessorType,
    batchConfig: {
      maxQueueSize:
        asInt(batchConfigRaw.maxQueueSize) ?? DEFAULTS.batchConfig.maxQueueSize,
      maxExportBatchSize:
        asInt(batchConfigRaw.maxExportBatchSize) ??
        DEFAULTS.batchConfig.maxExportBatchSize,
      scheduledDelayMs:
        asInt(batchConfigRaw.scheduledDelayMs) ??
        DEFAULTS.batchConfig.scheduledDelayMs,
    },
  };
}

// --- type coercion helpers ---

function asString(v: unknown): string {
  return typeof v === 'string' ? v : '';
}

function asBool(v: unknown): boolean | undefined {
  return typeof v === 'boolean' ? v : undefined;
}

function asInt(v: unknown): number | undefined {
  return typeof v === 'number' && Number.isInteger(v) ? v : undefined;
}

function asEnum<T extends string>(
  v: unknown,
  allowed: T[],
): T | undefined {
  return typeof v === 'string' && (allowed as string[]).includes(v)
    ? (v as T)
    : undefined;
}

function asStringArray(v: unknown): string[] | undefined {
  return Array.isArray(v) && v.every((x) => typeof x === 'string')
    ? v
    : undefined;
}

function asStringRecord(
  v: unknown,
): Record<string, string> | undefined {
  if (typeof v !== 'object' || v === null || Array.isArray(v)) return undefined;
  const entries = Object.entries(v as Record<string, unknown>);
  if (entries.every(([, val]) => typeof val === 'string')) {
    return v as Record<string, string>;
  }
  return undefined;
}
```

### src/context/propagation.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * W3C trace context propagation for distributed tracing.
 *
 * - Outbound: Injects traceparent into exec/Bash tool arguments
 *   when they contain HTTP calls matching configured URL patterns.
 * - Inbound: Extracts traceparent from webhook headers for span linking.
 */

import {
  context,
  propagation,
  trace,
  type Span,
  type SpanContext,
} from '@opentelemetry/api';
import picomatch from 'picomatch';
import type { BeforeToolCallEvent } from '../hooks/before-tool-call.js';

/**
 * Inject W3C traceparent into exec/Bash tool arguments.
 *
 * Detects curl/wget/httpie commands and appends trace headers.
 * Only injects if the target URL matches one of the configured patterns.
 */
export function injectTraceContext(
  event: BeforeToolCallEvent,
  parentSpan: Span,
  urlPatterns: string[],
): void {
  const args = event.tool?.args;
  if (!args) return;

  const command =
    typeof args === 'string'
      ? args
      : (args as Record<string, unknown>).command ??
        (args as Record<string, unknown>).cmd ??
        '';
  if (typeof command !== 'string') return;

  // Only inject into HTTP client commands
  if (!isHttpCommand(command)) return;

  // Check if the URL matches configured patterns
  const url = extractUrlFromCommand(command);
  if (!url || !matchesPatterns(url, urlPatterns)) return;

  // Build the traceparent/tracestate headers
  const carrier: Record<string, string> = {};
  const ctx = trace.setSpan(context.active(), parentSpan);
  propagation.inject(ctx, carrier);

  if (!carrier.traceparent) return;

  // Append -H flags to the command
  let headerFlags = ` -H "traceparent: ${carrier.traceparent}"`;
  if (carrier.tracestate) {
    headerFlags += ` -H "tracestate: ${carrier.tracestate}"`;
  }

  // Mutate the event's tool args to include trace headers
  if (typeof args === 'string') {
    event.tool!.args = args + headerFlags;
  } else if (typeof (args as Record<string, unknown>).command === 'string') {
    (args as Record<string, string>).command += headerFlags;
  } else if (typeof (args as Record<string, unknown>).cmd === 'string') {
    (args as Record<string, string>).cmd += headerFlags;
  }
}

/**
 * Extract W3C trace context from inbound webhook headers.
 * Returns a SpanContext for adding as a span link, or null.
 */
export function extractW3CContext(
  headers: Record<string, string>,
): SpanContext | null {
  const traceparent =
    headers.traceparent ?? headers.Traceparent ?? headers.TRACEPARENT;
  if (!traceparent) return null;

  const carrier: Record<string, string> = { traceparent };
  const tracestate =
    headers.tracestate ?? headers.Tracestate ?? headers.TRACESTATE;
  if (tracestate) carrier.tracestate = tracestate;

  const extractedCtx = propagation.extract(context.active(), carrier);
  const span = trace.getSpan(extractedCtx);
  return span?.spanContext() ?? null;
}

// --- internal helpers ---

function isHttpCommand(cmd: string): boolean {
  return /\b(curl|wget|httpie|http)\b/i.test(cmd);
}

/**
 * Best-effort URL extraction from a shell command string.
 * Handles common patterns: curl URL, curl -X POST URL, etc.
 */
function extractUrlFromCommand(cmd: string): string | null {
  // Match URLs (http:// or https://) in the command
  const match = cmd.match(/https?:\/\/[^\s"']+/);
  return match ? match[0] : null;
}

function matchesPatterns(url: string, patterns: string[]): boolean {
  if (patterns.length === 0) return false;
  if (patterns.includes('*')) return true;
  return patterns.some((pattern) => picomatch.isMatch(url, pattern));
}
```

### src/context/span-store.test.ts

```typescript
import { describe, it, expect, beforeEach } from 'vitest';
import { spanStore } from './span-store.js';

// Minimal mock spans for testing store logic
function mockSpan(): any {
  return {
    end: () => {},
    spanContext: () => ({ traceId: 'abc', spanId: 'def' }),
    setAttribute: () => {},
    setStatus: () => {},
    addEvent: () => {},
    addLink: () => {},
    recordException: () => {},
  };
}

function mockContext(): any {
  return {};
}

describe('SpanStore', () => {
  beforeEach(() => {
    // Clear the store between tests
    spanStore.delete('test-session');
    spanStore.delete('test-session-2');
  });

  it('stores and retrieves sessions', () => {
    spanStore.set('test-session', {
      agentSpan: mockSpan(),
      agentCtx: mockContext(),
      toolStack: [],
      toolSequence: 0,
      hasError: false,
      startTime: Date.now(),
    });

    const session = spanStore.get('test-session');
    expect(session).toBeDefined();
    expect(session!.toolSequence).toBe(0);
  });

  it('returns undefined for unknown sessions', () => {
    expect(spanStore.get('nonexistent')).toBeUndefined();
  });

  it('pushes and pops tool spans (LIFO)', () => {
    spanStore.set('test-session', {
      agentSpan: mockSpan(),
      agentCtx: mockContext(),
      toolStack: [],
      toolSequence: 0,
      hasError: false,
      startTime: Date.now(),
    });

    spanStore.pushTool('test-session', {
      span: mockSpan(),
      ctx: mockContext(),
      name: 'Read',
      callId: 'call-1',
      startTime: Date.now(),
    });

    spanStore.pushTool('test-session', {
      span: mockSpan(),
      ctx: mockContext(),
      name: 'Write',
      callId: 'call-2',
      startTime: Date.now(),
    });

    // LIFO: Write comes off first
    const first = spanStore.popTool('test-session');
    expect(first?.name).toBe('Write');

    const second = spanStore.popTool('test-session');
    expect(second?.name).toBe('Read');

    const third = spanStore.popTool('test-session');
    expect(third).toBeUndefined();
  });

  it('peeks without removing', () => {
    spanStore.set('test-session', {
      agentSpan: mockSpan(),
      agentCtx: mockContext(),
      toolStack: [],
      toolSequence: 0,
      hasError: false,
      startTime: Date.now(),
    });

    spanStore.pushTool('test-session', {
      span: mockSpan(),
      ctx: mockContext(),
      name: 'exec',
      callId: 'call-1',
      startTime: Date.now(),
    });

    expect(spanStore.peekTool('test-session')?.name).toBe('exec');
    expect(spanStore.peekTool('test-session')?.name).toBe('exec');
  });

  it('deletes sessions', () => {
    spanStore.set('test-session', {
      agentSpan: mockSpan(),
      agentCtx: mockContext(),
      toolStack: [],
      toolSequence: 0,
      hasError: false,
      startTime: Date.now(),
    });

    spanStore.delete('test-session');
    expect(spanStore.get('test-session')).toBeUndefined();
  });
});
```

### src/context/span-store.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * In-memory store mapping OpenClaw session keys to active OTEL spans.
 *
 * Tool spans use a stack (LIFO) so nested tool calls close in the
 * correct order.  A TTL-based cleanup prevents memory leaks from
 * sessions that never fire agent_end (e.g. gateway crash).
 */

import type { Span, Context } from '@opentelemetry/api';

export interface ToolSpanEntry {
  span: Span;
  ctx: Context;
  name: string;
  callId: string;
  startTime: number;
}

export interface SessionSpanContext {
  /** Root span: invoke_agent */
  agentSpan: Span;
  agentCtx: Context;

  /** Tool call stack (LIFO for correct nesting) */
  toolStack: ToolSpanEntry[];

  /** Monotonic tool call counter for sequencing */
  toolSequence: number;

  /** Whether any tool errored (propagated to agent span) */
  hasError: boolean;

  /** Request start timestamp */
  startTime: number;
}

/** Max age before a session is considered orphaned and cleaned up. */
const MAX_AGE_MS = 30 * 60 * 1000; // 30 minutes

class SpanStore {
  private sessions = new Map<string, SessionSpanContext>();

  set(sessionKey: string, ctx: SessionSpanContext): void {
    this.sessions.set(sessionKey, ctx);
    this.cleanup();
  }

  get(sessionKey: string): SessionSpanContext | undefined {
    return this.sessions.get(sessionKey);
  }

  delete(sessionKey: string): void {
    this.sessions.delete(sessionKey);
  }

  /** Push a tool span onto the session's stack. */
  pushTool(sessionKey: string, entry: ToolSpanEntry): void {
    const session = this.sessions.get(sessionKey);
    if (!session) return;
    session.toolStack.push(entry);
  }

  /** Pop the most recent tool span (LIFO). */
  popTool(sessionKey: string): ToolSpanEntry | undefined {
    const session = this.sessions.get(sessionKey);
    if (!session) return undefined;
    return session.toolStack.pop();
  }

  /** Peek at the top of the tool stack without removing. */
  peekTool(sessionKey: string): ToolSpanEntry | undefined {
    const session = this.sessions.get(sessionKey);
    if (!session || session.toolStack.length === 0) return undefined;
    return session.toolStack[session.toolStack.length - 1];
  }

  get size(): number {
    return this.sessions.size;
  }

  /** End orphaned spans and remove stale sessions. */
  private cleanup(): void {
    const now = Date.now();
    for (const [key, session] of this.sessions) {
      if (now - session.startTime > MAX_AGE_MS) {
        // End any orphaned tool spans
        for (const tool of session.toolStack) {
          tool.span.end();
        }
        session.agentSpan.end();
        this.sessions.delete(key);
      }
    }
  }
}

export const spanStore = new SpanStore();
```

### src/events/inference-details.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Opt-in GenAI event: gen_ai.client.inference.operation.details
 *
 * Emits a structured log event with the full request/response content
 * when captureInferenceEvents is enabled. This is privacy-sensitive
 * and disabled by default.
 */

import type { Span } from '@opentelemetry/api';
import { safeJsonStringify } from '../util.js';

export interface InferenceDetails {
  inputMessages?: unknown;
  outputMessages?: unknown;
  model?: string;
  inputTokens?: number;
  outputTokens?: number;
  toolDefinitions?: unknown;
}

/**
 * Record a gen_ai.client.inference.operation.details event on the span.
 */
export function emitInferenceDetailsEvent(
  span: Span,
  details: InferenceDetails,
): void {
  const attributes: Record<string, string | number> = {
    'gen_ai.operation.name': 'invoke_agent',
  };

  if (details.model) {
    attributes['gen_ai.request.model'] = details.model;
  }
  if (details.inputTokens !== undefined) {
    attributes['gen_ai.usage.input_tokens'] = details.inputTokens;
  }
  if (details.outputTokens !== undefined) {
    attributes['gen_ai.usage.output_tokens'] = details.outputTokens;
  }
  if (details.inputMessages !== undefined) {
    attributes['gen_ai.input.messages'] = safeJsonStringify(
      details.inputMessages,
    );
  }
  if (details.outputMessages !== undefined) {
    attributes['gen_ai.output.messages'] = safeJsonStringify(
      details.outputMessages,
    );
  }
  if (details.toolDefinitions !== undefined) {
    attributes['gen_ai.tool.definitions'] = safeJsonStringify(
      details.toolDefinitions,
    );
  }

  span.addEvent('gen_ai.client.inference.operation.details', attributes);
}
```

### src/hooks/agent-end.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Hook: agent_end
 *
 * Closes the invoke_agent span, records token usage and duration,
 * emits metrics, and logs the Logfire trace link.
 */

import { SpanStatusCode } from '@opentelemetry/api';
import { spanStore } from '../context/span-store.js';
import { buildLogfireTraceUrl } from '../trace-link.js';
import { recordTokenUsage, recordOperationDuration } from '../metrics/genai-metrics.js';
import { extractWorkspaceName } from '../util.js';
import type { LogfirePluginConfig } from '../config.js';

export interface AgentEndEvent {
  context: {
    sessionKey: string;
    agentId?: string;
    workspaceDir?: string;
    model?: string;
  };
  /** Token usage reported by OpenClaw (structure may vary). */
  usage?: {
    inputTokens?: number;
    outputTokens?: number;
    totalTokens?: number;
    model?: string;
    cost?: number;
  };
  error?: unknown;
}

/** Logger interface — matches OpenClaw plugin api.logger shape. */
export interface Logger {
  info(msg: string): void;
  debug(msg: string): void;
  warn(msg: string): void;
  error(msg: string): void;
}

export function handleAgentEnd(
  event: AgentEndEvent,
  config: LogfirePluginConfig,
  logger: Logger,
): void {
  const session = spanStore.get(event.context.sessionKey);
  if (!session) return;

  const durationMs = Date.now() - session.startTime;
  const durationS = durationMs / 1000;
  const agentName = event.context.agentId || 'agent';
  const workspace = extractWorkspaceName(event.context.workspaceDir);

  // Close any remaining tool spans (shouldn't happen but safety net)
  for (const tool of session.toolStack) {
    tool.span.end();
  }

  // Token usage attributes
  const usage = event.usage;
  if (usage) {
    if (usage.inputTokens !== undefined) {
      session.agentSpan.setAttribute(
        'gen_ai.usage.input_tokens',
        usage.inputTokens,
      );
    }
    if (usage.outputTokens !== undefined) {
      session.agentSpan.setAttribute(
        'gen_ai.usage.output_tokens',
        usage.outputTokens,
      );
    }
    if (usage.model) {
      session.agentSpan.setAttribute('gen_ai.response.model', usage.model);
    }
  }

  // Duration and tool count
  session.agentSpan.setAttribute('openclaw.request.duration_ms', durationMs);
  session.agentSpan.setAttribute(
    'openclaw.request.tool_count',
    session.toolSequence,
  );

  // Error status
  if (event.error || session.hasError) {
    const errorType =
      event.error instanceof Error
        ? event.error.constructor.name
        : session.hasError
          ? 'ToolError'
          : 'Error';
    session.agentSpan.setAttribute('error.type', errorType);
    session.agentSpan.setStatus({
      code: SpanStatusCode.ERROR,
      message: event.error ? String(event.error) : 'Tool error occurred',
    });
  } else {
    session.agentSpan.setStatus({ code: SpanStatusCode.OK });
  }

  // End the agent span
  session.agentSpan.end();

  // Record metrics
  if (config.enableMetrics) {
    const metricAttrs = {
      agentName,
      workspace,
      providerName: config.providerName || 'unknown',
      requestModel: event.context.model || usage?.model || '',
      responseModel: usage?.model || '',
      hasError: !!(event.error || session.hasError),
      errorType: event.error
        ? event.error instanceof Error
          ? event.error.constructor.name
          : 'Error'
        : undefined,
    };

    recordOperationDuration(durationS, metricAttrs);

    if (usage?.inputTokens !== undefined) {
      recordTokenUsage(usage.inputTokens, 'input', metricAttrs);
    }
    if (usage?.outputTokens !== undefined) {
      recordTokenUsage(usage.outputTokens, 'output', metricAttrs);
    }
  }

  // Log trace link
  if (config.enableTraceLinks && config.projectUrl) {
    const traceId = session.agentSpan.spanContext().traceId;
    const url = buildLogfireTraceUrl(config.projectUrl, traceId);
    logger.info(`Logfire trace: ${url}`);
  }

  // Cleanup
  spanStore.delete(event.context.sessionKey);
}
```

### src/hooks/before-agent-start.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Hook: before_agent_start
 *
 * Creates the root `invoke_agent` span following OTEL GenAI semantic
 * conventions.  This span parents all tool call spans and is closed
 * in agent-end.ts.
 */

import { trace, context, SpanKind } from '@opentelemetry/api';
import { spanStore, type SessionSpanContext } from '../context/span-store.js';
import { extractWorkspaceName } from '../util.js';
import type { LogfirePluginConfig } from '../config.js';

/** Minimal contract for the hook event — we only access what we need. */
export interface BeforeAgentStartEvent {
  context: {
    sessionKey: string;
    agentId?: string;
    workspaceDir?: string;
    commandSource?: string;
    senderId?: string;
    model?: string;
    messages?: unknown[];
  };
}

export function handleBeforeAgentStart(
  event: BeforeAgentStartEvent,
  config: LogfirePluginConfig,
): void {
  const tracer = trace.getTracer('@ultrathink-solutions/openclaw-logfire', '0.1.0');
  const agentName = event.context.agentId || 'agent';
  const workspace = extractWorkspaceName(event.context.workspaceDir);

  // Span name per spec: "invoke_agent {gen_ai.agent.name}"
  const spanName = `invoke_agent ${agentName}`;

  const agentSpan = tracer.startSpan(
    spanName,
    {
      kind: SpanKind.INTERNAL,
      attributes: {
        // Required GenAI attributes
        'gen_ai.operation.name': 'invoke_agent',
        'gen_ai.provider.name': config.providerName || 'unknown',

        // Agent attributes
        'gen_ai.agent.name': agentName,
        'gen_ai.agent.id': event.context.agentId || '',
        'gen_ai.conversation.id': event.context.sessionKey,

        // Model (if known at start)
        ...(event.context.model
          ? { 'gen_ai.request.model': event.context.model }
          : {}),

        // OpenClaw-specific context
        'openclaw.session_key': event.context.sessionKey,
        'openclaw.workspace': workspace,
        'openclaw.channel': event.context.commandSource || 'unknown',
        'openclaw.sender_id': event.context.senderId || '',
      },
    },
    context.active(),
  );

  const agentCtx = trace.setSpan(context.active(), agentSpan);

  const session: SessionSpanContext = {
    agentSpan,
    agentCtx,
    toolStack: [],
    toolSequence: 0,
    hasError: false,
    startTime: Date.now(),
  };

  spanStore.set(event.context.sessionKey, session);
}
```

### src/hooks/before-tool-call.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Hook: before_tool_call
 *
 * Creates an `execute_tool` child span for each tool invocation,
 * following OTEL GenAI semantic conventions.  Optionally injects
 * W3C traceparent into HTTP commands for distributed tracing.
 */

import { trace, SpanKind } from '@opentelemetry/api';
import { spanStore } from '../context/span-store.js';
import {
  generateCallId,
  prepareForCapture,
} from '../util.js';
import { injectTraceContext } from '../context/propagation.js';
import type { LogfirePluginConfig } from '../config.js';

export interface BeforeToolCallEvent {
  context: {
    sessionKey: string;
  };
  tool?: {
    name?: string;
    description?: string;
    args?: unknown;
  };
}

export function handleBeforeToolCall(
  event: BeforeToolCallEvent,
  config: LogfirePluginConfig,
): void {
  const session = spanStore.get(event.context.sessionKey);
  if (!session) return;

  const tracer = trace.getTracer('@ultrathink-solutions/openclaw-logfire', '0.1.0');
  const toolName = event.tool?.name || 'unknown';
  const callId = generateCallId();

  session.toolSequence++;

  // Span name per spec: "execute_tool {gen_ai.tool.name}"
  const spanName = `execute_tool ${toolName}`;

  const attributes: Record<string, string | number | boolean> = {
    'gen_ai.operation.name': 'execute_tool',
    'gen_ai.tool.name': toolName,
    'gen_ai.tool.call.id': callId,
    'gen_ai.tool.type': 'function',
    'openclaw.tool.sequence': session.toolSequence,
  };

  // Optional tool description
  if (event.tool?.description) {
    attributes['gen_ai.tool.description'] = event.tool.description;
  }

  // Opt-in: capture tool arguments
  if (config.captureToolInput && event.tool?.args !== undefined) {
    attributes['gen_ai.tool.call.arguments'] = prepareForCapture(
      event.tool.args,
      config.toolInputMaxLength,
      config.redactSecrets,
    );
    attributes['openclaw.tool.input_size'] =
      typeof event.tool.args === 'string'
        ? event.tool.args.length
        : JSON.stringify(event.tool.args ?? '').length;
  }

  const toolSpan = tracer.startSpan(
    spanName,
    { kind: SpanKind.INTERNAL, attributes },
    session.agentCtx,
  );

  const toolCtx = trace.setSpan(session.agentCtx, toolSpan);

  spanStore.pushTool(event.context.sessionKey, {
    span: toolSpan,
    ctx: toolCtx,
    name: toolName,
    callId,
    startTime: Date.now(),
  });

  // Distributed tracing: inject traceparent into HTTP calls
  if (
    config.distributedTracing.enabled &&
    config.distributedTracing.injectIntoCommands &&
    event.tool?.args !== undefined
  ) {
    injectTraceContext(event, toolSpan, config.distributedTracing.urlPatterns);
  }
}
```

### src/hooks/message-received.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Hook: message_received
 *
 * Enriches the active agent span with channel and sender information.
 * Optionally extracts W3C trace context from inbound webhook headers
 * and adds span links for cross-service correlation.
 */

import { spanStore } from '../context/span-store.js';
import { extractW3CContext } from '../context/propagation.js';
import type { LogfirePluginConfig } from '../config.js';

export interface MessageReceivedEvent {
  context: {
    sessionKey: string;
    commandSource?: string;
    senderId?: string;
    headers?: Record<string, string>;
  };
  messages?: unknown[];
}

export function handleMessageReceived(
  event: MessageReceivedEvent,
  config: LogfirePluginConfig,
): void {
  const session = spanStore.get(event.context.sessionKey);
  if (!session) return;

  // Enrich the agent span with channel info
  if (event.context.commandSource) {
    session.agentSpan.setAttribute(
      'openclaw.channel',
      event.context.commandSource,
    );
  }
  if (event.context.senderId) {
    session.agentSpan.setAttribute(
      'openclaw.sender_id',
      event.context.senderId,
    );
  }
  if (event.messages) {
    session.agentSpan.setAttribute(
      'openclaw.message_count',
      event.messages.length,
    );
  }

  // Extract inbound trace context from webhook headers (distributed tracing)
  if (
    config.distributedTracing.enabled &&
    config.distributedTracing.extractFromWebhooks &&
    event.context.headers
  ) {
    const remoteContext = extractW3CContext(event.context.headers);
    if (remoteContext) {
      session.agentSpan.addLink({ context: remoteContext });
    }
  }
}
```

### src/hooks/tool-result-persist.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Hook: tool_result_persist (synchronous)
 *
 * Closes the most recent tool span, records result size, duration,
 * and any errors with full stack traces per OTEL exception conventions.
 *
 * This hook is synchronous — it MUST NOT return a Promise.
 * Return undefined to leave the result unmodified.
 */

import { SpanStatusCode } from '@opentelemetry/api';
import { spanStore } from '../context/span-store.js';
import {
  prepareForCapture,
  extractErrorDetails,
  safeJsonStringify,
} from '../util.js';
import type { LogfirePluginConfig } from '../config.js';

export interface ToolResultPersistEvent {
  context: {
    sessionKey: string;
  };
  result?: unknown;
  error?: unknown;
}

export function handleToolResultPersist(
  event: ToolResultPersistEvent,
  config: LogfirePluginConfig,
): void {
  const entry = spanStore.popTool(event.context.sessionKey);
  if (!entry) return;

  const durationMs = Date.now() - entry.startTime;
  entry.span.setAttribute('openclaw.tool.duration_ms', durationMs);

  // Result size
  if (event.result !== undefined) {
    const resultStr =
      typeof event.result === 'string'
        ? event.result
        : safeJsonStringify(event.result);
    entry.span.setAttribute('openclaw.tool.output_size', resultStr.length);

    // Opt-in: capture tool output
    if (config.captureToolOutput) {
      entry.span.setAttribute(
        'gen_ai.tool.call.result',
        prepareForCapture(
          event.result,
          config.toolOutputMaxLength,
          config.redactSecrets,
        ),
      );
    }
  }

  // Error handling with stack traces
  if (event.error) {
    const session = spanStore.get(event.context.sessionKey);
    if (session) session.hasError = true;

    const details = extractErrorDetails(event.error);

    entry.span.setAttribute('error.type', details.type);
    entry.span.setStatus({
      code: SpanStatusCode.ERROR,
      message: details.message,
    });

    // Record exception per OTEL semantic conventions
    if (event.error instanceof Error) {
      entry.span.recordException(event.error);
    } else {
      // Manual exception event for non-Error objects
      entry.span.addEvent('exception', {
        'exception.type': details.type,
        'exception.message': details.message,
        ...(config.captureStackTraces && details.stacktrace
          ? { 'exception.stacktrace': details.stacktrace }
          : {}),
      });
    }
  } else {
    entry.span.setStatus({ code: SpanStatusCode.OK });
  }

  entry.span.end();
}
```

### src/index.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * @ultrathink-solutions/openclaw-logfire
 *
 * Pydantic Logfire observability plugin for OpenClaw.
 * OTEL GenAI semantic convention compliant.
 *
 * Minimal setup:
 *   1. Set LOGFIRE_TOKEN env var
 *   2. Add to openclaw.json:
 *      { "plugins": { "entries": { "openclaw-logfire": { "enabled": true, "config": {} } } } }
 *   3. Restart OpenClaw
 */

import { resolveConfig } from './config.js';
import { initializeOtel } from './otel.js';
import { handleBeforeAgentStart } from './hooks/before-agent-start.js';
import { handleBeforeToolCall } from './hooks/before-tool-call.js';
import { handleToolResultPersist } from './hooks/tool-result-persist.js';
import { handleAgentEnd } from './hooks/agent-end.js';
import { handleMessageReceived } from './hooks/message-received.js';
import type { NodeSDK } from '@opentelemetry/sdk-node';

/**
 * Minimal OpenClaw plugin API contract.
 * We type only what we actually use to avoid tight coupling
 * to a specific OpenClaw version.
 */
interface PluginApi {
  /** Full application config (openclaw.json). */
  config?: Record<string, unknown>;
  /** Plugin-specific config from plugins.entries.<id>.config. */
  pluginConfig?: Record<string, unknown>;
  logger: {
    info(msg: string): void;
    debug(msg: string): void;
    warn(msg: string): void;
    error(msg: string): void;
  };
  on(event: string, handler: (event: never) => void): void;
  registerService(service: {
    id: string;
    start: () => void;
    stop: () => void | Promise<void>;
  }): void;
}

let sdk: NodeSDK | null = null;

export default function register(api: PluginApi): void {
  // pluginConfig is the plugin-specific config from plugins.entries.<id>.config.
  // api.config is the full openclaw.json — DO NOT use it for plugin settings.
  const config = resolveConfig(api.pluginConfig);

  // Validate token
  if (!config.token) {
    api.logger.error(
      'Logfire plugin disabled: LOGFIRE_TOKEN not set. ' +
        'Export it as an env var or set plugins.entries.openclaw-logfire.config.token',
    );
    return;
  }

  // Initialize OTEL SDK
  try {
    sdk = initializeOtel(config);
  } catch (err) {
    api.logger.error(`Logfire plugin init failed: ${err}`);
    return;
  }

  // Register lifecycle hooks
  api.on('before_agent_start', ((event: never) => {
    try {
      handleBeforeAgentStart(event, config);
    } catch (err) {
      api.logger.warn(`Logfire before_agent_start error: ${err}`);
    }
  }) as (event: never) => void);

  api.on('before_tool_call', ((event: never) => {
    try {
      handleBeforeToolCall(event, config);
    } catch (err) {
      api.logger.warn(`Logfire before_tool_call error: ${err}`);
    }
  }) as (event: never) => void);

  api.on('tool_result_persist', ((event: never) => {
    try {
      handleToolResultPersist(event, config);
    } catch (err) {
      api.logger.warn(`Logfire tool_result_persist error: ${err}`);
    }
  }) as (event: never) => void);

  api.on('agent_end', ((event: never) => {
    try {
      handleAgentEnd(event, config, api.logger);
    } catch (err) {
      api.logger.warn(`Logfire agent_end error: ${err}`);
    }
  }) as (event: never) => void);

  api.on('message_received', ((event: never) => {
    try {
      handleMessageReceived(event, config);
    } catch (err) {
      api.logger.warn(`Logfire message_received error: ${err}`);
    }
  }) as (event: never) => void);

  // Register service for clean shutdown
  api.registerService({
    id: 'logfire-otel',
    start: () => {
      const region = config.region === 'eu' ? 'EU' : 'US';
      api.logger.info(
        `Logfire: exporting to ${region} (service: ${config.serviceName}, env: ${config.environment})`,
      );
    },
    stop: async () => {
      if (sdk) {
        await sdk.shutdown();
        api.logger.info('Logfire: OTEL SDK shut down');
      }
    },
  });
}
```

### src/metrics/genai-metrics.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * OTEL GenAI semantic convention metrics.
 *
 * gen_ai.client.token.usage     — Histogram of token counts
 * gen_ai.client.operation.duration — Histogram of operation latency
 *
 * Bucket boundaries follow the spec recommendations.
 */

import { metrics } from '@opentelemetry/api';

const meter = metrics.getMeter('@ultrathink-solutions/openclaw-logfire', '0.1.0');

/** Spec bucket boundaries for token usage. */
const TOKEN_BUCKETS = [
  1, 4, 16, 64, 256, 1024, 4096, 16384, 65536, 262144, 1048576, 4194304,
  16777216, 67108864,
];

/** Spec bucket boundaries for operation duration (seconds). */
const DURATION_BUCKETS = [
  0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28, 2.56, 5.12, 10.24, 20.48,
  40.96, 81.92,
];

const tokenHistogram = meter.createHistogram('gen_ai.client.token.usage', {
  description: 'Number of input and output tokens used',
  unit: '{token}',
  advice: { explicitBucketBoundaries: TOKEN_BUCKETS },
});

const durationHistogram = meter.createHistogram(
  'gen_ai.client.operation.duration',
  {
    description: 'GenAI operation duration',
    unit: 's',
    advice: { explicitBucketBoundaries: DURATION_BUCKETS },
  },
);

export interface MetricAttributes {
  agentName: string;
  workspace: string;
  providerName: string;
  requestModel: string;
  responseModel: string;
  hasError: boolean;
  errorType?: string;
}

export function recordTokenUsage(
  tokens: number,
  tokenType: 'input' | 'output',
  attrs: MetricAttributes,
): void {
  tokenHistogram.record(tokens, {
    'gen_ai.operation.name': 'invoke_agent',
    'gen_ai.provider.name': attrs.providerName,
    'gen_ai.token.type': tokenType,
    'gen_ai.request.model': attrs.requestModel,
    'gen_ai.response.model': attrs.responseModel,
    'openclaw.agent_name': attrs.agentName,
    'openclaw.workspace': attrs.workspace,
  });
}

export function recordOperationDuration(
  durationSeconds: number,
  attrs: MetricAttributes,
): void {
  durationHistogram.record(durationSeconds, {
    'gen_ai.operation.name': 'invoke_agent',
    'gen_ai.provider.name': attrs.providerName,
    'gen_ai.request.model': attrs.requestModel,
    'gen_ai.response.model': attrs.responseModel,
    'openclaw.agent_name': attrs.agentName,
    'openclaw.workspace': attrs.workspace,
    ...(attrs.hasError && attrs.errorType
      ? { 'error.type': attrs.errorType }
      : {}),
  });
}
```

### src/otel.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * OpenTelemetry SDK initialization targeting Logfire's OTLP endpoint.
 *
 * Logfire accepts traces and metrics over HTTP/protobuf (not gRPC).
 * Authentication is a write token passed as the Authorization header.
 */

import { NodeSDK } from '@opentelemetry/sdk-node';
import { OTLPTraceExporter } from '@opentelemetry/exporter-trace-otlp-proto';
import { OTLPMetricExporter } from '@opentelemetry/exporter-metrics-otlp-proto';
import { PeriodicExportingMetricReader } from '@opentelemetry/sdk-metrics';
import {
  BatchSpanProcessor,
  SimpleSpanProcessor,
} from '@opentelemetry/sdk-trace-base';
import { Resource } from '@opentelemetry/resources';
import {
  ATTR_SERVICE_NAME,
  SEMRESATTRS_DEPLOYMENT_ENVIRONMENT,
} from '@opentelemetry/semantic-conventions';
import type { LogfirePluginConfig } from './config.js';

const LOGFIRE_ENDPOINTS: Record<string, string> = {
  us: 'https://logfire-us.pydantic.dev',
  eu: 'https://logfire-eu.pydantic.dev',
};

export function initializeOtel(config: LogfirePluginConfig): NodeSDK {
  const token = config.token;
  if (!token) {
    throw new Error(
      '@ultrathink-solutions/openclaw-logfire: LOGFIRE_TOKEN is required. ' +
        'Set it as an environment variable or in plugins.entries.logfire.config.token',
    );
  }

  const baseEndpoint = LOGFIRE_ENDPOINTS[config.region] ?? LOGFIRE_ENDPOINTS.us;
  const authHeaders = { Authorization: `Bearer ${token}` };

  // Trace exporter
  const traceExporter = new OTLPTraceExporter({
    url: `${baseEndpoint}/v1/traces`,
    headers: authHeaders,
  });

  // Resource attributes
  const resourceAttrs: Record<string, string> = {
    [ATTR_SERVICE_NAME]: config.serviceName,
    [SEMRESATTRS_DEPLOYMENT_ENVIRONMENT]: config.environment,
    ...config.resourceAttributes,
  };
  if (config.projectUrl) {
    resourceAttrs['logfire.project_url'] = config.projectUrl;
  }

  const resource = new Resource(resourceAttrs);

  // Span processor
  const spanProcessor =
    config.spanProcessorType === 'simple'
      ? new SimpleSpanProcessor(traceExporter)
      : new BatchSpanProcessor(traceExporter, {
          maxQueueSize: config.batchConfig.maxQueueSize,
          maxExportBatchSize: config.batchConfig.maxExportBatchSize,
          scheduledDelayMillis: config.batchConfig.scheduledDelayMs,
        });

  // SDK config
  const sdkConfig: ConstructorParameters<typeof NodeSDK>[0] = {
    resource,
    spanProcessors: [spanProcessor],
  };

  // Metrics exporter (optional)
  if (config.enableMetrics) {
    const metricExporter = new OTLPMetricExporter({
      url: `${baseEndpoint}/v1/metrics`,
      headers: authHeaders,
    });
    sdkConfig.metricReader = new PeriodicExportingMetricReader({
      exporter: metricExporter,
      exportIntervalMillis: config.metricsIntervalMs,
    });
  }

  const sdk = new NodeSDK(sdkConfig);
  sdk.start();
  return sdk;
}
```

### src/trace-link.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import { buildLogfireTraceUrl } from './trace-link.js';

describe('buildLogfireTraceUrl', () => {
  it('builds a basic trace URL', () => {
    const url = buildLogfireTraceUrl(
      'https://logfire.pydantic.dev/myorg/myproject',
      'abc123def456',
    );
    expect(url).toBe(
      'https://logfire.pydantic.dev/myorg/myproject/explore?traceId=abc123def456',
    );
  });

  it('includes spanId when provided', () => {
    const url = buildLogfireTraceUrl(
      'https://logfire.pydantic.dev/myorg/myproject',
      'abc123',
      'span456',
    );
    expect(url).toContain('traceId=abc123');
    expect(url).toContain('spanId=span456');
  });

  it('strips trailing slash from project URL', () => {
    const url = buildLogfireTraceUrl(
      'https://logfire.pydantic.dev/myorg/myproject/',
      'trace1',
    );
    expect(url.startsWith(
      'https://logfire.pydantic.dev/myorg/myproject/explore',
    )).toBe(true);
  });
});
```

### src/trace-link.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Build clickable Logfire trace URLs.
 *
 * Format: {projectUrl}/explore?traceId={traceId}
 */
export function buildLogfireTraceUrl(
  projectUrl: string,
  traceId: string,
  spanId?: string,
): string {
  const base = projectUrl.replace(/\/$/, '');
  const params = new URLSearchParams({ traceId });
  if (spanId) params.set('spanId', spanId);
  return `${base}/explore?${params.toString()}`;
}
```

### src/util.test.ts

```typescript
import { describe, it, expect } from 'vitest';
import {
  safeJsonStringify,
  truncate,
  redactSecrets,
  prepareForCapture,
  extractWorkspaceName,
  generateCallId,
  extractErrorDetails,
} from './util.js';

describe('safeJsonStringify', () => {
  it('serializes objects', () => {
    expect(safeJsonStringify({ a: 1 })).toBe('{"a":1}');
  });

  it('handles circular references', () => {
    const obj: Record<string, unknown> = { a: 1 };
    obj.self = obj;
    const result = safeJsonStringify(obj);
    expect(result).toContain('"a":1');
    expect(result).toContain('[Circular]');
  });

  it('handles BigInt', () => {
    expect(safeJsonStringify({ n: BigInt(42) })).toBe('{"n":"42"}');
  });
});

describe('truncate', () => {
  it('does not truncate short strings', () => {
    expect(truncate('hello', 10)).toBe('hello');
  });

  it('truncates and adds marker', () => {
    expect(truncate('hello world', 5)).toBe('hello...[truncated]');
  });
});

describe('redactSecrets', () => {
  it('redacts API keys', () => {
    const input = 'curl -H "api_key: sk_live_abc123defgh456"';
    const result = redactSecrets(input);
    expect(result).not.toContain('sk_live_abc123defgh456');
    expect(result).toContain('[REDACTED]');
  });

  it('redacts bearer tokens', () => {
    const input = 'Authorization: Bearer ghp_abcdef1234567890abcdef';
    const result = redactSecrets(input);
    expect(result).not.toContain('ghp_abcdef1234567890abcdef');
  });

  it('redacts JWTs', () => {
    const input =
      'token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0';
    const result = redactSecrets(input);
    expect(result).toContain('[REDACTED]');
  });

  it('leaves non-secret content alone', () => {
    const input = 'curl https://api.example.com/data -d \'{"name":"test"}\'';
    expect(redactSecrets(input)).toBe(input);
  });
});

describe('prepareForCapture', () => {
  it('serializes, redacts, and truncates', () => {
    const result = prepareForCapture(
      { key: 'api_key: secret123456789012' },
      50,
      true,
    );
    expect(result).toContain('[REDACTED]');
    expect(result.length).toBeLessThanOrEqual(50 + '...[truncated]'.length);
  });

  it('skips redaction when disabled', () => {
    const result = prepareForCapture('api_key: mysecret12345678', 200, false);
    expect(result).toContain('mysecret12345678');
  });
});

describe('extractWorkspaceName', () => {
  it('extracts last path segment', () => {
    expect(extractWorkspaceName('/path/to/workspaces/chief-of-staff')).toBe(
      'chief-of-staff',
    );
  });

  it('handles trailing slash', () => {
    expect(extractWorkspaceName('/workspaces/marketing/')).toBe('marketing');
  });

  it('returns unknown for undefined', () => {
    expect(extractWorkspaceName(undefined)).toBe('unknown');
  });
});

describe('generateCallId', () => {
  it('generates unique IDs', () => {
    const ids = new Set(Array.from({ length: 100 }, () => generateCallId()));
    expect(ids.size).toBe(100);
  });

  it('returns string format', () => {
    const id = generateCallId();
    expect(typeof id).toBe('string');
    expect(id).toMatch(/.+-[a-z0-9]+/);
  });
});

describe('extractErrorDetails', () => {
  it('extracts from Error objects', () => {
    const err = new TypeError('bad input');
    const details = extractErrorDetails(err);
    expect(details.type).toBe('TypeError');
    expect(details.message).toBe('bad input');
    expect(details.stacktrace).toContain('TypeError');
  });

  it('handles string errors', () => {
    const details = extractErrorDetails('something failed');
    expect(details.type).toBe('Error');
    expect(details.message).toBe('something failed');
  });

  it('handles unknown error types', () => {
    const details = extractErrorDetails({ code: 42 });
    expect(details.type).toBe('Error');
    expect(details.message).toContain('42');
  });
});
```

### src/util.ts

```typescript
// SPDX-License-Identifier: MIT
/**
 * Shared utilities: safe JSON serialization, truncation, secret redaction.
 */

/** Patterns that likely indicate secret values. */
const SECRET_PATTERNS = [
  /(?:api[_-]?key|token|secret|password|auth|credential|bearer)\s*[:=]\s*["']?[^\s"',}{]{8,}/gi,
  /(?:sk|pk|rk|pat|ghp|gho|glpat|xox[bpras])[_-][A-Za-z0-9_-]{10,}/g,
  /eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}/g, // JWT
];

/**
 * Serialize a value to JSON, handling circular refs and BigInts.
 * Returns an empty string on failure rather than throwing.
 */
export function safeJsonStringify(value: unknown): string {
  const seen = new WeakSet();
  try {
    return JSON.stringify(value, (_key, val) => {
      if (typeof val === 'bigint') return val.toString();
      if (typeof val === 'object' && val !== null) {
        if (seen.has(val)) return '[Circular]';
        seen.add(val);
      }
      return val;
    });
  } catch {
    return String(value);
  }
}

/** Truncate a string to maxLength, appending "...[truncated]" if needed. */
export function truncate(value: string, maxLength: number): string {
  if (value.length <= maxLength) return value;
  return value.slice(0, maxLength) + '...[truncated]';
}

/** Redact likely secrets from a string. */
export function redactSecrets(value: string): string {
  let result = value;
  for (const pattern of SECRET_PATTERNS) {
    // Reset lastIndex for global regexes
    pattern.lastIndex = 0;
    result = result.replace(pattern, (match) => {
      // Keep the key name, redact the value portion
      const eqIdx = match.search(/[:=]/);
      if (eqIdx !== -1) {
        return match.slice(0, eqIdx + 1) + ' [REDACTED]';
      }
      return '[REDACTED]';
    });
  }
  return result;
}

/**
 * Prepare a tool input/output value for recording as a span attribute.
 * Serializes to JSON, optionally redacts secrets, and truncates.
 */
export function prepareForCapture(
  value: unknown,
  maxLength: number,
  redact: boolean,
): string {
  let str = typeof value === 'string' ? value : safeJsonStringify(value);
  if (redact) {
    str = redactSecrets(str);
  }
  return truncate(str, maxLength);
}

/**
 * Extract workspace name from a workspace directory path.
 * e.g., "/path/to/workspaces/chief-of-staff" -> "chief-of-staff"
 */
export function extractWorkspaceName(workspaceDir: string | undefined): string {
  if (!workspaceDir) return 'unknown';
  const parts = workspaceDir.replace(/\/$/, '').split('/');
  return parts[parts.length - 1] || 'unknown';
}

/**
 * Generate a short unique ID for tool call correlation.
 * Uses timestamp + random suffix to avoid collisions without
 * pulling in a uuid dependency.
 */
export function generateCallId(): string {
  const ts = Date.now().toString(36);
  const rand = Math.random().toString(36).slice(2, 8);
  return `${ts}-${rand}`;
}

/**
 * Extract error details in a structured format suitable for OTEL
 * exception semantic conventions.
 */
export function extractErrorDetails(error: unknown): {
  type: string;
  message: string;
  stacktrace: string;
} {
  if (error instanceof Error) {
    return {
      type: error.constructor.name || 'Error',
      message: error.message,
      stacktrace: error.stack ?? '',
    };
  }
  if (typeof error === 'string') {
    return { type: 'Error', message: error, stacktrace: '' };
  }
  return {
    type: 'Error',
    message: safeJsonStringify(error),
    stacktrace: '',
  };
}
```

### tsconfig.build.json

```json
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "noEmit": false,
    "outDir": "dist",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*.ts"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "lib": ["ES2022"],
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "outDir": "dist",
    "rootDir": "src"
  },
  "include": ["src/**/*.ts"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    environment: 'node',
    include: ['src/**/*.test.ts'],
    coverage: {
      provider: 'v8',
      include: ['src/**/*.ts'],
      exclude: ['src/**/*.test.ts'],
    },
  },
});
```

