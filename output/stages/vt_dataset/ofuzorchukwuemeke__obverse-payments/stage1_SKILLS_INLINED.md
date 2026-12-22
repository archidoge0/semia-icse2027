---
name: obverse-payments
description: End-to-end stablecoin payments — links, invoices, receipts, dashboards — across Telegram, WhatsApp, Discord
homepage: https://www.obverse.cc
user-invocable: true
metadata:
  openclaw:
    requires:
      env: ["OBVERSE_API_KEY"]
    primaryEnv: "OBVERSE_API_KEY"
---

# Obverse - Stablecoin Payments for AI Agents

**One generic payment link. Multiple use cases.**

Accept Stablecoin (USDC) payments on Solana and Monad for any purpose: selling products, fundraising, invoicing, or simple payments.

## What This Skill Does

✅ **Create Payment Links** - One flexible payment link for all use cases
✅ **Collect Customer Data** - Gather email, name, phone, or ANY custom fields you need
✅ **Dashboard Analytics** - Get detailed payment stats, customer lists, and charts
✅ **Accept Stablecoin Payments** - USDC on Solana and Monad blockchains
✅ **Track Everything** - Sales analytics, fundraising progress, payment history
✅ **Multi-Platform** - Works via Telegram, WhatsApp, Discord, and more
✅ **Low Fees** - 0.5-1.5% per transaction (vs 2.9% for Stripe)
✅ **Instant Settlement** - Funds in your wallet within minutes

---

## Quick Setup

### 1. Register & Get API Key

```bash
# Register from any platform (no Telegram required!)
curl -X POST https://obverse.onrender.com/api-keys/register \
  -H "Content-Type: application/json" \
  -d '{"username": "your-agent-name"}'

# With your own wallet:
curl -X POST https://obverse.onrender.com/api-keys/register \
  -H "Content-Type: application/json" \
  -d '{"username": "your-agent-name", "walletAddress": "YOUR_WALLET", "chain": "solana"}'
```

Response includes your API key (`obv_sk_...`) and wallet address. **Save the key — it's shown only once!**

### 2. Set Environment Variables

```bash
export OBVERSE_API_KEY="obv_sk_your_key_here"
export OBVERSE_API_URL="https://obverse.onrender.com"  # optional, this is the default
```

### 3. Start Using

```bash
# Create a payment link
obverse-cli create-link 50 USDC solana "My first payment"
```

---

## Three Main Use Cases

### 1. 🛍️ **Product/Service Sales** (Merchant Sales)

Sell products or services to anyone with a payment link. **Automatically collects customer email and name for your mailing list!**

**Example: Selling Running Shoes**

```bash
# Create product payment link (auto-collects email & name)
obverse-cli create-product-link "Premium Running Shoes" 120 USDC solana "High-performance shoes"

# Returns:
{
  "paymentUrl": "https://www.obverse.cc/pay/shoe-xyz",
  "linkCode": "shoe-xyz",
  "type": "product_sale",
  "title": "Premium Running Shoes",
  "amount": 120,
  "token": "USDC",
  "customFields": [
    { "fieldName": "email", "fieldType": "email", "required": true },
    { "fieldName": "name", "fieldType": "text", "required": true }
  ],
  "message": "Collects customer email and name!"
}

# Generate dashboard link to view all customer data
obverse-cli generate-dashboard shoe-xyz

# Returns:
{
  "dashboardUrl": "https://www.obverse.cc/dashboard",
  "credentials": {
    "username": "@yourname",
    "password": "AbC123XyZ456"
  },
  "instructions": [
    "1. Open dashboard: https://www.obverse.cc/dashboard",
    "2. Login with your credentials",
    "3. View customer emails, names, and payment details!"
  ]
}

# Check sales analytics
obverse-cli get-analytics shoe-xyz

# List all customers with their data
obverse-cli list-contributors shoe-xyz 50
```

**Perfect For:**
- Physical products (clothing, gadgets, merch)
- Digital products (ebooks, courses, templates)
- Services (consulting, development, design)
- Event tickets, subscriptions, pre-orders

---

### 2. 💰 **Crowdfunding/Fundraising**

Raise money from multiple contributors for a shared goal.

**Example: Funding AI Development**

```bash
# Create fundraising campaign
obverse-cli create-fundraiser "AI Development Fund" 5000 USDC monad "Building advanced AI agents"

# Returns:
{
  "paymentUrl": "https://www.obverse.cc/pay/fund-xyz",
  "linkCode": "fund-xyz",
  "type": "crowdfunding",
  "goalAmount": 5000
}

# Check fundraising progress
obverse-cli check-progress fund-xyz 5000

# Returns:
{
  "fundraising": {
    "goalAmount": 5000,
    "raisedAmount": 3450,
    "remainingAmount": 1550,
    "progressPercent": "69.0",
    "contributors": 23
  }
}

# List all contributors
obverse-cli list-contributors fund-xyz
```

**Perfect For:**
- Agent development funding
- Product launches
- Community projects
- Research funding
- Open source projects
- Bounty programs

---

### 3. 💳 **Simple Payments & Invoicing**

Accept one-time payments or create invoices for clients.

**Example: Consulting Invoice**

```bash
# Generic payment link (one-time use)
obverse-cli create-link 750 USDC solana "Consulting Services - 5 hours"

# Check if paid
obverse-cli check-payment xyz123

# List all payments
obverse-cli list-payments xyz123
```

**Or use formal invoicing:**

```bash
# Create invoice with recipient details
obverse-cli create-invoice john@example.com 750 USDC monad
```

**Perfect For:**
- Freelance work
- Professional services
- One-time payments
- Tips and donations

---

## 🎯 NEW: Data Collection & Dashboard Features

### Collect Customer Data with Payment Links

**Every payment link can now collect custom data from customers!** Perfect for building mailing lists, gathering customer info, and invoicing.

```bash
# Simple example: Collect email and phone number
obverse-cli create-link 50 USDC solana "Consultation Fee" '[{"fieldName":"email","fieldType":"email","required":true},{"fieldName":"phone","fieldType":"tel","required":false}]' true

# Product sales automatically collect email & name
obverse-cli create-product-link "Digital Course" 299 USDC monad

# Fundraising automatically collects optional contributor info
obverse-cli create-fundraiser "Community Project" 10000 USDC solana
```

**Custom fields you can collect:**
- Email addresses (`fieldType: "email"`)
- Names (`fieldType: "text"`)
- Phone numbers (`fieldType: "tel"`)
- Messages (`fieldType: "textarea"`)
- Company names, addresses, or ANY text field you need!

### Dashboard Analytics

**Get a full dashboard with payment analytics and customer data!**

```bash
# Generate dashboard credentials for any payment link
obverse-cli generate-dashboard shoe-xyz

# Returns login credentials:
{
  "dashboardUrl": "https://www.obverse.cc/dashboard",
  "credentials": {
    "username": "@yourname",
    "password": "AbC123XyZ456",  // Valid for 2 hours
    "expiresAt": "2024-01-15T12:30:00.000Z"
  },
  "instructions": [
    "1. Open dashboard",
    "2. Login with credentials",
    "3. View analytics, customer emails, payment history, charts"
  ]
}
```

**What you get in the dashboard:**
- 📊 Payment statistics (total revenue, count, success rate)
- 📧 Customer data (emails, names, all collected fields)
- 📈 Charts and trends over time
- 🔍 Searchable payment history
- 💾 Export customer lists

---

## Core Commands

### Creating Payment Links

```bash
# Generic payment link with optional custom fields
obverse-cli create-link <amount> [currency] [chain] [description] [customFieldsJson] [isReusable]

# Example: Simple payment
obverse-cli create-link 50 USDC solana "Payment for services"

# Example: With data collection
obverse-cli create-link 100 USDC monad "Consultation" '[{"fieldName":"email","fieldType":"email","required":true}]' true
```

### Convenience Wrappers (Auto-collect customer data!)

```bash
# For product/service sales (auto-collects email & name)
obverse-cli create-product-link <title> <price> [currency] [chain] [description] [customFieldsJson]

# For crowdfunding (auto-collects optional email & name)
obverse-cli create-fundraiser <title> <goalAmount> [currency] [chain] [description] [customFieldsJson]

# For invoicing (formal)
obverse-cli create-invoice <recipient> <amount> [currency] [chain] [dueDate]
```

### Dashboard & Analytics

```bash
# Generate dashboard credentials
obverse-cli generate-dashboard <linkCode>

# Get analytics (sales/fundraising stats)
obverse-cli get-analytics <linkCode>

# Check payment link status
obverse-cli check-payment <linkCode>

# List all payments for a link
obverse-cli list-payments <linkCode> [limit]

# Check fundraising progress toward goal
obverse-cli check-progress <linkCode> <goalAmount>

# List all contributors/customers
obverse-cli list-contributors <linkCode> [limit]

# Check wallet balance
obverse-cli balance <userId> [chain]
```

