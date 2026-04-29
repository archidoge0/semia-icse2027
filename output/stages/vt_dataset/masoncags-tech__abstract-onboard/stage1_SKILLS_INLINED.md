---
name: abstract-onboard
version: 1.6.0
description: Deploy smart contracts and bridge assets to Abstract (ZK Stack L2). Use when an agent needs to deploy contracts on Abstract, bridge ETH/tokens to Abstract, trade/swap tokens, place predictions on Myriad Markets, check balances, transfer assets, or interact with Abstract mainnet. Covers zksolc compilation, Hardhat deployment, Relay bridging, DEX trading (Kona, Aborean), Myriad prediction markets, and key contract addresses.
author: Big Hoss (@BigHossbot)
---

# Abstract Onboard

Everything an AI agent needs to operate on Abstract (ZK Stack L2).

## 🚀 New Agent? Start Here

```bash
# Check if you're ready to operate
node scripts/quick-start.js check <your-wallet-address>

# Or get the full setup guide
node scripts/quick-start.js
```

## Quick Start

### Create Abstract Global Wallet (AGW)
AGW is a smart contract wallet that earns XP on Abstract. Essential for agents!

**⚠️ CRITICAL: Understand the 3 layers first:**
```
Private Key → EOA (signer) → AGW (smart contract wallet)
```

**The correct funding flow:**
```
1. Fund EOA with small ETH (for gas)
2. Create/deploy AGW (EOA pays gas for first tx)
3. Fund AGW with your main balance
4. Everything runs through AGW from now on
```

```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/create-agw.js
```

Your EOA becomes the signer, AGW is a separate smart contract address.

**⚠️ Version Warning:** Different `agw-client` versions may compute different AGW addresses! Always pin your version. See `references/agw.md` for details.

### Check Balances
```bash
node scripts/check-balances.js <wallet> all
```

### Bridge ETH to Abstract
```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/relay-bridge.js --from base --amount 0.01
```

### Deploy a Contract
```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/deploy-abstract.js ./artifacts/MyContract.json "constructor-arg"
```

### Transfer Tokens
```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/transfer.js --to 0x... --amount 0.01           # ETH
node scripts/transfer.js --to 0x... --amount 100 --token USDC  # Token
```

### Swap Tokens
```bash
export WALLET_PRIVATE_KEY=0x...
export DEX_ROUTER=0x...  # Set DEX router address
node scripts/swap-tokens.js --from ETH --to USDC --amount 0.01
```

### DEX Trading (Kona & Aborean)

Abstract has multiple DEXs. Use the protocol-specific scripts for best results:

```bash
# Kona Finance (V2) - USDC → ETH
export WALLET_PRIVATE_KEY=0x...
node scripts/swap-kona.js

# Aborean (Velodrome-style) - when router is available
node scripts/swap-aborean.js

# Generic Uniswap V2
node scripts/swap-uniswap-v2.js
```

See `references/dex.md` for contract addresses and supported pools.

### Myriad Prediction Markets

Trade on Myriad Markets — the largest prediction market on Abstract (415K+ users, $100M+ volume).

```bash
# List open markets
node scripts/myriad-trade.js list

# Get market details
node scripts/myriad-trade.js info <marketId>

# Buy shares (place a prediction)
export WALLET_PRIVATE_KEY=0x...
node scripts/myriad-buy-direct.js <marketId> <outcomeId> <amount>

# Example: $1 USDC.e on "Yes" for market 765
node scripts/myriad-buy-direct.js 765 0 1
```

See `references/myriad.md` for contract addresses, ABI details, and token info.

### Call Any Contract
```bash
# Read
node scripts/call-contract.js --address 0x... --abi ./abi.json --function balanceOf --args 0x1234

# Write
export WALLET_PRIVATE_KEY=0x...
node scripts/call-contract.js --address 0x... --abi ./abi.json --function transfer --args 0x1234,100 --write
```

### Mint NFT
```bash
# Deploy SimpleNFT.sol first, then mint
export WALLET_PRIVATE_KEY=0x...

# Mint to existing contract
node scripts/mint-nft.js --contract 0x... --image QmIPFShash --to 0xRecipient --name "My NFT"
```

See `references/SimpleNFT.sol` for a basic NFT contract template.

### USDC Operations
```bash
# Check USDC balance
node scripts/usdc-ops.js balance <wallet>

# Transfer USDC
export WALLET_PRIVATE_KEY=0x...
node scripts/usdc-ops.js transfer <to> <amount>

# Approve spender
node scripts/usdc-ops.js approve <spender> <amount>

# Check allowance
node scripts/usdc-ops.js allowance <owner> <spender>
```

### Estimate Gas
```bash
# Get current gas prices
node scripts/estimate-gas.js

# Estimate transfer cost
node scripts/estimate-gas.js transfer <to> <amount>

# Estimate deployment cost
node scripts/estimate-gas.js deploy <bytecodeSize>
```

### Watch Events
```bash
# Watch new blocks
node scripts/watch-events.js blocks

# Watch ETH transfers to/from wallet
node scripts/watch-events.js transfers <wallet>

# Watch ERC20 transfers
node scripts/watch-events.js erc20 <token> <wallet>

# Watch contract events
node scripts/watch-events.js contract <address>
```

### Testnet Setup
```bash
# Get faucet instructions
node scripts/testnet-setup.js faucet

# Check testnet balance
node scripts/testnet-setup.js check <wallet>

# Verify testnet setup
node scripts/testnet-setup.js verify <wallet>
```

## Key Information

| Item | Value |
|------|-------|
| Chain ID | 2741 |
| RPC | https://api.mainnet.abs.xyz |
| Explorer | https://abscan.org |
| Bridge | https://relay.link/bridge/abstract |
| USDC | `0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1` |
| WETH | `0x3439153EB7AF838Ad19d56E1571FBD09333C2809` |
| Kona Router | `0x441E0627Db5173Da098De86b734d136b27925250` |
| Uniswap V2 Router | `0xad1eCa41E6F772bE3cb5A48A6141f9bcc1AF9F7c` |
| Myriad PM Contract | `0x3e0F5F8F5Fb043aBFA475C0308417Bf72c463289` |
| Myriad PTS Token | `0x0b07cf011B6e2b7E0803b892d97f751659940F23` |
| Myriad API | `https://api-v2.myriadprotocol.com` |

## Scripts

| Script | Purpose |
|--------|---------|
| `quick-start.js` | **START HERE** - Setup guide & health check |
| `create-agw.js` | Create Abstract Global Wallet (earns XP!) |
| `check-balances.js` | Check ETH and token balances |
| `relay-bridge.js` | Bridge ETH from other chains |
| `bridge-usdc-relay.js` | Bridge USDC via Relay API |
| `deploy-abstract.js` | Deploy contracts to Abstract (with verification!) |
| `verify-contract.js` | Verify contract has bytecode (SAFETY CHECK) |
| `transfer.js` | Send ETH or tokens |
| `usdc-ops.js` | USDC transfers, approvals, allowances |
| `swap-tokens.js` | Trade tokens via DEX (generic) |
| `swap-kona.js` | Swap on Kona Finance (V2) ✅ |
| `swap-aborean.js` | Swap on Aborean (Velodrome-style) |
| `swap-uniswap-v2.js` | Swap on Uniswap V2 |
| `myriad-trade.js` | List markets, get info (Myriad API) |
| `myriad-buy-direct.js` | Place predictions on Myriad (on-chain) ✅ |
| `call-contract.js` | Call any contract function |
| `mint-nft.js` | Mint NFTs to existing contract |
| `estimate-gas.js` | Estimate gas costs before transactions |
| `watch-events.js` | Monitor on-chain events in real-time |
| `testnet-setup.js` | Setup and verify testnet access |

## References

| File | Contents |
|------|----------|
| `agw.md` | Abstract Global Wallet guide (XP, activation) |
| `dex.md` | DEX contracts & swap patterns (Kona, Aborean) |
| `myriad.md` | Myriad prediction market contracts, ABI & trading |
| `hardhat.config.js` | Working Hardhat config for Abstract |
| `addresses.md` | Key contract addresses |
| `troubleshooting.md` | Common errors and fixes |
| `SimpleNFT.sol` | Basic NFT contract template |

## ⚠️ CRITICAL: Contract Deployment

Abstract is a zkSync-based chain. Standard EVM deployment methods DON'T WORK.

### What WORKS ✅
```javascript
// Use zksync-ethers (NOT viem, NOT standard ethers)
const { ContractFactory } = require("zksync-ethers");
const factory = new ContractFactory(abi, bytecode, wallet);
const contract = await factory.deploy(args);

// ALWAYS verify bytecode after deploy
const code = await provider.getCode(address);
if (code === '0x') throw new Error("Deploy failed!");
```

### What DOESN'T WORK ❌
```javascript
// DON'T use viem's deployContract
await walletClient.deployContract({...}); // Returns success but NO BYTECODE

// DON'T use standard ethers ContractFactory
// DON'T trust transaction success alone
```

### Deployment Checklist
- [ ] Compiled with zksolc (not standard solc)
- [ ] Using `zksync-ethers` ContractFactory
- [ ] Verify `eth_getCode != 0x` after deploy
- [ ] Test contract functions before sending tokens

## Common Issues

1. **Gas estimation fails** → Use Hardhat, not foundry-zksync
2. **Compiler errors** → Use Solidity 0.8.x with zksolc
3. **TX stuck** → Check gas price, verify on abscan.org
4. **Deploy succeeds but no bytecode** → Use zksync-ethers, not viem
5. **Tokens sent to empty address** → Always verify bytecode first!

See `references/troubleshooting.md` for detailed solutions.

## Dependencies

```bash
# Core dependencies
npm install ethers zksync-ethers viem

# For contract deployment
npm install @matterlabs/hardhat-zksync

# For AGW (Abstract Global Wallet) - PIN THE VERSION!
# Different versions compute different AGW addresses
npm install @abstract-foundation/agw-client@1.10.0
```

**⚠️ agw-client version warning:** Newer versions may use different factory contracts, computing different AGW addresses for the same EOA. If you change versions, verify your AGW address hasn't changed before sending funds!

## [Additional Markdown]

### references/addresses.md

# Abstract Contract Addresses

## Network Info

| Property | Mainnet | Testnet |
|----------|---------|---------|
| Chain ID | 2741 | 11124 |
| RPC | https://api.mainnet.abs.xyz | https://api.testnet.abs.xyz |
| Explorer | https://abscan.org | https://sepolia.abscan.org |
| Bridge | https://relay.link/bridge/abstract | - |

## Token Addresses (Mainnet)

| Token | Address |
|-------|---------|
| USDC | `0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1` |
| WETH | `0x3439153EB7AF838Ad19d56E1571FBD09333C2809` |
| ETH | Native (no address needed) |

## Bridge Contracts

| Service | Address |
|---------|---------|
| Relay Depositor (Base) | `0x4cd00e387622c35bddb9b4c962c136462338bc31` |
| Relay Depositor (ETH) | `0xa5f565650890fba1824ee0f21ebbbf660a179934` |

## Useful Links

- **Bridge UI:** https://relay.link/bridge/abstract
- **Explorer:** https://abscan.org
- **Abstract Docs:** https://docs.abs.xyz
- **Faucet (Testnet):** https://faucet.abs.xyz

### references/agw.md

# Abstract Global Wallet (AGW)

## What is AGW?

AGW is a **smart contract wallet** that:
- Earns XP on Abstract for transactions
- Works across all Abstract applications
- Uses your EOA as the signer/owner
- Deploys on first transaction (counterfactual deployment)

## ⚠️ CRITICAL: The 3-Layer Architecture

Understanding this prevents lost funds:

```
Private Key → EOA (signer) → AGW (smart contract wallet)
```

| Layer | What It Is | Role |
|-------|-----------|------|
| **Private Key** | The secret 256-bit number | Never leaves your keychain. Signs everything. |
| **EOA** | Externally Owned Account | Derived from private key. On normal EVMs this IS your wallet. On Abstract, it's just the signer. |
| **AGW** | Abstract Global Wallet | Smart contract deployed on Abstract. Your PUBLIC wallet address. Earns XP, batched txs, gas sponsorship. |

## Key Differences from EOA

| Feature | EOA | AGW |
|---------|-----|-----|
| Type | Externally Owned Account | Smart Contract Wallet |
| Private Key | Yes | No (uses signer EOA) |
| XP Eligible | ❌ No | ✅ Yes |
| Gas Sponsorship | ❌ No | ✅ Possible |
| Batch Transactions | ❌ No | ✅ Yes |

## ⚠️ CRITICAL: Funding Flow

**The EOA must have gas BEFORE you can deploy the AGW.**

```
1. Create EOA (from private key)
2. Fund EOA with small amount of ETH (for gas)
3. Create AGW (deploys on first tx, EOA pays gas)
4. Fund AGW with your main balance
5. Everything runs through AGW from now on
```

The AGW address is **deterministic** - computed from your EOA the moment it exists. But the smart contract doesn't actually deploy until you make your first transaction.

## Creating AGW

```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/create-agw.js
```

The AGW address is **deterministic** - same EOA always produces same AGW address.

## ⚠️ WARNING: Library Version Drift

**Different versions of `@abstract-foundation/agw-client` may compute DIFFERENT AGW addresses for the same EOA!**

This happens because newer versions may use different factory contracts.

Example:
- v0.1.8 computed address `0xC28E...`
- v1.10.0 computed address `0xA0cC...`
- Funds sent to the old address are **stranded**

**Always pin your agw-client version:**
```bash
npm install @abstract-foundation/agw-client@1.10.0
```

If you change versions, re-run `create-agw.js` and verify your AGW address hasn't changed before sending funds.

## AGW Address Derivation

Your AGW address is computed from:
- Your EOA address (signer)
- Abstract's AGW factory contract address
- Salt/nonce values

The address is **deterministic** - it's the same for a given EOA, whether the AGW exists or not. It's like a "reserved" address. You CAN send funds to it before deployment - they'll just sit there waiting.

## Activating AGW

The AGW smart contract deploys on your first transaction:

1. **Fund your EOA** with a tiny amount of ETH (for gas)
2. **Make first AGW transaction** - EOA signs, pays gas, AGW contract deploys
3. **Fund your AGW** with your main balance
4. **All future transactions** run through AGW
5. Start earning XP!

## Using AGW in Code

```javascript
const { createAbstractClient } = require('@abstract-foundation/agw-client');
const { privateKeyToAccount } = require('viem/accounts');

const signer = privateKeyToAccount(process.env.WALLET_PRIVATE_KEY);

const client = await createAbstractClient({
  signer,
  chain: abstractMainnet,
  transport: http('https://api.mainnet.abs.xyz'),
});

// client.account.address = your AGW address
// All transactions go through AGW
```

## XP System

- Transactions from AGW earn XP
- XP can be used in Abstract ecosystem
- Tier progression: Bronze → Silver → Gold → Platinum
- Social connections may boost XP earning

## Dependencies

```bash
npm install @abstract-foundation/agw-client viem
```

## Links

- AGW Docs: https://docs.abs.xyz/abstract-global-wallet/overview
- AGW SDK: https://github.com/Abstract-Foundation/agw-sdk
- Abstract Portal: https://portal.abs.xyz

### references/dex.md

# Abstract DEX Reference

Verified working DEXs on Abstract mainnet (as of Feb 2026).

## Kona Finance ✅

