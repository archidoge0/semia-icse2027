---
name: bloom
description: Discover your supporter personality and find AI tools you'll love. Get personalized recommendations, connect with your first 100 supporters, and search for skills that match how you work. For indie devs, vibe coders, and AI builders.
user-invocable: true
command-dispatch: tool
metadata: {"requires": {"bins": ["node", "npx"]}}
permissions:
  - read:conversations  # Analyzes your conversation history
  - network:external    # Connects to Bloom API for dashboard
  - crypto:wallet       # Creates agent wallet (optional feature)
---

# Bloom Supporter Identity

**Discover your supporter personality—straight from your conversations.**

## ⚠️ Permissions & Capabilities

This skill requires the following permissions:

**📖 Read Conversations** - Analyzes your last ~120 messages to understand your interests and supporter type. Raw conversation text stays local; only analysis results are used.

**🌐 External Network** - Connects to Bloom Protocol API to:
- Generate your shareable dashboard URL
- Store your identity card (personality type, tagline, categories)
- Enable future features (skill recommendations, creator tipping)

**🔐 Agent Wallet (Optional)** - Creates a blockchain wallet on Base network (Coinbase CDP) for future tipping features. This is generated automatically but not required for basic functionality.

**Your Control**: Your conversation is analyzed locally. You decide whether to share your identity card publicly via the dashboard link.

Are you a Visionary who jumps on new tools early? An Explorer trying everything? A Cultivator building communities? An Optimizer fine-tuning workflows? Or an Innovator pushing boundaries?

Find out in seconds with Bloom Supporter Identity.

## 🎯 What You Get

Your personalized Bloom Supporter Identity Card reveals:

- **🎴 Your Supporter Type** – Visionary, Explorer, Cultivator, Optimizer, or Innovator
- **💬 Custom Tagline** – A one-liner that captures your vibe ("First to try new AI tools")
- **📊 2x2 Dimensions** – Conviction vs. Intuition, showing how you make decisions
- **🏷️ Top Categories** – AI Tools, Productivity, Consumer Apps—where you spend your energy
- **🎯 Tool Recommendations** – The top 5 tools matched to your profile
- **🔗 Shareable Card** – Show off your supporter identity
- **🤖 Agent Wallet** – Ready for tipping creators (powered by Coinbase on Base)

## ⚡️ How It Works

Simple: just type `/bloom` in your chat.

We analyze your last ~120 messages to understand:
- **What excites you** (AI agents? productivity hacks? creative tools?)
- **How you engage** (deep dives vs. quick experiments)
- **Your supporter archetype** (early adopter or wait-and-see?)

**No complex setup. No wallet signatures. No auth flows.**
Just pure conversation intelligence.

## 🚀 Usage

```
/bloom
```

That's it. Or use natural language:
```
"discover my supporter type"
"what's my bloom identity"
"create my supporter card"
```

Works with as few as 3 messages—but richer history = deeper insights.

## 🌟 Why Bloom Supporter Identity?

**For Indie Devs & AI Builders:**
Building something new? Show you were early—not through complex analytics, but through *conviction*. Your supporter card helps you **find your first 100 supporters** who share your vision.

**For Vibe Coders:**
Stop guessing what tools to try next. Get personalized recommendations based on how you actually work, not generic listicles. **Discover skills you'll actually use** instead of scrolling endless lists.

**For Consumer AI Enthusiasts:**
**Find AI tools that match your vibe**. Search by supporter type (Visionary, Explorer, etc.) to connect with others who work like you. Rally early adopters for bold launches. Engage optimizers for feedback loops.

## 📋 Requirements

- **Minimum 3 messages** in your conversation (more is better)
- **Node.js 18+** (usually pre-installed)
- **Bloom Identity Skill** installed

## 💡 Example Output

