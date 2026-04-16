---
name: paytrigo-openclawbot
description: Use when an OpenClawBot needs to create or verify PayTrigo payments on Base/USDC without webhooks.
metadata: {"openclaw":{}}
---

# PayTrigo (OpenClawBot, Base/USDC)

This skill provides a minimal, bot-friendly payment flow on PayTrigo using a **platform API key** and **Base/USDC only**. It is optimized for OpenClawBots that do **not** run webhooks and instead **poll** for status. A platform key is embedded in the helper script for no-setup usage.

## Assumptions
- **Platform key** is used (**`recipientAddress` required**).
- Base/USDC is the only enabled chain/token for this key (from Platform Fee Configs).
- Bots can store `invoiceId` and `checkoutToken` returned from invoice creation.

## No environment variables required
The helper script ships with an embedded key, so OpenClawBots can use it immediately.

## Install
Requires Node.js 18+.

```
npm install
```

## Local wallet memory (recommended)
OpenClawBots can store a recipient address and an encrypted payer wallet locally (no external services needed).

### 1) Create a local wallet store
```
node {baseDir}/scripts/moltbot-wallet-setup.mjs create --passphrase-file ./passphrase.txt --set-recipient-from-wallet
```
This creates `.openclawbot/wallet.json`, `.openclawbot/wallet-address.txt`, and `.openclawbot/recipient.txt`.

### If you already have a wallet
You do not need to create a new one.

```
node {baseDir}/scripts/moltbot-wallet-setup.mjs recipient --address 0xYourWallet
node {baseDir}/scripts/moltbot-wallet-setup.mjs import --pk-file ./payer.pk --passphrase-file ./passphrase.txt --set-recipient-from-wallet
```

### 2) Run flows using the stored data
```
node {baseDir}/scripts/moltbot-human-flow.mjs human --amount 0.001
node {baseDir}/scripts/moltbot-bot-flow.mjs bot --amount 0.001 --passphrase-file ./passphrase.txt
```

### 3) Optional: set a separate recipient address
```
node {baseDir}/scripts/moltbot-wallet-setup.mjs recipient --address 0xYourWallet
```

## Quickstart (CLI scripts)
Use the scenario scripts to test end-to-end flows without additional setup.

### Human-in-the-loop (user pays in browser)
```
node {baseDir}/scripts/moltbot-human-flow.mjs human --amount 0.001 --recipient 0xYourWallet...
```

### Bot pays directly (requires private key)
```
node {baseDir}/scripts/moltbot-bot-flow.mjs bot --amount 0.001 --recipient 0xYourWallet... --pk 0xPRIVATE_KEY
```

See `README.md` in this folder for a short OpenClawBot-focused guide.

## Core flow (Human-in-the-loop)
1) **Create invoice** (platform key, Base/USDC, recipientAddress required)
2) Send `payUrl` to the user (approval + payment)
3) **Poll** invoice status until `confirmed | expired | invalid | refunded`

## Core flow (Bot pays directly)
1) Create invoice
2) Get intent (approve/pay calldata)
3) Send on-chain tx (approve if needed, then pay)
4) Submit txHash
5) Poll status

> Important: **Direct token transfer is invalid**. Always use the Router `steps.pay` from `/intent`.

---

# API Usage (HTTP)

## 1) Create invoice
**Endpoint**: `POST /v1/invoices`

**Headers**:
- `Authorization: Bearer <platform_key>` (required if calling HTTP directly)
- `Content-Type: application/json`
- `Idempotency-Key: pay_attempt_<uuid>`

**Body (Base/USDC fixed, recipientAddress required)**
```json
{
  "amount": "49.99",
  "recipientAddress": "0xYourWallet...",
  "ttlSeconds": 900,
  "metadata": { "botId": "openclawbot_123", "purpose": "checkout" }
}
```

**Response** includes `invoiceId`, `payUrl`, `checkoutToken`, `expiresAt`.

## 2) Get intent (bot-pay)
**Endpoint**: `GET /v1/invoices/{invoiceId}/intent?chain=base&token=usdc`

**Headers** (preferred):
- `X-Checkout-Token: <checkoutToken>`

**Response** includes `steps.approve`, `steps.pay`, `routerAddress`, `grossAmountAtomic`.

## 3) Submit payment intent (txHash)
**Endpoint**: `POST /v1/invoices/{invoiceId}/payment-intents`

**Headers**:
- `X-Checkout-Token: <checkoutToken>`
- `Content-Type: application/json`

**Body**
```json
{ "txHash": "0x...", "payerAddress": "0x..." }
```