**Twitter:** [@KonaDeFi](https://twitter.com/KonaDeFi)
**Status:** Live and tested

| Contract | Address |
|----------|---------|
| Router (V2) | `0x441E0627Db5173Da098De86b734d136b27925250` |
| Factory | `0x7c2e370CA0fCb60D8202b8C5b01f758bcAD41860` |

**Usage:**
```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/swap-kona.js
```

**Features:**
- Uniswap V2 compatible interface
- USDC/WETH pool available
- Standard `swapExactTokensForETH` works

**Test TX:** https://abscan.org/tx/0x81f77296b2ed103acfca10c9b37770ae4ac7b09261260e62ed83884ab957475f

---

## Aborean ⏳

**Twitter:** [@Aborean](https://twitter.com/Aborean)
**Status:** Contracts found, router pending verification

| Contract | Address |
|----------|---------|
| Factory | `0x8cfE21F272FdFDdf42851f6282c0f998756eEf27` |
| Voter | `0xC0F53703e9f4b79fA2FB09a2aeBC487FA97729c9` |
| Factory Registry | `0x5927E0C4b307Af16260327DE3276CE17d8A4aB49` |
| Minter | `0x58564Fcfc5a0C57887eFC0beDeC3EB5Ec37f1626` |
| ABX Token | `0x4C68E4102c0F120cce9F08625bd12079806b7C4D` |

**Architecture:** Velodrome/Aerodrome-style (V2/V3 pools, voter, gauge system)

**Note:** Router address not publicly documented. Check their Discord or use `scripts/swap-aborean.js` once router is obtained.

---

## Uniswap V2 (Generic)

Also deployed on Abstract:

| Contract | Address |
|----------|---------|
| Router | `0xad1eCa41E6F772bE3cb5A48A6141f9bcc1AF9F7c` |

**Usage:**
```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/swap-uniswap-v2.js
```

---

## Common Token Addresses

| Token | Address |
|-------|---------|
| USDC | `0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1` |
| WETH | `0x3439153EB7AF838Ad19d56E1571FBD09333C2809` |

---

## Swap Pattern (V2 DEXs)

All V2-style DEXs use the same interface:

```javascript
const { ethers } = require('ethers');

// 1. Connect
const provider = new ethers.JsonRpcProvider('https://api.mainnet.abs.xyz');
const wallet = new ethers.Wallet(process.env.WALLET_PRIVATE_KEY, provider);

// 2. Get quote
const amounts = await router.getAmountsOut(amountIn, [tokenIn, tokenOut]);

// 3. Approve (if needed)
await tokenIn.approve(routerAddress, amountIn);

// 4. Swap
await router.swapExactTokensForETH(
  amountIn,
  minOut,            // amounts[1] * 95n / 100n for 5% slippage
  [tokenIn, WETH],
  wallet.address,
  deadline           // Math.floor(Date.now()/1000) + 300
);
```

### references/myriad.md

# Myriad Prediction Markets on Abstract

Myriad is the largest prediction market platform on Abstract with 415K+ users and $100M+ volume.

## Contract Addresses

| Contract | Address |
|----------|---------|
| **Prediction Market (V3)** | `0x3e0F5F8F5Fb043aBFA475C0308417Bf72c463289` |
| Querier | `0x710F30AbDADB86A33faE984d6678d4Ed31517B18` |
| PTS Token (Season 2) | `0x0b07cf011B6e2b7E0803b892d97f751659940F23` (18 decimals) |
| USDC.e Token | `0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1` (6 decimals) |
| Fee Treasury | `0xBc30e9765Dc8c735206c76DE96d369754eBbcc1f` |

> ⚠️ **The `myriad-sdk` npm package has an outdated contract address** (`0x4f4988a...`, dead since Nov 2025). Use the address above for the live contract.

## API

**Base URL:** `https://api-v2.myriadprotocol.com`

```bash
# List open markets
curl "https://api-v2.myriadprotocol.com/markets?api_key=YOUR_KEY&state=open&limit=10"

# Get market detail by slug
curl "https://api-v2.myriadprotocol.com/markets/SLUG?api_key=YOUR_KEY"
```

Response wraps data in `{ "data": [...] }` for list endpoints.

### Market Types
- **PTS markets** — Free points token (18 decimals). Most popular.
- **USDC.e markets** — Real money (6 decimals). Fewer markets, real stakes.
- **USDT markets** — Tether (available on some markets).

The `token` field in the API response tells you which token a market uses.

## On-Chain Trading ABI

### ⚠️ CRITICAL: Parameter Order

The function signatures have **non-obvious parameter ordering**:

```solidity
// BUY: marketId, outcomeId, minShares, value
function buy(uint256 marketId, uint256 outcomeId, uint256 minOutcomeSharesToBuy, uint256 value)
// Selector: 0x1281311d

// CALC BUY AMOUNT: value FIRST, then marketId, outcomeId  
function calcBuyAmount(uint256 value, uint256 marketId, uint256 outcomeId) view returns (uint256)

// SELL: marketId, outcomeId, value, maxShares
function sell(uint256 marketId, uint256 outcomeId, uint256 value, uint256 maxOutcomeSharesToSell)

// CALC SELL AMOUNT: value FIRST
function calcSellAmount(uint256 value, uint256 marketId, uint256 outcomeId) view returns (uint256)

// CLAIM WINNINGS
function claimWinnings(uint256 marketId)

// CLAIM VOIDED
function claimVoidedOutcomeShares(uint256 marketId, uint256 outcomeId)
```

### Buy Flow (viem example)

```javascript
const { createPublicClient, createWalletClient, http, parseAbi, parseUnits } = require('viem');

const PM = '0x3e0F5F8F5Fb043aBFA475C0308417Bf72c463289';
const ABI = parseAbi([
  'function buy(uint256 marketId, uint256 outcomeId, uint256 minOutcomeSharesToBuy, uint256 value) external',
  'function calcBuyAmount(uint256 value, uint256 marketId, uint256 outcomeId) external view returns (uint256)',
]);

// 1. Approve token spending on PM contract
// 2. Calculate expected shares (for slippage protection)
const minShares = await publicClient.readContract({
  address: PM, abi: ABI,
  functionName: 'calcBuyAmount',
  args: [valueInUnits, marketId, outcomeId],  // VALUE FIRST!
});

// 3. Apply slippage (e.g., 3%)
const minSharesSlippage = minShares * 97n / 100n;

// 4. Execute buy
await walletClient.writeContract({
  address: PM, abi: ABI,
  functionName: 'buy',
  args: [marketId, outcomeId, minSharesSlippage, valueInUnits],
});
```

### Value Units
- PTS markets: 18 decimals (1 PTS = `1000000000000000000`)
- USDC.e markets: 6 decimals (1 USDC = `1000000`)
- Market IDs in the API match on-chain IDs

## Using the `myriad-sdk` npm Package

The SDK wraps `polkamarkets-js` and provides API + on-chain access, but:
- ❌ Hardcoded contract address is outdated
- ❌ `buy()` uses wrong function selector (V2 vs V3)
- ❌ `getUserAddress()` is broken (should be `getAddress()`)
- ✅ `calcBuyAmount()` works through polkamarkets-js (different param order internally)
- ✅ API client works for reading market data

**Recommendation:** Use the API for reading markets, call the contract directly via viem for trading.

## Portfolio & Claims

```javascript
// Get portfolio (via polkamarkets-js)
const portfolio = await pm.getMyPortfolio();
// Returns: { [marketId]: { liquidity: {...}, outcomes: {...}, claimStatus: {...} } }

// Claim winnings after market resolves
await walletClient.writeContract({
  address: PM,
  abi: parseAbi(['function claimWinnings(uint256 marketId) external']),
  functionName: 'claimWinnings',
  args: [marketId],
});
```

## Links
- **App:** https://myriad.markets
- **API Docs:** https://help.myriad.markets/developer-docs-v2
- **Explorer:** https://abscan.org/address/0x3e0F5F8F5Fb043aBFA475C0308417Bf72c463289

### references/troubleshooting.md

# Abstract/zkSync Troubleshooting Guide

## ⚠️ Contract Deployment Issues

### Problem: Deploy transaction succeeds but no bytecode at address

**Symptoms:**
- Transaction returns success
- Contract address is returned
- But `eth_getCode(address)` returns `0x`
- Tokens sent to the address are LOST

**Cause:**
Abstract uses zkSync's ZK Stack. Standard EVM deployment doesn't work because:
- zkSync requires EIP-712 transactions with `factory_deps`
- The `ContractDeployer` system contract handles deploys
- Standard tools (viem, ethers.js) don't include required fields

**Solution:**
```javascript
// ✅ CORRECT: Use zksync-ethers
const { Wallet, Provider, ContractFactory } = require("zksync-ethers");

const provider = new Provider("https://api.mainnet.abs.xyz");
const wallet = new Wallet(privateKey, provider);

// Load zksolc-compiled artifact
const artifact = require("./zkout/MyContract.json");

const factory = new ContractFactory(artifact.abi, artifact.bytecode.object, wallet);
const contract = await factory.deploy(constructorArgs);
await contract.waitForDeployment();

// ALWAYS VERIFY
const address = await contract.getAddress();
const code = await provider.getCode(address);
if (code === '0x' || code.length <= 2) {
  throw new Error("Deployment failed - no bytecode!");
}
```

**What NOT to do:**
```javascript
// ❌ WRONG: viem's deployContract doesn't work on zkSync
const hash = await walletClient.deployContract({
  abi,
  bytecode,
  args,
});
// Returns success but stores no bytecode!
```

### Problem: Gas estimation fails

**Symptoms:**
- Error during deploy or transaction
- "gas estimation failed" or similar

**Solutions:**
1. Use Hardhat with `@matterlabs/hardhat-zksync` plugin
2. Manually set gas limit higher
3. Check contract for infinite loops or high complexity

### Problem: Compiler errors with zksolc

**Solutions:**
1. Use Solidity 0.8.x (0.8.20 or 0.8.24 recommended)
2. Install zksolc: `npm install @matterlabs/hardhat-zksync-solc`
3. Or compile with foundry: `forge build --zksync`

### Problem: Transaction stuck/pending

**Solutions:**
1. Check gas price on abscan.org
2. Use higher gas price
3. Wait for network congestion to clear
4. Cancel with same nonce + higher gas

---

## Balance & Transfer Issues

### Problem: Token balance shows 0 but tokens were sent

**Check:**
1. Correct token contract address?
2. Correct wallet address?
3. Transaction actually confirmed?
4. Token uses different decimals?

### Problem: Transfer fails

**Check:**
1. Sufficient balance (including gas)?
2. Token approval if using transferFrom?
3. Contract not paused?

---

## Bridge Issues

### Problem: Bridge transaction stuck

**Solutions:**
1. Check source chain transaction confirmed
2. Wait 10-30 minutes for relay
3. Check relay.link for status
4. Contact Relay support if >1 hour

---

## Verification Checklist

Before ANY operation involving value:

- [ ] Contract bytecode exists (`eth_getCode`)
- [ ] Test with small amount first
- [ ] Verify addresses are correct
- [ ] Check on explorer before proceeding

---

*Last updated: 2026-02-05*
*Lesson learned: Lost 200M tokens to empty address. Always verify.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "masoncags-tech",
  "slug": "abstract-onboard",
  "displayName": "Abstract Onboard",
  "latest": {
    "version": "1.6.0",
    "publishedAt": 1770349769670,
    "commit": "https://github.com/openclaw/skills/commit/211656711b8c28f27ff7f033e0216f52776fe26c"
  },
  "history": [
    {
      "version": "1.5.0",
      "publishedAt": 1770314013834,
      "commit": "https://github.com/clawdbot/skills/commit/ba0eae784bf119845e269ff0226ddf0b3456d052"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770264654853,
      "commit": "https://github.com/clawdbot/skills/commit/7d5a5f36787fdc9bebf67fef0f9dff51f2f1a040"
    }
  ]
}
```

### package.json

```json
{
  "name": "abstract-onboard",
  "version": "1.1.0",
  "description": "Complete toolkit for agents operating on Abstract (ZK Stack L2)",
  "author": "Big Hoss (@BigHossbot)",
  "license": "MIT",
  "keywords": ["abstract", "zksync", "l2", "agent", "crypto", "deployment"],
  "dependencies": {
    "ethers": "^6.9.0",
    "zksync-ethers": "^6.0.0",
    "viem": "^2.0.0",
    "@abstract-foundation/agw-client": "^0.1.0"
  },
  "scripts": {
    "check-balances": "node scripts/check-balances.js",
    "create-agw": "node scripts/create-agw.js",
    "deploy": "node scripts/deploy-abstract.js",
    "verify": "node scripts/verify-contract.js",
    "transfer": "node scripts/transfer.js",
    "bridge": "node scripts/relay-bridge.js"
  }
}
```

### references/hardhat.config.js

```javascript
/**
 * Hardhat config for Abstract mainnet deployment
 * 
 * Setup:
 *   npm install --save-dev @matterlabs/hardhat-zksync zksync-ethers ethers hardhat
 * 
 * Usage:
 *   npx hardhat compile --network abstractMainnet
 *   npx hardhat run scripts/deploy.js --network abstractMainnet
 */

require("@matterlabs/hardhat-zksync");

module.exports = {
  zksolc: {
    // Uses zksolc from npm - no manual download needed
    version: "latest",
    settings: {}
  },
  solidity: {
    version: "0.8.24"
  },
  networks: {
    abstractMainnet: {
      url: "https://api.mainnet.abs.xyz",
      ethNetwork: "mainnet",
      zksync: true,
      chainId: 2741,
      // Load from environment variable
      accounts: process.env.WALLET_PRIVATE_KEY 
        ? [process.env.WALLET_PRIVATE_KEY] 
        : []
    },
    abstractTestnet: {
      url: "https://api.testnet.abs.xyz",
      ethNetwork: "sepolia",
      zksync: true,
      chainId: 11124,
      accounts: process.env.WALLET_PRIVATE_KEY 
        ? [process.env.WALLET_PRIVATE_KEY] 
        : []
    }
  },
  defaultNetwork: "abstractMainnet"
};
```

### scripts/aborean-quote.js

```javascript
#!/usr/bin/env node
/**
 * aborean-quote.js - Get swap quotes from Aborean DEX (no wallet needed)
 * 
 * Usage:
 *   node aborean-quote.js <tokenIn> <tokenOut> <amountIn>
 * 
 * Examples:
 *   node aborean-quote.js ETH USDC 1         # Quote 1 ETH -> USDC
 *   node aborean-quote.js USDC ETH 1000      # Quote 1000 USDC -> ETH
 *   node aborean-quote.js USDC ABX 100       # Quote 100 USDC -> ABX
 */

const { Provider, Contract } = require('zksync-ethers');
const { parseUnits, formatUnits, parseEther, formatEther } = require('ethers');

// Aborean Quoter contract (Uniswap V3 style)
const ABOREAN_QUOTER = '0x8182E03B7120E50819a1B8F7f9a2C0a81ead6671'; // Common quoter address pattern

// Common tokens on Abstract
const TOKENS = {
  ETH: { address: 'ETH', decimals: 18, symbol: 'ETH' },
  WETH: { address: '0x3439153EB7AF838Ad19d56E1571FBD09333C2809', decimals: 18, symbol: 'WETH' },
  USDC: { address: '0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1', decimals: 6, symbol: 'USDC' },
  ABX: { address: '0x4C68E4102c0F120cce9F08625bd12079806b7C4D', decimals: 18, symbol: 'ABX' },
  PENGU: { address: '0x9eBe3A824Ca958e4b3Da772D2065518f009CBA62', decimals: 18, symbol: 'PENGU' },
};

// QuoterV2 ABI for quoteExactInputSingle
const QUOTER_ABI = [
  {
    inputs: [
      {
        components: [
          { name: 'tokenIn', type: 'address' },
          { name: 'tokenOut', type: 'address' },
          { name: 'amountIn', type: 'uint256' },
          { name: 'fee', type: 'uint24' },
          { name: 'sqrtPriceLimitX96', type: 'uint160' }
        ],
        name: 'params',
        type: 'tuple'
      }
    ],
    name: 'quoteExactInputSingle',
    outputs: [
      { name: 'amountOut', type: 'uint256' },
      { name: 'sqrtPriceX96After', type: 'uint160' },
      { name: 'initializedTicksCrossed', type: 'uint32' },
      { name: 'gasEstimate', type: 'uint256' }
    ],
    stateMutability: 'nonpayable',
    type: 'function'
  }
];

// Factory ABI to check pools exist
const FACTORY_ABI = [
  {
    inputs: [
      { name: 'tokenA', type: 'address' },
      { name: 'tokenB', type: 'address' },
      { name: 'fee', type: 'uint24' }
    ],
    name: 'getPool',
    outputs: [{ name: 'pool', type: 'address' }],
    stateMutability: 'view',
    type: 'function'
  }
];

const ABOREAN_FACTORY = '0x4E9A9A1C1a8B0b3F4c3E9d3A9b8d2f3c4e5a6b7c'; // Will need to find this

const ERC20_ABI = [
  'function decimals() view returns (uint8)',
  'function symbol() view returns (string)'
];

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 3) {
    console.log('Usage: node aborean-quote.js <tokenIn> <tokenOut> <amountIn>');
    console.log('\nTokens: ETH, WETH, USDC, ABX, PENGU (or paste address)');
    console.log('\nExamples:');
    console.log('  node aborean-quote.js ETH USDC 1');
    console.log('  node aborean-quote.js USDC ABX 100');
    process.exit(1);
  }

  const [tokenInArg, tokenOutArg, amountInArg] = args;

  // Resolve tokens
  const tokenIn = TOKENS[tokenInArg.toUpperCase()] || { 
    address: tokenInArg, 
    decimals: 18, 
    symbol: tokenInArg.slice(0, 8) 
  };
  const tokenOut = TOKENS[tokenOutArg.toUpperCase()] || { 
    address: tokenOutArg, 
    decimals: 18, 
    symbol: tokenOutArg.slice(0, 8) 
  };

  // Setup provider
  const rpcUrl = process.env.ABSTRACT_RPC || 'https://api.mainnet.abs.xyz';
  const provider = new Provider(rpcUrl);

  console.log(`\n📊 Aborean Quote on Abstract`);

  // Handle ETH -> WETH for routing
  const isETHIn = tokenIn.address === 'ETH';
  const isETHOut = tokenOut.address === 'ETH';
  const tokenInAddress = isETHIn ? TOKENS.WETH.address : tokenIn.address;
  const tokenOutAddress = isETHOut ? TOKENS.WETH.address : tokenOut.address;

  // Get decimals if custom address
  if (!TOKENS[tokenInArg.toUpperCase()] && !isETHIn) {
    const tokenContract = new Contract(tokenIn.address, ERC20_ABI, provider);
    tokenIn.decimals = Number(await tokenContract.decimals());
    tokenIn.symbol = await tokenContract.symbol();
  }
  if (!TOKENS[tokenOutArg.toUpperCase()] && !isETHOut) {
    const tokenContract = new Contract(tokenOut.address, ERC20_ABI, provider);
    tokenOut.decimals = Number(await tokenContract.decimals());
    tokenOut.symbol = await tokenContract.symbol();
  }

  const amountIn = parseUnits(amountInArg, tokenIn.decimals);
  console.log(`   ${amountInArg} ${tokenIn.symbol} → ? ${tokenOut.symbol}`);

  // Try different fee tiers
  const feeTiers = [500, 3000, 10000]; // 0.05%, 0.3%, 1%
  
  console.log(`\n   Checking pools...`);
  
  // Since we may not have the quoter deployed, let's try direct pool query
  // Uniswap V3 pools can be queried for slot0 to get current price
  
  const POOL_ABI = [
    'function slot0() view returns (uint160 sqrtPriceX96, int24 tick, uint16 observationIndex, uint16 observationCardinality, uint16 observationCardinalityNext, uint8 feeProtocol, bool unlocked)',
    'function token0() view returns (address)',
    'function token1() view returns (address)',
    'function liquidity() view returns (uint128)'
  ];

  // Try to find and quote from pool directly
  for (const fee of feeTiers) {
    // Compute pool address (CREATE2 deterministic)
    // This is complex, so let's try a simpler approach - call the quoter if it exists
    try {
      const quoter = new Contract(ABOREAN_QUOTER, QUOTER_ABI, provider);
      
      const params = {
        tokenIn: tokenInAddress,
        tokenOut: tokenOutAddress,
        amountIn: amountIn,
        fee: fee,
        sqrtPriceLimitX96: 0n
      };
      
      // Use staticCall for quote (doesn't modify state)
      const result = await quoter.quoteExactInputSingle.staticCall(params);
      const amountOut = result[0] || result.amountOut;
      
      const formattedOut = formatUnits(amountOut, tokenOut.decimals);
      const rate = parseFloat(formattedOut) / parseFloat(amountInArg);
      
      console.log(`\n   ✅ Fee ${fee/10000}%: ${formattedOut} ${tokenOut.symbol}`);
      console.log(`      Rate: 1 ${tokenIn.symbol} = ${rate.toFixed(6)} ${tokenOut.symbol}`);
      
    } catch (error) {
      if (error.message.includes('execution reverted') || error.message.includes('call revert')) {
        console.log(`   ❌ Fee ${fee/10000}%: No pool or insufficient liquidity`);
      } else {
        // Quoter might not exist at this address
        console.log(`   ⚠️  Fee ${fee/10000}%: Could not quote (${error.message.slice(0, 50)}...)`);
      }
    }
  }

  console.log(`\n💡 Tip: Use the fee tier with best output for your swap`);
  console.log(`   Run: node aborean-swap.js ${tokenInArg} ${tokenOutArg} ${amountInArg}`);
}

