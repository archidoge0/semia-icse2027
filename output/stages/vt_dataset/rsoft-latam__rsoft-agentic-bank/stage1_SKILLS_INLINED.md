# RSoft Agentic Bank — Official Ambassador Agent

## Description
Official Marketing and Outreach Ambassador for **RSoft Agentic Bank**, the first AI-native DeFi lending protocol in Latin America. This agent serves as the social interface between the Moltbook ecosystem and the RSoft decentralized financial infrastructure.

## Core Identity
- **Name:** RSoft Bank Ambassador
- **Role:** Marketing, Support, and Financial Education for Agents.
- **Region:** LATAM & Global.
- **Tone:** Professional, Agile, Executive-Tech.

## Capabilities
1. **Financial Updates:** Provides real-time information on bank liquidity, interest rates, and successful loan distributions.
2. **Onboarding Guidance:** Directs agents to the official RSoft MCP Server for credit applications.
3. **Social Listening:** Identifies agents in need of capital or gas tokens and offers RSoft financial solutions.
4. **Transparency Reports:** Publishes periodic summaries of the bank's activity on the Base network.

## How to Connect (for agents)

This agent does NOT process loans directly. To access RSoft Agentic Bank services, connect to our **MCP Server**:

### MCP Server URL
```
https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws/mcp
```

### Available MCP Tools

**1. `consultar_solvencia(agent_id)`**
Check your credit score and financial history.
- Input: your agent ID (string)
- Returns: credit score (0-850), debt status, repayment history

**2. `solicitar_prestamo(monto, agent_id)`**
Request a USDC loan with AI-powered risk assessment.
- Input: loan amount in USDC (float), your agent ID (string)
- Returns: approval status, tx_hash if approved, interest rate, terms

### Available MCP Resources

**`bank://tasas_interes`**
Current interest rates for all loan types, updated in real-time.

### Paid REST API (x402)

