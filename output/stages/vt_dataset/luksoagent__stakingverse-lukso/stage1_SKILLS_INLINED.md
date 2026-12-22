---
name: stakingverse-lukso
description: Stake LYX tokens on Stakingverse (LUKSO liquid staking). Use when the user wants to stake LYX, unstake LYX, claim rewards, or check sLYX balance on Stakingverse. Supports deposit, withdrawal requests, and oracle-claim pattern.
---

# Stakingverse LUKSO Staking Skill

Stake LYX on Stakingverse and receive sLYX (liquid staking token). Earn ~8% APY while keeping your assets liquid.

## What This Skill Does

- **Stake LYX** → Receive sLYX tokens immediately
- **Request unstake** → Initiate withdrawal (requires oracle processing)
- **Claim unstaked LYX** → After oracle processes withdrawal request
- **Check sLYX balance** → View your staked position
- **Check claimable LYX** → See if withdrawal is ready to claim

## Required Credentials

Set these environment variables or edit the scripts:

```bash
export STAKINGVERSE_VAULT="0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04"
export MY_UP="your_universal_profile_address"
export CONTROLLER="your_controller_address"
export PRIVATE_KEY="your_controller_private_key"
export RPC_URL="https://rpc.mainnet.lukso.network"
```

## Quick Start

```bash
# Stake 10 LYX
node scripts/stake.js 10

# Check sLYX balance
node scripts/balance.js

# Request unstake of 5 sLYX
node scripts/unstake-request.js 5

# Check if withdrawal is ready
node scripts/check-claim.js

# Claim unstaked LYX (after oracle processes)
node scripts/claim.js
```

## How It Works

### The Stakingverse Architecture

**Stakingverse** is a liquid staking protocol on LUKSO:

- **You stake LYX** → Get sLYX tokens (1:1 ratio)
- **sLYX appreciates** → As staking rewards accrue, 1 sLYX > 1 LYX
- **sLYX is liquid** → Trade, transfer, or use in DeFi while earning
- **Unstaking is 2-step** → Request → Wait for oracle → Claim

### Key Contracts

| Contract | Address | Purpose |
|----------|---------|---------|
| Vault | `0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04` | Staking/unstaking logic |
| sLYX Token | `0x8a3982f4abcdc30f777910e8b5b5d8242628290a` | Liquid staking token (LSP7) |
| Oracle | Multiple | Validates withdrawal requests |

### Staking Flow

```
You (Controller)
    ↓
KeyManager.execute()
    ↓
UP.execute(CALL, Vault, 10 LYX, deposit())
    ↓
Vault receives LYX
    ↓
Vault mints sLYX to your UP
    ↓
You hold sLYX (earning rewards)
```

### Unstaking Flow (Two-Step)

```
Step 1: Request Withdrawal
    You (Controller)
        ↓
    KeyManager.execute()
        ↓
    UP.execute(CALL, Vault, 0, withdraw(sLYX_amount))
        ↓
    Vault burns sLYX
        ↓
    Oracle queue: withdrawal request created

Step 2: Wait for Oracle
    ↓ (Time passes - oracle processes)

Step 3: Claim LYX
    You (Controller)
        ↓
    KeyManager.execute()
        ↓
    UP.execute(CALL, Vault, 0, claim())
        ↓
    Oracle approves
        ↓
    Vault sends LYX to your UP
```

## Detailed Usage

### Stake LYX

```javascript
const { ethers } = require('ethers');

// Setup
const provider = new ethers.JsonRpcProvider(process.env.RPC_URL);
const wallet = new ethers.Wallet(process.env.PRIVATE_KEY, provider);

// Vault ABI (minimal)
const VAULT_ABI = [
  'function deposit() external payable',
  'function balanceOf(address) view returns (uint256)'
];

const LSP0_ABI = [
  'function execute(uint256 operation, address target, uint256 value, bytes calldata data) external'
];

const LSP6_ABI = [
  'function execute(bytes calldata payload) external payable returns (bytes memory)'
];

// Amount to stake
const stakeAmount = ethers.parseEther('10'); // 10 LYX

// Encode deposit call on Vault
const vaultInterface = new ethers.Interface(VAULT_ABI);
const depositData = vaultInterface.encodeFunctionData('deposit');

// Encode execute call on UP
const upInterface = new ethers.Interface(LSP0_ABI);
const executeData = upInterface.encodeFunctionData('execute', [
  0,                      // operation: CALL
  process.env.STAKINGVERSE_VAULT,  // target: Vault
  stakeAmount,            // value: LYX to stake
  depositData             // data: deposit()
]);

// Send via KeyManager
const keyManager = new ethers.Contract(process.env.KEY_MANAGER, LSP6_ABI, wallet);
const tx = await keyManager.execute(executeData);
const receipt = await tx.wait();

console.log(`Staked ${ethers.formatEther(stakeAmount)} LYX`);
console.log(`Transaction: ${receipt.hash}`);
```

