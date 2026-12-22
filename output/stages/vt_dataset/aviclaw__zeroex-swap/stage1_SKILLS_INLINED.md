# ZeroEx Swap Skill

⚠️ **SECURITY WARNING:** This skill involves real funds. Review all parameters before executing swaps.

## Install
```bash
cd skills/zeroex-swap
npm install
```

## Required Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `ZEROEX_API_KEY` | Get from https://dashboard.0x.org/ | Yes |
| `PRIVATE_KEY` | Wallet private key (hex, without 0x prefix) | Yes |
| `RPC_URL` | RPC endpoint for chain (optional, defaults provided) | No |

**Declared required env vars:** `ZEROEX_API_KEY`, `PRIVATE_KEY`

```bash
export ZEROEX_API_KEY="your-0x-api-key"
export PRIVATE_KEY="your-private-key-hex"
export RPC_URL="https://mainnet.base.org"  # optional
```

## Usage

### Get Price Quote
```bash
node quote.js --sell USDC --buy WETH --amount 1 --chain base
```

### Execute Swap (sell → buy)
```bash
node swap.js --sell USDC --buy WETH --amount 1 --chain base
```

### Execute Swap (buy example)
```bash
node swap.js --sell WETH --buy USDC --amount 0.01 --chain base
```

## Trade History

### getSwapTrades
```bash
curl -s "https://api.0x.org/trade-analytics/swap?chainId=8453&taker=0xYOUR_WALLET" \
  -H "0x-api-key: $ZEROEX_API_KEY" \
  -H "0x-version: v2"
```

### getGaslessTrades
```bash
curl -s "https://api.0x.org/trade-analytics/gasless?chainId=8453&taker=0xYOUR_WALLET" \
  -H "0x-api-key: $ZEROEX_API_KEY" \
  -H "0x-version: v2"
```

## Gasless Swap (Meta-transaction)

**Flow:**
1. Get gasless quote
2. Sign EIP-712 payload
3. Submit meta-tx

### 1) Get gasless quote
```bash
curl -s "https://api.0x.org/gasless/quote?sellToken=USDC&buyToken=WETH&sellAmount=1000000&chainId=8453&taker=0xYOUR_WALLET" \
  -H "0x-api-key: $ZEROEX_API_KEY" \
  -H "0x-version: v2"
```

### 2) Sign EIP-712 (use viem)
```js
// use viem to sign quote.trade.eip712
await client.signTypedData({
  domain: quote.trade.eip712.domain,
  types: quote.trade.eip712.types,
  message: quote.trade.eip712.message,
  primaryType: quote.trade.eip712.primaryType
});
```

### 3) Submit
```bash
curl -s -X POST "https://api.0x.org/gasless/submit" \
  -H "0x-api-key: $ZEROEX_API_KEY" \
  -H "0x-version: v2" \
  -H "Content-Type: application/json" \
  -d '{"trade": {"type":"settler_metatransaction","eip712": {"domain": {"name": "Settler", "chainId": 8453, "verifyingContract": "0x..."},"types": {...},"message": {...},"primaryType":"..."},"signature": {"v": 27, "r": "0x...", "s": "0x...", "signatureType": 2}}}'
```

## Security Best Practices

- Use a dedicated hot wallet
- Set slippage protection
- Approve exact amounts only
- Use your own RPC via `RPC_URL`


## [Additional Markdown]

### README.md

# 0x Swap Skill

Secure ERC‑20 swaps via 0x Swap API.

## Files
- `SKILL.md` — agent skill instructions
- `quote.js` — fetch quotes
- `swap.js` — execute swaps
- `package.json` — dependencies

## Setup
```bash
npm install
export ZEROEX_API_KEY="your-0x-api-key"
export PRIVATE_KEY="your-private-key-hex"
export RPC_URL="https://mainnet.base.org"  # optional
```

## Usage
```bash
node quote.js --sell USDC --buy WETH --amount 1 --chain base
node swap.js  --sell USDC --buy WETH --amount 1 --chain base
```