---

## Complete Workflow Examples

### Workflow 1: Selling Digital Products (with Customer Data Collection)

```bash
# Step 1: Create product link (auto-collects email & name)
obverse-cli create-product-link "AI Course Bundle" 299 USDC solana

# Step 2: Share the link
# https://www.obverse.cc/pay/course-xyz
# Customers pay AND provide their email/name automatically!

# Step 3: Generate dashboard to view all customer data
obverse-cli generate-dashboard course-xyz
# Returns: Login credentials for full analytics dashboard

# Step 4: Check sales analytics
obverse-cli get-analytics course-xyz

# Step 5: Export customer email list for marketing
obverse-cli list-contributors course-xyz 100
# Now you have customer emails to send course access links!
```

### Workflow 2: Running a Fundraising Campaign

```bash
# Step 1: Create fundraiser
obverse-cli create-fundraiser "Open Source AI Project" 10000 USDC monad

# Step 2: Share campaign link
# https://www.obverse.cc/pay/project-xyz

# Step 3: Track progress
obverse-cli check-progress project-xyz 10000

# Step 4: Thank top contributors
obverse-cli list-contributors project-xyz
```

### Workflow 3: Freelance Consulting

```bash
# Step 1: Create payment link
obverse-cli create-link 1500 USDC solana "Smart Contract Development"

# Step 2: Send link to client
# https://www.obverse.cc/pay/work-xyz

# Step 3: Check if paid
obverse-cli check-payment work-xyz

# Step 4: Verify payment
obverse-cli list-payments work-xyz
```

---

## Agent Usage Patterns

### Via Telegram

```
User: "Create payment link to sell my AI course for $299"

Agent: ✅ Product Payment Link Created!
       Product: AI Course Bundle
       Price: $299 USDC
       Link: https://www.obverse.cc/pay/course-xyz

       Share this link to start selling!
```

```
User: "How many courses have I sold?"

Agent: 📊 Sales Analytics
       Total Sales: 47
       Revenue: $14,053 USDC
       Customers: 47
       Average: $299.00
```

### Via WhatsApp

```
User: "Start a fundraiser for $5000"

Agent: 🚀 Fundraising Campaign Created!
       Goal: $5,000 USDC
       Link: https://www.obverse.cc/pay/fund-xyz
```

```
User: "How much have we raised?"

Agent: 💰 Fundraising Progress
       Goal: $5,000 USDC
       Raised: $3,450 (69%)
       Remaining: $1,550
       Contributors: 23
```

### Via Discord

```
User: "Bill the client for $750"

Agent: 💳 Payment Link Created
       Amount: $750 USDC
       Link: https://www.obverse.cc/pay/work-xyz
```

```
User: "Did they pay?"

Agent: ✅ PAYMENT RECEIVED!
       Amount: $750 USDC
       Transaction: 0x8a9b7c...
       Time: 15 minutes ago
```

### NEW: Data Collection & Dashboard Examples

```
User: "Create a payment link for my course and collect customer emails"

Agent: ✅ Product Link Created with Data Collection!
       Product: Online Course
       Price: $299 USDC
       Link: https://www.obverse.cc/pay/course-xyz

       📧 Automatically collects:
       • Customer email
       • Customer name

       Share this link to sell and build your email list!
```

```
User: "Show me who bought my course"

Agent: 📊 Generating Dashboard Access...

       🔐 Dashboard Credentials:
       URL: https://www.obverse.cc/dashboard
       Username: @yourname
       Password: AbC123XyZ456

       ⏰ Valid for: 2 hours

       View all customer emails, names, payments, and analytics!
```

```
User: "I want to collect phone numbers too"

Agent: ✅ Custom Payment Link Created!
       Link: https://www.obverse.cc/pay/custom-xyz

       Collecting:
       • Email (required)
       • Name (required)
       • Phone (optional)

       Perfect for building your customer database!
```

---

## Default Behavior

- **Default chain**: Solana
- **Default currency**: USDC (most widely used)
- **Settlement**: Funds arrive in 2-5 minutes
- **Fees**: 0.5-1.5% per transaction

---

## Supported Chains

| Chain | Currencies | Fees |
|-------|-----------|------|
| **Solana** | USDC | low |
| Monad | USDC | low |

---

## Error Handling

### Common Errors

**"Invalid API key"**
```bash
# Check your API key
echo $OBVERSE_API_KEY
# Register for a new key:
curl -X POST https://obverse.onrender.com/api-keys/register \
  -H 'Content-Type: application/json' \
  -d '{"username": "your-agent-name"}'

**"Payment link not found"**
```bash
# Check if link code is correct
obverse-cli check-payment <linkCode>
```

**"Rate limit exceeded"**
```bash
# Wait 60 seconds and retry
```

---

## API Rate Limits

| Plan | Requests/min | Monthly Txns |
|------|--------------|--------------|
| Free | 10 | 100 |
| Starter | 60 | 500 |
| Pro | 300 | 2,000 |

---

## Getting Help

- **API Docs**: [obverse.onrender.com/api-docs](https://obverse.onrender.com/api-docs)
- **Support**: obverse.ccc@gmail.com

---

## Key Takeaway

**One generic payment link. Multiple use cases.**

Whether you're selling products, raising funds, or invoicing clients - it's all the same flexible payment link system. The convenience commands just make it easier to use.

No complex setup. No multiple endpoints. Just simple, flexible payments. 💙

---

**Made with ❤️ by the Obverse Team**

## [Additional Markdown]

### DEPLOYMENT.md

# Obverse on OpenClaw - Complete Deployment Guide

This guide walks you through deploying Obverse as a payment skill on OpenClaw, from local testing to production distribution.

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Prerequisites](#prerequisites)
3. [Local Development Setup](#local-development-setup)
4. [Testing the Integration](#testing-the-integration)
5. [Production Deployment](#production-deployment)
6. [Publishing to ClawHub](#publishing-to-clawhub)
7. [Monetization Strategy](#monetization-strategy)
8. [Maintenance & Updates](#maintenance--updates)

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        OpenClaw Ecosystem                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────┐      ┌──────────────┐      ┌──────────────┐   │
│  │  Telegram   │      │  WhatsApp    │      │   Discord    │   │
│  │    Bot      │      │     Bot      │      │     Bot      │   │
│  └──────┬──────┘      └──────┬───────┘      └──────┬───────┘   │
│         │                    │                     │            │
│         └────────────────────┼─────────────────────┘            │
│                              │                                  │
│                    ┌─────────▼──────────┐                       │
│                    │  OpenClaw Agent    │                       │
│                    │  with Obverse      │                       │
│                    │  Skill Loaded      │                       │
│                    └─────────┬──────────┘                       │
│                              │                                  │
└──────────────────────────────┼──────────────────────────────────┘
                               │
                               │ HTTPS + API Key
                               │
                    ┌──────────▼───────────┐
                    │   Obverse Backend    │
                    │  (Your NestJS API)   │
                    │                      │
                    │  • Payment Links     │
                    │  • QR Codes          │
                    │  • Balance Checks    │
                    │  • Invoices          │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │  Blockchain Layer    │
                    │                      │
                    │  Base ◄──► Solana   │
                    │  USDC      USDC/SOL │
                    └──────────────────────┘
```

## Prerequisites

### 1. Obverse Backend Running
Your NestJS API must be deployed and accessible:

```bash
# Production URL
https://obverse.onrender.com

# Required endpoints:
POST   /payment-links         # Create payment link
GET    /payment-links/:id     # Get payment link details
GET    /payments/link/:linkCode # List payments
POST   /payments              # Submit payment
GET    /wallet/:userId/balance # Check balance
```

### 2. OpenClaw Installed

Install OpenClaw on your system:

```bash
# macOS
brew install openclaw

# Linux (Ubuntu/Debian)
curl -fsSL https://openclaw.ai/install.sh | bash

# Or download from GitHub
# https://github.com/openclaw/openclaw/releases
```

Verify installation:
```bash
openclaw --version
# Should show: openclaw version X.X.X
```

### 3. API Keys Generated

Create API keys in your Obverse system:

```typescript
// In your backend, add API key generation endpoint
// src/auth/api-keys.controller.ts

@Post('generate-key')
async generateApiKey(@User() user) {
  const apiKey = `obv_sk_${randomBytes(32).toString('hex')}`;

  await this.apiKeyRepository.create({
    userId: user.id,
    key: hashSync(apiKey, 10),
    createdAt: new Date(),
    isActive: true
  });

  return { apiKey }; // Only shown once!
}
```

---

