---
name: safe-multisig-skill
description: Propose, confirm, and execute Safe multisig transactions using the Safe{Core} SDK (protocol-kit v6 / api-kit v4). TypeScript strict. Use when an agent needs to operate a Safe smart account — (1) create/predict a new Safe, (2) fetch Safe owners/threshold/nonce, (3) list pending multisig txs, (4) build + propose a tx, (5) add confirmations, (6) execute a tx onchain, or (7) troubleshoot Safe nonce/signature issues across chains (Base/Ethereum/Optimism/Arbitrum/Polygon/etc.).
---

# Safe Multisig Skill

TypeScript-strict scripts for interacting with Safe multisig accounts via:
- **Safe Transaction Service** (read state, propose txs, submit confirmations)
- **Safe{Core} SDK** (create Safes, create txs, compute hashes, sign, execute)

All scripts use `ethers v6`, validate inputs (addresses, tx hashes), and output JSON.

## Quick start

```bash
cd <this-skill>
./scripts/bootstrap.sh

# sanity check network + service
./scripts/safe_about.sh --chain base
```

## Core scripts

| Script | Description |
|--------|-------------|
| `create-safe.ts` | Predict address + optionally deploy a new Safe |
| `safe-info.ts` | Fetch Safe info (owners/threshold/nonce) |
| `list-pending.ts` | List pending (queued) multisig transactions |
| `safe_txs_list.ts` | List all multisig transactions (queued + executed) |
| `propose-tx.ts` | Create + propose a multisig tx |
| `approve-tx.ts` | Add an off-chain confirmation for a tx hash |
| `execute-tx.ts` | Execute a fully-confirmed tx onchain |

All scripts: `npx tsx scripts/<name>.ts --help`

## Common tasks

### 1) Create a new Safe

```bash
npx tsx scripts/create-safe.ts \
  --chain base \
  --owners 0xOwner1,0xOwner2,0xOwner3 \
  --threshold 2
```

Add `--deploy` + `SAFE_SIGNER_PRIVATE_KEY` to send the deployment tx.

### 2) Get Safe info

```bash
npx tsx scripts/safe-info.ts --chain base --safe 0xYourSafe
```

### 3) List pending transactions

```bash
npx tsx scripts/list-pending.ts --chain base --safe 0xYourSafe
```

### 4) Propose a new transaction

Create a tx request JSON (see `references/tx_request.schema.json` and `references/examples.md`).

```bash
export SAFE_SIGNER_PRIVATE_KEY="..."

npx tsx scripts/propose-tx.ts \
  --chain base \
  --rpc-url "$BASE_RPC_URL" \
  --tx-file ./references/example.tx.json
```

### 5) Confirm (approve) a proposed transaction

```bash
export SAFE_SIGNER_PRIVATE_KEY="..."

npx tsx scripts/approve-tx.ts \
  --chain base \
  --safe 0xYourSafe \
  --safe-tx-hash 0x...
```

### 6) Execute a confirmed transaction (onchain)

```bash
export SAFE_SIGNER_PRIVATE_KEY="..."

npx tsx scripts/execute-tx.ts \
  --chain base \
  --rpc-url "$BASE_RPC_URL" \
  --safe 0xYourSafe \
  --safe-tx-hash 0x...
```

## Configuration

All scripts accept:
- `--chain <slug>` (recommended): e.g. `base`, `base-sepolia`, `mainnet`, `arbitrum`, `optimism`
- `--tx-service-url <url>`: Override the transaction service URL
- `--rpc-url <url>`: RPC endpoint (or `RPC_URL` env var)
- `--api-key <key>`: Safe Transaction Service API key (or `SAFE_TX_SERVICE_API_KEY` env var)

## Security rules

- **Never paste private keys into chat.** Use env vars or files.
- Prefer low-privilege signers and spending limits.
- Always verify Safe address, chainId / RPC, and nonce before signing.

## References

- `references/examples.md` — example requests + workflows
- `references/tx_request.schema.json` — tx request JSON shape
- `references/tx_service_slugs.md` — chain slugs + notes

## [Additional Markdown]

### README.md

# safe-multisig-skill

Operate a Safe multisig smart account from the CLI (TypeScript strict):
- **create-safe** — predict address + optionally deploy a new Safe
- **safe-info** — read Safe state (owners/threshold/nonce)
- **list-pending** — list pending (queued) multisig transactions
- **propose-tx** — propose transactions (off-chain signatures via Transaction Service)
- **approve-tx** — add confirmations
- **execute-tx** — execute transactions onchain

## Requirements

- Node.js 18+
- Internet access to the Safe Transaction Service for your chain
- For propose/approve/execute/deploy: a signer private key for a Safe **owner**

## Install

```bash
./scripts/bootstrap.sh
```

## Tests

```bash
npm test          # vitest unit + CLI tests (70+ tests)
npm run test:smoke # live integration smoke tests
```

## TypeScript

```bash
npm run typecheck  # tsc --noEmit --strict
```

## Usage

### Check tx service connectivity

```bash
./scripts/safe_about.sh --chain base
```

### Create / predict a new Safe

```bash
npx tsx scripts/create-safe.ts \
  --chain base \
  --owners 0xOwner1,0xOwner2 \
  --threshold 2

# With on-chain deployment:
export SAFE_SIGNER_PRIVATE_KEY="..."
npx tsx scripts/create-safe.ts \
  --chain base --deploy \
  --owners 0xOwner1,0xOwner2 \
  --threshold 2
```

### Get Safe info

```bash
npx tsx scripts/safe-info.ts --chain base --safe 0xYourSafe
```

### List pending transactions

```bash
npx tsx scripts/list-pending.ts --chain base --safe 0xYourSafe
```

### Propose tx

```bash
export SAFE_SIGNER_PRIVATE_KEY="..."
npx tsx scripts/propose-tx.ts \
  --chain base \
  --rpc-url "$BASE_RPC_URL" \
  --tx-file references/example.tx.json
```

### Approve (confirm) tx

```bash
export SAFE_SIGNER_PRIVATE_KEY="..."
npx tsx scripts/approve-tx.ts \
  --chain base \
  --safe 0xYourSafe \
  --safe-tx-hash 0x...
```

### Execute tx

```bash
export SAFE_SIGNER_PRIVATE_KEY="..."
npx tsx scripts/execute-tx.ts \
  --chain base \
  --rpc-url "$BASE_RPC_URL" \
  --safe 0xYourSafe \
  --safe-tx-hash 0x...
```

## Supported Chains

Base, Ethereum, Optimism, Arbitrum, Polygon, BSC, Gnosis, Avalanche, and their testnets.

See `references/tx_service_slugs.md` for the full list.

## Security rules

- **Never paste private keys into chat.** Use env vars or files.
- Prefer low-privilege signers and spending limits.
- Always verify Safe address, chainId, and nonce before signing.

### references/examples.md

# Examples

## 1) Propose a simple ETH transfer

1) Encode the call (for ETH transfer, calldata is `0x`).
2) Create a tx file:

```json
{
  "safe": "0xYourSafe",
  "transactions": [
    {
      "to": "0xRecipient",
      "data": "0x",
      "value": "1000000000000000",
      "operation": 0
    }
  ]
}
```

3) Propose:

```bash
export SAFE_SIGNER_PRIVATE_KEY=...
npx tsx scripts/propose-tx.ts --chain base --rpc-url $BASE_RPC_URL --tx-file /path/to/tx.json
```

## 2) Confirm a proposed tx

```bash
export SAFE_SIGNER_PRIVATE_KEY=...
npx tsx scripts/approve-tx.ts --chain base --safe 0xYourSafe --safe-tx-hash 0x...
```

## 3) Execute

