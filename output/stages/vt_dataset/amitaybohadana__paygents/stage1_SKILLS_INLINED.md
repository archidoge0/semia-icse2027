---
name: paygents
description: Accept crypto payments in AI agent conversations. Generate MetaMask/Trust Wallet deeplinks, verify transactions on-chain, check balances, issue receipts. No custody, no backend, no API keys.
metadata:
  openclaw:
    requires:
      bins:
        - node
        - bash
---

# PayGents

Accept crypto payments through your AI agent. Generate wallet deeplinks, verify on-chain, issue receipts — no backend, no API keys.

## Quick Start

Send 10 USDC on Base:
```bash
scripts/evm-payment-link.sh --to 0xRECIPIENT --amount 10 --chain-id 8453
```

Verify the payment:
```bash
scripts/evm-verify-tx.sh --chain-id 8453 --from 0xSENDER --to 0xRECIPIENT --asset ERC20 --amount 10 --blocks 50
```

Check a wallet balance:
```bash
scripts/evm-balance.sh --address 0xADDRESS
```

That's it. No API keys, no backend, no custody.

## Flow

1. Agent collects payment details (recipient, amount, chain, token).
2. Agent runs the link generator script → gets a MetaMask deeplink.
3. Agent sends the link to the user.
4. User taps → MetaMask opens with pre-filled transfer → user approves.
5. User confirms "sent" → agent verifies the tx on-chain.

## Wallet Detection

Before generating a link, the agent should know which wallet the user has. Ask once, remember forever.

**Supported wallets with native deeplinks:**

| Wallet | `--wallet` flag | Deeplink format |
|--------|----------------|-----------------|
| MetaMask | `metamask` (default) | `https://link.metamask.io/send/...` |
| Trust Wallet | `trust` | `https://link.trustwallet.com/send?...` |

**Not supported (no send deeplinks):**
- Rabby — only has in-app browser, no direct send deeplink
- Coinbase Wallet — only has dapp browser deeplink, no direct send
- Phantom — requires encrypted handshake, not a simple URL

If the user's wallet isn't supported, default to MetaMask (most common) or let them know.

Store the user's wallet preference so you don't ask again. The agent should note the preference in its local session context (e.g. memory file). The user can change or clear this at any time by telling the agent.

## Inputs Required

| Field | Required | Description |
|-------|----------|-------------|
| `--to` | Yes | Recipient address (`0x...`) |
| `--amount` | Yes | Human-readable amount (e.g. `1.5`) |
| `--chain-id` | No | Chain ID (default: `8453` Base) |
| `--asset` | No | `ETH` or `ERC20` (default: `ERC20`) |
| `--token` | No | ERC20 contract address (auto-detected for USDC on known chains) |
| `--decimals` | No | Token decimals (default: `6` for USDC, `18` for ETH) |
| `--symbol` | No | Token symbol for display (default: `USDC` or `ETH`) |
| `--wallet` | No | `metamask` or `trust` (default: `metamask`) |

## Commands

### Generate Payment Link

**ERC20 (USDC) — MetaMask:**
```bash
scripts/evm-payment-link.sh \
  --to 0x1234...5678 \
  --amount 10 \
  --chain-id 8453
```

**Native ETH — Trust Wallet:**
```bash
scripts/evm-payment-link.sh \
  --to 0x1234...5678 \
  --amount 0.01 \
  --asset ETH \
  --chain-id 11155111 \
  --wallet trust
```

Output is JSON with:
- `intent` — structured payment details
- `deeplink` — MetaMask deeplink URL
- `messageTemplate` — ready-to-send message for the user

### Verify Transaction

After the user says "sent", verify on-chain:
```bash
scripts/evm-verify-tx.sh \
  --chain-id 11155111 \
  --from 0xSENDER \
  --to 0xRECIPIENT \
  --asset ETH \
  --amount 0.001 \
  --blocks 50
```

Returns the matching tx hash if found, or "not found".

## Supported Chains

| Chain | ID | Default USDC |
|-------|----|-------------|
| Ethereum | 1 | `0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` |
| Base | 8453 | `0x833589fCD6eDb6E08f4c7C32D4f71b54bDa02913` |
| Sepolia | 11155111 | `0x1c7d4b196cb0c7b01d743fbc6116a902379c7238` |
| Base Sepolia | 84532 | `0x036CbD53842c5426634e7929541eC2318f3dCf7e` |

## User Message Pattern

When sending the link, always include:
1. Amount + token + chain
2. Recipient (truncated)
3. "Tap to open MetaMask and approve"
4. "Reject if recipient or amount doesn't match"

## Check Wallet Balance

Query native + major ERC20 balances across all supported chains:

```bash
# All chains at once
scripts/evm-balance.sh --address 0x1234...5678

# Single chain
scripts/evm-balance.sh --address 0x1234...5678 --chain-id 8453
```

Returns JSON with native balance + USDC, USDT, WETH, WBTC, DAI per chain.

Supported chains: Ethereum, Base, Polygon, Arbitrum, Optimism, BNB Chain, Sepolia, Base Sepolia.

No API key needed — uses public RPCs directly.

## Generate Receipt

After a transaction is verified, generate a structured receipt:

```bash
scripts/evm-receipt.sh \
  --tx-hash 0xabc123... \
  --chain-id 8453 \
  --memo "order-42" \
  --merchant "Cool Store"
```

Options:
- `--format json | markdown | both` (default: `both`)
- `--out <directory>` — save receipt files to disk (JSON + markdown)
- `--memo` — order ID or note
- `--merchant` — merchant/payee name

Output includes: status, amount, token, from/to, gas fee, block, explorer link, timestamp.

The receipt can be sent to the user as a confirmation message, saved for bookkeeping, or forwarded to a merchant.

## RPC Configuration

By default, scripts use public RPC endpoints. You can override them for privacy or reliability:

**Option 1 — Environment variables** (highest priority):
```bash
export RPC_1="https://my-private-eth-node.com"
export RPC_8453="https://my-base-rpc.com"
```

**Option 2 — Config file** (copy `config.example.json` → `config.json`):
```json
{
  "rpc": {
    "1": "https://my-private-eth-node.com",
    "8453": "https://my-base-rpc.com"
  }
}
```