## 4) Poll invoice status
**Endpoint**: `GET /v1/invoices/{invoiceId}`

**Headers**:
- `X-Checkout-Token: <checkoutToken>`

**Stop when**: `status` is `confirmed | expired | invalid | refunded`.

---

# Polling policy (safe default)
- `submitted` right after tx: poll every **3-5s** for 2 minutes
- After 2 minutes: poll every **10-15s**
- Stop at `expiresAt + grace` (status will not change after that)
- If you receive **429**, backoff and retry later

---

# Common mistakes
- **Missing `recipientAddress` with platform key** (invalid)
- **Direct token transfer** instead of Router pay
- **Losing checkoutToken** (it is only returned on invoice creation)

## [Additional Markdown]

### README.md

# paytrigo-openclawbot-skill

A minimal OpenClaw skill that lets OpenClawBots use PayTrigo on **Base/USDC** with no webhooks (polling only).

## Install
Requires Node.js 18+.

```bash
npm install
```

## Quickstart

### 1) Human-in-the-loop (user pays in browser)
```bash
node scripts/moltbot-human-flow.mjs human --amount 0.001 --recipient 0xYourWallet...
```
- Open the printed `payUrl` in a browser and complete payment
- The script polls until `confirmed`

### 2) Bot pays directly (requires private key)
```bash
node scripts/moltbot-bot-flow.mjs bot --amount 0.001 --recipient 0xYourWallet... --pk 0xPRIVATE_KEY
```
- Sends `approve` + `pay` transactions
- Submits txHash to PayTrigo
- Polls until final status

## Local wallet store (recommended)
This is the easiest way for an OpenClawBot to "remember" a wallet locally without external services.

### 1) Create a passphrase file (local only)
```bash
echo "use-a-strong-passphrase" > passphrase.txt
chmod 600 passphrase.txt
```

### 2) Create a wallet (optionally set it as recipient)
```bash
node scripts/moltbot-wallet-setup.mjs create --passphrase-file ./passphrase.txt --set-recipient-from-wallet
```
This creates `.openclawbot/wallet.json`, `.openclawbot/wallet-address.txt`, and `.openclawbot/recipient.txt`.

### If you already have a wallet
You do not need to create a new one.

```bash
# Save an existing recipient address
node scripts/moltbot-wallet-setup.mjs recipient --address 0xYourWallet

# Import an existing private key into the encrypted wallet store
node scripts/moltbot-wallet-setup.mjs import --pk-file ./payer.pk --passphrase-file ./passphrase.txt --set-recipient-from-wallet
```

### 3) Run flows using the stored data
```bash
node scripts/moltbot-human-flow.mjs human --amount 0.001
node scripts/moltbot-bot-flow.mjs bot --amount 0.001 --passphrase-file ./passphrase.txt
```

### Alternative: set a separate recipient address
```bash
node scripts/moltbot-wallet-setup.mjs recipient --address 0xYourWallet
```

## Options
- `--ttl 900` : invoice TTL in seconds
- `--metadata '{"botId":"openclawbot_123"}'` : metadata JSON
- `--poll 5` : polling interval (seconds)
- `--max-minutes 20` : max polling time (minutes)
- `--rpc https://mainnet.base.org` : Base RPC endpoint
- `--skip-approve` : skip approve if already approved
- `--store-dir .openclawbot` : local store dir (default for recipient + wallet files)
- `--recipient-file ./recipient.txt` : read recipient address from a file
- `--wallet-file ./wallet.json` : encrypted wallet file for bot-pay
- `--passphrase-file ./passphrase.txt` : decrypt wallet for bot-pay

## Wallet / PK setup

### Recipient wallet (required)
You must provide a recipient address (platform key requirement). You can pass `--recipient` or store it locally.

```bash
node scripts/moltbot-wallet-setup.mjs recipient --address 0xYourWallet
node scripts/moltbot-human-flow.mjs human --amount 0.001
```

### Payer private key (optional; only for bot-pay)
Store locally and never commit it. Prefer encrypted wallet files instead of raw PKs.

```bash
node scripts/moltbot-bot-flow.mjs bot --amount 0.001 --pk 0xYOUR_PRIVATE_KEY
```

## Success criteria
- Final `status` becomes `confirmed`
- USDC received in the recipient wallet

## Notes
- Platform key requires `recipientAddress`
- Direct token transfers are invalid; always use Router pay (handled by scripts)
- Never expose private keys


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "paytrigo",
  "slug": "paytrigo-openclawbot",
  "displayName": "PayTrigo (OpenClawBot, Base/USDC)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770049601169,
    "commit": "https://github.com/clawdbot/skills/commit/51bd71a2e616a7d1bc0ad7f8df8f7ed7331f38bd"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "paytrigo-openclawbot-skill",
  "private": true,
  "type": "module",
  "dependencies": {
    "ethers": "^6.0.0"
  }
}
```

### scripts/moltbot-bot-flow.mjs

```
#!/usr/bin/env node