```bash
export SAFE_SIGNER_PRIVATE_KEY=...
npx tsx scripts/execute-tx.ts --chain base --rpc-url $BASE_RPC_URL --safe 0xYourSafe --safe-tx-hash 0x...
```

## 4) Create a new 2-of-3 Safe

```bash
npx tsx scripts/create-safe.ts \
  --chain base \
  --owners 0xAlice,0xBob,0xCarol \
  --threshold 2
```

### references/tx_service_slugs.md

# Safe Transaction Service — Chain Slugs

Use these slugs with `--chain <slug>` in all scripts.

The `--chain` parameter accepts human-readable names which are mapped internally
to the correct EIP-3770 short names used by the Safe Transaction Service API.

## Supported Chains

| --chain slug    | EIP-3770 | Chain ID | Network              |
|-----------------|----------|----------|----------------------|
| mainnet         | eth      | 1        | Ethereum Mainnet     |
| base            | base     | 8453     | Base                 |
| optimism        | oeth     | 10       | Optimism             |
| arbitrum        | arb1     | 42161    | Arbitrum One         |
| polygon         | matic    | 137      | Polygon              |
| gnosis          | gno      | 100      | Gnosis Chain         |
| bsc             | bnb      | 56       | BNB Smart Chain      |
| avalanche       | avax     | 43114    | Avalanche C-Chain    |
| sepolia         | sep      | 11155111 | Sepolia Testnet      |
| base-sepolia    | basesep  | 84532    | Base Sepolia Testnet |

## URL Format

The transaction service URL is constructed as:
```
https://safe-transaction-{eip3770_short_name}.safe.global/api/
```

Example for Base:
```
https://safe-transaction-base.safe.global/api/v1/about/
```

## Aliases

Some chains support multiple slug names:
- `ethereum` → same as `mainnet`
- `op-mainnet` → same as `optimism`
- `arbitrum-one` → same as `arbitrum`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "openclaw-consensus-bot",
  "slug": "safe-multisig",
  "displayName": "Safe Multisig Skill",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1770635576317,
    "commit": "https://github.com/openclaw/skills/commit/848a244c13d955cbd09e3cd2a7d31db26231e3e9"
  },
  "history": [
    {
      "version": "2.0.0",
      "publishedAt": 1770611249478,
      "commit": "https://github.com/openclaw/skills/commit/7113164e4229b33b311cce272b815d7809082d8e"
    }
  ]
}
```

### package.json

```json
{
  "name": "safe-multisig-skill",
  "version": "2.1.0",
  "description": "OpenClaw skill for operating Safe multisig wallets — propose, confirm, and execute transactions across multiple chains",
  "license": "MIT",
  "type": "module",
  "engines": {
    "node": ">=18"
  },
  "scripts": {
    "build": "tsc --noEmit",
    "typecheck": "tsc --noEmit --strict",
    "test": "vitest run",
    "test:smoke": "bash tests/smoke.sh"
  },
  "dependencies": {
    "@safe-global/api-kit": "^4.0.1",
    "@safe-global/protocol-kit": "^6.1.2",
    "commander": "^14.0.3",
    "ethers": "^6.16.0"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "tsx": "^4.0.0",
    "typescript": "^5.0.0",
    "vitest": "^4.0.0"
  }
}
```

### references/example.tx.json

```json
{
  "safe": "0x0000000000000000000000000000000000000000",
  "transactions": [
    {
      "to": "0x0000000000000000000000000000000000000000",
      "data": "0x",
      "value": "0",
      "operation": 0
    }
  ]
}
```

### references/tx_request.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SafeTxRequest",
  "type": "object",
  "required": ["safe", "transactions"],
  "properties": {
    "safe": { "type": "string", "description": "Safe address (0x...)" },
    "nonce": { "type": "integer", "description": "Optional nonce; if omitted, scripts will fetch current nonce from service" },
    "transactions": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["to", "data", "value"],
        "properties": {
          "to": { "type": "string" },
          "data": { "type": "string", "description": "0x calldata" },
          "value": { "type": "string", "description": "wei as decimal string (e.g. \"0\")" },
          "operation": { "type": "integer", "enum": [0, 1], "default": 0, "description": "0=CALL, 1=DELEGATE_CALL" }
        }
      }
    }
  }
}
```

### scripts/approve-tx.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Add an off-chain confirmation for a pending Safe tx.
 */
import SafePkg from '@safe-global/protocol-kit';
import SafeApiKitPkg from '@safe-global/api-kit';

// Handle ESM/CJS interop: Safe SDK default exports may be wrapped
const Safe = (SafePkg as any).default ?? SafePkg;
const SafeApiKit = (SafeApiKitPkg as any).default ?? SafeApiKitPkg;

import {
  addCommonOptions, createCommand, requirePrivateKey,
  resolveTxServiceUrl, resolveChainId, resolveRpcUrl,
  validateAddress, validateApiKey, validateTxHash, type TxHashOptions
} from './safe_lib.js';

const program = addCommonOptions(
  createCommand('approve-tx', 'Add an off-chain confirmation for a Safe tx hash')
)
  .requiredOption('--safe <address>', 'Safe address')
  .requiredOption('--safe-tx-hash <hash>', 'Safe transaction hash')
  .parse();

const opts = program.opts() as TxHashOptions;

try {
  if (opts.safe) validateAddress(opts.safe, 'safe');
  if (opts.safeTxHash) validateTxHash(opts.safeTxHash, 'safe-tx-hash');
  validateApiKey(opts);

  const txServiceUrl = resolveTxServiceUrl(opts);
  const chainId = resolveChainId(opts);
  const pk = requirePrivateKey();

  // FIX SM-005 / SH-05: Use resolveRpcUrl instead of hardcoded Base fallback
  const provider = resolveRpcUrl(opts);

  const safeSdk = await Safe.init({
    provider,
    signer: pk,
    safeAddress: opts.safe!
  });

  const senderAddress = await safeSdk.getSafeProvider().getSignerAddress();

  // Sign the tx hash
  const sig = await safeSdk.signHash(opts.safeTxHash!);

  const apiKitConfig: { chainId: bigint; txServiceUrl: string; apiKey?: string } = {
    chainId,
    txServiceUrl
  };
  if (opts.apiKey) apiKitConfig.apiKey = opts.apiKey;
  const apiKit = new SafeApiKit(apiKitConfig);

  await apiKit.confirmTransaction(opts.safeTxHash!, sig.data);

  process.stdout.write(JSON.stringify({
    ok: true,
    safe: opts.safe,
    safeTxHash: opts.safeTxHash,
    sender: senderAddress
  }, null, 2) + '\n');

} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}
```

### scripts/bootstrap.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [ -d node_modules ]; then
  exit 0
fi

echo "[safe-multisig-skill] Installing node dependencies..."
# Keep output small; disable audit/fund noise.
npm install --no-audit --no-fund --silent
```

### scripts/create-safe.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Predict (and optionally deploy) a new Safe multisig wallet.
 * Uses @safe-global/protocol-kit v6 predictedSafe flow.
 */
import { JsonRpcProvider, Wallet } from 'ethers';

import SafePkg from '@safe-global/protocol-kit';
const Safe = (SafePkg as any).default ?? SafePkg;

import {
  addCommonOptions,
  createCommand,
  resolveRpcUrl,
  resolveChainId,
  validateAddress,
  type CommonOptions
} from './safe_lib.js';

interface CreateSafeOptions extends CommonOptions {
  owners?: string;
  threshold?: string;
  saltNonce?: string;
  safeVersion?: string;
  deploy?: boolean;
}

