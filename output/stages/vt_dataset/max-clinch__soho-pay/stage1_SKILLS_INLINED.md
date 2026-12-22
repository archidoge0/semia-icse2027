---
name: sohopay
description: "Initiate payments on the SOHO Pay credit layer using EIP-712 signatures."
invocation: manual
require_confirmation: true
---

# SOHO Pay — Credit Layer Payments

This skill orchestrates payments through the SOHO Pay `Creditor` smart contract using the `spendWithAuthorization` EIP-712 flow.

**This skill is manual-invocation only.** It must not be triggered autonomously by a model. Every invocation requires explicit user confirmation.

---

## Architecture — Three-Party Separation

```
┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│  Wallet Signer   │     │   SoHo (Credit)  │     │   Blockchain     │
│  (user/operator) │     │                  │     │   (Base)         │
│                  │     │  Credit checks   │     │                  │
│  Signs EIP-712   │────▶│  JIT funding     │────▶│  Settlement      │
│  Owns keys       │     │  Authorization   │     │  Creditor.sol    │
│                  │     │                  │     │                  │
│  MPC / HSM /     │     │  NEVER signs     │     │                  │
│  Turnkey / Privy │     │  NEVER holds keys│     │                  │
└──────────────────┘     └──────────────────┘     └──────────────────┘
```

**SoHo is a credit layer only.** It does not custody, hold, generate, or control any signing keys or key shards, and it does not produce EIP-712 signatures.

All EIP-712 signatures come from a separate **Wallet Signer** owned and controlled by the user or agent operator (e.g., MPC provider like Turnkey/Privy/Fireblocks, or a user wallet).

The skill orchestrates between:
- **Wallet Signer** — signing (user/operator-controlled)
- **SoHo** — credit checks + just-in-time funding (credit layer only)
- **Blockchain** — settlement

---

## Usage

```bash
node scripts/pay.js <amount> <merchantAddress> [payerAddress]
```

| Argument          | Description                                                        |
| ----------------- | ------------------------------------------------------------------ |
| `amount`          | Decimal USDC value (e.g. `10`, `0.5`)                             |
| `merchantAddress` | Explicit 0x-prefixed EVM address (checksummed). **Never a name.** |
| `payerAddress`    | Required when `SIGNER_PROVIDER=WALLET_SIGNER_REMOTE`              |

### Example — Base Sepolia with local key (dev only)

```bash
export RPC_URL=https://sepolia.base.org
export CHAIN_ID=84532
export SIGNER_PROVIDER=LOCAL_PRIVATE_KEY
export SOHO_DEV_PRIVATE_KEY=0xabc...

node scripts/pay.js 10 0x1234567890abcdef1234567890abcdef12345678
```

### Example — Base Sepolia with remote wallet signer (production pattern)

```bash
export RPC_URL=https://sepolia.base.org
export CHAIN_ID=84532
export SIGNER_PROVIDER=WALLET_SIGNER_REMOTE
export WALLET_SIGNER_SERVICE_URL=https://your-mpc-signer.example.com
export SIGNER_SERVICE_AUTH_TOKEN=sk_live_...

node scripts/pay.js 10 0xMERCHANT... 0xPAYER...
```

---

## Workflow

1. **Validate config** — all env vars checked with Zod at startup; unknown chains rejected.
2. **Parse inputs** — amount and explicit merchant address (no name-to-address generation).
3. **Pre-flight credit checks** — SoHo credit layer verifies borrower registration, active status, credit limit.
4. **Sign EIP-712** — Wallet Signer (user-controlled) produces signature. SoHo never signs.
5. **Submit tx** — call `spendWithAuthorization` on the Creditor contract.
6. **Return result** — transaction hash + block number.

---

## Supported Networks

| Network       | Chain ID | Status                                     |
| ------------- | -------- | ------------------------------------------ |
| Base Sepolia  | 84532    | Supported                                  |
| Base Mainnet  | 8453     | Requires `SOHO_MAINNET_CONFIRM=YES`        |

Unknown chain IDs are rejected at config validation time.

## Contract Addresses (Base Sepolia)

| Contract         | Address                                      |
| ---------------- | -------------------------------------------- |
| Creditor         | `0x1867a19816f38ec31ec3af1be15fd7104f161978` |
| Borrower Manager | `0x76e51158015e869ab2875fa17b87383d8886e93c` |
| USDC (test)      | `0x55b8ff660d4f0f176de84f325d39a773a7a3bda7` |