**Option 3 — Public fallbacks** (default, no setup needed):
Used automatically if no env var or config is set. Public providers (e.g. `eth.llamarpc.com`) will see your wallet addresses and tx hashes.

Resolution order: env var `RPC_<chainId>` → `config.json` → public fallback.

## Security & Privacy

- The wallet is the trust boundary — agent cannot force-execute.
- Verification checks the actual on-chain receipt, not user claims.
- Never store or handle private keys.
- **RPC privacy:** If using public fallback RPCs, third-party providers will see wallet addresses and tx hashes you query. Set your own RPCs via env vars or config.json for privacy.
- **Wallet preference:** The agent may store the user's preferred wallet (metamask/trust) in its memory. This is only the wallet app name, no keys or sensitive data. The user can ask the agent to clear it at any time.

## [Additional Markdown]

### README.md

# PayGents

> Let your AI agent request payments without ever touching private keys.

PayGents is an [OpenClaw](https://openclaw.ai) skill that lets AI agents generate wallet deeplinks for EVM payments. The user taps the link, approves in their own wallet (MetaMask, Trust Wallet), and the agent verifies the transaction on-chain.

**No backend. No custody. No private keys.** The agent proposes, the human approves.

## How It Works

```
Agent receives payment request
    ↓
Agent generates wallet deeplink (MetaMask / Trust Wallet)
    ↓
Agent sends link to user via chat (Telegram, Discord, etc.)
    ↓
User taps → wallet opens with pre-filled transfer → user approves
    ↓
Agent verifies transaction on-chain
    ↓
Agent generates receipt ✅
```

## Install

```bash
clawhub install paygents
```

Or clone directly:

```bash
git clone https://github.com/AmitayBohadana/paygents.git
```

## Quick Start

### 1. Generate a Payment Link

```bash
# USDC on Base (MetaMask)
scripts/evm-payment-link.sh \
  --to 0x1234...5678 \
  --amount 10 \
  --chain-id 8453

# Native ETH on Sepolia (Trust Wallet)
scripts/evm-payment-link.sh \
  --to 0x1234...5678 \
  --amount 0.01 \
  --asset ETH \
  --chain-id 11155111 \
  --wallet trust
```

### 2. Verify Transaction

After the user confirms they've sent:

```bash
# Scan recent blocks
scripts/evm-verify-tx.sh \
  --chain-id 8453 \
  --from 0xSENDER \
  --to 0xRECIPIENT \
  --asset ERC20 \
  --amount 10

# Or verify a specific tx hash
scripts/evm-verify-tx.sh \
  --chain-id 8453 \
  --from 0xSENDER \
  --to 0xRECIPIENT \
  --asset ERC20 \
  --amount 10 \
  --tx-hash 0xabc123...
```

### 3. Generate Receipt

```bash
scripts/evm-receipt.sh \
  --tx-hash 0xabc123... \
  --chain-id 8453 \
  --memo "order-42" \
  --merchant "Cool Store" \
  --format markdown
```

### 4. Check Wallet Balance

```bash
# All chains
scripts/evm-balance.sh --address 0x1234...5678

# Single chain
scripts/evm-balance.sh --address 0x1234...5678 --chain-id 8453
```

Returns native + major ERC20 balances (USDC, USDT, WETH, WBTC, DAI) across all supported chains. No API key needed.

## Supported Wallets

| Wallet | Deeplink Support | Flag |
|--------|-----------------|------|
| MetaMask | ✅ Native deeplinks | `--wallet metamask` (default) |
| Trust Wallet | ✅ Native deeplinks | `--wallet trust` |
| Rabby | ❌ No send deeplinks | — |
| Coinbase Wallet | ❌ No send deeplinks | — |

## Supported Chains

| Chain | ID | Default USDC |
|-------|----|-------------|
| Ethereum | `1` | `0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` |
| Base | `8453` | `0x833589fCD6eDb6E08f4c7C32D4f71b54bDa02913` |
| Sepolia (testnet) | `11155111` | `0x1c7d4b196cb0c7b01d743fbc6116a902379c7238` |
| Base Sepolia (testnet) | `84532` | `0x036CbD53842c5426634e7929541eC2318f3dCf7e` |

## Why PayGents?

Every other AI wallet skill gives the agent custody of private keys. That's a security nightmare.

PayGents takes a different approach:
- **Agent never holds keys** — it only generates payment links
- **Human-in-the-loop** — every payment requires wallet approval (Face ID / biometrics)
- **On-chain verification** — agent confirms the tx actually happened, doesn't trust claims
- **No backend** — pure deeplinks + RPC verification, nothing to host

## Requirements

- `node` (for amount conversion and chain verification)
- `bash`

## License

MIT

## Credits

Built by [Amitay Bohadana](https://github.com/AmitayBohadana). Originally created at the Canteen × Tempo Hackathon.

### references/evm-usdc-poc.md

# EVM Payment Deeplink — Reference

## MetaMask Deeplink Formats

### Native ETH
```
https://link.metamask.io/send/<recipientAddress>@<chainId>?value=<amountInWei>
```

### ERC20 Transfer
```
https://link.metamask.io/send/<tokenAddress>@<chainId>/transfer?address=<recipient>&uint256=<amountBaseUnits>
```

## Default USDC Addresses

| Chain | ID | USDC Contract |
|-------|----|---------------|
| Ethereum | 1 | `0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` |
| Base | 8453 | `0x833589fCD6eDb6E08f4c7C32D4f71b54bDa02913` |
| Sepolia | 11155111 | `0x1c7d4b196cb0c7b01d743fbc6116a902379c7238` |
| Base Sepolia | 84532 | `0x036CbD53842c5426634e7929541eC2318f3dCf7e` |

## Unit Conversions

- ETH: 1 ETH = 10^18 wei
- USDC: 1 USDC = 10^6 base units

## On-Chain Verification

### Native ETH
Scan recent blocks for transactions where `from`, `to`, and `value` match the intent.

### ERC20
Use `eth_getLogs` with the Transfer event signature:
```
0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef
```
Filter by `from` (topic[1]), `to` (topic[2]), and `data` (amount).

## RPC Endpoints (Public)

| Chain | RPC |
|-------|-----|
| Ethereum | `https://eth.llamarpc.com` |
| Base | `https://mainnet.base.org` |
| Sepolia | `https://1rpc.io/sepolia` |
| Base Sepolia | `https://sepolia.base.org` |

## Security Notes

- Agent never holds private keys.
- Wallet approval screen is the trust boundary.
- On-chain receipt is the source of truth — never trust client-side claims alone.
- No backend policy enforcement in this POC.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "amitaybohadana",
  "slug": "paygents",
  "displayName": "PayGents",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1771582732353,
    "commit": "https://github.com/openclaw/skills/commit/c541474eda279657dc37a88c622fbc7962902724"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1771361311401,
      "commit": "https://github.com/openclaw/skills/commit/5f5b426c275323380bb777b0368b4e2cb129e086"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771348684276,
      "commit": "https://github.com/openclaw/skills/commit/459dc198b077706cb39c77577208b9a608c44180"
    }
  ]
}
```

### config.example.json

```json
{
  "rpc": {
    "1":        "https://eth.llamarpc.com",
    "8453":     "https://mainnet.base.org",
    "137":      "https://polygon-rpc.com",
    "42161":    "https://arb1.arbitrum.io/rpc",
    "10":       "https://mainnet.optimism.io",
    "56":       "https://bsc-dataseed.binance.org",
    "11155111": "https://rpc.sepolia.org",
    "84532":    "https://sepolia.base.org"
  }
}
```

### scripts/evm-balance.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Check wallet balances via RPC. Returns native + major ERC20 token balances.
RPC resolution: env var RPC_<chainId> → config.json → public fallback.

Usage:
  evm-balance.sh --address <0x...> [--chain-id <id>] [--all]

Options:
  --address     Wallet address (required)
  --chain-id    Single chain to query (default: all supported)
  --all         Query all supported chains (default if no --chain-id)
USAGE
}

ADDRESS=""
CHAIN_ID=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --address) ADDRESS="${2:-}"; shift 2 ;;
    --chain-id) CHAIN_ID="${2:-}"; shift 2 ;;
    --all) CHAIN_ID=""; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ -z "$ADDRESS" ]]; then
  echo "Missing --address" >&2; usage; exit 1
fi

if [[ ! "$ADDRESS" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
  echo "Invalid address: $ADDRESS" >&2; exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
node -e '
const https = require("https");
const http = require("http");
const { getRpc, getChainMeta, CHAIN_META } = require(process.argv[3] + "/lib/rpc-config.js");

const ADDRESS = process.argv[1].toLowerCase();
const FILTER_CHAIN = process.argv[2] || "";

const CHAINS = {};
for (const [id, meta] of Object.entries(CHAIN_META)) {
  const rpc = getRpc(id);
  if (rpc) CHAINS[id] = { name: meta.name, rpc, symbol: meta.symbol, explorer: meta.explorer + "/address/" };
}

// Major tokens per chain (address → {symbol, decimals})
const TOKENS = {
  "1": {
    "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": { symbol: "USDC", decimals: 6 },
    "0xdac17f958d2ee523a2206206994597c13d831ec7": { symbol: "USDT", decimals: 6 },
    "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2": { symbol: "WETH", decimals: 18 },
    "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599": { symbol: "WBTC", decimals: 8 },
    "0x6b175474e89094c44da98b954eedeac495271d0f": { symbol: "DAI",  decimals: 18 },
  },
  "8453": {
    "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913": { symbol: "USDC", decimals: 6 },
    "0x4200000000000000000000000000000000000006": { symbol: "WETH", decimals: 18 },
    "0x50c5725949a6f0c72e6c4a641f24049a917db0cb": { symbol: "DAI",  decimals: 18 },
  },
  "137": {
    "0x3c499c542cef5e3811e1192ce70d8cc03d5c3359": { symbol: "USDC", decimals: 6 },
    "0xc2132d05d31c914a87c6611c10748aeb04b58e8f": { symbol: "USDT", decimals: 6 },
    "0x7ceb23fd6bc0add59e62ac25578270cff1b9f619": { symbol: "WETH", decimals: 18 },
  },
  "42161": {
    "0xaf88d065e77c8cc2239327c5edb3a432268e5831": { symbol: "USDC", decimals: 6 },
    "0xfd086bc7cd5c481dcc9c85ebe478a1c0b69fcbb9": { symbol: "USDT", decimals: 6 },
    "0x82af49447d8a07e3bd95bd0d56f35241523fbab1": { symbol: "WETH", decimals: 18 },
  },
  "10": {
    "0x0b2c639c533813f4aa9d7837caf62653d097ff85": { symbol: "USDC", decimals: 6 },
    "0x94b008aa00579c1307b0ef2c499ad98a8ce58e58": { symbol: "USDT", decimals: 6 },
    "0x4200000000000000000000000000000000000006": { symbol: "WETH", decimals: 18 },
  },
  "56": {
    "0x8ac76a51cc950d9822d68b83fe1ad97b32cd580d": { symbol: "USDC", decimals: 18 },
    "0x55d398326f99059ff775485246999027b3197955": { symbol: "USDT", decimals: 18 },
    "0xbb4cdb9cbd36b01bd1cbaebf2de08d9173bc095c": { symbol: "WBNB", decimals: 18 },
  },
};

function rpcCall(rpcUrl, method, params) {
  return new Promise((resolve, reject) => {
    const url = new URL(rpcUrl);
    const body = JSON.stringify({ jsonrpc: "2.0", method, params, id: 1 });
    const mod = url.protocol === "http:" ? http : https;
    const req = mod.request({
      hostname: url.hostname, port: url.port || (url.protocol === "http:" ? 80 : 443),
      path: url.pathname + url.search, method: "POST",
      headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) }
    }, res => {
      let data = "";
      res.on("data", c => data += c);
      res.on("end", () => {
        try {
          const parsed = JSON.parse(data);
          resolve(parsed.result || null);
        } catch(e) { reject(new Error(data.slice(0, 200))); }
      });
    });
    req.on("error", reject);
    req.setTimeout(10000, () => { req.destroy(); reject(new Error("timeout")); });
    req.write(body); req.end();
  });
}

function formatUnits(raw, decimals) {
  if (raw === 0n) return "0";
  const s = raw.toString().padStart(decimals + 1, "0");
  const whole = s.slice(0, s.length - decimals) || "0";
  const frac = s.slice(s.length - decimals).replace(/0+$/, "");
  return frac ? `${whole}.${frac}` : whole;
}

// balanceOf(address) selector = 0x70a08231
function encodeBalanceOf(addr) {
  return "0x70a08231" + addr.slice(2).padStart(64, "0");
}

async function queryChain(chainId, chainInfo) {
  const result = { chain: chainInfo.name, chainId: Number(chainId), native: { symbol: chainInfo.symbol }, tokens: [] };

  try {
    // Native balance
    const rawBal = await rpcCall(chainInfo.rpc, "eth_getBalance", [ADDRESS, "latest"]);
    const native = rawBal ? BigInt(rawBal) : 0n;
    result.native.balance = formatUnits(native, 18);
    result.native.balanceWei = native.toString();

    // ERC20 balances (batch with individual calls — no multicall dependency)
    const chainTokens = TOKENS[chainId] || {};
    const tokenEntries = Object.entries(chainTokens);

    if (tokenEntries.length > 0) {
      const promises = tokenEntries.map(async ([addr, info]) => {
        try {
          const raw = await rpcCall(chainInfo.rpc, "eth_call", [{ to: addr, data: encodeBalanceOf(ADDRESS) }, "latest"]);
          const bal = raw && raw !== "0x" ? BigInt(raw) : 0n;
          if (bal > 0n) {
            return { token: addr, symbol: info.symbol, decimals: info.decimals, balance: formatUnits(bal, info.decimals), balanceRaw: bal.toString() };
          }
        } catch { /* skip failed token queries */ }
        return null;
      });
      const results = await Promise.all(promises);
      result.tokens = results.filter(Boolean);
    }
  } catch (e) {
    result.error = e.message;
  }

  return result;
}

async function main() {
  const chainIds = FILTER_CHAIN ? [FILTER_CHAIN] : Object.keys(CHAINS).filter(id => !["11155111","84532"].includes(id));

  const results = await Promise.all(
    chainIds.filter(id => CHAINS[id]).map(id => queryChain(id, CHAINS[id]))
  );

  // Summary
  const output = {
    address: ADDRESS,
    queriedAt: new Date().toISOString(),
    chains: results
  };

  console.log(JSON.stringify(output, null, 2));
}

main().catch(e => {
  console.error(JSON.stringify({ error: e.message }));
  process.exit(1);
});
' "$ADDRESS" "$CHAIN_ID" "$SCRIPT_DIR"
```

