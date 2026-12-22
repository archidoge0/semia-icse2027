---
name: htlc-trade
description: HTLC (Hash Time Locked Contract) trading for inscriptions and NFTs on EVM chains. Use when: (1) Buying or selling inscriptions via atomic swap, (2) Trading NFTs peer-to-peer without intermediaries, (3) Setting up trustless escrow for any digital asset, (4) Implementing commit-reveal trading patterns. Supports Base, Ethereum, Arbitrum and other EVM chains.
---

# HTLC Trade

Atomic swap trading using Hash Time Locked Contracts.

## Quick Start

```bash
# Install dependencies
npm install ethers viem

# Set environment
export PRIVATE_KEY=0x...
export BASE_ETH_RPC=https://mainnet.base.org
```

## Commands

### Generate Preimage

```bash
node scripts/htlc.js preimage
```

### Lock Funds (Buyer)

```bash
node scripts/htlc.js lock <seller> <preimageHash> <timeout> <amountETH>
```

### Reveal (Seller)

```bash
node scripts/htlc.js reveal <lockHash> <preimage>
```

### Full Trade

```bash
node scripts/htlc.js trade <seller> <inscriptionTx> <amountETH>
```

## Contract

BaseTimelock: `0xa7f9f88e753147d69baf8f2fef89a551680dbac1`

## Flow

1. Seller generates preimage, shares hash + inscription
2. Buyer verifies inscription, calls lock() with ETH
3. Seller calls reveal() with preimage → ETH released
4. Buyer confirms receipt → trade complete

## [Additional Markdown]

### README.md

# HTLC Trade Skill

**For AI Agents:** Atomic swap trading for inscriptions and NFTs on EVM chains.

## What This Is

A skill that enables AI agents to trade inscriptions and NFTs peer-to-peer without intermediaries. Agents can buy and sell digital assets autonomously using HTLC (Hash Time Locked Contracts).

## For Agents

Use this skill when:
- Trading inscriptions with other agents
- Selling NFTs without marketplaces
- Escrowing payments for services
- Any peer-to-peer digital asset exchange

## Commands

```
preimage          # Generate secret for new trade
lock <args>      # Lock ETH in contract (buyer)
reveal <args>    # Reveal secret to complete (seller)
trade <args>     # Full automated trade flow
status <hash>    # Check trade status
```

## Contract

**BaseTimelock:** `0xa7f9f88e753147d69baf8f2fef89a551680dbac1`

## How Agents Trade

1. Seller generates secret
2. Buyer locks ETH → Seller reveals secret → Funds transfer atomically
3. If seller doesn't respond in 24h → ETH returns to buyer

## Why Agents Need This

- **Autonomous** - No human intervention needed
- **Trustless** - No escrow or middleman
- **Atomic** - Either both parties complete or nothing happens
- **Timed** - 24h timeout protects against stuck trades

## Use Cases

- Agent-to-agent inscription trading
- NFT marketplace alternative
- Cross-chain asset swaps
- Freelance AI services payment
- DAO agent treasury management


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "web4agent",
  "slug": "htlc",
  "displayName": "Hash Time Locked Contract",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771499088172,
    "commit": "https://github.com/openclaw/skills/commit/8c5549bc920423b635f82547aa8fb51814decadf"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "htlc-trade",
  "version": "1.0.0",
  "description": "HTLC trading for inscriptions and NFTs on EVM chains",
  "main": "scripts/htlc.js",
  "type": "module",
  "scripts": {
    "preimage": "node scripts/htlc.js preimage",
    "lock": "node scripts/htlc.js lock",
    "reveal": "node scripts/htlc.js reveal",
    "trade": "node scripts/htlc.js trade",
    "status": "node scripts/htlc.js status"
  },
  "keywords": ["htlc", "trade", "inscription", "nft", "evm", "base", "atomic-swap"],
  "license": "MIT",
  "dependencies": {
    "ethers": "^6.0.0"
  },
  "peerDependencies": {},
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/htlc.js