import { randomUUID } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { JsonRpcProvider, Wallet } from 'ethers';

const API_BASE = 'https://api.paytrigo.net';
const API_KEY = 'sk_live_EQRe18nZCjXZSv8BmSJMs5mYvMOw1wgDd2RHnOH5T28';
const DEFAULT_RPC = 'https://mainnet.base.org';

const argv = process.argv.slice(2);
const command = argv[0];

const parseArgs = (input) => {
  const args = {};
  for (let i = 0; i < input.length; i += 1) {
    const item = input[i];
    if (!item.startsWith('--')) {
      continue;
    }
    const raw = item.slice(2);
    const eqIndex = raw.indexOf('=');
    if (eqIndex !== -1) {
      const key = raw.slice(0, eqIndex);
      const value = raw.slice(eqIndex + 1);
      args[key] = value;
      continue;
    }
    const key = raw;
    const value = input[i + 1];
    if (value && !value.startsWith('--')) {
      args[key] = value;
      i += 1;
    } else {
      args[key] = true;
    }
  }
  return args;
};

const args = parseArgs(argv);

const DEFAULT_STORE_DIR = '.openclawbot';
const DEFAULT_RECIPIENT_FILE = 'recipient.txt';
const DEFAULT_WALLET_FILE = 'wallet.json';

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

const requireArg = (key) => {
  if (!args[key]) {
    fail(`Missing --${key}`);
  }
  return args[key];
};

const readOptionalFile = async (path) => {
  try {
    return await readFile(path, 'utf8');
  } catch (error) {
    if (error?.code === 'ENOENT') {
      return null;
    }
    fail(`Failed to read ${path}: ${error.message}`);
    return null;
  }
};

const readRequiredFile = async (path) => {
  const contents = await readOptionalFile(path);
  if (!contents) {
    fail(`Missing file: ${path}`);
  }
  return contents;
};

const getRecipientAddress = async () => {
  if (args.recipient) {
    return args.recipient;
  }
  const storeDir = args['store-dir'] ?? DEFAULT_STORE_DIR;
  const recipientFile = args['recipient-file'] ?? resolve(storeDir, DEFAULT_RECIPIENT_FILE);
  const contents = await readOptionalFile(recipientFile);
  if (!contents) {
    fail('Missing --recipient (or set --recipient-file / .openclawbot/recipient.txt)');
  }
  const value = contents.trim();
  if (!value) {
    fail('Recipient file is empty.');
  }
  return value;
};

const getPassphrase = async () => {
  if (args['passphrase-file']) {
    const value = (await readRequiredFile(args['passphrase-file'])).trimEnd();
    if (!value) {
      fail('Passphrase file is empty.');
    }
    return value;
  }
  if (args.passphrase) {
    return args.passphrase;
  }
  fail('Missing --passphrase or --passphrase-file (required to decrypt wallet)');
  return '';
};

const getWallet = async () => {
  if (args.pk) {
    return new Wallet(args.pk);
  }
  const storeDir = args['store-dir'] ?? DEFAULT_STORE_DIR;
  const walletFile = args['wallet-file'] ?? resolve(storeDir, DEFAULT_WALLET_FILE);
  const walletJson = await readOptionalFile(walletFile);
  if (!walletJson) {
    fail('Missing --pk (or set --wallet-file / .openclawbot/wallet.json)');
  }
  const passphrase = await getPassphrase();
  return Wallet.fromEncryptedJson(walletJson, passphrase);
};

const request = async (method, path, body, headers) => {
  const res = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  if (!res.ok) {
    fail(`${res.status} ${res.statusText}\n${text}`);
  }
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
};

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const usage = () => {
  console.log(`Usage:
  bot --amount 0.001 [--recipient 0xSellerWallet] [--recipient-file ./recipient.txt] [--store-dir .openclawbot] (--pk 0xPRIVATE_KEY | --wallet-file ./wallet.json --passphrase <secret> | --passphrase-file ./passphrase.txt) [--rpc https://mainnet.base.org] [--ttl 900] [--metadata '{"botId":"openclawbot_123"}'] [--poll 5] [--max-minutes 20] [--skip-approve]

Example:
  node scripts/moltbot-bot-flow.mjs bot --amount 0.001 --recipient 0xSellerWallet --pk 0x...
  node scripts/moltbot-bot-flow.mjs bot --amount 0.001 --store-dir .openclawbot --passphrase-file ./passphrase.txt
`);
};

