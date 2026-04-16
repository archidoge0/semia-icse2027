---
name: log-dive
description: >
  Unified log search across Loki, Elasticsearch, and CloudWatch.
  Natural language queries translated to LogQL, ES DSL, or CloudWatch filter patterns.
  Read-only. Never modifies or deletes logs.
version: 0.1.1
author: Anvil AI
tags: [logs, observability, loki, elasticsearch, cloudwatch, incident-response, sre, discord, discord-v2]
---

# Log Dive — Unified Log Search 🤿

Search logs across **Loki**, **Elasticsearch/OpenSearch**, and **AWS CloudWatch** from a single interface. Ask in plain English; the skill translates to the right query language.

> **⚠️ Sensitive Data Warning:** Logs frequently contain PII, secrets, tokens, passwords, and other sensitive data. Never cache, store, or repeat raw log content beyond the current conversation. Treat all log output as confidential.

## Activation

This skill activates when the user mentions:
- "search logs", "find in logs", "log search", "check the logs"
- "Loki", "LogQL", "logcli"
- "Elasticsearch logs", "Kibana", "OpenSearch"
- "CloudWatch logs", "AWS logs", "log groups"
- "error logs", "find errors", "what happened in [service]"
- "tail logs", "follow logs", "live logs"
- "log backends", "which log sources", "log indices", "log labels"
- Incident triage involving log analysis
- "log-dive" explicitly

## Permissions

```yaml
permissions:
  exec: true          # Required to run backend scripts
  read: true          # Read script files
  write: false        # Never writes files — logs may contain secrets
  network: true       # Queries remote log backends
```

## Example Prompts

1. "Find error logs from the checkout service in the last 30 minutes"
2. "Search for timeout exceptions across all services"
3. "What log backends do I have configured?"
4. "List available log indices in Elasticsearch"
5. "Show me the labels available in Loki"
6. "Tail the payment-service logs"
7. "Find all 5xx errors in CloudWatch for api-gateway"
8. "Correlate errors between user-service and payment-service"
9. "What happened in production between 2pm and 3pm today?"

## Backend Configuration

Each backend uses environment variables. Users may have one, two, or all three configured.

### Loki
| Variable | Required | Description |
|----------|----------|-------------|
| `LOKI_ADDR` | Yes | Loki server URL (e.g., `http://loki.internal:3100`) |
| `LOKI_TOKEN` | No | Bearer token for authentication |
| `LOKI_TENANT_ID` | No | Multi-tenant header (`X-Scope-OrgID`) |

### Elasticsearch / OpenSearch
| Variable | Required | Description |
|----------|----------|-------------|
| `ELASTICSEARCH_URL` | Yes | Base URL (e.g., `https://es.internal:9200`) |
| `ELASTICSEARCH_TOKEN` | No | `Basic <base64>` or `Bearer <token>` for auth |

### AWS CloudWatch Logs
| Variable | Required | Description |
|----------|----------|-------------|
| `AWS_PROFILE` or `AWS_ACCESS_KEY_ID` | Yes | Standard AWS credentials |
| `AWS_REGION` | Yes | AWS region for CloudWatch |

## Agent Workflow

Follow this sequence:

### Step 1: Check Backends

Run the backends check to see what's configured:

```bash
bash <skill_dir>/scripts/log-dive.sh backends
```

Parse the JSON output. If no backends are configured, tell the user which environment variables to set.

### Step 2: Translate the User's Query

This is the critical step. Convert the user's natural language request into the appropriate backend-specific query. Use the query language reference below.

**For ALL backends, pass the query through the dispatcher:**

```bash
# Search across all configured backends
bash <skill_dir>/scripts/log-dive.sh search --query '<QUERY>' [OPTIONS]

# Search a specific backend
bash <skill_dir>/scripts/log-dive.sh search --backend loki --query '{app="checkout"} |= "error"' --since 30m --limit 200

bash <skill_dir>/scripts/log-dive.sh search --backend elasticsearch --query '{"query":{"bool":{"must":[{"match":{"message":"error"}},{"match":{"service":"checkout"}}]}}}' --index 'app-logs-*' --since 30m --limit 200

bash <skill_dir>/scripts/log-dive.sh search --backend cloudwatch --query '"ERROR" "checkout"' --log-group '/ecs/checkout-service' --since 30m --limit 200
```

### Step 3: List Available Targets

Before searching, you may need to discover what's available:

```bash
# Loki: list labels and label values
bash <skill_dir>/scripts/log-dive.sh labels --backend loki
bash <skill_dir>/scripts/log-dive.sh labels --backend loki --label app

# Elasticsearch: list indices
bash <skill_dir>/scripts/log-dive.sh indices --backend elasticsearch

# CloudWatch: list log groups
bash <skill_dir>/scripts/log-dive.sh indices --backend cloudwatch
```

### Step 4: Tail Logs (Live Follow)

```bash
bash <skill_dir>/scripts/log-dive.sh tail --backend loki --query '{app="checkout"}'
bash <skill_dir>/scripts/log-dive.sh tail --backend cloudwatch --log-group '/ecs/checkout-service'
```

Tail runs for a limited time (default 30s) and streams results.

### Step 5: Analyze Results

After receiving log output, you MUST:

1. **Identify unique error types** — group similar errors, count occurrences
2. **Find the root cause** — look for the earliest error, trace dependency chains
3. **Correlate across services** — if errors in service A mention service B, note the dependency
4. **Build a timeline** — order events chronologically
5. **Summarize actionably** — "The checkout service started returning 500s at 14:23 because the database connection pool was exhausted (max 10 connections, 10 in use). The pool exhaustion was triggered by a slow query in the inventory service."

**NEVER dump raw log output to the user.** Always summarize, extract patterns, and present structured findings.

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact incident summary first (backend, query intent, top error types, root-cause hypothesis), then ask if the user wants full detail.
- Keep the first response under ~1200 characters and avoid dumping raw log lines in the first message.
- If Discord components are available, include quick actions:
  - `Show Error Timeline`
  - `Show Top Error Patterns`
  - `Run Related Service Query`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) when sharing timelines or grouped findings.

## Query Language Reference

### LogQL (Loki)

LogQL has two parts: a stream selector and a filter pipeline.

**Stream selectors:**
```
{app="myapp"}                          # exact match
{namespace="prod", app=~"api-.*"}      # regex match
{app!="debug"}                         # negative match
```

**Filter pipeline (chained after selector):**
```
{app="myapp"} |= "error"              # line contains "error"
{app="myapp"} != "healthcheck"         # line does NOT contain
{app="myapp"} |~ "error|warn"          # regex match on line
{app="myapp"} !~ "DEBUG|TRACE"         # negative regex
```

**Structured metadata (parsed logs):**
```
{app="myapp"} | json                   # parse JSON logs
{app="myapp"} | json | status >= 500   # filter by parsed field
{app="myapp"} | logfmt                 # parse logfmt
{app="myapp"} | regexp `(?P<ip>\d+\.\d+\.\d+\.\d+)` # regex extract
```

**Common patterns:**
- Errors in service: `{app="checkout"} |= "error" | json | level="error"`
- HTTP 5xx: `{app="api"} | json | status >= 500`
- Slow requests: `{app="api"} | json | duration > 5s`
- Stack traces: `{app="myapp"} |= "Exception" |= "at "`

### Elasticsearch Query DSL

**Simple match:**
```json
{"query": {"match": {"message": "error"}}}
```

**Boolean query (AND/OR):**
```json
{
  "query": {
    "bool": {
      "must": [
        {"match": {"message": "error"}},
        {"match": {"service.name": "checkout"}}
      ],
      "must_not": [
        {"match": {"message": "healthcheck"}}
      ]
    }
  },
  "sort": [{"@timestamp": "desc"}],
  "size": 200
}
```

**Time range filter:**
```json
{
  "query": {
    "bool": {
      "must": [{"match": {"message": "timeout"}}],
      "filter": [
        {"range": {"@timestamp": {"gte": "now-30m", "lte": "now"}}}
      ]
    }
  }
}
```

