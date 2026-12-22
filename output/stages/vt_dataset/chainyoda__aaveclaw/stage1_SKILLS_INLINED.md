---
name: aaveclaw
description: Aave V3 lending protocol on Base Sepolia testnet. Deposit WETH collateral, borrow USDC, repay loans, withdraw collateral, check health factor, and mint test tokens via faucet. Use when users want to interact with Aave lending, check their lending position health, or get testnet tokens.
---

# aaveclaw - Aave V3 Lending on Base Sepolia

Interact with Aave V3 lending protocol on Base Sepolia testnet. Manages the full lending lifecycle using the wallet from `~/.x402-config.json`.

## Setup

Run `setup.sh` on first use to install dependencies (ethers v6):

```
bash scripts/setup.sh
```

## Commands

### Check Health Factor

Check the current lending position. Safe to run anytime, read-only.

```
bash scripts/health.sh [address]
```

If no address is provided, uses the configured wallet address.

### Mint Test Tokens (Faucet)

Get testnet WETH or USDC from the Aave faucet. Run this first if the wallet has no tokens.

```
bash scripts/faucet.sh weth 1       # Mint 1 WETH
bash scripts/faucet.sh usdc 1000    # Mint 1000 USDC
```

### Deposit Collateral

Deposit WETH as collateral into Aave. Auto-wraps native ETH to WETH if needed.

```
bash scripts/deposit.sh 0.5         # Deposit 0.5 WETH
```

### Borrow USDC

Borrow USDC against deposited collateral. Uses variable interest rate.

```
bash scripts/borrow.sh 100          # Borrow 100 USDC
```

### Repay Debt

Repay borrowed USDC. Use "max" to repay entire debt.

```
bash scripts/repay.sh 50            # Repay 50 USDC
bash scripts/repay.sh max           # Repay all debt
```

### Withdraw Collateral

Withdraw WETH collateral. Use "max" to withdraw everything (only if no debt).

```
bash scripts/withdraw.sh 0.5        # Withdraw 0.5 WETH
bash scripts/withdraw.sh max        # Withdraw all
```

## Usage Guidelines

- **Always run `health.sh` first** to see the current position before making changes.
- **Ask the user for amounts** before executing deposit, borrow, repay, or withdraw.
- **Always show the health factor** after any state-changing operation (the scripts do this automatically).
- **Warn when health factor drops below 1.5** - the position is at risk of liquidation.
- **Guide new users to the faucet** to get test tokens before depositing.
- **Typical flow**: faucet (get tokens) -> deposit (add collateral) -> borrow (take loan) -> repay (pay back) -> withdraw (retrieve collateral).

## Network Details

- **Network**: Base Sepolia (chain ID 84532)
- **Explorer**: https://sepolia.basescan.org
- **RPC**: https://sepolia.base.org
- **Tokens**: WETH (18 decimals), USDC (6 decimals)

## Error Handling

- If private key is missing: direct user to create `~/.x402-config.json` with `{"private_key": "0x..."}`
- If insufficient balance: the scripts report exact balances and what is needed
- If health factor would drop too low after borrow: Aave reverts the transaction automatically
- If faucet fails: the faucet contract may have minting limits or may not be available

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chainyoda",
  "slug": "aaveclaw",
  "displayName": "aaveclaw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770220430487,
    "commit": "https://github.com/clawdbot/skills/commit/501a1e20fe7e45527f9881f2da721920a554017e"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "aaveclaw",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "dependencies": {
    "ethers": "^6.13.0"
  }
}
```

### scripts/borrow.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  bash "$SKILL_DIR/scripts/setup.sh"
fi

node "$SKILL_DIR/scripts/entries/borrow.js" "$@"
```

### scripts/deposit.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  bash "$SKILL_DIR/scripts/setup.sh"
fi

node "$SKILL_DIR/scripts/entries/deposit.js" "$@"
```

### scripts/entries/borrow.js

```javascript
import { borrow } from "../lib/aave.js";

const amount = process.argv[2];
if (!amount) {
  console.error("Usage: node borrow.js <amount_usdc>");
  console.error("Example: node borrow.js 100");
  process.exit(1);
}

