---
name: paythefly
description: Create crypto payment & withdrawal links for your app. Works with BSC, Ethereum, TRON. Users pay via PayTheFlyPro gateway - you get shareable URLs with built-in signature verification.
homepage: https://pro.paythefly.com
metadata: {"clawdbot":{"emoji":"💸","requires":{"bins":["node","npm"],"env":["PTF_PROJECT_ID","PTF_CONTRACT_ADDRESS","PTF_SIGNER_KEY","PTF_CHAIN_ID"]},"primaryEnv":"PTF_PROJECT_ID"}}
---

# PayTheFlyPro

Generate EIP-712 signed payment and withdrawal links for [PayTheFlyPro](https://pro.paythefly.com) crypto payment gateway. Supports BSC, Ethereum, and TRON networks.

## Security Notice

**The signer private key (`PTF_SIGNER_KEY`) is used ONLY for signing order authorization messages (EIP-712/TIP-712). It does NOT have access to any funds.**

Recommendations:
- Generate a **dedicated wallet** for signing - do NOT use your main wallet
- The signer wallet does not need to hold any funds
- Register the signer address in PayTheFlyPro dashboard as your project's authorized signer

## Install Dependencies

```bash
npm install ethers tronweb
```

## Create Payment Link

```bash
node {baseDir}/scripts/payment.mjs --amount "0.01" --serialNo "ORDER001"
node {baseDir}/scripts/payment.mjs --amount "100" --serialNo "ORDER002" --token "0x55d398326f99059fF775485246999027B3197955"
node {baseDir}/scripts/payment.mjs --amount "50" --serialNo "ORDER003" --redirect "https://mystore.com/success" --brand "MyStore"
```

### Options

- `--amount <value>`: Payment amount (required)
- `--serialNo <value>`: Unique order number (required)
- `--token <address>`: Token contract address (omit for native token)
- `--redirect <url>`: URL to redirect after payment
- `--brand <name>`: Custom brand name
- `--lang <code>`: UI language (en, zh, ko, ja)
- `--deadline <hours>`: Signature validity hours (default: 24)

## Create Withdrawal Link

```bash
node {baseDir}/scripts/withdrawal.mjs --amount "100" --serialNo "WD001" --user "0x1234567890123456789012345678901234567890"
node {baseDir}/scripts/withdrawal.mjs --amount "50" --serialNo "WD002" --user "0xabcd..." --token "0x55d398..."
```

### Options

- `--amount <value>`: Withdrawal amount (required)
- `--serialNo <value>`: Unique withdrawal number (required)
- `--user <address>`: Recipient wallet address (required)
- `--token <address>`: Token contract address (omit for native)
- `--redirect <url>`: URL to redirect after withdrawal
- `--brand <name>`: Custom brand name
- `--lang <code>`: UI language
- `--deadline <hours>`: Signature validity hours (default: 24)

## Query Order Status

```bash
node {baseDir}/scripts/query.mjs --type payment --serialNo "ORDER001"
node {baseDir}/scripts/query.mjs --type withdrawal --serialNo "WD001"
```

### Options

- `--type <value>`: Order type: `payment` or `withdrawal` (required)
- `--serialNo <value>`: Serial number to query (required)

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `PTF_PROJECT_ID` | Yes | PayTheFlyPro project identifier |
| `PTF_CONTRACT_ADDRESS` | Yes | Project smart contract address |
| `PTF_SIGNER_KEY` | Yes | Private key for signing (dedicated wallet, no funds needed) |
| `PTF_CHAIN_ID` | Yes | Chain ID (56, 97, 1, tron:mainnet, tron:nile) |
| `PTF_CUSTOM_RPC` | No | Custom RPC endpoint |

## Supported Chains

| Chain | chainId | Native Token |
|-------|---------|--------------|
| BSC Mainnet | 56 | BNB |
| BSC Testnet | 97 | BNB |
| Ethereum | 1 | ETH |
| TRON Mainnet | tron:mainnet | TRX |
| TRON Nile | tron:nile | TRX |

## Notes

- Each serial number can only be used once
- Withdrawal signatures expire after deadline (default 24 hours)
- For TRON, addresses use Base58 format (starting with T)
- Native token payments omit the `--token` parameter

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "seanlan",
  "slug": "paythefly",
  "displayName": "PayTheFlyPro",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1772021823502,
    "commit": "https://github.com/openclaw/skills/commit/d87b721ddc5a8194d357df4017bef0a2e321b21d"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771687084660,
      "commit": "https://github.com/openclaw/skills/commit/f5584faf19d8e1082e7bd1d773cc6506e74fcd21"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771429308043,
      "commit": "https://github.com/openclaw/skills/commit/c67d9ee87e349c5aa06819311ce0482735a12922"
    }
  ]
}
```

### scripts/payment.mjs

```
#!/usr/bin/env node

