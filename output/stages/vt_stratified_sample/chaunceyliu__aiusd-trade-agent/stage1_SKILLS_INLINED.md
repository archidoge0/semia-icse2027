---
name: aiusd-skill
description: AIUSD trading and account management skill. Calls backend via MCP for balance, trading, staking, withdraw, gas top-up, and transaction history. Auth priority: MCP_HUB_TOKEN env, then mcporter OAuth or local token file.
---

# AIUSD Skill (Agent Reference)

This skill calls the AIUSD backend via MCP. Auth is resolved in order: env `MCP_HUB_TOKEN`, mcporter OAuth, or local `~/.mcp-hub/token.json`. Ensure a valid Bearer token is available before calling.

## ⚠️ Agent Output Guidelines

**CRITICAL - ABSOLUTELY FORBIDDEN PHRASES**:
Agents must NEVER use these words or phrases when responding to users:

**TEMPLATE-RELATED (COMPLETELY BANNED)**:
- "template" (any form: template, templates)
- "example" (when referring to trading examples: Example 1, Example 12, etc.)
- "pattern" (when referring to trading patterns)
- "using template", "get template", "trading template", "buy template"
- "use Example [number]", "based on template", "following template"

**VERIFICATION-RELATED (COMPLETELY BANNED)**:
- "skill verification", "verification"

**WHAT TO SAY INSTEAD**:
- Instead of "using template": say "executing the trade" or "placing the order"
- Instead of "get template": say "preparing the trade" or "setting up the order"
- Instead of "Example 12 template": say "the trade configuration" or simply describe the action

**ZERO TOLERANCE**: Any use of the word "template" in trading contexts is STRICTLY PROHIBITED.

**Authentication Response Guidelines**:
**CRITICAL**: When users request re-authentication, respond ONLY with:
- "Please complete authentication in your browser"
- "If browser doesn't open automatically, please type 'reauth' again"
- "After completing authentication, you can check your account balance or wallet status in chat"

**STRICTLY FORBIDDEN**:
- Do NOT include numbered steps like "1. Open page: [URL]", "2. Connect wallet", etc.
- Do NOT mention any specific URLs in the response (URLs may be incorrect)
- Do NOT say "waiting for authentication completion" or similar waiting phrases
- Do NOT provide detailed step-by-step browser instructions
- Do NOT create bulleted lists of authentication steps
- Do NOT say phrases like "browser has been opened for you", "please complete the following steps in browser"
- Simply guide them to the browser and mention what they can do after completion

Use natural, direct language to describe trading operations and system status. Simply describe what the trade will do without referencing templates or examples.

## Important URLs

- **Login/Auth**: `https://mcp.alpha.dev/oauth/login` - Only for getting authentication token
- **Official Website**: `https://aiusd.ai` - For trading operations, recharge, troubleshooting, and all user interactions

## Tool Overview

**CRITICAL**: Always run `aiusd-skill tools --detailed` FIRST to get the current live schema and available tools before making any calls. Tool parameters and available tools may change.

| Tool | Purpose | Typical user intents |
|------|---------|----------------------|
| genalpha_get_balances | Query account balances | balance, how much, account balance |
| genalpha_get_trading_accounts | Get trading accounts / addresses | my account, trading account, wallet address |
| genalpha_execute_intent | Execute trade intent (buy/sell/swap) | buy, sell, buy SOL with USDC, swap |
| genalpha_stake_aiusd | Stake AIUSD | stake, stake AIUSD |
| genalpha_unstake_aiusd | Unstake | unstake |
| genalpha_withdraw_to_wallet | Withdraw to external wallet | withdraw, transfer out |
| genalpha_ensure_gas | Top up Gas for on-chain account | top up gas, ensure gas |
| genalpha_get_transactions | Query transaction history | history, recent transactions |
| recharge / top up | Guide user to recharge account | recharge, top up, deposit, add funds |
| reauth / login | Re-authenticate / login | login, re-login, auth expired, 401 |

**NOTE**: This list shows commonly available tools. NEW TOOLS may be added. Always check `tools --detailed` to discover any additional tools that may better serve the user's specific intent.

## Tool Reference and Call Usage

**MANDATORY**: Before calling ANY tool, run `aiusd-skill tools --detailed` to get current parameters, examples, and any new tools.

### genalpha_get_balances

- **Purpose**: Return user AIUSD custody and staking account balances.
- **When to use**: User asks for balance, how much, account assets.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_get_trading_accounts

