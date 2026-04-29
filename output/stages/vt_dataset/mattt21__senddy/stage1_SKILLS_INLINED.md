---
name: senddy
description: Create and manage private stablecoin wallets using Senddy's zero-knowledge protocol on Base. Use when building payment agents, bots, server-side apps, or any system that needs private USDC transfers. Covers @senddy/node for headless agents and @senddy/client for browser apps.
metadata: {"openclaw":{"requires":{"env":["SENDDY_API_KEY","AGENT_SEED_HEX"]},"primaryEnv":"SENDDY_API_KEY","emoji":"🛡️","homepage":"https://senddy.com"}}
---

# Senddy Private Wallet

Build private stablecoin wallets with zero-knowledge proofs on Base.
Senddy lets agents and apps hold, transfer, and withdraw USDC privately —
no public on-chain linkage between deposits, transfers, and withdrawals.

## Quick Start (Headless Agent)

**5 steps to a working private wallet:**

```bash
npm install @senddy/node
```

```typescript
import { createSenddyAgent, toUSDC } from '@senddy/node';
import { randomBytes } from 'node:crypto';

// 1. Generate a seed (store this securely — it controls the wallet)
const seed = randomBytes(32);

// 2. Create the agent (only seed + apiKey required)
const agent = createSenddyAgent({
  seed,
  apiKey: process.env.SENDDY_API_KEY!,
});

// 3. Initialize (derives keys, loads WASM prover, first sync)
await agent.init();

// 4. Get your receive address
console.log('Address:', agent.getReceiveAddress()); // senddy1...

// 5. Check balance, transfer, withdraw
const balance = await agent.getBalance();
await agent.transfer('senddy1...recipient', toUSDC('5.00'));
await agent.withdraw('0xPublicAddress...', toUSDC('10.00'));
```

Set `SENDDY_API_KEY` in your environment. Get one at https://senddy.com.

## Configuration

### Minimal Config (recommended)

Only `seed` and `apiKey` are required. Everything else defaults to the
canonical Base mainnet deployment:

```typescript
createSenddyAgent({
  seed: Uint8Array,        // 32-byte secret (REQUIRED)
  apiKey: string,          // 'sk_live_...' (REQUIRED)
})
```

### Full Config (overrides)

```typescript
createSenddyAgent({
  seed: Uint8Array,
  apiKey: string,
  apiUrl: string,          // default: 'https://senddy.com/api/v1'
  chainId: number,         // default: 8453 (Base)
  rpcUrl: string,          // default: 'https://mainnet.base.org'
  pool: '0x...',           // default: canonical pool
  usdc: '0x...',           // default: canonical USDC
  permit2: '0x...',        // default: canonical Permit2
  subgraphUrl: string,     // default: canonical subgraph
  attestorUrl: string,     // override: bypass API gateway for attestor
  relayerUrl: string,      // override: bypass API gateway for relayer
  context: string,         // default: 'main' (for multi-agent from one seed)
  debug: boolean,          // default: false
})
```

### What the API Key Gates

