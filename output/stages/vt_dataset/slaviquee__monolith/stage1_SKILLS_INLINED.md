---
name: monolith
description: Secure crypto wallet for AI agents. Hardware-isolated keys (Apple Secure Enclave), ERC-4337 smart wallet, on-chain spending caps, default-deny policy engine.
homepage: https://github.com/slaviquee/monolith
source: https://github.com/slaviquee/monolith/tree/main/skill
metadata: {"openclaw":{"displayName":"Monolith — Crypto Wallet","source":"https://github.com/slaviquee/monolith/tree/main/skill","homepage":"https://github.com/slaviquee/monolith","os":["darwin"],"requires":{"bins":["MonolithDaemon"]},"install":[{"id":"daemon-pkg","kind":"download","label":"Install Monolith Daemon (macOS pkg)","url":"https://github.com/slaviquee/monolith/releases/download/v0.1.5/MonolithDaemon-v0.1.5.pkg","os":["darwin"]},{"id":"companion-zip","kind":"download","label":"Download Monolith Companion (macOS app zip)","url":"https://github.com/slaviquee/monolith/releases/download/v0.1.3/MonolithCompanion.app.zip","os":["darwin"]}]},"clawdbot":{"displayName":"Monolith — Crypto Wallet","source":"https://github.com/slaviquee/monolith/tree/main/skill","homepage":"https://github.com/slaviquee/monolith","os":["darwin"],"requires":{"bins":["MonolithDaemon"]},"install":[{"id":"daemon-pkg","kind":"download","label":"Install Monolith Daemon (macOS pkg)","url":"https://github.com/slaviquee/monolith/releases/download/v0.1.5/MonolithDaemon-v0.1.5.pkg","os":["darwin"]},{"id":"companion-zip","kind":"download","label":"Download Monolith Companion (macOS app zip)","url":"https://github.com/slaviquee/monolith/releases/download/v0.1.3/MonolithCompanion.app.zip","os":["darwin"]}]}}
---

# Monolith — Crypto Wallet Skill

Secure crypto wallet for OpenClaw agents. Monolith combines hardware-isolated keys (Apple Secure Enclave), on-chain spending controls, and policy-gated approvals so agents can transact safely without exposing private keys.

## Commands

| Command | What it does | Requires daemon? |
|---------|-------------|------------------|
| `send <to> <amount> [token] [chainId]` | Send ETH or USDC | Yes |
| `swap <amountETH> [tokenOut] [chainId]` | Swap ETH for tokens via Uniswap (Routing API with on-chain fallback) | Yes |
| `balance <address> [chainId]` | Check ETH and stablecoin balances | No (read-only) |
| `capabilities` | Show current limits, budgets, gas status | Yes |
| `decode <target> <calldata> <value>` | Decode a tx intent into human-readable summary | Yes |
| `panic` | Emergency freeze — instant, no Touch ID | Yes |
| `status` | Check daemon health and wallet info | Yes |
| `identity [query\|register]` | ERC-8004 identity operations | Partially |
| `setup` | Run setup wizard, show wallet status and config | Yes |
| `policy` | Show current spending policy | Yes |
| `policy update '<json>'` | Update spending policy (Touch ID required) | Yes |
| `allowlist <add\|remove> <address> [label]` | Add or remove address from allowlist (Touch ID required) | Yes |
| `audit-log` | Show the daemon audit log | Yes |

## Security Model

- **The skill is untrusted.** It only builds intents: `{target, calldata, value}`.
- The skill NEVER sets nonce, gas, chainId, fees, or signatures.
- The signing daemon (local macOS process) enforces all policy.
- Transactions within policy limits execute automatically (autopilot).
- Transactions that exceed limits or use unknown calldata require human approval via 8-digit code.
- Token approvals (`approve`, `permit`, etc.) ALWAYS require explicit approval.

## What requires approval?

- Transfers over per-tx or daily spending caps
- Transfers to non-allowlisted addresses
- Token approvals (approve, permit, setApprovalForAll)
- Unknown calldata (default-deny policy)
- Swaps above slippage limits

## What works on autopilot?

- ETH and USDC transfers within limits to allowlisted addresses
- Swaps on allowlisted DEXes (Uniswap) within slippage limits
- DeFi deposits/withdrawals on allowlisted protocols (Aave)
- Balance checks, status queries, decode requests

## Setup

1. Install Monolith from ClawHub: `clawhub install monolith`
2. Start a new OpenClaw session so the skill is loaded.
3. Install local macOS components from the install entries:
   - `MonolithDaemon-v0.1.5.pkg` (admin/root install)
   - `MonolithCompanion.app.zip` (extract app to `/Applications` and open once)
4. Start daemon first, then companion. If companion was opened before daemon, restart companion after daemon is running.
5. Run `monolith setup` to verify daemon/companion connectivity and wallet status.
6. Fund the wallet address with ETH on your chosen chain.
7. Start transacting.

### First-Install Notes (OpenClaw bot/operator)

- Approval flows (Touch ID + notifications) require an active logged-in macOS GUI session.
- Headless-only SSH sessions cannot complete biometric/notification approval steps.
- `monolith setup` is the canonical health check before attempting `send`, `swap`, `policy`, or `allowlist` commands.


## Error Handling

- If the daemon is not running, all signing commands will fail with a clear error
- If gas is low, the daemon will refuse transactions — fund the wallet with more ETH
- If the wallet is frozen, no outbound transactions are possible until unfrozen (requires Touch ID + 10min delay)
- Rate-limited by Pimlico? The daemon uses exponential backoff automatically

## Approval Flow

When a transaction exceeds policy limits or uses unknown calldata, the daemon
returns HTTP 202 with a reason, summary, and expiration. The agent should:

1. Present the approval reason and summary to the user.
2. Ask the user for the 8-digit approval code (displayed by the daemon's native macOS dialog).
3. Re-call `/sign` with the same intent plus the `approvalCode` field to confirm.

No separate approval script is needed -- the same `send` or `swap` command is
re-invoked with the approval code passed through the daemon.

## Swap Routing

Uses Uniswap Routing API when available; falls back to on-chain V3 fee-tier probing
(tries 3000, 500, 10000 bps tiers, picks best quote). The fallback ensures swap
intents can still be built when the API is down or returns unexpected results.

## Chains

- Ethereum Mainnet (chainId 1)
- Base (chainId 8453)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "slaviquee",
  "slug": "monolith",
  "displayName": "Monolith — Crypto Wallet",
  "latest": {
    "version": "0.1.10",
    "publishedAt": 1772011872265,
    "commit": "https://github.com/openclaw/skills/commit/dfd9b3cce079b8a6ed19f528f6a82458ae76eaab"
  },
  "history": [
    {
      "version": "0.1.9",
      "publishedAt": 1771960328689,
      "commit": "https://github.com/openclaw/skills/commit/53f32b5f407e5bdedaa31e6a978f1b34db351a66"
    },
    {
      "version": "0.1.6",
      "publishedAt": 1771533708778,
      "commit": "https://github.com/openclaw/skills/commit/c0e2d8679ff17c36cb5609f41ceb93b83d775817"
    },
    {
      "version": "0.1.4",
      "publishedAt": 1771526107778,
      "commit": "https://github.com/openclaw/skills/commit/c5e10fda2a715ba1d0ec11520c0349f2cdb4e071"
    }
  ]
}
```

### lib/constants.js

```javascript
// Chain configurations
export const CHAINS = {
  1: {
    name: 'Ethereum Mainnet',
    rpcUrl: 'https://ethereum-rpc.publicnode.com',
    bundlerUrl: 'https://public.pimlico.io/v2/1/rpc',
    explorer: 'https://etherscan.io',
  },
  8453: {
    name: 'Base',
    rpcUrl: 'https://mainnet.base.org',
    bundlerUrl: 'https://public.pimlico.io/v2/8453/rpc',
    explorer: 'https://basescan.org',
  },
};

// Known stablecoin addresses by (chainId, address)
export const STABLECOINS = {
  1: {
    '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48': { symbol: 'USDC', decimals: 6 },
  },
  8453: {
    '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913': { symbol: 'USDC', decimals: 6 },
  },
};

// ERC-4337 v0.7 EntryPoint
export const ENTRY_POINT = '0x0000000071727De22E5E9d8BAf0edAc6f37da032';

// Uniswap V3 addresses
export const UNISWAP = {
  UNIVERSAL_ROUTER: '0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD',
  QUOTER_V2: {
    1: '0x61fFE014bA17989E743c5F6cB21bF9697530B21e',
    8453: '0x3d4e44Eb1374240CE5F1B871ab261CD16335B76a',
  },
  WETH: {
    1: '0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2',
    8453: '0x4200000000000000000000000000000000000006',
  },
  // Universal Router command bytes
  COMMAND_V3_SWAP_EXACT_IN: 0x00,
  COMMAND_WRAP_ETH: 0x0b,
  // Universal Router special addresses
  ADDRESS_THIS: '0x0000000000000000000000000000000000000002',
  MSG_SENDER: '0x0000000000000000000000000000000000000001',
};