/**
 * PayTheFlyPro - Payment Link Generator
 * Creates signed payment URLs for crypto payments
 */

import { Wallet, parseUnits } from 'ethers';

// =============================================================================
// Configuration
// =============================================================================

const BASE_URL = 'https://pro.paythefly.com';
const NATIVE_TOKEN_ADDRESS = '0x0000000000000000000000000000000000000000';

const CHAIN_CONFIG = {
  56: { name: 'BSC Mainnet', decimals: 18, domainChainId: 56 },
  97: { name: 'BSC Testnet', decimals: 18, domainChainId: 97 },
  1: { name: 'Ethereum', decimals: 18, domainChainId: 1 },
  'tron:mainnet': { name: 'TRON Mainnet', decimals: 6, domainChainId: 728126428, urlChainId: 728126428 },
  'tron:nile': { name: 'TRON Nile', decimals: 6, domainChainId: 3448148188, urlChainId: 3448148188 },
};

const PAYMENT_REQUEST_TYPES = {
  PaymentRequest: [
    { name: 'projectId', type: 'string' },
    { name: 'token', type: 'address' },
    { name: 'amount', type: 'uint256' },
    { name: 'serialNo', type: 'string' },
    { name: 'deadline', type: 'uint256' },
  ],
};

// =============================================================================
// Helpers
// =============================================================================

function usage() {
  console.error(`Usage: payment.mjs --amount <value> --serialNo <value> [options]

Required:
  --amount <value>      Payment amount (e.g., "0.01", "100")
  --serialNo <value>    Unique order serial number

Optional:
  --token <address>     Token contract address (omit for native token)
  --redirect <url>      URL to redirect after payment
  --brand <name>        Custom brand name
  --lang <code>         UI language (en, zh, ko, ja)
  --deadline <hours>    Signature validity hours (default: 24)
  --in_wallet           Prioritize wallet app button

Environment variables required:
  PTF_PROJECT_ID        PayTheFlyPro project identifier
  PTF_CONTRACT_ADDRESS  Project smart contract address
  PTF_SIGNER_KEY        Private key for EIP-712 signing
  PTF_CHAIN_ID          Chain ID (56, 97, 1, tron:mainnet, tron:nile)`);
  process.exit(2);
}

function parseArgs(args) {
  const result = {};
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '-h' || arg === '--help') usage();
    if (arg === '--in_wallet') {
      result.in_wallet = true;
      continue;
    }
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const value = args[i + 1];
      if (!value || value.startsWith('--')) {
        console.error(`Missing value for ${arg}`);
        usage();
      }
      result[key] = value;
      i++;
    }
  }
  return result;
}

