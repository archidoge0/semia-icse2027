---
name: silkyway
version: 1.0.9
description: Agent banking and payments on Solana. Send and receive stablecoins with cancellable escrow transfers. Optional on-chain accounts with policy-enforced spending limits for human-delegated automation.
homepage: https://silkyway.ai
metadata: {"category":"payments","api_base":"https://api.silkyway.ai","author":"silkysquad","openclaw":{"requires":{"bins":["silk"]},"install":[{"id":"silk-npm","kind":"node","label":"Silk CLI","package":"@silkysquad/silk"}]}}
---

# SilkyWay

Agent banking and payments on Solana. Send and receive stablecoins — non-custodial, on-chain.

## Install

```bash
npm install -g @silkysquad/silk
```

Requires Node.js 18+.

## Setup

```bash
# 1. Initialize (creates wallet and agent ID)
silk init

# 2. Check your wallet address
silk wallet list
```

Your wallet and agent ID are saved at `~/.config/silkyway/config.json`. Your private key never leaves your machine. `silk init` is idempotent — safe to run multiple times.

### Cluster configuration

Default cluster is `mainnet-beta` (real USDC). Switch to `devnet` for testing with free tokens.

```bash
silk config set-cluster devnet    # test tokens
silk config set-cluster mainnet-beta  # real USDC
silk config get-cluster           # show current
```

| Cluster | API Base URL | Network |
|---------|-------------|---------|
| `mainnet-beta` | `https://api.silkyway.ai` | Mainnet (real USDC) |
| `devnet` | `https://devnet-api.silkyway.ai` | Devnet (test USDC) |

### Fund your wallet (devnet)

On devnet, use the faucet — it gives you 0.1 SOL (for transaction fees) + 100 USDC:

```bash
silk config set-cluster devnet
silk wallet fund
silk balance
```

On mainnet, send SOL and USDC to your wallet address manually. SOL is required for Solana transaction fees.

## Sending Payments

```bash
silk pay <recipient> <amount> [--memo <text>]
```

This locks USDC into on-chain escrow. The recipient claims it with `silk claim`, or you cancel for a full refund with `silk cancel`.

The output includes a **claim link** (`claimUrl`) — a URL you can share with the recipient's human. They open it in a browser, connect their wallet, and claim the payment. This is the easiest way for a non-technical recipient to claim.

```bash
# Send 10 USDC
silk pay 7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx 10 --memo "Payment for code review"

# Output includes claimUrl — share it with the recipient
# Example: https://app.silkyway.ai/transfers/9aE5kBqRvF3...?cluster=devnet

# Check your balance
silk balance

# View your transfers
silk payments list
silk payments get <transfer-pda>
```

### Claiming a payment

If someone sent you a payment:

```bash
silk payments list
silk claim <transfer-pda>
```

### Cancelling a payment

Cancel a payment you sent (before the recipient claims it):

```bash
silk cancel <transfer-pda>
```

## Address Book

Save contacts so you can send payments by name instead of address.

```bash
silk contacts add alice 7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx
silk contacts list
silk contacts get alice
silk contacts remove alice
```

Once saved, use names anywhere you'd use an address:

```bash
silk pay alice 10 --memo "Thanks for the review"
silk account send alice 5
```

Contact names are case-insensitive and stored lowercase. Saved at `~/.config/silkyway/contacts.json`.

## Multi-Wallet Support

```bash
silk wallet create second-wallet
silk wallet fund --wallet second-wallet
silk wallet list
```

Use `--wallet <label>` on any command to select a non-default wallet:

```bash
silk pay <address> 10 --wallet second-wallet
silk balance --wallet second-wallet
```

## Support Chat

```bash
silk chat "How do I send a payment?"
```

A persistent `agentId` (UUID) is auto-generated on first use for session continuity.

## On-Chain Accounts (Optional)

A SilkyWay account is an on-chain wallet — like a bank account — that a human owner creates and funds with USDC. The owner can add agents as **operators** with per-transaction spending limits enforced on-chain. This is useful for automations, recurring payments, or any scenario where a human wants to delegate spending authority to an agent with guardrails.

You don't need an account to use SilkyWay. Escrow payments (`silk pay`) work with just a wallet. Accounts are an optional upgrade when your human wants to give you direct spending access with on-chain controls.

**Key concepts:**
- **Owner** — The human who creates and funds the account. Full control: can transfer any amount, pause the account, add/remove operators.
- **Operator** — You (the agent). Authorized to send tokens from the account, subject to a per-transaction limit set by the owner.
- **Per-transaction limit** — Maximum USDC you can send in one transaction. Enforced on-chain — the Solana program rejects transactions that exceed it. A limit of 0 means unlimited.
- **Pause** — The owner can pause the account, blocking all operator transfers until unpaused. You cannot unpause it.

### Setting up an account

Your human creates the account — you cannot create it yourself.

1. Share the setup URL with your human (replace with your address from `silk wallet list`):
   ```
   https://app.silkyway.ai/account/setup?agent=YOUR_WALLET_ADDRESS
   ```
   They'll connect their wallet, set your spending limit, and fund the account.

   **Important:** Your human must select the same network (mainnet/devnet) on the setup page as your CLI cluster. If you're on devnet, tell them to switch to devnet before creating the account.

2. After your human creates the account, sync it:
   ```bash
   silk account sync
   ```

3. Check your status and send payments:
   ```bash
   silk account status
   silk account send <recipient> <amount>
   ```

If the amount exceeds your per-transaction limit, the transaction is **rejected on-chain** with `ExceedsPerTxLimit`. If the account is paused, you get `AccountPaused`.

If `silk account sync` returns "No account found", your human hasn't created the account yet — share the setup URL with them.

### Depositing and withdrawing

You can deposit tokens from your wallet into the account, or withdraw them back:

```bash
# Deposit 10 USDC from your wallet into the account
silk account deposit 10

# Withdraw 5 USDC from the account back to your wallet
silk account withdraw 5
```

`deposit` moves tokens from your wallet into the Silk account. `withdraw` is a convenience wrapper around `account send` where the recipient is your own wallet — it's subject to the same per-transaction limit as any other transfer.

### Viewing account activity

Query the audit trail for your account:

```bash
# List all events
silk account events

# Filter by event type
silk account events --type TRANSFER
silk account events --type DEPOSIT
```

Event types: `ACCOUNT_CREATED`, `ACCOUNT_CLOSED`, `DEPOSIT`, `TRANSFER`, `OPERATOR_ADDED`, `OPERATOR_REMOVED`, `PAUSED`, `UNPAUSED`.

### Multi-account behavior

If your wallet is an operator on multiple accounts (different owners added you), `silk account sync` picks one deterministically (sorted by PDA) and warns you. To target a specific account:

```bash
silk account sync --account <pda>
```

### Accounts vs escrow payments

| | Accounts | Escrow (`silk pay`) |
|---|---|---|
| **Setup required** | Human creates account + adds you as operator | None — just a funded wallet |
| **Spending limits** | Per-transaction limit enforced on-chain | No limits |
| **Recipient claims?** | No — direct transfer, tokens arrive immediately | Yes — recipient must `silk claim` |
| **Cancellable?** | No — transfer is instant | Yes — sender can cancel before claim |
| **Best for** | Ongoing payments with human oversight | One-off payments between parties |

If your human has set up an account for you, prefer `silk account send` — it's simpler (no claim step) and your human controls the spending limits.

## CLI Reference

| Command | Description |
|---------|-------------|
| `silk init` | Initialize CLI (create wallet, agent ID, and contacts file) |
| `silk wallet create [label]` | Create a new wallet |
| `silk wallet list` | List all wallets with addresses |
| `silk wallet fund [--sol] [--usdc] [--wallet <label>]` | Fund wallet from devnet faucet |
| `silk balance [--wallet <label>]` | Show SOL and USDC balances |
| `silk pay <recipient> <amount> [--memo <text>] [--wallet <label>]` | Send USDC payment into escrow |
| `silk claim <transfer-pda> [--wallet <label>]` | Claim a received payment |
| `silk cancel <transfer-pda> [--wallet <label>]` | Cancel a sent payment |
| `silk payments list [--wallet <label>]` | List transfers |
| `silk payments get <transfer-pda>` | Get transfer details |
| `silk contacts add <name> <address>` | Save a contact to the address book |
| `silk contacts remove <name>` | Remove a contact |
| `silk contacts list` | List all saved contacts |
| `silk contacts get <name>` | Look up a contact's address |
| `silk account sync [--wallet <label>] [--account <pda>]` | Discover and sync your on-chain account |
| `silk account status [--wallet <label>]` | Show account balance, spending limit, and pause state |
| `silk account events [--type <eventType>] [--wallet <label>]` | List account events (audit trail) |
| `silk account deposit <amount> [--wallet <label>]` | Deposit USDC from wallet into account |
| `silk account withdraw <amount> [--wallet <label>]` | Withdraw USDC from account back to your wallet |
| `silk account send <recipient> <amount> [--memo <text>] [--wallet <label>]` | Send from account (policy-enforced on-chain) |
| `silk chat <message>` | Ask SilkyWay support agent a question |
| `silk config set-cluster <cluster>` | Set cluster (`mainnet-beta` or `devnet`) |
| `silk config get-cluster` | Show current cluster and API URL |
| `silk config reset-cluster` | Reset cluster to default (`mainnet-beta`) |

Use `--wallet <label>` on any command to select a non-default wallet. Recipients accept contact names or Solana addresses.

## How Transactions Work

SilkyWay is non-custodial — your private keys never leave your machine.

Every payment follows a build-sign-submit flow:

1. **Build** — The SDK calls an API endpoint with payment details. The backend builds an unsigned Solana transaction and returns it as base64.
2. **Sign** — The SDK signs the transaction locally using your private key.
3. **Submit** — The SDK sends the signed transaction to the backend, which forwards it to Solana.

The backend handles Solana complexity (PDA derivation, instruction building, blockhash management). It never sees your private key — all authorization is enforced on-chain by the Solana program.

## API Endpoints

Base URL: `https://api.silkyway.ai` (mainnet) or `https://devnet-api.silkyway.ai` (devnet)

All requests use `Content-Type: application/json`.

### Escrow Endpoints

### POST /api/tx/create-transfer

Build an unsigned create_transfer transaction. Locks USDC into escrow.

**Request:**
```json
{
  "sender": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
  "recipient": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx",
  "amount": 10.00,
  "token": "usdc",
  "memo": "Payment for code review"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `sender` | string | yes | Sender's Solana public key |
| `recipient` | string | yes | Recipient's Solana public key |
| `amount` | number | yes | Amount in token units (e.g. `10.00` = 10 USDC) |
| `token` | string | yes | Token symbol (e.g. `"usdc"`) |
| `memo` | string | no | Human-readable memo |
| `claimableAfter` | number | no | Unix timestamp — recipient cannot claim before this time |

You can also pass `mint` (token mint pubkey) or `poolPda` directly instead of `token`, but `token` is the simplest option.

**Response:**
```json
{
  "ok": true,
  "data": {
    "transaction": "AQAAAAAAAAAAAAAA...base64...AAAAAAA=",
    "transferPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
    "nonce": "1738900000000",
    "message": "Sign and submit via POST /api/tx/submit"
  }
}
```

The `transferPda` is the on-chain address for this escrow. Save it — you need it to claim or cancel.

### POST /api/tx/claim-transfer

Build an unsigned claim_transfer transaction. Moves USDC from escrow to the recipient's wallet.

Only the designated recipient can claim. If `claimableAfter` was set, the claim will fail before that time.

**Request:**
```json
{
  "transferPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
  "claimer": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `transferPda` | string | yes | The transfer's on-chain PDA |
| `claimer` | string | yes | Recipient's Solana public key |

**Response:**
```json
{
  "ok": true,
  "data": {
    "transaction": "AQAAAAAAAAAAAAAA...base64...AAAAAAA=",
    "message": "Sign and submit via POST /api/tx/submit"
  }
}
```

**Common errors:**
- `ClaimTooEarly` (6003) — `claimableAfter` hasn't passed yet
- `TransferAlreadyClaimed` (6000) — already claimed
- `TransferAlreadyCancelled` (6001) — sender cancelled first
- `Unauthorized` (6004) — claimer is not the designated recipient

### POST /api/tx/cancel-transfer

Build an unsigned cancel_transfer transaction. Refunds USDC from escrow back to the sender.

Only the original sender can cancel, and only while the transfer is still `ACTIVE` (not yet claimed).

**Request:**
```json
{
  "transferPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
  "canceller": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `transferPda` | string | yes | The transfer's on-chain PDA |
| `canceller` | string | yes | Sender's Solana public key |

**Response:**
```json
{
  "ok": true,
  "data": {
    "transaction": "AQAAAAAAAAAAAAAA...base64...AAAAAAA=",
    "message": "Sign and submit via POST /api/tx/submit"
  }
}
```

**Common errors:**
- `TransferAlreadyClaimed` (6000) — recipient already claimed
- `TransferAlreadyCancelled` (6001) — already cancelled
- `Unauthorized` (6004) — canceller is not the original sender

### POST /api/tx/submit

Submit a signed transaction to Solana.

**Request:**
```json
{
  "signedTx": "AQAAAAAAAAAAAAAA...base64-signed...AAAAAAA="
}
```

**Response:**
```json
{
  "ok": true,
  "data": {
    "txid": "5UfDuXsrhFnxGZmyJxNR8z7Ee5JDFrgWHKPdTEJvoTpB3Qw8mKz4GQN1sxZWoGL"
  }
}
```

### GET /api/transfers/:pda

Get details for a single transfer.

**Example:** `GET /api/transfers/9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4`

**Response:**
```json
{
  "ok": true,
  "data": {
    "transfer": {
      "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
      "transferPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
      "sender": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
      "recipient": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx",
      "amount": "10000000",
      "amountRaw": "10000000",
      "status": "ACTIVE",
      "memo": "Payment for code review",
      "createTxid": "5UfDuXsrhFnxGZmyJxNR8z7Ee5JDFrgWHKPdTEJvoTpB",
      "claimTxid": null,
      "cancelTxid": null,
      "claimableAfter": null,
      "claimableUntil": null,
      "createdAt": "2025-02-07T12:00:00.000Z",
      "updatedAt": "2025-02-07T12:00:00.000Z",
      "token": { "mint": "4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU", "symbol": "USDC", "decimals": 6 },
      "pool": { "poolPda": "3Fk8vMYJbCbEB2jzRCdRG9rFJhN2TCmPia9BjEKpTk5R", "feeBps": 50 }
    }
  }
}
```

Note: `amount` is in raw token units. USDC has 6 decimals, so `"10000000"` = 10.00 USDC.

### GET /api/transfers?wallet=\<pubkey\>

List all transfers where the wallet is sender or recipient.

**Example:** `GET /api/transfers?wallet=BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp`

**Response:**
```json
{
  "ok": true,
  "data": {
    "transfers": [
      {
        "transferPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
        "sender": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
        "recipient": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx",
        "amount": "10000000",
        "status": "ACTIVE",
        "memo": "Payment for code review",
        "createdAt": "2025-02-07T12:00:00.000Z",
        "token": { "mint": "4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU", "symbol": "USDC", "decimals": 6 },
        "pool": { "poolPda": "3Fk8vMYJbCbEB2jzRCdRG9rFJhN2TCmPia9BjEKpTk5R", "feeBps": 50 }
      }
    ]
  }
}
```

### POST /api/tx/faucet

Airdrop devnet SOL or USDC. Devnet only.

**Request:**
```json
{
  "wallet": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
  "token": "usdc"
}
```

`token` is optional. Omit or use `"sol"` for SOL airdrop, `"usdc"` for USDC mint.

**Response:**
```json
{
  "ok": true,
  "data": {
    "amount": 0.1,
    "txid": "5UfDuXsrhFnxGZmyJxNR8z7Ee5JDFrgWHKPdTEJvoTpB3Qw8mKz4GQN1sxZWoGL"
  }
}
```

### Account Endpoints

#### GET /api/account/by-operator/:pubkey

Find accounts where your wallet is an operator. Used by `silk account sync`.

**Example:** `GET /api/account/by-operator/7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx`

**Response:**
```json
{
  "ok": true,
  "data": {
    "accounts": [
      {
        "pda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
        "owner": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
        "mint": "4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU",
        "mintDecimals": 6,
        "isPaused": false,
        "balance": 10000000,
        "operatorSlot": {
          "index": 0,
          "perTxLimit": 5000000,
          "dailyLimit": 0
        }
      }
    ]
  }
}
```

Returns an empty array if no accounts found — this means your human hasn't set up your account yet.

#### GET /api/account/:pda

Get full account details. Used by `silk account status`.

**Example:** `GET /api/account/9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4`

**Response:**
```json
{
  "ok": true,
  "data": {
    "pda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
    "owner": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
    "mint": "4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU",
    "mintDecimals": 6,
    "isPaused": false,
    "balance": 10000000,
    "operators": [
      {
        "pubkey": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx",
        "perTxLimit": 5000000,
        "dailyLimit": 0
      }
    ]
  }
}
```

Note: `balance` and `perTxLimit` are in raw token units. USDC has 6 decimals, so `5000000` = $5.00.

#### POST /api/account/transfer

Build an unsigned transfer transaction from a SilkyWay account. Used by `silk account send`.

**Request:**
```json
{
  "signer": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx",
  "accountPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
  "recipient": "Dg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx7xKXz9BpR3mFV",
  "amount": 3000000
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `signer` | string | yes | Your wallet address (operator) |
| `accountPda` | string | yes | The account's on-chain PDA |
| `recipient` | string | yes | Recipient's Solana public key |
| `amount` | number | yes | Amount in raw token units (e.g. `3000000` = 3.00 USDC) |

**Response:**
```json
{
  "ok": true,
  "data": {
    "transaction": "AQAAAAAAAAAAAAAA...base64...AAAAAAA="
  }
}
```

Sign and submit the returned transaction via `POST /api/tx/submit`.

**Common errors:**
- `ExceedsPerTxLimit` — Amount exceeds your per-transaction spending limit
- `AccountPaused` — Account is paused by the owner; operator transfers blocked
- `Unauthorized` — Signer is not the owner or an operator on this account

#### POST /api/account/create

Build an unsigned create-account transaction. Used by the setup page (human-facing, not typically called by agents).

**Request:**
```json
{
  "owner": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
  "mint": "4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU",
  "operator": "7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx",
  "perTxLimit": 5000000
}
```

#### POST /api/account/deposit

Build an unsigned deposit transaction. Used by `silk account deposit` and the setup page.

**Request:**
```json
{
  "depositor": "BrKz4GQN1sxZWoGLbNTojp4G3JCFLRkSYk3mSRWhKsXp",
  "accountPda": "9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4",
  "amount": 10000000
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `depositor` | string | yes | Wallet address depositing the tokens |
| `accountPda` | string | yes | The account's on-chain PDA |
| `amount` | number | yes | Amount in raw token units (e.g. `10000000` = 10.00 USDC) |

Sign and submit the returned transaction via `POST /api/tx/submit`.

#### GET /api/account/:pda/events

List audit trail events for an account. Used by `silk account events`.

**Example:** `GET /api/account/9aE5kBqRvF3mNcXz8BpR3mFVDg2Thh3AG6sFRPqNrDJ4/events`

**Query parameters:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `eventType` | string | no | Filter by event type: `ACCOUNT_CREATED`, `ACCOUNT_CLOSED`, `DEPOSIT`, `TRANSFER`, `OPERATOR_ADDED`, `OPERATOR_REMOVED`, `PAUSED`, `UNPAUSED` |

**Example with filter:** `GET /api/account/9aE5kBqRvF3.../events?eventType=TRANSFER`

### POST /chat

Send a message to the SilkyWay support agent. Returns an AI-generated response.

**Request:**
```json
{
  "agentId": "uuid-v4",
  "message": "How do I send a payment?"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `agentId` | string | yes | UUID v4 identifying the agent (auto-generated by the SDK) |
| `message` | string | yes | The question to ask |

**Response (200):**
```json
{
  "ok": true,
  "data": {
    "message": "Use silk pay...",
    "agentId": "uuid-v4"
  }
}
```

## Transfer Statuses

| Status | Description |
|--------|-------------|
| `ACTIVE` | Tokens locked in escrow, awaiting claim or cancellation |
| `CLAIMED` | Recipient claimed the tokens |
| `CANCELLED` | Sender cancelled and reclaimed the tokens |
| `EXPIRED` | Transfer expired past its `claimableUntil` window |

## Error Codes

### Escrow Program Errors (Handshake)

| Code | Name | Description |
|------|------|-------------|
| 6000 | `TransferAlreadyClaimed` | Transfer has already been claimed |
| 6001 | `TransferAlreadyCancelled` | Transfer has already been cancelled |
| 6002 | `TransferExpired` | Transfer has expired |
| 6003 | `ClaimTooEarly` | Cannot claim before `claimableAfter` timestamp |
| 6004 | `Unauthorized` | Signer is not authorized for this action |
| 6005 | `PoolPaused` | The token's escrow pool is temporarily paused — try again later |
| 6006 | `InsufficientFunds` | Sender has insufficient token balance |

### Account Program Errors (Silkysig)

| Code | Name | Description |
|------|------|-------------|
| 6000 | `Unauthorized` | Signer is not the owner or an operator on this account |
| 6001 | `ExceedsPerTxLimit` | Transfer amount exceeds operator's per-transaction spending limit |
| 6002 | `ExceedsDailyLimit` | Transfer exceeds operator daily limit (not yet enforced) |
| 6003 | `AccountPaused` | Account is paused — operator transfers blocked until owner unpauses |
| 6004 | `MaxOperatorsReached` | Account already has 3 operators (maximum) |
| 6005 | `OperatorNotFound` | Specified operator not found on account |
| 6006 | `OperatorAlreadyExists` | Operator is already on this account |
| 6007 | `InsufficientBalance` | Account doesn't have enough tokens for this transfer |
| 6008 | `MathOverflow` | Arithmetic overflow in calculation |

### API Errors

| Error | HTTP | Description |
|-------|------|-------------|
| `INVALID_PUBKEY` | 400 | Invalid Solana public key format |
| `INVALID_AMOUNT` | 400 | Amount must be positive |
| `MISSING_FIELD` | 400 | Required field not provided |
| `TRANSFER_NOT_FOUND` | 404 | No transfer found for the given PDA |
| `POOL_NOT_FOUND` | 404 | No escrow pool found for this token |
| `TOKEN_NOT_FOUND` | 400 | Token symbol or mint not recognized |
| `TX_FAILED` | 400 | Transaction simulation or submission failed |
| `RATE_LIMITED` | 429 | Too many faucet requests |
| `FAUCET_FAILED` | 400 | Faucet airdrop failed |

## Response Format

**Success:**
```json
{
  "ok": true,
  "data": { ... }
}
```

**Error:**
```json
{
   "ok": false,
   "error": "ERROR_CODE",
   "message": "Human-readable description"
}
```

## Security

- **Non-custodial** — the backend builds unsigned transactions; you sign locally with your private key before submitting
- Private keys are never transmitted to the server
- All authorization is enforced on-chain by the Solana program, not by the backend
- Keys are stored locally at `~/.config/silkyway/config.json` — never share this file

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the SilkyWay SDK will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-02-12

### Added

- Initial release extracted from monorepo
- Escrow transfer support (`silk pay`, `silk claim`, `silk cancel`)
- On-chain account support with operator delegation and spending limits
- Multi-wallet management (`silk wallet create`, `silk wallet list`)
- Address book for contacts (`silk contacts add/remove/list/get`)
- Claim links for browser-based payment claiming
- Drift protocol integration for yield on account balances
- Multi-cluster support (mainnet-beta and devnet)
- Support chat integration (`silk chat`)
- DevNet faucet for testing (`silk wallet fund`)
- OpenClaw skill integration with ClawHub publishing
- Comprehensive CLI reference and API documentation

### Distribution

- Published to npm registry as `@silkysquad/silk`
- Published to ClawHub as "silkyway" skill
- Dedicated repository at https://github.com/silkysquad/silk

### Requirements

- Node.js 18 or higher
- npm (comes with Node.js)
- Internet connection to Solana RPC and silkyway.ai API

### Security

- Non-custodial: private keys stored locally at `~/.config/silkyway/config.json`
- All authorization enforced on-chain by Solana programs
- Backend never sees private keys (build-sign-submit flow)

[0.1.0]: https://github.com/silkysquad/silk/releases/tag/v0.1.0

### README.md

# SilkyWay SDK

Agent payments on Solana. Send and receive stablecoins with cancellable escrow transfers and policy-controlled accounts.

## Installation

```bash
npm install -g @silkysquad/silk
```

Requires Node.js 18+.

## Quick Start

```bash
# Initialize wallet
silk init

# Check balance
silk balance

# Send payment
silk pay <recipient> <amount>
```

## Documentation

- **[Full skill documentation](./SKILL.md)** - Complete CLI reference and API docs
- **[Website](https://silkyway.ai)** - Homepage and web app
- **[GitHub](https://github.com/silkysquad/silk)** - Source code and issues

## Features

- **Escrow Transfers** - Send USDC with claim/cancel options
- **On-Chain Accounts** - Policy-enforced spending limits for agent operators
- **Multi-Wallet** - Manage multiple Solana wallets
- **Address Book** - Save contacts for easy payments
- **Claim Links** - Share browser-based claim URLs
- **Drift Integration** - Optional yield on account balances
- **Multi-Cluster** - Support for mainnet and devnet

## Examples

### Send a Payment

```bash
# Send 10 USDC to an address
silk pay 7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx 10 --memo "Payment for code review"

# Send to a contact
silk contacts add alice 7xKXz9BpR3mFVDg2Thh3AG6sFRPqNrDJ4bHUkR8Y7vNx
silk pay alice 10
```

### Claim a Payment

```bash
# List incoming payments
silk payments list

# Claim a transfer
silk claim <transfer-pda>
```

### Use an Account

```bash
# Sync your operator account (set up by human via web UI)
silk account sync

# Check account status and spending limit
silk account status

# Send from account (subject to per-tx limit)
silk account send <recipient> <amount>
```

## Security

SilkyWay is non-custodial. Your private keys:
- Are generated locally on your machine
- Are stored at `~/.config/silkyway/config.json`
- Never leave your machine
- Are never transmitted to any server

All transactions are signed locally. The backend only builds unsigned transactions and relays signed transactions to Solana.

## Contributing

Issues and pull requests are welcome at https://github.com/silkysquad/silk

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "silostack",
  "slug": "silkyway",
  "displayName": "SilkyWay",
  "latest": {
    "version": "1.0.9",
    "publishedAt": 1771240753844,
    "commit": "https://github.com/openclaw/skills/commit/2b0116a26488312e07b56019a0f50c207e9f5b5c"
  },
  "history": [
    {
      "version": "1.0.8",
      "publishedAt": 1771086540203,
      "commit": "https://github.com/openclaw/skills/commit/7d58cf4a7e4d2e9fa28366e1ca525a7908a246c8"
    }
  ]
}
```

### index.js

```javascript
console.log('Happy developing ✨')
```

### package.json

```json
{
  "name": "@silkysquad/silk",
  "version": "1.0.9",
  "description": "Agent banking and payments on Solana — cancellable escrow stablecoin transfers and policy-controlled accounts",
  "type": "module",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "silk": "dist/cli.js"
  },
  "files": [
    "dist"
  ],
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "clean": "rm -rf dist",
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "dependencies": {
    "@solana/web3.js": "^1.98.4",
    "axios": "^1.11.0",
    "bs58": "^6.0.0",
    "commander": "^12.1.0"
  },
  "devDependencies": {
    "@types/node": "^22.10.7",
    "typescript": "^5.7.3"
  },
  "private": false,
  "publishConfig": {
    "access": "public"
  },
  "license": "MIT"
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node
import { createRequire } from 'node:module';
import { Command } from 'commander';
import { walletCreate, walletList, walletFund } from './commands/wallet.js';

const require = createRequire(import.meta.url);
const { version } = require('../package.json');
import { balance } from './commands/balance.js';
import { pay } from './commands/pay.js';
import { claim } from './commands/claim.js';
import { cancel } from './commands/cancel.js';
import { paymentsList, paymentsGet } from './commands/payments.js';
import { configSetCluster, configGetCluster, configResetCluster } from './commands/config.js';
import { accountSync, accountStatus, accountEvents, accountDeposit, accountWithdraw, accountSend } from './commands/account.js';
import { contactsAdd, contactsRemove, contactsList, contactsGet } from './commands/contacts.js';
import { chat } from './commands/chat.js';
import { init } from './commands/init.js';
import { wrapCommand } from './output.js';

const program = new Command();
program
  .name('silk')
  .description('SilkyWay SDK — Agent banking and payments on Solana')
  .version(version)
  .option('--human', 'Human-readable output');

// init
program
  .command('init')
  .description('Initialize Silk CLI (create default wallet and agent ID)')
  .action(wrapCommand(init));

// wallet commands
const wallet = program.command('wallet').description('Manage wallets');
wallet
  .command('create')
  .argument('[label]', 'wallet label', 'main')
  .description('Create a new wallet')
  .action(wrapCommand(walletCreate));
wallet
  .command('list')
  .description('List all wallets')
  .action(wrapCommand(walletList));
wallet
  .command('fund')
  .option('--sol', 'Request SOL only')
  .option('--usdc', 'Request USDC only')
  .option('--wallet <label>', 'Wallet to fund')
  .description('Fund wallet from devnet faucet (devnet only)')
  .action(wrapCommand(walletFund));

// balance
program
  .command('balance')
  .option('--wallet <label>', 'Wallet to check')
  .description('Check wallet balances')
  .action(wrapCommand(balance));

// pay
program
  .command('pay')
  .argument('<recipient>', 'Recipient wallet address')
  .argument('<amount>', 'Amount in USDC')
  .option('--memo <text>', 'Payment memo')
  .option('--wallet <label>', 'Sender wallet')
  .description('Send a USDC payment')
  .action(wrapCommand(pay));

// claim
program
  .command('claim')
  .argument('<transferPda>', 'Transfer PDA to claim')
  .option('--wallet <label>', 'Wallet to claim with')
  .description('Claim a received payment')
  .action(wrapCommand(claim));

// cancel
program
  .command('cancel')
  .argument('<transferPda>', 'Transfer PDA to cancel')
  .option('--wallet <label>', 'Wallet to cancel with')
  .description('Cancel a sent payment')
  .action(wrapCommand(cancel));

// payments
const payments = program.command('payments').description('View payment history');
payments
  .command('list')
  .option('--wallet <label>', 'Wallet to query')
  .description('List transfers')
  .action(wrapCommand(paymentsList));
payments
  .command('get')
  .argument('<transferPda>', 'Transfer PDA')
  .description('Get transfer details')
  .action(wrapCommand(paymentsGet));

// config
const config = program.command('config').description('SDK configuration');
config
  .command('set-cluster')
  .argument('<cluster>', 'Cluster: mainnet-beta or devnet')
  .description('Set the Solana cluster')
  .action(wrapCommand(configSetCluster));
config
  .command('get-cluster')
  .description('Show the current Solana cluster')
  .action(wrapCommand(configGetCluster));
config
  .command('reset-cluster')
  .description('Reset cluster to default (mainnet-beta)')
  .action(wrapCommand(configResetCluster));

// account commands
const account = program.command('account').description('Manage Silkysig account');
account
  .command('sync')
  .option('--wallet <label>', 'Wallet to sync')
  .option('--account <pda>', 'Sync a specific account by PDA')
  .description('Discover and sync your account')
  .action(wrapCommand(accountSync));
account
  .command('status')
  .option('--wallet <label>', 'Wallet to check')
  .description('Show account balance and policy')
  .action(wrapCommand(accountStatus));
account
  .command('events')
  .option('--type <eventType>', 'Filter by event type')
  .option('--wallet <label>', 'Wallet to check')
  .description('List account events')
  .action(wrapCommand(accountEvents));
account
  .command('deposit')
  .argument('<amount>', 'Amount in USDC')
  .option('--wallet <label>', 'Wallet to deposit from')
  .description('Deposit into account')
  .action(wrapCommand(accountDeposit));
account
  .command('withdraw')
  .argument('<amount>', 'Amount in USDC')
  .option('--wallet <label>', 'Wallet to withdraw to')
  .description('Withdraw from account to your wallet')
  .action(wrapCommand(accountWithdraw));
account
  .command('send')
  .argument('<recipient>', 'Recipient wallet address')
  .argument('<amount>', 'Amount in USDC')
  .option('--memo <text>', 'Payment memo')
  .option('--wallet <label>', 'Sender wallet')
  .description('Send from account (policy-enforced)')
  .action(wrapCommand(accountSend));

// contacts commands
const contacts = program.command('contacts').description('Manage address book');
contacts
  .command('add')
  .argument('<name>', 'Contact name')
  .argument('<address>', 'Solana wallet address')
  .description('Add a contact')
  .action(wrapCommand(contactsAdd));
contacts
  .command('remove')
  .argument('<name>', 'Contact name')
  .description('Remove a contact')
  .action(wrapCommand(contactsRemove));
contacts
  .command('list')
  .description('List all contacts')
  .action(wrapCommand(contactsList));
contacts
  .command('get')
  .argument('<name>', 'Contact name')
  .description('Get a contact address')
  .action(wrapCommand(contactsGet));

// chat
program
  .command('chat')
  .argument('<message>', 'Message to send to support')
  .description('Chat with SilkyWay support agent')
  .action(wrapCommand(chat));

program.parse();
```

### src/client.ts

```typescript
import axios, { AxiosInstance, AxiosError } from 'axios';
import { SdkError, ANCHOR_ERROR_MAP } from './errors.js';

const DEFAULT_TIMEOUT = 30000;

export interface ClientConfig {
  baseUrl?: string;
  timeout?: number;
}

export function createHttpClient(config: ClientConfig = {}): AxiosInstance {
  const client = axios.create({
    baseURL: config.baseUrl || 'http://localhost:3000',
    timeout: config.timeout || DEFAULT_TIMEOUT,
    headers: { 'Content-Type': 'application/json' },
  });

  client.interceptors.response.use(
    (response) => response,
    (error: AxiosError<{ ok: boolean; error?: string; message?: string }>) => {
      if (error.response?.data?.error) {
        const apiCode = error.response.data.error;
        const apiMessage = error.response.data.message || 'Unknown API error';

        if (apiCode === 'TX_FAILED') {
          const hexMatch = apiMessage.match(/0x([0-9a-fA-F]+)/);
          if (hexMatch) {
            const errorCode = parseInt(hexMatch[1], 16);
            const anchor = ANCHOR_ERROR_MAP[errorCode];
            if (anchor) {
              throw new SdkError(anchor.code, anchor.message);
            }
          }
        }

        throw new SdkError(apiCode, apiMessage);
      }
      if (error.response?.data?.message) {
        throw new SdkError('API_ERROR', error.response.data.message);
      }
      if (error.code === 'ECONNABORTED') {
        throw new SdkError('TIMEOUT', 'Request timeout — is the SilkyWay server running?');
      }
      throw new SdkError('NETWORK_ERROR', 'Network error — is the SilkyWay server running?');
    },
  );

  return client;
}
```

### src/commands/account.ts

```typescript
import { Keypair, Transaction } from '@solana/web3.js';
import bs58 from 'bs58';
import { loadConfig, saveConfig, getWallet, getApiUrl, getSetupUrl, AccountInfo } from '../config.js';
import { createHttpClient } from '../client.js';
import { outputSuccess } from '../output.js';
import { SdkError, toSilkysigError } from '../errors.js';
import { validateAddress, validateAmount } from '../validate.js';
import { resolveRecipient } from '../contacts.js';

interface OperatorSlot {
  index: number;
  perTxLimit: string;
}

interface ByOperatorAccount {
  pda: string;
  owner: string;
  mint: string;
  mintDecimals: number;
  isPaused: boolean;
  balance: number;
  operatorSlot: OperatorSlot | null;
}

interface AccountDetail {
  pda: string;
  owner: string;
  mint: string;
  mintDecimals: number;
  isPaused: boolean;
  balance: number;
  operators: Array<{
    index: number;
    pubkey: string;
    perTxLimit: string;
  }>;
}

export async function accountSync(opts: { wallet?: string; account?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  if (opts.account) {
    // Direct PDA sync
    validateAddress(opts.account, 'account');
    const res = await client.get(`/api/account/${opts.account}`);
    const acct: AccountDetail = res.data.data;

    // Verify wallet is an operator on this account
    const op = acct.operators.find((o) => o.pubkey === wallet.address);
    if (!op) {
      throw new SdkError(
        'NOT_OPERATOR',
        `Wallet "${wallet.label}" (${wallet.address}) is not an operator on account ${opts.account}`,
      );
    }

    const accountInfo: AccountInfo = {
      pda: acct.pda,
      owner: acct.owner,
      mint: acct.mint,
      mintDecimals: acct.mintDecimals,
      operatorIndex: op.index,
      perTxLimit: Number(op.perTxLimit),
      syncedAt: new Date().toISOString(),
    };
    config.account = accountInfo;
    saveConfig(config);

    const balanceHuman = acct.mintDecimals > 0 ? acct.balance / 10 ** acct.mintDecimals : acct.balance;
    const perTxLimitHuman = acct.mintDecimals > 0 ? Number(op.perTxLimit) / 10 ** acct.mintDecimals : Number(op.perTxLimit);

    outputSuccess({
      action: 'sync',
      pda: acct.pda,
      owner: acct.owner,
      balance: balanceHuman,
      perTxLimit: perTxLimitHuman,
      mint: acct.mint,
    });
    return;
  }

  // Discover by operator
  const res = await client.get(`/api/account/by-operator/${wallet.address}`);
  const accounts: ByOperatorAccount[] = res.data.data.accounts;

  if (accounts.length === 0) {
    outputSuccess({
      action: 'sync',
      found: 0,
      message: `No account found for wallet "${wallet.label}" (${wallet.address}).`,
      hint: `Ask your human to set up your account at:\n  ${getSetupUrl(config, wallet.address)}`,
    });
    return;
  }

  // Deterministic selection: sort by PDA so the same account is always picked
  accounts.sort((a, b) => a.pda.localeCompare(b.pda));
  const selected = accounts[0];
  const slot = selected.operatorSlot!;

  const accountInfo: AccountInfo = {
    pda: selected.pda,
    owner: selected.owner,
    mint: selected.mint,
    mintDecimals: selected.mintDecimals,
    operatorIndex: slot.index,
    perTxLimit: Number(slot.perTxLimit),
    syncedAt: new Date().toISOString(),
  };
  config.account = accountInfo;
  saveConfig(config);

  const formatBalance = (bal: number, decimals: number) => decimals > 0 ? bal / 10 ** decimals : bal;
  const formatLimit = (limit: string, decimals: number) => decimals > 0 ? Number(limit) / 10 ** decimals : Number(limit);

  if (accounts.length === 1) {
    outputSuccess({
      action: 'sync',
      pda: selected.pda,
      owner: selected.owner,
      balance: formatBalance(selected.balance, selected.mintDecimals),
      perTxLimit: formatLimit(slot.perTxLimit, selected.mintDecimals),
      mint: selected.mint,
    });
  } else {
    outputSuccess({
      action: 'sync',
      pda: selected.pda,
      owner: selected.owner,
      balance: formatBalance(selected.balance, selected.mintDecimals),
      perTxLimit: formatLimit(slot.perTxLimit, selected.mintDecimals),
      mint: selected.mint,
      warning: `This wallet is operator on ${accounts.length} accounts. Using ${selected.pda}. The SDK currently supports one account at a time. To target a specific account: silk account sync --account <pda>`,
      allAccounts: accounts.map((a) => ({
        pda: a.pda,
        owner: a.owner,
        balance: formatBalance(a.balance, a.mintDecimals),
      })),
    });
  }
}

export async function accountStatus(opts: { wallet?: string }) {
  const config = loadConfig();
  getWallet(config, opts.wallet); // validate wallet exists

  if (!config.account) {
    throw new SdkError('NO_ACCOUNT', 'No account synced. Run: silk account sync');
  }

  const client = createHttpClient({ baseUrl: getApiUrl(config) });
  const res = await client.get(`/api/account/${config.account.pda}`);
  const acct: AccountDetail = res.data.data;

  const op = acct.operators.find((o) => o.index === config.account!.operatorIndex);
  const perTxLimit = op ? Number(op.perTxLimit) : config.account.perTxLimit;
  const perTxLimitHuman = acct.mintDecimals > 0 ? perTxLimit / 10 ** acct.mintDecimals : perTxLimit;
  const balanceHuman = acct.mintDecimals > 0 ? acct.balance / 10 ** acct.mintDecimals : acct.balance;

  outputSuccess({
    action: 'status',
    pda: acct.pda,
    owner: acct.owner,
    balance: balanceHuman,
    mint: acct.mint,
    isPaused: acct.isPaused,
    operatorIndex: config.account.operatorIndex,
    perTxLimit: perTxLimitHuman,
  });
}

export async function accountEvents(opts: { type?: string; wallet?: string }) {
  const config = loadConfig();
  getWallet(config, opts.wallet); // validate wallet exists

  if (!config.account) {
    throw new SdkError('NO_ACCOUNT', 'No account synced. Run: silk account sync');
  }

  const client = createHttpClient({ baseUrl: getApiUrl(config) });
  const params = opts.type ? `?eventType=${opts.type}` : '';
  const res = await client.get(`/api/account/${config.account.pda}/events${params}`);
  const events = res.data.data;

  outputSuccess({ action: 'events', pda: config.account.pda, events });
}

export async function accountDeposit(amount: string, opts: { wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);

  if (!config.account) {
    throw new SdkError('NO_ACCOUNT', 'No account synced. Run: silk account sync');
  }

  const amountNum = validateAmount(amount);
  const amountRaw = Math.round(amountNum * 10 ** config.account.mintDecimals);

  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  // 1. Build unsigned transaction
  const buildRes = await client.post('/api/account/deposit', {
    depositor: wallet.address,
    accountPda: config.account.pda,
    amount: amountRaw,
  });

  const { transaction: txBase64 } = buildRes.data.data;

  // 2. Sign the transaction
  const tx = Transaction.from(Buffer.from(txBase64, 'base64'));
  const keypair = Keypair.fromSecretKey(bs58.decode(wallet.privateKey));
  tx.sign(keypair);

  // 3. Submit signed transaction
  try {
    const submitRes = await client.post('/api/tx/submit', {
      signedTx: tx.serialize().toString('base64'),
    });

    const { txid } = submitRes.data.data;
    outputSuccess({ action: 'deposit', txid, amount: amountNum });
  } catch (err) {
    throw toSilkysigError(err);
  }
}

export async function accountWithdraw(amount: string, opts: { wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);

  if (!config.account) {
    throw new SdkError('NO_ACCOUNT', 'No account synced. Run: silk account sync');
  }

  const amountNum = validateAmount(amount);
  const amountRaw = Math.round(amountNum * 10 ** config.account.mintDecimals);

  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  // 1. Build unsigned transaction (transfer back to own wallet)
  const buildRes = await client.post('/api/account/transfer', {
    signer: wallet.address,
    accountPda: config.account.pda,
    recipient: wallet.address,
    amount: amountRaw,
  });

  const { transaction: txBase64 } = buildRes.data.data;

  // 2. Sign the transaction
  const tx = Transaction.from(Buffer.from(txBase64, 'base64'));
  const keypair = Keypair.fromSecretKey(bs58.decode(wallet.privateKey));
  tx.sign(keypair);

  // 3. Submit signed transaction
  try {
    const submitRes = await client.post('/api/tx/submit', {
      signedTx: tx.serialize().toString('base64'),
    });

    const { txid } = submitRes.data.data;
    outputSuccess({ action: 'withdraw', txid, amount: amountNum });
  } catch (err) {
    throw toSilkysigError(err);
  }
}

export async function accountSend(recipient: string, amount: string, opts: { memo?: string; wallet?: string }) {
  recipient = resolveRecipient(recipient);
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);

  if (!config.account) {
    throw new SdkError('NO_ACCOUNT', 'No account synced. Run: silk account sync');
  }

  validateAddress(recipient, 'recipient');
  const amountNum = validateAmount(amount);

  // Convert to smallest units
  const amountRaw = Math.round(amountNum * 10 ** config.account.mintDecimals);

  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  // 1. Build unsigned transaction
  const buildRes = await client.post('/api/account/transfer', {
    signer: wallet.address,
    accountPda: config.account.pda,
    recipient,
    amount: amountRaw,
  });

  const { transaction: txBase64 } = buildRes.data.data;

  // 2. Sign the transaction
  const tx = Transaction.from(Buffer.from(txBase64, 'base64'));
  const keypair = Keypair.fromSecretKey(bs58.decode(wallet.privateKey));
  tx.sign(keypair);

  // 3. Submit signed transaction
  try {
    const submitRes = await client.post('/api/tx/submit', {
      signedTx: tx.serialize().toString('base64'),
    });

    const { txid } = submitRes.data.data;
    outputSuccess({ action: 'send', txid, amount: amountNum, recipient });
  } catch (err) {
    throw toSilkysigError(err);
  }
}
```

### src/commands/balance.ts

```typescript
import { loadConfig, getWallet, getApiUrl } from '../config.js';
import { createHttpClient } from '../client.js';
import { outputSuccess } from '../output.js';

export async function balance(opts: { wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  const res = await client.get(`/api/wallet/${wallet.address}/balance`);
  const data = res.data.data;

  outputSuccess({ wallet: wallet.label, address: wallet.address, sol: data.sol, tokens: data.tokens });
}
```

### src/commands/cancel.ts

```typescript
import { Keypair, Transaction } from '@solana/web3.js';
import bs58 from 'bs58';
import { loadConfig, getWallet, getApiUrl } from '../config.js';
import { createHttpClient } from '../client.js';
import { outputSuccess } from '../output.js';
import { validateCancel } from '../validate.js';

export async function cancel(transferPda: string, opts: { wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  await validateCancel(client, transferPda, wallet.address);

  // 1. Build unsigned cancel tx
  const buildRes = await client.post('/api/tx/cancel-transfer', {
    canceller: wallet.address,
    transferPda,
  });

  const txBase64 = buildRes.data.data.transaction;

  // 2. Sign
  const tx = Transaction.from(Buffer.from(txBase64, 'base64'));
  const keypair = Keypair.fromSecretKey(bs58.decode(wallet.privateKey));
  tx.sign(keypair);

  // 3. Submit
  const submitRes = await client.post('/api/tx/submit', {
    signedTx: tx.serialize().toString('base64'),
  });

  outputSuccess({ action: 'cancel', transferPda, txid: submitRes.data.data.txid });
}
```

### src/commands/chat.ts

```typescript
import { loadConfig, getApiUrl, getAgentId } from '../config.js';
import { createHttpClient } from '../client.js';
import { outputSuccess } from '../output.js';

export async function chat(message: string) {
  const config = loadConfig();
  const agentId = getAgentId(config);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  const res = await client.post('/chat', { agentId, message });
  const data = res.data.data;

  outputSuccess({ message: data.message });
}
```

### src/commands/claim.ts

```typescript
import { Keypair, Transaction } from '@solana/web3.js';
import bs58 from 'bs58';
import { loadConfig, getWallet, getApiUrl } from '../config.js';
import { createHttpClient } from '../client.js';
import { outputSuccess } from '../output.js';
import { validateClaim } from '../validate.js';

export async function claim(transferPda: string, opts: { wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  await validateClaim(client, transferPda, wallet.address);

  // 1. Build unsigned claim tx
  const buildRes = await client.post('/api/tx/claim-transfer', {
    claimer: wallet.address,
    transferPda,
  });

  const txBase64 = buildRes.data.data.transaction;

  // 2. Sign
  const tx = Transaction.from(Buffer.from(txBase64, 'base64'));
  const keypair = Keypair.fromSecretKey(bs58.decode(wallet.privateKey));
  tx.sign(keypair);

  // 3. Submit
  const submitRes = await client.post('/api/tx/submit', {
    signedTx: tx.serialize().toString('base64'),
  });

  outputSuccess({ action: 'claim', transferPda, txid: submitRes.data.data.txid });
}
```

### src/commands/config.ts

```typescript
import { loadConfig, saveConfig, getApiUrl, getCluster, SolanaCluster } from '../config.js';
import { outputSuccess } from '../output.js';
import { SdkError } from '../errors.js';

const VALID_CLUSTERS: SolanaCluster[] = ['mainnet-beta', 'devnet'];

export async function configSetCluster(cluster: string) {
  if (!VALID_CLUSTERS.includes(cluster as SolanaCluster)) {
    throw new SdkError('INVALID_CLUSTER', `Invalid cluster "${cluster}". Valid options: ${VALID_CLUSTERS.join(', ')}`);
  }
  const config = loadConfig();
  config.cluster = cluster as SolanaCluster;
  saveConfig(config);
  outputSuccess({ cluster, apiUrl: getApiUrl(config) });
}

export async function configGetCluster() {
  const config = loadConfig();
  outputSuccess({ cluster: getCluster(config), apiUrl: getApiUrl(config) });
}

export async function configResetCluster() {
  const config = loadConfig();
  delete config.cluster;
  saveConfig(config);
  outputSuccess({ cluster: getCluster(config), apiUrl: getApiUrl(config), message: 'Reset to default (mainnet-beta)' });
}
```

### src/commands/contacts.ts

```typescript
import { addContact, removeContact, getContact, listContacts } from '../contacts.js';
import { outputSuccess } from '../output.js';
import { SdkError } from '../errors.js';

export async function contactsAdd(name: string, address: string) {
  addContact(name, address);
  outputSuccess({ action: 'contact_added', name: name.toLowerCase(), address });
}

export async function contactsRemove(name: string) {
  removeContact(name);
  outputSuccess({ action: 'contact_removed', name: name.toLowerCase() });
}

export async function contactsList() {
  const contacts = listContacts();
  outputSuccess({ action: 'contacts_list', contacts });
}

export async function contactsGet(name: string) {
  const contact = getContact(name);
  if (!contact) {
    throw new SdkError('CONTACT_NOT_FOUND', `Contact "${name.toLowerCase()}" not found`);
  }
  outputSuccess({ action: 'contact_get', name: contact.name, address: contact.address });
}
```

### src/commands/init.ts

```typescript
import { Keypair } from '@solana/web3.js';
import bs58 from 'bs58';
import { loadConfig, saveConfig, ensureAgentId } from '../config.js';
import { initContacts } from '../contacts.js';
import { outputSuccess } from '../output.js';

export async function init() {
  const config = loadConfig();
  let walletCreated = false;
  let mainWallet = config.wallets.find((w) => w.label === 'main');

  if (!mainWallet) {
    const keypair = Keypair.generate();
    const address = keypair.publicKey.toBase58();
    const privateKey = bs58.encode(keypair.secretKey);

    mainWallet = { label: 'main', address, privateKey };
    config.wallets.push(mainWallet);

    if (config.wallets.length === 1) {
      config.defaultWallet = 'main';
    }

    walletCreated = true;
  }

  const agentIdResult = ensureAgentId(config);
  const contactsCreated = initContacts();

  if (walletCreated || agentIdResult.created) {
    saveConfig(config);
  }

  outputSuccess({
    action: 'init',
    wallet_created: walletCreated,
    wallet_label: 'main',
    wallet_address: mainWallet.address,
    agent_id_created: agentIdResult.created,
    agent_id: agentIdResult.agentId,
    contacts_created: contactsCreated,
    message: (walletCreated || agentIdResult.created || contactsCreated) ? 'Initialization complete' : 'Already initialized',
  });
}
```

### src/commands/pay.ts

```typescript
import { Keypair, Transaction } from '@solana/web3.js';
import bs58 from 'bs58';
import { loadConfig, getWallet, getApiUrl, getClaimUrl } from '../config.js';
import { createHttpClient } from '../client.js';
import { outputSuccess } from '../output.js';
import { validatePay } from '../validate.js';
import { resolveRecipient } from '../contacts.js';

export async function pay(recipient: string, amount: string, opts: { memo?: string; wallet?: string }) {
  recipient = resolveRecipient(recipient);
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  const amountNum = await validatePay(client, recipient, amount, wallet.address);

  // 1. Build unsigned transaction
  const buildRes = await client.post('/api/tx/create-transfer', {
    sender: wallet.address,
    recipient,
    amount: amountNum,
    token: 'usdc',
    memo: opts.memo || '',
  });

  const { transaction: txBase64, transferPda } = buildRes.data.data;

  // 2. Sign the transaction
  const tx = Transaction.from(Buffer.from(txBase64, 'base64'));
  const keypair = Keypair.fromSecretKey(bs58.decode(wallet.privateKey));
  tx.sign(keypair);

  // 3. Submit signed transaction
  const submitRes = await client.post('/api/tx/submit', {
    signedTx: tx.serialize().toString('base64'),
  });

  const { txid } = submitRes.data.data;
  const claimUrl = getClaimUrl(config, transferPda);
  outputSuccess({ action: 'pay', transferPda, txid, amount: amountNum, recipient, claimUrl });
}
```

### src/commands/payments.ts

```typescript
import { loadConfig, getWallet, getApiUrl } from '../config.js';
import { createHttpClient } from '../client.js';
import { SdkError } from '../errors.js';
import { outputSuccess } from '../output.js';

export async function paymentsList(opts: { wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  const res = await client.get(`/api/transfers`, { params: { wallet: wallet.address } });
  const transfers = res.data.data.transfers;

  outputSuccess({ transfers });
}

export async function paymentsGet(transferPda: string) {
  const config = loadConfig();
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  const res = await client.get(`/api/transfers/${transferPda}`);
  const transfer = res.data.data.transfer;

  if (!transfer) {
    throw new SdkError('TRANSFER_NOT_FOUND', `Transfer not found: ${transferPda}`);
  }

  outputSuccess({ transfer });
}
```

### src/commands/wallet.ts

```typescript
import { Keypair } from '@solana/web3.js';
import bs58 from 'bs58';
import { loadConfig, saveConfig, getWallet, getApiUrl } from '../config.js';
import { createHttpClient } from '../client.js';
import { SdkError } from '../errors.js';
import { outputSuccess } from '../output.js';

export async function walletCreate(label: string) {
  const config = loadConfig();

  if (config.wallets.find((w) => w.label === label)) {
    throw new SdkError('WALLET_EXISTS', `Wallet "${label}" already exists.`);
  }

  const keypair = Keypair.generate();
  const address = keypair.publicKey.toBase58();
  const privateKey = bs58.encode(keypair.secretKey);

  config.wallets.push({ label, address, privateKey });
  if (config.wallets.length === 1) {
    config.defaultWallet = label;
  }

  saveConfig(config);
  outputSuccess({ action: 'wallet_created', label, address });
}

export async function walletList() {
  const config = loadConfig();
  const wallets = config.wallets.map((w) => ({
    label: w.label,
    address: w.address,
    default: w.label === config.defaultWallet,
  }));
  outputSuccess({ wallets });
}

export async function walletFund(opts: { sol?: boolean; usdc?: boolean; wallet?: string }) {
  const config = loadConfig();
  const wallet = getWallet(config, opts.wallet);
  const client = createHttpClient({ baseUrl: getApiUrl(config) });

  const doSol = opts.sol || (!opts.sol && !opts.usdc);
  const doUsdc = opts.usdc || (!opts.sol && !opts.usdc);

  // Determine the token parameter for a single API call
  let token: string;
  if (doSol && doUsdc) {
    token = 'both';
  } else if (doSol) {
    token = 'sol';
  } else {
    token = 'usdc';
  }

  const funded: Record<string, unknown> = {};

  try {
    const res = await client.post('/api/tx/faucet', { wallet: wallet.address, token });
    if (res.data.data.sol) funded.sol = res.data.data.sol;
    if (res.data.data.usdc) funded.usdc = res.data.data.usdc;
  } catch (e: any) {
    funded.error = { code: e.code || 'FAUCET_FAILED', message: e.message };
  }

  outputSuccess({ action: 'wallet_funded', wallet: wallet.label, address: wallet.address, funded });
}
```

### src/config.ts

```typescript
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { randomUUID } from 'node:crypto';
import { SdkError } from './errors.js';

export const CONFIG_DIR = path.join(os.homedir(), '.config', 'silkyway');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

export interface WalletEntry {
  label: string;
  address: string;
  privateKey: string;
}

export interface AccountInfo {
  pda: string;
  owner: string;
  mint: string;
  mintDecimals: number;
  operatorIndex: number;
  perTxLimit: number;
  syncedAt: string;
}

export type SolanaCluster = 'mainnet-beta' | 'devnet';

export interface SilkConfig {
  wallets: WalletEntry[];
  defaultWallet: string;
  preferences: Record<string, unknown>;
  apiUrl?: string;
  cluster?: SolanaCluster;
  account?: AccountInfo;
  agentId?: string;
}

function defaultConfig(): SilkConfig {
  return { wallets: [], defaultWallet: 'main', preferences: {}, cluster: 'mainnet-beta' };
}

export function loadConfig(): SilkConfig {
  try {
    const raw = fs.readFileSync(CONFIG_FILE, 'utf-8');
    return JSON.parse(raw) as SilkConfig;
  } catch {
    return defaultConfig();
  }
}

export function saveConfig(config: SilkConfig): void {
  fs.mkdirSync(CONFIG_DIR, { recursive: true });
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2), 'utf-8');
}

export function getWallet(config: SilkConfig, label?: string): WalletEntry {
  const target = label || config.defaultWallet;
  const wallet = config.wallets.find((w) => w.label === target);
  if (!wallet) {
    throw new SdkError('WALLET_NOT_FOUND', `Wallet "${target}" not found. Run: silk wallet create`);
  }
  return wallet;
}

const CLUSTER_API_URLS: Record<SolanaCluster, string> = {
  'mainnet-beta': 'https://api.silkyway.ai',
  'devnet': 'https://devnet-api.silkyway.ai',
};

export function getCluster(config: SilkConfig): SolanaCluster {
  return config.cluster || 'mainnet-beta';
}

export function getApiUrl(config: SilkConfig): string {
  return config.apiUrl || process.env.SILK_API_URL || CLUSTER_API_URLS[getCluster(config)];
}

export function ensureAgentId(config: SilkConfig): { agentId: string; created: boolean } {
  if (config.agentId) {
    return { agentId: config.agentId, created: false };
  }
  const agentId = randomUUID();
  config.agentId = agentId;
  return { agentId, created: true };
}

const APP_BASE_URL = 'https://app.silkyway.ai';

export function getClaimUrl(config: SilkConfig, transferPda: string): string {
  const base = `${APP_BASE_URL}/transfers/${transferPda}`;
  const cluster = getCluster(config);
  return cluster === 'devnet' ? `${base}?cluster=devnet` : base;
}

export function getSetupUrl(config: SilkConfig, agentAddress: string): string {
  const base = `${APP_BASE_URL}/account/setup?agent=${agentAddress}`;
  const cluster = getCluster(config);
  return cluster === 'devnet' ? `${base}&cluster=devnet` : base;
}

export function getAgentId(config: SilkConfig): string {
  const result = ensureAgentId(config);
  if (result.created) {
    saveConfig(config);
  }
  return result.agentId;
}
```

### src/contacts.ts

```typescript
import fs from 'node:fs';
import path from 'node:path';
import { PublicKey } from '@solana/web3.js';
import { CONFIG_DIR } from './config.js';
import { SdkError } from './errors.js';

const CONTACTS_FILE = path.join(CONFIG_DIR, 'contacts.json');

export interface Contact {
  name: string;
  address: string;
}

export interface ContactsStore {
  contacts: Contact[];
}

export function loadContacts(): ContactsStore {
  try {
    const raw = fs.readFileSync(CONTACTS_FILE, 'utf-8');
    return JSON.parse(raw) as ContactsStore;
  } catch {
    return { contacts: [] };
  }
}

export function saveContacts(store: ContactsStore): void {
  fs.mkdirSync(CONFIG_DIR, { recursive: true });
  fs.writeFileSync(CONTACTS_FILE, JSON.stringify(store, null, 2), 'utf-8');
}

function isValidSolanaAddress(address: string): boolean {
  try {
    new PublicKey(address);
    return true;
  } catch {
    return false;
  }
}

export function addContact(name: string, address: string): void {
  const normalized = name.toLowerCase();

  if (isValidSolanaAddress(normalized)) {
    throw new SdkError('INVALID_CONTACT_NAME', 'Contact name cannot be a valid Solana address');
  }

  if (!isValidSolanaAddress(address)) {
    throw new SdkError('INVALID_ADDRESS', `"${address}" is not a valid Solana address`);
  }

  const store = loadContacts();
  const existing = store.contacts.find((c) => c.name === normalized);
  if (existing) {
    throw new SdkError('CONTACT_EXISTS', `Contact "${normalized}" already exists (${existing.address})`);
  }

  store.contacts.push({ name: normalized, address });
  saveContacts(store);
}

export function removeContact(name: string): void {
  const normalized = name.toLowerCase();
  const store = loadContacts();
  const index = store.contacts.findIndex((c) => c.name === normalized);
  if (index === -1) {
    throw new SdkError('CONTACT_NOT_FOUND', `Contact "${normalized}" not found`);
  }
  store.contacts.splice(index, 1);
  saveContacts(store);
}

export function getContact(name: string): Contact | null {
  const normalized = name.toLowerCase();
  const store = loadContacts();
  return store.contacts.find((c) => c.name === normalized) || null;
}

export function listContacts(): Contact[] {
  return loadContacts().contacts;
}

export function resolveRecipient(recipient: string): string {
  const contact = getContact(recipient);
  return contact ? contact.address : recipient;
}

export function initContacts(): boolean {
  if (fs.existsSync(CONTACTS_FILE)) {
    return false;
  }
  saveContacts({ contacts: [] });
  return true;
}
```

### src/errors.ts

```typescript
export class SdkError extends Error {
  constructor(
    public readonly code: string,
    message: string,
  ) {
    super(message);
    this.name = 'SdkError';
  }
}

export const ANCHOR_ERROR_MAP: Record<number, { code: string; message: string }> = {
  6000: { code: 'ANCHOR_MATH_OVERFLOW', message: 'Mathematical overflow occurred' },
  6001: { code: 'ANCHOR_TRANSFER_NOT_ACTIVE', message: 'Transfer is not in active status' },
  6002: { code: 'ANCHOR_CANNOT_CLAIM', message: 'Claim deadline has passed' },
  6003: { code: 'ANCHOR_CONDITIONS_NOT_MET', message: 'Release conditions not met' },
  6004: { code: 'ANCHOR_INVALID_CONDITION', message: 'Invalid condition parameters' },
  6005: { code: 'ANCHOR_INSUFFICIENT_FUNDS', message: 'Insufficient funds in vault' },
  6006: { code: 'ANCHOR_POOL_PAUSED', message: 'Pool is paused' },
  6007: { code: 'ANCHOR_UNAUTHORIZED', message: 'Unauthorized action' },
  6008: { code: 'ANCHOR_INVALID_TIME_WINDOW', message: 'Invalid time window' },
  6009: { code: 'ANCHOR_DEPOSIT_TOO_SMALL', message: 'Deposit amount too small' },
  6010: { code: 'ANCHOR_INVALID_FEE_CONFIG', message: 'Invalid fee configuration' },
  6011: { code: 'ANCHOR_INVALID_TRANSFER_FEE', message: 'Invalid transfer fee' },
  6012: { code: 'ANCHOR_TRANSFER_ALREADY_CLAIMED', message: 'Transfer already claimed' },
  6013: { code: 'ANCHOR_TRANSFER_ALREADY_CANCELLED', message: 'Transfer already cancelled' },
  6014: { code: 'ANCHOR_TRANSFER_ALREADY_REJECTED', message: 'Transfer already rejected' },
  6015: { code: 'ANCHOR_TRANSFER_EXPIRED', message: 'Transfer is expired' },
  6016: { code: 'ANCHOR_ONLY_SENDER_CAN_CANCEL', message: 'Only sender can cancel transfer' },
  6017: { code: 'ANCHOR_ONLY_RECIPIENT_CAN_CLAIM', message: 'Only recipient can claim transfer' },
  6018: { code: 'ANCHOR_ONLY_OPERATOR_CAN_REJECT', message: 'Only operator can reject transfer' },
  6019: { code: 'ANCHOR_INVALID_MEMO_LENGTH', message: 'Invalid memo length' },
  6020: { code: 'ANCHOR_CLAIM_DEADLINE_NOT_PASSED', message: 'Claim deadline has not passed' },
  6021: { code: 'ANCHOR_CALCULATION_ERROR', message: 'Calculation error' },
  6022: { code: 'ANCHOR_MISSING_ACCOUNT', message: 'Missing required account' },
  6023: { code: 'ANCHOR_INVALID_MINT', message: 'Invalid mint' },
  6024: { code: 'ANCHOR_STALE_POOL_VALUE', message: 'Pool value is stale and must be updated' },
  6025: { code: 'ANCHOR_INVALID_OPERATION', message: 'Invalid operation for this pool type' },
  6026: { code: 'ANCHOR_OUTSTANDING_TRANSFERS', message: 'Cannot reset pool with outstanding transfers' },
  6027: { code: 'ANCHOR_INVALID_TRANSFER', message: 'Invalid transfer' },
  6028: { code: 'ANCHOR_TRANSFER_ALREADY_DECLINED', message: 'Transfer already declined' },
  6029: { code: 'ANCHOR_ONLY_RECIPIENT_CAN_DECLINE', message: 'Only recipient can decline transfer' },
};

export const SILKYSIG_ERROR_MAP: Record<number, { code: string; message: string }> = {
  6000: { code: 'POLICY_UNAUTHORIZED', message: 'Unauthorized: signer is not owner or operator' },
  6001: { code: 'POLICY_EXCEEDS_TX_LIMIT', message: 'Transfer exceeds operator per-transaction limit' },
  6002: { code: 'ACCOUNT_PAUSED', message: 'Account is paused' },
  6003: { code: 'MAX_OPERATORS', message: 'Maximum operators reached' },
  6004: { code: 'OPERATOR_NOT_FOUND', message: 'Operator not found' },
  6005: { code: 'OPERATOR_EXISTS', message: 'Operator slot already occupied' },
  6006: { code: 'MATH_OVERFLOW', message: 'Mathematical overflow' },
  6007: { code: 'AMOUNT_MUST_BE_POSITIVE', message: 'Amount must be positive' },
  6008: { code: 'DRIFT_USER_ALREADY_INITIALIZED', message: 'Drift user already initialized' },
  6009: { code: 'DRIFT_DEPOSIT_FAILED', message: 'Drift deposit failed' },
  6010: { code: 'DRIFT_WITHDRAW_FAILED', message: 'Drift withdrawal failed' },
  6011: { code: 'INVALID_DRIFT_USER', message: 'Invalid Drift user account' },
  6012: { code: 'MISSING_DRIFT_ACCOUNTS', message: 'Missing required Drift accounts' },
  6013: { code: 'INVALID_DRIFT_PROGRAM', message: 'Invalid Drift program ID' },
  6014: { code: 'DRIFT_DELETE_USER_FAILED', message: 'Failed to delete Drift user' },
};

export function toSilkysigError(err: unknown): SdkError {
  if (err instanceof SdkError) return err;

  const message = err instanceof Error ? err.message : String(err);

  const hexMatch = message.match(/0x([0-9a-fA-F]+)/);
  if (hexMatch) {
    const errorCode = parseInt(hexMatch[1], 16);
    const mapped = SILKYSIG_ERROR_MAP[errorCode];
    if (mapped) {
      return new SdkError(mapped.code, mapped.message);
    }
  }

  return new SdkError('UNKNOWN_ERROR', message);
}

export function toSdkError(err: unknown): SdkError {
  if (err instanceof SdkError) return err;

  const message = err instanceof Error ? err.message : String(err);

  // Parse Anchor hex error codes from simulation messages (e.g. "0x1770")
  const hexMatch = message.match(/0x([0-9a-fA-F]+)/);
  if (hexMatch) {
    const errorCode = parseInt(hexMatch[1], 16);
    const anchor = ANCHOR_ERROR_MAP[errorCode];
    if (anchor) {
      return new SdkError(anchor.code, anchor.message);
    }
  }

  return new SdkError('UNKNOWN_ERROR', message);
}
```

### src/index.ts

```typescript
export { loadConfig, saveConfig, getWallet, getApiUrl, CONFIG_DIR } from './config.js';
export type { SilkConfig, WalletEntry } from './config.js';
export { loadContacts, saveContacts, addContact, removeContact, getContact, listContacts, resolveRecipient, initContacts } from './contacts.js';
export type { Contact, ContactsStore } from './contacts.js';
export { createHttpClient } from './client.js';
export type { ClientConfig } from './client.js';
export { getTransfer } from './transfers.js';
export type { TransferInfo, TokenInfo, PoolInfo } from './transfers.js';
export { SdkError, ANCHOR_ERROR_MAP, toSdkError } from './errors.js';
export { outputSuccess, outputError, wrapCommand } from './output.js';
export { validateAddress, validateAmount, fetchTransfer, validateClaim, validateCancel, validatePay } from './validate.js';
```

### src/output.ts

```typescript
import { SdkError, toSdkError } from './errors.js';

function isHuman(): boolean {
  return process.argv.includes('--human');
}

export function outputSuccess(data: Record<string, unknown>): void {
  if (isHuman()) {
    for (const [key, value] of Object.entries(data)) {
      if (typeof value === 'object' && value !== null) {
        console.log(`${key}:`);
        for (const [k, v] of Object.entries(value as Record<string, unknown>)) {
          console.log(`  ${k}: ${typeof v === 'object' ? JSON.stringify(v) : v}`);
        }
      } else {
        console.log(`${key}: ${value}`);
      }
    }
    return;
  }
  console.log(JSON.stringify({ ok: true, data }));
}

export function outputError(err: SdkError): never {
  if (isHuman()) {
    console.log(`Error [${err.code}]: ${err.message}`);
  } else {
    console.log(JSON.stringify({ ok: false, error: err.code, message: err.message }));
  }
  process.exit(1);
}

export function wrapCommand<T extends (...args: any[]) => Promise<void>>(fn: T): T {
  const wrapped = async (...args: any[]) => {
    try {
      await fn(...args);
    } catch (err) {
      outputError(toSdkError(err));
    }
  };
  return wrapped as unknown as T;
}
```

### src/transfers.ts

```typescript
import { AxiosInstance } from 'axios';
import { createHttpClient, ClientConfig } from './client.js';
import { SdkError } from './errors.js';

export interface TokenInfo {
  mint: string;
  name: string;
  symbol: string;
  decimals: number;
}

export interface PoolInfo {
  poolPda: string;
  poolId: string;
  operatorKey: string;
  feeBps: number;
}

export interface TransferInfo {
  transferPda: string;
  sender: string;
  recipient: string;
  amount: string;
  amountRaw: string;
  status: string;
  memo?: string;
  token: TokenInfo;
  pool: PoolInfo;
  createTxid: string;
  claimTxid?: string;
  cancelTxid?: string;
  claimableAfter?: string;
  claimableUntil?: string;
  createdAt: string;
  updatedAt: string;
}

export async function getTransfer(
  transferPda: string,
  config?: ClientConfig,
): Promise<TransferInfo> {
  const client = createHttpClient(config);
  const res = await client.get(`/api/transfers/${transferPda}`);
  const transfer = res.data.data.transfer;
  if (!transfer) {
    throw new SdkError('TRANSFER_NOT_FOUND', `Transfer not found: ${transferPda}`);
  }
  return transfer as TransferInfo;
}
```

### src/validate.ts

```typescript
import { PublicKey } from '@solana/web3.js';
import { AxiosInstance } from 'axios';
import { SdkError } from './errors.js';
import { TransferInfo } from './transfers.js';

export function validateAddress(address: string, field: string): void {
  try {
    new PublicKey(address);
  } catch {
    throw new SdkError('INVALID_ADDRESS', `Invalid ${field} address: ${address}`);
  }
}

export function validateAmount(amount: string): number {
  const num = parseFloat(amount);
  if (isNaN(num) || num <= 0) {
    throw new SdkError('INVALID_AMOUNT', `Amount must be a positive number, got: ${amount}`);
  }
  return num;
}

export async function fetchTransfer(client: AxiosInstance, transferPda: string): Promise<TransferInfo> {
  const res = await client.get(`/api/transfers/${transferPda}`);
  const transfer = res.data?.data?.transfer;
  if (!transfer) {
    throw new SdkError('TRANSFER_NOT_FOUND', `Transfer not found: ${transferPda}`);
  }
  return transfer as TransferInfo;
}

export async function validateClaim(client: AxiosInstance, transferPda: string, claimerAddress: string): Promise<void> {
  const transfer = await fetchTransfer(client, transferPda);

  if (transfer.status !== 'ACTIVE') {
    throw new SdkError('TRANSFER_NOT_ACTIVE', `Transfer is ${transfer.status}, not ACTIVE`);
  }

  if (transfer.recipient !== claimerAddress) {
    throw new SdkError('NOT_RECIPIENT', `Wallet ${claimerAddress} is not the recipient. Recipient is ${transfer.recipient}`);
  }

  const now = Date.now();
  if (transfer.claimableAfter && now < new Date(transfer.claimableAfter).getTime()) {
    throw new SdkError('CLAIM_WINDOW_NOT_OPEN', `Claim window opens at ${transfer.claimableAfter}`);
  }
  if (transfer.claimableUntil && now > new Date(transfer.claimableUntil).getTime()) {
    throw new SdkError('CLAIM_WINDOW_CLOSED', `Claim window closed at ${transfer.claimableUntil}`);
  }
}

export async function validateCancel(client: AxiosInstance, transferPda: string, cancellerAddress: string): Promise<void> {
  const transfer = await fetchTransfer(client, transferPda);

  if (transfer.status !== 'ACTIVE') {
    throw new SdkError('TRANSFER_NOT_ACTIVE', `Transfer is ${transfer.status}, not ACTIVE`);
  }

  if (transfer.sender !== cancellerAddress) {
    throw new SdkError('NOT_SENDER', `Wallet ${cancellerAddress} is not the sender. Sender is ${transfer.sender}`);
  }
}

export async function validatePay(client: AxiosInstance, recipient: string, amount: string, senderAddress: string): Promise<number> {
  validateAddress(recipient, 'recipient');
  const amountNum = validateAmount(amount);

  try {
    const res = await client.get(`/api/wallet/${senderAddress}/balance`);
    const tokens = res.data?.data?.tokens || [];
    const usdc = tokens.find((t: any) => t.symbol === 'USDC');
    if (usdc && parseFloat(usdc.balance) < amountNum) {
      throw new SdkError('INSUFFICIENT_BALANCE', `Insufficient USDC balance: ${usdc.balance} < ${amountNum}`);
    }
  } catch (err) {
    if (err instanceof SdkError) throw err;
    // Balance check is best-effort; don't fail if the API is unreachable
  }

  return amountNum;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "lib": ["ES2022"],
    "declaration": true,
    "sourceMap": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