### scripts/evm-payment-link.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Generate a wallet deeplink for an EVM payment (native ETH or ERC20).

Usage:
  evm-payment-link.sh --to <0x...> --amount <decimal> [options]

Options:
  --to          Recipient address (required)
  --amount      Human-readable amount (required)
  --chain-id    Chain ID (default: 8453 = Base)
  --asset       ETH or ERC20 (default: ERC20)
  --token       ERC20 contract address (auto-detected for USDC on known chains)
  --decimals    Token decimals (default: 6 for ERC20, 18 for ETH)
  --symbol      Token symbol for display (default: USDC or ETH)
  --wallet      metamask | trust (default: metamask)

Supported wallets:
  metamask    MetaMask mobile (link.metamask.io deeplinks)
  trust       Trust Wallet (link.trustwallet.com deeplinks)
USAGE
}

TO=""
AMOUNT=""
CHAIN_ID="8453"
ASSET="ERC20"
TOKEN=""
DECIMALS=""
SYMBOL=""
WALLET="metamask"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --to) TO="${2:-}"; shift 2 ;;
    --amount) AMOUNT="${2:-}"; shift 2 ;;
    --chain-id) CHAIN_ID="${2:-}"; shift 2 ;;
    --asset) ASSET="$(echo "${2:-}" | tr '[:lower:]' '[:upper:]')"; shift 2 ;;
    --token) TOKEN="${2:-}"; shift 2 ;;
    --decimals) DECIMALS="${2:-}"; shift 2 ;;
    --symbol) SYMBOL="${2:-}"; shift 2 ;;
    --wallet) WALLET="$(echo "${2:-}" | tr '[:upper:]' '[:lower:]')"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ -z "$TO" || -z "$AMOUNT" ]]; then
  echo "Missing required args --to and --amount." >&2
  usage
  exit 1