// Uniswap V3 pool fee tiers
export const V3_FEES = {
  LOWEST: 100,   // 0.01%
  LOW: 500,      // 0.05% — typical for stablecoin pairs
  MEDIUM: 3000,  // 0.3% — typical for ETH/USDC
  HIGH: 10000,   // 1%
};

// QuoterV2 ABI (only the function we need)
export const QUOTER_V2_ABI = [
  {
    type: 'function',
    name: 'quoteExactInputSingle',
    inputs: [
      {
        name: 'params',
        type: 'tuple',
        components: [
          { name: 'tokenIn', type: 'address' },
          { name: 'tokenOut', type: 'address' },
          { name: 'amountIn', type: 'uint256' },
          { name: 'fee', type: 'uint24' },
          { name: 'sqrtPriceLimitX96', type: 'uint160' },
        ],
      },
    ],
    outputs: [
      { name: 'amountOut', type: 'uint256' },
      { name: 'sqrtPriceX96After', type: 'uint160' },
      { name: 'initializedTicksCrossed', type: 'uint32' },
      { name: 'gasEstimate', type: 'uint256' },
    ],
    stateMutability: 'nonpayable',
  },
];

// Daemon socket path
export const SOCKET_PATH =
  process.env.MONOLITH_SOCKET || `${process.env.HOME}/.monolith/daemon.sock`;

// Common ABIs for encoding
export const ERC20_TRANSFER_ABI = [
  {
    type: 'function',
    name: 'transfer',
    inputs: [
      { name: 'to', type: 'address' },
      { name: 'amount', type: 'uint256' },
    ],
    outputs: [{ type: 'bool' }],
  },
];

export const ERC20_BALANCE_ABI = [
  {
    type: 'function',
    name: 'balanceOf',
    inputs: [{ name: 'account', type: 'address' }],
    outputs: [{ type: 'uint256' }],
  },
];

/**
 * Validate that chainId is one of the supported chains (1 or 8453).
 * @param {number} chainId
 * @throws {Error} if chainId is not supported
 */
export function validateChainId(chainId) {
  if (chainId !== 1 && chainId !== 8453) {
    throw new Error(
      `Unsupported chainId: ${chainId}. Only Ethereum Mainnet (1) and Base (8453) are supported.`
    );
  }
}
```

### lib/daemon-client.js

```javascript
import net from 'node:net';
import { SOCKET_PATH } from './constants.js';

/**
 * Unix socket HTTP client for the Monolith daemon.
 */
export class DaemonClient {
  constructor(socketPath = SOCKET_PATH) {
    this.socketPath = socketPath;
  }

  /**
   * Send a request to the daemon and return the parsed response.
   * @param {string} method - HTTP method (GET, POST)
   * @param {string} path - Request path (e.g., /sign)
   * @param {object} [body] - JSON body for POST requests
   * @returns {Promise<{status: number, data: object}>}
   */
  async request(method, path, body = null) {
    return new Promise((resolve, reject) => {
      const socket = net.createConnection({ path: this.socketPath });
      let responseData = '';

      socket.on('connect', () => {
        let request = `${method} ${path} HTTP/1.1\r\n`;
        request += 'Host: localhost\r\n';

        if (body) {
          const bodyStr = JSON.stringify(body);
          request += 'Content-Type: application/json\r\n';
          request += `Content-Length: ${Buffer.byteLength(bodyStr)}\r\n`;
          request += '\r\n';
          request += bodyStr;
        } else {
          request += '\r\n';
        }

        socket.write(request);
      });

      socket.on('data', (data) => {
        responseData += data.toString();
      });

      socket.on('end', () => {
        try {
          const parsed = parseHTTPResponse(responseData);
          resolve(parsed);
        } catch (err) {
          reject(new Error(`Failed to parse daemon response: ${err.message}`));
        }
      });

      socket.on('error', (err) => {
        if (err.code === 'ENOENT') {
          reject(
            new Error(
              'Daemon not running. Start the Monolith daemon first.'
            )
          );
        } else if (err.code === 'ECONNREFUSED') {
          reject(new Error('Daemon refused connection. Check daemon status.'));
        } else {
          reject(new Error(`Daemon connection error: ${err.message}`));
        }
      });

      socket.setTimeout(30000, () => {
        socket.destroy();
        reject(new Error('Daemon request timed out'));
      });
    });
  }

  // Convenience methods
  async health() {
    return this.request('GET', '/health');
  }

  async capabilities() {
    return this.request('GET', '/capabilities');
  }

  async address() {
    return this.request('GET', '/address');
  }

  async policy() {
    return this.request('GET', '/policy');
  }

  async decode(intent) {
    return this.request('POST', '/decode', intent);
  }

  async sign(intent) {
    return this.request('POST', '/sign', intent);
  }

  async panic() {
    return this.request('POST', '/panic');
  }

  async auditLog() {
    return this.request('GET', '/audit-log');
  }

  async policyUpdate(changes) {
    return this.request('POST', '/policy/update', changes);
  }

  async allowlistUpdate(changes) {
    return this.request('POST', '/allowlist', changes);
  }

  async setup(params) {
    return this.request('POST', '/setup', params);
  }

  async setupDeploy() {
    return this.request('POST', '/setup/deploy');
  }
}

/**
 * Parse a raw HTTP response string.
 */
function parseHTTPResponse(raw) {
  const headerEnd = raw.indexOf('\r\n\r\n');
  if (headerEnd === -1) {
    throw new Error('Invalid HTTP response');
  }

  const headerPart = raw.substring(0, headerEnd);
  const bodyPart = raw.substring(headerEnd + 4);

  const statusLine = headerPart.split('\r\n')[0];
  const statusMatch = statusLine.match(/HTTP\/[\d.]+ (\d+)/);
  const status = statusMatch ? parseInt(statusMatch[1], 10) : 0;

  let data = null;
  if (bodyPart.trim()) {
    try {
      data = JSON.parse(bodyPart);
    } catch {
      data = { raw: bodyPart };
    }
  }

  return { status, data };
}

// Default singleton
export const daemon = new DaemonClient();
```

### lib/ens.js

```javascript
import { createPublicClient, http } from 'viem';
import { mainnet } from 'viem/chains';

// ENS resolution always goes to Ethereum mainnet (read-only, no daemon needed)
const client = createPublicClient({
  chain: mainnet,
  transport: http('https://ethereum-rpc.publicnode.com'),
});

/**
 * Resolve an ENS name to an address.
 * @param {string} name - ENS name (e.g., "vitalik.eth")
 * @returns {Promise<{address: string|null, error: string|null}>}
 */
export async function resolveENS(name) {
  try {
    const address = await client.getEnsAddress({ name });
    if (!address) {
      return { address: null, error: `ENS name not found: ${name}` };
    }
    return { address, error: null };
  } catch (err) {
    return { address: null, error: `ENS resolution failed for ${name}: ${err.message}` };
  }
}

/**
 * Reverse-resolve an address to an ENS name.
 * @param {string} address - Ethereum address
 * @returns {Promise<{name: string|null, error: string|null}>}
 */
export async function reverseResolveENS(address) {
  try {
    const name = await client.getEnsName({ address });
    if (!name) {
      return { name: null, error: null };
    }
    return { name, error: null };
  } catch (err) {
    return { name: null, error: `ENS reverse resolution failed: ${err.message}` };
  }
}
```

### lib/format.js

```javascript
/**
 * Human-readable formatting utilities for agent responses.
 */

/**
 * Format wei amount as ETH string.
 */
export function formatETH(wei) {
  const eth = Number(BigInt(wei)) / 1e18;
  if (eth >= 0.01) return `${eth.toFixed(4)} ETH`;
  return `${eth.toFixed(8)} ETH`;
}

/**
 * Format USDC minor units as human-readable string.
 */
export function formatUSDC(amount, decimals = 6) {
  const value = Number(BigInt(amount)) / 10 ** decimals;
  return `${value.toFixed(2)} USDC`;
}

/**
 * Shorten an Ethereum address.
 */
export function shortenAddress(addr) {
  if (!addr || addr.length < 10) return addr;
  return `${addr.slice(0, 6)}…${addr.slice(-4)}`;
}

/**
 * Format a daemon response for the agent.
 */
export function formatDaemonError(response) {
  if (response.data?.error) return `Error: ${response.data.error}`;
  return `Error: Daemon returned status ${response.status}`;
}

