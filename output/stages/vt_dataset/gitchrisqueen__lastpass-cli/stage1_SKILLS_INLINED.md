---
name: lastpass-cli
description: Securely fetch credentials from LastPass vault via lpass CLI.
version: 0.1.0
tags: [security, passwords, lastpass]
---

# LastPass CLI Skill

## Description

This skill lets the agent retrieve credentials from the local LastPass vault using the `lpass` CLI. It is intended for fetching secrets into automation flows, not for interactive vault management.

## Tools

- `lastpass_get_secret`: Retrieve a specific field (password, username, notes) for a named LastPass entry using the local `lpass` CLI.

## When to Use

- When you need a password, username, or notes for a specific account that is stored in LastPass.
- When orchestrating deployments, API calls, or logins that require secrets.

## Tool: lastpass_get_secret

### Invocation

Call this tool with a JSON object:

```json
{
  "name": "Exact LastPass entry name",
  "field": "password | username | notes | raw"
}

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gitchrisqueen",
  "slug": "lastpass-cli",
  "displayName": "LastPass CLI Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770013355687,
    "commit": "https://github.com/clawdbot/skills/commit/6f8961bd940d91445c6723b0e32a2d15bd0a533a"
  },
  "history": []
}
```

### tools/lastpass.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   lastpass.sh get "<name>" "<field>"
# field: password|username|notes|raw
cmd="${1:-}"
name="${2:-}"
field="${3:-password}"

if [[ "$cmd" != "get" || -z "$name" ]]; then
  echo "Usage: lastpass.sh get \"<name>\" [password|username|notes|raw]" >&2
  exit 1
fi

case "$field" in
  password)
    lpass show --password "$name"
    ;;
  username)
    lpass show --username "$name"
    ;;
  notes)
    lpass show --notes "$name"
    ;;
  raw)
    lpass show "$name"
    ;;
  *)
    echo "Unknown field: $field" >&2
    exit 1
    ;;
esac
```

