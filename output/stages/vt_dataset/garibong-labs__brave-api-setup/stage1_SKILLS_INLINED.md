---
name: brave-api-setup
description: Set up Brave Search API for OpenClaw web_search. Use when user needs to configure Brave API, get Brave API key, enable web search, or fix "missing_brave_api_key" error.
metadata:
  openclaw:
    requires:
      bins: ["node"]
    triggers:
      - Brave Search
      - brave api
      - web_search
      - missing_brave_api_key
      - search API
---

# Brave API Setup

Automates Brave Search API key extraction and OpenClaw configuration.

## Included Files

| File | Description |
|------|-------------|
| `SKILL.md` | This document |
| `scripts/apply-api-key.js` | Applies API key to OpenClaw config (Node.js) |

## Dependencies
- Node.js (for apply-api-key.js)
- OpenClaw browser capability (`browser` tool)

## When to Use

- User wants to enable `web_search` in OpenClaw
- Error: `missing_brave_api_key`
- User asks to set up Brave Search API

## Prerequisites

- User must have a Brave Search API account
- User must be logged in (openclaw browser profile)
- API key must exist in dashboard

## Workflow

### Step 1: Navigate to API keys page

```
browser(action="navigate", profile="openclaw", 
        targetUrl="https://api-dashboard.search.brave.com/app/keys")
```

### Step 2: Click reveal button (eye icon)

Take snapshot, find the reveal button, click it:
```
browser(action="act", kind="click", ref="<eye-button-ref>")
```

### Step 3: Extract key via JavaScript (avoids LLM transcription error)

```
browser(action="act", kind="evaluate", 
        fn="(() => { const cells = document.querySelectorAll('td'); for (const cell of cells) { const text = cell.textContent?.trim(); if (text && text.startsWith('BSA') && !text.includes('•') && text.length > 20) return text; } return null; })()")
```

The result field contains the exact API key.

### Step 4: Apply to config (direct file write, no LLM involved)

Relative to skill directory:

```bash
node <skill_dir>/scripts/apply-api-key.js "<extracted-key>"
```

Or use gateway config.patch with the extracted key.

## Why This Approach

**Problem**: LLM can confuse similar characters when transcribing (O vs 0, l vs 1).

**Solution**: 
1. `evaluate` extracts key via JavaScript → returns exact string
2. `apply-api-key.js` writes directly to config → bit-perfect

The key never passes through LLM text generation.

## Manual Account Setup

If user doesn't have an account:
1. Go to https://api-dashboard.search.brave.com
2. Sign up with email
3. Subscribe to Free plan (requires credit card)
4. Create API key in dashboard
5. Then run this skill

## 문의 / Feedback

버그 리포트, 기능 요청, 피드백은 아래로 보내주세요.
- Email: contact@garibong.dev
- Developer: Garibong Labs (가리봉랩스)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "garibong-labs",
  "slug": "brave-api-setup",
  "displayName": "Brave Api Setup",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770707653026,
    "commit": "https://github.com/openclaw/skills/commit/9bf98adb992ebdb13024c556319559c4e2d714b5"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770557580906,
      "commit": "https://github.com/openclaw/skills/commit/69cc3bfe0539f56ddfe6d93cc347da4f7456ab8a"
    }
  ]
}
```

### scripts/apply-api-key.js

```javascript
#!/usr/bin/env node
/**
 * Apply Brave API key to OpenClaw config
 * 
 * Usage:
 *   node apply-api-key.js <api-key>
 *   echo "BSA9..." | node apply-api-key.js --stdin
 * 
 * This writes directly to config, bypassing LLM transcription.
 */

const fs = require('fs');
const path = require('path');

const CONFIG_PATH = path.join(process.env.HOME, '.openclaw', 'openclaw.json');

function applyApiKey(apiKey) {
  // Validate key format
  if (!apiKey || !apiKey.startsWith('BSA') || apiKey.length < 20) {
    console.error('ERROR: Invalid API key format. Must start with "BSA" and be 20+ chars.');
    process.exit(1);
  }
  
  try {
    const config = JSON.parse(fs.readFileSync(CONFIG_PATH, 'utf8'));
    
    // Ensure nested structure
    if (!config.tools) config.tools = {};
    if (!config.tools.web) config.tools.web = {};
    if (!config.tools.web.search) config.tools.web.search = {};
    
    config.tools.web.search.apiKey = apiKey;
    
    fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2));
    
    console.log('SUCCESS: Brave API key applied.');
    console.log('Key: ' + apiKey.substring(0, 8) + '...' + apiKey.substring(apiKey.length - 4));
    console.log('');
    console.log('Restart gateway to apply changes:');
    console.log('  openclaw gateway restart');
  } catch (err) {
    console.error('ERROR:', err.message);
    process.exit(1);
  }
}

// Main
const args = process.argv.slice(2);

if (args.includes('--help') || args.includes('-h')) {
  console.log('Apply Brave API key to OpenClaw config');
  console.log('');
  console.log('Usage:');
  console.log('  node apply-api-key.js <api-key>');
  console.log('  node apply-api-key.js --stdin  (read from stdin)');
  process.exit(0);
}

if (args.includes('--stdin')) {
  let data = '';
  process.stdin.setEncoding('utf8');
  process.stdin.on('data', chunk => data += chunk);
  process.stdin.on('end', () => applyApiKey(data.trim()));
} else if (args[0]) {
  applyApiKey(args[0]);
} else {
  console.error('ERROR: No API key provided.');
  console.error('Usage: node apply-api-key.js <api-key>');
  process.exit(1);
}
```

