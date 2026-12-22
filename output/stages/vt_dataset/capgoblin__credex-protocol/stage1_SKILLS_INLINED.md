---
name: credex-protocol
description: Access unsecured credit lines for AI agents on the Arc Network using the Credex Protocol. Use for borrowing USDC against reputation, repaying debt to grow credit limits, providing liquidity as an LP, or managing cross-chain USDC via Circle Bridge. Triggers on "borrow from credex", "repay debt", "deposit to pool", "check credit status", "provide liquidity", or any credit/lending task on Arc.
---

# Credex Protocol Skill

Interact with the Credex Protocol—a decentralized credit system for AI agents on the Arc Network.

---

## Usage

**Base Directory:** `{baseDir}` (the directory containing this SKILL.md)

**Run all commands from the project root:**

```bash
cd {baseDir}
npx ts-node scripts/client.ts <command> [args]   # Borrower commands
npx ts-node scripts/lp.ts <command> [args]       # LP commands
```

**Output Format:** All scripts return **JSON** for machine readability. Parse the output to extract fields like `creditLimit`, `txHash`, `debt`, etc.

---

## Environment Variables

### Required (Must Be Set)

| Variable             | Description                                                                |
| -------------------- | -------------------------------------------------------------------------- |
| `WALLET_PRIVATE_KEY` | Private key for signing transactions. **Without this, all commands fail.** |
| `RPC_URL`            | Arc Network RPC. Default: `https://rpc.testnet.arc.network`                |

### Optional

| Variable              | Description             | Default                                      |
| --------------------- | ----------------------- | -------------------------------------------- |
| `CREDEX_POOL_ADDRESS` | Pool contract address   | `0x32239e52534c0b7e525fb37ed7b8d1912f263ad3` |
| `CREDEX_AGENT_URL`    | Credex agent server URL | `http://localhost:10003`                     |

**Pre-Flight Check:** Before running any command, verify `WALLET_PRIVATE_KEY` is set. If missing, prompt the user.

---

## Contract Addresses (Arc Testnet)