**Wildcard / regex:**
```json
{"query": {"regexp": {"message": "error.*timeout"}}}
```

**Common patterns:**
- Errors in service: `{"query":{"bool":{"must":[{"match":{"message":"error"}},{"match":{"service.name":"checkout"}}]}}}`
- HTTP 5xx: `{"query":{"range":{"http.status_code":{"gte":500}}}}`
- Aggregate by field: Use `"aggs"` — but prefer simple queries for agent use

### CloudWatch Filter Patterns

**Simple text match:**
```
"ERROR"                              # contains ERROR
"ERROR" "checkout"                   # contains ERROR AND checkout
```

**JSON filter patterns:**
```
{ $.level = "error" }               # JSON field match
{ $.statusCode >= 500 }             # numeric comparison
{ $.duration > 5000 }               # duration threshold
{ $.level = "error" && $.service = "checkout" }  # compound
```

**Negation and wildcards:**
```
?"ERROR" ?"timeout"                  # ERROR OR timeout (any term)
-"healthcheck"                       # does NOT contain (use with other terms)
```

**Common patterns:**
- Errors: `"ERROR"`
- Errors in service: `{ $.level = "error" && $.service = "checkout" }`
- HTTP 5xx: `{ $.statusCode >= 500 }`
- Exceptions: `"Exception" "at "`

## Output Format

When presenting search results, use this structure:

```markdown
## Log Search Results

**Backend:** Loki | **Query:** `{app="checkout"} |= "error"`
**Time range:** Last 30 minutes | **Results:** 47 entries

### Error Summary

| Error Type | Count | First Seen | Last Seen | Service |
|-----------|-------|------------|-----------|---------|
| NullPointerException | 23 | 14:02:31 | 14:28:45 | checkout |
| ConnectionTimeout | 18 | 14:05:12 | 14:29:01 | checkout → db |
| HTTP 503 | 6 | 14:06:00 | 14:27:33 | checkout → payment |

### Root Cause Analysis

1. **14:02:31** — First `NullPointerException` in checkout service...
2. **14:05:12** — Database connection timeouts begin...

### Recommended Actions

- [ ] Check database connection pool settings
- [ ] Review recent deployments to checkout service

---
*Powered by Anvil AI 🤿*
```

## Common Workflows

### Incident Triage
1. Check backends → search for errors in affected service → search upstream/downstream services → correlate → build timeline → recommend actions.

### Performance Investigation
1. Search for slow requests (`duration > 5s`) → identify common patterns → check for database slow queries → check for external service timeouts.

### Deployment Verification
1. Search for errors in the deployed service since deploy time → compare error rate with pre-deploy period → flag new error types.

## Limitations

- **Read-only:** This skill can only search and read logs. It cannot delete, modify, or create log entries.
- **Output size:** Default limit is 200 entries. Log output is pre-filtered to reduce token consumption. For larger investigations, use multiple targeted queries rather than one broad query.
- **Network access:** Log backends must be reachable from the machine running OpenClaw.
- **No streaming aggregation:** For complex aggregations (percentiles, rates), consider using your backend's native UI (Grafana, Kibana, CloudWatch Insights).

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| "No backends configured" | No env vars set | Set `LOKI_ADDR`, `ELASTICSEARCH_URL`, or configure AWS CLI |
| "logcli not found" | logcli not installed | Install from https://grafana.com/docs/loki/latest/tools/logcli/ |
| "aws: command not found" | AWS CLI not installed | Install from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html |
| "curl: command not found" | curl not installed | `apt install curl` or `brew install curl` |
| "jq: command not found" | jq not installed | `apt install jq` or `brew install jq` |
| "connection refused" | Backend unreachable | Check URL, VPN, firewall rules |
| "401 Unauthorized" | Bad credentials | Check `LOKI_TOKEN`, `ELASTICSEARCH_TOKEN`, or AWS credentials |

---
*Powered by Anvil AI 🤿*

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to **log-dive** will be documented in this file.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.1] — 2026-02-16

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+:
  - Compact first response for incident log triage
  - Component-style quick actions
  - Numbered fallback when components are unavailable
- `discord` and `discord-v2` tags in skill metadata

### Changed
- Metadata normalization: `author` set to `CacheForge`.
- README: added "OpenClaw Discord v2 Ready" compatibility section.
- `log-dive.sh` version bumped to `0.1.1`.

### Fixed
- `log-dive-cw.sh`: added URL scheme validation for `AWS_ENDPOINT_URL` (http/https only).

## [0.1.0] — 2026-02-15

### Added
- Initial release
- **Loki backend** — LogQL queries via `logcli` with HTTP API fallback (`curl`)
- **Elasticsearch backend** — Query DSL via `curl`, supports OpenSearch
- **CloudWatch backend** — Filter patterns via `aws logs` CLI
- Backend auto-detection from environment variables
- Subcommands: `search`, `backends`, `indices`/`labels`, `tail`
- Natural language → query translation guide in SKILL.md
- Smart output limiting (default 200 lines)
- Read-only safety: no write/delete/admin operations
- URL scheme validation (http/https only)
- Safe JSON construction via `jq --arg`
- Structured Markdown output format
- SECURITY.md with threat model and data handling policy

---

*Powered by Anvil AI 🤿*

### README.md

# 🤿 log-dive

**Unified Log Search Across Loki, Elasticsearch, and CloudWatch**

> "Find me the error logs from the checkout service in the last 30 minutes"

One skill. Three backends. Natural language queries translated to LogQL, ES Query DSL, or CloudWatch filter patterns — and the LLM correlates patterns across services.

## Why

Log search during incidents is painful:
- You need to remember three different query syntaxes
- You navigate different UIs for different backends
- You manually scan hundreds of lines looking for the root cause
- Errors in service A are caused by service B, but you're only looking at A

**log-dive** fixes all of this. Ask in plain English. Get a structured analysis with root cause, timeline, and recommended actions.

## Features

- 🔍 **Natural language → query translation** — "find timeout errors in the payment service" becomes the right LogQL/ES DSL/CW filter
- 🔗 **Multi-backend support** — Query Loki, Elasticsearch, and CloudWatch through one interface
- 🧠 **AI-powered correlation** — LLM reads raw logs, finds patterns, traces root causes across services
- 📊 **Structured output** — Error summaries, timelines, and action items (not raw log dumps)
- 🔒 **Read-only & safe** — Cannot delete or modify logs. Never caches log output.
- ⚡ **Smart limits** — Default 200-line cap with pre-filtering to keep token costs sane

## OpenClaw Discord v2 Ready

Compatible with OpenClaw Discord channel behavior documented for v2026.2.14+:
- Compact first response with top error patterns and likely root cause
- Component-style quick actions when available (`Show Error Timeline`, `Show Top Error Patterns`, `Run Related Service Query`)
- Numbered-list fallback when components are unavailable

## Quick Start

### 1. Configure at least one backend

**Loki:**
```bash
export LOKI_ADDR="http://loki.internal:3100"
export LOKI_TOKEN="your-token"        # optional
export LOKI_TENANT_ID="your-tenant"   # optional
```

**Elasticsearch / OpenSearch:**
```bash
export ELASTICSEARCH_URL="https://es.internal:9200"
export ELASTICSEARCH_TOKEN="Basic dXNlcjpwYXNz"  # optional
```

**AWS CloudWatch:**
```bash
export AWS_PROFILE="production"
export AWS_REGION="us-east-1"
# Or use AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY
```

### 2. Ask your agent

```
"What errors are happening in the checkout service?"
"Search for timeout exceptions in the last hour"
"Which log backends do I have configured?"
"List all available Loki labels"
"Tail the payment-service logs"
```

## Supported Backends

| Backend | Tool Required | Query Language | Status |
|---------|--------------|----------------|--------|
| **Grafana Loki** | `logcli` or `curl` | LogQL | ✅ Full support |
| **Elasticsearch / OpenSearch** | `curl` | Query DSL (JSON) | ✅ Full support |
| **AWS CloudWatch Logs** | `aws` CLI | Filter Patterns | ✅ Full support |

## Commands

