---
name: hookaido
description: Operate Hookaido inbound/outbound webhook flows, queue triage, MCP workflows, and gRPC-pull workers. Use when tasks involve Hookaidofile authoring, `hookaido` CLI commands (`run`, `config fmt`, `config validate`, `mcp serve`), pull operations (`dequeue`/`ack`/`nack`/`extend`) over HTTP or gRPC, Admin API backlog/DLQ handling, or production hardening for webhook/webhooks ingress and delivery.
metadata: {"openclaw":{"homepage":"https://github.com/nuetzliches/hookaido","requires":{"bins":["hookaido"]},"install":[{"id":"download-darwin-amd64","kind":"download","os":["darwin"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v1.5.0/hookaido_v1.5.0_darwin_amd64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v1.5.0 (macOS amd64)"},{"id":"download-darwin-arm64","kind":"download","os":["darwin"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v1.5.0/hookaido_v1.5.0_darwin_arm64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v1.5.0 (macOS arm64)"},{"id":"download-linux-amd64","kind":"download","os":["linux"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v1.5.0/hookaido_v1.5.0_linux_amd64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v1.5.0 (Linux amd64)"},{"id":"download-linux-arm64","kind":"download","os":["linux"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v1.5.0/hookaido_v1.5.0_linux_arm64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v1.5.0 (Linux arm64)"},{"id":"download-windows-amd64","kind":"download","os":["win32"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v1.5.0/hookaido_v1.5.0_windows_amd64.zip","archive":"zip","extract":true,"targetDir":"~/.openclaw/tools/hookaido","bins":["hookaido"],"label":"Download hookaido v1.5.0 (Windows amd64)"},{"id":"download-windows-arm64","kind":"download","os":["win32"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v1.5.0/hookaido_v1.5.0_windows_arm64.zip","archive":"zip","extract":true,"targetDir":"~/.openclaw/tools/hookaido","bins":["hookaido"],"label":"Download hookaido v1.5.0 (Windows arm64)"}]}}
---

# Hookaido

## Overview

Implement and troubleshoot Hookaido with a config-first workflow: edit `Hookaidofile`, validate, run, exercise ingress/pull flows, then diagnose queue health and DLQ behavior.
Use conservative, reversible changes and validate before runtime operations.

## Workflow

1. Confirm target topology: inbound+pull (HTTP or gRPC), push outbound, or internal queue.
2. Choose runtime mode and ensure `hookaido` exists where tools execute.
   - Host-binary mode: use the install action from `metadata.openclaw.install`.
   - Host fallback: run `bash {baseDir}/scripts/install_hookaido.sh` (pinned `v1.5.0`, SHA256-verified).
   - Docker-sandbox mode: use a sandbox image that already includes `hookaido` (preferred), or install inside sandbox via `agents.defaults.sandbox.docker.setupCommand`.
   - Keep host install actions available as fallback and to satisfy `metadata.openclaw.requires.bins`.
3. Inspect and update `Hookaidofile` minimally.
4. Run format and validation before starting or reloading:
   - `hookaido config fmt --config ./Hookaidofile`
   - `hookaido config validate --config ./Hookaidofile`
5. Start runtime and verify health:
   - `hookaido run --config ./Hookaidofile --db ./.data/hookaido.db`
   - `curl http://127.0.0.1:2019/healthz?details=1`
6. Validate end-to-end behavior:
   - ingress request accepted and queued
   - consumer `dequeue`/`ack`/`nack`/`extend` path works (HTTP pull, plus gRPC pull when enabled)
7. For incidents, inspect backlog and DLQ first, then mutate.

## Task Playbooks

### Configure Ingress and Pull Consumption

1. Define a route with explicit auth and pull path (HTTP pull, optional gRPC pull worker listener).
2. Keep secrets in env/file refs, never inline.
3. Verify route and global pull auth are consistent.
4. Test with a real webhook payload and a dequeue/ack cycle.

Prefer this baseline:

```hcl
ingress {
  listen :8080
}

pull_api {
  listen :9443
  grpc_listen :9943 # optional gRPC pull-worker listener
  auth token env:HOOKAIDO_PULL_TOKEN
}

/webhooks/github {
  auth hmac env:HOOKAIDO_INGRESS_SECRET
  pull { path /pull/github }
}
```

### Configure Push Delivery

1. Use push delivery only when inbound connectivity to the service is acceptable.
2. Set timeout and retry policy explicitly.
3. Validate downstream idempotency since delivery is at-least-once.

```hcl
/webhooks/stripe {
  auth hmac env:STRIPE_SIGNING_SECRET
  deliver "https://billing.internal/stripe" {
    retry exponential max 8 base 2s cap 2m jitter 0.2
    timeout 10s
  }
}
```

### Operate Queue and DLQ

1. Start with health details and backlog endpoints.
2. Inspect DLQ before requeue or delete.
3. If requeueing many items, explain expected impact and rollback path.
4. Require clear operator reason strings for mutating admin calls.

Use:

- `GET /healthz?details=1`
- `GET /backlog/trends`
- `GET /dlq`
- `POST /dlq/requeue`
- `POST /dlq/delete`

### Use MCP Mode for AI Operations

1. Default to `--role read` for diagnostics.
2. Enable mutations only with explicit operator intent:
   - `--enable-mutations --role operate --principal <identity>`
3. Enable runtime control only for admin workflows:
   - `--enable-runtime-control --role admin --pid-file <path>`
4. Include `reason` for mutation calls and keep it specific.

## Validation Checklist

- `hookaido config validate` returns success before runtime start/reload.
- Health endpoint is reachable and reports expected queue/backend state.
- Pull consumer can `dequeue`, `ack`, `nack`, and `extend` with valid token (HTTP and optional gRPC transport).
- For push mode, retry/timeout behavior is explicitly configured.
- Any DLQ mutation is scoped, justified, and logged.

## Safety Rules

- Do not disable auth to "make tests pass."
- Do not suggest direct mutations before read-only diagnostics.
- Treat queue operations as at-least-once; require idempotent handlers.
- Keep secrets in `env:` or `file:` refs.

## References

- Read `references/operations.md` for command snippets and API payload templates.

## [Additional Markdown]

### references/operations.md

# Hookaido Operations Reference

Use this file for concrete command syntax and request payloads.

## Install Hookaido

OpenClaw supports two runtime variants.

### Variant A: Host Binary (Gateway/Host)

- Use one of the skill installer actions from `metadata.openclaw.install` (platform + architecture specific download).
- Choose the artifact that matches your host architecture (`amd64` or `arm64`).
- The OpenClaw download URLs are pinned to Hookaido `v1.5.0`.
- macOS/Linux installers extract to `~/.local/bin` (with `stripComponents: 1`).
- Windows installers extract to `~/.openclaw/tools/hookaido`.

Direct CLI fallback:

```bash
go install github.com/nuetzliches/hookaido/cmd/hookaido@v1.5.0
```

Release-binary fallback from this skill folder:

```bash
bash {baseDir}/scripts/install_hookaido.sh
```

The fallback installer is hardened:

- Defaults to pinned `v1.5.0` (no dynamic `latest` lookup).
- Verifies SHA256 of the downloaded release artifact before extraction/install.

Optional pins/overrides for the installer script:

```bash
# Default pinned install, custom location
HOOKAIDO_INSTALL_DIR="$HOME/bin" bash {baseDir}/scripts/install_hookaido.sh

# Non-default release requires explicit checksum
HOOKAIDO_VERSION=v1.4.1 \
HOOKAIDO_SHA256="<artifact-sha256>" \
bash {baseDir}/scripts/install_hookaido.sh
```

### Variant B: Docker Sandbox

- OpenClaw supports Docker sandbox mode via `sandboxing.enabled: true` and `sandboxing.type: docker`.
- Preferred: provide a custom sandbox image with `hookaido` preinstalled, and pin the image by immutable digest.
- Optional: use `agents.defaults.sandbox.docker.setupCommand` to install `hookaido` inside the container at startup.
- Keep `metadata.openclaw.install` as fallback and for `metadata.openclaw.requires.bins` checks on the host.

## Core CLI Commands

```bash
# Validate and format config
hookaido config fmt --config ./Hookaidofile
hookaido config validate --config ./Hookaidofile

# Start runtime
hookaido run --config ./Hookaidofile --db ./.data/hookaido.db

# Start runtime with live config watch
hookaido run --config ./Hookaidofile --db ./.data/hookaido.db --watch

# Start MCP server (read-only)
hookaido mcp serve --config ./Hookaidofile --db ./.data/hookaido.db --role read
```

## Minimal Pull-Mode Config

```hcl
ingress {
  listen :8080
}

pull_api {
  listen :9443
  auth token env:HOOKAIDO_PULL_TOKEN
}

/webhooks/github {
  auth hmac env:HOOKAIDO_INGRESS_SECRET
  pull { path /pull/github }
}
```

## Pull API Calls

Assume base URL `http://localhost:9443/pull/github` and token in `HOOKAIDO_PULL_TOKEN`.

```bash
# Dequeue
curl -sS -X POST "http://localhost:9443/pull/github/dequeue" \
  -H "Authorization: Bearer $HOOKAIDO_PULL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"batch":10,"lease_ttl":"30s","max_wait":"5s"}'

# Ack
curl -sS -X POST "http://localhost:9443/pull/github/ack" \
  -H "Authorization: Bearer $HOOKAIDO_PULL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"lease_id":"lease_xyz"}'

# Nack (requeue with delay)
curl -sS -X POST "http://localhost:9443/pull/github/nack" \
  -H "Authorization: Bearer $HOOKAIDO_PULL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"lease_id":"lease_xyz","delay":"5s","dead":false}'

# Extend lease
curl -sS -X POST "http://localhost:9443/pull/github/extend" \
  -H "Authorization: Bearer $HOOKAIDO_PULL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"lease_id":"lease_xyz","lease_ttl":"30s"}'
```

## Optional gRPC Pull-Worker Mode (`v1.4.0+`)

Enable gRPC pull-worker transport alongside HTTP pull:

```hcl
pull_api {
  listen :9443
  grpc_listen :9943
  auth token env:HOOKAIDO_PULL_TOKEN
}

/webhooks/github {
  pull { path /pull/github }
}
```

Use gRPC workers with the same lease semantics and operation parity as Pull HTTP:

- `Dequeue` -> `POST {endpoint}/dequeue`
- `Ack` -> `POST {endpoint}/ack`
- `Nack` -> `POST {endpoint}/nack`
- `Extend` -> `POST {endpoint}/extend`

Notes:

- Worker gRPC reuses pull token auth and pull endpoint routing.
- Keep `grpc_listen` on a dedicated internal listener; do not share ingress/pull/admin/metrics ports.
- Worker lease operations are intentionally outside MCP scope.

## Admin API Reads

```bash
# Health summary
curl -sS "http://127.0.0.1:2019/healthz"

# Detailed diagnostics
curl -sS "http://127.0.0.1:2019/healthz?details=1"

# Backlog trends
curl -sS "http://127.0.0.1:2019/backlog/trends?window=1h&step=5m"

# Dead-letter queue
curl -sS "http://127.0.0.1:2019/dlq?limit=50"
```

## Admin API Mutations

Use `X-Hookaido-Audit-Reason` and keep reasons actionable.

```bash
# Requeue DLQ items
curl -sS -X POST "http://127.0.0.1:2019/dlq/requeue" \
  -H "Content-Type: application/json" \
  -H "X-Hookaido-Audit-Reason: retry-after-fix" \
  -d '{"ids":["evt_1","evt_2"]}'

# Delete DLQ items
curl -sS -X POST "http://127.0.0.1:2019/dlq/delete" \
  -H "Content-Type: application/json" \
  -H "X-Hookaido-Audit-Reason: remove-invalid-payloads" \
  -d '{"ids":["evt_3"]}'
```

## MCP Role Patterns

```bash
# Read-only diagnostics
hookaido mcp serve --config ./Hookaidofile --db ./.data/hookaido.db --role read

# Queue mutation workflows
hookaido mcp serve --config ./Hookaidofile --db ./.data/hookaido.db \
  --enable-mutations --role operate --principal ops@example.test

# Full admin control (includes runtime operations)
hookaido mcp serve --config ./Hookaidofile --db ./.data/hookaido.db \
  --enable-mutations --enable-runtime-control --role admin \
  --principal ops@example.test --pid-file ./hookaido.pid
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "7schmiede",
  "slug": "hookaido",
  "displayName": "Hookaido Operator",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1771117370248,
    "commit": "https://github.com/openclaw/skills/commit/8834d11f7adca4fe345c481bf86fccea1eae9344"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1771034282821,
      "commit": "https://github.com/openclaw/skills/commit/5c57fe93dbe63093d424fc6dd8980c319dfa5203"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771022873991,
      "commit": "https://github.com/openclaw/skills/commit/5773bd316c760a8465f228598f50d2e38a0b37ae"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Hookaido Operator"
  short_description: "Webhook/webhooks flows, queue ops, MCP, and gRPC-pull"
  default_prompt: "Use this skill for Hookaido inbound/outbound webhook flows, queue triage, MCP operations, and HTTP/gRPC pull workers."
```

### scripts/install_hookaido.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

repo="nuetzliches/hookaido"
default_tag="v1.5.0"

detect_os() {
  case "$(uname -s)" in
    Darwin) echo "darwin" ;;
    Linux) echo "linux" ;;
    MINGW* | MSYS* | CYGWIN*) echo "windows" ;;
    *)
      echo "Unsupported OS: $(uname -s)" >&2
      exit 1
      ;;
  esac
}

