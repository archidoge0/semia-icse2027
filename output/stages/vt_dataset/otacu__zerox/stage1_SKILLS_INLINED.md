---
name: zerox
description: Convert documents (PDF, DOCX, PPTX, images, etc.) to Markdown using the zerox library. Use when the user needs to extract text content from document files.
homepage: https://github.com/getomni-ai/zerox
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":["node"],"env":["APIYI_API_KEY"]},"primaryEnv":"APIYI_API_KEY"}}
---

# Zerox Document Converter

Convert various document formats to Markdown using the zerox library and GPT-4o vision.

## Supported Formats

- PDF (scanned and text-based)
- Microsoft Word (DOCX)
- Microsoft PowerPoint (PPTX)
- Images (PNG, JPG, etc.)
- And more via OCR

## Convert Document (Foreground)

For small files (< 30 seconds):

```bash
node {baseDir}/scripts/convert.mjs <filePath> [outputPath]
```

### Examples

```bash
# Convert PDF - saves to {baseDir}/output/document.md by default
node {baseDir}/scripts/convert.mjs "/path/to/document.pdf"

# Convert PDF with custom output path
node {baseDir}/scripts/convert.mjs "/path/to/document.pdf" "/path/to/output.md"

# Convert Word document - saves to {baseDir}/output/document.md
node {baseDir}/scripts/convert.mjs "/path/to/document.docx"
```

## Convert Document (Background)

For large files or scanned PDFs that take minutes:

```bash
node {baseDir}/scripts/convert-bg.mjs <filePath> [outputPath]
```

### Features

- Runs conversion in background (no timeout issues)
- Logs progress to `{baseDir}/output/convert-bg.log`
- Sends macOS notification when complete
- Detached from terminal (safe to close)

### Examples

```bash
# Convert large scanned PDF in background
node {baseDir}/scripts/convert-bg.mjs "/path/to/scanned-document.pdf"

# Monitor progress
tail -f {baseDir}/output/convert-bg.log
```

## Requirements

- `APIYI_API_KEY`: Your OpenAI-compatible API key (environment variable)

## Notes

- The conversion uses GPT-4o vision to extract text, so it works even with scanned documents
- Large documents may take some time to process
- Output is plain Markdown text

## [Additional Markdown]

### README.md

## zerox skill
基于zerox项目，将各种格式的文档转换成markdown文档，包括扫描版的PDF。

### 安装依赖
CD到skill根目录
npm install zerox --ignore-scripts

### 修改zerox源码
由于直连zerox只支持国外的几个模型厂商，直连连不上，所以需要用中转商，这里用的是API易，需要把node_modules目录下的zerox源码的openAI.js文件中的API端点地址改为 https://api.apiyi.com/v1

### 配置apiKey
这里配置的是API易的apiKey
```sh
echo 'APIYI_API_KEY = sk-xxx' >> ~/.openclaw/.env
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "otacu",
  "slug": "zerox",
  "displayName": "Zerox",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771072709615,
    "commit": "https://github.com/openclaw/skills/commit/f6c6daffc14cd718ffa2c3df8ea9a43551ab956f"
  },
  "history": []
}
```

### package.json

```json
{
  "dependencies": {
    "zerox": "^1.1.20"
  }
}
```

### scripts/convert-bg.mjs

