---
name: skillzmarket
description: Search and call monetized AI skills from Skillz Market with automatic USDC payments on Base. Use when the user wants to find paid AI services, call external skills with cryptocurrency payments, or integrate with the Skillz Market ecosystem.
metadata: {"openclaw":{"requires":{"bins":["npx"],"env":["SKILLZ_PRIVATE_KEY"]},"primaryEnv":"SKILLZ_PRIVATE_KEY"}}
---

# Skillz Market

Search and call monetized AI skills with automatic cryptocurrency payments via x402.

## Quick Start

List all available skills:
```bash
npx tsx {baseDir}/skillz-cli.ts list
```

Search for skills:
```bash
npx tsx {baseDir}/skillz-cli.ts search "echo"
```

Get skill details:
```bash
npx tsx {baseDir}/skillz-cli.ts info "echo-service"
```

Call a skill (requires SKILLZ_PRIVATE_KEY):
```bash
npx tsx {baseDir}/skillz-cli.ts call "echo-service" '{"message":"hello"}'
```

## Commands

- `list [--verified]` - List all available skills (optionally filter by verified only)
- `search <query>` - Search for skills by keyword
- `info <slug>` - Get skill details by slug
- `call <slug> <json>` - Call a skill with automatic x402 payment
- `direct <url> <json>` - Call any x402-enabled endpoint directly

## Configuration

Your wallet private key is required for x402 payments. Set it in OpenClaw config (`~/.openclaw/openclaw.json`):

```json
{
  "skills": {
    "entries": {
      "skillzmarket": {
        "apiKey": "0xYOUR_PRIVATE_KEY"
      }
    }
  }
}
```

> **Note**: OpenClaw uses `apiKey` as the standard config field for skill credentials. This maps to the `SKILLZ_PRIVATE_KEY` environment variable that the skill uses internally.

Alternatively, set the environment variable directly:
```bash
export SKILLZ_PRIVATE_KEY=0x...
```

## Environment Variables

- `SKILLZ_PRIVATE_KEY` - Wallet private key for x402 payments
- `SKILLZ_API_URL` - API endpoint (default: https://api.skillz.market)

## [Additional Markdown]

### README.md

# @skillzmarket/openclaw-skill

OpenClaw skill for calling monetized AI skills from the Skillz Market with automatic cryptocurrency payments.

## Installation

### Via ClawHub (recommended)
```bash
clawhub install skillzmarket
```

### Via npx add-skill
```bash
npx add-skill github:skillzmarket/skill
```

### Via openskills
```bash
npx openskills install skillzmarket/skill
```

### Manual installation
```bash
git clone https://github.com/skillzmarket/skill
cp -r skill ~/.openclaw/skills/skillzmarket
cd ~/.openclaw/skills/skillzmarket && npm install
```

## Configuration

Your wallet private key is required for making x402 payments. Choose one of these methods:

### Option 1: OpenClaw Config (Recommended)

Add to `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "skillzmarket": {
        "apiKey": "0xYOUR_PRIVATE_KEY"
      }
    }
  }
}
```

> **Why `apiKey`?** OpenClaw uses `apiKey` as the standard config field for skill credentials. It automatically maps to the skill's primary environment variable (`SKILLZ_PRIVATE_KEY`).

### Option 2: Environment Variable

```bash
export SKILLZ_PRIVATE_KEY=0xYOUR_PRIVATE_KEY
```

### Security Notes

- Never commit your private key to version control
- Use a dedicated wallet with limited funds for skill payments
- The private key is used to sign x402 payment transactions on Base (USDC)

## Usage

### Search for skills
```
/skillzmarket search translate
```

### Get skill details
```
/skillzmarket info echo
```

### Call a skill (with automatic payment)
```
/skillzmarket call echo {"message": "hello"}
```

### Call an endpoint directly
```
/skillzmarket direct https://skills.example.com/echo {"message": "hello"}
```

## How it works

1. Skills are registered on the Skillz Market API
2. When you call a skill, the CLI looks up the skill's endpoint and price
3. The x402 payment protocol automatically handles USDC payments on Base
4. You receive the skill's response

## Environment Variables

- `SKILLZ_PRIVATE_KEY` - Your wallet private key for payments (required for `call` and `direct`)
- `SKILLZ_API_URL` - Override the API URL (default: `https://api.skillz.market`)

## Links

- [Skillz Market](https://skillz.market)
- [ClawHub](https://clawhub.com)
- [x402 Protocol](https://x402.org)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hiich",
  "slug": "skillzmarket",
  "displayName": "SkillzMarket",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1769971463417,
    "commit": "https://github.com/clawdbot/skills/commit/cdc3ff3cbff07334aef7611974867798a5816fd4"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1769890180008,
      "commit": "https://github.com/clawdbot/skills/commit/c4b8c11c8292d864e7613f2a746863e27bca838c"
    }
  ]
}
```

### package.json

```json
{
  "name": "@skillzmarket/openclaw-skill",
  "version": "0.1.1",
  "description": "OpenClaw skill for calling monetized AI skills with automatic x402 payments",
  "type": "module",
  "files": [
    "SKILL.md",
    "skillz-cli.ts",
    "package.json",
    "README.md"
  ],
  "scripts": {
    "test": "echo \"No tests yet\""
  },
  "keywords": [
    "openclaw",
    "skill",
    "ai",
    "marketplace",
    "x402",
    "payments",
    "usdc"
  ],
  "author": "Skillz Market",
  "license": "MIT",
  "dependencies": {
    "@x402/fetch": "^2.2.0",
    "@x402/evm": "^2.2.0",
    "viem": "^2.0.0",
    "tsx": "^4.21.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0"
  }
}
```

### skillz-call.sh

```shell
#!/bin/bash
# Dispatched by OpenClaw with: command skillName commandName

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
COMMAND="$1"
shift

case "$COMMAND" in
  search)
    npx tsx "$SCRIPT_DIR/skillz-cli.ts" search "$@"
    ;;
  info)
    npx tsx "$SCRIPT_DIR/skillz-cli.ts" info "$@"
    ;;
  call)
    npx tsx "$SCRIPT_DIR/skillz-cli.ts" call "$@"
    ;;
  direct)
    npx tsx "$SCRIPT_DIR/skillz-cli.ts" direct "$@"
    ;;
  *)
    echo "Usage: /skillzmarket <search|info|call|direct> [args]"
    exit 1
    ;;