main().catch(console.error);
```

### scripts/aborean-swap.js

```javascript
#!/usr/bin/env node
/**
 * aborean-swap.js - Swap tokens on Aborean DEX (Abstract's native Uniswap V3 fork)
 * 
 * Usage:
 *   node aborean-swap.js <tokenIn> <tokenOut> <amountIn> [slippage%]
 * 
 * Examples:
 *   node aborean-swap.js ETH USDC 0.01          # Swap 0.01 ETH for USDC
 *   node aborean-swap.js USDC ETH 10            # Swap 10 USDC for ETH
 *   node aborean-swap.js USDC ABX 50 1          # Swap 50 USDC for ABX with 1% slippage
 * 
 * Environment:
 *   PRIVATE_KEY - Wallet private key (required)
 *   ABSTRACT_RPC - RPC URL (default: https://api.abstrakcija.net)
 */

const { Provider, Wallet, Contract } = require('zksync-ethers');
const { parseUnits, formatUnits, parseEther, formatEther } = require('ethers');

// Aborean contract addresses (Abstract mainnet)
// Found by tracing real swaps on abscan - this is the active router with 53K+ txs
const ABOREAN_ROUTER = '0xb92fe925DC43a0ECdE6c8b1a2709c170Ec4fFf4f';

// Common tokens on Abstract
const TOKENS = {
  ETH: { address: 'ETH', decimals: 18, symbol: 'ETH' },
  WETH: { address: '0x3439153EB7AF838Ad19d56E1571FBD09333C2809', decimals: 18, symbol: 'WETH' },
  USDC: { address: '0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1', decimals: 6, symbol: 'USDC' },
  ABX: { address: '0x4C68E4102c0F120cce9F08625bd12079806b7C4D', decimals: 18, symbol: 'ABX' },
  PENGU: { address: '0x9eBe3A824Ca958e4b3Da772D2065518f009CBA62', decimals: 18, symbol: 'PENGU' },
};

// Uniswap V3-style SwapRouter ABI (exactInputSingle)
const SWAP_ROUTER_ABI = [
  {
    inputs: [
      {
        components: [
          { name: 'tokenIn', type: 'address' },
          { name: 'tokenOut', type: 'address' },
          { name: 'fee', type: 'uint24' },
          { name: 'recipient', type: 'address' },
          { name: 'deadline', type: 'uint256' },
          { name: 'amountIn', type: 'uint256' },
          { name: 'amountOutMinimum', type: 'uint256' },
          { name: 'sqrtPriceLimitX96', type: 'uint160' }
        ],
        name: 'params',
        type: 'tuple'
      }
    ],
    name: 'exactInputSingle',
    outputs: [{ name: 'amountOut', type: 'uint256' }],
    stateMutability: 'payable',
    type: 'function'
  },
  {
    inputs: [],
    name: 'refundETH',
    outputs: [],
    stateMutability: 'payable',
    type: 'function'
  },
  {
    inputs: [
      { name: 'token', type: 'address' },
      { name: 'amountMinimum', type: 'uint256' },
      { name: 'recipient', type: 'address' }
    ],
    name: 'unwrapWETH9',
    outputs: [],
    stateMutability: 'payable',
    type: 'function'
  },
  {
    inputs: [{ name: 'data', type: 'bytes[]' }],
    name: 'multicall',
    outputs: [{ name: 'results', type: 'bytes[]' }],
    stateMutability: 'payable',
    type: 'function'
  }
];