## Security
- Use a dedicated hot wallet
- Set slippage protection
- Approve exact amounts only


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aviclaw",
  "slug": "zeroex-swap",
  "displayName": "ZeroEx Swap",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771653189172,
    "commit": "https://github.com/openclaw/skills/commit/01038620b822269a9ea1dbd331faaa37f061a8dc"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "0x-swap",
  "version": "1.0.0",
  "description": "0x Swap API integration for token swaps",
  "main": "quote.js",
  "type": "module",
  "scripts": {
    "quote": "node quote.js",
    "swap": "node swap.js"
  },
  "dependencies": {
    "axios": "^1.7.0",
    "ethers": "^6.13.0",
    "viem": "^2.19.0"
  }
}
```

### quote.js

```javascript
#!/usr/bin/env node
/**
 * 0x Swap API - Get Quote (v2 API)
 * Usage: node quote.js --sell WETH --buy USDC --amount 0.01 --chain base
 */

import axios from 'axios';
import { ethers } from 'ethers';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// Chain ID mapping
const CHAINS = {
  ethereum: 1,
  base: 8453,
  polygon: 137,
  arbitrum: 42161,
  optimism: 10,
  sepolia: 11155111,
  'base-sepolia': 84532
};

// Token addresses (canonical)
const TOKENS = {
  1: {
    WETH: '0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2',
    USDC: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
    DAI: '0x6B175474E89094C44Da98b954EedeAC495271d0F'
  },
  8453: {
    WETH: '0x4200000000000000000000000000000000000006',
    USDC: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    DAI: '0x50c5725949A6F0C72E6C4a641F24049A917DB0Cb'
  },
  137: {
    WETH: '0x7ceB23fD6bC0adD59E62ac25578270cFf1b2f96f',
    USDC: '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174',
    DAI: '0x53E0bca35eC356BD5ddDFEbdD1Fc0fD03FaBad39'
  },
  42161: {
    WETH: '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1',
    USDC: '0xaf88d065d77C72cE3972fD2c2bC7f8ce0C12c21c',
    DAI: '0xDA10009cBd5D07dd0CeCc66161FC93D7c9000da1'
  },
  10: {
    WETH: '0x4200000000000000000000000000000000000006',
    USDC: '0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85',
    DAI: '0xDA10009cBd5D07dd0CeCc66161FC93D7c9000da1'
  }
};

function getApiKey() {
  const key = process.env.ZEROEX_API_KEY;
  if (!key) {
    throw new Error('ZEROEX_API_KEY environment variable required. Get from https://dashboard.0x.org/');
  }
  return key;
}

function getTokenAddress(chainId, symbol) {
  const addr = TOKENS[chainId]?.[symbol.toUpperCase()];
  if (addr) return addr;
  
  // If not a known token, assume it's already an address
  if (symbol.startsWith('0x')) return symbol;
  
  throw new Error(`Unknown token: ${symbol} on chain ${chainId}`);
}

async function getQuote(params) {
  const apiKey = getApiKey();
  if (!apiKey) {
    throw new Error('ZEROEX_API_KEY required. Get from https://dashboard.0x.org/');
  }
  
  const { sellToken, buyToken, amount, chain, taker } = params;
  
  const chainId = CHAINS[chain.toLowerCase()];
  if (!chainId) {
    throw new Error(`Unsupported chain: ${chain}. Supported: ${Object.keys(CHAINS).join(', ')}`);
  }
  
  const sellAddr = getTokenAddress(chainId, sellToken);
  const buyAddr = getTokenAddress(chainId, buyToken);
  
  // Determine decimals based on token
  const isEth = sellToken.toUpperCase() === 'ETH';
  const decimals = isEth ? 18 : 6;
  const sellAmount = ethers.parseUnits(amount.toString(), decimals).toString();
  
  // Use v2 API with Permit2
  const url = `https://api.0x.org/swap/permit2/quote?${new URLSearchParams({
    sellToken: sellAddr,
    buyToken: buyAddr,
    sellAmount,
    chainId: chainId.toString(),
    ...(taker && { taker })
  })}`;
  
  console.log(`Fetching quote from 0x API v2...`);
  console.log(`Chain: ${chain} (${chainId})`);
  console.log(`Sell: ${amount} ${sellToken} -> ${sellAddr}`);
  console.log(`Buy: ${buyToken}`);
  
  try {
    const response = await axios.get(url, {
      headers: { 
        '0x-api-key': apiKey,
        '0x-version': 'v2'
      }
    });
    
    const data = response.data;
    
    console.log('\n=== Quote Results ===');
    console.log(`Price: 1 ${sellToken} = ${Number(data.buyAmount) / Number(data.sellAmount) * (10**(sellToken.toUpperCase() === 'ETH' ? 18 : 6))} ${buyToken}`);
    console.log(`Sell: ${ethers.formatUnits(data.sellAmount, decimals)} ${sellToken}`);
    console.log(`Buy: ${ethers.formatUnits(data.buyAmount, buyToken.toUpperCase() === 'ETH' ? 18 : 6)} ${buyToken}`);
    console.log(`Min buy: ${ethers.formatUnits(data.minBuyAmount, buyToken.toUpperCase() === 'ETH' ? 18 : 6)} ${buyToken}`);
    console.log(`Gas estimate: ${data.gas} units`);
    console.log(`\nTo address: ${data.to}`);
    console.log(`Permit2 data: ${data.permit2 ? 'Included (gasless approval)' : 'Not included'}`);
    
    if (data.issues?.balance?.actual === '0') {
      console.log(`\n⚠️ Warning: Insufficient balance for swap!`);
    }
    if (data.issues?.allowance?.actual === '0') {
      console.log(`⚠️ Warning: Allowance not set. Run approve.js first.`);
    }
    
    return data;
  } catch (err) {
    if (err.response?.data) {
      console.error('API Error:', JSON.stringify(err.response.data, null, 2));
    } else {
      console.error('Error:', err.message);
    }
    throw err;
  }
}

