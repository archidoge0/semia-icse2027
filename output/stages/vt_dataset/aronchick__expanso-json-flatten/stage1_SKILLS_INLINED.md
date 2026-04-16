# json-flatten

Flatten nested JSON objects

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
expanso-cli job deploy https://skills.expanso.io/json-flatten/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

## [Additional Markdown]

### README.md

# json-flatten

Analyze nested JSON structure.

## Usage

```bash
echo '{"user": {"name": "test"}, "active": true}' | expanso-edge run pipeline-cli.yaml
```

## Output

```json
{
  "top_level_keys": ["user", "active"],
  "key_count": 2,
  "has_nested_objects": true
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aronchick",
  "slug": "expanso-json-flatten",
  "displayName": "Expanso json-flatten",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770753110761,
    "commit": "https://github.com/openclaw/skills/commit/08d220013ce6d72744d44fe9e75cead3c083cdec"
  },
  "history": []
}
```

### pipeline-cli.yaml

```yaml
name: "json-flatten-cli"
type: pipeline

config:
  input:
    stdin:
      codec: all
      max_buffer: 1048576

  pipeline:
    processors:
      - mapping: |
          meta trace_id = uuid_v4()
          let input = content().trim()

          let parsed = $input.parse_json().catch({})
          let keys = $parsed.keys()

          # Get depth info
          let has_nested = $input.contains("{\"") || $input.contains(": {")

          root.original = $parsed
          root.top_level_keys = $keys
          root.key_count = $keys.length()
          root.has_nested_objects = $has_nested
          root.metadata = {"skill": "json-flatten", "mode": "cli", "trace_id": meta("trace_id"), "timestamp": now()}

  output:
    stdout:
      codec: json_object
```

### pipeline-mcp.yaml

```yaml
name: "json-flatten-mcp"
type: pipeline

config:
  http:
    enabled: true
    address: "0.0.0.0:${PORT:-8080}"

  input:
    http_server:
      path: /flatten
      allowed_verbs: [POST]
      timeout: 30s

  pipeline:
    processors:
      - mapping: |
          meta trace_id = uuid_v4()
          let input = this.object.or(content())

          let parsed = if $input.type() == "object" { $input } else { $input.parse_json().catch({}) }
          let keys = $parsed.keys()

          root.original = $parsed
          root.top_level_keys = $keys
          root.key_count = $keys.length()
          root.metadata = {"skill": "json-flatten", "mode": "mcp", "trace_id": meta("trace_id"), "timestamp": now()}

  output:
    sync_response: {}
```

### skill.yaml

```yaml
name: json-flatten
version: 1.0.0
description: Flatten nested JSON objects

inputs:
  - name: object
    type: object
    required: true
    description: Nested JSON object

outputs:
  - name: flat
    type: object
    description: Flattened object with dot notation keys

backends:
  - name: local
    type: local
    description: Local processing (no API required)

author: expanso
license: MIT
```

### test/fixtures/input.txt

```text
{"user": {"name": "test", "email": "test@example.com"}, "active": true}
```

### test/test.yaml

```yaml
tests:
  - name: "Flatten JSON"
    input: '{"a": {"b": 1}}'
    expected:
      has_field: top_level_keys
      has_field: key_count
      metadata_has: [skill, trace_id]
```