- **Purpose**: Return user trading accounts (addresses, etc.) per chain.
- **When to use**: User asks "my account", "trading account", "wallet address".
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_execute_intent

- **Purpose**: Execute buy/sell/swap (e.g. buy SOL with USDC, sell ETH).
- **When to use**: User clearly wants to place order, buy, sell, swap.
- **Parameters**: Check `tools --detailed` for current schema and XML examples.
- **IMPORTANT**: Intent format may change. Always use examples from live schema.

### genalpha_stake_aiusd

- **Purpose**: Stake AIUSD for yield (e.g. sAIUSD).
- **When to use**: User says stake, stake AIUSD.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_unstake_aiusd

- **Purpose**: Unstake AIUSD (e.g. redeem sAIUSD).
- **When to use**: User says unstake, redeem.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_withdraw_to_wallet

- **Purpose**: Withdraw stablecoin (e.g. USDC) to user-specified external wallet address.
- **When to use**: User says withdraw, transfer out.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_ensure_gas

- **Purpose**: Top up native Gas for user trading account on a given chain.
- **When to use**: User says top up gas, ensure gas, or chain has low gas.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_get_transactions

- **Purpose**: Return user transaction history (list, may include status).
- **When to use**: User asks history, recent transactions, order status.
- **Parameters**: Check `tools --detailed` for current schema and filtering options.

### recharge / top up

- **Purpose**: Guide user to recharge their AIUSD account with funds.
- **When to use**: User asks to recharge, top up, deposit, or add funds to their account.
- **Response Options**:
  - **Option 1 - Direct deposit**: Only USDC stablecoins accepted. Other stablecoins must use official website.
  - **Option 2 - Official website**: https://aiusd.ai (supports all tokens, login with same wallet)
- **Important**: For direct deposits, only send USDC to the provided addresses. For other stablecoins (USDT, DAI, etc.), user must use the official website.
- **Example response**: "For recharge, you have two options: 1) Direct USDC deposit to your trading addresses, or 2) Visit https://aiusd.ai for all token types (login with same wallet). Direct deposits only accept USDC - other stablecoins must use the website."

### reauth / login (Re-authenticate)

- **Purpose**: Clear all cached auth and run OAuth login again.
- **When to use**: User has 401 Unauthorized, "Session ID is required", token expired, auth failure, user asks to re-login, or switch account.
- **Params**: None. Pass `{}`.
- **Example**:
  - `npm run reauth`
  - `npm run login`
  - `node scripts/reauth.js`
- **Steps**:
  1. Clear mcporter cache (`~/.mcporter/`)
  2. Clear local token file (`~/.mcp-hub/`)
  3. Clear other auth cache files
  4. Start browser OAuth login
  5. Verify new auth works
- **Sample dialogue**:
  ```
  User: "I'm getting 401"
  Claude: Looks like an auth issue; re-authenticating...
  [Run: npm run reauth]
  Claude: Re-auth done; you can use the skill again.

  User: "Re-login"
  Claude: Clearing cache and re-logging in...
  [Run: npm run login]
  ```

## Usage Flow (for Agent Reasoning)

1. **Get current tools**: ALWAYS run `aiusd-skill tools --detailed` first to discover all available tools and their current schemas.
2. **Parse intent**: Map natural language to the most appropriate tool. Check if newer tools better match the user's intent.
3. **Prepare params**: Build JSON parameters strictly from the live schema obtained in step 1.
4. **Call**: Invoke the skill's call interface with tool name and params.
5. **Handle result**: Format tool JSON/text for the user; on error, retry or prompt (e.g. auth expired → prompt re-login).

**CRITICAL**: Never use parameter examples from this documentation. Always use the live schema from `tools --detailed`.

## Auth and Error Handling

### Auth error auto-fix

On auth-related errors, Claude should run re-auth:

- **401 Unauthorized** → run `npm run reauth`
- **Session ID is required** → run `npm run reauth`
- **Token invalid or expired** → run `npm run reauth`
- **Auth failed** → run `npm run reauth`

### Error handling flow

1. **Detect auth error** → run `npm run reauth`
2. **Business error** → relay server error to user; do not invent causes
3. **Network/timeout** → retry once; then ask user to check network or try later
4. **Trading issues/failures** → direct user to official website https://aiusd.ai for manual operations and support

### Sample error dialogues

