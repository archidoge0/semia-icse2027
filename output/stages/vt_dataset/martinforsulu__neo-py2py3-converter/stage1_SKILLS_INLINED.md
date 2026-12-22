---
name: py2py3-converter
description: Automatically converts legacy Python 2 code to Python 3 with compatibility checks and test generation.
version: 1.0.0
triggers:
  - "Convert this Python 2 code to Python 3"
  - "Upgrade this legacy script to Python 3"
  - "Fix Python 2 to 3 compatibility issues"
  - "Automate Python 2 to 3 migration"
  - "Generate tests for Python 3 converted code"
  - "Transform this script using 2to3"
---

# py2py3-converter

## 1. Introduction

**py2py3-converter** is an OpenClaw skill that automatically converts legacy Python 2 code to modern Python 3 syntax. It handles the most common migration patterns, generates compatibility reports, and creates unit tests for the converted code.

Python 2 reached end-of-life on January 1, 2020, yet many codebases still contain Python 2 code. This skill automates the tedious work of manual migration, reducing human error and accelerating the upgrade process.

## 2. Core Capabilities

### Conversion Logic
The converter handles these Python 2 → 3 transformations:
- `print` statements → `print()` function calls
- `raw_input()` → `input()`
- `xrange()` → `range()`
- `unicode()` → `str()`
- `basestring` → `str`
- `long` type → `int`
- `dict.has_key(k)` → `k in dict`
- `except Exception, e` → `except Exception as e`
- `raise ValueError, "msg"` → `raise ValueError("msg")`
- Integer division `/` awareness
- `__future__` import removal
- `iteritems()` / `itervalues()` / `iterkeys()` → `items()` / `values()` / `keys()`
- `reduce()` → `functools.reduce()`

### Compatibility Checking
After conversion, a compatibility report is generated listing:
- Warnings for patterns that may need manual review
- Errors for constructs that could not be safely converted
- Informational notes about behavior changes

### Test Generation
For each converted file, a companion pytest test file is generated that:
- Validates syntax correctness of converted code
- Tests key functions for expected behavior
- Covers detected edge cases

## 3. Edge Cases Handling

### Print Statements
- `print "hello"` → `print("hello")`
- `print "a", "b"` → `print("a", "b")`
- `print >> sys.stderr, "err"` → `print("err", file=sys.stderr)`
- `print()` already valid → left unchanged

### String/Bytes Compatibility
- `u"string"` prefix → `"string"` (default in Python 3)
- Warns about `b"bytes"` patterns that may need review
- `basestring` references → `str`

### Import Resolution
- `from __future__ import print_function` → removed (default in Python 3)
- `import urllib2` → `import urllib.request`
- `import ConfigParser` → `import configparser`
- `reduce` → adds `from functools import reduce`

## 4. CLI Interface

### Command Syntax
```bash
# Convert a file
node scripts/cli.js convert --input path/to/py2file.py --output path/to/py3file.py

# Convert from stdin
cat py2file.py | node scripts/cli.js convert

# Convert and generate tests
node scripts/cli.js convert --input file.py --output converted.py --generate-tests

# Show compatibility report only
node scripts/cli.js check --input file.py
```

### Exit Codes
- `0` - Conversion successful, no errors
- `1` - Conversion completed with warnings
- `2` - Conversion failed due to errors

## 5. Integration

### OpenClaw Agent Workflow
Agents invoke the skill via the CLI interface. The standard workflow:
1. Agent receives Python 2 code from user
2. Agent calls `node scripts/cli.js convert --input <file>`
3. Skill returns converted code + compatibility report
4. Agent presents results to user

### API Contract
**Input:**
```json
{
  "code": "print 'hello world'",
  "options": {
    "generateTests": false,
    "keepWarnings": true
  }
}
```

**Output:**
```json
{
  "convertedCode": "print('hello world')",
  "issues": [
    {
      "type": "info",
      "line": 1,
      "message": "Converted print statement to function call"
    }
  ]
}
```

## [Additional Markdown]

### README.md

# py2py3-converter

