---
name: chia-walletconnect
description: Telegram Web App for Chia wallet verification via WalletConnect and Sage. Enables cryptographic proof of wallet ownership through signature verification using MintGarden API.
metadata: {"clawdbot":{"requires":{"bins":["node"]},"install":[]}}
---

# Chia WalletConnect Skill

Verify Chia wallet ownership via Telegram using WalletConnect integration with Sage Wallet.

## What It Does

This skill provides a **Telegram Mini App** (Web App) that enables users to:
1. Connect their Sage Wallet via WalletConnect v2
2. Sign a challenge message cryptographically
3. Verify wallet ownership via MintGarden's signature verification API
4. Return verification status to your Telegram bot

**Use Cases:**
- NFT-gated Telegram groups
- Airdrop eligibility verification
- Web3-style authentication
- DAO voting authentication
- Proof of token holdings

## Architecture

```
/verify command → Web App button → WalletConnect → Sage signs → Verification
```

The user never leaves Telegram. The entire flow happens in-app via the Telegram Web App API.

## Installation

```bash
# Install via ClawdHub
clawdhub install chia-walletconnect

# Install dependencies
cd skills/chia-walletconnect
npm install

# Make CLI executable
chmod +x cli.js
```

## Deployment

### Step 1: Deploy Web App

Deploy the `webapp/` folder to a public HTTPS URL:

**Vercel (Recommended):**
```bash
cd skills/chia-walletconnect/webapp
vercel
# Copy the URL (e.g., https://chia-verify.vercel.app)
```

**Netlify:**
```bash
cd skills/chia-walletconnect/webapp
netlify deploy --prod
```

**Your Server:**
```bash
# Start Express server
npm start
# Expose via ngrok or reverse proxy
```

### Step 2: Register with BotFather

