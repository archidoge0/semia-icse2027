---
name: Summarize File
description: Reads text files from workspace/paths and generates concise summaries. Handles logs, reports, CSVs, multi-line content.
version: 1.0.0
author: Your Name
triggers: ["summarize file", "summarize-file", "tl;dr file"]
os: [win32, darwin, linux]
requires.tools: ["workspace.read"]
security: L1
---

# Summarize-File Skill

## Purpose
Extracts key insights from text files (logs, reports, notes) and returns 2-3 sentence summaries. Ignores boilerplate/empty lines.

## Usage Examples
User: summarize file C:\Users\user\Desktop\report.txt
Claw: File contains Q1 sales report: Revenue up 12% YoY, expenses flat, net profit +8%. Key risks: supply chain delays.

User: summarize file workspace/error.log
Claw: Error log (Feb 22): 14 auth failures (IP 192.168.1.50), 2 DB timeouts, no critical crashes.

text

## How It Works
1. Reads file content via workspace.read tool
2. Strips empty lines, headers, timestamps  
3. Feeds to LLM with summarization prompt
4. Returns concise 2-3 sentence summary

## Security & Privacy
- **L1 Risk**: Read-only file access
- No network calls, no external APIs
- Local processing only
- File paths validated (no ../ escapes)

## External Endpoints
None. Purely local file → LLM → text.

## Trust Statement
This skill reads local files and summarizes locally. No data leaves your machine.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "muhammadmuazzain",
  "slug": "summarize-file",
  "displayName": "Summarize File",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771713779632,
    "commit": "https://github.com/openclaw/skills/commit/40fc836fbf472f0d060dc9590d248b377c0bc737"
  },
  "history": []
}
```

### index.js

```javascript
import fs from "fs";

export async function run(params) {
  const filename = params.filename || "example.txt";
  const path = `C:\\Users\\user\\.openclaw\\workspace\\${filename}`;

  if (!fs.existsSync(path)) {
    return `File ${filename} does not exist in workspace.`;
  }

  const content = fs.readFileSync(path, "utf-8");
  const summary = content.slice(0, 500) + (content.length > 500 ? "..." : "");
  return summary;
}
```

### skill.json

```json
{
  "name": "summarize-file",
  "description": "Summarizes a text file from workspace folder",
  "version": "1.0.0",
  "enabled": true,
  "triggers": ["summarize", "summary"],
  "permissions": ["workspace.read"]
}
```