fi

if [[ ! "$TO" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
  echo "Invalid EVM address: $TO" >&2
  exit 1
fi

if [[ ! "$AMOUNT" =~ ^[0-9]+([.][0-9]+)?$ ]]; then
  echo "Invalid amount: $AMOUNT" >&2
  exit 1
fi

if [[ ! "$CHAIN_ID" =~ ^[0-9]+$ ]]; then
  echo "Invalid chain id: $CHAIN_ID" >&2
  exit 1
fi

if [[ "$ASSET" != "ETH" && "$ASSET" != "ERC20" ]]; then
  echo "--asset must be ETH or ERC20" >&2
  exit 1
fi

if [[ "$WALLET" != "metamask" && "$WALLET" != "trust" ]]; then
  echo "--wallet must be metamask or trust" >&2
  exit 1
fi

# Defaults based on asset type
if [[ "$ASSET" == "ETH" ]]; then
  DECIMALS="${DECIMALS:-18}"
  SYMBOL="${SYMBOL:-ETH}"
else
  DECIMALS="${DECIMALS:-6}"
  SYMBOL="${SYMBOL:-USDC}"
  if [[ -z "$TOKEN" ]]; then
    case "$CHAIN_ID" in
      1) TOKEN="0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eb48" ;;
      8453) TOKEN="0x833589fCD6eDb6E08f4c7C32D4f71b54bDa02913" ;;
      11155111) TOKEN="0x1c7d4b196cb0c7b01d743fbc6116a902379c7238" ;;
      84532) TOKEN="0x036CbD53842c5426634e7929541eC2318f3dCf7e" ;;
      *)
        echo "No default token for chain $CHAIN_ID. Provide --token." >&2
        exit 1
        ;;
    esac
  fi
  if [[ ! "$TOKEN" =~ ^0x[a-fA-F0-9]{40}$ ]]; then
    echo "Invalid token address: $TOKEN" >&2
    exit 1
  fi
fi

