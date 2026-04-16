---
name: arkade
description: Send and receive Bitcoin over Arkade (offchain), onchain (via onboard/offboard), and Lightning. Swap USDC/USDT stablecoins.
read_when:
  - user wants to send or receive Bitcoin
  - user mentions Arkade, Ark, or offchain Bitcoin
  - user wants to use Lightning Network
  - user wants to swap BTC for stablecoins (USDC, USDT)
  - user wants to on-ramp or off-ramp Bitcoin
  - user wants to get paid onchain or pay someone onchain
  - user mentions boarding address or VTXOs
  - user wants instant Bitcoin payments
requires: []
metadata:
  emoji: "₿"
---

# Arkade Skill

Send and receive Bitcoin over Arkade (offchain), onchain (via onboard/offboard), and Lightning Network.
Swap between BTC and stablecoins (USDC/USDT) via LendaSwap.

**Payment methods:**
- **Offchain (Arkade)**: Instant transactions between Arkade wallets
- **Onchain**: Get paid onchain via boarding address (onboard), pay onchain via offboard
- **Lightning**: Pay and receive via Boltz submarine swaps

**Default Server:** https://arkade.computer

## Installation

### Quick Start (no install required)

```bash
# Using pnpm (recommended)
pnpm dlx @arkade-os/skill init
pnpm dlx @arkade-os/skill address

# Using npx
npx -y -p @arkade-os/skill arkade init
npx -y -p @arkade-os/skill arkade address
```

### Global Install

```bash
# Install globally
npm install -g @arkade-os/skill
# or
pnpm add -g @arkade-os/skill

# Then use directly
arkade init
arkade address
```

### As a dependency

```bash
npm install @arkade-os/skill
# or
pnpm add @arkade-os/skill
```

## CLI Commands

> **Note:** Examples below use `arkade` directly (assumes global install).
> For pnpm: `pnpm dlx @arkade-os/skill <command>`
> For npx: `npx -y -p @arkade-os/skill arkade <command>`

### Wallet Management

```bash
# Initialize wallet (auto-generates private key, default server: arkade.computer)
arkade init

# Initialize with custom server
arkade init https://custom-server.com

# Show Ark address (for receiving offchain Bitcoin)
arkade address

# Show boarding address (for onchain deposits)
arkade boarding-address

# Show balance breakdown
arkade balance
```

### Bitcoin Transactions

```bash
# Send sats to an Ark address
arkade send <ark-address> <amount-sats>

# Example: Send 50,000 sats
arkade send ark1qxyz... 50000

# View transaction history
arkade history
```

### Onchain Payments (Onboard/Offboard)

```bash
# Get paid onchain: Receive BTC to your boarding address, then onboard to Arkade
# Step 1: Get your boarding address
arkade boarding-address

# Step 2: Have someone send BTC to your boarding address

# Step 3: Onboard the received BTC to make it available offchain
arkade onboard

# Pay onchain: Send offchain BTC to any onchain Bitcoin address
arkade offboard <btc-address>

# Example: Pay someone at bc1 address
arkade offboard bc1qxyz...
```

### Lightning Network

```bash
# Create a Lightning invoice to receive payment
arkade ln-invoice <amount-sats> [description]

# Example: Create invoice for 25,000 sats
arkade ln-invoice 25000 "Coffee payment"

# Pay a Lightning invoice
arkade ln-pay <bolt11-invoice>

# Show swap fees
arkade ln-fees

# Show swap limits
arkade ln-limits

# Show pending swaps
arkade ln-pending
```

### Stablecoin Swaps (LendaSwap)

```bash
# Get quote for BTC to stablecoin swap
arkade swap-quote <amount-sats> <from> <to>

# Example: Quote 100,000 sats to USDC on Polygon
arkade swap-quote 100000 btc_arkade usdc_pol

# Show available trading pairs
arkade swap-pairs
```

**Supported Tokens:**
- `btc_arkade` - Bitcoin on Arkade
- `usdc_pol` - USDC on Polygon
- `usdc_eth` - USDC on Ethereum
- `usdc_arb` - USDC on Arbitrum
- `usdt_pol` - USDT on Polygon
- `usdt_eth` - USDT on Ethereum
- `usdt_arb` - USDT on Arbitrum

## SDK Usage

```typescript
import { Wallet, SingleKey } from "@arkade-os/sdk";
import {
  ArkadeBitcoinSkill,
  ArkaLightningSkill,
  LendaSwapSkill,
} from "@arkade-os/skill";

// Create wallet (default server: arkade.computer)
const wallet = await Wallet.create({
  identity: SingleKey.fromHex(privateKeyHex),
  arkServerUrl: "https://arkade.computer",
});

// === Bitcoin Operations ===
const bitcoin = new ArkadeBitcoinSkill(wallet);

// Get addresses
const arkAddress = await bitcoin.getArkAddress();
const boardingAddress = await bitcoin.getBoardingAddress();

// Check balance
const balance = await bitcoin.getBalance();
console.log("Total:", balance.total, "sats");
console.log("Offchain available:", balance.offchain.available, "sats");
console.log("Onchain pending:", balance.onchain.total, "sats");

// Send Bitcoin
const result = await bitcoin.send({
  address: recipientArkAddress,
  amount: 50000,
});
console.log("Sent! TX:", result.txid);

// === Lightning Operations ===
const lightning = new ArkaLightningSkill({
  wallet,
  network: "bitcoin",
});

// Create invoice
const invoice = await lightning.createInvoice({
  amount: 25000,
  description: "Coffee payment",
});
console.log("Invoice:", invoice.bolt11);

// Pay invoice
const payment = await lightning.payInvoice({
  bolt11: "lnbc...",
});
console.log("Paid! Preimage:", payment.preimage);

// === Stablecoin Swaps ===
const lendaswap = new LendaSwapSkill({ wallet });

// Get quote
const quote = await lendaswap.getQuoteBtcToStablecoin(100000, "usdc_pol");
console.log("You'll receive:", quote.targetAmount, "USDC");

// Execute swap
const swap = await lendaswap.swapBtcToStablecoin({
  targetAddress: "0x...", // EVM address
  targetToken: "usdc_pol",
  targetChain: "polygon",
  sourceAmount: 100000,
});
console.log("Swap ID:", swap.swapId);
```

## Configuration

**Data Storage:** `~/.arkade-wallet/config.json`

Private keys are auto-generated on first use and stored locally. They are never exposed via CLI arguments or stdout. No environment variables required. The LendaSwap API is publicly accessible.

## Skill Interfaces

### ArkadeBitcoinSkill

- `getArkAddress()` - Get Ark address for receiving offchain payments
- `getBoardingAddress()` - Get boarding address for receiving onchain payments
- `getBalance()` - Get balance breakdown
- `send(params)` - Send Bitcoin to Ark address (offchain)
- `getTransactionHistory()` - Get transaction history
- `onboard(params)` - Get paid onchain: convert onchain BTC to offchain
- `offboard(params)` - Pay onchain: send offchain BTC to any onchain address
- `waitForIncomingFunds(timeout?)` - Wait for incoming funds

### ArkaLightningSkill

- `createInvoice(params)` - Create Lightning invoice
- `payInvoice(params)` - Pay Lightning invoice
- `getFees()` - Get swap fees
- `getLimits()` - Get swap limits
- `getPendingSwaps()` - Get pending swaps
- `getSwapHistory()` - Get swap history
- `isAvailable()` - Check if Lightning is available

### LendaSwapSkill

- `getQuoteBtcToStablecoin(amount, token)` - Quote BTC to stablecoin
- `getQuoteStablecoinToBtc(amount, token)` - Quote stablecoin to BTC
- `swapBtcToStablecoin(params)` - Swap BTC to stablecoin
- `swapStablecoinToBtc(params)` - Swap stablecoin to BTC
- `getSwapStatus(swapId)` - Get swap status
- `getPendingSwaps()` - Get pending swaps
- `getSwapHistory()` - Get swap history
- `getAvailablePairs()` - Get available trading pairs
- `claimSwap(swapId)` - Claim completed swap
- `refundSwap(swapId)` - Refund expired swap

## Networks

Arkade supports multiple networks:
- `bitcoin` - Bitcoin mainnet
- `testnet` - Bitcoin testnet
- `signet` - Bitcoin signet
- `regtest` - Local regtest
- `mutinynet` - Mutiny signet

## Support

- GitHub: https://github.com/arkade-os/skill
- Documentation: https://docs.arkadeos.com

## [Additional Markdown]

### README.md

# @arkade-os/skill

Arkade skills for agent integration - send and receive Bitcoin over Arkade, onchain via onboard/offboard, Lightning Network via Boltz, and swap USDC/USDT via LendaSwap.

## Features

- **Bitcoin on Arkade**: Instant offchain Bitcoin transactions
- **Onchain Payments**: Get paid onchain (onboard) and pay onchain (offboard)
- **Lightning Network**: Pay and receive via Boltz submarine swaps
- **Stablecoin Swaps**: Trade BTC for USDC/USDT on Polygon, Ethereum, Arbitrum
- **CLI for Agents**: Command-line interface designed for MoltBot and other agents

**Default Server:** https://arkade.computer

## Installation

### As an Agent Skill