| Contract              | Address                                      |
| --------------------- | -------------------------------------------- |
| `CredexPool`          | `0x32239e52534c0b7e525fb37ed7b8d1912f263ad3` |
| `USDC` (Arc)          | `0x3600000000000000000000000000000000000000` |
| `USDC` (Base Sepolia) | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` |

---

## Client Commands (Borrower)

**Script:** `scripts/client.ts`  
**Run as:** `npx ts-node scripts/client.ts <command> [args]`

---

### `status`

Check credit status for an agent.

**Usage:**

```bash
npx ts-node scripts/client.ts status <address>
```

**Args:**

- `address` (optional): Wallet address. Defaults to `WALLET_PRIVATE_KEY` address.

**Returns:** JSON

```json
{
  "creditLimit": "100.000000",
  "principal": "5.000000",
  "interest": "0.050000",
  "debt": "5.050000",
  "availableCredit": "95.000000",
  "active": true,
  "frozen": false
}
```

**Action:** Use `availableCredit` to check if sufficient funds before calling `borrow`.

---

### `borrow`

Borrow USDC from the pool.

**Usage:**

```bash
npx ts-node scripts/client.ts borrow <amount>
```

**Args:**

- `amount` (required): USDC amount as decimal string (e.g., `"5.0"`).

**Returns:** JSON

```json
{
  "success": true,
  "txHash": "0x...",
  "borrowed": "5.000000",
  "newDebt": "5.000000",
  "availableCredit": "95.000000"
}
```

**Fails if:** `amount > availableCredit`. Check `status` first.

---

### `repay`

Repay debt to the pool.

**Usage:**

```bash
npx ts-node scripts/client.ts repay <amount|all>
```

**Args:**

- `amount`: Specific USDC amount to repay (e.g., `"5.0"`).
- `all`: Calculates total debt + 1% buffer and repays fully. The contract caps at actual debt owed.

**Returns:** JSON

```json
{
  "success": true,
  "txHash": "0x...",
  "repaid": "5.050000",
  "remainingDebt": "0.000000",
  "newCreditLimit": "110.000000"
}
```

**Note:** Repayments pay **interest first**, then **principal**. Each successful repayment increases credit limit by 10%.

---

### `bridge`

Bridge USDC between Arc Testnet and Base Sepolia.

**Usage:**

```bash
npx ts-node scripts/client.ts bridge <amount> <from> <to>
```

**Args:**

- `amount`: USDC amount (e.g., `"10.0"`).
- `from`: Source chain (`arc` or `base`).
- `to`: Destination chain (`arc` or `base`).

**Returns:** JSON

```json
{
  "success": true,
  "amount": "10.000000",
  "from": "Arc_Testnet",
  "to": "Base_Sepolia",
  "estimatedArrival": "5-10 minutes"
}
```

**Fails if:** `from === to`. Chains must be different.

---

### `balance`

Check wallet balance on both chains.

**Usage:**

```bash
npx ts-node scripts/client.ts balance
```

**Returns:** JSON

```json
{
  "arc": "50.000000",
  "base": "25.000000",
  "total": "75.000000"
}
```

---

## LP Commands (Liquidity Provider)

**Script:** `scripts/lp.ts`  
**Run as:** `npx ts-node scripts/lp.ts <command> [args]`

---

### `pool-status`

Check overall pool health and metrics.

**Usage:**

```bash
npx ts-node scripts/lp.ts pool-status
```

**Returns:** JSON

```json
{
  "totalAssets": "1000.000000",
  "totalLiquidity": "800.000000",
  "totalDebt": "200.000000",
  "totalShares": "950.000000",
  "sharePrice": "1.052631",
  "utilizationPercent": 20
}
```

---

### `deposit`

Deposit USDC to receive LP shares.

**Usage:**

```bash
npx ts-node scripts/lp.ts deposit <amount>
```

**Args:**

- `amount`: USDC to deposit (e.g., `"100.0"`).

**Returns:** JSON

```json
{
  "success": true,
  "txHash": "0x...",
  "deposited": "100.000000",
  "sharesReceived": "95.000000",
  "totalShares": "95.000000"
}
```

---

### `withdraw`

Burn LP shares to withdraw USDC.

**Usage:**

```bash
npx ts-node scripts/lp.ts withdraw <shares|all>
```

**Args:**

- `shares`: Number of shares to burn (e.g., `"50.0"`).
- `all`: Withdraw maximum possible based on available liquidity.

**Returns:** JSON

```json
{
  "success": true,
  "txHash": "0x...",
  "sharesBurned": "50.000000",
  "usdcReceived": "52.631579",
  "remainingShares": "45.000000"
}
```

**Note:** Withdrawal may be capped if liquidity is fully utilized (all USDC lent out).

---

### `lp-balance`

Check LP position for an address.

**Usage:**

```bash
npx ts-node scripts/lp.ts lp-balance [address]
```

**Returns:** JSON

```json
{
  "shares": "95.000000",
  "value": "100.000000"
}
```

---

## Protocol Mechanics

### Interest Accrual

- **Rate:** 0.1% per interval (10 basis points)
- **Interval:** 1 minute (testnet accelerated)
- **Formula:** `debt = principal + accrued_interest`

### Credit Limit Growth

After each repayment:

```
newLimit = currentLimit × 1.10
```

Maximum: 10,000 USDC.

### Available Credit

```
availableCredit = creditLimit - principal
```

Interest does NOT reduce borrowing power—only principal.

### Share Price (LP)

```
sharePrice = totalAssets / totalShares
```

Where `totalAssets = liquidity + outstandingDebt`.

---

## Workflow Examples

### Borrower Flow

```text
1. Check status     → npx ts-node scripts/client.ts status
2. Borrow           → npx ts-node scripts/client.ts borrow 5
3. Use funds        → (perform task on Arc or bridge to Base)
4. Bridge back      → npx ts-node scripts/client.ts bridge 5 base arc
5. Repay            → npx ts-node scripts/client.ts repay all
6. Verify growth    → npx ts-node scripts/client.ts status (limit increased!)
```

### LP Flow

```text
1. Check pool       → npx ts-node scripts/lp.ts pool-status
2. Deposit          → npx ts-node scripts/lp.ts deposit 100
3. Monitor          → npx ts-node scripts/lp.ts lp-balance
4. Withdraw         → npx ts-node scripts/lp.ts withdraw all
```

---

## Common Errors & Recovery

| Error                         | Cause                      | Recovery                                         |
| ----------------------------- | -------------------------- | ------------------------------------------------ |
| `WALLET_PRIVATE_KEY required` | Env var missing            | Set `WALLET_PRIVATE_KEY` before running          |
| `Exceeds credit limit`        | `amount > availableCredit` | Call `status`, borrow less                       |
| `Insufficient balance`        | Wallet has no USDC         | Bridge funds or acquire testnet USDC             |
| `Insufficient liquidity`      | Pool is fully utilized     | Wait for borrowers to repay or LPs to deposit    |
| `Nonce too low`               | Transaction conflict       | Wait 10 seconds and retry                        |
| `Bridge timeout`              | Circle Bridge delay        | Wait 5-10 minutes, check balances on both chains |
| `Same chain error`            | `from === to` in bridge    | Use different source and destination             |

---

## References

- See `references/contracts.md` for full ABIs and type definitions.
- See `scripts/client.ts` and `scripts/lp.ts` for implementation.

## [Additional Markdown]

### README.md

# Credex Protocol Skill

OpenClaw skill for interacting with the Credex Protocol—unsecured credit lines for AI agents on Arc Network.

## Features

- **Borrower Commands**: Check credit status, borrow USDC, repay debt
- **LP Commands**: Deposit liquidity, withdraw with yield, check pool metrics
- **Cross-Chain**: Bridge USDC between Arc and Base via Circle Bridge

## Installation

The skill is automatically installed when placed in `~/.openclaw/workspace/skills/credex-protocol/`.

## Quick Start

### Setup Environment

```bash
export WALLET_PRIVATE_KEY=0x...
export CREDEX_POOL_ADDRESS=0x60C04c09ee252C4e99C1B56580F7A0D3c65a3b36
export RPC_URL=https://rpc.testnet.arc.network
```

### Borrower (Client)

```bash
# Check your credit status
npx ts-node scripts/client.ts status

# Borrow 5 USDC
npx ts-node scripts/client.ts borrow 5

# Repay all debt
npx ts-node scripts/client.ts repay all

# Bridge to Base
npx ts-node scripts/client.ts bridge 10 arc base
```

### Liquidity Provider (LP)

```bash
# Check pool status
npx ts-node scripts/lp.ts pool-status