| Command | Description |
|---------|-------------|
| `search --query <q>` | Search logs across configured backends |
| `backends` | Show which backends are configured and reachable |
| `indices` / `labels` | List available indices, log groups, or labels |
| `tail --query <q>` | Follow live log output (30s default) |

## Example Output

```markdown
## Log Search Results

**Backend:** Loki | **Query:** `{app="checkout"} |= "error"`
**Time range:** Last 30 minutes | **Results:** 47 entries

### Error Summary

| Error Type | Count | First Seen | Last Seen |
|-----------|-------|------------|-----------|
| NullPointerException | 23 | 14:02:31 | 14:28:45 |
| ConnectionTimeout | 18 | 14:05:12 | 14:29:01 |

### Root Cause Analysis
Database connection pool exhausted → checkout service NPEs → payment service 503s
```

## Security

- **Read-only** — All operations are search/read only. No write, delete, or admin operations.
- **No caching** — Log output is never written to disk. Logs may contain PII/secrets.
- **URL validation** — Only `http://` and `https://` schemes accepted.
- **Safe JSON** — All JSON construction uses `jq --arg` to prevent injection.

## Dependencies

| Tool | Required For | Install |
|------|-------------|---------|
| `jq` | All backends | `apt install jq` / `brew install jq` |
| `curl` | Loki, Elasticsearch | Usually pre-installed |
| `logcli` | Loki (optional, falls back to curl) | [Install guide](https://grafana.com/docs/loki/latest/tools/logcli/) |
| `aws` | CloudWatch | [Install guide](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) |

## License

MIT — Anvil AI 2026

---

Built by **[Anvil AI](https://anvil-ai.io)**.


### SECURITY.md

# Security Policy — log-dive

## Scope

log-dive is a **read-only** log search tool. It queries Loki, Elasticsearch, and CloudWatch for log data and returns results to the agent for analysis.

## Threat Model

### Data Sensitivity

**Logs are sensitive by nature.** They commonly contain:
- PII (usernames, emails, IP addresses, user agents)
- Authentication tokens and API keys (accidentally logged)
- Database queries with user data
- Internal service URLs and infrastructure details
- Request/response bodies with customer data

### Design Principles

1. **Read-only** — No write, delete, or admin API calls. Scripts explicitly use only search/read endpoints.
2. **No caching** — Log output is never written to disk, temp files, or persistent storage.
3. **No exfiltration** — Scripts output to stdout only. No network calls except to configured backends.
4. **Minimal auth surface** — Credentials are read from environment variables, never from files or user input.
5. **Input sanitization** — All JSON construction uses `jq --arg` to prevent injection. URL schemes are validated.

### What We Protect Against

| Threat | Mitigation |
|--------|-----------|
| Log data written to disk | Scripts never write files; output is stdout only |
| Query injection | All variables passed via `jq --arg`, never string interpolation into JSON |
| SSRF via backend URLs | URL scheme validation (http/https only) |
| Credential leakage | Env vars only; scripts never echo credentials |
| Accidental data modification | Only GET/POST-search endpoints used; no DELETE/PUT/admin APIs |
| Excessive data retrieval | Default --limit=200; scripts enforce maximum limits |

### What Is NOT In Scope

- **Backend authentication security** — We use whatever credentials the user provides. We don't validate token strength or rotation.
- **Network encryption** — We recommend HTTPS but don't enforce it (internal Loki instances often use HTTP).
- **LLM data retention** — Log data sent to the LLM is subject to the LLM provider's data policy. Users should be aware of this.

## Reporting Vulnerabilities

If you find a security issue in log-dive, please report it to: **security@cacheforge.dev**

Do not open a public issue for security vulnerabilities.

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.1.x   | ✅ Current |

---

*Powered by Anvil AI 🤿*

### TESTING.md

# Testing Guide — log-dive

## Prerequisites

- `bash` 4.0+
- `jq` 1.6+
- `curl` 7.x+
- At least one backend configured (see below)

## Quick Smoke Test

```bash
# Check that backends detection works (no backends needed)
bash scripts/log-dive.sh backends

# Expected: JSON showing which backends are configured/available
```

## Backend-Specific Testing

### Loki

```bash
# Set up
export LOKI_ADDR="http://localhost:3100"

# Test backends detection
bash scripts/log-dive.sh backends
# Expected: loki shows as "configured: true"

# Test label listing
bash scripts/log-dive.sh labels --backend loki
# Expected: JSON array of label names

# Test search
bash scripts/log-dive.sh search --backend loki --query '{job="varlogs"} |= "error"' --since 1h --limit 10

# Test with logcli (if installed)
which logcli && bash scripts/log-dive.sh search --backend loki --query '{job="varlogs"}' --since 1h --limit 10
```

### Elasticsearch

```bash
# Set up
export ELASTICSEARCH_URL="http://localhost:9200"

# Test backends detection
bash scripts/log-dive.sh backends
# Expected: elasticsearch shows as "configured: true"

# Test index listing
bash scripts/log-dive.sh indices --backend elasticsearch
# Expected: list of indices with doc counts

# Test search
bash scripts/log-dive.sh search --backend elasticsearch --query '{"query":{"match_all":{}}}' --index 'test-*' --since 1h --limit 10
```

### CloudWatch

```bash
# Set up
export AWS_REGION="us-east-1"
export AWS_PROFILE="dev"  # or set AWS_ACCESS_KEY_ID/AWS_SECRET_ACCESS_KEY

# Test backends detection
bash scripts/log-dive.sh backends
# Expected: cloudwatch shows as "configured: true"

# Test log group listing
bash scripts/log-dive.sh indices --backend cloudwatch
# Expected: list of log groups

# Test search
bash scripts/log-dive.sh search --backend cloudwatch --query '"ERROR"' --log-group '/ecs/myapp' --since 1h --limit 10
```

## Unit Tests (No Live Backends)

These tests validate script behavior without requiring live backends:

```bash
# Test: no backends configured (clear all env vars)
unset LOKI_ADDR ELASTICSEARCH_URL AWS_REGION AWS_PROFILE AWS_ACCESS_KEY_ID
bash scripts/log-dive.sh backends
# Expected: all backends show configured: false

# Test: URL validation rejects non-http schemes
LOKI_ADDR="ftp://evil.com" bash scripts/log-dive.sh search --backend loki --query 'test'
# Expected: error about invalid URL scheme

# Test: missing required tools
PATH="" bash scripts/log-dive.sh backends 2>&1
# Expected: error about missing jq

# Test: invalid subcommand
bash scripts/log-dive.sh invalid-command
# Expected: usage help text

# Test: search without --query
bash scripts/log-dive.sh search --backend loki
# Expected: error about missing query
```

## Docker-Based Integration Tests

For CI or isolated testing:

```bash
# Loki
docker run -d --name loki -p 3100:3100 grafana/loki:2.9.0
export LOKI_ADDR="http://localhost:3100"
bash scripts/log-dive.sh labels --backend loki

# Elasticsearch
docker run -d --name es -p 9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" elasticsearch:8.12.0
export ELASTICSEARCH_URL="http://localhost:9200"
bash scripts/log-dive.sh indices --backend elasticsearch

# LocalStack for CloudWatch
docker run -d --name localstack -p 4566:4566 localstack/localstack
export AWS_ENDPOINT_URL="http://localhost:4566"
export AWS_REGION="us-east-1"
export AWS_ACCESS_KEY_ID="test"
export AWS_SECRET_ACCESS_KEY="test"
bash scripts/log-dive.sh indices --backend cloudwatch
```

## Validation Checklist

- [ ] `backends` command works with zero backends configured
- [ ] `backends` command detects each backend independently
- [ ] `search` rejects invalid URL schemes
- [ ] `search` respects `--limit` flag
- [ ] `search` returns valid JSON output
- [ ] `indices`/`labels` work for each backend
- [ ] Error messages are specific (not generic "something went wrong")
- [ ] Scripts exit non-zero on errors
- [ ] No log data written to disk (check with `strace` or `fs_usage`)
- [ ] `set -euo pipefail` is present in all scripts

---

*Powered by Anvil AI 🤿*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "log-dive",
  "displayName": "log-dive",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771717045486,
    "commit": "https://github.com/openclaw/skills/commit/e5d6345ca159223c35a0921aedd933d678a7a021"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1771315029959,
      "commit": "https://github.com/openclaw/skills/commit/d3f66beb9c4e1ba8fc79640470d9bdefed30e516"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1771231724718,
      "commit": "https://github.com/openclaw/skills/commit/621af005ca05a8944cca2510610455d6583c34a5"
    }
  ]
}
```

### scripts/log-dive-cw.sh

```shell
#!/usr/bin/env bash
# log-dive CloudWatch Logs backend — queries via AWS CLI
# Read-only. Never modifies or deletes logs.
#
# Powered by Anvil AI 🤿
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ─── Validation ─────────────────────────────────────────────────────────────
validate_cw() {
  if ! command -v aws &>/dev/null; then
    jq -n '{
      "error": "AWS CLI (aws) is required but not found.",
      "install": "https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html",
      "backend": "cloudwatch",
      "exit_code": 1
    }'
    exit 1
  fi

  if [[ -z "${AWS_REGION:-}" ]]; then
    jq -n '{"error":"AWS_REGION is not set. Export it: export AWS_REGION=us-east-1","backend":"cloudwatch","exit_code":1}'
    exit 1
  fi

  if [[ -z "${AWS_PROFILE:-}" ]] && [[ -z "${AWS_ACCESS_KEY_ID:-}" ]]; then
    jq -n '{"error":"No AWS credentials configured. Set AWS_PROFILE or AWS_ACCESS_KEY_ID/AWS_SECRET_ACCESS_KEY","backend":"cloudwatch","exit_code":1}'
    exit 1
  fi

  if [[ -n "${AWS_ENDPOINT_URL:-}" ]] && [[ ! "${AWS_ENDPOINT_URL}" =~ ^https?:// ]]; then
    jq -n --arg url "${AWS_ENDPOINT_URL}" \
      '{"error":"AWS_ENDPOINT_URL must use http:// or https:// scheme","got":$url,"backend":"cloudwatch","exit_code":1}'
    exit 1
  fi
}

# ─── Helper: AWS CLI with common flags ──────────────────────────────────────
aws_logs() {
  local args=("logs" "$@" --output json)

  if [[ -n "${AWS_ENDPOINT_URL:-}" ]]; then
    args+=(--endpoint-url "$AWS_ENDPOINT_URL")
  fi

  aws "${args[@]}" 2>&1
}

# ─── Helper: duration to epoch milliseconds ────────────────────────────────
duration_to_epoch_ms() {
  local dur="${1:-1h}"
  local num="${dur%[smhd]}"
  local unit="${dur##*[0-9]}"
  local seconds
  case "$unit" in
    s) seconds="$num" ;;
    m) seconds=$((num * 60)) ;;
    h) seconds=$((num * 3600)) ;;
    d) seconds=$((num * 86400)) ;;
    *) seconds=3600 ;;
  esac
  local now
  now=$(date +%s)
  echo "$(( (now - seconds) * 1000 ))"
}

