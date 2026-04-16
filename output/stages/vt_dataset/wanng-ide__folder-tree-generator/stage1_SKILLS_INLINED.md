---
name: folder-tree-generator
description: Generates an ASCII tree or JSON representation of a directory structure. Use when you need to visualize file hierarchies, document folder contents, or debug directory layouts.
---

# Folder Tree Generator

A utility skill to visualize directory structures in ASCII tree format or JSON.

## Usage

```bash
# Generate ASCII tree for current directory
node skills/folder-tree-generator/index.js

# Generate ASCII tree for specific directory
node skills/folder-tree-generator/index.js /path/to/dir

# Generate JSON output
node skills/folder-tree-generator/index.js --json

# Limit depth
node skills/folder-tree-generator/index.js --depth 2
```

## Options

- `--json`: Output as JSON.
- `--depth <n>`: Limit recursion depth.
- `[dir]`: Directory to scan (default: `.`).

## Examples

**ASCII Output:**
```
.
├── file1.txt
└── dir1
    ├── file2.txt
    └── file3.txt
```

**JSON Output:**
```json
{
  "name": ".",
  "type": "directory",
  "children": [
    { "name": "file1.txt", "type": "file" },
    { "name": "dir1", "type": "directory", "children": [...] }
  ]
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "folder-tree-generator",
  "displayName": "Folder Tree Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771183897432,
    "commit": "https://github.com/openclaw/skills/commit/2e2c0e0bbb9aadaa3f22fcb9408d789758ff0e48"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

/**
 * Folder Tree Generator
 * Generates an ASCII tree or JSON representation of a directory structure.
 */

function generateStructure(dirPath, options = {}) {
  const { maxDepth = Infinity, ignore = ['.git', 'node_modules', '.DS_Store'], currentDepth = 0 } = options;
  
  const name = path.basename(dirPath);
  let stats;
  try {
    stats = fs.statSync(dirPath);
  } catch (err) {
    return { name, error: err.message };
  }

  const item = {
    name,
    type: stats.isDirectory() ? 'directory' : 'file',
    path: dirPath
  };

  if (stats.isDirectory()) {
    if (currentDepth < maxDepth) {
      try {
        const children = fs.readdirSync(dirPath)
          .filter(child => !ignore.includes(child))
          .map(child => generateStructure(path.join(dirPath, child), { ...options, currentDepth: currentDepth + 1 }));
        item.children = children;
      } catch (err) {
        item.error = err.message;
      }
    }
  }

  return item;
}

function printAsciiTree(node, prefix = '', isLast = true, isRoot = true) {
  let output = '';
  
  if (isRoot) {
    output += node.name + '\n';
  } else {
    output += prefix + (isLast ? '└── ' : '├── ') + node.name + '\n';
  }

  if (node.children) {
    const childPrefix = isRoot ? '' : prefix + (isLast ? '    ' : '│   ');
    node.children.forEach((child, index) => {
      const isLastChild = index === node.children.length - 1;
      output += printAsciiTree(child, childPrefix, isLastChild, false);
    });
  }
  
  return output;
}

function main() {
  const args = process.argv.slice(2);
  let targetDir = '.';
  let format = 'ascii';
  let maxDepth = Infinity;

  // Simple args parsing
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--json') {
      format = 'json';
    } else if (args[i] === '--depth') {
      maxDepth = parseInt(args[i + 1], 10);
      i++;
    } else if (!args[i].startsWith('--')) {
      targetDir = args[i];
    }
  }

  if (!fs.existsSync(targetDir)) {
    console.error(`Error: Directory "${targetDir}" does not exist.`);
    process.exit(1);
  }

  const tree = generateStructure(targetDir, { maxDepth });

  if (format === 'json') {
    console.log(JSON.stringify(tree, null, 2));
  } else {
    console.log(printAsciiTree(tree));
  }
}

if (require.main === module) {
  main();
}

module.exports = { generateStructure, printAsciiTree, main };
```

### package.json

```json
{
  "name": "folder-tree-generator",
  "version": "1.0.0",
  "description": "Generates an ASCII tree or JSON representation of a directory structure.",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  },
  "keywords": [
    "tree",
    "directory",
    "ascii",
    "visualization"
  ],
  "author": "OpenClaw",
  "license": "MIT"
}
```

### scripts/test.js

```javascript
const fs = require('fs');
const path = require('path');
const { generateStructure, printAsciiTree } = require('../index.js');

const tmpDir = path.join(__dirname, 'tmp-test');

function createTestDir() {
  if (fs.existsSync(tmpDir)) {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
  fs.mkdirSync(tmpDir);
  fs.mkdirSync(path.join(tmpDir, 'subdir'));
  fs.writeFileSync(path.join(tmpDir, 'file1.txt'), 'content');
  fs.writeFileSync(path.join(tmpDir, 'subdir', 'file2.txt'), 'content');
}

function cleanup() {
  if (fs.existsSync(tmpDir)) {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

function test() {
  console.log('Running test...');
  try {
    createTestDir();
    const tree = generateStructure(tmpDir);
    const ascii = printAsciiTree(tree);
    
    console.log('Generated Tree:');
    console.log(ascii);

    if (!ascii.includes('file1.txt')) throw new Error('Missing file1.txt');
    if (!ascii.includes('subdir')) throw new Error('Missing subdir');
    if (!ascii.includes('file2.txt')) throw new Error('Missing file2.txt');

    console.log('Test Passed!');
  } catch (err) {
    console.error('Test Failed:', err);
    process.exit(1);
  } finally {
    cleanup();
  }
}

test();
```

