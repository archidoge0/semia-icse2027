---
name: smart-accounts-kit
description: Web3 development using MetaMask Smart Accounts Kit. Use when the user wants to build dApps with ERC-4337 smart accounts, send user operations, batch transactions, configure signers (EOA, passkey, multisig), implement gas abstraction with paymasters, create delegations, or request advanced permissions (ERC-7715). Supports Viem integration, multiple signer types (Dynamic, Web3Auth, Wagmi), gasless transactions, and the Delegation Framework.
metadata: {"openclaw":{"emoji":"🦊","homepage":"https://docs.metamask.io/smart-accounts-kit"}}
---
## Quick Reference

This skill file provides quick access to the MetaMask Smart Accounts Kit v0.3.0. For detailed information, refer to the specific reference files.

**📚 Detailed References:**

- [Smart Accounts Reference](./references/smart-accounts.md) - Account creation, implementations, signers
- [Delegations Reference](./references/delegations.md) - Delegation lifecycle, scopes, caveats
- [Advanced Permissions Reference](./references/advanced-permissions.md) - ERC-7715 permissions via MetaMask

## Package Installation

```bash
npm install @metamask/smart-accounts-kit@0.3.0
```

For custom caveat enforcers:

```bash
forge install metamask/delegation-framework@v1.3.0
```

## Core Concepts Summary

### 1. Smart Accounts (ERC-4337)

Three implementation types:

- **Hybrid** (`Implementation.Hybrid`) - EOA + passkey signers
- **Multisig** (`Implementation.MultiSig`) - Multiple signers with threshold
- **Stateless7702** (`Implementation.Stateless7702`) - EIP-7702 upgraded EOA

### 2. Delegation Framework (ERC-7710)

Grant permissions from delegator to delegate:

- **Scopes** - Initial authority (spending limits, function calls)
- **Caveats** - Restrictions enforced by smart contracts
- **Types** - Root, open root, redelegation, open redelegation
- **Lifecycle** - Create → Sign → Store → Redeem

### 3. Advanced Permissions (ERC-7715)

Request permissions via MetaMask extension:

- Human-readable UI confirmations
- ERC-20 and native token permissions
- Requires MetaMask Flask 13.5.0+
- User must have smart account

## Quick Code Examples

### Create Smart Account

```typescript
import { Implementation, toMetaMaskSmartAccount } from '@metamask/smart-accounts-kit'
import { privateKeyToAccount } from 'viem/accounts'

const account = privateKeyToAccount('0x...')

const smartAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.Hybrid,
  deployParams: [account.address, [], [], []],
  deploySalt: '0x',
  signer: { account },
})
```

### Create Delegation

```typescript
import { createDelegation } from '@metamask/smart-accounts-kit'
import { parseUnits } from 'viem'

const delegation = createDelegation({
  to: delegateAddress,
  from: delegatorSmartAccount.address,
  environment: delegatorSmartAccount.environment,
  scope: {
    type: 'erc20TransferAmount',
    tokenAddress: '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
    maxAmount: parseUnits('10', 6),
  },
  caveats: [
    { type: 'timestamp', afterThreshold: now, beforeThreshold: expiry },
    { type: 'limitedCalls', limit: 5 },
  ],
})
```

### Sign Delegation

```typescript
const signature = await smartAccount.signDelegation({ delegation })
const signedDelegation = { ...delegation, signature }
```

### Redeem Delegation

```typescript
import { createExecution, ExecutionMode } from '@metamask/smart-accounts-kit'
import { DelegationManager } from '@metamask/smart-accounts-kit/contracts'
import { encodeFunctionData, erc20Abi } from 'viem'

const callData = encodeFunctionData({
  abi: erc20Abi,
  args: [recipient, parseUnits('1', 6)],
  functionName: 'transfer',
})

const execution = createExecution({ target: tokenAddress, callData })

const redeemCalldata = DelegationManager.encode.redeemDelegations({
  delegations: [[signedDelegation]],
  modes: [ExecutionMode.SingleDefault],
  executions: [[execution]],
})

// Via smart account
const userOpHash = await bundlerClient.sendUserOperation({
  account: delegateSmartAccount,
  calls: [{ to: delegateSmartAccount.address, data: redeemCalldata }],
})

// Via EOA
const txHash = await delegateWalletClient.sendTransaction({
  to: environment.DelegationManager,
  data: redeemCalldata,
})
```

### Request Advanced Permissions

```typescript
import { erc7715ProviderActions } from '@metamask/smart-accounts-kit/actions'

const walletClient = createWalletClient({
  transport: custom(window.ethereum),
}).extend(erc7715ProviderActions())

const grantedPermissions = await walletClient.requestExecutionPermissions([
  {
    chainId: chain.id,
    expiry: now + 604800,
    signer: {
      type: 'account',
      data: { address: sessionAccount.address },
    },
    permission: {
      type: 'erc20-token-periodic',
      data: {
        tokenAddress,
        periodAmount: parseUnits('10', 6),
        periodDuration: 86400,
        justification: 'Transfer 10 USDC daily',
      },
    },
    isAdjustmentAllowed: true,
  },
])
```

### Redeem Advanced Permissions

```typescript
// Smart account
import { erc7710BundlerActions } from '@metamask/smart-accounts-kit/actions'

const bundlerClient = createBundlerClient({
  client: publicClient,
  transport: http(bundlerUrl),
}).extend(erc7710BundlerActions())

const permissionsContext = grantedPermissions[0].context
const delegationManager = grantedPermissions[0].signerMeta.delegationManager

const userOpHash = await bundlerClient.sendUserOperationWithDelegation({
  publicClient,
  account: sessionAccount,
  calls: [
    {
      to: tokenAddress,
      data: calldata,
      permissionsContext,
      delegationManager,
    },
  ],
})

// EOA
import { erc7710WalletActions } from '@metamask/smart-accounts-kit/actions'

const walletClient = createWalletClient({
  account: sessionAccount,
  chain,
  transport: http(),
}).extend(erc7710WalletActions())

const txHash = await walletClient.sendTransactionWithDelegation({
  to: tokenAddress,
  data: calldata,
  permissionsContext,
  delegationManager,
})
```

## Key API Methods

### Smart Accounts

- `toMetaMaskSmartAccount()` - Create smart account
- `aggregateSignature()` - Combine multisig signatures
- `signDelegation()` - Sign delegation
- `signUserOperation()` - Sign user operation
- `signMessage()` / `signTypedData()` - Standard signing

### Delegations

- `createDelegation()` - Create delegation with delegate
- `createOpenDelegation()` - Create open delegation
- `createCaveatBuilder()` - Build caveats array
- `createExecution()` - Create execution struct
- `redeemDelegations()` - Encode redemption calldata
- `signDelegation()` - Sign with private key
- `getSmartAccountsEnvironment()` - Resolve environment
- `deploySmartAccountsEnvironment()` - Deploy contracts
- `overrideDeployedEnvironment()` - Override environment

### Advanced Permissions

- `erc7715ProviderActions()` - Wallet client extension for requesting
- `requestExecutionPermissions()` - Request permissions
- `erc7710BundlerActions()` - Bundler client extension
- `sendUserOperationWithDelegation()` - Redeem with smart account
- `erc7710WalletActions()` - Wallet client extension
- `sendTransactionWithDelegation()` - Redeem with EOA

## Supported ERC-7715 Permission Types

### ERC-20 Token Permissions

| Permission Type | Description |
|----------------|-------------|
| `erc20-token-periodic` | Per-period limit that resets at each period |
| `erc20-token-streaming` | Linear streaming with amountPerSecond rate |

### Native Token Permissions

| Permission Type | Description |
|----------------|-------------|
| `native-token-periodic` | Per-period ETH limit that resets |
| `native-token-streaming` | Linear ETH streaming with amountPerSecond rate |

## Common Delegation Scopes

### Spending Limits

| Scope                       | Description                   |
| --------------------------- | ----------------------------- |
| `erc20TransferAmount`       | Fixed ERC-20 limit            |
| `erc20PeriodTransfer`       | Per-period ERC-20 limit       |
| `erc20Streaming`            | Linear streaming ERC-20       |
| `nativeTokenTransferAmount` | Fixed native token limit      |
| `nativeTokenPeriodTransfer` | Per-period native token limit |
| `nativeTokenStreaming`      | Linear streaming native       |
| `erc721Transfer`            | ERC-721 (NFT) transfer        |

### Function Calls