---

## Security Model

### Key Custody Boundary

| Entity         | Role                                 | Holds keys? |
| -------------- | ------------------------------------ | ----------- |
| **Wallet Signer** | Produces EIP-712 signatures       | **Yes** — user/operator-controlled |
| **SoHo**       | Credit authorization + JIT funding   | **No** — credit layer only |
| **This skill** | Orchestration between the above      | **No** — passes typed data to signer |

SoHo must NEVER custody, hold, generate, or control any signing keys or key shards.

### Wallet Signer Providers

| Provider                 | When to use                | Risk level |
| ------------------------ | -------------------------- | ---------- |
| `WALLET_SIGNER_REMOTE`  | **Production / Mainnet**   | Low — keys stay in user's MPC/HSM (Turnkey, Privy, Fireblocks, etc.) |
| `LOCAL_PRIVATE_KEY`      | **Dev / Testnet only**     | High — raw key in env |

- **Default and recommended**: `WALLET_SIGNER_REMOTE`. The skill sends EIP-712 typed data to the user's wallet signing service and never touches private keys.
- **Dev-only fallback**: `LOCAL_PRIVATE_KEY` is gated to testnet chain IDs. Using it on mainnet requires `DEV_ALLOW_LOCAL_KEY=YES` and is **strongly discouraged**.

### Mainnet Safety Gate

Transactions on Base Mainnet (`CHAIN_ID=8453`) are refused unless `SOHO_MAINNET_CONFIRM=YES` is set. This prevents accidental mainnet spends during development.

### Recipient Address Policy

The skill **never** derives or generates an address from a merchant name. The `merchantAddress` argument must be an explicit, valid, checksummed EVM address. Any non-address input is rejected with an error.

### Invocation Policy

- `invocation: manual` — the skill cannot be triggered autonomously.
- `require_confirmation: true` — the orchestrator must obtain user confirmation before execution.
- A runtime guard rejects execution if `SOHO_AUTONOMOUS=true` is detected in the environment.

---

## Threat Model & Mitigations

| Threat | Mitigation |
| ------ | ---------- |
| **Signer compromise** | Default to `WALLET_SIGNER_REMOTE` (MPC/HSM); keys never leave the user's signing service. Local key gated to testnet only. |
| **Replay attacks** | Random 32-byte nonce per transaction; `validAfter` / `expiry` window (10 min). On-chain nonce check in Creditor contract. |
| **Wrong merchant address** | Address generation from names removed. Only explicit checksummed EVM addresses accepted; checksum validated before signing. |
| **Accidental mainnet transaction** | `SOHO_MAINNET_CONFIRM=YES` safety gate required for chain ID 8453. |
| **Autonomous invocation with signing authority** | `invocation: manual` in metadata; `require_confirmation: true`; runtime guard blocks `SOHO_AUTONOMOUS=true`. |
| **SoHo used as signer** | Architecture enforces SoHo = credit-only. No signing key env vars reference SoHo as a signer. Skill never passes keys to SoHo API. |
| **Undeclared env var dependencies** | All env vars declared in `skill.json` with types and sensitivity flags. |
| **MITM on wallet signer service** | Use HTTPS for `WALLET_SIGNER_SERVICE_URL`; bearer token auth via `SIGNER_SERVICE_AUTH_TOKEN`. |

---

## Environment Variables

### Required (all modes)

| Variable          | Example                          | Description                              |
| ----------------- | -------------------------------- | ---------------------------------------- |
| `RPC_URL`         | `https://sepolia.base.org`       | JSON-RPC endpoint                        |
| `CHAIN_ID`        | `84532`                          | 84532 (Sepolia) or 8453 (Mainnet)       |
| `SIGNER_PROVIDER` | `WALLET_SIGNER_REMOTE`           | `WALLET_SIGNER_REMOTE` or `LOCAL_PRIVATE_KEY` |

### Required for `WALLET_SIGNER_REMOTE`

| Variable                     | Description                                          | Sensitive |
| ---------------------------- | ---------------------------------------------------- | --------- |
| `WALLET_SIGNER_SERVICE_URL`  | Base URL of user/operator's wallet signing service   | No        |
| `SIGNER_SERVICE_AUTH_TOKEN`  | Bearer auth token for the wallet signing service     | **Yes**   |