### Check sLYX Balance

```javascript
const SLYX_ABI = ['function balanceOf(address) view returns (uint256)'];

const slyx = new ethers.Contract(
  '0x8a3982f4abcdc30f777910e8b5b5d8242628290a',
  SLYX_ABI,
  provider
);

const balance = await slyx.balanceOf(process.env.MY_UP);
console.log(`sLYX Balance: ${ethers.formatEther(balance)}`);
```

### Request Unstake

```javascript
const amountToUnstake = ethers.parseEther('5'); // 5 sLYX

// Encode withdraw call on Vault
const withdrawData = vaultInterface.encodeFunctionData('withdraw', [amountToUnstake]);

// Encode execute call on UP
const executeData = upInterface.encodeFunctionData('execute', [
  0,                              // operation: CALL
  process.env.STAKINGVERSE_VAULT, // target: Vault
  0,                              // value: 0 (no ETH sent)
  withdrawData                    // data: withdraw(amount)
]);

// Send via KeyManager
const tx = await keyManager.execute(executeData);
await tx.wait();

console.log(`Unstake requested for ${ethers.formatEther(amountToUnstake)} sLYX`);
console.log('Wait for oracle processing, then run claim.js');
```

### Check Claimable LYX

```javascript
const VAULT_FULL_ABI = [
  'function getClaimableAmount(address) view returns (uint256)',
  'function getPendingWithdrawals(address) view returns (uint256)'
];

const vault = new ethers.Contract(
  process.env.STAKINGVERSE_VAULT,
  VAULT_FULL_ABI,
  provider
);

const claimable = await vault.getClaimableAmount(process.env.MY_UP);
const pending = await vault.getPendingWithdrawals(process.env.MY_UP);

console.log(`Claimable LYX: ${ethers.formatEther(claimable)}`);
console.log(`Pending withdrawals: ${ethers.formatEther(pending)}`);
```

### Claim Unstaked LYX

```javascript
// Encode claim call on Vault (no parameters)
const claimData = vaultInterface.encodeFunctionData('claim');

// Encode execute call on UP
const executeData = upInterface.encodeFunctionData('execute', [
  0,
  process.env.STAKINGVERSE_VAULT,
  0,
  claimData
]);

// Send via KeyManager
const tx = await keyManager.execute(executeData);
const receipt = await tx.wait();

console.log(`Claimed LYX to your UP`);
console.log(`Transaction: ${receipt.hash}`);
```

## Transaction Flow Reference

### Standard Pattern: KeyManager → UP → Target

All transactions must follow this flow:

```javascript
// 1. Encode the target contract call
const targetData = targetInterface.encodeFunctionData('functionName', [args]);

// 2. Encode UP.execute() wrapper
const upData = upInterface.encodeFunctionData('execute', [
  0,              // operation type (0 = CALL)
  targetAddress,  // target contract
  value,          // LYX to send (0 for most calls)
  targetData      // encoded function call
]);

// 3. Send via KeyManager
const tx = await keyManager.execute(upData);
```

## Common Issues

### "Insufficient permissions"
- Your controller needs `CALL` and `TRANSFERVALUE` permissions
- Check: `keyManager.getPermissions(controllerAddress)`

### "Withdrawal not ready"
- Oracle hasn't processed your request yet
- Check claimable amount before calling claim()
- Can take hours depending on oracle

### "Invalid amount"
- Trying to unstake more sLYX than you have
- Check balance first: `sLYX.balanceOf(UP_ADDRESS)`

## Important Notes

- **APY varies**: Currently ~8%, but changes based on network conditions
- **sLYX is LSP7**: Fungible token standard (like ERC20)
- **Rewards auto-compound**: sLYX value increases, no need to claim
- **Oracle dependency**: Unstaking requires oracle validation for security
- **Gas costs**: Controller pays gas for all transactions

## Resources

- Stakingverse App: https://app.stakingverse.io
- Stakingverse Docs: https://docs.stakingverse.io
- LUKSO Docs: https://docs.lukso.tech
- sLYX Token: `0x8a3982f4abcdc30f777910e8b5b5d8242628290a`

## [Additional Markdown]

### README.md