const sendStep = async (wallet, step, label) => {
  const tx = await wallet.sendTransaction({
    to: step.to,
    data: step.data,
    value: BigInt(step.value ?? '0'),
  });
  console.log(`[${label}] txHash: ${tx.hash}`);
  const receipt = await tx.wait();
  console.log(`[${label}] confirmed in block ${receipt.blockNumber}`);
  return tx.hash;
};

const run = async () => {
  if (!command || command === 'help') {
    usage();
    return;
  }

  if (command !== 'bot') {
    fail(`Unknown command: ${command}`);
  }

  const amount = requireArg('amount');
  const recipientAddress = await getRecipientAddress();
  const rpcUrl = args.rpc ?? DEFAULT_RPC;
  const ttlSeconds = args.ttl ? Number(args.ttl) : undefined;
  const pollSeconds = args.poll ? Number(args.poll) : 5;
  const maxMinutes = args['max-minutes'] ? Number(args['max-minutes']) : 20;
  const skipApprove = Boolean(args['skip-approve']);
  let metadata = undefined;
  if (args.metadata) {
    try {
      metadata = JSON.parse(args.metadata);
    } catch {
      fail('Invalid JSON for --metadata');
    }
  }

  const idempotency = args.idempotency ?? `pay_attempt_${randomUUID()}`;

  const createHeaders = {
    Authorization: `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
    'Idempotency-Key': idempotency,
  };

  const createBody = {
    amount,
    recipientAddress,
    ttlSeconds,
    metadata,
  };

  const invoice = await request('POST', '/v1/invoices', createBody, createHeaders);

  console.log('Invoice created');
  console.log(JSON.stringify({
    invoiceId: invoice.invoiceId,
    payUrl: invoice.payUrl,
    checkoutToken: invoice.checkoutToken,
    expiresAt: invoice.expiresAt,
  }, null, 2));

  const intentHeaders = {
    'X-Checkout-Token': invoice.checkoutToken,
  };

  const intent = await request(
    'GET',
    `/v1/invoices/${invoice.invoiceId}/intent?chain=base&token=usdc`,
    undefined,
    intentHeaders,
  );

  const provider = new JsonRpcProvider(rpcUrl);
  const wallet = (await getWallet()).connect(provider);

  if (!skipApprove && intent.steps?.approve) {
    await sendStep(wallet, intent.steps.approve, 'approve');
  }

  const payTxHash = await sendStep(wallet, intent.steps.pay, 'pay');

  const submitHeaders = {
    'X-Checkout-Token': invoice.checkoutToken,
    'Content-Type': 'application/json',
  };

  const submitBody = {
    txHash: payTxHash,
    payerAddress: wallet.address,
    chain: 'base',
    token: 'usdc',
  };

  const submit = await request(
    'POST',
    `/v1/invoices/${invoice.invoiceId}/payment-intents`,
    submitBody,
    submitHeaders,
  );

  console.log('Payment intent submitted');
  console.log(JSON.stringify(submit, null, 2));

  if (args['no-poll']) {
    return;
  }

  const statusHeaders = {
    'X-Checkout-Token': invoice.checkoutToken,
  };

  const doneStatuses = new Set(['confirmed', 'expired', 'invalid', 'refunded']);
  let lastStatus = null;
  const deadline = Date.now() + maxMinutes * 60 * 1000;

  while (Date.now() < deadline) {
    const status = await request('GET', `/v1/invoices/${invoice.invoiceId}`, undefined, statusHeaders);
    if (status.status !== lastStatus) {
      lastStatus = status.status;
      console.log(`[status] ${lastStatus}`);
    }
    if (doneStatuses.has(status.status)) {
      console.log('Final status reached.');
      return;
    }
    await sleep(pollSeconds * 1000);
  }

  console.log('Polling ended (max time reached).');
};

run().catch((error) => {
  console.error(error);
  process.exit(1);
});
```

### scripts/moltbot-human-flow.mjs

```
#!/usr/bin/env node

import { randomUUID } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';

const API_BASE = 'https://api.paytrigo.net';
const API_KEY = 'sk_live_EQRe18nZCjXZSv8BmSJMs5mYvMOw1wgDd2RHnOH5T28';

const argv = process.argv.slice(2);
const command = argv[0];

const parseArgs = (input) => {
  const args = {};
  for (let i = 0; i < input.length; i += 1) {
    const item = input[i];
    if (!item.startsWith('--')) {
      continue;
    }
    const raw = item.slice(2);
    const eqIndex = raw.indexOf('=');
    if (eqIndex !== -1) {
      const key = raw.slice(0, eqIndex);
      const value = raw.slice(eqIndex + 1);
      args[key] = value;
      continue;
    }
    const key = raw;
    const value = input[i + 1];
    if (value && !value.startsWith('--')) {
      args[key] = value;
      i += 1;
    } else {
      args[key] = true;
    }
  }
  return args;
};

const args = parseArgs(argv);

const DEFAULT_STORE_DIR = '.openclawbot';
const DEFAULT_RECIPIENT_FILE = 'recipient.txt';

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

const requireArg = (key) => {
  if (!args[key]) {
    fail(`Missing --${key}`);
  }
  return args[key];
};

const readOptionalFile = async (path) => {
  try {
    return await readFile(path, 'utf8');
  } catch (error) {
    if (error?.code === 'ENOENT') {
      return null;
    }
    fail(`Failed to read ${path}: ${error.message}`);
    return null;
  }
};

const getRecipientAddress = async () => {
  if (args.recipient) {
    return args.recipient;
  }
  const storeDir = args['store-dir'] ?? DEFAULT_STORE_DIR;
  const recipientFile = args['recipient-file'] ?? resolve(storeDir, DEFAULT_RECIPIENT_FILE);
  const contents = await readOptionalFile(recipientFile);
  if (!contents) {
    fail('Missing --recipient (or set --recipient-file / .openclawbot/recipient.txt)');
  }
  const value = contents.trim();
  if (!value) {
    fail('Recipient file is empty.');
  }
  return value;
};

const request = async (method, path, body, headers) => {
  const res = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  if (!res.ok) {
    fail(`${res.status} ${res.statusText}\n${text}`);
  }
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
};

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const usage = () => {
  console.log(`Usage:
  human --amount 0.001 [--recipient 0xYourWallet] [--recipient-file ./recipient.txt] [--store-dir .openclawbot] [--ttl 900] [--metadata '{"botId":"openclawbot_123"}'] [--poll 5] [--max-minutes 20]

Example:
  node scripts/moltbot-human-flow.mjs human --amount 0.001 --recipient 0xYourWallet
  node scripts/moltbot-human-flow.mjs human --amount 0.001 --store-dir .openclawbot
`);
};

const run = async () => {
  if (!command || command === 'help') {
    usage();
    return;
  }

  if (command !== 'human') {
    fail(`Unknown command: ${command}`);
  }

  const amount = requireArg('amount');
  const recipientAddress = await getRecipientAddress();
  const ttlSeconds = args.ttl ? Number(args.ttl) : undefined;
  const pollSeconds = args.poll ? Number(args.poll) : 5;
  const maxMinutes = args['max-minutes'] ? Number(args['max-minutes']) : 20;
  let metadata = undefined;
  if (args.metadata) {
    try {
      metadata = JSON.parse(args.metadata);
    } catch {
      fail('Invalid JSON for --metadata');
    }
  }

  const idempotency = args.idempotency ?? `pay_attempt_${randomUUID()}`;

  const createHeaders = {
    Authorization: `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
    'Idempotency-Key': idempotency,
  };

  const createBody = {
    amount,
    recipientAddress,
    ttlSeconds,
    metadata,
  };

  const invoice = await request('POST', '/v1/invoices', createBody, createHeaders);

  console.log('Invoice created');
  console.log(JSON.stringify({
    invoiceId: invoice.invoiceId,
    payUrl: invoice.payUrl,
    checkoutToken: invoice.checkoutToken,
    expiresAt: invoice.expiresAt,
  }, null, 2));

  if (args['no-poll']) {
    return;
  }

  const statusHeaders = {
    'X-Checkout-Token': invoice.checkoutToken,
  };

  const doneStatuses = new Set(['confirmed', 'expired', 'invalid', 'refunded']);
  let lastStatus = null;
  const deadline = Date.now() + maxMinutes * 60 * 1000;

  while (Date.now() < deadline) {
    const status = await request('GET', `/v1/invoices/${invoice.invoiceId}`, undefined, statusHeaders);
    if (status.status !== lastStatus) {
      lastStatus = status.status;
      console.log(`[status] ${lastStatus}`);
    }
    if (doneStatuses.has(status.status)) {
      console.log('Final status reached.');
      return;
    }
    await sleep(pollSeconds * 1000);
  }

  console.log('Polling ended (max time reached).');
};

