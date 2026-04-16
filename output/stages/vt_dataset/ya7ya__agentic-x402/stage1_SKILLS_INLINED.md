---
name: agentic-x402
description: Make x402 payments to access gated APIs and content. Fetch paid resources, check wallet balance, and create payment links. Use when encountering 402 Payment Required responses or when the user wants to pay for web resources with crypto.
license: MIT
compatibility: Requires Node.js 20+, network access to x402 facilitators and EVM chains
homepage: https://www.npmjs.com/package/agentic-x402
metadata: {"author": "monemetrics", "version": "0.2.6", "openclaw": {"requires": {"bins": ["x402"], "env": ["EVM_PRIVATE_KEY"]}, "primaryEnv": "EVM_PRIVATE_KEY", "install": [{"id": "node", "kind": "node", "package": "agentic-x402", "bins": ["x402"], "label": "Install agentic-x402 (npm)"}]}}
allowed-tools: Bash(x402:*) Bash(npm:*) Read
---

# x402 Agent Skill

Pay for x402-gated APIs and content using USDC on Base. This skill enables agents to autonomously make crypto payments when accessing paid web resources.

## Quick Reference

| Command | Description |
|---------|-------------|
| `x402 setup` | Create or configure wallet |
| `x402 balance` | Check USDC and ETH balances |
| `x402 pay <url>` | Pay for a gated resource |
| `x402 fetch <url>` | Fetch with auto-payment |
| `x402 create-link` | Create payment link (seller) |
| `x402 link-info <addr>` | Get payment link details |

## Installation

```bash
npm i -g agentic-x402
```

Once installed, the `x402` command is available globally:

```bash
x402 --help
x402 --version
```

## Setup

Run the interactive setup to create a new wallet:

```bash
x402 setup
```

This will:
1. Generate a new wallet (recommended) or accept an existing key
2. Save configuration to `~/.x402/.env`
3. Display your wallet address for funding

**Important:** Back up your private key immediately after setup!

### Manual Configuration

Alternatively, set the environment variable directly:

```bash
export EVM_PRIVATE_KEY=0x...your_private_key...
```

Or create a config file:

```bash
mkdir -p ~/.x402
echo "EVM_PRIVATE_KEY=0x..." > ~/.x402/.env
chmod 600 ~/.x402/.env
```

Verify setup:

```bash
x402 balance
```

## Paying for Resources

### When you encounter HTTP 402 Payment Required

Use `x402 pay` to make the payment and access the content:

```bash
x402 pay https://api.example.com/paid-endpoint
```

The command will:
1. Check payment requirements
2. Verify amount is within limits
3. Process the payment
4. Return the gated content

### Automatic payment with fetch

Use `x402 fetch` for seamless payment handling:

```bash
x402 fetch https://api.example.com/data --json
```

This wraps fetch with x402 payment handling - if the resource requires payment, it's handled automatically.

### Payment limits

By default, payments are limited to $10 USD. Override with `--max`:

```bash
x402 pay https://expensive-api.com/data --max 50
```

Or set globally:
```bash
export X402_MAX_PAYMENT_USD=25
```

### Dry run

Preview payment without executing:

```bash
x402 pay https://api.example.com/data --dry-run
```

## Creating Payment Links (Seller)

Create payment links to monetize your own content using x402-links-server:

### Setup for link creation

Add to `.env`:
```bash
X402_LINKS_API_URL=https://your-x402-links-server.com
```

### Create a link

Gate a URL:
```bash
x402 create-link --name "Premium API" --price 1.00 --url https://api.example.com/premium
```

Gate text content:
```bash
x402 create-link --name "Secret" --price 0.50 --text "The secret message..."
```

With webhook notification:
```bash
x402 create-link --name "Guide" --price 5.00 --url https://mysite.com/guide --webhook https://mysite.com/payment-hook
```

### Get link info

```bash
x402 link-info 0x1234...5678
x402 link-info https://21.cash/pay/0x1234...5678
```

## Command Reference

### x402 balance

Check wallet balances.

```bash
x402 balance [--json] [--full]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--json` | Output as JSON (address, network, chainId, balances) | — |
| `--full` | Show full wallet address instead of truncated | — |
| `-h, --help` | Show help | — |

### x402 pay

Pay for an x402-gated resource.

```bash
x402 pay <url> [options]
```

| Flag | Description | Default |
|------|-------------|---------|
| `<url>` | The URL of the x402-gated resource (positional) | **required** |
| `--method` | HTTP method | `GET` |
| `--body` | Request body (for POST/PUT requests) | — |
| `--header` | Add custom header (can be used multiple times) | — |
| `--max` | Maximum payment in USD (overrides config) | from config |
| `--dry-run` | Show payment details without paying | — |
| `-h, --help` | Show help | — |

### x402 fetch

Fetch with automatic payment.

```bash
x402 fetch <url> [options]
```

| Flag | Description | Default |
|------|-------------|---------|
| `<url>` | The URL to fetch (positional) | **required** |
| `--method` | HTTP method | `GET` |
| `--body` | Request body (for POST/PUT) | — |
| `--header` | Add header as `"Key: Value"` | — |
| `--json` | Output as JSON only (for piping to other tools) | — |
| `--raw` | Output raw response body only (no headers or status) | — |
| `-h, --help` | Show help | — |

### x402 create-link

Create a payment link.

```bash
x402 create-link --name <name> --price <usd> [options]
```

| Flag | Description | Default |
|------|-------------|---------|
| `--name` | Name of the payment link | **required** |
| `--price` | Price in USD (e.g., `"5.00"` or `"0.10"`) | **required** |
| `--url` | URL to gate behind payment | — |
| `--text` | Text content to gate behind payment | — |
| `--desc` | Description of the link | — |
| `--webhook` | Webhook URL for payment notifications | — |
| `--json` | Output as JSON | — |
| `-h, --help` | Show help | — |

> **Note:** Either `--url` or `--text` is required. The link is deployed as a smart contract on Base.

### x402 link-info

Get payment link details.

```bash
x402 link-info <router-address> [--json]
```

| Flag | Description | Default |
|------|-------------|---------|
| `<address>` | Router contract address or full payment URL (positional) | **required** |
| `--json` | Output as JSON | — |
| `-h, --help` | Show help | — |

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `EVM_PRIVATE_KEY` | Wallet private key (0x-prefixed) | **required** |
| `X402_NETWORK` | `mainnet` (Base, chain 8453) or `testnet` (Base Sepolia, chain 84532) | `mainnet` |
| `X402_MAX_PAYMENT_USD` | Safety limit — payments exceeding this are rejected unless `--max` is used | `10` |
| `X402_FACILITATOR_URL` | Custom facilitator URL | Coinbase (mainnet) / x402.org (testnet) |
| `X402_SLIPPAGE_BPS` | Slippage tolerance in basis points (100 bps = 1%) | `50` |
| `X402_VERBOSE` | Enable verbose logging (`1` = on, `0` = off) | `0` |
| `X402_LINKS_API_URL` | Base URL of x402-links-server (e.g., `https://21.cash`) | — |

## Supported Networks

| Network | Chain ID | CAIP-2 ID |
|---------|----------|-----------|
| Base Mainnet | 8453 | eip155:8453 |
| Base Sepolia | 84532 | eip155:84532 |

## Payment Token

All payments use **USDC** (USD Coin) on the selected network.

- Base Mainnet: `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`
- Base Sepolia: `0x036CbD53842c5426634e7929541eC2318f3dCF7e`

## How x402 Works

1. Client requests a resource
2. Server responds with `402 Payment Required` + payment details
3. Client signs a payment authorization (USDC transfer)
4. Client retries request with payment signature
5. Server verifies payment via facilitator
6. Server settles payment on-chain
7. Server returns the gated content

The x402 protocol is gasless for buyers - the facilitator sponsors gas fees.

## Troubleshooting

### "Missing required environment variable: EVM_PRIVATE_KEY"

Set your wallet private key:
```bash
export EVM_PRIVATE_KEY=0x...
```

Or create a `.env` file in your working directory, or install globally and use `~/.x402/.env`.

### "Payment exceeds max limit"

Increase the limit:
```bash
x402 pay https://... --max 50
```

### Low balance warnings

Fund your wallet with:
- **USDC** for payments
- **ETH** for gas (small amount, ~0.001 ETH)

### Network mismatch

Ensure your wallet has funds on the correct network:
- `X402_NETWORK=mainnet` → Base mainnet
- `X402_NETWORK=testnet` → Base Sepolia

## Backup Your Private Key

Your private key is stored in `~/.x402/.env`. If lost, your funds cannot be recovered.

### Recommended Backup Methods

1. **Password Manager** (Recommended)
   - Store in 1Password, Bitwarden, or similar
   - Create a secure note with your private key
   - Tag it for easy retrieval

2. **Encrypted File**
   ```bash
   # Encrypt with GPG
   gpg -c ~/.x402/.env
   # Creates ~/.x402/.env.gpg - store this backup securely
   ```

3. **Paper Backup** (for larger amounts)
   - Write down the private key
   - Store in a safe or safety deposit box
   - Never store digitally unencrypted

### View Your Private Key

```bash
cat ~/.x402/.env | grep EVM_PRIVATE_KEY
```

### Recovery

To restore from backup:
```bash
mkdir -p ~/.x402
echo "EVM_PRIVATE_KEY=0x...your_backed_up_key..." > ~/.x402/.env
chmod 600 ~/.x402/.env
x402 balance  # verify
```

## Security Best Practices

- **Use a dedicated wallet** — Never use your main wallet with automated agents
- **Limit funds** — Only transfer what you need for payments
- **Set payment limits** — Configure `X402_MAX_PAYMENT_USD` to cap exposure
- **Test first** — Use `X402_NETWORK=testnet` with test tokens before mainnet
- **Protect the config** — `~/.x402/.env` has 600 permissions; keep it that way
- **Never share** — Your private key gives full access to your wallet