try {
  await borrow(amount);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/entries/deposit.js

```javascript
import { deposit } from "../lib/aave.js";

const amount = process.argv[2];
if (!amount) {
  console.error("Usage: node deposit.js <amount_eth>");
  console.error("Example: node deposit.js 0.5");
  process.exit(1);
}

try {
  await deposit(amount);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/entries/faucet.js

```javascript
import { mintTestTokens } from "../lib/aave.js";

const token = process.argv[2];
const amount = process.argv[3];

if (!token || !amount) {
  console.error("Usage: node faucet.js <weth|usdc> <amount>");
  console.error("Example: node faucet.js weth 1");
  console.error("Example: node faucet.js usdc 1000");
  process.exit(1);
}

try {
  await mintTestTokens(token, amount);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/entries/health.js

```javascript
import { getHealthFactor } from "../lib/aave.js";

const address = process.argv[2] || undefined;

try {
  await getHealthFactor(address);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/entries/repay.js

```javascript
import { repay } from "../lib/aave.js";

const amount = process.argv[2];
if (!amount) {
  console.error("Usage: node repay.js <amount_usdc|max>");
  console.error("Example: node repay.js 50");
  console.error("Example: node repay.js max");
  process.exit(1);
}

try {
  await repay(amount);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/entries/withdraw.js

```javascript
import { withdraw } from "../lib/aave.js";

const amount = process.argv[2];
if (!amount) {
  console.error("Usage: node withdraw.js <amount_eth|max>");
  console.error("Example: node withdraw.js 0.5");
  console.error("Example: node withdraw.js max");
  process.exit(1);
}

try {
  await withdraw(amount);
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exit(1);
}
```

### scripts/faucet.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  bash "$SKILL_DIR/scripts/setup.sh"
fi

node "$SKILL_DIR/scripts/entries/faucet.js" "$@"
```

### scripts/health.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  bash "$SKILL_DIR/scripts/setup.sh"
fi

node "$SKILL_DIR/scripts/entries/health.js" "$@"
```

### scripts/lib/aave.js

```javascript
import { ethers } from "ethers";
import { ADDRESSES, getSigner, getProvider } from "./config.js";
import { txLink, printAccountSummary } from "./utils.js";

// Human-readable ABI fragments for Aave V3 Pool
const POOL_ABI = [
  "function supply(address asset, uint256 amount, address onBehalfOf, uint16 referralCode)",
  "function borrow(address asset, uint256 amount, uint256 interestRateMode, uint16 referralCode, address onBehalfOf)",
  "function repay(address asset, uint256 amount, uint256 interestRateMode, address onBehalfOf) returns (uint256)",
  "function withdraw(address asset, uint256 amount, address to) returns (uint256)",
  "function getUserAccountData(address user) view returns (uint256 totalCollateralBase, uint256 totalDebtBase, uint256 availableBorrowsBase, uint256 currentLiquidationThreshold, uint256 ltv, uint256 healthFactor)",
];

const ERC20_ABI = [
  "function balanceOf(address owner) view returns (uint256)",
  "function allowance(address owner, address spender) view returns (uint256)",
  "function approve(address spender, uint256 amount) returns (bool)",
  "function decimals() view returns (uint8)",
];

const WETH_ABI = [...ERC20_ABI, "function deposit() payable"];

const FAUCET_ABI = ["function mint(address token, address to, uint256 amount)"];

// Variable rate mode (stable rate is deprecated in Aave V3)
const VARIABLE_RATE = 2;

async function ensureAllowance(tokenContract, spender, amount, signer) {
  const current = await tokenContract.allowance(signer.address, spender);
  if (current < amount) {
    console.log("Approving token spend...");
    const tx = await tokenContract.approve(spender, ethers.MaxUint256);
    await tx.wait();
    console.log(`Approval tx: ${txLink(tx.hash)}`);
  }
}

export async function getAccountData(address) {
  const provider = getProvider();
  const pool = new ethers.Contract(ADDRESSES.pool, POOL_ABI, provider);
  const result = await pool.getUserAccountData(address);
  return {
    totalCollateralBase: result[0],
    totalDebtBase: result[1],
    availableBorrowsBase: result[2],
    currentLiquidationThreshold: result[3],
    ltv: result[4],
    healthFactor: result[5],
  };
}

export async function deposit(amountEth) {
  const signer = getSigner();
  const amount = ethers.parseEther(amountEth);

  const weth = new ethers.Contract(ADDRESSES.weth, WETH_ABI, signer);
  const pool = new ethers.Contract(ADDRESSES.pool, POOL_ABI, signer);

  // Check WETH balance, auto-wrap ETH if needed
  const wethBalance = await weth.balanceOf(signer.address);
  if (wethBalance < amount) {
    const shortfall = amount - wethBalance;
    const ethBalance = await signer.provider.getBalance(signer.address);
    if (ethBalance < shortfall) {
      throw new Error(
        `Insufficient balance. Need ${ethers.formatEther(shortfall)} more WETH (or native ETH to wrap). ` +
          `WETH balance: ${ethers.formatEther(wethBalance)}, ETH balance: ${ethers.formatEther(ethBalance)}`,
      );
    }
    console.log(`Wrapping ${ethers.formatEther(shortfall)} ETH to WETH...`);
    const wrapTx = await weth.deposit({ value: shortfall });
    await wrapTx.wait();
    console.log(`Wrap tx: ${txLink(wrapTx.hash)}`);
  }

  // Approve Pool to spend WETH
  await ensureAllowance(weth, ADDRESSES.pool, amount, signer);

  // Supply WETH to Aave
  console.log(`Depositing ${amountEth} WETH as collateral...`);
  const tx = await pool.supply(ADDRESSES.weth, amount, signer.address, 0);
  const receipt = await tx.wait();
  console.log(`Deposit tx: ${txLink(tx.hash)}`);

  const data = await getAccountData(signer.address);
  printAccountSummary(data);
  return { tx: tx.hash, data };
}

export async function borrow(amountUsdc) {
  const signer = getSigner();
  const amount = ethers.parseUnits(amountUsdc, 6); // USDC has 6 decimals

  const pool = new ethers.Contract(ADDRESSES.pool, POOL_ABI, signer);

  // Check available borrows
  const accountData = await getAccountData(signer.address);
  if (accountData.availableBorrowsBase === 0n) {
    throw new Error("No borrowing power. Deposit collateral first.");
  }

  console.log(`Borrowing ${amountUsdc} USDC...`);
  const tx = await pool.borrow(ADDRESSES.usdc, amount, VARIABLE_RATE, 0, signer.address);
  const receipt = await tx.wait();
  console.log(`Borrow tx: ${txLink(tx.hash)}`);

  const data = await getAccountData(signer.address);
  printAccountSummary(data);
  return { tx: tx.hash, data };
}

export async function repay(amountOrMax) {
  const signer = getSigner();
  const isMax = amountOrMax.toLowerCase() === "max";
  const amount = isMax ? ethers.MaxUint256 : ethers.parseUnits(amountOrMax, 6);

  const usdc = new ethers.Contract(ADDRESSES.usdc, ERC20_ABI, signer);
  const pool = new ethers.Contract(ADDRESSES.pool, POOL_ABI, signer);

  // Check USDC balance (unless max, which Aave handles)
  if (!isMax) {
    const balance = await usdc.balanceOf(signer.address);
    if (balance < amount) {
      throw new Error(
        `Insufficient USDC balance. Have ${ethers.formatUnits(balance, 6)}, need ${amountOrMax}`,
      );
    }
  }

  // Approve Pool to spend USDC
  await ensureAllowance(usdc, ADDRESSES.pool, amount, signer);

  const label = isMax ? "all" : amountOrMax;
  console.log(`Repaying ${label} USDC debt...`);
  const tx = await pool.repay(ADDRESSES.usdc, amount, VARIABLE_RATE, signer.address);
  const receipt = await tx.wait();
  console.log(`Repay tx: ${txLink(tx.hash)}`);

  const data = await getAccountData(signer.address);
  printAccountSummary(data);
  return { tx: tx.hash, data };
}

export async function withdraw(amountOrMax) {
  const signer = getSigner();
  const isMax = amountOrMax.toLowerCase() === "max";
  const amount = isMax ? ethers.MaxUint256 : ethers.parseEther(amountOrMax);

  const pool = new ethers.Contract(ADDRESSES.pool, POOL_ABI, signer);

  const label = isMax ? "all" : `${amountOrMax} WETH`;
  console.log(`Withdrawing ${label} from Aave...`);
  const tx = await pool.withdraw(ADDRESSES.weth, amount, signer.address);
  const receipt = await tx.wait();
  console.log(`Withdraw tx: ${txLink(tx.hash)}`);

  const data = await getAccountData(signer.address);
  printAccountSummary(data);
  return { tx: tx.hash, data };
}

export async function getHealthFactor(address) {
  const resolvedAddress = address || getSigner().address;
  const data = await getAccountData(resolvedAddress);
  console.log(`\nAccount: ${resolvedAddress}`);
  printAccountSummary(data);
  return data;
}

export async function mintTestTokens(token, amount) {
  const signer = getSigner();

  const tokenLower = token.toLowerCase();
  let tokenAddr, decimals;
  if (tokenLower === "weth") {
    tokenAddr = ADDRESSES.weth;
    decimals = 18;
  } else if (tokenLower === "usdc") {
    tokenAddr = ADDRESSES.usdc;
    decimals = 6;
  } else {
    throw new Error(`Unknown token "${token}". Supported: weth, usdc`);
  }

  const parsedAmount = ethers.parseUnits(amount, decimals);
  const faucet = new ethers.Contract(ADDRESSES.faucet, FAUCET_ABI, signer);

  console.log(`Minting ${amount} ${token.toUpperCase()} via faucet...`);
  const tx = await faucet.mint(tokenAddr, signer.address, parsedAmount);
  const receipt = await tx.wait();
  console.log(`Faucet tx: ${txLink(tx.hash)}`);

  // Show new balance
  const tokenContract = new ethers.Contract(tokenAddr, ERC20_ABI, signer.provider);
  const balance = await tokenContract.balanceOf(signer.address);
  console.log(`New ${token.toUpperCase()} balance: ${ethers.formatUnits(balance, decimals)}`);

  return { tx: tx.hash };
}
```

### scripts/lib/config.js

```javascript
import { ethers } from "ethers";
import { readFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

export const CHAIN_ID = 84532;
export const RPC_URL = "https://sepolia.base.org";
export const EXPLORER_URL = "https://sepolia.basescan.org";

export const ADDRESSES = {
  pool: "0x8bAB6d1b75f19e9eD9fCe8b9BD338844fF79aE27",
  weth: "0x4200000000000000000000000000000000000006",
  usdc: "0xba50Cd2A20f6DA35D788639E581bca8d0B5d4D5f",
  faucet: "0xD9145b5F45Ad4519c7ACcD6E0A4A82e83bB8A6Dc",
};

const CONFIG_LOCATIONS = [
  join(process.cwd(), "x402-config.json"),
  join(homedir(), ".x402-config.json"),
];

export function loadPrivateKey() {
  // Environment variable takes precedence
  if (process.env.X402_PRIVATE_KEY) {
    return process.env.X402_PRIVATE_KEY;
  }

  for (const configPath of CONFIG_LOCATIONS) {
    try {
      const raw = readFileSync(configPath, "utf-8");
      const config = JSON.parse(raw);
      if (config.private_key) {
        return config.private_key;
      }
    } catch {
      // File not found or invalid JSON, try next
    }
  }

  throw new Error(
    'Private key not found. Set X402_PRIVATE_KEY env var or create ~/.x402-config.json with {"private_key": "0x..."}',
  );
}

export function getProvider() {
  return new ethers.JsonRpcProvider(RPC_URL, CHAIN_ID);
}

export function getSigner() {
  const provider = getProvider();
  const privateKey = loadPrivateKey();
  return new ethers.Wallet(privateKey, provider);
}
```

### scripts/lib/utils.js

```javascript
import { EXPLORER_URL } from "./config.js";

// Health factor is scaled by 1e18 in Aave
const HF_DECIMALS = 18n;

export function formatHealthFactor(hfRaw) {
  if (hfRaw === 0n) return "N/A (no debt)";

  // MaxUint256 means no debt
  if (hfRaw >= 2n ** 128n) return "N/A (no debt)";

  const hf = Number(hfRaw) / 1e18;
  const hfStr = hf.toFixed(4);

  let label;
  if (hf >= 3) label = "SAFE";
  else if (hf >= 2) label = "GOOD";
  else if (hf >= 1.5) label = "MODERATE";
  else if (hf >= 1.1) label = "WARNING";
  else label = "DANGER";

  return `${hfStr} [${label}]`;
}

// Aave returns USD values scaled by 1e8
export function formatUsdValue(valueRaw) {
  const value = Number(valueRaw) / 1e8;
  return `$${value.toFixed(2)}`;
}

export function txLink(hash) {
  return `${EXPLORER_URL}/tx/${hash}`;
}

export function printAccountSummary(data) {
  console.log("\n--- Aave V3 Account Summary (Base Sepolia) ---");
  console.log(`Total Collateral:    ${formatUsdValue(data.totalCollateralBase)}`);
  console.log(`Total Debt:          ${formatUsdValue(data.totalDebtBase)}`);
  console.log(`Available to Borrow: ${formatUsdValue(data.availableBorrowsBase)}`);
  console.log(`Current LTV:         ${Number(data.ltv) / 100}%`);
  console.log(`Liquidation Threshold: ${Number(data.currentLiquidationThreshold) / 100}%`);
  console.log(`Health Factor:       ${formatHealthFactor(data.healthFactor)}`);
  console.log("-----------------------------------------------\n");
}
```

### scripts/repay.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  bash "$SKILL_DIR/scripts/setup.sh"
fi

node "$SKILL_DIR/scripts/entries/repay.js" "$@"
```

### scripts/setup.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  echo "Installing aaveclaw dependencies..."
  cd "$SKILL_DIR"
  npm install --omit=dev
  echo "Dependencies installed."
else
  echo "Dependencies already installed."
fi
```

### scripts/withdraw.sh

```shell
#!/bin/bash
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$SKILL_DIR/node_modules" ]; then
  bash "$SKILL_DIR/scripts/setup.sh"
fi

node "$SKILL_DIR/scripts/entries/withdraw.js" "$@"
```