// CLI
const args = process.argv.slice(2);
const params = {};
for (let i = 0; i < args.length; i += 2) {
  const key = args[i].replace('--', '');
  params[key] = args[i + 1];
}

if (!params.sell || !params.buy || !params.amount || !params.chain) {
  console.log('Usage: node quote.js --sell WETH --buy USDC --amount 0.01 --chain base [--taker WALLET]');
  console.log('\nSupported chains:', Object.keys(CHAINS).join(', '));
  console.log('Known tokens: WETH, USDC, DAI');
  console.log('\nExample: node quote.js --sell USDC --buy WETH --amount 1 --chain base --taker 0x...');
  process.exit(1);
}

getQuote(params).catch(e => process.exit(1));
```

### swap.js

```javascript
#!/usr/bin/env node
/**
 * 0x Swap API - Execute Swap
 * Usage: node swap.js --sell WETH --buy USDC --amount 0.01 --chain base
 * 
 * Required environment variables:
 * - ZEROEX_API_KEY: Get from https://dashboard.0x.org/
 * - PRIVATE_KEY: Wallet private key (hex without 0x prefix)
 */

import axios from 'axios';
import { ethers } from 'ethers';

const CHAINS = {
  ethereum: 1,
  base: 8453,
  polygon: 137,
  arbitrum: 42161,
  optimism: 10,
  'base-sepolia': 84532
};

const TOKENS = {
  8453: {
    WETH: '0x4200000000000000000000000000000000000006',
    USDC: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'
  },
  1: {
    WETH: '0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2',
    USDC: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48'
  }
};

function getPrivateKey() {
  const key = process.env.PRIVATE_KEY || process.env.ZEROEX_PRIVATE_KEY;
  if (!key) {
    throw new Error('PRIVATE_KEY environment variable required');
  }
  // Remove 0x prefix if present
  return key.startsWith('0x') ? key.slice(2) : key;
}

function getApiKey() {
  const key = process.env.ZEROEX_API_KEY;
  if (!key) {
    throw new Error('ZEROEX_API_KEY environment variable required. Get from https://dashboard.0x.org/');
  }
  return key;
}

function getTokenAddress(chainId, symbol) {
  const addr = TOKENS[chainId]?.[symbol.toUpperCase()];
  if (addr) return addr;
  if (symbol.startsWith('0x')) return symbol;
  throw new Error(`Unknown token: ${symbol}`);
}

function getRpcUrl(chain) {
  // Use custom RPC if provided
  if (process.env.RPC_URL) return process.env.RPC_URL;
  
  const rpcs = {
    base: 'https://mainnet.base.org',
    'base-sepolia': 'https://sepolia.base.org',
    ethereum: 'https://eth.llamarpc.com',
    polygon: 'https://polygon.llamarpc.com',
    arbitrum: 'https://arb1.arbitrum.io/rpc',
    optimism: 'https://mainnet.optimism.io'
  };
  return rpcs[chain.toLowerCase()] || rpcs.base;
}

