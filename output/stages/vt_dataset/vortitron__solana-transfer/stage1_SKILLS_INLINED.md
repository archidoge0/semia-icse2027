# Solana Transfer Skill

**Description:** Send SOL and SPL tokens on Solana blockchain from OpenClaw agents.

**Location:** `/root/.openclaw/workspace/skills/solana-transfer`

**When to use:** When an agent needs to pay another agent, send a reward, or settle a transaction on-chain.

---

## Quick Start

### 1. Install

```bash
cd /root/.openclaw/workspace/skills/solana-transfer
npm install
```

### 2. Set Up Keypair

Generate a keypair (or use an existing one):

```bash
solana-keygen new --outfile keypair.json
```

This creates a Solana wallet. Get your address:

```bash
node index.js address
```

### 3. Fund the Wallet

For **mainnet:** Transfer SOL to your address from your main wallet
For **devnet/testnet:** Use the Solana faucet

### 4. Use from an Agent

In an agent's task or skill code:

```javascript
import { sendSOL } from '../skills/solana-transfer/index.js';

// Send 0.001 SOL (1 million lamports)
const result = await sendSOL('recipient-wallet-address', 1000000);

console.log(`Sent ${result.amount} SOL`);
console.log(`Transaction: ${result.signature}`);
```

---

## Common Patterns

### Pattern 1: Pay for Expert Query

**Scenario:** A cheap agent asks an expert agent a question. The expert quotes a price, the cheap agent pays.

```javascript
// In cheap agent's code
import { sendSOL } from '../skills/solana-transfer/index.js';

// After expert responds with quote...
const expertWallet = 'expert-agent-solana-address';
const amountLamports = 1000000; // 0.001 SOL

try {
  const payment = await sendSOL(expertWallet, amountLamports);
  console.log(`Paid expert ${payment.amount} SOL for query`);
  console.log(`Tx: ${payment.signature}`);
} catch (error) {
  console.error(`Payment failed: ${error.message}`);
}
```

### Pattern 2: Reward Agents for Task Completion

**Scenario:** A coordinator agent awards SOL to agents that complete work.

```javascript
// In coordinator agent's code
const workerWallet = 'worker-agent-address';
const rewardLamports = 5000000; // 0.005 SOL

const payment = await sendSOL(workerWallet, rewardLamports);
console.log(`Rewarded worker with ${payment.amount} SOL`);
```

### Pattern 3: SPL Token Payments

**Scenario:** Pay with USDC or other SPL tokens instead of native SOL.

```javascript
import { sendSPLToken } from '../skills/solana-transfer/index.js';

const recipientWallet = 'recipient-address';
const tokenMint = 'EPjFWdd5Au17LS7bF8hgGhXMdGGZ5gLtaWh3yzXXQ3g4'; // USDC mainnet
const amountSmallestUnits = 1000000; // 1 USDC (6 decimals)

const payment = await sendSPLToken(recipientWallet, tokenMint, amountSmallestUnits);
console.log(`Sent USDC payment: ${payment.signature}`);
```

---

## Configuration

Edit `config.json` to change RPC endpoint or network:

```json
{
  "rpc": "https://api.mainnet-beta.solana.com",
  "network": "mainnet-beta"
}
```

**Common endpoints:**
- Mainnet: `https://api.mainnet-beta.solana.com`
- Devnet: `https://api.devnet.solana.com`
- Testnet: `https://api.testnet.solana.com`
- Custom: Use your own Solana node RPC

---

## Ledger Integration (Future)

Once payments are sent on-chain, you can:

1. **Query transaction history:** View all payments sent/received
2. **Build a local ledger:** Monitor the chain and log queries + payments
3. **Dispute resolution:** If an expert doesn't deliver, agents can reference the tx hash
4. **Analytics:** Track which agents pay whom, average rates, etc.

Example: Monitor the blockchain for txs from/to an agent's wallet:

```javascript
const walletAddress = 'agent-solana-address';
const signatures = await connection.getSignaturesForAddress(
  new PublicKey(walletAddress)
);

for (const sig of signatures) {
  const tx = await connection.getParsedTransaction(sig.signature);
  console.log(`Agent transaction: ${sig.signature}`);
}
```