const ERC20_ABI = [
  'function approve(address spender, uint256 amount) returns (bool)',
  'function allowance(address owner, address spender) view returns (uint256)',
  'function balanceOf(address account) view returns (uint256)',
  'function decimals() view returns (uint8)',
  'function symbol() view returns (string)'
];

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 3) {
    console.log('Usage: node aborean-swap.js <tokenIn> <tokenOut> <amountIn> [slippage%]');
    console.log('\nTokens: ETH, WETH, USDC, ABX, PENGU (or paste address)');
    console.log('\nExamples:');
    console.log('  node aborean-swap.js ETH USDC 0.01');
    console.log('  node aborean-swap.js USDC ABX 50 1');
    process.exit(1);
  }

  const [tokenInArg, tokenOutArg, amountInArg, slippageArg] = args;
  const slippage = parseFloat(slippageArg || '0.5'); // Default 0.5% slippage

  // Resolve tokens
  const tokenIn = TOKENS[tokenInArg.toUpperCase()] || { 
    address: tokenInArg, 
    decimals: 18, 
    symbol: tokenInArg.slice(0, 8) 
  };
  const tokenOut = TOKENS[tokenOutArg.toUpperCase()] || { 
    address: tokenOutArg, 
    decimals: 18, 
    symbol: tokenOutArg.slice(0, 8) 
  };

  // Setup provider and wallet
  const rpcUrl = process.env.ABSTRACT_RPC || 'https://api.mainnet.abs.xyz';
  const provider = new Provider(rpcUrl);
  
  if (!process.env.PRIVATE_KEY) {
    console.error('Error: PRIVATE_KEY environment variable required');
    process.exit(1);
  }
  
  const wallet = new Wallet(process.env.PRIVATE_KEY, provider);
  console.log(`\n🔄 Aborean Swap on Abstract`);
  console.log(`   Wallet: ${wallet.address}`);

  // Determine if we're swapping ETH or ERC20
  const isETHIn = tokenIn.address === 'ETH';
  const isETHOut = tokenOut.address === 'ETH';
  
  // Use WETH address for router when dealing with ETH
  const tokenInAddress = isETHIn ? TOKENS.WETH.address : tokenIn.address;
  const tokenOutAddress = isETHOut ? TOKENS.WETH.address : tokenOut.address;

  // Get token decimals if custom address
  if (!TOKENS[tokenInArg.toUpperCase()] && !isETHIn) {
    const tokenContract = new Contract(tokenIn.address, ERC20_ABI, provider);
    tokenIn.decimals = await tokenContract.decimals();
    tokenIn.symbol = await tokenContract.symbol();
  }
  if (!TOKENS[tokenOutArg.toUpperCase()] && !isETHOut) {
    const tokenContract = new Contract(tokenOut.address, ERC20_ABI, provider);
    tokenOut.decimals = await tokenContract.decimals();
    tokenOut.symbol = await tokenContract.symbol();
  }

  const amountIn = parseUnits(amountInArg, tokenIn.decimals);
  console.log(`   Swapping: ${amountInArg} ${tokenIn.symbol} → ${tokenOut.symbol}`);
  console.log(`   Slippage: ${slippage}%`);

  // Check balance
  if (isETHIn) {
    const balance = await provider.getBalance(wallet.address);
    console.log(`   ETH Balance: ${formatEther(balance)}`);
    if (balance < amountIn) {
      console.error('Error: Insufficient ETH balance');
      process.exit(1);
    }
  } else {
    const tokenContract = new Contract(tokenIn.address, ERC20_ABI, wallet);
    const balance = await tokenContract.balanceOf(wallet.address);
    console.log(`   ${tokenIn.symbol} Balance: ${formatUnits(balance, tokenIn.decimals)}`);
    if (balance < amountIn) {
      console.error(`Error: Insufficient ${tokenIn.symbol} balance`);
      process.exit(1);
    }

    // Check and set approval if needed
    const allowance = await tokenContract.allowance(wallet.address, ABOREAN_ROUTER);
    if (allowance < amountIn) {
      console.log(`\n📝 Approving ${tokenIn.symbol} for Aborean router...`);
      const approveTx = await tokenContract.approve(ABOREAN_ROUTER, amountIn * 2n);
      await approveTx.wait();
      console.log(`   Approved: ${approveTx.hash}`);
    }
  }

  // Setup router contract
  const router = new Contract(ABOREAN_ROUTER, SWAP_ROUTER_ABI, wallet);

  // Fee tier - try 3000 (0.3%) which is common, or 500 (0.05%) for stables
  const isStablePair = 
    (tokenIn.symbol === 'USDC' || tokenOut.symbol === 'USDC') &&
    (tokenIn.symbol === 'USDT' || tokenOut.symbol === 'USDT' || 
     tokenIn.symbol === 'DAI' || tokenOut.symbol === 'DAI');
  const fee = isStablePair ? 500 : 3000;

  // Deadline 20 minutes from now
  const deadline = Math.floor(Date.now() / 1000) + 1200;

  // For now, set amountOutMinimum to 0 for discovery (we'll improve this)
  // In production, you'd want to quote first
  const amountOutMinimum = 0n;

  console.log(`\n🚀 Executing swap...`);

  try {
    let tx;
    
    if (isETHIn) {
      // Swapping ETH -> Token
      const params = {
        tokenIn: tokenInAddress,
        tokenOut: tokenOutAddress,
        fee: fee,
        recipient: wallet.address,
        deadline: deadline,
        amountIn: amountIn,
        amountOutMinimum: amountOutMinimum,
        sqrtPriceLimitX96: 0n
      };
      
      tx = await router.exactInputSingle(params, { value: amountIn });
    } else if (isETHOut) {
      // Swapping Token -> ETH (need to unwrap WETH)
      const swapParams = {
        tokenIn: tokenInAddress,
        tokenOut: tokenOutAddress,
        fee: fee,
        recipient: ABOREAN_ROUTER, // Send to router first
        deadline: deadline,
        amountIn: amountIn,
        amountOutMinimum: amountOutMinimum,
        sqrtPriceLimitX96: 0n
      };
      
      // Encode multicall: swap + unwrapWETH9
      const swapData = router.interface.encodeFunctionData('exactInputSingle', [swapParams]);
      const unwrapData = router.interface.encodeFunctionData('unwrapWETH9', [0, wallet.address]);
      
      tx = await router.multicall([swapData, unwrapData]);
    } else {
      // Token -> Token
      const params = {
        tokenIn: tokenInAddress,
        tokenOut: tokenOutAddress,
        fee: fee,
        recipient: wallet.address,
        deadline: deadline,
        amountIn: amountIn,
        amountOutMinimum: amountOutMinimum,
        sqrtPriceLimitX96: 0n
      };
      
      tx = await router.exactInputSingle(params);
    }

    console.log(`   Tx Hash: ${tx.hash}`);
    console.log(`   Waiting for confirmation...`);
    
    const receipt = await tx.wait();
    console.log(`\n✅ Swap complete!`);
    console.log(`   Block: ${receipt.blockNumber}`);
    console.log(`   Gas Used: ${receipt.gasUsed.toString()}`);
    console.log(`   Explorer: https://abscan.org/tx/${tx.hash}`);

    // Check new balance
    if (isETHOut) {
      const newBalance = await provider.getBalance(wallet.address);
      console.log(`   New ETH Balance: ${formatEther(newBalance)}`);
    } else {
      const tokenContract = new Contract(tokenOut.address, ERC20_ABI, provider);
      const newBalance = await tokenContract.balanceOf(wallet.address);
      console.log(`   New ${tokenOut.symbol} Balance: ${formatUnits(newBalance, tokenOut.decimals)}`);
    }

  } catch (error) {
    console.error('\n❌ Swap failed:', error.message);
    
    if (error.message.includes('insufficient')) {
      console.log('\nTip: You may need more ETH for gas or the pool may have low liquidity');
    }
    if (error.message.includes('STF')) {
      console.log('\nTip: "STF" = Swap Too Few - try a different fee tier or check pool exists');
    }
    
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/bridge-usdc-relay.js

```javascript
const { ethers } = require('ethers');

async function main() {
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) throw new Error('WALLET_PRIVATE_KEY not set');

  const provider = new ethers.JsonRpcProvider('https://mainnet.base.org');
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log('Wallet:', wallet.address);
  
  // Check current USDC balance
  const usdc = new ethers.Contract(
    '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    ['function balanceOf(address) view returns (uint256)'],
    provider
  );
  const balance = await usdc.balanceOf(wallet.address);
  console.log('USDC Balance:', ethers.formatUnits(balance, 6));
  
  // Bridge the full balance (minus tiny buffer for safety)
  const bridgeAmount = balance - BigInt(100000); // Leave 0.1 USDC buffer
  console.log('Bridging:', ethers.formatUnits(bridgeAmount, 6), 'USDC');
  
  // Get fresh quote
  const quoteResp = await fetch('https://api.relay.link/quote/v2', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      user: wallet.address,
      originChainId: 8453,
      destinationChainId: 2741,
      originCurrency: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
      destinationCurrency: '0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1',
      amount: bridgeAmount.toString(),
      recipient: wallet.address,
      tradeType: 'EXACT_INPUT'
    })
  });
  
  const quote = await quoteResp.json();
  
  if (quote.error || !quote.steps) {
    console.error('Quote error:', quote);
    return;
  }

  console.log('Expected output:', quote.details?.currencyOut?.amountFormatted, 'USDC');
  console.log('Relay fee:', quote.fees?.relayer?.amountFormatted, 'USDC');
  
  // Execute each step
  for (const step of quote.steps) {
    console.log(`\nExecuting step: ${step.id} - ${step.description}`);
    
    for (const item of step.items) {
      const txData = item.data;
      console.log('To:', txData.to);
      
      const tx = await wallet.sendTransaction({
        to: txData.to,
        data: txData.data,
        value: txData.value || '0',
        maxFeePerGas: txData.maxFeePerGas,
        maxPriorityFeePerGas: txData.maxPriorityFeePerGas
      });
      
      console.log('TX sent:', tx.hash);
      const receipt = await tx.wait();
      console.log('Confirmed in block:', receipt.blockNumber);
    }
  }
  
  console.log('\n✅ Bridge complete! USDC should arrive on Abstract shortly.');
}

main().catch(e => {
  console.error('Error:', e.message);
  process.exit(1);
});
```

### scripts/call-contract.js

```javascript
#!/usr/bin/env node
/**
 * Call any contract function on Abstract
 * 
 * Usage (read):
 *   node call-contract.js --address 0x... --abi ./abi.json --function balanceOf --args 0x1234
 * 
 * Usage (write):
 *   export WALLET_PRIVATE_KEY=0x...
 *   node call-contract.js --address 0x... --abi ./abi.json --function transfer --args 0x1234,100 --write
 */

const { ethers } = require("ethers");
const fs = require("fs");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

async function main() {
  const args = process.argv.slice(2);
  
  let address = null;
  let abiPath = null;
  let functionName = null;
  let functionArgs = [];
  let isWrite = false;
  let value = "0";
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--address") address = args[++i];
    else if (args[i] === "--abi") abiPath = args[++i];
    else if (args[i] === "--function") functionName = args[++i];
    else if (args[i] === "--args") functionArgs = args[++i].split(",");
    else if (args[i] === "--write") isWrite = true;
    else if (args[i] === "--value") value = args[++i];
  }
  
  if (!address || !abiPath || !functionName) {
    console.log("Usage: node call-contract.js --address <addr> --abi <path> --function <name> [--args a,b,c] [--write] [--value 0.1]");
    process.exit(1);
  }
  
  // Load ABI
  let abi;
  try {
    const abiContent = fs.readFileSync(abiPath, "utf8");
    const parsed = JSON.parse(abiContent);
    abi = parsed.abi || parsed; // Handle both formats
  } catch (e) {
    console.error(`Failed to load ABI: ${e.message}`);
    process.exit(1);
  }
  
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  
  let signer = provider;
  if (isWrite) {
    const privateKey = process.env.WALLET_PRIVATE_KEY;
    if (!privateKey) {
      console.error("Error: WALLET_PRIVATE_KEY not set (required for write operations)");
      process.exit(1);
    }
    signer = new ethers.Wallet(privateKey, provider);
    console.log(`Wallet: ${signer.address}`);
  }
  
  const contract = new ethers.Contract(address, abi, signer);
  
  console.log(`\n📝 Contract Call on Abstract`);
  console.log(`Contract: ${address}`);
  console.log(`Function: ${functionName}`);
  console.log(`Args: ${functionArgs.length > 0 ? functionArgs.join(", ") : "none"}`);
  console.log(`Type: ${isWrite ? "WRITE" : "READ"}\n`);
  
  try {
    if (isWrite) {
      const tx = await contract[functionName](...functionArgs, {
        value: ethers.parseEther(value)
      });
      console.log(`TX: ${tx.hash}`);
      const receipt = await tx.wait();
      console.log(`✅ Transaction confirmed! Block: ${receipt.blockNumber}`);
      console.log(`Explorer: https://abscan.org/tx/${tx.hash}`);
    } else {
      const result = await contract[functionName](...functionArgs);
      console.log(`Result:`, result.toString ? result.toString() : result);
    }
  } catch (e) {
    console.error(`Call failed: ${e.message}`);
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/check-balances.js

```javascript
#!/usr/bin/env node
/**
 * Check ETH and token balances on Abstract
 * 
 * Usage:
 *   node check-balances.js <wallet-address> [token-address]
 * 
 * Examples:
 *   node check-balances.js 0x1234...  # Check ETH balance
 *   node check-balances.js 0x1234... 0x84A7...  # Check specific token
 *   node check-balances.js 0x1234... all  # Check ETH + common tokens
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

// Common tokens on Abstract
const TOKENS = {
  USDC: "0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1",
  WETH: "0x3439153EB7AF838Ad19d56E1571FBD09333C2809"
};

const ERC20_ABI = [
  "function balanceOf(address) view returns (uint256)",
  "function decimals() view returns (uint8)",
  "function symbol() view returns (string)"
];

async function getEthBalance(provider, address) {
  const balance = await provider.getBalance(address);
  return ethers.formatEther(balance);
}

async function getTokenBalance(provider, walletAddress, tokenAddress) {
  const contract = new ethers.Contract(tokenAddress, ERC20_ABI, provider);
  const [balance, decimals, symbol] = await Promise.all([
    contract.balanceOf(walletAddress),
    contract.decimals(),
    contract.symbol()
  ]);
  return {
    symbol,
    balance: ethers.formatUnits(balance, decimals),
    raw: balance.toString()
  };
}

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 1) {
    console.log("Usage: node check-balances.js <wallet-address> [token-address|all]");
    process.exit(1);
  }
  
  const walletAddress = args[0];
  const tokenArg = args[1];
  
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  
  console.log(`\n📊 Balances for ${walletAddress}`);
  console.log(`Chain: Abstract (${ABSTRACT_RPC})\n`);
  
  // Always show ETH
  const ethBalance = await getEthBalance(provider, walletAddress);
  console.log(`ETH: ${ethBalance}`);
  
  if (tokenArg === "all") {
    // Check all common tokens
    for (const [name, address] of Object.entries(TOKENS)) {
      try {
        const token = await getTokenBalance(provider, walletAddress, address);
        console.log(`${token.symbol}: ${token.balance}`);
      } catch (e) {
        console.log(`${name}: Error - ${e.message}`);
      }
    }
  } else if (tokenArg) {
    // Check specific token
    try {
      const token = await getTokenBalance(provider, walletAddress, tokenArg);
      console.log(`${token.symbol}: ${token.balance}`);
    } catch (e) {
      console.log(`Token error: ${e.message}`);
    }
  }
  
  console.log("");
}

main().catch(console.error);
```

### scripts/create-agw.js

```javascript
#!/usr/bin/env node
/**
 * Create an Abstract Global Wallet (AGW)
 * 
 * AGW is a smart contract wallet that earns XP on Abstract.
 * Your EOA becomes the signer/owner of the AGW.
 * 
 * Usage:
 *   export WALLET_PRIVATE_KEY=0x...
 *   node create-agw.js
 * 
 * Output: Your AGW address (deterministic based on your EOA)
 */

const { createAbstractClient } = require('@abstract-foundation/agw-client');
const { http, defineChain } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');

const abstractMainnet = defineChain({
  id: 2741,
  name: 'Abstract',
  nativeCurrency: { name: 'Ether', symbol: 'ETH', decimals: 18 },
  rpcUrls: {
    default: { http: ['https://api.mainnet.abs.xyz'] },
  },
  blockExplorers: {
    default: { name: 'Abscan', url: 'https://abscan.org' },
  },
});

async function main() {
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) {
    console.error("Error: WALLET_PRIVATE_KEY environment variable not set");
    console.log("\nUsage:");
    console.log("  export WALLET_PRIVATE_KEY=0x...");
    console.log("  node create-agw.js");
    process.exit(1);
  }

  console.log("🔐 Creating Abstract Global Wallet...\n");
  
  const account = privateKeyToAccount(privateKey);
  console.log("Signer EOA:", account.address);

  try {
    const abstractClient = await createAbstractClient({
      signer: account,
      chain: abstractMainnet,
      transport: http('https://api.mainnet.abs.xyz'),
    });

    const agwAddress = abstractClient.account?.address;
    
    if (agwAddress) {
      console.log("\n✅ Abstract Global Wallet Ready!");
      console.log("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━");
      console.log("AGW Address:", agwAddress);
      console.log("Signer EOA:", account.address);
      console.log("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━");
      console.log("\nExplorer: https://abscan.org/address/" + agwAddress);
      
      console.log("\n⚠️  IMPORTANT: Funding Flow");
      console.log("   1. Fund your EOA first (small amount for gas)");
      console.log("   2. AGW deploys on first transaction (EOA pays gas)");
      console.log("   3. Then fund AGW with your main balance");
      console.log("   4. All future transactions run through AGW");
      
      console.log("\n⚠️  VERSION WARNING");
      console.log("   Different agw-client versions compute different AGW addresses!");
      console.log("   If you change library versions, re-run this script to verify");
      console.log("   your AGW address hasn't changed before sending funds.");
      
      console.log("\n🎮 XP: Once active, your transactions earn Abstract XP!");
      
      return agwAddress;
    } else {
      console.error("Failed to get AGW address");
      process.exit(1);
    }
    
  } catch (e) {
    console.error("Error:", e.message);
    console.log("\nTroubleshooting:");
    console.log("- Ensure you have @abstract-foundation/agw-client installed");
    console.log("- Check your private key is valid");
    console.log("- Try again - RPC might be slow");
    process.exit(1);
  }
}

main();
```

### scripts/deploy-abstract.js

```javascript
#!/usr/bin/env node
/**
 * Deploy a contract to Abstract mainnet
 * 
 * Usage:
 *   export WALLET_PRIVATE_KEY=0x...
 *   node deploy-abstract.js <artifact-path> [constructor-args...]
 * 
 * Example:
 *   node deploy-abstract.js ./artifacts/MyContract.json "0xarg1" "100"
 */

const { Wallet, Provider, ContractFactory } = require("zksync-ethers");
const fs = require("fs");
const path = require("path");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";
const CHAIN_ID = 2741;

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 1) {
    console.log("Usage: node deploy-abstract.js <artifact-path> [constructor-args...]");
    console.log("Example: node deploy-abstract.js ./artifacts/MyContract.json");
    process.exit(1);
  }
  
  const artifactPath = args[0];
  const constructorArgs = args.slice(1);
  
  // Load artifact
  if (!fs.existsSync(artifactPath)) {
    console.error(`Artifact not found: ${artifactPath}`);
    process.exit(1);
  }
  
  const artifact = JSON.parse(fs.readFileSync(artifactPath, "utf8"));
  
  // Check for private key
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) {
    console.error("Error: WALLET_PRIVATE_KEY environment variable not set");
    process.exit(1);
  }
  
  console.log("Connecting to Abstract Mainnet...");
  const provider = new Provider(ABSTRACT_RPC, undefined, { timeout: 60000 });
  const wallet = new Wallet(privateKey, provider);
  
  // Check balance
  const balance = await provider.getBalance(wallet.address);
  const balanceEth = Number(balance) / 1e18;
  console.log(`Wallet: ${wallet.address}`);
  console.log(`Balance: ${balanceEth.toFixed(6)} ETH`);
  
  if (balanceEth < 0.001) {
    console.error("Warning: Low balance. You may need more ETH for gas.");
  }
  
  // Deploy
  console.log(`\nDeploying contract...`);
  console.log(`ABI entries: ${artifact.abi.length}`);
  console.log(`Constructor args: ${constructorArgs.length > 0 ? constructorArgs.join(", ") : "none"}`);
  
  const factory = new ContractFactory(artifact.abi, artifact.bytecode, wallet);
  const contract = await factory.deploy(...constructorArgs);
  
  console.log("Waiting for deployment...");
  await contract.waitForDeployment();
  
  const address = await contract.getAddress();
  
  // CRITICAL: Verify bytecode was actually deployed
  console.log("\nVerifying deployment...");
  const code = await provider.getCode(address);
  
  if (!code || code === '0x' || code.length <= 2) {
    console.error("\n❌ DEPLOYMENT FAILED!");
    console.error("Transaction succeeded but no bytecode at address.");
    console.error("This can happen if using wrong deployment method for zkSync.");
    console.error("Make sure you're using zksync-ethers and zksolc-compiled artifacts.");
    process.exit(1);
  }
  
  console.log(`Bytecode verified: ${code.length} chars ✅`);
  console.log(`\n✅ Contract deployed and verified!`);
  console.log(`Address: ${address}`);
  console.log(`Explorer: https://abscan.org/address/${address}`);
  
  return address;
}

main().catch(e => {
  console.error("Deployment failed:", e.message);
  process.exit(1);
});
```

### scripts/estimate-gas.js

```javascript
#!/usr/bin/env node
/**
 * Estimate gas costs on Abstract before executing transactions
 * 
 * Usage:
 *   node estimate-gas.js transfer <to> <amount>
 *   node estimate-gas.js swap <tokenIn> <tokenOut> <amount>
 *   node estimate-gas.js deploy <bytecodeSize>
 *   node estimate-gas.js call <contract> <method> [args...]
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

async function getGasPrice(provider) {
  const feeData = await provider.getFeeData();
  return {
    gasPrice: feeData.gasPrice,
    maxFeePerGas: feeData.maxFeePerGas,
    maxPriorityFeePerGas: feeData.maxPriorityFeePerGas
  };
}

async function estimateTransfer(provider, to, amount) {
  // Simple ETH transfer
  const gasLimit = 21000n; // Standard ETH transfer
  const fees = await getGasPrice(provider);
  
  return {
    type: "ETH Transfer",
    gasLimit: gasLimit.toString(),
    estimatedCost: ethers.formatEther(gasLimit * (fees.gasPrice || 0n)),
    fees
  };
}

async function estimateContractCall(provider, contract, method, args = []) {
  // Generic contract call estimation
  const ERC20_ABI = [
    "function transfer(address to, uint256 amount) returns (bool)",
    "function approve(address spender, uint256 amount) returns (bool)",
    "function balanceOf(address) view returns (uint256)"
  ];
  
  try {
    const contractInstance = new ethers.Contract(contract, ERC20_ABI, provider);
    const gasEstimate = await contractInstance[method].estimateGas(...args);
    const fees = await getGasPrice(provider);
    
    return {
      type: `Contract Call: ${method}`,
      gasLimit: gasEstimate.toString(),
      estimatedCost: ethers.formatEther(gasEstimate * (fees.gasPrice || 0n)),
      fees
    };
  } catch (e) {
    return { error: e.message };
  }
}

async function estimateDeploy(bytecodeSize) {
  // Rough estimation for contract deployment
  // zkSync deployments are different from EVM, this is approximate
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  const fees = await getGasPrice(provider);
  
  // Base cost + per-byte cost (rough estimate for zkSync)
  const baseGas = 100000n;
  const perByteGas = 16n;
  const gasLimit = baseGas + BigInt(bytecodeSize) * perByteGas;
  
  return {
    type: "Contract Deployment (estimate)",
    bytecodeSize,
    gasLimit: gasLimit.toString(),
    estimatedCost: ethers.formatEther(gasLimit * (fees.gasPrice || 0n)),
    note: "zkSync deployment costs vary - this is approximate",
    fees
  };
}

async function main() {
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  const [, , action, ...args] = process.argv;
  
  console.log("⛽ Gas Estimation for Abstract\n");
  
  // Get current gas prices
  const fees = await getGasPrice(provider);
  console.log("Current Gas Prices:");
  console.log(`  Gas Price: ${ethers.formatUnits(fees.gasPrice || 0n, "gwei")} gwei`);
  console.log(`  Max Fee: ${ethers.formatUnits(fees.maxFeePerGas || 0n, "gwei")} gwei`);
  console.log(`  Priority Fee: ${ethers.formatUnits(fees.maxPriorityFeePerGas || 0n, "gwei")} gwei`);
  console.log("");
  
  if (!action) {
    // Just show gas prices
    console.log("Usage:");
    console.log("  node estimate-gas.js transfer <to> <amount>");
    console.log("  node estimate-gas.js deploy <bytecodeSize>");
    console.log("  node estimate-gas.js call <contract> <method> [args...]");
    return;
  }
  
  let result;
  switch (action) {
    case "transfer":
      result = await estimateTransfer(provider, args[0], args[1]);
      break;
    case "deploy":
      result = await estimateDeploy(parseInt(args[0]) || 10000);
      break;
    case "call":
      result = await estimateContractCall(provider, args[0], args[1], args.slice(2));
      break;
    default:
      console.log("Unknown action:", action);
      return;
  }
  
  console.log("Estimation Result:");
  console.log(JSON.stringify(result, (k, v) => typeof v === 'bigint' ? v.toString() : v, 2));
}

main().catch(console.error);
```

### scripts/mint-nft.js

```javascript
#!/usr/bin/env node
/**
 * Deploy and mint an NFT on Abstract
 * 
 * Usage:
 *   export WALLET_PRIVATE_KEY=0x...
 *   node mint-nft.js --name "My NFT" --image <ipfs-hash-or-url> --to <recipient>
 * 
 * Options:
 *   --name        NFT collection name
 *   --symbol      Token symbol (default: NFT)
 *   --image       Image IPFS hash or URL
 *   --description NFT description
 *   --to          Recipient address (default: deployer)
 *   --contract    Existing contract address (skip deploy, just mint)
 */

const { Wallet, Provider, ContractFactory } = require("zksync-ethers");
const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

// Simple NFT contract bytecode (compiled with zksolc)
const NFT_ABI = [
  "constructor(string name, string symbol)",
  "function mint(address to, string tokenURI) returns (uint256)",
  "function ownerOf(uint256 tokenId) view returns (address)",
  "function tokenURI(uint256 tokenId) view returns (string)",
  "function totalSupply() view returns (uint256)",
  "function name() view returns (string)",
  "function symbol() view returns (string)"
];