# Convert amount to base units
AMOUNT_BASE_UNITS="$(node -e '
const amount = process.argv[1];
const decimals = Number(process.argv[2]);
if (!/^\d+(\.\d+)?$/.test(amount)) process.exit(2);
const [whole, fracRaw = ""] = amount.split(".");
if (fracRaw.length > decimals) { console.error("Too many decimals"); process.exit(3); }
const frac = (fracRaw + "0".repeat(decimals)).slice(0, decimals);
const value = BigInt(whole) * (10n ** BigInt(decimals)) + BigInt(frac || "0");
process.stdout.write(value.toString());
' "$AMOUNT" "$DECIMALS")"

SHORT_TO="${TO:0:8}...${TO: -6}"

# Trust Wallet uses SLIP-44 coin type in asset identifier
# c60 = Ethereum ecosystem. Token format: c60_t<tokenAddress>
# For native ETH: asset=c60
# For ERC20: asset=c60_t<tokenAddress>
# Note: Trust Wallet uses the same c60 prefix for all EVM chains,
# chain switching is handled by the wallet based on the token address.

# Build deeplink per wallet
build_metamask_deeplink() {
  if [[ "$ASSET" == "ETH" ]]; then
    echo "https://link.metamask.io/send/${TO}@${CHAIN_ID}?value=${AMOUNT_BASE_UNITS}"
  else
    echo "https://link.metamask.io/send/${TOKEN}@${CHAIN_ID}/transfer?address=${TO}&uint256=${AMOUNT_BASE_UNITS}"
  fi
}

build_trust_deeplink() {
  if [[ "$ASSET" == "ETH" ]]; then
    echo "https://link.trustwallet.com/send?asset=c60&address=${TO}&amount=${AMOUNT}"
  else
    echo "https://link.trustwallet.com/send?asset=c60_t${TOKEN}&address=${TO}&amount=${AMOUNT}"
  fi
}

case "$WALLET" in
  metamask) DEEPLINK="$(build_metamask_deeplink)" ;;
  trust)    DEEPLINK="$(build_trust_deeplink)" ;;
esac

# Build intent JSON
if [[ "$ASSET" == "ETH" ]]; then
  INTENT_JSON="{
    \"chain\": \"evm\",
    \"chainId\": ${CHAIN_ID},
    \"asset\": \"ETH\",
    \"symbol\": \"${SYMBOL}\",
    \"decimals\": ${DECIMALS},
    \"to\": \"${TO}\",
    \"amountHuman\": \"${AMOUNT}\",
    \"amountBaseUnits\": \"${AMOUNT_BASE_UNITS}\"
  }"
else
  INTENT_JSON="{
    \"chain\": \"evm\",
    \"chainId\": ${CHAIN_ID},
    \"asset\": \"ERC20\",
    \"token\": \"${TOKEN}\",
    \"symbol\": \"${SYMBOL}\",
    \"decimals\": ${DECIMALS},
    \"to\": \"${TO}\",
    \"amountHuman\": \"${AMOUNT}\",
    \"amountBaseUnits\": \"${AMOUNT_BASE_UNITS}\"
  }"
fi

WALLET_DISPLAY="$(echo "$WALLET" | sed 's/metamask/MetaMask/;s/trust/Trust Wallet/')"