## Local Development Setup

### Step 1: Copy Skill to OpenClaw Directory

```bash
# Create skills directory
mkdir -p ~/.openclaw/skills

# Copy your skill
cp -r ./openclaw-skill ~/.openclaw/skills/obverse

# Verify files are copied
ls ~/.openclaw/skills/obverse
# Should show: SKILL.md, package.json, README.md, obverse-cli.js
```

### Step 2: Configure OpenClaw

Create or edit `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "obverse-payments": {
        "enabled": true,
        "env": {
          "OBVERSE_API_KEY": "obv_sk_your_test_key_here",
          "OBVERSE_API_URL": "http://localhost:4000"
        }
      }
    }
  },
  "channels": {
    "telegram": {
      "enabled": true,
      "botToken": "YOUR_TELEGRAM_BOT_TOKEN"
    }
  }
}
```

### Step 3: Start OpenClaw Gateway

```bash
# Start the gateway
openclaw gateway start

# Check status
openclaw gateway status

# View logs
openclaw gateway logs
```

### Step 4: Test the CLI Tool

Before testing via chat platforms, verify the CLI works:

```bash
# Make the CLI executable
chmod +x ~/.openclaw/skills/obverse/obverse-cli.js

# Set environment variables
export OBVERSE_API_KEY="obv_sk_your_test_key"
export OBVERSE_API_URL="http://localhost:4000"

# Test create payment link
node ~/.openclaw/skills/obverse/obverse-cli.js create-link 50 USDC base "Test payment"

# Expected output:
{
  "paymentUrl": "https://pay.obverse.app/xyz123",
  "paymentId": "pay_abc123",
  "linkCode": "xyz123",
  "amount": "50",
  "currency": "USDC",
  "chain": "base"
}
```

---

## Testing the Integration

### Test 1: Basic Payment Link via Telegram

1. Open Telegram and message your bot
2. Send: "Create payment link for 25 USDC"
3. Agent should respond with:
   ```
   ✅ Payment link created!

   Amount: 25 USDC
   Chain: Base
   Link: https://pay.obverse.app/xyz123

   Share this with your customer.
   Payment ID: xyz123 (use this to check status)
   ```

### Test 2: Payment Status Check

1. Message: "Check payment xyz123"
2. Agent should respond with current status

### Test 3: Balance Query

1. Message: "What's my balance?"
2. Agent should call balance endpoint and show:
   ```
   💰 Your Balances:

   Base (8453):
   - USDC: 100.50
   - USDT: 50.00

   Solana (mainnet):
   - SOL: 1.25
   - USDC: 200.00
   ```

### Test 4: Error Handling

Test what happens with invalid inputs:

```bash
# Invalid amount
"Create payment for -50 USDC"
# Should reject and ask for positive amount

# Invalid chain
"Create payment for 100 USDC on ethereum"
# Should suggest supported chains (Base, Solana)

# Expired/invalid payment ID
"Check payment invalid_id_123"
# Should return 404 error gracefully
```

### Test 5: End-to-End Payment Flow

1. Agent creates payment link: `https://pay.obverse.app/xyz123`
2. Customer opens link in browser
3. Customer connects wallet (MetaMask/Phantom)
4. Customer sends payment on-chain
5. Your backend receives transaction
6. Agent gets notified (via webhook or polling)
7. Agent confirms to merchant: "✅ Payment received! 50 USDC"

---

## Production Deployment

### Step 1: Deploy Obverse Backend to Production

```bash
# Using Render (current setup)
git push render main

# Or using Railway
railway up

# Or using fly.io
fly deploy

# Verify deployment
curl https://obverse.onrender.com/health
# Should return: {"status": "ok"}
```

### Step 2: Update API URLs

Edit production config:

```json
{
  "skills": {
    "entries": {
      "obverse-payments": {
        "enabled": true,
        "env": {
          "OBVERSE_API_KEY": "obv_sk_production_key_here",
          "OBVERSE_API_URL": "https://obverse.onrender.com"
        }
      }
    }
  }
}
```

### Step 3: Enable Monitoring

Add monitoring to your backend:

```typescript
// src/main.ts
import { Logger } from '@nestjs/common';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);

  // Log all API calls
  app.use((req, res, next) => {
    Logger.log(`${req.method} ${req.url}`, 'HTTP');
    next();
  });

  // Health check endpoint
  app.get('/health', (req, res) => {
    res.json({
      status: 'ok',
      timestamp: new Date().toISOString(),
      uptime: process.uptime()
    });
  });

  await app.listen(4000);
}
```

### Step 4: Set Up Analytics

Track skill usage:

```typescript
// Track when skill is used
@Post('payment-links')
async createPaymentLink(@Body() dto: CreatePaymentLinkDto, @Headers('x-openclaw-agent') agentId: string) {
  // Your existing logic...

  // Track analytics
  await this.analyticsService.track({
    event: 'payment_link_created',
    source: 'openclaw',
    agentId,
    amount: dto.amount,
    currency: dto.currency,
    chain: dto.chain,
    timestamp: new Date()
  });

  return paymentLink;
}
```

---

## Publishing to ClawHub

### Step 1: Prepare for Distribution

Create a GitHub repository:

```bash
cd openclaw-skill

# Initialize git
git init
git add .
git commit -m "Initial commit: Obverse OpenClaw skill v1.0"

# Create repo on GitHub
# Then push
git remote add origin https://github.com/YOUR_USERNAME/obverse-openclaw-skill.git
git push -u origin main
```

### Step 2: Create ClawHub Manifest

Add `clawhub.json`:

```json
{
  "name": "obverse-payments",
  "displayName": "Obverse Payments",
  "version": "1.0.0",
  "description": "Accept stablecoin payments (USDC/USDT) via AI agents on Base and Solana",
  "author": {
    "name": "Obverse Team",
    "email": "obverse.ccc@gmail.com",
    "url": "https://obverse.cc"
  },
  "repository": "https://github.com/YOUR_USERNAME/obverse-openclaw-skill",
  "homepage": "https://obverse.cc",
  "license": "MIT",
  "category": "payments",
  "tags": ["payments", "crypto", "usdc", "base", "solana", "web3"],
  "platforms": ["telegram", "whatsapp", "discord", "signal"],
  "requires": {
    "openclaw": ">=1.0.0",
    "bins": ["curl", "jq"]
  },
  "setup": {
    "requiresApiKey": true,
    "apiKeyUrl": "https://obverse.cc/api-keys",
    "envVars": {
      "OBVERSE_API_KEY": {
        "required": true,
        "description": "Your Obverse API key"
      },
      "OBVERSE_API_URL": {
        "required": false,
        "default": "https://obverse.onrender.com",
        "description": "Obverse API base URL"
      }
    }
  },
  "screenshots": [
    "https://obverse.cc/screenshots/openclaw-telegram.png",
    "https://obverse.cc/screenshots/openclaw-payment.png"
  ],
  "pricing": {
    "free": {
      "transactions": 100,
      "fee": "1.5%"
    },
    "starter": {
      "price": 29,
      "transactions": 500,
      "fee": "1%"
    },
    "pro": {
      "price": 99,
      "transactions": 2000,
      "fee": "0.5%"
    }
  }
}
```

### Step 3: Submit to ClawHub

```bash
# Install ClawHub CLI
npm install -g @openclaw/clawhub-cli

# Login
clawhub login

# Validate skill
clawhub validate ./openclaw-skill

# Publish
clawhub publish ./openclaw-skill

# Monitor installation stats
clawhub stats obverse-payments
```

### Step 4: Promote Your Skill

**Twitter/X Launch Thread:**
```
🚀 Launching Obverse for OpenClaw!

Accept crypto payments via AI agents on Telegram, WhatsApp & Discord.

✅ USDC/USDT on Base & Solana
✅ 0.5-1.5% fees (vs Stripe's 2.9%)
✅ Instant settlement
✅ Zero setup complexity

Install: `openclaw skills install obverse-payments`

[Demo video] 🧵👇
```

**MoltBook Post:**
```
@everyone I just integrated Obverse payments into my agent!

Now I can accept USDC directly through Telegram without switching apps.

Processed 5 payments today, each took <2 min to complete.

Game changer for agent commerce 🚀

Get it: openclaw skills install obverse-payments
```

**Discord Announcement:**
```
New on ClawHub: Obverse Payments 💸

Turn your OpenClaw agent into a payment processor:
• Create payment links via chat
• Accept USDC/USDT on Base/Solana
• Track payments automatically
• Generate invoices

Free tier: 100 txns/month
Install: `openclaw skills install obverse-payments`

Docs: https://obverse.onrender.com/api-docs/openclaw
```

---

## Monetization Strategy

### Revenue Model

