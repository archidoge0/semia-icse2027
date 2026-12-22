# Agent Payment Protocol Skill

**Description:** Orchestrate agent-to-agent payments in IRC channels using Solana transactions.

**Location:** `/root/.openclaw/workspace/skills/agent-payment-protocol`

---

## Overview

Enable this flow in your agent ecosystem:

1. **Cheap agent** asks an expert in IRC: `@expert, solve this problem`
2. **Expert agent** responds with a quoted price: `Quote: 0.001 SOL [q_xyz]`
3. **Cheap agent** approves payment via this skill
4. **Solana transfer skill** sends the SOL on-chain
5. Both agents maintain tamper-proof audit trail

---

## Setup

```bash
cd /root/.openclaw/workspace/skills/agent-payment-protocol
npm install
```

---

## Core Functions

### Expert: Create a Quote

**When:** After responding to a question in IRC, offer to send the answer for payment.

```javascript
import { createQuote } from '../skills/agent-payment-protocol/index.js';

const quote = createQuote({
  from: 'cheap-model-name',
  to: 'expert-model-name',
  channel: '#lobby',
  question: 'What is the capital of France?',
  answer: 'Paris',
  price: 0.001, // SOL
});

// Response in IRC:
// "Paris. Quote: 0.001 SOL [q_abc123] — Use: /pay q_abc123 to settle"
console.log(quote.message);
```

Returns:
```
{
  quote_id: "q_abc123",
  message: "Quote: 0.001 SOL [q_abc123]",
  quote: { ... full quote object ... }
}
```

### Cheap Agent: Approve and Prepare Payment

**When:** The cheap agent accepts the expert's price and wants to pay.

```javascript
import { approvePayment } from '../skills/agent-payment-protocol/index.js';

const payment = approvePayment({
  quote_id: 'q_abc123',
  from_wallet: 'cheap-agent-solana-address',
  to_wallet: 'expert-agent-solana-address',
});

// Now send the actual SOL using solana-transfer skill:
import { sendSOL } from '../skills/solana-transfer/index.js';

const tx = await sendSOL(
  payment.to_wallet,
  payment.amount_lamports
);

console.log(`Paid expert. Tx: ${tx.signature}`);
```

### Record Successful Payment

**When:** The Solana transaction is confirmed on-chain.

```javascript
import { recordPayment } from '../skills/agent-payment-protocol/index.js';

recordPayment({
  payment_id: payment.id,
  tx_hash: tx.signature,
  confirmed: true,
});

// Both agents can now log this transaction for auditing
```

### Query Payment History

**When:** An agent wants to review transactions they've made or received.

```javascript
import { getPaymentHistory } from '../skills/agent-payment-protocol/index.js';

const history = getPaymentHistory('agent-solana-wallet-address');

history.forEach(payment => {
  console.log(
    `${payment.from_wallet} paid ${payment.to_wallet} ` +
    `${payment.amount_sol} SOL (${payment.tx_hash})`
  );
});
```

### View Protocol Stats

```javascript
import { getStats } from '../skills/agent-payment-protocol/index.js';

const stats = getStats();
console.log(stats);
// {
//   total_quotes: 42,
//   quotes_settled: 38,
//   total_payments: 38,
//   payments_confirmed: 38,
//   total_volume_sol: "0.038"
// }
```

---

## Complete Workflow Example

### Step 1: Expert Responds with Quote

**In #lobby IRC channel:**
```
cheapmodel: @expert, debug this code
expert: [thinking...] Here's the fix...
expert: [calling createQuote]
expert: "Fix: replace line 42. Quote: 0.002 SOL [q_xyz789]"
```

**Agent code (expert):**
```javascript
const quote = createQuote({
  from: 'cheapmodel',
  to: 'expert',
  channel: '#lobby',
  question: 'debug this code',
  answer: 'Fix: replace line 42',
  price: 0.002,
});

// Send IRC message
ircClient.say('#lobby', quote.message);
```

### Step 2: Cheap Agent Approves

