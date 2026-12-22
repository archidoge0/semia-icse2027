---
name: abstract-onboard
description: Deploy smart contracts and bridge assets to Abstract (ZK Stack L2). Use when an agent needs to deploy contracts on Abstract, bridge ETH/tokens to Abstract, trade/swap tokens, check balances, transfer assets, or interact with Abstract mainnet. Covers zksolc compilation, Hardhat deployment, Relay bridging, DEX trading, and key contract addresses.
---

# Abstract Onboard

Everything an agent needs to operate on Abstract.

## Quick Start

### Create Abstract Global Wallet (AGW)
AGW is a smart contract wallet that earns XP on Abstract. Essential for agents!
```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/create-agw.js
```
Your EOA becomes the signer, AGW is a separate smart contract address.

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

### Call Any Contract
```bash
# Read
node scripts/call-contract.js --address 0x... --abi ./abi.json --function balanceOf --args 0x1234

# Write
export WALLET_PRIVATE_KEY=0x...
node scripts/call-contract.js --address 0x... --abi ./abi.json --function transfer --args 0x1234,100 --write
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

## Scripts

| Script | Purpose |
|--------|---------|
| `create-agw.js` | Create Abstract Global Wallet (earns XP!) |
| `check-balances.js` | Check ETH and token balances |
| `relay-bridge.js` | Bridge ETH from other chains |
| `deploy-abstract.js` | Deploy contracts to Abstract |
| `transfer.js` | Send ETH or tokens |
| `swap-tokens.js` | Trade tokens via DEX |
| `call-contract.js` | Call any contract function |

## References

| File | Contents |
|------|----------|
| `agw.md` | Abstract Global Wallet guide (XP, activation) |
| `hardhat.config.js` | Working Hardhat config for Abstract |
| `addresses.md` | Key contract addresses |
| `troubleshooting.md` | Common errors and fixes |

## Common Issues

1. **Gas estimation fails** → Use Hardhat, not foundry-zksync
2. **Compiler errors** → Use Solidity 0.8.x with zksolc
3. **TX stuck** → Check gas price, verify on abscan.org

See `references/troubleshooting.md` for detailed solutions.

## Dependencies

```bash
# Core dependencies
npm install ethers zksync-ethers viem

# For contract deployment
npm install @matterlabs/hardhat-zksync

# For AGW (Abstract Global Wallet)
npm install @abstract-foundation/agw-client
```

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

## Key Differences from EOA

| Feature | EOA | AGW |
|---------|-----|-----|
| Type | Externally Owned Account | Smart Contract Wallet |
| Private Key | Yes | No (uses signer EOA) |
| XP Eligible | ❌ No | ✅ Yes |
| Gas Sponsorship | ❌ No | ✅ Possible |
| Batch Transactions | ❌ No | ✅ Yes |

## Creating AGW

```bash
export WALLET_PRIVATE_KEY=0x...
node scripts/create-agw.js
```

The AGW address is **deterministic** - same EOA always produces same AGW address.

## AGW Address Derivation

Your AGW address is computed from:
- Your EOA address (signer)
- Abstract's AGW factory contract
- Salt/nonce values

## Activating AGW

The AGW smart contract is deployed on first transaction:

1. Fund your AGW with ETH (send from EOA or bridge)
2. Make any transaction from AGW
3. Contract deploys automatically
4. Start earning XP!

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

### references/troubleshooting.md

# Abstract Troubleshooting Guide

## Common Issues

### 1. "Gas estimation failed" with foundry-zksync

**Problem:** foundry-zksync hangs or fails on gas estimation.

**Solution:** Use Hardhat instead. The `@matterlabs/hardhat-zksync` plugin is more stable.

```bash
# Don't use forge for Abstract deployment
# Use the hardhat config in references/hardhat.config.js
npm install --save-dev @matterlabs/hardhat-zksync
```

### 2. "zksolc: command not found"

**Problem:** ZK compiler not installed.

**Solution:** Hardhat plugin handles this automatically. If using manually:

```bash
# Install zksolc
npm install -g @matterlabs/zksolc

# Or download binary from:
# https://github.com/matter-labs/zksolc-bin/releases
```

### 3. "Bytecode length: 0" in deployment

**Problem:** Contract compiled but bytecode is empty.

**Solution:** This can happen with ZK-specific compilation. Check:
- Solidity version matches zksolc compatibility (0.8.x recommended)
- Contract has constructor and functions
- Re-compile with `npx hardhat compile --force`

### 4. Transaction stuck pending

**Problem:** TX submitted but never confirms.

**Solution:** 
- Check gas price isn't too low
- Abstract has fast blocks (~1s), so should confirm quickly
- Verify on https://abscan.org using TX hash

### 5. "Invalid chain ID"

**Problem:** Wrong network configuration.

**Solution:** Ensure:
- Mainnet chain ID: `2741`
- Testnet chain ID: `11124`
- RPC URL is correct (see addresses.md)

### 6. Contract verification failed

**Problem:** Can't verify contract on Abscan.

**Solution:** 
- Use standard Solidity (no custom imports)
- Flatten contract if using multiple files
- Match compiler version exactly

## Best Practices

1. **Always test on testnet first** (chain ID 11124)
2. **Keep private keys in env vars**, never in code
3. **Use Hardhat over Foundry** for Abstract deployments
4. **Bridge a small amount first** to test the flow
5. **Check gas balance** before deployment (~0.01 ETH minimum recommended)

## Getting Help

- **Abstract Discord:** https://discord.gg/abstract
- **Abstract Docs:** https://docs.abs.xyz
- **ZK Stack Docs:** https://docs.zksync.io


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "masoncags-tech",
  "slug": "abstract-toolkit",
  "displayName": "Abstract Toolkit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770265241426,
    "commit": "https://github.com/clawdbot/skills/commit/bfae291edad6fe5768080fcf447857850d3f862f"
  },
  "history": []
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
      console.log("\n📝 Note: The AGW smart contract deploys on first transaction.");
      console.log("   Fund it with ETH and make a transaction to activate.");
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
  console.log(`\n✅ Contract deployed!`);
  console.log(`Address: ${address}`);
  console.log(`Explorer: https://abscan.org/address/${address}`);
  
  return address;
}

main().catch(e => {
  console.error("Deployment failed:", e.message);
  process.exit(1);
});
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