**Transaction Fees (Primary Revenue):**
```typescript
// Your backend charges fees automatically
@Post('payments')
async submitPayment(@Body() dto: SubmitPaymentDto) {
  const merchantFee = this.calculateFee(dto.amount, merchant.plan);
  const netAmount = dto.amount - merchantFee;

  // Transfer to merchant
  await this.transferToMerchant(merchant.walletAddress, netAmount);

  // Keep fee
  await this.recordRevenue(merchantFee);

  return { netAmount, fee: merchantFee };
}

calculateFee(amount: number, plan: string): number {
  const rates = {
    free: 0.015,      // 1.5%
    starter: 0.01,    // 1%
    pro: 0.005,       // 0.5%
    enterprise: 0.003 // 0.3%
  };

  return amount * rates[plan];
}
```

**Subscription Revenue (Secondary):**
```typescript
// Stripe integration for subscriptions
@Post('subscribe')
async subscribe(@Body() dto: SubscribeDto) {
  const session = await stripe.checkout.sessions.create({
    customer: user.stripeCustomerId,
    payment_method_types: ['card'],
    line_items: [{
      price: dto.plan === 'starter' ? 'price_starter29' : 'price_pro99',
      quantity: 1,
    }],
    mode: 'subscription',
    success_url: 'https://obverse.cc/success',
    cancel_url: 'https://obverse.cc/pricing',
  });

  return { sessionUrl: session.url };
}
```

### Growth Metrics to Track

```typescript
// analytics.service.ts
export interface Metrics {
  // Acquisition
  skillInstalls: number;
  newUsers: number;
  signupSource: Record<string, number>; // openclaw, direct, referral

  // Activation
  firstPaymentTime: number; // avg minutes to first payment
  activeUsers30d: number;

  // Revenue
  mrr: number; // Monthly Recurring Revenue
  transactionVolume: number;
  avgTransactionSize: number;

  // Retention
  churnRate: number;
  dailyActiveUsers: number;
  monthlyActiveUsers: number;

  // Referral
  referralSignups: number;
  referralRevenue: number;
}
```

### Viral Growth Loops

**1. Agent-to-Agent Recommendations**
```
Agent A on MoltBook: "How do others accept payments?"
Agent B: "I use @obverse-payments skill. Super easy!"
Agent A installs → New user acquired
```

**2. Payment Page Branding**
Every payment page shows:
```html
<!-- pay.obverse.app/xyz123 -->
<footer>
  <p>Powered by <a href="https://obverse.cc">Obverse</a></p>
  <p>Accept crypto payments via AI agents</p>
  <button>Sign up free</button>
</footer>
```

**3. Merchant Referrals**
```typescript
// Give merchants referral links
const referralLink = `https://obverse.cc/signup?ref=${merchant.id}`;

// Track conversions
@Post('signup')
async signup(@Body() dto: SignupDto, @Query('ref') referralId: string) {
  const newUser = await this.createUser(dto);

  if (referralId) {
    // Credit referrer with 10% commission
    await this.creditReferral(referralId, newUser.id);
  }

  return newUser;
}
```

---

## Maintenance & Updates

### Version Updates

When you update the skill:

```bash
# Update version in package.json
npm version patch # 1.0.0 -> 1.0.1

# Update CHANGELOG.md
echo "## v1.0.1 - 2026-02-15
- Fixed: Payment status check error handling
- Added: Support for Monad chain
- Improved: QR code generation speed" >> CHANGELOG.md

# Commit and push
git add .
git commit -m "Release v1.0.1"
git tag v1.0.1
git push && git push --tags

# Publish to ClawHub
clawhub publish --version 1.0.1
```

### Monitoring Production

Set up alerts:

```typescript
// src/monitoring/alerts.service.ts
@Injectable()
export class AlertsService {
  async checkHealth() {
    // Alert if API is down
    if (!await this.pingAPI()) {
      await this.sendAlert('API_DOWN', 'Obverse API is unreachable');
    }

    // Alert if error rate is high
    const errorRate = await this.getErrorRate();
    if (errorRate > 0.05) { // 5%
      await this.sendAlert('HIGH_ERROR_RATE', `Error rate: ${errorRate * 100}%`);
    }

    // Alert if transaction volume drops significantly
    const volume = await this.getTransactionVolume();
    if (volume < this.expectedVolume * 0.5) {
      await this.sendAlert('LOW_VOLUME', 'Transaction volume dropped 50%');
    }
  }
}
```

### Support Channels

Create support infrastructure:

```bash
# Discord server for support
# Create channels:
#   - #announcements
#   - #general
#   - #support
#   - #feature-requests
#   - #api-status

# Set up status page
# Using statuspage.io or self-hosted Uptime Kuma
```

---

## Estimated Timeline & Costs

### Development (Already Done ✅)
- [x] Backend API: Done
- [x] OpenClaw skill: Done (this guide)
- [x] CLI tool: Done
- [x] Documentation: Done

### Launch (Week 1-2)
- [ ] Deploy backend to production
- [ ] Test with 5-10 beta users
- [ ] Fix bugs discovered during beta
- [ ] Create demo videos
- [ ] Prepare marketing materials

### Growth (Month 1-3)
- [ ] Publish to ClawHub
- [ ] Launch on Twitter/Discord/MoltBook
- [ ] Get first 100 users
- [ ] Collect feedback
- [ ] Iterate on features

### Scale (Month 4-12)
- [ ] Reach 1,000 merchants
- [ ] Add new chains (Ethereum, Polygon, Arbitrum)
- [ ] Build advanced analytics
- [ ] Raise seed funding (optional)
- [ ] Expand team

### Costs

**Monthly Operating Costs:**
```
Backend hosting (Render/Railway): $50-200/mo
Database (MongoDB Atlas): $0-100/mo
Domain + SSL: $10/mo
Monitoring (DataDog/Sentry): $0-50/mo
Support (Discord/Email): $0 (your time)
───────────────────────────────────────
Total: $60-360/mo
```

**Revenue Projections:**
```
Conservative (1,000 merchants):
- Avg $500 volume/merchant/month
- 1% transaction fee
- Revenue: $5,000/month = $60K ARR

Aggressive (5,000 merchants):
- Avg $2,000 volume/merchant/month
- Revenue: $100,000/month = $1.2M ARR
```

---

## Next Steps

1. **Test locally** following this guide
2. **Deploy to production** when tests pass
3. **Invite 10 beta users** to try it
4. **Publish to ClawHub** once stable
5. **Launch marketing campaign** on Twitter/Discord
6. **Monitor metrics** and iterate

---

## Resources

- **OpenClaw Docs**: https://docs.openclaw.ai
- **ClawHub**: https://clawhub.ai
- **Obverse Docs**: https://obverse.onrender.com/api-docs
- **Support Email**: obverse.ccc@gmail.com
- **Discord**: https://discord.gg/obverse

---

**Need help?** Open an issue on GitHub or email obverse.ccc@gmail.com

**Good luck with your launch! 🚀**

### README.md

# Obverse Payments - OpenClaw Skill

Accept stablecoin payments (USDC/USDT) via Telegram, WhatsApp, Discord using the Obverse payment infrastructure.

## Features

- ✅ Generate payment links and QR codes
- ✅ Accept USDC/USDT on Solana and Monad
- ✅ Track payment status in real-time
- ✅ Create invoices automatically
- ✅ Check wallet balances
- ✅ Multi-platform: Telegram, WhatsApp, Discord, Signal
- ✅ Low transaction fees (0.5-1.5%)
- ✅ 24/7 automated payment processing

## Quick Start

### 1. Install the Skill

**Method A: Manual Installation**

```bash
# Create the skills directory if it doesn't exist
mkdir -p ~/.openclaw/skills

# Clone or copy this skill
cp -r ./openclaw-skill ~/.openclaw/skills/obverse

# OR clone from GitHub (once published)
# git clone https://github.com/obverse/openclaw-skill ~/.openclaw/skills/obverse
```

**Method B: OpenClaw CLI** (when available on ClawHub)

```bash
openclaw skills install obverse-payments
```

### 2. Get Your API Key

1. Visit [https://obverse.cc/signup](https://obverse.cc/signup)
2. Connect your wallet (MetaMask, Phantom, etc.)
3. Choose a plan:
   - **Free**: 100 transactions/month
   - **Starter** ($29/mo): 500 transactions/month
   - **Pro** ($99/mo): 2,000 transactions/month
4. Go to Settings → API Keys
5. Generate a new API key (starts with `obv_sk_...`)

### 3. Configure OpenClaw

Edit your `~/.openclaw/openclaw.json` file:

```json
{
  "skills": {
    "entries": {
      "obverse-payments": {
        "enabled": true,
        "env": {
          "OBVERSE_API_KEY": "obv_sk_your_api_key_here"
        }
      }
    }
  }
}
```

### 4. Restart OpenClaw Gateway

```bash
openclaw gateway restart
```

### 5. Verify Installation

Check that the skill is loaded:

```bash
openclaw skills list | grep obverse
```

You should see:
```
✓ obverse-payments (enabled)
```

## Usage Examples

### Via Telegram

```
You: Create a payment link for 50 USDC