| Scope               | Description                        |
| ------------------- | ---------------------------------- |
| `functionCall`      | Specific methods/addresses allowed |
| `ownershipTransfer` | Ownership transfers only           |

## Common Caveat Enforcers

### Target & Method

- `allowedTargets` - Limit callable addresses
- `allowedMethods` - Limit callable methods
- `allowedCalldata` - Validate specific calldata
- `exactCalldata` / `exactCalldataBatch` - Exact calldata match
- `exactExecution` / `exactExecutionBatch` - Exact execution match

### Value & Token

- `valueLte` - Limit native token value
- `erc20TransferAmount` - Limit ERC-20 amount
- `erc20BalanceChange` - Validate ERC-20 balance change
- `erc721Transfer` / `erc721BalanceChange` - ERC-721 restrictions
- `erc1155BalanceChange` - ERC-1155 validation

### Time & Frequency

- `timestamp` - Valid time range (seconds)
- `blockNumber` - Valid block range
- `limitedCalls` - Limit redemption count
- `erc20PeriodTransfer` / `erc20Streaming` - Time-based ERC-20
- `nativeTokenPeriodTransfer` / `nativeTokenStreaming` - Time-based native

### Security & State

- `redeemer` - Limit redemption to specific addresses
- `id` - One-time delegation with ID
- `nonce` - Bulk revocation via nonce
- `deployed` - Auto-deploy contract
- `ownershipTransfer` - Ownership transfer only
- `nativeTokenPayment` - Require payment
- `nativeBalanceChange` - Validate native balance
- `multiTokenPeriod` - Multi-token period limits

## Execution Modes

| Mode            | Chains   | Processing  | On Failure |
| --------------- | -------- | ----------- | ---------- |
| `SingleDefault` | One      | Sequential  | Revert     |
| `SingleTry`     | One      | Sequential  | Continue   |
| `BatchDefault`  | Multiple | Interleaved | Revert     |
| `BatchTry`      | Multiple | Interleaved | Continue   |

## Contract Addresses (v1.3.0)

### Core

| Contract              | Address                                      |
| --------------------- | -------------------------------------------- |
| EntryPoint            | `0x0000000071727De22E5E9d8BAf0edAc6f37da032` |
| SimpleFactory         | `0x69Aa2f9fe1572F1B640E1bbc512f5c3a734fc77c` |
| DelegationManager     | `0xdb9B1e94B5b69Df7e401DDbedE43491141047dB3` |
| MultiSigDeleGatorImpl | `0x56a9EdB16a0105eb5a4C54f4C062e2868844f3A7` |
| HybridDeleGatorImpl   | `0x48dBe696A4D990079e039489bA2053B36E8FFEC4` |

## Critical Rules

### Always Required

1. **Always use caveats** - Never create unrestricted delegations
2. **Deploy delegator first** - Account must be deployed before redeeming
3. **Check smart account status** - ERC-7715 requires user has smart account

### Behavior

4. **Caveats are cumulative** - In delegation chains, restrictions stack
5. **Function call default** - v0.3.0 defaults to NO native token (use `valueLte`)
6. **Batch mode caveat** - No compatible caveat enforcers available

### Requirements

7. **ERC-7715 requirements** - MetaMask Flask 13.5.0+, smart account
8. **Multisig threshold** - Need at least threshold signers
9. **7702 upgrade** - Stateless7702 requires EIP-7702 upgrade first

## Common Patterns

### Pattern 1: ERC-20 with Time Limit

```typescript
const delegation = createDelegation({
  to: delegate,
  from: delegator,
  environment,
  scope: {
    type: 'erc20TransferAmount',
    tokenAddress,
    maxAmount: parseUnits('100', 6),
  },
  caveats: [
    { type: 'timestamp', afterThreshold: now, beforeThreshold: expiry },
    { type: 'limitedCalls', limit: 10 },
    { type: 'redeemer', redeemers: [delegate] },
  ],
})
```

### Pattern 2: Function Call with Value

```typescript
const delegation = createDelegation({
  to: delegate,
  from: delegator,
  environment,
  scope: {
    type: 'functionCall',
    targets: [contractAddress],
    selectors: ['transfer(address,uint256)'],
    valueLte: { maxValue: parseEther('0.1') },
  },
  caveats: [{ type: 'allowedMethods', selectors: ['transfer(address,uint256)'] }],
})
```

### Pattern 3: Periodic Native Token

```typescript
const delegation = createDelegation({
  to: delegate,
  from: delegator,
  environment,
  scope: {
    type: 'nativeTokenPeriodTransfer',
    periodAmount: parseEther('0.01'),
    periodDuration: 86400,
    startDate: now,
  },
})
```

### Pattern 4: Redelegation Chain

```typescript
// Alice → Bob (100 USDC)
const aliceToBob = createDelegation({
  to: bob,
  from: alice,
  environment,
  scope: { type: 'erc20TransferAmount', tokenAddress, maxAmount: parseUnits('100', 6) },
})

// Bob → Carol (50 USDC, subset of authority)
const bobToCarol = createDelegation({
  to: carol,
  from: bob,
  environment,
  scope: { type: 'erc20TransferAmount', tokenAddress, maxAmount: parseUnits('50', 6) },
  parentDelegation: aliceToBob,
  caveats: [{ type: 'timestamp', afterThreshold: now, beforeThreshold: expiry }],
})
```

## Troubleshooting Quick Fixes

| Issue                    | Solution                                                     |
| ------------------------ | ------------------------------------------------------------ |
| Account not deployed     | Use `bundlerClient.sendUserOperation()` to deploy            |
| Invalid signature        | Verify chain ID, delegation manager, signer permissions      |
| Caveat enforcer reverted | Check caveat parameters match execution, verify order        |
| Redemption failed        | Check delegator balance, calldata validity, target contracts |
| ERC-7715 not working     | Upgrade to Flask 13.5.0+, ensure user has smart account      |
| Permission denied        | Handle gracefully, provide manual fallback                   |
| Threshold not met        | Add more signers for multisig                                |
| 7702 not working         | Confirm EOA upgraded via EIP-7702 first                      |

## Resources

- **NPM:** `@metamask/smart-accounts-kit`
- **Contracts:** `metamask/delegation-framework@v1.3.0`
- **ERC Standards:** ERC-4337, ERC-7710, ERC-7715, ERC-7579
- **MetaMask Flask:** https://metamask.io/flask

## Version Info

- **Toolkit:** 0.3.0
- **Delegation Framework:** 1.3.0
- **Breaking Change:** Function call scope defaults to no native token transfer

---

**For detailed documentation, see the reference files in the `/references` directory.**

## [Additional Markdown]

### references/advanced-permissions.md

# Advanced Permissions (ERC-7715) Reference

## Overview

Advanced Permissions (ERC-7715) enable dapps to request fine-grained permissions from MetaMask users to execute transactions on their behalf. Permissions are requested directly via the MetaMask browser extension with human-readable confirmations.

**Key Benefits:**

- Eliminates need for users to approve every transaction
- Enables transaction execution without active wallet connection
- Human-readable permission UI in MetaMask
- Users can modify permission parameters (if allowed)

**⚠️ Requirements:**

- MetaMask Flask 13.5.0+ (or later stable versions with ERC-7715 support)
- User must be upgraded to MetaMask Smart Account

## ERC-7715 Technical Overview

### Core Method: `wallet_grantPermissions`

ERC-7715 defines this JSON-RPC method for requesting wallet permissions.

**Required Parameters:**
| Parameter | Description |
|-----------|-------------|
| `signer` | Entity requesting/managing permission (wallet signer, account signer, etc.) |
| `chainId` | Chain where permission is requested |
| `expiry` | Timestamp when permission expires (seconds) |
| `permission` | Permission configuration (type-specific data) |
| `isAdjustmentAllowed` | Whether user can modify requested permission |

### Signer Types

**Account Signer** (most common example):

- Session account created solely to request/redeem permissions
- Can be smart account or EOA
- Contains no tokens (only for signing)
- Granted permissions via ERC-7710 delegation

```typescript
signer: {
  type: "account",
  data: {
    address: sessionAccount.address,
  },
}
```

### How It Works

1. Dapp requests permission via `wallet_grantPermissions`
2. MetaMask displays human-readable confirmation UI
3. User approves (optionally modifying parameters)
4. MetaMask creates ERC-7710 delegation internally
5. Session account receives permission to execute on user's behalf
6. Session account redeems permission to execute transactions

## Advanced Permissions vs Regular Delegations