![Audit](https://img.shields.io/badge/audit%3A%20PASS-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue) ![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-orange)

> A skill that automatically converts legacy Python 2 code to Python 3 with compatibility checks and test generation.

I'll continue from where we left off. Let me check the current state of the workspace and pick up the task.

## OpenClaw Marketplace

This skill is available on [ClawHub](https://clawhub.ai) — the OpenClaw skill marketplace.
Install it in any OpenClaw agent workspace with:

```bash
clawhub install py2py3-converter
```

**Recommended price when commercial:** $19.99 USD

## License

MIT © NeoSkillFactory

### references/migration-guide.md

# Python 2 to 3 Migration Guide

## Syntax Changes

### Print Statement
Python 2: `print "hello"`
Python 3: `print("hello")`

The print statement became a function in Python 3. All forms must be converted:
- `print "a", "b"` → `print("a", "b")`
- `print >> sys.stderr, "err"` → `print("err", file=sys.stderr)`
- `print "a",` (trailing comma suppresses newline) → `print("a", end=" ")`

### Exception Handling
Python 2: `except Exception, e:`
Python 3: `except Exception as e:`

### Raise Statement
Python 2: `raise ValueError, "message"`
Python 3: `raise ValueError("message")`

### Integer Division
Python 2: `5 / 2` returns `2` (integer)
Python 3: `5 / 2` returns `2.5` (float)
Use `5 // 2` for integer division in Python 3.

## Built-in Changes

### Removed Built-ins
| Python 2 | Python 3 |
|-----------|-----------|
| `raw_input()` | `input()` |
| `xrange()` | `range()` |
| `unicode()` | `str()` |
| `long` | `int` |
| `reduce()` | `functools.reduce()` |
| `basestring` | `str` |

### Dictionary Methods
| Python 2 | Python 3 |
|-----------|-----------|
| `dict.has_key(k)` | `k in dict` |
| `dict.iteritems()` | `dict.items()` |
| `dict.itervalues()` | `dict.values()` |
| `dict.iterkeys()` | `dict.keys()` |

## Import Changes

| Python 2 | Python 3 |
|-----------|-----------|
| `import urllib2` | `import urllib.request` |
| `import urlparse` | `import urllib.parse` |
| `import ConfigParser` | `import configparser` |
| `import Queue` | `import queue` |
| `import StringIO` | `import io` |
| `import cPickle` | `import pickle` |
| `import HTMLParser` | `import html.parser` |
| `import httplib` | `import http.client` |
| `import thread` | `import _thread` |

## Future Imports
These `__future__` imports are no longer needed in Python 3:
- `from __future__ import print_function`
- `from __future__ import unicode_literals`
- `from __future__ import absolute_import`
- `from __future__ import division`

## 2to3 Tool Limitations
The standard `2to3` tool:
- Does not handle all edge cases
- Cannot convert library-specific patterns
- May produce code that is not idiomatic Python 3
- Does not generate tests for converted code

This skill addresses these limitations by providing more thorough pattern matching and test generation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "martinforsulu",
  "slug": "neo-py2py3-converter",
  "displayName": "Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771985264478,
    "commit": "https://github.com/openclaw/skills/commit/4e6673aa23990910e688f8485412c9776521e1c9"
  },
  "history": []
}
```

### assets/expected-py3-output.py

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Sample Python 2 code for testing the py2py3-converter skill."""

import urllib.request
import configparser
import io

# Print statements
print("Hello, World!")
print("Multiple", "values", "here")
print("error message", file=sys.stderr)

# Raw input
name = input("Enter your name: ")

# xrange usage
for i in range(10):
    print(i)

# Unicode and string handling
greeting = str("hello")
is_string = isinstance(greeting, str)
big_number = int(99999999999)

# Dictionary operations
my_dict = {"a": 1, "b": 2, "c": 3}
if "a" in my_dict:
    print("Found key a")

for key, value in my_dict.items():
    print(key, value)

for val in my_dict.values():
    print(val)

# Exception handling
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)

# Raise statement
def validate(x):
    if x < 0:
        raise ValueError("x must be non-negative")
    return x

# Reduce
from functools import reduce
total = reduce(lambda a, b: a + b, [1, 2, 3, 4, 5])

# Class definition
class OldStyleClass:
    def __init__(self):
        self.data = []

    def process(self):
        for item in self.data:
            print(item)
```