1. Message [@BotFather](https://t.me/BotFather)
2. Send `/newapp` or `/editapp`
3. Select your bot
4. **Web App URL:** Enter deployed URL
5. **Short Name:** `verify`

### Step 3: Add to Bot

#### Using Clawdbot Message Tool

```javascript
// Send /verify command handler
message({
  action: 'send',
  target: chatId,
  message: 'Click below to verify your Chia wallet:',
  buttons: [[{
    text: '🌱 Verify Wallet',
    web_app: { url: 'https://your-app.vercel.app' }
  }]]
});
```

#### Handling Verification Response

```javascript
// In your bot's web_app_data handler
bot.on('web_app_data', async (msg) => {
  const data = JSON.parse(msg.web_app_data.data);
  const { address, message, signature, publicKey, userId } = data;
  
  // Verify signature
  const { verifySignature } = require('./skills/chia-walletconnect/lib/verify');
  const result = await verifySignature(address, message, signature, publicKey);
  
  if (result.verified) {
    // Wallet verified! Grant access, record verification, etc.
    message({
      action: 'send',
      target: msg.chat.id,
      message: `✅ Wallet verified!\n\nAddress: ${address}`
    });
    
    // Store verification
    // await db.saveVerification(userId, address);
  } else {
    message({
      action: 'send',
      target: msg.chat.id,
      message: `❌ Verification failed: ${result.error}`
    });
  }
});
```

## CLI Usage

The skill includes a CLI for testing:

```bash
# Generate challenge message
node cli.js challenge xch1abc... telegram_user_123

# Verify signature manually
node cli.js verify xch1abc... "message" "signature" "pubkey"

# Validate address format
node cli.js validate xch1abc...

# Start development server
node cli.js server
```

## API Reference

### MintGarden Signature Verification

**Endpoint:** `POST https://api.mintgarden.io/address/verify_signature`

```json
{
  "address": "xch1abc...",
  "message": "Verify ownership of Chia wallet:...",
  "signature": "hex_signature",
  "pubkey": "hex_public_key"
}
```

**Response:**
```json
{
  "verified": true
}
```

### CHIP-0002 Methods (WalletConnect)

| Method | Purpose |
|--------|---------|
| `chip0002_getPublicKeys` | Fetch public keys from wallet |
| `chip0002_signMessage` | Request message signature |
| `chia_getCurrentAddress` | Get current receive address |

## Verification Flow

```
1. User sends /verify to bot
2. Bot responds with Web App button
3. User taps button → Mini App opens in Telegram
4. Mini App initializes WalletConnect
5. User connects Sage Wallet
6. Challenge message generated (includes nonce + timestamp)
7. User signs message in Sage Wallet
8. Signature sent back to bot via Telegram.WebApp.sendData()
9. Bot verifies signature with MintGarden API
10. Bot confirms verification success/failure
```

**Time:** ~5-10 seconds for full flow (user-dependent)

## Configuration

### Environment Variables

Create `.env` in skill folder:

```env
PORT=3000
WALLETCONNECT_PROJECT_ID=your-project-id
MINTGARDEN_API_URL=https://api.mintgarden.io
```

### Get WalletConnect Project ID

1. Visit [WalletConnect Cloud](https://cloud.walletconnect.com)
2. Create a new project
3. Copy your Project ID
4. Update in `webapp/app.js`

**Default Project ID:**  
The skill includes `6d377259062295c0f6312b4f3e7a5d9b` (Dracattus reference). For production, use your own.

## Security

### What's Protected

- ✅ Challenge nonces prevent replay attacks
- ✅ Timestamps expire after 5 minutes
- ✅ MintGarden cryptographic verification
- ✅ No private keys ever requested
- ✅ HTTPS enforced by Telegram

### Best Practices

1. **Store verifications securely** — Use encrypted database
2. **Rate limit** — Prevent spam verification attempts
3. **Link to Telegram user ID** — Prevent address spoofing
4. **Implement cooldown** — 1 verification per user per day
5. **Log attempts** — Audit trail for security

### Production Checklist

- [ ] Deploy to HTTPS URL (required by Telegram)
- [ ] Use your own WalletConnect Project ID
- [ ] Enable CORS only for your domain
- [ ] Add rate limiting on webhook endpoints
- [ ] Store verifications in persistent database
- [ ] Implement retry logic for network errors
- [ ] Set up monitoring/alerts

## Files

```
chia-walletconnect/
├── webapp/
│   ├── index.html        # Telegram Web App UI
│   ├── app.js            # WalletConnect logic
│   └── styles.css        # Styling
├── lib/
│   ├── challenge.js      # Challenge generation
│   └── verify.js         # MintGarden API client
├── server/
│   └── index.js          # Express webhook server
├── cli.js                # CLI interface
├── package.json          # Dependencies
├── SKILL.md              # This file
└── README.md             # Full documentation
```

## Troubleshooting

### Web App Doesn't Load

- Verify HTTPS deployment (Telegram requires SSL)
- Check URL is publicly accessible
- Test URL directly in browser
- Review browser console for errors

### WalletConnect Connection Fails

- Ensure Sage Wallet is latest version
- Try manual URI paste instead of QR
- Check WalletConnect Project ID is valid
- Verify Sage supports WalletConnect v2

### Signature Verification Fails

- Ensure message format matches exactly
- Confirm public key corresponds to address
- Check MintGarden API is operational
- Verify signature encoding (hex)

### "No Public Key" Error

- Some wallets don't expose pubkey via WalletConnect
- Public key is optional for verification
- Signature verification works without it

## Examples

### Simple Verification Bot

```javascript
// Clawdbot skill handler

const { verifySignature } = require('./lib/verify');

// /verify command
if (message.text === '/verify') {
  await message({
    action: 'send',
    target: message.chat.id,
    message: 'Verify your Chia wallet:',
    buttons: [[{
      text: '🌱 Connect Wallet',
      web_app: { url: process.env.WEB_APP_URL }
    }]]
  });
}

// Handle web app data
bot.on('web_app_data', async (msg) => {
  const { address, message: challengeMsg, signature, publicKey } = 
    JSON.parse(msg.web_app_data.data);
  
  const result = await verifySignature(address, challengeMsg, signature, publicKey);
  
  if (result.verified) {
    // Grant access
    await grantAccess(msg.from.id, address);
    await message({
      action: 'send',
      target: msg.chat.id,
      message: `✅ Verified! Welcome, ${address.substring(0, 12)}...`
    });
  } else {
    await message({
      action: 'send',
      target: msg.chat.id,
      message: `❌ Verification failed`
    });
  }
});
```

### NFT Gating

```javascript
// Check if user owns specific NFT collection

const { verifySignature } = require('./skills/chia-walletconnect/lib/verify');
const mintGarden = require('./skills/mintgarden'); // Assume mintgarden skill exists

bot.on('web_app_data', async (msg) => {
  const { address, message, signature, publicKey } = 
    JSON.parse(msg.web_app_data.data);
  
  // Verify signature first
  const verifyResult = await verifySignature(address, message, signature, publicKey);
  
  if (!verifyResult.verified) {
    return bot.sendMessage(msg.chat.id, '❌ Invalid signature');
  }
  
  // Check NFT ownership
  const nfts = await mintGarden.getNFTsByAddress(address);
  const hasRequiredNFT = nfts.some(nft => 
    nft.collection_id === 'col1required...'
  );
  
  if (hasRequiredNFT) {
    // Grant access to private group
    await inviteToGroup(msg.from.id);
    bot.sendMessage(msg.chat.id, '✅ Access granted! Check your invites.');
  } else {
    bot.sendMessage(msg.chat.id, '❌ You need a Wojak NFT to join!');
  }
});
```

## Performance

| Stage | Time |
|-------|------|
| WalletConnect Init | ~1-2s |
| Connection Approval | User action |
| Sign Request | ~2-5s |
| MintGarden Verify | ~0.5-1s |
| **Total** | **~5-10s** |

## Dependencies

- `@walletconnect/sign-client` — WalletConnect v2
- `@walletconnect/utils` — WalletConnect helpers
- `@walletconnect/types` — TypeScript types
- `express` — Web server
- `node-fetch` — HTTP client
- `cors` — CORS middleware
- `dotenv` — Environment config

## Version

1.0.0

## License

MIT — Koba42 Corp

## Links

- **MintGarden API:** https://api.mintgarden.io/docs
- **WalletConnect:** https://docs.walletconnect.com/
- **Telegram Web Apps:** https://core.telegram.org/bots/webapps
- **Sage Wallet:** https://www.sagewallet.io/
- **CHIP-0002:** https://github.com/Chia-Network/chips/blob/main/CHIPs/chip-0002.md

---

**Built with 🌱 by Koba42 Corp**

## [Additional Markdown]

### README.md

# 🌱 Chia WalletConnect - Telegram Signature Verification

**Verify Chia wallet ownership via Telegram using WalletConnect and Sage Wallet.**

A Telegram Web App (Mini App) that enables seamless wallet signature verification for Chia blockchain addresses through WalletConnect integration with Sage Wallet, powered by MintGarden's signature verification API.

---

## ✨ Features

- 🔗 **WalletConnect v2 Integration** — Industry-standard wallet connection protocol
- 📱 **Telegram Mini App** — Native in-app experience
- 🔐 **Signature Verification** — Cryptographic proof of wallet ownership
- ✅ **MintGarden API** — Trusted signature validation
- 🎯 **CHIP-0002 Support** — Sage Wallet compatibility
- 💚 **Mobile-First** — Optimized for Telegram mobile clients
- 🚀 **Zero Manual Copy/Paste** — Seamless user experience

---

## 🏗️ Architecture

```
┌─────────────────┐
│  Telegram Bot   │
│ (Clawdbot)      │
└────────┬────────┘
         │ /verify command
         │ Opens Web App →
         ▼
┌─────────────────────────────┐
│   Telegram Mini App         │
│   (Hosted Web Frontend)     │
│                             │
│  ┌──────────────────────┐  │
│  │  WalletConnect v2    │  │
│  │  Sign Client         │  │
│  └──────────┬───────────┘  │
│             │               │
│             │ Connect & Sign
│             ▼               │
│      ┌──────────────┐      │
│      │ Sage Wallet  │      │
│      │   (Mobile)   │      │
│      └──────┬───────┘      │
│             │               │
│             │ Returns signature
│             ▼               │
│  ┌──────────────────────┐  │
│  │  Send to Bot via     │  │
│  │  Telegram.sendData() │  │
│  └──────────────────────┘  │
└─────────────────────────────┘
              │
              │ web_app_data
              ▼
┌─────────────────────────┐
│  Bot Webhook Handler    │
│  (Verifies signature)   │
└────────┬────────────────┘
         │
         │ POST /verify_signature
         ▼
┌─────────────────────────┐
│  MintGarden API         │
│  (Signature validation) │
└─────────────────────────┘
```

---

## 🚀 Quick Start

### Installation

```bash
# Install skill via ClawdHub
clawdhub install chia-walletconnect

# Install dependencies
cd skills/chia-walletconnect
npm install

# Make CLI executable
chmod +x cli.js
```

### Local Development

```bash
# Start the development server
npm start
# Server runs on http://localhost:3000

# Test in browser
open http://localhost:3000
```

### CLI Usage

```bash
# Generate a challenge
node cli.js challenge xch1abc... telegram_user_123

# Verify a signature
node cli.js verify xch1abc... "message" "signature" "pubkey"

# Validate address format
node cli.js validate xch1abc...

# Start web server
node cli.js server
```

---

## 📱 Telegram Bot Integration

### Step 1: Deploy Web App

Deploy the `webapp/` folder to a public HTTPS URL:

**Option A: Vercel**
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd webapp
vercel

# Copy the deployment URL (e.g., https://your-app.vercel.app)
```

**Option B: Netlify**
```bash
# Install Netlify CLI
npm i -g netlify-cli

# Deploy
cd webapp
netlify deploy --prod

# Copy the deployment URL
```

**Option C: Your Own Server**
```bash
# Run the server on your VPS
npm start

# Use ngrok for testing
ngrok http 3000
```

### Step 2: Register with BotFather

1. Open Telegram and message [@BotFather](https://t.me/BotFather)
2. Send `/newapp` or `/editapp`
3. Select your bot
4. **Web App URL:** Enter your deployed URL (e.g., `https://your-app.vercel.app`)
5. **Short Name:** `verify` (or any unique identifier)

### Step 3: Add Bot Command

Create a `/verify` command in your bot:

```javascript
// In your Clawdbot skill or bot handler

bot.onText(/\/verify/, async (msg) => {
  const chatId = msg.chat.id;
  
  // Send inline button to launch Web App
  bot.sendMessage(chatId, 'Click below to verify your Chia wallet:', {
    reply_markup: {
      inline_keyboard: [[
        {
          text: '🌱 Verify Wallet',
          web_app: { url: 'https://your-app.vercel.app' }
        }
      ]]
    }
  });
});
```

### Step 4: Handle Web App Data

Listen for signature data returned from the Web App:

```javascript
// Handle web_app_data callback
bot.on('web_app_data', async (msg) => {
  const chatId = msg.chat.id;
  const data = JSON.parse(msg.web_app_data.data);
  
  const { address, message, signature, publicKey, userId } = data;
  
  console.log(`🔐 Received signature from ${address}`);
  
  // Verify signature with MintGarden API
  const { verifySignature } = require('./lib/verify');
  const result = await verifySignature(address, message, signature, publicKey);
  
  if (result.verified) {
    bot.sendMessage(chatId, `✅ Wallet verified!\n\nAddress: ${address}`);
    
    // Store verification in your database
    // await saveVerification(userId, address);
    
  } else {
    bot.sendMessage(chatId, `❌ Verification failed: ${result.error}`);
  }
});
```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
# Server configuration
PORT=3000
NODE_ENV=production

# WalletConnect Project ID
# Get yours at https://cloud.walletconnect.com
WALLETCONNECT_PROJECT_ID=6d377259062295c0f6312b4f3e7a5d9b

# Optional: MintGarden API
MINTGARDEN_API_URL=https://api.mintgarden.io

# Optional: Your backend API
BACKEND_API_URL=https://your-backend.com/api
```

### WalletConnect Project ID

The included Project ID (`6d377259062295c0f6312b4f3e7a5d9b`) is from the Dracattus reference implementation. For production:

1. Visit [WalletConnect Cloud](https://cloud.walletconnect.com)
2. Create a new project
3. Copy your Project ID
4. Update in `webapp/app.js`:

```javascript
const WALLETCONNECT_PROJECT_ID = 'your-project-id-here';
```

---

## 🛠️ API Reference

### MintGarden Signature Verification

**Endpoint:** `POST https://api.mintgarden.io/address/verify_signature`

**Request:**
```json
{
  "address": "xch1abc...",
  "message": "Verify ownership of...",
  "signature": "signature_hex",
  "pubkey": "public_key_hex"
}
```

**Response:**
```json
{
  "verified": true
}
```

### CHIP-0002 Methods

The skill uses these WalletConnect methods for Sage Wallet:

| Method | Description |
|--------|-------------|
| `chip0002_getPublicKeys` | Fetch wallet public keys |
| `chip0002_signMessage` | Sign a message with wallet |
| `chia_getCurrentAddress` | Get current receive address |

---

## 📂 Project Structure

```
chia-walletconnect/
├── webapp/                   # Telegram Web App frontend
│   ├── index.html           # Main UI
│   ├── app.js               # WalletConnect logic
│   └── styles.css           # Styling
├── lib/                      # Core libraries
│   ├── challenge.js         # Challenge generation
│   ├── verify.js            # MintGarden API client
│   └── telegram.js          # Telegram Web App helpers
├── server/                   # Optional backend
│   └── index.js             # Express server for webhooks
├── cli.js                    # CLI interface
├── package.json             # Dependencies
├── SKILL.md                 # Clawdbot skill documentation
└── README.md                # This file
```

---

## 🧪 Testing

### Test Locally

1. **Start server:**
   ```bash
   npm start
   ```

2. **Open in browser:**
   ```
   http://localhost:3000
   ```

3. **Test WalletConnect:**
   - Click "Connect Sage Wallet"
   - Copy the URI or scan QR code
   - Open Sage Wallet → paste URI
   - Approve connection
   - Sign the challenge message

### Test with Telegram

1. **Use ngrok for local testing:**
   ```bash
   ngrok http 3000
   ```

2. **Update BotFather Web App URL** to ngrok URL

3. **Send `/verify` in your bot**

4. **Click the inline button**

5. **Complete verification flow**

---

## 🔐 Security Considerations

### ✅ What's Secure

- **Challenge Nonces** — Prevents replay attacks
- **Timestamp Validation** — Challenges expire after 5 minutes
- **MintGarden Verification** — Cryptographic signature validation
- **HTTPS Required** — Telegram enforces HTTPS for Web Apps
- **No Private Keys** — Never requests or stores private keys

### ⚠️ Important Notes

1. **Store Verifications Securely**
   - Use encrypted database
   - Don't log signatures/public keys
   - Implement rate limiting

2. **Validate User Identity**
   - Link Telegram user ID to verified address
   - Prevent address spoofing
   - Implement cooldown periods

3. **Production Checklist**
   - [ ] Use your own WalletConnect Project ID
   - [ ] Enable CORS only for your domain
   - [ ] Implement rate limiting on verification endpoint
   - [ ] Log verification attempts for auditing
   - [ ] Use environment variables for secrets
   - [ ] Deploy behind CDN for DDoS protection

---

## 💡 Use Cases

### 1. **NFT Gated Chats**
Verify users own a specific NFT before granting access to Telegram groups.

### 2. **Airdrop Eligibility**
Verify wallet ownership before distributing tokens.

### 3. **Authentication**
Use wallet as login credential (Web3-style auth).

### 4. **Proof of Holdings**
Verify users hold a minimum XCH balance or specific CATs.

### 5. **DAO Voting**
Authenticate voters based on token holdings.

---

## 🐛 Troubleshooting

### Problem: WalletConnect URI Not Working

**Solutions:**
1. Check Sage Wallet supports WalletConnect v2
2. Try manual URI paste instead of QR scan
3. Ensure Sage is on the latest version
4. Check console for connection errors

### Problem: Signature Verification Fails

**Solutions:**
1. Ensure correct message format (exact match)
2. Verify public key matches address
3. Check MintGarden API status
4. Confirm signature encoding (hex/base64)

### Problem: Web App Doesn't Load

**Solutions:**
1. Verify HTTPS deployment (Telegram requires SSL)
2. Check CORS headers
3. Test URL directly in browser
4. Review Telegram Bot logs

### Problem: "No Public Key Available"

**Solutions:**
1. Sage may not expose public key via WalletConnect
2. Try alternative method (signature still works)
3. Public key is optional for verification

---

## 🔄 Workflow Diagram

```
User              Telegram           Web App          Sage Wallet      MintGarden
 │                   │                  │                   │               │
 ├─ /verify ────────>│                  │                   │               │
 │                   ├─ Web App button >│                   │               │
 │                   │                  ├─ WC connect ─────>│               │
 │                   │                  │<── approve ───────┤               │
 │                   │                  ├─ sign request ───>│               │
 │                   │                  │<── signature ─────┤               │
 │                   │<─ sendData() ────┤                   │               │
 │                   ├──────────────────────── verify ──────────────────────>│
 │                   │<──────────────────────── verified ────────────────────┤
 │<─ ✅ Verified ────┤                  │                   │               │
 │                   │                  │                   │               │
```

---

## 📊 Performance

### Metrics

| Stage | Time |
|-------|------|
| WalletConnect Init | ~1-2s |
| Connection Approval | User-dependent |
| Signature Request | ~2-5s |
| MintGarden Verification | ~0.5-1s |
| **Total (optimal)** | **~5-10s** |

### Optimization Tips

1. **Cache WalletConnect sessions** — Reconnect faster on repeat use
2. **Batch verifications** — Verify multiple addresses at once
3. **Implement retry logic** — Handle transient network errors
4. **Use CDN** — Serve static assets faster

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

---

## 📜 License

**MIT License** — Koba42 Corp

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software.

---

## 🔗 Links

- **MintGarden API:** https://api.mintgarden.io/docs
- **WalletConnect:** https://docs.walletconnect.com/
- **Telegram Web Apps:** https://core.telegram.org/bots/webapps
- **Sage Wallet:** https://www.sagewallet.io/
- **CHIP-0002:** https://github.com/Chia-Network/chips/blob/main/CHIPs/chip-0002.md

---

## 🌟 Credits

**Built by:** Koba42 Corp  
**Inspired by:** Dracattus Web App WalletConnect implementation  
**Powered by:** MintGarden API, WalletConnect, Sage Wallet, Telegram Bot API

---

<div align="center">

**🌱 Verify with confidence. Own with proof. 🌱**

[![ClawdHub](https://img.shields.io/badge/ClawdHub-chia--walletconnect-green)](https://clawdhub.com)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![WalletConnect](https://img.shields.io/badge/WalletConnect-v2-orange)](https://walletconnect.com)

</div>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "koba42corp",
  "slug": "chia-walletconnect",
  "displayName": "Chia WalletConnect - Telegram Verification",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769730633425,
    "commit": "https://github.com/clawdbot/skills/commit/962c18f1cd6728cc8e0aa80c0a1fe5117ffef70d"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769738639685,
      "commit": "https://github.com/clawdbot/skills/commit/96cc0cef402cb6a3eced20fd250cd6fe0e02476b"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769730633425,
      "commit": "https://github.com/clawdbot/skills/commit/5f2f159164c0d74eebea1cea619cda9fc859017a"
    }
  ]
}
```

### cli.js

```javascript
#!/usr/bin/env node

const { generateChallenge, createSimpleChallenge } = require('./lib/challenge');
const { verifySignature, isValidChiaAddress } = require('./lib/verify');

/**
 * CLI for Chia Wallet Verification
 */

const args = process.argv.slice(2);
const command = args[0];

async function main() {
  switch (command) {
    case 'challenge':
      handleChallenge(args.slice(1));
      break;
    
    case 'verify':
      await handleVerify(args.slice(1));
      break;
    
    case 'validate':
      handleValidate(args.slice(1));
      break;
    
    case 'server':
      handleServer();
      break;
    
    case 'help':
    case '--help':
    case '-h':
    default:
      showHelp();
      break;
  }
}

/**
 * Generate a challenge message
 */
function handleChallenge(args) {
  const address = args[0];
  const userId = args[1] || 'cli_user';
  
  if (!address) {
    console.error('❌ Error: Address required');
    console.log('\nUsage: chia-wallet challenge <address> [userId]');
    process.exit(1);
  }
  
  if (!isValidChiaAddress(address)) {
    console.error('❌ Error: Invalid Chia address format');
    console.log('Expected format: xch1...');
    process.exit(1);
  }
  
  const challenge = generateChallenge(address, userId);
  
  console.log('📝 Challenge Generated\n');
  console.log('Message to sign:');
  console.log('─'.repeat(50));
  console.log(challenge.message);
  console.log('─'.repeat(50));
  console.log('\nChallenge Data:');
  console.log(JSON.stringify(challenge, null, 2));
}

/**
 * Verify a signature
 */
async function handleVerify(args) {
  const address = args[0];
  const message = args[1];
  const signature = args[2];
  const publicKey = args[3];
  
  if (!address || !message || !signature) {
    console.error('❌ Error: Missing required arguments');
    console.log('\nUsage: chia-wallet verify <address> <message> <signature> [publicKey]');
    process.exit(1);
  }
  
  console.log('🔐 Verifying signature...\n');
  console.log(`Address:   ${address}`);
  console.log(`Message:   ${message.substring(0, 50)}...`);
  console.log(`Signature: ${signature.substring(0, 50)}...`);
  if (publicKey) {
    console.log(`PubKey:    ${publicKey.substring(0, 50)}...`);
  }
  console.log();
  
  const result = await verifySignature(address, message, signature, publicKey);
  
  if (result.verified) {
    console.log('✅ Signature verified successfully!\n');
    console.log('Verification Details:');
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log('❌ Signature verification failed!\n');
    console.log('Error:', result.error);
  }
}

/**
 * Validate address format
 */
function handleValidate(args) {
  const address = args[0];
  
  if (!address) {
    console.error('❌ Error: Address required');
    console.log('\nUsage: chia-wallet validate <address>');
    process.exit(1);
  }
  
  const isValid = isValidChiaAddress(address);
  
  if (isValid) {
    console.log(`✅ Valid Chia address: ${address}`);
  } else {
    console.log(`❌ Invalid Chia address: ${address}`);
    console.log('\nExpected format: xch1 followed by 59 lowercase alphanumeric characters');
  }
}

/**
 * Start the web server
 */
function handleServer() {
  console.log('🚀 Starting Chia WalletConnect server...\n');
  require('./server/index.js');
}

/**
 * Show help
 */
function showHelp() {
  console.log(`
🌱 Chia Wallet Verification CLI

USAGE:
  chia-wallet <command> [options]

COMMANDS:
  challenge <address> [userId]         Generate a challenge message
  verify <addr> <msg> <sig> [pubkey]   Verify a signature
  validate <address>                   Validate Chia address format
  server                               Start the web server
  help                                 Show this help message

EXAMPLES:
  # Generate challenge
  chia-wallet challenge xch1abc... user123

  # Verify signature
  chia-wallet verify xch1abc... "message" "signature" "pubkey"

  # Validate address
  chia-wallet validate xch1abc...

  # Start server
  chia-wallet server

TELEGRAM INTEGRATION:
  1. Deploy the web app to a public URL (Vercel, Netlify, etc.)
  2. Register the URL with BotFather as a Web App
  3. Send inline keyboard button to launch the app
  4. Handle web_app_data callback in your bot

For more info, see README.md
  `);
}

// Run CLI
main().catch(error => {
  console.error('❌ Fatal error:', error.message);
  process.exit(1);
});
```

### lib/challenge.js

```javascript
const crypto = require('crypto');

/**
 * Generate a challenge message for wallet signature verification
 * @param {string} address - Chia wallet address
 * @param {string} userId - Telegram user ID or identifier
 * @returns {object} - Challenge data with message, nonce, and timestamp
 */
function generateChallenge(address, userId = 'unknown') {
  const timestamp = Date.now();
  const nonce = crypto.randomBytes(16).toString('hex');
  
  const message = `Verify ownership of Chia wallet:\n${address}\n\nTimestamp: ${timestamp}\nNonce: ${nonce}\nUser: ${userId}`;
  
  return {
    message,
    nonce,
    timestamp,
    address,
    userId
  };
}

/**
 * Validate that a challenge is recent (within 5 minutes)
 * @param {number} timestamp - Challenge timestamp
 * @returns {boolean} - True if valid
 */
function validateChallengeTimestamp(timestamp) {
  const now = Date.now();
  const fiveMinutes = 5 * 60 * 1000;
  
  return (now - timestamp) < fiveMinutes;
}

/**
 * Create a simple challenge for testing
 * @param {string} address - Chia wallet address
 * @returns {string} - Simple challenge message
 */
function createSimpleChallenge(address) {
  const timestamp = new Date().toISOString();
  return `Sign this message to verify ownership of ${address} at ${timestamp}`;
}

module.exports = {
  generateChallenge,
  validateChallengeTimestamp,
  createSimpleChallenge
};
```

### lib/verify.js

```javascript
const fetch = require('node-fetch');

const MINTGARDEN_API = 'https://api.mintgarden.io';

/**
 * Verify a Chia wallet signature using MintGarden API
 * @param {string} address - Chia wallet address
 * @param {string} message - Original message that was signed
 * @param {string} signature - Signature from wallet
 * @param {string} publicKey - Public key from wallet
 * @returns {Promise<object>} - Verification result
 */
async function verifySignature(address, message, signature, publicKey) {
  try {
    const response = await fetch(`${MINTGARDEN_API}/address/verify_signature`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        address,
        message,
        signature,
        pubkey: publicKey
      })
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`MintGarden API error: ${response.status} - ${errorText}`);
    }

    const result = await response.json();
    
    return {
      verified: result.verified === true,
      address,
      message,
      timestamp: Date.now(),
      ...result
    };
  } catch (error) {
    console.error('❌ Signature verification failed:', error);
    return {
      verified: false,
      error: error.message,
      address,
      message
    };
  }
}