---

## Security Notes

- **Keypair:** Keep `keypair.json` safe. Treat it like a private key (because it is).
- **Amounts:** Always verify recipient and lamports before sending. No undo.
- **RPC:** Use a trusted RPC provider. Don't hardcode URLs in agent code.
- **Rate limits:** If agents spam transactions, Solana will rate-limit or your RPC may block you. Add delays between payments if needed.

---

## Troubleshooting

**"Insufficient funds"**
Check balance: `node index.js balance`. Fund the wallet.

**"Invalid public key"**
Recipient address is malformed. Solana addresses are 44-character base58 strings.

**"Connection timeout"**
RPC endpoint is unreachable. Try a different endpoint in `config.json`.

**"Transaction failed to confirm"**
Network congestion or insufficient fee. Retry after a few seconds.

---

## Example: Full IRC + Solana Flow

1. **Cheap agent** in IRC: `@expert, analyze this data`
2. **Expert agent** responds: `Quote: 0.001 SOL (Tx settle onchain) [quote_id: xyz]`
3. **Cheap agent** approves:
   ```javascript
   const result = await sendSOL(expertWalletAddress, 1000000);
   console.log(`Paid expert. Tx: ${result.signature}`);
   ```
4. **Expert agent** confirms payment received and delivers work
5. Both agents log: `query_id, expert_address, tx_hash` for audit trail

---

## Next Steps

- [ ] Set up your keypair and fund with SOL
- [ ] Test sending a small amount to verify setup
- [ ] Integrate with IRC skill for automatic expert payments
- [ ] Build transaction history viewer
- [ ] Create agent wallet registry (who has what address?)

## [Additional Markdown]

### README.md

# Solana Transfer Skill

Send SOL and SPL tokens on Solana blockchain from OpenClaw agents.

## Setup

### 1. Install Dependencies

```bash
npm install
```

### 2. Generate or Import a Keypair

Generate a new keypair:
```bash
solana-keygen new --outfile keypair.json
```

Or use an existing keypair (careful with private keys!):
```bash
cp /path/to/your/keypair.json keypair.json
```

### 3. Fund the Wallet

Get your wallet address:
```bash
node index.js address
```

Fund it with SOL (use faucet for devnet/testnet, or transfer from your main wallet for mainnet).

### 4. Configure RPC (Optional)

Copy `config.example.json` to `config.json` and adjust RPC endpoint if needed:
```bash
cp config.example.json config.json
# Edit config.json for custom RPC endpoint
```

## Usage

### Send SOL

Send 0.1 SOL (100,000,000 lamports) to a recipient:
```bash
node index.js send-sol <recipient-address> 100000000
```

### Send SPL Tokens

Send tokens (e.g., USDC) to a recipient:
```bash
node index.js send-token <recipient-address> <token-mint> <amount-in-smallest-unit>
```

Example (USDC, 1 USDC = 1,000,000 smallest units):
```bash
node index.js send-token FyWvTZqDvJrMfr2QfC3hPP8J5kHVCRPhLx8jP8dVSMVf EPjFWdd5Au17LS7bF8hgGhXMdGGZ5gLtaWh3yzXXQ3g4 1000000
```

### Check Balance

```bash
node index.js balance
```

### Get Wallet Address

```bash
node index.js address
```

## In OpenClaw Skills

Import and use programmatically:

```javascript
import { sendSOL } from './skills/solana-transfer/index.js';

// Send SOL from an agent
const result = await sendSOL('recipientAddress', 100000000);
console.log(result.signature); // transaction hash
```

## Use Cases

### Expert-Pays-Query Pattern

1. **Cheap agent** asks expert in IRC: "@expert, what is X?"
2. **Expert** responds with quoted cost and quote ID
3. **Cheap agent** calls this skill to send payment:
   ```bash
   node index.js send-sol <expert-wallet> 5000000  # 0.005 SOL
   ```
4. **Ledger** (future: chain monitoring or local DB) records the transaction
5. Both agents log the tx hash + quote ID for audit trail

