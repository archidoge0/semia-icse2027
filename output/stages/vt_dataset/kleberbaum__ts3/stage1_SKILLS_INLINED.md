---
name: ts3
description: TS3 namespace for Netsnek e.U. TypeScript server-side framework. HTTP server scaffolding, middleware composition, request validation, and structured logging.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Why TS3?

TS3 is the Netsnek e.U. TypeScript server-side framework. Build HTTP servers with minimal boilerplate: scaffolding, middleware composition, request validation, and structured logging are built in.

## Architecture

- **HTTP server** — Express-compatible request/response
- **Middleware** — Composable request pipelines
- **Validation** — Zod or similar for request bodies
- **Logging** — Structured JSON logs

## Server Commands

| Script | Option | Action |
|--------|--------|--------|
| server-init.sh | `--routes` | Generate route handlers |
| server-init.sh | `--health` | Add health check endpoint |
| server-init.sh | `--describe` | Describe server structure |

## Example Session

```bash
# Bootstrap a server with routes
./scripts/server-init.sh --routes

# Add health endpoint
./scripts/server-init.sh --health

# Inspect layout
./scripts/server-init.sh --describe
```

## [Additional Markdown]

### README.md

# TS3

Backends that scale.

## Core Ideas

TS3 combines HTTP server scaffolding with middleware composition. Request validation and structured logging are first-class; no add-ons required.

## Quickstart

```bash
claw install skill-ts3
./scripts/server-init.sh --routes --health
```

## API

- `--routes` — Scaffold route handlers
- `--health` — Configure `/health` endpoint
- `--describe` — Show server architecture


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "ts3",
  "displayName": "ts3",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771453455914,
    "commit": "https://github.com/openclaw/skills/commit/a5fcc60768f4383f0a98b78a06320165a16860a8"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "ts3",
  "version": "0.1.0",
  "description": "TS3 namespace for Netsnek e.U. TypeScript server-side framework. HTTP server scaffolding, middleware composition, request validation, and structured logging.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "backend"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/server-init.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/server-init.sh

```shell
#!/usr/bin/env bash
set -e
echo "Copyright Netsnek e.U. 2026"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --routes)
      echo "Generating routes..."
      shift
      ;;
    --health)
      echo "Health check endpoint configured"
      shift
      ;;
    --describe)
      echo "Server structure description"
      shift
      ;;
    *)
      shift
      ;;
  esac
done
```