async function executeSwap(params) {
  const privateKey = getPrivateKey();
  const apiKey = getApiKey();
  
  const { sell, buy, amount, chain } = params;
  
  const chainId = CHAINS[chain.toLowerCase()];
  if (!chainId) throw new Error(`Unsupported chain: ${chain}`);
  
  const sellAddr = getTokenAddress(chainId, sell);
  const buyAddr = getTokenAddress(chainId, buy);
  
  const provider = new ethers.JsonRpcProvider(getRpcUrl(chain));
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log(`Wallet: ${wallet.address}`);
  console.log(`Chain: ${chain} (${chainId})`);
  console.log(`Selling: ${amount} ${sell}`);
  
  // Get quote
  const decimals = sell.toUpperCase() === 'ETH' ? 18 : 6;
  const sellAmount = ethers.parseUnits(amount.toString(), decimals).toString();
  
  const quoteUrl = `https://api.0x.org/swap/v1/quote?${new URLSearchParams({
    sellToken: sellAddr,
    buyToken: buyAddr,
    sellAmount,
    chainId: chainId.toString(),
    takerAddress: wallet.address
  })}`;
  
  console.log('\nFetching quote...');
  const quoteRes = await axios.get(quoteUrl, { headers: { '0x-api-key': apiKey } });
  const quote = quoteRes.data;
  
  console.log(`Quote: 1 ${sell} = ${quote.price} ${buy}`);
  console.log(`Buy amount: ${quote.buyAmount}`);
  
  // Check balance
  if (sell.toUpperCase() !== 'ETH') {
    const token = new ethers.Contract(sellAddr, [
      'function balanceOf(address) view returns (uint256)',
      'function decimals() view returns (uint8)',
      'function approve(address, uint256) returns (bool)'
    ], provider);
    const bal = await token.balanceOf(wallet.address);
    console.log(`\nToken balance: ${ethers.formatUnits(bal, decimals)} ${sell}`);
    
    if (BigInt(sellAmount) > bal) {
      throw new Error('Insufficient token balance');
    }
    
    // Check and set allowance - exact amount only!
    const allowance = await token.allowance(wallet.address, quote.to);
    console.log(`Current allowance: ${allowance}`);
    
    if (BigInt(allowance) < BigInt(sellAmount)) {
      console.log('\nSetting allowance (exact amount)...');
      // Approve only what we need - security best practice
      const approveTx = await token.approve(quote.to, sellAmount);
      await approveTx.wait();
      console.log(`Approved! TX: ${approveTx.hash}`);
    }
  } else {
    const bal = await provider.getBalance(wallet.address);
    console.log(`\nETH balance: ${ethers.formatEther(bal)} ETH`);
  }
  
  // Execute
  console.log('\nExecuting swap...');
  const tx = {
    to: quote.to,
    data: quote.data,
    value: quote.value || '0',
    gasLimit: quote.gas || '250000'
  };
  
  const resp = await wallet.sendTransaction(tx);
  console.log(`\nTransaction submitted: ${resp.hash}`);
  console.log('Waiting for confirmation...');
  
  const receipt = await resp.wait();
  console.log(`\n✅ Swap complete! Block: ${receipt.blockNumber}`);
  console.log(`Transaction: https://basescan.org/tx/${resp.hash}`);
  
  return receipt;
}

const args = process.argv.slice(2);
const params = {};
for (let i = 0; i < args.length; i += 2) {
  const key = args[i].replace('--', '');
  params[key] = args[i + 1];
}

if (!params.sell || !params.buy || !params.amount || !params.chain) {
  console.log('Usage: node swap.js --sell WETH --buy USDC --amount 0.01 --chain base');
  console.log('Supported chains: base, ethereum, polygon, arbitrum, optimism');
  console.log('\nEnvironment variables:');
  console.log('  ZEROEX_API_KEY: Get from https://dashboard.0x.org/');
  console.log('  PRIVATE_KEY: Your wallet private key');
  process.exit(1);
}

executeSwap(params).catch(e => {
  console.error(e.message);
  process.exit(1);
});
```