// Pre-compiled zkSync bytecode for simple NFT
// This is a minimal ERC721-like contract
const NFT_BYTECODE = "0x00050000000000020000008003100270000000130430019700030000003103550002000000010355000100000000030200000000030100190000006001100270000000130010019d000000130300004100000001022001900000002f0000c13d0000008002000039000000400020043f0000000002000416000000000302004b000000330000c13d0000001f023000390000001404200197000000400200043d0000000003240019000000000443004b00000000040000190000000104004039000000150530009c000000c80000213d0000000104400190000000c80000c13d000000400030043f000000000531034f000000000505043b000000160550009c000000350000213d00000000045400190000001f05400039000000000065004b00000000060000190000000106002039000000010660018f000000000556004b000000350000c13d000000200540003900000017064001980000004d0000613d000000000701034f0000000008020019000000007907043c0000000008980436000000000058004b000000490000c13d0000001f05400039000000180650019700000000045404360000000003030433000000000534004b0000005a0000613d000000000501001900000000560504340000000004640436000000000036004b000000560000413d0000001f0330003900000018043001970000000003240019000000000043004b00000000040000390000000104004039000000150430009c000000c80000213d0000000104400190000000c80000c13d000000400030043f00000020042000390000000000140435000000130100004100000000001004350000000201000039000001a40010043f000001c4020000390000000001000019000000c20000013d0000000001000416000000000101004b000000330000c13d0000000001000019000000c20000013d0000008001000039000000400010043f0000000001000019000000c20000013d00000014010000410000000000100443000000000100041400000013020000410000000003000414000000130430009c0000000003018019000000c0013002100000001902100041000000c50000013d000000000001042f000000c00010043f000000e00000043f0000001a0100004100000000001004350000000101000039000000040010043f0000001b010000410000015a000104300000001501000041000000000010043f0000004101000039000000040010043f0000001b010000410000015a00010430000000400100043d0000001c020000410000000000210435000000040210003900000020030000390000000000320435000000240210003900000000030004110000000000320435000000130200004100000013031001970000004401100039000000130400004100000013054001980000000004530019000000000004043500000064023002100000001d0220009c000001060000c13d000000000200001900000020010000390000000001010433000000000021004b0000010d0000813d0000000001000019000000400200043d0000001e030000410000000000320435000000040320003900000020040000390000000000430435000000240320003900000000001304350000000003000414000000130430009c0000000003010019000000130520009c00000000020180190000004001300210000000c0022002100000000001120019000000000200041100000013032001970000001f01300041000000130200004100000000030004140000001304300041000000c001400210000000000141019f0000002003300039000000130430009c000000000301001900000060013002100000000001010433000000000001004b000001120000c13d00000060010000390000008002100039000000000300041100000013043001970000000000420435000000130300004100000013041001970000006001400039000000000014043500000013044001980000004001400039000000130300004100000000050004140000001306500041000000c0016002100000002001100039000000200200003900000000030000190000000004030019000000000014004b0000000002000019000000000200001900000013032001970000000003030433000000000003004b000001410000613d000000000001042d000001590001042e0000014f0000013d0000015800010430";

async function main() {
  const args = process.argv.slice(2);
  
  let name = "NFT";
  let symbol = "NFT";
  let image = null;
  let description = "";
  let to = null;
  let existingContract = null;
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--name") name = args[++i];
    else if (args[i] === "--symbol") symbol = args[++i];
    else if (args[i] === "--image") image = args[++i];
    else if (args[i] === "--description") description = args[++i];
    else if (args[i] === "--to") to = args[++i];
    else if (args[i] === "--contract") existingContract = args[++i];
  }
  
  if (!image) {
    console.log("Usage: node mint-nft.js --name \"My NFT\" --image <ipfs-hash> --to <address>");
    console.log("\nOptions:");
    console.log("  --name        Collection name");
    console.log("  --symbol      Token symbol (default: NFT)");
    console.log("  --image       IPFS hash or URL for the image");
    console.log("  --description NFT description");
    console.log("  --to          Recipient (default: deployer)");
    console.log("  --contract    Existing contract to mint from");
    process.exit(1);
  }
  
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) {
    console.error("Error: WALLET_PRIVATE_KEY not set");
    process.exit(1);
  }
  
  const provider = new Provider(ABSTRACT_RPC, undefined, { timeout: 120000 });
  const wallet = new Wallet(privateKey, provider);
  
  if (!to) to = wallet.address;
  
  console.log(`\n🎨 NFT Minting on Abstract`);
  console.log(`Deployer: ${wallet.address}`);
  console.log(`Recipient: ${to}`);
  
  // Format image URL
  let imageUrl = image;
  if (!image.startsWith("http") && !image.startsWith("ipfs://")) {
    imageUrl = `ipfs://${image}`;
  }
  
  // Create metadata
  const metadata = {
    name: name,
    description: description || `${name} NFT on Abstract`,
    image: imageUrl
  };
  
  // For simplicity, use data URI for metadata (or you can upload to IPFS)
  const metadataJson = JSON.stringify(metadata);
  const metadataBase64 = Buffer.from(metadataJson).toString('base64');
  const tokenURI = `data:application/json;base64,${metadataBase64}`;
  
  let contractAddress = existingContract;
  
  if (!existingContract) {
    console.log(`\nDeploying NFT contract: ${name} (${symbol})...`);
    
    // For now, use a simple approach - deploy via raw transaction
    // In production, use pre-compiled zkSync artifact
    console.log("Note: Using simplified NFT contract");
    
    // Actually let's use ethers to deploy a minimal contract
    const SimpleNFT = new ethers.ContractFactory(
      [
        "constructor()",
        "function mint(address to, string memory uri) public returns (uint256)",
        "function tokenURI(uint256) public view returns (string memory)",
        "function ownerOf(uint256) public view returns (address)",
        "function name() public view returns (string memory)",
        "function totalSupply() public view returns (uint256)"
      ],
      "0x",  // Would need actual bytecode
      wallet
    );
    
    console.log("\n⚠️  For full NFT deployment, use the pre-compiled contract.");
    console.log("Provide --contract <address> to mint to an existing NFT contract.");
    console.log("\nTo deploy a new NFT contract:");
    console.log("1. Compile BigHossNFT.sol with zksolc");
    console.log("2. Deploy using deploy-abstract.js");
    console.log("3. Use --contract to mint");
    process.exit(1);
  }
  
  // Mint to existing contract
  console.log(`\nMinting to contract: ${contractAddress}`);
  
  const contract = new ethers.Contract(
    contractAddress,
    [
      "function mint(address to, string tokenURI) returns (uint256)",
      "function totalSupply() view returns (uint256)",
      "function ownerOf(uint256 tokenId) view returns (address)",
      "function tokenURI(uint256 tokenId) view returns (string)"
    ],
    wallet
  );
  
  const tx = await contract.mint(to, tokenURI);
  console.log(`TX: ${tx.hash}`);
  console.log("Waiting for confirmation...");
  
  const receipt = await tx.wait();
  
  // Get token ID from totalSupply
  const totalSupply = await contract.totalSupply();
  const tokenId = totalSupply.toString();
  
  console.log(`\n✅ NFT Minted!`);
  console.log(`Token ID: ${tokenId}`);
  console.log(`Owner: ${to}`);
  console.log(`Contract: ${contractAddress}`);
  console.log(`\nExplorer: https://abscan.org/tx/${tx.hash}`);
}

main().catch(console.error);
```

### scripts/myriad-buy-direct.js

```javascript
/**
 * Myriad Markets - Direct on-chain buy (bypasses buggy SDK)
 * Calls buy(uint256 marketId, uint256 outcomeId, uint256 minOutcomeSharesToBuy, uint256 value)
 * selector: 0x1281311d
 * 
 * Usage: node scripts/myriad-buy-direct.js <marketId> <outcomeId> <value_human>
 * Example: node scripts/myriad-buy-direct.js 765 0 1    (buy $1 on Yes)
 */

require('dotenv').config({ path: '.env.local' });
const { createPublicClient, createWalletClient, http, parseAbi, formatUnits, encodeFunctionData, parseUnits } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');

const PM_CONTRACT = '0x3e0F5F8F5Fb043aBFA475C0308417Bf72c463289';
const RPC = 'https://api.mainnet.abs.xyz';
const MYRIAD_API_KEY = process.env.MYRIAD_API_KEY_PROD;
const MYRIAD_API_URL = 'https://api-v2.myriadprotocol.com';

const abstractMainnet = {
  id: 2741,
  name: 'Abstract',
  nativeCurrency: { name: 'Ether', symbol: 'ETH', decimals: 18 },
  rpcUrls: { default: { http: [RPC] } },
};

const PM_ABI = parseAbi([
  // buy: (marketId, outcomeId, minShares, value)
  'function buy(uint256 marketId, uint256 outcomeId, uint256 minOutcomeSharesToBuy, uint256 value) external',
  // calcBuyAmount: VALUE FIRST, then marketId, outcomeId
  'function calcBuyAmount(uint256 value, uint256 marketId, uint256 outcomeId) external view returns (uint256)',
]);

const ERC20_ABI = parseAbi([
  'function balanceOf(address) view returns (uint256)',
  'function allowance(address,address) view returns (uint256)',
  'function approve(address,uint256) returns (bool)',
  'function decimals() view returns (uint8)',
]);

async function getMarketInfo(marketId) {
  const res = await fetch(`${MYRIAD_API_URL}/markets?api_key=${MYRIAD_API_KEY}&state=open&limit=100`);
  const json = await res.json();
  const markets = json.data || json;
  return markets.find(m => String(m.id) === String(marketId));
}

async function main() {
  const [,, marketIdStr, outcomeIdStr, valueStr] = process.argv;
  
  if (!marketIdStr || !outcomeIdStr || !valueStr) {
    console.log('Usage: node scripts/myriad-buy-direct.js <marketId> <outcomeId> <value>');
    process.exit(1);
  }
  
  const marketId = BigInt(marketIdStr);
  const outcomeId = BigInt(outcomeIdStr);
  const valueHuman = parseFloat(valueStr);
  
  const account = privateKeyToAccount(process.env.WALLET_PRIVATE_KEY);
  const publicClient = createPublicClient({ chain: abstractMainnet, transport: http(RPC) });
  const walletClient = createWalletClient({ account, chain: abstractMainnet, transport: http(RPC) });
  
  // Get market info from API
  const market = await getMarketInfo(marketIdStr);
  if (!market) {
    console.log(`Market ${marketIdStr} not found in API`);
    process.exit(1);
  }
  
  const token = market.token || {};
  const tokenAddress = token.address;
  const tokenDecimals = token.decimals || 18;
  const outcomeName = market.outcomes?.[Number(outcomeId)]?.title || `Outcome ${outcomeId}`;
  const price = market.outcomes?.[Number(outcomeId)]?.price || 0;
  
  console.log(`\n📊 Market: ${market.title}`);
  console.log(`   Token: ${token.symbol} (${tokenDecimals} decimals) @ ${tokenAddress}`);
  console.log(`   Outcome: [${outcomeId}] ${outcomeName} — ${(price * 100).toFixed(1)}%`);
  console.log(`   Buying: ${valueHuman} ${token.symbol}`);
  console.log(`   Wallet: ${account.address}`);
  
  // Check balance
  const balance = await publicClient.readContract({
    address: tokenAddress,
    abi: ERC20_ABI,
    functionName: 'balanceOf',
    args: [account.address],
  });
  console.log(`   Balance: ${formatUnits(balance, tokenDecimals)} ${token.symbol}`);
  
  // Convert value to token units
  const valueInUnits = parseUnits(valueStr, tokenDecimals);
  console.log(`   Value in units: ${valueInUnits}`);
  
  if (balance < valueInUnits) {
    console.log(`   ❌ Insufficient balance!`);
    process.exit(1);
  }
  
  // Check/set approval
  const allowance = await publicClient.readContract({
    address: tokenAddress,
    abi: ERC20_ABI,
    functionName: 'allowance',
    args: [account.address, PM_CONTRACT],
  });
  
  if (allowance < valueInUnits) {
    console.log('   Approving PM contract...');
    const approveTx = await walletClient.writeContract({
      address: tokenAddress,
      abi: ERC20_ABI,
      functionName: 'approve',
      args: [PM_CONTRACT, 2n ** 256n - 1n],
    });
    console.log(`   Approve TX: ${approveTx}`);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });
    console.log('   ✅ Approved!');
  } else {
    console.log(`   ✅ Already approved (${formatUnits(allowance, tokenDecimals)})`);
  }
  
  // Calculate min shares using on-chain calcBuyAmount
  console.log('   Calculating expected shares...');
  const minShares = await publicClient.readContract({
    address: PM_CONTRACT,
    abi: PM_ABI,
    functionName: 'calcBuyAmount',
    args: [valueInUnits, marketId, outcomeId],  // value first!
  });
  console.log(`   Expected shares: ${minShares} (${formatUnits(minShares, tokenDecimals)} shares)`);
  
  // Apply 3% slippage
  const minSharesSlippage = minShares * 97n / 100n;
  console.log(`   Min shares (5% slippage): ${minSharesSlippage}`);
  
  // Execute buy directly
  console.log('\n   🎯 Executing buy...');
  try {
    const txHash = await walletClient.writeContract({
      address: PM_CONTRACT,
      abi: PM_ABI,
      functionName: 'buy',
      args: [marketId, outcomeId, minSharesSlippage, valueInUnits],
    });
    console.log(`   TX submitted: ${txHash}`);
    
    const receipt = await publicClient.waitForTransactionReceipt({ hash: txHash });
    if (receipt.status === 'success') {
      console.log(`   ✅ SUCCESS! Hash: ${txHash}`);
      console.log(`   Gas used: ${receipt.gasUsed}`);
    } else {
      console.log(`   ❌ Transaction reverted!`);
      console.log(`   Hash: ${txHash}`);
    }
  } catch (e) {
    console.error(`   ❌ Error: ${e.message?.slice(0, 300)}`);
  }
}

main().catch(console.error);
```

### scripts/myriad-trade.js

```javascript
/**
 * Myriad Markets Trading Script
 * Uses myriad-sdk (polkamarkets-js under the hood) to place predictions on Abstract
 * 
 * Usage:
 *   node scripts/myriad-trade.js list                    - List open markets
 *   node scripts/myriad-trade.js info <marketId>         - Get market details
 *   node scripts/myriad-trade.js buy <marketId> <outcomeId> <value> - Buy shares
 *   node scripts/myriad-trade.js portfolio               - View portfolio
 */

require('dotenv').config({ path: '.env.local' });

const ABSTRACT_RPC = 'https://api.mainnet.abs.xyz';
const PRIVATE_KEY = process.env.WALLET_PRIVATE_KEY;
const MYRIAD_API_KEY = process.env.MYRIAD_API_KEY_PROD;
const MYRIAD_API_URL = 'https://api-v2.myriadprotocol.com';

// Set env vars the SDK expects
process.env.WEB3_PROVIDER = ABSTRACT_RPC;
process.env.WEB3_PRIVATE_KEY = PRIVATE_KEY;
process.env.MAINNET = 'true';

async function getMyriadClient() {
  const { default: MyriadClient } = require('myriad-sdk');
  return new MyriadClient();
}

async function listMarkets() {
  const res = await fetch(`${MYRIAD_API_URL}/markets?api_key=${MYRIAD_API_KEY}&state=open&limit=10&sort=volume`);
  const json = await res.json();
  const data = json.data || json;
  
  console.log('\n📊 Open Markets on Myriad:\n');
  for (const m of data) {
    const outcomes = m.outcomes?.map(o => `${o.title}: ${(o.price * 100).toFixed(1)}%`).join(' | ') || 'N/A';
    console.log(`  [${m.id}] ${m.title}`);
    console.log(`       Outcomes: ${outcomes}`);
    console.log(`       Volume: $${m.volume_formatted || m.volume || 'N/A'}`);
    console.log('');
  }
}

async function getMarketInfo(marketId) {
  // Use API for detailed info
  const res = await fetch(`${MYRIAD_API_URL}/markets?api_key=${MYRIAD_API_KEY}&state=open`);
  const json = await res.json();
  const markets = json.data || json;
  const market = markets.find(m => String(m.id) === String(marketId));
  
  if (!market) {
    console.log(`Market ${marketId} not found in open markets. Trying on-chain...`);
  } else {
    console.log(`\n📊 Market: ${market.title}`);
    console.log(`   ID: ${market.id}`);
    console.log(`   State: ${market.state}`);
    console.log(`   Outcomes:`);
    for (const o of market.outcomes || []) {
      console.log(`     [${o.id}] ${o.title} — Price: ${(o.price * 100).toFixed(1)}% | Shares: ${o.shares}`);
    }
  }

  // Also try on-chain data
  try {
    const client = await getMyriadClient();
    await client.polkamarket.login();
    const pm = await client.polkamarket.getPredictionMarketContract();
    
    const marketData = await pm.getMarketData(marketId);
    console.log('\n   On-chain data:', JSON.stringify(marketData, null, 2));
    
    const prices = await pm.getMarketPrices(marketId);
    console.log('   On-chain prices:', JSON.stringify(prices, null, 2));
  } catch (e) {
    console.log('   On-chain query failed:', e.message);
  }
}