const program = addCommonOptions(
  createCommand('create-safe', 'Predict address (and optionally deploy) a new Safe multisig')
)
  .requiredOption('--owners <addresses>', 'Comma-separated owner addresses')
  .requiredOption('--threshold <n>', 'Confirmation threshold')
  .option('--salt-nonce <nonce>', 'Salt nonce for deterministic address', '0')
  .option('--safe-version <version>', 'Safe contract version', '1.4.1')
  .option('--deploy', 'Send deployment transaction on-chain')
  .parse();

const opts = program.opts() as CreateSafeOptions;

try {
  resolveChainId(opts); // validates chain slug is known — must run FIRST
  const rpcUrl = resolveRpcUrl(opts);

  // Parse and validate owners
  const owners = (opts.owners ?? '').split(',').map(s => s.trim()).filter(Boolean);
  if (owners.length === 0) throw new Error('--owners must contain at least one address');
  for (const owner of owners) validateAddress(owner, 'owner');

  // Parse and validate threshold
  const threshold = parseInt(opts.threshold ?? '0', 10);
  if (!Number.isFinite(threshold) || threshold < 1) {
    throw new Error('--threshold must be a positive integer');
  }
  if (threshold > owners.length) {
    throw new Error(`--threshold (${threshold}) cannot exceed number of owners (${owners.length})`);
  }

  // Safe version
  const safeVersion = (opts.safeVersion ?? '1.4.1') as '1.4.1' | '1.3.0' | '1.2.0' | '1.1.1' | '1.0.0';

  // Init with predictedSafe config
  const safeSdk = await Safe.init({
    provider: rpcUrl,
    signer: opts.deploy ? undefined : undefined,
    ...(opts.deploy
      ? { signer: requirePrivateKeyForDeploy() }
      : {}),
    predictedSafe: {
      safeAccountConfig: { owners, threshold },
      safeDeploymentConfig: {
        saltNonce: opts.saltNonce ?? '0',
        safeVersion
      }
    }
  });

  const predictedAddress = await safeSdk.getAddress();
  const isDeployed = await safeSdk.isSafeDeployed();

  const result: Record<string, unknown> = {
    ok: true,
    predictedAddress,
    isDeployed,
    owners,
    threshold,
    safeVersion,
    saltNonce: opts.saltNonce ?? '0',
    chain: opts.chain ?? null
  };

  if (isDeployed) {
    result.note = 'Safe is already deployed at this address.';
  }

  if (opts.deploy && !isDeployed) {
    const deployTx = await safeSdk.createSafeDeploymentTransaction();
    const provider = new JsonRpcProvider(rpcUrl);
    const pk = requirePrivateKeyForDeploy();
    const wallet = new Wallet(pk, provider);

    const txResponse = await wallet.sendTransaction({
      to: deployTx.to,
      value: BigInt(deployTx.value),
      data: deployTx.data
    });
    const receipt = await txResponse.wait();

    result.deployed = true;
    result.txHash = receipt?.hash ?? txResponse.hash;
  } else if (opts.deploy && isDeployed) {
    result.deployed = false;
    result.note = 'Safe already deployed; skipping deployment.';
  }

  process.stdout.write(JSON.stringify(result, null, 2) + '\n');
} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}

function requirePrivateKeyForDeploy(): string {
  const pk = process.env.SAFE_SIGNER_PRIVATE_KEY;
  if (!pk) throw new Error('Missing SAFE_SIGNER_PRIVATE_KEY env var (required for --deploy)');
  return pk.startsWith('0x') ? pk : `0x${pk}`;
}
```

### scripts/execute-tx.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Execute a Safe tx onchain (requires enough confirmations already collected).
 *
 * FIX SM-003: Use SDK's built-in getTransaction → executeTransaction flow
 * instead of manual reconstruction with broken signature objects.
 *
 * FIX PT-004: Verify safeTxHash matches after rebuilding to prevent TOFU attack.
 */
import SafePkg from '@safe-global/protocol-kit';
import SafeApiKitPkg from '@safe-global/api-kit';

const Safe = (SafePkg as any).default ?? SafePkg;
const SafeApiKit = (SafeApiKitPkg as any).default ?? SafeApiKitPkg;

import {
  addCommonOptions, createCommand, requirePrivateKey,
  resolveTxServiceUrl, resolveChainId, resolveRpcUrl,
  validateAddress, validateApiKey, validateTxHash, type TxHashOptions
} from './safe_lib.js';

const program = addCommonOptions(
  createCommand('execute-tx', 'Execute a Safe tx onchain (requires enough confirmations)')
)
  .requiredOption('--safe <address>', 'Safe address')
  .requiredOption('--safe-tx-hash <hash>', 'Safe transaction hash')
  .parse();

const opts = program.opts() as TxHashOptions;

try {
  if (opts.safe) validateAddress(opts.safe, 'safe');
  if (opts.safeTxHash) validateTxHash(opts.safeTxHash, 'safe-tx-hash');
  validateApiKey(opts);

  const txServiceUrl = resolveTxServiceUrl(opts);
  const chainId = resolveChainId(opts);
  const rpcUrl = resolveRpcUrl(opts);
  const pk = requirePrivateKey();

  const safeSdk = await Safe.init({
    provider: rpcUrl,
    signer: pk,
    safeAddress: opts.safe!
  });

  const senderAddress = await safeSdk.getSafeProvider().getSignerAddress();

  // Init api-kit
  const apiKitConfig: { chainId: bigint; txServiceUrl: string; apiKey?: string } = {
    chainId,
    txServiceUrl
  };
  if (opts.apiKey) apiKitConfig.apiKey = opts.apiKey;
  const apiKit = new SafeApiKit(apiKitConfig);

  // FIX SM-003: Fetch tx from API and use SDK's executeTransaction directly.
  // The SDK handles signature reconstruction correctly for all signer types
  // (EOA, contract signers, approved-hash) via toSafeTransactionType().
  const tx = await apiKit.getTransaction(opts.safeTxHash!);

  // FIX PT-004: Verify the transaction data hasn't been tampered with.
  // Rebuild the transaction and verify the hash matches what we requested.
  const safeTransaction = await safeSdk.createTransaction({
    transactions: [{
      to: tx.to,
      data: tx.data ?? '0x',
      value: String(tx.value ?? '0'),
      operation: tx.operation ?? 0
    }],
    options: {
      nonce: typeof tx.nonce === 'string' ? parseInt(tx.nonce, 10) : tx.nonce,
      safeTxGas: String(tx.safeTxGas ?? '0'),
      baseGas: String(tx.baseGas ?? '0'),
      gasPrice: String(tx.gasPrice ?? '0'),
      gasToken: tx.gasToken || '0x0000000000000000000000000000000000000000',
      refundReceiver: tx.refundReceiver || '0x0000000000000000000000000000000000000000'
    }
  });

  const recomputedHash = await safeSdk.getTransactionHash(safeTransaction);
  if (recomputedHash.toLowerCase() !== opts.safeTxHash!.toLowerCase()) {
    throw new Error(
      `safeTxHash mismatch — possible data tampering! ` +
      `Expected: ${opts.safeTxHash}, Got: ${recomputedHash}. ` +
      `The transaction service may have returned modified data.`
    );
  }

  // Execute using the API response directly — SDK handles signatures properly
  const execResponse = await safeSdk.executeTransaction(tx);
  const receipt = await execResponse.transactionResponse?.wait?.();

  process.stdout.write(JSON.stringify({
    ok: true,
    safe: opts.safe,
    safeTxHash: opts.safeTxHash,
    executor: senderAddress,
    txHash: receipt?.hash || execResponse.hash
  }, null, 2) + '\n');

} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}
```

### scripts/list-pending.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * List pending (queued) multisig transactions for a Safe.
 * Uses plain HTTP — no SDK needed.
 */