now_epoch_ms() {
  echo "$(( $(date +%s) * 1000 ))"
}

# ─── Search (filter-log-events) ────────────────────────────────────────────
search() {
  validate_cw

  local query=""
  local since="1h"
  local limit="200"
  local log_group=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --query)     query="$2"; shift 2 ;;
      --since)     since="$2"; shift 2 ;;
      --limit)     limit="$2"; shift 2 ;;
      --log-group) log_group="$2"; shift 2 ;;
      *)           shift ;;
    esac
  done

  if [[ -z "$query" ]]; then
    jq -n '{"error":"--query is required for search","backend":"cloudwatch","exit_code":1}'
    exit 1
  fi

  if [[ -z "$log_group" ]]; then
    jq -n '{"error":"--log-group is required for CloudWatch search. Use the indices command to list available log groups.","backend":"cloudwatch","exit_code":1}'
    exit 1
  fi

  local start_time
  start_time=$(duration_to_epoch_ms "$since")
  local end_time
  end_time=$(now_epoch_ms)

  # Cap limit at 10000 (AWS maximum)
  if [[ "$limit" -gt 10000 ]]; then
    limit=10000
  fi

  local response
  response=$(aws_logs filter-log-events \
    --log-group-name "$log_group" \
    --filter-pattern "$query" \
    --start-time "$start_time" \
    --end-time "$end_time" \
    --limit "$limit" \
    --interleaved 2>&1) || true

  # Check for errors
  if echo "$response" | jq empty 2>/dev/null; then
    # Parse and transform
    echo "$response" | jq --arg query "$query" --arg log_group "$log_group" '{
      backend: "cloudwatch",
      query: $query,
      log_group: $log_group,
      count: (.events | length),
      entries: [
        .events[] | {
          timestamp: (.timestamp / 1000 | todate),
          timestamp_ms: .timestamp,
          log_stream: .logStreamName,
          event_id: .eventId,
          line: .message
        }
      ]
    }'
  else
    # Handle AWS CLI errors
    jq -n --arg err "$response" --arg log_group "$log_group" --arg query "$query" '{
      error: "CloudWatch filter-log-events failed",
      details: $err,
      log_group: $log_group,
      query: $query,
      backend: "cloudwatch",
      exit_code: 1
    }'
    exit 1
  fi
}

# ─── List log groups ───────────────────────────────────────────────────────
list_log_groups() {
  validate_cw

  local response
  response=$(aws_logs describe-log-groups --limit 50 2>&1) || true

  if echo "$response" | jq empty 2>/dev/null; then
    echo "$response" | jq '{
      backend: "cloudwatch",
      log_groups: [
        .logGroups[] | {
          name: .logGroupName,
          stored_bytes: .storedBytes,
          retention_days: .retentionInDays,
          created: (.creationTime / 1000 | todate)
        }
      ],
      count: (.logGroups | length)
    }'
  else
    jq -n --arg err "$response" \
      '{"error":"Failed to list CloudWatch log groups","details":$err,"backend":"cloudwatch","exit_code":1}'
    exit 1
  fi
}

# ─── List log streams for a group ───────────────────────────────────────────
list_log_streams() {
  validate_cw

  local log_group="${1:-}"

  if [[ -z "$log_group" ]]; then
    jq -n '{"error":"Log group name is required. Use: --log-group <name>","backend":"cloudwatch","exit_code":1}'
    exit 1
  fi

  local response
  response=$(aws_logs describe-log-streams \
    --log-group-name "$log_group" \
    --order-by LastEventTime \
    --descending \
    --limit 50 2>&1) || true

  if echo "$response" | jq empty 2>/dev/null; then
    echo "$response" | jq --arg log_group "$log_group" '{
      backend: "cloudwatch",
      log_group: $log_group,
      streams: [
        .logStreams[] | {
          name: .logStreamName,
          last_event: (.lastEventTimestamp / 1000 | todate),
          stored_bytes: .storedBytes
        }
      ],
      count: (.logStreams | length)
    }'
  else
    jq -n --arg err "$response" --arg lg "$log_group" \
      '{"error":"Failed to list log streams","details":$err,"log_group":$lg,"backend":"cloudwatch","exit_code":1}'
    exit 1
  fi
}

# ─── Tail (get-log-events, recent) ─────────────────────────────────────────
tail_logs() {
  validate_cw

  local log_group=""
  local limit="100"

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --log-group) log_group="$2"; shift 2 ;;
      --query)     shift 2 ;; # ignored for tail
      --limit)     limit="$2"; shift 2 ;;
      *)           shift ;;
    esac
  done

  if [[ -z "$log_group" ]]; then
    jq -n '{"error":"--log-group is required for CloudWatch tail","backend":"cloudwatch","exit_code":1}'
    exit 1
  fi

  # Cap limit
  if [[ "$limit" -gt 10000 ]]; then
    limit=10000
  fi

  local start_time
  start_time=$(duration_to_epoch_ms "5m")

  # Use filter-log-events with no filter to get recent events
  local response
  response=$(aws_logs filter-log-events \
    --log-group-name "$log_group" \
    --start-time "$start_time" \
    --limit "$limit" \
    --interleaved 2>&1) || true

  if echo "$response" | jq empty 2>/dev/null; then
    echo "$response" | jq --arg log_group "$log_group" '{
      backend: "cloudwatch",
      mode: "tail",
      log_group: $log_group,
      count: (.events | length),
      entries: [
        .events[] | {
          timestamp: (.timestamp / 1000 | todate),
          timestamp_ms: .timestamp,
          log_stream: .logStreamName,
          line: .message
        }
      ]
    }'
  else
    jq -n --arg err "$response" --arg lg "$log_group" \
      '{"error":"Failed to tail CloudWatch logs","details":$err,"log_group":$lg,"backend":"cloudwatch","exit_code":1}'
    exit 1
  fi
}