| Feature                | Regular Delegations                    | Advanced Permissions                 |
| ---------------------- | -------------------------------------- | ------------------------------------ |
| Signing                | Dapp constructs and requests signature | Via MetaMask extension               |
| Human Readable         | No (dapp provides context)             | Yes (rich UI in MetaMask)            |
| Constraints            | Dapp responsibility                    | Enforced by MetaMask                 |
| User Modification      | No                                     | Yes (if `isAdjustmentAllowed: true`) |
| Smart Account Required | For delegator                          | For user (permission target)         |

**Example UI:**
ERC-20 periodic permission displays:

- Start time
- Amount per period
- Period duration
- Token information

## Supported Permission Types

### ERC-20 Token Permissions

#### ERC-20 Periodic Permission

Allows periodic transfers of ERC-20 tokens up to specified amount per period.

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `type` | `"erc20-token-periodic"` | Permission type |
| `tokenAddress` | `Address` | ERC-20 token contract |
| `periodAmount` | `bigint` | Max amount per period (wei format) |
| `periodDuration` | `number` | Period duration in seconds |
| `justification` | `string` | Human-readable description |

**Example:**

```typescript
const grantedPermissions = await walletClient.requestExecutionPermissions([
  {
    chainId: sepolia.id,
    expiry: Math.floor(Date.now() / 1000) + 604800, // 1 week
    signer: {
      type: 'account',
      data: { address: sessionAccount.address },
    },
    permission: {
      type: 'erc20-token-periodic',
      data: {
        tokenAddress: '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
        periodAmount: parseUnits('10', 6), // 10 USDC
        periodDuration: 86400, // 1 day
        justification: 'Permission to transfer 10 USDC every day',
      },
    },
    isAdjustmentAllowed: true,
  },
])
```

#### ERC-20 Streaming Permission

Ensures a linear streaming transfer limit for ERC-20 tokens. Tokens accrue linearly at the configured rate, up to the maximum allowed amount.

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `type` | `"erc20-token-streaming"` | Permission type |
| `tokenAddress` | `Address` | ERC-20 token contract |
| `amountPerSecond` | `bigint` | The rate at which tokens accrue per second |
| `initialAmount` | `bigint` | The initial amount that can be transferred at start time (default: 0) |
| `maxAmount` | `bigint` | The maximum total amount that can be unlocked (default: no limit) |
| `startTime` | `number` | The start timestamp in seconds (default: current time) |
| `justification` | `string` | Human-readable description |

**Example:**

```typescript
permission: {
  type: "erc20-token-streaming",
  data: {
    tokenAddress: "0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238",
    amountPerSecond: parseUnits("0.0001", 6), // 0.0001 USDC per second
    justification: "Permission to stream USDC continuously",
  },
}
```

### Native Token Permissions

#### Native Token Periodic Permission

Allows periodic transfers of native token (ETH) up to specified amount per period.

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `type` | `"native-token-periodic"` | Permission type |
| `periodAmount` | `bigint` | Max amount per period (wei) |
| `periodDuration` | `number` | Period duration in seconds |
| `justification` | `string` | Human-readable description |

**Example:**

```typescript
permission: {
  type: "native-token-periodic",
  data: {
    periodAmount: parseEther("0.01"), // 0.01 ETH per period
    periodDuration: 86400, // 1 day
    justification: "Permission to transfer 0.01 ETH daily",
  },
}
```

#### Native Token Streaming Permission

Ensures a linear streaming transfer limit for native tokens (ETH). ETH accrues linearly at the configured rate, up to the maximum allowed amount.

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `type` | `"native-token-streaming"` | Permission type |
| `amountPerSecond` | `bigint` | The rate at which ETH accrues per second |
| `initialAmount` | `bigint` | The initial amount that can be transferred at start time (default: 0) |
| `maxAmount` | `bigint` | The maximum total amount that can be unlocked (default: no limit) |
| `startTime` | `number` | The start timestamp in seconds (default: current time) |
| `justification` | `string` | Human-readable description |

**Example:**

```typescript
permission: {
  type: "native-token-streaming",
  data: {
    amountPerSecond: parseEther("0.00001"), // 0.00001 ETH per second
    justification: "Permission to stream ETH continuously",
  },
}
```

## Advanced Permissions Lifecycle

### Step 1: Setup Wallet Client

```typescript
import { createWalletClient, custom } from 'viem'
import { erc7715ProviderActions } from '@metamask/smart-accounts-kit/actions'

const walletClient = createWalletClient({
  transport: custom(window.ethereum),
}).extend(erc7715ProviderActions())
```

### Step 2: Setup Public Client

```typescript
import { createPublicClient, http } from 'viem'
import { sepolia as chain } from 'viem/chains'

const publicClient = createPublicClient({
  chain,
  transport: http(),
})
```

### Step 3: Setup Session Account

**Smart Account:**

```typescript
import { toMetaMaskSmartAccount, Implementation } from '@metamask/smart-accounts-kit'

const sessionAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.Hybrid,
  deployParams: [account.address, [], [], []],
  deploySalt: '0x',
  signer: { account },
})
```

**EOA:**

```typescript
import { privateKeyToAccount } from 'viem/accounts'

const sessionAccount = privateKeyToAccount('0x...')
```

### Step 4: Check User Smart Account Status

**For MetaMask Flask 13.9.0+:**

- Advanced Permissions support automatic upgrade
- No manual upgrade needed

**For earlier versions:**

```typescript
const addresses = await walletClient.requestAddresses()
const address = addresses[0]

const code = await publicClient.getCode({ address })

if (code) {
  const delegatorAddress = `0x${code.substring(8)}` // Remove 0xef0100 prefix
  const statelessDelegatorAddress = getSmartAccountsEnvironment(chain.id).implementations
    .EIP7702StatelessDeleGatorImpl

  const isAccountUpgraded =
    delegatorAddress.toLowerCase() === statelessDelegatorAddress.toLowerCase()

  if (!isAccountUpgraded) {
    // Prompt user to upgrade or upgrade programmatically
  }
}
```

**Why upgrade required?**

- Under the hood, ERC-7715 creates an ERC-7710 delegation
- ERC-7710 delegation requires MetaMask Smart Account

### Step 5: Request Permissions

```typescript
const currentTime = Math.floor(Date.now() / 1000)
const expiry = currentTime + 604800 // 1 week

const grantedPermissions = await walletClient.requestExecutionPermissions([
  {
    chainId: chain.id,
    expiry,
    signer: {
      type: 'account',
      data: { address: sessionAccount.address },
    },
    permission: {
      type: 'erc20-token-periodic',
      data: {
        tokenAddress: '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
        periodAmount: parseUnits('10', 6),
        periodDuration: 86400,
        justification: 'Permission to transfer 10 USDC every day',
      },
    },
    isAdjustmentAllowed: true,
  },
])
```

### Step 6: Setup Client for Redemption

**Smart Account (Bundler Client):**

```typescript
import { createBundlerClient } from 'viem/account-abstraction'
import { erc7710BundlerActions } from '@metamask/smart-accounts-kit/actions'

const bundlerClient = createBundlerClient({
  client: publicClient,
  transport: http('https://your-bundler-rpc.com'),
  paymaster: true,
}).extend(erc7710BundlerActions())
```

**EOA (Wallet Client):**

```typescript
import { createWalletClient, http } from 'viem'
import { erc7710WalletActions } from '@metamask/smart-accounts-kit/actions'

const sessionAccountWalletClient = createWalletClient({
  account: sessionAccount,
  chain,
  transport: http(),
}).extend(erc7710WalletActions())
```

### Step 7: Redeem Permissions

**Extract from permission response:**

```typescript
const permissionsContext = grantedPermissions[0].context
const delegationManager = grantedPermissions[0].signerMeta.delegationManager
```

**Smart Account Redemption:**

```typescript
const calldata = encodeFunctionData({
  abi: erc20Abi,
  args: [recipient, parseUnits('1', 6)],
  functionName: 'transfer',
})

const userOpHash = await bundlerClient.sendUserOperationWithDelegation({
  publicClient,
  account: sessionAccount,
  calls: [
    {
      to: tokenAddress,
      data: calldata,
      permissionsContext,
      delegationManager,
    },
  ],
  maxFeePerGas: 1n,
  maxPriorityFeePerGas: 1n,
})
```

**EOA Redemption:**

```typescript
const txHash = await sessionAccountWalletClient.sendTransactionWithDelegation({
  to: tokenAddress,
  data: calldata,
  permissionsContext,
  delegationManager,
})
```