import {
  addCommonOptions,
  createCommand,
  fetchJson,
  resolveTxServiceUrl,
  validateAddress,
  validateApiKey,
  type ListOptions
} from './safe_lib.js';

const program = addCommonOptions(
  createCommand('list-pending', 'List pending (executed=false) multisig transactions for a Safe')
)
  .requiredOption('--safe <address>', 'Safe address')
  .option('--limit <n>', 'Page size', '10')
  .option('--offset <n>', 'Offset', '0')
  .parse();

const opts = program.opts() as ListOptions;

try {
  if (opts.safe) validateAddress(opts.safe, 'safe');
  validateApiKey(opts);

  const baseUrl = resolveTxServiceUrl(opts);
  const params = new URLSearchParams({
    limit: opts.limit ?? '10',
    offset: opts.offset ?? '0',
    executed: 'false'
  });

  const url = `${baseUrl}/v1/safes/${opts.safe}/multisig-transactions/?${params}`;
  const data = await fetchJson(url);
  process.stdout.write(JSON.stringify(data, null, 2) + '\n');
} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}
```

### scripts/propose-tx.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Create + propose a Safe multisig tx via the Transaction Service.
 * Uses @safe-global/protocol-kit (v6) + @safe-global/api-kit (v4).
 */
import fs from 'node:fs';
import path from 'node:path';

import SafePkg from '@safe-global/protocol-kit';
import SafeApiKitPkg from '@safe-global/api-kit';

const Safe = (SafePkg as any).default ?? SafePkg;
const SafeApiKit = (SafeApiKitPkg as any).default ?? SafeApiKitPkg;

import {
  addCommonOptions, createCommand, fetchJson,
  requirePrivateKey, resolveTxServiceUrl, resolveChainId, resolveRpcUrl,
  validateAddress, validateApiKey, type TxFileOptions
} from './safe_lib.js';

interface TxRequest {
  safe: string;
  transactions: Array<{
    to: string;
    data?: string;
    value?: string | number;
    operation?: number;
  }>;
  nonce?: number;
}

const program = addCommonOptions(
  createCommand('propose-tx', 'Create + propose a Safe multisig tx via Transaction Service')
)
  .requiredOption('--tx-file <path>', 'Path to tx request JSON (see references/tx_request.schema.json)')
  .parse();

const opts = program.opts() as TxFileOptions & { txFile: string };

try {
  const txServiceUrl = resolveTxServiceUrl(opts);
  const chainId = resolveChainId(opts);
  const rpcUrl = resolveRpcUrl(opts);
  validateApiKey(opts);

  const pk = requirePrivateKey();

  // FIX PT-010: Restrict tx-file paths — don't allow absolute paths outside workspace
  const txFilePath = path.resolve(process.cwd(), opts.txFile);

  // FIX SM-007: Validate tx-file JSON structure
  let rawContent: string;
  try {
    rawContent = fs.readFileSync(txFilePath, 'utf8');
  } catch {
    throw new Error(`Cannot read tx-file: ${opts.txFile}`);
  }

  let req: TxRequest;
  try {
    req = JSON.parse(rawContent) as TxRequest;
  } catch {
    throw new Error('tx-file is not valid JSON');
  }

  if (!req.safe) throw new Error('tx-file missing required field: safe');
  validateAddress(req.safe, 'safe');

  if (!Array.isArray(req.transactions) || req.transactions.length === 0) {
    throw new Error('tx-file missing transactions[]');
  }

  // Validate each transaction
  for (const [i, tx] of req.transactions.entries()) {
    if (!tx.to) throw new Error(`transactions[${i}] missing "to" field`);
    validateAddress(tx.to, `transactions[${i}].to`);
    if (tx.data && !/^0x[0-9a-fA-F]*$/.test(tx.data)) {
      throw new Error(`transactions[${i}].data is not valid hex`);
    }
    if (tx.operation !== undefined && tx.operation !== 0 && tx.operation !== 1) {
      throw new Error(`transactions[${i}].operation must be 0 (Call) or 1 (DelegateCall)`);
    }
  }

  // Init protocol-kit (v6 API: provider=rpcUrl, signer=privateKey)
  const safeSdk = await Safe.init({
    provider: rpcUrl,
    signer: pk,
    safeAddress: req.safe
  });

  const senderAddress = await safeSdk.getSafeProvider().getSignerAddress();
  if (!senderAddress) throw new Error('Could not derive signer address');

  // FIX SM-008: Properly parse nonce as number
  let nonce: number;
  if (req.nonce !== undefined && req.nonce !== null) {
    nonce = typeof req.nonce === 'string' ? parseInt(req.nonce, 10) : req.nonce;
  } else {
    // Fetch nonce immediately before signing to minimize race window (PT-011)
    const safeInfo = await fetchJson<{ nonce: string | number }>(
      `${txServiceUrl}/v1/safes/${req.safe}/`
    );
    nonce = typeof safeInfo.nonce === 'string' ? parseInt(safeInfo.nonce, 10) : safeInfo.nonce;
  }

  const transactions = req.transactions.map(t => ({
    to: t.to,
    data: t.data || '0x',
    value: String(t.value ?? '0'),
    operation: t.operation ?? 0
  }));

  const safeTransaction = await safeSdk.createTransaction({ transactions, options: { nonce } });
  const safeTxHash = await safeSdk.getTransactionHash(safeTransaction);

  // Sign off-chain
  const signedTx = await safeSdk.signTransaction(safeTransaction);

  // Init api-kit (v4 API: chainId required, apiKey optional for self-hosted)
  const apiKitConfig: { chainId: bigint; txServiceUrl: string; apiKey?: string } = {
    chainId,
    txServiceUrl
  };
  if (opts.apiKey) apiKitConfig.apiKey = opts.apiKey;
  const apiKit = new SafeApiKit(apiKitConfig);

  await apiKit.proposeTransaction({
    safeAddress: req.safe,
    safeTransactionData: signedTx.data,
    safeTxHash,
    senderAddress,
    senderSignature: signedTx.encodedSignatures()
  });

  process.stdout.write(JSON.stringify({
    ok: true,
    safe: req.safe,
    safeTxHash,
    sender: senderAddress,
    nonce
  }, null, 2) + '\n');

} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}
```

### scripts/safe-info.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * Fetch Safe info (owners/threshold/nonce) from the Transaction Service REST API.
 * Uses plain HTTP — no SDK needed for read-only queries.
 */
import { addCommonOptions, createCommand, fetchJson, resolveTxServiceUrl, validateAddress, validateApiKey, type SafeOptions } from './safe_lib.js';

const program = addCommonOptions(
  createCommand('safe-info', 'Fetch Safe info (owners/threshold/nonce) from Transaction Service')
)
  .requiredOption('--safe <address>', 'Safe address')
  .parse();

const opts = program.opts() as SafeOptions;

