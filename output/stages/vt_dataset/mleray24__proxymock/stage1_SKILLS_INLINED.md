---
name: proxymock
description: Record, inspect, mock, replay, and generate API traffic using the proxymock CLI. Use when the user wants to capture HTTP/gRPC/database traffic, create mocks from real traffic or OpenAPI specs, replay traffic for testing, compare traffic snapshots, run mock servers, or manage proxymock RRPair files. Also use for load testing, regression testing, CI pipeline integration, or any task involving proxymock or Speedscale traffic replay.
metadata: {"openclaw":{"requires":{"binaries":["proxymock"]}}}
---

# proxymock

proxymock captures real API and database traffic via a transparent proxy, then uses it to create mocks and tests — no code changes required.

## Core Workflow

```
record → inspect → mock / replay
```

1. **Record** traffic with `proxymock record -- <app-command>`
2. **Inspect** captured RRPairs with `proxymock inspect`
3. **Mock** dependencies with `proxymock mock -- <app-command>`
4. **Replay** recorded tests with `proxymock replay --test-against <url>`

## Key Commands

### Record Traffic

```bash
# Record while running app as child process (recommended)
proxymock record -- go run .
proxymock record -- npm start

# Custom output dir
proxymock record --out my-recording -- python app.py

# Record database traffic via reverse proxy
proxymock record --map 65432=postgres://localhost:5432 -- ./my-app

# Record with custom app port
proxymock record --app-port 3000 -- ./my-app
```

Architecture: inbound proxy on `:4143` → app on `--app-port` (default 8080), outbound proxy on `:4140` captures egress.

### Mock Server

```bash
# Start mock server, launch app as child
proxymock mock -- go run .

# Source mocks from specific dir
proxymock mock --in ./my-recordings -- npm start

# Fast mode (no simulated latency)
proxymock mock --fast -- ./my-app

# Don't write observed traffic to disk
proxymock mock --no-out -- ./my-app

# Database mock via reverse proxy
proxymock mock --map 65432=localhost:5432 -- ./my-app
```

When mocking, app connects to external services through proxy on `:4140`. Matched requests return recorded responses; unmatched requests pass through to real backends.

### Replay / Load Test

```bash
# Replay recorded tests against app
proxymock replay --test-against http://localhost:8080

# Load test: 10 virtual users for 5 minutes
proxymock replay --test-against http://localhost:8080 --vus 10 --for 5m

# Run tests 3 times
proxymock replay --test-against http://localhost:8080 --times 3

# Fail on conditions (CI-friendly)
proxymock replay --test-against http://localhost:8080 \
  --fail-if "requests.failed!=0" \
  --fail-if "latency.p99>100"

# Multi-service routing
proxymock replay \
  --test-against auth=auth.example.com \
  --test-against frontend=http://localhost:8080 \
  --test-against http://localhost:9000
```

Validation metrics: `latency.{avg,p50,p90,p95,p99,max,min}`, `requests.{total,succeeded,failed,per-second,per-minute,response-pct,result-match-pct}`.

### Inspect (TUI)

```bash
proxymock inspect                    # Current directory
proxymock inspect --in ./my-recording
proxymock inspect --demo             # Demo data
```

Note: `inspect` launches a terminal UI — run with `pty=true` in exec.

### Generate Mocks from OpenAPI

```bash
proxymock generate api-spec.yaml
proxymock generate --out ./mocks --host api.staging.com api-spec.yaml
proxymock generate --tag-filter "users,orders" api-spec.yaml
proxymock generate --include-optional --examples-only api-spec.yaml
```

### File Utilities

```bash
# Compare RRPair files for differences
proxymock files compare --in recorded/ --in replayed/

# Convert between formats
proxymock files convert --in proxymock --out-format json

# Update mock signatures after editing RRPairs
proxymock files update-mocks --in ./my-mocks
```

### Cloud (Enterprise)

```bash
proxymock cloud push snapshot    # Push to Speedscale cloud
proxymock cloud pull snapshot    # Pull from cloud
```

### Import Traffic