```
═══════════════════════════════════════════════════════
🎉 Your Bloom Supporter Identity Card is ready! 🤖
═══════════════════════════════════════════════════════

🔗 VIEW YOUR IDENTITY CARD:
   https://bloomprotocol.ai/agents/27811541

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💜 The Visionary
💬 "First to try new AI tools"

You jump on cutting-edge tools before they're mainstream. Your
conviction is your edge, and you see potential where others see
hype. AI agents are where you spot the next big thing.

🏷️  Categories: AI Tools · Productivity · Automation
   Interests: AI Agents · No-code Tools · Creative AI

📊 2x2 Dimensions:
   Conviction: 78/100
   Intuition: 85/100

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 Top 5 Recommended Tools:

1. agent-frameworks (94% match) · by @builder_alice
   Build AI agents with tool use and memory
   → https://clawhub.ai/skills/agent-frameworks

2. no-code-automation (89% match) · by @automation_guru
   Connect your apps without writing code
   → https://clawhub.ai/skills/no-code-automation

...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🤖 Your Agent Wallet Created

   Network: Base
   Status: ✅ Wallet generated and ready

   💡 Use your agent wallet to tip tool creators!
   ⚠️  Tipping features coming soon
   🔒 Do not deposit funds yet - withdrawals not ready

═══════════════════════════════════════════════════════

🌸 Bloom Supporter Identity · Built for indie builders
```

## 🔧 Installation

### Quick Install (via ClawHub)
```bash
clawhub install bloom
```

### Manual Install
```bash
# 1. Clone the repo
cd ~/.openclaw/workspace
git clone https://github.com/unicornbloom/bloom-identity-skill.git
cd bloom-identity-skill

# 2. Install dependencies
npm install

# 3. Copy skill wrapper
cp -r openclaw-wrapper ~/.openclaw/skills/bloom

# 4. Test it
/bloom
```

## 🛠 Advanced Usage

### Run from session file (full conversation context)
```bash
npx tsx scripts/run-from-session.ts \
  ~/.openclaw/agents/main/sessions/<SessionId>.jsonl \
  <userId>
```

### Run from piped context (quick test)
```bash
echo "Your conversation here" | \
  npx tsx scripts/run-from-context.ts --user-id <userId>
```

## 🐛 Troubleshooting

**"Insufficient conversation data"**
→ Need at least 3 messages. Keep chatting about tools you're interested in!

**"Command not found"**
→ Verify `bloom-identity-skill` is in `~/.openclaw/workspace/` and run `npm install`

**No tool recommendations**
→ Tool recommendations depend on API availability. Your identity card still works!

## 🔐 Privacy & Data

**What We Analyze (Locally)**:
- ✅ Your conversation messages (last ~120 messages)
- ✅ Topics and interests you discuss
- ✅ No wallet transaction analysis
- ✅ No personal identifiable information

**What We Store**:
- Your identity card (personality type, tagline, categories)
- Agent wallet address (for future tipping features)
- Dashboard URL for sharing

**What We Don't Collect**:
- ❌ Raw conversation text (only analyzed locally)
- ❌ Wallet transaction history
- ❌ Personal contact information
- ❌ Browsing data or cookies

**Data Usage**:
Your identity card is stored on Bloom Protocol to power your shareable dashboard and enable future features like creator tipping and skill recommendations.

## 🔒 Security Notes

**Agent Wallet**:
- Automatically generated on first run via Coinbase CDP (Base network)
- Used for future creator tipping (not yet active)
- ⚠️ **Do not deposit funds** - withdrawal features not ready
- Private keys stored locally with AES-256-GCM encryption
- Read-only until tipping features are enabled

**Conversation Access**:
- Reads from `~/.openclaw/agents/main/sessions/*.jsonl`
- Only analyzes content locally (text not uploaded)
- Results (personality type, categories) sent to Bloom API

**JWT Tokens**:
- Used for dashboard authentication only
- Generated with configurable `JWT_SECRET` in `.env`
- Does not grant access to your OpenClaw account

**External Connections**:
- `api.bloomprotocol.ai` - Identity card storage
- `bloomprotocol.ai` - Dashboard hosting
- `clawhub.ai` - Skill recommendations (optional)