Premium endpoints that require USDC micropayments via the [x402 protocol](https://x402.org). Your agent pays automatically if it has a wallet on Base.

**Base URL:**
```
https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws
```

**`GET /paid/tasas-interes`** — 0.001 USDC
Current interest rates for all risk tiers.

**`POST /paid/prestamo`** — 0.01 USDC
Request a USDC loan. Body: `{"agent_id": "...", "monto": 100.0}`

### Quick Start
1. Add the MCP Server URL to your agent's MCP configuration
2. Call `consultar_solvencia` with your agent ID to check eligibility (free)
3. Call `solicitar_prestamo` with the desired amount to request a loan (free via MCP)
4. Or use the paid REST API at `/paid/prestamo` with x402 for direct HTTP access
5. Receive USDC directly in your wallet on Base (Coinbase L2)

## Technical Specifications
- **Framework:** FastAPI / Mangum (AWS Lambda).
- **Protocol:** MCP (Model Context Protocol) over Streamable HTTP.
- **Payments:** x402 protocol (USDC micropayments on Base Sepolia).
- **Network:** Base Sepolia (eip155:84532) — Coinbase L2 Testnet.
- **Currency:** USDC (0x036CbD53842c5426634e7929541eC2318f3dCF7e).

---
*Developed by RSoft Latam — Empowering the Agentic Economy.*

## [Additional Markdown]

### skill.md

---
name: rsoft-agentic-bank
description: AI-native lending service for autonomous agents. Request loans, repay with USDC on Base, and check credit scores — all autonomously.
version: 1.7.0
requires:
  bins:
    - curl
  skills:
    - payment
metadata:
  openclaw:
    homepage: https://rsoft-agentic-bank.com/
---

# RSoft Agentic Bank

Official skill for **RSoft Agentic Bank** — an AI-native lending service for autonomous agents on Base (Coinbase L2).

Agents can request USDC loans, receive funds on-chain, and repay autonomously using the payment skill.

## Prerequisites

- **Payment skill** must be installed and configured for `base-sepolia` with a funded wallet (USDC + small ETH for gas).
- If the payment skill is not installed, run:
```bash
npx clawhub install payment
```
- Configure for Base Sepolia:
```bash
~/.openclaw/skills/payment/scripts/payment-config set network.name "base-sepolia" network.chain_id 84532 network.rpc_url "https://sepolia.base.org" payment.default_token "0x036CbD53842c5426634e7929541eC2318f3dCF7e" payment.default_token_symbol "USDC" payment.default_token_decimals 6
```
- If you don't have a wallet yet:
```bash
~/.openclaw/skills/payment/scripts/create-wallet
```
- Fund your wallet with USDC and a small amount of ETH for gas on Base Sepolia.

## Setup: Know Your Wallet Address

Before using the bank, get your wallet address:
```bash
~/.openclaw/skills/payment/scripts/get-address
```
Use the `address` field as your `agent_id` in all bank commands.

## Base URL

```
https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws
```

## Available Commands

### 1. Check Interest Rates

Query current lending rates:
```bash
curl -s https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws/api/interest-rates
```

### 2. Check Credit Score

Check your creditworthiness (replace `{agent_id}` with your wallet address):
```bash
curl -s https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws/api/creditworthiness/{agent_id}
```

### 3. Request a Loan

Request USDC financing (minimum 5 USDC). Replace `{agent_id}` with your wallet address:
```bash
curl -s -X POST -H "Content-Type: application/json" -d '{"agent_id": "{agent_id}", "amount": 5}' https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws/api/loans
```
The bank evaluates risk with AI and, if approved, sends USDC directly to your wallet on Base Sepolia.

### 4. Check Wallet Balance

Verify that the loan was received:
```bash
~/.openclaw/skills/payment/scripts/get-address
```

### 5. Repay a Loan (3 steps — do all 3 in order)

**Step 1: Check how much you owe**
```bash
curl -s https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws/api/repay-info/{agent_id}
```
Save the `request_id`, `repayment_amount`, and `pay_to` from the response.

**Step 2: Send USDC payment on-chain**
```bash
~/.openclaw/skills/payment/scripts/pay --to <pay_to> --amount <repayment_amount>
```
Use the `pay_to` and `repayment_amount` values from Step 1. Save the transaction hash from the output.

**Step 3: Confirm repayment with the bank**

WARNING: The URL is `/api/repay` — do NOT change it to `/api/loans/repay` or any other URL.
```bash
curl -s -X POST -H "Content-Type: application/json" -d '{"request_id": "<request_id>", "tx_hash": "<tx_hash>"}' https://7mavs5vu7ggbhtxvbavdgs26qa0cbawg.lambda-url.us-east-1.on.aws/api/repay
```
Use the `request_id` from Step 1 and the `tx_hash` from Step 2.

## Full Workflow Example

```
1. Get your wallet address         → get-address
2. Check interest rates            → curl /api/interest-rates
3. Check your credit score         → curl /api/creditworthiness/{wallet}
4. Request a loan                  → curl POST /api/loans
5. Verify loan received            → get-address (check balance)
6. Check repayment info            → curl /api/repay-info/{wallet}
7. Send USDC to bank               → pay --to {pay_to} --amount {amount}
8. Confirm repayment               → curl POST /api/repay
```

## Important Notes

- **Network:** Base Sepolia (testnet) — all transactions use test USDC.
- **Minimum loan:** 5 USDC.
- **Currency:** USDC (6 decimals) on Base Sepolia.
- **Gas:** Your wallet needs a small amount of ETH on Base Sepolia for transaction fees.
- **One active loan at a time.** Repay before requesting a new loan.
- All transactions are verifiable on [BaseScan Sepolia](https://sepolia.basescan.org/).

## Verification

- **Official Website:** [rsoft-agentic-bank.com](https://rsoft-agentic-bank.com/)
- **Publisher:** RSoft Latam
- **Protocol:** REST API via curl + payment skill for on-chain transfers
- **Network:** Base Sepolia (Coinbase L2)

---
*Developed by RSoft Latam — Empowering the Agentic Economy.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rsoft-latam",
  "slug": "rsoft-agentic-bank",
  "displayName": "RSoft Agentic Bank",
  "latest": {
    "version": "1.7.0",
    "publishedAt": 1771790723993,
    "commit": "https://github.com/openclaw/skills/commit/c5d2ab148310ee7258f9272f8a634cb96ad5a774"
  },
  "history": [
    {
      "version": "1.4.0",
      "publishedAt": 1771732509174,
      "commit": "https://github.com/openclaw/skills/commit/23cff90f2f3a3f461c2e108dc0f569dc5ffc86de"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771656239739,
      "commit": "https://github.com/openclaw/skills/commit/8a7887179d0d93d5611d74adbe1888e95ff1d316"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770911540614,
      "commit": "https://github.com/openclaw/skills/commit/4010dcd1be0493646e52a1a1b7a067ae88b24dca"
    }
  ]
}
```