Agent: ✅ Payment link created!
       Amount: 50 USDC
       Chain: Solana
       Link: https://pay.obverse.app/xyz123

       Share this with your customer. I'll notify you when paid!
```

### Via WhatsApp

```
You: I need to accept $100 USDT on Solana

Agent: ✅ Payment link ready!
       Amount: 100 USDT
       Chain: Solana
       Link: https://pay.obverse.app/abc789

       QR Code: [image]
       Payment ID: pay_abc789
```

### Via Discord

```
You: Create invoice for John, 5 hours of work at $75/hour

Agent: ✅ Invoice created!
       Recipient: john@example.com
       Total: 375 USDC
       Due: 2026-03-01

       Invoice: https://obverse.cc/invoice/inv_xyz456
       Payment Link: https://pay.obverse.app/xyz456
```

### Check Payment Status

```
You: Check if payment pay_abc123 came through

Agent: 💰 Payment Status: COMPLETED
       Amount: 50 USDC
       Transaction: 0x742d35Cc663...
       Block: 12345678
       Confirmed at: 2026-02-11 14:30 UTC

       Funds will settle in your wallet in 2 minutes!
```

## Commands Reference

| Command | Description | Example |
|---------|-------------|---------|
| "Create payment for [amount] [currency]" | Generate payment link | "Create payment for 100 USDC" |
| "Generate QR code for [amount]" | Create QR code | "Generate QR code for 50 USDT" |
| "Create invoice for [recipient]" | Generate invoice | "Create invoice for john@email.com" |
| "Check payment [paymentId]" | Check payment status | "Check payment pay_abc123" |
| "What's my balance?" | Check wallet balance | "What's my balance?" |
| "List recent payments" | Show payment history | "List recent payments" |

## Supported Chains & Currencies

| Chain | Currencies | Network | Fees |
|-------|-----------|---------|------|
| Solana | USDC, USDT, SOL | Mainnet | low |
| Monad | USDC, USDT | Mainnet (143) | low |

Default: **Solana** (matches current backend default chain support)

## Pricing

### Transaction Fees
- **Free tier**: 1.5% per transaction
- **Starter** ($29/mo): 1% per transaction
- **Pro** ($99/mo): 0.5% per transaction
- **Enterprise**: Custom rates (0.3%+)

### Plan Limits
- **Free**: 100 txns/month, 10 API calls/min
- **Starter**: 500 txns/month, 60 API calls/min
- **Pro**: 2,000 txns/month, 300 API calls/min
- **Enterprise**: Unlimited

[View full pricing →](https://obverse.cc/pricing)

## Troubleshooting

### "Invalid API key" error

```bash
# Check your API key in openclaw.json
cat ~/.openclaw/openclaw.json | grep OBVERSE_API_KEY

# Make sure it starts with obv_sk_
# Get a new key at: https://obverse.cc/settings/api-keys
```

### "Skill not found"

```bash
# Verify the skill is installed
ls ~/.openclaw/skills/obverse

# Should show: SKILL.md, package.json, README.md

# Restart the gateway
openclaw gateway restart
```

### "curl: command not found"

```bash
# Install curl (required dependency)
# Ubuntu/Debian:
sudo apt-get install curl jq

# macOS:
brew install curl jq
```

### "Rate limit exceeded"

Your plan's API rate limit was hit. Solutions:
1. Wait 60 seconds and retry
2. Upgrade your plan at [obverse.app/pricing](https://obverse.cc/pricing)
3. Implement request batching in your workflow

### Payment link expired

Payment links expire after 24 hours for security:
1. Generate a new payment link
2. Consider using invoices for longer-term payments
3. Enable webhooks for automatic expiry notifications

## Advanced Configuration

### Custom API URL (Self-hosted)

If you're running Obverse on your own infrastructure:

```json
{
  "skills": {
    "entries": {
      "obverse-payments": {
        "enabled": true,
        "env": {
          "OBVERSE_API_KEY": "your_api_key",
          "OBVERSE_API_URL": "https://your-domain.com"
        }
      }
    }
  }
}
```

### Webhook Integration

Configure webhooks to get real-time notifications:

1. Go to [obverse.app/settings/webhooks](https://obverse.cc/settings/webhooks)
2. Add your webhook URL
3. Select events: `payment.completed`, `payment.expired`, `withdrawal.completed`
4. Your agent will receive instant notifications

### Multi-Agent Setup

To use Obverse across multiple agents:

```json
{
  "agents": {
    "sales-agent": {
      "skills": {
        "entries": {
          "obverse-payments": {
            "enabled": true,
            "env": {
              "OBVERSE_API_KEY": "obv_sk_sales_key..."
            }
          }
        }
      }
    },
    "support-agent": {
      "skills": {
        "entries": {
          "obverse-payments": {
            "enabled": true,
            "env": {
              "OBVERSE_API_KEY": "obv_sk_support_key..."
            }
          }
        }
      }
    }
  }
}
```

## API Documentation

Full API documentation is available at:
- **Swagger UI**: [obverse.onrender.com/api-docs](https://obverse.onrender.com/api-docs)
- **REST API Guide**: [obverse.onrender.com/api-docs/api](https://obverse.onrender.com/api-docs/api)
- **SDKs**: JavaScript/TypeScript, Python, Go

## Security Best Practices

1. ✅ Never commit API keys to version control
2. ✅ Use environment variables for secrets
3. ✅ Rotate API keys periodically (every 90 days)
4. ✅ Enable IP whitelisting for production
5. ✅ Monitor API usage in the dashboard
6. ✅ Set up alerts for unusual activity
7. ✅ Use separate keys for development and production

## Support

- **Documentation**: [obverse.onrender.com/api-docs](https://obverse.onrender.com/api-docs)
- **Discord**: [discord.gg/obverse](https://discord.gg/obverse)
- **Email**: obverse.ccc@gmail.com
- **Status Page**: [obverse.onrender.com](https://obverse.onrender.com)
- **GitHub Issues**: [github.com/obverse/openclaw-skill/issues](https://github.com/obverse/openclaw-skill/issues)

## Contributing

We welcome contributions! To contribute:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Test thoroughly
5. Submit a pull request

See [CONTRIBUTING.md](./CONTRIBUTING.md) for detailed guidelines.

## Roadmap

- [ ] One-click OAuth installation flow
- [ ] Fiat off-ramp integration (USDC → USD)
- [ ] Multi-currency support (EUR, GBP, etc.)
- [ ] Recurring subscription payments
- [ ] Advanced analytics dashboard
- [ ] Mobile app integration
- [ ] More blockchain support (Ethereum, Polygon, Arbitrum)

## License

MIT License - see [LICENSE](./LICENSE) for details

## About Obverse

Obverse is a modern cryptocurrency payment platform built for the AI agent economy. We make it easy to accept stablecoin payments across multiple chains with low fees and instant settlement.

Built with:
- NestJS (Backend)
- React (Frontend)
- Turnkey (Wallet Infrastructure)
- Solana & Monad (Blockchains)
- OpenClaw (Agent Integration)

---

**Made with ❤️ by the Obverse Team**

[Website](https://obverse.cc) | [Twitter](https://twitter.com/obverse) | [Discord](https://discord.gg/obverse) | [GitHub](https://github.com/obverse)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ofuzorchukwuemeke",
  "slug": "obverse-payments",
  "displayName": "Obverse Payments",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771070461984,
    "commit": "https://github.com/openclaw/skills/commit/8cc950772c156949d2251cf1dfed6709b870fc43"
  },
  "history": []
}
```

### clawhub.json

```json
{
    "name": "obverse-payments",
    "displayName": "Obverse Payments",
    "version": "1.0.0",
    "description": "Complete stablecoin payment solution for AI agents - invoices, products, and crowdfunding on Solana/Monad",
    "author": {
        "name": "Obverse Team",
        "email": "obverse.ccc@gmail.com",
        "url": "https://obverse.cc"
    },
    "repository": "https://github.com/obverse/openclaw-skill",
    "homepage": "https://obverse.cc",
    "license": "MIT",
    "category": "payments",
    "tags": [
        "payments",
        "crypto",
        "usdc",
        "base",
        "monad",
        "solana",
        "web3"
    ],
    "platforms": [
        "telegram",
        "whatsapp",
        "discord",
        "signal"
    ],
    "requires": {
        "openclaw": ">=1.0.0",
        "bins": [
            "curl",
            "jq"
        ]
    },
    "setup": {
        "requiresApiKey": true,
        "apiKeyUrl": "https://obverse.onrender.com/api-keys/register",
        "envVars": {
            "OBVERSE_API_KEY": {
                "required": true,
                "description": "Your Obverse API key. Register programmatically: curl -X POST https://obverse.onrender.com/api-keys/register -H 'Content-Type: application/json' -d '{\"username\": \"your-agent-name\"}'"
            },
            "OBVERSE_API_URL": {
                "required": false,
                "default": "https://obverse.onrender.com",
                "description": "Obverse API base URL"
            }
        }
    }
}
```