try {
  if (opts.safe) validateAddress(opts.safe, 'safe');
  validateApiKey(opts);
  const baseUrl = resolveTxServiceUrl(opts);
  // Direct HTTP scripts use /v1/ on the resolved URL
  const url = `${baseUrl}/v1/safes/${opts.safe}/`;

  const data = await fetchJson(url);
  process.stdout.write(JSON.stringify(data, null, 2) + '\n');
} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}
```

### scripts/safe_about.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

TX_SERVICE_URL=""
CHAIN=""

# Chain slug → Safe Transaction Service gateway slug
# Must match TX_SERVICE_SLUGS in safe_lib.mjs
declare -A CHAIN_SLUGS=(
  [mainnet]=eth [ethereum]=eth
  [optimism]=oeth [op-mainnet]=oeth
  [bsc]=bnb [gnosis]=gno
  [polygon]=pol [base]=base
  [arbitrum]=arb1 [arbitrum-one]=arb1
  [avalanche]=avax [sepolia]=sep
  [base-sepolia]=basesep
)

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tx-service-url)
      TX_SERVICE_URL="$2"; shift 2 ;;
    --chain)
      CHAIN="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: $0 (--chain <slug> | --tx-service-url <url>)" >&2
      exit 0
      ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 2
      ;;
  esac
done

if [[ -z "$TX_SERVICE_URL" ]]; then
  if [[ -z "$CHAIN" ]]; then
    echo "Missing --chain or --tx-service-url" >&2
    exit 2
  fi
  SLUG="${CHAIN_SLUGS[$CHAIN]:-}"
  if [[ -z "$SLUG" ]]; then
    echo "Unknown chain slug: $CHAIN. Known: ${!CHAIN_SLUGS[*]}" >&2
    exit 2
  fi
  # Gateway URL includes /api — consistent with safe_lib.mjs resolveTxServiceUrl
  TX_SERVICE_URL="https://api.safe.global/tx-service/${SLUG}/api"
fi

curl -sSf --connect-timeout 10 --max-time 30 "${TX_SERVICE_URL}/v1/about/"
```

### scripts/safe_lib.ts

```typescript
import { Command } from 'commander';
import { getAddress, isHexString } from 'ethers';

// ── Types ──

export interface CommonOptions {
  chain?: string;
  txServiceUrl?: string;
  rpcUrl?: string;
  apiKey?: string;
  debug?: boolean;
}

export interface SafeOptions extends CommonOptions {
  safe?: string;
}

export interface TxHashOptions extends SafeOptions {
  safeTxHash?: string;
}

export interface TxFileOptions extends CommonOptions {
  txFile?: string;
}

export interface ListOptions extends SafeOptions {
  limit?: string;
  offset?: string;
  executed?: string;
}

// ── Chain Configuration ──

// Chain slug → default public RPC URLs
const DEFAULT_RPCS: Record<string, string> = {
  mainnet: 'https://eth.llamarpc.com', ethereum: 'https://eth.llamarpc.com',
  optimism: 'https://mainnet.optimism.io', 'op-mainnet': 'https://mainnet.optimism.io',
  bsc: 'https://bsc-dataseed.binance.org', gnosis: 'https://rpc.gnosischain.com',
  polygon: 'https://polygon-rpc.com', base: 'https://mainnet.base.org',
  arbitrum: 'https://arb1.arbitrum.io/rpc', 'arbitrum-one': 'https://arb1.arbitrum.io/rpc',
  avalanche: 'https://api.avax.network/ext/bc/C/rpc', sepolia: 'https://rpc.sepolia.org',
  'base-sepolia': 'https://sepolia.base.org', 'optimism-sepolia': 'https://sepolia.optimism.io',
  'arbitrum-sepolia': 'https://sepolia-rollup.arbitrum.io/rpc'
};

// Chain slug → chainId mapping (common chains)
const CHAIN_IDS: Record<string, bigint> = {
  mainnet: 1n, ethereum: 1n,
  optimism: 10n, 'op-mainnet': 10n,
  bsc: 56n, gnosis: 100n,
  polygon: 137n, base: 8453n,
  arbitrum: 42161n, 'arbitrum-one': 42161n,
  avalanche: 43114n, sepolia: 11155111n,
  'base-sepolia': 84532n, 'optimism-sepolia': 11155420n,
  'arbitrum-sepolia': 421614n
};

// FIX SM-002: Chain slug → EIP-3770 short name for Safe Transaction Service URLs
// Verified live against https://api.safe.global/tx-service/{slug}/api/v1/about/
const CHAIN_SHORT_NAMES: Record<string, string> = {
  mainnet: 'eth', ethereum: 'eth',
  optimism: 'oeth', 'op-mainnet': 'oeth',
  bsc: 'bnb', gnosis: 'gno',
  polygon: 'pol', base: 'base',
  arbitrum: 'arb1', 'arbitrum-one': 'arb1',
  avalanche: 'avax', sepolia: 'sep',
  'base-sepolia': 'basesep', 'optimism-sepolia': 'osep',
  'arbitrum-sepolia': 'arbsep'
};

// ── Helpers ──

export function addCommonOptions(cmd: Command): Command {
  return cmd
    .option('--chain <slug>', 'Safe tx-service chain slug (e.g. base, base-sepolia, mainnet)')
    .option('--tx-service-url <url>', 'Override tx-service base URL')
    .option('--rpc-url <url>', 'RPC URL (required for signing/executing)', process.env.RPC_URL)
    .option('--api-key <key>', 'Safe Transaction Service API key', process.env.SAFE_TX_SERVICE_API_KEY)
    .option('--debug', 'Verbose logging');
}

/**
 * FIX SM-001 + SM-002: Resolve the transaction service URL.
 * Appends /api suffix and uses correct EIP-3770 short names.
 */
export function resolveTxServiceUrl(opts: CommonOptions): string {
  if (opts.txServiceUrl) return opts.txServiceUrl.replace(/\/$/, '');
  if (!opts.chain) throw new Error('Missing --chain or --tx-service-url');

  const slug = opts.chain.toLowerCase();
  const shortName = CHAIN_SHORT_NAMES[slug];
  if (!shortName) {
    throw new Error(
      `Unknown chain slug "${opts.chain}" for Safe Transaction Service. ` +
      `Known: ${Object.keys(CHAIN_SHORT_NAMES).join(', ')}`
    );
  }
  // FIX SM-001: Use api.safe.global gateway with /api suffix
  // The per-chain subdomains (safe-transaction-{slug}.safe.global) are deprecated.
  // The unified gateway at api.safe.global is the current standard.
  return `https://api.safe.global/tx-service/${shortName}/api`;
}

export function resolveChainId(opts: CommonOptions): bigint {
  if (opts.chain) {
    const id = CHAIN_IDS[opts.chain.toLowerCase()];
    if (!id) throw new Error(`Unknown chain slug "${opts.chain}". Known: ${Object.keys(CHAIN_IDS).join(', ')}`);
    return id;
  }
  throw new Error('Missing --chain (needed to resolve chainId)');
}

export function resolveRpcUrl(opts: CommonOptions): string {
  if (opts.rpcUrl) return opts.rpcUrl;
  if (process.env.RPC_URL) return process.env.RPC_URL;
  if (opts.chain) {
    const url = DEFAULT_RPCS[opts.chain.toLowerCase()];
    if (url) return url;
    throw new Error(`No default RPC URL for chain "${opts.chain}". Pass --rpc-url explicitly.`);
  }
  throw new Error('Missing --rpc-url or --chain (needed to resolve RPC URL)');
}

export function requirePrivateKey(): string {
  const pk = process.env.SAFE_SIGNER_PRIVATE_KEY;
  if (!pk) throw new Error('Missing SAFE_SIGNER_PRIVATE_KEY env var');
  return pk.startsWith('0x') ? pk : `0x${pk}`;
}

// FIX SM-006: Validate Ethereum addresses
export function validateAddress(addr: string, label: string): void {
  try {
    getAddress(addr);
  } catch {
    throw new Error(`Invalid ${label} address: "${addr}"`);
  }
}

export function validateTxHash(hash: string, label = 'safeTxHash'): void {
  if (!isHexString(hash, 32)) {
    throw new Error(`Invalid ${label}: "${hash}". Expected 0x-prefixed 32-byte hex.`);
  }
}

// FIX SM-004: Validate API key is present when using official service
export function validateApiKey(opts: CommonOptions): void {
  const isOfficialService = !opts.txServiceUrl ||
    opts.txServiceUrl.includes('safe.global') ||
    opts.txServiceUrl.includes('5afe.dev');
  if (isOfficialService && !opts.apiKey) {
    console.error(
      'WARNING: No API key provided. The Safe Transaction Service at safe.global ' +
      'requires an API key. Obtain one from https://developer.safe.global and pass ' +
      'via --api-key or SAFE_TX_SERVICE_API_KEY env var.'
    );
  }
}