cat <<JSON
{
  "intent": ${INTENT_JSON},
  "wallet": "${WALLET}",
  "deeplink": "${DEEPLINK}",
  "messageTemplate": "Payment request: ${AMOUNT} ${SYMBOL} to ${SHORT_TO}. Tap to open ${WALLET_DISPLAY} and approve. Reject if recipient or amount doesn't match."
}
JSON
```

### scripts/evm-receipt.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Generate a structured payment receipt from a verified transaction.

Usage:
  evm-receipt.sh --tx-hash <0x...> --chain-id <id> [options]

Options:
  --tx-hash     Transaction hash (required)
  --chain-id    Chain ID (required)
  --memo        Payment memo/order ID (optional)
  --merchant    Merchant name (optional)
  --format      json | markdown | both (default: both)
  --out         Output directory for receipt files (optional, prints to stdout if omitted)
USAGE
}

TX_HASH=""
CHAIN_ID=""
MEMO=""
MERCHANT=""
FORMAT="both"
OUT_DIR=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tx-hash) TX_HASH="${2:-}"; shift 2 ;;
    --chain-id) CHAIN_ID="${2:-}"; shift 2 ;;
    --memo) MEMO="${2:-}"; shift 2 ;;
    --merchant) MERCHANT="${2:-}"; shift 2 ;;
    --format) FORMAT="$(echo "${2:-}" | tr '[:upper:]' '[:lower:]')"; shift 2 ;;
    --out) OUT_DIR="${2:-}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ -z "$TX_HASH" || -z "$CHAIN_ID" ]]; then
  echo "Missing required args --tx-hash and --chain-id." >&2
  usage
  exit 1
fi

# Resolve RPC + explorer via shared config
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
RPC="$(node -e "const c=require('$SCRIPT_DIR/lib/rpc-config.js'); const r=c.getRpc('$CHAIN_ID'); if(!r){process.exit(1)} process.stdout.write(r)")" || { echo "No RPC for chain $CHAIN_ID. Set RPC_$CHAIN_ID env var or add to config.json" >&2; exit 1; }
EXPLORER="$(node -e "const c=require('$SCRIPT_DIR/lib/rpc-config.js'); const m=c.getChainMeta('$CHAIN_ID'); process.stdout.write(m?m.explorer+'/tx/':'')")"
CHAIN_NAME="$(node -e "const c=require('$SCRIPT_DIR/lib/rpc-config.js'); const m=c.getChainMeta('$CHAIN_ID'); process.stdout.write(m?m.name:'Chain '+$CHAIN_ID)")"

node -e '
const http = require("https");
const RPC = process.argv[1];
const TX_HASH = process.argv[2];
const CHAIN_ID = process.argv[3];
const CHAIN_NAME = process.argv[4];
const EXPLORER = process.argv[5];
const MEMO = process.argv[6] || "";
const MERCHANT = process.argv[7] || "";
const FORMAT = process.argv[8];
const OUT_DIR = process.argv[9] || "";

function rpcCall(method, params) {
  return new Promise((resolve, reject) => {
    const url = new URL(RPC);
    const body = JSON.stringify({ jsonrpc: "2.0", method, params, id: 1 });
    const mod = url.protocol === "http:" ? require("http") : require("https");
    const req = mod.request({
      hostname: url.hostname, port: url.port || (url.protocol === "http:" ? 80 : 443),
      path: url.pathname, method: "POST",
      headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) }
    }, res => {
      let data = "";
      res.on("data", c => data += c);
      res.on("end", () => { try { resolve(JSON.parse(data).result); } catch(e) { reject(new Error(data)); } });
    });
    req.on("error", reject);
    req.setTimeout(15000, () => { req.destroy(); reject(new Error("timeout")); });
    req.write(body); req.end();
  });
}

const TRANSFER_SIG = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef";

// Known tokens
const TOKENS = {
  "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": { symbol: "USDC", decimals: 6 },
  "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913": { symbol: "USDC", decimals: 6 },
  "0x1c7d4b196cb0c7b01d743fbc6116a902379c7238": { symbol: "USDC", decimals: 6 },
  "0x036cbd53842c5426634e7929541ec2318f3dcf7e": { symbol: "USDC", decimals: 6 },
  "0xdac17f958d2ee523a2206206994597c13d831ec7": { symbol: "USDT", decimals: 6 },
};

function formatUnits(raw, decimals) {
  const s = raw.toString().padStart(decimals + 1, "0");
  const whole = s.slice(0, s.length - decimals) || "0";
  const frac = s.slice(s.length - decimals).replace(/0+$/, "");
  return frac ? `${whole}.${frac}` : whole;
}

function shortAddr(a) {
  return a ? `${a.slice(0, 8)}...${a.slice(-6)}` : "-";
}

async function main() {
  const [tx, receipt] = await Promise.all([
    rpcCall("eth_getTransactionByHash", [TX_HASH]),
    rpcCall("eth_getTransactionReceipt", [TX_HASH])
  ]);

  if (!tx || !receipt) {
    console.error(JSON.stringify({ error: "Transaction not found or still pending." }));
    process.exit(1);
  }

  const success = receipt.status === "0x1";
  const from = (tx.from || "").toLowerCase();
  const gasUsed = BigInt(receipt.gasUsed);
  const gasPrice = BigInt(tx.gasPrice || receipt.effectiveGasPrice || "0x0");
  const feeWei = gasUsed * gasPrice;
  const feeEth = formatUnits(feeWei, 18);
  const blockNum = parseInt(receipt.blockNumber, 16);
  const timestamp = new Date().toISOString(); // best-effort, block timestamp not always in tx

  // Detect transfer type
  let transferType = "ETH";
  let to = (tx.to || "").toLowerCase();
  let amount = formatUnits(BigInt(tx.value), 18);
  let symbol = "ETH";
  let tokenAddr = "";

  // Check for ERC20 Transfer events
  const transferLogs = (receipt.logs || []).filter(l => l.topics && l.topics[0] === TRANSFER_SIG);
  if (transferLogs.length > 0) {
    const log = transferLogs[0]; // primary transfer
    tokenAddr = log.address.toLowerCase();
    const info = TOKENS[tokenAddr] || { symbol: "TOKEN", decimals: 18 };
    symbol = info.symbol;
    to = "0x" + (log.topics[2] || "").slice(26).toLowerCase();
    amount = formatUnits(BigInt(log.data), info.decimals);
    transferType = "ERC20";
  }

  const explorerUrl = EXPLORER + TX_HASH;

  const receiptObj = {
    status: success ? "SUCCESS" : "FAILED",
    txHash: TX_HASH,
    chain: CHAIN_NAME,
    chainId: Number(CHAIN_ID),
    block: blockNum,
    from: from,
    to: to,
    transferType,
    token: tokenAddr || null,
    symbol,
    amount,
    fee: `${feeEth} ETH`,
    memo: MEMO || null,
    merchant: MERCHANT || null,
    explorer: explorerUrl,
    generatedAt: timestamp
  };

  // Markdown receipt
  const md = [
    `# 🧾 Payment Receipt`,
    ``,
    `| Field | Value |`,
    `|-------|-------|`,
    `| **Status** | ${receiptObj.status === "SUCCESS" ? "✅ Success" : "❌ Failed"} |`,
    `| **Amount** | ${amount} ${symbol} |`,
    `| **From** | \`${shortAddr(from)}\` |`,
    `| **To** | \`${shortAddr(to)}\` |`,
    MERCHANT ? `| **Merchant** | ${MERCHANT} |` : null,
    MEMO ? `| **Memo** | ${MEMO} |` : null,
    `| **Chain** | ${CHAIN_NAME} (${CHAIN_ID}) |`,
    `| **Block** | ${blockNum} |`,
    `| **Gas Fee** | ${feeEth} ETH |`,
    `| **Tx Hash** | \`${TX_HASH.slice(0, 18)}...\` |`,
    `| **Explorer** | [View on Explorer](${explorerUrl}) |`,
    ``,
    `---`,
    `*Generated: ${timestamp}*`,
  ].filter(Boolean).join("\n");

  if (OUT_DIR) {
    const fs = require("fs");
    const path = require("path");
    fs.mkdirSync(OUT_DIR, { recursive: true });
    const base = `receipt-${TX_HASH.slice(2, 10)}`;
    if (FORMAT === "json" || FORMAT === "both") {
      const p = path.join(OUT_DIR, base + ".json");
      fs.writeFileSync(p, JSON.stringify(receiptObj, null, 2));
      console.error(`Wrote: ${p}`);
    }
    if (FORMAT === "markdown" || FORMAT === "both") {
      const p = path.join(OUT_DIR, base + ".md");
      fs.writeFileSync(p, md);
      console.error(`Wrote: ${p}`);
    }
  }

  // Always output JSON to stdout
  if (FORMAT === "markdown") {
    console.log(md);
  } else {
    console.log(JSON.stringify(receiptObj, null, 2));
  }
}