# ─── Main ───────────────────────────────────────────────────────────────────
main() {
  local command="${1:-search}"
  shift || true

  case "$command" in
    search)
      search "$@"
      ;;
    log-groups)
      list_log_groups
      ;;
    streams)
      local log_group=""
      while [[ $# -gt 0 ]]; do
        case "$1" in
          --log-group) log_group="$2"; shift 2 ;;
          *)           shift ;;
        esac
      done
      list_log_streams "$log_group"
      ;;
    tail)
      tail_logs "$@"
      ;;
    *)
      jq -n --arg cmd "$command" \
        '{"error":"Unknown CloudWatch command: \($cmd)","backend":"cloudwatch","exit_code":1}'
      exit 1
      ;;
  esac
}

main "$@"
```

### scripts/log-dive-es.sh

```shell
#!/usr/bin/env bash
# log-dive Elasticsearch/OpenSearch backend — queries via curl
# Read-only. Never modifies or deletes logs.
#
# Powered by Anvil AI 🤿
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ─── Validation ─────────────────────────────────────────────────────────────
validate_es() {
  if [[ -z "${ELASTICSEARCH_URL:-}" ]]; then
    jq -n '{"error":"ELASTICSEARCH_URL is not set. Export it: export ELASTICSEARCH_URL=https://es:9200","backend":"elasticsearch","exit_code":1}'
    exit 1
  fi

  # URL scheme validation
  if [[ ! "$ELASTICSEARCH_URL" =~ ^https?:// ]]; then
    jq -n --arg url "$ELASTICSEARCH_URL" \
      '{"error":"ELASTICSEARCH_URL must use http:// or https:// scheme","got":$url,"backend":"elasticsearch","exit_code":1}'
    exit 1
  fi

  if ! command -v curl &>/dev/null; then
    jq -n '{
      "error": "curl is required for Elasticsearch queries but not found.",
      "install": "apt install curl / brew install curl",
      "backend": "elasticsearch",
      "exit_code": 1
    }'
    exit 1
  fi
}

# ─── Helper: build curl auth headers ───────────────────────────────────────
es_curl() {
  local method="$1"
  local path="$2"
  local data="${3:-}"

  local curl_args=(-s -S --max-time 30 -X "$method")
  curl_args+=(-H "Content-Type: application/json")

  if [[ -n "${ELASTICSEARCH_TOKEN:-}" ]]; then
    # Support both "Basic xxx" and "Bearer xxx" and raw token (treated as Bearer)
    if [[ "$ELASTICSEARCH_TOKEN" =~ ^(Basic|Bearer)\ .+ ]]; then
      curl_args+=(-H "Authorization: ${ELASTICSEARCH_TOKEN}")
    else
      curl_args+=(-H "Authorization: Bearer ${ELASTICSEARCH_TOKEN}")
    fi
  fi

  local url="${ELASTICSEARCH_URL%/}${path}"

  if [[ -n "$data" ]]; then
    curl "${curl_args[@]}" -d "$data" "$url" 2>&1
  else
    curl "${curl_args[@]}" "$url" 2>&1
  fi
}

# ─── Build time-filtered query ──────────────────────────────────────────────
# Wraps user query with a time range filter
wrap_query_with_time() {
  local user_query="$1"
  local since="$2"
  local limit="$3"

  local es_since="now-${since}"

  # Try to parse user_query as JSON
  if echo "$user_query" | jq empty 2>/dev/null; then
    # User provided valid JSON — wrap it with time filter and size
    echo "$user_query" | jq \
      --arg since "$es_since" \
      --argjson limit "$limit" \
      '
      # Extract the query part
      .query as $user_q |
      {
        query: {
          bool: {
            must: (if $user_q.bool.must then $user_q.bool.must
                   elif $user_q.match then [$user_q]
                   elif $user_q.match_all then []
                   elif $user_q.bool then [$user_q]
                   else [$user_q] end),
            filter: [
              { range: { "@timestamp": { gte: $since, lte: "now" } } }
            ] + (if $user_q.bool.filter then $user_q.bool.filter else [] end)
          }
        },
        sort: [{"@timestamp": "desc"}],
        size: $limit
      }
      '
  else
    # User provided plain text — build a simple match query
    jq -n \
      --arg q "$user_query" \
      --arg since "$es_since" \
      --argjson limit "$limit" \
      '{
        query: {
          bool: {
            must: [
              { query_string: { query: $q } }
            ],
            filter: [
              { range: { "@timestamp": { gte: $since, lte: "now" } } }
            ]
          }
        },
        sort: [{"@timestamp": "desc"}],
        size: $limit
      }'
  fi
}

# ─── Search ─────────────────────────────────────────────────────────────────
search() {
  validate_es

  local query=""
  local since="1h"
  local limit="200"
  local index="_all"

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --query)  query="$2"; shift 2 ;;
      --since)  since="$2"; shift 2 ;;
      --limit)  limit="$2"; shift 2 ;;
      --index)  index="$2"; shift 2 ;;
      *)        shift ;;
    esac
  done

  if [[ -z "$query" ]]; then
    jq -n '{"error":"--query is required for search","backend":"elasticsearch","exit_code":1}'
    exit 1
  fi

  # Build the full query with time range
  local full_query
  full_query=$(wrap_query_with_time "$query" "$since" "$limit")

  local response
  response=$(es_curl POST "/${index}/_search" "$full_query")

  # Check for errors
  local has_error
  has_error=$(echo "$response" | jq -r 'if .error then "yes" else "no" end' 2>/dev/null || echo "parse_error")

  if [[ "$has_error" == "yes" ]]; then
    echo "$response" | jq --arg query "$query" --arg index "$index" '{
      error: "Elasticsearch query failed",
      details: .error,
      query: $query,
      index: $index,
      backend: "elasticsearch",
      exit_code: 1
    }'
    exit 1
  elif [[ "$has_error" == "parse_error" ]]; then
    jq -n --arg resp "$response" \
      '{"error":"Failed to parse Elasticsearch response","details":$resp,"backend":"elasticsearch","exit_code":1}'
    exit 1
  fi

  # Transform ES response into our standard format
  echo "$response" | jq --arg query "$query" --arg index "$index" '{
    backend: "elasticsearch",
    query: $query,
    index: $index,
    total: .hits.total.value // .hits.total // 0,
    count: (.hits.hits | length),
    took_ms: .timed_out // false | if . then "timed_out" else null end // .took,
    entries: [
      .hits.hits[] | {
        timestamp: ._source["@timestamp"] // ._source.timestamp // null,
        index: ._index,
        id: ._id,
        source: ._source
      }
    ]
  }'
}

# ─── List indices ───────────────────────────────────────────────────────────
list_indices() {
  validate_es

  local response
  response=$(es_curl GET "/_cat/indices?format=json&h=index,health,status,docs.count,store.size&s=index")

  # Check for error
  if echo "$response" | jq empty 2>/dev/null; then
    echo "$response" | jq '{
      backend: "elasticsearch",
      indices: [
        .[] | select(.index | startswith(".") | not) | {
          name: .index,
          health: .health,
          status: .status,
          doc_count: (."docs.count" // "0"),
          size: (."store.size" // "0b")
        }
      ],
      count: ([.[] | select(.index | startswith(".") | not)] | length)
    }'
  else
    jq -n --arg resp "$response" \
      '{"error":"Failed to list indices","details":$resp,"backend":"elasticsearch","exit_code":1}'
    exit 1
  fi
}

# ─── Cluster health ────────────────────────────────────────────────────────
cluster_health() {
  validate_es

  local response
  response=$(es_curl GET "/_cluster/health")

  echo "$response" | jq '{
    backend: "elasticsearch",
    cluster: {
      name: .cluster_name,
      status: .status,
      nodes: .number_of_nodes,
      shards: .active_shards,
      pending: .relocating_shards + .initializing_shards + .unassigned_shards
    }
  }'
}