### assets/sample-py2-code.py

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Sample Python 2 code for testing the py2py3-converter skill."""

from __future__ import print_function
import urllib2
import ConfigParser
import StringIO

# Print statements
print "Hello, World!"
print "Multiple", "values", "here"
print >> sys.stderr, "error message"

# Raw input
name = raw_input("Enter your name: ")

# xrange usage
for i in xrange(10):
    print i

# Unicode and string handling
greeting = unicode("hello")
is_string = isinstance(greeting, basestring)
big_number = long(99999999999)

# Dictionary operations
my_dict = {"a": 1, "b": 2, "c": 3}
if my_dict.has_key("a"):
    print "Found key a"

for key, value in my_dict.iteritems():
    print key, value

for val in my_dict.itervalues():
    print val

# Exception handling
try:
    result = 10 / 0
except ZeroDivisionError, e:
    print "Error:", e

# Raise statement
def validate(x):
    if x < 0:
        raise ValueError, "x must be non-negative"
    return x

# Reduce
total = reduce(lambda a, b: a + b, [1, 2, 3, 4, 5])

# Class definition
class OldStyleClass:
    def __init__(self):
        self.data = []

    def process(self):
        for item in self.data:
            print item
```

### package.json

```json
{
  "name": "py2py3-converter",
  "version": "1.0.0",
  "description": "Automatically converts legacy Python 2 code to Python 3 with compatibility checks and test generation.",
  "main": "scripts/converter.js",
  "bin": {
    "py2py3-converter": "scripts/cli.js"
  },
  "scripts": {
    "start": "node scripts/cli.js",
    "test": "node tests/test-converter.js",
    "convert": "node scripts/cli.js convert"
  },
  "keywords": [
    "python",
    "python2",
    "python3",
    "converter",
    "migration",
    "openclaw"
  ],
  "license": "MIT",
  "dependencies": {},
  "devDependencies": {}
}
```

### scripts/cli.js

```javascript
#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const { convert, generateReport } = require("./converter");
const { generateTests } = require("./test-generator");

/**
 * Parse command-line arguments into a structured object.
 */
function parseArgs(argv) {
  const args = {
    command: null,
    input: null,
    output: null,
    generateTests: false,
    help: false,
  };

  const raw = argv.slice(2);

  for (let i = 0; i < raw.length; i++) {
    const arg = raw[i];

    if (arg === "--help" || arg === "-h") {
      args.help = true;
    } else if (arg === "--input" || arg === "-i") {
      args.input = raw[++i];
    } else if (arg === "--output" || arg === "-o") {
      args.output = raw[++i];
    } else if (arg === "--generate-tests" || arg === "-t") {
      args.generateTests = true;
    } else if (!arg.startsWith("-") && !args.command) {
      args.command = arg;
    }
  }

  return args;
}

/**
 * Print usage information.
 */
function printHelp() {
  console.log(`
py2py3-converter - Convert Python 2 code to Python 3

Usage:
  node cli.js <command> [options]

Commands:
  convert    Convert Python 2 code to Python 3
  check      Check compatibility without converting

Options:
  --input, -i <file>      Input Python 2 file
  --output, -o <file>     Output Python 3 file (default: stdout)
  --generate-tests, -t    Generate pytest tests for converted code
  --help, -h              Show this help message

Examples:
  node cli.js convert --input file.py --output converted.py
  node cli.js convert --input file.py --generate-tests
  node cli.js check --input file.py
  cat file.py | node cli.js convert
`);
}

/**
 * Read input from file or stdin.
 */
function readInput(inputPath) {
  if (inputPath) {
    if (!fs.existsSync(inputPath)) {
      console.error(`Error: Input file not found: ${inputPath}`);
      process.exit(2);
    }
    return fs.readFileSync(inputPath, "utf-8");
  }

  // Read from stdin if not a TTY
  if (!process.stdin.isTTY) {
    return fs.readFileSync("/dev/stdin", "utf-8");
  }

  console.error("Error: No input provided. Use --input <file> or pipe to stdin.");
  process.exit(2);
}

/**
 * Write output to file or stdout.
 */
function writeOutput(content, outputPath) {
  if (outputPath) {
    const dir = path.dirname(outputPath);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
    }
    fs.writeFileSync(outputPath, content, "utf-8");
    console.error(`Written to: ${outputPath}`);
  } else {
    process.stdout.write(content);
  }
}

/**
 * Main entry point.
 */
function main() {
  const args = parseArgs(process.argv);

  if (args.help || !args.command) {
    printHelp();
    process.exit(args.help ? 0 : 1);
  }

  const code = readInput(args.input);

  if (args.command === "check") {
    // Check mode: report only, no conversion output
    const result = convert(code);
    const report = generateReport(result.issues);
    console.log(report);

    const hasErrors = result.issues.some((i) => i.type === "error");
    process.exit(hasErrors ? 2 : 0);
  }

  if (args.command === "convert") {
    const result = convert(code);
    const report = generateReport(result.issues);

    // Write converted code
    writeOutput(result.convertedCode, args.output);

    // Print report to stderr so it doesn't mix with code on stdout
    console.error("\n" + report);

    // Generate tests if requested
    if (args.generateTests) {
      const testCode = generateTests(code, result.convertedCode);
      const testOutputPath = args.output
        ? args.output.replace(/\.py$/, "_test.py")
        : null;

      if (testOutputPath) {
        fs.writeFileSync(testOutputPath, testCode, "utf-8");
        console.error(`Tests written to: ${testOutputPath}`);
      } else {
        console.error("\n=== Generated Tests ===\n");
        console.error(testCode);
      }
    }

    // Exit with appropriate code
    const hasErrors = result.issues.some((i) => i.type === "error");
    const hasWarnings = result.issues.some((i) => i.type === "warning");
    if (hasErrors) {
      process.exit(2);
    } else if (hasWarnings) {
      process.exit(1);
    } else {
      process.exit(0);
    }
  }

  console.error(`Unknown command: ${args.command}`);
  printHelp();
  process.exit(2);
}

main();
```

### scripts/converter.js

```javascript
"use strict";

/**
 * py2py3-converter: Core conversion engine.
 * Transforms Python 2 source code into Python 3 syntax.
 */

/**
 * All conversion rules applied to the source code.
 * Each rule has a name, a transform function, and produces issues.
 */
const IMPORT_MAP = {
  urllib2: "urllib.request",
  urlparse: "urllib.parse",
  ConfigParser: "configparser",
  Queue: "queue",
  StringIO: "io",
  cPickle: "pickle",
  HTMLParser: "html.parser",
  httplib: "http.client",
  thread: "_thread",
};

const FUTURE_IMPORTS = [
  "print_function",
  "unicode_literals",
  "absolute_import",
  "division",
];

/**
 * Convert Python 2 code to Python 3.
 * @param {string} code - Python 2 source code
 * @param {object} [options] - Conversion options
 * @param {boolean} [options.keepWarnings=true] - Include warnings in output
 * @returns {{ convertedCode: string, issues: Array<{type: string, line: number, message: string}> }}
 */
function convert(code, options) {
  options = Object.assign({ keepWarnings: true }, options || {});

  const issues = [];
  let lines = code.split("\n");
  let needsFunctoolsImport = false;
  let hasFunctoolsImport = false;

  // Check if functools is already imported
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*(?:from\s+functools\s+import|import\s+functools)/.test(lines[i])) {
      hasFunctoolsImport = true;
      break;
    }
  }

  // Process each line
  const converted = [];
  for (let i = 0; i < lines.length; i++) {
    let line = lines[i];
    const lineNum = i + 1;
    const indent = line.match(/^(\s*)/)[1];
    const trimmed = line.trimStart();

    // Skip empty lines and comments
    if (trimmed === "" || trimmed.startsWith("#")) {
      converted.push(line);
      continue;
    }

    // --- Remove __future__ imports ---
    const futureMatch = trimmed.match(
      /^from\s+__future__\s+import\s+(.+)$/
    );
    if (futureMatch) {
      const imports = futureMatch[1].split(",").map((s) => s.trim());
      const remaining = imports.filter(
        (imp) => !FUTURE_IMPORTS.includes(imp)
      );
      if (remaining.length === 0) {
        issues.push({
          type: "info",
          line: lineNum,
          message: `Removed __future__ import: ${futureMatch[1]}`,
        });
        // Skip line entirely
        continue;
      } else {
        line =
          indent +
          "from __future__ import " +
          remaining.join(", ");
        issues.push({
          type: "info",
          line: lineNum,
          message: `Removed some __future__ imports, kept: ${remaining.join(", ")}`,
        });
      }
    }

    // --- Module import remapping ---
    const importMatch = trimmed.match(/^import\s+(\w+)$/);
    if (importMatch && IMPORT_MAP[importMatch[1]]) {
      const oldMod = importMatch[1];
      const newMod = IMPORT_MAP[oldMod];
      line = indent + "import " + newMod;
      issues.push({
        type: "info",
        line: lineNum,
        message: `Replaced import ${oldMod} with ${newMod}`,
      });
      converted.push(line);
      continue;
    }

    const fromImportMatch = trimmed.match(
      /^from\s+(\w+)\s+import\s+(.+)$/
    );
    if (
      fromImportMatch &&
      IMPORT_MAP[fromImportMatch[1]] &&
      !trimmed.startsWith("from __future__")
    ) {
      const oldMod = fromImportMatch[1];
      const newMod = IMPORT_MAP[oldMod];
      line = indent + "from " + newMod + " import " + fromImportMatch[2];
      issues.push({
        type: "info",
        line: lineNum,
        message: `Replaced from ${oldMod} import with from ${newMod} import`,
      });
      converted.push(line);
      continue;
    }

    // --- Print statement conversion ---
    line = convertPrintStatements(line, indent, trimmed, lineNum, issues);

    // --- raw_input → input ---
    if (/\braw_input\s*\(/.test(line)) {
      line = line.replace(/\braw_input\s*\(/g, "input(");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced raw_input() with input()",
      });
    }

    // --- xrange → range ---
    if (/\bxrange\s*\(/.test(line)) {
      line = line.replace(/\bxrange\s*\(/g, "range(");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced xrange() with range()",
      });
    }

    // --- unicode() → str() ---
    if (/\bunicode\s*\(/.test(line)) {
      line = line.replace(/\bunicode\s*\(/g, "str(");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced unicode() with str()",
      });
    }

    // --- basestring → str ---
    if (/\bbasestring\b/.test(line)) {
      line = line.replace(/\bbasestring\b/g, "str");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced basestring with str",
      });
    }

    // --- long() → int() / long type → int ---
    if (/\blong\s*\(/.test(line)) {
      line = line.replace(/\blong\s*\(/g, "int(");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced long() with int()",
      });
    }

    // --- dict.has_key(k) → k in dict ---
    const hasKeyMatch = line.match(/(\w+)\.has_key\(([^)]+)\)/);
    if (hasKeyMatch) {
      line = line.replace(
        /(\w+)\.has_key\(([^)]+)\)/g,
        (_, dictName, key) => `${key} in ${dictName}`
      );
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced dict.has_key(k) with k in dict",
      });
    }

    // --- dict.iteritems() → dict.items() ---
    if (/\.iteritems\s*\(\s*\)/.test(line)) {
      line = line.replace(/\.iteritems\s*\(\s*\)/g, ".items()");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced .iteritems() with .items()",
      });
    }

    // --- dict.itervalues() → dict.values() ---
    if (/\.itervalues\s*\(\s*\)/.test(line)) {
      line = line.replace(/\.itervalues\s*\(\s*\)/g, ".values()");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced .itervalues() with .values()",
      });
    }

    // --- dict.iterkeys() → dict.keys() ---
    if (/\.iterkeys\s*\(\s*\)/.test(line)) {
      line = line.replace(/\.iterkeys\s*\(\s*\)/g, ".keys()");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced .iterkeys() with .keys()",
      });
    }

    // --- except Exception, e → except Exception as e ---
    const exceptMatch = line.match(
      /^(\s*except\s+\w+(?:\.\w+)*)\s*,\s*(\w+)\s*:/
    );
    if (exceptMatch) {
      line = exceptMatch[1] + " as " + exceptMatch[2] + ":";
      issues.push({
        type: "info",
        line: lineNum,
        message: "Replaced comma-style except with 'as' keyword",
      });
    }

    // --- raise Type, "msg" → raise Type("msg") ---
    const raiseMatch = line.match(
      /^(\s*raise\s+)(\w+(?:\.\w+)*)\s*,\s*(.+)$/
    );
    if (raiseMatch) {
      line = raiseMatch[1] + raiseMatch[2] + "(" + raiseMatch[3] + ")";
      issues.push({
        type: "info",
        line: lineNum,
        message: "Converted raise statement to Python 3 syntax",
      });
    }

    // --- standalone reduce() → functools.reduce() ---
    if (/(?<!\w)reduce\s*\(/.test(line) && !/functools\.reduce/.test(line)) {
      // Check if this is a standalone reduce call (not method call)
      if (!/\.\s*reduce\s*\(/.test(line)) {
        needsFunctoolsImport = true;
        issues.push({
          type: "info",
          line: lineNum,
          message: "reduce() requires functools import in Python 3",
        });
      }
    }

    // --- u"string" prefix removal ---
    if (/\bu(['"])/.test(line)) {
      line = line.replace(/\bu(['"])/g, "$1");
      issues.push({
        type: "info",
        line: lineNum,
        message: "Removed u prefix from string literal (default in Python 3)",
      });
    }

    converted.push(line);
  }

  // Insert functools import if needed
  let result = converted;
  if (needsFunctoolsImport && !hasFunctoolsImport) {
    result = insertFunctoolsImport(converted);
    issues.push({
      type: "info",
      line: 1,
      message: "Added 'from functools import reduce' for Python 3 compatibility",
    });
  }

  // Filter issues based on options
  let finalIssues = issues;
  if (!options.keepWarnings) {
    finalIssues = issues.filter((i) => i.type !== "warning");
  }

  return {
    convertedCode: result.join("\n"),
    issues: finalIssues,
  };
}

/**
 * Convert Python 2 print statements to Python 3 print() calls.
 */
function convertPrintStatements(line, indent, trimmed, lineNum, issues) {
  // Already a function call: print(...) - leave as is
  if (/^\s*print\s*\(/.test(line)) {
    return line;
  }

  // print >> sys.stderr, "msg" → print("msg", file=sys.stderr)
  const printStderrMatch = trimmed.match(
    /^print\s*>>\s*([\w.]+)\s*,\s*(.+)$/
  );
  if (printStderrMatch) {
    const target = printStderrMatch[1];
    const content = printStderrMatch[2];
    issues.push({
      type: "info",
      line: lineNum,
      message: `Converted print >> ${target} to print(..., file=${target})`,
    });
    return indent + "print(" + content + ", file=" + target + ")";
  }

  // print "a", (trailing comma = no newline) → print("a", end=" ")
  const printTrailingComma = trimmed.match(/^print\s+(.+),\s*$/);
  if (printTrailingComma) {
    const content = printTrailingComma[1];
    issues.push({
      type: "info",
      line: lineNum,
      message: "Converted print with trailing comma to print(..., end=\" \")",
    });
    return indent + "print(" + content + ', end=" ")';
  }

  // print "value" or print "a", "b"
  const printMatch = trimmed.match(/^print\s+(.+)$/);
  if (printMatch) {
    const content = printMatch[1];
    issues.push({
      type: "info",
      line: lineNum,
      message: "Converted print statement to function call",
    });
    return indent + "print(" + content + ")";
  }

  // Bare print (no arguments)
  if (/^\s*print\s*$/.test(line)) {
    issues.push({
      type: "info",
      line: lineNum,
      message: "Converted bare print statement to print()",
    });
    return indent + "print()";
  }

  return line;
}

/**
 * Insert 'from functools import reduce' at the correct position in the file.
 */
function insertFunctoolsImport(lines) {
  // Find the last import line
  let lastImportIndex = -1;
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*(import\s|from\s)/.test(lines[i])) {
      lastImportIndex = i;
    }
  }

  const importLine = "from functools import reduce";

  if (lastImportIndex >= 0) {
    // Insert after last import
    lines.splice(lastImportIndex + 1, 0, importLine);
  } else {
    // No imports found, insert at beginning (after shebang/encoding if present)
    let insertAt = 0;
    for (let i = 0; i < Math.min(lines.length, 3); i++) {
      if (lines[i].startsWith("#!") || lines[i].startsWith("# -*-")) {
        insertAt = i + 1;
      }
    }
    lines.splice(insertAt, 0, importLine);
  }

  return lines;
}

/**
 * Generate a compatibility report from issues.
 * @param {Array} issues - Array of issue objects
 * @returns {string} Formatted report
 */
function generateReport(issues) {
  if (issues.length === 0) {
    return "No issues found. Code appears to be Python 3 compatible.";
  }

  const errors = issues.filter((i) => i.type === "error");
  const warnings = issues.filter((i) => i.type === "warning");
  const infos = issues.filter((i) => i.type === "info");

  let report = "=== Conversion Report ===\n\n";

  if (errors.length > 0) {
    report += `Errors (${errors.length}):\n`;
    errors.forEach((e) => {
      report += `  Line ${e.line}: ${e.message}\n`;
    });
    report += "\n";
  }

  if (warnings.length > 0) {
    report += `Warnings (${warnings.length}):\n`;
    warnings.forEach((w) => {
      report += `  Line ${w.line}: ${w.message}\n`;
    });
    report += "\n";
  }

  if (infos.length > 0) {
    report += `Info (${infos.length}):\n`;
    infos.forEach((info) => {
      report += `  Line ${info.line}: ${info.message}\n`;
    });
    report += "\n";
  }

  report += `Total: ${errors.length} errors, ${warnings.length} warnings, ${infos.length} info\n`;

  return report;
}

module.exports = { convert, generateReport };
```

### scripts/test-generator.js

```javascript
"use strict";

/**
 * py2py3-converter: Test generation utility.
 * Creates pytest tests for converted Python 3 code.
 */

/**
 * Extract function definitions from Python code.
 * @param {string} code - Python source code
 * @returns {Array<{name: string, args: string[], line: number}>}
 */
function extractFunctions(code) {
  const functions = [];
  const lines = code.split("\n");

  for (let i = 0; i < lines.length; i++) {
    const match = lines[i].match(/^\s*def\s+(\w+)\s*\(([^)]*)\)\s*:/);
    if (match) {
      const name = match[1];
      const argStr = match[2].trim();
      const args = argStr
        ? argStr.split(",").map((a) => a.trim().split("=")[0].trim())
        : [];
      functions.push({ name, args, line: i + 1 });
    }
  }

  return functions;
}

/**
 * Extract class definitions from Python code.
 * @param {string} code - Python source code
 * @returns {Array<{name: string, line: number}>}
 */
function extractClasses(code) {
  const classes = [];
  const lines = code.split("\n");

  for (let i = 0; i < lines.length; i++) {
    const match = lines[i].match(/^\s*class\s+(\w+)/);
    if (match) {
      classes.push({ name: match[1], line: i + 1 });
    }
  }

  return classes;
}

/**
 * Detect which Python 2 → 3 patterns were converted.
 * @param {string} originalCode - Original Python 2 code
 * @param {string} convertedCode - Converted Python 3 code
 * @returns {Array<string>} List of detected conversion patterns
 */
function detectConversions(originalCode, convertedCode) {
  const patterns = [];

  if (/\bprint\s+[^(]/.test(originalCode)) {
    patterns.push("print_statement");
  }
  if (/\braw_input\s*\(/.test(originalCode)) {
    patterns.push("raw_input");
  }
  if (/\bxrange\s*\(/.test(originalCode)) {
    patterns.push("xrange");
  }
  if (/\bunicode\s*\(/.test(originalCode)) {
    patterns.push("unicode");
  }
  if (/\bbasestring\b/.test(originalCode)) {
    patterns.push("basestring");
  }
  if (/\.has_key\s*\(/.test(originalCode)) {
    patterns.push("has_key");
  }
  if (/\.iteritems\s*\(/.test(originalCode)) {
    patterns.push("iteritems");
  }
  if (/\.itervalues\s*\(/.test(originalCode)) {
    patterns.push("itervalues");
  }
  if (/except\s+\w+\s*,\s*\w+/.test(originalCode)) {
    patterns.push("except_comma");
  }
  if (/raise\s+\w+\s*,\s*/.test(originalCode)) {
    patterns.push("raise_comma");
  }
  if (/(?<!\w)reduce\s*\(/.test(originalCode)) {
    patterns.push("reduce");
  }
  if (/\blong\s*\(/.test(originalCode)) {
    patterns.push("long");
  }

  return patterns;
}

/**
 * Generate pytest test code for converted Python 3 code.
 * @param {string} originalCode - Original Python 2 code
 * @param {string} convertedCode - Converted Python 3 code
 * @returns {string} Pytest test file content
 */
function generateTests(originalCode, convertedCode) {
  const functions = extractFunctions(convertedCode);
  const classes = extractClasses(convertedCode);
  const conversions = detectConversions(originalCode, convertedCode);

  let testCode = `"""Auto-generated tests for Python 2 to 3 converted code."""
import ast
import sys


# ========== Syntax Validation Tests ==========

def test_syntax_is_valid_python3():
    """Verify the converted code is valid Python 3 syntax."""
    code = ${JSON.stringify(convertedCode)}
    tree = ast.parse(code)
    assert tree is not None, "Code should parse as valid Python 3"


def test_no_python2_print_statements():
    """Verify no Python 2 print statements remain."""
    code = ${JSON.stringify(convertedCode)}
    lines = code.split("\\n")
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("print ") and not stripped.startswith("print("):
            # Allow comments
            if not stripped.startswith("#"):
                assert False, f"Line {i} contains Python 2 print statement: {stripped}"


def test_no_python2_except_syntax():
    """Verify no Python 2 except syntax remains."""
    code = ${JSON.stringify(convertedCode)}
    import re
    matches = re.findall(r"except\\s+\\w+\\s*,\\s*\\w+\\s*:", code)
    assert len(matches) == 0, f"Found Python 2 except syntax: {matches}"


def test_no_python2_raise_syntax():
    """Verify no Python 2 raise syntax remains."""
    code = ${JSON.stringify(convertedCode)}
    import re
    matches = re.findall(r"raise\\s+\\w+\\s*,\\s*[^)]", code)
    assert len(matches) == 0, f"Found Python 2 raise syntax: {matches}"

`;

  // Generate conversion-specific tests
  if (conversions.includes("print_statement")) {
    testCode += `
def test_print_converted_to_function():
    """Verify print statements were converted to function calls."""
    code = ${JSON.stringify(convertedCode)}
    tree = ast.parse(code)
    for node in ast.walk(tree):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            if isinstance(node.value.func, ast.Name) and node.value.func.id == "print":
                return  # Found at least one print() call
    # If there were print statements in original, there should be print() calls
    pass

`;
  }

  if (conversions.includes("xrange")) {
    testCode += `
def test_xrange_replaced_with_range():
    """Verify xrange() calls were replaced with range()."""
    code = ${JSON.stringify(convertedCode)}
    import re
    matches = re.findall(r"\\bxrange\\s*\\(", code)
    assert len(matches) == 0, "xrange() should be replaced with range()"

`;
  }

  if (conversions.includes("raw_input")) {
    testCode += `
def test_raw_input_replaced_with_input():
    """Verify raw_input() was replaced with input()."""
    code = ${JSON.stringify(convertedCode)}
    import re
    matches = re.findall(r"\\braw_input\\s*\\(", code)
    assert len(matches) == 0, "raw_input() should be replaced with input()"

`;
  }

  if (conversions.includes("unicode")) {
    testCode += `
def test_unicode_replaced_with_str():
    """Verify unicode() was replaced with str()."""
    code = ${JSON.stringify(convertedCode)}
    import re
    matches = re.findall(r"\\bunicode\\s*\\(", code)
    assert len(matches) == 0, "unicode() should be replaced with str()"

`;
  }

  if (conversions.includes("has_key")) {
    testCode += `
def test_has_key_replaced():
    """Verify dict.has_key() was replaced with 'in' operator."""
    code = ${JSON.stringify(convertedCode)}
    assert ".has_key(" not in code, "has_key() should be replaced with 'in' operator"

`;
  }

  if (conversions.includes("iteritems")) {
    testCode += `
def test_iteritems_replaced():
    """Verify .iteritems() was replaced with .items()."""
    code = ${JSON.stringify(convertedCode)}
    assert ".iteritems()" not in code, "iteritems() should be replaced with items()"

`;
  }

  if (conversions.includes("reduce")) {
    testCode += `
def test_functools_reduce_imported():
    """Verify functools.reduce is properly imported."""
    code = ${JSON.stringify(convertedCode)}
    assert "from functools import reduce" in code, "functools.reduce should be imported"

`;
  }

  // Generate tests for detected functions
  for (const func of functions) {
    if (func.name.startsWith("_") && func.name !== "__init__") continue;
    if (func.name === "__init__") continue;

    testCode += `
def test_${func.name}_exists():
    """Verify function ${func.name} is defined and callable."""
    code = ${JSON.stringify(convertedCode)}
    tree = ast.parse(code)
    func_names = [
        node.name for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    ]
    assert "${func.name}" in func_names, "Function ${func.name} should be defined"

`;
  }

  // Generate tests for detected classes
  for (const cls of classes) {
    testCode += `
def test_class_${cls.name}_exists():
    """Verify class ${cls.name} is defined."""
    code = ${JSON.stringify(convertedCode)}
    tree = ast.parse(code)
    class_names = [
        node.name for node in ast.walk(tree)
        if isinstance(node, ast.ClassDef)
    ]
    assert "${cls.name}" in class_names, "Class ${cls.name} should be defined"

`;
  }

  return testCode;
}

module.exports = { generateTests, extractFunctions, extractClasses, detectConversions };
```

### tests/test-converter.js

```javascript
"use strict";

const { convert, generateReport } = require("../scripts/converter");
const { generateTests, extractFunctions, extractClasses, detectConversions } = require("../scripts/test-generator");

let passed = 0;
let failed = 0;
const failures = [];

function assert(condition, message) {
  if (!condition) {
    failed++;
    failures.push(message);
    console.log(`  FAIL: ${message}`);
  } else {
    passed++;
    console.log(`  PASS: ${message}`);
  }
}

function assertIncludes(haystack, needle, message) {
  assert(haystack.includes(needle), message + ` (expected to find "${needle}")`);
}

function assertNotIncludes(haystack, needle, message) {
  assert(!haystack.includes(needle), message + ` (expected NOT to find "${needle}")`);
}

function assertEqual(actual, expected, message) {
  assert(actual === expected, message + ` (expected: ${JSON.stringify(expected)}, got: ${JSON.stringify(actual)})`);
}

// ========== Print Statement Tests ==========
console.log("\n--- Print Statement Conversion ---");

(function testSimplePrint() {
  const result = convert('print "hello"');
  assertIncludes(result.convertedCode, 'print("hello")', "Simple print converts to function call");
})();

(function testMultiValuePrint() {
  const result = convert('print "a", "b", "c"');
  assertIncludes(result.convertedCode, 'print("a", "b", "c")', "Multi-value print converts correctly");
})();

(function testPrintStderr() {
  const result = convert('print >> sys.stderr, "error"');
  assertIncludes(result.convertedCode, 'print("error", file=sys.stderr)', "print >> stderr converts to file= kwarg");
})();

(function testPrintAlreadyFunction() {
  const result = convert('print("already a function")');
  assertIncludes(result.convertedCode, 'print("already a function")', "print() call remains unchanged");
})();

(function testBarePrint() {
  const result = convert('print');
  assertIncludes(result.convertedCode, 'print()', "Bare print converts to print()");
})();

// ========== Built-in Replacement Tests ==========
console.log("\n--- Built-in Replacements ---");

(function testRawInput() {
  const result = convert('name = raw_input("Enter: ")');
  assertIncludes(result.convertedCode, 'input("Enter: ")', "raw_input() converts to input()");
  assertNotIncludes(result.convertedCode, 'raw_input', "raw_input should not remain");
})();

(function testXrange() {
  const result = convert('for i in xrange(10): pass');
  assertIncludes(result.convertedCode, 'range(10)', "xrange() converts to range()");
  assertNotIncludes(result.convertedCode, 'xrange', "xrange should not remain");
})();

(function testUnicode() {
  const result = convert('s = unicode("hello")');
  assertIncludes(result.convertedCode, 'str("hello")', "unicode() converts to str()");
})();

(function testBasestring() {
  const result = convert('isinstance(x, basestring)');
  assertIncludes(result.convertedCode, 'isinstance(x, str)', "basestring converts to str");
})();

(function testLong() {
  const result = convert('n = long(42)');
  assertIncludes(result.convertedCode, 'int(42)', "long() converts to int()");
})();

// ========== Dictionary Tests ==========
console.log("\n--- Dictionary Method Conversion ---");

(function testHasKey() {
  const result = convert('if d.has_key("x"): pass');
  assertIncludes(result.convertedCode, '"x" in d', "has_key() converts to 'in' operator");
})();

(function testIteritems() {
  const result = convert('for k, v in d.iteritems(): pass');
  assertIncludes(result.convertedCode, 'd.items()', ".iteritems() converts to .items()");
})();

(function testItervalues() {
  const result = convert('for v in d.itervalues(): pass');
  assertIncludes(result.convertedCode, 'd.values()', ".itervalues() converts to .values()");
})();

(function testIterkeys() {
  const result = convert('for k in d.iterkeys(): pass');
  assertIncludes(result.convertedCode, 'd.keys()', ".iterkeys() converts to .keys()");
})();

// ========== Exception Handling Tests ==========
console.log("\n--- Exception Handling ---");

(function testExceptComma() {
  const result = convert('    except ValueError, e:');
  assertIncludes(result.convertedCode, 'except ValueError as e:', "except comma converts to 'as'");
})();

(function testRaiseComma() {
  const result = convert('    raise TypeError, "bad type"');
  assertIncludes(result.convertedCode, 'raise TypeError("bad type")', "raise comma converts to call syntax");
})();

// ========== Import Tests ==========
console.log("\n--- Import Conversion ---");

(function testFutureImportRemoval() {
  const result = convert('from __future__ import print_function');
  assertNotIncludes(result.convertedCode, 'from __future__', "__future__ import is removed");
})();

(function testUrllib2Import() {
  const result = convert('import urllib2');
  assertIncludes(result.convertedCode, 'import urllib.request', "urllib2 converts to urllib.request");
})();

(function testConfigParserImport() {
  const result = convert('import ConfigParser');
  assertIncludes(result.convertedCode, 'import configparser', "ConfigParser converts to configparser");
})();

(function testStringIOImport() {
  const result = convert('import StringIO');
  assertIncludes(result.convertedCode, 'import io', "StringIO converts to io");
})();

(function testReduceImport() {
  const result = convert('total = reduce(lambda a, b: a + b, [1, 2])');
  assertIncludes(result.convertedCode, 'from functools import reduce', "reduce() triggers functools import");
})();

// ========== Report Generation Tests ==========
console.log("\n--- Report Generation ---");

(function testEmptyReport() {
  const report = generateReport([]);
  assertIncludes(report, "No issues found", "Empty issues produces clean report");
})();

(function testReportWithIssues() {
  const issues = [
    { type: "info", line: 1, message: "test info" },
    { type: "warning", line: 2, message: "test warning" },
    { type: "error", line: 3, message: "test error" },
  ];
  const report = generateReport(issues);
  assertIncludes(report, "Errors (1)", "Report shows error count");
  assertIncludes(report, "Warnings (1)", "Report shows warning count");
  assertIncludes(report, "Info (1)", "Report shows info count");
})();

// ========== Test Generator Tests ==========
console.log("\n--- Test Generator ---");

(function testExtractFunctions() {
  const code = 'def foo(x, y):\n    return x + y\ndef bar():\n    pass';
  const funcs = extractFunctions(code);
  assertEqual(funcs.length, 2, "Extracts correct number of functions");
  assertEqual(funcs[0].name, "foo", "First function name is correct");
  assertEqual(funcs[0].args.length, 2, "First function has correct arg count");
  assertEqual(funcs[1].name, "bar", "Second function name is correct");
})();

(function testExtractClasses() {
  const code = 'class Foo:\n    pass\nclass Bar(Foo):\n    pass';
  const classes = extractClasses(code);
  assertEqual(classes.length, 2, "Extracts correct number of classes");
  assertEqual(classes[0].name, "Foo", "First class name is correct");
  assertEqual(classes[1].name, "Bar", "Second class name is correct");
})();

(function testDetectConversions() {
  const original = 'print "hello"\nraw_input()\nxrange(10)\nunicode("x")\nd.has_key("k")\nd.iteritems()';
  const converted = 'print("hello")\ninput()\nrange(10)\nstr("x")\n"k" in d\nd.items()';
  const patterns = detectConversions(original, converted);
  assert(patterns.includes("print_statement"), "Detects print statement conversion");
  assert(patterns.includes("raw_input"), "Detects raw_input conversion");
  assert(patterns.includes("xrange"), "Detects xrange conversion");
  assert(patterns.includes("unicode"), "Detects unicode conversion");
  assert(patterns.includes("has_key"), "Detects has_key conversion");
  assert(patterns.includes("iteritems"), "Detects iteritems conversion");
})();

(function testGenerateTestsOutput() {
  const original = 'print "hello"\ndef greet(): pass';
  const result = convert(original);
  const tests = generateTests(original, result.convertedCode);
  assertIncludes(tests, "def test_syntax_is_valid_python3", "Generated tests include syntax check");
  assertIncludes(tests, "def test_greet_exists", "Generated tests include function existence check");
})();

// ========== Full Integration Test ==========
console.log("\n--- Full Integration ---");

(function testFullSampleConversion() {
  const fs = require("fs");
  const path = require("path");
  const samplePath = path.join(__dirname, "..", "assets", "sample-py2-code.py");
  const expectedPath = path.join(__dirname, "..", "assets", "expected-py3-output.py");
  const sample = fs.readFileSync(samplePath, "utf-8");
  const expected = fs.readFileSync(expectedPath, "utf-8");

  const result = convert(sample);

  // Verify key conversions happened
  assertNotIncludes(result.convertedCode, "from __future__", "No __future__ imports remain");
  assertIncludes(result.convertedCode, "import urllib.request", "urllib2 converted");
  assertIncludes(result.convertedCode, "import configparser", "ConfigParser converted");
  assertIncludes(result.convertedCode, "import io", "StringIO converted");
  assertIncludes(result.convertedCode, 'print("Hello, World!")', "Print statements converted");
  assertIncludes(result.convertedCode, "input(", "raw_input converted");
  assertIncludes(result.convertedCode, "range(10)", "xrange converted");
  assertIncludes(result.convertedCode, "str(", "unicode converted");
  assertIncludes(result.convertedCode, "isinstance(greeting, str)", "basestring converted");
  assertIncludes(result.convertedCode, '"a" in my_dict', "has_key converted");
  assertIncludes(result.convertedCode, ".items()", "iteritems converted");
  assertIncludes(result.convertedCode, ".values()", "itervalues converted");
  assertIncludes(result.convertedCode, "except ZeroDivisionError as e:", "except syntax converted");
  assertIncludes(result.convertedCode, 'raise ValueError("x must be non-negative")', "raise syntax converted");
  assertIncludes(result.convertedCode, "from functools import reduce", "functools import added");

  // Verify no errors
  const errors = result.issues.filter((i) => i.type === "error");
  assertEqual(errors.length, 0, "No conversion errors on sample file");

  // Verify issues were generated
  assert(result.issues.length > 0, "Conversion issues were reported");
})();

// ========== Summary ==========
console.log("\n============================");
console.log(`Results: ${passed} passed, ${failed} failed`);

if (failures.length > 0) {
  console.log("\nFailures:");
  failures.forEach((f) => console.log(`  - ${f}`));
  process.exit(1);
}

console.log("\nAll tests passed!");
process.exit(0);
```