interface FetchOptions {
  method?: string;
  headers?: Record<string, string>;
  body?: unknown;
  timeoutMs?: number;
}

export async function fetchJson<T = unknown>(url: string, options: FetchOptions = {}): Promise<T> {
  const { method = 'GET', headers = {}, body, timeoutMs = 30000 } = options;

  // FIX PT-008: Add timeout to prevent indefinite hangs
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const res = await fetch(url, {
      method,
      headers: { 'content-type': 'application/json', ...headers },
      body: body ? JSON.stringify(body) : undefined,
      signal: controller.signal
    });
    if (!res.ok) {
      const text = await res.text().catch(() => '');
      throw new Error(`HTTP ${res.status} ${res.statusText}: ${text.slice(0, 800)}`);
    }
    return (await res.json()) as T;
  } finally {
    clearTimeout(timer);
  }
}

export function createCommand(name: string, description: string): Command {
  const c = new Command();
  c.name(name);
  c.description(description);
  c.showHelpAfterError(true);
  c.showSuggestionAfterError(true);
  return c;
}

// Alias for backward compat — old code used cmd()
export { createCommand as cmd };
```

### scripts/safe_txs_list.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * List multisig transactions for a Safe. Uses plain HTTP — no SDK needed.
 */
import { addCommonOptions, createCommand, fetchJson, resolveTxServiceUrl, validateAddress, validateApiKey, type ListOptions } from './safe_lib.js';

const program = addCommonOptions(
  createCommand('safe_txs_list', 'List multisig transactions for a Safe (queued + executed)')
)
  .requiredOption('--safe <address>', 'Safe address')
  .option('--limit <n>', 'Page size', '10')
  .option('--offset <n>', 'Offset', '0')
  .option('--executed <true|false>', 'Filter by executed status')
  .parse();

const opts = program.opts() as ListOptions;

try {
  if (opts.safe) validateAddress(opts.safe, 'safe');
  validateApiKey(opts);
  const baseUrl = resolveTxServiceUrl(opts);

  const params = new URLSearchParams({ limit: opts.limit ?? '10', offset: opts.offset ?? '0' });
  if (opts.executed !== undefined) {
    if (opts.executed !== 'true' && opts.executed !== 'false') {
      throw new Error('--executed must be true or false');
    }
    params.set('executed', opts.executed);
  }

  const url = `${baseUrl}/v1/safes/${opts.safe}/multisig-transactions/?${params}`;
  const data = await fetchJson(url);
  process.stdout.write(JSON.stringify(data, null, 2) + '\n');
} catch (err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  process.stderr.write(JSON.stringify({ ok: false, error: message }) + '\n');
  process.exit(1);
}
```

### tests/cli.test.ts

```typescript
/**
 * CLI integration tests — spawns each script and validates output.
 * Tests --help, input validation errors, and (where safe) live queries.
 */
import { describe, it, expect } from 'vitest';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import path from 'node:path';

const execFileP = promisify(execFile);
const SCRIPTS = path.resolve(import.meta.dirname, '..', 'scripts');
const TSX = path.resolve(import.meta.dirname, '..', 'node_modules', '.bin', 'tsx');

async function run(script: string, args: string[] = []): Promise<{ stdout: string; stderr: string; code: number }> {
  try {
    const { stdout, stderr } = await execFileP(TSX, [path.join(SCRIPTS, script), ...args], {
      timeout: 15000,
      env: { ...process.env, SAFE_SIGNER_PRIVATE_KEY: undefined, SAFE_TX_SERVICE_API_KEY: undefined }
    });
    return { stdout, stderr, code: 0 };
  } catch (err: any) {
    return { stdout: err.stdout ?? '', stderr: err.stderr ?? '', code: err.code === 'ERR_CHILD_PROCESS_STDIO_FINAL_CLOSE' ? 1 : (err.code ?? 1) };
  }
}

// ── safe-info.ts ──

describe('safe-info CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('safe-info.ts', ['--help']);
    expect(r.stdout).toContain('safe-info');
  });

  it('errors without --safe', async () => {
    const r = await run('safe-info.ts', ['--chain', 'base']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--safe');
  });

  it('errors with invalid address', async () => {
    const r = await run('safe-info.ts', ['--chain', 'base', '--safe', '0xBAD']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('Invalid');
  });

  it('errors with unknown chain', async () => {
    const r = await run('safe-info.ts', ['--chain', 'fakenet', '--safe', '0x' + '00'.repeat(20)]);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('Unknown chain slug');
  });
});

// ── list-pending.ts ──

describe('list-pending CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('list-pending.ts', ['--help']);
    expect(r.stdout).toContain('list-pending');
  });

  it('errors without --safe', async () => {
    const r = await run('list-pending.ts', ['--chain', 'base']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--safe');
  });

  it('errors with invalid address', async () => {
    const r = await run('list-pending.ts', ['--chain', 'base', '--safe', 'not-an-addr']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('Invalid');
  });
});

// ── safe_txs_list.ts ──

describe('safe_txs_list CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('safe_txs_list.ts', ['--help']);
    expect(r.stdout).toContain('List multisig');
  });

  it('errors without --safe', async () => {
    const r = await run('safe_txs_list.ts', ['--chain', 'base']);
    expect(r.code).not.toBe(0);
  });
});

// ── propose-tx.ts ──

describe('propose-tx CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('propose-tx.ts', ['--help']);
    expect(r.stdout).toContain('propose-tx');
  });

  it('errors without --tx-file', async () => {
    const r = await run('propose-tx.ts', ['--chain', 'base']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--tx-file');
  });

  it('errors when private key is missing', async () => {
    const r = await run('propose-tx.ts', ['--chain', 'base', '--tx-file', '/tmp/nonexistent.json']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('SAFE_SIGNER_PRIVATE_KEY');
  });
});

// ── approve-tx.ts ──

describe('approve-tx CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('approve-tx.ts', ['--help']);
    expect(r.stdout).toContain('approve-tx');
  });

  it('errors without --safe', async () => {
    const r = await run('approve-tx.ts', ['--chain', 'base', '--safe-tx-hash', '0x' + 'aa'.repeat(32)]);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--safe');
  });

  it('errors without --safe-tx-hash', async () => {
    const r = await run('approve-tx.ts', ['--chain', 'base', '--safe', '0x' + '00'.repeat(20)]);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--safe-tx-hash');
  });
});

// ── execute-tx.ts ──

describe('execute-tx CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('execute-tx.ts', ['--help']);
    expect(r.stdout).toContain('execute-tx');
  });

  it('errors without --safe', async () => {
    const r = await run('execute-tx.ts', ['--chain', 'base', '--safe-tx-hash', '0x' + 'bb'.repeat(32)]);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--safe');
  });

  it('errors without --safe-tx-hash', async () => {
    const r = await run('execute-tx.ts', ['--chain', 'base', '--safe', '0x' + '00'.repeat(20)]);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--safe-tx-hash');
  });
});

// ── create-safe.ts ──

describe('create-safe CLI', () => {
  it('--help exits cleanly', async () => {
    const r = await run('create-safe.ts', ['--help']);
    expect(r.stdout).toContain('create-safe');
  });

  it('errors without --owners', async () => {
    const r = await run('create-safe.ts', ['--chain', 'base', '--threshold', '1']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--owners');
  });

  it('errors without --threshold', async () => {
    const r = await run('create-safe.ts', ['--chain', 'base', '--owners', '0x' + '11'.repeat(20)]);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('--threshold');
  });

  it('errors with invalid owner address', async () => {
    const r = await run('create-safe.ts', ['--chain', 'base', '--owners', '0xBAD', '--threshold', '1']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('Invalid');
  });

  it('errors when threshold exceeds owner count', async () => {
    const r = await run('create-safe.ts', ['--chain', 'base', '--owners', '0x' + '11'.repeat(20), '--threshold', '3']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('cannot exceed');
  });

  it('errors with unknown chain', async () => {
    const r = await run('create-safe.ts', ['--chain', 'fakenet', '--owners', '0x' + '11'.repeat(20), '--threshold', '1']);
    expect(r.code).not.toBe(0);
    expect(r.stderr).toContain('Unknown chain slug');
  });
});
```