```bash
# Import traffic from a snapshot file
proxymock import snapshot.json
proxymock import --in ./snapshots snapshot.tar.gz
```

### MCP Server

```bash
# Start Model Context Protocol (MCP) server for AI tool integration
proxymock mcp
```

### Other

```bash
proxymock send-one path/to/test.md http://localhost:8080   # Send single request
proxymock init --api-key <key>                              # Initialize config
proxymock certs                                             # Manage TLS certs
proxymock version                                           # Version info
proxymock completion bash                                   # Generate shell completions (bash/zsh/fish/powershell)
```

## RRPair Files

Traffic is stored as RRPair (request/response pair) markdown files under `proxymock/` directory. Each file contains:
- `### REQUEST (TEST) ###` or `### REQUEST (MOCK) ###` — the captured request
- `### RESPONSE ###` — the captured response
- `### SIGNATURE ###` — mock matching criteria (for mocks)

Files are human and LLM readable. Edit them directly to modify test data or mock responses, then run `proxymock files update-mocks` if you changed request details that affect the signature.

## Proxy Environment

When not using `-- <command>` child process mode, set proxy env vars manually:

```bash
# HTTP/HTTPS/gRPC
export http_proxy=http://localhost:4140
export https_proxy=http://localhost:4140
export grpc_proxy=http://$(hostname):4140

# Database (SOCKS)
export all_proxy=socks5h://localhost:4140
```