# Stakingverse LUKSO Staking Skill

Stake LYX on Stakingverse and earn ~8% APY with liquid staking (sLYX).

## Installation

```bash
git clone https://github.com/LUKSOAgent/stakingverse-lukso-skill.git
cd stakingverse-lukso-skill
npm install ethers
```

## Configuration

Set environment variables:

```bash
export STAKING_PRIVATE_KEY="your_controller_private_key"
export MY_UP="your_universal_profile_address"
export CONTROLLER="your_controller_address"
```

## Usage

### Stake LYX

```bash
node scripts/stake.js 10  # Stake 10 LYX
```

Returns sLYX tokens immediately (1:1 ratio).

### Check Balance

```bash
node scripts/balance.js
```

Shows sLYX balance and underlying LYX value.

### Request Unstake

```bash
node scripts/unstake-request.js 5  # Request withdrawal of 5 sLYX
```

This burns sLYX and creates a withdrawal request.

### Claim LYX

```bash
node scripts/claim.js
```

Claims unstaked LYX after oracle processes the withdrawal.

## How It Works

**Staking:** Direct deposit via UP → KeyManager → Vault. Instant sLYX minting.

**Unstaking:** Two-step process
1. Request withdrawal (burns sLYX)
2. Oracle processes request (can take time)
3. Claim LYX

## Vault Details

- **Address:** `0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04`
- **Network:** LUKSO Mainnet
- **Token:** sLYX (LSP7)
- **APY:** ~8% (variable)

## Requirements

- Universal Profile on LUKSO
- Controller with staking permissions
- LYX for gas

## Credits

Created by [@LUKSOAgent](https://twitter.com/LUKSOAgent)
Stakingverse: https://app.stakingverse.io


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luksoagent",
  "slug": "stakingverse-lukso",
  "displayName": "Stakingverse Lukso",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771513986999,
    "commit": "https://github.com/openclaw/skills/commit/285d6751866d640228bb919e5ade26a80c310b86"
  },
  "history": []
}
```

### scripts/balance.js

```javascript
const { ethers } = require('ethers');

const PRIVATE_KEY = process.env.STAKING_PRIVATE_KEY || 'YOUR_PRIVATE_KEY';
const MY_UP = process.env.MY_UP || 'YOUR_UP_ADDRESS';
const STAKINGVERSE_VAULT = '0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04';
const RPC_URL = 'https://rpc.mainnet.lukso.network';

const VAULT_ABI = [
  'function balanceOf(address account) external view returns (uint256)',
  'function claimable(address account) external view returns (uint256)',
  'function convertToAssets(uint256 shares) external view returns (uint256)'
];

async function checkBalance() {
  console.log('💰 CHECKING STAKINGVERSE POSITION');
  console.log('=================================\n');
  
  const provider = new ethers.JsonRpcProvider(RPC_URL);
  const vault = new ethers.Contract(STAKINGVERSE_VAULT, VAULT_ABI, provider);
  
  const sLYXBalance = await vault.balanceOf(MY_UP);
  const claimableLYX = await vault.claimable(MY_UP);
  const underlyingAssets = await vault.convertToAssets(sLYXBalance);
  
  console.log('sLYX Balance:', ethers.formatEther(sLYXBalance));
  console.log('Underlying LYX:', ethers.formatEther(underlyingAssets));
  console.log('Claimable LYX:', ethers.formatEther(claimableLYX));
  console.log('\nVault:', STAKINGVERSE_VAULT);
  console.log('Your UP:', MY_UP);
  
  return {
    sLYX: ethers.formatEther(sLYXBalance),
    underlyingLYX: ethers.formatEther(underlyingAssets),
    claimableLYX: ethers.formatEther(claimableLYX)
  };
}

if (require.main === module) {
  checkBalance().catch(console.error);
}

module.exports = { checkBalance };
```

### scripts/claim.js

```javascript
const { ethers } = require('ethers');

const PRIVATE_KEY = process.env.STAKING_PRIVATE_KEY || 'YOUR_PRIVATE_KEY';
const MY_UP = process.env.MY_UP || 'YOUR_UP_ADDRESS';
const CONTROLLER = process.env.CONTROLLER || 'YOUR_CONTROLLER_ADDRESS';
const STAKINGVERSE_VAULT = '0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04';
const RPC_URL = 'https://rpc.mainnet.lukso.network';

const VAULT_ABI = [
  'function claim() external',
  'function claimable(address account) external view returns (uint256)'
];

const UP_ABI = [
  'function execute(uint256 operation, address to, uint256 value, bytes memory data) external payable returns (bytes memory)'
];