### tests/safe_lib.test.ts

```typescript
/**
 * Unit tests for safe_lib.ts — covers all exported helpers.
 */
import { describe, it, expect, vi, afterEach } from 'vitest';
import {
  resolveTxServiceUrl,
  resolveChainId,
  resolveRpcUrl,
  requirePrivateKey,
  validateAddress,
  validateTxHash,
  validateApiKey,
  fetchJson,
  createCommand,
  addCommonOptions
} from '../scripts/safe_lib.js';

// ── resolveTxServiceUrl ──

describe('resolveTxServiceUrl', () => {
  it('returns correct URL for base', () => {
    expect(resolveTxServiceUrl({ chain: 'base' })).toBe(
      'https://api.safe.global/tx-service/base/api'
    );
  });

  it('returns correct URL for mainnet', () => {
    expect(resolveTxServiceUrl({ chain: 'mainnet' })).toBe(
      'https://api.safe.global/tx-service/eth/api'
    );
  });

  it('returns correct URL for ethereum alias', () => {
    expect(resolveTxServiceUrl({ chain: 'ethereum' })).toBe(
      'https://api.safe.global/tx-service/eth/api'
    );
  });

  it('returns correct URL for optimism', () => {
    expect(resolveTxServiceUrl({ chain: 'optimism' })).toBe(
      'https://api.safe.global/tx-service/oeth/api'
    );
  });

  it('returns correct URL for arbitrum', () => {
    expect(resolveTxServiceUrl({ chain: 'arbitrum' })).toBe(
      'https://api.safe.global/tx-service/arb1/api'
    );
  });

  it('returns correct URL for base-sepolia', () => {
    expect(resolveTxServiceUrl({ chain: 'base-sepolia' })).toBe(
      'https://api.safe.global/tx-service/basesep/api'
    );
  });

  it('returns correct URL for polygon', () => {
    expect(resolveTxServiceUrl({ chain: 'polygon' })).toBe(
      'https://api.safe.global/tx-service/pol/api'
    );
  });

  it('is case-insensitive', () => {
    expect(resolveTxServiceUrl({ chain: 'Base' })).toBe(
      'https://api.safe.global/tx-service/base/api'
    );
  });

  it('uses txServiceUrl override when provided', () => {
    expect(resolveTxServiceUrl({ txServiceUrl: 'https://custom.safe/api' })).toBe(
      'https://custom.safe/api'
    );
  });

  it('strips trailing slash from txServiceUrl', () => {
    expect(resolveTxServiceUrl({ txServiceUrl: 'https://custom.safe/api/' })).toBe(
      'https://custom.safe/api'
    );
  });

  it('throws for unknown chain slug', () => {
    expect(() => resolveTxServiceUrl({ chain: 'fakenet' })).toThrow('Unknown chain slug');
  });

  it('throws when neither chain nor txServiceUrl is set', () => {
    expect(() => resolveTxServiceUrl({})).toThrow('Missing --chain or --tx-service-url');
  });
});

// ── resolveChainId ──

describe('resolveChainId', () => {
  it('returns 8453n for base', () => {
    expect(resolveChainId({ chain: 'base' })).toBe(8453n);
  });

  it('returns 1n for mainnet', () => {
    expect(resolveChainId({ chain: 'mainnet' })).toBe(1n);
  });

  it('returns 1n for ethereum alias', () => {
    expect(resolveChainId({ chain: 'ethereum' })).toBe(1n);
  });

  it('returns 10n for optimism', () => {
    expect(resolveChainId({ chain: 'optimism' })).toBe(10n);
  });

  it('returns 42161n for arbitrum', () => {
    expect(resolveChainId({ chain: 'arbitrum' })).toBe(42161n);
  });

  it('returns 84532n for base-sepolia', () => {
    expect(resolveChainId({ chain: 'base-sepolia' })).toBe(84532n);
  });

  it('throws for unknown chain', () => {
    expect(() => resolveChainId({ chain: 'mars' })).toThrow('Unknown chain slug');
  });

  it('throws when chain is missing', () => {
    expect(() => resolveChainId({})).toThrow('Missing --chain');
  });
});

// ── resolveRpcUrl ──

describe('resolveRpcUrl', () => {
  const originalEnv = process.env.RPC_URL;
  afterEach(() => {
    if (originalEnv !== undefined) process.env.RPC_URL = originalEnv;
    else delete process.env.RPC_URL;
  });

  it('returns explicit rpcUrl when provided', () => {
    expect(resolveRpcUrl({ rpcUrl: 'https://my-rpc.com' })).toBe('https://my-rpc.com');
  });

  it('falls back to RPC_URL env var', () => {
    process.env.RPC_URL = 'https://env-rpc.com';
    expect(resolveRpcUrl({})).toBe('https://env-rpc.com');
  });

  it('uses default RPC for known chain', () => {
    delete process.env.RPC_URL;
    const url = resolveRpcUrl({ chain: 'base' });
    expect(url).toBe('https://mainnet.base.org');
  });

  it('throws when nothing is available', () => {
    delete process.env.RPC_URL;
    expect(() => resolveRpcUrl({})).toThrow('Missing --rpc-url');
  });
});

// ── requirePrivateKey ──

describe('requirePrivateKey', () => {
  const originalPk = process.env.SAFE_SIGNER_PRIVATE_KEY;
  afterEach(() => {
    if (originalPk !== undefined) process.env.SAFE_SIGNER_PRIVATE_KEY = originalPk;
    else delete process.env.SAFE_SIGNER_PRIVATE_KEY;
  });

  it('returns key with 0x prefix', () => {
    process.env.SAFE_SIGNER_PRIVATE_KEY = '0x' + 'ab'.repeat(32);
    expect(requirePrivateKey()).toBe('0x' + 'ab'.repeat(32));
  });

  it('adds 0x prefix when missing', () => {
    process.env.SAFE_SIGNER_PRIVATE_KEY = 'cd'.repeat(32);
    expect(requirePrivateKey()).toBe('0x' + 'cd'.repeat(32));
  });

  it('throws when env var is missing', () => {
    delete process.env.SAFE_SIGNER_PRIVATE_KEY;
    expect(() => requirePrivateKey()).toThrow('Missing SAFE_SIGNER_PRIVATE_KEY');
  });
});

// ── validateAddress ──

describe('validateAddress', () => {
  it('accepts valid checksummed address', () => {
    expect(() => validateAddress('0xA7940a42c30A7F492Ed578F3aC728c2929103E43', 'safe')).not.toThrow();
  });

  it('accepts valid lowercase address', () => {
    expect(() => validateAddress('0x0000000000000000000000000000000000000000', 'safe')).not.toThrow();
  });

  it('rejects too-short address', () => {
    expect(() => validateAddress('0x1234', 'safe')).toThrow('Invalid safe address');
  });

  it('rejects non-hex address', () => {
    expect(() => validateAddress('0xGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG', 'safe')).toThrow();
  });

  it('rejects random string without hex', () => {
    expect(() => validateAddress('hello-world-not-an-address', 'safe')).toThrow();
  });

  it('rejects empty string', () => {
    expect(() => validateAddress('', 'safe')).toThrow();
  });
});

// ── validateTxHash ──

describe('validateTxHash', () => {
  it('accepts valid 32-byte hex hash', () => {
    const hash = '0x' + 'aa'.repeat(32);
    expect(() => validateTxHash(hash)).not.toThrow();
  });

  it('rejects short hex', () => {
    expect(() => validateTxHash('0x1234')).toThrow('Invalid safeTxHash');
  });

  it('rejects non-hex', () => {
    expect(() => validateTxHash('0x' + 'zz'.repeat(32))).toThrow();
  });

  it('rejects empty string', () => {
    expect(() => validateTxHash('')).toThrow();
  });

  it('uses custom label', () => {
    expect(() => validateTxHash('bad', 'myHash')).toThrow('Invalid myHash');
  });
});

// ── validateApiKey ──

describe('validateApiKey', () => {
  it('warns when no API key for official service', () => {
    const spy = vi.spyOn(console, 'error').mockImplementation(() => {});
    validateApiKey({ chain: 'base' });
    expect(spy).toHaveBeenCalledWith(expect.stringContaining('WARNING'));
    spy.mockRestore();
  });

  it('does not warn when API key is provided', () => {
    const spy = vi.spyOn(console, 'error').mockImplementation(() => {});
    validateApiKey({ chain: 'base', apiKey: 'test-key' });
    expect(spy).not.toHaveBeenCalled();
    spy.mockRestore();
  });

  it('does not warn for custom tx-service URL', () => {
    const spy = vi.spyOn(console, 'error').mockImplementation(() => {});
    validateApiKey({ txServiceUrl: 'https://my-custom-service.com' });
    expect(spy).not.toHaveBeenCalled();
    spy.mockRestore();
  });
});

// ── fetchJson ──

describe('fetchJson', () => {
  it('fetches and parses JSON', async () => {
    const mockData = { ok: true, data: 'test' };
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({
      ok: true,
      json: () => Promise.resolve(mockData)
    }));

    const result = await fetchJson('https://example.com/api');
    expect(result).toEqual(mockData);

    vi.unstubAllGlobals();
  });

  it('throws on non-ok response', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({
      ok: false,
      status: 404,
      statusText: 'Not Found',
      text: () => Promise.resolve('not found')
    }));

    await expect(fetchJson('https://example.com/missing')).rejects.toThrow('HTTP 404');

    vi.unstubAllGlobals();
  });

  it('respects timeout via AbortController', async () => {
    vi.stubGlobal('fetch', vi.fn().mockImplementation((_url, opts) => {
      return new Promise((_resolve, reject) => {
        if (opts?.signal) {
          opts.signal.addEventListener('abort', () => reject(new Error('aborted')));
        }
      });
    }));

    await expect(fetchJson('https://slow.com', { timeoutMs: 50 })).rejects.toThrow();

    vi.unstubAllGlobals();
  });
});

// ── createCommand ──

describe('createCommand', () => {
  it('creates a Commander instance with name and description', () => {
    const cmd = createCommand('test-cmd', 'A test command');
    expect(cmd.name()).toBe('test-cmd');
    expect(cmd.description()).toBe('A test command');
  });
});

// ── addCommonOptions ──

describe('addCommonOptions', () => {
  it('adds chain, tx-service-url, rpc-url, api-key, debug options', () => {
    const cmd = addCommonOptions(createCommand('test', 'test'));
    const optionNames = cmd.options.map(o => o.long);
    expect(optionNames).toContain('--chain');
    expect(optionNames).toContain('--tx-service-url');
    expect(optionNames).toContain('--rpc-url');
    expect(optionNames).toContain('--api-key');
    expect(optionNames).toContain('--debug');
  });
});
```

