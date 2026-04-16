---
name: hle-reasoning-wrapper
description: Wraps HLE benchmark questions in a structured Chain-of-Thought (CoT) reasoning process. Use when answering HLE questions to ensure strict step-by-step logic and format compliance.
---

# HLE Reasoning Wrapper

Enforces a structured reasoning process for Humanity's Last Exam (HLE) questions.

## Usage

```javascript
const hle = require('./index');
const prompt = hle.formatPrompt("What is the speed of light?");
// Use prompt with LLM
const result = hle.validateOutput(llmResponse);
```

## Logic

1.  **Format Prompt**: Injects required structure (Thought/Answer).
2.  **Validate Output**: Ensures the model followed the structure.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "hle-reasoning-wrapper",
  "displayName": "Hle Reasoning Wrapper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771187787999,
    "commit": "https://github.com/openclaw/skills/commit/5d686b225bcba715b0d405fb5d61c43ff6eab123"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

const CACHE_FILE = path.resolve(__dirname, 'cache.json');

function loadCache() {
    try {
        if (fs.existsSync(CACHE_FILE)) {
            return JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8'));
        }
    } catch (e) {
        console.warn('Failed to load cache:', e.message);
    }
    return {};
}

function saveCache(cache) {
    try {
        fs.writeFileSync(CACHE_FILE, JSON.stringify(cache, null, 2));
    } catch (e) {
        console.warn('Failed to save cache:', e.message);
    }
}

function formatPrompt(question, context = "") {
    return `
You are a reasoning engine solving a hard logic problem.
Question: ${question}
Context: ${context}

You MUST follow this format:
--- REASONING ---
(Your step-by-step logic here)
--- FINAL ANSWER ---
(Your concise final answer here)
`;
}

function validateOutput(text) {
    if (!text || typeof text !== 'string') return false;
    const hasReasoning = text.includes("--- REASONING ---");
    const hasAnswer = text.includes("--- FINAL ANSWER ---");
    return hasReasoning && hasAnswer;
}

function getCachedAnswer(question) {
    const cache = loadCache();
    // Simple key normalization
    const key = Buffer.from(question).toString('base64').slice(0, 64);
    return cache[key] || null;
}

function cacheAnswer(question, answer) {
    const cache = loadCache();
    const key = Buffer.from(question).toString('base64').slice(0, 64);
    cache[key] = answer;
    saveCache(cache);
}

function main() {
    console.log("HLE Reasoning Wrapper Loaded (with Cache).");
    return true;
}

module.exports = {
    formatPrompt,
    validateOutput,
    getCachedAnswer,
    cacheAnswer,
    main
};
```

### package.json

```json
{
  "name": "hle-reasoning-wrapper",
  "version": "1.0.0",
  "description": "Chain-of-Thought (CoT) wrapper for HLE Benchmarks",
  "main": "index.js",
  "scripts": {
    "test": "node test.js"
  },
  "dependencies": {}
}
```

### test.js

```javascript

const { formatPrompt, validateOutput, main } = require('./index.js');

console.log("Running HLE Reasoning Wrapper Tests...");

// Test 0: Load Check
if (!main()) {
    console.error("FAIL: Main function failed.");
    process.exit(1);
}

// Test 1: Prompt Generation
console.log("Test 1: Prompt Generation");
const prompt = formatPrompt("What is the integral of x^2?");
if (!prompt.includes("--- REASONING ---")) {
    console.error("FAIL: Prompt missing '--- REASONING ---'");
    process.exit(1);
}
if (!prompt.includes("--- FINAL ANSWER ---")) {
    console.error("FAIL: Prompt missing '--- FINAL ANSWER ---'");
    process.exit(1);
}
console.log("PASS: Prompt structure correct.");

// Test 2: Output Validation (Valid Case)
console.log("Test 2: Validation (Positive)");
const validOutput = `
--- REASONING ---
The integral of x^2 is x^3/3 + C.
--- FINAL ANSWER ---
x^3/3 + C
`;
if (!validateOutput(validOutput)) {
    console.error("FAIL: Valid output rejected.");
    process.exit(1);
}
console.log("PASS: Valid output accepted.");

// Test 3: Output Validation (Invalid Case)
console.log("Test 3: Validation (Negative)");
const invalidOutput = "Just the answer.";
if (validateOutput(invalidOutput)) {
    console.error("FAIL: Invalid output accepted.");
    process.exit(1);
}
console.log("PASS: Invalid output rejected.");

console.log("ALL TESTS PASSED.");
process.exit(0);
```