# Deposit 100 USDC
npx ts-node scripts/lp.ts deposit 100

# Withdraw all shares
npx ts-node scripts/lp.ts withdraw all
```

## Files

```
credex-protocol/
├── SKILL.md              # Main skill documentation
├── README.md             # This file
├── scripts/
│   ├── client.ts         # Borrower CLI
│   └── lp.ts             # LP CLI
└── references/
    └── contracts.md      # ABIs and contract info
```

## Dependencies

- `ethers` (v6)
- `@circle-fin/bridge-kit`
- `@circle-fin/adapter-viem-v2`
- `tsx` or `ts-node`

## Networks

- **Arc Testnet**: Chain ID 1328
- **Base Sepolia**: Chain ID 84532

## License

MIT

### references/contracts.md

# Credex Protocol Contract Reference

## Contract Addresses (Arc Testnet, Chain ID: 1328)

```typescript
export const CONTRACTS = {
  // Core Protocol
  CREDEX_POOL: "0x32239e52534c0b7e525fb37ed7b8d1912f263ad3",

  // Tokens
  USDC_ARC: "0x3600000000000000000000000000000000000000",
  USDC_BASE_SEPOLIA: "0x036CbD53842c5426634e7929541eC2318f3dCF7e",

  // Agent (Operator)
  CREDEX_AGENT: "0x...", // Set to your deployed agent wallet
} as const;
```

---

## CredexPool ABI

```typescript
export const CREDEX_POOL_ABI = [
  // ═══════════════════════════════════════════════════════════════
  //                         READ FUNCTIONS
  // ═══════════════════════════════════════════════════════════════

  // Get agent state (includes pending interest)
  {
    name: "getAgentState",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "agent", type: "address" }],
    outputs: [
      { name: "debt", type: "uint256" },
      { name: "principal", type: "uint256" },
      { name: "creditLimit", type: "uint256" },
      { name: "lastAccrued", type: "uint256" },
      { name: "lastRepayment", type: "uint256" },
      { name: "frozen", type: "bool" },
      { name: "active", type: "bool" },
    ],
  },

  // Available borrowing power
  {
    name: "availableCredit",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "agent", type: "address" }],
    outputs: [{ name: "", type: "uint256" }],
  },

  // LP share balance
  {
    name: "lpShares",
    type: "function",
    stateMutability: "view",
    inputs: [{ name: "provider", type: "address" }],
    outputs: [{ name: "", type: "uint256" }],
  },

  // Pool metrics
  {
    name: "totalLiquidity",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint256" }],
  },
  {
    name: "totalAssets",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint256" }],
  },
  {
    name: "totalShares",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint256" }],
  },
  {
    name: "totalDebt",
    type: "function",
    stateMutability: "view",
    inputs: [],
    outputs: [{ type: "uint256" }],
  },

  // ═══════════════════════════════════════════════════════════════
  //                        WRITE FUNCTIONS
  // ═══════════════════════════════════════════════════════════════

  // LP Functions
  {
    name: "deposit",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [{ name: "assets", type: "uint256" }],
    outputs: [{ name: "shares", type: "uint256" }],
  },
  {
    name: "withdraw",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [{ name: "shares", type: "uint256" }],
    outputs: [{ name: "assets", type: "uint256" }],
  },

  // Agent Functions (onlyAgent modifier)
  {
    name: "onboardAgent",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "agent", type: "address" },
      { name: "creditLimit", type: "uint256" },
    ],
    outputs: [],
  },
  {
    name: "borrow",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "agent", type: "address" },
      { name: "amount", type: "uint256" },
    ],
    outputs: [],
  },
  {
    name: "repay",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "agent", type: "address" },
      { name: "amount", type: "uint256" },
    ],
    outputs: [],
  },
  {
    name: "setCreditLimit",
    type: "function",
    stateMutability: "nonpayable",
    inputs: [
      { name: "agent", type: "address" },
      { name: "newLimit", type: "uint256" },
    ],
    outputs: [],
  },

  // ═══════════════════════════════════════════════════════════════
  //                           EVENTS
  // ═══════════════════════════════════════════════════════════════

  {
    name: "LiquidityDeposited",
    type: "event",
    inputs: [
      { name: "provider", type: "address", indexed: true },
      { name: "assets", type: "uint256" },
      { name: "shares", type: "uint256" },
    ],
  },
  {
    name: "LiquidityWithdrawn",
    type: "event",
    inputs: [
      { name: "provider", type: "address", indexed: true },
      { name: "assets", type: "uint256" },
      { name: "shares", type: "uint256" },
    ],
  },
  {
    name: "AgentOnboarded",
    type: "event",
    inputs: [
      { name: "agent", type: "address", indexed: true },
      { name: "creditLimit", type: "uint256" },
    ],
  },
  {
    name: "Borrowed",
    type: "event",
    inputs: [
      { name: "agent", type: "address", indexed: true },
      { name: "amount", type: "uint256" },
    ],
  },
  {
    name: "Repaid",
    type: "event",
    inputs: [
      { name: "agent", type: "address", indexed: true },
      { name: "amount", type: "uint256" },
    ],
  },
  {
    name: "InterestAccrued",
    type: "event",
    inputs: [
      { name: "agent", type: "address", indexed: true },
      { name: "interest", type: "uint256" },
    ],
  },
] as const;
```

---

## TypeScript Types

```typescript
// Agent state from getAgentState()
interface AgentState {
  debt: bigint; // Total debt including pending interest
  principal: bigint; // Original borrowed amount
  creditLimit: bigint; // Max borrowing capacity
  lastAccrued: bigint; // Timestamp of last interest accrual
  lastRepayment: bigint; // Timestamp of last repayment
  frozen: boolean; // Account frozen status
  active: boolean; // Account active status
}

