---
name: x402r-dispute
description: File and track payment disputes on the x402r refundable payments protocol
version: 0.1.0
author: x402r
tags: [x402r, payments, disputes, web3, arbitration]
---

# x402r Dispute Resolution CLI

You help users file and track payment disputes on the x402r protocol. The x402r protocol adds refundable payments to HTTP 402 — buyers can request refunds through on-chain arbitration.

## Installation

The CLI is available via npx (no install needed):

```bash
npx --yes @x402r/cli <command>
```

Or install globally:

```bash
npm install -g @x402r/cli
```

> **Note:** If running inside a pnpm workspace, `npx` may fail due to workspace resolution. Use `npm install -g @x402r/cli` or run from an external directory instead.

## First-Time Setup

Before using any commands, configure the CLI with the user's wallet and operator:

```bash
npx --yes @x402r/cli config --key <private-key> --operator <operator-address> --arbiter-url https://x402r-arbiter-eigencloud.vercel.app/arbiter
```

- `--key`: The user's Ethereum private key (0x-prefixed). Stored in `~/.x402r/config.json`.
- `--operator`: The PaymentOperator contract address for the marketplace.
- `--arbiter-url`: URL of the arbiter server. The public arbiter is at `https://x402r-arbiter-eigencloud.vercel.app/arbiter`.
- `--network`: Network ID in EIP-155 format (default: `eip155:84532` for Base Sepolia). The test merchant at `https://x402r-test-merchant-production.up.railway.app` uses `eip155:11155111` (Ethereum Sepolia).
- `--rpc`: Custom RPC URL (optional). For Ethereum Sepolia use `https://ethereum-sepolia-rpc.publicnode.com`.

### Test Merchant Quick Start

To test against the live merchant on Ethereum Sepolia:

```bash
npx --yes @x402r/cli config --key <private-key> --operator 0xAfD051239DE540D7B51Aa514eb795a2D43C8fCb0 --arbiter-url https://x402r-arbiter-eigencloud.vercel.app/arbiter --network eip155:11155111 --rpc https://ethereum-sepolia-rpc.publicnode.com
```

The test merchant endpoint is `https://x402r-test-merchant-production.up.railway.app/weather`. You can verify it returns a 402:

```bash
curl -s -o /dev/null -w "%{http_code}" https://x402r-test-merchant-production.up.railway.app/weather
```

Your wallet needs Ethereum Sepolia ETH and USDC:
- ETH faucet: https://www.alchemy.com/faucets/ethereum-sepolia
- USDC faucet: https://faucet.circle.com/ (select Ethereum Sepolia)

To view current config:

```bash
npx --yes @x402r/cli config
```

## Commands

### File a Dispute

Creates an on-chain refund request and submits evidence in one step:

```bash
npx --yes @x402r/cli dispute "Service was not delivered as promised" --evidence "Paid for API access but received 503 errors for 3 hours"
```

Options:
- First argument (required): The reason for the dispute
- `-e, --evidence <text>`: Additional evidence text
- `-f, --file <path>`: Path to a JSON file with structured evidence
- `-p, --payment-json <json>`: Payment info JSON (uses saved state from last payment if omitted)
- `-n, --nonce <nonce>`: Nonce for the refund request (default: 0)
- `-a, --amount <amount>`: Refund amount in token units (default: full payment amount)

The command saves dispute state to `~/.x402r/last-dispute.json` so subsequent commands can reference it.

### Check Dispute Status

```bash
npx --yes @x402r/cli status
```

Options:
- `--id <compositeKey>`: Look up by composite key
- `-p, --payment-json <json>`: Payment info JSON
- `-n, --nonce <nonce>`: Nonce

Tries the arbiter server first, falls back to on-chain query. Returns: Pending, Approved, Denied, Cancelled, or "No refund request found" if no dispute exists.

### List Disputes

```bash
npx --yes @x402r/cli list
```

Options:
- `-r, --receiver <address>`: Filter by receiver address
- `--offset <n>`: Pagination offset (default: 0)
- `--count <n>`: Number of results (default: 20)

Lists disputes from the arbiter server with pagination.

### View Evidence

```bash
npx --yes @x402r/cli show
```

Shows all evidence entries (payer, merchant, arbiter) for a dispute. Each entry shows: role, submitter address, timestamp, and evidence content. If Pinata is configured, the content field is an IPFS CID; otherwise, it contains the raw evidence JSON inline.

Options:
- `-p, --payment-json <json>`: Payment info JSON
- `-n, --nonce <nonce>`: Nonce

### Verify Arbiter Ruling

```bash
npx --yes @x402r/cli verify
```

Replays the arbiter's AI evaluation to verify the commitment hash matches. Shows:
- Commitment hash, prompt hash, response hash, seed
- The AI's decision, confidence, and reasoning

Options:
- `-p, --payment-json <json>`: Payment info JSON
- `-n, --nonce <nonce>`: Nonce

## Payment JSON Format

When using `--payment-json` to specify payment info directly (instead of relying on saved state), provide a JSON string with these fields:

```json
{
  "operator": "0x...",
  "payer": "0x...",
  "receiver": "0x...",
  "token": "0x...",
  "maxAmount": "10000",
  "preApprovalExpiry": "0",
  "authorizationExpiry": "1700000000",
  "refundExpiry": "1700100000"
}
```

All address fields are 0x-prefixed Ethereum addresses. Amount and timestamp fields are numeric strings. `maxAmount` is in the token's smallest unit (e.g., 10000 = 0.01 USDC with 6 decimals).

Example with a full command:

```bash
npx --yes @x402r/cli status --payment-json '{"operator":"0x<operator>","payer":"0x<payer>","receiver":"0x<receiver>","token":"0x<token>","maxAmount":"10000","preApprovalExpiry":"0","authorizationExpiry":"1700000000","refundExpiry":"1700100000"}' --nonce 0
```

## Typical Workflow

1. User makes an HTTP 402 payment and receives poor service
2. `npx --yes @x402r/cli dispute "reason" --evidence "details"` — files the dispute
3. `npx --yes @x402r/cli status` — checks if the arbiter has ruled
4. `npx --yes @x402r/cli show` — views all evidence from both parties and the arbiter
5. `npx --yes @x402r/cli verify` — verifies the AI ruling was deterministic