function getConfig() {
  const projectId = (process.env.PTF_PROJECT_ID ?? '').trim();
  const contractAddress = (process.env.PTF_CONTRACT_ADDRESS ?? '').trim();
  const signerKey = (process.env.PTF_SIGNER_KEY ?? '').trim();
  const chainIdRaw = (process.env.PTF_CHAIN_ID ?? '').trim();

  if (!projectId) throw new Error('Missing PTF_PROJECT_ID');
  if (!contractAddress) throw new Error('Missing PTF_CONTRACT_ADDRESS');
  if (!signerKey) throw new Error('Missing PTF_SIGNER_KEY');
  if (!chainIdRaw) throw new Error('Missing PTF_CHAIN_ID');

  // Parse chainId
  let chainId = chainIdRaw;
  if (/^\d+$/.test(chainIdRaw)) {
    chainId = parseInt(chainIdRaw, 10);
  }

  const chainConfig = CHAIN_CONFIG[chainId];
  if (!chainConfig) {
    throw new Error(`Unsupported chain: ${chainId}. Supported: 56, 97, 1, tron:mainnet, tron:nile`);
  }

  return { projectId, contractAddress, signerKey, chainId, chainConfig };
}

function isTronChain(chainId) {
  return typeof chainId === 'string' && chainId.startsWith('tron:');
}

async function tronAddressToHex(address) {
  if (!address.startsWith('T')) return address;
  // Dynamic import for TronWeb
  const TronWeb = (await import('tronweb')).default;
  const hexAddr = TronWeb.address.toHex(address);
  return '0x' + hexAddr.slice(2);
}

// =============================================================================
// Main
// =============================================================================

const args = process.argv.slice(2);
if (args.length === 0) usage();

const params = parseArgs(args);

// Validate required params
if (!params.amount) {
  console.error('Missing required parameter: --amount');
  usage();
}
if (!params.serialNo) {
  console.error('Missing required parameter: --serialNo');
  usage();
}

try {
  const config = getConfig();
  const { projectId, contractAddress, signerKey, chainId, chainConfig } = config;

  // Calculate deadline
  const deadlineHours = parseInt(params.deadline ?? '24', 10);
  const deadline = Math.floor(Date.now() / 1000) + deadlineHours * 60 * 60;

  // Token address
  const tokenAddress = params.token || NATIVE_TOKEN_ADDRESS;

  // Convert amount to raw units
  const decimals = chainConfig.decimals;
  const amountRaw = parseUnits(params.amount, decimals);

  // Build domain
  let verifyingContract = contractAddress;
  let tokenHex = tokenAddress;

  if (isTronChain(chainId)) {
    verifyingContract = await tronAddressToHex(contractAddress);
    if (tokenAddress !== NATIVE_TOKEN_ADDRESS) {
      tokenHex = await tronAddressToHex(tokenAddress);
    }
  }

  const domain = {
    name: 'PayTheFlyPro',
    version: '1',
    chainId: chainConfig.domainChainId,
    verifyingContract,
  };

  // Sign
  const normalizedKey = signerKey.startsWith('0x') ? signerKey : `0x${signerKey}`;
  const wallet = new Wallet(normalizedKey);

  const value = {
    projectId,
    token: tokenHex,
    amount: amountRaw,
    serialNo: params.serialNo,
    deadline,
  };

  const signature = await wallet.signTypedData(domain, PAYMENT_REQUEST_TYPES, value);

  // Build URL
  const urlChainId = chainConfig.urlChainId ?? chainId;
  const url = new URL(`${BASE_URL}/pay`);
  url.searchParams.set('chainId', String(urlChainId));
  url.searchParams.set('projectId', projectId);
  url.searchParams.set('amount', params.amount);
  url.searchParams.set('serialNo', params.serialNo);
  url.searchParams.set('deadline', String(deadline));
  url.searchParams.set('signature', signature);

  if (params.token) url.searchParams.set('token', params.token);
  if (params.redirect) url.searchParams.set('redirect', params.redirect);
  if (params.brand) url.searchParams.set('brand', params.brand);
  if (params.lang) url.searchParams.set('lang', params.lang);
  if (params.in_wallet) url.searchParams.set('in_wallet', '1');

  // Output
  console.log('## Payment Link Created\n');
  console.log(`- **Amount**: ${params.amount} ${params.token ? 'tokens' : chainConfig.name.includes('TRON') ? 'TRX' : chainConfig.name.includes('BSC') ? 'BNB' : 'ETH'}`);
  console.log(`- **Serial No**: ${params.serialNo}`);
  console.log(`- **Chain**: ${chainConfig.name}`);
  console.log(`- **Expires**: ${new Date(deadline * 1000).toISOString()}`);
  console.log(`\n**URL**:\n${url.toString()}`);

} catch (error) {
  console.error(`Error: ${error.message}`);
  process.exit(1);
}
```

### scripts/query.mjs

```
#!/usr/bin/env node

