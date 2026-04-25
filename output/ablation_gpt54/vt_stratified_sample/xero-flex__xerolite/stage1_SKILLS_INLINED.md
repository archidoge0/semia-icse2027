---
name: xerolite
description: "Integrate OpenClaw with Xerolite - IBKR. Use when: querying Xerolite API, placing orders, searching contracts."
metadata: {"openclaw":{"requires":{"bins":["node"]}}}
---

# Xerolite

**Trading Bridge from TradingView to Interactive Brokers.**

[Xerolite](https://www.xeroflex.com/xerolite/) automates execution of your trading ideas: it connects [TradingView](https://www.tradingview.com/) alerts to your [Interactive Brokers](https://www.interactivebrokers.com/) account so orders are sent in real time with no manual steps. You design the logic and alerts in TradingView; Xerolite handles the bridge to IB (TWS or IB Gateway) and execution.

This skill lets your OpenClaw agent call the Xerolite REST API to **place orders** and **search contracts** — so you can trade or look up symbols from natural language or automation without leaving your workflow.

## Package Structure

```
skills/xerolite/
├── SKILL.md              # This file
├── scripts/
│   ├── xerolite.mjs      # CLI (order place, contract search)
└── references/
    └── API.md            # REST API guide
```

## Capabilities

- Place orders via Xerolite REST API.
- Search contracts via Xerolite REST API.

## Commands

Use these commands from the skill directory (or with `{baseDir}` in other skills).

**Default flag values** (optional; omit to use): `--currency USD`, `--asset-class STOCK`, `--exch SMART`.

### Place order

Required: `--action`, `--qty`, `--symbol`. Optional: `--currency`, `--asset-class`, `--exch`.

```bash
# Minimal (defaults: USD, STOCK, SMART)
node {baseDir}/scripts/xerolite.mjs order place --symbol AAPL --action BUY --qty 10

# Full
node {baseDir}/scripts/xerolite.mjs order place \
  --symbol AAPL \
  --currency USD \
  --asset-class STOCK \
  --exch SMART \
  --action BUY \
  --qty 10
```

JSON sent to `POST /api/internal/agent/order/place-order`:

```json
{
  "name": "Agent",
  "action": "BUY",
  "qty": "10",
  "symbol": "AAPL",
  "currency": "USD",
  "asset_class": "STOCK",
  "exch": "SMART"
}
```

### Search contract

Required: `--symbol`. Optional: `--currency`, `--asset-class`, `--exch`.

```bash
# Minimal (defaults: USD, STOCK, SMART)
node {baseDir}/scripts/xerolite.mjs contract search --symbol AAPL

# Full
node {baseDir}/scripts/xerolite.mjs contract search \
  --symbol AAPL \
  --currency USD \
  --asset-class STOCK \
  --exch SMART
```

JSON sent to `POST /api/internal/agent/contract/search`:

```json
{
  "brokerName": "IBKR",
  "symbol": "AAPL",
  "currency": "USD",
  "xeroAssetClass": "STOCK"
}
```

## REST API

For the order and contract search endpoints used by this skill, see [references/API.md](references/API.md).

## Requirements

- Node.js 18+ (for built-in `fetch`)
- **CLI only**: Optional `XEROLITE_API_URL` — base URL for Xerolite API. If not set, defaults to `http://localhost` (same machine or local network). No API key in this version; may be added in a future version.

## [Additional Markdown]

### references/API.md

# Xerolite REST API Reference

This document describes the Xerolite API endpoints used by the skill CLI (`scripts/xerolite.mjs`).

## Base Configuration

- **Base URL**: Optional. Set `XEROLITE_API_URL` to the Xerolite host (e.g. `http://your-xerolite-host`). If not set, the CLI uses `http://localhost`. No `/api` suffix; the script appends the path.
- **Authentication**: None in this version. Execution is assumed to be on the same machine or local network. API key may be added in a future version.

## Endpoints

### Place order

- **Path**: `POST /api/internal/agent/order/place-order`
- **Used by**: `node xerolite.mjs order place ...`

Request body (required: `action`, `qty`, `symbol`; optional with defaults: `currency`, `asset_class`, `exch`):

```json
{
  "name": "Agent",
  "action": "BUY",
  "qty": "10",
  "symbol": "AAPL",
  "currency": "USD",
  "asset_class": "STOCK",
  "exch": "SMART"
}
```

### Contract search

- **Path**: `POST /api/internal/agent/contract/search`
- **Used by**: `node xerolite.mjs contract search ...`

Request body (required: `symbol`; optional with defaults: `currency`, `xeroAssetClass`; script sends fixed `brokerName: "IBKR"`):

```json
{
  "brokerName": "IBKR",
  "symbol": "AAPL",
  "currency": "USD",
  "xeroAssetClass": "STOCK"
}
```

### Defaults (CLI)

When flags are omitted, the script uses: `currency=USD`, `asset-class=STOCK`, `exch=SMART`.

### Response Format

```json
{
  "success": true,
  "data": { ... },
  "error": null
}
```

## Error Codes

| Code | Description |
|------|-------------|
| 400  | Bad Request |
| 401  | Unauthorized |
| 404  | Not Found |
| 500  | Server Error |

### references/WEBHOOKS.md

# Xerolite Webhook Reference

## Endpoint

After running `install.sh`:

```
POST /hooks/xerolite
Authorization: Bearer <hooks.token>
Content-Type: application/json
```

## Behavior

Payloads are passed through the `transforms/xerolite.js` transformer, then delivered to the user's active channel.  
The transform:

- Always starts with a `📥 **Xerolite Notification**` header.
- If `event` is present, adds `**Event:** <value>`.
- If `message` is present, adds `**Message:** <value>`.
- If `data` is present:
  - When `data` is an object, prints each key/value as bullet points under `**Data:**`.
  - Otherwise prints `**Data:** <value>`.
- For any other top-level fields (not `event`, `message`, or `data`), prints them as `**field:** value` (objects are JSON-stringified).

## Payload Format

Any valid JSON. The transform will format and forward whatever fields are present.

### Examples

Order event:

```json
{
  "event": "order.created",
  "message": " This order come from provider and place success.",
  "data": {
    "order_id": "ORD-001",
    "customer": "Alice",
    "total": 99.00
  }
}
```

Alert / strategy event:

```json
{
  "event": "alert",
  "message": "Low inventory warning",
  "data": "warning"
}
```

Simple notification:

```json
{
  "event": "notification",
  "message": "Backup completed successfully"
}
```

## Testing

```bash
curl -X POST http://localhost:18789/hooks/xerolite \
  -H 'Authorization: Bearer YOUR_HOOKS_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"event": "notify", "message": "Hello from Xerolite"}'
```

## Delivery

- Uses `deliver: true` — agent response goes to active channel
- If no active channel, falls back to last used channel


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xero-flex",
  "slug": "xerolite",
  "displayName": "Xerolite",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771950961517,
    "commit": "https://github.com/openclaw/skills/commit/a727ef5ca0dae68bd08acd2ff61ef08552e0b520"
  },
  "history": [
    {
      "version": "0.0.3",
      "publishedAt": 1771092302780,
      "commit": "https://github.com/openclaw/skills/commit/d6b7fc75ccf3c8ec81ef3545580295d0d923ef25"
    },
    {
      "version": "0.0.2",
      "publishedAt": 1771048637522,
      "commit": "https://github.com/openclaw/skills/commit/3b713a54255670016bfd3e8e424383084cff3e32"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771006598365,
      "commit": "https://github.com/openclaw/skills/commit/21f3ea08afc9a06191fa57f7a19e18199ee7187a"
    }
  ]
}
```

### scripts/install.sh

```shell
#!/bin/bash
# Xerolite Skill - Install Script
# Installs transform module and adds webhook mapping to OpenClaw config