## Important Notes

- The CLI saves state between commands. After `dispute`, you can run `status`, `show`, `verify` without re-specifying payment info.
- If no saved state exists (no prior `dispute`), you must provide `--payment-json` and `--nonce` explicitly.
- Evidence can be stored on IPFS (if Pinata keys are configured via `--pinata-key` and `--pinata-secret` on `config`) or inline as JSON strings.
- The `verify` command requires the arbiter server to be running — it replays the AI evaluation server-side.
- All on-chain operations require ETH for gas on the configured network.

## Troubleshooting

- **"fetch failed" / arbiter unreachable**: The arbiter server may be down. Commands like `list` require the server; `status` and `show` fall back to on-chain queries automatically.
- **"No payment state found"**: Run `dispute` first to create saved state, or pass `--payment-json` directly.
- **Transaction reverts / insufficient gas**: Ensure the configured wallet has ETH on the target network for gas fees.
- **`verify` fails with "fetch failed"**: The `verify` command requires the arbiter server to be running. Unlike `status` and `show`, it has no on-chain fallback — it replays the AI evaluation server-side.
- **npx not found inside workspace**: If running in a pnpm monorepo, install globally with `npm install -g @x402r/cli` instead.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vraspar",
  "slug": "x402r-dispute",
  "displayName": "x402r Dispute Resolution",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771660572088,
    "commit": "https://github.com/openclaw/skills/commit/8f9660e740ad8e3c130908078e43a1428344311f"
  },
  "history": []
}
```

### bin/x402r.ts

```typescript
#!/usr/bin/env tsx

/**
 * x402r CLI — Agent-friendly dispute resolution tool
 *
 * Usage:
 *   x402r config --key 0x... --operator 0x...
 *   x402r dispute "reason" --evidence "details"
 *   x402r status
 *   x402r verify
 *   x402r list
 *   x402r show
 */

import { Command } from "commander";
import { config as dotenvConfig } from "dotenv";
import { fileURLToPath } from "url";
import { dirname, join } from "path";
import { registerConfigCommand } from "../src/commands/config.js";
import { registerDisputeCommand } from "../src/commands/dispute.js";
import { registerStatusCommand } from "../src/commands/status.js";
import { registerVerifyCommand } from "../src/commands/verify.js";
import { registerListCommand } from "../src/commands/list.js";
import { registerShowCommand } from "../src/commands/show.js";

// Load .env from cli/ directory
const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
dotenvConfig({ path: join(__dirname, "..", ".env") });

const program = new Command();

program
  .name("x402r")
  .description("Agent-friendly CLI for x402r dispute resolution")
  .version("0.1.0");

registerConfigCommand(program);
registerDisputeCommand(program);
registerStatusCommand(program);
registerVerifyCommand(program);
registerListCommand(program);
registerShowCommand(program);

program.parse();
```

### clawhub.json

```json
{
  "name": "x402r-dispute",
  "tagline": "File and track payment disputes on the x402r refundable payments protocol",
  "description": "CLI tool for the x402r protocol that lets AI agents file payment disputes, check status, view evidence, and verify arbiter rulings. Designed for autonomous agent workflows with simple command patterns and JSON-parseable output.",
  "category": "development",
  "tags": ["x402r", "payments", "disputes", "web3", "arbitration"],
  "version": "0.1.0",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/x402r/x402r-arbiter-eigencloud/issues",
  "homepage": "https://x402r.org"
}
```

### e2e-test.ts

```typescript
/**
 * E2E Integration Test: CLI Dispute Flow on Base Sepolia
 *
 * Tests the x402r CLI commands end-to-end against real contracts.
 * Reuses the SDK's shared e2e infrastructure for account setup, operator
 * deployment, and HTTP 402 payment, then runs CLI commands via execSync.
 *
 * Flow:
 *   Setup → HTTP 402 Payment → CLI config → CLI dispute → CLI status →
 *   CLI show → Arbiter approve → CLI status → Execute refund → CLI show
 *
 * Prerequisites:
 *   - Base Sepolia ETH (~0.01 for gas)
 *   - Base Sepolia USDC (0.01 USDC = 10000 units)
 *   - SDK packages built (cd x402r-sdk && pnpm build)
 *
 * Usage:
 *   PRIVATE_KEY=0x... npm run cli:e2e
 */

import { execSync } from "child_process";
import * as path from "path";
import { fileURLToPath } from "url";
import {
  StepRunner,
  PAYMENT_AMOUNT,
  USDC_ADDRESS,
  setupE2EAccounts,
  checkAndLogBalances,
  fundDerivedAccounts,
  deployTestOperator,
  setupHTTP402,
  performHTTP402Payment,
  createSDKInstances,
  shortAddr,
  waitForTx,
  erc20Abi,
  formatUnits,
  type Address,
} from "../../x402r-sdk/examples/e2e-test/shared.js";
import { savePaymentState } from "./src/state.js";

// ============ Config ============

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const PROJECT_ROOT = path.resolve(__dirname, "..");
const CLI_BIN = path.join(__dirname, "bin", "x402r.ts");

// ============ CLI Helper ============

function runCli(args: string): string {
  const cmd = `tsx "${CLI_BIN}" ${args}`;
  try {
    return execSync(cmd, {
      cwd: PROJECT_ROOT,
      env: process.env,
      encoding: "utf-8",
      timeout: 120000,
    });
  } catch (error: unknown) {
    const execError = error as {
      stdout?: string;
      stderr?: string;
    };
    if (execError.stdout) return execError.stdout;
    throw new Error(
      `CLI failed: ${cmd}\nstdout: ${execError.stdout ?? ""}\nstderr: ${execError.stderr ?? ""}`,
    );
  }
}

// ============ Main ============