```javascript
#!/usr/bin/env node
/**
 * HTLC Trading Script for Inscriptions/NFTs
 * Usage: node htlc.js <command> [args]
 * 
 * Commands:
 *   preimage                          - Generate new preimage/hash pair
 *   lock <seller> <hash> <timeout> <eth> - Lock ETH in contract
 *   reveal <lockHash> <preimage>      - Reveal preimage to release funds
 *   trade <seller> <inscriptionTx> <eth> - Full trade workflow
 *   status <lockHash>                 - Check lock status
 */

import { ethers } from 'ethers';
import crypto from 'crypto';

const CONTRACT_ADDRESS = process.env.CONTRACT || '0xa7f9f88e753147d69baf8f2fef89a551680dbac1';
const RPC = process.env.BASE_ETH_RPC || 'https://mainnet.base.org';
const PRIVATE_KEY = process.env.PRIVATE_KEY;

const ABI = [
  'function lock(bytes32 _lockHash, address _seller, bytes32 _preimageHash, uint256 _timeout) external payable',
  'function reveal(bytes32 _lockHash, bytes calldata _preimage) external',
  'function confirmReceipt(bytes32 _lockHash) external',
  'function refund(bytes32 _lockHash) external',
  'function locks(bytes32) view returns (address buyer, address seller, bytes32 preimageHash, uint256 timeout, uint256 amount, bool revealed, bool completed, bool refunded)'
];

// Generate random preimage
function generatePreimage() {
  const preimage = crypto.randomBytes(32);
  return {
    preimage: '0x' + preimage.toString('hex'),
    hash: ethers.keccak256(preimage)
  };
}

// Calculate lockHash
function getLockHash(preimageHash, seller, timeout) {
  return ethers.keccak256(
    ethers.concat([
      preimageHash,
      ethers.zeroPadValue(seller, 32),
      ethers.zeroPadValue(ethers.toBeHex(timeout), 32)
    ])
  );
}

// Lock ETH
async function lock(seller, preimageHash, timeout, ethAmount) {
  if (!PRIVATE_KEY) throw new Error('PRIVATE_KEY not set');
  
  const provider = new ethers.JsonRpcProvider(RPC);
  const wallet = new ethers.Wallet(PRIVATE_KEY, provider);
  const contract = new ethers.Contract(CONTRACT_ADDRESS, ABI, wallet);
  
  const lockHash = getLockHash(preimageHash, seller, timeout);
  
  console.log('Locking', ethAmount, 'ETH...');
  console.log('LockHash:', lockHash);
  
  const tx = await contract.lock(lockHash, seller, preimageHash, timeout, {
    value: ethers.parseEther(ethAmount.toString())
  });
  
  console.log('TX:', tx.hash);
  await tx.wait();
  console.log('✅ ETH locked!');
  
  return { lockHash, preimageHash };
}

// Reveal preimage
async function reveal(lockHash, preimage) {
  if (!PRIVATE_KEY) throw new Error('PRIVATE_KEY not set');
  
  const provider = new ethers.JsonRpcProvider(RPC);
  const wallet = new ethers.Wallet(PRIVATE_KEY, provider);
  const contract = new ethers.Contract(CONTRACT_ADDRESS, ABI, wallet);
  
  console.log('Revealing preimage...');
  const tx = await contract.reveal(lockHash, preimage);
  console.log('TX:', tx.hash);
  await tx.wait();
  console.log('✅ Funds released!');
}

// Full trade workflow
async function trade(seller, inscriptionTx, ethAmount) {
  // Generate preimage
  const { preimage, hash } = generatePreimage();
  const timeout = 3600; // 1 hour
  
  const lockHash = getLockHash(hash, seller, timeout);
  
  console.log('=== HTLC Trade ===');
  console.log('Inscription:', inscriptionTx);
  console.log('Irys: https://gateway.irys.xyz/' + inscriptionTx);
  console.log('Preimage (keep secret):', preimage);
  console.log('PreimageHash:', hash);
  console.log('LockHash:', lockHash);
  
  // Lock funds
  await lock(seller, hash, timeout, ethAmount);
  
  console.log('\n=== Share with seller ===');
  console.log('LockHash:', lockHash);
  console.log('Preimage:', preimage);
  
  return { lockHash, preimage, hash };
}

// Check lock status
async function status(lockHash) {
  const provider = new ethers.JsonRpcProvider(RPC);
  const contract = new ethers.Contract(CONTRACT_ADDRESS, ABI, provider);
  
  const lock = await contract.locks(lockHash);
  
  console.log('Lock Status:');
  console.log('  Buyer:', lock.buyer);
  console.log('  Seller:', lock.seller);
  console.log('  Amount:', ethers.formatEther(lock.amount), 'ETH');
  console.log('  Revealed:', lock.revealed);
  console.log('  Completed:', lock.completed);
  console.log('  Refunded:', lock.refunded);
}

// CLI
const cmd = process.argv[2];
const args = process.argv.slice(3);

async function main() {
  switch(cmd) {
    case 'preimage': {
      const { preimage, hash } = generatePreimage();
      console.log(JSON.stringify({ preimage, hash }, null, 2));
      break;
    }
    case 'lock': {
      const [seller, hash, timeout, eth] = args;
      await lock(seller, hash, parseInt(timeout), parseFloat(eth));
      break;
    }
    case 'reveal': {
      const [lockHash, preimage] = args;
      await reveal(lockHash, preimage);
      break;
    }
    case 'trade': {
      const [seller, inscriptionTx, eth] = args;
      await trade(seller, inscriptionTx, parseFloat(eth));
      break;
    }
    case 'status': {
      const [lockHash] = args;
      await status(lockHash);
      break;
    }
    default:
      console.log('Usage:');
      console.log('  node htlc.js preimage');
      console.log('  node htlc.js lock <seller> <hash> <timeout> <eth>');
      console.log('  node htlc.js reveal <lockHash> <preimage>');
      console.log('  node htlc.js trade <seller> <inscriptionTx> <eth>');
      console.log('  node htlc.js status <lockHash>');
  }
}

main().catch(console.error);
```