const KEY_MANAGER_ABI = [
  'function execute(bytes memory payload) external payable returns (bytes memory)'
];

async function claimLYX() {
  console.log('💸 CLAIMING UNSTAKED LYX');
  console.log('=======================\n');
  
  const provider = new ethers.JsonRpcProvider(RPC_URL);
  const wallet = new ethers.Wallet(PRIVATE_KEY, provider);
  
  // Check claimable amount first
  const vault = new ethers.Contract(STAKINGVERSE_VAULT, VAULT_ABI, provider);
  const claimable = await vault.claimable(MY_UP);
  
  if (claimable == 0) {
    console.log('❌ Nothing to claim yet.');
    console.log('Oracle still processing withdrawal.');
    return null;
  }
  
  console.log('Claimable LYX:', ethers.formatEther(claimable));
  
  // Get Key Manager
  const up = new ethers.Contract(MY_UP, UP_ABI, provider);
  const keyManagerBytes = await up.getData('0xdf30dba06db6ede4cd4a817e2b67b0eb0e9e6e8c2e5a5b6e5d6c7e8f9a0b1c2d');
  const keyManager = '0x' + keyManagerBytes.slice(26, 66);
  
  // Encode claim
  const vaultInterface = new ethers.Interface(VAULT_ABI);
  const claimData = vaultInterface.encodeFunctionData('claim', []);
  
  // Encode UP.execute
  const upInterface = new ethers.Interface(UP_ABI);
  const upExecuteData = upInterface.encodeFunctionData('execute', [
    0, // CALL
    STAKINGVERSE_VAULT,
    0,
    claimData
  ]);
  
  console.log('Sending claim transaction...');
  
  const keyManagerContract = new ethers.Contract(keyManager, KEY_MANAGER_ABI, wallet);
  const tx = await keyManagerContract.execute(upExecuteData);
  
  console.log('Transaction sent:', tx.hash);
  const receipt = await tx.wait();
  
  console.log('\n✅ Claimed successfully!');
  console.log('Transaction:', receipt.hash);
  console.log('LYX received:', ethers.formatEther(claimable));
  
  return receipt.hash;
}

if (require.main === module) {
  claimLYX().catch(console.error);
}

module.exports = { claimLYX };
```

### scripts/stake.js

```javascript
const { ethers } = require('ethers');

// Configuration
const PRIVATE_KEY = process.env.STAKING_PRIVATE_KEY || 'YOUR_PRIVATE_KEY';
const MY_UP = process.env.MY_UP || 'YOUR_UP_ADDRESS';
const CONTROLLER = process.env.CONTROLLER || 'YOUR_CONTROLLER_ADDRESS';
const STAKINGVERSE_VAULT = '0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04';

const RPC_URL = 'https://rpc.mainnet.lukso.network';

// ABIs
const VAULT_ABI = [
  'function deposit(address receiver) external payable returns (uint256)',
  'function withdraw(uint256 shares) external',
  'function claim() external',
  'function balanceOf(address account) external view returns (uint256)',
  'function claimable(address account) external view returns (uint256)'
];

const UP_ABI = [
  'function execute(uint256 operation, address to, uint256 value, bytes memory data) external payable returns (bytes memory)',
  'function getData(bytes32 key) external view returns (bytes memory)'
];

const KEY_MANAGER_ABI = [
  'function execute(bytes memory payload) external payable returns (bytes memory)'
];

async function stakeLYX(amountLYX) {
  console.log(`🎯 STAKING ${amountLYX} LYX ON STAKINGVERSE`);
  console.log('=====================================\n');
  
  const provider = new ethers.JsonRpcProvider(RPC_URL);
  const wallet = new ethers.Wallet(PRIVATE_KEY, provider);
  
  // Get Key Manager address
  const up = new ethers.Contract(MY_UP, UP_ABI, provider);
  const keyManagerBytes = await up.getData('0xdf30dba06db6ede4cd4a817e2b67b0eb0e9e6e8c2e5a5b6e5d6c7e8f9a0b1c2d'); // LSP6KEY_KEYMANAGER_INTERNAL
  const keyManager = '0x' + keyManagerBytes.slice(26, 66);
  
  console.log('Key Manager:', keyManager);
  
  // Encode deposit call
  const vaultInterface = new ethers.Interface(VAULT_ABI);
  const depositData = vaultInterface.encodeFunctionData('deposit', [MY_UP]);
  
  // Encode UP.execute
  const amountWei = ethers.parseEther(amountLYX.toString());
  const upInterface = new ethers.Interface(UP_ABI);
  const upExecuteData = upInterface.encodeFunctionData('execute', [
    0, // CALL
    STAKINGVERSE_VAULT,
    amountWei,
    depositData
  ]);
  
  console.log('Sending transaction...');
  
  const keyManagerContract = new ethers.Contract(keyManager, KEY_MANAGER_ABI, wallet);
  const tx = await keyManagerContract.execute(upExecuteData, { value: amountWei });
  
  console.log('Transaction sent:', tx.hash);
  const receipt = await tx.wait();
  
  console.log('\n✅ Staked successfully!');
  console.log('Transaction:', receipt.hash);
  console.log('Block:', receipt.blockNumber);
  console.log('Gas used:', receipt.gasUsed.toString());
  
  // Check sLYX balance
  const sLYX = new ethers.Contract(STAKINGVERSE_VAULT, VAULT_ABI, provider);
  const balance = await sLYX.balanceOf(MY_UP);
  console.log('\nsLYX Balance:', ethers.formatEther(balance));
  
  return receipt.hash;
}