Install directly into your coding agent using the [Vercel Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add arkade-os/skill
```

This discovers the `arkade` skill and installs it into supported agents (Claude Code, Cursor, etc.).

You can also target a specific agent or install globally:

```bash
# Install to a specific agent
npx skills add arkade-os/skill --agent claude-code

# Install globally (user-level)
npx skills add arkade-os/skill -g
```

### As an npm Package

```bash
npm install @arkade-os/skill
# or
pnpm add @arkade-os/skill
```

## Quick Start

### CLI Usage

```bash
# Initialize wallet
arkade init <private-key-hex>

# Check balance
arkade balance

# Send Bitcoin
arkade send <ark-address> 50000

# Create Lightning invoice
arkade ln-invoice 25000 "Coffee payment"

# Pay Lightning invoice
arkade ln-pay lnbc...
```

### SDK Usage

```typescript
import { Wallet, SingleKey } from "@arkade-os/sdk";
import {
  ArkadeBitcoinSkill,
  ArkaLightningSkill,
  LendaSwapSkill,
} from "@arkade-os/skill";

// Create wallet
const wallet = await Wallet.create({
  identity: SingleKey.fromHex(privateKeyHex),
  arkServerUrl: "https://arkade.computer",
});

// Bitcoin operations
const bitcoin = new ArkadeBitcoinSkill(wallet);
const balance = await bitcoin.getBalance();
await bitcoin.send({ address: "ark1...", amount: 50000 });

// Lightning operations
const lightning = new ArkaLightningSkill({ wallet, network: "bitcoin" });
const invoice = await lightning.createInvoice({ amount: 25000 });

// Stablecoin swaps
const lendaswap = new LendaSwapSkill({ wallet });
const quote = await lendaswap.getQuoteBtcToStablecoin(100000, "usdc_pol");
```

## Available Skills

| Skill | Description |
|-------|-------------|
| `ArkadeBitcoinSkill` | Send/receive BTC via Arkade offchain, get paid onchain (onboard), pay onchain (offboard) |
| `ArkaLightningSkill` | Lightning payments via Boltz swaps |
| `LendaSwapSkill` | USDC/USDT swaps via LendaSwap |

## CLI Commands

| Command | Description |
|---------|-------------|
| `init <key> [url]` | Initialize wallet |
| `address` | Show Ark address |
| `boarding-address` | Show boarding address |
| `balance` | Show balance breakdown |
| `send <addr> <amt>` | Send sats |
| `history` | Transaction history |
| `onboard` | Get paid onchain: convert received onchain BTC to offchain |
| `offboard <addr>` | Pay onchain: send offchain BTC to an onchain address |
| `ln-invoice <amt>` | Create Lightning invoice |
| `ln-pay <bolt11>` | Pay Lightning invoice |
| `ln-fees` | Show swap fees |
| `ln-limits` | Show swap limits |
| `swap-quote <amt> <from> <to>` | Get stablecoin quote |
| `swap-to-stable <amt> <token> <chain> <addr>` | Swap BTC to stablecoin |
| `swap-to-btc <amt> <token> <chain> <addr>` | Swap stablecoin to BTC |
| `swap-status <id>` | Check swap status |
| `swap-pending` | Show pending swaps |
| `swap-pairs` | Show trading pairs |

## Configuration

- **Data:** `~/.arkade-wallet/config.json`

## Documentation

See [SKILL.md](./SKILL.md) for detailed agent integration documentation.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tiero",
  "slug": "arkade-wallet",
  "displayName": "Bitcoin and Tether on Arkade",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770857754771,
    "commit": "https://github.com/openclaw/skills/commit/3b5cd9158fc33741f9e9535f2dd5f52cd6ec217c"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770518581553,
      "commit": "https://github.com/openclaw/skills/commit/6ad741b3c7b22796af3cab88219e4faa5ab37734"
    }
  ]
}
```

### cli/arkade.mjs

```
#!/usr/bin/env node

/**
 * Arkade CLI - Command-line interface for Arkade wallet operations.
 *
 * This CLI is designed for agent integration (CLI-friendly for agents like MoltBot).
 * Data is stored in ~/.arkade-wallet/config.json
 * Private keys are auto-generated and stored locally — never exposed via CLI args.
 *
 * Default server: https://arkade.computer
 *
 * Usage:
 *   arkade init [url]                 # Initialize wallet (auto-generates key)
 *   arkade address                    # Show Ark address
 *   arkade boarding-address           # Show boarding address
 *   arkade balance                    # Show balance breakdown
 *   arkade send <address> <amount>    # Send sats
 *   arkade history                    # Transaction history
 *   arkade onboard                    # Onchain → Arkade
 *   arkade offboard <btc-address>     # Arkade → Onchain
 *   arkade ln-invoice <amount> [desc] # Create Lightning invoice
 *   arkade ln-pay <bolt11>            # Pay Lightning invoice
 *   arkade ln-fees                    # Show swap fees
 *   arkade ln-limits                  # Show swap limits
 *   arkade ln-pending                 # Show pending swaps
 *   arkade swap-quote <amt> <from> <to> # Get stablecoin quote
 *   arkade swap-pairs                 # Show available pairs
 *   arkade help                       # Show help
 */

import { chmodSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

const CONFIG_DIR = join(homedir(), ".arkade-wallet");
const CONFIG_FILE = join(CONFIG_DIR, "config.json");
const DEFAULT_SERVER = "https://arkade.computer";

/**
 * Load configuration from disk.
 */
function loadConfig() {
  if (!existsSync(CONFIG_FILE)) {
    return null;
  }
  try {
    return JSON.parse(readFileSync(CONFIG_FILE, "utf-8"));
  } catch {
    return null;
  }
}

/**
 * Save configuration to disk.
 */
function saveConfig(config) {
  if (!existsSync(CONFIG_DIR)) {
    mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
  writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
  chmodSync(CONFIG_FILE, 0o600);
}

/**
 * Get the SDK dynamically.
 */
async function getSDK() {
  try {
    const sdk = await import("@arkade-os/sdk");
    // Import skills directly (ESM requires explicit .js extensions)
    const { ArkadeBitcoinSkill } = await import(
      "../dist/esm/skills/arkadeBitcoin.js"
    );
    const { ArkaLightningSkill } = await import(
      "../dist/esm/skills/lightning.js"
    );
    const { LendaSwapSkill } = await import("../dist/esm/skills/lendaswap.js");
    return {
      sdk,
      skill: { ArkadeBitcoinSkill, ArkaLightningSkill, LendaSwapSkill },
    };
  } catch (e) {
    console.error("Error: SDK not found. Run 'pnpm build' first.");
    console.error(e.message);
    process.exit(1);
  }
}

/**
 * Auto-initialize wallet config by generating a new private key.
 */
async function autoInit(serverUrl) {
  const { sdk } = await getSDK();
  const { SingleKey } = sdk;

  const identity = SingleKey.fromRandomBytes();
  const privateKey = Buffer.from(identity.key).toString("hex");
  const url = serverUrl || DEFAULT_SERVER;

  const config = {
    privateKey,
    serverUrl: url,
    createdAt: new Date().toISOString(),
  };

  saveConfig(config);
  return config;
}

/**
 * Create wallet from config, auto-initializing if needed.
 */
async function createWallet() {
  let config = loadConfig();
  if (!config) {
    console.error("No wallet found. Auto-generating a new private key...");
    config = await autoInit();
    console.error("Wallet initialized. Config saved to ~/.arkade-wallet/config.json");
  }

  const { sdk } = await getSDK();
  const { Wallet, SingleKey } = sdk;

  const wallet = await Wallet.create({
    identity: SingleKey.fromHex(config.privateKey),
    arkServerUrl: config.serverUrl || DEFAULT_SERVER,
  });

  return wallet;
}

/**
 * Format satoshis for display.
 */
function formatSats(sats) {
  return sats.toLocaleString();
}

/**
 * Print help message.
 */
function printHelp() {
  console.log(`
Arkade CLI - Bitcoin wallet for Arkade and Lightning

USAGE:
  arkade <command> [options]

COMMANDS:
  init [url]                   Initialize wallet (auto-generates key)
                               Default server: arkade.computer

  address                      Show Ark address (for receiving offchain)
  boarding-address             Show boarding address (for onchain deposits)
  balance                      Show balance breakdown

  send <address> <amount>      Send satoshis to an Ark address
  history                      Show transaction history

  onboard                      Move funds from onchain to offchain (Arkade)
  offboard <btc-address>       Move funds from offchain to onchain

  ln-invoice <amount> [desc]   Create a Lightning invoice
  ln-pay <bolt11>              Pay a Lightning invoice
  ln-fees                      Show Lightning swap fees
  ln-limits                    Show Lightning swap limits
  ln-pending                   Show pending Lightning swaps

  swap-quote <amt> <from> <to>  Get stablecoin swap quote
  swap-to-stable <amt> <token> <chain> <evm-addr>
                                Swap BTC to stablecoin
  swap-to-btc <amt> <token> <chain> <evm-addr>
                                Swap stablecoin to BTC
  swap-status <swap-id>         Check swap status
  swap-pending                  Show pending stablecoin swaps
  swap-pairs                    Show available stablecoin pairs

  help                          Show this help message

EXAMPLES:
  arkade init
  arkade init https://custom-server.com
  arkade balance
  arkade send ark1... 50000
  arkade ln-invoice 25000 "Coffee payment"
  arkade ln-pay lnbc...
  arkade swap-to-stable 100000 usdc_pol polygon 0x...
  arkade swap-to-btc 100 usdc_pol polygon 0x...

NOTE:
  Private keys are auto-generated and stored securely in ~/.arkade-wallet/config.json.
  They are never exposed via CLI arguments or stdout.
`);
}

/**
 * Initialize wallet command. Auto-generates a new private key.
 * If a wallet already exists, shows its address without overwriting.
 */
async function cmdInit(serverUrl) {
  const existing = loadConfig();
  if (existing) {
    const { sdk } = await getSDK();
    const { Wallet, SingleKey } = sdk;

    const wallet = await Wallet.create({
      identity: SingleKey.fromHex(existing.privateKey),
      arkServerUrl: existing.serverUrl || DEFAULT_SERVER,
    });

    const address = await wallet.getAddress();
    console.log("Wallet already initialized.");
    console.log(`Server: ${existing.serverUrl || DEFAULT_SERVER}`);
    console.log(`Address: ${address}`);
    return;
  }

  try {
    const config = await autoInit(serverUrl);

    const { sdk } = await getSDK();
    const { Wallet, SingleKey } = sdk;

    const wallet = await Wallet.create({
      identity: SingleKey.fromHex(config.privateKey),
      arkServerUrl: config.serverUrl,
    });

    const address = await wallet.getAddress();

    console.log("Wallet initialized successfully!");
    console.log(`Server: ${config.serverUrl}`);
    console.log(`Address: ${address}`);
  } catch (e) {
    console.error(`Error: Failed to initialize wallet: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Show Ark address command.
 */
async function cmdAddress() {
  const wallet = await createWallet();
  const address = await wallet.getAddress();
  console.log(address);
}

/**
 * Show boarding address command.
 */
async function cmdBoardingAddress() {
  const wallet = await createWallet();
  const address = await wallet.getBoardingAddress();
  console.log(address);
}

/**
 * Show balance command.
 */
async function cmdBalance() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkadeBitcoinSkill } = skill;

  const bitcoin = new ArkadeBitcoinSkill(wallet);
  const balance = await bitcoin.getBalance();

  console.log("Balance Breakdown:");
  console.log("------------------");
  console.log(`Total:          ${formatSats(balance.total)} sats`);
  console.log("");
  console.log("Offchain (Ark):");
  console.log(`  Available:    ${formatSats(balance.offchain.available)} sats`);
  console.log(`  Settled:      ${formatSats(balance.offchain.settled)} sats`);
  console.log(
    `  Preconfirmed: ${formatSats(balance.offchain.preconfirmed)} sats`,
  );
  console.log(
    `  Recoverable:  ${formatSats(balance.offchain.recoverable)} sats`,
  );
  console.log("");
  console.log("Onchain (Boarding):");
  console.log(`  Total:        ${formatSats(balance.onchain.total)} sats`);
  console.log(`  Confirmed:    ${formatSats(balance.onchain.confirmed)} sats`);
  console.log(
    `  Unconfirmed:  ${formatSats(balance.onchain.unconfirmed)} sats`,
  );
}

/**
 * Send command.
 */
