# yaml-to-json

Convert YAML to JSON format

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
expanso-cli job deploy https://skills.expanso.io/yaml-to-json/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

## [Additional Markdown]

### README.md

# yaml-to-json

Convert YAML to JSON format.

## Usage

```bash
echo "name: test
value: 123" | expanso-edge run pipeline-cli.yaml
```

## Output

```json
{
  "json": {"name": "test", "value": 123},
  "valid": true
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aronchick",
  "slug": "expanso-yaml-to-json",
  "displayName": "Expanso yaml-to-json",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770753048698,
    "commit": "https://github.com/openclaw/skills/commit/df6d6079c12d9a1ff62b44c946a2cf3ac2001aa8"
  },
  "history": []
}
```

### pipeline-cli.yaml

```yaml
name: "yaml-to-json-cli"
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
          let parsed = $input.parse_yaml().catch(null)

          root.json = if $parsed != null { $parsed } else { {} }
          root.valid = $parsed != null
          root.error = if $parsed == null { "Invalid YAML input" } else { "" }
          root.metadata = {"skill": "yaml-to-json", "mode": "cli", "trace_id": meta("trace_id"), "timestamp": now()}

  output:
    stdout:
      codec: json_object
```

### pipeline-mcp.yaml

```yaml
name: "yaml-to-json-mcp"
type: pipeline

config:
  http:
    enabled: true
    address: "0.0.0.0:${PORT:-8080}"

  input:
    http_server:
      path: /convert
      allowed_verbs: [POST]
      timeout: 30s

  pipeline:
    processors:
      - mapping: |
          meta trace_id = uuid_v4()
          let input = this.yaml.or(content()).string().trim()
          let parsed = $input.parse_yaml().catch(null)

          root.json = if $parsed != null { $parsed } else { {} }
          root.valid = $parsed != null
          root.error = if $parsed == null { "Invalid YAML input" } else { "" }
          root.metadata = {"skill": "yaml-to-json", "mode": "mcp", "trace_id": meta("trace_id"), "timestamp": now()}

  output:
    sync_response: {}
```

### skill.yaml

```yaml
name: yaml-to-json
version: 1.0.0
description: Convert YAML to JSON format

inputs:
  - name: yaml
    type: string
    required: true
    description: YAML string to convert

outputs:
  - name: json
    type: object
    description: JSON parsed output

backends:
  - name: local
    type: local
    description: Local processing (no API required)

author: expanso
license: MIT
```

### test/fixtures/input.txt

```text
name: test
count: 42
```

### test/test.yaml

```yaml
tests:
  - name: "Convert simple YAML"
    input: "key: value"
    expected:
      has_field: json
      has_field: valid
      metadata_has: [skill, trace_id]
```