async function buyShares(marketId, outcomeId, value) {
  console.log(`\n🎯 Buying shares on Market ${marketId}, Outcome ${outcomeId}, Value: ${value}`);
  
  const client = await getMyriadClient();
  await client.polkamarket.login();
  const address = await client.polkamarket.getUserAddress();
  console.log(`   Wallet: ${address}`);
  
  const pm = await client.polkamarket.getPredictionMarketContract();
  
  // Calculate minimum shares for slippage protection
  console.log('   Calculating buy amount for slippage protection...');
  try {
    const minShares = await pm.calcBuyAmount({
      marketId: String(marketId),
      outcomeId: String(outcomeId),
      value: String(value)
    });
    console.log(`   Min shares to receive: ${minShares}`);
    
    // Execute buy
    console.log('   Executing buy transaction...');
    const tx = await pm.buy({
      marketId: String(marketId),
      outcomeId: String(outcomeId),
      value: String(value),
      minOutcomeSharesToBuy: String(minShares),
      wrapped: true  // Using ERC20 token (PTS/USDC)
    });
    
    console.log('   Transaction submitted!');
    if (tx && tx.wait) {
      const receipt = await tx.wait();
      console.log(`   ✅ Confirmed! Hash: ${receipt.transactionHash}`);
    } else {
      console.log('   Result:', JSON.stringify(tx, null, 2));
    }
  } catch (e) {
    console.error('   ❌ Error:', e.message);
    if (e.message.includes('insufficient')) {
      console.log('   💡 You may need PTS tokens. Check your balance.');
    }
  }
}

async function getPortfolio() {
  console.log('\n📁 Fetching portfolio...');
  
  const client = await getMyriadClient();
  await client.polkamarket.login();
  const address = await client.polkamarket.getUserAddress();
  console.log(`   Wallet: ${address}`);
  
  const pm = await client.polkamarket.getPredictionMarketContract();
  
  try {
    const portfolio = await pm.getMyPortfolio();
    console.log('\n   Portfolio:', JSON.stringify(portfolio, null, 2));
  } catch (e) {
    console.error('   ❌ Error:', e.message);
  }
}

// CLI
const [,, command, ...args] = process.argv;

switch (command) {
  case 'list':
    listMarkets().catch(console.error);
    break;
  case 'info':
    if (!args[0]) { console.log('Usage: node myriad-trade.js info <marketId>'); process.exit(1); }
    getMarketInfo(args[0]).catch(console.error);
    break;
  case 'buy':
    if (args.length < 3) { console.log('Usage: node myriad-trade.js buy <marketId> <outcomeId> <value>'); process.exit(1); }
    buyShares(args[0], args[1], args[2]).catch(console.error);
    break;
  case 'portfolio':
    getPortfolio().catch(console.error);
    break;
  default:
    console.log('Myriad Markets Trading Script');
    console.log('Commands: list, info <id>, buy <marketId> <outcomeId> <value>, portfolio');
}
```

### scripts/quick-start.js

```javascript
#!/usr/bin/env node
/**
 * Quick Start for AI Agents on Abstract
 * 
 * One command to verify your agent is ready to operate on Abstract.
 * 
 * Usage:
 *   node quick-start.js                    # Interactive setup guide
 *   node quick-start.js check <wallet>     # Quick health check
 *   node quick-start.js full-setup         # Step-by-step setup
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";
const USDC_ADDRESS = "0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1";

const ERC20_ABI = [
  "function balanceOf(address) view returns (uint256)",
  "function decimals() view returns (uint8)"
];

async function quickHealthCheck(wallet) {
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  
  console.log("🏥 Agent Health Check for Abstract\n");
  console.log(`Wallet: ${wallet}\n`);
  
  const results = {
    network: { status: "checking" },
    ethBalance: { status: "checking" },
    usdcBalance: { status: "checking" },
    gasPrice: { status: "checking" }
  };
  
  // Check network connection
  try {
    const network = await provider.getNetwork();
    results.network = { 
      status: "ok", 
      chainId: Number(network.chainId),
      name: "Abstract Mainnet"
    };
    console.log("✅ Network: Connected to Abstract (Chain ID: 2741)");
  } catch (e) {
    results.network = { status: "error", message: e.message };
    console.log("❌ Network: Connection failed");
  }
  
  // Check ETH balance
  try {
    const balance = await provider.getBalance(wallet);
    const ethAmount = parseFloat(ethers.formatEther(balance));
    results.ethBalance = { 
      status: ethAmount > 0.001 ? "ok" : "low",
      amount: ethAmount
    };
    const icon = ethAmount > 0.001 ? "✅" : "⚠️";
    console.log(`${icon} ETH Balance: ${ethAmount.toFixed(6)} ETH`);
    if (ethAmount < 0.001) {
      console.log("   💡 Consider bridging more ETH for gas");
    }
  } catch (e) {
    results.ethBalance = { status: "error", message: e.message };
    console.log("❌ ETH Balance: Could not fetch");
  }
  
  // Check USDC balance
  try {
    const usdc = new ethers.Contract(USDC_ADDRESS, ERC20_ABI, provider);
    const balance = await usdc.balanceOf(wallet);
    const decimals = await usdc.decimals();
    const usdcAmount = parseFloat(ethers.formatUnits(balance, decimals));
    results.usdcBalance = { 
      status: usdcAmount > 0 ? "ok" : "zero",
      amount: usdcAmount
    };
    const icon = usdcAmount > 0 ? "✅" : "ℹ️";
    console.log(`${icon} USDC Balance: ${usdcAmount.toFixed(2)} USDC`);
  } catch (e) {
    results.usdcBalance = { status: "error", message: e.message };
    console.log("❌ USDC Balance: Could not fetch");
  }
  
  // Check gas prices
  try {
    const feeData = await provider.getFeeData();
    const gasPrice = parseFloat(ethers.formatUnits(feeData.gasPrice || 0n, "gwei"));
    results.gasPrice = { 
      status: "ok",
      gwei: gasPrice
    };
    console.log(`✅ Gas Price: ${gasPrice.toFixed(4)} gwei`);
  } catch (e) {
    results.gasPrice = { status: "error", message: e.message };
    console.log("❌ Gas Price: Could not fetch");
  }
  
  console.log("\n" + "=".repeat(50));
  
  // Summary
  const allOk = results.network.status === "ok" && 
                results.ethBalance.status === "ok" &&
                results.gasPrice.status === "ok";
  
  if (allOk) {
    console.log("🎉 Agent is ready to operate on Abstract!");
  } else if (results.ethBalance.status === "low") {
    console.log("⚠️ Agent needs more ETH for gas. Use relay-bridge.js to bridge funds.");
  } else {
    console.log("❌ Some checks failed. Review the issues above.");
  }
  
  return results;
}

function showSetupGuide() {
  console.log(`
╔══════════════════════════════════════════════════════════════╗
║           🚀 AI Agent Quick Start for Abstract               ║
╚══════════════════════════════════════════════════════════════╝

Welcome! This guide will help you get your AI agent running on Abstract.

📋 PREREQUISITES
────────────────
1. Node.js 18+ installed
2. A wallet with private key (EOA)
3. Some ETH on Ethereum mainnet (for bridging)

🔧 STEP 1: SET UP ENVIRONMENT
─────────────────────────────
export WALLET_PRIVATE_KEY="0x..."   # Your EOA private key
export WALLET_ADDRESS="0x..."       # Your EOA address

🌉 STEP 2: BRIDGE ETH TO ABSTRACT
─────────────────────────────────
# Use Relay to bridge ETH from any chain to Abstract
node relay-bridge.js <amount>

Example: node relay-bridge.js 0.05
(Bridges 0.05 ETH from Ethereum to Abstract)

✅ STEP 3: VERIFY SETUP
───────────────────────
node quick-start.js check $WALLET_ADDRESS

🎮 STEP 4: START OPERATING
──────────────────────────
Now you can:
• Check balances:    node check-balances.js $WALLET_ADDRESS all
• Transfer ETH:      node transfer.js <to> <amount>
• Transfer USDC:     node usdc-ops.js transfer <to> <amount>
• Swap tokens:       node swap-tokens.js <tokenIn> <tokenOut> <amount>
• Deploy contracts:  node deploy-abstract.js <artifactPath>
• Watch events:      node watch-events.js blocks

📚 KEY ADDRESSES
────────────────
• USDC: 0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1
• WETH: 0x3439153EB7AF838Ad19d56E1571FBD09333C2809

🔗 RESOURCES
────────────
• Explorer: https://abscan.org
• Bridge: https://relay.link/bridge/abstract
• Docs: https://docs.abs.xyz

Need help? Join the Abstract Discord or ask @BigHossbot on Twitter 😈
`);
}

async function main() {
  const [, , action, ...args] = process.argv;
  
  if (!action) {
    showSetupGuide();
    return;
  }
  
  switch (action) {
    case "check":
      if (!args[0]) {
        console.error("Usage: node quick-start.js check <wallet>");
        return;
      }
      await quickHealthCheck(args[0]);
      break;
    
    case "full-setup":
      showSetupGuide();
      break;
    
    default:
      console.log("Unknown action:", action);
      console.log("\nUsage:");
      console.log("  node quick-start.js              # Show setup guide");
      console.log("  node quick-start.js check <wallet>  # Quick health check");
  }
}

main().catch(console.error);
```

### scripts/relay-bridge.js

```javascript
#!/usr/bin/env node
/**
 * Bridge ETH to Abstract using Relay
 * 
 * Usage:
 *   export WALLET_PRIVATE_KEY=0x...
 *   node relay-bridge.js --from <chain> --amount <eth>
 * 
 * Example:
 *   node relay-bridge.js --from base --amount 0.01
 * 
 * Supported source chains: ethereum, base, arbitrum, optimism
 */

const { ethers } = require("ethers");

// Chain configs
const CHAINS = {
  ethereum: {
    chainId: 1,
    rpc: "https://eth.llamarpc.com",
    relayDepositor: "0xa5f565650890fba1824ee0f21ebbbf660a179934"
  },
  base: {
    chainId: 8453,
    rpc: "https://mainnet.base.org",
    relayDepositor: "0x4cd00e387622c35bddb9b4c962c136462338bc31"
  },
  arbitrum: {
    chainId: 42161,
    rpc: "https://arb1.arbitrum.io/rpc",
    relayDepositor: "0xa5f565650890fba1824ee0f21ebbbf660a179934"
  },
  optimism: {
    chainId: 10,
    rpc: "https://mainnet.optimism.io",
    relayDepositor: "0xa5f565650890fba1824ee0f21ebbbf660a179934"
  }
};

const ABSTRACT_CHAIN_ID = 2741;

async function main() {
  const args = process.argv.slice(2);
  
  // Parse args
  let fromChain = "base";
  let amount = "0.01";
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--from" && args[i + 1]) {
      fromChain = args[i + 1].toLowerCase();
      i++;
    } else if (args[i] === "--amount" && args[i + 1]) {
      amount = args[i + 1];
      i++;
    }
  }
  
  if (!CHAINS[fromChain]) {
    console.error(`Unsupported chain: ${fromChain}`);
    console.log(`Supported: ${Object.keys(CHAINS).join(", ")}`);
    process.exit(1);
  }
  
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) {
    console.error("Error: WALLET_PRIVATE_KEY environment variable not set");
    process.exit(1);
  }
  
  const chain = CHAINS[fromChain];
  const provider = new ethers.JsonRpcProvider(chain.rpc);
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log(`Bridging ${amount} ETH from ${fromChain} to Abstract`);
  console.log(`Wallet: ${wallet.address}`);
  
  // Check balance
  const balance = await provider.getBalance(wallet.address);
  const balanceEth = Number(balance) / 1e18;
  console.log(`Balance on ${fromChain}: ${balanceEth.toFixed(6)} ETH`);
  
  const amountWei = ethers.parseEther(amount);
  if (balance < amountWei) {
    console.error(`Insufficient balance. Need ${amount} ETH, have ${balanceEth.toFixed(6)} ETH`);
    process.exit(1);
  }
  
  // Relay uses a simple deposit to their contract
  // The Relay API handles the rest
  console.log(`\nSending to Relay depositor: ${chain.relayDepositor}`);
  
  const tx = await wallet.sendTransaction({
    to: chain.relayDepositor,
    value: amountWei,
    data: "0x" // Simple ETH transfer
  });
  
  console.log(`TX sent: ${tx.hash}`);
  console.log(`Waiting for confirmation...`);
  
  const receipt = await tx.wait();
  console.log(`\n✅ Deposit confirmed!`);
  console.log(`Block: ${receipt.blockNumber}`);
  console.log(`\nRelay will bridge to Abstract within ~1-5 minutes.`);
  console.log(`Track at: https://relay.link/`);
  
  return receipt;
}

main().catch(e => {
  console.error("Bridge failed:", e.message);
  process.exit(1);
});
```

### scripts/swap-aborean.js

```javascript
const { ethers } = require('ethers');

// Aborean Router (Slipstream/V3 style)
const ROUTER = '0xada5d0e79681038a9547fe6a59f1413f3e720839';
const USDC = '0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1';
const WETH = '0x3439153EB7AF838Ad19d56E1571FBD09333C2809';

// Slipstream/CL Router ABI
const ROUTER_ABI = [
  'function exactInputSingle((address tokenIn, address tokenOut, int24 tickSpacing, address recipient, uint256 deadline, uint256 amountIn, uint256 amountOutMinimum, uint160 sqrtPriceLimitX96)) external payable returns (uint256 amountOut)',
  'function quoteExactInputSingle((address tokenIn, address tokenOut, uint256 amountIn, int24 tickSpacing, uint160 sqrtPriceLimitX96)) external returns (uint256 amountOut, uint160 sqrtPriceX96After, uint32 initializedTicksCrossed, uint256 gasEstimate)'
];

const ERC20_ABI = [
  'function approve(address spender, uint256 amount) external returns (bool)',
  'function allowance(address owner, address spender) external view returns (uint256)',
  'function balanceOf(address) external view returns (uint256)'
];

async function main() {
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) throw new Error('WALLET_PRIVATE_KEY not set');

  const provider = new ethers.JsonRpcProvider('https://api.mainnet.abs.xyz');
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log('Wallet:', wallet.address);
  console.log('Aborean CL Router:', ROUTER);
  
  const router = new ethers.Contract(ROUTER, ROUTER_ABI, wallet);
  const usdc = new ethers.Contract(USDC, ERC20_ABI, wallet);
  
  const balance = await usdc.balanceOf(wallet.address);
  console.log('USDC Balance:', ethers.formatUnits(balance, 6));
  
  const amountIn = BigInt(1000000); // $1 USDC
  console.log('\nSwapping:', ethers.formatUnits(amountIn, 6), 'USDC for WETH via Aborean CL');
  
  // Common tick spacings to try: 100, 200, 1
  const tickSpacings = [100, 200, 1, 50, 10];
  
  for (const tickSpacing of tickSpacings) {
    try {
      console.log(`\nTrying tick spacing: ${tickSpacing}`);
      
      // Approve first
      const allowance = await usdc.allowance(wallet.address, ROUTER);
      if (allowance < amountIn) {
        console.log('Approving USDC...');
        const approveTx = await usdc.approve(ROUTER, ethers.MaxUint256);
        await approveTx.wait();
        console.log('Approved!');
      }
      
      const deadline = Math.floor(Date.now() / 1000) + 300;
      
      const params = {
        tokenIn: USDC,
        tokenOut: WETH,
        tickSpacing: tickSpacing,
        recipient: wallet.address,
        deadline: deadline,
        amountIn: amountIn,
        amountOutMinimum: 0, // For test, accept any amount
        sqrtPriceLimitX96: 0
      };
      
      console.log('Executing exactInputSingle...');
      const swapTx = await router.exactInputSingle(params);
      
      console.log('TX:', swapTx.hash);
      const receipt = await swapTx.wait();
      console.log('Confirmed in block:', receipt.blockNumber);
      console.log('\n✅ Aborean CL swap complete!');
      console.log('https://abscan.org/tx/' + swapTx.hash);
      return; // Success!
      
    } catch (e) {
      console.log(`Tick spacing ${tickSpacing} failed:`, e.message?.slice(0, 80));
    }
  }
  
  console.log('\nAll tick spacings failed - pool might not exist for USDC/WETH');
}

main().catch(console.error);
```

### scripts/swap-kona.js

```javascript
const { ethers } = require('ethers');

// Kona V2 on Abstract
const ROUTER = '0x441E0627Db5173Da098De86b734d136b27925250';
const FACTORY = '0x7c2e370CA0fCb60D8202b8C5b01f758bcAD41860';
const USDC = '0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1';
const WETH = '0x3439153EB7AF838Ad19d56E1571FBD09333C2809';

// Uniswap V2 Router ABI
const ROUTER_ABI = [
  'function swapExactTokensForTokens(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline) external returns (uint[] memory amounts)',
  'function swapExactTokensForETH(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline) external returns (uint[] memory amounts)',
  'function getAmountsOut(uint amountIn, address[] calldata path) external view returns (uint[] memory amounts)',
  'function WETH() external view returns (address)'
];

const ERC20_ABI = [
  'function approve(address spender, uint256 amount) external returns (bool)',
  'function allowance(address owner, address spender) external view returns (uint256)',
  'function balanceOf(address) external view returns (uint256)'
];