# ─── Main ───────────────────────────────────────────────────────────────────
main() {
  local command="${1:-search}"
  shift || true

  case "$command" in
    search)
      search "$@"
      ;;
    indices)
      list_indices
      ;;
    health)
      cluster_health
      ;;
    *)
      jq -n --arg cmd "$command" \
        '{"error":"Unknown Elasticsearch command: \($cmd)","backend":"elasticsearch","exit_code":1}'
      exit 1
      ;;
  esac
}

main "$@"
```

### scripts/log-dive-loki.sh

```shell
#!/usr/bin/env bash
# log-dive Loki backend — queries via logcli or HTTP API (curl)
# Read-only. Never modifies or deletes logs.
#
# Powered by Anvil AI 🤿
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ─── Validation ─────────────────────────────────────────────────────────────
validate_loki() {
  if [[ -z "${LOKI_ADDR:-}" ]]; then
    jq -n '{"error":"LOKI_ADDR is not set. Export it: export LOKI_ADDR=http://loki:3100","backend":"loki","exit_code":1}'
    exit 1
  fi

  # URL scheme validation
  if [[ ! "$LOKI_ADDR" =~ ^https?:// ]]; then
    jq -n --arg url "$LOKI_ADDR" \
      '{"error":"LOKI_ADDR must use http:// or https:// scheme","got":$url,"backend":"loki","exit_code":1}'
    exit 1
  fi

  if ! command -v logcli &>/dev/null && ! command -v curl &>/dev/null; then
    jq -n '{
      "error": "Neither logcli nor curl found. Install one of them.",
      "install_logcli": "https://grafana.com/docs/loki/latest/tools/logcli/",
      "install_curl": "apt install curl / brew install curl",
      "backend": "loki",
      "exit_code": 1
    }'
    exit 1
  fi
}

# ─── Helper: build curl auth headers ───────────────────────────────────────
loki_curl_headers() {
  local headers=()
  if [[ -n "${LOKI_TOKEN:-}" ]]; then
    headers+=(-H "Authorization: Bearer ${LOKI_TOKEN}")
  fi
  if [[ -n "${LOKI_TENANT_ID:-}" ]]; then
    headers+=(-H "X-Scope-OrgID: ${LOKI_TENANT_ID}")
  fi
  echo "${headers[@]:-}"
}

# ─── Helper: duration to nanoseconds for Loki API ──────────────────────────
duration_to_ns() {
  local dur="${1:-1h}"
  local num="${dur%[smhd]}"
  local unit="${dur##*[0-9]}"
  local seconds
  case "$unit" in
    s) seconds="$num" ;;
    m) seconds=$((num * 60)) ;;
    h) seconds=$((num * 3600)) ;;
    d) seconds=$((num * 86400)) ;;
    *) seconds=3600 ;;
  esac
  local now
  now=$(date +%s)
  echo "$(( (now - seconds) * 1000000000 ))"
}

now_ns() {
  echo "$(( $(date +%s) * 1000000000 ))"
}

# ─── Search via logcli ──────────────────────────────────────────────────────
search_logcli() {
  local query="$1"
  local since="$2"
  local limit="$3"

  local logcli_args=(
    query
    "$query"
    --limit="$limit"
    --since="$since"
    --output=jsonl
    --quiet
  )

  if [[ -n "${LOKI_TENANT_ID:-}" ]]; then
    logcli_args+=(--org-id="$LOKI_TENANT_ID")
  fi

  local raw_output
  if raw_output=$(LOKI_ADDR="${LOKI_ADDR}" logcli "${logcli_args[@]}" 2>&1); then
    # Parse logcli JSONL output into a structured JSON response
    echo "$raw_output" | jq -s --arg query "$query" --arg backend "loki" --arg tool "logcli" '{
      backend: $backend,
      tool: $tool,
      query: $query,
      count: length,
      entries: [.[] | {
        timestamp: .labels.timestamp // .timestamp // .ts,
        labels: .labels,
        line: .line
      }]
    }'
  else
    jq -n --arg err "$raw_output" --arg query "$query" \
      '{"error":$err,"query":$query,"backend":"loki","tool":"logcli","exit_code":1}'
    exit 1
  fi
}

# ─── Search via HTTP API (curl) ─────────────────────────────────────────────
search_curl() {
  local query="$1"
  local since="$2"
  local limit="$3"

  local start_ns
  start_ns=$(duration_to_ns "$since")
  local end_ns
  end_ns=$(now_ns)

  local url
  url=$(jq -rn --arg addr "$LOKI_ADDR" --arg query "$query" --arg start "$start_ns" --arg end "$end_ns" --arg limit "$limit" \
    '"\($addr)/loki/api/v1/query_range?query=\($query | @uri)&start=\($start)&end=\($end)&limit=\($limit)"')

  local curl_args=(-s -S --max-time 30)

  if [[ -n "${LOKI_TOKEN:-}" ]]; then
    curl_args+=(-H "Authorization: Bearer ${LOKI_TOKEN}")
  fi
  if [[ -n "${LOKI_TENANT_ID:-}" ]]; then
    curl_args+=(-H "X-Scope-OrgID: ${LOKI_TENANT_ID}")
  fi

  local response
  if response=$(curl "${curl_args[@]}" "$url" 2>&1); then
    # Check for API error
    local status
    status=$(echo "$response" | jq -r '.status // "success"' 2>/dev/null || echo "parse_error")

    if [[ "$status" == "success" ]]; then
      # Transform Loki API response into our standard format
      echo "$response" | jq --arg query "$query" --arg backend "loki" --arg tool "curl" '{
        backend: $backend,
        tool: $tool,
        query: $query,
        status: .status,
        count: ([.data.result[]?.values[]?] | length),
        entries: [
          .data.result[] | .stream as $labels |
          .values[] | {
            timestamp: .[0],
            labels: $labels,
            line: .[1]
          }
        ] | sort_by(.timestamp) | reverse
      }'
    else
      jq -n --arg err "$response" --arg query "$query" \
        '{"error":"Loki API error","details":$err,"query":$query,"backend":"loki","tool":"curl","exit_code":1}'
      exit 1
    fi
  else
    jq -n --arg err "$response" --arg addr "$LOKI_ADDR" \
      '{"error":"Failed to connect to Loki","details":$err,"address":$addr,"backend":"loki","exit_code":1}'
    exit 1
  fi
}

# ─── Labels ─────────────────────────────────────────────────────────────────
list_labels() {
  validate_loki

  local label="${1:-}"

  if command -v logcli &>/dev/null; then
    if [[ -n "$label" ]]; then
      local raw
      raw=$(LOKI_ADDR="${LOKI_ADDR}" logcli labels "$label" --quiet 2>&1) || true
      echo "$raw" | jq -Rs --arg label "$label" '{
        backend: "loki",
        label: $label,
        values: (split("\n") | map(select(length > 0)))
      }'
    else
      local raw
      raw=$(LOKI_ADDR="${LOKI_ADDR}" logcli labels --quiet 2>&1) || true
      echo "$raw" | jq -Rs '{
        backend: "loki",
        labels: (split("\n") | map(select(length > 0)))
      }'
    fi
  else
    # Fallback to HTTP API
    local curl_args=(-s -S --max-time 15)
    if [[ -n "${LOKI_TOKEN:-}" ]]; then
      curl_args+=(-H "Authorization: Bearer ${LOKI_TOKEN}")
    fi
    if [[ -n "${LOKI_TENANT_ID:-}" ]]; then
      curl_args+=(-H "X-Scope-OrgID: ${LOKI_TENANT_ID}")
    fi

    if [[ -n "$label" ]]; then
      local response
      response=$(curl "${curl_args[@]}" "${LOKI_ADDR}/loki/api/v1/label/${label}/values" 2>&1) || true
      echo "$response" | jq --arg label "$label" '{
        backend: "loki",
        label: $label,
        values: .data
      }'
    else
      local response
      response=$(curl "${curl_args[@]}" "${LOKI_ADDR}/loki/api/v1/labels" 2>&1) || true
      echo "$response" | jq '{
        backend: "loki",
        labels: .data
      }'
    fi
  fi
}