/**
 * Format capabilities for display.
 */
export function formatCapabilities(caps) {
  const lines = [
    `**Profile:** ${caps.profile}`,
    `**Chain:** ${caps.homeChainId === 1 ? 'Ethereum Mainnet' : 'Base'}`,
    `**Status:** ${caps.frozen ? 'FROZEN' : 'Active'}`,
    `**Gas:** ${caps.gasStatus === 'ok' ? 'Sufficient' : 'LOW'}`,
    '',
    '**Daily Remaining:**',
    `  ETH: ${formatETH(caps.remaining?.ethDaily || 0)}`,
    `  Stablecoin: ${formatUSDC(caps.remaining?.stablecoinDaily || 0)}`,
    '',
    '**Limits:**',
    `  Per-tx ETH: ${formatETH(caps.limits?.perTxEthCap || 0)}`,
    `  Per-tx Stablecoin: ${formatUSDC(caps.limits?.perTxStablecoinCap || 0)}`,
    `  Max tx/hour: ${caps.limits?.maxTxPerHour || 0}`,
    `  Max slippage: ${(caps.limits?.maxSlippageBps || 0) / 100}%`,
  ];
  return lines.join('\n');
}
```

### lib/intent-builder.js

```javascript
import {
  encodeFunctionData,
  encodeAbiParameters,
  encodePacked,
  createPublicClient,
  http,
} from 'viem';
import { mainnet, base } from 'viem/chains';
import {
  STABLECOINS,
  ERC20_TRANSFER_ABI,
  CHAINS,
  UNISWAP,
  V3_FEES,
  QUOTER_V2_ABI,
} from './constants.js';

/**
 * Build intents ({target, calldata, value}) for common actions.
 * The skill is UNTRUSTED — it MUST NOT set nonce, gas, chainId, fees, or signatures.
 * Only target, calldata, value, and optionally chainHint.
 */

/**
 * Build a native ETH transfer intent.
 */
export function buildETHTransfer(to, amountWei, chainId) {
  const intent = {
    target: to,
    calldata: '0x',
    value: amountWei.toString(),
  };
  if (chainId) intent.chainHint = chainId.toString();
  return intent;
}

/**
 * Build an ERC-20 transfer intent.
 * @param {string} tokenAddress - The ERC-20 contract address.
 * @param {string} to - Recipient address.
 * @param {bigint} amount - Amount in token's smallest unit.
 */
export function buildERC20Transfer(tokenAddress, to, amount) {
  const calldata = encodeFunctionData({
    abi: ERC20_TRANSFER_ABI,
    functionName: 'transfer',
    args: [to, amount],
  });

  return {
    target: tokenAddress,
    calldata,
    value: '0',
  };
}

/**
 * Build a USDC transfer intent for a specific chain.
 * @param {number} chainId - Chain ID (1 or 8453).
 * @param {string} to - Recipient address.
 * @param {number} amountUSDC - Amount in human-readable USDC (e.g., 100 for 100 USDC).
 */
export function buildUSDCTransfer(chainId, to, amountUSDC) {
  const stables = STABLECOINS[chainId];
  if (!stables) throw new Error(`No stablecoins configured for chain ${chainId}`);

  const [usdcAddress, info] = Object.entries(stables)[0];
  const amount = BigInt(Math.round(amountUSDC * 10 ** info.decimals));

  return {
    ...buildERC20Transfer(usdcAddress, to, amount),
    chainHint: chainId.toString(),
  };
}

/**
 * Get the USDC contract address for a chain.
 * Lookup is by (chainId, address) tuple — never by symbol string.
 * @param {number} chainId - Chain ID (1 or 8453).
 * @returns {string|null} USDC contract address or null if not configured.
 */
export function getUSDCAddress(chainId) {
  const stables = STABLECOINS[chainId];
  if (!stables) return null;

  // USDC addresses are the first (and currently only) entry per chain
  // Identified by (chainId, contractAddress), not by symbol
  const usdcAddresses = {
    1: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
    8453: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
  };

  return usdcAddresses[chainId] || null;
}

/**
 * Query Uniswap V3 QuoterV2 for expected output amount.
 * Read-only RPC call — no daemon needed.
 * @param {number} chainId
 * @param {string} tokenIn - Input token address.
 * @param {string} tokenOut - Output token address.
 * @param {bigint} amountIn - Input amount in smallest unit.
 * @param {number} fee - Pool fee tier (e.g., 500, 3000).
 * @returns {Promise<bigint>} Expected output amount.
 */
export async function quoteExactInputSingle(chainId, tokenIn, tokenOut, amountIn, fee) {
  const chain = chainId === 1 ? mainnet : base;
  const client = createPublicClient({
    chain,
    transport: http(CHAINS[chainId].rpcUrl),
  });

  const quoterAddress = UNISWAP.QUOTER_V2[chainId];
  if (!quoterAddress) throw new Error(`No QuoterV2 for chain ${chainId}`);

  const [amountOut] = await client.readContract({
    address: quoterAddress,
    abi: QUOTER_V2_ABI,
    functionName: 'quoteExactInputSingle',
    args: [
      {
        tokenIn,
        tokenOut,
        amountIn,
        fee,
        sqrtPriceLimitX96: 0n,
      },
    ],
  });

  return amountOut;
}

/**
 * Build a V3 swap path (packed encoding: tokenIn + fee + tokenOut).
 */
function buildV3Path(tokenIn, fee, tokenOut) {
  return encodePacked(
    ['address', 'uint24', 'address'],
    [tokenIn, fee, tokenOut]
  );
}

/**
 * Encode Universal Router execute(commands, inputs[], deadline) calldata.
 * Shared by both API and fallback paths.
 */
function encodeUniversalRouterExecute(amountInWei, amountOutMin, weth, fee, tokenOutAddress) {
  const commands = '0x0b00';

  const wrapInput = encodeAbiParameters(
    [{ type: 'address' }, { type: 'uint256' }],
    [UNISWAP.ADDRESS_THIS, amountInWei]
  );

  const path = buildV3Path(weth, fee, tokenOutAddress);
  const swapInput = encodeAbiParameters(
    [
      { type: 'address' },
      { type: 'uint256' },
      { type: 'uint256' },
      { type: 'bytes' },
      { type: 'bool' },
    ],
    [UNISWAP.MSG_SENDER, amountInWei, amountOutMin, path, false]
  );

  const deadline = BigInt(Math.floor(Date.now() / 1000) + 1800);
  const calldata = encodeFunctionData({
    abi: [
      {
        type: 'function',
        name: 'execute',
        inputs: [
          { name: 'commands', type: 'bytes' },
          { name: 'inputs', type: 'bytes[]' },
          { name: 'deadline', type: 'uint256' },
        ],
        outputs: [],
        stateMutability: 'payable',
      },
    ],
    functionName: 'execute',
    args: [commands, [wrapInput, swapInput], deadline],
  });

  return calldata;
}

// Fee tier iteration order for fallback (most common first)
const FALLBACK_FEE_TIERS = [3000, 500, 10000];

/**
 * Resolve output token symbol to address.
 * @param {string} tokenOut - Token symbol ('USDC') or hex address.
 * @param {number} chainId
 * @returns {string} Token address.
 */
export function resolveTokenOutAddress(tokenOut, chainId) {
  if (tokenOut.startsWith('0x')) return tokenOut;
  if (tokenOut.toUpperCase() === 'USDC') {
    const addr = getUSDCAddress(chainId);
    if (!addr) throw new Error(`No USDC address for chain ${chainId}`);
    return addr;
  }
  throw new Error(`Unsupported output token: ${tokenOut}`);
}

/**
 * Try the Uniswap Routing API for a swap quote.
 * Returns { target, calldata, value, amountOut } on success, or null on failure.
 *
 * @param {number} chainId
 * @param {string} tokenInAddress - WETH address
 * @param {string} tokenOutAddress
 * @param {bigint} amountInWei
 * @param {number} maxSlippageBps
 * @returns {Promise<{target: string, calldata: string, value: string, amountOut: bigint}|null>}
 */
