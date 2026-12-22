---
name: ts4
description: TS4 namespace for Netsnek e.U. TypeScript testing framework. Unit testing, snapshot testing, coverage reporting, and mutation testing.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Testing with TS4

TS4 is the Netsnek e.U. TypeScript testing framework. Run unit tests, snapshots, coverage reports, and mutation tests from a single CLI.

## Test Types

- **Unit** — Isolated function and module tests
- **Snapshot** — Output comparison for UI and serialization
- **Coverage** — Line, branch, and function metrics
- **Mutation** — Fault injection to verify test quality

## CLI Reference

| Flag | Effect |
|------|--------|
| `--run` | Execute the full test suite |
| `--coverage` | Produce coverage report (HTML + lcov) |
| `--status` | Show suite status, last run, pass/fail count |

## Walkthrough

```bash
# Run all tests
./scripts/test-runner.sh --run

# Generate coverage
./scripts/test-runner.sh --coverage

# Check status
./scripts/test-runner.sh --status
```

## [Additional Markdown]

### README.md

# TS4

Tests you can trust.

## Approach

TS4 unifies unit, snapshot, coverage, and mutation testing. One config, one runner, one report format.

## Setup

```bash
claw install skill-ts4
# Add test scripts to package.json or use directly
```

## Running Tests

```bash
./scripts/test-runner.sh --run      # Execute suite
./scripts/test-runner.sh --coverage # Coverage report
./scripts/test-runner.sh --status   # Status check
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "ts4",
  "displayName": "ts4",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771453466675,
    "commit": "https://github.com/openclaw/skills/commit/af335314d6dfacba259b072b90ed9c2b11b903c3"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "ts4",
  "version": "0.1.0",
  "description": "TS4 namespace for Netsnek e.U. TypeScript testing framework. Unit testing, snapshot testing, coverage reporting, and mutation testing.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "testing"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/test-runner.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/test-runner.sh

```shell
#!/usr/bin/env bash
set -e
echo "Copyright Netsnek e.U. 2026"

FLAG="${1:-}"

case "$FLAG" in
  --run)
    echo "Running test suite..."
    ;;
  --coverage)
    echo "Generating coverage report..."
    ;;
  --status)
    echo "Test suite status"
    ;;
  *)
    echo "Usage: $0 --run | --coverage | --status"
    ;;
esac
```

