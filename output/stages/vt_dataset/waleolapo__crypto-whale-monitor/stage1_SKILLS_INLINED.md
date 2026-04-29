---
name: crypto-whale-monitor
description: Monitors large cryptocurrency wallet balances (whales) on-chain using Web3 RPC to detect potential market-moving activity. Can read from `references/wallets.md` or accept custom addresses.
---

# Crypto Whale Monitor

This skill contains the logic to connect to blockchain explorers and track large balances for a defined set of "whale" wallets.

## Workflow

1. **Define Wallets**: Add known whale addresses to `references/wallets.md`.
2. **Execute**: Run `npm start` (or `./scripts/monitor.js`) to scan the list.
3. **Analyze**: Review output for "WHALE DETECTED" alerts.
4. **Schedule**: Set up a cron job to run `npm start` periodically for automated monitoring.

## Scripts
- `scripts/monitor.js`: Core logic for checking balances via public RPC. Reads from `references/wallets.md` by default.

## References
- `references/wallets.md`: A list of known, public whale wallet addresses.

## [Additional Markdown]

### references/wallets.md

# Known Whale Wallet Addresses (Public)

This list provides addresses to monitor for large-scale, market-moving crypto movements.

## USDT (Ethereum Mainnet) Whales
- 0x47acD0287D43c16a6D8F8F9B6e60b615c4876b50: Whale 1 - Known large institutional holder (>$100M)
- 0x9f816c703bC27931c8F61e7A912211910E0f162A: Whale 2 - Large exchange/custodian deposit wallet (potential market impact)
- 0x6e9E01f2B2A3B31828B8d95B72C730A5c5b967d6: Whale 3 - Early Bitcoin/Ethereum investor


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "waleolapo",
  "slug": "crypto-whale-monitor",
  "displayName": "Crypto Whale Monitor",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771319807884,
    "commit": "https://github.com/openclaw/skills/commit/1e9193fc002b66d60ab9318abe09093cdf6a977b"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770477574538,
      "commit": "https://github.com/openclaw/skills/commit/3e5893602b0797cf7398ee842d02f0d8c784d901"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770212141752,
      "commit": "https://github.com/clawdbot/skills/commit/eca55a2fe0a749259805eece80d97267d9939089"
    }
  ]
}
```

### package.json

```json
{
  "name": "crypto-whale-monitor",
  "version": "1.0.0",
  "description": "Monitors cryptocurrency wallets for large balances and potential market-moving activity.",
  "main": "scripts/monitor.js",
  "bin": {
    "whale-monitor": "./scripts/monitor.js"
  },
  "scripts": {
    "start": "node scripts/monitor.js",
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "author": "",
  "license": "ISC"
}
```

### scripts/monitor.js

```javascript
#!/usr/bin/env node
/**
 * Crypto Whale Monitor (v2.0)
 * 
 * Usage:
 *   node scripts/monitor.js [wallet1] [wallet2] ...
 *   OR
 *   node scripts/monitor.js (reads from ../references/wallets.md by default)
 * 
 * Description:
 *   Checks ETH balances of specified wallets using a public RPC.
 *   Alerts if balance exceeds threshold (WHALE_THRESHOLD_ETH).
 */

const fs = require('fs');
const path = require('path');

// --- Configuration ---
const RPC_URL = process.env.RPC_URL || 'https://eth.llamarpc.com'; // Free public endpoint
const WHALE_THRESHOLD_ETH = 100; // Alert if > 100 ETH
const DEFAULT_WALLETS_FILE = path.join(__dirname, '../references/wallets.md');

// --- Helpers ---

/**
 * Parses wallet addresses from command line args or a markdown/text file.
 */
function getTargetWallets() {
    const args = process.argv.slice(2);
    if (args.length > 0) {
        return args.filter(isValidAddress);
    }

    if (fs.existsSync(DEFAULT_WALLETS_FILE)) {
        try {
            const content = fs.readFileSync(DEFAULT_WALLETS_FILE, 'utf8');
            // Extract anything looking like an ETH address (0x followed by 40 hex chars)
            const regex = /0x[a-fA-F0-9]{40}/g;
            const matches = content.match(regex);
            if (matches) {
                return [...new Set(matches)]; // Unique addresses
            }
        } catch (err) {
            console.error(`Error reading ${DEFAULT_WALLETS_FILE}:`, err.message);
        }
    }

    // Fallback if no file or args
    return [
        '0xBE0eB53F46cd790Cd13851d5EfF43D12404d33E8', // Binance 7
        '0xAb5801a7D398351b8bE11C439e05C5B3259aeC9B'  // Vitalik Buterin
    ];
}

function isValidAddress(addr) {
    return /^0x[a-fA-F0-9]{40}$/i.test(addr);
}

/**
 * Fetches ETH balance for a single address.
 */
async function getBalance(address) {
    try {
        const response = await fetch(RPC_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                jsonrpc: "2.0",
                method: "eth_getBalance",
                params: [address, "latest"],
                id: 1
            })
        });

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        const data = await response.json();
        if (data.error) {
            throw new Error(`RPC Error: ${data.error.message}`);
        }

        return data.result; // Hex string
    } catch (error) {
        console.error(`[!] Failed to check ${address}: ${error.message}`);
        return null;
    }
}

// --- Main Execution ---

async function main() {
    console.log(`\n🐳 Crypto Whale Monitor`);
    console.log(`=========================`);
    
    const wallets = getTargetWallets();
    
    if (wallets.length === 0) {
        console.error("No valid wallet addresses found. Provide args or check references/wallets.md.");
        process.exit(1);
    }

    console.log(`Monitoring ${wallets.length} wallet(s)... (Threshold: ${WHALE_THRESHOLD_ETH} ETH)\n`);

    let whaleCount = 0;

    for (const address of wallets) {
        const hexBalance = await getBalance(address);
        
        if (hexBalance) {
            const balanceWei = BigInt(hexBalance);
            // 1 ETH = 10^18 Wei
            const balanceEth = Number(balanceWei) / 1e18;
            
            const isWhale = balanceEth >= WHALE_THRESHOLD_ETH;
            const icon = isWhale ? "🚨 WHALE" : "Checked";
            
            // Output format: [ICON] Address: Balance
            console.log(`${icon} | ${address} | ${balanceEth.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} ETH`);
            
            if (isWhale) whaleCount++;
        }
        
        // Small delay to be polite to public RPC
        await new Promise(r => setTimeout(r, 200)); 
    }

    console.log(`\n✅ Scan complete. Found ${whaleCount} whale(s) above threshold.`);
}

main().catch(err => {
    console.error("Fatal Error:", err);
    process.exit(1);
});
```