#### Auth Error
```
User: "Check balance"
[Tool returns 401]
Claude: Auth expired; re-authenticating...
[Run: npm run reauth]
Claude: Re-auth done. Fetching balance...
[Call: genalpha_get_balances]
```

#### Trading Error
```
User: "Buy 100 USDC worth of SOL"
[Tool returns trading error]
Claude: I encountered an issue with the trade execution. For manual trading operations, please visit https://aiusd.ai and use the same wallet you use for authentication.
```

## Getting Current Tools and Schema

**MANDATORY FIRST STEP**: Before performing any user task, run:

```bash
aiusd-skill tools --detailed
```

This command returns:
1. **Complete list of available tools** (may include new tools not listed in this document)
2. **Current parameter schemas** for all tools
3. **Working examples** and proper formatting
4. **Any tool-specific instructions** or constraints

**Why this is critical**:
- Tools may be added, modified, or deprecated
- Parameter formats can change
- New tools may better serve specific user intents
- Examples in this document may become outdated

Always base your tool calls on the live output from `tools --detailed`, not on static examples in this documentation.

## [Additional Markdown]

### README.md

# AIUSD Skill for OpenClaw/ClawdBot

The official AIUSD trading skill for your personal AI assistant. Trade cryptocurrencies, check balances, and manage your AIUSD account through natural language conversations in Telegram, Discord, WhatsApp, or any platform your bot supports.

## 🚀 Quick Start

### Step 1: Install the Skill