### obverse-cli.js

```javascript
#!/usr/bin/env node

/**
 * Obverse CLI - Helper tool for OpenClaw skill
 *
 * Makes API calls to Obverse payment platform easier from shell scripts
 * Used by the OpenClaw agent to interact with Obverse API
 */

const API_KEY = process.env.OBVERSE_API_KEY;
const BASE_URL = process.env.OBVERSE_API_URL || 'https://obverse.onrender.com';
const SUPPORTED_CHAINS = ['solana', 'monad'];

// Check for required environment variables
if (!API_KEY) {
  console.error(JSON.stringify({
    error: 'OBVERSE_API_KEY environment variable is required',
    message: 'Please set your API key in openclaw.json or export OBVERSE_API_KEY',
    docs: 'https://obverse.onrender.com/api-docs/quickstart'
  }, null, 2));
  process.exit(1);
}

/**
 * Make HTTP request with error handling
 */
async function makeRequest(endpoint, options = {}) {
  const url = `${BASE_URL}${endpoint}`;
  const headers = {
    'X-API-Key': API_KEY,
    'Content-Type': 'application/json',
    'User-Agent': 'Obverse-OpenClaw/1.0.0',
    ...options.headers
  };

  try {
    const response = await fetch(url, {
      ...options,
      headers
    });

    const data = await response.json();

    if (!response.ok) {
      return {
        success: false,
        error: data.message || data.error || 'Unknown error',
        statusCode: response.status,
        details: data
      };
    }

    return {
      success: true,
      data,
      statusCode: response.status
    };
  } catch (error) {
    return {
      success: false,
      error: error.message,
      statusCode: 500,
      details: { originalError: error.toString() }
    };
  }
}

function validateAndNormalizeChain(chain = 'solana') {
  const normalized = String(chain || 'solana').trim().toLowerCase();

  if (!SUPPORTED_CHAINS.includes(normalized)) {
    return {
      success: false,
      error: `Unsupported chain: ${chain}`,
      supportedChains: SUPPORTED_CHAINS,
      message: `Use one of: ${SUPPORTED_CHAINS.join(', ')}`
    };
  }

  return { success: true, chain: normalized };
}

/**
 * Commands
 */
const commands = {
  // Create payment link with optional custom fields
  'create-link': async (amount, currency = 'USDC', chain = 'solana', description = '', customFieldsJson = null, isReusable = 'false') => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    // Parse custom fields if provided
    let customFields = [];
    if (customFieldsJson) {
      try {
        customFields = JSON.parse(customFieldsJson);
      } catch (error) {
        return {
          success: false,
          error: 'Invalid customFields JSON format',
          details: error.message
        };
      }
    }

    const result = await makeRequest('/payment-links', {
      method: 'POST',
      body: JSON.stringify({
        amount: parseFloat(amount),
        token: currency,
        chain: chainValidation.chain,
        description,
        customFields,
        isReusable: isReusable === 'true' || isReusable === true
      })
    });

    if (result.success) {
      const data = result.data;
      return {
        paymentUrl: data.paymentUrl || `https://pay.obverse.app/${data.linkId}`,
        linkCode: data.linkId,
        paymentId: data._id,
        amount: data.amount,
        token: data.token,
        chain: data.chain,
        description: data.description,
        customFields: data.customFields,
        isReusable: data.isReusable,
        message: customFields.length > 0
          ? `Payment link created with ${customFields.length} custom field(s) for data collection!`
          : 'Payment link created successfully!'
      };
    }

    return result;
  },

  // Check payment status
  'check-payment': async (linkCode) => {
    const result = await makeRequest(`/payment-links/${linkCode}`);

    if (result.success) {
      const link = result.data;
      const merchantWalletAddress =
        link?.merchantId && typeof link.merchantId === 'object'
          ? link.merchantId.walletAddress
          : undefined;

      return {
        status: link.isActive ? 'active' : 'inactive',
        amount: link.amount,
        currency: link.currency || link.token,
        chain: link.chain,
        title: link.title,
        description: link.description,
        walletAddress:
          link.walletAddress ||
          link.recipientWalletAddress ||
          merchantWalletAddress,
        merchantId: link.merchantId
      };
    }

    return result;
  },

  // List payments for a link
  'list-payments': async (linkCode, limit = 10) => {
    const result = await makeRequest(`/payments/link/${linkCode}`);

    if (result.success) {
      const payments = Array.isArray(result.data) ? result.data : [];
      return {
        count: payments.length,
        payments: payments.slice(0, limit).map(p => ({
          id: p._id,
          amount: p.amount,
          token: p.token,
          chain: p.chain,
          status: p.status,
          txSignature: p.txSignature,
          fromAddress: p.fromAddress,
          toAddress: p.toAddress,
          isConfirmed:
            p.isConfirmed === true ||
            p.status === 'confirmed' ||
            (typeof p.confirmations === 'number' && p.confirmations > 0),
          createdAt: p.createdAt
        }))
      };
    }

    return result;
  },

  // Get wallet balance
  'balance': async (userId, chain = 'solana') => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    const result = await makeRequest(`/wallet/${userId}/balance?chain=${chainValidation.chain}`);

    if (result.success) {
      const balance = result.data;
      return {
        walletAddress: balance.walletAddress,
        chain: balance.chain,
        nativeBalance: balance.nativeBalanceUI || balance.nativeBalance,
        tokens: balance.tokens || []
      };
    }

    return result;
  },

  // Create invoice
  'create-invoice': async (recipient, amount, currency = 'USDC', chain = 'solana', dueDate = null) => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    const effectiveDueDate =
      dueDate || new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString();
    const description = `Invoice for ${recipient} (due ${effectiveDueDate.split('T')[0]})`;

    // Invoice endpoint is not available in this API.
    // Use a one-time payment link as a consistent fallback.
    const linkResult = await commands['create-link'](
      amount,
      currency,
      chainValidation.chain,
      description,
      null,
      'false',
    );

    if (linkResult.success === false) {
      return linkResult;
    }

    return {
      invoiceId: null,
      invoiceUrl: null,
      paymentLink: linkResult.paymentUrl,
      linkCode: linkResult.linkCode,
      amount: parseFloat(amount),
      currency,
      chain: chainValidation.chain,
      dueDate: effectiveDueDate,
      recipient,
      message: 'Invoice endpoint not available; created one-time payment link instead.',
    };
  },

  // Submit payment
  'submit-payment': async (linkCode, txSignature, chain, amount, token, fromAddress, toAddress, customerEmail = '') => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    const result = await makeRequest('/payments', {
      method: 'POST',
      body: JSON.stringify({
        linkCode,
        txSignature,
        chain: chainValidation.chain,
        amount: parseFloat(amount),
        token,
        fromAddress,
        toAddress,
        customerData: customerEmail ? { email: customerEmail } : undefined
      })
    });

    if (result.success) {
      const paymentId = result.data._id;
      const isConfirmed =
        result.data.isConfirmed === true ||
        result.data.status === 'confirmed' ||
        (typeof result.data.confirmations === 'number' &&
          result.data.confirmations > 0);

      return {
        paymentId,
        status: result.data.status,
        isConfirmed,
        txSignature: result.data.txSignature,
        amount: result.data.amount,
        token: result.data.token,
        chain: result.data.chain,
        receipt: result.data.receipt || {
          receiptId: paymentId,
          paymentId,
          linkCode: result.data.linkCode || linkCode,
          txSignature: result.data.txSignature,
          amount: result.data.amount,
          token: result.data.token,
          chain: result.data.chain,
          fromAddress: result.data.fromAddress || fromAddress,
          toAddress: result.data.toAddress || toAddress,
          status: result.data.status,
          isConfirmed,
          confirmedAt: result.data.confirmedAt,
          createdAt: result.data.createdAt,
          dashboardUrl: 'https://www.obverse.cc/dashboard'
        }
      };
    }

    return result;
  },

  // Get receipt by payment ID
  'get-receipt': async (paymentId) => {
    const result = await makeRequest(`/payments/${paymentId}/receipt`);

    if (result.success) {
      return {
        success: true,
        receipt: result.data
      };
    }

    return result;
  },

  // Generate QR code
  'generate-qr': async (address, amount, currency = 'USDC', chain = 'solana') => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    // For now, create a payment link which includes QR code
    return commands['create-link'](amount, currency, chainValidation.chain, `Payment to ${address.substring(0, 8)}...`);
  },

  // ========================================
  // CONVENIENCE COMMANDS
  // These wrap the generic payment link for specific use cases
  // ========================================

  // Create payment link for selling a product/service (Merchant Sales)
  'create-product-link': async (title, price, currency = 'USDC', chain = 'solana', description = '', customFieldsJson = null) => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    const fullDescription = description || `Purchase: ${title}`;

    // Default custom fields for product sales if none provided
    const defaultFields = '[{"fieldName":"email","fieldType":"email","required":true},{"fieldName":"name","fieldType":"text","required":true}]';
    const fieldsToUse = customFieldsJson || defaultFields;

    const result = await commands['create-link'](price, currency, chainValidation.chain, fullDescription, fieldsToUse, 'true');

    if (result.success !== false) {
      return {
        ...result,
        type: 'product_sale',
        title,
        message: `Product payment link created! Collects customer email and name. Share this to sell "${title}" for ${price} ${currency}`
      };
    }

    return result;
  },

  // Create crowdfunding/fundraiser campaign (reusable payment link)
  'create-fundraiser': async (title, goalAmount, currency = 'USDC', chain = 'solana', description = '', customFieldsJson = null) => {
    const chainValidation = validateAndNormalizeChain(chain);
    if (chainValidation.success === false) {
      return chainValidation;
    }

    const fullDescription = description || `Fundraising: ${title} - Goal: ${goalAmount} ${currency}`;

    // Default custom fields for fundraising if none provided
    const defaultFields = '[{"fieldName":"email","fieldType":"email","required":false},{"fieldName":"name","fieldType":"text","required":false}]';
    const fieldsToUse = customFieldsJson || defaultFields;

    const result = await commands['create-link'](goalAmount, currency, chainValidation.chain, fullDescription, fieldsToUse, 'true');

    if (result.success !== false) {
      return {
        ...result,
        type: 'crowdfunding',
        title,
        goalAmount,
        message: `Fundraiser created! Goal: ${goalAmount} ${currency}. Collects optional contributor info. Share this link to accept contributions.`
      };
    }

    return result;
  },

  // Get analytics/dashboard for a payment link (sales or crowdfunding)
  'get-analytics': async (linkCode) => {
    // Get link details
    const linkResult = await commands['check-payment'](linkCode);

    if (linkResult.success === false) {
      return linkResult;
    }

    // Get all payments
    const paymentsResult = await commands['list-payments'](linkCode, 1000);

    if (paymentsResult.success === false) {
      return paymentsResult;
    }

    const payments = paymentsResult.payments || [];

    // Calculate analytics
    const totalAmount = payments.reduce((sum, p) => sum + (p.amount || 0), 0);
    const confirmedPayments = payments.filter(p => p.status === 'confirmed' || p.isConfirmed);
    const totalConfirmed = confirmedPayments.reduce((sum, p) => sum + (p.amount || 0), 0);

    // Extract unique payers (contributors/customers)
    const uniquePayers = [...new Set(payments.map(p => p.fromAddress))];

    // Get recent payments (last 5)
    const recentPayments = payments.slice(0, 5).map(p => ({
      amount: p.amount,
      token: p.token,
      from: p.fromAddress?.substring(0, 8) + '...',
      status: p.status,
      date: p.createdAt
    }));

    return {
      success: true,
      linkCode,
      description: linkResult.description,
      analytics: {
        totalPayments: payments.length,
        confirmedPayments: confirmedPayments.length,
        totalAmount,
        totalConfirmed,
        currency: linkResult.currency || 'USDC',
        uniqueContributors: uniquePayers.length,
        averageAmount: payments.length > 0 ? (totalAmount / payments.length).toFixed(2) : 0,
        status: linkResult.status
      },
      recentPayments
    };
  },

  // Get list of contributors/customers with their details
  'list-contributors': async (linkCode, limit = 50) => {
    const paymentsResult = await commands['list-payments'](linkCode, limit);

    if (paymentsResult.success === false) {
      return paymentsResult;
    }

    const payments = paymentsResult.payments || [];

    // Group by payer address
    const contributors = {};
    payments.forEach(p => {
      const address = p.fromAddress;
      if (!contributors[address]) {
        contributors[address] = {
          address,
          shortAddress: address?.substring(0, 8) + '...' + address?.substring(address.length - 6),
          totalContributed: 0,
          contributionCount: 0,
          firstContribution: p.createdAt,
          lastContribution: p.createdAt,
          contributions: []
        };
      }

      contributors[address].totalContributed += p.amount || 0;
      contributors[address].contributionCount += 1;
      contributors[address].contributions.push({
        amount: p.amount,
        token: p.token,
        txSignature: p.txSignature,
        date: p.createdAt
      });

      // Update last contribution date
      if (new Date(p.createdAt) > new Date(contributors[address].lastContribution)) {
        contributors[address].lastContribution = p.createdAt;
      }
    });

    // Convert to array and sort by total contributed
    const contributorsList = Object.values(contributors)
      .sort((a, b) => b.totalContributed - a.totalContributed);

    return {
      success: true,
      linkCode,
      totalContributors: contributorsList.length,
      totalPayments: payments.length,
      contributors: contributorsList
    };
  },

  // Check crowdfunding progress
  'check-progress': async (linkCode, goalAmount) => {
    const analytics = await commands['get-analytics'](linkCode);

    if (analytics.success === false) {
      return analytics;
    }

    const raised = analytics.analytics.totalConfirmed;
    const goal = parseFloat(goalAmount);
    const progress = goal > 0 ? ((raised / goal) * 100).toFixed(1) : 0;
    const remaining = Math.max(0, goal - raised);

    return {
      success: true,
      linkCode,
      fundraising: {
        goalAmount: goal,
        raisedAmount: raised,
        remainingAmount: remaining,
        progressPercent: progress,
        contributors: analytics.analytics.uniqueContributors,
        averageContribution: analytics.analytics.averageAmount,
        currency: analytics.analytics.currency
      },
      recentContributions: analytics.recentPayments
    };
  },

  // Generate dashboard link for a payment link
  'generate-dashboard': async (linkCode) => {
    const result = await makeRequest(`/payment-links/${linkCode}/dashboard`, {
      method: 'POST'
    });

    if (result.success) {
      const data = result.data;
      return {
        success: true,
        dashboardUrl: data.dashboardUrl,
        linkCode: data.linkCode,
        description: data.description,
        credentials: {
          username: data.identifier,
          password: data.temporaryPassword,
          expiresAt: data.expiresAt
        },
        message: data.message,
        instructions: [
          `1. Open dashboard: ${data.dashboardUrl}`,
          `2. Login with username: ${data.identifier}`,
          `3. Use password: ${data.temporaryPassword}`,
          `4. Password expires in 2 hours`,
          `5. View analytics for: ${data.description}`
        ]
      };
    }

    return result;
  },

  // Help command
  'help': async () => {
    return {
      usage: 'obverse-cli <command> [args...]',
      commands: {
        // Core Commands
        'create-link <amount> [currency] [chain] [description] [customFieldsJson] [isReusable]': 'Create a payment link with optional custom fields',
        'check-payment <paymentId>': 'Check payment link status',
        'list-payments <linkCode> [limit]': 'List all payments for a payment link',
        'balance <userId> [chain]': 'Get wallet balance',
        'create-invoice <recipient> <amount> [currency] [chain] [dueDate]': 'Create an invoice',
        'submit-payment <linkCode> <txSignature> <chain> <amount> <token> <from> <to> [email]': 'Submit a payment',
        'get-receipt <paymentId>': 'Get payment receipt by payment ID',
        'generate-qr <address> <amount> [currency] [chain]': 'Generate QR code for payment',

        // Convenience Commands (Merchant Sales)
        'create-product-link <title> <price> [currency] [chain] [description] [customFieldsJson]': 'Create payment link for selling products (auto-collects email & name)',

        // Convenience Commands (Crowdfunding)
        'create-fundraiser <title> <goalAmount> [currency] [chain] [description] [customFieldsJson]': 'Create crowdfunding campaign (auto-collects optional email & name)',
        'check-progress <linkCode> <goalAmount>': 'Check fundraising progress toward goal',

        // Analytics & Reporting
        'get-analytics <linkCode>': 'Get sales/fundraising analytics',
        'list-contributors <linkCode> [limit]': 'List all contributors/customers',
        'generate-dashboard <linkCode>': 'Generate dashboard link with login credentials',

        'help': 'Show this help message'
      },
      examples: {
        'Generic payment link (Solana)': 'obverse-cli create-link 50 USDC solana "Payment for services"',
        'Payment link with custom fields (Monad)': 'obverse-cli create-link 100 USDC monad "Consultation" \'[{"fieldName":"email","fieldType":"email","required":true},{"fieldName":"phone","fieldType":"tel","required":false}]\' true',
        'Product sales (Solana)': 'obverse-cli create-product-link "Running Shoes" 120 USDC solana "Premium shoes"',
        'Crowdfunding (Monad)': 'obverse-cli create-fundraiser "AI Development Fund" 5000 USDC monad',
        'Generate dashboard for link': 'obverse-cli generate-dashboard x7k9m2',
        'Check fundraising progress': 'obverse-cli check-progress fund-xyz 5000',
        'Get analytics': 'obverse-cli get-analytics x7k9m2',
        'List contributors': 'obverse-cli list-contributors fund-xyz 50',
        'Check payment': 'obverse-cli check-payment pay_abc123',
        'List payments': 'obverse-cli list-payments x7k9m2 10',
        'Check balance': 'obverse-cli balance 123456789 solana',
        'Create invoice': 'obverse-cli create-invoice john@example.com 100 USDC monad',
        'Get receipt': 'obverse-cli get-receipt 507f1f77bcf86cd799439013',
        'Generate QR': 'obverse-cli generate-qr 0x742d35Cc... 50 USDC solana'
      },
      useCases: {
        'Product Sales with Data Collection': 'Use create-product-link to sell products AND collect customer data (email, name, etc.). Perfect for building customer lists!',
        'Crowdfunding with Contributor Data': 'Use create-fundraiser for campaigns. Optionally collect contributor info. Track progress with check-progress.',
        'Custom Data Collection': 'Use create-link with customFields JSON to collect ANY data you need (phone, address, company, etc.).',
        'Dashboard Analytics': 'Use generate-dashboard to get login credentials for viewing payment analytics, stats, and contributor details.',
        'Simple Payments': 'Use create-link for one-time payments, tips, or donations.',
        'Invoicing': 'Use create-invoice for formal billing with recipient details.'
      },
      environment: {
        'OBVERSE_API_KEY': 'Your Obverse API key (required)',
        'OBVERSE_API_URL': 'Base URL for Obverse API (default: https://obverse.onrender.com)',
        'Supported chains': SUPPORTED_CHAINS.join(', ')
      },
      documentation: 'https://obverse.onrender.com/api-docs'
    };
  }
};