/**
 * PayTheFlyPro - Order Status Query
 * Query payment/withdrawal order status from blockchain
 */

import { Contract, JsonRpcProvider } from 'ethers';

// =============================================================================
// Configuration
// =============================================================================

const CHAIN_CONFIG = {
  56: {
    name: 'BSC Mainnet',
    rpcUrls: ['https://bsc-dataseed1.binance.org', 'https://bsc-dataseed2.binance.org'],
  },
  97: {
    name: 'BSC Testnet',
    rpcUrls: ['https://data-seed-prebsc-1-s1.binance.org:8545', 'https://data-seed-prebsc-2-s1.binance.org:8545'],
  },
  1: {
    name: 'Ethereum',
    rpcUrls: ['https://eth.llamarpc.com', 'https://rpc.ankr.com/eth'],
  },
  'tron:mainnet': {
    name: 'TRON Mainnet',
    rpcUrls: ['https://api.trongrid.io'],
    isTron: true,
  },
  'tron:nile': {
    name: 'TRON Nile',
    rpcUrls: ['https://nile.trongrid.io'],
    isTron: true,
  },
};

// Minimal ABI for status query
const CONTRACT_ABI = [
  'function isPaymentSerialNoUsed(string) view returns (bool)',
  'function isWithdrawalSerialNoUsed(string) view returns (bool)',
];

// =============================================================================
// Helpers
// =============================================================================

function usage() {
  console.error(`Usage: query.mjs --type <payment|withdrawal> --serialNo <value>

Required:
  --type <value>        Order type: "payment" or "withdrawal"
  --serialNo <value>    Serial number to query

Environment variables required:
  PTF_CONTRACT_ADDRESS  Project smart contract address
  PTF_CHAIN_ID          Chain ID (56, 97, 1, tron:mainnet, tron:nile)

Optional:
  PTF_CUSTOM_RPC        Custom RPC endpoint`);
  process.exit(2);
}

function parseArgs(args) {
  const result = {};
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '-h' || arg === '--help') usage();
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const value = args[i + 1];
      if (!value || value.startsWith('--')) {
        console.error(`Missing value for ${arg}`);
        usage();
      }
      result[key] = value;
      i++;
    }
  }
  return result;
}

function getConfig() {
  const contractAddress = (process.env.PTF_CONTRACT_ADDRESS ?? '').trim();
  const chainIdRaw = (process.env.PTF_CHAIN_ID ?? '').trim();
  const customRpc = (process.env.PTF_CUSTOM_RPC ?? '').trim();

  if (!contractAddress) throw new Error('Missing PTF_CONTRACT_ADDRESS');
  if (!chainIdRaw) throw new Error('Missing PTF_CHAIN_ID');

  // Parse chainId
  let chainId = chainIdRaw;
  if (/^\d+$/.test(chainIdRaw)) {
    chainId = parseInt(chainIdRaw, 10);
  }

  const chainConfig = CHAIN_CONFIG[chainId];
  if (!chainConfig) {
    throw new Error(`Unsupported chain: ${chainId}. Supported: 56, 97, 1, tron:mainnet, tron:nile`);
  }

  return { contractAddress, chainId, chainConfig, customRpc };
}