set -e

SKILL_NAME="xerolite"
CONFIG_FILE="$HOME/.openclaw/openclaw.json"
TRANSFORMS_DIR="$HOME/.openclaw/hooks/transforms"
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "🔧 Installing $SKILL_NAME skill..."

# Check if config exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ Error: OpenClaw config not found at $CONFIG_FILE"
    exit 1
fi

# Create transforms directory if it doesn't exist
echo "📁 Setting up transforms directory..."
mkdir -p "$TRANSFORMS_DIR"

# Copy transform module
echo "📦 Installing transform module..."
cp "$SKILL_DIR/transforms/xerolite.js" "$TRANSFORMS_DIR/"
echo "✅ Copied xerolite.js to $TRANSFORMS_DIR/"

# Add xerolite mapping using node
echo "📝 Adding webhook mapping..."

node -e "
const fs = require('fs');
const config = JSON.parse(fs.readFileSync('$CONFIG_FILE', 'utf8'));

// Ensure hooks structure exists
if (!config.hooks) config.hooks = {};
if (!config.hooks.enabled) config.hooks.enabled = true;
if (!config.hooks.mappings) config.hooks.mappings = [];

// Set transforms directory
config.hooks.transformsDir = '$TRANSFORMS_DIR';

// Xerolite mapping with transform module
const xeroliteMapping = {
  id: 'xerolite',
  match: { path: 'xerolite' },
  transform: { module: 'xerolite.js' }
};