The `apiKey` authenticates all requests through the Senddy API gateway:
- **Attestor** — ZK proof verification (TEE-based, off-chain)
- **Relayer** — Gas-sponsored transaction submission (you don't pay gas)
- **Usernames** — Resolve `senddy1...` addresses to human-readable names
- **Merkle tree** — Proof generation helper endpoints

## Operations

### Balance

```typescript
const balance = await agent.getBalance();
// { shares: bigint, estimatedUSDC: bigint, noteCount: number }
```

`estimatedUSDC` is in 6-decimal USDC units. `shares` are 18-decimal internal units.

### Transfer

```typescript
// Simple transfer
const result = await agent.transfer('senddy1...', toUSDC('25.00'));
// { txHash, shares, nullifierCount, circuit: 'spend' | 'spend9' }

// With memo (max 31 ASCII chars)
await agent.transfer('senddy1...', toUSDC('5.00'), { memo: 'Payment' });

// Anonymous (hide sender identity)
await agent.transfer('senddy1...', toUSDC('5.00'), { anonymous: true });
```

Auto-escalation: tries `spend` circuit (3 inputs), escalates to `spend9`
(9 inputs), and auto-consolidates if neither suffices.

### Withdraw

Withdraw to a public Ethereum address (USDC leaves the privacy pool):

```typescript
const result = await agent.withdraw('0x...', toUSDC('50.00'));
// { txHash, shares, to, circuit }
```

### Sync

State is synced automatically on `init()`. For long-running agents:

```typescript
// Manual sync
const result = await agent.sync();
// { newNotes, newSpent, unspentCount, durationMs }
```

### Consolidation

When notes fragment (many small UTXOs), consolidate them:

```typescript
const result = await agent.consolidate({ noteThreshold: 16 });
// { txHash, notesConsolidated, totalShares, needsMore }
```

### Receive Address

```typescript
const address = agent.getReceiveAddress(); // 'senddy1qw508d6q...'
```

Share this address to receive private transfers. It's derived from
your viewing public key and is deterministic for a given seed + context.

### Transaction History

```typescript
const txs = await agent.getTransactions({ limit: 50 });
// Array<{ id, type, shares, estimatedUSDC, counterparty, memo, timestamp, status }>
```

### Events

```typescript
agent.on('balanceChange', (balance) => { /* ... */ });
agent.on('sync', (result) => { /* ... */ });
agent.on('noteStrategy', (event) => { /* escalation/consolidation info */ });
agent.on('error', (err) => { /* ... */ });
```

## Multiple Agents from One Seed

Use the `context` parameter to derive different wallets from the same seed:

```typescript
const treasury = createSenddyAgent({ seed, apiKey, context: 'treasury' });
const payroll  = createSenddyAgent({ seed, apiKey, context: 'payroll' });
const tips     = createSenddyAgent({ seed, apiKey, context: 'tips' });
```

Each context produces different keys and a different receive address.

## Amounts

Always use `toUSDC()` to convert human-readable amounts:

```typescript
import { toUSDC } from '@senddy/node';

toUSDC('1.00')     // 1_000_000n
toUSDC('100')      // 100_000_000n
toUSDC('0.01')     // 10_000n
toUSDC(50)         // 50_000_000n
```

Raw amounts are in USDC's 6-decimal format (`bigint`).

## Address Validation

```typescript
import { isValidSenddyAddress } from '@senddy/node';

isValidSenddyAddress('senddy1qw508d6q...');  // true
isValidSenddyAddress('0x...');                // false
```

## Contract Addresses

```typescript
import { SHARED_CONTRACTS, V3_CONTRACTS } from '@senddy/node';

SHARED_CONTRACTS.USDC     // '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'
SHARED_CONTRACTS.Permit2  // '0x000000000022D473030F116dDEE9F6B43aC78BA3'
V3_CONTRACTS.Pool         // '0x0b4e0C18e4005363A10a93cb30e0a11A88bee648'
```

## Cleanup

```typescript
agent.destroy(); // Zeros key material and cleans up resources
```

Always call `destroy()` when done (especially in short-lived processes).

## CRITICAL: Run as a Persistent Process

**Do NOT create a new agent and call `init()` on every request.** The `init()`
call takes 5-15 seconds because it compiles WASM, loads the SRS into memory,
and syncs the full state from the subgraph. Re-initializing on every request
will make the agent unusably slow.

Instead, run the agent as a **long-lived background process** that initializes
once and handles requests over a local HTTP API or Unix socket:

```typescript
// senddy-daemon.ts — run once, stays alive forever
import { createSenddyAgent, toUSDC, isValidSenddyAddress } from '@senddy/node';
import { createServer } from 'node:http';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.AGENT_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
});

await agent.init();
console.log(`Agent ready: ${agent.getReceiveAddress()}`);

// Periodic sync to stay up-to-date
setInterval(() => agent.sync().catch(console.error), 30_000);

// Simple JSON-RPC over HTTP
const server = createServer(async (req, res) => {
  if (req.method !== 'POST') { res.writeHead(405); res.end(); return; }

  const chunks: Buffer[] = [];
  for await (const chunk of req) chunks.push(chunk as Buffer);
  const { method, params } = JSON.parse(Buffer.concat(chunks).toString());

  try {
    let result: any;
    switch (method) {
      case 'getBalance':
        result = await agent.getBalance();
        result = { ...result, shares: result.shares.toString(), estimatedUSDC: result.estimatedUSDC.toString() };
        break;
      case 'getAddress':
        result = { address: agent.getReceiveAddress() };
        break;
      case 'transfer':
        result = await agent.transfer(params.to, toUSDC(params.amount), params.opts);
        result = { ...result, shares: result.shares.toString() };
        break;
      case 'withdraw':
        result = await agent.withdraw(params.to, toUSDC(params.amount));
        result = { ...result, shares: result.shares.toString() };
        break;
      case 'sync':
        result = await agent.sync();
        break;
      case 'getTransactions':
        result = await agent.getTransactions(params);
        break;
      default:
        res.writeHead(400);
        res.end(JSON.stringify({ error: `Unknown method: ${method}` }));
        return;
    }
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ ok: true, result }));
  } catch (err: any) {
    res.writeHead(500, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ ok: false, error: err.message }));
  }
});

const PORT = parseInt(process.env.SENDDY_DAEMON_PORT ?? '0');
server.listen(PORT, '127.0.0.1', () => {
  const addr = server.address() as import('node:net').AddressInfo;
  console.log(`Senddy daemon on :${addr.port}`);
});
```

Start the daemon once. It picks a free port automatically (or set
`SENDDY_DAEMON_PORT` to pin one). Read the port from stdout and use it
for all subsequent requests:

```bash
AGENT_SEED_HEX="your64charhex..." SENDDY_API_KEY="sk_live_..." \
  npx tsx senddy-daemon.ts
# Output: "Senddy daemon on :18790"  (port varies)
```

Then query it instantly from any client:
```bash
# Check balance (use the port printed at startup)
curl -s -X POST http://127.0.0.1:18790 \
  -d '{"method":"getBalance"}' | jq

# Transfer
curl -s -X POST http://127.0.0.1:18790 \
  -d '{"method":"transfer","params":{"to":"senddy1...","amount":"5.00"}}' | jq
```

For a complete daemon example with process management, see [examples.md](examples.md).

## Gotchas

- **No deposits**: Agents can't deposit directly. Fund them by sending a
  private transfer from a funded wallet (browser app or another agent).
- **In-memory storage**: Notes are lost on process restart. The agent re-syncs
  from the subgraph on `init()`, so this is safe — just costs a few seconds.
- **First init downloads SRS**: The first `init()` downloads a ~16 MB
  structured reference string (cached to `~/.bb-crs/` for subsequent runs).
- **WASM compilation**: Even with cached SRS, `init()` takes 5-15s to compile
  the WASM prover. Always run the agent persistently, not per-request.
- **Shares vs USDC**: Internal values are in 18-decimal shares. Use
  `balance.estimatedUSDC` and `toUSDC()` for human-readable amounts.

## Additional Resources

- For full type signatures and advanced composition, see [reference.md](reference.md)
- For copy-paste usage examples, see [examples.md](examples.md)

## [Additional Markdown]

### examples.md

# Senddy Node — Examples

## 1. Persistent Daemon (Recommended for All Agents)

Run the agent as a long-lived process with a local HTTP API.
This is the **recommended pattern** — `init()` takes 5-15s due to WASM
compilation and subgraph sync, so you should only do it once.

```typescript
// senddy-daemon.ts
import { createSenddyAgent, toUSDC, isValidSenddyAddress } from '@senddy/node';
import { createServer } from 'node:http';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.AGENT_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
});

console.log('Initializing agent (this takes 5-15s on first run)...');
await agent.init();
console.log(`Agent ready: ${agent.getReceiveAddress()}`);

// Background sync every 30s
setInterval(() => agent.sync().catch(console.error), 30_000);

function serializeBigInts(obj: any): any {
  if (typeof obj === 'bigint') return obj.toString();
  if (Array.isArray(obj)) return obj.map(serializeBigInts);
  if (obj && typeof obj === 'object') {
    return Object.fromEntries(
      Object.entries(obj).map(([k, v]) => [k, serializeBigInts(v)])
    );
  }
  return obj;
}

const server = createServer(async (req, res) => {
  if (req.method !== 'POST') { res.writeHead(405); res.end(); return; }

  const chunks: Buffer[] = [];
  for await (const chunk of req) chunks.push(chunk as Buffer);
  const { method, params } = JSON.parse(Buffer.concat(chunks).toString());

  try {
    let result: any;
    switch (method) {
      case 'getBalance':    result = await agent.getBalance(); break;
      case 'getAddress':    result = { address: agent.getReceiveAddress() }; break;
      case 'transfer':      result = await agent.transfer(params.to, toUSDC(params.amount), params.opts); break;
      case 'withdraw':      result = await agent.withdraw(params.to, toUSDC(params.amount)); break;
      case 'sync':          result = await agent.sync(); break;
      case 'getTransactions': result = await agent.getTransactions(params); break;
      default:
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: `Unknown method: ${method}` }));
        return;
    }
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ ok: true, result: serializeBigInts(result) }));
  } catch (err: any) {
    res.writeHead(500, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ ok: false, error: err.message }));
  }
});

const PORT = parseInt(process.env.SENDDY_DAEMON_PORT ?? '0');
server.listen(PORT, '127.0.0.1', () => {
  const addr = server.address() as import('node:net').AddressInfo;
  console.log(`Senddy daemon on :${addr.port}`);
});
```

Start it once in the background. It picks a free port automatically
(or set `SENDDY_DAEMON_PORT` to pin one):
```bash
AGENT_SEED_HEX="..." SENDDY_API_KEY="sk_live_..." npx tsx senddy-daemon.ts &
# Output: "Senddy daemon on :18790"  (port varies)
```

Query it from any script or agent (instant responses — use the port from stdout):
```bash
curl -s -X POST http://127.0.0.1:18790 -d '{"method":"getBalance"}' | jq
curl -s -X POST http://127.0.0.1:18790 -d '{"method":"transfer","params":{"to":"senddy1...","amount":"5.00"}}' | jq
```

## 2. Payment Bot

A bot that checks for incoming transfers and logs them:

```typescript
import { createSenddyAgent, toUSDC } from '@senddy/node';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.AGENT_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
});

await agent.init();
console.log('Bot address:', agent.getReceiveAddress());

let lastBalance = (await agent.getBalance()).estimatedUSDC;

// Poll for new transfers every 30 seconds
setInterval(async () => {
  await agent.sync();
  const balance = await agent.getBalance();

  if (balance.estimatedUSDC > lastBalance) {
    const received = balance.estimatedUSDC - lastBalance;
    console.log(`Received ${Number(received) / 1_000_000} USDC`);
  }

  lastBalance = balance.estimatedUSDC;
}, 30_000);
```

## 3. Tipping Agent

Send small tips to Senddy addresses:

```typescript
import { createSenddyAgent, toUSDC, isValidSenddyAddress } from '@senddy/node';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.AGENT_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
});

await agent.init();

async function sendTip(recipient: string, amountUSDC: string, memo?: string) {
  if (!isValidSenddyAddress(recipient)) {
    throw new Error(`Invalid Senddy address: ${recipient}`);
  }

  const balance = await agent.getBalance();
  const amount = toUSDC(amountUSDC);

  if (balance.estimatedUSDC < amount) {
    throw new Error(`Insufficient balance: ${balance.estimatedUSDC} < ${amount}`);
  }

  const result = await agent.transfer(recipient, amount, { memo });
  console.log(`Tipped ${amountUSDC} USDC -> ${recipient} (tx: ${result.txHash})`);
  return result;
}

await sendTip('senddy1qw508d6q...', '1.00', 'Great work!');
```

## 4. Treasury Agent (Scheduled Withdrawal)

Consolidate notes and withdraw to a public address on a schedule:

```typescript
import { createSenddyAgent, toUSDC } from '@senddy/node';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.TREASURY_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
  context: 'treasury',
});

await agent.init();

async function sweepToTreasury(publicAddress: `0x${string}`, minAmount: string) {
  await agent.sync();
  const balance = await agent.getBalance();
  const threshold = toUSDC(minAmount);

  if (balance.estimatedUSDC < threshold) {
    console.log(`Balance ${balance.estimatedUSDC} below threshold ${threshold}, skipping`);
    return;
  }

  // Consolidate fragmented notes first
  if (balance.noteCount > 8) {
    console.log(`Consolidating ${balance.noteCount} notes...`);
    await agent.consolidate({ noteThreshold: 8 });
    await agent.sync();
  }

  // Withdraw everything minus a small reserve
  const reserve = toUSDC('10.00');
  const withdrawAmount = balance.estimatedUSDC - reserve;

  if (withdrawAmount > 0n) {
    const result = await agent.withdraw(publicAddress, withdrawAmount);
    console.log(`Withdrew ${Number(withdrawAmount) / 1_000_000} USDC (tx: ${result.txHash})`);
  }
}

await sweepToTreasury('0xYourPublicTreasury...', '100.00');
```

## 5. Multi-Agent Setup (Department Wallets)

Multiple wallets from a single master seed:

```typescript
import { createSenddyAgent, toUSDC } from '@senddy/node';

const masterSeed = Buffer.from(process.env.MASTER_SEED_HEX!, 'hex');
const apiKey = process.env.SENDDY_API_KEY!;

const agents = {
  operations: createSenddyAgent({ seed: masterSeed, apiKey, context: 'ops' }),
  payroll:    createSenddyAgent({ seed: masterSeed, apiKey, context: 'payroll' }),
  grants:    createSenddyAgent({ seed: masterSeed, apiKey, context: 'grants' }),
};

// Initialize all agents
await Promise.all(Object.values(agents).map(a => a.init()));

// Each has a unique receive address
for (const [name, agent] of Object.entries(agents)) {
  const balance = await agent.getBalance();
  console.log(`${name}: ${agent.getReceiveAddress()} (${balance.estimatedUSDC} USDC)`);
}

// Transfer from operations to payroll
await agents.operations.transfer(
  agents.payroll.getReceiveAddress(),
  toUSDC('500.00'),
  { memo: 'Feb payroll' }
);
```

## 6. Event-Driven Agent

React to balance changes in real-time:

```typescript
import { createSenddyAgent } from '@senddy/node';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.AGENT_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
});

agent.on('balanceChange', (balance) => {
  console.log(`Balance: ${Number(balance.estimatedUSDC) / 1_000_000} USDC (${balance.noteCount} notes)`);
});

agent.on('noteStrategy', (event) => {
  if (event.type === 'auto-consolidating') {
    console.log(`Auto-consolidating ${event.noteCount} notes (round ${event.round})`);
  }
});

agent.on('error', (err) => {
  console.error('Agent error:', err);
});

await agent.init();

// Keep the process alive, syncing periodically
const SYNC_INTERVAL_MS = 60_000;
setInterval(() => agent.sync().catch(console.error), SYNC_INTERVAL_MS);
```

## 7. Prepare/Submit Pattern (Two-Phase Transfer)

Separate proof generation from submission (useful for approval flows):

```typescript
import { createSenddyAgent, toUSDC } from '@senddy/node';

const agent = createSenddyAgent({
  seed: Buffer.from(process.env.AGENT_SEED_HEX!, 'hex'),
  apiKey: process.env.SENDDY_API_KEY!,
});

await agent.init();

// Phase 1: Generate proof + get attestation (can take 5-30s)
const prepared = await agent.prepareTransfer(
  'senddy1...recipient',
  toUSDC('25.00'),
  { memo: 'Invoice #42' }
);

console.log(`Proof ready (circuit: ${prepared.circuit})`);

// ... approval logic, logging, etc. ...

// Phase 2: Submit the transaction (fast — just relay + confirm)
const result = await agent.submitTransfer(prepared);
console.log(`Submitted: ${result.txHash}`);
```

## 8. Seed Management

Generate and persist seeds securely:

```typescript
import { randomBytes } from 'node:crypto';
import { writeFileSync, readFileSync } from 'node:fs';

// Generate a new seed
function generateSeed(): Uint8Array {
  return randomBytes(32);
}

// Save seed to an encrypted file (use your own encryption)
function saveSeed(seed: Uint8Array, path: string) {
  writeFileSync(path, Buffer.from(seed).toString('hex'), { mode: 0o600 });
}

// Load seed from file
function loadSeed(path: string): Uint8Array {
  const hex = readFileSync(path, 'utf-8').trim();
  return Buffer.from(hex, 'hex');
}

// Usage:
const seed = generateSeed();
saveSeed(seed, '.senddy-seed');
// Later:
const loaded = loadSeed('.senddy-seed');
```

**Important**: Never commit seeds to version control. Use environment
variables, secret managers (AWS Secrets Manager, Vault), or encrypted files.

### reference.md

# Senddy Node — API Reference

## `createSenddyAgent(config): SenddyClient`

Factory that returns a fully-configured `SenddyClient` for headless use.

### `SenddyAgentConfig`

```typescript
interface SenddyAgentConfig {
  seed: Uint8Array;            // 32-byte secret (REQUIRED)
  apiKey: string;              // Developer API key (REQUIRED)
  apiUrl?: string;             // API gateway base URL (default: 'https://www.senddy.com/api/v1')
  chainId?: number;            // Chain ID (default: 8453)
  rpcUrl?: string;             // JSON-RPC URL (default: 'https://mainnet.base.org')
  pool?: `0x${string}`;       // Pool contract (default: V3_CONTRACTS.Pool)
  usdc?: `0x${string}`;       // USDC address (default: SHARED_CONTRACTS.USDC)
  permit2?: `0x${string}`;    // Permit2 address (default: SHARED_CONTRACTS.Permit2)
  subgraphUrl?: string;        // Subgraph URL (default: V3_CONTRACTS.Subgraph[0])
  attestorUrl?: string;        // Override: direct attestor URL
  relayerUrl?: string;         // Override: direct relayer URL
  context?: string;            // Key derivation context (default: 'main')
  debug?: boolean;             // Debug logging (default: false)
}
```

## SenddyClient Methods

### Lifecycle

| Method | Signature | Description |
|--------|-----------|-------------|
| `init()` | `async init(): Promise<void>` | Derive keys, init storage, load WASM, first sync |
| `sync()` | `async sync(opts?): Promise<ClientSyncResult>` | Incremental state sync from subgraph |
| `destroy()` | `destroy(): void` | Zero keys, clean up resources |

### Balance & Identity

| Method | Signature | Description |
|--------|-----------|-------------|
| `getBalance()` | `async getBalance(): Promise<BalanceInfo>` | Current private balance |
| `getReceiveAddress()` | `getReceiveAddress(): string` | Bech32m receive address (`senddy1...`) |
| `getTransactions()` | `async getTransactions(opts?): Promise<TransactionRecord[]>` | Transaction history |

### Transfers

| Method | Signature | Description |
|--------|-----------|-------------|
| `transfer()` | `async transfer(to, amount, opts?): Promise<TransferResult>` | Full transfer (prove + attest + relay) |
| `prepareTransfer()` | `async prepareTransfer(to, amount, opts?): Promise<PreparedTransfer>` | Proof + attestation without submission |
| `submitTransfer()` | `async submitTransfer(prepared): Promise<TransferResult>` | Submit a prepared transfer |

### Withdrawals

| Method | Signature | Description |
|--------|-----------|-------------|
| `withdraw()` | `async withdraw(to, amount): Promise<WithdrawResult>` | Full withdrawal to public address |
| `prepareWithdraw()` | `async prepareWithdraw(to, amount, opts?): Promise<PreparedWithdraw>` | Proof + attestation without submission |
| `submitWithdraw()` | `async submitWithdraw(prepared): Promise<WithdrawResult>` | Submit a prepared withdrawal |

### Consolidation

| Method | Signature | Description |
|--------|-----------|-------------|
| `consolidate()` | `async consolidate(opts?): Promise<ConsolidationResult \| null>` | Merge fragmented notes |

### Events

| Method | Signature | Description |
|--------|-----------|-------------|
| `on()` | `on(event, callback): void` | Subscribe to events |
| `off()` | `off(event, callback): void` | Unsubscribe from events |

## Result Types

### `BalanceInfo`

```typescript
{
  shares: bigint;           // Raw share value (18 decimals)
  estimatedUSDC: bigint;    // USDC value (6 decimals)
  noteCount: number;        // Number of unspent notes
}
```

### `TransferResult`

```typescript
{
  txHash: `0x${string}`;
  shares: bigint;
  nullifierCount: number;
  circuit: 'spend' | 'spend9';
}
```

### `WithdrawResult`

```typescript
{
  txHash: `0x${string}`;
  shares: bigint;
  to: `0x${string}`;
  circuit: 'spend' | 'spend9';
}
```

### `ClientSyncResult`

```typescript
{
  newNotes: number;
  newSpent: number;
  unspentCount: number;
  durationMs: number;
}
```

### `ConsolidationResult`

```typescript
{
  txHash: `0x${string}`;
  notesConsolidated: number;
  totalShares: bigint;
  needsMore: boolean;
}
```

### `TransactionRecord`

```typescript
{
  id: string;
  type: 'deposit' | 'transfer_in' | 'transfer_out' | 'withdraw';
  shares: bigint;
  estimatedUSDC?: bigint;
  counterparty?: string;
  memo?: string;
  timestamp: number;
  status: 'confirmed' | 'pending';
}
```

### `TransferOptions`

```typescript
{
  memo?: string;         // Max 31 ASCII chars
  anonymous?: boolean;   // Hide sender identity
}
```

### `ConsolidationOptions`

```typescript
{
  noteThreshold?: number;  // Default: 16
  maxInputs?: number;      // Default: 9
}
```

## Event Types

```typescript
'balanceChange' -> BalanceInfo
'sync'          -> ClientSyncResult
'noteStrategy'  -> NoteStrategyEvent
'ready'         -> void
'error'         -> Error
```

`NoteStrategyEvent` variants:
- `{ type: 'trying-spend', inputCount }` — attempting standard circuit
- `{ type: 'escalating-to-spend9', reason }` — escalating to high-capacity circuit
- `{ type: 'auto-consolidating', noteCount, round }` — auto-consolidation triggered
- `{ type: 'consolidation-round-complete', notesConsolidated, remaining }`
- `{ type: 'strategy-complete', circuit }` — done

## Building Blocks (Advanced)

### `SeedKeyDeriver`

For custom key derivation without the full agent factory:

```typescript
import { SeedKeyDeriver } from '@senddy/node';

const kd = new SeedKeyDeriver({ seed, context: 'custom' });
await kd.deriveKeys();
console.log(kd.address);        // Virtual 0x address
console.log(kd.receiveAddress);  // senddy1... Bech32m address
kd.destroy();                    // Zero key material
```

### `RelayerSubmitter`

For custom transaction submission:

```typescript
import { RelayerSubmitter } from '@senddy/node';

const submitter = new RelayerSubmitter({
  publicClient,
  relayerUrl: 'https://senddy.com/api/v1',
  apiKey: 'sk_live_...',
  addresses: { pool, usdc, permit2 },
});
```

## Contract Addresses (Base Mainnet)

| Contract | Address |
|----------|---------|
| Pool (V3) | `0x0b4e0C18e4005363A10a93cb30e0a11A88bee648` |
| Attestor | `0xFa9b23627cd128325cae7300193B394746f09e22` |
| USDC | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| Permit2 | `0x000000000022D473030F116dDEE9F6B43aC78BA3` |

## Utility Exports

| Export | Source | Description |
|--------|--------|-------------|
| `toUSDC(n)` | `@senddy/client` | Convert human-readable USDC to 6-decimal bigint |
| `SHARED_CONTRACTS` | `@senddy/core` | Canonical shared contract addresses |
| `V3_CONTRACTS` | `@senddy/core` | V3-specific contract addresses |
| `encodeSenddyAddress(viewKey)` | `@senddy/core` | Encode a Bech32m Senddy address |
| `isValidSenddyAddress(addr)` | `@senddy/core` | Validate a Senddy address |
| `DEFAULT_API_URL` | `@senddy/node` | Default API gateway URL |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mattt21",
  "slug": "senddy",
  "displayName": "Senddy",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771700288677,
    "commit": "https://github.com/openclaw/skills/commit/f69c9d9c1d3cf573ce95b04300ebac829146a6ae"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771697868450,
      "commit": "https://github.com/openclaw/skills/commit/62312438e68c553985e1e228ef98b8a15c7ba30c"
    }
  ]
}
```

### clawhub.json

```json
{
  "name": "senddy",
  "tagline": "Private USDC wallet for AI agents — zero-knowledge transfers on Base",
  "description": "Create and manage private stablecoin wallets using Senddy's zero-knowledge protocol. Supports AI agents, bots, and server-side apps with seed-based keys, gas-sponsored transactions, and no wallet interaction required. Uses @senddy/node for headless operation.",
  "category": "utility",
  "tags": ["crypto", "payments", "privacy", "usdc", "base", "wallet", "stablecoin", "agent", "zk"],
  "version": "0.1.1",
  "license": "MIT",
  "pricing": "free",
  "entry": "SKILL.md",
  "support_url": "https://github.com/senddy/senddy/issues",
  "homepage": "https://www.senddy.com"
}
```