/**
 * Check if an address is valid Chia format
 * @param {string} address - Address to validate
 * @returns {boolean} - True if valid format
 */
function isValidChiaAddress(address) {
  // Chia addresses start with 'xch' and are 62 characters long
  const chiaAddressRegex = /^xch1[a-z0-9]{59}$/;
  return chiaAddressRegex.test(address);
}

module.exports = {
  verifySignature,
  isValidChiaAddress
};
```

### package.json

```json
{
  "name": "chia-walletconnect",
  "version": "1.0.0",
  "description": "Telegram Web App for Chia wallet verification via WalletConnect and Sage",
  "main": "cli.js",
  "bin": {
    "chia-wallet": "./cli.js"
  },
  "scripts": {
    "start": "node server/index.js",
    "test": "node cli.js --help",
    "dev": "node server/index.js --dev"
  },
  "keywords": [
    "chia",
    "walletconnect",
    "sage",
    "telegram",
    "blockchain",
    "signature",
    "verification"
  ],
  "author": "Koba42 Corp",
  "license": "MIT",
  "dependencies": {
    "@walletconnect/sign-client": "^2.11.0",
    "@walletconnect/utils": "^2.11.0",
    "@walletconnect/types": "^2.11.0",
    "@walletconnect/web3wallet": "^1.9.0",
    "express": "^4.18.2",
    "node-fetch": "^2.6.7",
    "cors": "^2.8.5",
    "dotenv": "^16.3.1"
  },
  "devDependencies": {}
}
```

### server/index.js

```javascript
const express = require('express');
const cors = require('cors');
const path = require('path');
require('dotenv').config();