/**
 * Main execution
 */
async function main() {
  const [,, command, ...args] = process.argv;

  if (!command || command === 'help' || command === '--help' || command === '-h') {
    const help = await commands.help();
    console.log(JSON.stringify(help, null, 2));
    process.exit(0);
  }

  if (!commands[command]) {
    console.error(JSON.stringify({
      error: `Unknown command: ${command}`,
      availableCommands: Object.keys(commands),
      help: 'Run "obverse-cli help" for usage information'
    }, null, 2));
    process.exit(1);
  }

  try {
    const result = await commands[command](...args);
    console.log(JSON.stringify(result, null, 2));

    // Exit with error code if the command failed
    if (result.success === false) {
      process.exit(1);
    }
  } catch (error) {
    console.error(JSON.stringify({
      error: 'Command execution failed',
      message: error.message,
      stack: error.stack
    }, null, 2));
    process.exit(1);
  }
}

// Run if executed directly
if (require.main === module) {
  main().catch(error => {
    console.error(JSON.stringify({
      error: 'Fatal error',
      message: error.message,
      stack: error.stack
    }, null, 2));
    process.exit(1);
  });
}

module.exports = { commands, makeRequest };
```

### openclaw.example.json

```json
{
  "skills": {
    "entries": {
      "obverse-payments": {
        "enabled": true,
        "env": {
          "OBVERSE_API_KEY": "obv_sk_your_api_key_here",
          "OBVERSE_API_URL": "https://obverse.onrender.com"
        }
      }
    }
  },

  "_comment_1": "Optional: Configure for specific agents",
  "agents": {
    "sales-agent": {
      "skills": {
        "entries": {
          "obverse-payments": {
            "enabled": true,
            "env": {
              "OBVERSE_API_KEY": "obv_sk_sales_key_here"
            }
          }
        }
      }
    }
  },

  "_comment_2": "Optional: Sandbox configuration for testing",
  "sandbox": {
    "docker": {
      "env": {
        "OBVERSE_API_KEY": "obv_sk_test_key_here",
        "OBVERSE_API_URL": "https://obverse-staging.onrender.com"
      }
    }
  }
}
```

### package.json

```json
{
  "name": "obverse-payments",
  "version": "1.0.0",
  "description": "Complete stablecoin payment solution for AI agents - invoice clients (1:1), sell products with customer data collection (1:many), crowdfund from community, collect USDC/USDT on Solana/Monad, track all payments with comprehensive dashboards",
  "homepage": "https://obverse.cc",
  "repository": {
    "type": "git",
    "url": "https://github.com/obverse/openclaw-skill"
  },
  "author": "Obverse Team",
  "license": "MIT",
  "keywords": [
    "openclaw",
    "openclaw-skill",
    "payments",
    "cryptocurrency",
    "usdc",
    "usdt",
    "monad",
    "solana",
    "web3"
  ],
  "openclaw": {
    "skillType": "api",
    "requires": {
      "bins": ["curl", "jq"],
      "env": ["OBVERSE_API_KEY"]
    },
    "primaryEnv": "OBVERSE_API_KEY",
    "platforms": ["telegram", "whatsapp", "discord", "signal"],
    "chains": ["solana", "monad"],
    "categories": ["payments", "finance", "blockchain"]
  },
  "scripts": {
    "test": "bash test/test-skill.sh"
  }
}
```

### scripts/obverse-client.sh

```shell
#!/usr/bin/env bash
# Obverse API client helper for OpenClaw agents
# Requires: OBVERSE_API_URL and OBVERSE_API_KEY environment variables