## API Methods

### Wallet Client Actions

#### requestExecutionPermissions()

Requests Advanced Permissions from MetaMask extension.

**Requirements:**

- Wallet Client must be extended with `erc7715ProviderActions()`
- User must have MetaMask Flask 13.5.0+

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `chainId` | `number` | Yes | Chain ID for permission |
| `expiry` | `number` | Yes | Expiration timestamp (seconds) |
| `permission` | `SupportedPermissionParams` | Yes | Permission configuration |
| `signer` | `SignerParam` | Yes | Account receiving permission |
| `isAdjustmentAllowed` | `boolean` | Yes | Allow user modification |
| `address` | `Address` | No | Wallet address to request from |

**Returns:**

```typescript
{
  context: Hex,              // Encoded permissions context
  signerMeta: {
    delegationManager: Address,  // Delegation Manager address
    // ... other metadata
  },
  // ... other permission details
}
```

#### sendTransactionWithDelegation()

Sends transaction to redeem delegated permissions (EOA only).

**Requirements:**

- Wallet Client must be extended with `erc7710WalletActions()`

**Additional Parameters (beyond standard sendTransaction):**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `delegationManager` | `Address` | Yes | Delegation Manager address |
| `permissionsContext` | `Hex` | Yes | Encoded calldata from permission response |

**Example:**

```typescript
const hash = await walletClient.sendTransactionWithDelegation({
  to: tokenAddress,
  value: 0n,
  data: calldata,
  permissionsContext,
  delegationManager,
})
```

### Bundler Client Actions

#### sendUserOperationWithDelegation()

Sends user operation to redeem delegated permissions (Smart Account only).

**Requirements:**

- Bundler Client must be extended with `erc7710BundlerActions()`

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `publicClient` | `PublicClient` | Yes | For reading chain state |
| `account` | `SmartAccount` | Yes | Session account |
| `calls` | `Call[]` | Yes | Calls to execute |
| `calls[].permissionsContext` | `Hex` | Yes | From permission response |
| `calls[].delegationManager` | `Address` | Yes | From permission response |

**Example:**

```typescript
const userOpHash = await bundlerClient.sendUserOperationWithDelegation({
  publicClient,
  account: sessionAccount,
  calls: [
    {
      to: tokenAddress,
      data: calldata,
      permissionsContext,
      delegationManager,
    },
  ],
  maxFeePerGas: 1n,
  maxPriorityFeePerGas: 1n,
})
```

## Configuration

### Extending Clients

**Wallet Client for Requesting Permissions:**

```typescript
import { erc7715ProviderActions } from '@metamask/smart-accounts-kit/actions'

const walletClient = createWalletClient({
  transport: custom(window.ethereum),
}).extend(erc7715ProviderActions())
```

**Wallet Client for EOA Redemption:**

```typescript
import { erc7710WalletActions } from '@metamask/smart-accounts-kit/actions'

const walletClient = createWalletClient({
  account: sessionAccount,
  transport: http(),
  chain,
}).extend(erc7710WalletActions())
```

**Bundler Client for Smart Account Redemption:**

```typescript
import { erc7710BundlerActions } from '@metamask/smart-accounts-kit/actions'

const bundlerClient = createBundlerClient({
  client: publicClient,
  transport: http(bundlerUrl),
  paymaster: true,
}).extend(erc7710BundlerActions())
```

## Best Practices

### Permission Design

1. **Appropriate Time Limits** - Set reasonable expiry times
2. **Justification Messages** - Clear descriptions help users understand
3. **Allow Adjustment** - Set `isAdjustmentAllowed: true` for better UX
4. **Periodic over Allowance** - Use periodic for recurring operations
5. **Test Amounts** - Use small amounts for testing

### Security

1. **Session Account Isolation** - Keep session accounts separate from user accounts
2. **No Token Storage** - Session accounts should not hold tokens
3. **Expiry Management** - Monitor and refresh expiring permissions
4. **Permission Validation** - Verify granted permissions match request
5. **Error Handling** - Handle permission denial gracefully

### Implementation

1. **Check Smart Account Status** - Verify or upgrade user before requesting
2. **Permission Caching** - Store granted permissions for reuse
3. **Batch Operations** - Group multiple calls when possible
4. **Gas Management** - Use paymasters for better UX
5. **Fallback Handling** - Provide manual transaction fallback

## Troubleshooting

| Issue                    | Solution                                                                |
| ------------------------ | ----------------------------------------------------------------------- |
| MetaMask not showing UI  | Verify Flask 13.5.0+ installed                                          |
| Permission request fails | Check user upgraded to smart account                                    |
| Redemption fails         | Verify permissionsContext and delegationManager extracted correctly     |
| Gas estimation fails     | Ensure paymaster configured or account has funds                        |
| Invalid permission type  | Use supported types (erc20-token-periodic, erc20-token-streaming, native-token-periodic, native-token-streaming) |
| Expired permission       | Request new permission with updated expiry                              |
| User denied permission   | Provide fallback UI for manual approval                                 |

## Integration Examples

### DeFi Dapp Integration

**Scenario:** Dapp wants to swap user tokens daily

```typescript
// 1. Setup
const walletClient = createWalletClient({
  transport: custom(window.ethereum),
}).extend(erc7715ProviderActions())

// 2. Request daily swap permission
const grantedPermissions = await walletClient.requestExecutionPermissions([{
  chainId: chain.id,
  expiry: now + 30 * 86400, // 30 days
  signer: { type: "account", data: { address: sessionAccount.address } },
  permission: {
    type: "erc20-token-periodic",
    data: {
      tokenAddress: USDC_ADDRESS,
      periodAmount: parseUnits("100", 6),
      periodDuration: 86400,
      justification: "Daily automated token swaps",
    },
  },
  isAdjustmentAllowed: true,
}])

// 3. Daily automated redemption (backend/schedule)
const userOpHash = await bundlerClient.sendUserOperationWithDelegation({
  publicClient,
  account: sessionAccount,
  calls: [{
    to: DEX_ROUTER,
    data: encodeSwapData(...),
    permissionsContext: grantedPermissions[0].context,
    delegationManager: grantedPermissions[0].signerMeta.delegationManager,
  }],
})
```

### Gaming Dapp Integration

**Scenario:** Game needs to make micro-transactions for user

```typescript
// Request small periodic native token allowance
const grantedPermissions = await walletClient.requestExecutionPermissions([
  {
    chainId: chain.id,
    expiry: now + 7 * 86400, // 1 week
    signer: { type: 'account', data: { address: sessionAccount.address } },
    permission: {
      type: 'native-token-periodic',
      data: {
        periodAmount: parseEther('0.001'), // Small amount
        periodDuration: 3600, // Hourly
        justification: 'In-game purchases and fees',
      },
    },
    isAdjustmentAllowed: true,
  },
])
```

## Resources

- **ERC-7715 Spec:** https://eips.ethereum.org/EIPS/eip-7715
- **ERC-7710 Spec:** https://eips.ethereum.org/EIPS/eip-7710
- **MetaMask Flask:** Required for Advanced Permissions
- **Smart Accounts Kit:** `@metamask/smart-accounts-kit`

## Related Concepts

- **Smart Accounts** - User must be upgraded to smart account
- **Delegations** - Underlying mechanism (ERC-7710)
- **Caveat Enforcers** - Enforce permission constraints

### references/delegations.md

# Delegations Reference

## Overview

Delegation is the ability for a MetaMask smart account to grant permission to another smart account or EOA to perform specific executions on its behalf. The account granting permission is the **delegator**, the account receiving permission is the **delegate**.

The toolkit follows **ERC-7710** for smart contract delegation and uses **caveat enforcers** to apply rules and restrictions.

## Delegation Framework Components

### Core Components

| Component              | Description                                                          |
| ---------------------- | -------------------------------------------------------------------- |
| **Delegator Core**     | Logic for ERC-4337 compliant delegator accounts                      |
| **Delegation Manager** | Validates delegations and triggers executions on behalf of delegator |
| **Caveat Enforcers**   | Smart contracts enforcing rules and restrictions on delegations      |

### Delegation Manager Process

When redeeming delegations, the Delegation Manager performs these steps:

1. Validates input data (delegations, modes, executions lengths match)
2. Decodes and validates delegation (caller is delegate, no empty signatures)
3. Verifies delegation signatures (ECDSA for EOAs, `isValidSignature` for contracts)
4. Validates delegation chain authority, ensures not disabled
5. Executes `beforeHook` for each caveat
6. Calls `executeFromExecutor` to perform execution
7. Executes `afterHook` for each caveat
8. Emits `RedeemedDelegation` events

## Delegation Types

### Root Delegation

- Delegator delegates their own authority
- First delegation in any chain
- Use `createDelegation()` to create

**Example:**

```typescript
const delegation = createDelegation({
  to: delegateAddress,
  from: delegatorAddress,
  environment,
  scope: {
    type: 'erc20TransferAmount',
    tokenAddress,
    maxAmount: parseUnits('100', 6),
  },
})
```

### Open Root Delegation

- Root delegation without specified delegate
- Any account can redeem
- Use `createOpenDelegation()` to create
- **Warning:** Use carefully to prevent misuse

### Redelegation

- Delegate re-grants permissions they received
- Creates chain of delegations across trusted parties
- Use `createDelegation()` with `parentDelegation` parameter

**Example:**

```typescript
// Alice delegates to Bob
const aliceToBob = createDelegation({
  to: bobAddress,
  from: aliceAddress,
  environment,
  scope: { type: 'erc20TransferAmount', tokenAddress, maxAmount: parseUnits('100', 6) },
})

// Bob redelegates to Carol (limited to 50 USDC)
const bobToCarol = createDelegation({
  to: carolAddress,
  from: bobAddress, // Bob is delegator in this delegation
  environment,
  scope: { type: 'erc20TransferAmount', tokenAddress, maxAmount: parseUnits('50', 6) },
  parentDelegation: aliceToBob, // References Alice's delegation to Bob
})
```

### Open Redelegation

- Redelegation without specified delegate
- Any account can redeem
- Use `createOpenDelegation()` with `parentDelegation`
- **Warning:** Use carefully

## Delegation Scopes

Scopes define the initial authority of a delegation.

### Spending Limit Scopes

#### ERC-20 Periodic Transfer

Ensures per-period limit for ERC-20 transfers. Allowance resets each period.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'erc20PeriodTransfer',
    tokenAddress: '0xb4aE654Aca577781Ca1c5DE8FbE60c2F423f37da',
    periodAmount: parseUnits('10', 6), // 10 tokens per period
    periodDuration: 86400, // 1 day
    startDate: Math.floor(Date.now() / 1000),
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### ERC-20 Streaming

Linear streaming transfer limit. Blocked until start time, then releases initial amount and accrues linearly.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'erc20Streaming',
    tokenAddress,
    initialAmount: parseUnits('1', 6),
    maxAmount: parseUnits('10', 6),
    amountPerSecond: parseUnits('0.1', 6),
    startTime: Math.floor(Date.now() / 1000),
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### ERC-20 Transfer Amount

Simple fixed transfer limit.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'erc20TransferAmount',
    tokenAddress: '0xc11F3a8E5C7D16b75c9E2F60d26f5321C6Af5E92',
    maxAmount: parseUnits('1', 6),
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### ERC-721 Transfer

Limits delegation to ERC-721 (NFT) transfers only.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'erc721Transfer',
    tokenAddress: '0x3fF528De37cd95b67845C1c55303e7685c72F319',
    tokenId: 1n,
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### Native Token Periodic Transfer

Per-period limit for native token (ETH) transfers.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'nativeTokenPeriodTransfer',
    periodAmount: parseEther('0.01'),
    periodDuration: 86400,
    startDate: Math.floor(Date.now() / 1000),
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### Native Token Streaming

Linear streaming limit for native tokens.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'nativeTokenStreaming',
    initialAmount: parseEther('0.01'),
    maxAmount: parseEther('0.1'),
    amountPerSecond: parseEther('0.0001'),
    startTime: Math.floor(Date.now() / 1000),
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### Native Token Transfer Amount

Fixed limit for native token transfers.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'nativeTokenTransferAmount',
    maxAmount: parseEther('0.001'),
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

### Function Call Scopes

#### Function Call

Defines specific methods, addresses, and calldata allowed.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `targets` | `Address[]` | Yes | Allowed addresses |
| `selectors` | `MethodSelector[]` | Yes | Allowed method selectors (4-byte hex, ABI signature, or ABI function object) |
| `allowedCalldata` | `AllowedCalldataBuilderConfig[]` | No | Allowed calldata portions |
| `exactCalldata` | `ExactCalldataBuilderConfig` | No | Exact calldata required |
| `valueLte` | `ValueLteBuilderConfig` | No | Maximum native token value (default: 0, meaning no native token transfer) |

**⚠️ Breaking Change in v0.3.0:** Function call scope defaults to NO native token transfer. Use `valueLte` to allow.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'functionCall',
    targets: ['0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238'], // USDC
    selectors: ['approve(address,uint256)'],
    valueLte: { maxValue: parseEther('0.1') }, // Allow up to 0.1 ETH
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

#### Ownership Transfer

Restricts to ownership transfer calls only.

```typescript
const delegation = createDelegation({
  scope: {
    type: 'ownershipTransfer',
    contractAddress: '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
  },
  from: delegatorAddress,
  to: delegateAddress,
  environment,
})
```

## Caveat Enforcers

Caveat enforcers are Solidity contracts implementing the `ICaveatEnforcer` interface with four hooks:

### Hook Functions

```solidity
interface ICaveatEnforcer {
  function beforeAllHook(bytes calldata _terms, bytes calldata _args, ModeCode _mode, bytes calldata _executionCalldata, bytes32 _delegationHash, address _delegator, address _redeemer) external;
  function beforeHook(bytes calldata _terms, bytes calldata _args, ModeCode _mode, bytes calldata _executionCalldata, bytes32 _delegationHash, address _delegator, address _redeemer) external;
  function afterHook(bytes calldata _terms, bytes calldata _args, ModeCode _mode, bytes calldata _executionCalldata, bytes32 _delegationHash, address _delegator, address _redeemer) external;
  function afterAllHook(bytes calldata _terms, bytes calldata _args, ModeCode _mode, bytes calldata _executionCalldata, bytes32 _delegationHash, address _delegator, address _redeemer) external;
}
```

**⚠️ IMPORTANT:** Without caveats, delegations have infinite authority. Always use caveat enforcers.

### Available Caveat Types

#### Target & Method Restrictions

**allowedTargets** - Limit callable addresses

```typescript
const caveats = [
  {
    type: 'allowedTargets',
    targets: ['0xc11F3a8E5C7D16b75c9E2F60d26f5321C6Af5E92'],
  },
]
```

**allowedMethods** - Limit callable methods

```typescript
const caveats = [
  {
    type: 'allowedMethods',
    selectors: ['0xa9059cbb', 'transfer(address,uint256)'],
  },
]
```

**allowedCalldata** - Validate specific calldata

```typescript
const value = encodeAbiParameters([{ type: 'string' }, { type: 'uint256' }], ['Hello', 12345n])

const caveats = [
  {
    type: 'allowedCalldata',
    startIndex: 4,
    value,
  },
]
```

**exactCalldata** - Exact calldata match

```typescript
const caveats = [
  {
    type: 'exactCalldata',
    calldata: '0x1234567890abcdef',
  },
]
```

**exactCalldataBatch** - Batch exact calldata

```typescript
const caveats = [
  {
    type: 'exactCalldataBatch',
    executions: [{ target, value, callData }],
  },
]
```

**exactExecution** - Exact execution match

```typescript
const caveats = [
  {
    type: 'exactExecution',
    target: '0xb4aE654Aca577781Ca1c5DE8FbE60c2F423f37da',
    value: parseEther('1'),
    callData: '0x',
  },
]
```

**exactExecutionBatch** - Batch exact execution

```typescript
const caveats = [
  {
    type: 'exactExecutionBatch',
    executions: [
      { target, value: parseEther('1'), callData: '0x' },
      { target, value: 0n, callData: '0x' },
    ],
  },
]
```

#### Value & Token Restrictions

**valueLte** - Limit native token value

```typescript
const caveats = [
  {
    type: 'valueLte',
    maxValue: parseEther('0.01'),
  },
]
```

**erc20TransferAmount** - Limit ERC-20 amount

```typescript
const caveats = [
  {
    type: 'erc20TransferAmount',
    tokenAddress,
    maxAmount: parseUnits('10', 6),
  },
]
```

**erc20BalanceChange** - Validate ERC-20 balance change