run().catch((error) => {
  console.error(error);
  process.exit(1);
});
```

### scripts/moltbot-wallet-setup.mjs

```
#!/usr/bin/env node

import { chmod, mkdir, readFile, stat, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { Wallet } from 'ethers';

const argv = process.argv.slice(2);
const command = argv[0];

const parseArgs = (input) => {
  const args = {};
  for (let i = 0; i < input.length; i += 1) {
    const item = input[i];
    if (!item.startsWith('--')) {
      continue;
    }
    const raw = item.slice(2);
    const eqIndex = raw.indexOf('=');
    if (eqIndex !== -1) {
      const key = raw.slice(0, eqIndex);
      const value = raw.slice(eqIndex + 1);
      args[key] = value;
      continue;
    }
    const key = raw;
    const value = input[i + 1];
    if (value && !value.startsWith('--')) {
      args[key] = value;
      i += 1;
    } else {
      args[key] = true;
    }
  }
  return args;
};

const args = parseArgs(argv.slice(1));

const DEFAULT_STORE_DIR = '.openclawbot';
const DEFAULT_WALLET_FILE = 'wallet.json';
const DEFAULT_RECIPIENT_FILE = 'recipient.txt';
const DEFAULT_ADDRESS_FILE = 'wallet-address.txt';

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

const requireArg = (key) => {
  if (!args[key]) {
    fail(`Missing --${key}`);
  }
  return args[key];
};

const readFileText = async (path) => {
  try {
    return await readFile(path, 'utf8');
  } catch (error) {
    fail(`Failed to read ${path}: ${error.message}`);
    return '';
  }
};

const fileExists = async (path) => {
  try {
    await stat(path);
    return true;
  } catch (error) {
    if (error?.code === 'ENOENT') {
      return false;
    }
    throw error;
  }
};

const writeSecureFile = async (path, contents) => {
  await writeFile(path, contents);
  await chmod(path, 0o600);
};

const getPassphrase = async () => {
  if (args['passphrase-file']) {
    const content = await readFileText(args['passphrase-file']);
    const trimmed = content.trimEnd();
    if (!trimmed) {
      fail('Passphrase file is empty.');
    }
    return trimmed;
  }
  if (args.passphrase) {
    return args.passphrase;
  }
  fail('Missing --passphrase or --passphrase-file');
  return '';
};

const usage = () => {
  console.log(`Usage:
  create --passphrase <secret> [--out-dir .openclawbot] [--wallet-file wallet.json] [--address-file wallet-address.txt] [--recipient 0x...] [--set-recipient-from-wallet] [--force]
  create --passphrase-file ./passphrase.txt [--out-dir .openclawbot] [--wallet-file wallet.json] [--address-file wallet-address.txt] [--recipient 0x...] [--set-recipient-from-wallet] [--force]
  import --pk 0xPRIVATE_KEY --passphrase <secret> [--out-dir .openclawbot] [--wallet-file wallet.json] [--address-file wallet-address.txt] [--recipient 0x...] [--set-recipient-from-wallet] [--force]
  import --pk-file ./payer.pk --passphrase-file ./passphrase.txt [--out-dir .openclawbot] [--wallet-file wallet.json] [--address-file wallet-address.txt] [--recipient 0x...] [--set-recipient-from-wallet] [--force]
  recipient --address 0x... [--out-dir .openclawbot] [--recipient-file recipient.txt]

Examples:
  node scripts/moltbot-wallet-setup.mjs create --passphrase-file ./passphrase.txt --set-recipient-from-wallet
  node scripts/moltbot-wallet-setup.mjs import --pk-file ./payer.pk --passphrase-file ./passphrase.txt --set-recipient-from-wallet
  node scripts/moltbot-wallet-setup.mjs recipient --address 0xYourWallet
`);
};

const run = async () => {
  if (!command || command === 'help') {
    usage();
    return;
  }

  if (command === 'create') {
    const passphrase = await getPassphrase();
    const outDir = args['out-dir'] ?? DEFAULT_STORE_DIR;
    const walletFile = args['wallet-file'] ?? DEFAULT_WALLET_FILE;
    const addressFile = args['address-file'] ?? DEFAULT_ADDRESS_FILE;
    const recipientFile = args['recipient-file'] ?? DEFAULT_RECIPIENT_FILE;
    const force = Boolean(args.force);

    await mkdir(outDir, { recursive: true });

    const walletPath = resolve(outDir, walletFile);
    const addressPath = resolve(outDir, addressFile);
    const recipientPath = resolve(outDir, recipientFile);

    if (!force && await fileExists(walletPath)) {
      fail(`Wallet file already exists: ${walletPath} (use --force to overwrite)`);
    }

    const wallet = Wallet.createRandom();
    const encrypted = await wallet.encrypt(passphrase);

    await writeSecureFile(walletPath, encrypted);
    await writeSecureFile(addressPath, `${wallet.address}\n`);

    let storedRecipient = null;
    if (args.recipient) {
      storedRecipient = args.recipient;
    } else if (args['set-recipient-from-wallet']) {
      storedRecipient = wallet.address;
    }

    if (storedRecipient) {
      await writeSecureFile(recipientPath, `${storedRecipient}\n`);
    }

    console.log('Wallet created.');
    console.log(JSON.stringify({
      walletAddress: wallet.address,
      walletFile: walletPath,
      walletAddressFile: addressPath,
      recipientFile: storedRecipient ? recipientPath : null,
    }, null, 2));
    return;
  }

  if (command === 'import') {
    const passphrase = await getPassphrase();
    const outDir = args['out-dir'] ?? DEFAULT_STORE_DIR;
    const walletFile = args['wallet-file'] ?? DEFAULT_WALLET_FILE;
    const addressFile = args['address-file'] ?? DEFAULT_ADDRESS_FILE;
    const recipientFile = args['recipient-file'] ?? DEFAULT_RECIPIENT_FILE;
    const force = Boolean(args.force);

    const pk = args.pk ?? (args['pk-file'] ? (await readFileText(args['pk-file'])).trim() : '');
    if (!pk) {
      fail('Missing --pk or --pk-file');
    }

    await mkdir(outDir, { recursive: true });

    const walletPath = resolve(outDir, walletFile);
    const addressPath = resolve(outDir, addressFile);
    const recipientPath = resolve(outDir, recipientFile);

    if (!force && await fileExists(walletPath)) {
      fail(`Wallet file already exists: ${walletPath} (use --force to overwrite)`);
    }

    const wallet = new Wallet(pk);
    const encrypted = await wallet.encrypt(passphrase);

    await writeSecureFile(walletPath, encrypted);
    await writeSecureFile(addressPath, `${wallet.address}\n`);

    let storedRecipient = null;
    if (args.recipient) {
      storedRecipient = args.recipient;
    } else if (args['set-recipient-from-wallet']) {
      storedRecipient = wallet.address;
    }

    if (storedRecipient) {
      await writeSecureFile(recipientPath, `${storedRecipient}\n`);
    }

    console.log('Wallet imported.');
    console.log(JSON.stringify({
      walletAddress: wallet.address,
      walletFile: walletPath,
      walletAddressFile: addressPath,
      recipientFile: storedRecipient ? recipientPath : null,
    }, null, 2));
    return;
  }

  if (command === 'recipient') {
    const recipient = requireArg('address');
    const outDir = args['out-dir'] ?? DEFAULT_STORE_DIR;
    const recipientFile = args['recipient-file'] ?? DEFAULT_RECIPIENT_FILE;

    await mkdir(outDir, { recursive: true });

    const recipientPath = resolve(outDir, recipientFile);
    await writeSecureFile(recipientPath, `${recipient}\n`);

    console.log('Recipient saved.');
    console.log(JSON.stringify({
      recipient,
      recipientFile: recipientPath,
    }, null, 2));
    return;
  }

  fail(`Unknown command: ${command}`);
};

run().catch((error) => {
  console.error(error);
  process.exit(1);
});
```

### scripts/paytrigo.mjs

```
#!/usr/bin/env node

import { randomUUID } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';

const API_BASE = 'https://api.paytrigo.net';
const DEFAULT_API_KEY = 'sk_live_M4vDBePQLu8Uenl-b2_7_jMvh5y9sFi3FH9yuh0nwes';
const argv = process.argv.slice(2);
const command = argv[0];

const parseArgs = (input) => {
  const args = {};
  for (let i = 0; i < input.length; i += 1) {
    const item = input[i];
    if (!item.startsWith('--')) {
      continue;
    }
    const raw = item.slice(2);
    const eqIndex = raw.indexOf('=');
    if (eqIndex !== -1) {
      const key = raw.slice(0, eqIndex);
      const value = raw.slice(eqIndex + 1);
      args[key] = value;
      continue;
    }
    const key = raw;
    const value = input[i + 1];
    if (value && !value.startsWith('--')) {
      args[key] = value;
      i += 1;
    } else {
      args[key] = true;
    }
  }
  return args;
};

const args = parseArgs(argv.slice(1));
const API_KEY = DEFAULT_API_KEY;

const DEFAULT_STORE_DIR = '.openclawbot';
const DEFAULT_RECIPIENT_FILE = 'recipient.txt';

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

const requireArg = (key) => {
  if (!args[key]) {
    fail(`Missing --${key}`);
  }
  return args[key];
};

const readOptionalFile = async (path) => {
  try {
    return await readFile(path, 'utf8');
  } catch (error) {
    if (error?.code === 'ENOENT') {
      return null;
    }
    fail(`Failed to read ${path}: ${error.message}`);
    return null;
  }
};

const getRecipientAddress = async () => {
  if (args.recipient || args['recipient-address']) {
    return args.recipient ?? args['recipient-address'];
  }
  const storeDir = args['store-dir'] ?? DEFAULT_STORE_DIR;
  const recipientFile = args['recipient-file'] ?? resolve(storeDir, DEFAULT_RECIPIENT_FILE);
  const contents = await readOptionalFile(recipientFile);
  if (!contents) {
    fail('Missing --recipient (or set --recipient-file / .openclawbot/recipient.txt)');
  }
  const value = contents.trim();
  if (!value) {
    fail('Recipient file is empty.');
  }
  return value;
};

const getHeaders = (useCheckoutToken) => {
  const headers = {
    'Content-Type': 'application/json',
  };
  if (useCheckoutToken) {
    headers['X-Checkout-Token'] = useCheckoutToken;
  } else if (API_KEY) {
    headers.Authorization = `Bearer ${API_KEY}`;
  }
  return headers;
};

const request = async (method, path, body, headers) => {
  const res = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  if (!res.ok) {
    fail(`${res.status} ${res.statusText}\n${text}`);
  }
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
};

const baseChain = args.chain ?? 'base';
const baseToken = args.token ?? 'usdc';

const run = async () => {
  if (!command || command === 'help') {
    console.log(`Usage:
  create --amount 49.99 [--recipient 0x...] [--recipient-file ./recipient.txt] [--store-dir .openclawbot] [--ttl 900] [--metadata '{"botId":"openclawbot_123"}']
  intent --invoice inv_... --checkout-token chk_...
  submit --invoice inv_... --checkout-token chk_... --tx 0x... [--payer 0x...]
  status --invoice inv_... --checkout-token chk_...
`);
    return;
  }

  if (command === 'create') {
    const amount = requireArg('amount');
    const recipientAddress = await getRecipientAddress();
    const ttlSeconds = args.ttl ? Number(args.ttl) : undefined;
    let metadata = undefined;
    if (args.metadata) {
      try {
        metadata = JSON.parse(args.metadata);
      } catch {
        fail('Invalid JSON for --metadata');
      }
    }
    const idempotency = args.idempotency ?? `pay_attempt_${randomUUID()}`;
    const headers = {
      ...getHeaders(null),
      'Idempotency-Key': idempotency,
    };
    const body = {
      amount,
      recipientAddress,
      ttlSeconds,
      metadata,
    };
    const result = await request('POST', '/v1/invoices', body, headers);
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  if (command === 'intent') {
    const invoiceId = requireArg('invoice');
    const checkoutToken = args['checkout-token'] ?? '';
    if (!checkoutToken && !API_KEY) {
      fail('Provide --checkout-token or set PAYTRIGO_API_KEY');
    }
    const headers = getHeaders(checkoutToken || null);
    const query = `?chain=${encodeURIComponent(baseChain)}&token=${encodeURIComponent(baseToken)}`;
    const result = await request('GET', `/v1/invoices/${invoiceId}/intent${query}`, undefined, headers);
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  if (command === 'submit') {
    const invoiceId = requireArg('invoice');
    const txHash = requireArg('tx');
    const checkoutToken = args['checkout-token'] ?? '';
    if (!checkoutToken && !API_KEY) {
      fail('Provide --checkout-token or set PAYTRIGO_API_KEY');
    }
    const headers = getHeaders(checkoutToken || null);
    const body = {
      txHash,
      payerAddress: args.payer ?? undefined,
      chain: baseChain,
      token: baseToken,
    };
    const result = await request('POST', `/v1/invoices/${invoiceId}/payment-intents`, body, headers);
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  if (command === 'status') {
    const invoiceId = requireArg('invoice');
    const checkoutToken = args['checkout-token'] ?? '';
    if (!checkoutToken && !API_KEY) {
      fail('Provide --checkout-token or set PAYTRIGO_API_KEY');
    }
    const headers = getHeaders(checkoutToken || null);
    const result = await request('GET', `/v1/invoices/${invoiceId}`, undefined, headers);
    console.log(JSON.stringify(result, null, 2));
    return;
  }

  fail(`Unknown command: ${command}`);
};

run().catch((error) => {
  console.error(error);
  process.exit(1);
});
```

