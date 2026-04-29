---
name: json-linter
description: Validates JSON syntax across the workspace. Use this skill to check for syntax errors in configuration files, memory files, or data assets.
---

# JSON Linter

A simple utility to recursively scan the workspace for `.json` files and validate their syntax using `JSON.parse()`.

## Usage

```bash
# Scan the entire workspace (from current working directory)
node skills/json-linter/index.js

# Scan a specific directory
node skills/json-linter/index.js --dir path/to/dir
```

## Output

JSON report containing:
- `scanned_at`: Timestamp
- `total_files`: Number of `.json` files scanned
- `valid_files`: Number of valid files
- `invalid_files`: Number of invalid files
- `errors`: Array of error objects:
  - `path`: Relative path to file
  - `error`: Error message (e.g., "Unexpected token } in JSON at position 42")

## Example Output

```json
{
  "scanned_at": "2026-02-14T21:45:00.000Z",
  "total_files": 150,
  "valid_files": 149,
  "invalid_files": 1,
  "errors": [
    {
      "path": "config/broken.json",
      "error": "Unexpected token } in JSON at position 42"
    }
  ]
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "json-linter",
  "displayName": "Json Linter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771187797527,
    "commit": "https://github.com/openclaw/skills/commit/af724acd6a2de06254c2e520373fa4177958113f"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

// Recursive function to find .json files
function findJsonFiles(dir, fileList = []) {
    try {
        const files = fs.readdirSync(dir);
        for (const file of files) {
            const filePath = path.join(dir, file);
            // Skip common ignore patterns
            if (file === 'node_modules' || file === '.git' || file === 'temp' || file === 'logs') continue;

            const stat = fs.statSync(filePath);
            if (stat.isDirectory()) {
                findJsonFiles(filePath, fileList);
            } else if (path.extname(file) === '.json') {
                fileList.push(filePath);
            }
        }
    } catch (err) {
        // Skip unreadable directories
    }
    return fileList;
}

// Function to validate a list of files
function validateJsonFiles(rootDir) {
    const report = {
        scanned_at: new Date().toISOString(),
        root_dir: rootDir,
        total_files: 0,
        valid_files: 0,
        invalid_files: 0,
        errors: []
    };

    const files = findJsonFiles(rootDir);
    report.total_files = files.length;

    for (const filePath of files) {
        try {
            const content = fs.readFileSync(filePath, 'utf8');
            JSON.parse(content);
            report.valid_files++;
        } catch (e) {
            report.invalid_files++;
            report.errors.push({
                path: path.relative(process.cwd(), filePath),
                error: e.message
            });
        }
    }

    return report;
}

// CLI handler
if (require.main === module) {
    const args = process.argv.slice(2);
    let targetDir = process.cwd();

    // Simple arg parser for --dir
    if (args.includes('--dir')) {
        const dirIndex = args.indexOf('--dir');
        if (dirIndex !== -1 && args[dirIndex + 1]) {
            targetDir = path.resolve(args[dirIndex + 1]);
        }
    } else if (args[0] && !args[0].startsWith('--')) {
        // Assume first arg is dir if not flag
        targetDir = path.resolve(args[0]);
    }

    // Default to current directory if no args
    console.log(JSON.stringify(validateJsonFiles(targetDir), null, 2));
}

module.exports = {
    findJsonFiles,
    validateJsonFiles
};
```

### package.json

```json
{
  "name": "json-linter",
  "version": "1.0.0",
  "description": "Validates JSON syntax across the workspace.",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  },
  "dependencies": {}
}
```

### scripts/test.js

```javascript
const fs = require('fs');
const path = require('path');
const { validateJsonFiles } = require('../index.js');

const testDir = path.join(__dirname, 'test_temp');

// Setup test environment
if (fs.existsSync(testDir)) {
    fs.rmSync(testDir, { recursive: true, force: true });
}
fs.mkdirSync(testDir);

// Create valid JSON
fs.writeFileSync(path.join(testDir, 'good.json'), JSON.stringify({ valid: true }));

// Create invalid JSON
fs.writeFileSync(path.join(testDir, 'bad.json'), '{ "invalid": true, }'); // Trailing comma

// Run validation
try {
    const report = validateJsonFiles(testDir);
    
    // Assertions
    if (report.total_files !== 2) throw new Error(`Expected 2 files, got ${report.total_files}`);
    if (report.valid_files !== 1) throw new Error(`Expected 1 valid file, got ${report.valid_files}`);
    if (report.invalid_files !== 1) throw new Error(`Expected 1 invalid file, got ${report.invalid_files}`);
    if (report.errors[0].path !== 'skills/json-linter/scripts/test_temp/bad.json' && report.errors[0].path !== 'bad.json') {
         // Path relative to CWD might vary depending on where script is run, checking suffix
         if (!report.errors[0].path.endsWith('bad.json')) {
             throw new Error(`Expected error path to end with bad.json, got ${report.errors[0].path}`);
         }
    }
    
    console.log('Test Passed!');
    process.exit(0);
} catch (err) {
    console.error('Test Failed:', err);
    process.exit(1);
} finally {
    // Cleanup
    if (fs.existsSync(testDir)) {
        fs.rmSync(testDir, { recursive: true, force: true });
    }
}
```

### scripts/test_temp/bad.json

```json
{ "invalid": true, }
```

### scripts/test_temp/good.json

```json
{"valid":true}
```