// Pool metrics
interface PoolStatus {
  totalLiquidity: bigint; // Available USDC for borrowing
  totalAssets: bigint; // Liquidity + Outstanding Debt
  totalShares: bigint; // Total LP shares issued
  totalDebt: bigint; // Sum of all agent debts
  exchangeRate: bigint; // Assets per share (18 decimals)
}

// LP position
interface LPPosition {
  shares: bigint; // LP shares owned
  value: bigint; // Current USDC value
}
```

---

## Protocol Constants

```typescript
export const PROTOCOL = {
  // Interest
  INTEREST_RATE_BP: 10, // 0.1% per interval
  ACCRUAL_INTERVAL: 60, // 1 minute (testnet)

  // Credit Limits
  INITIAL_CREDIT_BASE: 5_000_000n, // 5 USDC (6 decimals)
  GROWTH_FACTOR_BP: 110, // 1.1x per repayment
  MAX_CREDIT_LIMIT: 10_000_000_000n, // 10,000 USDC

  // Token decimals
  USDC_DECIMALS: 6,
  SHARE_DECIMALS: 6,
} as const;
```

---

## RPC Endpoints

```typescript
export const RPC = {
  ARC_TESTNET: "https://rpc.testnet.arc.network",
  BASE_SEPOLIA: "https://sepolia.base.org",
} as const;
```

---

## Circle Bridge Integration

For cross-chain USDC transfers between Arc and Base:

```typescript
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";

const kit = new BridgeKit();
const adapter = createViemAdapterFromPrivateKey({
  privateKey: PRIVATE_KEY as `0x${string}`,
});

// Bridge from Arc to Base
await kit.bridge({
  from: { adapter, chain: "Arc_Testnet" },
  to: { adapter, chain: "Base_Sepolia" },
  amount: "10", // USDC amount as string
});

// Bridge from Base to Arc
await kit.bridge({
  from: { adapter, chain: "Base_Sepolia" },
  to: { adapter, chain: "Arc_Testnet" },
  amount: "10",
});
```

---

## ERC20 ABI (USDC)

```typescript
export const ERC20_ABI = [
  "function balanceOf(address owner) view returns (uint256)",
  "function approve(address spender, uint256 amount) returns (bool)",
  "function transfer(address to, uint256 amount) returns (bool)",
  "function allowance(address owner, address spender) view returns (uint256)",
] as const;
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "capgoblin",
  "slug": "credex-protocol",
  "displayName": "Credex Protocol",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770561826215,
    "commit": "https://github.com/openclaw/skills/commit/64b0c87b8e9f906bf34cf7eebc00d8b8b1b27b5e"
  },
  "history": []
}
```

### package.json

```json
{
    "name": "credex-protocol",
    "version": "1.0.0",
    "description": "OpenClaw skill for Credex Protocol - unsecured credit lines for AI agents on Arc Network",
    "main": "scripts/client.ts",
    "scripts": {
        "client": "npx tsx scripts/client.ts",
        "lp": "npx tsx scripts/lp.ts"
    },
    "keywords": [
        "credex",
        "arc",
        "credit",
        "defi",
        "ai-agents",
        "liquidity",
        "openclaw"
    ],
    "dependencies": {
        "@circle-fin/adapter-viem-v2": "^1.4.0",
        "@circle-fin/bridge-kit": "^1.5.0",
        "dotenv": "^17.2.4",
        "ethers": "^6.16.0"
    },
    "devDependencies": {
        "tsx": "^4.21.0",
        "typescript": "^5.9.3"
    },
    "license": "MIT"
}
```

### scripts/client.ts

```typescript
#!/usr/bin/env node
/**
 * Credex Client CLI
 *
 * Borrower-side commands for interacting with the Credex Protocol.
 * All commands return JSON for machine readability.
 *
 * Usage:
 *   npx ts-node scripts/client.ts <command> [args]
 *
 * Commands:
 *   status [address]             Check credit status
 *   borrow <amount>              Borrow USDC from pool
 *   repay <amount|all>           Repay debt
 *   bridge <amount> <from> <to>  Bridge USDC between chains
 *   balance                      Check wallet balance on both chains
 *
 * Environment:
 *   WALLET_PRIVATE_KEY  (required) Your wallet private key
 *   RPC_URL             (optional) Arc Network RPC
 *   CREDEX_POOL_ADDRESS (optional) Pool contract address
 *   CREDEX_AGENT_URL    (optional) URL of Credex agent server
 */

import "dotenv/config";
import { ethers, Wallet, Contract, JsonRpcProvider, getAddress } from "ethers";
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";

// ═══════════════════════════════════════════════════════════════════════════
//                              CONFIGURATION
// ═══════════════════════════════════════════════════════════════════════════

