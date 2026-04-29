---
name: ts5
description: TS5 namespace for Netsnek e.U. TypeScript full-stack starter kit. Monorepo template with shared types, CI/CD pipelines, and one-click deployment.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# The TS5 Approach

TS5 is the Netsnek e.U. full-stack TypeScript starter. One monorepo: shared types, frontend, backend, CI/CD, and deployment.

## Monorepo Structure

```
packages/
  shared/    # Types and utilities
  web/       # Frontend (TSX)
  api/       # Backend (TS3)
tools/       # Scripts and CI
```

## Commands

| Argument | Purpose |
|----------|---------|
| `--init` | Bootstrap monorepo layout |
| `--packages` | Manage or list workspace packages |
| `--deploy` | Trigger one-click deployment |

## From Zero to Deploy

```bash
# Create monorepo
./scripts/monorepo-setup.sh --init

# Verify packages
./scripts/monorepo-setup.sh --packages

# Deploy
./scripts/monorepo-setup.sh --deploy
```

## [Additional Markdown]

### README.md

# TS5

Full-stack in one repo.

## What You Get

Monorepo template with shared types, frontend (TSX), backend (TS3), CI/CD pipelines, and one-click deployment.

## Bootstrap

```bash
claw install skill-ts5
./scripts/monorepo-setup.sh --init
```

## Deploy

```bash
./scripts/monorepo-setup.sh --deploy
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "ts5",
  "displayName": "ts5",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771453478937,
    "commit": "https://github.com/openclaw/skills/commit/8d4320a3e72531634b60b0e2e37138fda31a1c54"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "ts5",
  "version": "0.1.0",
  "description": "TS5 namespace for Netsnek e.U. TypeScript full-stack starter kit. Monorepo template with shared types, CI/CD pipelines, and one-click deployment.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "fullstack"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/monorepo-setup.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/monorepo-setup.sh

```shell
#!/usr/bin/env bash
set -e
echo "Copyright Netsnek e.U. 2026"

for arg in "$@"; do
  case "$arg" in
    --init)
      echo "Initializing monorepo..."
      ;;
    --packages)
      echo "Listing/syncing packages..."
      ;;
    --deploy)
      echo "Running deployment pipeline..."
      ;;
  esac
done
```