detect_arch() {
  case "$(uname -m)" in
    x86_64 | amd64) echo "amd64" ;;
    arm64 | aarch64) echo "arm64" ;;
    *)
      echo "Unsupported architecture: $(uname -m)" >&2
      exit 1
      ;;
  esac
}

resolve_tag() {
  if [[ -n "${HOOKAIDO_VERSION:-}" ]]; then
    echo "${HOOKAIDO_VERSION}"
    return
  fi
  echo "${default_tag}"
}

normalize_sha256() {
  local value
  value="$(printf '%s' "$1" | sed 's/^sha256://I' | tr -d '[:space:]')"

  if [[ ! "$value" =~ ^[[:xdigit:]]{64}$ ]]; then
    echo "Invalid SHA256 checksum: ${1}" >&2
    exit 1
  fi

  printf '%s' "$value" | tr '[:upper:]' '[:lower:]'
}

hash_file_sha256() {
  local file="$1"

  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$file" | awk '{print $1}'
    return
  fi

  if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$file" | awk '{print $1}'
    return
  fi

  if command -v openssl >/dev/null 2>&1; then
    openssl dgst -sha256 "$file" | awk '{print $2}'
    return
  fi

  echo "Missing dependency: sha256sum, shasum, or openssl is required." >&2
  exit 1
}