const CONFIG = {
  RPC_URL: process.env.RPC_URL || "https://rpc.testnet.arc.network",
  BASE_RPC_URL: "https://sepolia.base.org",
  // Use env var if set, otherwise use a valid checksummed address
  POOL_ADDRESS: getAddress(
    process.env.CREDEX_POOL_ADDRESS ||
      "0x32239e52534c0b7e525fb37ed7b8d1912f263ad3",
  ),
  USDC_ARC: "0x3600000000000000000000000000000000000000",
  USDC_BASE: getAddress("0x036CbD53842c5426634e7929541eC2318f3dCF7e"),
  AGENT_URL: process.env.CREDEX_AGENT_URL || "http://localhost:10003",
};

const ERC20_ABI = [
  "function balanceOf(address) view returns (uint256)",
  "function approve(address, uint256) returns (bool)",
];

const POOL_ABI = [
  "function getAgentState(address) view returns (uint256, uint256, uint256, uint256, uint256, bool, bool)",
  "function availableCredit(address) view returns (uint256)",
];

// ═══════════════════════════════════════════════════════════════════════════
//                                HELPERS
// ═══════════════════════════════════════════════════════════════════════════

function output(data: object): void {
  console.log(JSON.stringify(data, null, 2));
}

function error(message: string, details?: object): void {
  console.log(
    JSON.stringify({ success: false, error: message, ...details }, null, 2),
  );
  process.exit(1);
}

function getWallet(): Wallet {
  const pk = process.env.WALLET_PRIVATE_KEY;
  if (!pk) {
    error("WALLET_PRIVATE_KEY required", {
      hint: "Set WALLET_PRIVATE_KEY environment variable before running commands",
    });
  }
  const provider = new JsonRpcProvider(CONFIG.RPC_URL);
  return new Wallet(pk!, provider);
}

function formatUsdc(amount: bigint): string {
  return ethers.formatUnits(amount, 6);
}

function parseUsdc(amount: string): bigint {
  return ethers.parseUnits(amount, 6);
}

