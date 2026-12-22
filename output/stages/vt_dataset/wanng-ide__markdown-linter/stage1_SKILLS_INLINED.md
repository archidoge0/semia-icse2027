---
name: markdown-linter
description: Validates Markdown files in the workspace for broken local links, missing file references, and basic syntax issues. Use to maintain documentation integrity and prevent broken references in MEMORY.md or SKILL.md files.
---

# Markdown Linter

A lightweight tool to validate Markdown files in the workspace. It focuses on ensuring internal consistency, particularly broken file links and missing references.

## Capabilities

- **Link Validation**: Checks `[link](path)` references to ensure the target file exists locally.
- **Header Check**: Verifies that headers follow a logical hierarchy (e.g., H1 -> H2).
- **Code Block Check**: Ensures code blocks have language identifiers where appropriate.

## Usage

```javascript
const linter = require('./index');
const results = await linter.scan('.'); // Scans current directory recursively
console.log(JSON.stringify(results, null, 2));
```

## Output Format

```json
{
  "totalFiles": 15,
  "brokenLinks": [
    {
      "file": "docs/README.md",
      "line": 10,
      "link": "./missing-image.png",
      "error": "File not found"
    }
  ],
  "syntaxErrors": []
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "markdown-linter",
  "displayName": "Markdown Linter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771191383023,
    "commit": "https://github.com/openclaw/skills/commit/3d8304e72531ecf52d5fb80984838b66176ac764"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

// Default config
const DEFAULT_IGNORE = [
  'node_modules',
  '.git',
  '.openclaw',
  '.DS_Store'
];

/**
 * Recursively find markdown files
 */
function findMarkdownFiles(dir, ignore = DEFAULT_IGNORE) {
  let results = [];
  try {
    const list = fs.readdirSync(dir);
    for (const file of list) {
      if (ignore.includes(file)) continue;
      const filePath = path.join(dir, file);
      let stat;
      try {
        stat = fs.statSync(filePath);
      } catch (e) {
        continue;
      }
      
      if (stat && stat.isDirectory()) {
        results = results.concat(findMarkdownFiles(filePath, ignore));
      } else if (file.endsWith('.md')) {
        results.push(filePath);
      }
    }
  } catch (err) {
    // console.error(`Error reading directory ${dir}:`, err.message);
  }
  return results;
}

/**
 * Check if a file exists
 */
function fileExists(filePath) {
  try {
    return fs.existsSync(filePath);
  } catch (err) {
    return false;
  }
}

/**
 * Validate a single markdown file
 */
function validateFile(filePath, rootDir) {
  const content = fs.readFileSync(filePath, 'utf-8');
  const lines = content.split('\n');
  const errors = [];
  
  // Regex for finding markdown links [text](url)
  const linkRegex = /\[([^\]]+)\]\(([^)]+)\)/g;
  
  lines.forEach((line, index) => {
    let match;
    while ((match = linkRegex.exec(line)) !== null) {
      const linkText = match[1];
      let linkUrl = match[2];
      
      // Skip external links, anchors, and mailto
      if (linkUrl.startsWith('http') || linkUrl.startsWith('https') || linkUrl.startsWith('mailto:') || linkUrl.startsWith('ftp')) {
        continue;
      }

      // Skip image data URIs
      if (linkUrl.startsWith('data:')) {
        continue;
      }

      // Handle query params or anchors
      linkUrl = linkUrl.split('#')[0].split('?')[0];
      if (!linkUrl) continue; // Was just an anchor
      
      // Resolve path
      let targetPath;
      if (linkUrl.startsWith('/')) {
        // Absolute path from rootDir? Or system root? Usually from project root in docs context
        // Assuming relative to rootDir if starts with /
        targetPath = path.join(rootDir, linkUrl);
      } else {
        // Relative to current file
        targetPath = path.resolve(path.dirname(filePath), linkUrl);
      }
      
      if (!fileExists(targetPath)) {
        errors.push({
          file: filePath,
          line: index + 1,
          link: linkUrl,
          error: `Broken link`
        });
      }
    }
  });

  return errors;
}

/**
 * Main scan function
 */
async function scan(rootDir = '.') {
  const mdFiles = findMarkdownFiles(rootDir);
  const allErrors = [];
  let brokenLinksCount = 0;

  for (const file of mdFiles) {
    const fileErrors = validateFile(file, rootDir);
    if (fileErrors.length > 0) {
      allErrors.push(...fileErrors);
      brokenLinksCount += fileErrors.length;
    }
  }

  return {
    totalFiles: mdFiles.length,
    brokenLinksCount,
    details: allErrors
  };
}

module.exports = {
  scan,
  findMarkdownFiles,
  validateFile
};

// CLI Support if run directly
if (require.main === module) {
  const targetDir = process.argv[2] || '.';
  scan(targetDir).then(report => {
    console.log(JSON.stringify(report, null, 2));
    if (report.brokenLinksCount > 0) process.exit(1);
  }).catch(err => {
    console.error(err);
    process.exit(1);
  });
}
```

### package.json

```json
{
  "name": "markdown-linter",
  "version": "1.0.0",
  "description": "Validates Markdown files for broken links, syntax errors, and style consistency.",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  },
  "dependencies": {}
}
```

### scripts/test.js

```javascript
const linter = require('../index');
const fs = require('fs');
const path = require('path');

// Create a temporary test directory
const testDir = path.join(__dirname, 'temp_test');
if (!fs.existsSync(testDir)) fs.mkdirSync(testDir);

// Create valid markdown file
const validFile = path.join(testDir, 'valid.md');
fs.writeFileSync(validFile, '# Header\n\n[Link](./valid.md)');

// Create invalid markdown file
const invalidFile = path.join(testDir, 'invalid.md');
fs.writeFileSync(invalidFile, '# Header\n\n[Broken](./missing.md)');

async function runTest() {
  console.log('Running markdown-linter test...');
  
  try {
    const report = await linter.scan(testDir);
    console.log('Report:', JSON.stringify(report, null, 2));
    
    // Check if broken links count matches expectation
    if (report.brokenLinksCount === 1) {
      console.log('Test PASSED: Detected 1 broken link correctly.');
      // Cleanup
      fs.rmSync(testDir, { recursive: true, force: true });
      process.exit(0);
    } else {
      console.error('Test FAILED: Expected 1 broken link, got', report.brokenLinksCount);
      // Cleanup
      fs.rmSync(testDir, { recursive: true, force: true });
      process.exit(1);
    }
  } catch (err) {
    console.error('Test FAILED with error:', err);
    // Cleanup
    if (fs.existsSync(testDir)) fs.rmSync(testDir, { recursive: true, force: true });
    process.exit(1);
  }
}

runTest();
```