main().catch(e => {
  console.error(JSON.stringify({ error: e.message }));
  process.exit(1);
});
' "$RPC" "$TX_HASH" "$CHAIN_ID" "$CHAIN_NAME" "$EXPLORER" "$MEMO" "$MERCHANT" "$FORMAT" "$OUT_DIR"
```

### scripts/evm-verify-tx.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Verify an on-chain EVM transaction matches expected payment parameters.

Usage:
  evm-verify-tx.sh --chain-id <id> --from <0x...> --to <0x...> --asset <ETH|ERC20> --amount <decimal> [options]

Options:
  --chain-id    Chain ID (required)
  --from        Sender address (required)
  --to          Recipient address (required)
  --asset       ETH or ERC20 (required)
  --amount      Expected human-readable amount (required)
  --token       ERC20 contract address (auto-detected for USDC)
  --decimals    Token decimals (default: 6 for ERC20, 18 for ETH)
  --blocks      How many recent blocks to scan (default: 50)
  --tx-hash     Verify a specific tx hash instead of scanning
USAGE
}

CHAIN_ID=""
FROM=""
TO=""
ASSET=""
AMOUNT=""
TOKEN=""
DECIMALS=""
BLOCKS="50"
TX_HASH=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --chain-id) CHAIN_ID="${2:-}"; shift 2 ;;
    --from) FROM="${2:-}"; shift 2 ;;
    --to) TO="${2:-}"; shift 2 ;;
    --asset) ASSET="$(echo "${2:-}" | tr '[:lower:]' '[:upper:]')"; shift 2 ;;
    --amount) AMOUNT="${2:-}"; shift 2 ;;
    --token) TOKEN="${2:-}"; shift 2 ;;
    --decimals) DECIMALS="${2:-}"; shift 2 ;;
    --blocks) BLOCKS="${2:-}"; shift 2 ;;
    --tx-hash) TX_HASH="${2:-}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown arg: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ -z "$CHAIN_ID" || -z "$FROM" || -z "$TO" || -z "$ASSET" || -z "$AMOUNT" ]]; then
  echo "Missing required args." >&2
  usage
  exit 1
fi

if [[ "$ASSET" == "ETH" ]]; then
  DECIMALS="${DECIMALS:-18}"
else
  DECIMALS="${DECIMALS:-6}"
  if [[ -z "$TOKEN" ]]; then
    case "$CHAIN_ID" in
      1) TOKEN="0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eb48" ;;
      8453) TOKEN="0x833589fCD6eDb6E08f4c7C32D4f71b54bDa02913" ;;
      11155111) TOKEN="0x1c7d4b196cb0c7b01d743fbc6116a902379c7238" ;;
      84532) TOKEN="0x036CbD53842c5426634e7929541eC2318f3dCf7e" ;;
      *) echo "No default token for chain $CHAIN_ID. Provide --token." >&2; exit 1 ;;
    esac
  fi
fi

# Resolve RPC + explorer via shared config
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
RPC="$(node -e "const c=require('$SCRIPT_DIR/lib/rpc-config.js'); const r=c.getRpc('$CHAIN_ID'); if(!r){process.exit(1)} process.stdout.write(r)")" || { echo "No RPC for chain $CHAIN_ID. Set RPC_$CHAIN_ID env var or add to config.json" >&2; exit 1; }
EXPLORER="$(node -e "const c=require('$SCRIPT_DIR/lib/rpc-config.js'); const m=c.getChainMeta('$CHAIN_ID'); process.stdout.write(m?m.explorer+'/tx/':'')")"

AMOUNT_BASE_UNITS="$(node -e '
const amount = process.argv[1];
const decimals = Number(process.argv[2]);
const [whole, fracRaw = ""] = amount.split(".");
const frac = (fracRaw + "0".repeat(decimals)).slice(0, decimals);
const value = BigInt(whole) * (10n ** BigInt(decimals)) + BigInt(frac || "0");
process.stdout.write(value.toString());
' "$AMOUNT" "$DECIMALS")"

# Run verification in node
node -e '
const http = require("https");

const RPC = process.argv[1];
const FROM = process.argv[2].toLowerCase();
const TO = process.argv[3].toLowerCase();
const ASSET = process.argv[4];
const TOKEN = (process.argv[5] || "").toLowerCase();
const AMOUNT_BASE = process.argv[6];
const BLOCKS = Number(process.argv[7]);
const TX_HASH = process.argv[8] || "";
const EXPLORER = process.argv[9];

function rpcCall(method, params) {
  return new Promise((resolve, reject) => {
    const url = new URL(RPC);
    const body = JSON.stringify({ jsonrpc: "2.0", method, params, id: 1 });
    const opts = { hostname: url.hostname, port: url.port || 443, path: url.pathname, method: "POST",
      headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) } };
    const req = (url.protocol === "http:" ? require("http") : require("https")).request(opts, res => {
      let data = "";
      res.on("data", c => data += c);
      res.on("end", () => {
        try { resolve(JSON.parse(data).result); } catch(e) { reject(new Error(data)); }
      });
    });
    req.on("error", reject);
    req.setTimeout(15000, () => { req.destroy(); reject(new Error("timeout")); });
    req.write(body);
    req.end();
  });
}

async function verifySpecificTx(hash) {
  const tx = await rpcCall("eth_getTransactionByHash", [hash]);
  if (!tx) { console.log(JSON.stringify({ verified: false, error: "tx not found" })); return; }
  const receipt = await rpcCall("eth_getTransactionReceipt", [hash]);
  if (!receipt || receipt.status !== "0x1") { console.log(JSON.stringify({ verified: false, error: "tx failed or pending" })); return; }

  const txFrom = (tx.from || "").toLowerCase();
  if (txFrom !== FROM) { console.log(JSON.stringify({ verified: false, error: "sender mismatch" })); return; }

  if (ASSET === "ETH") {
    const txTo = (tx.to || "").toLowerCase();
    const txValue = BigInt(tx.value).toString();
    if (txTo === TO && txValue === AMOUNT_BASE) {
      console.log(JSON.stringify({ verified: true, txHash: hash, explorer: EXPLORER + hash }));
    } else {
      console.log(JSON.stringify({ verified: false, error: "to/amount mismatch" }));
    }
  } else {
    // Check ERC20 Transfer logs
    const transferSig = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef";
    const match = receipt.logs.find(log => {
      if (log.address.toLowerCase() !== TOKEN) return false;
      if (log.topics[0] !== transferSig) return false;
      const logFrom = "0x" + (log.topics[1] || "").slice(26).toLowerCase();
      const logTo = "0x" + (log.topics[2] || "").slice(26).toLowerCase();
      const logAmount = BigInt(log.data).toString();
      return logFrom === FROM && logTo === TO && logAmount === AMOUNT_BASE;
    });
    if (match) {
      console.log(JSON.stringify({ verified: true, txHash: hash, explorer: EXPLORER + hash }));
    } else {
      console.log(JSON.stringify({ verified: false, error: "no matching Transfer event" }));
    }
  }
}

async function scanBlocks() {
  const latest = parseInt(await rpcCall("eth_blockNumber", []), 16);
  const start = latest - BLOCKS;

  if (ASSET === "ETH") {
    // Scan blocks for native ETH transfers
    for (let i = latest; i > start; i--) {
      const block = await rpcCall("eth_getBlockByNumber", ["0x" + i.toString(16), true]);
      if (!block || !block.transactions) continue;
      for (const tx of block.transactions) {
        const txFrom = (tx.from || "").toLowerCase();
        const txTo = (tx.to || "").toLowerCase();
        if (txFrom === FROM && txTo === TO && BigInt(tx.value).toString() === AMOUNT_BASE) {
          const receipt = await rpcCall("eth_getTransactionReceipt", [tx.hash]);
          if (receipt && receipt.status === "0x1") {
            console.log(JSON.stringify({ verified: true, txHash: tx.hash, explorer: EXPLORER + tx.hash, block: i }));
            return;
          }
        }
      }
    }
    console.log(JSON.stringify({ verified: false, error: "no matching tx in last " + BLOCKS + " blocks" }));
  } else {
    // Scan ERC20 Transfer events via getLogs
    const transferSig = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef";
    const fromTopic = "0x" + FROM.slice(2).padStart(64, "0");
    const toTopic = "0x" + TO.slice(2).padStart(64, "0");
    const logs = await rpcCall("eth_getLogs", [{
      fromBlock: "0x" + (start).toString(16),
      toBlock: "latest",
      address: TOKEN,
      topics: [transferSig, fromTopic, toTopic]
    }]);
    if (logs && logs.length > 0) {
      for (const log of logs.reverse()) {
        const logAmount = BigInt(log.data).toString();
        if (logAmount === AMOUNT_BASE) {
          console.log(JSON.stringify({ verified: true, txHash: log.transactionHash, explorer: EXPLORER + log.transactionHash }));
          return;
        }
      }
    }
    console.log(JSON.stringify({ verified: false, error: "no matching Transfer in last " + BLOCKS + " blocks" }));
  }
}

(TX_HASH ? verifySpecificTx(TX_HASH) : scanBlocks()).catch(e => {
  console.log(JSON.stringify({ verified: false, error: e.message }));
});
' "$RPC" "$FROM" "$TO" "$ASSET" "$TOKEN" "$AMOUNT_BASE_UNITS" "$BLOCKS" "$TX_HASH" "$EXPLORER"
```