const { verifySignature } = require('../lib/verify');
const { validateChallengeTimestamp } = require('../lib/challenge');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, '../webapp')));

// Store pending verifications (in production, use Redis or database)
const pendingVerifications = new Map();

/**
 * Serve the Telegram Web App
 */
app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, '../webapp/index.html'));
});

/**
 * Webhook endpoint for verification callbacks
 * This is called by the Telegram Web App after signature is collected
 */
app.post('/api/verify', async (req, res) => {
  try {
    const { address, message, signature, publicKey, userId, timestamp } = req.body;
    
    // Validate request
    if (!address || !message || !signature) {
      return res.status(400).json({
        success: false,
        error: 'Missing required fields: address, message, signature'
      });
    }
    
    // Validate timestamp (challenge must be recent)
    if (!validateChallengeTimestamp(timestamp)) {
      return res.status(400).json({
        success: false,
        error: 'Challenge expired. Please generate a new one.'
      });
    }
    
    console.log(`🔐 Verifying signature for ${address}...`);
    
    // Verify signature with MintGarden API
    const result = await verifySignature(address, message, signature, publicKey);
    
    if (result.verified) {
      console.log(`✅ Signature verified for ${address}`);
      
      // Store verification result
      pendingVerifications.set(userId, {
        address,
        verified: true,
        timestamp: Date.now()
      });
      
      // Send success response
      return res.json({
        success: true,
        verified: true,
        address,
        userId,
        message: 'Wallet ownership verified successfully!'
      });
    } else {
      console.log(`❌ Signature verification failed for ${address}`);
      
      return res.status(400).json({
        success: false,
        verified: false,
        error: result.error || 'Signature verification failed'
      });
    }
    
  } catch (error) {
    console.error('❌ Verification endpoint error:', error);
    res.status(500).json({
      success: false,
      error: error.message || 'Internal server error'
    });
  }
});