```
#!/usr/bin/env node

import { spawn } from "child_process";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function usage() {
  console.error(`Usage: convert-bg.mjs <filePath> [outputPath]`);
  console.error(`  filePath:   Path to the document (PDF, DOCX, PPTX, etc.)`);
  console.error(`  outputPath: Optional path to save the markdown output`);
  console.error(`              (defaults to: {skillDir}/output/{filename}.md)`);
  console.error(`\nRuns conversion in background. Logs saved to {skillDir}/output/convert-bg.log`);
  console.error(`System notification sent when complete.`);
  process.exit(2);
}

const args = process.argv.slice(2);
if (args.length === 0 || args[0] === "-h" || args[0] === "--help") usage();

const filePath = args[0];

// Determine output path
let outputPath = args[1];
if (!outputPath) {
  const skillDir = path.resolve(__dirname, "..");
  const outputDir = path.join(skillDir, "output");
  const inputFileName = path.basename(filePath, path.extname(filePath));
  outputPath = path.join(outputDir, `${inputFileName}.md`);
}

// Ensure output directory exists
const outputDir = path.dirname(outputPath);
if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

const logPath = path.join(outputDir, "convert-bg.log");
const logStream = fs.createWriteStream(logPath, { flags: "a" });

const timestamp = new Date().toISOString();
logStream.write(`\n[${timestamp}] Starting conversion: ${filePath}\n`);
logStream.write(`[${timestamp}] Output: ${outputPath}\n\n`);

console.log(`🚀 Starting background conversion...`);
console.log(`   File: ${filePath}`);
console.log(`   Output: ${outputPath}`);
console.log(`   Log: ${logPath}`);
console.log(`\nUse 'tail -f ${logPath}' to monitor progress`);

// Spawn the actual converter in background
const converterPath = path.join(__dirname, "convert.mjs");
const child = spawn("node", [converterPath, filePath, outputPath], {
  detached: true,
  stdio: ["ignore", "pipe", "pipe"]
});

child.stdout.pipe(logStream);
child.stderr.pipe(logStream);

child.unref();

// Monitor completion and send notification
child.on("exit", (code) => {
  const endTimestamp = new Date().toISOString();
  
  if (code === 0) {
    logStream.write(`\n[${endTimestamp}] Conversion completed successfully\n`);
    
    // Send macOS notification
    const notifyScript = `
      display notification "File converted successfully" with title "Zerox Converter" subtitle "${path.basename(filePath)}"
    `;
    spawn("osascript", ["-e", notifyScript]).unref();
  } else {
    logStream.write(`\n[${endTimestamp}] Conversion failed with code ${code}\n`);
    
    const notifyScript = `
      display notification "Conversion failed (code ${code})" with title "Zerox Converter" subtitle "${path.basename(filePath)}"
    `;
    spawn("osascript", ["-e", notifyScript]).unref();
  }
  
  logStream.end();
});

console.log(`\n✅ Process detached (PID: ${child.pid})`);
process.exit(0);
```

### scripts/convert.mjs

```
#!/usr/bin/env node

import { zerox } from "zerox";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function usage() {
  console.error(`Usage: convert.mjs <filePath> [outputPath]`);
  console.error(`  filePath:   Path to the document (PDF, DOCX, PPTX, etc.)`);
  console.error(`  outputPath: Optional path to save the markdown output`);
  console.error(`              (defaults to: {skillDir}/output/{filename}.md)`);
  process.exit(2);
}

const args = process.argv.slice(2);
if (args.length === 0 || args[0] === "-h" || args[0] === "--help") usage();

const filePath = args[0];

// Determine output path
let outputPath = args[1];
if (!outputPath) {
  // Default to skill's output directory
  const skillDir = path.resolve(__dirname, "..");
  const outputDir = path.join(skillDir, "output");
  const inputFileName = path.basename(filePath, path.extname(filePath));
  outputPath = path.join(outputDir, `${inputFileName}.md`);
}

// Check if file exists
if (!fs.existsSync(filePath)) {
  console.error(`❌ File not found: ${filePath}`);
  process.exit(1);
}

// Read API key from ~/.openclaw/.env if not in environment
let apiKey = (process.env.APIYI_API_KEY ?? "").trim();

if (!apiKey) {
  try {
    const envPath = path.join(process.env.HOME || "~", ".openclaw", ".env");
    const envContent = fs.readFileSync(envPath, "utf-8");
    const match = envContent.match(/APIYI_API_KEY\s*=\s*(.+)/);
    if (match) {
      apiKey = match[1].trim();
    }
  } catch (e) {
    // Ignore read errors
  }
}

if (!apiKey) {
  console.error("❌ Missing APIYI_API_KEY environment variable or .env entry");
  process.exit(1);
}

const processDocument = async () => {
  try {
    console.log(`🔄 Converting: ${filePath}`);
    
    const result = await zerox({
      filePath: filePath,
      modelProvider: "OPENAI",
      model: "gpt-4o",
      credentials: {
        apiKey: apiKey,
      }
    });

    // Extract markdown content from result
    const pages = result.pages || [];
    const markdownContent = pages.map(p => p.content).join("\n\n");
    
    if (outputPath) {
      // Ensure output directory exists
      const outputDir = path.dirname(outputPath);
      if (!fs.existsSync(outputDir)) {
        fs.mkdirSync(outputDir, { recursive: true });
      }
      fs.writeFileSync(outputPath, markdownContent, "utf-8");
      console.log(`✅ Markdown saved to: ${outputPath}`);
    } else {
      // Print to stdout
      console.log(markdownContent);
    }
    
    return result;
  } catch (error) {
    console.error("\n❌ Conversion failed:", error.message);
    if (error.cause) {
      console.error("❌ Underlying error:", error.cause);
    }
    process.exit(1);
  }
};

processDocument();
```