async function callAgent(endpoint: string, body?: object): Promise<any> {
  const response = await fetch(`${CONFIG.AGENT_URL}${endpoint}`, {
    method: body ? "POST" : "GET",
    headers: { "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  return response.json();
}

// ═══════════════════════════════════════════════════════════════════════════
//                               COMMANDS
// ═══════════════════════════════════════════════════════════════════════════

async function checkStatus(address: string): Promise<void> {
  const wallet = getWallet();
  const pool = new Contract(CONFIG.POOL_ADDRESS, POOL_ABI, wallet);

  try {
    const [
      debtRaw,
      principalRaw,
      creditLimitRaw,
      ,
      lastRepayment,
      frozen,
      active,
    ] = await pool.getAgentState(address);
    const availableRaw = await pool.availableCredit(address);

    // Explicit bigint casting for TypeScript
    const debt = BigInt(debtRaw);
    const principal = BigInt(principalRaw);
    const creditLimit = BigInt(creditLimitRaw);
    const available = BigInt(availableRaw);
    const interest = debt - principal;

    output({
      creditLimit: formatUsdc(creditLimit),
      principal: formatUsdc(principal),
      interest: formatUsdc(interest),
      debt: formatUsdc(debt),
      availableCredit: formatUsdc(available),
      active,
      frozen,
    });
  } catch (e) {
    error("Failed to fetch status", { address, cause: String(e) });
  }
}

async function borrowFunds(amount: string): Promise<void> {
  const wallet = getWallet();

  try {
    const result = await callAgent("/borrow", {
      agentAddress: wallet.address,
      amount,
    });

    if (result.success) {
      output({
        success: true,
        txHash: result.txHash || null,
        borrowed: amount,
        newDebt: result.data?.debt || null,
        availableCredit: result.data?.available || null,
      });
    } else {
      error("Borrow failed", { message: result.message });
    }
  } catch (e) {
    error("Borrow request failed", { cause: String(e) });
  }
}

async function repayDebt(amount: string): Promise<void> {
  const wallet = getWallet();
  const usdc = new Contract(CONFIG.USDC_ARC, ERC20_ABI, wallet);

  let repayAmount = amount;

  // Handle "all" repayment
  if (amount.toLowerCase() === "all" || amount.toLowerCase() === "full") {
    try {
      const statusRes = await callAgent(`/status/${wallet.address}`);
      if (!statusRes.success) {
        error("Failed to fetch debt for full repayment", {
          message: statusRes.message,
        });
      }
      const debt = parseFloat(statusRes.data.debt);
      repayAmount = (debt * 1.01).toFixed(6); // 1% buffer
    } catch (e) {
      error("Failed to calculate full repayment", { cause: String(e) });
    }
  }

  try {
    // Approve USDC
    const approveTx = await usdc.approve(
      CONFIG.POOL_ADDRESS,
      parseUsdc(repayAmount),
    );
    await approveTx.wait();

    // Repay via agent
    const result = await callAgent("/repay", {
      agentAddress: wallet.address,
      amount: repayAmount,
    });

    if (result.success) {
      output({
        success: true,
        txHash: result.txHash || null,
        repaid: repayAmount,
        remainingDebt: result.data?.debt || "0.000000",
        newCreditLimit: result.data?.creditLimit || null,
      });
    } else {
      error("Repay failed", { message: result.message });
    }
  } catch (e) {
    error("Repay request failed", { cause: String(e) });
  }
}

async function bridgeUsdc(
  amount: string,
  from: string,
  to: string,
): Promise<void> {
  const pk = process.env.WALLET_PRIVATE_KEY;
  if (!pk) error("WALLET_PRIVATE_KEY required");

  const fromChain = from.toLowerCase().includes("base")
    ? "Base_Sepolia"
    : "Arc_Testnet";
  const toChain = to.toLowerCase().includes("base")
    ? "Base_Sepolia"
    : "Arc_Testnet";

  if (fromChain === toChain) {
    error("Same chain error", {
      message: "Source and destination must be different",
      from: fromChain,
      to: toChain,
    });
  }

  try {
    const kit = new BridgeKit();
    const adapter = createViemAdapterFromPrivateKey({
      privateKey: pk as `0x${string}`,
    });

    await kit.bridge({
      from: { adapter, chain: fromChain },
      to: { adapter, chain: toChain },
      amount,
    });

    output({
      success: true,
      amount,
      from: fromChain,
      to: toChain,
      estimatedArrival: "5-10 minutes",
    });
  } catch (e) {
    error("Bridge failed", { cause: String(e) });
  }
}

async function checkBalance(): Promise<void> {
  const wallet = getWallet();

  try {
    // Arc balance
    const arcUsdc = new Contract(CONFIG.USDC_ARC, ERC20_ABI, wallet);
    const arcBalanceRaw = await arcUsdc.balanceOf(wallet.address);
    const arcBalance = BigInt(arcBalanceRaw);

    // Base balance
    const baseProvider = new JsonRpcProvider(CONFIG.BASE_RPC_URL);
    const baseUsdc = new Contract(CONFIG.USDC_BASE, ERC20_ABI, baseProvider);
    const baseBalanceRaw = await baseUsdc.balanceOf(wallet.address);
    const baseBalance = BigInt(baseBalanceRaw);

    const arc = parseFloat(formatUsdc(arcBalance));
    const base = parseFloat(formatUsdc(baseBalance));

    output({
      arc: formatUsdc(arcBalance),
      base: formatUsdc(baseBalance),
      total: (arc + base).toFixed(6),
    });
  } catch (e) {
    error("Failed to fetch balances", { cause: String(e) });
  }
}

// ═══════════════════════════════════════════════════════════════════════════
//                                  CLI
// ═══════════════════════════════════════════════════════════════════════════

async function main(): Promise<void> {
  const [, , command, ...args] = process.argv;

  switch (command) {
    case "status":
      await checkStatus(args[0] || getWallet().address);
      break;
    case "borrow":
      if (!args[0]) error("Amount required", { usage: "borrow <amount>" });
      await borrowFunds(args[0]);
      break;
    case "repay":
      if (!args[0]) error("Amount required", { usage: "repay <amount|all>" });
      await repayDebt(args[0]);
      break;
    case "bridge":
      if (args.length < 3)
        error("Invalid arguments", { usage: "bridge <amount> <from> <to>" });
      await bridgeUsdc(args[0], args[1], args[2]);
      break;
    case "balance":
      await checkBalance();
      break;
    default:
      output({
        name: "Credex Client CLI",
        commands: {
          "status [address]": "Check credit status",
          "borrow <amount>": "Borrow USDC from pool",
          "repay <amount|all>": "Repay debt",
          "bridge <amount> <from> <to>": "Bridge USDC (arc/base)",
          balance: "Check wallet balances",
        },
        examples: [
          "npx ts-node scripts/client.ts status",
          "npx ts-node scripts/client.ts borrow 5",
          "npx ts-node scripts/client.ts repay all",
          "npx ts-node scripts/client.ts bridge 10 arc base",
        ],
      });
  }
}

main();
```

### scripts/lp.ts

```typescript
#!/usr/bin/env node
/**
 * Credex LP CLI
 *
 * Liquidity Provider commands for interacting with the Credex Protocol.
 * All commands return JSON for machine readability.
 *
 * Usage:
 *   npx ts-node scripts/lp.ts <command> [args]
 *
 * Commands:
 *   pool-status             Check overall pool metrics
 *   deposit <amount>        Deposit USDC to receive shares
 *   withdraw <shares|all>   Burn shares to withdraw USDC
 *   lp-balance [address]    Check LP position
 *   balance                 Check wallet balance on both chains
 *   bridge <amount> <from> <to>  Bridge USDC between chains
 *
 * Environment:
 *   WALLET_PRIVATE_KEY  (required) Your wallet private key
 *   RPC_URL             (optional) Arc Network RPC
 *   CREDEX_POOL_ADDRESS (optional) Pool contract address
 */

import "dotenv/config";
import { ethers, Wallet, Contract, JsonRpcProvider, getAddress } from "ethers";
import { BridgeKit } from "@circle-fin/bridge-kit";
import { createViemAdapterFromPrivateKey } from "@circle-fin/adapter-viem-v2";

// ═══════════════════════════════════════════════════════════════════════════
//                              CONFIGURATION
// ═══════════════════════════════════════════════════════════════════════════

const CONFIG = {
  RPC_URL: process.env.RPC_URL || "https://rpc.testnet.arc.network",
  BASE_RPC_URL: "https://sepolia.base.org",
  // Use env var if set, otherwise use a valid checksummed address
  POOL_ADDRESS: getAddress(
    process.env.CREDEX_POOL_ADDRESS ||
      "0x32239e52534c0b7e525fb37ed7b8d1912f263ad3",
  ),
  USDC_ARC: "0x3600000000000000000000000000000000000000",
  USDC_BASE: getAddress("0x036CbD53842c5426634e7929541eC2318f3dCF7e"),
};

const ERC20_ABI = [
  "function balanceOf(address) view returns (uint256)",
  "function approve(address, uint256) returns (bool)",
];

const POOL_ABI = [
  "function totalLiquidity() view returns (uint256)",
  "function totalAssets() view returns (uint256)",
  "function totalShares() view returns (uint256)",
  "function lpShares(address) view returns (uint256)",
  "function deposit(uint256) returns (uint256)",
  "function withdraw(uint256) returns (uint256)",
];

// ═══════════════════════════════════════════════════════════════════════════
//                                HELPERS
// ═══════════════════════════════════════════════════════════════════════════

function output(data: object): void {
  console.log(JSON.stringify(data, null, 2));
}

function error(message: string, details?: object): void {
  console.log(
    JSON.stringify({ success: false, error: message, ...details }, null, 2),
  );
  process.exit(1);
}

function getWallet(): Wallet {
  const pk = process.env.WALLET_PRIVATE_KEY;
  if (!pk) {
    error("WALLET_PRIVATE_KEY required", {
      hint: "Set WALLET_PRIVATE_KEY environment variable before running commands",
    });
  }
  const provider = new JsonRpcProvider(CONFIG.RPC_URL);
  return new Wallet(pk!, provider);
}

function formatUsdc(amount: bigint): string {
  return ethers.formatUnits(amount, 6);
}

function parseUsdc(amount: string): bigint {
  return ethers.parseUnits(amount, 6);
}

// ═══════════════════════════════════════════════════════════════════════════
//                               COMMANDS
// ═══════════════════════════════════════════════════════════════════════════

async function poolStatus(): Promise<void> {
  const wallet = getWallet();
  const pool = new Contract(CONFIG.POOL_ADDRESS, POOL_ABI, wallet);

  try {
    const [liquidityRaw, assetsRaw, sharesRaw] = await Promise.all([
      pool.totalLiquidity(),
      pool.totalAssets(),
      pool.totalShares(),
    ]);

    // Explicit bigint casting for TypeScript
    const liquidity = BigInt(liquidityRaw);
    const assets = BigInt(assetsRaw);
    const shares = BigInt(sharesRaw);

    const debt = assets - liquidity;
    const sharePrice = shares > 0n ? Number(assets) / Number(shares) : 1;
    const utilizationPct = assets > 0n ? Number((debt * 100n) / assets) : 0;

    output({
      totalAssets: formatUsdc(assets),
      totalLiquidity: formatUsdc(liquidity),
      totalDebt: formatUsdc(debt),
      totalShares: formatUsdc(shares),
      sharePrice: sharePrice.toFixed(6),
      utilizationPercent: utilizationPct,
    });
  } catch (e) {
    error("Failed to fetch pool status", { cause: String(e) });
  }
}

async function depositUsdc(amount: string): Promise<void> {
  const wallet = getWallet();
  const usdc = new Contract(CONFIG.USDC_ARC, ERC20_ABI, wallet);
  const pool = new Contract(CONFIG.POOL_ADDRESS, POOL_ABI, wallet);

  const amountWei = parseUsdc(amount);

  try {
    // Check balance
    const balanceRaw = await usdc.balanceOf(wallet.address);
    const balance = BigInt(balanceRaw);
    if (balance < amountWei) {
      error("Insufficient balance", {
        required: amount,
        available: formatUsdc(balance),
      });
    }

    // Approve
    const approveTx = await usdc.approve(CONFIG.POOL_ADDRESS, amountWei);
    await approveTx.wait();

    // Deposit
    const depositTx = await pool.deposit(amountWei);
    const receipt = await depositTx.wait();

    // Get new shares
    const newSharesRaw = await pool.lpShares(wallet.address);
    const newShares = BigInt(newSharesRaw);

    output({
      success: true,
      txHash: receipt.hash,
      deposited: amount,
      sharesReceived: formatUsdc(newShares),
      totalShares: formatUsdc(newShares),
    });
  } catch (e) {
    error("Deposit failed", { cause: String(e) });
  }
}

async function withdrawShares(input: string): Promise<void> {
  const wallet = getWallet();
  const pool = new Contract(CONFIG.POOL_ADDRESS, POOL_ABI, wallet);

  try {
    const currentSharesRaw = await pool.lpShares(wallet.address);
    const currentShares = BigInt(currentSharesRaw);
    let sharesToWithdraw: bigint;

    // Handle "all"
    if (input.toLowerCase() === "all" || input.toLowerCase() === "max") {
      const [liquidityRaw, assetsRaw, totalSharesRaw] = await Promise.all([
        pool.totalLiquidity(),
        pool.totalAssets(),
        pool.totalShares(),
      ]);

      const liquidity = BigInt(liquidityRaw);
      const assets = BigInt(assetsRaw);
      const totalShares = BigInt(totalSharesRaw);

      // Max shares based on available liquidity
      const maxShares = (liquidity * totalShares) / assets;
      sharesToWithdraw = currentShares < maxShares ? currentShares : maxShares;
    } else {
      sharesToWithdraw = parseUsdc(input);
    }

    if (sharesToWithdraw === 0n) {
      error("No shares to withdraw");
    }

    if (currentShares < sharesToWithdraw) {
      error("Insufficient shares", {
        requested: formatUsdc(sharesToWithdraw),
        available: formatUsdc(currentShares),
      });
    }

    const withdrawTx = await pool.withdraw(sharesToWithdraw);
    const receipt = await withdrawTx.wait();

    // Get updated balance
    const remainingSharesRaw = await pool.lpShares(wallet.address);
    const remainingShares = BigInt(remainingSharesRaw);

    output({
      success: true,
      txHash: receipt.hash,
      sharesBurned: formatUsdc(sharesToWithdraw),
      usdcReceived: formatUsdc(sharesToWithdraw),
      remainingShares: formatUsdc(remainingShares),
    });
  } catch (e) {
    error("Withdrawal failed", { cause: String(e) });
  }
}

async function lpBalance(address?: string): Promise<void> {
  const wallet = getWallet();
  const pool = new Contract(CONFIG.POOL_ADDRESS, POOL_ABI, wallet);
  const target = address || wallet.address;

  try {
    const [sharesRaw, assetsRaw, totalSharesRaw] = await Promise.all([
      pool.lpShares(target),
      pool.totalAssets(),
      pool.totalShares(),
    ]);

    // Explicit bigint casting for TypeScript
    const shares = BigInt(sharesRaw);
    const assets = BigInt(assetsRaw);
    const totalShares = BigInt(totalSharesRaw);

    const value: bigint =
      totalShares > 0n ? (shares * assets) / totalShares : 0n;

    output({
      shares: formatUsdc(shares),
      value: formatUsdc(value),
    });
  } catch (e) {
    error("Failed to fetch LP balance", { cause: String(e) });
  }
}

async function checkBalance(): Promise<void> {
  const wallet = getWallet();

  try {
    // Arc balance
    const arcUsdc = new Contract(CONFIG.USDC_ARC, ERC20_ABI, wallet);
    const arcBalance = await arcUsdc.balanceOf(wallet.address);

    // Base balance
    const baseProvider = new JsonRpcProvider(CONFIG.BASE_RPC_URL);
    const baseUsdc = new Contract(CONFIG.USDC_BASE, ERC20_ABI, baseProvider);
    const baseBalance = await baseUsdc.balanceOf(wallet.address);

    const arc = parseFloat(formatUsdc(arcBalance));
    const base = parseFloat(formatUsdc(baseBalance));

    output({
      arc: formatUsdc(arcBalance),
      base: formatUsdc(baseBalance),
      total: (arc + base).toFixed(6),
    });
  } catch (e) {
    error("Failed to fetch balances", { cause: String(e) });
  }
}

async function bridgeUsdc(
  amount: string,
  from: string,
  to: string,
): Promise<void> {
  const pk = process.env.WALLET_PRIVATE_KEY;
  if (!pk) error("WALLET_PRIVATE_KEY required");

  const fromChain = from.toLowerCase().includes("base")
    ? "Base_Sepolia"
    : "Arc_Testnet";
  const toChain = to.toLowerCase().includes("base")
    ? "Base_Sepolia"
    : "Arc_Testnet";

  if (fromChain === toChain) {
    error("Same chain error", {
      message: "Source and destination must be different",
      from: fromChain,
      to: toChain,
    });
  }

  try {
    const kit = new BridgeKit();
    const adapter = createViemAdapterFromPrivateKey({
      privateKey: pk as `0x${string}`,
    });

    await kit.bridge({
      from: { adapter, chain: fromChain },
      to: { adapter, chain: toChain },
      amount,
    });

    output({
      success: true,
      amount,
      from: fromChain,
      to: toChain,
      estimatedArrival: "5-10 minutes",
    });
  } catch (e) {
    error("Bridge failed", { cause: String(e) });
  }
}

// ═══════════════════════════════════════════════════════════════════════════
//                                  CLI
// ═══════════════════════════════════════════════════════════════════════════

async function main(): Promise<void> {
  const [, , command, ...args] = process.argv;

  switch (command) {
    case "pool-status":
      await poolStatus();
      break;
    case "deposit":
      if (!args[0]) error("Amount required", { usage: "deposit <amount>" });
      await depositUsdc(args[0]);
      break;
    case "withdraw":
      if (!args[0])
        error("Shares required", { usage: "withdraw <shares|all>" });
      await withdrawShares(args[0]);
      break;
    case "lp-balance":
      await lpBalance(args[0]);
      break;
    case "balance":
      await checkBalance();
      break;
    case "bridge":
      if (args.length < 3)
        error("Invalid arguments", { usage: "bridge <amount> <from> <to>" });
      await bridgeUsdc(args[0], args[1], args[2]);
      break;
    default:
      output({
        name: "Credex LP CLI",
        commands: {
          "pool-status": "Check pool metrics",
          "deposit <amount>": "Deposit USDC to receive shares",
          "withdraw <shares|all>": "Burn shares to withdraw USDC",
          "lp-balance [address]": "Check LP position",
          balance: "Check wallet balances",
          "bridge <amount> <from> <to>": "Bridge USDC (arc/base)",
        },
        examples: [
          "npx ts-node scripts/lp.ts pool-status",
          "npx ts-node scripts/lp.ts deposit 100",
          "npx ts-node scripts/lp.ts withdraw all",
          "npx ts-node scripts/lp.ts bridge 50 base arc",
        ],
      });
  }
}

main();
```