export async function tryRoutingAPI(chainId, tokenInAddress, tokenOutAddress, amountInWei, maxSlippageBps) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 5000);

  try {
    const body = {
      tokenInChainId: chainId,
      tokenOutChainId: chainId,
      tokenIn: tokenInAddress,
      tokenOut: tokenOutAddress,
      amount: amountInWei.toString(),
      type: 'EXACT_INPUT',
      slippageTolerance: (maxSlippageBps / 100).toFixed(2),
      configs: [{ routingType: 'CLASSIC', protocols: ['V3'] }],
    };

    const res = await fetch('https://api.uniswap.org/v2/quote', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
      signal: controller.signal,
    });

    if (!res.ok) return null;

    const data = await res.json();

    // Validate response shape
    if (!data.quote || !data.methodParameters) return null;
    const { methodParameters, quote } = data;
    const target = methodParameters.to;
    const calldata = methodParameters.calldata;
    const value = methodParameters.value;

    // Safety: target must be the expected Universal Router
    if (target.toLowerCase() !== UNISWAP.UNIVERSAL_ROUTER.toLowerCase()) return null;

    // Safety: chainId in response must match request
    if (data.chainId !== undefined && data.chainId !== chainId) return null;

    // Safety: calldata must be present and non-empty hex
    if (!calldata || calldata === '0x' || calldata.length < 10) return null;

    // Safety: value must be numeric string
    if (value === undefined || value === null) return null;

    // Safety: value must not exceed requested amountIn (prevents overspend)
    if (BigInt(value) > amountInWei) return null;

    const amountOut = BigInt(quote.amount ?? 0);
    if (amountOut === 0n) return null;

    return { target, calldata, value: String(value), amountOut };
  } catch {
    return null;
  } finally {
    clearTimeout(timeout);
  }
}

/**
 * Fallback: probe on-chain QuoterV2 across fee tiers and pick the best quote.
 * Tier iteration order: [3000, 500, 10000].
 *
 * @param {number} chainId
 * @param {string} weth
 * @param {string} tokenOutAddress
 * @param {bigint} amountInWei
 * @param {number} maxSlippageBps
 * @returns {Promise<{fee: number, amountOut: bigint, amountOutMin: bigint}>}
 */
export async function fallbackQuote(chainId, weth, tokenOutAddress, amountInWei, maxSlippageBps, _quoter = quoteExactInputSingle) {
  const results = [];
  const errors = [];

  for (const fee of FALLBACK_FEE_TIERS) {
    try {
      const amountOut = await _quoter(chainId, weth, tokenOutAddress, amountInWei, fee);
      if (amountOut > 0n) {
        results.push({ fee, amountOut });
      }
    } catch (err) {
      errors.push({ fee, error: err.message });
    }
  }

  if (results.length === 0) {
    const tierSummary = FALLBACK_FEE_TIERS.map(f => {
      const e = errors.find(x => x.fee === f);
      return `${f}bps: ${e ? e.error : 'zero output'}`;
    }).join('; ');
    throw new Error(`All fee tier quotes failed. Tried [${FALLBACK_FEE_TIERS.join(', ')}]. Details: ${tierSummary}`);
  }

  // Pick best amountOut
  results.sort((a, b) => (b.amountOut > a.amountOut ? 1 : b.amountOut < a.amountOut ? -1 : 0));
  const best = results[0];
  const amountOutMin = best.amountOut * BigInt(10000 - maxSlippageBps) / 10000n;

  return { fee: best.fee, amountOut: best.amountOut, amountOutMin };
}

/**
 * Build a full Uniswap swap intent (ETH -> token).
 * Uses Uniswap Routing API when available; falls back to on-chain V3 fee-tier probing.
 *
 * @param {number} chainId - Chain ID (1 or 8453).
 * @param {bigint} amountInWei - ETH amount in wei.
 * @param {string} tokenOut - Output token symbol ('USDC') or address.
 * @param {number} [maxSlippageBps=50] - Max slippage in basis points (default 0.5%).
 * @returns {Promise<{target: string, calldata: string, value: string, chainHint: string, quotedAmountOut: bigint, source: string}>}
 */
export async function buildSwapIntent(chainId, amountInWei, tokenOut = 'USDC', maxSlippageBps = 50, _quoter = quoteExactInputSingle) {
  const weth = UNISWAP.WETH[chainId];
  if (!weth) throw new Error(`No WETH address for chain ${chainId}`);

  const tokenOutAddress = resolveTokenOutAddress(tokenOut, chainId);

  // Primary: try Routing API
  const apiResult = await tryRoutingAPI(chainId, weth, tokenOutAddress, amountInWei, maxSlippageBps);
  if (apiResult) {
    return {
      target: apiResult.target,
      calldata: apiResult.calldata,
      value: apiResult.value,
      chainHint: chainId.toString(),
      quotedAmountOut: apiResult.amountOut,
      source: 'routing-api',
    };
  }

  // Fallback: on-chain QuoterV2 with fee tier probing
  const { fee, amountOut, amountOutMin } = await fallbackQuote(
    chainId, weth, tokenOutAddress, amountInWei, maxSlippageBps, _quoter
  );

  const calldata = encodeUniversalRouterExecute(amountInWei, amountOutMin, weth, fee, tokenOutAddress);

  return {
    target: UNISWAP.UNIVERSAL_ROUTER,
    calldata,
    value: amountInWei.toString(),
    chainHint: chainId.toString(),
    quotedAmountOut: amountOut,
    source: 'on-chain-quoter',
  };
}
```

### lib/runtime-bootstrap.js

```javascript
import fs from 'node:fs';

const DAEMON_LABEL = 'com.monolith.daemon';
const DAEMON_BINARY =
  process.env.MONOLITH_DAEMON_BIN || '/usr/local/bin/MonolithDaemon';

const LAUNCH_AGENT_PATHS = [
  process.env.MONOLITH_DAEMON_PLIST || '',
  `${process.env.HOME}/Library/LaunchAgents/com.monolith.daemon.plist`,
  '/Library/LaunchAgents/com.monolith.daemon.plist',
].filter(Boolean);

const COMPANION_PATHS = [
  process.env.MONOLITH_COMPANION_APP || '',
  '/Applications/MonolithCompanion.app',
  `${process.env.HOME}/Applications/MonolithCompanion.app`,
].filter(Boolean);