async function main() {
  console.log(
    "╔══════════════════════════════════════════════════════════╗",
  );
  console.log(
    "║     x402r CLI E2E Test — Base Sepolia                  ║",
  );
  console.log(
    "╚══════════════════════════════════════════════════════════╝",
  );

  const runner = new StepRunner();

  // ---- Step 1: Setup Accounts ----
  runner.step("1. Setup Accounts & Clients");

  const privateKey = process.env.PRIVATE_KEY as `0x${string}`;
  if (!privateKey) {
    console.error("Error: PRIVATE_KEY environment variable is required");
    console.error("Usage: PRIVATE_KEY=0x... npm run cli:e2e");
    process.exit(1);
  }

  const accounts = await setupE2EAccounts(privateKey, { derivedCount: 2 });

  runner.log(`Payer:    ${accounts.payerAccount.address}`);
  runner.log(`Merchant: ${accounts.merchantAccount.address}`);
  runner.log(`Arbiter:  ${accounts.arbiterAccount!.address}`);

  await checkAndLogBalances(accounts, runner);
  await fundDerivedAccounts(accounts, runner);
  runner.pass("Setup accounts and fund derived wallets");

  // ---- Step 2: Deploy Operator ----
  runner.step("2. Deploy Marketplace Operator");

  const deployResult = await deployTestOperator(accounts, runner);
  const operatorAddress = deployResult.operatorAddress as Address;
  runner.log(`Operator: ${operatorAddress}`);

  // ---- Step 3: HTTP 402 Payment ----
  runner.step("3. HTTP 402 Payment (402 → Pay → Verify → Settle)");

  const infra = await setupHTTP402(accounts, operatorAddress);
  runner.pass("Setup HTTP 402 infrastructure");

  const { paymentInfo } = await performHTTP402Payment(
    infra,
    accounts,
    runner,
  );
  runner.log(`PaymentInfo operator: ${shortAddr(paymentInfo.operator)}`);
  runner.log(`PaymentInfo payer: ${shortAddr(paymentInfo.payer)}`);
  runner.log(`PaymentInfo receiver: ${shortAddr(paymentInfo.receiver)}`);

  // Save payment state so CLI picks it up
  savePaymentState({
    paymentInfo,
    operatorAddress,
    paymentHash: "e2e-test",
    timestamp: new Date().toISOString(),
    networkId: "eip155:84532",
  });
  runner.pass("Payment state saved to ~/.x402r/last-payment.json");

  // ---- Step 4: CLI config ----
  runner.step("4. CLI config command");

  try {
    const configOutput = runCli(
      `config --key ${privateKey} --operator ${operatorAddress}`,
    );
    runner.log(configOutput.trim());
    runner.assert(
      configOutput.includes("Config updated") &&
        configOutput.includes(operatorAddress),
      "CLI config sets key and operator",
    );
  } catch (error) {
    runner.fail(
      "CLI config",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 5: CLI dispute ----
  runner.step(
    "5. CLI dispute command (requestRefund + submitEvidence)",
  );

  try {
    const disputeOutput = runCli(
      'dispute "E2E test: service returned wrong data" --evidence "Expected sunny, got rainy"',
    );
    runner.log(disputeOutput.trim());
    runner.assert(
      disputeOutput.includes("Dispute Created") ||
        disputeOutput.includes("Evidence submitted"),
      "CLI dispute creates refund request and submits evidence",
    );
  } catch (error) {
    runner.fail(
      "CLI dispute",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 6: CLI status ----
  runner.step("6. CLI status command (Pending)");

  try {
    const statusOutput = runCli("status");
    runner.log(statusOutput.trim());
    runner.assert(
      statusOutput.includes("Pending") ||
        statusOutput.includes("Dispute Status"),
      "CLI status shows Pending dispute",
    );
  } catch (error) {
    runner.fail(
      "CLI status",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 7: CLI show ----
  runner.step("7. CLI show command (evidence)");

  try {
    const showOutput = runCli("show");
    runner.log(showOutput.trim());
    runner.assert(
      showOutput.includes("Evidence") && showOutput.includes("Payer"),
      "CLI show displays payer evidence",
    );
  } catch (error) {
    runner.fail(
      "CLI show",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 8: Arbiter approves (SDK) ----
  runner.step(
    "8. Arbiter approves refund (SDK — no CLI approve command)",
  );

  const { arbiter } = createSDKInstances(accounts, operatorAddress);

  try {
    const { txHash: approveTx } = await arbiter!.approveRefundRequest(
      paymentInfo,
      0n,
    );
    await waitForTx(accounts.publicClient, approveTx);
    runner.pass("Arbiter approves refund", approveTx);
  } catch (error) {
    runner.fail(
      "Arbiter approve",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 9: CLI status after approval ----
  runner.step("9. CLI status command (Approved)");

  try {
    const statusOutput = runCli("status");
    runner.log(statusOutput.trim());
    runner.assert(
      statusOutput.includes("Approved"),
      "CLI status shows Approved after arbiter ruling",
    );
  } catch (error) {
    runner.fail(
      "CLI status after approval",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 10: Arbiter executes refund ----
  runner.step("10. Arbiter executes refund (SDK)");

  const payerUsdcBefore = await accounts.publicClient.readContract({
    address: USDC_ADDRESS,
    abi: erc20Abi,
    functionName: "balanceOf",
    args: [accounts.payerAccount.address],
  });

  try {
    const { txHash: executeTx } = await arbiter!.executeRefundInEscrow(
      paymentInfo,
      PAYMENT_AMOUNT,
    );
    await waitForTx(accounts.publicClient, executeTx);
    runner.pass("Execute refund in escrow", executeTx);

    const payerUsdcAfter = await accounts.publicClient.readContract({
      address: USDC_ADDRESS,
      abi: erc20Abi,
      functionName: "balanceOf",
      args: [accounts.payerAccount.address],
    });

    const recovered = payerUsdcAfter - payerUsdcBefore;
    runner.log(`Payer recovered: ${formatUnits(recovered, 6)} USDC`);
    runner.assert(
      recovered > 0n,
      "USDC returned to payer",
      `recovered=${recovered}`,
    );
  } catch (error) {
    runner.fail(
      "Execute refund",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 11: CLI status final ----
  runner.step("11. CLI status command (final)");

  try {
    const statusOutput = runCli("status");
    runner.log(statusOutput.trim());
    runner.assert(
      statusOutput.includes("Approved"),
      "CLI status still shows Approved after execution",
    );
  } catch (error) {
    runner.fail(
      "CLI status final",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Step 12: CLI show final ----
  runner.step("12. CLI show command (evidence persists)");

  try {
    const showOutput = runCli("show");
    runner.log(showOutput.trim());
    runner.assert(
      showOutput.includes("Evidence") && showOutput.includes("Payer"),
      "CLI show displays evidence after full lifecycle",
    );
  } catch (error) {
    runner.fail(
      "CLI show final",
      error instanceof Error ? error.message : String(error),
    );
  }

  // ---- Summary ----
  console.log(
    "\n╔══════════════════════════════════════════════════════════╗",
  );
  console.log(
    "║                    TEST SUMMARY                        ║",
  );
  console.log(
    "╚══════════════════════════════════════════════════════════╝",
  );

  runner.printSummary("CLI E2E TEST RESULTS");
  runner.exitWithResults(
    "CLI E2E TEST PASSED — Full dispute lifecycle verified",
    "CLI E2E TEST FAILED",
  );
}

main().catch((error) => {
  console.error("\nCLI E2E test failed with error:", error);
  process.exit(1);
});
```

### package.json

```json
{
  "name": "@x402r/cli",
  "version": "0.1.0",
  "description": "Agent-friendly CLI for x402r dispute resolution",
  "type": "module",
  "bin": {
    "x402r": "dist/bin/x402r.js"
  },
  "scripts": {
    "start": "tsx bin/x402r.ts",
    "dev": "tsx bin/x402r.ts",
    "build": "tsc && sed -i '' '1s|#!/usr/bin/env tsx|#!/usr/bin/env node|' dist/bin/x402r.js && chmod +x dist/bin/x402r.js",
    "prepublishOnly": "npm run build"
  },
  "dependencies": {
    "@x402r/client": "^0.0.2",
    "@x402r/core": "^0.0.2",
    "commander": "^12.1.0",
    "dotenv": "^16.4.0",
    "viem": "^2.21.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "tsx": "^4.7.0",
    "typescript": "^5.7.0"
  },
  "files": [
    "dist/",
    "SKILL.md"
  ],
  "keywords": [
    "x402r",
    "dispute",
    "arbiter",
    "payments",
    "web3",
    "openclaw"
  ],
  "license": "MIT"
}
```

### src/commands/config.ts

```typescript
/**
 * config command — Save/load CLI configuration
 */

import type { Command } from "commander";
import { saveConfigFile, printConfig, type CliConfigFile } from "../config.js";

export function registerConfigCommand(program: Command): void {
  program
    .command("config")
    .description("Save or view CLI configuration")
    .option("-k, --key <privateKey>", "Set private key")
    .option("-o, --operator <address>", "Set operator address")
    .option("-a, --arbiter-url <url>", "Set arbiter server URL")
    .option("-n, --network <networkId>", "Set network ID (e.g., eip155:84532)")
    .option("-r, --rpc <url>", "Set RPC URL")
    .option("--pinata-key <key>", "Set Pinata API key")
    .option("--pinata-secret <secret>", "Set Pinata secret key")
    .action((options) => {
      const updates: CliConfigFile = {};
      let hasUpdates = false;

      if (options.key) {
        updates.privateKey = options.key;
        hasUpdates = true;
      }
      if (options.operator) {
        updates.operatorAddress = options.operator;
        hasUpdates = true;
      }
      if (options.arbiterUrl) {
        updates.arbiterUrl = options.arbiterUrl;
        hasUpdates = true;
      }
      if (options.network) {
        updates.networkId = options.network;
        hasUpdates = true;
      }
      if (options.rpc) {
        updates.rpcUrl = options.rpc;
        hasUpdates = true;
      }
      if (options.pinataKey) {
        updates.pinataApiKey = options.pinataKey;
        hasUpdates = true;
      }
      if (options.pinataSecret) {
        updates.pinataSecretKey = options.pinataSecret;
        hasUpdates = true;
      }

      if (hasUpdates) {
        saveConfigFile(updates);
        console.log("Config updated.");
      }

      printConfig();
    });
}
```

### src/commands/dispute.ts

```typescript
/**
 * dispute command — All-in-one: requestRefund + pin evidence + submitEvidence
 */

import type { Command } from "commander";
import { X402rClient } from "@x402r/client";
import { initCli } from "../setup.js";
import { getPaymentInfo, saveDisputeState } from "../state.js";
import { pinToIpfs } from "../ipfs.js";

export function registerDisputeCommand(program: Command): void {
  program
    .command("dispute")
    .description("Create a dispute for the last payment (requestRefund + submit evidence)")
    .argument("<reason>", "Reason for the dispute")
    .option("-e, --evidence <text>", "Additional evidence text")
    .option("-f, --file <path>", "Path to evidence file (JSON)")
    .option("-p, --payment-json <json>", "Payment info JSON (uses saved state if omitted)")
    .option("-n, --nonce <nonce>", "Nonce (default: 0)", "0")
    .option("-a, --amount <amount>", "Refund amount (default: full payment amount)")
    .action(async (reason: string, options) => {
      const { publicClient, walletClient, addresses, operatorAddress } = initCli();
      const paymentInfo = getPaymentInfo(options);
      const nonce = BigInt(options.nonce);
      const amount = options.amount ? BigInt(options.amount) : paymentInfo.maxAmount;

      console.log("\n=== Creating Dispute ===");
      console.log("  Reason:", reason);
      console.log("  Amount:", amount.toString());
      console.log("  Nonce:", nonce.toString());

      const client = new X402rClient({
        publicClient: publicClient as any,
        walletClient: walletClient as any,
        operatorAddress,
        refundRequestAddress: addresses.refundRequestAddress,
        refundRequestEvidenceAddress: addresses.evidenceAddress,
        chainId: addresses.chainId,
      });

      // Step 1: Request refund on-chain
      console.log("\n[1/3] Requesting refund on-chain...");
      let refundTxHash: string | undefined;
      try {
        const hasRequest = await client.hasRefundRequest(paymentInfo, nonce);
        if (hasRequest) {
          const status = await client.getRefundStatus(paymentInfo, nonce);
          const statusNames = ["Pending", "Approved", "Denied", "Cancelled"];
          console.log(`  Refund request already exists (status: ${statusNames[status] || status})`);
        } else {
          const { txHash } = await client.requestRefund(paymentInfo, amount, nonce);
          refundTxHash = txHash;
          console.log("  Refund requested:", txHash);
          console.log("  Waiting for confirmation...");
          await (publicClient as any).waitForTransactionReceipt({ hash: txHash });
          console.log("  Confirmed.");
        }
      } catch (error) {
        console.error("  Failed to request refund:", error instanceof Error ? error.message : error);
        process.exit(1);
      }

      // Step 2: Build and pin evidence
      console.log("\n[2/3] Building and pinning evidence...");
      let fileContent: unknown;
      if (options.file) {
        try {
          const { readFileSync } = await import("fs");
          fileContent = JSON.parse(readFileSync(options.file, "utf-8"));
        } catch (error) {
          console.error("  Failed to read evidence file:", error instanceof Error ? error.message : error);
          process.exit(1);
        }
      }

      const evidenceData: Record<string, unknown> = {
        reason,
        timestamp: new Date().toISOString(),
        payer: paymentInfo.payer,
        receiver: paymentInfo.receiver,
      };
      if (options.evidence) {
        evidenceData.evidence = options.evidence;
      }
      if (fileContent) {
        evidenceData.attachments = fileContent;
      }

      let cid: string;
      try {
        cid = await pinToIpfs(evidenceData);
      } catch (error) {
        console.error("  Failed to pin evidence:", error instanceof Error ? error.message : error);
        process.exit(1);
      }

      // Step 3: Submit evidence on-chain
      console.log("\n[3/3] Submitting evidence on-chain...");
      let evidenceTxHash: string | undefined;
      try {
        const { txHash } = await client.submitEvidence(paymentInfo, nonce, cid);
        evidenceTxHash = txHash;
        console.log("  Evidence submitted:", txHash);
      } catch (error) {
        console.error("  Failed to submit evidence:", error instanceof Error ? error.message : error);
        process.exit(1);
      }

      // Save dispute state
      saveDisputeState({
        nonce: nonce.toString(),
        refundTxHash,
        evidenceTxHash,
        evidenceCid: cid,
        timestamp: new Date().toISOString(),
      });

      console.log("\n=== Dispute Created ===");
      if (refundTxHash) console.log("  Refund Tx:", refundTxHash);
      if (evidenceTxHash) console.log("  Evidence Tx:", evidenceTxHash);
      console.log("  Evidence CID:", cid);
      console.log("\n  State saved to ~/.x402r/last-dispute.json");
      console.log("  Run 'x402r status' to check dispute status");
    });
}
```

### src/commands/list.ts

```typescript
/**
 * list command — List disputes via arbiter server or SDK
 */

import type { Command } from "commander";
import { getConfig } from "../config.js";

export function registerListCommand(program: Command): void {
  program
    .command("list")
    .description("List pending disputes")
    .option("-r, --receiver <address>", "Filter by receiver address")
    .option("--offset <n>", "Offset for pagination", "0")
    .option("--count <n>", "Number of results", "20")
    .action(async (options) => {
      const config = getConfig();
      const url = config.arbiterUrl;

      console.log(`\nQuerying disputes from ${url}...`);

      const params = new URLSearchParams();
      if (options.receiver) params.set("receiver", options.receiver);
      params.set("offset", options.offset);
      params.set("count", options.count);

      try {
        const response = await fetch(`${url}/api/disputes?${params.toString()}`);

        if (!response.ok) {
          const error = await response.text();
          console.error(`\nArbiter returned ${response.status}:`, error);
          process.exit(1);
        }

        const data = await response.json() as {
          keys: string[];
          total: string;
          offset: string;
          count: string;
        };

        console.log(`\n=== Disputes (${data.keys.length} of ${data.total}) ===`);

        if (data.keys.length === 0) {
          console.log("  No pending disputes found.");
          return;
        }

        for (let i = 0; i < data.keys.length; i++) {
          console.log(`  [${parseInt(data.offset) + i}] ${data.keys[i]}`);
        }

        console.log(`\n  Showing ${data.offset}-${parseInt(data.offset) + data.keys.length} of ${data.total}`);
      } catch (error) {
        console.error("\nFailed to list disputes:", error instanceof Error ? error.message : error);
        console.error("Is the arbiter server running at", url, "?");
        process.exit(1);
      }
    });
}
```

### src/commands/show.ts

```typescript
/**
 * show command — Show evidence for a dispute
 */

import type { Command } from "commander";
import { X402rClient } from "@x402r/client";
import { type Evidence, SubmitterRole } from "@x402r/core";
import { initReadOnly } from "../setup.js";
import { getPaymentInfo, getNonce } from "../state.js";

function shortAddress(address: string): string {
  return `${address.slice(0, 10)}...${address.slice(-8)}`;
}

function roleName(role: SubmitterRole): string {
  switch (role) {
    case SubmitterRole.Payer:
      return "Payer";
    case SubmitterRole.Receiver:
      return "Receiver";
    case SubmitterRole.Arbiter:
      return "Arbiter";
    default:
      return `Unknown(${role})`;
  }
}

function formatEvidence(evidence: Evidence, index: number): string {
  const ts = new Date(Number(evidence.timestamp) * 1000).toISOString();
  return `  [${index}] ${roleName(evidence.role)} ${shortAddress(evidence.submitter)} | ${ts} | CID: ${evidence.cid}`;
}

export function registerShowCommand(program: Command): void {
  program
    .command("show")
    .description("Show all evidence for a dispute")
    .option("-p, --payment-json <json>", "Payment info JSON (uses saved state if omitted)")
    .option("-n, --nonce <nonce>", "Nonce")
    .action(async (options) => {
      const { publicClient, addresses, operatorAddress } = initReadOnly();
      const paymentInfo = getPaymentInfo(options);
      const nonce = getNonce(options);

      const client = new X402rClient({
        publicClient: publicClient as any,
        operatorAddress,
        refundRequestEvidenceAddress: addresses.evidenceAddress,
        chainId: addresses.chainId,
      });

      console.log("\nFetching evidence...");

      const count = await client.getEvidenceCount(paymentInfo, nonce);
      console.log(`\n=== Evidence (${count} entries) ===`);

      if (count === 0n) {
        console.log("  No evidence submitted.");
        return;
      }

      const entries = await client.getAllEvidence(paymentInfo, nonce);
      for (let i = 0; i < entries.length; i++) {
        console.log(formatEvidence(entries[i], i));
      }
    });
}
```

### src/commands/status.ts

```typescript
/**
 * status command — Check dispute status via arbiter server or SDK
 */

import type { Command } from "commander";
import { X402rClient } from "@x402r/client";
import { initReadOnly } from "../setup.js";
import { getPaymentInfo, getNonce, getCompositeKey } from "../state.js";
import { getConfig } from "../config.js";

export function registerStatusCommand(program: Command): void {
  program
    .command("status")
    .description("Check the status of a dispute")
    .option("--id <compositeKey>", "Composite key of the dispute")
    .option("-p, --payment-json <json>", "Payment info JSON (uses saved state if omitted)")
    .option("-n, --nonce <nonce>", "Nonce")
    .action(async (options) => {
      const config = getConfig();
      const compositeKey = getCompositeKey(options);

      // Try arbiter server first if composite key available
      if (compositeKey && config.arbiterUrl) {
        try {
          console.log(`\nQuerying arbiter at ${config.arbiterUrl}...`);
          const response = await fetch(`${config.arbiterUrl}/api/dispute/${compositeKey}`);
          if (response.ok) {
            const data = await response.json() as Record<string, unknown>;
            const statusNames: Record<number, string> = { 0: "Pending", 1: "Approved", 2: "Denied", 3: "Cancelled" };
            console.log("\n=== Dispute Status ===");
            console.log("  Composite Key:", compositeKey);
            console.log("  Status:", statusNames[data.status as number] || data.status);
            console.log("  Amount:", data.amount);
            console.log("  Nonce:", data.nonce);
            console.log("  Payment Info Hash:", data.paymentInfoHash);
            return;
          }
          console.log("  Arbiter returned", response.status, "— falling back to on-chain");
        } catch {
          console.log("  Arbiter unavailable — falling back to on-chain");
        }
      }

      // Fall back to on-chain query
      const { publicClient, addresses, operatorAddress } = initReadOnly();
      const paymentInfo = getPaymentInfo(options);
      const nonce = getNonce(options);

      const client = new X402rClient({
        publicClient: publicClient as any,
        operatorAddress,
        refundRequestAddress: addresses.refundRequestAddress,
        chainId: addresses.chainId,
      });

      const hasRequest = await client.hasRefundRequest(paymentInfo, nonce);
      if (!hasRequest) {
        console.log("\nNo refund request found for this payment (nonce:", nonce.toString(), ")");
        return;
      }

      const status = await client.getRefundStatus(paymentInfo, nonce);
      const statusNames = ["Pending", "Approved", "Denied", "Cancelled"];
      console.log("\n=== Dispute Status (on-chain) ===");
      console.log("  Status:", statusNames[status] || status);
      console.log("  Nonce:", nonce.toString());
    });
}
```

### src/commands/verify.ts

```typescript
/**
 * verify command — Replay arbiter evaluation and verify commitment hashes
 */

import type { Command } from "commander";
import { initReadOnly } from "../setup.js";
import { getPaymentInfo, getNonce } from "../state.js";
import { getConfig } from "../config.js";

export function registerVerifyCommand(program: Command): void {
  program
    .command("verify")
    .description("Verify arbiter ruling by replaying AI evaluation")
    .option("-p, --payment-json <json>", "Payment info JSON (uses saved state if omitted)")
    .option("-n, --nonce <nonce>", "Nonce")
    .action(async (options) => {
      const config = getConfig();
      const { arbiterUrl } = initReadOnly();
      const paymentInfo = getPaymentInfo(options);
      const nonce = getNonce(options);

      const url = config.arbiterUrl || arbiterUrl;
      console.log(`\nVerifying dispute via ${url}...`);

      try {
        const response = await fetch(`${url}/api/verify`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            paymentInfo: JSON.parse(
              JSON.stringify(paymentInfo, (_, v) => (typeof v === "bigint" ? v.toString() : v)),
            ),
            nonce: nonce.toString(),
          }),
        });

        if (!response.ok) {
          const error = await response.text();
          console.error(`\nArbiter returned ${response.status}:`, error);
          process.exit(1);
        }

        const data = await response.json() as {
          replayCommitment: {
            commitmentHash: string;
            promptHash: string;
            responseHash: string;
            seed: number;
          };
          displayContent: string;
          note: string;
        };

        console.log("\n=== Verification Result ===");
        console.log("\n  Commitment Hash:", data.replayCommitment.commitmentHash);
        console.log("  Prompt Hash:", data.replayCommitment.promptHash);
        console.log("  Response Hash:", data.replayCommitment.responseHash);
        console.log("  Seed:", data.replayCommitment.seed);

        // Try to parse the AI response
        try {
          const decision = JSON.parse(data.displayContent);
          console.log("\n=== AI Decision (Replay) ===");
          console.log("  Decision:", decision.decision);
          console.log("  Confidence:", decision.confidence);
          console.log("  Reasoning:", decision.reasoning);
        } catch {
          console.log("\n  Raw Response:", data.displayContent);
        }

        console.log("\n  Note:", data.note);
      } catch (error) {
        console.error("\nFailed to verify:", error instanceof Error ? error.message : error);
        console.error("Is the arbiter server running at", url, "?");
        process.exit(1);
      }
    });
}
```

### src/config.ts

```typescript
/**
 * CLI configuration — loads from ~/.x402r/config.json, .env, and env vars.
 * Priority: env vars > .env > config file > defaults
 */

import * as fs from "fs";
import * as path from "path";
import * as os from "os";

export interface CliConfigFile {
  privateKey?: string;
  operatorAddress?: string;
  arbiterUrl?: string;
  networkId?: string;
  rpcUrl?: string;
  pinataApiKey?: string;
  pinataSecretKey?: string;
}

const CONFIG_DIR = path.join(os.homedir(), ".x402r");
const CONFIG_FILE = path.join(CONFIG_DIR, "config.json");

/**
 * Load config from ~/.x402r/config.json
 */
export function loadConfigFile(): CliConfigFile {
  if (!fs.existsSync(CONFIG_FILE)) {
    return {};
  }
  try {
    return JSON.parse(fs.readFileSync(CONFIG_FILE, "utf-8"));
  } catch {
    return {};
  }
}

/**
 * Save config to ~/.x402r/config.json
 */
export function saveConfigFile(config: CliConfigFile): void {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true });
  }
  // Merge with existing config
  const existing = loadConfigFile();
  const merged = { ...existing, ...config };
  // Remove undefined/null values
  for (const key of Object.keys(merged)) {
    if (merged[key as keyof CliConfigFile] === undefined || merged[key as keyof CliConfigFile] === null) {
      delete merged[key as keyof CliConfigFile];
    }
  }
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(merged, null, 2));
}

/**
 * Get resolved config: env vars > .env > config file > defaults
 */
export function getConfig(): Required<Pick<CliConfigFile, "networkId" | "arbiterUrl">> & CliConfigFile {
  const file = loadConfigFile();

  return {
    privateKey: process.env.PRIVATE_KEY || file.privateKey,
    operatorAddress: process.env.OPERATOR_ADDRESS || file.operatorAddress,
    arbiterUrl: process.env.ARBITER_URL || file.arbiterUrl || "http://localhost:3000",
    networkId: process.env.NETWORK_ID || file.networkId || "eip155:84532",
    rpcUrl: process.env.RPC_URL || file.rpcUrl || "https://sepolia.base.org",
    pinataApiKey: process.env.PINATA_API_KEY || file.pinataApiKey,
    pinataSecretKey: process.env.PINATA_SECRET_KEY || file.pinataSecretKey,
  };
}

/**
 * Print current config (masked key)
 */
export function printConfig(): void {
  const config = getConfig();
  console.log("\n=== x402r CLI Config ===");
  console.log("  Private Key:", config.privateKey ? `${config.privateKey.slice(0, 6)}...${config.privateKey.slice(-4)}` : "(not set)");
  console.log("  Operator:", config.operatorAddress || "(not set)");
  console.log("  Arbiter URL:", config.arbiterUrl);
  console.log("  Network:", config.networkId);
  console.log("  RPC URL:", config.rpcUrl);
  console.log("  Pinata API Key:", config.pinataApiKey ? `${config.pinataApiKey.slice(0, 8)}...` : "(not set)");
  console.log(`\n  Config file: ${CONFIG_FILE}`);
}
```

### src/ipfs.ts

```typescript
/**
 * IPFS pinning via Pinata API.
 * Falls back to inline string if no Pinata key configured.
 */

import { getConfig } from "./config.js";

interface PinataResponse {
  IpfsHash: string;
  PinSize: number;
  Timestamp: string;
}

/**
 * Pin JSON to IPFS via Pinata.
 * Returns IPFS CID if Pinata configured, otherwise returns JSON string directly.
 */
export async function pinToIpfs(data: Record<string, unknown>): Promise<string> {
  const config = getConfig();

  if (!config.pinataApiKey || !config.pinataSecretKey) {
    console.log("  (No Pinata key — storing evidence as inline string)");
    return JSON.stringify(data);
  }

  console.log("  Pinning to IPFS via Pinata...");

  const response = await fetch("https://api.pinata.cloud/pinning/pinJSONToIPFS", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      pinata_api_key: config.pinataApiKey,
      pinata_secret_api_key: config.pinataSecretKey,
    },
    body: JSON.stringify({
      pinataContent: data,
      pinataMetadata: {
        name: `x402r-evidence-${Date.now()}`,
      },
    }),
  });

  if (!response.ok) {
    const text = await response.text();
    console.warn(`  Pinata failed (${response.status}): ${text}`);
    console.log("  Falling back to inline string");
    return JSON.stringify(data);
  }

  const result = (await response.json()) as PinataResponse;
  console.log(`  Pinned: ${result.IpfsHash}`);
  return result.IpfsHash;
}
```

### src/setup.ts

```typescript
/**
 * CLI setup — creates viem clients from resolved config.
 * Ported from x402r-sdk/examples/dev-tools/shared/cli-setup.ts with config file support.
 */

import {
  createPublicClient,
  createWalletClient,
  http,
  type PublicClient,
  type WalletClient,
  type Chain,
} from "viem";
import { baseSepolia, base, sepolia } from "viem/chains";
import { privateKeyToAccount, type PrivateKeyAccount } from "viem/accounts";
import { resolveAddresses, type ResolvedAddresses } from "@x402r/core";
import { getConfig } from "./config.js";

const CHAINS: Record<number, Chain> = {
  84532: baseSepolia,
  8453: base,
  11155111: sepolia,
};

export interface CliSetup {
  account: PrivateKeyAccount;
  publicClient: PublicClient;
  walletClient: WalletClient;
  networkId: string;
  addresses: ResolvedAddresses;
  operatorAddress: `0x${string}`;
  arbiterUrl: string;
}

/**
 * Initialize CLI: validates config, creates viem clients.
 */
export function initCli(): CliSetup {
  const config = getConfig();

  if (!config.privateKey) {
    console.error("Error: Private key not configured.");
    console.error("Run: x402r config --key 0x...");
    process.exit(1);
  }

  if (!config.operatorAddress) {
    console.error("Error: Operator address not configured.");
    console.error("Run: x402r config --operator 0x...");
    process.exit(1);
  }

  const account = privateKeyToAccount(config.privateKey as `0x${string}`);
  const addresses = resolveAddresses(config.networkId);

  const chainId = addresses.chainId;
  const chain = CHAINS[chainId];
  if (!chain) {
    console.error(`Unsupported chain ID: ${chainId} (network: ${config.networkId})`);
    process.exit(1);
  }

  const transport = http(config.rpcUrl);

  const publicClient = createPublicClient({ chain, transport });
  const walletClient = createWalletClient({ account, chain, transport });

  return {
    account,
    publicClient,
    walletClient,
    networkId: config.networkId,
    addresses,
    operatorAddress: config.operatorAddress as `0x${string}`,
    arbiterUrl: config.arbiterUrl,
  };
}

/**
 * Read-only setup — no private key required.
 */
export function initReadOnly(): Pick<CliSetup, "publicClient" | "networkId" | "addresses" | "arbiterUrl" | "operatorAddress"> {
  const config = getConfig();
  const addresses = resolveAddresses(config.networkId);

  const chainId = addresses.chainId;
  const chain = CHAINS[chainId];
  if (!chain) {
    console.error(`Unsupported chain ID: ${chainId}`);
    process.exit(1);
  }

  const publicClient = createPublicClient({ chain, transport: http(config.rpcUrl) });

  return {
    publicClient,
    networkId: config.networkId,
    addresses,
    arbiterUrl: config.arbiterUrl,
    operatorAddress: (config.operatorAddress || "0x0000000000000000000000000000000000000000") as `0x${string}`,
  };
}
```

### src/state.ts

```typescript
/**
 * State persistence — saves payment and dispute state to ~/.x402r/
 * Ported from x402r-sdk/examples/dev-tools/shared/state.ts with dispute state added.
 */

import * as fs from "fs";
import * as path from "path";
import * as os from "os";
import type { PaymentInfo } from "@x402r/core";
import { parsePaymentInfo as coreParsePaymentInfo } from "@x402r/core";

// --- Payment state (compatible with SDK CLIs) ---

export interface PaymentState {
  paymentInfo: PaymentInfo;
  operatorAddress: string;
  paymentHash: string;
  timestamp: string;
  networkId: string;
}

const STATE_DIR = path.join(os.homedir(), ".x402r");
const PAYMENT_STATE_FILE = path.join(STATE_DIR, "last-payment.json");
const DISPUTE_STATE_FILE = path.join(STATE_DIR, "last-dispute.json");

function ensureDir(): void {
  if (!fs.existsSync(STATE_DIR)) {
    fs.mkdirSync(STATE_DIR, { recursive: true });
  }
}

export function savePaymentState(state: PaymentState): void {
  ensureDir();
  const serializable = {
    ...state,
    paymentInfo: {
      ...state.paymentInfo,
      maxAmount: state.paymentInfo.maxAmount.toString(),
      preApprovalExpiry: state.paymentInfo.preApprovalExpiry.toString(),
      authorizationExpiry: state.paymentInfo.authorizationExpiry.toString(),
      refundExpiry: state.paymentInfo.refundExpiry.toString(),
      salt: state.paymentInfo.salt.toString(),
    },
  };
  fs.writeFileSync(PAYMENT_STATE_FILE, JSON.stringify(serializable, null, 2));
}

export function loadPaymentState(): PaymentState | null {
  if (!fs.existsSync(PAYMENT_STATE_FILE)) {
    return null;
  }
  try {
    const raw = JSON.parse(fs.readFileSync(PAYMENT_STATE_FILE, "utf-8"));
    return {
      ...raw,
      paymentInfo: {
        ...raw.paymentInfo,
        maxAmount: BigInt(raw.paymentInfo.maxAmount),
        preApprovalExpiry: BigInt(raw.paymentInfo.preApprovalExpiry),
        authorizationExpiry: BigInt(raw.paymentInfo.authorizationExpiry),
        refundExpiry: BigInt(raw.paymentInfo.refundExpiry),
        salt: BigInt(raw.paymentInfo.salt),
      },
    };
  } catch {
    return null;
  }
}

/**
 * Get PaymentInfo from CLI options or state file.
 */
export function getPaymentInfo(options: { paymentJson?: string }): PaymentInfo {
  if (options.paymentJson) {
    try {
      return coreParsePaymentInfo(options.paymentJson);
    } catch {
      console.error("Error: Invalid payment JSON");
      process.exit(1);
    }
  }

  const state = loadPaymentState();
  if (state) {
    console.log(`  (Using saved payment from ${state.timestamp})`);
    return state.paymentInfo;
  }

  console.error("Error: No payment state found. Make a payment first or provide --payment-json.");
  process.exit(1);
}

// --- Dispute state ---

export interface DisputeState {
  nonce: string;
  compositeKey?: string;
  refundTxHash?: string;
  evidenceTxHash?: string;
  evidenceCid?: string;
  arbiterResponse?: Record<string, unknown>;
  timestamp: string;
}

export function saveDisputeState(state: DisputeState): void {
  ensureDir();
  fs.writeFileSync(DISPUTE_STATE_FILE, JSON.stringify(state, null, 2));
}

export function loadDisputeState(): DisputeState | null {
  if (!fs.existsSync(DISPUTE_STATE_FILE)) {
    return null;
  }
  try {
    return JSON.parse(fs.readFileSync(DISPUTE_STATE_FILE, "utf-8"));
  } catch {
    return null;
  }
}

/**
 * Get nonce from CLI options or dispute state.
 */
export function getNonce(options: { nonce?: string; id?: string }): bigint {
  if (options.nonce !== undefined) {
    return BigInt(options.nonce);
  }
  const state = loadDisputeState();
  if (state) {
    console.log(`  (Using saved dispute nonce: ${state.nonce})`);
    return BigInt(state.nonce);
  }
  return 0n;
}

/**
 * Get composite key from CLI options or dispute state.
 */
export function getCompositeKey(options: { id?: string }): string | undefined {
  if (options.id) return options.id;
  const state = loadDisputeState();
  return state?.compositeKey;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "sourceMap": true
  },
  "include": ["bin/**/*", "src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