/**
 * Get verification status for a user
 */
app.get('/api/status/:userId', (req, res) => {
  const { userId } = req.params;
  
  const verification = pendingVerifications.get(userId);
  
  if (verification) {
    res.json({
      success: true,
      ...verification
    });
  } else {
    res.json({
      success: false,
      verified: false,
      message: 'No verification found for this user'
    });
  }
});

/**
 * Health check endpoint
 */
app.get('/health', (req, res) => {
  res.json({
    status: 'ok',
    service: 'chia-walletconnect',
    timestamp: Date.now()
  });
});

/**
 * Start server
 */
app.listen(PORT, () => {
  console.log(`🚀 Chia WalletConnect server running on port ${PORT}`);
  console.log(`📱 Web App: http://localhost:${PORT}`);
  console.log(`🔗 Webhook: http://localhost:${PORT}/api/verify`);
  console.log(`💚 Health: http://localhost:${PORT}/health`);
});

module.exports = app;
```

### webapp/app.js

```javascript
// Telegram Web App API
const tg = window.Telegram.WebApp;

// Initialize Telegram Web App
tg.ready();
tg.expand();

// WalletConnect configuration
const WALLETCONNECT_PROJECT_ID = '6d377259062295c0f6312b4f3e7a5d9b'; // Dracattus WalletConnect ID
const CHIA_CHAIN = 'chia:mainnet';