async function cmdSend(address, amount) {
  if (!address || !amount) {
    console.error("Error: Address and amount required.");
    console.error("Usage: arkade send <address> <amount-sats>");
    process.exit(1);
  }

  const sats = parseInt(amount, 10);
  if (isNaN(sats) || sats <= 0) {
    console.error("Error: Invalid amount.");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkadeBitcoinSkill } = skill;

  const bitcoin = new ArkadeBitcoinSkill(wallet);

  try {
    const result = await bitcoin.send({ address, amount: sats });
    console.log(`Sent ${formatSats(sats)} sats`);
    console.log(`Transaction ID: ${result.txid}`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Transaction history command.
 */
async function cmdHistory() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkadeBitcoinSkill } = skill;

  const bitcoin = new ArkadeBitcoinSkill(wallet);
  const history = await bitcoin.getTransactionHistory();

  if (history.length === 0) {
    console.log("No transactions found.");
    return;
  }

  console.log("Transaction History:");
  console.log("--------------------");

  for (const tx of history) {
    const type = tx.type === "SENT" ? "SENT" : "RECEIVED";
    const date = new Date(tx.createdAt).toLocaleString();
    const status = tx.settled ? "settled" : "pending";
    console.log(
      `${date} | ${type} | ${formatSats(tx.amount)} sats | ${status}`,
    );
  }
}

/**
 * Onboard command.
 */
async function cmdOnboard() {
  const wallet = await createWallet();
  const { sdk, skill } = await getSDK();
  const { RestArkProvider } = sdk;
  const { ArkadeBitcoinSkill } = skill;

  const config = loadConfig();
  const arkProvider = new RestArkProvider(config.serverUrl || DEFAULT_SERVER);
  const arkInfo = await arkProvider.getInfo();

  const bitcoin = new ArkadeBitcoinSkill(wallet);
  const balance = await bitcoin.getBalance();

  if (balance.onchain.total === 0) {
    console.log("No boarding UTXOs to onboard.");
    console.log(
      `Send BTC to your boarding address: ${await wallet.getBoardingAddress()}`,
    );
    return;
  }

  console.log(`Onboarding ${formatSats(balance.onchain.total)} sats...`);

  try {
    const result = await bitcoin.onboard({
      feeInfo: arkInfo.feeInfo,
      eventCallback: (event) => {
        console.log(`  Event: ${event.type}`);
      },
    });

    console.log(`Onboarded successfully!`);
    console.log(`Commitment TX: ${result.commitmentTxid}`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Offboard command.
 */
async function cmdOffboard(destinationAddress) {
  if (!destinationAddress) {
    console.error("Error: Destination address required.");
    console.error("Usage: arkade offboard <btc-address>");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { sdk, skill } = await getSDK();
  const { RestArkProvider } = sdk;
  const { ArkadeBitcoinSkill } = skill;

  const config = loadConfig();
  const arkProvider = new RestArkProvider(config.serverUrl || DEFAULT_SERVER);
  const arkInfo = await arkProvider.getInfo();

  const bitcoin = new ArkadeBitcoinSkill(wallet);
  const balance = await bitcoin.getBalance();

  if (balance.offchain.available === 0) {
    console.log("No offchain funds to offboard.");
    return;
  }

  console.log(
    `Offboarding ${formatSats(balance.offchain.available)} sats to ${destinationAddress}...`,
  );

  try {
    const result = await bitcoin.offboard({
      destinationAddress,
      feeInfo: arkInfo.feeInfo,
      eventCallback: (event) => {
        console.log(`  Event: ${event.type}`);
      },
    });

    console.log(`Offboarded successfully!`);
    console.log(`Commitment TX: ${result.commitmentTxid}`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Create Lightning invoice command.
 */
async function cmdLnInvoice(amount, description) {
  if (!amount) {
    console.error("Error: Amount required.");
    console.error("Usage: arkade ln-invoice <amount-sats> [description]");
    process.exit(1);
  }

  const sats = parseInt(amount, 10);
  if (isNaN(sats) || sats <= 0) {
    console.error("Error: Invalid amount.");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkaLightningSkill } = skill;

  const lightning = new ArkaLightningSkill({
    wallet,
    network: "bitcoin",
  });

  try {
    const invoice = await lightning.createInvoice({
      amount: sats,
      description: description || "Arkade Lightning payment",
    });

    console.log("Lightning Invoice Created:");
    console.log(`Amount: ${formatSats(invoice.amount)} sats`);
    console.log(`Invoice: ${invoice.bolt11}`);
    console.log(`Payment Hash: ${invoice.paymentHash}`);
    console.log(`Expires in: ${invoice.expirySeconds} seconds`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Pay Lightning invoice command.
 */
async function cmdLnPay(bolt11) {
  if (!bolt11) {
    console.error("Error: Invoice required.");
    console.error("Usage: arkade ln-pay <bolt11-invoice>");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkaLightningSkill } = skill;

  const lightning = new ArkaLightningSkill({
    wallet,
    network: "bitcoin",
  });

  console.log("Paying Lightning invoice...");

  try {
    const result = await lightning.payInvoice({ bolt11 });

    console.log("Payment successful!");
    console.log(`Amount: ${formatSats(result.amount)} sats`);
    console.log(`Preimage: ${result.preimage}`);
    console.log(`TX ID: ${result.txid}`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Show Lightning fees command.
 */
async function cmdLnFees() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkaLightningSkill } = skill;

  const lightning = new ArkaLightningSkill({
    wallet,
    network: "bitcoin",
  });

  try {
    const fees = await lightning.getFees();

    console.log("Lightning Swap Fees:");
    console.log("--------------------");
    console.log("Submarine Swaps (Pay Invoice):");
    console.log(`  Percentage: ${fees.submarine.percentage}%`);
    console.log(`  Miner Fee:  ${formatSats(fees.submarine.minerFees)} sats`);
    console.log("");
    console.log("Reverse Swaps (Receive Invoice):");
    console.log(`  Percentage: ${fees.reverse.percentage}%`);
    console.log(
      `  Lockup Fee: ${formatSats(fees.reverse.minerFees.lockup)} sats`,
    );
    console.log(
      `  Claim Fee:  ${formatSats(fees.reverse.minerFees.claim)} sats`,
    );
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Show Lightning limits command.
 */
async function cmdLnLimits() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkaLightningSkill } = skill;

  const lightning = new ArkaLightningSkill({
    wallet,
    network: "bitcoin",
  });

  try {
    const limits = await lightning.getLimits();

    console.log("Lightning Swap Limits:");
    console.log("----------------------");
    console.log(`Minimum: ${formatSats(limits.min)} sats`);
    console.log(`Maximum: ${formatSats(limits.max)} sats`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Show pending Lightning swaps command.
 */
async function cmdLnPending() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { ArkaLightningSkill } = skill;

  const lightning = new ArkaLightningSkill({
    wallet,
    network: "bitcoin",
  });

  try {
    const pending = await lightning.getPendingSwaps();

    if (pending.length === 0) {
      console.log("No pending swaps.");
      return;
    }

    console.log("Pending Lightning Swaps:");
    console.log("------------------------");

    for (const swap of pending) {
      const date = swap.createdAt.toLocaleString();
      console.log(
        `${swap.id} | ${swap.type} | ${formatSats(swap.amount)} sats | ${swap.status} | ${date}`,
      );
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Get stablecoin quote command.
 */
async function cmdSwapQuote(amount, from, to) {
  if (!amount || !from || !to) {
    console.error("Error: Amount, from, and to required.");
    console.error("Usage: arkade swap-quote <amount> <from> <to>");
    console.error("Example: arkade swap-quote 100000 btc_arkade usdc_pol");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { LendaSwapSkill } = skill;

  const lendaswap = new LendaSwapSkill({ wallet });

  try {
    let quote;
    if (from === "btc_arkade" || from === "btc") {
      const sats = parseInt(amount, 10);
      if (isNaN(sats) || sats <= 0) {
        console.error("Error: Invalid amount.");
        process.exit(1);
      }
      quote = await lendaswap.getQuoteBtcToStablecoin(sats, to);
    } else {
      const tokenAmount = parseFloat(amount);
      if (isNaN(tokenAmount) || tokenAmount <= 0) {
        console.error("Error: Invalid amount.");
        process.exit(1);
      }
      quote = await lendaswap.getQuoteStablecoinToBtc(tokenAmount, from);
    }

    console.log("Swap Quote:");
    console.log("-----------");
    console.log(`From: ${quote.sourceAmount} ${quote.sourceToken}`);
    console.log(`To:   ${quote.targetAmount} ${quote.targetToken}`);
    console.log(`Rate: ${quote.exchangeRate}`);
    console.log(`Fee:  ${quote.fee.amount} (${quote.fee.percentage}%)`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Swap BTC to stablecoin command.
 */
async function cmdSwapToStable(
  amount,
  targetToken,
  targetChain,
  targetAddress,
) {
  if (!amount || !targetToken || !targetChain || !targetAddress) {
    console.error("Error: All parameters required.");
    console.error(
      "Usage: arkade swap-to-stable <amount-sats> <token> <chain> <evm-address>",
    );
    console.error(
      "Example: arkade swap-to-stable 100000 usdc_pol polygon 0x...",
    );
    process.exit(1);
  }

  const apiKey = process.env.LENDASWAP_API_KEY;
  if (!apiKey) {
    console.error("Error: LENDASWAP_API_KEY environment variable required.");
    process.exit(1);
  }

  const sats = parseInt(amount, 10);
  if (isNaN(sats) || sats <= 0) {
    console.error("Error: Invalid amount.");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { LendaSwapSkill } = skill;

  const lendaswap = new LendaSwapSkill({
    wallet,
    apiKey,
  });

  console.log(`Swapping ${formatSats(sats)} sats to ${targetToken}...`);

  try {
    const result = await lendaswap.swapBtcToStablecoin({
      sourceAmount: sats,
      targetToken,
      targetChain,
      targetAddress,
    });

    console.log("Swap created!");
    console.log(`Swap ID: ${result.swapId}`);
    console.log(`Status: ${result.status}`);
    console.log(`Expected: ${result.targetAmount} ${targetToken}`);
    console.log(`Rate: ${result.exchangeRate}`);
    if (result.paymentDetails?.address) {
      console.log(`Payment Address: ${result.paymentDetails.address}`);
    }
    console.log(`Expires: ${result.expiresAt.toLocaleString()}`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Swap stablecoin to BTC command.
 */
async function cmdSwapToBtc(amount, sourceToken, sourceChain, evmAddress) {
  if (!amount || !sourceToken || !sourceChain || !evmAddress) {
    console.error("Error: All parameters required.");
    console.error(
      "Usage: arkade swap-to-btc <amount> <token> <chain> <your-evm-address>",
    );
    console.error("Example: arkade swap-to-btc 100 usdc_pol polygon 0x...");
    process.exit(1);
  }

  const apiKey = process.env.LENDASWAP_API_KEY;
  if (!apiKey) {
    console.error("Error: LENDASWAP_API_KEY environment variable required.");
    process.exit(1);
  }

  const tokenAmount = parseFloat(amount);
  if (isNaN(tokenAmount) || tokenAmount <= 0) {
    console.error("Error: Invalid amount.");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { LendaSwapSkill } = skill;

  const lendaswap = new LendaSwapSkill({
    wallet,
    apiKey,
  });

  const arkAddress = await wallet.getAddress();

  console.log(`Swapping ${tokenAmount} ${sourceToken} to BTC...`);

  try {
    const result = await lendaswap.swapStablecoinToBtc({
      sourceAmount: tokenAmount,
      sourceToken,
      sourceChain,
      targetAddress: arkAddress,
      userAddress: evmAddress,
    });

    console.log("Swap created!");
    console.log(`Swap ID: ${result.swapId}`);
    console.log(`Status: ${result.status}`);
    console.log(`Expected: ${result.targetAmount} sats`);
    console.log(`Rate: ${result.exchangeRate}`);
    if (result.paymentDetails?.address) {
      console.log(`HTLC Address: ${result.paymentDetails.address}`);
    }
    if (result.paymentDetails?.callData) {
      console.log(`Call Data: ${result.paymentDetails.callData}`);
    }
    console.log(`Expires: ${result.expiresAt.toLocaleString()}`);
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Check swap status command.
 */
async function cmdSwapStatus(swapId) {
  if (!swapId) {
    console.error("Error: Swap ID required.");
    console.error("Usage: arkade swap-status <swap-id>");
    process.exit(1);
  }

  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { LendaSwapSkill } = skill;

  const lendaswap = new LendaSwapSkill({ wallet });

  try {
    const status = await lendaswap.getSwapStatus(swapId);

    console.log("Swap Status:");
    console.log("------------");
    console.log(`ID: ${status.id}`);
    console.log(`Direction: ${status.direction}`);
    console.log(`Status: ${status.status}`);
    console.log(`From: ${status.sourceAmount} ${status.sourceToken}`);
    console.log(`To: ${status.targetAmount} ${status.targetToken}`);
    console.log(`Rate: ${status.exchangeRate}`);
    console.log(`Created: ${status.createdAt.toLocaleString()}`);
    if (status.completedAt) {
      console.log(`Completed: ${status.completedAt.toLocaleString()}`);
    }
    if (status.txid) {
      console.log(`TX ID: ${status.txid}`);
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Show pending stablecoin swaps command.
 */
async function cmdSwapPending() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { LendaSwapSkill } = skill;

  const lendaswap = new LendaSwapSkill({ wallet });

  try {
    const pending = await lendaswap.getPendingSwaps();

    if (pending.length === 0) {
      console.log("No pending swaps.");
      return;
    }

    console.log("Pending Stablecoin Swaps:");
    console.log("-------------------------");

    for (const swap of pending) {
      const date = swap.createdAt.toLocaleString();
      console.log(`${swap.id} | ${swap.direction} | ${swap.status} | ${date}`);
      console.log(
        `  ${swap.sourceAmount} ${swap.sourceToken} → ${swap.targetAmount} ${swap.targetToken}`,
      );
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Show available stablecoin pairs command.
 */
async function cmdSwapPairs() {
  const wallet = await createWallet();
  const { skill } = await getSDK();
  const { LendaSwapSkill } = skill;

  const lendaswap = new LendaSwapSkill({ wallet });

  try {
    const pairs = await lendaswap.getAvailablePairs();

    console.log("Available Trading Pairs:");
    console.log("------------------------");

    for (const pair of pairs) {
      console.log(`${pair.from} → ${pair.to}`);
      console.log(
        `  Min: ${pair.minAmount} | Max: ${pair.maxAmount} | Fee: ${pair.feePercentage}%`,
      );
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

/**
 * Main entry point.
 */
async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  switch (command) {
    case "init":
      await cmdInit(args[1]);
      break;
    case "address":
      await cmdAddress();
      break;
    case "boarding-address":
      await cmdBoardingAddress();
      break;
    case "balance":
      await cmdBalance();
      break;
    case "send":
      await cmdSend(args[1], args[2]);
      break;
    case "history":
      await cmdHistory();
      break;
    case "onboard":
      await cmdOnboard();
      break;
    case "offboard":
      await cmdOffboard(args[1]);
      break;
    case "ln-invoice":
      await cmdLnInvoice(args[1], args.slice(2).join(" "));
      break;
    case "ln-pay":
      await cmdLnPay(args[1]);
      break;
    case "ln-fees":
      await cmdLnFees();
      break;
    case "ln-limits":
      await cmdLnLimits();
      break;
    case "ln-pending":
      await cmdLnPending();
      break;
    case "swap-quote":
      await cmdSwapQuote(args[1], args[2], args[3]);
      break;
    case "swap-to-stable":
      await cmdSwapToStable(args[1], args[2], args[3], args[4]);
      break;
    case "swap-to-btc":
      await cmdSwapToBtc(args[1], args[2], args[3], args[4]);
      break;
    case "swap-status":
      await cmdSwapStatus(args[1]);
      break;
    case "swap-pending":
      await cmdSwapPending();
      break;
    case "swap-pairs":
      await cmdSwapPairs();
      break;
    case "help":
    case "--help":
    case "-h":
    case undefined:
      printHelp();
      break;
    default:
      console.error(`Unknown command: ${command}`);
      console.error("Run 'arkade help' for usage.");
      process.exit(1);
  }
}

main().catch((e) => {
  console.error(`Error: ${e.message}`);
  process.exit(1);
});
```

### package.json

```json
{
    "name": "@arkade-os/skill",
    "version": "0.1.2",
    "description": "Arkade SDK skills for agent integration - send and receive Bitcoin over Arkade and Lightning, swap USDC/USDT via LendaSwap",
    "type": "module",
    "main": "./dist/cjs/index.js",
    "module": "./dist/esm/index.js",
    "types": "./dist/types/index.d.ts",
    "exports": {
        ".": {
            "types": "./dist/types/index.d.ts",
            "import": "./dist/esm/index.js",
            "require": "./dist/cjs/index.js",
            "default": "./dist/esm/index.js"
        }
    },
    "bin": {
        "arkade": "./cli/arkade.mjs"
    },
    "files": [
        "dist",
        "cli",
        "SKILL.md"
    ],
    "publishConfig": {
        "access": "public",
        "registry": "https://registry.npmjs.org/"
    },
    "scripts": {
        "build": "rimraf dist && pnpm run build:esm && pnpm run build:cjs && pnpm run build:types",
        "build:esm": "tsc -p tsconfig.esm.json --outDir dist/esm",
        "build:cjs": "tsc -p tsconfig.cjs.json --outDir dist/cjs",
        "build:types": "tsc -p tsconfig.json --outDir dist/types --emitDeclarationOnly",
        "format": "prettier --write src cli",
        "lint": "prettier --check src cli",
        "prepublishOnly": "pnpm run build"
    },
    "dependencies": {
        "@arkade-os/sdk": "^0.3.12",
        "@arkade-os/boltz-swap": "^0.2.18"
    },
    "devDependencies": {
        "@types/node": "^24.0.0",
        "prettier": "^3.6.0",
        "rimraf": "^6.0.0",
        "typescript": "^5.9.0"
    },
    "skill": {},
    "keywords": [
        "bitcoin",
        "arkade",
        "lightning",
        "skill",
        "agent",
        "cli",
        "mcp",
        "lendaswap",
        "usdc",
        "usdt",
        "stablecoin"
    ],
    "author": "Ark Labs",
    "license": "MIT",
    "packageManager": "pnpm@10.20.0",
    "engines": {
        "node": ">=20.0.0"
    }
}
```

### src/index.ts

```typescript
/**
 * @arkade-os/skill - Arkade SDK Skills for Agent Integration
 *
 * This package provides skills for sending and receiving Bitcoin over
 * Arkade and Lightning, designed for agent integration (CLI-friendly
 * for agents like MoltBot).
 *
 * ## Available Skills
 *
 * - **ArkadeBitcoinSkill**: Send/receive Bitcoin via Arkade with on/off ramp support
 * - **ArkaLightningSkill**: Lightning Network payments via Boltz submarine swaps
 * - **LendaSwapSkill**: USDC/USDT stablecoin swaps via LendaSwap
 *
 * ## Quick Start
 *
 * ```typescript
 * import { Wallet, SingleKey } from "@arkade-os/sdk";
 * import {
 *   ArkadeBitcoinSkill,
 *   ArkaLightningSkill,
 *   LendaSwapSkill,
 * } from "@arkade-os/skill";
 *
 * // Create a wallet (default server: arkade.computer)
 * const wallet = await Wallet.create({
 *   identity: SingleKey.fromHex(privateKeyHex),
 *   arkServerUrl: "https://arkade.computer",
 * });
 *
 * // Bitcoin operations
 * const bitcoin = new ArkadeBitcoinSkill(wallet);
 * const balance = await bitcoin.getBalance();
 *
 * // Lightning operations
 * const lightning = new ArkaLightningSkill({ wallet, network: "bitcoin" });
 * const invoice = await lightning.createInvoice({ amount: 50000 });
 *
 * // Stablecoin swaps
 * const lendaswap = new LendaSwapSkill({ wallet });
 * const quote = await lendaswap.getQuoteBtcToStablecoin(100000, "usdc_pol");
 * ```
 *
 * ## CLI Usage
 *
 * ```bash
 * # Initialize wallet (default server: arkade.computer)
 * arkade init <private-key-hex>
 *
 * # Show addresses
 * arkade address
 * arkade boarding-address
 *
 * # Check balance
 * arkade balance
 *
 * # Send Bitcoin
 * arkade send <ark-address> <amount-sats>
 *
 * # Lightning
 * arkade ln-invoice <amount> [description]
 * arkade ln-pay <bolt11>
 *
 * # Stablecoins
 * arkade swap-quote <amount> <from> <to>
 * arkade swap-pairs
 * ```
 *
 * @packageDocumentation
 */

// Re-export all skills and types
export * from "./skills";

// Re-export commonly used types from @arkade-os/sdk
export type {
  Wallet,
  ArkTransaction,
  WalletBalance,
  ExtendedCoin,
  ExtendedVirtualCoin,
  FeeInfo,
  SettlementEvent,
  NetworkName,
} from "@arkade-os/sdk";
```

### src/skills/arkadeBitcoin.ts

```typescript
/**
 * ArkadeBitcoinSkill - Send and receive Bitcoin over Arkade protocol.
 *
 * This skill provides a unified interface for Bitcoin operations
 * designed for agent integration (CLI-friendly for agents like MoltBot).
 *
 * @module skills/arkadeBitcoin
 */

import {
  Wallet,
  Ramps,
  ArkTransaction,
  ExtendedCoin,
  ExtendedVirtualCoin,
  type IncomingFunds,
} from "@arkade-os/sdk";
import type {
  BitcoinSkill,
  RampSkill,
  BitcoinAddress,
  SendParams,
  SendResult,
  BalanceInfo,
  IncomingFundsEvent,
  OnboardParams,
  OffboardParams,
  RampResult,
} from "./types";

/**
 * ArkadeBitcoinSkill provides a unified interface for sending and receiving
 * Bitcoin over the Arkade protocol.
 *
 * This skill wraps the core wallet functionality and provides:
 * - Offchain Bitcoin transactions via Ark
 * - Get paid onchain via boarding address + onboard
 * - Pay onchain via offboard to any Bitcoin address
 * - Balance management
 * - Transaction history
 *
 * @example
 * ```typescript
 * import { Wallet, SingleKey } from "@arkade-os/sdk";
 * import { ArkadeBitcoinSkill } from "@arkade-os/skill";
 *
 * // Create a wallet
 * const wallet = await Wallet.create({
 *   identity: SingleKey.fromHex(privateKeyHex),
 *   arkServerUrl: "https://arkade.computer",
 * });
 *
 * // Create the skill
 * const bitcoinSkill = new ArkadeBitcoinSkill(wallet);
 *
 * // Get addresses for receiving
 * const addresses = await bitcoinSkill.getReceiveAddresses();
 * console.log("Ark Address:", addresses[0].address);
 *
 * // Check balance
 * const balance = await bitcoinSkill.getBalance();
 * console.log("Available:", balance.offchain.available, "sats");
 *
 * // Send Bitcoin offchain
 * const result = await bitcoinSkill.send({
 *   address: recipientArkAddress,
 *   amount: 10000, // 10,000 sats
 * });
 * console.log("Sent! Txid:", result.txid);
 * ```
 */
export class ArkadeBitcoinSkill implements BitcoinSkill, RampSkill {
  readonly name = "arkade-bitcoin";
  readonly description =
    "Send and receive Bitcoin over Arkade offchain, get paid onchain (onboard), pay onchain (offboard)";
  readonly version = "1.0.0";

  private readonly ramps: Ramps;

  /**
   * Creates a new ArkadeBitcoinSkill instance.
   *
   * @param wallet - The Arkade wallet to use for operations.
   *                 Must be a full wallet (not readonly) for send/settle operations.
   */
  constructor(private readonly wallet: Wallet) {
    this.ramps = new Ramps(wallet);
  }

  /**
   * Get all available addresses for receiving Bitcoin.
   *
   * Returns both the Ark address (for offchain receipts) and the
   * boarding address (for onchain deposits that can be onboarded).
   *
   * @returns Array of addresses with their types and descriptions
   */
  async getReceiveAddresses(): Promise<BitcoinAddress[]> {
    const [arkAddress, boardingAddress] = await Promise.all([
      this.wallet.getAddress(),
      this.wallet.getBoardingAddress(),
    ]);

    return [
      {
        address: arkAddress,
        type: "ark",
        description: "Ark address for receiving offchain Bitcoin instantly",
      },
      {
        address: boardingAddress,
        type: "boarding",
        description:
          "Boarding address for receiving onchain Bitcoin (requires onboarding)",
      },
    ];
  }

  /**
   * Get the Ark address for receiving offchain Bitcoin.
   *
   * This is the primary address for receiving Bitcoin via Arkade.
   * Funds sent to this address are immediately available offchain.
   *
   * @returns The bech32m-encoded Ark address
   */
  async getArkAddress(): Promise<string> {
    return this.wallet.getAddress();
  }

  /**
   * Get the boarding address for receiving onchain Bitcoin.
   *
   * Funds sent to this address appear as boarding UTXOs and must be
   * onboarded to become offchain VTXOs before they can be spent.
   *
   * @returns The Bitcoin boarding address
   */
  async getBoardingAddress(): Promise<string> {
    return this.wallet.getBoardingAddress();
  }

  /**
   * Get the current balance with detailed breakdown.
   *
   * @returns Balance information including offchain and onchain amounts
   */
  async getBalance(): Promise<BalanceInfo> {
    const walletBalance = await this.wallet.getBalance();

    return {
      total: walletBalance.total,
      offchain: {
        settled: walletBalance.settled,
        preconfirmed: walletBalance.preconfirmed,
        available: walletBalance.available,
        recoverable: walletBalance.recoverable,
      },
      onchain: {
        confirmed: walletBalance.boarding.confirmed,
        unconfirmed: walletBalance.boarding.unconfirmed,
        total: walletBalance.boarding.total,
      },
    };
  }

  /**
   * Send Bitcoin to an address.
   *
   * For Ark addresses, this creates an offchain transaction that is
   * instantly confirmed. The recipient must also be using an Ark-compatible
   * wallet connected to the same Ark server.
   *
   * @param params - Send parameters including address and amount
   * @returns Result containing the transaction ID and details
   * @throws Error if the address is invalid or insufficient balance
   */
  async send(params: SendParams): Promise<SendResult> {
    const txid = await this.wallet.sendBitcoin({
      address: params.address,
      amount: params.amount,
      feeRate: params.feeRate,
      memo: params.memo,
    });

    return {
      txid,
      type: "ark",
      amount: params.amount,
    };
  }

  /**
   * Get the transaction history.
   *
   * @returns Array of transactions with type, amount, and status
   */
  async getTransactionHistory(): Promise<ArkTransaction[]> {
    return this.wallet.getTransactionHistory();
  }

  /**
   * Wait for incoming funds.
   *
   * This method blocks until either:
   * - New VTXOs are received (offchain)
   * - New UTXOs are received at the boarding address (onchain)
   * - The timeout expires
   *
   * @param timeoutMs - Optional timeout in milliseconds (default: no timeout)
   * @returns Information about the received funds
   * @throws Error if timeout expires without receiving funds
   */
  async waitForIncomingFunds(timeoutMs?: number): Promise<IncomingFundsEvent> {
    let stopSubscription: (() => void) | undefined;
    let timeoutId: ReturnType<typeof setTimeout> | undefined;
    let settled = false;

    const fundsPromise = new Promise<IncomingFunds>((resolve, reject) => {
      this.wallet
        .notifyIncomingFunds((funds) => {
          if (settled) {
            return;
          }
          settled = true;
          resolve(funds);
        })
        .then((stop) => {
          stopSubscription = stop;
          if (settled) {
            stop();
          }
        })
        .catch((error) => {
          if (settled) {
            return;
          }
          settled = true;
          reject(error);
        });

      if (timeoutMs !== undefined) {
        timeoutId = setTimeout(() => {
          if (settled) {
            return;
          }
          settled = true;
          reject(new Error("Timeout waiting for incoming funds"));
        }, timeoutMs);
      }
    });

    let result: IncomingFunds;
    try {
      result = await fundsPromise;
    } finally {
      if (timeoutId) {
        clearTimeout(timeoutId);
      }
      if (stopSubscription) {
        stopSubscription();
      }
    }

    if (result.type === "utxo") {
      return {
        type: "utxo",
        amount: result.coins.reduce((sum, coin) => sum + coin.value, 0),
        ids: result.coins.map((coin) => `${coin.txid}:${coin.vout}`),
      };
    } else {
      return {
        type: "vtxo",
        amount: result.newVtxos.reduce((sum, vtxo) => sum + vtxo.value, 0),
        ids: result.newVtxos.map((vtxo) => `${vtxo.txid}:${vtxo.vout}`),
      };
    }
  }

  /**
   * Get paid onchain: Convert received onchain BTC to offchain.
   *
   * Use this after receiving onchain Bitcoin to your boarding address.
   * This converts boarding UTXOs into VTXOs through a cooperative
   * settlement with the Ark server. After onboarding, funds are
   * available for instant offchain transactions.
   *
   * Flow: Someone pays you onchain → funds arrive at boarding address → onboard → funds available offchain
   *
   * @param params - Onboard parameters
   * @returns Result containing the commitment transaction ID
   * @throws Error if no boarding UTXOs are available or fees exceed value
   *
   * @example
   * ```typescript
   * // Step 1: Give your boarding address to receive onchain payment
   * const boardingAddress = await bitcoinSkill.getBoardingAddress();
   *
   * // Step 2: After receiving payment, onboard the funds
   * const arkInfo = await arkProvider.getInfo();
   * const result = await bitcoinSkill.onboard({
   *   feeInfo: arkInfo.feeInfo,
   *   eventCallback: (event) => console.log("Settlement event:", event.type),
   * });
   * console.log("Onboarded! Commitment:", result.commitmentTxid);
   * ```
   */
  async onboard(params: OnboardParams): Promise<RampResult> {
    const boardingUtxos = await this.wallet.getBoardingUtxos();
    const totalBefore = boardingUtxos.reduce(
      (sum, utxo) => sum + BigInt(utxo.value),
      0n,
    );

    const commitmentTxid = await this.ramps.onboard(
      params.feeInfo,
      undefined,
      params.amount,
      params.eventCallback,
    );

    const amount = params.amount ?? totalBefore;

    return {
      commitmentTxid,
      amount,
    };
  }

  /**
   * Pay onchain: Send offchain BTC to any onchain Bitcoin address.
   *
   * Use this to pay someone who needs onchain Bitcoin. This performs a
   * collaborative exit, converting your VTXOs back to regular onchain
   * Bitcoin UTXOs at the recipient's destination address.
   *
   * Flow: You have offchain funds → offboard to recipient's onchain address → they receive onchain BTC
   *
   * @param params - Offboard parameters including destination address
   * @returns Result containing the commitment transaction ID
   * @throws Error if no VTXOs are available or fees exceed value
   *
   * @example
   * ```typescript
   * // Pay someone at an onchain Bitcoin address
   * const arkInfo = await arkProvider.getInfo();
   * const result = await bitcoinSkill.offboard({
   *   destinationAddress: "bc1q...", // recipient's onchain address
   *   feeInfo: arkInfo.feeInfo,
   *   eventCallback: (event) => console.log("Settlement event:", event.type),
   * });
   * console.log("Paid onchain! Commitment:", result.commitmentTxid);
   * ```
   */
  async offboard(params: OffboardParams): Promise<RampResult> {
    const vtxos = await this.wallet.getVtxos({ withRecoverable: true });
    const totalBefore = vtxos.reduce(
      (sum, vtxo) => sum + BigInt(vtxo.value),
      0n,
    );

    const commitmentTxid = await this.ramps.offboard(
      params.destinationAddress,
      params.feeInfo,
      params.amount,
      params.eventCallback,
    );

    const amount = params.amount ?? totalBefore;

    return {
      commitmentTxid,
      amount,
    };
  }

  /**
   * Get the underlying wallet instance.
   *
   * Use this for advanced operations not covered by the skill interface.
   *
   * @returns The wallet instance
   */
  getWallet(): Wallet {
    return this.wallet;
  }

  /**
   * Get detailed information about available VTXOs.
   *
   * @param filter - Optional filter for VTXO types to include
   * @returns Array of extended virtual coins with full details
   */
  async getVtxos(filter?: {
    withRecoverable?: boolean;
    withUnrolled?: boolean;
  }): Promise<ExtendedVirtualCoin[]> {
    return this.wallet.getVtxos(filter);
  }

  /**
   * Get detailed information about boarding UTXOs.
   *
   * @returns Array of extended coins with full details
   */
  async getBoardingUtxos(): Promise<ExtendedCoin[]> {
    return this.wallet.getBoardingUtxos();
  }
}

/**
 * Create an ArkadeBitcoinSkill from a wallet.
 *
 * This is a convenience function for creating the skill.
 *
 * @param wallet - The Arkade wallet to use
 * @returns A new ArkadeBitcoinSkill instance
 */
export function createArkadeBitcoinSkill(wallet: Wallet): ArkadeBitcoinSkill {
  return new ArkadeBitcoinSkill(wallet);
}
```

### src/skills/index.ts

```typescript
/**
 * Skills module for the Arkade SDK.
 *
 * Skills are modular capabilities that provide specific functionality for agents
 * and applications. This module provides skills for:
 *
 * - **ArkadeBitcoinSkill**: Send and receive Bitcoin over Arkade
 * - **ArkaLightningSkill**: Lightning Network payments via Boltz swaps
 * - **LendaSwapSkill**: USDC/USDT stablecoin swaps via LendaSwap
 *
 * @example
 * ```typescript
 * import { Wallet, SingleKey } from "@arkade-os/sdk";
 * import {
 *   ArkadeBitcoinSkill,
 *   ArkaLightningSkill,
 *   LendaSwapSkill,
 * } from "@arkade-os/skill";
 *
 * // Create a wallet
 * const wallet = await Wallet.create({
 *   identity: SingleKey.fromHex(privateKeyHex),
 *   arkServerUrl: "https://arkade.computer",
 * });
 *
 * // === Bitcoin Skill ===
 * const bitcoin = new ArkadeBitcoinSkill(wallet);
 *
 * // Get addresses for receiving
 * const arkAddress = await bitcoin.getArkAddress();
 * console.log("Ark address:", arkAddress);
 *
 * // Check balance
 * const balance = await bitcoin.getBalance();
 * console.log("Balance:", balance.total, "sats");
 *
 * // === Lightning Skill ===
 * const lightning = new ArkaLightningSkill({
 *   wallet,
 *   network: "bitcoin",
 * });
 *
 * // Create invoice to receive Lightning payment
 * const invoice = await lightning.createInvoice({
 *   amount: 25000,
 *   description: "Coffee payment",
 * });
 * console.log("Invoice:", invoice.bolt11);
 *
 * // === LendaSwap Skill ===
 * const lendaswap = new LendaSwapSkill({ wallet });
 *
 * // Get quote for BTC to USDC
 * const quote = await lendaswap.getQuoteBtcToStablecoin(100000, "usdc_pol");
 * console.log("Quote:", quote.targetAmount, "USDC");
 * ```
 *
 * @module skills
 */

// Types and interfaces
export type {
  Skill,
  BitcoinSkill,
  RampSkill,
  LightningSkill,
  StablecoinSwapSkill,
  BitcoinAddress,
  SendParams,
  SendResult,
  BalanceInfo,
  IncomingFundsEvent,
  OnboardParams,
  OffboardParams,
  RampResult,
  LightningInvoice,
  CreateInvoiceParams,
  PayInvoiceParams,
  PaymentResult,
  LightningFees,
  LightningLimits,
  SwapStatus,
  SwapInfo,
  EvmChain,
  StablecoinToken,
  BtcSource,
  BtcToStablecoinParams,
  StablecoinToBtcParams,
  StablecoinSwapResult,
  StablecoinSwapStatus,
  StablecoinSwapInfo,
  StablecoinQuote,
  StablecoinPair,
} from "./types";

// Bitcoin skill
export { ArkadeBitcoinSkill, createArkadeBitcoinSkill } from "./arkadeBitcoin";

// Lightning skill
export {
  ArkaLightningSkill,
  createLightningSkill,
  type ArkaLightningSkillConfig,
} from "./lightning";

// LendaSwap skill
export {
  LendaSwapSkill,
  createLendaSwapSkill,
  type LendaSwapSkillConfig,
} from "./lendaswap";
```

### src/skills/lendaswap.ts

```typescript
/**
 * LendaSwapSkill - Swap USDC/USDT from/to Arkade via LendaSwap.
 *
 * This skill provides stablecoin swap capabilities for Arkade wallets
 * using the LendaSwap SDK for non-custodial BTC/stablecoin exchanges.
 *
 * @module skills/lendaswap
 */

import type { Wallet } from "@arkade-os/sdk";
import type {
  StablecoinSwapSkill,
  StablecoinToken,
  EvmChain,
  BtcToStablecoinParams,
  StablecoinToBtcParams,
  StablecoinSwapResult,
  StablecoinSwapInfo,
  StablecoinSwapStatus,
  StablecoinQuote,
  StablecoinPair,
} from "./types";

/**
 * Default LendaSwap API URL.
 */
const DEFAULT_API_URL = "https://apilendaswap.lendasat.com/";

/**
 * Token decimals for stablecoins.
 */
const TOKEN_DECIMALS: Record<string, number> = {
  usdc_pol: 6,
  usdc_eth: 6,
  usdc_arb: 6,
  usdt_pol: 6,
  usdt_eth: 6,
  usdt_arb: 6,
};

function parseExpiry(raw: unknown, fallbackMs: number): Date {
  if (raw === null || raw === undefined) {
    return new Date(Date.now() + fallbackMs);
  }
  if (typeof raw === "string") {
    const parsed = new Date(raw);
    if (!Number.isNaN(parsed.getTime())) {
      return parsed;
    }
  }
  if (typeof raw === "number") {
    const ms = raw < 1_000_000_000_000 ? raw * 1000 : raw;
    return new Date(ms);
  }
  return new Date(Date.now() + fallbackMs);
}

/**
 * Configuration for the LendaSwapSkill.
 */
export interface LendaSwapSkillConfig {
  /** The Arkade wallet to use */
  wallet: Wallet;
  /** Optional API key (LendaSwap API is publicly accessible) */
  apiKey?: string;
  /** Optional custom API URL (default: https://apilendaswap.lendasat.com/) */
  apiUrl?: string;
  /** Optional Esplora URL for Bitcoin queries */
  esploraUrl?: string;
  /** Optional mnemonic for HD wallet key derivation */
  mnemonic?: string;
  /** Optional referral code for fee discounts */
  referralCode?: string;
}

/**
 * Internal swap storage entry.
 */
interface StoredSwap {
  swapId: string;
  direction: "btc_to_stablecoin" | "stablecoin_to_btc";
  status: StablecoinSwapStatus;
  sourceToken: string;
  targetToken: string;
  sourceAmount: number;
  targetAmount: number;
  exchangeRate: number;
  createdAt: number;
  completedAt?: number;
  txid?: string;
  response?: any;
}

/**
 * LendaSwapSkill provides stablecoin swap capabilities for Arkade wallets
 * using the LendaSwap SDK.
 *
 * This skill enables:
 * - Swapping BTC from Arkade to USDC/USDT on Polygon, Ethereum, or Arbitrum
 * - Receiving USDC/USDT and converting to BTC in your Arkade wallet
 *
 * @example
 * ```typescript
 * import { Wallet, SingleKey } from "@arkade-os/sdk";
 * import { LendaSwapSkill } from "@arkade-os/skill";
 *
 * // Create a wallet
 * const wallet = await Wallet.create({
 *   identity: SingleKey.fromHex(privateKeyHex),
 *   arkServerUrl: "https://arkade.computer",
 * });
 *
 * // Create the LendaSwap skill
 * const lendaswap = new LendaSwapSkill({ wallet });
 *
 * // Get a quote for BTC to USDC
 * const quote = await lendaswap.getQuoteBtcToStablecoin(100000, "usdc_pol");
 * console.log("You'll receive:", quote.targetAmount, "USDC");
 *
 * // Execute the swap
 * const result = await lendaswap.swapBtcToStablecoin({
 *   targetAddress: "0x...",
 *   targetToken: "usdc_pol",
 *   targetChain: "polygon",
 *   sourceAmount: 100000,
 * });
 * console.log("Swap created:", result.swapId);
 * ```
 */
export class LendaSwapSkill implements StablecoinSwapSkill {
  readonly name = "lendaswap";
  readonly description =
    "Swap USDC/USDT from/to Arkade via LendaSwap non-custodial exchange";
  readonly version = "1.0.0";

  private readonly wallet: Wallet;
  private readonly apiUrl: string;
  private readonly apiKey?: string;
  private readonly referralCode?: string;
  private readonly swapStorage: Map<string, StoredSwap> = new Map();

  /**
   * Creates a new LendaSwapSkill instance.
   *
   * @param config - Configuration options
   */
  constructor(config: LendaSwapSkillConfig) {
    this.wallet = config.wallet;
    this.apiUrl = config.apiUrl || DEFAULT_API_URL;
    this.apiKey = config.apiKey;
    this.referralCode = config.referralCode;
  }

  /**
   * Check if the skill is available and properly configured.
   */
  async isAvailable(): Promise<boolean> {
    try {
      const response = await this.fetchApi("/pairs");
      return response.ok;
    } catch {
      return false;
    }
  }

  /**
   * Get a quote for swapping BTC to stablecoins.
   */
  async getQuoteBtcToStablecoin(
    sourceAmount: number,
    targetToken: StablecoinToken,
  ): Promise<StablecoinQuote> {
    const response = await this.fetchApi("/quote", {
      method: "POST",
      body: JSON.stringify({
        from: "btc_arkade",
        to: targetToken,
        amount: sourceAmount,
      }),
    });

    if (!response.ok) {
      throw new Error(`Failed to get quote: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    return {
      sourceToken: "btc_arkade",
      targetToken,
      sourceAmount,
      targetAmount: data.targetAmount,
      exchangeRate: data.exchangeRate,
      fee: {
        amount: data.fee?.amount || 0,
        percentage: data.fee?.percentage || 0,
      },
      expiresAt: parseExpiry(data.expiresAt, 60000),
    };
  }

  /**
   * Get a quote for swapping stablecoins to BTC.
   */
  async getQuoteStablecoinToBtc(
    sourceAmount: number,
    sourceToken: StablecoinToken,
  ): Promise<StablecoinQuote> {
    const response = await this.fetchApi("/quote", {
      method: "POST",
      body: JSON.stringify({
        from: sourceToken,
        to: "btc_arkade",
        amount: sourceAmount,
      }),
    });

    if (!response.ok) {
      throw new Error(`Failed to get quote: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    return {
      sourceToken,
      targetToken: "btc_arkade",
      sourceAmount,
      targetAmount: data.targetAmount,
      exchangeRate: data.exchangeRate,
      fee: {
        amount: data.fee?.amount || 0,
        percentage: data.fee?.percentage || 0,
      },
      expiresAt: parseExpiry(data.expiresAt, 60000),
    };
  }

  /**
   * Swap BTC from Arkade to stablecoins on EVM.
   */
  async swapBtcToStablecoin(
    params: BtcToStablecoinParams,
  ): Promise<StablecoinSwapResult> {
    const arkAddress = await this.wallet.getAddress();

    const response = await this.fetchApi("/swap/btc-to-evm", {
      method: "POST",
      body: JSON.stringify({
        sourceAddress: arkAddress,
        targetAddress: params.targetAddress,
        targetToken: params.targetToken,
        targetChain: params.targetChain,
        sourceAmount: params.sourceAmount,
        targetAmount: params.targetAmount,
        referralCode: params.referralCode || this.referralCode,
      }),
    });

    if (!response.ok) {
      throw new Error(`Failed to create swap: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    const resolvedSourceAmount =
      params.sourceAmount ?? data.sourceAmount ?? 0;

    // Store swap locally
    const storedSwap: StoredSwap = {
      swapId: data.swapId,
      direction: "btc_to_stablecoin",
      status: "awaiting_funding",
      sourceToken: "btc_arkade",
      targetToken: params.targetToken,
      sourceAmount: resolvedSourceAmount,
      targetAmount: data.targetAmount || 0,
      exchangeRate: data.exchangeRate || 0,
      createdAt: Date.now(),
      response: data,
    };
    this.swapStorage.set(data.swapId, storedSwap);

    return {
      swapId: data.swapId,
      status: "awaiting_funding",
      sourceAmount: resolvedSourceAmount,
      targetAmount: data.targetAmount || 0,
      exchangeRate: data.exchangeRate || 0,
      fee: {
        amount: data.fee?.amount || 0,
        percentage: data.fee?.percentage || 0,
      },
      expiresAt: new Date(data.expiresAt || Date.now() + 3600000),
      paymentDetails: {
        address: data.paymentAddress,
      },
    };
  }

  /**
   * Swap stablecoins from EVM to BTC on Arkade.
   */
  async swapStablecoinToBtc(
    params: StablecoinToBtcParams,
  ): Promise<StablecoinSwapResult> {
    const arkAddress = await this.wallet.getAddress();
    const targetAddress = params.targetAddress || arkAddress;

    const response = await this.fetchApi("/swap/evm-to-arkade", {
      method: "POST",
      body: JSON.stringify({
        sourceChain: params.sourceChain,
        sourceToken: params.sourceToken,
        sourceAmount: params.sourceAmount,
        targetAddress,
        userAddress: params.userAddress,
        referralCode: params.referralCode || this.referralCode,
      }),
    });

    if (!response.ok) {
      throw new Error(`Failed to create swap: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    // Store swap locally
    const storedSwap: StoredSwap = {
      swapId: data.swapId,
      direction: "stablecoin_to_btc",
      status: "awaiting_funding",
      sourceToken: params.sourceToken,
      targetToken: "btc_arkade",
      sourceAmount: params.sourceAmount,
      targetAmount: data.targetAmount || 0,
      exchangeRate: data.exchangeRate || 0,
      createdAt: Date.now(),
      response: data,
    };
    this.swapStorage.set(data.swapId, storedSwap);

    return {
      swapId: data.swapId,
      status: "awaiting_funding",
      sourceAmount: params.sourceAmount,
      targetAmount: data.targetAmount || 0,
      exchangeRate: data.exchangeRate || 0,
      fee: {
        amount: data.fee?.amount || 0,
        percentage: data.fee?.percentage || 0,
      },
      expiresAt: new Date(data.expiresAt || Date.now() + 3600000),
      paymentDetails: {
        address: data.htlcAddress,
        callData: data.fundingCallData,
      },
    };
  }

  /**
   * Get the status of a swap.
   */
  async getSwapStatus(swapId: string): Promise<StablecoinSwapInfo> {
    const response = await this.fetchApi(`/swap/${swapId}`);

    if (!response.ok) {
      throw new Error(`Failed to get swap status: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    // Update local storage
    const stored = this.swapStorage.get(swapId);
    if (stored) {
      stored.status = data.status;
      stored.txid = data.txid;
      if (data.status === "completed") {
        stored.completedAt = Date.now();
      }
    }

    return {
      id: swapId,
      direction: data.direction || stored?.direction || "btc_to_stablecoin",
      status: data.status,
      sourceToken: data.sourceToken || stored?.sourceToken || "",
      targetToken: data.targetToken || stored?.targetToken || "",
      sourceAmount: data.sourceAmount || stored?.sourceAmount || 0,
      targetAmount: data.targetAmount || stored?.targetAmount || 0,
      exchangeRate: data.exchangeRate || stored?.exchangeRate || 0,
      createdAt: new Date(data.createdAt || stored?.createdAt || Date.now()),
      completedAt: data.completedAt ? new Date(data.completedAt) : undefined,
      txid: data.txid,
    };
  }

  /**
   * Get pending stablecoin swaps.
   */
  async getPendingSwaps(): Promise<StablecoinSwapInfo[]> {
    const pending: StablecoinSwapInfo[] = [];

    for (const [id, swap] of this.swapStorage) {
      if (
        swap.status !== "completed" &&
        swap.status !== "expired" &&
        swap.status !== "refunded" &&
        swap.status !== "failed"
      ) {
        try {
          const status = await this.getSwapStatus(id);
          pending.push(status);
        } catch {
          // Swap might not exist on server anymore
          pending.push({
            id,
            direction: swap.direction,
            status: swap.status,
            sourceToken: swap.sourceToken,
            targetToken: swap.targetToken,
            sourceAmount: swap.sourceAmount,
            targetAmount: swap.targetAmount,
            exchangeRate: swap.exchangeRate,
            createdAt: new Date(swap.createdAt),
          });
        }
      }
    }

    return pending;
  }

  /**
   * Get stablecoin swap history.
   */
  async getSwapHistory(): Promise<StablecoinSwapInfo[]> {
    const history: StablecoinSwapInfo[] = [];

    for (const [id, swap] of this.swapStorage) {
      history.push({
        id,
        direction: swap.direction,
        status: swap.status,
        sourceToken: swap.sourceToken,
        targetToken: swap.targetToken,
        sourceAmount: swap.sourceAmount,
        targetAmount: swap.targetAmount,
        exchangeRate: swap.exchangeRate,
        createdAt: new Date(swap.createdAt),
        completedAt: swap.completedAt ? new Date(swap.completedAt) : undefined,
        txid: swap.txid,
      });
    }

    return history.sort(
      (a, b) => b.createdAt.getTime() - a.createdAt.getTime(),
    );
  }

  /**
   * Get available trading pairs.
   */
  async getAvailablePairs(): Promise<StablecoinPair[]> {
    const response = await this.fetchApi("/pairs");

    if (!response.ok) {
      throw new Error(`Failed to get pairs: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    return (data.pairs || data || []).map((pair: any) => ({
      from: pair.from || pair.source,
      to: pair.to || pair.target,
      minAmount: pair.minAmount || pair.min || 0,
      maxAmount: pair.maxAmount || pair.max || 0,
      feePercentage: pair.feePercentage || pair.fee || 0,
    }));
  }

  /**
   * Claim funds from a completed swap.
   */
  async claimSwap(swapId: string): Promise<{ txid: string }> {
    const response = await this.fetchApi(`/swap/${swapId}/claim`, {
      method: "POST",
    });

    if (!response.ok) {
      throw new Error(`Failed to claim swap: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    // Update local storage
    const stored = this.swapStorage.get(swapId);
    if (stored) {
      stored.status = "completed";
      stored.completedAt = Date.now();
      stored.txid = data.txid;
    }

    return { txid: data.txid };
  }

  /**
   * Refund an expired or failed swap.
   */
  async refundSwap(swapId: string): Promise<{ txid: string }> {
    const response = await this.fetchApi(`/swap/${swapId}/refund`, {
      method: "POST",
    });

    if (!response.ok) {
      throw new Error(`Failed to refund swap: ${response.statusText}`);
    }

    const data = (await response.json()) as Record<string, any>;

    // Update local storage
    const stored = this.swapStorage.get(swapId);
    if (stored) {
      stored.status = "refunded";
      stored.txid = data.txid;
    }

    return { txid: data.txid };
  }

  /**
   * Get the underlying wallet instance.
   */
  getWallet(): Wallet {
    return this.wallet;
  }

  /**
   * Get token decimals for a stablecoin.
   */
  getTokenDecimals(token: StablecoinToken): number {
    return TOKEN_DECIMALS[token] || 6;
  }

  /**
   * Helper to fetch from LendaSwap API.
   */
  private async fetchApi(
    path: string,
    options: RequestInit = {},
  ): Promise<Response> {
    const url = `${this.apiUrl.replace(/\/$/, "")}${path}`;

    const headers: Record<string, string> = {
      "Content-Type": "application/json",
    };
    if (this.apiKey) {
      headers["X-API-Key"] = this.apiKey;
    }

    return fetch(url, {
      ...options,
      headers: {
        ...headers,
        ...(options.headers as Record<string, string>),
      },
    });
  }
}

/**
 * Create a LendaSwapSkill from a wallet.
 *
 * @param wallet - The Arkade wallet to use
 * @param options - Optional configuration
 * @returns A new LendaSwapSkill instance
 */
export function createLendaSwapSkill(
  wallet: Wallet,
  options?: Partial<Omit<LendaSwapSkillConfig, "wallet">>,
): LendaSwapSkill {
  return new LendaSwapSkill({
    wallet,
    ...options,
  });
}
```

### src/skills/lightning.ts

```typescript
/**
 * ArkaLightningSkill - Lightning Network payments via Boltz submarine swaps.
 *
 * This skill provides Lightning Network capabilities for Arkade wallets
 * designed for agent integration (CLI-friendly for agents like MoltBot).
 *
 * @module skills/lightning
 */

import {
  ArkadeLightning,
  BoltzSwapProvider,
  decodeInvoice,
  type PendingReverseSwap,
  type PendingSubmarineSwap,
} from "@arkade-os/boltz-swap";
import { Wallet, type ArkProvider, type NetworkName } from "@arkade-os/sdk";
import type { IndexerProvider } from "@arkade-os/sdk";
import type {
  LightningSkill,
  LightningInvoice,
  CreateInvoiceParams,
  PayInvoiceParams,
  PaymentResult,
  LightningFees,
  LightningLimits,
  SwapInfo,
  SwapStatus,
} from "./types";

/**
 * Default Boltz API URLs by network.
 * Using Ark-specific Boltz endpoints for Arkade swaps.
 */
const BOLTZ_API_URLS: Record<string, string> = {
  bitcoin: "https://api.ark.boltz.exchange",
  mainnet: "https://api.ark.boltz.exchange",
  testnet: "https://testnet.boltz.exchange/api",
  signet: "https://testnet.boltz.exchange/api",
  regtest: "http://localhost:9069",
  mutinynet: "https://api.boltz.mutinynet.arkade.sh",
};

/**
 * Configuration for the ArkaLightningSkill.
 */
export interface ArkaLightningSkillConfig {
  /** The Arkade wallet to use */
  wallet: Wallet;
  /** Network name */
  network: NetworkName;
  /** Optional Ark provider (will use wallet's provider if not specified) */
  arkProvider?: ArkProvider;
  /** Optional Indexer provider */
  indexerProvider?: IndexerProvider;
  /** Optional custom Boltz API URL */
  boltzApiUrl?: string;
  /** Optional Boltz referral ID */
  referralId?: string;
  /** Enable background swap monitoring (default: false) */
  enableSwapManager?: boolean;
}

/**
 * ArkaLightningSkill provides Lightning Network payment capabilities
 * for Arkade wallets using Boltz submarine swaps.
 *
 * This skill enables:
 * - Receiving Lightning payments into your Arkade wallet (reverse swaps)
 * - Sending Lightning payments from your Arkade wallet (submarine swaps)
 *
 * @example
 * ```typescript
 * import { Wallet, SingleKey } from "@arkade-os/sdk";
 * import { ArkaLightningSkill } from "@arkade-os/skill";
 *
 * // Create a wallet
 * const wallet = await Wallet.create({
 *   identity: SingleKey.fromHex(privateKeyHex),
 *   arkServerUrl: "https://arkade.computer",
 * });
 *
 * // Create the Lightning skill
 * const lightning = new ArkaLightningSkill({
 *   wallet,
 *   network: "bitcoin",
 * });
 *
 * // Create an invoice to receive Lightning payment
 * const invoice = await lightning.createInvoice({
 *   amount: 50000, // 50,000 sats
 *   description: "Payment for coffee",
 * });
 * console.log("Pay this invoice:", invoice.bolt11);
 *
 * // Pay a Lightning invoice
 * const result = await lightning.payInvoice({
 *   bolt11: "lnbc...",
 * });
 * console.log("Paid! Preimage:", result.preimage);
 * ```
 */
export class ArkaLightningSkill implements LightningSkill {
  readonly name = "arka-lightning";
  readonly description =
    "Lightning Network payments via Boltz submarine swaps for Arkade wallets";
  readonly version = "1.0.0";

  private readonly arkadeLightning: ArkadeLightning;
  private readonly swapProvider: BoltzSwapProvider;
  private readonly network: NetworkName;

  /**
   * Creates a new ArkaLightningSkill instance.
   *
   * @param config - Configuration options
   */
  constructor(config: ArkaLightningSkillConfig) {
    this.network = config.network;

    const boltzApiUrl =
      config.boltzApiUrl ||
      BOLTZ_API_URLS[config.network] ||
      BOLTZ_API_URLS.bitcoin;

    this.swapProvider = new BoltzSwapProvider({
      apiUrl: boltzApiUrl,
      network: config.network,
      referralId: config.referralId,
    });

    // Cast wallet to any since boltz-swap expects Wallet from @arkade-os/sdk
    // but we have the local Wallet type - they are structurally identical
    this.arkadeLightning = new ArkadeLightning({
      wallet: config.wallet as any,
      swapProvider: this.swapProvider,
      arkProvider: config.arkProvider,
      indexerProvider: config.indexerProvider,
      swapManager: config.enableSwapManager
        ? { enableAutoActions: true, autoStart: true }
        : undefined,
    });
  }

  /**
   * Check if the Lightning skill is available.
   *
   * @returns true if the skill is properly configured
   */
  async isAvailable(): Promise<boolean> {
    try {
      await this.swapProvider.getFees();
      return true;
    } catch {
      return false;
    }
  }

  /**
   * Create a Lightning invoice for receiving payment.
   *
   * This creates a Boltz reverse swap, which locks funds on Boltz's side
   * when someone pays the invoice. The funds are then claimed into your
   * Arkade wallet as VTXOs.
   *
   * @param params - Invoice parameters
   * @returns The created invoice with payment details
   */
  async createInvoice(params: CreateInvoiceParams): Promise<LightningInvoice> {
    const response = await this.arkadeLightning.createLightningInvoice({
      amount: params.amount,
      description: params.description,
    });

    // Extract expiry from invoice
    const decoded = decodeInvoice(response.invoice);

    return {
      bolt11: response.invoice,
      paymentHash: response.paymentHash,
      amount: response.amount,
      description: params.description,
      expirySeconds: decoded.expiry,
      createdAt: new Date(),
      preimage: response.preimage,
    };
  }

  /**
   * Pay a Lightning invoice.
   *
   * This creates a Boltz submarine swap, which sends funds from your
   * Arkade wallet to a swap address. Boltz then pays the Lightning invoice
   * and you receive the preimage as proof of payment.
   *
   * @param params - Payment parameters
   * @returns Result containing the preimage and transaction details
   */
  async payInvoice(params: PayInvoiceParams): Promise<PaymentResult> {
    const response = await this.arkadeLightning.sendLightningPayment({
      invoice: params.bolt11,
    });

    return {
      preimage: response.preimage,
      amount: response.amount,
      txid: response.txid,
    };
  }

  /**
   * Get fee information for Lightning swaps.
   *
   * @returns Fee structure for submarine and reverse swaps
   */
  async getFees(): Promise<LightningFees> {
    return this.arkadeLightning.getFees();
  }

  /**
   * Get limits for Lightning swaps.
   *
   * @returns Min and max amounts for swaps
   */
  async getLimits(): Promise<LightningLimits> {
    return this.arkadeLightning.getLimits();
  }

  /**
   * Get pending swaps.
   *
   * @returns Array of pending swap information
   */
  async getPendingSwaps(): Promise<SwapInfo[]> {
    const [reverseSwaps, submarineSwaps] = await Promise.all([
      this.arkadeLightning.getPendingReverseSwaps(),
      this.arkadeLightning.getPendingSubmarineSwaps(),
    ]);

    return [
      ...reverseSwaps.map((swap) => this.mapReverseSwap(swap)),
      ...submarineSwaps.map((swap) => this.mapSubmarineSwap(swap)),
    ];
  }

  /**
   * Get swap history.
   *
   * @returns Array of all swaps (pending and completed)
   */
  async getSwapHistory(): Promise<SwapInfo[]> {
    const history = await this.arkadeLightning.getSwapHistory();
    return history.map((swap) =>
      swap.type === "reverse"
        ? this.mapReverseSwap(swap as PendingReverseSwap)
        : this.mapSubmarineSwap(swap as PendingSubmarineSwap),
    );
  }

  /**
   * Wait for an invoice to be paid and claim the funds.
   *
   * @param pendingSwap - The pending reverse swap from createInvoice
   * @returns Transaction ID of the claimed funds
   */
  async waitAndClaim(
    pendingSwap: PendingReverseSwap,
  ): Promise<{ txid: string }> {
    return this.arkadeLightning.waitAndClaim(pendingSwap);
  }

  /**
   * Get the underlying ArkadeLightning instance for advanced operations.
   *
   * @returns The ArkadeLightning instance
   */
  getArkadeLightning(): ArkadeLightning {
    return this.arkadeLightning;
  }

  /**
   * Get the swap provider for direct Boltz API access.
   *
   * @returns The BoltzSwapProvider instance
   */
  getSwapProvider(): BoltzSwapProvider {
    return this.swapProvider;
  }

  /**
   * Start the background swap manager if enabled.
   */
  async startSwapManager(): Promise<void> {
    await this.arkadeLightning.startSwapManager();
  }

  /**
   * Stop the background swap manager.
   */
  async stopSwapManager(): Promise<void> {
    await this.arkadeLightning.stopSwapManager();
  }

  /**
   * Dispose of resources and stop the swap manager.
   */
  async dispose(): Promise<void> {
    await this.arkadeLightning.dispose();
  }

  private mapReverseSwap(swap: PendingReverseSwap): SwapInfo {
    return {
      id: swap.id,
      type: "reverse",
      status: swap.status as SwapStatus,
      amount: swap.response.onchainAmount,
      createdAt: new Date(swap.createdAt),
      invoice: swap.response.invoice,
    };
  }

  private mapSubmarineSwap(swap: PendingSubmarineSwap): SwapInfo {
    // Decode invoice to get amount
    let amount = 0;
    try {
      const decoded = decodeInvoice(swap.request.invoice);
      amount = decoded.amountSats;
    } catch {
      amount = swap.response.expectedAmount;
    }

    return {
      id: swap.id,
      type: "submarine",
      status: swap.status as SwapStatus,
      amount,
      createdAt: new Date(swap.createdAt),
      invoice: swap.request.invoice,
    };
  }
}

/**
 * Create an ArkaLightningSkill from a wallet and network.
 *
 * @param wallet - The Arkade wallet to use
 * @param network - The network name
 * @param options - Optional configuration
 * @returns A new ArkaLightningSkill instance
 */
export function createLightningSkill(
  wallet: Wallet,
  network: NetworkName,
  options?: Partial<Omit<ArkaLightningSkillConfig, "wallet" | "network">>,
): ArkaLightningSkill {
  return new ArkaLightningSkill({
    wallet,
    network,
    ...options,
  });
}
```

### src/skills/types.ts

```typescript
/**
 * Type definitions for Arkade SDK skills.
 *
 * These types define the interfaces for Bitcoin and Lightning skills
 * designed for agent integration.
 *
 * @module skills/types
 */

import type { ArkTransaction, SettlementEvent, FeeInfo } from "@arkade-os/sdk";

/**
 * Base interface for all skills.
 * Skills are modular capabilities that can be added to wallets.
 */
export interface Skill {
  /** Unique identifier for the skill */
  readonly name: string;
  /** Human-readable description of the skill's capabilities */
  readonly description: string;
  /** Version of the skill implementation */
  readonly version: string;
}

/**
 * Represents a Bitcoin address with its type and purpose.
 */
export interface BitcoinAddress {
  /** The encoded address string */
  address: string;
  /** Type of address */
  type: "ark" | "boarding" | "onchain";
  /** Description of the address purpose */
  description: string;
}

/**
 * Parameters for sending Bitcoin.
 */
export interface SendParams {
  /** Destination address (Ark address for offchain, Bitcoin address for onchain) */
  address: string;
  /** Amount in satoshis */
  amount: number;
  /** Optional fee rate in sat/vB */
  feeRate?: number;
  /** Optional memo for the transaction */
  memo?: string;
}

/**
 * Parameters for onboarding Bitcoin from onchain to offchain (Ark).
 */
export interface OnboardParams {
  /** Fee information for the settlement */
  feeInfo: FeeInfo;
  /** Optional specific amount to onboard (defaults to all available) */
  amount?: bigint;
  /** Optional callback for settlement events */
  eventCallback?: (event: SettlementEvent) => void;
}

/**
 * Parameters for offboarding Bitcoin from offchain (Ark) to onchain.
 */
export interface OffboardParams {
  /** Destination onchain Bitcoin address */
  destinationAddress: string;
  /** Fee information for the settlement */
  feeInfo: FeeInfo;
  /** Optional specific amount to offboard (defaults to all available) */
  amount?: bigint;
  /** Optional callback for settlement events */
  eventCallback?: (event: SettlementEvent) => void;
}

/**
 * Result of a send operation.
 */
export interface SendResult {
  /** Transaction identifier */
  txid: string;
  /** Type of transaction */
  type: "ark" | "onchain" | "lightning";
  /** Amount sent in satoshis */
  amount: number;
  /** Fee paid in satoshis (if known) */
  fee?: number;
}

/**
 * Result of an onboard/offboard operation.
 */
export interface RampResult {
  /** Commitment transaction ID */
  commitmentTxid: string;
  /** Amount moved in satoshis */
  amount: bigint;
}

/**
 * Balance information with breakdown by type.
 */
export interface BalanceInfo {
  /** Total available balance in satoshis */
  total: number;
  /** Offchain (Ark) balance breakdown */
  offchain: {
    /** Settled VTXOs */
    settled: number;
    /** Pending VTXOs awaiting confirmation */
    preconfirmed: number;
    /** Total offchain available */
    available: number;
    /** Recoverable funds (swept or subdust) */
    recoverable: number;
  };
  /** Onchain balance breakdown */
  onchain: {
    /** Confirmed boarding UTXOs */
    confirmed: number;
    /** Unconfirmed boarding UTXOs */
    unconfirmed: number;
    /** Total boarding balance */
    total: number;
  };
}

/**
 * Incoming funds notification.
 */
export interface IncomingFundsEvent {
  /** Type of incoming funds */
  type: "utxo" | "vtxo";
  /** Amount received in satoshis */
  amount: number;
  /** Transaction or VTXO IDs */
  ids: string[];
}

/**
 * Interface for Bitcoin skills that can send and receive Bitcoin.
 */
export interface BitcoinSkill extends Skill {
  /**
   * Get addresses for receiving Bitcoin.
   * @returns Array of available addresses with their types
   */
  getReceiveAddresses(): Promise<BitcoinAddress[]>;

  /**
   * Get the primary Ark address for receiving offchain Bitcoin.
   * @returns The Ark address string
   */
  getArkAddress(): Promise<string>;

  /**
   * Get the boarding address for receiving onchain Bitcoin (to be onboarded).
   * @returns The boarding address string
   */
  getBoardingAddress(): Promise<string>;

  /**
   * Get the current balance with breakdown.
   * @returns Balance information
   */
  getBalance(): Promise<BalanceInfo>;

  /**
   * Send Bitcoin to an address.
   * @param params Send parameters
   * @returns Result of the send operation
   */
  send(params: SendParams): Promise<SendResult>;

  /**
   * Get transaction history.
   * @returns Array of transactions
   */
  getTransactionHistory(): Promise<ArkTransaction[]>;

  /**
   * Wait for incoming funds (blocking).
   * @param timeoutMs Optional timeout in milliseconds
   * @returns Information about the incoming funds
   */
  waitForIncomingFunds(timeoutMs?: number): Promise<IncomingFundsEvent>;
}

/**
 * Interface for skills that support on/off ramping between onchain and offchain.
 */
export interface RampSkill extends Skill {
  /**
   * Onboard Bitcoin from onchain to offchain (Ark).
   * @param params Onboard parameters
   * @returns Result of the onboard operation
   */
  onboard(params: OnboardParams): Promise<RampResult>;

  /**
   * Offboard Bitcoin from offchain (Ark) to onchain.
   * @param params Offboard parameters
   * @returns Result of the offboard operation
   */
  offboard(params: OffboardParams): Promise<RampResult>;
}

/**
 * Lightning Network invoice for receiving payments.
 */
export interface LightningInvoice {
  /** BOLT11 encoded invoice string */
  bolt11: string;
  /** Payment hash */
  paymentHash: string;
  /** Amount in satoshis */
  amount: number;
  /** Invoice description */
  description?: string;
  /** Expiry time in seconds */
  expirySeconds: number;
  /** Creation timestamp */
  createdAt: Date;
  /** Preimage (available after payment or when creating) */
  preimage?: string;
}

/**
 * Parameters for creating a Lightning invoice.
 */
export interface CreateInvoiceParams {
  /** Amount in satoshis */
  amount: number;
  /** Invoice description */
  description?: string;
}

/**
 * Parameters for paying a Lightning invoice.
 */
export interface PayInvoiceParams {
  /** BOLT11 encoded invoice string */
  bolt11: string;
}

/**
 * Result of a Lightning payment.
 */
export interface PaymentResult {
  /** Payment preimage (proof of payment) */
  preimage: string;
  /** Amount paid in satoshis */
  amount: number;
  /** Transaction ID (Ark txid for the swap) */
  txid: string;
}

/**
 * Fee information for Lightning swaps.
 */
export interface LightningFees {
  /** Submarine swap fees (send to Lightning) */
  submarine: {
    /** Percentage fee (e.g., 0.01 = 0.01%) */
    percentage: number;
    /** Miner fees in satoshis */
    minerFees: number;
  };
  /** Reverse swap fees (receive from Lightning) */
  reverse: {
    /** Percentage fee (e.g., 0.01 = 0.01%) */
    percentage: number;
    /** Miner fees in satoshis */
    minerFees: {
      lockup: number;
      claim: number;
    };
  };
}

/**
 * Limits for Lightning swaps.
 */
export interface LightningLimits {
  /** Minimum swap amount in satoshis */
  min: number;
  /** Maximum swap amount in satoshis */
  max: number;
}

/**
 * Status of a Lightning swap.
 */
export type SwapStatus =
  | "pending"
  | "invoice.set"
  | "invoice.pending"
  | "invoice.paid"
  | "invoice.settled"
  | "invoice.expired"
  | "invoice.failedToPay"
  | "swap.created"
  | "swap.expired"
  | "transaction.mempool"
  | "transaction.confirmed"
  | "transaction.claimed"
  | "transaction.refunded"
  | "transaction.failed"
  | "transaction.lockupFailed"
  | "transaction.claim.pending";

/**
 * Information about a pending swap.
 */
export interface SwapInfo {
  /** Swap ID */
  id: string;
  /** Swap type */
  type: "submarine" | "reverse";
  /** Current status */
  status: SwapStatus;
  /** Amount in satoshis */
  amount: number;
  /** Creation timestamp */
  createdAt: Date;
  /** Invoice (if applicable) */
  invoice?: string;
}

/**
 * Interface for Lightning Network skills.
 */
export interface LightningSkill extends Skill {
  /**
   * Create a Lightning invoice for receiving payment.
   * Uses Boltz reverse swap to receive Lightning into Arkade.
   * @param params Invoice parameters
   * @returns The created invoice
   */
  createInvoice(params: CreateInvoiceParams): Promise<LightningInvoice>;

  /**
   * Pay a Lightning invoice.
   * Uses Boltz submarine swap to send from Arkade to Lightning.
   * @param params Payment parameters
   * @returns Result of the payment
   */
  payInvoice(params: PayInvoiceParams): Promise<PaymentResult>;

  /**
   * Check if the Lightning skill is available and configured.
   * @returns true if Lightning is available
   */
  isAvailable(): Promise<boolean>;

  /**
   * Get fee information for Lightning swaps.
   * @returns Fee structure for swaps
   */
  getFees(): Promise<LightningFees>;

  /**
   * Get limits for Lightning swaps.
   * @returns Min/max limits for swaps
   */
  getLimits(): Promise<LightningLimits>;

  /**
   * Get pending swaps.
   * @returns Array of pending swap information
   */
  getPendingSwaps(): Promise<SwapInfo[]>;

  /**
   * Get swap history.
   * @returns Array of all swaps (pending and completed)
   */
  getSwapHistory(): Promise<SwapInfo[]>;
}

// =============================================================================
// LendaSwap Types - USDC/USDT Stablecoin Swaps
// =============================================================================

/**
 * Supported EVM chains for stablecoin swaps.
 */
export type EvmChain = "polygon" | "ethereum" | "arbitrum";

/**
 * Supported stablecoin tokens.
 * Format: {asset}_{network}
 */
export type StablecoinToken =
  | "usdc_pol" // USDC on Polygon
  | "usdc_eth" // USDC on Ethereum
  | "usdc_arb" // USDC on Arbitrum
  | "usdt_pol" // USDT on Polygon
  | "usdt_eth" // USDT on Ethereum
  | "usdt_arb"; // USDT on Arbitrum

/**
 * Bitcoin source types for swaps.
 */
export type BtcSource = "btc_arkade" | "btc_lightning" | "btc_onchain";

/**
 * Parameters for swapping BTC to stablecoins.
 */
export interface BtcToStablecoinParams {
  /** EVM address to receive stablecoins */
  targetAddress: string;
  /** Target stablecoin token */
  targetToken: StablecoinToken;
  /** Target EVM chain */
  targetChain: EvmChain;
  /** Amount in satoshis to swap */
  sourceAmount?: number;
  /** Expected target amount (for quotes) */
  targetAmount?: number;
  /** Optional referral code for fee discounts */
  referralCode?: string;
}

/**
 * Parameters for swapping stablecoins to BTC.
 */
export interface StablecoinToBtcParams {
  /** Source EVM chain */
  sourceChain: EvmChain;
  /** Source stablecoin token */
  sourceToken: StablecoinToken;
  /** Amount of stablecoins to swap (use proper decimals, e.g., 6 for USDC) */
  sourceAmount: number;
  /** Arkade address to receive BTC */
  targetAddress: string;
  /** EVM wallet address (for token allowance) */
  userAddress: string;
  /** Optional referral code for fee discounts */
  referralCode?: string;
}

/**
 * Result of a stablecoin swap creation.
 */
export interface StablecoinSwapResult {
  /** Unique swap ID */
  swapId: string;
  /** Swap status */
  status: StablecoinSwapStatus;
  /** Source amount */
  sourceAmount: number;
  /** Target amount (expected) */
  targetAmount: number;
  /** Exchange rate used */
  exchangeRate: number;
  /** Fee information */
  fee: {
    amount: number;
    percentage: number;
  };
  /** Expiry timestamp */
  expiresAt: Date;
  /** Payment details (for funding the swap) */
  paymentDetails?: {
    /** Address to send funds to */
    address: string;
    /** Call data for EVM transactions (if applicable) */
    callData?: string;
  };
}

/**
 * Status of a stablecoin swap.
 */
export type StablecoinSwapStatus =
  | "pending"
  | "awaiting_funding"
  | "funded"
  | "processing"
  | "completed"
  | "expired"
  | "refunded"
  | "failed";

/**
 * Information about a stablecoin swap.
 */
export interface StablecoinSwapInfo {
  /** Swap ID */
  id: string;
  /** Swap direction */
  direction: "btc_to_stablecoin" | "stablecoin_to_btc";
  /** Current status */
  status: StablecoinSwapStatus;
  /** Source token/asset */
  sourceToken: string;
  /** Target token/asset */
  targetToken: string;
  /** Source amount */
  sourceAmount: number;
  /** Target amount */
  targetAmount: number;
  /** Exchange rate */
  exchangeRate: number;
  /** Creation timestamp */
  createdAt: Date;
  /** Completion timestamp (if completed) */
  completedAt?: Date;
  /** Transaction ID (if completed) */
  txid?: string;
}

/**
 * Quote for a stablecoin swap.
 */
export interface StablecoinQuote {
  /** Source token */
  sourceToken: string;
  /** Target token */
  targetToken: string;
  /** Source amount */
  sourceAmount: number;
  /** Target amount (after fees) */
  targetAmount: number;
  /** Exchange rate */
  exchangeRate: number;
  /** Fee breakdown */
  fee: {
    amount: number;
    percentage: number;
  };
  /** Quote expiry */
  expiresAt: Date;
}

/**
 * Available trading pair for stablecoin swaps.
 */
export interface StablecoinPair {
  /** Source token */
  from: string;
  /** Target token */
  to: string;
  /** Minimum amount */
  minAmount: number;
  /** Maximum amount */
  maxAmount: number;
  /** Fee percentage */
  feePercentage: number;
}

/**
 * Interface for stablecoin swap skills.
 */
export interface StablecoinSwapSkill extends Skill {
  /**
   * Check if the skill is available and properly configured.
   * @returns true if available
   */
  isAvailable(): Promise<boolean>;

  /**
   * Get a quote for swapping BTC to stablecoins.
   * @param sourceAmount Amount in satoshis
   * @param targetToken Target stablecoin
   * @returns Quote with exchange rate and fees
   */
  getQuoteBtcToStablecoin(
    sourceAmount: number,
    targetToken: StablecoinToken,
  ): Promise<StablecoinQuote>;

  /**
   * Get a quote for swapping stablecoins to BTC.
   * @param sourceAmount Amount of stablecoins
   * @param sourceToken Source stablecoin
   * @returns Quote with exchange rate and fees
   */
  getQuoteStablecoinToBtc(
    sourceAmount: number,
    sourceToken: StablecoinToken,
  ): Promise<StablecoinQuote>;

  /**
   * Swap BTC from Arkade to stablecoins on EVM.
   * @param params Swap parameters
   * @returns Swap result with ID and status
   */
  swapBtcToStablecoin(
    params: BtcToStablecoinParams,
  ): Promise<StablecoinSwapResult>;

  /**
   * Swap stablecoins from EVM to BTC on Arkade.
   * @param params Swap parameters
   * @returns Swap result with ID and payment details
   */
  swapStablecoinToBtc(
    params: StablecoinToBtcParams,
  ): Promise<StablecoinSwapResult>;

  /**
   * Get the status of a swap.
   * @param swapId Swap ID
   * @returns Current swap information
   */
  getSwapStatus(swapId: string): Promise<StablecoinSwapInfo>;

  /**
   * Get pending stablecoin swaps.
   * @returns Array of pending swaps
   */
  getPendingSwaps(): Promise<StablecoinSwapInfo[]>;

  /**
   * Get stablecoin swap history.
   * @returns Array of all swaps
   */
  getSwapHistory(): Promise<StablecoinSwapInfo[]>;

  /**
   * Get available trading pairs.
   * @returns Array of trading pairs with limits
   */
  getAvailablePairs(): Promise<StablecoinPair[]>;

  /**
   * Claim funds from a completed swap (for EVM-side claims).
   * @param swapId Swap ID
   * @returns Transaction ID
   */
  claimSwap(swapId: string): Promise<{ txid: string }>;

  /**
   * Refund an expired or failed swap.
   * @param swapId Swap ID
   * @returns Transaction ID
   */
  refundSwap(swapId: string): Promise<{ txid: string }>;
}
```

### tsconfig.cjs.json

```json
{
    "extends": "./tsconfig.json",
    "compilerOptions": {
        "module": "CommonJS",
        "moduleResolution": "node",
        "outDir": "./dist/cjs",
        "declaration": false,
        "declarationMap": false
    }
}
```

### tsconfig.esm.json

```json
{
    "extends": "./tsconfig.json",
    "compilerOptions": {
        "module": "ESNext",
        "outDir": "./dist/esm",
        "declaration": false,
        "declarationMap": false
    }
}
```

### tsconfig.json

```json
{
    "compilerOptions": {
        "target": "ES2020",
        "module": "ESNext",
        "moduleResolution": "bundler",
        "lib": ["ES2020"],
        "strict": true,
        "esModuleInterop": true,
        "skipLibCheck": true,
        "forceConsistentCasingInFileNames": true,
        "declaration": true,
        "declarationMap": true,
        "sourceMap": true,
        "outDir": "./dist/types",
        "rootDir": "./src"
    },
    "include": ["src/**/*"],
    "exclude": ["node_modules", "dist"]
}
```