## Links

- [x402 Protocol Docs](https://docs.x402.org/)
- [x402 GitHub](https://github.com/coinbase/x402)
- [npm: agentic-x402](https://www.npmjs.com/package/agentic-x402)
- [Base Network](https://base.org/)

## [Additional Markdown]

### README.md

# agentic-x402

Agent skill for x402 payments — pay for and sell gated content using USDC on Base.

## What is x402?

[x402](https://docs.x402.org/) is an open payment standard built around HTTP 402 Payment Required. It enables services to charge for API access directly over HTTP using crypto payments.

This skill gives AI agents the ability to:
- **Pay** for x402-gated resources automatically
- **Fetch** content with automatic payment handling
- **Create** payment links to sell content (via 21.cash)
- **Manage** wallet balances (USDC + ETH for gas)

## Installation

```bash
npm i -g agentic-x402
```

Once installed, the `x402` command is available globally:

```bash
x402 --help
x402 --version
```

### Configure

Run the interactive setup to create a new wallet:

```bash
x402 setup
```

This will:
1. Generate a new wallet (recommended) or accept an existing key
2. Save configuration to `~/.x402/.env`
3. Display your wallet address for funding
4. Show your private key for backup

**Back up your private key immediately!** See [Backup](#backup-your-private-key) below.

#### Manual Configuration

Alternatively, set the environment variable directly:

```bash
export EVM_PRIVATE_KEY=0x...your_private_key...
```

### Development / Local Install

```bash
git clone https://github.com/monemetrics/agentic-x402.git
cd agentic-x402
pnpm install
cp config/example.env .env
# Edit .env and add your EVM_PRIVATE_KEY
```

## Quick Start

```bash
# 1. Create a wallet
x402 setup

# 2. Fund your wallet with USDC on Base (send to the address shown)

# 3. Check balance
x402 balance

# 4. Pay for a resource
x402 pay https://api.example.com/paid-endpoint

# 5. Fetch with auto-payment
x402 fetch https://api.example.com/data --json

# 6. Create a payment link (requires x402-links-server)
x402 create-link --name "My API" --price 1.00 --url https://api.example.com/premium
```

## Commands

### setup — Create or Configure Wallet

Interactive setup that generates a new wallet or accepts an existing private key. Saves configuration to `~/.x402/.env`.

```bash
x402 setup
```

**Security:** If you choose to use an existing private key, you'll see a warning. We recommend using a **dedicated wallet** with limited funds for automated agents.

---

### balance — Check Wallet Balances

Show your wallet address, USDC balance (for payments), and ETH balance (for gas). Warns if either balance is low.

```bash
x402 balance
x402 balance --json
x402 balance --full
```

| Flag | Description | Default |
|------|-------------|---------|
| `--json` | Output as JSON (address, network, chainId, balances) | — |
| `--full` | Show full wallet address instead of truncated | — |
| `-h, --help` | Show help | — |

---

### pay — Pay for an x402-Gated Resource

Make a request to an x402-gated URL. If the server responds with HTTP 402, the CLI extracts payment requirements, verifies the amount is within your max limit, and automatically signs and sends payment. Shows the response body after successful payment.

```bash
x402 pay https://api.example.com/data
x402 pay https://api.example.com/submit --method POST --body '{"data":"value"}'
x402 pay https://api.example.com/data --max 5
x402 pay https://api.example.com/data --dry-run
```

| Flag | Description | Default |
|------|-------------|---------|
| `<url>` | The URL of the x402-gated resource (positional) | **required** |
| `--method` | HTTP method | `GET` |
| `--body` | Request body (for POST/PUT requests) | — |
| `--header` | Add custom header (can be used multiple times) | — |
| `--max` | Maximum payment in USD (overrides config) | from config |
| `--dry-run` | Show payment details without paying | — |
| `-h, --help` | Show help | — |

If the URL does not require payment (non-402 response), the response is returned directly.

---

### fetch — Fetch with Automatic Payment

A simpler, pipe-friendly version of `pay`. Uses the x402 SDK's wrapped fetch to handle 402 responses automatically. Supports `--json` and `--raw` output modes for easy integration with scripts and agents.

```bash
x402 fetch https://api.example.com/data
x402 fetch https://api.example.com/data --json
x402 fetch https://api.example.com/data --raw
x402 fetch https://api.example.com/submit --method POST --body '{"key":"value"}'
```

| Flag | Description | Default |
|------|-------------|---------|
| `<url>` | The URL to fetch (positional) | **required** |
| `--method` | HTTP method | `GET` |
| `--body` | Request body (for POST/PUT) | — |
| `--header` | Add header as `"Key: Value"` | — |
| `--json` | Output as JSON only (for piping to other tools) | — |
| `--raw` | Output raw response body only (no headers or status) | — |
| `-h, --help` | Show help | — |

---

### create-link — Create a Payment Link

Create a payment link via the [21.cash](https://21.cash) x402-links-server. You can gate a URL or text content behind a USDC payment. Requires `X402_LINKS_API_URL` environment variable. Link creation costs $0.10 USDC, paid automatically via x402.

```bash
x402 create-link --name "Premium Guide" --price 5.00 --url https://mysite.com/guide.pdf
x402 create-link --name "Secret Message" --price 0.50 --text "The secret is..."
x402 create-link --name "API Access" --price 1.00 --url https://api.example.com/data --webhook https://mysite.com/webhook
```

| Flag | Description | Default |
|------|-------------|---------|
| `--name` | Name of the payment link | **required** |
| `--price` | Price in USD (e.g., `"5.00"` or `"0.10"`) | **required** |
| `--url` | URL to gate behind payment | — |
| `--text` | Text content to gate behind payment | — |
| `--desc` | Description of the link | — |
| `--webhook` | Webhook URL for payment notifications | — |
| `--json` | Output as JSON | — |
| `-h, --help` | Show help | — |

> **Note:** Either `--url` or `--text` is required. The link is deployed as a smart contract on Base.

---

### link-info — Get Payment Link Details

Look up details of a payment link by its router address or full URL.

```bash
x402 link-info 0x1234...5678
x402 link-info https://21.cash/pay/0x1234...5678
```

| Flag | Description | Default |
|------|-------------|---------|
| `<address>` | Router contract address or full payment URL (positional) | **required** |
| `--json` | Output as JSON | — |
| `-h, --help` | Show help | — |

## Configuration

Config is loaded from these locations (in order of priority):

1. Environment variables
2. `.env` file in current directory
3. `~/.x402/.env` (global config)

### Environment Variables

#### Required

| Variable | Description |
|----------|-------------|
| `EVM_PRIVATE_KEY` | Your wallet private key (0x-prefixed). Used to sign payment authorizations. |

#### Network Settings

| Variable | Description | Default |
|----------|-------------|---------|
| `X402_NETWORK` | `mainnet` (Base, chain 8453) or `testnet` (Base Sepolia, chain 84532) | `mainnet` |
| `X402_MAX_PAYMENT_USD` | Safety limit — payments exceeding this are rejected unless `--max` is used | `10` |
| `X402_FACILITATOR_URL` | Custom facilitator URL | Coinbase (mainnet) / x402.org (testnet) |
| `X402_VERBOSE` | Enable verbose logging (`1` = on, `0` = off) | `0` |

#### 21.cash Integration (for link commands)

| Variable | Description |
|----------|-------------|
| `X402_LINKS_API_URL` | Base URL of x402-links-server (e.g., `https://21.cash`) |

## Global Options

| Flag | Description |
|------|-------------|
| `-h, --help` | Show help for a command |
| `-v, --version` | Show CLI version |

## CLI Reference

| Category | Command | Description |
|----------|---------|-------------|
| **Setup** | `setup` | Create or configure your x402 wallet |
| **Info** | `balance` | Check wallet USDC and ETH balances |
| **Payments** | `pay <url>` | Pay for an x402-gated resource (verbose output) |
| **Payments** | `fetch <url>` | Fetch with auto-payment (pipe-friendly `--json`/`--raw`) |
| **Links** | `create-link` | Create a payment link to sell content (21.cash) |
| **Links** | `link-info <addr>` | Get info about a payment link |

## For Agents

This skill is designed for use with AI agents (Claude Code, OpenClaw, etc.). The `SKILL.md` file contains full agent-readable documentation. Agents can use the `--json` flag on all commands for structured output:

```bash
# Structured balance output
x402 balance --json

# Pipe-friendly fetch
x402 fetch https://api.example.com/data --json

# Raw output for further processing
x402 fetch https://api.example.com/data --raw
```

## Backup Your Private Key

Your private key is stored in `~/.x402/.env`. **If lost, your funds cannot be recovered.**

### Recommended Backup Methods

1. **Password Manager** (Recommended)
   - Store in 1Password, Bitwarden, or similar
   - Create a secure note with your private key

2. **Encrypted File**
   ```bash
   gpg -c ~/.x402/.env
   # Store the encrypted .env.gpg file securely
   ```

3. **Paper Backup** (for larger amounts)
   - Write down the private key
   - Store in a safe or safety deposit box

### View Your Private Key

```bash
cat ~/.x402/.env | grep EVM_PRIVATE_KEY
```

### Recovery

```bash
mkdir -p ~/.x402
echo "EVM_PRIVATE_KEY=0x...your_backed_up_key..." > ~/.x402/.env
chmod 600 ~/.x402/.env
x402 balance  # verify
```

## Security Best Practices

- **Use a dedicated wallet** — Never use your main wallet with automated agents
- **Limit funds** — Only transfer what you need for payments
- **Set payment limits** — Configure `X402_MAX_PAYMENT_USD` to cap exposure
- **Test first** — Use `X402_NETWORK=testnet` before mainnet
- **Protect the config** — Keep `~/.x402/.env` with 600 permissions
- **Never share** — Your private key gives full access to your wallet

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ya7ya",
  "slug": "agentic-x402",
  "displayName": "Agentic X402",
  "latest": {
    "version": "0.2.6",
    "publishedAt": 1771065257000,
    "commit": "https://github.com/openclaw/skills/commit/ebb299dcfb695b41539d22d297413fabf311eb23"
  },
  "history": [
    {
      "version": "0.2.1",
      "publishedAt": 1770819844811,
      "commit": "https://github.com/openclaw/skills/commit/a8c0c55a949620034d012ca64228c168e1b22c95"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770722757447,
      "commit": "https://github.com/openclaw/skills/commit/2f645b5a535917ad56eabac639248171ddaf9712"
    }
  ]
}
```

### bin/cli.ts

```typescript
#!/usr/bin/env npx tsx
// x402 CLI - Agent skill for x402 payments

import { spawn } from 'child_process';
import { resolve, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const scriptsDir = resolve(__dirname, '../scripts');

interface Command {
  script: string;
  description: string;
  category: 'setup' | 'info' | 'payments' | 'links';
}

const commands: Record<string, Command> = {
  // Setup commands
  setup: {
    script: 'commands/setup.ts',
    description: 'Create or configure your x402 wallet',
    category: 'setup',
  },

  // Info commands
  balance: {
    script: 'commands/balance.ts',
    description: 'Check wallet USDC and ETH balances',
    category: 'info',
  },

  // Payment commands
  pay: {
    script: 'commands/pay.ts',
    description: 'Pay for an x402-gated resource',
    category: 'payments',
  },
  fetch: {
    script: 'commands/fetch-paid.ts',
    description: 'Fetch URL with automatic x402 payment',
    category: 'payments',
  },

  // Link commands (21cash integration)
  'create-link': {
    script: 'commands/create-link.ts',
    description: 'Create a payment link to sell content',
    category: 'links',
  },
  'link-info': {
    script: 'commands/link-info.ts',
    description: 'Get info about a payment link',
    category: 'links',
  },
  routers: {
    script: 'commands/routers.ts',
    description: 'List routers where your wallet is a beneficiary',
    category: 'links',
  },
  distribute: {
    script: 'commands/distribute.ts',
    description: 'Distribute USDC from a PaymentRouter',
    category: 'links',
  },
};

function showHelp() {
  console.log(`
x402 - Agent skill for x402 payments

Usage: x402 <command> [arguments]

Setup:
  setup               Create or configure your x402 wallet

Info Commands:
  balance             Check wallet USDC and ETH balances

Payment Commands:
  pay <url>           Pay for an x402-gated resource
  fetch <url>         Fetch URL with automatic x402 payment

Link Commands (21cash integration):
  create-link         Create a payment link to sell content
  link-info <addr>    Get info about a payment link
  routers             List routers where your wallet is a beneficiary
  distribute <addr>   Distribute USDC from a PaymentRouter

Options:
  -h, --help          Show this help
  -v, --version       Show version

Getting Started:
  1. Run "x402 setup" to create a new wallet
  2. Fund your wallet with USDC on Base
  3. Run "x402 balance" to verify
  4. Use "x402 pay <url>" to pay for resources

For command-specific help: x402 <command> --help
`);
}

function showVersion() {
  console.log('agentic-x402 v0.2.1');
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === '-h' || args[0] === '--help' || args[0] === 'help') {
    showHelp();
    process.exit(0);
  }

  if (args[0] === '-v' || args[0] === '--version' || args[0] === 'version') {
    showVersion();
    process.exit(0);
  }

  const commandName = args[0];
  const command = commands[commandName];

  if (!command) {
    console.error(`Unknown command: ${commandName}`);
    console.error('Run "x402 --help" for available commands.');
    process.exit(1);
  }

  const scriptPath = resolve(scriptsDir, command.script);
  const commandArgs = args.slice(1);

  // Run the script with tsx
  const child = spawn('npx', ['tsx', scriptPath, ...commandArgs], {
    stdio: 'inherit',
    env: {
      ...process.env,
      X402_CWD: process.cwd(),
    },
  });

  child.on('close', (code) => {
    process.exit(code ?? 0);
  });

  child.on('error', (err) => {
    console.error('Failed to run command:', err.message);
    process.exit(1);
  });
}

main();
```

### bin/x402.js

```javascript
#!/usr/bin/env node
// x402 CLI wrapper - runs the TypeScript CLI via tsx

import { spawn } from 'child_process';
import { dirname, resolve } from 'path';
import { fileURLToPath } from 'url';
import { existsSync } from 'fs';

const __dirname = dirname(fileURLToPath(import.meta.url));
const cliPath = resolve(__dirname, 'cli.ts');

// Find tsx binary
function findTsx() {
  // Check local node_modules first
  const localTsx = resolve(__dirname, '../node_modules/.bin/tsx');
  if (existsSync(localTsx)) {
    return localTsx;
  }

  // Fall back to npx
  return null;
}

const tsxPath = findTsx();

// Suppress experimental warnings
const env = {
  ...process.env,
  NODE_NO_WARNINGS: '1',
  X402_CWD: process.cwd(),
};

let child;

if (tsxPath) {
  // Use local tsx directly
  child = spawn(tsxPath, [cliPath, ...process.argv.slice(2)], {
    stdio: 'inherit',
    env,
  });
} else {
  // Fall back to npx tsx
  child = spawn('npx', ['tsx', cliPath, ...process.argv.slice(2)], {
    stdio: 'inherit',
    env,
  });
}

child.on('close', (code) => {
  process.exit(code ?? 0);
});

child.on('error', (err) => {
  console.error('Failed to start x402 CLI:', err.message);
  console.error('Make sure tsx is installed: npm install -g tsx');
  process.exit(1);
});
```

### config/example.env

```env
# x402 Agent Skill Configuration
# Copy this file to .env in your working directory

# =============================================================================
# REQUIRED: Wallet Configuration
# =============================================================================

# Your EVM wallet private key (with 0x prefix)
# This wallet will be used to sign payment authorizations
# SECURITY: Never commit this file with real keys!
EVM_PRIVATE_KEY=0x...your_private_key_here...

# =============================================================================
# NETWORK SETTINGS
# =============================================================================

# Network to use: mainnet or testnet
# - mainnet: Base mainnet (real USDC, real payments)
# - testnet: Base Sepolia (test tokens only)
X402_NETWORK=mainnet

# Maximum payment amount in USD (safety limit)
# Payments exceeding this will be rejected unless --max is specified
X402_MAX_PAYMENT_USD=10

# Slippage tolerance in basis points (100 bps = 1%)
# X402_SLIPPAGE_BPS=50

# =============================================================================
# FACILITATOR (Optional)
# =============================================================================

# Custom facilitator URL (leave blank for defaults)
# - Mainnet default: https://api.cdp.coinbase.com/platform/v2/x402
# - Testnet default: https://x402.org/facilitator
# X402_FACILITATOR_URL=

# =============================================================================
# 21CASH INTEGRATION (Optional - for creating payment links)
# =============================================================================

# x402-links-server API URL (link creation is gated by x402 payment)
# Example: https://your-21cash-instance.com or https://21.cash
# X402_LINKS_API_URL=https://your-server.com

# =============================================================================
# DEBUG
# =============================================================================

# Enable verbose logging (1 = enabled, 0 = disabled)
# X402_VERBOSE=0
```

### package.json

```json
{
  "name": "agentic-x402",
  "version": "0.2.6",
  "description": "Agent skill for x402 payments - pay for and sell gated content",
  "type": "module",
  "bin": {
    "x402": "./bin/x402.js"
  },
  "files": [
    "bin/",
    "scripts/",
    "config/example.env",
    "README.md",
    "SKILL.md"
  ],
  "scripts": {
    "setup": "tsx scripts/commands/setup.ts",
    "pay": "tsx scripts/commands/pay.ts",
    "fetch": "tsx scripts/commands/fetch-paid.ts",
    "balance": "tsx scripts/commands/balance.ts",
    "create-link": "tsx scripts/commands/create-link.ts",
    "link-info": "tsx scripts/commands/link-info.ts"
  },
  "keywords": [
    "x402",
    "agent-skills",
    "ai-agents",
    "payments",
    "crypto",
    "usdc",
    "base",
    "ethereum"
  ],
  "author": "monemetrics",
  "license": "MIT",
  "dependencies": {
    "@x402/fetch": "^2.3.0",
    "@x402/core": "^2.3.0",
    "@x402/evm": "^2.3.0",
    "viem": "^2.21.0",
    "dotenv": "^16.4.0",
    "tsx": "^4.19.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "typescript": "^5.7.0"
  },
  "engines": {
    "node": ">=20.0.0"
  },
  "packageManager": "pnpm@9.0.0"
}
```

### scripts/commands/balance.ts

```typescript
#!/usr/bin/env npx tsx
// Check wallet balances

import { getClient, getWalletAddress, getUsdcBalance, getEthBalance } from '../core/client.js';
import { parseArgs, formatCrypto, truncateAddress } from '../core/utils.js';

async function main() {
  const { flags } = parseArgs(process.argv.slice(2));

  if (flags.help || flags.h) {
    console.log(`
x402 balance - Check wallet balances

Usage: x402 balance [options]

Options:
  --json       Output as JSON
  --full       Show full addresses
  -h, --help   Show this help

Shows:
  - Wallet address
  - USDC balance (for payments)
  - ETH balance (for gas)
`);
    process.exit(0);
  }

  const jsonOutput = flags.json === true;
  const fullAddress = flags.full === true;

  try {
    const client = getClient();
    const address = getWalletAddress();

    const [usdc, eth] = await Promise.all([
      getUsdcBalance(),
      getEthBalance(),
    ]);

    if (jsonOutput) {
      console.log(JSON.stringify({
        address,
        network: client.config.network,
        chainId: client.config.chainId,
        balances: {
          usdc: {
            raw: usdc.raw.toString(),
            formatted: usdc.formatted,
          },
          eth: {
            raw: eth.raw.toString(),
            formatted: eth.formatted,
          },
        },
      }));
      return;
    }

    console.log('x402 Wallet Balance');
    console.log('===================');
    console.log('');
    console.log(`Address: ${address}`);
    const networkName = client.config.chainId === 8453 ? 'Base mainnet' : 'Base Sepolia';
    console.log(`Network: ${networkName} (chain ${client.config.chainId})`);
    console.log('');
    console.log('Balances:');
    console.log(`  USDC: ${formatCrypto(usdc.formatted, 'USDC', 2)}`);
    console.log(`  ETH:  ${formatCrypto(eth.formatted, 'ETH', 6)}`);

    // Warnings
    const usdcNum = parseFloat(usdc.formatted);

    if (usdcNum < 1) {
      console.log('');
      console.log('Warning: Low USDC balance. Fund your wallet to make payments.');
    }

  } catch (error) {
    if (jsonOutput) {
      console.log(JSON.stringify({
        success: false,
        error: error instanceof Error ? error.message : String(error),
      }));
    } else {
      console.error('Error:', error instanceof Error ? error.message : String(error));
    }
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/create-link.ts

```typescript
#!/usr/bin/env npx tsx
// Create a payment link via 21cash x402-links-server

import { getClient, getWalletAddress } from '../core/client.js';
import { parseArgs, formatUsd, isValidUrl, formatError, truncateAddress } from '../core/utils.js';
import { getConfig } from '../core/config.js';

interface CreateLinkRequest {
  name: string;
  description?: string;
  price: string;
  creatorAddress: string;
  chainId: number;
  gatedUrl?: string;
  gatedText?: string;
  webhookUrl?: string;
}

interface CreateLinkResponse {
  success: boolean;
  link?: {
    id: string;
    url: string;
    routerAddress: string;
    amount: string;
    tokenAddress: string;
    chainId: number;
    chainName: string;
    hasGatedContent: boolean;
    deployTxHash?: string;
  };
  error?: string;
}

async function main() {
  const { positional, flags } = parseArgs(process.argv.slice(2));

  if (flags.help || flags.h) {
    console.log(`
x402 create-link - Create a payment link

Usage: x402 create-link --name <name> --price <price> [options]

Required:
  --name       Name of the payment link
  --price      Price in USD (e.g., "5.00" or "0.10")

Content (one required):
  --url        URL to gate behind payment
  --text       Text content to gate behind payment

Options:
  --desc       Description of the link
  --webhook    Webhook URL for payment notifications
  --json       Output as JSON
  -h, --help   Show this help

Environment:
  X402_LINKS_API_URL   Base URL of x402-links-server (default: https://21.cash)

Examples:
  x402 create-link --name "Premium Guide" --price 5.00 --url https://mysite.com/guide.pdf
  x402 create-link --name "Secret Message" --price 0.50 --text "The secret is..."
  x402 create-link --name "API Access" --price 1.00 --url https://api.example.com/data --webhook https://mysite.com/webhook
`);
    process.exit(0);
  }

  const config = getConfig();

  const name = flags.name as string;
  const price = flags.price as string;
  const gatedUrl = flags.url as string | undefined;
  const gatedText = flags.text as string | undefined;
  const description = flags.desc as string | undefined;
  const webhookUrl = flags.webhook as string | undefined;
  const jsonOutput = flags.json === true;

  // Validate required fields
  if (!name) {
    console.error('Error: --name is required');
    process.exit(1);
  }

  if (!price) {
    console.error('Error: --price is required');
    process.exit(1);
  }

  if (!gatedUrl && !gatedText) {
    console.error('Error: Either --url or --text is required');
    process.exit(1);
  }

  if (gatedUrl && !isValidUrl(gatedUrl)) {
    console.error('Error: Invalid URL provided for --url');
    process.exit(1);
  }

  if (webhookUrl && !isValidUrl(webhookUrl)) {
    console.error('Error: Invalid URL provided for --webhook');
    process.exit(1);
  }

  try {
    const client = getClient();
    const creatorAddress = getWalletAddress();

    const requestBody: CreateLinkRequest = {
      name,
      price,
      creatorAddress,
      chainId: config.chainId,
    };

    if (description) requestBody.description = description;
    if (gatedUrl) requestBody.gatedUrl = gatedUrl;
    if (gatedText) requestBody.gatedText = gatedText;
    if (webhookUrl) requestBody.webhookUrl = webhookUrl;

    if (!jsonOutput) {
      console.log('Creating payment link...');
      console.log(`  Name: ${name}`);
      console.log(`  Price: ${formatUsd(parseFloat(price))}`);
      console.log(`  Creator: ${truncateAddress(creatorAddress)}`);
      console.log(`  Network: ${config.chainId === 8453 ? 'Base mainnet' : 'Base Sepolia'} (chain ${config.chainId})`);
      console.log('');
    }

    const apiUrl = `${config.x402LinksApiUrl}/api/links/programmatic`;

    const response = await client.fetchWithPayment(apiUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(requestBody),
    });

    const data: CreateLinkResponse = await response.json();

    if (!response.ok || !data.success) {
      if (jsonOutput) {
        console.log(JSON.stringify({ success: false, error: data.error || 'Unknown error' }));
      } else {
        console.error('Error creating link:', data.error || 'Unknown error');
      }
      process.exit(1);
    }

    if (jsonOutput) {
      console.log(JSON.stringify(data));
      return;
    }

    console.log('Payment link created!');
    console.log('');
    console.log(`URL: ${data.link!.url}`);
    console.log(`Router: ${truncateAddress(data.link!.routerAddress)}`);
    console.log(`Chain: ${data.link!.chainName}`);

    if (data.link!.deployTxHash) {
      console.log(`Deploy TX: ${truncateAddress(data.link!.deployTxHash)}`);
    }

    console.log('');
    console.log('Share this URL to accept payments:');
    console.log(data.link!.url);

  } catch (error) {
    if (jsonOutput) {
      console.log(JSON.stringify({
        success: false,
        error: formatError(error),
      }));
    } else {
      console.error('Error:', formatError(error));
    }
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/distribute.ts

```typescript
#!/usr/bin/env npx tsx
// Distribute accumulated USDC from a PaymentRouter

import { getClient, getWalletAddress, getEthBalance } from '../core/client.js';
import { parseArgs, formatCrypto, truncateAddress, formatError } from '../core/utils.js';
import { getConfig, getUsdcAddress } from '../core/config.js';
import { formatUnits, parseUnits } from 'viem';

const ERC20_BALANCE_ABI = [{
  name: 'balanceOf',
  type: 'function',
  stateMutability: 'view',
  inputs: [{ name: 'account', type: 'address' }],
  outputs: [{ name: '', type: 'uint256' }],
}] as const;

const PAYMENT_ROUTER_ABI = [{
  name: 'distribute',
  type: 'function',
  stateMutability: 'nonpayable',
  inputs: [
    { name: 'token', type: 'address' },
    { name: 'amount', type: 'uint256' },
  ],
  outputs: [],
}] as const;

const MIN_ETH_FOR_GAS = 0.0001; // Minimum ETH required for gas

async function main() {
  const { positional, flags } = parseArgs(process.argv.slice(2));

  if (positional.length === 0 || flags.help || flags.h) {
    console.log(`
x402 distribute - Distribute USDC from a PaymentRouter

Usage: x402 distribute <router-address> [options]

Arguments:
  router-address   The PaymentRouter contract address

Options:
  --amount <amt>   Distribute a specific USDC amount (e.g., "10.00"). Defaults to full balance.
  --force          Skip gas balance warning
  --json           Output as JSON
  -h, --help       Show this help

Examples:
  x402 distribute 0x1234...5678
  x402 distribute 0x1234...5678 --amount 5.00
  x402 distribute 0x1234...5678 --force --json
`);
    process.exit(0);
  }

  const config = getConfig();
  const jsonOutput = flags.json === true;
  const force = flags.force === true;
  const specifiedAmount = flags.amount as string | undefined;

  // Validate router address
  const routerAddress = positional[0];
  if (!routerAddress.startsWith('0x') || routerAddress.length !== 42) {
    const msg = 'Invalid router address. Must be a 0x-prefixed 40-character hex string.';
    if (jsonOutput) {
      console.log(JSON.stringify({ success: false, error: msg }));
    } else {
      console.error(`Error: ${msg}`);
    }
    process.exit(1);
  }

  try {
    const client = getClient();
    const walletAddress = getWalletAddress();
    const usdcAddress = getUsdcAddress(config.chainId);
    const routerAddr = routerAddress as `0x${string}`;

    // Read router's USDC balance
    const routerBalance = await client.publicClient.readContract({
      address: usdcAddress,
      abi: ERC20_BALANCE_ABI,
      functionName: 'balanceOf',
      args: [routerAddr],
    });

    const routerBalanceFormatted = formatUnits(routerBalance, 6);

    if (routerBalance === 0n) {
      if (jsonOutput) {
        console.log(JSON.stringify({ success: false, error: 'Router has no USDC balance to distribute' }));
      } else {
        console.log('Router has no USDC balance to distribute.');
      }
      return;
    }

    // Determine amount to distribute
    let distributeAmount: bigint;
    if (specifiedAmount) {
      distributeAmount = parseUnits(specifiedAmount, 6);
      if (distributeAmount > routerBalance) {
        const msg = `Requested amount (${specifiedAmount} USDC) exceeds router balance (${routerBalanceFormatted} USDC)`;
        if (jsonOutput) {
          console.log(JSON.stringify({ success: false, error: msg }));
        } else {
          console.error(`Error: ${msg}`);
        }
        process.exit(1);
      }
    } else {
      distributeAmount = routerBalance;
    }

    // Check ETH for gas
    if (!force) {
      const eth = await getEthBalance();
      const ethNum = parseFloat(eth.formatted);
      if (ethNum < MIN_ETH_FOR_GAS) {
        const msg = `Low ETH balance (${formatCrypto(eth.formatted, 'ETH', 6)}). Need at least ${MIN_ETH_FOR_GAS} ETH for gas. Use --force to skip this check.`;
        if (jsonOutput) {
          console.log(JSON.stringify({ success: false, error: msg }));
        } else {
          console.error(`Warning: ${msg}`);
        }
        process.exit(1);
      }
    }

    const distributeFormatted = formatUnits(distributeAmount, 6);

    if (!jsonOutput) {
      console.log('Distributing USDC from PaymentRouter');
      console.log('====================================');
      console.log('');
      console.log(`Router:  ${routerAddress}`);
      console.log(`Balance: ${formatCrypto(routerBalanceFormatted, 'USDC', 2)}`);
      console.log(`Amount:  ${formatCrypto(distributeFormatted, 'USDC', 2)}`);
      console.log(`Caller:  ${truncateAddress(walletAddress)}`);
      console.log('');
      console.log('Submitting transaction...');
    }

    // Call distribute(token, amount)
    const txHash = await client.walletClient.writeContract({
      address: routerAddr,
      abi: PAYMENT_ROUTER_ABI,
      functionName: 'distribute',
      args: [usdcAddress, distributeAmount],
    });

    if (!jsonOutput) {
      console.log(`TX submitted: ${txHash}`);
      console.log('Waiting for confirmation...');
    }

    // Wait for receipt
    const receipt = await client.publicClient.waitForTransactionReceipt({ hash: txHash });

    const success = receipt.status === 'success';

    if (jsonOutput) {
      console.log(JSON.stringify({
        success,
        routerAddress,
        amount: distributeFormatted,
        amountRaw: distributeAmount.toString(),
        transactionHash: txHash,
        blockNumber: receipt.blockNumber.toString(),
        status: receipt.status,
      }));
      return;
    }

    if (success) {
      console.log('');
      console.log('Distribution successful!');
      console.log(`TX: ${txHash}`);
      console.log(`Block: ${receipt.blockNumber}`);
      console.log(`Distributed: ${formatCrypto(distributeFormatted, 'USDC', 2)}`);
    } else {
      console.error('');
      console.error('Transaction reverted.');
      console.error(`TX: ${txHash}`);
      process.exit(1);
    }

  } catch (error) {
    if (jsonOutput) {
      console.log(JSON.stringify({ success: false, error: formatError(error) }));
    } else {
      console.error('Error:', formatError(error));
    }
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/fetch-paid.ts

```typescript
#!/usr/bin/env npx tsx
// Fetch a URL with automatic x402 payment handling
// This is a simpler version that just fetches and returns the response

import { getClient } from '../core/client.js';
import { parseArgs, isValidUrl, formatError, truncateAddress } from '../core/utils.js';

async function main() {
  const { positional, flags } = parseArgs(process.argv.slice(2));

  if (positional.length === 0 || flags.help || flags.h) {
    console.log(`
x402 fetch - Fetch URL with automatic x402 payment

Usage: x402 fetch <url> [options]

Arguments:
  url          The URL to fetch

Options:
  --method     HTTP method (default: GET)
  --body       Request body (for POST/PUT)
  --header     Add header as "Key: Value"
  --json       Output as JSON only (for piping)
  --raw        Output raw response body only
  -h, --help   Show this help

Examples:
  x402 fetch https://api.example.com/data
  x402 fetch https://api.example.com/data --json
  x402 fetch https://api.example.com/submit --method POST --body '{"key":"value"}'
`);
    process.exit(0);
  }

  const url = positional[0];

  if (!isValidUrl(url)) {
    console.error('Error: Invalid URL provided');
    process.exit(1);
  }

  const method = (flags.method as string) || 'GET';
  const body = flags.body as string | undefined;
  const jsonOnly = flags.json === true;
  const rawOnly = flags.raw === true;

  const client = getClient();

  if (!jsonOnly && !rawOnly) {
    console.log(`Fetching: ${url}`);
    console.log(`Wallet: ${truncateAddress(client.account.address)}`);
    console.log('');
  }

  try {
    const headers: Record<string, string> = {
      'Accept': 'application/json',
    };

    if (body) {
      headers['Content-Type'] = 'application/json';
    }

    // Use the x402-wrapped fetch which handles 402 automatically
    const response = await client.fetchWithPayment(url, {
      method,
      body: body ? body : undefined,
      headers: Object.keys(headers).length > 0 ? headers : undefined,
    });

    if (!response.ok) {
      if (!jsonOnly && !rawOnly) {
        console.error(`Request failed: ${response.status} ${response.statusText}`);
      }

      if (jsonOnly) {
        console.log(JSON.stringify({
          success: false,
          status: response.status,
          error: response.statusText,
        }));
      }

      process.exit(1);
    }

    const contentType = response.headers.get('content-type');

    if (rawOnly) {
      // Output raw body
      const text = await response.text();
      process.stdout.write(text);
      return;
    }

    if (contentType?.includes('application/json')) {
      const data = await response.json();

      if (jsonOnly) {
        console.log(JSON.stringify(data));
      } else {
        console.log('Response:');
        console.log(JSON.stringify(data, null, 2));
      }
    } else {
      const text = await response.text();

      if (jsonOnly) {
        console.log(JSON.stringify({ success: true, body: text }));
      } else {
        console.log('Response:');
        console.log(text);
      }
    }

  } catch (error) {
    if (jsonOnly) {
      console.log(JSON.stringify({
        success: false,
        error: formatError(error),
      }));
    } else {
      console.error('Error:', formatError(error));
    }
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/link-info.ts

```typescript
#!/usr/bin/env npx tsx
// Get info about a payment link

import { parseArgs, formatUsd, formatError, truncateAddress } from '../core/utils.js';
import { getConfig } from '../core/config.js';

interface LinkDetails {
  success: boolean;
  details?: {
    name: string;
    description?: string;
    amount: string;
    routerAddress: string;
    chainId: number;
    chainName: string;
    tokenAddress: string;
    hasGatedContent: boolean;
  };
  error?: string;
}

async function main() {
  const { positional, flags } = parseArgs(process.argv.slice(2));

  if (positional.length === 0 || flags.help || flags.h) {
    console.log(`
x402 link-info - Get info about a payment link

Usage: x402 link-info <router-address> [options]

Arguments:
  router-address   The router contract address or full URL

Options:
  --json       Output as JSON
  -h, --help   Show this help

Examples:
  x402 link-info 0x1234...5678
  x402 link-info https://21.cash/pay/0x1234...5678
`);
    process.exit(0);
  }

  const config = getConfig();

  if (!config.x402LinksApiUrl) {
    console.error('Error: X402_LINKS_API_URL environment variable is required');
    process.exit(1);
  }

  const jsonOutput = flags.json === true;

  // Extract router address from input (could be URL or raw address)
  let routerAddress = positional[0];

  // If it's a URL, extract the router address from the path
  if (routerAddress.startsWith('http')) {
    try {
      const url = new URL(routerAddress);
      const pathParts = url.pathname.split('/');
      routerAddress = pathParts[pathParts.length - 1];
    } catch {
      console.error('Error: Invalid URL provided');
      process.exit(1);
    }
  }

  // Validate it looks like an address
  if (!routerAddress.startsWith('0x') || routerAddress.length !== 42) {
    console.error('Error: Invalid router address. Must be a 0x-prefixed 40-character hex string.');
    process.exit(1);
  }

  try {
    const apiUrl = `${config.x402LinksApiUrl}/api/links/${routerAddress}/details`;

    const response = await fetch(apiUrl);
    const data: LinkDetails = await response.json();

    if (!response.ok || !data.success) {
      if (jsonOutput) {
        console.log(JSON.stringify({ success: false, error: data.error || 'Link not found' }));
      } else {
        console.error('Error:', data.error || 'Link not found');
      }
      process.exit(1);
    }

    if (jsonOutput) {
      console.log(JSON.stringify(data));
      return;
    }

    const details = data.details!;

    console.log('Payment Link Details');
    console.log('====================');
    console.log('');
    console.log(`Name: ${details.name}`);

    if (details.description) {
      console.log(`Description: ${details.description}`);
    }

    console.log('');
    console.log(`Price: ${formatUsd(parseFloat(details.amount))}`);
    console.log(`Router: ${details.routerAddress}`);
    console.log(`Chain: ${details.chainName} (${details.chainId})`);
    console.log(`Token: ${truncateAddress(details.tokenAddress)}`);
    console.log(`Has Content: ${details.hasGatedContent ? 'Yes' : 'No'}`);

    console.log('');
    console.log('Payment URL:');
    console.log(`${config.x402LinksApiUrl}/pay/${details.routerAddress}`);

  } catch (error) {
    if (jsonOutput) {
      console.log(JSON.stringify({
        success: false,
        error: formatError(error),
      }));
    } else {
      console.error('Error:', formatError(error));
    }
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/pay.ts

```typescript
#!/usr/bin/env npx tsx
// Pay for an x402-gated resource

import { getClient } from '../core/client.js';
import { parseArgs, formatUsd, isValidUrl, formatError, truncateAddress } from '../core/utils.js';

async function main() {
  const { positional, flags } = parseArgs(process.argv.slice(2));

  if (positional.length === 0 || flags.help || flags.h) {
    console.log(`
x402 pay - Pay for an x402-gated resource

Usage: x402 pay <url> [options]

Arguments:
  url          The URL of the x402-gated resource

Options:
  --method     HTTP method (default: GET)
  --body       Request body (for POST/PUT)
  --header     Add header (can be used multiple times)
  --max        Maximum payment in USD (default: from config)
  --dry-run    Show payment details without paying
  -h, --help   Show this help

Examples:
  x402 pay https://api.example.com/data
  x402 pay https://api.example.com/submit --method POST --body '{"data":"value"}'
  x402 pay https://api.example.com/data --max 5
  x402 pay https://api.example.com/data --dry-run
`);
    process.exit(0);
  }

  const url = positional[0];

  if (!isValidUrl(url)) {
    console.error('Error: Invalid URL provided');
    process.exit(1);
  }

  const method = (flags.method as string) || 'GET';
  const body = flags.body as string | undefined;
  const maxPayment = flags.max ? parseFloat(flags.max as string) : undefined;
  const dryRun = flags['dry-run'] === true;

  const client = getClient();

  console.log(`Fetching: ${url}`);
  console.log(`Method: ${method}`);
  console.log(`Wallet: ${truncateAddress(client.account.address)}`);
  const networkName = client.config.chainId === 8453 ? 'Base mainnet' : 'Base Sepolia';
  console.log(`Network: ${networkName} (chain ${client.config.chainId})`);
  console.log('');

  try {
    // First, make initial request to see if payment is required
    const initialResponse = await fetch(url, {
      method,
      body: body ? body : undefined,
      headers: {
        'Accept': 'application/json',
        ...(body ? { 'Content-Type': 'application/json' } : {}),
      },
    });

    if (initialResponse.status !== 402) {
      // No payment required - just return the response
      console.log('No payment required for this resource.');
      console.log(`Status: ${initialResponse.status}`);

      if (initialResponse.ok) {
        const contentType = initialResponse.headers.get('content-type');
        if (contentType?.includes('application/json')) {
          const data = await initialResponse.json();
          console.log('\nResponse:');
          console.log(JSON.stringify(data, null, 2));
        } else {
          const text = await initialResponse.text();
          console.log('\nResponse:');
          console.log(text);
        }
      }
      return;
    }

    // Extract payment requirements from 402 response
    const paymentRequired = initialResponse.headers.get('x-payment');
    let paymentInfo: any = null;

    if (paymentRequired) {
      try {
        paymentInfo = JSON.parse(Buffer.from(paymentRequired, 'base64').toString());
      } catch {
        // Try parsing body instead
        try {
          paymentInfo = await initialResponse.json();
        } catch {
          console.error('Could not parse payment requirements');
          process.exit(1);
        }
      }
    } else {
      // Try getting from response body
      try {
        paymentInfo = await initialResponse.json();
      } catch {
        console.error('No payment information found in 402 response');
        process.exit(1);
      }
    }

    console.log('Payment Required:');

    if (paymentInfo.accepts) {
      for (const accept of paymentInfo.accepts) {
        console.log(`  Scheme: ${accept.scheme}`);
        console.log(`  Price: ${accept.price || formatUsd(accept.maxAmountRequired || '0')}`);
        console.log(`  Network: ${accept.network}`);
        console.log(`  Pay To: ${truncateAddress(accept.payTo)}`);
        console.log('');
      }
    }

    // Check max payment limit
    const effectiveMax = maxPayment ?? client.config.maxPaymentUsd;
    const priceStr = paymentInfo.accepts?.[0]?.price || paymentInfo.accepts?.[0]?.maxAmountRequired;
    const priceNum = parseFloat(String(priceStr).replace(/[$,]/g, ''));

    if (priceNum > effectiveMax) {
      console.error(`Payment of ${formatUsd(priceNum)} exceeds max limit of ${formatUsd(effectiveMax)}`);
      console.error('Use --max to increase the limit if desired.');
      process.exit(1);
    }

    if (dryRun) {
      console.log('Dry run - payment not executed.');
      console.log(`Would pay: ${formatUsd(priceNum)}`);
      return;
    }

    // Make payment request using x402 wrapped fetch
    console.log('Processing payment...');

    const response = await client.fetchWithPayment(url, {
      method,
      body: body ? body : undefined,
      headers: {
        'Accept': 'application/json',
        ...(body ? { 'Content-Type': 'application/json' } : {}),
      },
    });

    if (!response.ok) {
      console.error(`Request failed: ${response.status} ${response.statusText}`);
      const text = await response.text();
      if (text) console.error(text);
      process.exit(1);
    }

    console.log('Payment successful!');

    // Try to get payment receipt from response
    const paymentResponse = response.headers.get('x-payment-response');
    if (paymentResponse) {
      try {
        const receipt = JSON.parse(Buffer.from(paymentResponse, 'base64').toString());
        console.log(`Transaction: ${receipt.transactionHash || receipt.txHash || 'N/A'}`);
      } catch {
        // Ignore parsing errors
      }
    }

    console.log('');

    // Show response
    const contentType = response.headers.get('content-type');
    if (contentType?.includes('application/json')) {
      const data = await response.json();
      console.log('Response:');
      console.log(JSON.stringify(data, null, 2));
    } else {
      const text = await response.text();
      console.log('Response:');
      console.log(text);
    }

  } catch (error) {
    console.error('Error:', formatError(error));
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/routers.ts

```typescript
#!/usr/bin/env npx tsx
// List routers where the agent's wallet is a beneficiary

import { getClient, getWalletAddress } from '../core/client.js';
import { parseArgs, formatCrypto, formatUsd, truncateAddress, formatError } from '../core/utils.js';
import { getConfig, getUsdcAddress } from '../core/config.js';
import { formatUnits } from 'viem';

const ERC20_BALANCE_ABI = [{
  name: 'balanceOf',
  type: 'function',
  stateMutability: 'view',
  inputs: [{ name: 'account', type: 'address' }],
  outputs: [{ name: '', type: 'uint256' }],
}] as const;

interface BeneficiaryLink {
  id: string;
  router_address: string;
  metadata: {
    name: string;
    description?: string;
    chainId?: number;
    chainName?: string;
  };
  amount: string;
  chain_id: number;
  token_address: string;
  beneficiary_percentage: number;
  created_at: string;
}

async function main() {
  const { flags } = parseArgs(process.argv.slice(2));

  if (flags.help || flags.h) {
    console.log(`
x402 routers - List routers where your wallet is a beneficiary

Usage: x402 routers [options]

Options:
  --with-balance   Fetch on-chain USDC balance for each router
  --json           Output as JSON
  -h, --help       Show this help

Shows:
  - Router address and link name
  - Your beneficiary share percentage
  - On-chain USDC balance (with --with-balance)
  - Estimated withdrawal amount based on your share
`);
    process.exit(0);
  }

  const config = getConfig();
  const jsonOutput = flags.json === true;
  const withBalance = flags['with-balance'] === true;

  try {
    const address = getWalletAddress();
    const apiUrl = `${config.x402LinksApiUrl}/api/links/beneficiary/${address}`;

    const response = await fetch(apiUrl);
    const data = await response.json();

    if (!response.ok || !data.success) {
      if (jsonOutput) {
        console.log(JSON.stringify({ success: false, error: data.error || 'Failed to fetch routers' }));
      } else {
        console.error('Error:', data.error || 'Failed to fetch routers');
      }
      process.exit(1);
    }

    const links: BeneficiaryLink[] = data.links;

    if (links.length === 0) {
      if (jsonOutput) {
        console.log(JSON.stringify({ success: true, routers: [] }));
      } else {
        console.log('No routers found where your wallet is a beneficiary.');
      }
      return;
    }

    // Optionally fetch on-chain balances
    let balances: Map<string, { raw: bigint; formatted: string }> | null = null;

    if (withBalance) {
      const client = getClient();
      const usdcAddress = getUsdcAddress(config.chainId);
      balances = new Map();

      const balancePromises = links.map(async (link) => {
        const routerAddr = link.router_address as `0x${string}`;
        try {
          const balance = await client.publicClient.readContract({
            address: usdcAddress,
            abi: ERC20_BALANCE_ABI,
            functionName: 'balanceOf',
            args: [routerAddr],
          });
          return { router: routerAddr, raw: balance, formatted: formatUnits(balance, 6) };
        } catch {
          return { router: routerAddr, raw: 0n, formatted: '0' };
        }
      });

      const results = await Promise.all(balancePromises);
      for (const r of results) {
        balances.set(r.router.toLowerCase(), { raw: r.raw, formatted: r.formatted });
      }
    }

    if (jsonOutput) {
      const routers = links.map((link) => {
        const bal = balances?.get(link.router_address.toLowerCase());
        const share = link.beneficiary_percentage / 100;
        return {
          routerAddress: link.router_address,
          name: link.metadata?.name || 'Unnamed',
          chainId: link.chain_id,
          sharePercent: link.beneficiary_percentage,
          ...(bal ? {
            balance: bal.formatted,
            balanceRaw: bal.raw.toString(),
            estimatedWithdrawal: (parseFloat(bal.formatted) * share).toFixed(6),
          } : {}),
          createdAt: link.created_at,
        };
      });
      console.log(JSON.stringify({ success: true, address, routers }));
      return;
    }

    // Human-readable output
    console.log('Your Payment Routers');
    console.log('====================');
    console.log('');
    console.log(`Wallet: ${address}`);
    console.log(`Found: ${links.length} router(s)`);
    console.log('');

    for (const link of links) {
      const name = link.metadata?.name || 'Unnamed';
      const share = link.beneficiary_percentage;

      console.log(`  ${name}`);
      console.log(`    Router:  ${link.router_address}`);
      console.log(`    Share:   ${share}%`);

      if (balances) {
        const bal = balances.get(link.router_address.toLowerCase());
        if (bal) {
          const balNum = parseFloat(bal.formatted);
          const est = balNum * (share / 100);
          console.log(`    Balance: ${formatCrypto(bal.formatted, 'USDC', 2)}`);
          console.log(`    Est. withdrawal: ${formatCrypto(est.toFixed(2), 'USDC', 2)}`);
        }
      }
      console.log('');
    }

    if (!withBalance) {
      console.log('Tip: Use --with-balance to see on-chain USDC balances');
    }
    console.log('Use "x402 distribute <router-address>" to withdraw funds');

  } catch (error) {
    if (jsonOutput) {
      console.log(JSON.stringify({ success: false, error: formatError(error) }));
    } else {
      console.error('Error:', formatError(error));
    }
    process.exit(1);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/commands/setup.ts

```typescript
#!/usr/bin/env npx tsx
// x402 Agent Skill - Wallet Setup
// Creates a new wallet or configures an existing one

import { generatePrivateKey, privateKeyToAccount } from 'viem/accounts';
import * as fs from 'fs';
import * as path from 'path';
import * as readline from 'readline';
import { homedir } from 'os';

// Global config directory: ~/.x402/
const CONFIG_DIR = path.join(homedir(), '.x402');
const CONFIG_PATH = path.join(CONFIG_DIR, '.env');

interface SetupResult {
  success: boolean;
  walletAddress?: string;
  privateKey?: string;
  isNewWallet?: boolean;
  error?: string;
}

function createReadline(): readline.Interface {
  return readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
}

function prompt(rl: readline.Interface, question: string): Promise<string> {
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      resolve(answer.trim());
    });
  });
}

function isValidPrivateKey(key: string): boolean {
  return /^0x[a-fA-F0-9]{64}$/.test(key);
}

function ensureConfigDir(): void {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
}

function backupExistingConfig(): string | null {
  if (!fs.existsSync(CONFIG_PATH)) {
    return null;
  }

  const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
  const backupPath = path.join(CONFIG_DIR, `.env.backup.${timestamp}`);

  fs.copyFileSync(CONFIG_PATH, backupPath);
  fs.chmodSync(backupPath, 0o600);

  return backupPath;
}

async function main(): Promise<SetupResult> {
  console.log('x402 Agent Skill - Wallet Setup');
  console.log('================================\n');

  // Check if config already exists
  if (fs.existsSync(CONFIG_PATH)) {
    console.log('Existing config found!');
    console.log(`Location: ${CONFIG_PATH}\n`);

    // Read existing config and show wallet address
    const envContent = fs.readFileSync(CONFIG_PATH, 'utf-8');
    const keyMatch = envContent.match(/EVM_PRIVATE_KEY=0x([a-fA-F0-9]{64})/);

    if (keyMatch) {
      const existingKey = `0x${keyMatch[1]}` as `0x${string}`;
      const account = privateKeyToAccount(existingKey);

      console.log('Current Configuration');
      console.log('---------------------');
      console.log(`Wallet Address: ${account.address}`);
      console.log(`Config File:    ${CONFIG_PATH}`);

      const rl = createReadline();
      console.log('\nOptions:');
      console.log('  1) Keep existing config (exit)');
      console.log('  2) Create new wallet (backs up existing config)\n');

      let choice = '';
      while (choice !== '1' && choice !== '2') {
        choice = await prompt(rl, 'Enter choice (1 or 2): ');
        if (choice !== '1' && choice !== '2') {
          console.log('Please enter 1 or 2');
        }
      }

      if (choice === '1') {
        rl.close();
        console.log('\nKeeping existing config.');
        console.log(`\nTo check your balance:`);
        console.log(`  x402 balance`);

        return {
          success: true,
          walletAddress: account.address,
        };
      }

      // User wants to reconfigure - backup first
      rl.close();
      const backupPath = backupExistingConfig();
      console.log(`\nExisting config backed up to:`);
      console.log(`  ${backupPath}`);
      console.log('');

      // Continue with setup flow below...
    } else {
      // Config exists but is invalid - back it up and continue
      const backupPath = backupExistingConfig();
      console.log('Invalid config file found (missing private key).');
      console.log(`Backed up to: ${backupPath}\n`);
    }
  }

  const rl = createReadline();

  // Step 1: Wallet choice
  console.log('Step 1/2: Wallet Setup');
  console.log('----------------------');
  console.log('Do you have an existing wallet private key?\n');
  console.log('  1) Generate a NEW wallet (Recommended for agents)');
  console.log('  2) Use an EXISTING private key\n');

  let choice = '';
  while (choice !== '1' && choice !== '2') {
    choice = await prompt(rl, 'Enter choice (1 or 2): ');
    if (choice !== '1' && choice !== '2') {
      console.log('Please enter 1 or 2');
    }
  }

  let privateKey: `0x${string}`;
  let isNewWallet = false;

  if (choice === '1') {
    // Generate new wallet (recommended)
    console.log('\nGenerating new wallet...');
    privateKey = generatePrivateKey();
    isNewWallet = true;
    console.log('New wallet created!\n');
  } else {
    // User wants to use existing key - show warnings
    console.log('\n' + '='.repeat(60));
    console.log('                    SECURITY WARNING');
    console.log('='.repeat(60));
    console.log('\nUsing your main wallet with automated agents is RISKY:');
    console.log('');
    console.log('  - Agents can sign transactions without your approval');
    console.log('  - A bug or misconfiguration could drain funds');
    console.log('  - Private keys stored in env files can be exposed');
    console.log('');
    console.log('RECOMMENDED: Use a DEDICATED wallet with limited funds.');
    console.log('Only transfer what you need for payments to this wallet.');
    console.log('='.repeat(60) + '\n');

    const confirm = await prompt(rl, 'I understand the risks (type "yes" to continue): ');

    if (confirm.toLowerCase() !== 'yes') {
      console.log('\nSetup cancelled. Run "x402 setup" again to generate a new wallet.');
      rl.close();
      return { success: false, error: 'User cancelled setup' };
    }

    console.log('\nEnter your private key (0x... format):\n');

    // Loop until we get a valid key
    let inputKey = '';
    while (!isValidPrivateKey(inputKey)) {
      inputKey = await prompt(rl, 'Private key: ');

      if (!isValidPrivateKey(inputKey)) {
        console.log('Invalid private key format. Must be 0x followed by 64 hex characters.');
        console.log('Example: 0x1234...abcd (66 characters total)\n');
      }
    }

    privateKey = inputKey as `0x${string}`;
    console.log('\nPrivate key accepted');
  }

  rl.close();

  // Derive account from private key
  const account = privateKeyToAccount(privateKey);
  console.log(`Wallet Address: ${account.address}\n`);

  // Step 2: Create config
  console.log('Step 2/2: Saving configuration...');
  ensureConfigDir();

  const envContent = `# x402 Agent Skill Configuration
# Location: ~/.x402/.env
# Created: ${new Date().toISOString()}
#
# WARNING: Keep this file secret! Never share your private key!
# This wallet can sign payment transactions automatically.

# Your wallet private key (required)
EVM_PRIVATE_KEY=${privateKey}

# Network: mainnet or testnet
# mainnet = Base (chain 8453) - real USDC
# testnet = Base Sepolia (chain 84532) - test tokens
X402_NETWORK=mainnet

# Maximum payment limit in USD (safety feature)
# Payments exceeding this will be rejected
X402_MAX_PAYMENT_USD=10

# Verbose logging (0 = off, 1 = on)
X402_VERBOSE=0
`;

  fs.writeFileSync(CONFIG_PATH, envContent, { mode: 0o600 });
  console.log(`Config saved to: ${CONFIG_PATH}\n`);

  // Final summary
  console.log('='.repeat(50));
  console.log('           SETUP COMPLETE!');
  console.log('='.repeat(50) + '\n');

  console.log('Your x402 Payment Wallet');
  console.log('------------------------');
  console.log(`Address: ${account.address}`);
  console.log(`Network: Base Mainnet (chain 8453)`);
  console.log(`Config:  ${CONFIG_PATH}`);

  if (isNewWallet) {
    console.log('\n' + '!'.repeat(50));
    console.log('       BACKUP YOUR PRIVATE KEY NOW!');
    console.log('!'.repeat(50));
    console.log('\nYour private key (save this securely):');
    console.log(`\n  ${privateKey}\n`);
    console.log('Store this in a password manager or secure location.');
    console.log('If lost, your funds CANNOT be recovered!');
    console.log('!'.repeat(50));
  }

  console.log('\nNext Steps');
  console.log('----------');
  console.log('1. Fund your wallet with USDC on Base:');
  console.log(`   Address: ${account.address}`);
  console.log('');
  console.log('2. Add a small amount of ETH for gas (optional):');
  console.log('   ~0.001 ETH is enough for many transactions');
  console.log('');
  console.log('3. Check your balance:');
  console.log('   x402 balance');
  console.log('');
  console.log('4. Try paying for an x402 resource:');
  console.log('   x402 pay https://some-x402-api.com/endpoint');

  console.log('\nBackup Reminder');
  console.log('---------------');
  console.log(`Your config is stored at: ${CONFIG_PATH}`);
  console.log('Back up this file or your private key securely!');
  console.log('Consider using a password manager like 1Password or Bitwarden.');

  console.log('\nSecurity Tips');
  console.log('-------------');
  console.log('- Only fund this wallet with what you need');
  console.log('- Set X402_MAX_PAYMENT_USD to limit exposure');
  console.log('- Never share your private key or config file');
  console.log('- Use testnet first to verify everything works');

  return {
    success: true,
    walletAddress: account.address,
    privateKey: privateKey,
    isNewWallet,
  };
}

// Export for programmatic use
export { main as setup };

// Run if executed directly
main().then(result => {
  if (!result.success) {
    console.error(`\nSetup failed: ${result.error}`);
    process.exit(1);
  }
}).catch(error => {
  console.error('Setup error:', error);
  process.exit(1);
});
```

### scripts/core/client.ts

```typescript
import { privateKeyToAccount, type PrivateKeyAccount } from 'viem/accounts';
import { createPublicClient, createWalletClient, http, formatUnits, type PublicClient, type WalletClient } from 'viem';
import { base, baseSepolia } from 'viem/chains';
import { wrapFetchWithPayment } from '@x402/fetch';
import { x402Client, x402HTTPClient } from '@x402/core/client';
import { registerExactEvmScheme } from '@x402/evm/exact/client';
import { getConfig, getUsdcAddress, type X402Config } from './config.js';

export interface X402ClientWrapper {
  config: X402Config;
  account: PrivateKeyAccount;
  x402: x402Client;
  httpClient: x402HTTPClient;
  fetchWithPayment: typeof fetch;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  publicClient: PublicClient<any, any>;
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  walletClient: WalletClient<any, any, any>;
}

let clientInstance: X402ClientWrapper | null = null;

export function getClient(): X402ClientWrapper {
  if (clientInstance) {
    return clientInstance;
  }

  const config = getConfig();

  // Create viem account from private key
  const account = privateKeyToAccount(config.evmPrivateKey);

  // Select chain
  const chain = config.network === 'mainnet' ? base : baseSepolia;

  // Create viem clients
  const publicClient = createPublicClient({
    chain,
    transport: http(),
  });

  const walletClient = createWalletClient({
    account,
    chain,
    transport: http(),
  });

  // Create x402 client and register EVM scheme
  const x402 = new x402Client();
  registerExactEvmScheme(x402, { signer: account });

  // Create HTTP client wrapper
  const httpClient = new x402HTTPClient(x402);

  // Wrap fetch with payment handling
  const fetchWithPayment = wrapFetchWithPayment(fetch, x402);

  const wrapper: X402ClientWrapper = {
    config,
    account,
    x402,
    httpClient,
    fetchWithPayment,
    publicClient,
    walletClient,
  };

  clientInstance = wrapper;
  return wrapper;
}

// Get wallet address
export function getWalletAddress(): `0x${string}` {
  const client = getClient();
  return client.account.address;
}

// Get USDC balance
export async function getUsdcBalance(): Promise<{ raw: bigint; formatted: string }> {
  const client = getClient();
  const usdcAddress = getUsdcAddress(client.config.chainId);

  // USDC has 6 decimals
  const balance = await client.publicClient.readContract({
    address: usdcAddress,
    abi: [{
      name: 'balanceOf',
      type: 'function',
      stateMutability: 'view',
      inputs: [{ name: 'account', type: 'address' }],
      outputs: [{ name: '', type: 'uint256' }],
    }],
    functionName: 'balanceOf',
    args: [client.account.address],
  });

  return {
    raw: balance,
    formatted: formatUnits(balance, 6),
  };
}

// Get ETH balance (for gas)
export async function getEthBalance(): Promise<{ raw: bigint; formatted: string }> {
  const client = getClient();
  const balance = await client.publicClient.getBalance({
    address: client.account.address,
  });

  return {
    raw: balance,
    formatted: formatUnits(balance, 18),
  };
}
```

### scripts/core/config.ts

```typescript
import { config as dotenvConfig } from 'dotenv';
import { resolve } from 'path';
import { existsSync } from 'fs';
import { homedir } from 'os';

// Load environment variables from multiple locations
function loadEnvFiles() {
  const cwd = process.env.X402_CWD || process.cwd();
  const globalConfigDir = resolve(homedir(), '.x402');

  // Priority: env vars > local .env > global ~/.x402/.env
  const envPaths = [
    resolve(globalConfigDir, '.env'),
    resolve(cwd, '.env'),
  ];

  for (const envPath of envPaths) {
    if (existsSync(envPath)) {
      dotenvConfig({ path: envPath, override: false });
    }
  }
}

loadEnvFiles();

export interface X402Config {
  // Wallet
  evmPrivateKey: `0x${string}`;

  // Network
  network: 'mainnet' | 'testnet';
  chainId: number;

  // Facilitator
  facilitatorUrl: string;

  // 21cash integration (optional)
  x402LinksApiUrl?: string;

  // Defaults
  maxPaymentUsd: number;
  slippageBps: number;
  verbose: boolean;
}

function getRequiredEnv(key: string): string {
  const value = process.env[key];
  if (!value) {
    throw new Error(`Missing required environment variable: ${key}`);
  }
  return value;
}

function getOptionalEnv(key: string, defaultValue: string): string {
  return process.env[key] || defaultValue;
}

export function getConfig(): X402Config {
  const network = getOptionalEnv('X402_NETWORK', 'mainnet') as 'mainnet' | 'testnet';

  // Chain IDs: Base mainnet = 8453, Base Sepolia = 84532
  const chainId = network === 'mainnet' ? 8453 : 84532;

  // Facilitator URLs
  const defaultFacilitator = network === 'mainnet'
    ? 'https://api.cdp.coinbase.com/platform/v2/x402'
    : 'https://x402.org/facilitator';

  return {
    evmPrivateKey: getRequiredEnv('EVM_PRIVATE_KEY') as `0x${string}`,
    network,
    chainId,
    facilitatorUrl: getOptionalEnv('X402_FACILITATOR_URL', defaultFacilitator),
    x402LinksApiUrl: process.env.X402_LINKS_API_URL || 'https://21.cash',
    maxPaymentUsd: parseFloat(getOptionalEnv('X402_MAX_PAYMENT_USD', '10')),
    slippageBps: parseInt(getOptionalEnv('X402_SLIPPAGE_BPS', '50'), 10),
    verbose: getOptionalEnv('X402_VERBOSE', '0') === '1',
  };
}

// Network identifier in CAIP-2 format
export function getNetworkId(config: X402Config): string {
  return `eip155:${config.chainId}`;
}

// USDC contract addresses
export const USDC_ADDRESSES: Record<number, `0x${string}`> = {
  8453: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',   // Base mainnet
  84532: '0x036CbD53842c5426634e7929541eC2318f3dCF7e', // Base Sepolia
};

export function getUsdcAddress(chainId: number): `0x${string}` {
  const address = USDC_ADDRESSES[chainId];
  if (!address) {
    throw new Error(`USDC not supported on chain ${chainId}`);
  }
  return address;
}
```

### scripts/core/utils.ts

```typescript
// Parse command line arguments into key=value pairs and positional args
export function parseArgs(args: string[]): {
  positional: string[];
  flags: Record<string, string | boolean>;
} {
  const positional: string[] = [];
  const flags: Record<string, string | boolean> = {};

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];

    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const nextArg = args[i + 1];

      // Check if next arg is a value or another flag
      if (nextArg && !nextArg.startsWith('-')) {
        flags[key] = nextArg;
        i++;
      } else {
        flags[key] = true;
      }
    } else if (arg.startsWith('-')) {
      const key = arg.slice(1);
      flags[key] = true;
    } else {
      positional.push(arg);
    }
  }

  return { positional, flags };
}

// Format USD amount with proper decimals
export function formatUsd(amount: string | number, decimals = 2): string {
  const num = typeof amount === 'string' ? parseFloat(amount) : amount;
  return `$${num.toFixed(decimals)}`;
}

// Format crypto amount
export function formatCrypto(amount: string | number, symbol: string, decimals = 6): string {
  const num = typeof amount === 'string' ? parseFloat(amount) : amount;
  return `${num.toFixed(decimals)} ${symbol}`;
}

// Truncate address for display
export function truncateAddress(address: string): string {
  if (address.length <= 10) return address;
  return `${address.slice(0, 6)}...${address.slice(-4)}`;
}

// Parse price string like "$0.01" to number
export function parsePriceString(price: string): number {
  const cleaned = price.replace(/[$,]/g, '');
  return parseFloat(cleaned);
}

// Sleep utility
export function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

// Log with timestamp (when verbose)
export function log(message: string, verbose = false): void {
  if (verbose || process.env.X402_VERBOSE === '1') {
    const timestamp = new Date().toISOString();
    console.log(`[${timestamp}] ${message}`);
  }
}

// Error formatting
export function formatError(error: unknown): string {
  if (error instanceof Error) {
    return error.message;
  }
  return String(error);
}

// Validate URL
export function isValidUrl(url: string): boolean {
  try {
    const parsed = new URL(url);
    return parsed.protocol === 'http:' || parsed.protocol === 'https:';
  } catch {
    return false;
  }
}

// Check if response is 402 Payment Required
export function is402Response(response: Response): boolean {
  return response.status === 402;
}

// Extract payment details from 402 response headers
export interface PaymentRequirement {
  scheme: string;
  price: string;
  network: string;
  payTo: string;
}

export function extractPaymentRequirements(response: Response): PaymentRequirement[] | null {
  const paymentRequired = response.headers.get('PAYMENT-REQUIRED');
  if (!paymentRequired) return null;

  try {
    const decoded = JSON.parse(atob(paymentRequired));
    return decoded.accepts || null;
  } catch {
    return null;
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "outDir": "./dist",
    "rootDir": "./scripts"
  },
  "include": ["scripts/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