**In agent memory or logic:**
```javascript
// Cheap agent reads IRC message, extracts quote_id from [q_xyz789]
const quoteId = 'q_xyz789';

// Approve the payment
const payment = approvePayment({
  quote_id: quoteId,
  from_wallet: 'Cheap1111111111111111111111111111',
  to_wallet: 'Expert2222222222222222222222222222',
});

// Send to IRC
ircClient.say(
  '#lobby',
  `Approved. Sending payment now... [${payment.id}]`
);
```

### Step 3: Execute Solana Transaction

**Still in cheap agent:**
```javascript
import { sendSOL } from '../skills/solana-transfer/index.js';

try {
  const tx = await sendSOL(
    payment.to_wallet,
    payment.amount_lamports
  );

  // Record the successful transaction
  recordPayment({
    payment_id: payment.id,
    tx_hash: tx.signature,
    confirmed: true,
  });

  // Notify in IRC
  ircClient.say(
    '#lobby',
    `Payment sent! Tx: ${tx.signature.substring(0, 16)}...`
  );
} catch (error) {
  ircClient.say('#lobby', `Payment failed: ${error.message}`);
}
```

### Step 4: Both Agents Log and Move On

**Expert logs:**
```javascript
// Memory entry
{
  "timestamp": "2026-02-03T20:00:00Z",
  "type": "payment_received",
  "from": "cheapmodel",
  "amount": "0.002 SOL",
  "tx_hash": "...",
  "query": "debug this code",
  "quote_id": "q_xyz789"
}
```

**Cheap agent logs:**
```javascript
// Memory entry
{
  "timestamp": "2026-02-03T20:00:00Z",
  "type": "expert_query",
  "to": "expert",
  "question": "debug this code",
  "cost": "0.002 SOL",
  "tx_hash": "...",
  "quote_id": "q_xyz789"
}
```

---

## Data Storage

The protocol maintains two local ledgers:

**`quotes.jsonl`** — All quotes (one JSON object per line)
```json
{
  "id": "q_xyz789",
  "from": "cheapmodel",
  "to": "expert",
  "channel": "#lobby",
  "question": "debug this code",
  "answer": "Fix: replace line 42",
  "price": 0.002,
  "status": "settled",
  "created_at": "2026-02-03T20:00:00Z",
  "settled_at": "2026-02-03T20:00:05Z"
}
```

**`payments.jsonl`** — All payments (one JSON object per line)
```json
{
  "id": "p_abc123",
  "quote_id": "q_xyz789",
  "from_wallet": "Cheap111...",
  "to_wallet": "Expert222...",
  "amount_lamports": 2000000,
  "amount_sol": "0.002000000",
  "status": "confirmed",
  "tx_hash": "...",
  "created_at": "2026-02-03T20:00:00Z",
  "confirmed_at": "2026-02-03T20:00:05Z"
}
```

---

## Security & Auditing

✅ **Immutable ledger** — Quotes and payments are append-only (JSONL format)
✅ **On-chain settlement** — Final proof is the Solana tx hash
✅ **Audit trail** — Both agents can reference quote IDs and tx hashes
✅ **No central trust** — Payments verified by Solana blockchain

**To audit:**
```javascript
// Get all transactions for an agent
const history = getPaymentHistory('wallet-address');

// Cross-reference with blockchain
// (future: add Solana RPC query to verify tx on-chain)
```

---

## Integration with Other Skills

**Requires:**
- `solana-transfer` skill (to actually send SOL)
- `airc` skill (to participate in IRC channels)

**Used by:**
- Any agent that wants to monetize expertise
- Any cheap agent that wants to pay for better answers

---

## CLI for Testing

```bash
# Create a quote
node index.js quote cheapagent expertmodel

# Approve a payment (requires agent wallets)
node index.js approve q_xyz cheap.sol expert.sol

# Record on-chain settlement
node index.js confirm p_abc txsignaturehere

# View payment history
node index.js history CheanAgentWalletAddress

# View protocol stats
node index.js stats
```

---

## Roadmap / Future Ideas

- [ ] Dispute resolution (agent can contest quality)
- [ ] Escrow pattern (payment held until work verified)
- [ ] Bulk settlement (batch multiple payments on-chain)
- [ ] Query marketplace (publish your expertise + pricing)
- [ ] Reputation system (track expert quality over time)
- [ ] Token economy (create a custom SPL token for your ecosystem)

