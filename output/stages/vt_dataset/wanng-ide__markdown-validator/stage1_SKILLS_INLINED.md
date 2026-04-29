---
name: markdown-validator
description: Validates Markdown files for broken local links.
---

# Markdown Validator

Validates Markdown files for broken local links. Use this skill to check internal documentation consistency.

## Usage

```bash
# Validate current directory
openclaw exec node skills/markdown-validator/index.js .

# Validate specific file
openclaw exec node skills/markdown-validator/index.js README.md
```

## Features

- Scans recursively
- Checks relative links
- Ignores external URLs (http/https)
- Ignores anchors within the same file (#anchor)
- Outputs JSON report of broken links with line numbers

## Example Output

```json
[
  {
    "file": "/path/to/README.md",
    "valid": false,
    "brokenLinks": [
      {
        "text": "Link Text",
        "url": "./broken-link.md",
        "line": 10
      }
    ]
  }
]
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "markdown-validator",
  "displayName": "Markdown Validator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771195900737,
    "commit": "https://github.com/openclaw/skills/commit/84096d29d31fe070a758ef83262068e444740f18"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

function checkFile(filePath) {
    if (!fs.existsSync(filePath)) {
        return { file: filePath, valid: false, error: 'File not found' };
    }

    const content = fs.readFileSync(filePath, 'utf8');
    const links = [];
    const linkRegex = /\[([^\]]+)\]\(([^)]+)\)/g;
    let match;

    while ((match = linkRegex.exec(content)) !== null) {
        links.push({ text: match[1], url: match[2], line: (content.substring(0, match.index).match(/\n/g) || []).length + 1 });
    }

    const brokenLinks = [];
    for (const link of links) {
        if (link.url.startsWith('http')) {
            continue; // Skip external links for now to avoid network calls
        }
        if (link.url.startsWith('#')) {
            continue; // Skip anchors within same file
        }
        
        // Handle relative paths
        const targetPath = path.resolve(path.dirname(filePath), link.url.split('#')[0]);
        if (!fs.existsSync(targetPath)) {
            brokenLinks.push(link);
        }
    }

    return {
        file: filePath,
        valid: brokenLinks.length === 0,
        brokenLinks: brokenLinks.map(l => ({ text: l.text, url: l.url, line: l.line }))
    };
}

function scanDirectory(dirPath) {
    if (!fs.existsSync(dirPath)) {
        return { error: 'Directory not found' };
    }
    
    let results = [];
    const files = fs.readdirSync(dirPath);
    
    for (const file of files) {
        const fullPath = path.join(dirPath, file);
        const stat = fs.statSync(fullPath);
        
        if (stat.isDirectory() && file !== 'node_modules' && file !== '.git') {
            results = results.concat(scanDirectory(fullPath));
        } else if (stat.isFile() && file.endsWith('.md')) {
            results.push(checkFile(fullPath));
        }
    }
    
    return results;
}

async function main(args) {
    const target = args && args.target ? args.target : '.';
    const absTarget = path.resolve(process.cwd(), target);
    
    if (fs.statSync(absTarget).isFile()) {
        return [checkFile(absTarget)];
    } else {
        return scanDirectory(absTarget);
    }
}

module.exports = { main, checkFile, scanDirectory };

if (require.main === module) {
    const target = process.argv[2] || '.';
    const report = main({ target });
    console.log(JSON.stringify(report, null, 2));
}
```

### package.json

```json
{
  "name": "markdown-validator",
  "version": "1.0.0",
  "description": "Checks markdown files for broken links and structural issues.",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  }
}
```

### scripts/test.js

```javascript
const fs = require('fs');
const path = require('path');
const { checkFile } = require('../index');

// Create test file
const testFile = 'test.md';
const brokenFile = 'broken.md';

fs.writeFileSync(testFile, 'This is a test file. [Link](test.md)');
fs.writeFileSync(brokenFile, 'This is a broken link. [Broken](does_not_exist.md)');

const report1 = checkFile(testFile);
const report2 = checkFile(brokenFile);

console.log('Report 1:', report1.valid); // true
console.log('Report 2:', report2.valid); // false

// Cleanup
fs.unlinkSync(testFile);
fs.unlinkSync(brokenFile);

if (report1.valid && !report2.valid) {
    console.log('PASS: markdown-validator works');
    process.exit(0);
} else {
    console.log('FAIL: markdown-validator failed');
    process.exit(1);
}
```

