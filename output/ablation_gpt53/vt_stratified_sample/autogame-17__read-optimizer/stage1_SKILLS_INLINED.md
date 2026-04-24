# SKILL: Read Optimizer (read-optimizer)

## Description
Optimizes file reading operations by providing smarter read strategies (head/tail/grep/diff) to reduce token usage and latency. Use this when you need to inspect large files efficiently without dumping the entire content.

## Usage

### Smart Read (Head + Tail)
Reads the first N lines and the last N lines of a file. Good for logs or large docs.
```bash
node skills/read-optimizer/index.js --file <path> --mode smart --lines 100
```

### Grep Read (Focus)
Reads lines matching a pattern (regex supported).
```bash
node skills/read-optimizer/index.js --file <path> --mode grep --pattern "error|exception"
```

### Diff Read (Changes)
Reads only the lines changed since the last git commit (if in a git repo).
```bash
node skills/read-optimizer/index.js --file <path> --mode diff
```

## Options
- `--file <path>`: Path to the file.
- `--mode <smart|grep|diff>`: Operation mode (default: smart).
- `--lines <number>`: Number of lines for head/tail (default: 50).
- `--pattern <string>`: Regex pattern for grep mode.
- `--context <number>`: Context lines for grep (default: 2).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "read-optimizer",
  "displayName": "Read Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771340772723,
    "commit": "https://github.com/openclaw/skills/commit/8ac86f98c7a730a3ce21693b62f3686e8c38fb4d"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');

function smartRead(filePath, lines = 50) {
  try {
    const stat = fs.statSync(filePath);
    if (stat.isDirectory()) return `[INFO] ${filePath} is a directory.`;
    if (stat.size < 50 * 1024) { // < 50KB
      return fs.readFileSync(filePath, 'utf8');
    }
    
    // Use spawnSync for head/tail to avoid shell injection
    const headResult = spawnSync('head', ['-n', lines.toString(), filePath], { encoding: 'utf8' });
    const tailResult = spawnSync('tail', ['-n', lines.toString(), filePath], { encoding: 'utf8' });
    
    if (headResult.error) throw headResult.error;
    if (tailResult.error) throw tailResult.error;

    return `--- HEAD (${lines} lines) ---\n${headResult.stdout}\n...\n--- TAIL (${lines} lines) ---\n${tailResult.stdout}`;
  } catch (error) {
    return `Error reading file: ${error.message}`;
  }
}

function grepRead(filePath, pattern, context = 2) {
  try {
    if (fs.statSync(filePath).isDirectory()) return `[INFO] ${filePath} is a directory (grep skipped).`;

    // Use grep -n -C context
    const args = ['-n', '-C', context.toString(), pattern, filePath];
    const result = spawnSync('grep', args, { encoding: 'utf8' });

    if (result.error) throw result.error;
    if (result.status === 1) return "No matches found.";
    
    return result.stdout;
  } catch (error) {
    return `Error grepping file: ${error.message}`;
  }
}

function diffRead(filePath) {
  try {
    // Check if file is tracked
    const check = spawnSync('git', ['ls-files', '--error-unmatch', filePath], { stdio: 'ignore' });
    if (check.status !== 0) return "File not tracked by git.";

    const result = spawnSync('git', ['diff', 'HEAD', '--', filePath], { encoding: 'utf8' });
    
    if (result.error) throw result.error;
    
    return result.stdout || "No uncommitted changes.";
  } catch (error) {
    return `Error getting diff: ${error.message}`;
  }
}

function main() {
  const args = process.argv.slice(2);
  let filePath = '';
  let mode = 'smart';
  let lines = 50;
  let pattern = '';
  let context = 2;

  // Manual argument parsing
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '--file') filePath = args[++i];
    else if (arg === '--mode') mode = args[++i];
    else if (arg === '--lines') lines = parseInt(args[++i], 10);
    else if (arg === '--pattern') pattern = args[++i];
    else if (args[i] === '--context') context = parseInt(args[++i], 10);
  }

  if (!filePath) {
    console.error("Usage: node skills/read-optimizer/index.js --file <path> [--mode smart|grep|diff]");
    process.exit(1);
  }

  if (!fs.existsSync(filePath)) {
    console.error(`File not found: ${filePath}`);
    process.exit(1);
  }

  let result;
  switch (mode) {
    case 'smart':
      result = smartRead(filePath, lines);
      break;
    case 'grep':
      if (!pattern) {
        console.error("Pattern required for grep mode.");
        process.exit(1);
      }
      result = grepRead(filePath, pattern, context);
      break;
    case 'diff':
      result = diffRead(filePath);
      break;
    default:
      console.error(`Unknown mode: ${mode}`);
      process.exit(1);
  }

  console.log(result);
}

if (require.main === module) {
  main();
}

module.exports = { smartRead, grepRead, diffRead, main };
```

### package.json

```json
{
  "name": "read-optimizer",
  "version": "1.0.0",
  "description": "Smart file reading utility (head/tail, grep, diff) to optimize token usage.",
  "main": "index.js",
  "scripts": {
    "test": "node index.js --file SKILL.md --mode smart --lines 10"
  },
  "dependencies": {},
  "keywords": [
    "read",
    "optimize",
    "grep",
    "diff"
  ],
  "author": "OpenClaw",
  "license": "MIT"
}
```

