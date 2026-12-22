---
name: json-modifier
description: Safely apply structured JSON patches (RFC 6902) to files. Use this skill when you need to update configuration files, package.json, or memory JSONs without rewriting the whole file or using brittle regex.
---

# JSON Modifier

A utility for modifying JSON files using [RFC 6902 JSON Patch](https://jsonpatch.com/) format.
Supports precise additions, removals, replacements, moves, copies, and tests.

## Usage

```bash
# Modify a file in place
node skills/json-modifier/index.js --file path/to/config.json --patch '[{"op": "replace", "path": "/key", "value": "new_value"}]'

# Modify and save to a new file
node skills/json-modifier/index.js --file input.json --patch '[...]' --out output.json

# Use a patch file
node skills/json-modifier/index.js --file input.json --patch-file patches/update.json
```

## Patch Format (RFC 6902)

The patch must be a JSON array of operation objects.

### Examples

**Replace a value:**
```json
[
  { "op": "replace", "path": "/version", "value": "2.0.0" }
]
```

**Add a new key:**
```json
[
  { "op": "add", "path": "/features/new_feature", "value": true }
]
```

**Remove a key:**
```json
[
  { "op": "remove", "path": "/deprecated_key" }
]
```

**Append to an array:**
```json
[
  { "op": "add", "path": "/list/-", "value": "item" }
]
```

## Safety

- Validates patch against document before applying.
- Atomic write (writes to temporary file, then renames).
- Preserves indentation (default: 2 spaces).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "json-modifier",
  "displayName": "Json Modifier",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771187803445,
    "commit": "https://github.com/openclaw/skills/commit/a6bfd5b484b03c3c7b07bd2de4b9b356f2e4885c"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const jsonpatch = require('fast-json-patch');

// CLI Arguments:
// --file <path>        Path to JSON file to modify
// --patch <json>       JSON Patch array (RFC 6902)
// --patch-file <path>  Path to JSON Patch file
// --out <path>         Output path (optional, default: overwrite)
// --indent <number>    Indentation (default: 2)

function main() {
    const args = process.argv.slice(2);
    let targetFile = '';
    let patchContent = '';
    let outFile = '';
    let indent = 2;

    for (let i = 0; i < args.length; i++) {
        const arg = args[i];
        if (arg === '--file') {
            targetFile = args[++i];
        } else if (arg === '--patch') {
            patchContent = args[++i];
        } else if (arg === '--patch-file') {
            const pPath = args[++i];
            try {
                patchContent = fs.readFileSync(pPath, 'utf8');
            } catch (err) {
                console.error(`Error reading patch file: ${err.message}`);
                process.exit(1);
            }
        } else if (arg === '--out') {
            outFile = args[++i];
        } else if (arg === '--indent') {
            indent = parseInt(args[++i], 10);
        }
    }

    if (!targetFile) {
        console.error('Usage: node skills/json-modifier/index.js --file <path> [--patch <json> | --patch-file <path>] [--out <path>]');
        process.exit(1);
    }

    if (!patchContent) {
        console.error('Error: No patch provided via --patch or --patch-file');
        process.exit(1);
    }

    let patch;
    try {
        patch = JSON.parse(patchContent);
    } catch (err) {
        console.error(`Error parsing patch JSON: ${err.message}`);
        process.exit(1);
    }

    if (!Array.isArray(patch)) {
        console.error('Error: Patch must be a JSON array (RFC 6902)');
        process.exit(1);
    }

    let document;
    try {
        const fileContent = fs.readFileSync(targetFile, 'utf8');
        document = JSON.parse(fileContent);
    } catch (err) {
        console.error(`Error reading target file: ${err.message}`);
        process.exit(1);
    }

    try {
        const errors = jsonpatch.validate(patch, document);
        if (errors) {
            console.error('Patch validation failed:', JSON.stringify(errors, null, 2));
            process.exit(1);
        }

        const newDocument = jsonpatch.applyPatch(document, patch).newDocument;
        
        const outputContent = JSON.stringify(newDocument, null, indent);
        const outputPath = outFile || targetFile;

        // Atomic write via temp file + rename to avoid partial writes
        const tempPath = outputPath + '.tmp.' + Date.now();
        fs.writeFileSync(tempPath, outputContent);
        fs.renameSync(tempPath, outputPath);

        console.log(`Successfully applied patch to ${outputPath}`);
    } catch (err) {
        console.error(`Error applying patch: ${err.message}`);
        process.exit(1);
    }
}

if (require.main === module) {
    main();
}

module.exports = { main };
```

### package.json

```json
{
  "name": "json-modifier",
  "version": "1.0.0",
  "description": "Safe, structured JSON modification CLI (RFC 6902 Patch support)",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  },
  "dependencies": {
    "fast-json-patch": "^3.1.1"
  },
  "author": "OpenClaw Evolution",
  "license": "ISC"
}
```

### scripts/test.js

```javascript
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const testFile = path.join(__dirname, 'test.json');
const patchFile = path.join(__dirname, 'patch.json');

// Setup
const initialContent = {
  version: "1.0.0",
  features: ["a", "b"]
};

fs.writeFileSync(testFile, JSON.stringify(initialContent, null, 2));

const patch = [
  { op: "replace", path: "/version", value: "2.0.0" },
  { op: "add", path: "/features/-", value: "c" }
];

fs.writeFileSync(patchFile, JSON.stringify(patch));

try {
  // Execute
  const cmd = `node ../index.js --file ${testFile} --patch-file ${patchFile}`;
  console.log(`Running: ${cmd}`);
  execSync(cmd, { cwd: __dirname });

  // Verify
  const newContent = JSON.parse(fs.readFileSync(testFile, 'utf8'));
  
  if (newContent.version !== "2.0.0") {
    throw new Error(`Version mismatch: expected "2.0.0", got "${newContent.version}"`);
  }
  
  if (newContent.features.length !== 3 || newContent.features[2] !== "c") {
    throw new Error(`Feature mismatch: expected ["a", "b", "c"], got ${JSON.stringify(newContent.features)}`);
  }
  
  console.log('Test Passed!');
} catch (err) {
  console.error('Test Failed:', err.message);
  process.exit(1);
} finally {
  // Cleanup
  if (fs.existsSync(testFile)) fs.unlinkSync(testFile);
  if (fs.existsSync(patchFile)) fs.unlinkSync(patchFile);
}
```