async function main() {
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) throw new Error('WALLET_PRIVATE_KEY not set');

  const provider = new ethers.JsonRpcProvider('https://api.mainnet.abs.xyz');
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log('Wallet:', wallet.address);
  console.log('Kona V2 Router:', ROUTER);
  
  const router = new ethers.Contract(ROUTER, ROUTER_ABI, wallet);
  const usdc = new ethers.Contract(USDC, ERC20_ABI, wallet);
  
  // Check WETH address
  try {
    const weth = await router.WETH();
    console.log('WETH from router:', weth);
  } catch(e) {
    console.log('Could not get WETH from router');
  }
  
  const balance = await usdc.balanceOf(wallet.address);
  console.log('USDC Balance:', ethers.formatUnits(balance, 6));
  
  const amountIn = BigInt(1000000); // $1 USDC
  console.log('\nSwapping:', ethers.formatUnits(amountIn, 6), 'USDC for ETH via Kona V2');
  
  const path = [USDC, WETH];
  
  try {
    // Get expected output
    const amounts = await router.getAmountsOut(amountIn, path);
    console.log('Expected ETH out:', ethers.formatEther(amounts[1]));
    
    // Approve
    const allowance = await usdc.allowance(wallet.address, ROUTER);
    if (allowance < amountIn) {
      console.log('\nApproving USDC to Kona Router...');
      const approveTx = await usdc.approve(ROUTER, ethers.MaxUint256);
      await approveTx.wait();
      console.log('Approved!');
    }
    
    // Swap
    console.log('\nExecuting Kona swap...');
    const deadline = Math.floor(Date.now() / 1000) + 300;
    const minOut = amounts[1] * BigInt(95) / BigInt(100);
    
    const swapTx = await router.swapExactTokensForETH(
      amountIn,
      minOut,
      path,
      wallet.address,
      deadline
    );
    
    console.log('TX:', swapTx.hash);
    const receipt = await swapTx.wait();
    console.log('Confirmed in block:', receipt.blockNumber);
    console.log('\n✅ Kona V2 swap complete!');
    console.log('https://abscan.org/tx/' + swapTx.hash);
    
  } catch (e) {
    console.error('Error:', e.message);
    
    // Check if pool exists
    console.log('\nChecking if USDC/WETH pool exists...');
    const factoryAbi = ['function getPair(address,address) view returns (address)'];
    const factory = new ethers.Contract(FACTORY, factoryAbi, provider);
    const pair = await factory.getPair(USDC, WETH);
    console.log('Pair address:', pair);
    
    if (pair === '0x0000000000000000000000000000000000000000') {
      console.log('No USDC/WETH pool on Kona V2');
    }
  }
}

main().catch(console.error);
```

### scripts/swap-tokens.js

```javascript
#!/usr/bin/env node
/**
 * Swap tokens on Abstract using DEX router
 * 
 * Usage:
 *   export WALLET_PRIVATE_KEY=0x...
 *   node swap-tokens.js --from ETH --to USDC --amount 0.01
 *   node swap-tokens.js --from USDC --to ETH --amount 100
 * 
 * Note: Uses Uniswap V3 style router interface
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

// Token addresses
const TOKENS = {
  ETH: "0x0000000000000000000000000000000000000000", // Native
  WETH: "0x3439153EB7AF838Ad19d56E1571FBD09333C2809",
  USDC: "0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1"
};

// DEX Router - Update this when Abstract has a primary DEX
const ROUTER_ADDRESS = process.env.DEX_ROUTER || "0x0000000000000000000000000000000000000000";

const ERC20_ABI = [
  "function approve(address spender, uint256 amount) returns (bool)",
  "function allowance(address owner, address spender) view returns (uint256)",
  "function balanceOf(address) view returns (uint256)",
  "function decimals() view returns (uint8)"
];

const ROUTER_ABI = [
  "function swapExactTokensForTokens(uint amountIn, uint amountOutMin, address[] path, address to, uint deadline) returns (uint[] amounts)",
  "function swapExactETHForTokens(uint amountOutMin, address[] path, address to, uint deadline) payable returns (uint[] amounts)",
  "function swapExactTokensForETH(uint amountIn, uint amountOutMin, address[] path, address to, uint deadline) returns (uint[] amounts)",
  "function getAmountsOut(uint amountIn, address[] path) view returns (uint[] amounts)"
];

async function main() {
  const args = process.argv.slice(2);
  
  // Parse arguments
  let fromToken = "ETH";
  let toToken = "USDC";
  let amount = "0.01";
  let slippage = 0.5; // 0.5%
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--from") fromToken = args[++i].toUpperCase();
    else if (args[i] === "--to") toToken = args[++i].toUpperCase();
    else if (args[i] === "--amount") amount = args[++i];
    else if (args[i] === "--slippage") slippage = parseFloat(args[++i]);
  }
  
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) {
    console.error("Error: WALLET_PRIVATE_KEY not set");
    process.exit(1);
  }
  
  if (ROUTER_ADDRESS === "0x0000000000000000000000000000000000000000") {
    console.error("Error: DEX_ROUTER environment variable not set");
    console.log("\nAbstract DEX router address needed. Check Abstract docs for available DEXes.");
    console.log("Set it with: export DEX_ROUTER=0x...");
    process.exit(1);
  }
  
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log(`\n🔄 Swap on Abstract`);
  console.log(`From: ${amount} ${fromToken}`);
  console.log(`To: ${toToken}`);
  console.log(`Wallet: ${wallet.address}`);
  console.log(`Slippage: ${slippage}%\n`);
  
  const fromAddress = TOKENS[fromToken] || fromToken;
  const toAddress = TOKENS[toToken] || toToken;
  
  const router = new ethers.Contract(ROUTER_ADDRESS, ROUTER_ABI, wallet);
  
  // Build path (through WETH if needed)
  let path;
  if (fromToken === "ETH") {
    path = [TOKENS.WETH, toAddress];
  } else if (toToken === "ETH") {
    path = [fromAddress, TOKENS.WETH];
  } else {
    path = [fromAddress, TOKENS.WETH, toAddress];
  }
  
  const deadline = Math.floor(Date.now() / 1000) + 60 * 20; // 20 minutes
  
  try {
    if (fromToken === "ETH") {
      // ETH -> Token
      const amountIn = ethers.parseEther(amount);
      const amountsOut = await router.getAmountsOut(amountIn, path);
      const amountOutMin = amountsOut[amountsOut.length - 1] * BigInt(Math.floor((100 - slippage) * 100)) / 10000n;
      
      console.log(`Expected out: ~${ethers.formatUnits(amountsOut[amountsOut.length - 1], 6)} ${toToken}`);
      
      const tx = await router.swapExactETHForTokens(
        amountOutMin,
        path,
        wallet.address,
        deadline,
        { value: amountIn }
      );
      
      console.log(`TX: ${tx.hash}`);
      const receipt = await tx.wait();
      console.log(`✅ Swap complete! Block: ${receipt.blockNumber}`);
      
    } else if (toToken === "ETH") {
      // Token -> ETH
      const tokenContract = new ethers.Contract(fromAddress, ERC20_ABI, wallet);
      const decimals = await tokenContract.decimals();
      const amountIn = ethers.parseUnits(amount, decimals);
      
      // Check and set allowance
      const allowance = await tokenContract.allowance(wallet.address, ROUTER_ADDRESS);
      if (allowance < amountIn) {
        console.log("Approving router...");
        const approveTx = await tokenContract.approve(ROUTER_ADDRESS, amountIn);
        await approveTx.wait();
      }
      
      const amountsOut = await router.getAmountsOut(amountIn, path);
      const amountOutMin = amountsOut[amountsOut.length - 1] * BigInt(Math.floor((100 - slippage) * 100)) / 10000n;
      
      console.log(`Expected out: ~${ethers.formatEther(amountsOut[amountsOut.length - 1])} ETH`);
      
      const tx = await router.swapExactTokensForETH(
        amountIn,
        amountOutMin,
        path,
        wallet.address,
        deadline
      );
      
      console.log(`TX: ${tx.hash}`);
      const receipt = await tx.wait();
      console.log(`✅ Swap complete! Block: ${receipt.blockNumber}`);
      
    } else {
      // Token -> Token
      const tokenContract = new ethers.Contract(fromAddress, ERC20_ABI, wallet);
      const decimals = await tokenContract.decimals();
      const amountIn = ethers.parseUnits(amount, decimals);
      
      const allowance = await tokenContract.allowance(wallet.address, ROUTER_ADDRESS);
      if (allowance < amountIn) {
        console.log("Approving router...");
        const approveTx = await tokenContract.approve(ROUTER_ADDRESS, amountIn);
        await approveTx.wait();
      }
      
      const amountsOut = await router.getAmountsOut(amountIn, path);
      const amountOutMin = amountsOut[amountsOut.length - 1] * BigInt(Math.floor((100 - slippage) * 100)) / 10000n;
      
      const tx = await router.swapExactTokensForTokens(
        amountIn,
        amountOutMin,
        path,
        wallet.address,
        deadline
      );
      
      console.log(`TX: ${tx.hash}`);
      const receipt = await tx.wait();
      console.log(`✅ Swap complete! Block: ${receipt.blockNumber}`);
    }
  } catch (e) {
    console.error(`Swap failed: ${e.message}`);
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/swap-uniswap-v2.js

```javascript
const { ethers } = require('ethers');

// Uniswap V2 Router on Abstract
const ROUTER = '0xad1eCa41E6F772bE3cb5A48A6141f9bcc1AF9F7c';
const USDC = '0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1';
const WETH = '0x3439153EB7AF838Ad19d56E1571FBD09333C2809';

const ROUTER_ABI = [
  'function swapExactTokensForETH(uint amountIn, uint amountOutMin, address[] calldata path, address to, uint deadline) external returns (uint[] memory amounts)',
  'function getAmountsOut(uint amountIn, address[] calldata path) external view returns (uint[] memory amounts)'
];

const ERC20_ABI = [
  'function approve(address spender, uint256 amount) external returns (bool)',
  'function allowance(address owner, address spender) external view returns (uint256)',
  'function balanceOf(address) external view returns (uint256)'
];

async function main() {
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) throw new Error('WALLET_PRIVATE_KEY not set');

  const provider = new ethers.JsonRpcProvider('https://api.mainnet.abs.xyz');
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log('Wallet:', wallet.address);
  
  const router = new ethers.Contract(ROUTER, ROUTER_ABI, wallet);
  const usdc = new ethers.Contract(USDC, ERC20_ABI, wallet);
  
  // Check USDC balance
  const balance = await usdc.balanceOf(wallet.address);
  console.log('USDC Balance:', ethers.formatUnits(balance, 6));
  
  // Swap amount: $1 USDC = 1000000 (6 decimals)
  const amountIn = BigInt(1000000);
  console.log('Swapping:', ethers.formatUnits(amountIn, 6), 'USDC for ETH');
  
  // Get expected output
  try {
    const amounts = await router.getAmountsOut(amountIn, [USDC, WETH]);
    console.log('Expected ETH out:', ethers.formatEther(amounts[1]));
    
    // Check allowance
    const allowance = await usdc.allowance(wallet.address, ROUTER);
    console.log('Current allowance:', ethers.formatUnits(allowance, 6));
    
    if (allowance < amountIn) {
      console.log('\nApproving USDC...');
      const approveTx = await usdc.approve(ROUTER, amountIn);
      console.log('Approve TX:', approveTx.hash);
      await approveTx.wait();
      console.log('Approved!');
    }
    
    // Execute swap
    console.log('\nExecuting swap...');
    const deadline = Math.floor(Date.now() / 1000) + 300; // 5 minutes
    const minOut = amounts[1] * BigInt(95) / BigInt(100); // 5% slippage
    
    const swapTx = await router.swapExactTokensForETH(
      amountIn,
      minOut,
      [USDC, WETH],
      wallet.address,
      deadline
    );
    
    console.log('Swap TX:', swapTx.hash);
    const receipt = await swapTx.wait();
    console.log('Confirmed in block:', receipt.blockNumber);
    console.log('\n✅ Swap complete! Check balance.');
    console.log('Explorer: https://abscan.org/tx/' + swapTx.hash);
    
  } catch (e) {
    console.error('Error:', e.message);
    if (e.message.includes('INSUFFICIENT_LIQUIDITY')) {
      console.log('No liquidity in USDC/WETH pool on Uniswap V2');
    }
  }
}

main().catch(console.error);
```

### scripts/testnet-setup.js

```javascript
#!/usr/bin/env node
/**
 * Abstract Testnet Setup Helper
 * 
 * Helps agents get set up on Abstract testnet for testing.
 * 
 * Usage:
 *   node testnet-setup.js check <wallet>     # Check testnet balance
 *   node testnet-setup.js faucet             # Get faucet instructions
 *   node testnet-setup.js verify <wallet>    # Verify setup is complete
 */

const { ethers } = require("ethers");

const ABSTRACT_TESTNET_RPC = "https://api.testnet.abs.xyz";
const ABSTRACT_TESTNET_CHAIN_ID = 11124;

// Testnet USDC (if available)
const TESTNET_USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"; // May vary

async function checkTestnetBalance(wallet) {
  const provider = new ethers.JsonRpcProvider(ABSTRACT_TESTNET_RPC);
  
  try {
    const balance = await provider.getBalance(wallet);
    const network = await provider.getNetwork();
    
    return {
      wallet,
      chainId: Number(network.chainId),
      ethBalance: ethers.formatEther(balance),
      hasEnoughForTesting: balance > ethers.parseEther("0.001")
    };
  } catch (e) {
    return { error: e.message };
  }
}

function getFaucetInstructions() {
  return `
🚰 Abstract Testnet Faucet Instructions

Abstract testnet uses Sepolia ETH bridged over.

Option 1: Bridge from Sepolia
  1. Get Sepolia ETH from a faucet:
     - https://sepoliafaucet.com
     - https://www.alchemy.com/faucets/ethereum-sepolia
     - https://faucet.quicknode.com/ethereum/sepolia
  
  2. Bridge to Abstract Testnet:
     - Use the Abstract bridge: https://portal.testnet.abs.xyz
     - Connect wallet, select Sepolia → Abstract Testnet
     - Bridge some ETH (0.01 is plenty for testing)

Option 2: Request from team
  - If you're building on Abstract, reach out to the team
  - They may be able to provide testnet funds directly

Testnet Details:
  - RPC: ${ABSTRACT_TESTNET_RPC}
  - Chain ID: ${ABSTRACT_TESTNET_CHAIN_ID}
  - Explorer: https://sepolia.abscan.org
`;
}

async function verifySetup(wallet) {
  console.log("🔍 Verifying Abstract testnet setup...\n");
  
  const provider = new ethers.JsonRpcProvider(ABSTRACT_TESTNET_RPC);
  
  const checks = {
    rpcConnection: false,
    walletValid: false,
    hasBalance: false,
    canEstimateGas: false
  };
  
  // Check RPC connection
  try {
    const network = await provider.getNetwork();
    checks.rpcConnection = Number(network.chainId) === ABSTRACT_TESTNET_CHAIN_ID;
    console.log(`✅ RPC connection: OK (Chain ID: ${network.chainId})`);
  } catch (e) {
    console.log(`❌ RPC connection: Failed - ${e.message}`);
  }
  
  // Check wallet validity
  try {
    if (ethers.isAddress(wallet)) {
      checks.walletValid = true;
      console.log(`✅ Wallet address: Valid`);
    } else {
      console.log(`❌ Wallet address: Invalid`);
    }
  } catch (e) {
    console.log(`❌ Wallet address: ${e.message}`);
  }
  
  // Check balance
  try {
    const balance = await provider.getBalance(wallet);
    checks.hasBalance = balance > 0n;
    console.log(`${checks.hasBalance ? '✅' : '⚠️'} Balance: ${ethers.formatEther(balance)} ETH`);
    if (!checks.hasBalance) {
      console.log(`   Hint: Use 'node testnet-setup.js faucet' for instructions`);
    }
  } catch (e) {
    console.log(`❌ Balance check: ${e.message}`);
  }
  
  // Check gas estimation works
  try {
    const feeData = await provider.getFeeData();
    checks.canEstimateGas = feeData.gasPrice > 0n;
    console.log(`✅ Gas estimation: ${ethers.formatUnits(feeData.gasPrice, 'gwei')} gwei`);
  } catch (e) {
    console.log(`❌ Gas estimation: ${e.message}`);
  }
  
  console.log("\n" + "=".repeat(40));
  const allPassed = Object.values(checks).every(v => v);
  console.log(allPassed ? "✅ All checks passed! Ready to test." : "⚠️ Some checks failed. See above.");
  
  return checks;
}