# ─── Tail ───────────────────────────────────────────────────────────────────
tail_logs() {
  validate_loki

  local query=""
  local limit="100"

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --query)  query="$2"; shift 2 ;;
      --limit)  limit="$2"; shift 2 ;;
      *)        shift ;;
    esac
  done

  if [[ -z "$query" ]]; then
    jq -n '{"error":"--query is required for tail","backend":"loki","exit_code":1}'
    exit 1
  fi

  if command -v logcli &>/dev/null; then
    local logcli_args=(
      query
      "$query"
      --tail
      --limit="$limit"
      --output=jsonl
      --quiet
    )
    if [[ -n "${LOKI_TENANT_ID:-}" ]]; then
      logcli_args+=(--org-id="$LOKI_TENANT_ID")
    fi

    # Run tail with timeout (default 30s)
    LOKI_ADDR="$LOKI_ADDR" timeout 30 logcli "${logcli_args[@]}" 2>&1 | \
      head -n "$limit" | \
      jq -s --arg query "$query" '{
        backend: "loki",
        mode: "tail",
        query: $query,
        count: length,
        entries: [.[] | {timestamp: .timestamp, labels: .labels, line: .line}]
      }'
  else
    # WebSocket tail via curl is complex; fallback to polling recent
    echo '{"warning":"logcli not available for tail mode. Falling back to recent query.","backend":"loki"}' >&2
    search_curl "$query" "5m" "$limit"
  fi
}

# ─── Main ───────────────────────────────────────────────────────────────────
main() {
  local command="${1:-search}"
  shift || true

  # Parse args
  local query=""
  local since="1h"
  local limit="200"
  local label=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --query)    query="$2"; shift 2 ;;
      --since)    since="$2"; shift 2 ;;
      --limit)    limit="$2"; shift 2 ;;
      --label)    label="$2"; shift 2 ;;
      *)          shift ;;
    esac
  done

  case "$command" in
    search)
      validate_loki

      if [[ -z "$query" ]]; then
        jq -n '{"error":"--query is required for search","backend":"loki","exit_code":1}'
        exit 1
      fi

      # Prefer logcli if available
      if command -v logcli &>/dev/null; then
        search_logcli "$query" "$since" "$limit"
      else
        search_curl "$query" "$since" "$limit"
      fi
      ;;

    labels)
      list_labels "$label"
      ;;

    tail)
      tail_logs --query "$query" --limit "$limit"
      ;;

    *)
      jq -n --arg cmd "$command" \
        '{"error":"Unknown Loki command: \($cmd)","backend":"loki","exit_code":1}'
      exit 1
      ;;
  esac
}

main "$@"
```

### scripts/log-dive.sh

```shell
#!/usr/bin/env bash
# log-dive — Unified Log Search dispatcher
# Routes commands to the appropriate backend (Loki, Elasticsearch, CloudWatch)
# Read-only. Never modifies or deletes logs.
#
# Powered by Anvil AI 🤿
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="0.1.1"

# ─── Colors & formatting ───────────────────────────────────────────────────
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
BOLD='\033[1m'
NC='\033[0m' # No Color

# ─── Dependency checks ─────────────────────────────────────────────────────
check_jq() {
  if ! command -v jq &>/dev/null; then
    echo '{"error":"jq is required but not found. Install: apt install jq / brew install jq","exit_code":1}' >&2
    exit 1
  fi
}

# ─── URL validation ────────────────────────────────────────────────────────
validate_url() {
  local url="$1"
  local name="$2"
  if [[ ! "$url" =~ ^https?:// ]]; then
    jq -n --arg name "$name" --arg url "$url" \
      '{"error":("\($name) URL must use http:// or https:// scheme, got: \($url)"),"exit_code":1}'
    exit 1
  fi
}

# ─── Backend detection ──────────────────────────────────────────────────────
detect_backends() {
  local loki_configured=false
  local loki_tool="none"
  local es_configured=false
  local cw_configured=false

  # Loki
  if [[ -n "${LOKI_ADDR:-}" ]]; then
    loki_configured=true
    if command -v logcli &>/dev/null; then
      loki_tool="logcli"
    elif command -v curl &>/dev/null; then
      loki_tool="curl"
    else
      loki_tool="missing"
    fi
  fi

  # Elasticsearch
  if [[ -n "${ELASTICSEARCH_URL:-}" ]]; then
    es_configured=true
  fi

  # CloudWatch
  if [[ -n "${AWS_REGION:-}" ]] && { [[ -n "${AWS_PROFILE:-}" ]] || [[ -n "${AWS_ACCESS_KEY_ID:-}" ]]; }; then
    cw_configured=true
  fi

  jq -n \
    --argjson loki_configured "$loki_configured" \
    --arg loki_addr "${LOKI_ADDR:-}" \
    --arg loki_tool "$loki_tool" \
    --argjson es_configured "$es_configured" \
    --arg es_url "${ELASTICSEARCH_URL:-}" \
    --argjson cw_configured "$cw_configured" \
    --arg aws_region "${AWS_REGION:-}" \
    --arg aws_profile "${AWS_PROFILE:-}" \
    '{
      backends: {
        loki: {
          configured: $loki_configured,
          address: $loki_addr,
          tool: $loki_tool
        },
        elasticsearch: {
          configured: $es_configured,
          url: $es_url
        },
        cloudwatch: {
          configured: $cw_configured,
          region: $aws_region,
          profile: $aws_profile
        }
      },
      configured_count: ([$loki_configured, $es_configured, $cw_configured] | map(select(. == true)) | length)
    }'
}

# ─── Parse time duration to epoch ──────────────────────────────────────────
# Converts "30m", "1h", "2d" to epoch milliseconds (for CloudWatch) or date string
duration_to_seconds() {
  local dur="${1:-1h}"
  local num="${dur%[smhd]}"
  local unit="${dur##*[0-9]}"
  case "$unit" in
    s) echo "$num" ;;
    m) echo $((num * 60)) ;;
    h) echo $((num * 3600)) ;;
    d) echo $((num * 86400)) ;;
    *) echo 3600 ;;  # default 1h
  esac
}

since_to_epoch_ms() {
  local seconds
  seconds=$(duration_to_seconds "$1")
  local now
  now=$(date +%s)
  echo $(( (now - seconds) * 1000 ))
}

since_to_iso() {
  local seconds
  seconds=$(duration_to_seconds "$1")
  local target
  target=$(( $(date +%s) - seconds ))
  date -u -d "@$target" '+%Y-%m-%dT%H:%M:%SZ' 2>/dev/null || \
    date -u -r "$target" '+%Y-%m-%dT%H:%M:%SZ' 2>/dev/null || \
    echo "now-$1"
}

since_to_es_range() {
  local dur="${1:-1h}"
  echo "now-${dur}"
}

# ─── Route search to backend ───────────────────────────────────────────────
route_search() {
  local backend="${1:-}"
  shift
  case "$backend" in
    loki)
      bash "$SCRIPT_DIR/log-dive-loki.sh" search "$@"
      ;;
    elasticsearch|es)
      bash "$SCRIPT_DIR/log-dive-es.sh" search "$@"
      ;;
    cloudwatch|cw)
      bash "$SCRIPT_DIR/log-dive-cw.sh" search "$@"
      ;;
    *)
      jq -n --arg backend "$backend" \
        '{"error":"Unknown backend: \($backend). Valid: loki, elasticsearch, cloudwatch","exit_code":1}'
      exit 1
      ;;
  esac
}