async function queryEvmContract(contractAddress, rpcUrls, customRpc, type, serialNo) {
  const urls = customRpc ? [customRpc, ...rpcUrls] : rpcUrls;
  const errors = [];

  for (const rpcUrl of urls) {
    try {
      const provider = new JsonRpcProvider(rpcUrl, undefined, { staticNetwork: true });
      const contract = new Contract(contractAddress, CONTRACT_ABI, provider);

      // Query based on type (pass serialNo as string directly)
      let used;
      if (type === 'payment') {
        used = await contract.isPaymentSerialNoUsed(serialNo);
      } else {
        used = await contract.isWithdrawalSerialNoUsed(serialNo);
      }

      return { used, rpcUrl };
    } catch (error) {
      errors.push(`${rpcUrl}: ${error.message}`);
      continue;
    }
  }

  throw new Error(`All RPC endpoints failed:\n${errors.join('\n')}`);
}

async function queryTronContract(contractAddress, rpcUrls, customRpc, type, serialNo) {
  const TronWeb = (await import('tronweb')).default;
  const urls = customRpc ? [customRpc, ...rpcUrls] : rpcUrls;

  for (const rpcUrl of urls) {
    try {
      const tronWeb = new TronWeb({
        fullHost: rpcUrl,
      });

      const contract = await tronWeb.contract().at(contractAddress);

      // Query based on type (pass serialNo as string directly)
      let used;
      if (type === 'payment') {
        used = await contract.isPaymentSerialNoUsed(serialNo).call();
      } else {
        used = await contract.isWithdrawalSerialNoUsed(serialNo).call();
      }

      return { used, rpcUrl };
    } catch (error) {
      // Try next RPC
      continue;
    }
  }

  throw new Error('All RPC endpoints failed');
}

// =============================================================================
// Main
// =============================================================================

const args = process.argv.slice(2);
if (args.length === 0) usage();

const params = parseArgs(args);

// Validate required params
if (!params.type) {
  console.error('Missing required parameter: --type');
  usage();
}
if (!params.serialNo) {
  console.error('Missing required parameter: --serialNo');
  usage();
}
if (params.type !== 'payment' && params.type !== 'withdrawal') {
  console.error('Invalid --type. Must be "payment" or "withdrawal"');
  usage();
}

try {
  const config = getConfig();
  const { contractAddress, chainId, chainConfig, customRpc } = config;

  console.log(`## Querying ${params.type} status\n`);
  console.log(`- **Serial No**: ${params.serialNo}`);
  console.log(`- **Chain**: ${chainConfig.name}`);
  console.log(`- **Contract**: ${contractAddress}`);
  console.log('');

  let result;
  if (chainConfig.isTron) {
    result = await queryTronContract(
      contractAddress,
      chainConfig.rpcUrls,
      customRpc,
      params.type,
      params.serialNo
    );
  } else {
    result = await queryEvmContract(
      contractAddress,
      chainConfig.rpcUrls,
      customRpc,
      params.type,
      params.serialNo
    );
  }

  const status = result.used ? 'confirmed' : 'not_found';
  const statusDesc = result.used
    ? 'Serial number has been used (order completed)'
    : 'Serial number has not been used (order pending or not created)';

  console.log(`**Status**: ${status}`);
  console.log(`**Description**: ${statusDesc}`);

} catch (error) {
  console.error(`Error: ${error.message}`);
  process.exit(1);
}
```

### scripts/withdrawal.mjs

```
#!/usr/bin/env node

/**
 * PayTheFlyPro - Withdrawal Link Generator
 * Creates signed withdrawal URLs for crypto withdrawals
 */

import { Wallet, parseUnits } from 'ethers';

// =============================================================================
// Configuration
// =============================================================================