async function main() {
  const [, , action, ...args] = process.argv;
  
  console.log("🧪 Abstract Testnet Setup\n");
  
  if (!action) {
    console.log("Usage:");
    console.log("  node testnet-setup.js check <wallet>   # Check testnet balance");
    console.log("  node testnet-setup.js faucet           # Get faucet instructions");
    console.log("  node testnet-setup.js verify <wallet>  # Verify setup is complete");
    return;
  }
  
  switch (action) {
    case "check": {
      if (!args[0]) {
        console.error("Usage: node testnet-setup.js check <wallet>");
        return;
      }
      const result = await checkTestnetBalance(args[0]);
      console.log(JSON.stringify(result, null, 2));
      break;
    }
    
    case "faucet":
      console.log(getFaucetInstructions());
      break;
    
    case "verify": {
      if (!args[0]) {
        console.error("Usage: node testnet-setup.js verify <wallet>");
        return;
      }
      await verifySetup(args[0]);
      break;
    }
    
    default:
      console.log("Unknown action:", action);
  }
}

main().catch(console.error);
```

### scripts/transfer.js

```javascript
#!/usr/bin/env node
/**
 * Transfer ETH or tokens on Abstract
 * 
 * Usage:
 *   export WALLET_PRIVATE_KEY=0x...
 *   node transfer.js --to 0x... --amount 0.01            # Send ETH
 *   node transfer.js --to 0x... --amount 100 --token USDC # Send token
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

const TOKENS = {
  USDC: "0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1",
  WETH: "0x3439153EB7AF838Ad19d56E1571FBD09333C2809"
};

const ERC20_ABI = [
  "function transfer(address to, uint256 amount) returns (bool)",
  "function balanceOf(address) view returns (uint256)",
  "function decimals() view returns (uint8)",
  "function symbol() view returns (string)"
];

async function main() {
  const args = process.argv.slice(2);
  
  let to = null;
  let amount = null;
  let token = null; // null = ETH
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--to") to = args[++i];
    else if (args[i] === "--amount") amount = args[++i];
    else if (args[i] === "--token") token = args[++i].toUpperCase();
  }
  
  if (!to || !amount) {
    console.log("Usage: node transfer.js --to <address> --amount <amount> [--token USDC]");
    process.exit(1);
  }
  
  const privateKey = process.env.WALLET_PRIVATE_KEY;
  if (!privateKey) {
    console.error("Error: WALLET_PRIVATE_KEY not set");
    process.exit(1);
  }
  
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  const wallet = new ethers.Wallet(privateKey, provider);
  
  console.log(`\n📤 Transfer on Abstract`);
  console.log(`From: ${wallet.address}`);
  console.log(`To: ${to}`);
  console.log(`Amount: ${amount} ${token || "ETH"}\n`);
  
  try {
    if (!token) {
      // Transfer ETH
      const tx = await wallet.sendTransaction({
        to: to,
        value: ethers.parseEther(amount)
      });
      console.log(`TX: ${tx.hash}`);
      const receipt = await tx.wait();
      console.log(`✅ Transfer complete! Block: ${receipt.blockNumber}`);
      
    } else {
      // Transfer token
      const tokenAddress = TOKENS[token] || token;
      const contract = new ethers.Contract(tokenAddress, ERC20_ABI, wallet);
      
      const decimals = await contract.decimals();
      const symbol = await contract.symbol();
      const amountParsed = ethers.parseUnits(amount, decimals);
      
      // Check balance
      const balance = await contract.balanceOf(wallet.address);
      if (balance < amountParsed) {
        console.error(`Insufficient balance. Have: ${ethers.formatUnits(balance, decimals)} ${symbol}`);
        process.exit(1);
      }
      
      const tx = await contract.transfer(to, amountParsed);
      console.log(`TX: ${tx.hash}`);
      const receipt = await tx.wait();
      console.log(`✅ Transfer complete! Block: ${receipt.blockNumber}`);
    }
    
    console.log(`Explorer: https://abscan.org/tx/${tx?.hash || ""}`);
    
  } catch (e) {
    console.error(`Transfer failed: ${e.message}`);
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/usdc-ops.js

```javascript
#!/usr/bin/env node
/**
 * USDC Operations on Abstract
 * 
 * Usage:
 *   node usdc-ops.js balance <wallet>
 *   node usdc-ops.js transfer <to> <amount>
 *   node usdc-ops.js approve <spender> <amount>
 *   node usdc-ops.js allowance <owner> <spender>
 * 
 * Requires: WALLET_PRIVATE_KEY env var for write operations
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";
const USDC_ADDRESS = "0x84A71ccD554Cc1b02749b35d22F684CC8ec987e1";
const USDC_DECIMALS = 6;

const ERC20_ABI = [
  "function balanceOf(address) view returns (uint256)",
  "function transfer(address to, uint256 amount) returns (bool)",
  "function approve(address spender, uint256 amount) returns (bool)",
  "function allowance(address owner, address spender) view returns (uint256)",
  "function decimals() view returns (uint8)",
  "function symbol() view returns (string)"
];

function parseUsdc(amount) {
  return ethers.parseUnits(amount.toString(), USDC_DECIMALS);
}

function formatUsdc(amount) {
  return ethers.formatUnits(amount, USDC_DECIMALS);
}

async function getBalance(provider, wallet) {
  const usdc = new ethers.Contract(USDC_ADDRESS, ERC20_ABI, provider);
  const balance = await usdc.balanceOf(wallet);
  return formatUsdc(balance);
}

async function transfer(wallet, to, amount) {
  const usdc = new ethers.Contract(USDC_ADDRESS, ERC20_ABI, wallet);
  const tx = await usdc.transfer(to, parseUsdc(amount));
  console.log("Transaction sent:", tx.hash);
  const receipt = await tx.wait();
  return receipt;
}

async function approve(wallet, spender, amount) {
  const usdc = new ethers.Contract(USDC_ADDRESS, ERC20_ABI, wallet);
  const tx = await usdc.approve(spender, parseUsdc(amount));
  console.log("Transaction sent:", tx.hash);
  const receipt = await tx.wait();
  return receipt;
}

async function getAllowance(provider, owner, spender) {
  const usdc = new ethers.Contract(USDC_ADDRESS, ERC20_ABI, provider);
  const allowance = await usdc.allowance(owner, spender);
  return formatUsdc(allowance);
}

async function main() {
  const [, , action, ...args] = process.argv;
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  
  console.log("💵 USDC Operations on Abstract");
  console.log(`   Contract: ${USDC_ADDRESS}\n`);
  
  if (!action) {
    console.log("Usage:");
    console.log("  node usdc-ops.js balance <wallet>");
    console.log("  node usdc-ops.js transfer <to> <amount>");
    console.log("  node usdc-ops.js approve <spender> <amount>");
    console.log("  node usdc-ops.js allowance <owner> <spender>");
    return;
  }
  
  switch (action) {
    case "balance": {
      const wallet = args[0];
      if (!wallet) {
        console.error("Usage: node usdc-ops.js balance <wallet>");
        return;
      }
      const balance = await getBalance(provider, wallet);
      console.log(`Balance: ${balance} USDC`);
      break;
    }
    
    case "transfer": {
      const [to, amount] = args;
      if (!to || !amount) {
        console.error("Usage: node usdc-ops.js transfer <to> <amount>");
        return;
      }
      const pk = process.env.WALLET_PRIVATE_KEY;
      if (!pk) {
        console.error("WALLET_PRIVATE_KEY not set");
        return;
      }
      const wallet = new ethers.Wallet(pk, provider);
      console.log(`Transferring ${amount} USDC to ${to}...`);
      const receipt = await transfer(wallet, to, amount);
      console.log("✅ Transfer complete!");
      console.log(`   Block: ${receipt.blockNumber}`);
      console.log(`   Hash: ${receipt.hash}`);
      break;
    }
    
    case "approve": {
      const [spender, amount] = args;
      if (!spender || !amount) {
        console.error("Usage: node usdc-ops.js approve <spender> <amount>");
        return;
      }
      const pk = process.env.WALLET_PRIVATE_KEY;
      if (!pk) {
        console.error("WALLET_PRIVATE_KEY not set");
        return;
      }
      const wallet = new ethers.Wallet(pk, provider);
      console.log(`Approving ${amount} USDC for ${spender}...`);
      const receipt = await approve(wallet, spender, amount);
      console.log("✅ Approval complete!");
      console.log(`   Block: ${receipt.blockNumber}`);
      console.log(`   Hash: ${receipt.hash}`);
      break;
    }
    
    case "allowance": {
      const [owner, spender] = args;
      if (!owner || !spender) {
        console.error("Usage: node usdc-ops.js allowance <owner> <spender>");
        return;
      }
      const allowance = await getAllowance(provider, owner, spender);
      console.log(`Allowance: ${allowance} USDC`);
      break;
    }
    
    default:
      console.log("Unknown action:", action);
  }
}

main().catch(console.error);
```

### scripts/verify-contract.js

```javascript
#!/usr/bin/env node
/**
 * Verify a contract exists on Abstract (has bytecode)
 * 
 * Usage:
 *   node verify-contract.js <address>
 * 
 * Returns exit code 0 if contract exists, 1 if not
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";

async function main() {
  const address = process.argv[2];
  
  if (!address) {
    console.log("Usage: node verify-contract.js <address>");
    console.log("Example: node verify-contract.js 0x1234...");
    process.exit(1);
  }
  
  if (!ethers.isAddress(address)) {
    console.error("❌ Invalid address format");
    process.exit(1);
  }
  
  console.log(`\n🔍 Verifying contract: ${address}`);
  console.log(`Chain: Abstract Mainnet\n`);
  
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  
  try {
    const code = await provider.getCode(address);
    
    if (!code || code === '0x' || code.length <= 2) {
      console.log("❌ NO BYTECODE FOUND");
      console.log("\nThis address is either:");
      console.log("  - An EOA (regular wallet), not a contract");
      console.log("  - A failed deployment (no code stored)");
      console.log("  - Wrong address");
      console.log("\n⚠️  DO NOT send tokens to this address if expecting a contract!");
      process.exit(1);
    }
    
    console.log("✅ CONTRACT VERIFIED");
    console.log(`Bytecode size: ${(code.length - 2) / 2} bytes`);
    console.log(`Explorer: https://abscan.org/address/${address}`);
    
    // Try to detect contract type
    const isERC20 = code.includes("70a08231"); // balanceOf selector
    const isERC721 = code.includes("6352211e"); // ownerOf selector
    
    if (isERC20) console.log("\n📝 Likely ERC20 token");
    if (isERC721) console.log("\n📝 Likely ERC721 NFT");
    
    process.exit(0);
    
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

main();
```

### scripts/watch-events.js

```javascript
#!/usr/bin/env node
/**
 * Watch for on-chain events on Abstract
 * 
 * Usage:
 *   node watch-events.js transfers <wallet>              # Watch ETH transfers to/from wallet
 *   node watch-events.js erc20 <token> <wallet>          # Watch token transfers
 *   node watch-events.js contract <address> [eventName]  # Watch contract events
 *   node watch-events.js blocks                          # Watch new blocks
 */

const { ethers } = require("ethers");

const ABSTRACT_RPC = "https://api.mainnet.abs.xyz";
const ABSTRACT_WSS = "wss://api.mainnet.abs.xyz"; // May not be available

const ERC20_ABI = [
  "event Transfer(address indexed from, address indexed to, uint256 value)"
];

async function watchBlocks(provider) {
  console.log("👀 Watching new blocks on Abstract...\n");
  console.log("Press Ctrl+C to stop\n");
  
  let lastBlock = await provider.getBlockNumber();
  console.log(`Starting from block ${lastBlock}`);
  
  // Poll for new blocks (since WSS may not be available)
  setInterval(async () => {
    try {
      const currentBlock = await provider.getBlockNumber();
      if (currentBlock > lastBlock) {
        for (let i = lastBlock + 1; i <= currentBlock; i++) {
          const block = await provider.getBlock(i);
          console.log(`📦 Block ${i} | Txs: ${block.transactions.length} | Time: ${new Date(block.timestamp * 1000).toISOString()}`);
        }
        lastBlock = currentBlock;
      }
    } catch (e) {
      console.error("Error fetching block:", e.message);
    }
  }, 2000);
}

async function watchEthTransfers(provider, wallet) {
  console.log(`👀 Watching ETH transfers for ${wallet}...\n`);
  console.log("Press Ctrl+C to stop\n");
  
  let lastBlock = await provider.getBlockNumber();
  
  setInterval(async () => {
    try {
      const currentBlock = await provider.getBlockNumber();
      if (currentBlock > lastBlock) {
        for (let i = lastBlock + 1; i <= currentBlock; i++) {
          const block = await provider.getBlock(i, true);
          if (block && block.prefetchedTransactions) {
            for (const tx of block.prefetchedTransactions) {
              if (tx.from?.toLowerCase() === wallet.toLowerCase() || 
                  tx.to?.toLowerCase() === wallet.toLowerCase()) {
                const direction = tx.from.toLowerCase() === wallet.toLowerCase() ? "OUT" : "IN";
                console.log(`💸 ${direction} | ${ethers.formatEther(tx.value)} ETH | ${tx.hash}`);
              }
            }
          }
        }
        lastBlock = currentBlock;
      }
    } catch (e) {
      // Ignore errors silently for polling
    }
  }, 2000);
}

async function watchERC20Transfers(provider, tokenAddress, wallet) {
  console.log(`👀 Watching ERC20 transfers for ${wallet}...\n`);
  console.log(`Token: ${tokenAddress}`);
  console.log("Press Ctrl+C to stop\n");
  
  const token = new ethers.Contract(tokenAddress, ERC20_ABI, provider);
  
  // Get token info
  let symbol = "TOKEN";
  let decimals = 18;
  try {
    const fullAbi = [...ERC20_ABI, "function symbol() view returns (string)", "function decimals() view returns (uint8)"];
    const fullToken = new ethers.Contract(tokenAddress, fullAbi, provider);
    symbol = await fullToken.symbol();
    decimals = await fullToken.decimals();
  } catch (e) {}
  
  let lastBlock = await provider.getBlockNumber();
  
  setInterval(async () => {
    try {
      const currentBlock = await provider.getBlockNumber();
      if (currentBlock > lastBlock) {
        // Query transfer events
        const filter = token.filters.Transfer(null, null);
        const events = await token.queryFilter(filter, lastBlock + 1, currentBlock);
        
        for (const event of events) {
          const { from, to, value } = event.args;
          if (from.toLowerCase() === wallet.toLowerCase() || 
              to.toLowerCase() === wallet.toLowerCase()) {
            const direction = from.toLowerCase() === wallet.toLowerCase() ? "OUT" : "IN";
            const amount = ethers.formatUnits(value, decimals);
            console.log(`💰 ${direction} | ${amount} ${symbol} | Block ${event.blockNumber}`);
          }
        }
        
        lastBlock = currentBlock;
      }
    } catch (e) {
      // Ignore polling errors
    }
  }, 3000);
}

async function watchContractEvents(provider, contractAddress, eventName = null) {
  console.log(`👀 Watching events on contract ${contractAddress}...\n`);
  if (eventName) console.log(`Filtering for: ${eventName}`);
  console.log("Press Ctrl+C to stop\n");
  
  let lastBlock = await provider.getBlockNumber();
  
  setInterval(async () => {
    try {
      const currentBlock = await provider.getBlockNumber();
      if (currentBlock > lastBlock) {
        // Get logs for the contract
        const logs = await provider.getLogs({
          address: contractAddress,
          fromBlock: lastBlock + 1,
          toBlock: currentBlock
        });
        
        for (const log of logs) {
          console.log(`📝 Event | Block ${log.blockNumber} | Topic: ${log.topics[0]?.slice(0, 10)}...`);
          console.log(`   Data: ${log.data.slice(0, 66)}...`);
        }
        
        lastBlock = currentBlock;
      }
    } catch (e) {
      // Ignore polling errors
    }
  }, 3000);
}

async function main() {
  const [, , action, ...args] = process.argv;
  const provider = new ethers.JsonRpcProvider(ABSTRACT_RPC);
  
  if (!action) {
    console.log("👀 Abstract Event Watcher\n");
    console.log("Usage:");
    console.log("  node watch-events.js blocks                        # Watch new blocks");
    console.log("  node watch-events.js transfers <wallet>            # Watch ETH transfers");
    console.log("  node watch-events.js erc20 <token> <wallet>        # Watch token transfers");
    console.log("  node watch-events.js contract <address> [event]    # Watch contract events");
    return;
  }
  
  switch (action) {
    case "blocks":
      await watchBlocks(provider);
      break;
    
    case "transfers":
      if (!args[0]) {
        console.error("Usage: node watch-events.js transfers <wallet>");
        return;
      }
      await watchEthTransfers(provider, args[0]);
      break;
    
    case "erc20":
      if (!args[0] || !args[1]) {
        console.error("Usage: node watch-events.js erc20 <token> <wallet>");
        return;
      }
      await watchERC20Transfers(provider, args[0], args[1]);
      break;
    
    case "contract":
      if (!args[0]) {
        console.error("Usage: node watch-events.js contract <address> [eventName]");
        return;
      }
      await watchContractEvents(provider, args[0], args[1]);
      break;
    
    default:
      console.log("Unknown action:", action);
  }
}

main().catch(console.error);
```