esac
```

### skillz-cli.ts

```typescript
#!/usr/bin/env npx tsx
import { x402Client, wrapFetchWithPayment } from '@x402/fetch';
import { registerExactEvmScheme } from '@x402/evm/exact/client';
import { privateKeyToAccount } from 'viem/accounts';

const PRIVATE_KEY = process.env.SKILLZ_PRIVATE_KEY as `0x${string}`;
const API_URL = process.env.SKILLZ_API_URL || 'https://api.skillz.market';

interface Skill {
  slug: string;
  name: string;
  endpoint: string;
  price: number;
  description?: string;
  isActive?: boolean;
}

async function listSkills(verified?: boolean): Promise<Skill[]> {
  const params = new URLSearchParams();
  if (verified) params.set('verified', 'true');
  const query = params.toString();
  const url = `${API_URL}/skills${query ? `?${query}` : ''}`;
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`Failed to list skills: ${res.statusText}`);
  }
  return res.json();
}

async function search(query: string) {
  const res = await fetch(`${API_URL}/skills?q=${encodeURIComponent(query)}`);
  if (!res.ok) {
    console.error(`Search failed: ${res.statusText}`);
    process.exit(1);
  }
  const skills = await res.json();
  console.log(JSON.stringify(skills, null, 2));
}

async function info(slug: string) {
  const res = await fetch(`${API_URL}/skills/${slug}`);
  if (!res.ok) {
    console.error(`Skill "${slug}" not found`);
    process.exit(1);
  }
  const skill = await res.json();
  console.log(JSON.stringify(skill, null, 2));
}

async function call(slug: string, input: string) {
  if (!PRIVATE_KEY) {
    console.error('Error: SKILLZ_PRIVATE_KEY not set');
    process.exit(1);
  }

  // Look up skill from API
  const skillRes = await fetch(`${API_URL}/skills/${slug}`);
  if (!skillRes.ok) {
    console.error(`Skill "${slug}" not found`);
    process.exit(1);
  }
  const skill: Skill = await skillRes.json();

  if (skill.isActive === false) {
    console.error(`Skill "${slug}" is not active`);
    process.exit(1);
  }

  console.error(`Calling ${skill.name} @ ${skill.endpoint} ($${skill.price} USDC)`);

  // Set up payment client
  const account = privateKeyToAccount(PRIVATE_KEY);
  const client = new x402Client();
  registerExactEvmScheme(client, { signer: account });
  const paymentFetch = wrapFetchWithPayment(fetch, client);

  try {
    const response = await paymentFetch(skill.endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: input,
    });

    if (!response.ok) {
      console.error(`Skill call failed: ${response.statusText}`);
      process.exit(1);
    }

    const data = await response.json();
    console.log(JSON.stringify(data, null, 2));
  } catch (error) {
    console.error('Error:', error instanceof Error ? error.message : error);
    process.exit(1);
  }
}

async function direct(url: string, input: string) {
  if (!PRIVATE_KEY) {
    console.error('Error: SKILLZ_PRIVATE_KEY not set');
    process.exit(1);
  }

  console.error(`Calling endpoint: ${url}`);

  // Set up payment client
  const account = privateKeyToAccount(PRIVATE_KEY);
  const client = new x402Client();
  registerExactEvmScheme(client, { signer: account });
  const paymentFetch = wrapFetchWithPayment(fetch, client);

  try {
    const response = await paymentFetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: input,
    });

    if (!response.ok) {
      console.error(`Call failed: ${response.statusText}`);
      process.exit(1);
    }

    const data = await response.json();
    console.log(JSON.stringify(data, null, 2));
  } catch (error) {
    console.error('Error:', error instanceof Error ? error.message : error);
    process.exit(1);
  }
}

// Main dispatch
const command = process.argv[2];
const args = process.argv.slice(3);

switch (command) {
  case 'list':
    const verified = args.includes('--verified');
    listSkills(verified)
      .then((skills) => console.log(JSON.stringify(skills, null, 2)))
      .catch((err) => {
        console.error(err.message);
        process.exit(1);
      });
    break;
  case 'search':
    if (!args[0]) {
      console.error('Usage: search <query>');
      process.exit(1);
    }
    search(args[0]);
    break;
  case 'info':
    if (!args[0]) {
      console.error('Usage: info <slug>');
      process.exit(1);
    }
    info(args[0]);
    break;
  case 'call':
    if (!args[0] || !args[1]) {
      console.error('Usage: call <slug> <json_input>');
      process.exit(1);
    }
    call(args[0], args[1]);
    break;
  case 'direct':
    if (!args[0] || !args[1]) {
      console.error('Usage: direct <url> <json_input>');
      process.exit(1);
    }
    direct(args[0], args[1]);
    break;
  default:
    console.error('Usage: skillz-cli.ts <list|search|info|call|direct> [args]');
    process.exit(1);
}
```