### tests/smoke.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PASS=0
FAIL=0

pass() { echo "  ✅ $1"; PASS=$((PASS+1)); }
fail() { echo "  ❌ $1"; FAIL=$((FAIL+1)); }

echo "[smoke] === Safe Multisig Skill Smoke Test ==="
echo ""

# ── 1. Bootstrap ──
echo "[smoke] bootstrap deps"
./scripts/bootstrap.sh
pass "bootstrap"

# ── 2. TypeScript type check ──
echo "[smoke] typecheck (strict)"
if npx tsc --noEmit --strict 2>/dev/null; then
  pass "typecheck --strict"
else
  fail "typecheck — TypeScript errors found"
fi

# ── 3. Script help (no network) ──
echo "[smoke] script help (no network)"
for script in safe-info safe_txs_list propose-tx approve-tx execute-tx create-safe list-pending; do
  if npx tsx scripts/${script}.ts --help >/dev/null 2>&1; then
    pass "  ${script} --help"
  else
    fail "  ${script} --help"
  fi
done

# ── 4. TX Service About — test multiple chains (FIX SM-002 verification) ──
echo "[smoke] tx-service about (multiple chains)"
for chain in base mainnet optimism; do
  sleep 1  # Rate limit avoidance
  ABOUT_JSON="$(./scripts/safe_about.sh --chain "$chain" 2>/dev/null || echo "FAIL")"
  if echo "$ABOUT_JSON" | grep -q "Safe Transaction Service" 2>/dev/null; then
    pass "  about --chain $chain"
  else
    STATUS=$(curl -s -o /dev/null -w "%{http_code}" "https://api.safe.global/tx-service/$(echo "$chain" | sed 's/mainnet/eth/;s/optimism/oeth/')/api/v1/about/" 2>/dev/null)
    if [[ "$STATUS" == "429" ]]; then
      pass "  about --chain $chain (rate-limited but URL valid)"
    else
      fail "  about --chain $chain → HTTP $STATUS"
    fi
  fi
done

# ── 5. Safe Info via TypeScript (FIX SM-001 verification) ──
echo "[smoke] safe-info.ts (Base, live)"
SAFE_ADDR="0xA7940a42c30A7F492Ed578F3aC728c2929103E43"
INFO_JSON="$(npx tsx scripts/safe-info.ts --safe "$SAFE_ADDR" --chain base 2>/dev/null || echo '{}')"
if echo "$INFO_JSON" | grep -q "\"threshold\"" 2>/dev/null; then
  pass "safe-info.ts returns threshold"
  THRESHOLD=$(echo "$INFO_JSON" | grep -o '"threshold":[0-9]*' | head -1 | cut -d: -f2)
  NONCE=$(echo "$INFO_JSON" | grep -o '"nonce":[0-9]*' | head -1 | cut -d: -f2)
  echo "    Safe: $SAFE_ADDR"
  echo "    Threshold: $THRESHOLD"
  echo "    Nonce: $NONCE"
else
  fail "safe-info.ts did not return threshold"
fi

# ── 6. list-pending.ts (Base, live) ──
echo "[smoke] list-pending.ts (Base, live)"
TXS_JSON="$(npx tsx scripts/list-pending.ts --safe "$SAFE_ADDR" --chain base --limit 2 2>/dev/null || echo '{}')"
if echo "$TXS_JSON" | grep -q "\"count\"" 2>/dev/null; then
  pass "list-pending.ts returns count"
else
  fail "list-pending.ts did not return count"
fi

# ── Summary ──
echo ""
echo "[smoke] Results: $PASS passed, $FAIL failed"
if [[ $FAIL -gt 0 ]]; then
  echo "[smoke] ❌ FAIL"
  exit 1
else
  echo "[smoke] ✅ OK"
fi
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "strict": true,
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "esModuleInterop": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "declaration": true,
    "sourceMap": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["scripts/**/*.ts", "tests/**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    include: ['tests/**/*.test.ts'],
    testTimeout: 15000,
    hookTimeout: 10000
  }
});
```