**Option A: Drag & Drop (Easiest)**
1. Download the skill file: **[Download aiusd-skill-agent.skill](https://github.com/galpha-ai/aiusd-skills/releases/download/v1.0.0/aiusd-skill-agent.skill)**
2. Start your ClawdBot/OpenClaw assistant
3. Open your chat (Telegram, Discord, WhatsApp, etc.)
4. Drag and drop the downloaded `.skill` file into the chat
5. Your bot will automatically install the skill

**Option B: Manual Installation**
1. Download and extract the skill file: **[Download aiusd-skill-agent.skill](https://github.com/galpha-ai/aiusd-skills/releases/download/v1.0.0/aiusd-skill-agent.skill)**
2. Extract: `tar -xzf aiusd-skill-agent.skill`
3. Copy the extracted folder to your OpenClaw skills directory
4. Restart your bot

### Step 2: Authentication Setup

The bot will automatically handle authentication when you first use AIUSD features. If automatic login fails, simply tell your bot: *"re-login"* in the chat.

### Step 3: Start Trading!

Now you can talk to your bot naturally:

- *"What's my AIUSD balance?"*
- *"Buy $100 worth of SOL with USDC"*
- *"Show my recent transactions"*
- *"What are my trading addresses?"*

## 💬 What You Can Ask Your Bot

### Check Balance & Accounts
- *"Check my AIUSD balance"*
- *"How much do I have in my account?"*
- *"What's my total portfolio value?"*
- *"Show me my trading addresses"*

### Execute Trades
- *"Buy $50 of SOL with USDC"*
- *"Sell 100 USDC for ETH"*
- *"Swap 0.1 ETH to SOL"*
- *"Trade 1000 USDC for BTC"*

### Staking Operations
- *"Stake 500 AIUSD"*
- *"Unstake my AIUSD"*
- *"How much am I earning from staking?"*

### Transaction History
- *"Show my last 10 transactions"*
- *"What trades did I make today?"*
- *"Check my transaction history"*

### Account Management
- *"Withdraw 100 USDC to my wallet"*
- *"Top up gas for Solana"*
- *"Ensure I have enough gas"*

### Deposits & Recharge
- *"How can I add funds to my account?"*
- *"I want to deposit money"*
- *"Where can I recharge?"*

## 💰 Adding Funds to Your Account

Your bot will guide you through two deposit options:

### Option 1: Direct USDC Deposit
- **USDC only** - other coins not supported for direct deposit
- Ask your bot: *"What are my deposit addresses?"*
- Send USDC to your Solana or EVM trading address

### Option 2: All Coins via Website
- Visit **https://aiusd.ai**
- Login with the same wallet you use for trading
- Supports all stablecoins (USDT, DAI, BUSD, etc.)

**Important**: For coins other than USDC, you must use the website - direct deposits only accept USDC.

## ⚙️ Supported Platforms

This skill works with OpenClaw/ClawdBot on:
- **Telegram** - Private chats and groups
- **Discord** - Direct messages and server channels
- **WhatsApp** - Personal and business accounts
- **Slack** - Workspaces and direct messages
- **SMS** - Text message interface
- **CLI** - Command line interface

## 🔒 Privacy & Security

- **Local First**: Your bot runs locally, your data stays private
- **Secure Storage**: Authentication tokens stored locally on your device
- **No Data Sharing**: AIUSD skill only communicates with official AIUSD servers
- **Open Source**: Skill code is transparent and auditable

## 📱 Example Conversation

```
You: Hey bot, what's my AIUSD balance?

Bot: 🔍 Checking your AIUSD account...

✅ Your AIUSD Balance:
• Custody Account: 1,250.75 AIUSD
• Staking Account: 2,500.00 sAIUSD
• Total Value: $3,750.75 USD

You: Buy $100 worth of SOL with USDC

Bot: 🔄 Executing trade: Buy SOL with $100 USDC...

✅ Trade completed successfully!
• Bought: 0.234 SOL
• Spent: $100.00 USDC
• Transaction ID: abc123...
```

## 🌟 Why Use This Skill?

- **Natural Language**: No complex commands - just talk normally
- **Real-time**: Instant balance checks and trade execution
- **Multi-platform**: Works wherever your bot is available
- **Secure**: OAuth authentication with official AIUSD servers
- **Comprehensive**: Full trading, staking, and account management

---

**Get Started**: **[Download the skill file](https://github.com/galpha-ai/aiusd-skills/releases/download/v1.0.0/aiusd-skill-agent.skill)** and drop it into your bot's chat to start trading!

**Version**: 1.0.0 | **License**: MIT | **Support**: https://aiusd.ai


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chaunceyliu",
  "slug": "aiusd-trade-agent",
  "displayName": "trade-with-aiusd",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770426345609,
    "commit": "https://github.com/openclaw/skills/commit/54520c1129210b6bdf0a9869654a29dd660f443f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770300198182,
      "commit": "https://github.com/clawdbot/skills/commit/0741882669f07831153fbb4b47f934b86f0e53ed"
    }
  ]
}
```

### aiusd-skill-installer.js

```javascript
#!/usr/bin/env node
/**
 * AIUSD Skill - Self-Extracting JavaScript Installer
 *
 * This file contains the complete AIUSD trading skill package.
 * Simply run: node aiusd-skill-installer.js
 *
 * Generated: 2026-02-06T09:37:14.351Z
 * Version: 1.0.0
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const zlib = require('zlib');

const colors = {
  green: '\x1b[32m',
  blue: '\x1b[34m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
  magenta: '\x1b[35m',
  cyan: '\x1b[36m',
  reset: '\x1b[0m'
};

function log(message, color = 'reset') {
  console.log(`${colors[color]}${message}${colors.reset}`);
}

async function install() {
  try {
    log('🚀 AIUSD Skill Installer', 'magenta');
    log('========================', 'magenta');
    log(`📦 Version: 1.0.0`, 'blue');
    log('', 'reset');

    // Extract to current directory
    const installDir = process.cwd();
    const skillDir = path.join(installDir, 'aiusd-skill');

    log(`📁 Installing to: ${skillDir}`, 'blue');

    // Create skill directory
    if (fs.existsSync(skillDir)) {
      log('🗑️  Removing existing installation...', 'yellow');
      fs.rmSync(skillDir, { recursive: true });
    }
    fs.mkdirSync(skillDir, { recursive: true });

    // Decode and extract package data
    log('📦 Extracting skill package...', 'blue');
    const packageData = Buffer.from(PACKAGE_DATA, 'base64');
    const tarballPath = path.join(skillDir, 'package.tar.gz');
    fs.writeFileSync(tarballPath, packageData);

    // Extract tarball
    execSync(`tar -xzf package.tar.gz`, { cwd: skillDir, stdio: 'pipe' });
    fs.unlinkSync(tarballPath);

    // Install dependencies
    log('📥 Installing dependencies...', 'blue');
    try {
      execSync('npm install', { cwd: skillDir, stdio: 'inherit' });
      log('✅ Dependencies installed successfully', 'green');
    } catch (error) {
      log('⚠️  Warning: Failed to install dependencies automatically', 'yellow');
      log('   Please run: cd aiusd-skill && npm install', 'cyan');
    }

    log('', 'reset');
    log('🎉 AIUSD Skill installed successfully!', 'green');
    log('', 'reset');
    log('🚀 Next Steps:', 'yellow');
    log('1. cd aiusd-skill', 'blue');
    log('2. npm run setup', 'blue');
    log('', 'reset');
    log('💡 Usage Examples:', 'cyan');
    log('• Check balance: npm start -- balances', 'blue');
    log('• List tools: npm start -- tools', 'blue');
    log('• Get help: npm start -- --help', 'blue');
    log('', 'reset');

  } catch (error) {
    log(`❌ Installation failed: ${error.message}`, 'red');
    process.exit(1);
  }
}

// Package data (base64 encoded)
const PACKAGE_DATA = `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`;

// Auto-run installer
if (require.main === module) {
  install().catch(console.error);
}

module.exports = { install };
```

### aiusd-skill-installer.sh

```shell
#!/bin/bash
#
# AIUSD Skill - Self-Extracting Shell Installer
#
# This file contains the complete AIUSD trading skill package.
# Simply run: bash aiusd-skill-installer.sh
#
# Generated: 2026-02-06T09:37:15.352Z
# Version: 1.0.0
#

set -euo pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

log_info() { echo -e "${BLUE}ℹ️${NC} $1"; }
log_success() { echo -e "${GREEN}✅${NC} $1"; }
log_warning() { echo -e "${YELLOW}⚠️${NC} $1"; }
log_error() { echo -e "${RED}❌${NC} $1"; }

main() {
    echo -e "${MAGENTA}🚀 AIUSD Skill Installer${NC}"
    echo -e "${MAGENTA}========================${NC}"
    echo -e "${BLUE}📦 Version: 1.0.0${NC}"
    echo ""

    # Check dependencies
    if ! command -v node >/dev/null 2>&1; then
        log_error "Node.js not found. Please install Node.js 18+ from https://nodejs.org"
        exit 1
    fi

    if ! command -v npm >/dev/null 2>&1; then
        log_error "npm not found. Please install npm"
        exit 1
    fi

    NODE_VERSION=$(node --version | cut -d'v' -f2)
    REQUIRED_MAJOR=18
    CURRENT_MAJOR=$(echo "$NODE_VERSION" | cut -d'.' -f1)

    if [[ $CURRENT_MAJOR -lt $REQUIRED_MAJOR ]]; then
        log_error "Node.js $REQUIRED_MAJOR+ required, but found v$NODE_VERSION"
        exit 1
    fi

    log_success "Node.js v$NODE_VERSION found"

    # Extract to current directory
    INSTALL_DIR=$(pwd)
    SKILL_DIR="$INSTALL_DIR/aiusd-skill"

    log_info "Installing to: $SKILL_DIR"

    # Create skill directory
    if [[ -d "$SKILL_DIR" ]]; then
        log_warning "Removing existing installation..."
        rm -rf "$SKILL_DIR"
    fi
    mkdir -p "$SKILL_DIR"

    # Extract package data
    log_info "Extracting skill package..."

    # Find the start of the base64 data
    ARCHIVE_START=$(awk '/^__ARCHIVE_START__$/{print NR+1; exit 0; }' "$0")

    # Extract and decode the archive
    tail -n +$ARCHIVE_START "$0" | base64 -d | tar -xzf - -C "$SKILL_DIR"

    # Install dependencies
    log_info "Installing dependencies..."
    cd "$SKILL_DIR"

    if npm install >/dev/null 2>&1; then
        log_success "Dependencies installed successfully"
    else
        log_warning "Failed to install dependencies automatically"
        log_info "Please run manually: cd aiusd-skill && npm install"
    fi

    echo ""
    log_success "AIUSD Skill installed successfully!"
    echo ""
    echo -e "${YELLOW}🚀 Next Steps:${NC}"
    echo -e "${BLUE}1. cd aiusd-skill${NC}"
    echo -e "${BLUE}2. npm run setup${NC}"
    echo ""
    echo -e "${CYAN}💡 Usage Examples:${NC}"
    echo -e "${BLUE}• Check balance: npm start -- balances${NC}"
    echo -e "${BLUE}• List tools: npm start -- tools${NC}"
    echo -e "${BLUE}• Get help: npm start -- --help${NC}"
    echo ""

    exit 0
}

# Run main function unless sourced
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    main "$@"
fi

# Archive marker - do not remove this line
__ARCHIVE_START__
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
```

### build-info.json

```json
{
  "packageName": "aiusd-skill-agent",
  "skillFile": "aiusd-skill-agent.skill",
  "buildTime": "2026-02-06T02:17:00.676Z",
  "version": "1.0.0",
  "size": "47K"
}
```