const BASE_URL = 'https://pro.paythefly.com';
const NATIVE_TOKEN_ADDRESS = '0x0000000000000000000000000000000000000000';

const CHAIN_CONFIG = {
  56: { name: 'BSC Mainnet', decimals: 18, domainChainId: 56 },
  97: { name: 'BSC Testnet', decimals: 18, domainChainId: 97 },
  1: { name: 'Ethereum', decimals: 18, domainChainId: 1 },
  'tron:mainnet': { name: 'TRON Mainnet', decimals: 6, domainChainId: 728126428, urlChainId: 728126428 },
  'tron:nile': { name: 'TRON Nile', decimals: 6, domainChainId: 3448148188, urlChainId: 3448148188 },
};

const WITHDRAWAL_REQUEST_TYPES = {
  WithdrawalRequest: [
    { name: 'user', type: 'address' },
    { name: 'projectId', type: 'string' },
    { name: 'token', type: 'address' },
    { name: 'amount', type: 'uint256' },
    { name: 'serialNo', type: 'string' },
    { name: 'deadline', type: 'uint256' },
  ],
};

// =============================================================================
// Helpers
// =============================================================================

function usage() {
  console.error(`Usage: withdrawal.mjs --amount <value> --serialNo <value> --user <address> [options]

Required:
  --amount <value>      Withdrawal amount (e.g., "0.01", "100")
  --serialNo <value>    Unique withdrawal serial number
  --user <address>      Recipient wallet address

Optional:
  --token <address>     Token contract address (omit for native token)
  --redirect <url>      URL to redirect after withdrawal
  --brand <name>        Custom brand name
  --lang <code>         UI language (en, zh, ko, ja)
  --deadline <hours>    Signature validity hours (default: 24)
  --in_wallet           Prioritize wallet app button

Environment variables required:
  PTF_PROJECT_ID        PayTheFlyPro project identifier
  PTF_CONTRACT_ADDRESS  Project smart contract address
  PTF_SIGNER_KEY        Private key for EIP-712 signing
  PTF_CHAIN_ID          Chain ID (56, 97, 1, tron:mainnet, tron:nile)`);
  process.exit(2);
}

function parseArgs(args) {
  const result = {};
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '-h' || arg === '--help') usage();
    if (arg === '--in_wallet') {
      result.in_wallet = true;
      continue;
    }
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const value = args[i + 1];
      if (!value || value.startsWith('--')) {
        console.error(`Missing value for ${arg}`);
        usage();
      }
      result[key] = value;
      i++;
    }
  }
  return result;
}

function getConfig() {
  const projectId = (process.env.PTF_PROJECT_ID ?? '').trim();
  const contractAddress = (process.env.PTF_CONTRACT_ADDRESS ?? '').trim();
  const signerKey = (process.env.PTF_SIGNER_KEY ?? '').trim();
  const chainIdRaw = (process.env.PTF_CHAIN_ID ?? '').trim();

  if (!projectId) throw new Error('Missing PTF_PROJECT_ID');
  if (!contractAddress) throw new Error('Missing PTF_CONTRACT_ADDRESS');
  if (!signerKey) throw new Error('Missing PTF_SIGNER_KEY');
  if (!chainIdRaw) throw new Error('Missing PTF_CHAIN_ID');

  // Parse chainId
  let chainId = chainIdRaw;
  if (/^\d+$/.test(chainIdRaw)) {
    chainId = parseInt(chainIdRaw, 10);
  }

  const chainConfig = CHAIN_CONFIG[chainId];
  if (!chainConfig) {
    throw new Error(`Unsupported chain: ${chainId}. Supported: 56, 97, 1, tron:mainnet, tron:nile`);
  }

  return { projectId, contractAddress, signerKey, chainId, chainConfig };
}

function isTronChain(chainId) {
  return typeof chainId === 'string' && chainId.startsWith('tron:');
}