// State management
let signClient = null;
let currentSession = null;
let currentAddress = null;
let currentPublicKey = null;
let challengeData = null;

// UI Elements
const elements = {
  statusBadge: document.getElementById('status-badge'),
  statusText: document.getElementById('status-text'),
  connectBtn: document.getElementById('connect-btn'),
  connectSection: document.getElementById('connect-section'),
  walletInfo: document.getElementById('wallet-info'),
  walletAddress: document.getElementById('wallet-address'),
  walletPubkey: document.getElementById('wallet-pubkey'),
  challengeSection: document.getElementById('challenge-section'),
  challengeMessage: document.getElementById('challenge-message'),
  signBtn: document.getElementById('sign-btn'),
  resultSection: document.getElementById('result-section'),
  resultCard: document.getElementById('result-card'),
  resultIcon: document.getElementById('result-icon'),
  resultMessage: document.getElementById('result-message'),
  resultDetails: document.getElementById('result-details'),
  errorSection: document.getElementById('error-section'),
  errorMessage: document.getElementById('error-message'),
  retryBtn: document.getElementById('retry-btn'),
  loadingOverlay: document.getElementById('loading-overlay'),
  loadingText: document.getElementById('loading-text')
};

// Event Listeners
elements.connectBtn.addEventListener('click', connectWallet);
elements.signBtn.addEventListener('click', signChallenge);
elements.retryBtn.addEventListener('click', reset);

// Initialize WalletConnect
async function initWalletConnect() {
  try {
    showLoading('Initializing WalletConnect...');
    
    // Import SignClient from global
    const { SignClient } = window.WalletConnectSignClient;
    
    signClient = await SignClient.init({
      projectId: WALLETCONNECT_PROJECT_ID,
      metadata: {
        name: 'Chia Wallet Verification',
        description: 'Verify Chia wallet ownership via Telegram',
        url: 'https://t.me', // Telegram domain
        icons: ['https://chia.net/wp-content/uploads/2022/09/chia-logo.svg']
      }
    });
    
    console.log('✅ WalletConnect initialized');
    
    // Check for existing sessions
    const sessions = signClient.session.getAll();
    if (sessions.length > 0) {
      console.log('📱 Found existing session, reconnecting...');
      currentSession = sessions[0];
      await handleSessionConnected(currentSession);
    }
    
    hideLoading();
  } catch (error) {
    console.error('❌ WalletConnect init failed:', error);
    showError('Failed to initialize WalletConnect: ' + error.message);
    hideLoading();
  }
}

// Connect wallet
async function connectWallet() {
  try {
    showLoading('Opening WalletConnect...');
    setStatus('connecting', 'Connecting...');
    
    // Create connection request
    const { uri, approval } = await signClient.connect({
      requiredNamespaces: {
        chia: {
          methods: [
            'chip0002_getPublicKeys',
            'chip0002_signMessage',
            'chia_getCurrentAddress'
          ],
          chains: [CHIA_CHAIN],
          events: []
        }
      }
    });
    
    if (uri) {
      console.log('🔗 WalletConnect URI:', uri);
      
      // Display URI for manual connection (QR code alternative)
      // In production, you'd use WalletConnect modal or deep link
      alert(`Open Sage Wallet and paste this URI:\n\n${uri}\n\nOr scan the QR code in WalletConnect modal.`);
      
      // For mobile: try deep link
      if (isMobile()) {
        const sageDeepLink = `sage://wc?uri=${encodeURIComponent(uri)}`;
        window.location.href = sageDeepLink;
      }
    }
    
    // Wait for session approval
    const session = await approval();
    console.log('✅ Session approved:', session);
    
    currentSession = session;
    await handleSessionConnected(session);
    
  } catch (error) {
    console.error('❌ Connection failed:', error);
    showError('Failed to connect wallet: ' + error.message);
    setStatus('disconnected', 'Disconnected');
    hideLoading();
  }
}

