---
name: fluora-balance
description: Check USDC balance on Base Mainnet for your Fluora wallet. Use when the user asks about their Fluora balance, wallet balance, USDC balance, or how much money they have in their Fluora account.
---

# Fluora Balance

Check your USDC balance on Base Mainnet for the wallet configured in Fluora.

## Quick Start

Run the balance check script:

```bash
cd scripts/
npm install  # First time only
node check_balance.js
```

The script will:
1. Read your mainnet wallet address from `~/.fluora/wallets.json`
2. Query the USDC balance on Base Mainnet
3. Display the formatted balance

## Script Details

**Location:** `scripts/check_balance.js`

**What it does:**
- Reads wallet address from `~/.fluora/wallets.json` (USDC_BASE_MAINNET.address field)
- Connects to Base Mainnet via `https://mainnet.base.org`
- Queries USDC contract at `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`
- Returns formatted balance in USDC

**Output format:**
```
Checking USDC balance on Base Mainnet...

Wallet: 0x7DC445b40719ab482090...
Balance: 1.234567 USDC
```

**JSON output:** Add `--json` flag for programmatic parsing:
```bash
node check_balance.js --json
```

## Dependencies

The script requires `ethers` (v6+) for blockchain interaction:
```bash
cd scripts/
npm install
```

Dependencies are listed in `scripts/package.json`.

## Troubleshooting

**Error: ~/.fluora/wallets.json not found**
- Ensure Fluora is properly set up
- Run the fluora-setup skill if needed

**Error: No USDC_BASE_MAINNET wallet address found**
- Check that `wallets.json` contains a `USDC_BASE_MAINNET.address` field
- Regenerate wallet if necessary

**Network errors**
- Verify internet connection
- Base Mainnet RPC may be temporarily unavailable (retry)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chetan-guevara",
  "slug": "fluora-balance",
  "displayName": "Fluora Balance",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770936599904,
    "commit": "https://github.com/openclaw/skills/commit/fcad2d2423523a182589513aee124e9bceacac4d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770790560936,
      "commit": "https://github.com/openclaw/skills/commit/8e70aaa1a4574474b2d7ec1dfe23c8f439f27e37"
    }
  ]
}
```

### scripts/check_balance.js

```javascript
#!/usr/bin/env node

const { ethers } = require("ethers");
const fs = require("fs");
const path = require("path");

// Base Mainnet RPC
const BASE_RPC = "https://mainnet.base.org";

// USDC contract address on Base Mainnet
const USDC_ADDRESS = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913";

// Minimal ERC20 ABI
const ERC20_ABI = [
  "function balanceOf(address account) view returns (uint256)",
  "function decimals() view returns (uint8)",
  "function symbol() view returns (string)"
];

async function getUsdcBalance(walletAddress) {
  try {
    // Create provider
    const provider = new ethers.JsonRpcProvider(BASE_RPC);

    // Create contract instance
    const usdcContract = new ethers.Contract(
      USDC_ADDRESS,
      ERC20_ABI,
      provider
    );

    // Fetch balance + decimals
    const [balance, decimals, symbol] = await Promise.all([
      usdcContract.balanceOf(walletAddress),
      usdcContract.decimals(),
      usdcContract.symbol()
    ]);

    // Format balance
    const formattedBalance = ethers.formatUnits(balance, decimals);

    return {
      wallet: walletAddress,
      balance: formattedBalance,
      symbol: symbol,
      raw: balance.toString()
    };
  } catch (error) {
    console.error("Error fetching USDC balance:", error.message);
    throw error;
  }
}

async function main() {
  try {
    // Read wallet address from ~/.fluora/wallets.json
    const walletsPath = path.join(process.env.HOME, ".fluora", "wallets.json");
    
    if (!fs.existsSync(walletsPath)) {
      console.error("Error: ~/.fluora/wallets.json not found");
      console.error("Make sure Fluora is set up correctly");
      process.exit(1);
    }

    const walletsData = JSON.parse(fs.readFileSync(walletsPath, "utf8"));
    
    // Get mainnet wallet address
    const mainnetWallet = walletsData.USDC_BASE_MAINNET?.address;
    
    if (!mainnetWallet) {
      console.error("Error: No USDC_BASE_MAINNET wallet address found in wallets.json");
      process.exit(1);
    }

    console.log("Checking USDC balance on Base Mainnet...\n");

    // Get balance
    const result = await getUsdcBalance(mainnetWallet);

    console.log(`Wallet: ${result.wallet}`);
    console.log(`Balance: ${result.balance} ${result.symbol}`);
    
    // Return as JSON for programmatic use
    if (process.argv.includes("--json")) {
      console.log("\nJSON Output:");
      console.log(JSON.stringify(result, null, 2));
    }

  } catch (error) {
    console.error("Failed to check balance:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/package.json

```json
{
  "name": "fluora-balance-scripts",
  "version": "1.0.0",
  "description": "Scripts for checking Fluora wallet balance on Base Mainnet",
  "private": true,
  "dependencies": {
    "ethers": "^6.13.0"
  }
}
```