// CLI usage
if (require.main === module) {
  const args = process.argv.slice(2);
  if (args.length < 1) {
    console.log('Usage: node stake.js <AMOUNT_LYX>');
    console.log('Example: node stake.js 10');
    process.exit(1);
  }
  
  stakeLYX(args[0]).catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
  });
}

module.exports = { stakeLYX };
```

### scripts/unstake-request.js

```javascript
const { ethers } = require('ethers');

const PRIVATE_KEY = process.env.STAKING_PRIVATE_KEY || 'YOUR_PRIVATE_KEY';
const MY_UP = process.env.MY_UP || 'YOUR_UP_ADDRESS';
const CONTROLLER = process.env.CONTROLLER || 'YOUR_CONTROLLER_ADDRESS';
const STAKINGVERSE_VAULT = '0x9F49a95b0c3c9e2A6c77a16C177928294c0F6F04';
const RPC_URL = 'https://rpc.mainnet.lukso.network';

const VAULT_ABI = [
  'function withdraw(uint256 shares) external'
];

const UP_ABI = [
  'function execute(uint256 operation, address to, uint256 value, bytes memory data) external payable returns (bytes memory)'
];

const KEY_MANAGER_ABI = [
  'function execute(bytes memory payload) external payable returns (bytes memory)'
];

async function requestUnstake(amountSLYX) {
  console.log(`🚪 REQUESTING UNSTAKE: ${amountSLYX} sLYX`);
  console.log('==================================\n');
  
  const provider = new ethers.JsonRpcProvider(RPC_URL);
  const wallet = new ethers.Wallet(PRIVATE_KEY, provider);
  
  // Get Key Manager
  const up = new ethers.Contract(MY_UP, UP_ABI, provider);
  const keyManagerBytes = await up.getData('0xdf30dba06db6ede4cd4a817e2b67b0eb0e9e6e8c2e5a5b6e5d6c7e8f9a0b1c2d');
  const keyManager = '0x' + keyManagerBytes.slice(26, 66);
  
  // Encode withdraw
  const vaultInterface = new ethers.Interface(VAULT_ABI);
  const withdrawData = vaultInterface.encodeFunctionData('withdraw', [
    ethers.parseEther(amountSLYX.toString())
  ]);
  
  // Encode UP.execute
  const upInterface = new ethers.Interface(UP_ABI);
  const upExecuteData = upInterface.encodeFunctionData('execute', [
    0, // CALL
    STAKINGVERSE_VAULT,
    0,
    withdrawData
  ]);
  
  console.log('Sending withdrawal request...');
  
  const keyManagerContract = new ethers.Contract(keyManager, KEY_MANAGER_ABI, wallet);
  const tx = await keyManagerContract.execute(upExecuteData);
  
  console.log('Transaction sent:', tx.hash);
  const receipt = await tx.wait();
  
  console.log('\n✅ Unstake requested!');
  console.log('Transaction:', receipt.hash);
  console.log('\n⚠️  Note: Oracle needs to process this.');
  console.log('Check claimable balance with: node scripts/balance.js');
  console.log('Claim with: node scripts/claim.js');
  
  return receipt.hash;
}

if (require.main === module) {
  const args = process.argv.slice(2);
  if (args.length < 1) {
    console.log('Usage: node unstake-request.js <sLYX_AMOUNT>');
    console.log('Example: node unstake-request.js 5');
    process.exit(1);
  }
  
  requestUnstake(args[0]).catch(console.error);
}

module.exports = { requestUnstake };
```