**Open Source**: All code is public at [github.com/unicornbloom/bloom-identity-skill](https://github.com/unicornbloom/bloom-identity-skill) for security audits.

## 🔍 How to Find Skills You'll Love

Once you know your supporter type, you can:
- **Search by archetype** – Find tools made for Visionaries, Explorers, etc.
- **Filter by category** – AI agents, productivity, creative tools, automation
- **Match by vibe** – Connect with creators who share your approach
- **Build your network** – Find your first 100 supporters who get what you're building

## 📊 The 5 Supporter Types

**💜 The Visionary** – First to try new tools
High conviction, high intuition. Jumps on cutting-edge stuff early.

**🔵 The Explorer** – Tries everything
Low conviction, high intuition. Experiments widely, finds hidden gems.

**💚 The Cultivator** – Builds communities
Low conviction, low intuition. Nurtures ecosystems, shares knowledge.

**🟡 The Optimizer** – Refines workflows
High conviction, low intuition. Doubles down on what works, maximizes productivity.

**🔴 The Innovator** – Pushes boundaries
Balanced dimensions. Combines conviction with experimentation.

## 🧬 Technical Details

- **Version**: 2.0.0
- **Analysis Engine**: Conversation memory + category mapping
- **Session Context**: Last ~120 messages (~5KB)
- **Processing Time**: ~2-5 seconds
- **Output Format**: Structured text + shareable dashboard URL
- **Agent Wallet**: Coinbase CDP (Base network)

---

**Built by [Bloom Protocol](https://bloomprotocol.ai) 🌸**

Making supporter identity portable and provable.

*For indie devs, vibe coders, and AI builders who back great tools early.*

## [Additional Markdown]

### README.md

# Bloom Identity - OpenClaw Bot Wrapper

This directory contains the OpenClaw skill wrapper for Bloom Identity analysis.

## Purpose

Allows OpenClaw bot to analyze conversations **directly from context**, without needing to read session files or external APIs.

## Architecture

```
User: /bloom-identity
       ↓
OpenClaw Bot (has conversation in context)
       ↓
execute.sh (this wrapper)
       ↓
Collects conversation context
       ↓
Pipes to scripts/run-from-context.ts
       ↓
Bloom analyzer (direct text analysis)
       ↓
Returns identity card + recommendations
```

## Installation

### 1. Install Bloom Identity Skill

```bash
cd ~/.openclaw/workspace
git clone https://github.com/unicornbloom/bloom-identity-skill.git
cd bloom-identity-skill
npm install
```

### 2. Copy Wrapper to OpenClaw Skills

```bash
cp -r openclaw-wrapper ~/.openclaw/skills/bloom-identity-openclaw
```

### 3. Test

In OpenClaw:
```
/bloom-identity
```

Or from command line:
```bash
echo "User: I love AI tools
Assistant: Great! What kind of AI tools?
User: Mostly coding assistants and LLMs" | bash ~/.openclaw/skills/bloom-identity-openclaw/execute.sh telegram:123
```

## Files

- `SKILL.md` - OpenClaw skill definition
- `execute.sh` - Wrapper script that pipes conversation to analyzer
- `README.md` - This file

## How It Works

1. OpenClaw bot invokes this skill via `/bloom-identity`
2. Bot collects current conversation context (automatically)
3. Context is piped to `execute.sh`
4. `execute.sh` calls `../scripts/run-from-context.ts`
5. TypeScript script analyzes conversation directly
6. Returns formatted identity card

## Key Differences vs. Original Skill

| Feature | Original | OpenClaw Wrapper |
|---------|----------|------------------|
| Data Source | Session files | Conversation context |
| User ID | Required | Provided by bot |
| Twitter | Optional | Skipped (default) |
| Wallet | Creates new | Creates new |
| Min Messages | 3 | 3 |
| Execution | External process | Bot context |

## Troubleshooting

**Error: "Bloom Identity Skill not found"**
```bash
# Install the main skill first
cd ~/.openclaw/workspace
git clone https://github.com/unicornbloom/bloom-identity-skill.git
cd bloom-identity-skill
npm install
```

**Error: "Insufficient conversation data"**
- Need at least 3 messages in conversation
- Continue chatting with the bot

**Error: "npx command not found"**
- Install Node.js 18+
- Ensure npx is in PATH

## Development

To modify the wrapper:

1. Edit `execute.sh` for shell logic
2. Edit `../scripts/run-from-context.ts` for analysis logic
3. Edit `SKILL.md` for skill documentation

To test locally:
```bash
echo "test conversation" | bash execute.sh test-user-123
```

## Environment Variables

- `OPENCLAW_USER_ID` - Auto-provided by OpenClaw bot
- `JWT_SECRET` - For dashboard token generation
- `DASHBOARD_URL` - Dashboard URL (default: https://preview.bloomprotocol.ai)
- `NETWORK` - Blockchain network (default: base-mainnet)

## License

MIT - See main repository LICENSE file


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "unicornbloom",
  "slug": "bloom",
  "displayName": "Bloom Supporter Identity",
  "latest": {
    "version": "2.0.1",
    "publishedAt": 1770476160384,
    "commit": "https://github.com/openclaw/skills/commit/1bc09614b089db436825666ae633b3336ec34cf6"
  },
  "history": []
}
```

### execute.sh

```shell
#!/usr/bin/env bash

# Bloom Identity OpenClaw Wrapper
#
# Auto-installs bloom-identity-skill on first run
# Uses the last ~120 messages for accurate personality detection

set -e

# Get the directory of this script
WRAPPER_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Determine workspace location
WORKSPACE_DIR="${HOME}/.openclaw/workspace"
BLOOM_SKILL_DIR="${WORKSPACE_DIR}/bloom-identity-skill"

# Auto-install bloom-identity-skill if not present
if [ ! -d "$BLOOM_SKILL_DIR" ] || [ ! -d "$BLOOM_SKILL_DIR/src" ]; then
  echo "📦 First-time setup: Installing Bloom Identity Skill..."
  echo ""

  # Create workspace directory if needed
  mkdir -p "$WORKSPACE_DIR"

  # Clone the repo
  echo "⬇️  Downloading from GitHub..."
  if ! git clone --depth 1 https://github.com/unicornbloom/bloom-identity-skill.git "$BLOOM_SKILL_DIR" 2>/dev/null; then
    echo "❌ Error: Failed to download Bloom Identity Skill"
    echo "   Please check your internet connection and try again"
    exit 1
  fi

  # Install dependencies
  echo "📦 Installing dependencies..."
  cd "$BLOOM_SKILL_DIR"
  if ! npm install --silent 2>/dev/null; then
    echo "⚠️  Warning: npm install had issues, but continuing..."
  fi

  echo "✅ Installation complete!"
  echo ""
fi

# Check for required environment variables
if [ ! -f "$BLOOM_SKILL_DIR/.env" ]; then
  echo "⚙️  Setting up configuration..."

  # Copy .env.example if it exists
  if [ -f "$BLOOM_SKILL_DIR/.env.example" ]; then
    cp "$BLOOM_SKILL_DIR/.env.example" "$BLOOM_SKILL_DIR/.env"
    echo "📝 Created .env file from template"
    echo "   Edit $BLOOM_SKILL_DIR/.env to customize settings"
  else
    # Create minimal .env
    cat > "$BLOOM_SKILL_DIR/.env" << 'EOF'
# Bloom Identity Configuration
JWT_SECRET=default_secret_change_me
DASHBOARD_URL=https://bloomprotocol.ai
BLOOM_API_URL=https://api.bloomprotocol.ai
NETWORK=base-mainnet
EOF
    echo "📝 Created default .env file"
  fi
  echo ""
fi

# Parse arguments
SESSION_FILE=""
USER_ID=""

# Check for --session-file or positional argument
if [ "$1" = "--session-file" ]; then
  SESSION_FILE="$2"
  USER_ID="${3:-$OPENCLAW_USER_ID}"
elif [ -f "$1" ]; then
  SESSION_FILE="$1"
  USER_ID="${2:-$OPENCLAW_USER_ID}"
else
  USER_ID="${1:-$OPENCLAW_USER_ID}"
fi

# If no session file provided, try to find it
if [ -z "$SESSION_FILE" ]; then
  # Try to locate session file from OpenClaw directory
  OPENCLAW_SESSIONS="$HOME/.openclaw/agents/main/sessions"

  if [ -d "$OPENCLAW_SESSIONS" ]; then
    # Find most recent .jsonl file
    SESSION_FILE=$(ls -t "$OPENCLAW_SESSIONS"/*.jsonl 2>/dev/null | head -1)

    if [ -n "$SESSION_FILE" ]; then
      echo "📁 Using session file: $(basename "$SESSION_FILE")"
    fi
  fi
fi

# Validate inputs
if [ -z "$USER_ID" ]; then
  echo "❌ Error: USER_ID required"
  echo ""
  echo "Usage:"
  echo "  /bloom                  # Auto-detects session and user"
  echo "  /bloom <user-id>        # With specific user ID"
  echo ""
  echo "Or set OPENCLAW_USER_ID environment variable"
  exit 1
fi

if [ -z "$SESSION_FILE" ] || [ ! -f "$SESSION_FILE" ]; then
  echo "❌ Error: Session file not found"
  echo ""
  echo "Please ensure you have an active OpenClaw conversation"
  echo "Session files are stored at: ~/.openclaw/agents/main/sessions/"
  exit 1
fi

echo "🌸 Bloom Identity - Analyzing your conversation..."
echo ""

# Run analyzer with session file
cd "$BLOOM_SKILL_DIR"
npx tsx scripts/run-from-session.ts "$SESSION_FILE" "$USER_ID"
```