```typescript
const caveats = [
  {
    type: 'erc20BalanceChange',
    tokenAddress,
    recipient: '0x3fF528De37cd95b67845C1c55303e7685c72F319',
    balance: 1000000n,
    changeType: BalanceChangeType.Increase,
  },
]
```

**erc721Transfer** - Restrict ERC-721 transfers

```typescript
const caveats = [
  {
    type: 'erc721Transfer',
    tokenAddress,
    tokenId: 1n,
  },
]
```

**erc721BalanceChange** - Validate ERC-721 balance change

```typescript
const caveats = [
  {
    type: 'erc721BalanceChange',
    tokenAddress,
    recipient,
    balance: 1n,
    changeType: BalanceChangeType.Increase,
  },
]
```

**erc1155BalanceChange** - Validate ERC-1155 balance change

```typescript
const caveats = [
  {
    type: 'erc1155BalanceChange',
    tokenAddress,
    recipient,
    tokenId: 1n,
    balance: 1000000n,
    changeType: BalanceChangeType.Increase,
  },
]
```

#### Time & Frequency Restrictions

**timestamp** - Valid time range

```typescript
const caveats = [
  {
    type: 'timestamp',
    afterThreshold: currentTime + 3600, // 1 hour from now
    beforeThreshold: currentTime + 86400, // 1 day later
  },
]
```

**blockNumber** - Valid block range

```typescript
const caveats = [
  {
    type: 'blockNumber',
    afterThreshold: 19426587n,
    beforeThreshold: 0n, // No upper limit
  },
]
```

**limitedCalls** - Limit redemption count

```typescript
const caveats = [
  {
    type: 'limitedCalls',
    limit: 1, // One-time use
  },
]
```

**erc20PeriodTransfer** - Per-period ERC-20 limits

```typescript
const caveats = [
  {
    type: 'erc20PeriodTransfer',
    tokenAddress,
    periodAmount: parseUnits('1', 18),
    periodDuration: 86400,
    startDate: Math.floor(Date.now() / 1000),
  },
]
```

**erc20Streaming** - Linear streaming ERC-20

```typescript
const caveats = [
  {
    type: 'erc20Streaming',
    tokenAddress,
    initialAmount: parseUnits('1', 18),
    maxAmount: parseUnits('10', 18),
    amountPerSecond: parseUnits('0.00001', 18),
    startTime: Math.floor(Date.now() / 1000),
  },
]
```

**nativeTokenPeriodTransfer** - Per-period native limits

```typescript
const caveats = [
  {
    type: 'nativeTokenPeriodTransfer',
    periodAmount: parseEther('1'),
    periodDuration: 86400,
    startDate: Math.floor(Date.now() / 1000),
  },
]
```

**nativeTokenStreaming** - Linear streaming native

```typescript
const caveats = [
  {
    type: 'nativeTokenStreaming',
    initialAmount: parseEther('0.01'),
    maxAmount: parseEther('0.5'),
    amountPerSecond: parseEther('0.00001'),
    startTime: Math.floor(Date.now() / 1000),
  },
]
```

#### Security & State Restrictions

**redeemer** - Limit redemption to specific addresses

```typescript
const caveats = [
  {
    type: 'redeemer',
    redeemers: ['0xb4aE654Aca577781Ca1c5DE8FbE60c2F423f37da'],
  },
]
```

**id** - One-time delegation with ID

```typescript
const caveats = [
  {
    type: 'id',
    id: 123456,
  },
]
```

**nonce** - Bulk revocation via nonce

```typescript
const caveats = [
  {
    type: 'nonce',
    nonce: '0x1',
  },
]
```

**deployed** - Auto-deploy contract if needed

```typescript
const caveats = [
  {
    type: 'deployed',
    contractAddress: '0xc11F3a8E5C7D16b75c9E2F60d26f5321C6Af5E92',
    salt: '0x0e3e8e2381fde0e8515ed47ec9caec8ba2bc12603bc2b36133fa3e3fa4d88587',
    bytecode: '0x...',
  },
]
```

**ownershipTransfer** - Ownership transfer only

```typescript
const caveats = [
  {
    type: 'ownershipTransfer',
    contractAddress: '0xc11F3a8E5C7D16b75c9E2F60d26f5321C6Af5E92',
  },
]
```

**nativeTokenPayment** - Require payment to redeem

```typescript
const caveats = [
  {
    type: 'nativeTokenPayment',
    recipient: '0x3fF528De37cd95b67845C1c55303e7685c72F319',
    amount: parseEther('0.001'),
  },
]
```

**nativeBalanceChange** - Validate native balance change

```typescript
const caveats = [
  {
    type: 'nativeBalanceChange',
    recipient: '0x3fF528De37cd95b67845C1c55303e7685c72F319',
    balance: parseEther('1'),
    changeType: BalanceChangeType.Increase,
  },
]
```

**argsEqualityCheck** - Validate args equality

```typescript
const caveats = [
  {
    type: 'argsEqualityCheck',
    args: '0xf2bef872456302645b7c0bb59dcd96ffe6d4a844f311ebf95e7cf439c9393de2',
  },
]
```

**multiTokenPeriod** - Multi-token period limits

```typescript
const caveats = [
  {
    type: 'multiTokenPeriod',
    tokenPeriodConfigs: [
      {
        token: '0xb4aE654Aca577781Ca1c5DE8FbE60c2F423f37da',
        periodAmount: parseUnits('1', 18),
        periodDuration: 86400,
        startDate: Math.floor(Date.now() / 1000),
      },
      {
        token: zeroAddress, // Native token
        periodAmount: parseEther('0.01'),
        periodDuration: 3600,
        startDate: Math.floor(Date.now() / 1000),
      },
    ],
  },
]
```

**specificActionERC20TransferBatch** - Specific action + ERC-20 transfer batch

```typescript
const caveats = [
  {
    type: 'specificActionERC20TransferBatch',
    tokenAddress: '0xb4aE654Aca577781Ca1c5DE8FbE60c2F423f37da',
    recipient: '0x027aeAFF3E5C33c4018FDD302c20a1B83aDCD96C',
    amount: parseUnits('1', 18),
    target: '0xb49830091403f1Aa990859832767B39c25a8006B',
    calldata: '0x1234567890abcdef',
  },
]
```

## Execution Modes (ERC-7579)

When redeeming delegations, specify execution mode:

| Mode            | Chains   | Processing  | On Revert     |
| --------------- | -------- | ----------- | ------------- |
| `SingleDefault` | One      | Sequential  | Stop (revert) |
| `SingleTry`     | One      | Sequential  | Continue      |
| `BatchDefault`  | Multiple | Interleaved | Stop (revert) |
| `BatchTry`      | Multiple | Interleaved | Continue      |

**Note:** Batch mode does not currently have compatible caveat enforcers.

## API Methods

### createDelegation()

Creates delegation with specific delegate.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `from` | `Hex` | Yes | Address granting delegation |
| `to` | `Hex` | Yes | Address receiving delegation |
| `scope` | `ScopeConfig` | Yes | Delegation scope defining authority |
| `environment` | `SmartAccountsEnvironment` | Yes | Environment for contract addresses |
| `caveats` | `Caveats` | No | Caveats refining authority |
| `parentDelegation` | `Delegation \| Hex` | No | Parent delegation for chains |
| `salt` | `Hex` | No | Salt for delegation hash |

### createOpenDelegation()

Creates open delegation redeemable by any account.

**Parameters:** Same as createDelegation except `to` is omitted.

### createCaveatBuilder()

Builds array of caveats.

```typescript
import { createCaveatBuilder } from '@metamask/smart-accounts-kit/utils'

const caveatBuilder = createCaveatBuilder(environment)
caveatBuilder.addCaveat('allowedTargets', ['0x...'])
caveatBuilder.addCaveat('timestamp', { afterThreshold: now, beforeThreshold: expiry })

const caveats = caveatBuilder.build()
```

**Config:**

```typescript
const caveatBuilder = createCaveatBuilder(environment, {
  allowInsecureUnrestrictedDelegation: true, // Allow empty caveats (not recommended)
})
```

### createExecution()

Creates ExecutionStruct instance.

```typescript
const execution = createExecution({
  target: '0xe3C818389583fDD5cAC32f548140fE26BcEaE907',
  value: parseEther('0.01'),
  callData: '0x',
})
```

### redeemDelegations()

Encodes calldata for redeeming delegations.