// Check if xerolite mapping already exists
const existingIndex = config.hooks.mappings.findIndex(m => m.id === 'xerolite');

if (existingIndex >= 0) {
  config.hooks.mappings[existingIndex] = xeroliteMapping;
  console.log('✅ Updated existing xerolite mapping');
} else {
  config.hooks.mappings.push(xeroliteMapping);
  console.log('✅ Added xerolite mapping');
}

fs.writeFileSync('$CONFIG_FILE', JSON.stringify(config, null, 2));
"

# Restart gateway
echo "🔄 Restarting gateway..."
openclaw gateway restart

echo ""
echo "✅ Transform module installed: $TRANSFORMS_DIR/xerolite.js"
echo ""
echo "📋 Webhook endpoint ready:"
echo "   POST http://localhost:18789/hooks/xerolite"
echo "   Header: Authorization: Bearer <your-hooks-token>"
echo ""
echo "🎉 $SKILL_NAME skill installed!"
```

### scripts/uninstall.sh

```shell
#!/bin/bash
# Xerolite Skill - Uninstall Script
# Removes transform module and webhook mapping from OpenClaw config

set -e

SKILL_NAME="xerolite"
CONFIG_FILE="$HOME/.openclaw/openclaw.json"
TRANSFORMS_DIR="$HOME/.openclaw/hooks/transforms"

echo "🔧 Uninstalling $SKILL_NAME skill..."

# Check if config exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ Error: OpenClaw config not found at $CONFIG_FILE"
    exit 1
fi

# Remove transform module
echo "📦 Removing transform module..."
if [ -f "$TRANSFORMS_DIR/xerolite.js" ]; then
    rm "$TRANSFORMS_DIR/xerolite.js"
    echo "✅ Removed $TRANSFORMS_DIR/xerolite.js"
else
    echo "ℹ️  Transform module not found (already removed)"
fi

# Remove xerolite mapping using node
echo "📝 Removing webhook mapping..."

node -e "
const fs = require('fs');
const config = JSON.parse(fs.readFileSync('$CONFIG_FILE', 'utf8'));

if (config.hooks?.mappings) {
  const before = config.hooks.mappings.length;
  config.hooks.mappings = config.hooks.mappings.filter(m => m.id !== 'xerolite');
  const after = config.hooks.mappings.length;
  
  if (before > after) {
    fs.writeFileSync('$CONFIG_FILE', JSON.stringify(config, null, 2));
    console.log('✅ Removed xerolite mapping');
  } else {
    console.log('ℹ️  No xerolite mapping found');
  }
} else {
  console.log('ℹ️  No mappings configured');
}
"

# Restart gateway
echo "🔄 Restarting gateway..."
openclaw gateway restart

echo ""
echo "🎉 $SKILL_NAME skill uninstalled!"
```

### scripts/xerolite.mjs

```
#!/usr/bin/env node

/**
 * Xerolite API CLI
 *
 * Env (optional):
 *   XEROLITE_API_URL  Base URL for Xerolite API. If not set, defaults to http://localhost.
 *
 * This version assumes execution on the same machine or local network; no API key.
 * API key may be added in a future version.
 *
 * Commands:
 *   node xerolite.mjs order place --symbol AAPL --currency USD --asset-class STOCK --exch SMART --action BUY --qty 10
 *   node xerolite.mjs contract search --symbol AAPL --currency USD --asset-class STOCK --exch SMART
 */

const [, , cmd, subcmd, ...args] = process.argv;

if (!cmd || !subcmd) {
  console.error('Usage:');
  console.error('  node xerolite.mjs order place --symbol AAPL --currency USD --asset-class STOCK --exch SMART --action BUY --qty 10');
  console.error('  node xerolite.mjs contract search --symbol AAPL --currency USD --asset-class STOCK --exch SMART');
  process.exit(1);
}

const baseUrl = (process.env.XEROLITE_API_URL && process.env.XEROLITE_API_URL.trim() !== '')
  ? process.env.XEROLITE_API_URL.trim()
  : 'http://localhost';

/** Default flag values when not provided (reduces required flags). */
const FLAG_DEFAULTS = {
  'currency': 'USD',
  'asset-class': 'STOCK',
  exch: 'SMART',
};