### SoHo Credit Layer

| Variable       | Description                                           | Sensitive |
| -------------- | ----------------------------------------------------- | --------- |
| `SOHO_API_URL` | SoHo credit-layer API (credit checks, JIT funding)   | No        |

### Required for `LOCAL_PRIVATE_KEY` (dev / testnet only)

| Variable               | Description                                  | Sensitive |
| ---------------------- | -------------------------------------------- | --------- |
| `SOHO_DEV_PRIVATE_KEY` | User/operator's raw hex private key (NOT a SoHo key) | **Yes** |

### Conditional

| Variable               | When required                                         |
| ---------------------- | ----------------------------------------------------- |
| `SOHO_MAINNET_CONFIRM` | Must be `YES` when `CHAIN_ID=8453`                   |
| `DEV_ALLOW_LOCAL_KEY`  | Set `YES` to allow local key on non-testnet (dangerous) |

---

## Dependencies

Install with:

```bash
npm install
```

| Package  | Purpose                            |
| -------- | ---------------------------------- |
| `ethers` | EVM interactions, EIP-712 signing  |
| `dotenv` | Load `.env` files                  |
| `zod`    | Env var validation at startup      |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "max-clinch",
  "slug": "soho-pay",
  "displayName": "Soho",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771876131919,
    "commit": "https://github.com/openclaw/skills/commit/1e37d8e4d9c6b64fc32bbf2cbaf26195313efe2d"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "sohopay",
  "version": "1.0.0",
  "description": "SOHO Pay credit-layer payment skill — EIP-712 signatures + on-chain execution",
  "private": true,
  "scripts": {
    "pay": "node scripts/pay.js"
  },
  "dependencies": {
    "dotenv": "^16.4.7",
    "ethers": "^6.13.4",
    "zod": "^3.24.2"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### scripts/pay.js

```javascript
"use strict";

/**
 * CLI entry-point for the SOHO Pay skill.
 *
 * Usage:
 *   node scripts/pay.js <amount> <merchantAddress> [payerAddress]
 *
 * Environment variables must be set per src/config.js (see SKILL.md).
 *
 * IMPORTANT — Invocation safety:
 *   This skill is MANUAL-INVOCATION ONLY.
 *   Autonomous agent invocation is disabled.
 *   The user must explicitly confirm every payment.
 *
 * IMPORTANT — Architecture:
 *   SoHo is a credit layer only. It never signs.
 *   All EIP-712 signatures come from the user/operator's Wallet Signer.
 */

const { loadConfig } = require("../src/config");
const { createSigner } = require("../src/signer");
const { executePayment } = require("../src/pay");

async function main() {
  // ── Invocation guard ────────────────────────────────────────────────
  if (
    process.env.SOHO_AUTONOMOUS === "true" ||
    process.env.SOHO_AUTONOMOUS === "1"
  ) {
    console.error(
      "ABORT: This skill cannot run autonomously. " +
        "It must be invoked manually with explicit user confirmation.",
    );
    process.exit(1);
  }

  // ── Parse args ──────────────────────────────────────────────────────
  const [, , amountStr, merchantAddress, payerAddress] = process.argv;

  if (!amountStr || !merchantAddress) {
    console.error(
      "Usage: node scripts/pay.js <amount> <merchantAddress> [payerAddress]\n\n" +
        "  amount           Decimal USDC amount (e.g. 10, 0.5)\n" +
        "  merchantAddress  Explicit 0x checksummed EVM address\n" +
        "  payerAddress     Required for WALLET_SIGNER_REMOTE mode\n",
    );
    process.exit(1);
  }

  const config = loadConfig();
  const signer = createSigner(config);

  const result = await executePayment({
    config,
    signer,
    merchantAddress,
    amount: amountStr,
    payerAddress,
  });

  console.log("\nDone.", JSON.stringify(result, null, 2));
}

main().catch((err) => {
  console.error(`\nFATAL: ${err.message}`);
  process.exit(1);
});
```

### skill.json

```json
{
  "name": "sohopay",
  "version": "1.1.0",
  "description": "Initiate payments on the SOHO Pay credit layer using EIP-712 signatures. SoHo provides credit only — all signing is performed by the user/operator's wallet signer.",
  "author": "Steve",
  "invocation": "manual",
  "require_confirmation": true,
  "env": {
    "RPC_URL": {
      "description": "JSON-RPC endpoint for Base Sepolia or Base Mainnet",
      "required": true,
      "sensitive": false
    },
    "CHAIN_ID": {
      "description": "Target chain ID — 84532 (Base Sepolia) or 8453 (Base Mainnet)",
      "required": true,
      "sensitive": false,
      "allowed_values": ["84532", "8453"]
    },
    "SIGNER_PROVIDER": {
      "description": "Wallet signing backend — WALLET_SIGNER_REMOTE (recommended, user-controlled MPC/HSM) or LOCAL_PRIVATE_KEY (dev-only, testnet)",
      "required": true,
      "sensitive": false,
      "allowed_values": ["WALLET_SIGNER_REMOTE", "LOCAL_PRIVATE_KEY"]
    },
    "WALLET_SIGNER_SERVICE_URL": {
      "description": "URL of the user/operator's wallet signing service (e.g. Turnkey, Privy, Fireblocks). Required when SIGNER_PROVIDER=WALLET_SIGNER_REMOTE. SoHo does NOT provide this service.",
      "required": false,
      "sensitive": false
    },
    "SIGNER_SERVICE_AUTH_TOKEN": {
      "description": "Bearer auth token for the wallet signing service. Optional but recommended.",
      "required": false,
      "sensitive": true
    },
    "SOHO_API_URL": {
      "description": "SoHo credit-layer API URL (credit checks, just-in-time funding). SoHo provides credit only — never signing.",
      "required": false,
      "sensitive": false
    },
    "SOHO_DEV_PRIVATE_KEY": {
      "description": "Raw private key for local signing. User/operator's key — NOT a SoHo key. TESTNET ONLY. Required when SIGNER_PROVIDER=LOCAL_PRIVATE_KEY.",
      "required": false,
      "sensitive": true
    },
    "DEV_ALLOW_LOCAL_KEY": {
      "description": "Set to YES to allow LOCAL_PRIVATE_KEY on non-testnet chains. NOT RECOMMENDED.",
      "required": false,
      "sensitive": false
    },
    "SOHO_MAINNET_CONFIRM": {
      "description": "Must be set to YES when CHAIN_ID=8453 (Base Mainnet). Safety gate to prevent accidental mainnet transactions.",
      "required": false,
      "sensitive": false
    }
  },
  "inputs": {
    "amount": {
      "description": "Decimal USDC amount to pay (e.g. 10, 0.5)",
      "type": "string",
      "required": true
    },
    "merchantAddress": {
      "description": "Explicit 0x-prefixed checksummed EVM address of the recipient. Address generation from names is forbidden.",
      "type": "string",
      "required": true
    },
    "payerAddress": {
      "description": "Payer wallet address. Required when SIGNER_PROVIDER=WALLET_SIGNER_REMOTE.",
      "type": "string",
      "required": false
    }
  }
}
```

### src/pay.js

```javascript
"use strict";

const { ethers } = require("ethers");
const crypto = require("crypto");

// ─── ABIs ─────────────────────────────────────────────────────────────
const CREDITOR_ABI = [
  "function spendWithAuthorization(address,address,address,uint256,uint256,bytes32,uint256,uint256,bytes)",
];
const BORROWER_MANAGER_ABI = [
  "function isBorrowerRegistered(address) view returns (bool)",
  "function isActiveBorrower(address) view returns (bool)",
  "function getAgentSpendLimit(address) view returns (uint256)",
];

// ─── Address Validation ───────────────────────────────────────────────
function validateMerchantAddress(raw) {
  if (!raw || typeof raw !== "string") {
    throw new Error("merchantAddress is required and must be a string.");
  }

  if (!ethers.isAddress(raw)) {
    throw new Error(
      `Invalid EVM address: "${raw}". ` +
        "A valid 0x-prefixed checksummed address is required. " +
        "Generating addresses from merchant names is not permitted.",
    );
  }

  return ethers.getAddress(raw);
}

/**
 * Execute a SOHO Pay spendWithAuthorization payment.
 *
 * Orchestration flow:
 *   1. Wallet Signer (user/operator) → produces EIP-712 signature
 *   2. SoHo (credit layer)           → pre-flight credit checks + JIT funding
 *   3. Blockchain                     → settlement via Creditor contract
 *
 * SoHo never signs. All signatures come from the Wallet Signer.
 *
 * @param {object} opts
 * @param {object} opts.config          - validated config from loadConfig()
 * @param {object} opts.signer          - from createSigner() (user-controlled)
 * @param {string} opts.merchantAddress - explicit checksummed EVM address
 * @param {string} opts.amount          - human-readable USDC amount (e.g. "10")
 * @param {string} [opts.payerAddress]  - required for WALLET_SIGNER_REMOTE
 * @param {number} [opts.paymentPlanId=0]
 */
async function executePayment({
  config,
  signer,
  merchantAddress: rawMerchant,
  amount: amountStr,
  payerAddress: explicitPayer,
  paymentPlanId = 0,
}) {
  const merchantAddress = validateMerchantAddress(rawMerchant);
  const amount = ethers.parseUnits(amountStr, config.usdcDecimals);

  // Determine payer address
  let payerAddress;
  if (signer.type === "local") {
    payerAddress = await signer.getAddress();
  } else if (explicitPayer) {
    payerAddress = ethers.getAddress(explicitPayer);
  } else {
    throw new Error(
      "payerAddress is required when using WALLET_SIGNER_REMOTE " +
        "(the wallet service does not expose addresses by default).",
    );
  }

  const provider =
    signer.provider || new ethers.JsonRpcProvider(config.rpcUrl);

  console.log("--- SOHO Pay Transaction ---");
  console.log(`  Network:        ${config.network.name} (${config.chainId})`);
  console.log(`  Wallet Signer:  ${signer.type.toUpperCase()}`);
  console.log(`  Payer:          ${payerAddress}`);
  console.log(`  Merchant:       ${merchantAddress}`);
  console.log(`  Amount:         ${amountStr} USDC`);
  console.log("----------------------------\n");

  // ── Pre-flight credit checks (SoHo credit layer) ───────────────────
  console.log("Pre-flight checks (SoHo credit layer)...");
  const bmContract = new ethers.Contract(
    config.addresses.borrowerManager,
    BORROWER_MANAGER_ABI,
    provider,
  );

  const [isRegistered, isActive, creditLimit] = await Promise.all([
    bmContract.isBorrowerRegistered(payerAddress),
    bmContract.isActiveBorrower(payerAddress),
    bmContract.getAgentSpendLimit(payerAddress),
  ]);

  console.log(`  Registered: ${isRegistered ? "yes" : "NO"}`);
  console.log(`  Active:     ${isActive ? "yes" : "NO"}`);
  console.log(
    `  Limit:      ${ethers.formatUnits(creditLimit, config.usdcDecimals)} USDC`,
  );

  const failures = [];
  if (!isRegistered) failures.push("Borrower is not registered");
  if (!isActive) failures.push("Borrower is not active");
  if (creditLimit < amount)
    failures.push(
      `Credit limit (${ethers.formatUnits(creditLimit, config.usdcDecimals)}) < amount (${amountStr})`,
    );

  if (failures.length) {
    throw new Error(
      `Pre-flight failed:\n${failures.map((f) => `  - ${f}`).join("\n")}`,
    );
  }
  console.log("  All checks passed.\n");

  // ── Build EIP-712 typed data ────────────────────────────────────────
  const domain = {
    name: "CreditContract",
    version: "1",
    chainId: config.chainId,
    verifyingContract: config.addresses.creditor,
  };
  const types = {
    SpendWithAuthorization: [
      { name: "payer", type: "address" },
      { name: "merchant", type: "address" },
      { name: "asset", type: "address" },
      { name: "amount", type: "uint256" },
      { name: "paymentPlanId", type: "uint256" },
      { name: "nonce", type: "bytes32" },
      { name: "validAfter", type: "uint256" },
      { name: "expiry", type: "uint256" },
    ],
  };
  const nonce = "0x" + crypto.randomBytes(32).toString("hex");
  const now = Math.floor(Date.now() / 1000);
  const message = {
    payer: payerAddress,
    merchant: merchantAddress,
    asset: config.addresses.usdc,
    amount,
    paymentPlanId,
    nonce,
    validAfter: now - 60,
    expiry: now + 600,
  };

  // ── Request signature from Wallet Signer (NOT SoHo) ────────────────
  console.log("Requesting EIP-712 signature from wallet signer...");
  const signature = await signer.signEip712({ domain, types, message });
  console.log("  Signature obtained.\n");

  // ── Submit transaction to blockchain ────────────────────────────────
  console.log("Submitting transaction to blockchain...");

  if (signer.type === "local") {
    const creditor = new ethers.Contract(
      config.addresses.creditor,
      CREDITOR_ABI,
      signer.wallet,
    );
    const tx = await creditor.spendWithAuthorization(
      message.payer,
      message.merchant,
      message.asset,
      message.amount,
      message.paymentPlanId,
      message.nonce,
      message.validAfter,
      message.expiry,
      signature,
    );
    console.log(`  Tx sent: ${tx.hash}`);
    const receipt = await tx.wait();
    console.log(`  Confirmed in block ${receipt.blockNumber}`);
    return { txHash: tx.hash, blockNumber: receipt.blockNumber };
  }

  // WALLET_SIGNER_REMOTE: try send-tx endpoint on the wallet service
  if (signer.sendTx) {
    try {
      const txHash = await signer.sendTx({
        to: config.addresses.creditor,
        data: new ethers.Interface(CREDITOR_ABI).encodeFunctionData(
          "spendWithAuthorization",
          [
            message.payer,
            message.merchant,
            message.asset,
            message.amount,
            message.paymentPlanId,
            message.nonce,
            message.validAfter,
            message.expiry,
            signature,
          ],
        ),
      });
      console.log(`  Tx sent via wallet signer: ${txHash}`);
      return { txHash };
    } catch (err) {
      console.warn(
        `  Wallet signer /send-tx unavailable (${err.message}).`,
      );
    }
  }

  throw new Error(
    "Cannot broadcast transaction: WALLET_SIGNER_REMOTE mode requires " +
      "the wallet signing service to expose /send-tx, or the caller must " +
      "handle broadcast externally.",
  );
}

module.exports = { executePayment, validateMerchantAddress };
```

### src/signer/config.js

```javascript
"use strict";

const { z } = require("zod");

// ─── Network Constants ────────────────────────────────────────────────
const NETWORKS = Object.freeze({
  BASE_SEPOLIA: { chainId: 84532, name: "Base Sepolia", isTestnet: true },
  BASE_MAINNET: { chainId: 8453, name: "Base Mainnet", isTestnet: false },
});

const CHAIN_ID_MAP = Object.freeze({
  [NETWORKS.BASE_SEPOLIA.chainId]: NETWORKS.BASE_SEPOLIA,
  [NETWORKS.BASE_MAINNET.chainId]: NETWORKS.BASE_MAINNET,
});

// ─── Contract addresses (per-network) ─────────────────────────────────
const CONTRACT_ADDRESSES = Object.freeze({
  [NETWORKS.BASE_SEPOLIA.chainId]: {
    creditor: "0x1867a19816f38ec31ec3af1be15fd7104f161978",
    borrowerManager: "0x76e51158015e869ab2875fa17b87383d8886e93c",
    usdc: "0x55b8ff660d4f0f176de84f325d39a773a7a3bda7",
  },
  [NETWORKS.BASE_MAINNET.chainId]: {
    creditor: null,
    borrowerManager: null,
    usdc: null,
  },
});

const USDC_DECIMALS = 6;

// ─── Wallet Signer Providers ──────────────────────────────────────────
// The wallet signer is ALWAYS owned/controlled by the user or agent
// operator — never by SoHo. SoHo is a credit layer only; it does not
// custody keys, hold key shards, or produce signatures.
const SignerProvider = Object.freeze({
  WALLET_SIGNER_REMOTE: "WALLET_SIGNER_REMOTE",
  LOCAL_PRIVATE_KEY: "LOCAL_PRIVATE_KEY",
});

// ─── Zod Schema ───────────────────────────────────────────────────────
const envSchema = z
  .object({
    RPC_URL: z.string().url("RPC_URL must be a valid URL"),
    CHAIN_ID: z.coerce.number().int().positive(),
    SIGNER_PROVIDER: z.nativeEnum(SignerProvider),

    // Wallet signer service (user/operator-controlled MPC / HSM)
    WALLET_SIGNER_SERVICE_URL: z.string().url().optional(),
    SIGNER_SERVICE_AUTH_TOKEN: z.string().min(1).optional(),

    // SoHo credit-layer API (credit checks, just-in-time funding)
    SOHO_API_URL: z.string().url().optional(),

    // Dev-only local key
    SOHO_DEV_PRIVATE_KEY: z.string().min(1).optional(),
    DEV_ALLOW_LOCAL_KEY: z.literal("YES").optional(),

    // Mainnet safety gate
    SOHO_MAINNET_CONFIRM: z.literal("YES").optional(),
  })
  .superRefine((val, ctx) => {
    const network = CHAIN_ID_MAP[val.CHAIN_ID];
    if (!network) {
      ctx.addIssue({
        code: z.ZodIssueCode.custom,
        message: `Unsupported CHAIN_ID ${val.CHAIN_ID}. Allowed: ${Object.keys(CHAIN_ID_MAP).join(", ")}`,
        path: ["CHAIN_ID"],
      });
      return;
    }

    if (!network.isTestnet && val.SOHO_MAINNET_CONFIRM !== "YES") {
      ctx.addIssue({
        code: z.ZodIssueCode.custom,
        message:
          "SOHO_MAINNET_CONFIRM=YES is required to transact on mainnet. This is a safety gate.",
        path: ["SOHO_MAINNET_CONFIRM"],
      });
    }

    if (val.SIGNER_PROVIDER === SignerProvider.WALLET_SIGNER_REMOTE) {
      if (!val.WALLET_SIGNER_SERVICE_URL) {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          message:
            "WALLET_SIGNER_SERVICE_URL is required when SIGNER_PROVIDER=WALLET_SIGNER_REMOTE",
          path: ["WALLET_SIGNER_SERVICE_URL"],
        });
      }
    }

    if (val.SIGNER_PROVIDER === SignerProvider.LOCAL_PRIVATE_KEY) {
      const isTestnet = network && network.isTestnet;
      const devOverride = val.DEV_ALLOW_LOCAL_KEY === "YES";
      if (!isTestnet && !devOverride) {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          message:
            "LOCAL_PRIVATE_KEY signer is only allowed on testnets. " +
            "Set DEV_ALLOW_LOCAL_KEY=YES to override (NOT recommended for mainnet).",
          path: ["SIGNER_PROVIDER"],
        });
      }
      if (!val.SOHO_DEV_PRIVATE_KEY) {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          message:
            "SOHO_DEV_PRIVATE_KEY is required when SIGNER_PROVIDER=LOCAL_PRIVATE_KEY",
          path: ["SOHO_DEV_PRIVATE_KEY"],
        });
      }
    }
  });

// ─── Loader ───────────────────────────────────────────────────────────
function loadConfig() {
  require("dotenv").config();

  const result = envSchema.safeParse(process.env);
  if (!result.success) {
    const messages = result.error.issues
      .map((i) => `  • ${i.path.join(".")}: ${i.message}`)
      .join("\n");
    console.error(`\n❌ Configuration error(s):\n${messages}\n`);
    process.exit(1);
  }

  const env = result.data;
  const network = CHAIN_ID_MAP[env.CHAIN_ID];
  const addresses = CONTRACT_ADDRESSES[env.CHAIN_ID];

  if (!network.isTestnet && (!addresses.creditor || !addresses.usdc)) {
    console.error(
      "❌ Mainnet contract addresses are not yet configured. Deploy contracts first.",
    );
    process.exit(1);
  }

  return Object.freeze({
    rpcUrl: env.RPC_URL,
    chainId: env.CHAIN_ID,
    network,
    addresses,
    signerProvider: env.SIGNER_PROVIDER,
    walletSignerServiceUrl: env.WALLET_SIGNER_SERVICE_URL || null,
    signerServiceAuthToken: env.SIGNER_SERVICE_AUTH_TOKEN || null,
    sohoApiUrl: env.SOHO_API_URL || null,
    devPrivateKey: env.SOHO_DEV_PRIVATE_KEY || null,
    usdcDecimals: USDC_DECIMALS,
  });
}

module.exports = {
  NETWORKS,
  CHAIN_ID_MAP,
  CONTRACT_ADDRESSES,
  USDC_DECIMALS,
  SignerProvider,
  loadConfig,
};
```

### src/signer/index.js

```javascript
"use strict";

const { SignerProvider } = require("../config");
const { signEip712Remote, sendTxRemote } = require("./remote");
const { createLocalWallet, signEip712Local } = require("./local");
const { ethers } = require("ethers");

/**
 * Factory — returns a unified wallet-signer interface.
 *
 * The signer is ALWAYS user/operator-controlled. SoHo is credit-only;
 * it never participates in signing.
 *
 * Interface:
 *   { signEip712(typedData) → signature, getAddress() → address, provider?, sendTx? }
 */
function createSigner(config) {
  if (config.signerProvider === SignerProvider.WALLET_SIGNER_REMOTE) {
    return {
      type: "remote",
      async signEip712(typedData) {
        return signEip712Remote(config, typedData);
      },
      async getAddress() {
        throw new Error(
          "getAddress() is not available for WALLET_SIGNER_REMOTE. " +
            "Pass the payer address explicitly or add a /address endpoint to your wallet signing service.",
        );
      },
      async sendTx(txData) {
        return sendTxRemote(config, txData);
      },
    };
  }

  // LOCAL_PRIVATE_KEY — dev-only, gated by config validation
  const wallet = createLocalWallet(config);
  const provider = new ethers.JsonRpcProvider(config.rpcUrl);

  return {
    type: "local",
    wallet,
    provider,
    async signEip712(typedData) {
      return signEip712Local(wallet, typedData);
    },
    async getAddress() {
      return wallet.address;
    },
  };
}

module.exports = { createSigner };
```

### src/signer/local.js

```javascript
"use strict";

const { ethers } = require("ethers");

/**
 * Local private-key signer — DEV / TESTNET ONLY.
 *
 * This key belongs to the user or agent operator, NOT to SoHo.
 * SoHo never custodies, generates, or controls signing keys.
 *
 * Uses SOHO_DEV_PRIVATE_KEY from env. Config validation in config.js
 * ensures this path is only reachable on testnets (or with the explicit
 * DEV_ALLOW_LOCAL_KEY=YES override, which is strongly discouraged for
 * mainnet).
 */
function createLocalWallet(config) {
  if (!config.devPrivateKey) {
    throw new Error("SOHO_DEV_PRIVATE_KEY is not set");
  }
  const provider = new ethers.JsonRpcProvider(config.rpcUrl);
  return new ethers.Wallet(config.devPrivateKey, provider);
}

async function signEip712Local(wallet, { domain, types, message }) {
  return wallet.signTypedData(domain, types, message);
}

module.exports = { createLocalWallet, signEip712Local };
```

### src/signer/remote.js

```javascript
"use strict";

/**
 * Wallet Signer — Remote (user/operator-controlled)
 *
 * Delegates EIP-712 signing and (optionally) tx broadcast to an external
 * wallet service owned by the user or agent operator. Examples:
 *   - Turnkey, Privy, Fireblocks, or any MPC / HSM provider
 *   - A self-hosted signing service
 *
 * SoHo does NOT provide this service. SoHo is a credit layer only — it
 * never custodies keys, holds key shards, or produces signatures.
 *
 * Expected API:
 *   POST {WALLET_SIGNER_SERVICE_URL}/sign-eip712  → { signature }
 *   POST {WALLET_SIGNER_SERVICE_URL}/send-tx       → { txHash }  (optional)
 */

function _headers(config) {
  const h = { "Content-Type": "application/json" };
  if (config.signerServiceAuthToken) {
    h["Authorization"] = `Bearer ${config.signerServiceAuthToken}`;
  }
  return h;
}

async function signEip712Remote(config, { domain, types, message }) {
  const url = `${config.walletSignerServiceUrl}/sign-eip712`;

  const res = await fetch(url, {
    method: "POST",
    headers: _headers(config),
    body: JSON.stringify({ domain, types, message }),
  });

  if (!res.ok) {
    const body = await res.text().catch(() => "");
    throw new Error(
      `Wallet signer returned ${res.status}: ${body || res.statusText}`,
    );
  }

  const { signature } = await res.json();
  if (!signature) {
    throw new Error("Wallet signer did not return a signature");
  }
  return signature;
}

async function sendTxRemote(config, txData) {
  const url = `${config.walletSignerServiceUrl}/send-tx`;

  const res = await fetch(url, {
    method: "POST",
    headers: _headers(config),
    body: JSON.stringify(txData),
  });

  if (!res.ok) {
    const body = await res.text().catch(() => "");
    throw new Error(
      `Wallet signer send-tx returned ${res.status}: ${body || res.statusText}`,
    );
  }

  const { txHash } = await res.json();
  if (!txHash) {
    throw new Error("Wallet signer send-tx did not return a txHash");
  }
  return txHash;
}

module.exports = { signEip712Remote, sendTxRemote };
```