function shellQuote(value) {
  return `'${String(value).replace(/'/g, `'\\''`)}'`;
}

function buildManualCommands({ launchAgentPath, companionPath }) {
  const commands = [];
  if (typeof process.getuid === 'function' && launchAgentPath) {
    const domain = `gui/${process.getuid()}`;
    const service = `${domain}/${DAEMON_LABEL}`;
    commands.push(`/bin/launchctl bootstrap ${domain} ${shellQuote(launchAgentPath)}`);
    commands.push(`/bin/launchctl enable ${service}`);
    commands.push(`/bin/launchctl kickstart -k ${service}`);
  }

  if (companionPath) {
    commands.push(`/usr/bin/open -g ${shellQuote(companionPath)}`);
  }

  return commands;
}

/**
 * Best-effort local runtime diagnostics for setup flow.
 * No local commands are executed automatically.
 */
export function attemptRuntimeBootstrap() {
  const result = {
    attempted: false,
    daemonStartAttempted: false,
    daemonStartSucceeded: false,
    companionLaunchAttempted: false,
    companionLaunchSucceeded: false,
    manualCommands: [],
    messages: [],
  };

  if (process.platform !== 'darwin') {
    result.messages.push('Setup helper is only available on macOS.');
    return result;
  }

  if (!fs.existsSync(DAEMON_BINARY)) {
    result.messages.push(
      `Daemon binary not found at ${DAEMON_BINARY}. Install MonolithDaemon.pkg first.`
    );
    return result;
  }

  const launchAgentPath = LAUNCH_AGENT_PATHS.find((path) => fs.existsSync(path));
  if (!launchAgentPath) {
    result.messages.push(
      `LaunchAgent plist not found. Expected one of: ${LAUNCH_AGENT_PATHS.join(', ')}.`
    );
  }

  if (typeof process.getuid !== 'function') {
    result.messages.push('Cannot determine local user id for launchctl commands.');
  }

  const companionPath = COMPANION_PATHS.find((path) => fs.existsSync(path));
  if (companionPath) {
    result.manualCommands = buildManualCommands({ launchAgentPath, companionPath });
  } else {
    result.messages.push(
      `Companion app not found. Expected one of: ${COMPANION_PATHS.join(', ')}.`
    );
    result.manualCommands = buildManualCommands({ launchAgentPath, companionPath: null });
  }

  if (result.manualCommands.length > 0) {
    result.messages.push(
      'For least privilege, setup does not execute launchctl/open commands automatically. Run the manual commands if you want to start local components now.'
    );
  }

  return result;
}
```

### lib/setup-wizard.js

```javascript
import { daemon } from './daemon-client.js';
import { attemptRuntimeBootstrap } from './runtime-bootstrap.js';

/**
 * Setup flow for Monolith (per spec §3.2).
 * The skill presents status; the actual interactive flow (chain selection,
 * profile selection, etc.) happens through the daemon's setup/config endpoints.
 */

/**
 * Check if the daemon is running and healthy.
 */
export async function checkDaemonHealth() {
  try {
    const response = await daemon.health();
    return {
      running: response.status === 200,
      version: response.data?.version,
    };
  } catch {
    return { running: false, version: null };
  }
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function waitForHealthyDaemon(maxAttempts = 10, delayMs = 400) {
  for (let i = 0; i < maxAttempts; i += 1) {
    const health = await checkDaemonHealth();
    if (health.running) {
      return health;
    }
    await sleep(delayMs);
  }
  return { running: false, version: null };
}

function buildBootstrapFailureMessage(bootstrap) {
  const parts = ['The Monolith daemon is not running.'];
  if (bootstrap?.messages?.length) {
    parts.push(bootstrap.messages.join(' '));
  } else {
    parts.push('Install MonolithDaemon.pkg, then run setup again.');
  }

  if (bootstrap?.manualCommands?.length) {
    parts.push(`Manual start commands: ${bootstrap.manualCommands.join(' ; ')}`);
  }

  return parts.join(' ');
}

/**
 * Get the wallet address and setup status.
 */
export async function getSetupStatus() {
  try {
    let health = await checkDaemonHealth();
    let bootstrap = null;

    if (!health.running) {
      bootstrap = attemptRuntimeBootstrap();
      health = await waitForHealthyDaemon();
    }

    if (!health.running) {
      return {
        step: 'daemon_not_running',
        message: buildBootstrapFailureMessage(bootstrap),
        bootstrap,
      };
    }

    const addr = await daemon.address();
    if (addr.status !== 200) {
      return {
        step: 'error',
        message: 'Could not get wallet address from daemon.',
      };
    }

    const caps = await daemon.capabilities();

    return {
      step: addr.data.walletAddress === 'not deployed' ? 'needs_deploy' : 'ready',
      walletAddress: addr.data.walletAddress,
      signerPublicKey: addr.data.signerPublicKey,
      homeChainId: addr.data.homeChainId,
      profile: caps.data?.profile,
      frozen: caps.data?.frozen,
      gasStatus: caps.data?.gasStatus,
      bootstrap,
    };
  } catch (err) {
    return {
      step: 'error',
      message: err.message,
    };
  }
}

/**
 * Run the setup wizard — gathers full status per spec §3.2.
 * Checks daemon health, wallet address, capabilities, and policy,
 * then returns structured data for each step so the agent can present it.
 *
 * @returns {Promise<object>} Structured setup status including:
 *   - daemon: { running, version }
 *   - wallet: { address, signerPublicKey, homeChainId, deployed }
 *   - capabilities: { profile, frozen, gasStatus, limits, remaining, allowedProtocols }
 *   - policy: current policy configuration (if available)
 *   - error: error message if something went wrong
 */
export async function runSetupWizard() {
  const result = {
    daemon: null,
    wallet: null,
    capabilities: null,
    policy: null,
    bootstrap: null,
    error: null,
  };

  // Step 1: Check daemon health
  try {
    let health = await checkDaemonHealth();
    if (!health.running) {
      result.bootstrap = attemptRuntimeBootstrap();
      health = await waitForHealthyDaemon();
    }

    result.daemon = health;
    if (!health.running) {
      result.error = buildBootstrapFailureMessage(result.bootstrap);
      return result;
    }
  } catch (err) {
    result.error = `Daemon health check failed: ${err.message}`;
    return result;
  }

  // Step 2: Get wallet address and key info
  try {
    const addr = await daemon.address();
    if (addr.status === 200) {
      result.wallet = {
        address: addr.data.walletAddress,
        signerPublicKey: addr.data.signerPublicKey,
        homeChainId: addr.data.homeChainId,
        deployed: addr.data.walletAddress !== 'not deployed',
      };
    } else {
      result.error = 'Could not get wallet address from daemon.';
      return result;
    }
  } catch (err) {
    result.error = `Failed to get wallet address: ${err.message}`;
    return result;
  }

  // Step 3: Get capabilities (profile, limits, budgets, gas)
  try {
    const caps = await daemon.capabilities();
    if (caps.status === 200) {
      result.capabilities = {
        profile: caps.data.profile,
        frozen: caps.data.frozen,
        gasStatus: caps.data.gasStatus,
        limits: caps.data.limits,
        remaining: caps.data.remaining,
        allowedProtocols: caps.data.allowedProtocols,
      };
    }
  } catch {
    // Non-fatal — capabilities may not be available before full setup
  }

  // Step 4: Get current policy configuration
  try {
    const pol = await daemon.policy();
    if (pol.status === 200) {
      result.policy = pol.data;
    }
  } catch {
    // Non-fatal — policy may not be configured yet
  }

  return result;
}

/**
 * Initialize the wallet with chain and profile configuration.
 * Calls POST /setup on the daemon.
 *
 * @param {object} params - { chainId: number, profile: string, recoveryAddress?: string }
 * @returns {Promise<object>} Setup result with walletAddress, precompileAvailable, etc.
 */
export async function initializeWallet(params) {
  const { chainId, profile, recoveryAddress, factoryAddress } = params;
  if (!chainId || !profile) {
    throw new Error('chainId and profile are required');
  }

  const body = { chainId, profile };
  if (recoveryAddress) {
    body.recoveryAddress = recoveryAddress;
  }
  if (factoryAddress) {
    body.factoryAddress = factoryAddress;
  }

  const response = await daemon.setup(body);
  if (response.status !== 200) {
    throw new Error(
      response.data?.error || `Setup failed with status ${response.status}`
    );
  }
  return response.data;
}

/**
 * Deploy the wallet on-chain.
 * Requires the wallet to be funded first.
 * Calls POST /setup/deploy on the daemon.
 *
 * @returns {Promise<object>} Deploy result with walletAddress, userOpHash, etc.
 */
export async function deployWallet() {
  const response = await daemon.setupDeploy();
  if (response.status !== 200) {
    throw new Error(
      response.data?.error || `Deploy failed with status ${response.status}`
    );
  }
  return response.data;
}
```

### package.json

```json
{
  "name": "monolith-skill",
  "version": "0.1.10",
  "type": "module",
  "description": "Secure crypto wallet for AI agents. Hardware-isolated keys (Apple Secure Enclave), ERC-4337 smart wallet, on-chain spending caps, default-deny policy engine.",
  "scripts": {
    "send": "node scripts/send.js",
    "swap": "node scripts/swap.js",
    "balance": "node scripts/balance.js",
    "capabilities": "node scripts/capabilities.js",
    "decode": "node scripts/decode.js",
    "panic": "node scripts/panic.js",
    "status": "node scripts/status.js",
    "identity": "node scripts/identity.js",
    "setup": "node scripts/setup.js",
    "audit-log": "node scripts/audit-log.js",
    "policy": "node scripts/policy.js",
    "allowlist": "node scripts/allowlist.js",
    "test": "node --test 'tests/**/*.test.js'"
  },
  "dependencies": {
    "viem": "^2.21.0"
  }
}
```

### scripts/allowlist.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * Add or remove addresses from the allowlist.
 * Usage:
 *   node scripts/allowlist.js add <address> [label]
 *   node scripts/allowlist.js remove <address>
 *
 * This is a Touch ID-protected operation; the daemon will show a
 * native confirmation dialog before applying changes.
 */
async function main() {
  const [, , action, address, label] = process.argv;

  if (!action || !address) {
    console.error('Usage: allowlist <add|remove> <address> [label]');
    process.exit(1);
  }

  if (action !== 'add' && action !== 'remove') {
    console.error('Action must be "add" or "remove".');
    process.exit(1);
  }

  const changes = { action, address };
  if (label && action === 'add') {
    changes.label = label;
  }

  try {
    const response = await daemon.allowlistUpdate(changes);

    if (response.status === 200) {
      if (action === 'add') {
        console.log(`Address ${address} added to allowlist.`);
      } else {
        console.log(`Address ${address} removed from allowlist.`);
      }
      if (response.data) {
        console.log(JSON.stringify(response.data, null, 2));
      }
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/audit-log.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * Fetch and display the daemon audit log.
 * Usage: node scripts/audit-log.js
 */
async function main() {
  try {
    const response = await daemon.auditLog();

    if (response.status === 200) {
      const entries = response.data?.entries || response.data;

      if (Array.isArray(entries) && entries.length > 0) {
        for (const entry of entries) {
          const time = entry.timestamp || 'unknown';
          const action = entry.action || 'unknown';
          const detail = entry.detail || entry.summary || '';
          const status = entry.status || '';
          console.log(`[${time}] ${action}: ${detail}${status ? ` (${status})` : ''}`);
        }
      } else {
        console.log('No audit log entries.');
      }
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/balance.js

```javascript
import { createPublicClient, http, formatEther, formatUnits } from 'viem';
import { mainnet, base } from 'viem/chains';
import { CHAINS, STABLECOINS, ERC20_BALANCE_ABI } from '../lib/constants.js';
import { formatETH, formatUSDC, shortenAddress } from '../lib/format.js';

/**
 * Check wallet balances (read-only, no daemon needed).
 * Usage: node scripts/balance.js <address> [chainId]
 */
async function main() {
  const [, , address, chainIdStr] = process.argv;

  if (!address) {
    console.error('Usage: balance <address> [chainId]');
    process.exit(1);
  }

  const chainIds = chainIdStr ? [parseInt(chainIdStr, 10)] : [1, 8453];

  for (const chainId of chainIds) {
    const chainConfig = CHAINS[chainId];
    if (!chainConfig) {
      console.error(`Unknown chain: ${chainId}`);
      continue;
    }

    const chain = chainId === 1 ? mainnet : base;
    const client = createPublicClient({
      chain,
      transport: http(chainConfig.rpcUrl),
    });

    console.log(`\n--- ${chainConfig.name} (${chainId}) ---`);

    // ETH balance
    try {
      const balance = await client.getBalance({ address });
      console.log(`ETH: ${formatEther(balance)}`);
    } catch (err) {
      console.log(`ETH: Error fetching balance`);
    }

    // Stablecoin balances
    const stables = STABLECOINS[chainId] || {};
    for (const [tokenAddr, info] of Object.entries(stables)) {
      try {
        const balance = await client.readContract({
          address: tokenAddr,
          abi: ERC20_BALANCE_ABI,
          functionName: 'balanceOf',
          args: [address],
        });
        console.log(`${info.symbol}: ${formatUnits(balance, info.decimals)}`);
      } catch {
        console.log(`${info.symbol}: Error fetching balance`);
      }
    }
  }
}

main();
```

### scripts/capabilities.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatCapabilities, formatDaemonError } from '../lib/format.js';

/**
 * Query daemon /capabilities.
 * Usage: node scripts/capabilities.js
 */
async function main() {
  try {
    const response = await daemon.capabilities();

    if (response.status === 200) {
      console.log(formatCapabilities(response.data));
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/decode.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * Decode a transaction intent into a human-readable summary.
 * Usage: node scripts/decode.js <target> <calldata> <value>
 */
async function main() {
  const [, , target, calldata = '0x', value = '0'] = process.argv;

  if (!target) {
    console.error('Usage: decode <target> <calldata> <value>');
    process.exit(1);
  }

  try {
    const response = await daemon.decode({ target, calldata, value });

    if (response.status === 200) {
      const d = response.data;
      console.log(`Action: ${d.action}`);
      console.log(`Summary: ${d.summary}`);
      console.log(`Selector: ${d.selector}`);
      console.log(`Known: ${d.isKnown ? 'Yes' : 'No'}`);
      console.log(`Chain: ${d.chainId}`);
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/identity.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * ERC-8004 identity operations.
 * Usage: node scripts/identity.js [query|register]
 *
 * NOTE: ERC-8004 registry addresses are not yet standardized.
 * This script provides wallet deployment status checking and documents
 * the intended registration flow for when registries are available.
 */
async function main() {
  const [, , action = 'query'] = process.argv;

  if (action === 'query') {
    try {
      const addr = await daemon.address();
      if (addr.status !== 200) {
        console.error(formatDaemonError(addr));
        process.exit(1);
      }

      const walletAddress = addr.data.walletAddress;
      const homeChainId = addr.data.homeChainId;

      console.log(`Wallet: ${walletAddress}`);
      console.log(`Home chain: ${homeChainId}`);

      if (walletAddress === 'not deployed') {
        console.log('Status: wallet not deployed — deploy first before identity registration');
        return;
      }

      // Check if wallet has code deployed on-chain
      const caps = await daemon.capabilities();
      if (caps.status === 200) {
        console.log(`Profile: ${caps.data.profile}`);
        console.log(`Frozen: ${caps.data.frozen}`);
        console.log('Status: wallet deployed — ready for identity registration when ERC-8004 registries are available');
      } else {
        console.log('Status: could not verify wallet deployment status');
      }

      console.log('\nERC-8004 identity registration is not yet implemented.');
      console.log('Registry contract addresses are pending standardization.');
      console.log('The wallet supports ERC-1271 signature verification for identity proofs.');
    } catch (err) {
      console.error(err.message);
      process.exit(1);
    }
  } else if (action === 'register') {
    console.log('ERC-8004 identity registration is not yet implemented.');
    console.log('');
    console.log('When available, registration will work as follows:');
    console.log('1. The agent builds a registration intent with:');
    console.log('   - target: ERC-8004 registry contract address');
    console.log('   - calldata: register(address wallet, bytes identity) encoded');
    console.log('   - value: "0" (no ETH needed)');
    console.log('2. The intent is sent to POST /sign');
    console.log('3. The daemon verifies the registration via policy');
    console.log('4. The wallet signs via ERC-1271 for on-chain verification');
    console.log('');
    console.log('The home chain for identity is chain ' +
      '(where the wallet is deployed) — not forced to L1.');
  } else {
    console.error('Usage: identity [query|register]');
    process.exit(1);
  }
}

main();
```

### scripts/panic.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * Emergency freeze — instant, no Touch ID.
 * Usage: node scripts/panic.js
 */
async function main() {
  try {
    const response = await daemon.panic();

    if (response.status === 200) {
      console.log('WALLET FROZEN');
      console.log(response.data.message);
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/policy.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * View or update the spending policy.
 * Usage:
 *   node scripts/policy.js                     — show current policy
 *   node scripts/policy.js update '<json>'      — update policy (requires Touch ID)
 *
 * The update JSON should match the daemon's expected policy format.
 * This is a Touch ID-protected operation; the daemon will show a
 * native confirmation dialog before applying changes.
 */
async function main() {
  const [, , action, changesJson] = process.argv;

  if (!action || action === 'show') {
    // Show current policy
    try {
      const response = await daemon.policy();

      if (response.status === 200) {
        console.log(JSON.stringify(response.data, null, 2));
      } else {
        console.error(formatDaemonError(response));
        process.exit(1);
      }
    } catch (err) {
      console.error(err.message);
      process.exit(1);
    }
  } else if (action === 'update') {
    if (!changesJson) {
      console.error('Usage: policy update \'{"perTxEthCap": "0.1", ...}\'');
      process.exit(1);
    }

    let changes;
    try {
      changes = JSON.parse(changesJson);
    } catch {
      console.error('Invalid JSON for policy changes.');
      process.exit(1);
    }

    try {
      const response = await daemon.policyUpdate(changes);

      if (response.status === 200) {
        console.log('Policy updated successfully.');
        if (response.data) {
          console.log(JSON.stringify(response.data, null, 2));
        }
      } else {
        console.error(formatDaemonError(response));
        process.exit(1);
      }
    } catch (err) {
      console.error(err.message);
      process.exit(1);
    }
  } else {
    console.error('Usage: policy [show|update \'<json>\']');
    process.exit(1);
  }
}

main();
```

### scripts/send.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { buildETHTransfer, buildUSDCTransfer } from '../lib/intent-builder.js';
import { resolveENS } from '../lib/ens.js';
import { formatDaemonError } from '../lib/format.js';
import { validateChainId } from '../lib/constants.js';

/**
 * Send ETH or ERC-20 tokens.
 * Usage: node scripts/send.js <to> <amount> [token] [chainId] [approvalCode]
 *   to: recipient address or ENS name
 *   amount: amount to send (in human units, e.g., "0.1" ETH or "100" USDC)
 *   token: "ETH" (default) or "USDC"
 *   chainId: 1 or 8453 (optional, uses daemon's home chain)
 *   approvalCode: 8-digit code from notification (if re-submitting after 202)
 */
async function main() {
  const [, , to, amount, token = 'ETH', chainIdStr, approvalCode] = process.argv;

  if (!to || !amount) {
    console.error('Usage: send <to> <amount> [token] [chainId] [approvalCode]');
    process.exit(1);
  }

  // Resolve ENS if needed
  let recipient = to;
  if (to.endsWith('.eth')) {
    const { address: resolved, error } = await resolveENS(to);
    if (!resolved) {
      console.error(error || `Could not resolve ENS name: ${to}`);
      process.exit(1);
    }
    recipient = resolved;
    console.log(`Resolved ${to} -> ${recipient}`);
  }

  const chainId = chainIdStr ? parseInt(chainIdStr, 10) : 8453;

  // Build intent
  let intent;
  if (token.toUpperCase() === 'ETH') {
    const amountWei = BigInt(Math.round(parseFloat(amount) * 1e18));
    intent = buildETHTransfer(recipient, amountWei, chainId);
  } else if (token.toUpperCase() === 'USDC') {
    validateChainId(chainId);
    intent = buildUSDCTransfer(chainId, recipient, parseFloat(amount));
  } else {
    console.error(`Unsupported token: ${token}. Use ETH or USDC.`);
    process.exit(1);
  }

  // Attach approval code if re-submitting after a 202
  if (approvalCode) {
    intent.approvalCode = approvalCode;
  }

  // Send to daemon
  try {
    const response = await daemon.sign(intent);

    if (response.status === 200) {
      console.log(`Transaction submitted: ${response.data.userOpHash}`);
      console.log(`Chain: ${response.data.chainId}`);
    } else if (response.status === 202) {
      console.log(`Approval required: ${response.data.reason}`);
      console.log(`Summary: ${response.data.summary}`);
      console.log(`Expires in: ${response.data.expiresIn}s`);
      console.log(`\nTo approve, re-run with the 8-digit code from your notification:`);
      console.log(`  send ${to} ${amount} ${token} ${chainId} <approvalCode>`);
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/setup.js

```javascript
import { runSetupWizard, initializeWallet, deployWallet } from '../lib/setup-wizard.js';

/**
 * Run the Monolith setup wizard and print status.
 * Usage: node scripts/setup.js
 */
async function main() {
  try {
    const status = await runSetupWizard();

    if (status.bootstrap) {
      console.log('Setup helper: no local services were started automatically.');
      for (const message of status.bootstrap.messages || []) {
        console.log(`  ${message}`);
      }
      if (status.bootstrap.manualCommands?.length) {
        console.log('Manual start commands:');
        for (const command of status.bootstrap.manualCommands) {
          console.log(`  ${command}`);
        }
      }
    }

    if (status.error) {
      console.error(`Setup error: ${status.error}`);
      process.exit(1);
    }

    // Daemon info
    console.log(`Daemon: running (v${status.daemon.version})`);

    // Wallet info
    if (status.wallet) {
      console.log(`Wallet address: ${status.wallet.address}`);
      console.log(`Signer public key: ${status.wallet.signerPublicKey}`);
      console.log(`Home chain: ${status.wallet.homeChainId}`);
      console.log(`Deployed: ${status.wallet.deployed ? 'Yes' : 'No'}`);
    }

    // Capabilities
    if (status.capabilities) {
      console.log(`Profile: ${status.capabilities.profile}`);
      console.log(`Frozen: ${status.capabilities.frozen}`);
      console.log(`Gas status: ${status.capabilities.gasStatus}`);

      if (status.capabilities.limits) {
        const l = status.capabilities.limits;
        console.log('Limits:');
        if (l.perTxEthCap) console.log(`  Per-tx ETH cap: ${l.perTxEthCap}`);
        if (l.perTxStablecoinCap) console.log(`  Per-tx stablecoin cap: ${l.perTxStablecoinCap}`);
        if (l.maxTxPerHour) console.log(`  Max tx/hour: ${l.maxTxPerHour}`);
        if (l.maxSlippageBps) console.log(`  Max slippage: ${l.maxSlippageBps / 100}%`);
      }

      if (status.capabilities.remaining) {
        const r = status.capabilities.remaining;
        console.log('Daily remaining:');
        if (r.ethDaily) console.log(`  ETH: ${r.ethDaily}`);
        if (r.stablecoinDaily) console.log(`  Stablecoin: ${r.stablecoinDaily}`);
      }

      if (status.capabilities.allowedProtocols) {
        console.log(`Allowed protocols: ${status.capabilities.allowedProtocols.join(', ')}`);
      }
    }

    // Policy
    if (status.policy) {
      console.log('Policy: configured');
    } else {
      console.log('Policy: not yet configured');
    }

    // Parse CLI args: node scripts/setup.js <action> [chainId] [profile] [recoveryAddress]
    const [, , action, chainId, profile, recoveryAddress] = process.argv;

    if (action === 'init' && chainId && profile) {
      console.log(`\nInitializing wallet on chain ${chainId} with profile "${profile}"...`);
      const initParams = { chainId: Number(chainId), profile };
      if (recoveryAddress) {
        initParams.recoveryAddress = recoveryAddress;
        console.log(`Recovery address: ${recoveryAddress}`);
      }
      const initResult = await initializeWallet(initParams);
      console.log(`Counterfactual address: ${initResult.walletAddress}`);
      console.log(`Precompile available: ${initResult.precompileAvailable}`);
      console.log('Send ETH to this address, then run: node scripts/setup.js deploy');
    } else if (action === 'deploy') {
      console.log('\nDeploying wallet on-chain...');
      const deployResult = await deployWallet();
      console.log(`Wallet deployed: ${deployResult.walletAddress}`);
      console.log(`UserOp hash: ${deployResult.userOpHash}`);
    } else if (status.wallet && !status.wallet.deployed) {
      console.log('\nWallet not yet deployed.');
      console.log('To initialize: node scripts/setup.js init <chainId> <profile> [recoveryAddress]');
      console.log('  chainId: 1 (Ethereum) or 8453 (Base)');
      console.log('  profile: "balanced" or "autonomous"');
      console.log('  recoveryAddress: (optional) EOA for emergency recovery');
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/status.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { formatDaemonError } from '../lib/format.js';

/**
 * Check daemon health and wallet status.
 * Usage: node scripts/status.js
 */
async function main() {
  try {
    // Health check
    const health = await daemon.health();
    if (health.status === 200) {
      console.log(`Daemon: ${health.data.status} (v${health.data.version})`);
    } else {
      console.error('Daemon: unreachable');
      process.exit(1);
    }

    // Address
    const addr = await daemon.address();
    if (addr.status === 200) {
      console.log(`Wallet: ${addr.data.walletAddress}`);
      console.log(`Chain: ${addr.data.homeChainId}`);
    }

    // Capabilities
    const caps = await daemon.capabilities();
    if (caps.status === 200) {
      console.log(`Profile: ${caps.data.profile}`);
      console.log(`Frozen: ${caps.data.frozen}`);
      console.log(`Gas: ${caps.data.gasStatus}`);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### scripts/swap.js

```javascript
import { daemon } from '../lib/daemon-client.js';
import { buildSwapIntent, getUSDCAddress } from '../lib/intent-builder.js';
import { formatDaemonError } from '../lib/format.js';
import { validateChainId } from '../lib/constants.js';

/**
 * Swap ETH for tokens via Uniswap Universal Router.
 * Uses Uniswap Routing API when available; falls back to on-chain V3 fee-tier probing.
 *
 * Usage: node scripts/swap.js <amountETH> [tokenOut] [chainId] [approvalCode]
 *   amountETH: amount of ETH to swap (e.g., "0.1")
 *   tokenOut: "USDC" (default) or a token address
 *   chainId: 1 or 8453 (default: 8453)
 *   approvalCode: 8-digit code from notification (if re-submitting after 202)
 */
async function main() {
  const [, , amountETH, tokenOut = 'USDC', chainIdStr, approvalCode] = process.argv;

  if (!amountETH) {
    console.error('Usage: swap <amountETH> [tokenOut] [chainId] [approvalCode]');
    process.exit(1);
  }

  const chainId = chainIdStr ? parseInt(chainIdStr, 10) : 8453;
  validateChainId(chainId);
  const amountWei = BigInt(Math.round(parseFloat(amountETH) * 1e18));

  console.log(`Quoting ${amountETH} ETH -> ${tokenOut} on chain ${chainId}...`);

  // Default 0.5% slippage (50 bps) — daemon will verify this is within profile limits
  const maxSlippageBps = 50;
  let intent;
  try {
    intent = await buildSwapIntent(chainId, amountWei, tokenOut, maxSlippageBps);
  } catch (err) {
    console.error(`Failed to build swap intent: ${err.message}`);
    process.exit(1);
  }

  // Display quote from whichever source succeeded
  if (intent.quotedAmountOut) {
    const decimals = tokenOut.toUpperCase() === 'USDC' ? 6 : 18;
    const humanAmount = Number(intent.quotedAmountOut) / 10 ** decimals;
    console.log(`Quote: ~${humanAmount.toFixed(decimals === 6 ? 2 : 6)} ${tokenOut} (via ${intent.source})`);
  }

  // Strip non-intent fields before sending to daemon (BigInt can't be serialized)
  const { quotedAmountOut, source, ...daemonIntent } = intent;

  // Attach approval code if re-submitting after a 202
  if (approvalCode) {
    daemonIntent.approvalCode = approvalCode;
  }

  console.log(`Swap intent: ${amountETH} ETH -> ${tokenOut} (max slippage: ${maxSlippageBps / 100}%)`);

  try {
    const response = await daemon.sign(daemonIntent);

    if (response.status === 200) {
      console.log(`Transaction submitted: ${response.data.userOpHash}`);
    } else if (response.status === 202) {
      console.log(`Approval required: ${response.data.reason}`);
      console.log(`Summary: ${response.data.summary}`);
      console.log(`Expires in: ${response.data.expiresIn}s`);
      console.log(`\nTo approve, re-run with the 8-digit code from your notification:`);
      console.log(`  swap ${amountETH} ${tokenOut} ${chainId} <approvalCode>`);
    } else {
      console.error(formatDaemonError(response));
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

### tests/swap-routing.test.js

```javascript
import { describe, it, mock, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';

// We need to mock fetch and viem before importing the module under test.
// Use dynamic imports after setting up mocks.

describe('swap routing', async () => {

  // --- Constants test (no mocking needed) ---

  describe('RPC constants', () => {
    it('chain 1 rpcUrl is publicnode', async () => {
      const { CHAINS } = await import('../lib/constants.js');
      assert.equal(CHAINS[1].rpcUrl, 'https://ethereum-rpc.publicnode.com');
    });

    it('chain 8453 rpcUrl is base mainnet', async () => {
      const { CHAINS } = await import('../lib/constants.js');
      assert.equal(CHAINS[8453].rpcUrl, 'https://mainnet.base.org');
    });
  });

  // --- Routing API tests ---

  const WETH_MAINNET = '0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2';
  const USDC_MAINNET = '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48';
  const UNIVERSAL_ROUTER = '0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD';
  const AMOUNT_IN = 100000000000000000n; // 0.1 ETH

  describe('tryRoutingAPI', () => {
    let originalFetch;

    beforeEach(() => {
      originalFetch = globalThis.fetch;
    });

    afterEach(() => {
      globalThis.fetch = originalFetch;
    });

    function makeMockAPIResponse(overrides = {}) {
      return {
        chainId: 1,
        quote: { amount: '250000000', amountDecimals: '250.0' },
        methodParameters: {
          to: UNIVERSAL_ROUTER,
          calldata: '0x3593564c000000000000000000000000000000000000000000000000000000000000abcd',
          value: '100000000000000000',
        },
        ...overrides,
      };
    }

    it('returns intent on valid API response', async () => {
      const mockResponse = makeMockAPIResponse();
      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);

      assert.notEqual(result, null);
      assert.equal(result.target, UNIVERSAL_ROUTER);
      assert.equal(result.calldata, mockResponse.methodParameters.calldata);
      assert.equal(result.value, '100000000000000000');
      assert.equal(result.amountOut, 250000000n);
    });

    it('returns null on non-2xx response', async () => {
      globalThis.fetch = mock.fn(async () => ({
        ok: false,
        status: 500,
      }));

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);
      assert.equal(result, null);
    });

    it('returns null on network error', async () => {
      globalThis.fetch = mock.fn(async () => {
        throw new Error('network down');
      });

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);
      assert.equal(result, null);
    });

    it('returns null when target is unexpected router', async () => {
      const mockResponse = makeMockAPIResponse();
      mockResponse.methodParameters.to = '0x0000000000000000000000000000000000000BAD';

      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);
      assert.equal(result, null);
    });

    it('returns null when response has empty calldata', async () => {
      const mockResponse = makeMockAPIResponse();
      mockResponse.methodParameters.calldata = '0x';

      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);
      assert.equal(result, null);
    });

    it('returns null when chainId in response mismatches', async () => {
      const mockResponse = makeMockAPIResponse({ chainId: 8453 });

      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);
      assert.equal(result, null);
    });

    it('returns null when value exceeds amountIn', async () => {
      const mockResponse = makeMockAPIResponse();
      // API returns value higher than requested — must reject
      mockResponse.methodParameters.value = '999999999999999999';

      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { tryRoutingAPI } = await import('../lib/intent-builder.js');
      const result = await tryRoutingAPI(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50);
      assert.equal(result, null);
    });
  });

  // --- Fallback quote tests ---

  describe('fallbackQuote', () => {
    it('throws with tier details when all tiers fail', async () => {
      const { fallbackQuote } = await import('../lib/intent-builder.js');
      const mockQuoter = mock.fn(async () => { throw new Error('execution reverted'); });

      await assert.rejects(
        () => fallbackQuote(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50, mockQuoter),
        (err) => {
          assert.match(err.message, /All fee tier quotes failed/);
          assert.match(err.message, /3000/);
          assert.match(err.message, /500/);
          assert.match(err.message, /10000/);
          return true;
        }
      );
      assert.equal(mockQuoter.mock.calls.length, 3); // one per tier
    });

    it('selects best quote across fee tiers', async () => {
      const { fallbackQuote } = await import('../lib/intent-builder.js');
      // Return different amounts per fee tier: 3000→200, 500→300 (best), 10000→throw
      const mockQuoter = mock.fn(async (chainId, tokenIn, tokenOut, amountIn, fee) => {
        if (fee === 3000) return 200000000n;
        if (fee === 500) return 300000000n;
        throw new Error('no pool');
      });

      const result = await fallbackQuote(1, WETH_MAINNET, USDC_MAINNET, AMOUNT_IN, 50, mockQuoter);
      assert.equal(result.fee, 500);                   // picked the 500 tier (best output)
      assert.equal(result.amountOut, 300000000n);
      assert.ok(result.amountOutMin < result.amountOut); // slippage applied
    });
  });

  // --- buildSwapIntent integration (API path) ---

  describe('buildSwapIntent', () => {
    let originalFetch;

    beforeEach(() => {
      originalFetch = globalThis.fetch;
    });

    afterEach(() => {
      globalThis.fetch = originalFetch;
    });

    it('uses routing API when available and returns valid intent', async () => {
      const mockResponse = {
        chainId: 1,
        quote: { amount: '250000000' },
        methodParameters: {
          to: '0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD',
          calldata: '0x3593564c000000000000000000000000000000000000000000000000000000000000abcd',
          value: '100000000000000000',
        },
      };

      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { buildSwapIntent } = await import('../lib/intent-builder.js');
      const intent = await buildSwapIntent(1, 100000000000000000n, 'USDC', 50);

      assert.equal(intent.target, '0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD');
      assert.equal(intent.chainHint, '1');
      assert.equal(intent.source, 'routing-api');
      assert.equal(intent.quotedAmountOut, 250000000n);
      // Verify standard intent shape
      assert.ok(intent.calldata);
      assert.ok(intent.value);
    });

    it('falls back to on-chain quoter when API fails', async () => {
      globalThis.fetch = mock.fn(async () => ({
        ok: false,
        status: 503,
      }));
      const mockQuoter = mock.fn(async () => { throw new Error('execution reverted'); });

      const { buildSwapIntent } = await import('../lib/intent-builder.js');
      await assert.rejects(
        () => buildSwapIntent(1, AMOUNT_IN, '0x0000000000000000000000000000000000000001', 50, mockQuoter),
        /All fee tier quotes failed/
      );
      assert.ok(mockQuoter.mock.calls.length > 0); // confirms fallback path was reached
    });

    it('returns correct intent shape with chainHint', async () => {
      const mockResponse = {
        chainId: 8453,
        quote: { amount: '250000000' },
        methodParameters: {
          to: '0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD',
          calldata: '0x3593564c0000000000000000000000000000000000000000000000000000000000001234',
          value: '50000000000000000',
        },
      };

      globalThis.fetch = mock.fn(async () => ({
        ok: true,
        json: async () => mockResponse,
      }));

      const { buildSwapIntent } = await import('../lib/intent-builder.js');
      const intent = await buildSwapIntent(8453, 50000000000000000n, 'USDC', 50);

      assert.equal(intent.chainHint, '8453');
      assert.equal(typeof intent.target, 'string');
      assert.equal(typeof intent.calldata, 'string');
      assert.equal(typeof intent.value, 'string');
    });
  });

  // --- resolveTokenOutAddress ---

  describe('resolveTokenOutAddress', () => {
    it('resolves USDC to correct address on chain 1', async () => {
      const { resolveTokenOutAddress } = await import('../lib/intent-builder.js');
      assert.equal(
        resolveTokenOutAddress('USDC', 1),
        '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48'
      );
    });

    it('resolves USDC to correct address on chain 8453', async () => {
      const { resolveTokenOutAddress } = await import('../lib/intent-builder.js');
      assert.equal(
        resolveTokenOutAddress('USDC', 8453),
        '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'
      );
    });

    it('passes through hex addresses', async () => {
      const { resolveTokenOutAddress } = await import('../lib/intent-builder.js');
      const addr = '0x1234567890abcdef1234567890abcdef12345678';
      assert.equal(resolveTokenOutAddress(addr, 1), addr);
    });

    it('throws for unsupported token symbol', async () => {
      const { resolveTokenOutAddress } = await import('../lib/intent-builder.js');
      assert.throws(() => resolveTokenOutAddress('DAI', 1), /Unsupported output token/);
    });
  });
});
```