expected_sha_for_pinned_artifact() {
  case "$1" in
    "hookaido_v1.5.0_darwin_amd64.tar.gz") echo "d395b8c94614b9502fe7ada9be95739a28de10c0f2c90bc95f16ad439d21ed7e" ;;
    "hookaido_v1.5.0_darwin_arm64.tar.gz") echo "9f7fd12bc44a2b7d0eeec761fdf16b69e4607316942c12fbdb53a81295223f6a" ;;
    "hookaido_v1.5.0_linux_amd64.tar.gz") echo "16078431abfa04fd4253b2b19aae22eed0759a13be7bc886f6cc28341bb33c8d" ;;
    "hookaido_v1.5.0_linux_arm64.tar.gz") echo "719bf734dc6b8379801510f77858185d1c7fc8d73c2193550239ae7e30445266" ;;
    "hookaido_v1.5.0_windows_amd64.zip") echo "919ea7566bcee35647d3c23d687e1531977022f0dc66ae6635d6af98a7b342bc" ;;
    "hookaido_v1.5.0_windows_arm64.zip") echo "9cab5b740e21e43855ed52875d18716e78d736e9e42f1db5817dacfe07ea999b" ;;
    *)
      echo "No pinned checksum available for artifact: $1" >&2
      exit 1
      ;;
  esac
}