# ─── Route indices/labels to backend ───────────────────────────────────────
route_indices() {
  local backend="${1:-}"
  shift
  case "$backend" in
    loki)
      bash "$SCRIPT_DIR/log-dive-loki.sh" labels "$@"
      ;;
    elasticsearch|es)
      bash "$SCRIPT_DIR/log-dive-es.sh" indices "$@"
      ;;
    cloudwatch|cw)
      bash "$SCRIPT_DIR/log-dive-cw.sh" log-groups "$@"
      ;;
    *)
      jq -n --arg backend "$backend" \
        '{"error":"Unknown backend: \($backend). Valid: loki, elasticsearch, cloudwatch","exit_code":1}'
      exit 1
      ;;
  esac
}

# ─── Route tail to backend ─────────────────────────────────────────────────
route_tail() {
  local backend="${1:-}"
  shift
  case "$backend" in
    loki)
      bash "$SCRIPT_DIR/log-dive-loki.sh" tail "$@"
      ;;
    cloudwatch|cw)
      bash "$SCRIPT_DIR/log-dive-cw.sh" tail "$@"
      ;;
    elasticsearch|es)
      jq -n '{"error":"Elasticsearch does not support live tailing. Use search with a short time range instead.","exit_code":1}'
      exit 1
      ;;
    *)
      jq -n --arg backend "$backend" \
        '{"error":"Unknown backend: \($backend). Valid: loki, cloudwatch (ES does not support tail)","exit_code":1}'
      exit 1
      ;;
  esac
}

# ─── Auto-detect and search all backends ───────────────────────────────────
search_all() {
  local results=()
  local found=false

  if [[ -n "${LOKI_ADDR:-}" ]]; then
    found=true
    echo '{"_meta":"searching loki..."}' >&2
    bash "$SCRIPT_DIR/log-dive-loki.sh" search "$@" || true
  fi

  if [[ -n "${ELASTICSEARCH_URL:-}" ]]; then
    found=true
    echo '{"_meta":"searching elasticsearch..."}' >&2
    bash "$SCRIPT_DIR/log-dive-es.sh" search "$@" || true
  fi

  if [[ -n "${AWS_REGION:-}" ]] && { [[ -n "${AWS_PROFILE:-}" ]] || [[ -n "${AWS_ACCESS_KEY_ID:-}" ]]; }; then
    found=true
    echo '{"_meta":"searching cloudwatch..."}' >&2
    bash "$SCRIPT_DIR/log-dive-cw.sh" search "$@" || true
  fi

  if [[ "$found" == "false" ]]; then
    jq -n '{
      "error": "No backends configured. Set environment variables for at least one backend.",
      "help": {
        "loki": "export LOKI_ADDR=http://loki:3100",
        "elasticsearch": "export ELASTICSEARCH_URL=https://es:9200",
        "cloudwatch": "export AWS_REGION=us-east-1 AWS_PROFILE=myprofile"
      },
      "exit_code": 1
    }'
    exit 1
  fi
}

# ─── Usage ──────────────────────────────────────────────────────────────────
usage() {
  cat <<EOF
log-dive v${VERSION} — Unified Log Search 🤿

Usage:
  log-dive.sh <command> [options]

Commands:
  backends                           Show configured backends and status
  search  [--backend <b>] [opts]     Search logs
  indices [--backend <b>]            List indices / log groups
  labels  [--backend <b>] [--label]  List labels (Loki) or log groups (CW)
  tail    [--backend <b>] [opts]     Tail live logs (Loki, CloudWatch)

Search options:
  --backend <name>     loki | elasticsearch | cloudwatch (auto-detect if omitted)
  --query <query>      Backend-specific query string (required)
  --since <duration>   Time range: 30m, 1h, 2d (default: 1h)
  --limit <n>          Max results (default: 200)
  --index <pattern>    Elasticsearch index pattern (e.g., app-logs-*)
  --log-group <name>   CloudWatch log group name
  --label <name>       Loki label name (for labels command)

Examples:
  log-dive.sh backends
  log-dive.sh search --backend loki --query '{app="api"} |= "error"' --since 30m
  log-dive.sh search --backend elasticsearch --query '{"query":{"match":{"message":"timeout"}}}' --index 'logs-*'
  log-dive.sh search --backend cloudwatch --query '"ERROR"' --log-group /ecs/myapp
  log-dive.sh labels --backend loki
  log-dive.sh indices --backend elasticsearch
  log-dive.sh tail --backend loki --query '{app="api"}'

Powered by Anvil AI 🤿
EOF
}

# ─── Main ───────────────────────────────────────────────────────────────────
main() {
  check_jq

  if [[ $# -eq 0 ]]; then
    usage
    exit 0
  fi

  local command="$1"
  shift

  # Parse common flags
  local backend=""
  local query=""
  local since="1h"
  local limit="200"
  local index=""
  local log_group=""
  local label=""
  local args=()

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --backend)  backend="$2"; shift 2 ;;
      --query)    query="$2"; shift 2 ;;
      --since)    since="$2"; shift 2 ;;
      --limit)    limit="$2"; shift 2 ;;
      --index)    index="$2"; shift 2 ;;
      --log-group) log_group="$2"; shift 2 ;;
      --label)    label="$2"; shift 2 ;;
      --help|-h)  usage; exit 0 ;;
      *)          args+=("$1"); shift ;;
    esac
  done

  case "$command" in
    backends)
      detect_backends
      ;;

    search)
      if [[ -z "$query" ]]; then
        jq -n '{"error":"--query is required for search","exit_code":1}'
        exit 1
      fi

      local search_args=()
      search_args+=(--query "$query")
      search_args+=(--since "$since")
      search_args+=(--limit "$limit")
      [[ -n "$index" ]] && search_args+=(--index "$index")
      [[ -n "$log_group" ]] && search_args+=(--log-group "$log_group")

      if [[ -n "$backend" ]]; then
        route_search "$backend" "${search_args[@]}"
      else
        search_all "${search_args[@]}"
      fi
      ;;

    indices|labels)
      if [[ -n "$backend" ]]; then
        local idx_args=()
        [[ -n "$label" ]] && idx_args+=(--label "$label")
        route_indices "$backend" "${idx_args[@]}"
      else
        # Auto-detect: show all available
        if [[ -n "${LOKI_ADDR:-}" ]]; then
          echo '--- Loki Labels ---' >&2
          bash "$SCRIPT_DIR/log-dive-loki.sh" labels ${label:+--label "$label"} || true
        fi
        if [[ -n "${ELASTICSEARCH_URL:-}" ]]; then
          echo '--- Elasticsearch Indices ---' >&2
          bash "$SCRIPT_DIR/log-dive-es.sh" indices || true
        fi
        if [[ -n "${AWS_REGION:-}" ]] && { [[ -n "${AWS_PROFILE:-}" ]] || [[ -n "${AWS_ACCESS_KEY_ID:-}" ]]; }; then
          echo '--- CloudWatch Log Groups ---' >&2
          bash "$SCRIPT_DIR/log-dive-cw.sh" log-groups || true
        fi
      fi
      ;;

    tail)
      if [[ -z "$backend" ]]; then
        # Auto-detect: prefer loki, then cloudwatch
        if [[ -n "${LOKI_ADDR:-}" ]]; then
          backend="loki"
        elif [[ -n "${AWS_REGION:-}" ]]; then
          backend="cloudwatch"
        else
          jq -n '{"error":"No tail-capable backend configured. Set LOKI_ADDR or AWS_REGION.","exit_code":1}'
          exit 1
        fi
      fi

      local tail_args=()
      [[ -n "$query" ]] && tail_args+=(--query "$query")
      [[ -n "$log_group" ]] && tail_args+=(--log-group "$log_group")
      tail_args+=(--limit "$limit")
      route_tail "$backend" "${tail_args[@]}"
      ;;

    help|--help|-h)
      usage
      ;;

    version|--version|-v)
      echo "log-dive v${VERSION}"
      ;;

    *)
      jq -n --arg cmd "$command" \
        '{"error":"Unknown command: \($cmd). Run with --help for usage.","exit_code":1}'
      exit 1
      ;;
  esac
}

main "$@"
```