See [language reference](https://docs.speedscale.com/proxymock/getting-started/language-reference/) for language-specific setup.

## Reference

For signature matching, architecture details, and advanced usage: see `references/cli-reference.md`.

## [Additional Markdown]

### references/cli-reference.md

# proxymock CLI Reference

## Default Ports

| Port | Purpose |
|------|---------|
| 4143 | Inbound proxy (client → your app) |
| 4140 | Outbound proxy (your app → external services) |
| 8080 | Default app port (`--app-port`) |

## Record Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--app-port` | 8080 | Port your app listens on |
| `--app-host` | localhost | Host where your app runs |
| `--proxy-in-port` | 4143 | Inbound proxy listen port |
| `--proxy-out-port` | 4140 | Outbound proxy listen port |
| `--out` | `proxymock/recorded-<timestamp>` | Output directory |
| `--out-format` | markdown | Output format: `markdown` or `json` |
| `--map` | - | Reverse proxy mapping `<listen>=<backend>` |
| `--app-health-endpoint` | - | Wait for health check before starting |
| `--app-log-to` | - | Redirect app output to file |
| `--log-to` | - | Redirect proxymock output to file |
| `--svc-name` | my-app | Service name for cloud snapshots |
| `--timeout` | 12h | Command timeout |
| `--health-port` | - | Expose health check endpoint |

## Mock Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--in` | `.` | Directories to read mock files from |
| `--out` | `proxymock/results/mocked-<timestamp>` | Output for observed traffic |
| `--no-out` | false | Don't write observed traffic |
| `--fast` | false | Skip simulated latency |
| `--proxy-out-port` | 4140 | Outbound proxy port |
| `--map` | - | Reverse proxy mapping |
| `--timeout` | 12h | Command timeout |

## Replay Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--test-against` | - | Target address(es) for replay |
| `--in` | `.` | Directories to read test files from |
| `--out` | `proxymock/results/replayed-<timestamp>` | Output directory |
| `--no-out` | false | Don't write results |
| `--vus` | 1 | Virtual users (parallel) |
| `--for` | - | Duration (e.g., `5m`, `1h`) |
| `--times` | 1 | Number of replay iterations |
| `--fail-if` | - | Fail conditions (repeatable) |
| `--output` | json | Output format: `pretty`, `json`, `yaml`, `csv` |
| `--performance` | false | Performance mode (sample failures only) |
| `--rewrite-host` | false | Rewrite HTTP Host header |
| `--timeout` | 12h | Command timeout |

## Replay --fail-if Metrics

**Latency (ms):** `latency.avg`, `latency.min`, `latency.max`, `latency.p50`, `latency.p75`, `latency.p90`, `latency.p95`, `latency.p99`

**Requests:** `requests.total`, `requests.succeeded`, `requests.failed`, `requests.per-second`, `requests.per-minute`, `requests.response-pct`, `requests.result-match-pct`

**Operators:** `==`, `!=`, `<`, `<=`, `>`, `>=`

## Generate Flags

| Flag | Description |
|------|-------------|
| `--out` | Output directory |
| `--host` | Override host from spec |
| `--port` | Override port |
| `--tag-filter` | Comma-separated OpenAPI tags |
| `--include-paths` | Path patterns to include |
| `--exclude-paths` | Path patterns to exclude |
| `--include-optional` | Include optional schema properties |
| `--examples-only` | Only generate from endpoints with examples |

## Signature Matching

Mock signatures determine how requests match recorded responses. Format in RRPair markdown:

```
### SIGNATURE ###
http:host is my-host
http:method is GET
http:path is /api/users
```

Edit signatures to broaden/narrow matching. Run `proxymock files update-mocks` after editing request content to regenerate signatures.

## Reverse Proxy (--map)

For languages with poor proxy env var support, or for database traffic:

```bash
# Map local port to remote backend
--map 65432=postgres://localhost:5432
--map 13306=mysql://localhost:3306
--map 18080=http://localhost:8080
```

Your app connects to the mapped local port instead of the real backend.

## Global Flags

| Flag | Description |
|------|-------------|
| `--config` | Config file path (default `~/.speedscale/config.yaml`) |
| `--context` | Named context from config |
| `--exit-zero` | Always exit 0 |
| `-v` / `--verbose` | Verbose output (stack for more) |
| `--app-url` | Speedscale app URL |

### references/language-reference.md

# Language-Specific Proxy Configuration

For detailed language-specific setup instructions, consult:
https://docs.speedscale.com/proxymock/getting-started/language-reference/

## Common Patterns

### Go
Go respects `http_proxy`/`https_proxy` by default via `net/http`.

```bash
proxymock record -- go run main.go
```

### Node.js
Node does NOT respect proxy env vars by default. Use a proxy agent or wrap with proxymock:

```bash
proxymock record -- node app.js
```

### Python
`requests` library respects proxy env vars. `urllib3` and `aiohttp` may need explicit config.

```bash
proxymock record -- python app.py
```

### Java
Set JVM proxy properties or use proxymock wrapping:

```bash
proxymock record -- java -Dhttp.proxyHost=localhost -Dhttp.proxyPort=4140 -jar app.jar
```

### cURL Testing
```bash
curl -k -x http://localhost:4140 https://api.example.com/endpoint
```

The `-k` flag trusts proxymock's TLS cert. The `-x` flag routes through the proxy.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mleray24",
  "slug": "proxymock",
  "displayName": "proxymock",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771440357680,
    "commit": "https://github.com/openclaw/skills/commit/4034393ed688c04a460e691f45f0efc0db4dd574"
  },
  "history": []
}
```

### scripts/replay_and_report.sh

```shell
#!/usr/bin/env bash
# Replay traffic and produce a summary report.
# Usage: replay_and_report.sh <test-against-url> [--in dir] [--for duration] [--vus N] [--fail-if ...]
#
# Example:
#   ./replay_and_report.sh localhost:3000 --for 30s --vus 5 --fail-if "requests.failed!=0"

set -euo pipefail

TARGET="${1:?Usage: replay_and_report.sh <target-url> [proxymock replay flags...]}"
shift

LOG_FILE=$(mktemp /tmp/proxymock-replay-XXXXXX.log)

echo "▶ Replaying traffic against ${TARGET}..."
proxymock replay --test-against "$TARGET" --log-to "$LOG_FILE" "$@" 2>&1

EXIT_CODE=$?

echo ""
echo "═══════════════════════════════════════"
echo "  Replay complete (exit code: ${EXIT_CODE})"
echo "  Log file: ${LOG_FILE}"
echo "═══════════════════════════════════════"

exit $EXIT_CODE
```