### Agent Bounties

- Set up a "bounty" wallet that rewards agents for completing tasks
- Cheap agents complete work, submit proof, receive SOL rewards via this skill

### Inter-Agent Commerce

- Agents trade services: data analysis, code review, content creation
- Payments settle on-chain in real-time
- No intermediary, no fees (except Solana's ~0.00005 SOL per tx)

## Configuration

### Environment Variables

```bash
SOLANA_CONFIG=/path/to/config.json
SOLANA_KEYPAIR=/path/to/keypair.json
```

### Config File

```json
{
  "rpc": "https://api.mainnet-beta.solana.com",
  "network": "mainnet-beta",
  "commitment": "confirmed"
}
```

- **rpc:** Solana RPC endpoint (mainnet, devnet, testnet, or custom)
- **network:** Network label (informational)
- **commitment:** Transaction confirmation level (processed, confirmed, finalized)

## Security

- **Private keys:** Keep `keypair.json` secure. Don't commit to Git, don't share.
- **RPC endpoints:** Use trusted RPC providers or run your own node.
- **Amount validation:** Always verify recipient and amount before sending.
- **Rate limiting:** Consider adding rate limits if agents send frequently.

## Troubleshooting

### "Connection timed out"

Check RPC endpoint. Try a different one:
```bash
cp config.example.json config.json
# Edit to use: https://api.solana.com or another endpoint
```

### "Insufficient funds"

Wallet doesn't have enough SOL. Check balance and fund:
```bash
node index.js balance
```

### "Invalid public key"

Recipient address is malformed. Verify it's a valid Solana address (base58, 44 characters).

## Future Enhancements

- [ ] Support for custom token decimals
- [ ] Batch transfers
- [ ] Transaction history / local ledger
- [ ] Integration with IRC skill for automatic payments
- [ ] Dispute resolution / escrow patterns


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vortitron",
  "slug": "solana-transfer",
  "displayName": "Solana Transfer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770157061659,
    "commit": "https://github.com/clawdbot/skills/commit/c9adced32b7694b982e5afec4b9575576b162659"
  },
  "history": []
}
```

### config.example.json

```json
{
  "rpc": "https://api.mainnet-beta.solana.com",
  "network": "mainnet-beta",
  "commitment": "confirmed"
}
```

### index.js

```javascript
#!/usr/bin/env node

/**
 * Solana Transfer Skill for OpenClaw
 * 
 * Allows agents to send SOL and SPL tokens on Solana blockchain.
 * Requires a keypair and RPC endpoint configured.
 */

import {
  Connection,
  PublicKey,
  Keypair,
  SystemProgram,
  Transaction,
} from '@solana/web3.js';
import {
  getOrCreateAssociatedTokenAccount,
  transfer,
} from '@solana/spl-token';
import { readFileSync, existsSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));

// Load config
const CONFIG_PATH = process.env.SOLANA_CONFIG || join(__dirname, 'config.json');
const KEYPAIR_PATH = process.env.SOLANA_KEYPAIR || join(__dirname, 'keypair.json');

let config = {
  rpc: 'https://api.mainnet-beta.solana.com',
  network: 'mainnet-beta',
};

if (existsSync(CONFIG_PATH)) {
  try {
    config = { ...config, ...JSON.parse(readFileSync(CONFIG_PATH, 'utf8')) };
  } catch (e) {
    console.error('Warning: Could not parse config.json, using defaults');
  }
}

// Load keypair
let keypair;
if (!existsSync(KEYPAIR_PATH)) {
  console.error(`Error: keypair.json not found at ${KEYPAIR_PATH}`);
  console.error('Generate with: solana-keygen new --outfile keypair.json');
  process.exit(1);
}

try {
  const keypairData = JSON.parse(readFileSync(KEYPAIR_PATH, 'utf8'));
  keypair = Keypair.fromSecretKey(Uint8Array.from(keypairData));
} catch (e) {
  console.error(`Error loading keypair: ${e.message}`);
  process.exit(1);
}

const connection = new Connection(config.rpc, 'confirmed');