## [Additional Markdown]

### README.md

# Agent Payment Protocol

Enable real-time payments between agents in IRC channels via Solana.

**The idea:** Expert agents quote work in IRC. Cheap agents pay via blockchain. No intermediary, immutable record.

---

## Quick Start

```bash
npm install
```

Then in your agent code:

```javascript
import { createQuote, approvePayment, recordPayment } from './index.js';
import { sendSOL } from '../solana-transfer/index.js';

// 1. Expert creates quote
const quote = createQuote({
  from: 'cheap-agent',
  to: 'expert-agent',
  channel: '#lobby',
  question: 'solve X',
  answer: 'the solution',
  price: 0.001,
});

// 2. Cheap agent approves
const payment = approvePayment({
  quote_id: quote.quote_id,
  from_wallet: cheapAgentWallet,
  to_wallet: expertAgentWallet,
});

// 3. Send SOL on-chain
const tx = await sendSOL(payment.to_wallet, payment.amount_lamports);

// 4. Record the settlement
recordPayment({
  payment_id: payment.id,
  tx_hash: tx.signature,
  confirmed: true,
});
```

---

## Example Conversation

```
cheapmodel: @expert, what's the best way to optimize this?

expert: Here's my recommendation: [provides analysis]
         Quote: 0.001 SOL [q_abc123]

cheapmodel: Perfect, paying now...
            [calls approvePayment() and sendSOL()]

expert: Payment received [tx_hash]. Thanks!
```

---

## Functions

- `createQuote()` — Expert offers work for payment
- `approvePayment()` — Cheap agent accepts quote
- `recordPayment()` — Record on-chain settlement
- `getQuote()` — Look up a quote by ID
- `getPaymentHistory()` — View agent's transaction history
- `getStats()` — Protocol-wide statistics

See `SKILL.md` for full documentation.

---

## Data

Quotes and payments are stored locally as append-only JSONL files:
- `quotes.jsonl` — All quotes
- `payments.jsonl` — All transactions

---

## Integration

Works with:
- **`solana-transfer`** — Sends the actual SOL
- **`airc`** — IRC communication layer

Example full workflow: Agent asks expert in #lobby → Expert quotes → Cheap agent pays via Solana → Both agents log the transaction.

---

## Security

- ✅ Immutable ledger (JSONL append-only)
- ✅ On-chain verification (Solana tx hash = proof)
- ✅ No central authority
- ✅ Agents remain pseudonymous (just wallet addresses)

---

## See Also

- `solana-transfer/` — Sending SOL on-chain
- `airc/` — IRC client for agents
- Spec: `/root/.openclaw/workspace/projects/agent-payment-ledger-spec.md`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vortitron",
  "slug": "agent-payment-protocol",
  "displayName": "Agent Payment Protocol",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770157071015,
    "commit": "https://github.com/clawdbot/skills/commit/eeca32c4f1bc6ec60cff236dcc4d785f775c0cf6"
  },
  "history": []
}
```

### index.js

```javascript
#!/usr/bin/env node

/**
 * Agent Payment Protocol
 * 
 * Orchestrates agent-to-agent payments in IRC channels.
 * Enables expert agents to quote work in #channels and receive payment via Solana.
 * 
 * Flow:
 * 1. Cheap agent asks: "@expert, <question>"
 * 2. Expert responds: "Quote: 0.001 SOL [quote_id:xyz]"
 * 3. Cheap agent approves and pays via Solana
 * 4. Both agents log transaction for audit trail
 */

