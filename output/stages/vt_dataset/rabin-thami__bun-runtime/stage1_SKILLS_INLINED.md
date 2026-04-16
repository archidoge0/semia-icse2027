---
name: bun-runtime
description: Bun runtime capabilities for filesystem, process, and network operations. Use when you need to execute Bun-specific operations like Bun.file(), Bun.write(), or Bun.glob() for optimized file handling, or when working with Bun's native process/network APIs. Triggered by requests for Bun runtime features, file operations with Bun, or high-performance I/O tasks.
---

# Bun Runtime

Native Bun runtime operations for filesystem, process, and network tasks.

## When to Use

Use this skill when:
- Working with Bun's native file APIs (`Bun.file()`, `Bun.write()`, `Bun.glob()`)
- Need optimized I/O operations in Bun environment
- Running Bun-specific process commands
- Making network requests with Bun's fetch

## Filesystem Operations

### Read File

```bash
scripts/bun-fs.sh read /path/to/file.txt
```

Returns JSON: `{"content": "file contents"}`

### Write File

```bash
scripts/bun-fs.sh write /path/to/file.txt "content here"
```

Creates parent directories automatically.
Returns JSON: `{"written": true, "path": "/path/to/file.txt"}`

### Glob Files

```bash
scripts/bun-glob.sh "/tmp/*.txt"
```

Returns JSON: `{"files": ["/tmp/file1.txt", "/tmp/file2.txt"], "count": 2}`

## Process Operations

### Execute Command

```bash
scripts/bun-process.sh "ls -la"
```

Runs shell command and returns output.

## Network Operations

### HTTP Request

```bash
scripts/bun-fetch.sh "https://api.example.com" "GET"
```

Makes HTTP request using Bun's native fetch.

## Notes

- All scripts use Bun's native APIs for better performance
- File operations automatically handle encoding
- Errors are returned with clear messages

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rabin-thami",
  "slug": "bun-runtime",
  "displayName": "Bun Runtime",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769840559259,
    "commit": "https://github.com/clawdbot/skills/commit/801ea6ca627ad6294a281b60a5463494830fd118"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "bun-runtime-skill",
  "version": "1.0.0",
  "description": "Bun runtime capabilities for OpenClaw",
  "scripts": {
    "test": "echo \"Run scripts from scripts/ directory\""
  }
}
```

### scripts/bun-fetch.sh

```shell
#!/usr/bin/env bash

# Bun HTTP requests
# Usage: scripts/bun-fetch.sh <url> [method] [body]

URL="$1"
METHOD="${2:-GET}"
BODY="$3"

if [ -z "$URL" ]; then
  echo "{\"error\":\"URL required\"}"
  exit 1
fi

if [ -n "$BODY" ]; then
  bun -e "const res = await fetch('$URL', { method: '$METHOD', body: '$BODY', headers: { 'Content-Type': 'application/json' } }); console.log(JSON.stringify({ status: res.status, ok: res.ok, data: await res.text() }))"
else
  bun -e "const res = await fetch('$URL', { method: '$METHOD' }); console.log(JSON.stringify({ status: res.status, ok: res.ok, data: await res.text() }))"
fi
```

### scripts/bun-fs.sh

```shell
#!/usr/bin/env bash

# Bun filesystem operations
# Usage: scripts/bun-fs.sh <action> <path> [data]
# Actions: read, write

ACTION="$1"
FILEPATH="$2"
DATA="$3"

case "$ACTION" in
  read)
    bun -e "
      const file = Bun.file('$FILEPATH');
      if (!file.size) {
        console.log(JSON.stringify({ error: 'File not found or empty: $FILEPATH' }));
        process.exit(1);
      }
      console.log(JSON.stringify({ content: await file.text() }));
    "
    ;;
  write)
    bun -e "
      const path = require('path');
      const fs = require('fs');
      const dir = path.dirname('$FILEPATH');
      if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
      }
      await Bun.write('$FILEPATH', '$DATA');
      console.log(JSON.stringify({ written: true, path: '$FILEPATH' }));
    "
    ;;
  *)
    echo "{\"error\":\"Invalid action: $ACTION\"}"
    exit 1
    ;;
esac
```

### scripts/bun-glob.sh

```shell
#!/usr/bin/env bash

# Glob file matching
# Usage: scripts/bun-glob.sh <pattern>

PATTERN="$1"

if [ -z "$PATTERN" ]; then
  echo "{\"error\":\"Pattern required\"}"
  exit 1
fi

# Use shell globbing and format as JSON
files=($PATTERN)
printf '{"files":['
first=true
for file in "${files[@]}"; do
  if [ -e "$file" ]; then
    if [ "$first" = true ]; then
      printf '"%s"' "$file"
      first=false
    else
      printf ',"%s"' "$file"
    fi
  fi
done
printf '],"count":%d}\n' $((${#files[@]}))
```

### scripts/bun-process.sh

```shell
#!/usr/bin/env bash

# Bun process execution
# Usage: scripts/bun-process.sh <command>

COMMAND="$1"

if [ -z "$COMMAND" ]; then
  echo "{\"error\":\"Command required\"}"
  exit 1
fi

OUTPUT=$(eval "$COMMAND" 2>&1)
EXIT_CODE=$?

bun -e "console.log(JSON.stringify({ output: \`$OUTPUT\`, exitCode: $EXIT_CODE }))"
```