```typescript
import { DelegationManager } from '@metamask/smart-accounts-kit/contracts'

const redeemCalldata = DelegationManager.encode.redeemDelegations({
  delegations: [[signedDelegation]],
  modes: [ExecutionMode.SingleDefault],
  executions: [[execution]],
})
```

### signDelegation()

Signs delegation with private key.

```typescript
import { signDelegation } from '@metamask/smart-accounts-kit'

const signature = signDelegation({
  privateKey,
  delegation,
  chainId: sepolia.id,
  delegationManager: environment.DelegationManager,
})
```

### disableDelegation()

Encodes calldata to disable delegation.

```typescript
const disableData = DelegationManager.encode.disableDelegation({ delegation })
```

### encodeDelegations() / decodeDelegations()

Encode/decode delegations to/from ABI-encoded hex.

```typescript
import { encodeDelegations, decodeDelegations } from '@metamask/smart-accounts-kit/utils'

const encoded = encodeDelegations([delegation])
const decoded = decodeDelegations(encoded)
```

### getDelegationHashOffchain()

Returns delegation hash.

```typescript
import { getDelegationHashOffchain } from '@metamask/smart-accounts-kit/utils'

const hash = getDelegationHashOffchain(delegation)
```

## Delegation Lifecycle

### 1. Create Delegation

```typescript
const delegation = createDelegation({
  to: delegateAddress,
  from: delegatorSmartAccount.address,
  environment: delegatorSmartAccount.environment,
  scope: {
    type: 'erc20TransferAmount',
    tokenAddress: '0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238',
    maxAmount: parseUnits('10', 6),
  },
})
```

### 2. Sign Delegation

```typescript
const signature = await delegatorSmartAccount.signDelegation({ delegation })
const signedDelegation = { ...delegation, signature }
```

### 3. Store Delegation

Store signed delegation for later retrieval (off-chain storage, database, etc.)

### 4. Redeem Delegation

```typescript
// Create execution
const callData = encodeFunctionData({
  abi: erc20Abi,
  args: [recipient, parseUnits('1', 6)],
  functionName: 'transfer',
})

const execution = createExecution({ target: tokenAddress, callData })

// Prepare redeem calldata
const redeemCalldata = DelegationManager.encode.redeemDelegations({
  delegations: [[signedDelegation]],
  modes: [ExecutionMode.SingleDefault],
  executions: [[execution]],
})

// Redeem via smart account user operation
const userOpHash = await bundlerClient.sendUserOperation({
  account: delegateSmartAccount,
  calls: [{ to: delegateSmartAccount.address, data: redeemCalldata }],
})

// Or redeem via EOA transaction
const txHash = await delegateWalletClient.sendTransaction({
  to: environment.DelegationManager,
  data: redeemCalldata,
})
```

## Attenuating Authority with Redelegations

Caveats in delegation chains are **accumulative** - they stack:

- Each delegation inherits restrictions from parent
- New caveats can add restrictions but cannot remove existing ones
- Delegate can only redelegate with equal or lesser authority

**Example:**

1. Alice delegates 100 USDC to Bob
2. Bob redelegates 50 USDC to Carol (cannot increase to 200 USDC)
3. Bob adds time constraint: only valid for 1 week
4. Carol has: max 50 USDC AND 1 week time limit

## Best Practices

1. **Always use caveats** - Never create delegations without restrictions
2. **Combine caveats** - Use multiple for comprehensive restrictions
3. **Consider caveat order** - State-changing caveats matter (payment before balance check)
4. **Validate parameters** - Use `allowedCalldata` to enforce function parameters
5. **Time constraints** - Apply `timestamp` or `blockNumber` for time-bound permissions
6. **Limit redeemers** - Use `redeemer` to restrict who can execute
7. **Periodic limits** - Use period transfer caveats for recurring permissions
8. **Test on testnets** - Always validate flows before mainnet

## Troubleshooting

| Issue                    | Solution                                              |
| ------------------------ | ----------------------------------------------------- |
| Account not deployed     | Deploy delegator before creating delegations          |
| Invalid signature        | Check chain ID, delegation manager address, signer    |
| Caveat enforcer reverted | Verify caveat parameters match execution, check order |
| Redemption failed        | Check delegator balance, execution calldata validity  |
| Authority exceeded       | Ensure redelegation caveats are more restrictive      |

## Contract Addresses (v1.3.0)

### Core Contracts

| Contract              | Address                                      |
| --------------------- | -------------------------------------------- |
| EntryPoint            | `0x0000000071727De22E5E9d8BAf0edAc6f37da032` |
| SimpleFactory         | `0x69Aa2f9fe1572F1B640E1bbc512f5c3a734fc77c` |
| DelegationManager     | `0xdb9B1e94B5b69Df7e401DDbedE43491141047dB3` |
| MultiSigDeleGatorImpl | `0x56a9EdB16a0105eb5a4C54f4C062e2868844f3A7` |
| HybridDeleGatorImpl   | `0x48dBe696A4D990079e039489bA2053B36E8FFEC4` |

### Caveat Enforcer Addresses