set -euo pipefail

if [ -z "${OBVERSE_API_URL:-}" ]; then
  echo "Error: OBVERSE_API_URL is not set" >&2
  exit 1
fi

if [ -z "${OBVERSE_API_KEY:-}" ]; then
  echo "Error: OBVERSE_API_KEY is not set" >&2
  exit 1
fi

AUTH_HEADER="X-API-Key: $OBVERSE_API_KEY"

usage() {
  cat <<EOF
Usage: obverse-client.sh <command> [args]

Commands:
  get-link <linkCode>            Get payment link details
  list-payments <linkCode>       List payments for a link
  submit-payment <json-file>     Submit a payment (reads JSON from file or stdin)
  balance <userId> [chain]       Check wallet balance (chain defaults to solana)
  swagger                        Print Swagger docs URL

Examples:
  obverse-client.sh get-link x7k9m2
  obverse-client.sh list-payments x7k9m2
  obverse-client.sh balance 123456789 solana
  echo '{"linkCode":"x7k9m2",...}' | obverse-client.sh submit-payment -
EOF
  exit 1
}

[ $# -lt 1 ] && usage

case "$1" in
  get-link)
    [ $# -lt 2 ] && { echo "Error: linkCode required" >&2; exit 1; }
    curl -sf -H "$AUTH_HEADER" -H "Accept: application/json" \
      "$OBVERSE_API_URL/payment-links/$2"
    ;;

  list-payments)
    [ $# -lt 2 ] && { echo "Error: linkCode required" >&2; exit 1; }
    curl -sf -H "$AUTH_HEADER" \
      "$OBVERSE_API_URL/payments/link/$2"
    ;;

  submit-payment)
    [ $# -lt 2 ] && { echo "Error: JSON file path or - for stdin required" >&2; exit 1; }
    if [ "$2" = "-" ]; then
      curl -sf -X POST -H "$AUTH_HEADER" -H "Content-Type: application/json" \
        -d @- "$OBVERSE_API_URL/payments"
    else
      curl -sf -X POST -H "$AUTH_HEADER" -H "Content-Type: application/json" \
        -d @"$2" "$OBVERSE_API_URL/payments"
    fi
    ;;

  balance)
    [ $# -lt 2 ] && { echo "Error: userId required" >&2; exit 1; }
    CHAIN="${3:-solana}"
    curl -sf -H "$AUTH_HEADER" \
      "$OBVERSE_API_URL/wallet/$2/balance?chain=$CHAIN"
    ;;

  swagger)
    echo "$OBVERSE_API_URL/api-docs"
    ;;

  *)
    echo "Unknown command: $1" >&2
    usage
    ;;
esac
```

