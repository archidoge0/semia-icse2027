# json-pretty

"Pretty print JSON with indentation"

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
expanso-cli job deploy https://skills.expanso.io/json-pretty/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

## [Additional Markdown]

### README.md

# json-pretty

Pretty print JSON with proper indentation.

## Usage

```bash
echo '{"name":"test","value":123}' | expanso-edge run pipeline-cli.yaml
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aronchick",
  "slug": "expanso-json-pretty",
  "displayName": "Expanso json-pretty",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770753103719,
    "commit": "https://github.com/openclaw/skills/commit/754cf21a325f39c09f349b1313524a5860e86496"
  },
  "history": []
}
```

### pipeline-cli.yaml

```yaml
name: "json-pretty-cli"
type: pipeline

config:
  input:
    stdin:
      codec: all
      max_buffer: 10485760

  pipeline:
    processors:
      - mapping: |
          meta trace_id = uuid_v4()
          let parsed = content().parse_json()
          root.formatted = $parsed.format_json()
          root.valid = true
          root.metadata = {"skill": "json-pretty", "mode": "cli", "trace_id": meta("trace_id"), "timestamp": now()}

  output:
    stdout:
      codec: json_object
```

### pipeline-mcp.yaml

```yaml
name: "json-pretty-mcp"
type: pipeline

config:
  http:
    enabled: true
    address: "0.0.0.0:${PORT:-8080}"

  input:
    http_server:
      path: /format
      allowed_verbs: [POST]
      timeout: 30s

  pipeline:
    processors:
      - mapping: |
          meta trace_id = uuid_v4()
          let json_str = this.json.or(content()).string()
          let parsed = $json_str.parse_json()
          root.formatted = $parsed.format_json()
          root.valid = true
          root.metadata = {"skill": "json-pretty", "mode": "mcp", "trace_id": meta("trace_id"), "timestamp": now()}

  output:
    sync_response: {}
```

### skill.yaml

```yaml
# Skill: json-pretty
name: "json-pretty"
version: "1.0.0"
description: "Pretty print JSON with indentation"

author:
  name: "Expanso Team"
  url: "https://expanso.io"
  avatar: "EX"

credentials: []

inputs:
  - name: json
    type: string
    required: true
  - name: indent
    type: integer
    default: 2

outputs:
  - name: formatted
    type: string

backends:
  - name: local
    type: local
    requires: []

components:
  inputs: [stdin, http_server]
  processors: [mapping]
  outputs: [stdout, sync_response]
```

### test/fixtures/input.txt

```text
{"name":"test","value":123}
```

### test/test.yaml

```yaml
tests:
  - name: "Pretty print JSON"
    input: '{"a":1}'
    expected:
      has_field: formatted
      metadata_has: [skill, trace_id]
```