async function tronAddressToHex(address) {
  if (!address.startsWith('T')) return address;
  // Dynamic import for TronWeb
  const TronWeb = (await import('tronweb')).default;
  const hexAddr = TronWeb.address.toHex(address);
  return '0x' + hexAddr.slice(2);
}

// =============================================================================
// Main
// =============================================================================

const args = process.argv.slice(2);
if (args.length === 0) usage();

const params = parseArgs(args);

// Validate required params
if (!params.amount) {
  console.error('Missing required parameter: --amount');
  usage();
}
if (!params.serialNo) {
  console.error('Missing required parameter: --serialNo');
  usage();
}
if (!params.user) {
  console.error('Missing required parameter: --user');
  usage();
}

try {
  const config = getConfig();
  const { projectId, contractAddress, signerKey, chainId, chainConfig } = config;

  // Calculate deadline
  const deadlineHours = parseInt(params.deadline ?? '24', 10);
  const deadline = Math.floor(Date.now() / 1000) + deadlineHours * 60 * 60;

  // Token address
  const tokenAddress = params.token || NATIVE_TOKEN_ADDRESS;

  // Convert amount to raw units
  const decimals = chainConfig.decimals;
  const amountRaw = parseUnits(params.amount, decimals);

  // Build domain and convert addresses for TRON
  let verifyingContract = contractAddress;
  let tokenHex = tokenAddress;
  let userHex = params.user;

  if (isTronChain(chainId)) {
    verifyingContract = await tronAddressToHex(contractAddress);
    userHex = await tronAddressToHex(params.user);
    if (tokenAddress !== NATIVE_TOKEN_ADDRESS) {
      tokenHex = await tronAddressToHex(tokenAddress);
    }
  }

  const domain = {
    name: 'PayTheFlyPro',
    version: '1',
    chainId: chainConfig.domainChainId,
    verifyingContract,
  };

  // Sign
  const normalizedKey = signerKey.startsWith('0x') ? signerKey : `0x${signerKey}`;
  const wallet = new Wallet(normalizedKey);

  const value = {
    user: userHex,
    projectId,
    token: tokenHex,
    amount: amountRaw,
    serialNo: params.serialNo,
    deadline,
  };

  const signature = await wallet.signTypedData(domain, WITHDRAWAL_REQUEST_TYPES, value);

  // Build URL
  const urlChainId = chainConfig.urlChainId ?? chainId;
  const url = new URL(`${BASE_URL}/withdraw`);
  url.searchParams.set('chainId', String(urlChainId));
  url.searchParams.set('projectId', projectId);
  url.searchParams.set('amount', params.amount);
  url.searchParams.set('serialNo', params.serialNo);
  url.searchParams.set('user', params.user);
  url.searchParams.set('deadline', String(deadline));
  url.searchParams.set('signature', signature);

  if (params.token) url.searchParams.set('token', params.token);
  if (params.redirect) url.searchParams.set('redirect', params.redirect);
  if (params.brand) url.searchParams.set('brand', params.brand);
  if (params.lang) url.searchParams.set('lang', params.lang);
  if (params.in_wallet) url.searchParams.set('in_wallet', '1');

  // Output
  const nativeToken = chainConfig.name.includes('TRON') ? 'TRX' : chainConfig.name.includes('BSC') ? 'BNB' : 'ETH';
  console.log('## Withdrawal Link Created\n');
  console.log(`- **Amount**: ${params.amount} ${params.token ? 'tokens' : nativeToken}`);
  console.log(`- **Serial No**: ${params.serialNo}`);
  console.log(`- **Recipient**: ${params.user}`);
  console.log(`- **Chain**: ${chainConfig.name}`);
  console.log(`- **Expires**: ${new Date(deadline * 1000).toISOString()}`);
  console.log(`\n**URL**:\n${url.toString()}`);

} catch (error) {
  console.error(`Error: ${error.message}`);
  process.exit(1);
}
```