See [v0.3.0 changelog](https://docs.metamask.io/smart-accounts-kit/changelog/0.3.0/) for full list of enforcer contract addresses.

## Related Concepts

- **Smart Accounts** - Accounts that create delegations (see Smart Accounts Reference)
- **Advanced Permissions** - ERC-7715 permissions via MetaMask (see Advanced Permissions Reference)
- **Custom Enforcers** - Build custom caveat enforcers by implementing ICaveatEnforcer

### references/smart-accounts.md

# Smart Accounts Reference

## Overview

MetaMask Smart Accounts are ERC-4337 compliant smart contract accounts supporting programmable behavior, multi-signature approvals, automated transaction batching, and custom security policies. Unlike traditional wallets, they use smart contracts to govern account logic.

## Account Abstraction (ERC-4337)

### Core Concepts

| Concept                  | Description                                                                                            |
| ------------------------ | ------------------------------------------------------------------------------------------------------ |
| **User Operation**       | Package of instructions signed by user, specifying executions for the smart account                    |
| **Bundler**              | Service that collects user operations, packages them into a single transaction, and submits to network |
| **Entry Point Contract** | Validates and processes bundled user operations                                                        |
| **Paymasters**           | Entities that handle gas fee payments on behalf of users                                               |

### Smart Account Flow

1. **Account Setup** - Deploy smart contract with ownership/security settings
2. **User Operation Creation** - Create and sign operation with necessary details
3. **Bundlers and Mempool** - Submit to special mempool where bundlers package operations
4. **Validation and Execution** - Entry point contract validates and executes operations

## Implementation Types

### 1. Hybrid Smart Account

**Reference:** `Implementation.Hybrid`

Flexible implementation supporting both EOA owner and any number of passkey (WebAuthn/P256) signers.

**Deploy Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `owner` | `Hex` | Owner's account address (can be zero address) |
| `p256KeyIds` | `Hex[]` | Array of key identifiers for passkey signers |
| `p256XValues` | `bigint[]` | Array of public key x-values for passkey signers |
| `p256YValues` | `bigint[]` | Array of public key y-values for passkey signers |

**Signers Supported:**

- Viem Account (private key)
- Viem Wallet Client
- WebAuthnAccount (passkey) - requires Ox SDK

**Example - Account Signer:**

```typescript
import { Implementation, toMetaMaskSmartAccount } from '@metamask/smart-accounts-kit'
import { privateKeyToAccount } from 'viem/accounts'

const account = privateKeyToAccount('0x...')

const smartAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.Hybrid,
  deployParams: [account.address, [], [], []],
  deploySalt: '0x',
  signer: { account },
})
```

**Example - Wallet Client Signer:**

```typescript
const addresses = await walletClient.getAddresses()
const owner = addresses[0]

const smartAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.Hybrid,
  deployParams: [owner, [], [], []],
  deploySalt: '0x',
  signer: { walletClient },
})
```

**Example - Passkey Signer:**

```typescript
import { toWebAuthnAccount } from 'viem/account-abstraction'
import { Address, PublicKey } from 'ox'
import { toHex } from 'viem'

// After creating WebAuthn credential
const credential = await createWebAuthnCredential({ name: 'MetaMask smart account' })
const webAuthnAccount = toWebAuthnAccount({ credential })

// Deserialize compressed public key
const publicKey = PublicKey.fromHex(credential.publicKey)
const owner = Address.fromPublicKey(publicKey)

const smartAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.Hybrid,
  deployParams: [owner, [toHex(credential.id)], [publicKey.x], [publicKey.y]],
  deploySalt: '0x',
  signer: { webAuthnAccount, keyId: toHex(credential.id) },
})
```

### 2. Multisig Smart Account

**Reference:** `Implementation.MultiSig`

Supports multiple signers with configurable threshold. Valid signature requires signatures from at least threshold signers.

**Deploy Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `signers` | `Hex[]` | Array of EOA signer addresses |
| `threshold` | `bigint` | Number of signers required for valid signature |

**Signers Supported:**

- Multiple Viem Accounts
- Multiple Viem Wallet Clients
- Combination of both

**Example:**

```typescript
const owners = [account1.address, account2.address]
const signer = [{ account: account1 }, { walletClient: walletClient2 }]
const threshold = 2n

const smartAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.MultiSig,
  deployParams: [owners, threshold],
  deploySalt: '0x',
  signer,
})
```

**Note:** Number of signers in signatories must be at least equal to threshold.

### 3. Stateless 7702 Smart Account

**Reference:** `Implementation.Stateless7702`

EOA upgraded to support smart account functionality via EIP-7702. Enables EOAs to perform smart account operations including delegations.

**Note:** Does not handle upgrade process - requires EIP-7702 upgrade first.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `address` | `Address` | Yes | Address of the upgraded EOA |

**Signers Supported:**

- Viem Account
- Viem Wallet Client

**Example - Account Signer:**

```typescript
const smartAccount = await toMetaMaskSmartAccount({
  client: publicClient,
  implementation: Implementation.Stateless7702,
  address: account.address, // Address of upgraded EOA
  signer: { account },
})
```

## API Methods

### toMetaMaskSmartAccount()

Creates a MetaMaskSmartAccount instance.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `client` | `Client` | Yes | Viem Client to retrieve smart account data |
| `implementation` | `TImplementation` | Yes | Implementation type (Hybrid, MultiSig, Stateless7702) |
| `signer` | `SignerConfigByImplementation<TImplementation>` | Yes | Signers (Account, WalletClient, or WebAuthnAccount) |
| `environment` | `SmartAccountsEnvironment` | No | Environment to resolve smart contracts |
| `deployParams` | `DeployParams<TImplementation>` | Required if `address` not provided | Parameters for deployment |
| `deploySalt` | `Hex` | Required if `address` not provided | Salt for deployment |
| `address` | `Address` | Required for Stateless7702 or if deployParams/deploySalt not provided | Existing smart account address |

### aggregateSignature()

Aggregates multiple partial signatures into single combined multisig signature.

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| `signatures` | `PartialSignature[]` | Collection of partial signatures to merge |

**Example:**

```typescript
import { aggregateSignature } from '@metamask/smart-accounts-kit'

const aggregatedSignature = aggregateSignature({
  signatures: [
    { signer: aliceAccount.address, signature: aliceSignature, type: 'ECDSA' },
    { signer: bobAccount.address, signature: bobSignature, type: 'ECDSA' },
  ],
})
```

### encodeCalls()

Encodes calls for execution by smart account.

- Single call directly to smart account → returns call data directly
- Multiple calls or calls to other addresses → creates executions for `execute` function
- Execution mode: `SingleDefault` for single call, `BatchDefault` for multiple

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| `calls` | `Call[]` | List of calls to encode |

### getFactoryArgs()

Returns factory address and factory data for deploying smart account.

```typescript
const { factory, factoryData } = await smartAccount.getFactoryArgs()
```

### getNonce()

Returns nonce for smart account.

```typescript
const nonce = await smartAccount.getNonce()
```

### signDelegation()

Signs delegation and returns signature.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `delegation` | `Omit<Delegation, "signature">` | Yes | Unsigned delegation object |
| `chainId` | `number` | No | Chain ID where Delegation Manager is deployed |

**Example:**

```typescript
const signature = await smartAccount.signDelegation({ delegation })
```

### signMessage()

Generates EIP-191 signature using smart account signer.

**Parameters:** See Viem signMessage parameters

**Example:**

```typescript
const signature = await smartAccount.signMessage({ message: 'hello world' })
```

### signTypedData()

Generates EIP-712 signature using smart account signer.

**Parameters:** See Viem signTypedData parameters

**Example:**

```typescript
const signature = await smartAccount.signTypedData({
  domain,
  types,
  primaryType: "Mail",
  message: { ... },
})
```

### signUserOperation()

Signs user operation with smart account signer.

**Parameters:** See Viem signUserOperation parameters

**Example:**

```typescript
const userOpSignature = await smartAccount.signUserOperation({
  callData: '0xdeadbeef',
  callGasLimit: 141653n,
  maxFeePerGas: 15000000000n,
  maxPriorityFeePerGas: 2000000000n,
  nonce: 0n,
  preVerificationGas: 53438n,
  sender: '0xE911628bF8428C23f179a07b081325cAe376DE1f',
  verificationGasLimit: 259350n,
  signature: '0x',
})
```

## Configuration

### Bundler & Paymaster Setup

```typescript
import { createBundlerClient, createPaymasterClient } from 'viem/account-abstraction'
import { http } from 'viem'

const paymasterClient = createPaymasterClient({
  transport: http('https://your-paymaster-url.com'),
})

const bundlerClient = createBundlerClient({
  transport: http('https://your-bundler-url.com'),
  paymaster: paymasterClient,
  chain,
})
```

**Note:** Paymaster is optional, but without it, smart contract account must have funds to pay gas.

### Environment

**SmartAccountsEnvironment** defines contract addresses for interacting with Delegation Framework.

**Auto-resolve from smart account:**

```typescript
const environment: SmartAccountsEnvironment = smartAccount.environment
```

**Manual resolve:**

```typescript
import { getSmartAccountsEnvironment } from '@metamask/smart-accounts-kit'
const environment = getSmartAccountsEnvironment(chain.id)
```

**Deploy custom environment:**

```typescript
import { deploySmartAccountsEnvironment } from '@metamask/smart-accounts-kit/utils'

const environment = await deploySmartAccountsEnvironment(walletClient, publicClient, chain)
```

**Override deployed environment:**

```typescript
import { overrideDeployedEnvironment } from '@metamask/smart-accounts-kit/utils'

overrideDeployedEnvironment(chain.id, '1.3.0', environment)
```

## Deployment

**Deploy Smart Account:**

```typescript
const userOpHash = await bundlerClient.sendUserOperation({
  account: smartAccount,
  calls: [{ to: smartAccount.address, value: 0n, data: '0x' }],
})
```

**Important:** Account must be deployed before creating delegations.

## Signer Guides

### EOA Wallets

- Use `privateKeyToAccount` from viem/accounts
- Or use Wallet Client with custom transport

### Passkeys (WebAuthn)

- Install Ox SDK
- Use `createWebAuthnCredential` and `toWebAuthnAccount`
- Convert public key to address using Ox utilities

### Embedded Wallets (Privy, Dynamic)

- Follow wallet provider documentation
- Use exported accounts with smart account kit

## Best Practices

1. **Always deploy before delegating** - Undeployed accounts cannot redeem delegations
2. **Choose appropriate implementation** - Hybrid for flexibility, Multisig for security, 7702 for EOA upgrades
3. **Secure signers** - Protect private keys and passkey credentials
4. **Test on testnets** - Validate flows before mainnet deployment
5. **Monitor nonce** - Track account state for operation ordering
6. **Gas management** - Use paymasters or ensure account has sufficient funds

## Troubleshooting

| Issue                | Solution                                                       |
| -------------------- | -------------------------------------------------------------- |
| Account not deployed | Deploy via `sendUserOperation` before creating delegations     |
| Invalid signature    | Check chain ID, delegation manager address, signer permissions |
| Threshold not met    | Ensure enough signers provided for multisig                    |
| Passkey not working  | Verify Ox SDK installed, credential properly created           |
| 7702 not functioning | Confirm EOA upgraded via EIP-7702 first                        |

## Related Concepts

- **Delegator Accounts** - Smart accounts that create delegations (see Delegations Reference)
- **Advanced Permissions** - ERC-7715 permissions via MetaMask extension (see Advanced Permissions Reference)
- **Caveat Enforcers** - Smart contracts enforcing delegation rules (see Caveats Reference in Delegations)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ayushbherwani1998",
  "slug": "metamask-smart-accounts-kit",
  "displayName": "MetaMask Smart Accounts KIt",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770283430511,
    "commit": "https://github.com/openclaw/skills/commit/9c734c79ae5afcbef3206ab9d87665314dbba8b9"
  },
  "history": []
}
```