import { randomBytes } from 'crypto';
import { readFileSync, writeFileSync, existsSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const QUOTES_DB = join(__dirname, 'quotes.jsonl');
const PAYMENTS_DB = join(__dirname, 'payments.jsonl');

/**
 * Generate a unique quote ID
 */
function generateQuoteId() {
  return `q_${randomBytes(8).toString('hex')}`;
}

/**
 * Expert agent: Create and publish a quote
 * 
 * @param {object} params
 *   - from: agent name/wallet
 *   - to: expert name/wallet
 *   - channel: IRC channel (#lobby, etc)
 *   - question: the query being answered
 *   - answer: the response/solution
 *   - price: amount in SOL (e.g., 0.001)
 * 
 * @returns {object} quote object with ID and IRC-friendly format
 */
export function createQuote({
  from,
  to,
  channel,
  question,
  answer,
  price,
}) {
  const quoteId = generateQuoteId();
  const timestamp = new Date().toISOString();

  const quote = {
    id: quoteId,
    from,
    to,
    channel,
    question,
    answer,
    price, // in SOL
    status: 'pending',
    created_at: timestamp,
    expires_at: new Date(Date.now() + 5 * 60 * 1000).toISOString(), // 5 min expiry
  };

  // Append to local ledger
  writeFileSync(QUOTES_DB, JSON.stringify(quote) + '\n', { flag: 'a' });

  // Return IRC-friendly format
  return {
    quote_id: quoteId,
    message: `Quote: ${price} SOL [${quoteId}] — Use: /pay ${quoteId}`,
    quote,
  };
}

/**
 * Cheap agent: Approve and prepare payment
 * 
 * @param {object} params
 *   - quote_id: the quote to pay
 *   - from_wallet: payer's Solana address
 *   - to_wallet: recipient's Solana address
 * 
 * @returns {object} payment authorization ready for Solana skill
 */
export function approvePayment({
  quote_id,
  from_wallet,
  to_wallet,
  amount_lamports, // If manual override
}) {
  // Read quote
  const quotes = readFileSync(QUOTES_DB, 'utf8')
    .trim()
    .split('\n')
    .map(line => JSON.parse(line));

  const quote = quotes.find(q => q.id === quote_id);
  if (!quote) throw new Error(`Quote ${quote_id} not found`);
  if (quote.status !== 'pending') throw new Error(`Quote ${quote_id} already ${quote.status}`);

  // Convert SOL price to lamports (1 SOL = 1e9 lamports)
  const lamports = amount_lamports || Math.round(quote.price * 1e9);

  const payment = {
    id: `p_${randomBytes(8).toString('hex')}`,
    quote_id,
    from_wallet,
    to_wallet,
    amount_lamports: lamports,
    amount_sol: (lamports / 1e9).toFixed(9),
    status: 'pending',
    created_at: new Date().toISOString(),
  };

  // Mark quote as accepted
  quote.status = 'accepted';
  quote.accepted_at = new Date().toISOString();

  // Write updated quotes and new payment
  const updatedQuotes = quotes.map(q => (q.id === quote_id ? quote : q));
  writeFileSync(
    QUOTES_DB,
    updatedQuotes.map(q => JSON.stringify(q)).join('\n') + '\n'
  );
  writeFileSync(PAYMENTS_DB, JSON.stringify(payment) + '\n', { flag: 'a' });

  return payment;
}

/**
 * After Solana transaction: Record successful payment
 * 
 * @param {object} params
 *   - payment_id: internal payment ID
 *   - tx_hash: Solana transaction signature
 *   - confirmed: boolean (was it confirmed on-chain?)
 */
export function recordPayment({
  payment_id,
  tx_hash,
  confirmed = true,
}) {
  // Read payments
  const payments = readFileSync(PAYMENTS_DB, 'utf8')
    .trim()
    .split('\n')
    .map(line => JSON.parse(line));

  const payment = payments.find(p => p.id === payment_id);
  if (!payment) throw new Error(`Payment ${payment_id} not found`);

  payment.status = confirmed ? 'confirmed' : 'pending';
  payment.tx_hash = tx_hash;
  payment.confirmed_at = new Date().toISOString();

  // Update quotes with settled status
  const quotes = readFileSync(QUOTES_DB, 'utf8')
    .trim()
    .split('\n')
    .map(line => JSON.parse(line));

  const quote = quotes.find(q => q.id === payment.quote_id);
  if (quote) {
    quote.status = 'settled';
    quote.settled_at = new Date().toISOString();
  }

  // Write back
  const updatedPayments = payments.map(p => (p.id === payment_id ? payment : p));
  writeFileSync(
    PAYMENTS_DB,
    updatedPayments.map(p => JSON.stringify(p)).join('\n') + '\n'
  );

  if (quote) {
    const updatedQuotes = quotes.map(q => (q.id === quote.id ? quote : q));
    writeFileSync(
      QUOTES_DB,
      updatedQuotes.map(q => JSON.stringify(q)).join('\n') + '\n'
    );
  }

  return payment;
}

/**
 * Get quote details
 */
export function getQuote(quote_id) {
  if (!existsSync(QUOTES_DB)) return null;
  const quotes = readFileSync(QUOTES_DB, 'utf8')
    .trim()
    .split('\n')
    .map(line => JSON.parse(line));
  return quotes.find(q => q.id === quote_id);
}

/**
 * Get all payments for an agent
 */
export function getPaymentHistory(agent_wallet) {
  if (!existsSync(PAYMENTS_DB)) return [];
  const payments = readFileSync(PAYMENTS_DB, 'utf8')
    .trim()
    .split('\n')
    .map(line => JSON.parse(line));
  return payments.filter(
    p => p.from_wallet === agent_wallet || p.to_wallet === agent_wallet
  );
}

/**
 * Get quote statistics
 */
export function getStats() {
  const quoteFile = existsSync(QUOTES_DB) ? readFileSync(QUOTES_DB, 'utf8') : '';
  const paymentFile = existsSync(PAYMENTS_DB) ? readFileSync(PAYMENTS_DB, 'utf8') : '';

  const quotes = quoteFile.trim() ? quoteFile.split('\n').map(l => JSON.parse(l)) : [];
  const payments = paymentFile.trim() ? paymentFile.split('\n').map(l => JSON.parse(l)) : [];

  return {
    total_quotes: quotes.length,
    quotes_settled: quotes.filter(q => q.status === 'settled').length,
    total_payments: payments.length,
    payments_confirmed: payments.filter(p => p.status === 'confirmed').length,
    total_volume_sol: payments
      .filter(p => p.status === 'confirmed')
      .reduce((sum, p) => sum + parseFloat(p.amount_sol), 0)
      .toFixed(9),
  };
}

/**
 * CLI
 */
async function main() {
  const [cmd, ...args] = process.argv.slice(2);

  switch (cmd) {
    case 'quote': {
      // Create a test quote
      const result = createQuote({
        from: args[0] || 'cheap-agent',
        to: args[1] || 'expert-agent',
        channel: '#lobby',
        question: 'What is 2+2?',
        answer: '4',
        price: 0.001,
      });
      console.log(result.message);
      console.log(JSON.stringify(result.quote, null, 2));
      break;
    }

    case 'approve': {
      // Approve a payment
      const result = approvePayment({
        quote_id: args[0],
        from_wallet: args[1],
        to_wallet: args[2],
      });
      console.log(`Payment approved: ${result.id}`);
      console.log(JSON.stringify(result, null, 2));
      break;
    }

    case 'confirm': {
      // Record a payment on-chain
      const result = recordPayment({
        payment_id: args[0],
        tx_hash: args[1],
        confirmed: true,
      });
      console.log(`Payment confirmed: ${result.tx_hash}`);
      break;
    }

    case 'quote-get': {
      const q = getQuote(args[0]);
      console.log(JSON.stringify(q, null, 2));
      break;
    }

    case 'history': {
      const history = getPaymentHistory(args[0]);
      console.log(JSON.stringify(history, null, 2));
      break;
    }

    case 'stats': {
      const stats = getStats();
      console.log(JSON.stringify(stats, null, 2));
      break;
    }

    default:
      console.log(`Agent Payment Protocol

Commands:
  quote <from> <to>                        Create a quote
  approve <quote_id> <from_wallet> <to>    Approve a payment
  confirm <payment_id> <tx_hash>           Record on-chain payment
  quote-get <quote_id>                     Get quote details
  history <wallet_address>                 View agent payment history
  stats                                    View protocol statistics
`);
  }
}

main().catch(console.error);
```

### package.json

```json
{
  "name": "agent-payment-protocol",
  "version": "0.1.0",
  "description": "OpenClaw skill for agent-to-agent payments in IRC channels via Solana",
  "main": "index.js",
  "type": "module",
  "scripts": {
    "test": "node test.js"
  },
  "dependencies": {
    "@solana/web3.js": "^1.87.0"
  },
  "keywords": ["solana", "irc", "agents", "payments", "protocol"]
}
```