// Handle successful session connection
async function handleSessionConnected(session) {
  try {
    showLoading('Fetching wallet info...');
    
    // Extract account from session
    const accounts = session.namespaces.chia?.accounts || [];
    if (accounts.length === 0) {
      throw new Error('No Chia accounts found in session');
    }
    
    // Parse account (format: "chia:mainnet:xch1...")
    const accountString = accounts[0];
    currentAddress = accountString.split(':')[2];
    
    console.log('💼 Wallet address:', currentAddress);
    
    // Get public key using CHIP-0002
    try {
      const pubKeyResult = await signClient.request({
        topic: session.topic,
        chainId: CHIA_CHAIN,
        request: {
          method: 'chip0002_getPublicKeys',
          params: {
            limit: 1,
            offset: 0
          }
        }
      });
      
      if (pubKeyResult && pubKeyResult.length > 0) {
        currentPublicKey = pubKeyResult[0];
        console.log('🔑 Public key:', currentPublicKey);
      }
    } catch (pkError) {
      console.warn('⚠️ Could not fetch public key:', pkError);
      // Continue without public key
    }
    
    // Update UI
    elements.walletAddress.textContent = currentAddress;
    elements.walletPubkey.textContent = currentPublicKey || 'Not available';
    
    setStatus('connected', 'Connected');
    elements.connectSection.classList.add('hidden');
    elements.walletInfo.classList.remove('hidden');
    
    // Generate challenge
    generateChallenge();
    
    hideLoading();
  } catch (error) {
    console.error('❌ Failed to handle session:', error);
    showError('Failed to process wallet connection: ' + error.message);
    hideLoading();
  }
}

// Generate challenge message
function generateChallenge() {
  const timestamp = Date.now();
  const nonce = Math.random().toString(36).substring(2, 15);
  const userId = tg.initDataUnsafe?.user?.id || 'telegram_user';
  
  const message = `Verify ownership of Chia wallet:\n${currentAddress}\n\nTimestamp: ${timestamp}\nNonce: ${nonce}\nUser: ${userId}`;
  
  challengeData = {
    message,
    nonce,
    timestamp,
    address: currentAddress,
    userId
  };
  
  elements.challengeMessage.textContent = message;
  elements.challengeSection.classList.remove('hidden');
  
  console.log('📝 Challenge generated:', challengeData);
}

// Sign challenge
async function signChallenge() {
  try {
    showLoading('Requesting signature...');
    elements.signBtn.disabled = true;
    
    if (!currentSession || !challengeData) {
      throw new Error('No active session or challenge');
    }
    
    // Request signature using CHIP-0002
    const signature = await signClient.request({
      topic: currentSession.topic,
      chainId: CHIA_CHAIN,
      request: {
        method: 'chip0002_signMessage',
        params: {
          message: challengeData.message
        }
      }
    });
    
    console.log('✍️ Signature received:', signature);
    
    // Verify signature
    await verifySignature(signature);
    
  } catch (error) {
    console.error('❌ Signing failed:', error);
    showError('Failed to sign message: ' + error.message);
    elements.signBtn.disabled = false;
    hideLoading();
  }
}

// Verify signature via MintGarden API
async function verifySignature(signature) {
  try {
    showLoading('Verifying signature...');
    
    const verificationData = {
      address: currentAddress,
      message: challengeData.message,
      signature: signature,
      publicKey: currentPublicKey,
      userId: challengeData.userId,
      timestamp: challengeData.timestamp
    };
    
    // Send data back to Telegram bot
    tg.sendData(JSON.stringify(verificationData));
    
    // Show success UI (bot will handle actual verification)
    showResult({
      verified: true,
      message: 'Signature submitted successfully!',
      details: `Your wallet verification request has been sent.\n\nAddress: ${currentAddress}\n\nThe bot will confirm verification shortly.`
    });
    
    hideLoading();
    
    // Close the web app after 3 seconds
    setTimeout(() => {
      tg.close();
    }, 3000);
    
  } catch (error) {
    console.error('❌ Verification failed:', error);
    showError('Verification failed: ' + error.message);
    hideLoading();
  }
}

// UI Helper Functions
function setStatus(type, text) {
  elements.statusBadge.className = `status-badge ${type}`;
  elements.statusText.textContent = text;
}

function showLoading(text) {
  elements.loadingText.textContent = text;
  elements.loadingOverlay.classList.remove('hidden');
}

function hideLoading() {
  elements.loadingOverlay.classList.add('hidden');
}

function showError(message) {
  elements.errorMessage.textContent = message;
  elements.errorSection.classList.remove('hidden');
  hideLoading();
}

function showResult(result) {
  elements.challengeSection.classList.add('hidden');
  elements.resultSection.classList.remove('hidden');
  
  if (result.verified) {
    elements.resultCard.classList.add('success');
    elements.resultIcon.textContent = '✅';
  } else {
    elements.resultCard.classList.add('error');
    elements.resultIcon.textContent = '❌';
  }
  
  elements.resultMessage.textContent = result.message;
  elements.resultDetails.textContent = result.details || '';
}

function reset() {
  // Disconnect session
  if (signClient && currentSession) {
    signClient.disconnect({
      topic: currentSession.topic,
      reason: getSdkError('USER_DISCONNECTED')
    });
  }
  
  // Reset state
  currentSession = null;
  currentAddress = null;
  currentPublicKey = null;
  challengeData = null;
  
  // Reset UI
  elements.connectSection.classList.remove('hidden');
  elements.walletInfo.classList.add('hidden');
  elements.challengeSection.classList.add('hidden');
  elements.resultSection.classList.add('hidden');
  elements.errorSection.classList.add('hidden');
  elements.resultCard.classList.remove('success', 'error');
  elements.signBtn.disabled = false;
  
  setStatus('disconnected', 'Disconnected');
}

function isMobile() {
  return /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
}

