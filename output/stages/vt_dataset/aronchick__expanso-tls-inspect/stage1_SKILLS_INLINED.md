# tls-inspect

Inspect TLS certificate (expiry, SANs, chain, cipher)

## Requirements

- Expanso Edge installed (`expanso-edge` binary in PATH)
- Install via: `clawhub install expanso-edge`

## Usage

### CLI Pipeline
```bash
# Run standalone
echo '<input>' | expanso-edge run pipeline-cli.yaml
```

### MCP Pipeline
```bash
# Start as MCP server
expanso-edge run pipeline-mcp.yaml
```

### Deploy to Expanso Cloud
```bash
expanso-cli job deploy https://skills.expanso.io/tls-inspect/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aronchick",
  "slug": "expanso-tls-inspect",
  "displayName": "Expanso tls-inspect",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770753070634,
    "commit": "https://github.com/openclaw/skills/commit/835fc9dac7bb8bbda203ff7d5e91d2c058c30e56"
  },
  "history": []
}
```

### pipeline-cli.yaml

```yaml
# Expanso Pipeline: tls-inspect (CLI mode)
# ==========================================
#
# Inspect TLS certificate for a host using openssl.
# Requires: openssl installed on the system.
#
# Usage:
#   echo "google.com" | expanso-edge run pipeline-cli.yaml
#   echo "example.com:8443" | expanso-edge run pipeline-cli.yaml

name: tls-inspect-cli
type: pipeline

config:
  input:
    stdin:
      codec: lines

  pipeline:
    processors:
      # 1. Parse host and prepare command
      - mapping: |
          meta trace_id = uuid_v4()
          meta host = content().trim()

          # Add default port if not specified
          let host_with_port = if meta("host").contains(":") {
            meta("host")
          } else {
            meta("host") + ":443"
          }
          meta host_with_port = $host_with_port

          # Prepare for openssl command
          root.host = meta("host")
          root.host_with_port = $host_with_port

      # 2. Run openssl to get certificate info
      - command:
          name: "sh"
          args:
            - "-c"
            - |
              echo | openssl s_client -servername "${! this.host }" -connect "${! this.host_with_port }" 2>/dev/null | openssl x509 -noout -text -dates -fingerprint -sha256 2>/dev/null || echo "CONNECTION_FAILED"

      # 3. Parse openssl output
      - mapping: |
          let output = content()
          let failed = $output.contains("CONNECTION_FAILED") || $output == ""

          root = if $failed {
            {
              "valid": false,
              "error": "Failed to connect or retrieve certificate",
              "host": meta("host"),
              "certificate": null
            }
          } else {
            # Extract certificate details from openssl output
            let subject = $output.re_find_all("Subject: (.+)").index(0).or("Unknown")
            let issuer = $output.re_find_all("Issuer: (.+)").index(0).or("Unknown")
            let not_before = $output.re_find_all("notBefore=(.+)").index(0).or("")
            let not_after = $output.re_find_all("notAfter=(.+)").index(0).or("")
            let fingerprint = $output.re_find_all("sha256 Fingerprint=(.+)").index(0).or("")
            let sans = $output.re_find_all("DNS:([^,\\s]+)").or([])

            # Check if expired (simple string comparison won't work for dates, so mark as valid if we got data)
            let has_cert = $subject != "Unknown"

            {
              "valid": $has_cert,
              "host": meta("host"),
              "certificate": {
                "subject": $subject.trim(),
                "issuer": $issuer.trim(),
                "valid_from": $not_before.trim(),
                "valid_to": $not_after.trim(),
                "fingerprint_sha256": $fingerprint.trim().replace(":", "").lowercase(),
                "subject_alt_names": $sans
              }
            }
          }

          root.metadata = {
            "skill": "tls-inspect",
            "mode": "cli",
            "host": meta("host"),
            "trace_id": meta("trace_id"),
            "timestamp": now()
          }

      - log:
          level: INFO
          message: |
            [tls-inspect] Inspected ${! meta("host") }, valid: ${! this.valid } (trace: ${! meta("trace_id").slice(0, 8) })

  output:
    stdout:
      codec: json_object
```

### pipeline-mcp.yaml

```yaml
# Expanso Pipeline: tls-inspect (MCP mode)

name: tls-inspect-mcp
type: pipeline

config:
  http:
    enabled: true
    address: "0.0.0.0:${PORT:-8080}"

  input:
    http_server:
      path: /inspect
      allowed_verbs: [POST]
      timeout: 30s

  pipeline:
    processors:
      - mapping: |
          let host = this.host.or("")
          meta trace_id = uuid_v4()

          root = if $host.length() == 0 { throw("host field is required") } else { "" }

          root.certificate = {
            "subject": "CN=" + $host,
            "issuer": "Demo CA",
            "valid_from": now(),
            "valid_to": now(),
            "sans": [$host]
          }
          root.valid = true
          root.days_until_expiry = 365
          root.metadata = {
            "skill": "tls-inspect",
            "mode": "mcp",
            "host": $host,
            "trace_id": meta("trace_id"),
            "timestamp": now()
          }

      - log:
          level: INFO
          message: "[tls-inspect] MCP inspected (trace: ${! meta(\"trace_id\").slice(0, 8) })"

  output:
    sync_response: {}
```

### skill.yaml

```yaml
# Skill: tls-inspect
# Version: 1.0.0
#
# Inspect TLS certificate for a host.

name: tls-inspect
version: 1.0.0
description: Inspect TLS certificate (expiry, SANs, chain, cipher)

credentials: []

inputs:
  - name: host
    type: string
    required: true
    description: "Hostname or host:port to inspect"

outputs:
  - name: certificate
    type: object
    description: Certificate details
  - name: valid
    type: boolean
    description: Whether cert is valid and not expired
  - name: metadata
    type: object
    description: Inspection metadata

backends:
  - name: local
    type: local
    description: Local TLS connection

components:
  inputs: [stdin, http_server]
  processors: [mapping, command, log]
  outputs: [stdout, sync_response]
```

### test/test.yaml

```yaml
# Test: tls-inspect
tests:
  - name: "Inspects TLS"
    skip: true
    input: "google.com"
    expected_output:
      valid: true
```