resolve_expected_sha() {
  local tag="$1"
  local artifact="$2"

  if [[ -n "${HOOKAIDO_SHA256:-}" ]]; then
    normalize_sha256 "${HOOKAIDO_SHA256}"
    return
  fi

  if [[ "$tag" == "$default_tag" ]]; then
    expected_sha_for_pinned_artifact "$artifact"
    return
  fi

  echo "No checksum available for ${artifact} (HOOKAIDO_VERSION=${tag})." >&2
  echo "Set HOOKAIDO_SHA256 to the expected checksum for this version." >&2
  exit 1
}

main() {
  local os arch tag ext artifact url tmpdir archive install_dir binary_name extracted_bin dest expected_sha actual_sha
  os="$(detect_os)"
  arch="$(detect_arch)"
  tag="$(resolve_tag)"

  if [[ "$os" == "windows" ]]; then
    ext="zip"
    binary_name="hookaido.exe"
  else
    ext="tar.gz"
    binary_name="hookaido"
  fi

  artifact="hookaido_${tag}_${os}_${arch}.${ext}"
  url="https://github.com/${repo}/releases/download/${tag}/${artifact}"
  expected_sha="$(resolve_expected_sha "$tag" "$artifact")"

  tmpdir="$(mktemp -d)"
  trap 'if [[ -n "${tmpdir:-}" ]]; then rm -rf "$tmpdir"; fi' EXIT
  archive="${tmpdir}/${artifact}"

  echo "Downloading ${url}"
  curl --proto '=https' --tlsv1.2 -fL "$url" -o "$archive"

  actual_sha="$(normalize_sha256 "$(hash_file_sha256 "$archive")")"
  if [[ "$actual_sha" != "$expected_sha" ]]; then
    echo "Checksum verification failed for ${artifact}." >&2
    echo "Expected: ${expected_sha}" >&2
    echo "Actual:   ${actual_sha}" >&2
    exit 1
  fi

  echo "Verified SHA256 for ${artifact}"

  if [[ "$ext" == "zip" ]]; then
    if ! command -v unzip >/dev/null 2>&1; then
      echo "Missing dependency: unzip" >&2
      exit 1
    fi
    unzip -q "$archive" -d "$tmpdir"
  else
    tar -xzf "$archive" -C "$tmpdir"
  fi

  extracted_bin="$(find "$tmpdir" -type f -name "$binary_name" | head -n 1 || true)"
  if [[ -z "$extracted_bin" ]]; then
    echo "Binary ${binary_name} not found in extracted archive." >&2
    exit 1
  fi

  if [[ "$os" == "windows" ]]; then
    install_dir="${HOOKAIDO_INSTALL_DIR:-$HOME/.openclaw/tools/hookaido}"
  else
    install_dir="${HOOKAIDO_INSTALL_DIR:-$HOME/.local/bin}"
  fi
  mkdir -p "$install_dir"
  dest="${install_dir}/${binary_name}"

  if command -v install >/dev/null 2>&1; then
    install -m 0755 "$extracted_bin" "$dest"
  else
    cp "$extracted_bin" "$dest"
    chmod +x "$dest"
  fi

  echo "Installed ${binary_name} to ${dest}"
  echo "Add to PATH if needed: export PATH=\"${install_dir}:\$PATH\""
}

main "$@"
```