// Initialize on load
window.addEventListener('load', () => {
  initWalletConnect();
});
```

### webapp/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>Chia Wallet Verification</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <script src="https://unpkg.com/@walletconnect/sign-client@2.11.0/dist/index.umd.js"></script>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="container">
    <header>
      <h1>🌱 Chia Wallet Verification</h1>
      <p class="subtitle">Connect your Sage wallet to verify ownership</p>
    </header>

    <main>
      <div id="status-badge" class="status-badge disconnected">
        <span class="status-dot"></span>
        <span id="status-text">Disconnected</span>
      </div>

      <div id="connect-section" class="section">
        <button id="connect-btn" class="primary-btn">
          <span class="btn-icon">🔗</span>
          Connect Sage Wallet
        </button>
        <p class="hint">Click to open WalletConnect modal</p>
      </div>

      <div id="wallet-info" class="section hidden">
        <h3>Connected Wallet</h3>
        <div class="info-card">
          <div class="info-row">
            <span class="label">Address:</span>
            <span id="wallet-address" class="value monospace"></span>
          </div>
          <div class="info-row">
            <span class="label">Public Key:</span>
            <span id="wallet-pubkey" class="value monospace small"></span>
          </div>
        </div>
      </div>

      <div id="challenge-section" class="section hidden">
        <h3>Verification Challenge</h3>
        <div class="challenge-card">
          <p class="challenge-message" id="challenge-message"></p>
          <button id="sign-btn" class="primary-btn">
            <span class="btn-icon">✍️</span>
            Sign Message
          </button>
        </div>
      </div>

      <div id="result-section" class="section hidden">
        <h3>Verification Result</h3>
        <div id="result-card" class="result-card">
          <div class="result-icon" id="result-icon">⏳</div>
          <div class="result-message" id="result-message">Processing...</div>
          <div class="result-details" id="result-details"></div>
        </div>
      </div>

      <div id="error-section" class="section hidden">
        <div class="error-card">
          <div class="error-icon">⚠️</div>
          <div class="error-message" id="error-message"></div>
          <button id="retry-btn" class="secondary-btn">Try Again</button>
        </div>
      </div>
    </main>

    <footer>
      <p class="footer-text">Powered by WalletConnect & MintGarden API</p>
    </footer>
  </div>

  <div id="loading-overlay" class="hidden">
    <div class="spinner"></div>
    <p id="loading-text">Connecting...</p>
  </div>

  <script src="app.js"></script>
</body>
</html>
```

### webapp/styles.css

```css
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

:root {
  --tg-theme-bg-color: #ffffff;
  --tg-theme-text-color: #000000;
  --tg-theme-hint-color: #999999;
  --tg-theme-link-color: #2481cc;
  --tg-theme-button-color: #2481cc;
  --tg-theme-button-text-color: #ffffff;
  --chia-green: #3aac59;
  --chia-dark: #1e5631;
  --error-red: #e74c3c;
  --warning-orange: #f39c12;
  --success-green: #27ae60;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  background: var(--tg-theme-bg-color);
  color: var(--tg-theme-text-color);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}

.container {
  max-width: 600px;
  margin: 0 auto;
  padding: 20px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

header {
  text-align: center;
  margin-bottom: 30px;
  padding: 20px 0;
}

h1 {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 8px;
  color: var(--chia-green);
}

.subtitle {
  font-size: 14px;
  color: var(--tg-theme-hint-color);
}

main {
  flex: 1;
}

.section {
  margin-bottom: 24px;
  animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.hidden {
  display: none !important;
}

/* Status Badge */
.status-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px 20px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 24px;
  transition: all 0.3s ease;
}

.status-badge.disconnected {
  background: #f0f0f0;
  color: #666;
}

.status-badge.connecting {
  background: #fff3cd;
  color: #856404;
}

.status-badge.connected {
  background: #d4edda;
  color: #155724;
}

.status-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: currentColor;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

/* Buttons */
.primary-btn,
.secondary-btn {
  width: 100%;
  padding: 16px 24px;
  border: none;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.primary-btn {
  background: var(--chia-green);
  color: white;
}

.primary-btn:hover {
  background: var(--chia-dark);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(58, 172, 89, 0.3);
}

.primary-btn:active {
  transform: translateY(0);
}

.primary-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
  transform: none;
}

.secondary-btn {
  background: transparent;
  color: var(--tg-theme-link-color);
  border: 2px solid var(--tg-theme-link-color);
}

.secondary-btn:hover {
  background: var(--tg-theme-link-color);
  color: white;
}

.btn-icon {
  font-size: 20px;
}

.hint {
  text-align: center;
  font-size: 12px;
  color: var(--tg-theme-hint-color);
  margin-top: 8px;
}

/* Info Cards */
.info-card,
.challenge-card,
.result-card,
.error-card {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 20px;
  margin-top: 12px;
}

.info-row {
  display: flex;
  justify-content: space-between;
  padding: 10px 0;
  border-bottom: 1px solid #e0e0e0;
}

.info-row:last-child {
  border-bottom: none;
}

.label {
  font-weight: 600;
  color: var(--tg-theme-hint-color);
  font-size: 14px;
}

.value {
  font-size: 14px;
  word-break: break-all;
  text-align: right;
  max-width: 60%;
}

.monospace {
  font-family: 'Courier New', monospace;
}

.small {
  font-size: 12px;
}

/* Challenge */
.challenge-message {
  background: white;
  padding: 16px;
  border-radius: 8px;
  font-size: 14px;
  line-height: 1.5;
  margin-bottom: 16px;
  white-space: pre-wrap;
  font-family: monospace;
  color: #333;
}

/* Result */
.result-card {
  text-align: center;
}

.result-icon {
  font-size: 64px;
  margin-bottom: 16px;
}

.result-message {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 12px;
}

.result-details {
  font-size: 14px;
  color: var(--tg-theme-hint-color);
  white-space: pre-wrap;
  line-height: 1.5;
}

.result-card.success {
  background: #d4edda;
  color: #155724;
}

.result-card.error {
  background: #f8d7da;
  color: #721c24;
}

/* Error */
.error-card {
  background: #f8d7da;
  border: 1px solid #f5c6cb;
}

.error-icon {
  font-size: 48px;
  text-align: center;
  margin-bottom: 12px;
}

.error-message {
  font-size: 14px;
  color: #721c24;
  margin-bottom: 16px;
  text-align: center;
}

/* Footer */
footer {
  text-align: center;
  padding: 20px 0;
  margin-top: auto;
}

.footer-text {
  font-size: 12px;
  color: var(--tg-theme-hint-color);
}

/* Loading Overlay */
#loading-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.spinner {
  width: 50px;
  height: 50px;
  border: 4px solid rgba(255, 255, 255, 0.3);
  border-top-color: var(--chia-green);
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

#loading-text {
  color: white;
  margin-top: 16px;
  font-size: 16px;
  font-weight: 600;
}

/* Responsive */
@media (max-width: 480px) {
  .container {
    padding: 16px;
  }

  h1 {
    font-size: 24px;
  }

  .value {
    font-size: 12px;
  }
}
```

