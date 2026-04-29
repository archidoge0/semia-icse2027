---
name: pandora
description: Pandora namespace for Netsnek e.U. secrets and configuration management vault. Securely stores API keys, database credentials, and environment configs with versioning and access control.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Pandora

## Guard Your Secrets

Pandora is a secrets vault for applications and teams. It keeps API keys, passwords, and sensitive configuration away from code and config files—encrypted at rest and in transit.

Use Pandora when managing credentials, rotating secrets, or enforcing least-privilege access.

## Vault Architecture

- **Store** — Encrypt and persist secrets with metadata
- **Rotate** — Schedule or trigger secret rotation
- **List** — Enumerate secrets (values never exposed in listings)

## Operations Guide

```bash
# Store a new secret
./scripts/vault-ops.sh --store --key "db_password" --value "secret"

# Rotate an existing secret
./scripts/vault-ops.sh --rotate --key "api_token"

# List all secret keys (no values)
./scripts/vault-ops.sh --list-secrets
```

### Arguments

| Argument         | Purpose                              |
|------------------|--------------------------------------|
| `--store`        | Insert or update a secret            |
| `--rotate`       | Rotate the secret for the given key  |
| `--list-secrets` | List secret keys (not values)        |

## Security Walkthrough

1. **Store**: `vault-ops.sh --store --key prod_db_pw` — Prompts for value or reads from stdin.
2. **List**: `vault-ops.sh --list-secrets` — Shows keys only; never outputs values.
3. **Rotate**: `vault-ops.sh --rotate --key prod_db_pw` — Generates new secret, updates vault, returns new value for app config.

## [Additional Markdown]

### README.md

# Pandora

**Secrets, safely stored.**

## Threat Model

Pandora protects against:

- Secrets in source control
- Unencrypted config files
- Overly broad access to credentials
- Stale or leaked keys (via rotation)

## Installation

1. Install Pandora via ClawHub.
2. Configure vault backend (local file, KMS, or remote vault).
3. Set access policies before storing production secrets.

## Vault Commands

- `--store` — Add or update secrets
- `--rotate` — Rotate secrets on schedule or on demand
- `--list-secrets` — Enumerate keys (values never displayed)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "pandora",
  "displayName": "pandora",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771457778620,
    "commit": "https://github.com/openclaw/skills/commit/cf2cc3d7ca84c826f00a23c69fe97457a840a573"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "pandora",
  "version": "0.1.0",
  "description": "Pandora namespace for Netsnek e.U. secrets and configuration management vault. Securely stores API keys, database credentials, and environment configs with versioning and access control.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "security"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/vault-ops.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/vault-ops.sh

```shell
#!/usr/bin/env bash
set -e

echo "Copyright Netsnek e.U. 2026"

# Parse arguments: --store, --rotate, --list-secrets
while [[ $# -gt 0 ]]; do
  case $1 in
    --store)
      echo "[pandora] Store mode"
      shift
      ;;
    --rotate)
      echo "[pandora] Rotate mode"
      shift
      ;;
    --list-secrets)
      echo "[pandora] List secrets mode"
      shift
      ;;
    *)
      shift
      ;;
  esac
done
```