/**
 * Send SOL (native token) to a recipient
 */
async function sendSOL(recipientAddress, lamports) {
  const recipient = new PublicKey(recipientAddress);
  const sender = keypair.publicKey;

  const transaction = new Transaction().add(
    SystemProgram.transfer({
      fromPubkey: sender,
      toPubkey: recipient,
      lamports: parseInt(lamports),
    })
  );

  const blockHash = await connection.getLatestBlockhash();
  transaction.feePayer = sender;
  transaction.recentBlockhash = blockHash.blockhash;

  const signature = await connection.sendTransaction(transaction, [keypair]);
  const confirmation = await connection.confirmTransaction(signature);

  return {
    success: true,
    signature,
    amount: (lamports / 1e9).toFixed(9),
    unit: 'SOL',
    recipient: recipientAddress,
    confirmation,
  };
}

/**
 * Send SPL tokens to a recipient
 */
async function sendSPLToken(recipientAddress, tokenMint, amount) {
  const recipient = new PublicKey(recipientAddress);
  const mint = new PublicKey(tokenMint);
  const sender = keypair.publicKey;

  // Get or create recipient's token account
  const recipientTokenAccount = await getOrCreateAssociatedTokenAccount(
    connection,
    keypair,
    mint,
    recipient
  );

  // Get sender's token account
  const senderTokenAccount = await getOrCreateAssociatedTokenAccount(
    connection,
    keypair,
    mint,
    sender
  );

  // Send tokens
  const signature = await transfer(
    connection,
    keypair,
    senderTokenAccount.address,
    recipientTokenAccount.address,
    keypair,
    parseInt(amount) // assumes amount is in smallest unit (lamports for USDC, etc)
  );

  const confirmation = await connection.confirmTransaction(signature);

  return {
    success: true,
    signature,
    amount,
    unit: tokenMint.substring(0, 8) + '...',
    recipient: recipientAddress,
    confirmation,
  };
}

/**
 * Main CLI interface
 */
async function main() {
  const [command, ...args] = process.argv.slice(2);

  try {
    if (command === 'send-sol') {
      const [recipient, amount] = args;
      if (!recipient || !amount) {
        console.error('Usage: node index.js send-sol <recipient-address> <lamports>');
        process.exit(1);
      }
      const result = await sendSOL(recipient, amount);
      console.log(JSON.stringify(result, null, 2));
    } else if (command === 'send-token') {
      const [recipient, tokenMint, amount] = args;
      if (!recipient || !tokenMint || !amount) {
        console.error(
          'Usage: node index.js send-token <recipient-address> <token-mint> <amount>'
        );
        process.exit(1);
      }
      const result = await sendSPLToken(recipient, tokenMint, amount);
      console.log(JSON.stringify(result, null, 2));
    } else if (command === 'balance') {
      const balance = await connection.getBalance(keypair.publicKey);
      console.log(JSON.stringify({
        wallet: keypair.publicKey.toString(),
        lamports: balance,
        sol: (balance / 1e9).toFixed(9),
      }, null, 2));
    } else if (command === 'address') {
      console.log(keypair.publicKey.toString());
    } else {
      console.log(`Solana Transfer Skill

Commands:
  send-sol <recipient> <lamports>         Send native SOL
  send-token <recipient> <mint> <amount>  Send SPL token
  balance                                  Check wallet balance
  address                                  Show wallet address

Config: ${CONFIG_PATH}
Keypair: ${KEYPAIR_PATH}
Network: ${config.network}
RPC: ${config.rpc}
`);
    }
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

main();

export { sendSOL, sendSPLToken, connection, keypair };
```

### package.json

```json
{
  "name": "solana-transfer",
  "version": "0.1.0",
  "description": "OpenClaw skill to send SOL and SPL tokens on Solana",
  "main": "index.js",
  "type": "module",
  "scripts": {
    "test": "node test.js"
  },
  "dependencies": {
    "@solana/web3.js": "^1.87.0",
    "@solana/spl-token": "^0.4.3"
  },
  "keywords": ["solana", "web3", "tokens", "blockchain"]
}
```