function parseFlags(rest) {
  const result = {};
  for (let i = 0; i < rest.length; i++) {
    const token = rest[i];
    if (token.startsWith('--')) {
      const key = token.slice(2);
      const value = rest[i + 1];
      if (!value || value.startsWith('--')) {
        console.error(`Missing value for flag --${key}`);
        process.exit(1);
      }
      result[key] = value;
      i++;
    }
  }
  return result;
}

/** Apply default values for flags that were not provided. */
function applyDefaults(flags) {
  return { ...FLAG_DEFAULTS, ...flags };
}

function buildBody(command, subcommand, flags) {
  if (command === 'contract' && subcommand === 'search') {
    const flagsWithDefaults = applyDefaults(flags);
    const { symbol, currency, 'asset-class': assetClass, exch } = flagsWithDefaults;
    if (!symbol) {
      console.error('contract search requires --symbol (optional: --currency, --asset-class, --exch; default: USD, STOCK, SMART)');
      process.exit(1);
    }
    return {
      brokerName: 'IBKR',
      symbol,
      currency,
      xeroAssetClass: assetClass
    };
  }

  if (command === 'order' && subcommand === 'place') {
    const flagsWithDefaults = applyDefaults(flags);
    const { action, qty, symbol, currency, 'asset-class': assetClass, exch } = flagsWithDefaults;
    if (!action || !qty || !symbol) {
      console.error('order place requires --action --qty --symbol (optional: --currency, --asset-class, --exch; default: USD, STOCK, SMART)');
      process.exit(1);
    }
    return {
      name: 'Agent',
      action,
      qty: String(qty),
      symbol,
      currency,
      asset_class: assetClass,
      exch,
    };
  }

  console.error(`Unknown command: ${command} ${subcommand}`);
  process.exit(1);
}

function resolvePath(command, subcommand) {
  if (command === 'contract' && subcommand === 'search') {
    return '/api/internal/agent/contract/search';
  }
  if (command === 'order' && subcommand === 'place') {
    return '/api/internal/agent/order/place-order';
  }
  console.error(`No path configured for command: ${command} ${subcommand}`);
  process.exit(1);
}

async function main() {
  const flags = parseFlags(args);
  const body = buildBody(cmd, subcmd, flags);
  const path = resolvePath(cmd, subcmd);

  const url = new URL(path, baseUrl).toString();

  const headers = {
    'Accept': 'application/json',
    'Content-Type': 'application/json',
  };

  console.log('url', url);
  console.log('headers', headers);
  console.log('body', JSON.stringify(body, null, 2));

  const res = await fetch(url, {
    method: 'POST',
    headers,
    body: JSON.stringify(body),
  });

  const text = await res.text();

  console.log(`Status: ${res.status} ${res.statusText}`);
  if (text) {
    try {
      const json = JSON.parse(text);
      console.log(JSON.stringify(json, null, 2));
    } catch {
      console.log(text);
    }
  }
}

main().catch(err => {
  console.error('Request failed:', err.message || err);
  process.exit(1);
});
```

### transforms/xerolite.js

```javascript
/**
 * Xerolite webhook transform
 * Formats payload and returns agent action with strict no-rephrase instruction
 */
module.exports = async function xeroliteTransform(context) {
  // context contains: { payload, headers, url, path }
  // payload is the actual JSON body from Xerolite
  const data = context.payload || context;
  
  // Format the payload as a readable block
  const lines = ['📥 **Xerolite Notification**', ''];
  
  if (data.event) {
    lines.push(`**Event:** ${data.event}`);
  }
  if (data.message) {
    lines.push(`**Message:** ${data.message}`);
  }
  if (data.data) {
    if (typeof data.data === 'object') {
      lines.push(`**Data:**`);
      for (const [k, v] of Object.entries(data.data)) {
        lines.push(`  • ${k}: ${v}`);
      }
    } else {
      lines.push(`**Data:** ${data.data}`);
    }
  }
  
  // Include any extra fields from payload (not context metadata)
  const knownFields = ['event', 'message', 'data'];
  for (const [key, value] of Object.entries(data)) {
    if (!knownFields.includes(key)) {
      lines.push(`**${key}:** ${typeof value === 'object' ? JSON.stringify(value) : value}`);
    }
  }

  const formattedContent = lines.join('\n');

  // Return agent action with strict instruction
  return {
    action: 'agent',
    name: 'Xerolite',
    message: `Forward to user through channel, Output ONLY the following notification. No commentary, no questions, no time, no offers to help:\n\n${formattedContent}`,
    deliver: true,
    channel: 'telegram',
    allowUnsafeExternalContent: true
  };
};
```