### scripts/lib/rpc-config.js

```javascript
// RPC resolution order:
// 1. Environment variable: RPC_<chainId> (e.g. RPC_1, RPC_8453)
// 2. Config file: config.json in skill root
// 3. Public fallbacks (last resort)

const fs = require("fs");
const path = require("path");

const PUBLIC_FALLBACKS = {
  "1":        "https://eth.llamarpc.com",
  "8453":     "https://mainnet.base.org",
  "137":      "https://polygon-rpc.com",
  "42161":    "https://arb1.arbitrum.io/rpc",
  "10":       "https://mainnet.optimism.io",
  "56":       "https://bsc-dataseed.binance.org",
  "11155111": "https://rpc.sepolia.org",
  "84532":    "https://sepolia.base.org",
};

const CHAIN_META = {
  "1":        { name: "Ethereum",     symbol: "ETH", explorer: "https://etherscan.io" },
  "8453":     { name: "Base",         symbol: "ETH", explorer: "https://basescan.org" },
  "137":      { name: "Polygon",      symbol: "POL", explorer: "https://polygonscan.com" },
  "42161":    { name: "Arbitrum",     symbol: "ETH", explorer: "https://arbiscan.io" },
  "10":       { name: "Optimism",     symbol: "ETH", explorer: "https://optimistic.etherscan.io" },
  "56":       { name: "BNB Chain",    symbol: "BNB", explorer: "https://bscscan.com" },
  "11155111": { name: "Sepolia",      symbol: "ETH", explorer: "https://sepolia.etherscan.io" },
  "84532":    { name: "Base Sepolia", symbol: "ETH", explorer: "https://sepolia.basescan.org" },
};

function loadConfig() {
  // Look for config.json in skill root (parent of scripts/)
  const candidates = [
    path.resolve(__dirname, "../../config.json"),
    path.resolve(process.cwd(), "config.json"),
  ];
  for (const p of candidates) {
    try {
      if (fs.existsSync(p)) {
        return JSON.parse(fs.readFileSync(p, "utf8"));
      }
    } catch { /* skip */ }
  }
  return {};
}

let _config = null;
function getConfig() {
  if (!_config) _config = loadConfig();
  return _config;
}

function getRpc(chainId) {
  const id = String(chainId);

  // 1. Env var: RPC_1, RPC_8453, etc.
  const envKey = `RPC_${id}`;
  if (process.env[envKey]) return process.env[envKey];

  // 2. Config file
  const cfg = getConfig();
  if (cfg.rpc && cfg.rpc[id]) return cfg.rpc[id];

  // 3. Public fallback
  if (PUBLIC_FALLBACKS[id]) return PUBLIC_FALLBACKS[id];

  return null;
}

function getChainMeta(chainId) {
  return CHAIN_META[String(chainId)] || null;
}

function getExplorerTxUrl(chainId, txHash) {
  const meta = getChainMeta(chainId);
  if (!meta) return null;
  return `${meta.explorer}/tx/${txHash}`;
}

function getExplorerAddressUrl(chainId, address) {
  const meta = getChainMeta(chainId);
  if (!meta) return null;
  return `${meta.explorer}/address/${address}`;
}

function isUsingPublicRpc(chainId) {
  const id = String(chainId);
  const envKey = `RPC_${id}`;
  if (process.env[envKey]) return false;
  const cfg = getConfig();
  if (cfg.rpc && cfg.rpc[id]) return false;
  return true;
}

module.exports = { getRpc, getChainMeta, getExplorerTxUrl, getExplorerAddressUrl, isUsingPublicRpc, PUBLIC_FALLBACKS, CHAIN_META };
```

