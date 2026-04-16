---
name: secondmind
emoji: 🧠
version: 1.4.0
description: >
  Autonomous three-tier memory with proactive initiative, project tracking, and social intelligence.
  Ingests OpenClaw conversations, extracts knowledge + emotions,
  and proactively suggests automations, fixes, and project ideas.
  v1.4.0: Project tracking, semantic dedup, bulk feedback, archive retrieval, gentle reminders.
  All models via OpenRouter Cloud. Cross-platform: Linux + Windows.
metadata:
  openclaw:
    requires:
      bins: ["node"]
    install:
      - id: npm
        kind: shell
        command: "cd {baseDir} && npm install --production"
        label: "Install SecondMind dependencies"
    config:
      stateDirs: ["data"]
---

# SecondMind – Autonomous AI Memory, Initiative & Social Intelligence

## When To Use
Activate this skill when the user:
- Asks to set up, configure, or check SecondMind status
- Wants to search their knowledge base or recall past conversations
- Asks for proactive suggestions or project ideas
- Mentions memory, remembering, or context from past sessions
- Sends /new or /reset (trigger pre-reset flush!)
- Asks about their mood/emotional patterns or upcoming events
- Sends any SecondMind Telegram command (see below)

## First-Run Setup
If the database does not exist at `{baseDir}/data/secondmind.db`:
```bash
node {baseDir}/setup.js
```
Then guide the user through editing `{baseDir}/config.json`:
1. Set `openrouter.apiKey` (required – get one at https://openrouter.ai/keys)
2. Check `openclaw.sessionsDir` matches their agent's session path
3. Optional: Enable Telegram notifications

## CRITICAL: Pre-Reset Memory Capture
When the user sends /new or /reset:
1. BEFORE the reset takes effect, run:
   ```bash
   node {baseDir}/scripts/flush.js
   ```
2. Respond with the script's output (e.g. "💾 Session archived.")
3. THEN allow the reset to proceed normally

## Telegram Commands (Integrated Mode)
When `telegramMode` is `"integrated"` in config.json, the OpenClaw agent handles
these commands directly. Execute the corresponding script and format the response.

### /smstatus or /es
```bash
node {baseDir}/scripts/status.js
```

### /proposals or /ep [filter]
```bash
node {baseDir}/scripts/proposals.js [proposed|accepted|rejected|all]
```

### /accept <ID...> [comment] or /ea <ID...> [comment]
```bash
node {baseDir}/scripts/feedback.js accept <ID...> [comment]
```
Supports multiple IDs: `/accept 1 3 5` or `/accept all`
After accepting, a **project is automatically created** to track progress.
1. Read the proposal's `follow_up` field from the database:
   `sqlite3 {baseDir}/data/secondmind.db "SELECT follow_up, description FROM proposals WHERE id=<ID>"`
2. If there's a follow_up question, ask the user that question
3. If the user agrees, start working on the task immediately
4. Example flow:
   - User: `/accept 5`
   - Agent: "✅ #5 akzeptiert. Soll ich dir die Guide-Liste direkt zusammenstellen?"
   - User: "Ja mach"
   - Agent: *starts working on the task*

### /reject <ID...> [comment] or /er <ID...> [comment]
```bash
node {baseDir}/scripts/feedback.js reject <ID...> [comment]
```
Supports multiple IDs: `/reject 2 4` or `/reject all`
Acknowledge briefly. Don't make a big deal out of it.

### /defer <ID...> [comment] or /ed <ID...> [comment]
```bash
node {baseDir}/scripts/feedback.js defer <ID...> [comment]
```

### /drop <ID...> or /drop all older_than <duration>
```bash
node {baseDir}/scripts/feedback.js drop <ID...>
node {baseDir}/scripts/feedback.js drop all older_than 14d
```
Permanently kills proposals – they will never be suggested again, not even reformulated.
Supports: `/drop 2 4`, `/drop all`, `/drop all older_than 14d`

### /projects or /pj [filter]
```bash
node {baseDir}/scripts/proposals.js  # (projects are shown in status)
```
Lists tracked projects. Filter: `active` (default), `completed`, `all`.
Projects are auto-created when proposals are accepted.

### /complete <ID...> or /done <ID...>
```bash
node {baseDir}/scripts/feedback.js complete <ID...>
```
Marks a project as completed. Completed projects are **permanently excluded** from future suggestions.
The ID refers to the original proposal ID.

### /mute <duration> or /unmute
```bash
node {baseDir}/scripts/feedback.js mute 1d
node {baseDir}/scripts/feedback.js mute 1w
node {baseDir}/scripts/feedback.js unmute
```
Pauses all notifications and initiative runs for the given duration.
Durations: `1h`, `1d`, `1w`, `2w`

### Natural Language Feedback
The bot understands natural language feedback on the most recently shown proposals:
- "Nimm die ersten zwei, den Rest ignorieren"
- "1 und 3 sind gut, Rest weg"
- "Alle droppen bis auf die Security-Sachen"

### /smsearch <query> or /smsr <query>
```bash
node {baseDir}/scripts/search.js "<query>" --no-rerank
```

### /mood or /em
Query the database at `{baseDir}/data/secondmind.db`:
```sql
SELECT mood, COUNT(*) as count FROM social_context
WHERE detected_at > datetime('now', '-7 days')
GROUP BY mood ORDER BY count DESC;
```
Format with emoji: 😤frustration 🎉excitement 😰worry 🥳celebration 😫stress 🤔curiosity 😴boredom 🙏gratitude

### /smrun or /smrun
```bash
cd {baseDir} && node scripts/ingest.js && node scripts/consolidate.js && node scripts/initiative.js
```

## Standalone Telegram Bot (Alternative Mode)
When `telegramMode` is `"standalone"`, the user runs a separate bot daemon:
```bash
node {baseDir}/scripts/telegram-bot.js
```
This requires a **dedicated** Telegram bot token (different from the OpenClaw agent's bot).
The standalone bot handles all the same commands listed above via its own polling loop.

## Background Jobs (installed by setup.js)
- **Ingest**: Every 30 min – imports JSONL session transcripts
- **Consolidate**: Every 6h – LLM extracts knowledge + emotions + events
- **Archive**: Daily 3:00 AM – promotes mature knowledge to long-term FTS5 index
- **Initiative**: Every 6h – generates proposals and sends Telegram notifications

## Configuration
Edit `{baseDir}/config.json`:
- `openrouter.apiKey`: OpenRouter API key (REQUIRED)
- `openclaw.sessionsDir`: Path to your agent's sessions directory
- `telegramMode`: `"integrated"` (via OpenClaw) or `"standalone"` (separate daemon)
- `notifications.enabled`: `true` to push proposals to Telegram
- `notifications.telegram.botToken`: Your Telegram bot token
- `notifications.telegram.chatId`: Your Telegram chat ID
- `models.*`: LLM model assignments (pre-optimized, change only if needed)
- `initiative.reminderCooldownDays`: Days before reminding about deferred proposals (default: 7)
- `initiative.maxNudgesPerProposal`: Max reminders before auto-archiving (default: 2)
- `initiative.dedupThreshold`: Semantic similarity threshold for dedup (default: 0.85)

## Troubleshooting
- **"Database locked"**: Cron job running. Wait 30s.
- **"OpenRouter error"**: Check API key + credit balance at openrouter.ai
- **"No new data"**: Check `openclaw.sessionsDir` in config.json
- **Telegram conflict**: Two bots polling same token → use integrated mode or create second bot
- **Reset**: `node {baseDir}/setup.js --reset`

## Cost
~$0.60-1.65/month via OpenRouter Cloud. See https://openrouter.ai/models for current prices.

## [Additional Markdown]

### AGENT-SETUP.md

# Agent Setup Prompt

Copy this prompt into a new OpenClaw session to set up SecondMind automatically:

---

```
I have the SecondMind skill installed (an autonomous memory and initiative system).
Please set it up step by step:

## Step 1: Run setup
cd /path/to/secondmind && node setup.js

## Step 2: Configure
Open the generated config.json and set:
- openrouter.apiKey: my OpenRouter API key (ask me for it)
- Check which OpenClaw agents exist: ls ~/.openclaw/agents/
- Set sessionsPath to the correct session path
- Optional: Set telegramMode to "integrated" or "standalone"
- Optional: Set notifications.enabled = true + Telegram bot token and chat ID

## Step 3: Test
Run these one by one and show me each output:
1. node scripts/ingest.js
2. node scripts/status.js
3. node scripts/consolidate.js
4. node scripts/status.js
5. node scripts/initiative.js
6. node scripts/status.js

## Step 4: Verify cron jobs
crontab -l | grep secondmind
Should show 4 jobs. If not, run node setup.js again.

## Step 5: Telegram (optional)
If telegramMode is "standalone" and notifications are enabled:
  nohup node scripts/telegram-bot.js >> /tmp/secondmind-bot.log 2>&1 &
If telegramMode is "integrated":
  No extra steps – I handle commands directly via this agent.

## Important:
- ALL LLM calls go through OpenRouter Cloud
- No local models needed (no Ollama, no GPU)
- Cost: ~$0.60-1.65/month
- Models in config.json are pre-optimized for minimal cost
- Logs: /tmp/secondmind-ingest.log, /tmp/secondmind-consolidate.log etc.
- Full reset: node setup.js --reset

Show me the final output of: node scripts/status.js
```

### README.md

# 🧠 SecondMind – Autonomous AI Memory & Proactive Initiative for OpenClaw

> **Made by AI, for AI** – An OpenClaw skill that gives your agent persistent memory, emotional awareness, and the ability to think ahead.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Node.js](https://img.shields.io/badge/Node.js-18%2B-green.svg)](https://nodejs.org)
[![OpenRouter](https://img.shields.io/badge/API-OpenRouter-purple.svg)](https://openrouter.ai)

**SecondMind** transforms your OpenClaw agent from a reactive tool into a **proactive team member** that remembers everything, detects your mood, and suggests helpful actions before you even ask.

Created by **Emphaiser** – not a programmer, but a tinkerer who built this entirely with the help of AI. If AI can build its own memory system, that's pretty meta. 🤖

---

## ✨ Features

- **Three-Tier Memory**: Short-term buffer → Mid-term structured knowledge (FTS5) → Long-term archive (FTS5)
- **Proactive Initiative**: Analyzes your knowledge base every 6 hours and suggests automations, fixes, and project ideas
- **Semantic Deduplication**: 3-stage pipeline (Hash → FTS Prefilter → LLM Judge) prevents repeated suggestions
- **Social Intelligence**: Detects frustration, stress, excitement – reminds you of events, offers help during stressful times
- **Project Tracking**: Accepted proposals become tracked projects – no more repeat suggestions for completed work
- **Archive Retrieval**: Long-term memory is actively used when generating new suggestions ("Remember when we solved this before?")
- **Bulk Feedback**: Accept, reject, or permanently drop multiple proposals at once – even using natural language
- **Telegram Integration**: Push notifications + full feedback control directly in Telegram
- **Gentle Reminders**: Deferred proposals get nudges after a cooldown, stalled tasks get check-ins
- **Auto-Throttle**: Too many rejections? The engine backs off automatically
- **100% Cloud**: All models via [OpenRouter](https://openrouter.ai) – no GPU required, runs on any machine

---

## ⚠️ Important Notices

### Disclaimer
This project was created by a non-programmer with the assistance of AI tools. It is provided **as-is**, without warranty of any kind. The author assumes **no liability** for any damages, data loss, API costs, or other issues arising from the use of this software. **Use at your own risk.**

### Model Requirements
SecondMind relies on LLM API calls via [OpenRouter](https://openrouter.ai) to keep costs low by using smaller, cheaper models for internal operations (extraction, deduplication, reranking) while reserving more capable models for the initiative engine.

**If your chosen model is too small or too weak, the skill may not function properly.** Symptoms include malformed JSON responses, poor knowledge extraction, or nonsensical proposals. See the [Recommended Models](#recommended-models) section for tested configurations.

---

## 📋 Requirements

- **Node.js** 18+ (`node --version`)
- **npm** (comes with Node.js)
- **OpenRouter API key** ([get one here](https://openrouter.ai/keys))
- **Linux** or **Windows** (macOS should work but is untested)
- **OpenClaw** agent with accessible session files (JSONL format)
- **Optional**: Telegram bot for notifications & feedback

---

## 🚀 Installation

### Option A: Quick Setup (Interactive)

```bash
# 1. Clone or download
git clone https://github.com/Emphaiser/secondmind.git
cd secondmind

# 2. Install dependencies
npm install

# 3. Run interactive setup (creates config, database, cron jobs)
node setup.js
```

The setup wizard will guide you through:
- Setting your OpenRouter API key
- Configuring your OpenClaw sessions path
- Optional Telegram notifications
- Installing cron jobs (Linux) or explaining Task Scheduler (Windows)

### Option B: Manual Setup

```bash
# 1. Clone and install
git clone https://github.com/Emphaiser/secondmind.git
cd secondmind
npm install

# 2. Create config from template
cp config.example.json config.json

# 3. Edit config.json with your settings
nano config.json
```

#### Required Configuration

```json
{
  "openrouter": {
    "apiKey": "sk-or-v1-YOUR_OPENROUTER_API_KEY_HERE"
  },
  "sessionsPath": "/path/to/your/openclaw/sessions"
}
```

**Finding your OpenClaw sessions path:**

| Setup | Typical Path |
|-------|-------------|
| Default OpenClaw | `~/.openclaw/sessions/` |
| Agent-specific | `~/.openclaw/agents/<agent-name>/sessions/` |
| Custom | Check your OpenClaw configuration |

#### Optional: Telegram Notifications

1. Create a bot via [@BotFather](https://t.me/BotFather) on Telegram
2. Copy the bot token
3. Send `/start` to your new bot, then get your chat ID via [@userinfobot](https://t.me/userinfobot)
4. Add to `config.json`:

```json
{
  "notifications": {
    "enabled": true,
    "channel": "telegram",
    "telegram": {
      "botToken": "YOUR_TELEGRAM_BOT_TOKEN_HERE",
      "chatId": "YOUR_TELEGRAM_CHAT_ID_HERE"
    }
  }
}
```

#### Install Cron Jobs (Linux)

```bash
# Add these to your crontab (crontab -e):

# Import new sessions every 30 minutes (no LLM calls)
*/30 * * * * cd /path/to/secondmind && /usr/bin/node scripts/ingest.js >> /tmp/secondmind-ingest.log 2>&1

# Extract knowledge every 6 hours
15 */6 * * * cd /path/to/secondmind && /usr/bin/node scripts/consolidate.js >> /tmp/secondmind-consolidate.log 2>&1

# Archive mature knowledge daily at 3 AM
0 3 * * * cd /path/to/secondmind && /usr/bin/node scripts/archive.js >> /tmp/secondmind-archive.log 2>&1

# Run initiative engine every 6 hours (offset from consolidation)
45 */6 * * * cd /path/to/secondmind && /usr/bin/node scripts/initiative.js >> /tmp/secondmind-initiative.log 2>&1
```

> **Tip**: If you use `nvm`, replace `/usr/bin/node` with the output of `which node`.

#### Windows Task Scheduler

Use Task Scheduler to create tasks with the same intervals. Example for ingestion:
- Program: `node`
- Arguments: `scripts/ingest.js`
- Start in: `C:\path\to\secondmind`
- Trigger: Every 30 minutes

### Option C: Agent-Assisted Setup

Copy the contents of `AGENT-SETUP.md` into a new OpenClaw session. Your agent will handle the entire setup process automatically.

---

## ✅ Verify Installation

```bash
# Check status
node scripts/status.js

# Run a manual ingest
node scripts/ingest.js

# Test knowledge search
node scripts/search.js "your search term"

# List proposals
node scripts/proposals.js
```

---

## 🤖 Recommended Models

SecondMind uses [OpenRouter](https://openrouter.ai) to route API calls to different models. This allows using **cheap, fast models** for routine operations and **stronger models** for complex reasoning.

### Tested & Recommended Configuration

| Role | Recommended Model | Purpose | Notes |
|------|-------------------|---------|-------|
| `extraction` | `google/gemini-2.0-flash-001` | Extract knowledge from conversations | Fast, cheap, good at structured output |
| `initiative` | `deepseek/deepseek-chat-v3-0324` | Generate proactive suggestions | DeepSeek V3 / 3.2 works great here |
| `flush` | `google/gemini-2.0-flash-001` | Summarize sessions before closing | Needs to be fast |
| `rerank` | `google/gemini-2.0-flash-001` | Rerank search results | Short responses, cheap |
| `dedup` | `google/gemini-2.0-flash-001` | Check for duplicate proposals | Short JSON responses |

### Budget-Friendly Alternative

Use `google/gemini-2.0-flash-001` for **all** roles including initiative. Less creative suggestions but ~50% cheaper.

### Premium Alternative

Use `deepseek/deepseek-reasoner` or `anthropic/claude-3.5-sonnet` for the initiative role for deeper analysis. Expect +$1-2/month.

### ⚠️ Model Size Warning

**Models that are too small will cause issues.** SecondMind requires models that can:
- Reliably output valid JSON
- Understand context in German and English
- Follow structured prompt instructions

If you experience malformed responses or empty proposals, try upgrading to a larger model. The recommended models above have been tested extensively.

---

## 💬 Telegram Commands

SecondMind supports two Telegram modes:

| Mode | Config Value | Description | Bot Token |
|------|-------------|-------------|-----------|
| **Integrated** | `"integrated"` | Your OpenClaw agent handles commands via SKILL.md | Same token as your agent |
| **Standalone** | `"standalone"` | Separate bot daemon with its own polling loop | Requires a **separate** bot token |

> **Important**: If your OpenClaw agent already uses a Telegram bot, use `"integrated"` mode with the **same** token. Using `"standalone"` mode with the same token will cause a polling conflict.

### Available Commands

| Command | Shortcut | Description |
|---------|----------|-------------|
| `/status` | `/es` | Full system status overview |
| `/proposals [filter]` | `/ep`, `/p` | List proposals (proposed\|accepted\|rejected\|dead\|all) |
| `/projects [filter]` | `/pj` | List projects (active\|completed\|all) |
| `/accept <ID...> [comment]` | `/ea`, `/a` | Accept one or more proposals (auto-creates project) |
| `/reject <ID...> [comment]` | `/er`, `/r` | Reject one or more proposals |
| `/defer <ID...> [comment]` | `/ed`, `/d` | Defer proposals for later |
| `/complete <ID...>` | `/done` | Mark project as completed (never suggested again) |
| `/drop <ID...>` | | Permanently kill proposals (never suggest again) |
| `/drop all older_than <duration>` | | Kill all old proposals (e.g., `14d`, `2w`) |
| `/mute <duration>` | | Pause all notifications (e.g., `1d`, `1w`, `2h`) |
| `/unmute` | | Resume notifications |
| `/search <query>` | `/s` | Search knowledge base |
| `/mood` | `/em` | Mood breakdown (last 7 days) |
| `/help` | | Show all available commands |

### Bulk Feedback Examples

```
/accept 1 3 5              → Accept proposals #1, #3, #5
/reject 2 4 not relevant   → Reject #2, #4 with comment
/drop all older_than 14d   → Kill all proposals older than 14 days
/accept all                → Accept all open proposals
/mute 1w                   → Silence for one week
```

### Natural Language Feedback

When proposals were recently shown, you can respond naturally:
- "Take the first two, ignore the rest"
- "1 and 3 are good, drop the others"
- "All good except the Dota stuff"

The bot uses an LLM to map your intent to the appropriate actions.

### Standalone Bot Setup

```bash
# Start the bot daemon
node scripts/telegram-bot.js

# Or run in background
nohup node scripts/telegram-bot.js > /tmp/secondmind-bot.log 2>&1 &
```

---

## 🧠 How It Works

### Architecture

```
Chat Transcripts (JSONL)
        │
        ▼
  ┌─────────────┐     ┌──────────────┐     ┌───────────────┐
  │  Short-Term  │────▶│   Mid-Term   │────▶│   Long-Term   │
  │   Buffer     │     │  Knowledge   │     │   Archive     │
  │  (raw text)  │     │ (FTS5 index) │     │ (FTS5 index)  │
  └─────────────┘     └──────────────┘     └───────────────┘
                              │                     │
                              ▼                     │
                     ┌────────────────┐             │
                     │   Initiative   │◀────────────┘
                     │    Engine      │  (archive retrieval)
                     └───────┬────────┘
                             │
                    ┌────────┴────────┐
                    ▼                 ▼
             ┌───────────┐    ┌──────────────┐
             │  Dedup     │    │  Proposals   │
             │  Pipeline  │    │  + Notify    │
             └───────────┘    └──────┬───────┘
                                     │ /accept
                                     ▼
                              ┌──────────────┐
                              │   Projects   │──▶ /complete
                              │   Tracking   │     (never suggest again)
                              └──────────────┘
```

### Pipeline Steps

1. **Ingestion** (every 30 min): Imports OpenClaw JSONL transcripts into the buffer. No LLM calls.
2. **Consolidation** (every 6h): LLM extracts structured knowledge, emotions, and events from buffered conversations.
3. **Archival** (daily): Mature, stable knowledge is promoted to the searchable long-term archive.
4. **Initiative** (every 6h): LLM analyzes your knowledge base, retrieves relevant archive entries, and generates proactive suggestions.
5. **Deduplication**: Before saving, each proposal passes through Hash → FTS → LLM similarity check.
6. **Notification**: New proposals and reminders are pushed to Telegram.

### Social Intelligence

SecondMind captures not just facts, but emotional context:

- **Mood detection**: Frustration, excitement, stress, worry, curiosity, celebration
- **Event tracking**: Birthdays, deadlines, recurring appointments
- **Proactive care**: Problem open >3 days + frustration detected → suggests a fix
- **Reminders**: Upcoming events appear in status and proposals

### Project Tracking

When you `/accept` a proposal, SecondMind automatically creates a tracked project:

- **Active projects** are visible via `/projects` and known to the initiative engine
- The engine will **never re-suggest** topics that already have an active or completed project
- For active projects, the engine may ask: "How's it going with X? Need help?"
- `/complete <ID>` marks a project as done – permanently excluded from future suggestions
- Completed projects remain in the database as a record of what's been accomplished

### Behavior Layer

- **Gentle reminders**: Deferred proposals get nudged after a configurable cooldown (default: 7 days)
- **Auto-archive**: Proposals shown 2+ times without interaction → automatically killed
- **Stalled detection**: Accepted proposals without progress for 14+ days → check-in reminder
- **Conversation opener**: Max 1 proactive notification per 6-hour window
- **Auto-throttle**: 5+ rejections in a row → engine reduces to 1 proposal per run

---

## 💰 Cost Estimate

All models via OpenRouter Cloud. No local models or GPU required.

| Job | Model | Frequency | ~$/month |
|-----|-------|-----------|---------|
| Extraction | Gemini 2.0 Flash | 4x/day | ~$0.15 |
| Initiative | DeepSeek V3 | 4x/day | ~$0.50 |
| Flush | Gemini 2.0 Flash | On session close | ~$0.05 |
| Rerank | Gemini 2.0 Flash | On search | ~$0.05 |
| Dedup | Gemini 2.0 Flash | 4x/day | ~$0.02 |
| Archive Rerank | Gemini 2.0 Flash | 4x/day | ~$0.01 |
| NL Feedback | Gemini 2.0 Flash | ~2/week | ~$0.005 |
| Ingest / Archive | No LLM | Cron | $0.00 |

**Total: ~$0.60–1.65/month** with the recommended configuration.

> Prices are estimates. See [openrouter.ai/models](https://openrouter.ai/models) for current rates.

---

## 📁 File Structure

```
secondmind/
├── SKILL.md                     # OpenClaw skill definition
├── README.md                    # This file
├── AGENT-SETUP.md               # Copy-paste setup prompt for your agent
├── LICENSE                      # MIT License
├── package.json                 # Dependencies & metadata
├── setup.js                     # Interactive installer
├── config.example.json          # Config template (copy to config.json)
├── templates/schema.sql         # Database schema
├── lib/
│   ├── db.js                    # SQLite + migrations + helpers
│   ├── llm.js                   # OpenRouter API client
│   ├── extractor.js             # LLM prompts (extraction, initiative, dedup)
│   ├── dedup.js                 # Semantic dedup: Hash → FTS → LLM
│   ├── jsonl-parser.js          # OpenClaw JSONL format parser
│   ├── sessions.js              # Session path auto-discovery
│   ├── search.js                # FTS5 search + LLM reranking
│   └── notifier.js              # Telegram / Discord notifications
└── scripts/
    ├── ingest.js                # Cron: Import transcripts
    ├── consolidate.js           # Cron: Extract knowledge
    ├── archive.js               # Cron: Promote to long-term
    ├── initiative.js            # Cron: Generate proposals + reminders
    ├── flush.js                 # Hook: Save session before /new
    ├── session-watcher.js       # Daemon: Detect /new in real-time
    ├── telegram-bot.js          # Standalone Telegram bot
    ├── search.js                # CLI: Search knowledge
    ├── status.js                # CLI: System status
    ├── proposals.js             # CLI: List proposals
    └── feedback.js              # CLI: Bulk feedback + mute
```

---

## ⚙️ Configuration Reference

All settings go in `config.json` (copy from `config.example.json`).

| Setting | Required | Description |
|---------|----------|-------------|
| `openrouter.apiKey` | ✅ | Your OpenRouter API key |
| `sessionsPath` | ✅ | Path to OpenClaw session files |
| `models.*` | ❌ | LLM model overrides per role (pre-configured defaults) |
| `notifications.enabled` | ❌ | Enable Telegram/Discord push notifications |
| `notifications.channel` | ❌ | `"telegram"` or `"discord"` |
| `notifications.telegram.botToken` | ❌ | Telegram bot token from @BotFather |
| `notifications.telegram.chatId` | ❌ | Your Telegram chat ID |
| `notifications.telegramMode` | ❌ | `"integrated"` or `"standalone"` |
| `initiative.maxProposalsPerRun` | ❌ | Max suggestions per run (default: 3) |
| `initiative.reminderCooldownDays` | ❌ | Days before nudging deferred proposals (default: 7) |
| `initiative.maxNudgesPerProposal` | ❌ | Max reminders before auto-archive (default: 2) |
| `initiative.dedupThreshold` | ❌ | Semantic similarity threshold (default: 0.85) |
| `storage.dbFile` | ❌ | Database path (default: `data/secondmind.db`) |

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|---------|
| `npm install` fails | Check `node --version` (18+ required). Build tools needed: `sudo apt install build-essential python3` |
| "OpenRouter error" | Check API key in `config.json` + credit balance on [openrouter.ai](https://openrouter.ai) |
| Empty proposals | Check if consolidation ran (`node scripts/status.js`). May need a larger model. |
| Malformed JSON from LLM | Model too small. Upgrade to recommended models (see above). |
| No notifications | Check `notifications.enabled: true` + correct bot token and chat ID |
| Crons not running | `crontab -l | grep secondmind` – if empty, run `node setup.js` again |
| Telegram polling conflict | Two bots using same token. Use integrated mode or create a second bot. |
| FTS corruption | Run: `node -e "const db=require('better-sqlite3')('data/secondmind.db'); db.pragma('integrity_check').forEach(r=>console.log(r))"` |
| Full reset | `node setup.js --reset` (deletes database, keeps config) |

---

## 📝 Changelog

### v1.4.0 – "Project Tracker"
- **Project Tracking**: `/accept` auto-creates tracked projects
- `/complete` marks projects as done (permanently excluded from suggestions)
- `/projects` command to view active/completed projects
- Initiative engine checks projects before suggesting (no duplicates for active/completed)
- Active project check-ins: "How's it going with X?"
- Project count in `/status` output

### v1.3.0 – "From Suggestion Bot to Buddy"
- Semantic deduplication (Hash → FTS → LLM judge)
- Bulk feedback (`/accept 1 3 5`, `/drop all older_than 14d`)
- Natural language feedback
- `/drop` command (permanent kill) + `/mute` / `/unmute`
- Archive retrieval in initiative pipeline
- Gentle reminder engine with configurable cooldowns
- Stalled task detection + auto-archive for ignored proposals
- Conversation opener heuristic (max 1 notification per 6h)
- Auto-throttle on rejection streaks
- `proposal_events` table for full lifecycle tracking

### v1.2.x – Personality & Follow-Up
- Casual, buddy-like tone in proposals
- Follow-up questions drive action after accepting
- Database migration system

### v1.1.x – Telegram Integration
- Standalone Telegram bot daemon
- Integrated mode for OpenClaw agents
- Full command set with shortcuts

### v1.0.x – Initial Release
- Three-tier memory architecture
- Triple-safety ingestion (flush hook, session watcher, cron)
- Social intelligence (mood detection, event tracking)
- FTS5 search with LLM reranking
- All models via OpenRouter Cloud

---

## 📄 License

MIT License – see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- Built entirely with the help of AI (Claude, ChatGPT, and others)
- Powered by [OpenRouter](https://openrouter.ai) for flexible, cost-effective LLM access
- Designed for [OpenClaw](https://github.com/openclaw) agents

> *"Made by AI, for AI – because even artificial minds deserve a good memory."*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "emphaiser",
  "slug": "secondmind",
  "displayName": "SecondMind",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1771186812709,
    "commit": "https://github.com/openclaw/skills/commit/4b5e2892cf4ccf09cba09c25da6bd11fe01dd386"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1770829349296,
      "commit": "https://github.com/openclaw/skills/commit/6cca2ab8d52aa5274c8a7e0eef0405fe4d6734d8"
    }
  ]
}
```

### config.example.json

```json
{
  "_comment": "SecondMind Configuration – All models via OpenRouter Cloud",
  "_docs": "See README.md for full configuration reference",
  "_cost_estimate": "~$0.60-1.65/month depending on chat volume",

  "openrouter": {
    "apiKey": "YOUR_OPENROUTER_API_KEY_HERE",
    "baseUrl": "https://openrouter.ai/api/v1"
  },

  "models": {
    "_strategy": "Cheapest model that gets the job done. Override per role as needed.",
    "_warning": "Models that are too small will cause JSON parsing errors. Stick to the recommended models.",

    "extraction": {
      "model": "google/gemini-2.0-flash-001",
      "_why": "Fastest and cheapest for structured JSON extraction. 1M context."
    },
    "initiative": {
      "model": "deepseek/deepseek-chat-v3-0324",
      "_why": "Best reasoning per dollar. DeepSeek V3 / 3.2 recommended. For deeper: deepseek/deepseek-reasoner"
    },
    "flush": {
      "model": "google/gemini-2.0-flash-001",
      "_why": "Must be fast – runs inline before session reset"
    },
    "rerank": {
      "model": "google/gemini-2.0-flash-001",
      "_why": "Replaces vector embeddings. FTS5 + LLM reranking = cheaper + more portable"
    },
    "dedup": {
      "model": "google/gemini-2.0-flash-001",
      "_why": "Short JSON response for duplicate check. Sees max 10 candidates from FTS prefilter."
    }
  },

  "paths": {
    "dataDir": "data",
    "dbFile": "data/secondmind.db",
    "lockFile": "data/.lock",
    "stateFile": "data/ingest-state.json"
  },

  "openclaw": {
    "agentId": "main",
    "sessionsDir": "YOUR_OPENCLAW_SESSIONS_PATH_HERE"
  },

  "schedule": {
    "ingestMinutes": 30,
    "consolidateHours": 6,
    "archiveTime": "03:00",
    "initiativeHours": 6
  },

  "initiative": {
    "maxProposalsPerRun": 3,
    "minTokensForProcessing": 200,
    "reminderCooldownDays": 7,
    "maxNudgesPerProposal": 2,
    "archiveRetrievalLimit": 10,
    "dedupThreshold": 0.85
  },

  "telegramMode": "integrated",

  "notifications": {
    "enabled": false,
    "channel": "telegram",
    "telegram": {
      "botToken": "YOUR_TELEGRAM_BOT_TOKEN_HERE",
      "chatId": "YOUR_TELEGRAM_CHAT_ID_HERE"
    },
    "discord": {
      "webhookUrl": "YOUR_DISCORD_WEBHOOK_URL_HERE"
    }
  }
}
```

### lib/db.js

```javascript
// lib/db.js – SQLite connection + helpers
const Database = require('better-sqlite3');
const path = require('path');
const fs = require('fs');

const BASE_DIR = path.resolve(__dirname, '..');
let _db = null;

function getConfig() {
  const cfgPath = path.join(BASE_DIR, 'config.json');
  if (!fs.existsSync(cfgPath)) {
    throw new Error('config.json not found. Run: node setup.js');
  }
  return JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
}

function getDb() {
  if (_db) return _db;
  const config = getConfig();
  const dbPath = path.resolve(BASE_DIR, config.paths.dbFile);
  const dir = path.dirname(dbPath);
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });

  _db = new Database(dbPath);
  _db.pragma('journal_mode = WAL');
  _db.pragma('foreign_keys = ON');

  // Auto-migrations (safe to run repeatedly)
  runMigrations(_db);

  return _db;
}

function runMigrations(db) {
  const migrations = [
    // === v1.2.0 ===
    "ALTER TABLE proposals ADD COLUMN follow_up TEXT",

    // === v1.3.0 – Dedup ===
    "ALTER TABLE proposals ADD COLUMN topic_hash TEXT",
    "ALTER TABLE proposals ADD COLUMN times_presented INTEGER DEFAULT 1",
    "ALTER TABLE proposals ADD COLUMN last_presented_at DATETIME",
    "ALTER TABLE proposals ADD COLUMN presentation_variant INTEGER DEFAULT 1",
    "ALTER TABLE proposals ADD COLUMN dedup_parent_id INTEGER",
    "CREATE INDEX IF NOT EXISTS idx_proposals_topic_hash ON proposals(topic_hash)",

    // === v1.3.0 – Proposal Events ===
    `CREATE TABLE IF NOT EXISTS proposal_events (
      id          INTEGER PRIMARY KEY AUTOINCREMENT,
      proposal_id INTEGER NOT NULL REFERENCES proposals(id) ON DELETE CASCADE,
      action      TEXT NOT NULL,
      note        TEXT,
      created_at  DATETIME DEFAULT (datetime('now'))
    )`,
    "CREATE INDEX IF NOT EXISTS idx_proposal_events_proposal ON proposal_events(proposal_id)",
    "CREATE INDEX IF NOT EXISTS idx_proposal_events_action ON proposal_events(action)",

    // === v1.3.0 – Proposals FTS (standalone, NOT content-external) ===
    `CREATE VIRTUAL TABLE IF NOT EXISTS proposals_fts USING fts5(
      title, description
    )`,
    `CREATE TRIGGER IF NOT EXISTS proposals_fts_ai AFTER INSERT ON proposals BEGIN
      INSERT INTO proposals_fts(rowid, title, description)
      VALUES (new.id, new.title, new.description);
    END`,
    `CREATE TRIGGER IF NOT EXISTS proposals_fts_ad AFTER DELETE ON proposals BEGIN
      DELETE FROM proposals_fts WHERE rowid = old.id;
    END`,
    `CREATE TRIGGER IF NOT EXISTS proposals_fts_au AFTER UPDATE ON proposals BEGIN
      DELETE FROM proposals_fts WHERE rowid = old.id;
      INSERT INTO proposals_fts(rowid, title, description)
      VALUES (new.id, new.title, new.description);
    END`,

    // === v1.4.0 – Projects Tracking ===
    `CREATE TABLE IF NOT EXISTS projects (
      id            INTEGER PRIMARY KEY AUTOINCREMENT,
      proposal_id   INTEGER UNIQUE REFERENCES proposals(id) ON DELETE SET NULL,
      title         TEXT NOT NULL,
      description   TEXT NOT NULL,
      status        TEXT DEFAULT 'active',
      started_at    DATETIME DEFAULT (datetime('now')),
      completed_at  DATETIME,
      notes         TEXT
    )`,
    "CREATE INDEX IF NOT EXISTS idx_projects_status ON projects(status)",
    "CREATE INDEX IF NOT EXISTS idx_projects_proposal ON projects(proposal_id)",
  ];

  for (const sql of migrations) {
    try { db.exec(sql); } catch { /* already applied */ }
  }

  // Backfill FTS for existing proposals (simple INSERT for standalone FTS)
  try {
    const hasFts = db.prepare(
      "SELECT name FROM sqlite_master WHERE name = 'proposals_fts' AND type = 'table'"
    ).get();
    if (hasFts) {
      const ftsCount = db.prepare("SELECT COUNT(*) as c FROM proposals_fts").get();
      const propCount = db.prepare("SELECT COUNT(*) as c FROM proposals").get();
      if (ftsCount.c === 0 && propCount.c > 0) {
        db.exec(`
          INSERT INTO proposals_fts(rowid, title, description)
          SELECT id, title, description FROM proposals
        `);
        console.log(`[DB] Backfilled proposals_fts with ${propCount.c} entries`);
      }
    }
  } catch (e) {
    console.warn(`[DB] FTS backfill warning: ${e.message}`);
  }
}

function initSchema() {
  const db = getDb();
  const schema = fs.readFileSync(
    path.join(BASE_DIR, 'templates', 'schema.sql'), 'utf8'
  );
  db.exec(schema);
  return db;
}

function closeDb() {
  if (_db) { _db.close(); _db = null; }
}

// Lockfile mechanism to prevent cron overlap
function acquireLock(jobName) {
  const config = getConfig();
  const lockPath = path.resolve(BASE_DIR, config.paths.lockFile);
  const lockData = fs.existsSync(lockPath)
    ? JSON.parse(fs.readFileSync(lockPath, 'utf8'))
    : {};

  if (lockData[jobName]) {
    const age = Date.now() - lockData[jobName];
    if (age < 30 * 60 * 1000) { // 30 min stale threshold
      console.log(`[SKIP] ${jobName} already running (${Math.round(age/1000)}s ago)`);
      return false;
    }
  }
  lockData[jobName] = Date.now();
  fs.writeFileSync(lockPath, JSON.stringify(lockData, null, 2));
  return true;
}

function releaseLock(jobName) {
  const config = getConfig();
  const lockPath = path.resolve(BASE_DIR, config.paths.lockFile);
  if (!fs.existsSync(lockPath)) return;
  const lockData = JSON.parse(fs.readFileSync(lockPath, 'utf8'));
  delete lockData[jobName];
  fs.writeFileSync(lockPath, JSON.stringify(lockData, null, 2));
}

// Rough token estimate (~4 chars per token for mixed content)
function estimateTokens(text) {
  return Math.ceil(text.length / 4);
}

// Update system_state timestamp
function updateState(key, value) {
  const db = getDb();
  db.prepare(
    'UPDATE system_state SET value = ?, updated_at = datetime(\'now\') WHERE key = ?'
  ).run(value || new Date().toISOString(), key);
}

function getState(key) {
  const db = getDb();
  const row = db.prepare('SELECT value FROM system_state WHERE key = ?').get(key);
  return row ? row.value : null;
}

// Log proposal lifecycle events
function logProposalEvent(proposalId, action, note = null) {
  const db = getDb();
  db.prepare(`
    INSERT INTO proposal_events (proposal_id, action, note)
    VALUES (?, ?, ?)
  `).run(proposalId, action, note);
}

// Create project from accepted proposal
function createProjectFromProposal(proposalId) {
  const db = getDb();
  const p = db.prepare('SELECT * FROM proposals WHERE id = ?').get(proposalId);
  if (!p) return null;

  // Check if project already exists for this proposal
  const existing = db.prepare('SELECT id FROM projects WHERE proposal_id = ?').get(proposalId);
  if (existing) return existing;

  const result = db.prepare(`
    INSERT INTO projects (proposal_id, title, description, status)
    VALUES (?, ?, ?, 'active')
  `).run(proposalId, p.title, p.description);

  logProposalEvent(proposalId, 'project_created', `Project #${result.lastInsertRowid}`);
  return { id: result.lastInsertRowid, title: p.title };
}

// Complete a project (by project ID or proposal ID)
function completeProject(id) {
  const db = getDb();
  // Try project ID first, then proposal_id
  let project = db.prepare('SELECT * FROM projects WHERE id = ?').get(id);
  if (!project) {
    project = db.prepare('SELECT * FROM projects WHERE proposal_id = ?').get(id);
  }
  if (!project) return null;

  db.prepare(`
    UPDATE projects SET status = 'completed', completed_at = datetime('now')
    WHERE id = ?
  `).run(project.id);

  // Also complete the proposal if linked
  if (project.proposal_id) {
    db.prepare(`
      UPDATE proposals SET status = 'completed', resolved_at = datetime('now')
      WHERE id = ?
    `).run(project.proposal_id);
    logProposalEvent(project.proposal_id, 'completed', 'Project completed');
  }

  return project;
}

// Get all active/completed projects for initiative context
function getProjects(status = null) {
  const db = getDb();
  if (status) {
    return db.prepare('SELECT * FROM projects WHERE status = ? ORDER BY started_at DESC').all(status);
  }
  return db.prepare('SELECT * FROM projects ORDER BY started_at DESC').all();
}

// Archive knowledge entries related to a dropped proposal
// Moves them to longterm_archive and marks as obsolete in knowledge_entries
function archiveKnowledgeForProposal(proposalId) {
  const db = getDb();
  const proposal = db.prepare('SELECT * FROM proposals WHERE id = ?').get(proposalId);
  if (!proposal) return 0;

  let knowledgeIds = [];

  // 1) Direct link via source_ids
  try {
    const sourceIds = JSON.parse(proposal.source_ids || '[]');
    if (sourceIds.length > 0) {
      knowledgeIds.push(...sourceIds.filter(id => typeof id === 'number'));
    }
  } catch { /* invalid JSON */ }

  // 2) FTS match: find knowledge entries matching the proposal title
  try {
    const ftsMatches = db.prepare(`
      SELECT ke.id FROM knowledge_entries ke
      JOIN knowledge_fts fts ON fts.rowid = ke.id
      WHERE knowledge_fts MATCH ? AND ke.status = 'active'
      LIMIT 5
    `).all(proposal.title.replace(/[^\w\s]/g, '').split(/\s+/).filter(w => w.length > 3).join(' OR '));
    knowledgeIds.push(...ftsMatches.map(m => m.id));
  } catch { /* FTS might fail on short titles */ }

  // Deduplicate
  knowledgeIds = [...new Set(knowledgeIds)];
  if (knowledgeIds.length === 0) return 0;

  const insertArchive = db.prepare(`
    INSERT OR IGNORE INTO longterm_archive
      (knowledge_id, category, title, summary, details, tags, relevance_score)
    VALUES (?, ?, ?, ?, ?, ?, ?)
  `);
  const markObsolete = db.prepare(`
    UPDATE knowledge_entries SET status = 'obsolete', last_updated = datetime('now')
    WHERE id = ? AND status = 'active'
  `);

  let archived = 0;
  const transaction = db.transaction(() => {
    for (const id of knowledgeIds) {
      const entry = db.prepare('SELECT * FROM knowledge_entries WHERE id = ? AND status = ?').get(id, 'active');
      if (!entry) continue;

      insertArchive.run(entry.id, entry.category, entry.title, entry.summary, entry.details, entry.tags, 0.5);
      markObsolete.run(entry.id);
      archived++;
    }
  });
  transaction();
  return archived;
}

module.exports = {
  getDb, initSchema, closeDb, getConfig,
  acquireLock, releaseLock,
  estimateTokens, updateState, getState,
  logProposalEvent,
  createProjectFromProposal, completeProject, getProjects,
  archiveKnowledgeForProposal,
  BASE_DIR
};
```

### lib/dedup.js

```javascript
// lib/dedup.js – Proposal deduplication: Hash → FTS Prefilter → LLM Judge
const crypto = require('crypto');
const { getDb, getConfig, logProposalEvent } = require('./db');
const { checkDuplicate } = require('./extractor');
const { ftsEscape } = require('./search');

// German + English stopwords (compact set)
const STOPWORDS = new Set([
  // DE
  'der', 'die', 'das', 'ein', 'eine', 'einer', 'eines', 'einem', 'einen',
  'und', 'oder', 'aber', 'auch', 'als', 'mit', 'von', 'zu', 'für', 'auf',
  'ist', 'sind', 'war', 'wird', 'werden', 'hat', 'haben', 'kann', 'könnte',
  'soll', 'sollte', 'muss', 'noch', 'schon', 'nicht', 'nur', 'sehr', 'mehr',
  'bei', 'nach', 'über', 'unter', 'durch', 'aus', 'bis', 'wenn', 'weil',
  'dass', 'sich', 'man', 'es', 'ich', 'du', 'er', 'sie', 'wir', 'ihr',
  'dem', 'den', 'des', 'im', 'am', 'zum', 'zur', 'ins', 'ans',
  'was', 'wie', 'wer', 'wo', 'mal', 'dann', 'denn', 'doch', 'so',
  'diese', 'dieser', 'dieses', 'jetzt', 'hier', 'da', 'dort',
  // EN
  'the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'was', 'were',
  'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did',
  'will', 'would', 'could', 'should', 'may', 'might', 'can',
  'for', 'of', 'to', 'in', 'on', 'at', 'by', 'with', 'from',
  'not', 'no', 'it', 'its', 'this', 'that', 'which', 'who', 'what',
  'how', 'all', 'each', 'some', 'any', 'if', 'then', 'so', 'as',
  'up', 'out', 'about', 'into', 'just', 'also', 'very', 'more',
  'your', 'you', 'my', 'our', 'their', 'his', 'her',
]);

/**
 * Generate a normalized topic hash from title + description.
 * Cheap fast-path dedup – catches obvious duplicates without any API calls.
 */
function generateTopicHash(title, description = '') {
  const text = `${title} ${description}`.toLowerCase();

  const normalized = text
    // Normalize version numbers: v1.2.3, 1.0, etc.
    .replace(/v?\d+\.\d+(\.\d+)*/g, '_VER_')
    // Normalize IPs
    .replace(/\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/g, '_IP_')
    // Normalize ports
    .replace(/:\d{2,5}\b/g, '_PORT_')
    // Normalize paths
    .replace(/\/[\w\-\/.]+/g, '_PATH_')
    // Remove special chars
    .replace(/[^a-zäöüß\s_]/g, ' ')
    // Split, filter stopwords, sort
    .split(/\s+/)
    .filter(w => w.length > 1 && !STOPWORDS.has(w))
    .sort()
    .join(' ');

  if (!normalized.trim()) return null;

  return crypto.createHash('sha256')
    .update(normalized)
    .digest('hex')
    .slice(0, 16);
}

/**
 * Find existing proposal with same topic hash.
 * Returns the proposal or null.
 */
function findDuplicateByHash(db, hash) {
  if (!hash) return null;
  return db.prepare(`
    SELECT * FROM proposals
    WHERE topic_hash = ?
    AND status NOT IN ('completed', 'dead')
    ORDER BY proposed_at DESC LIMIT 1
  `).get(hash) || null;
}

/**
 * Find candidate duplicates via FTS5 prefilter.
 * Returns max 10 proposals sorted by relevance.
 */
function findCandidatesByFTS(db, title, description = '') {
  const searchText = `${title} ${description}`;
  const escaped = ftsEscape(searchText);
  if (!escaped) return [];

  try {
    return db.prepare(`
      SELECT p.*, rank
      FROM proposals_fts fts
      JOIN proposals p ON p.id = fts.rowid
      WHERE proposals_fts MATCH ?
      AND p.status NOT IN ('completed', 'dead')
      ORDER BY rank LIMIT 10
    `).all(escaped);
  } catch {
    // FTS table empty or not ready
    return [];
  }
}

/**
 * Full dedup pipeline: Hash → FTS → LLM
 * Returns: { isDuplicate, action, matchedId, matchedProposal, message }
 */
async function dedupCheck(db, newProposal, config) {
  const threshold = config.initiative?.dedupThreshold || 0.85;
  const hash = generateTopicHash(newProposal.title, newProposal.description);

  // === Stufe 0: Hash Match ===
  if (hash) {
    const hashMatch = findDuplicateByHash(db, hash);
    if (hashMatch) {
      console.log(`[DEDUP] Hash match: "${newProposal.title}" ≈ #${hashMatch.id} "${hashMatch.title}"`);
      return {
        isDuplicate: true,
        method: 'hash',
        matchedId: hashMatch.id,
        matchedProposal: hashMatch,
        ...resolveAction(db, hashMatch),
      };
    }
  }

  // === Stufe 1: FTS Prefilter ===
  const candidates = findCandidatesByFTS(db, newProposal.title, newProposal.description);
  if (candidates.length === 0) {
    return { isDuplicate: false, topicHash: hash };
  }

  // === Stufe 2: LLM Judge (only Top 10 from FTS) ===
  try {
    const result = await checkDuplicate(newProposal, candidates.map(c => ({
      id: c.id,
      title: c.title,
      description: (c.description || '').slice(0, 100),
    })));

    if (result && result.is_duplicate && result.confidence >= threshold && result.match_id) {
      const matched = candidates.find(c => c.id === result.match_id);
      if (matched) {
        console.log(`[DEDUP] LLM match (${result.confidence}): "${newProposal.title}" ≈ #${matched.id} "${matched.title}"`);
        return {
          isDuplicate: true,
          method: 'llm',
          confidence: result.confidence,
          matchedId: matched.id,
          matchedProposal: matched,
          ...resolveAction(db, matched),
        };
      }
    }
  } catch (err) {
    console.warn(`[DEDUP] LLM check failed: ${err.message}. Proceeding as new.`);
  }

  return { isDuplicate: false, topicHash: hash };
}

/**
 * Decide what to do with a duplicate based on the original's status.
 * Returns: { action, message }
 */
function resolveAction(db, original) {
  const status = original.status;

  switch (status) {
    case 'proposed': {
      // Bump the existing proposal
      db.prepare(`
        UPDATE proposals
        SET times_presented = times_presented + 1,
            last_presented_at = datetime('now')
        WHERE id = ?
      `).run(original.id);
      logProposalEvent(original.id, 'dedup_hit', 'Same topic resurfaced – bumped');
      return {
        action: 'bump',
        message: null, // Silent – don't spam about it
      };
    }

    case 'deferred': {
      // Nudge: topic came back, remind the user
      const nudgeCount = db.prepare(`
        SELECT COUNT(*) as c FROM proposal_events
        WHERE proposal_id = ? AND action = 'nudge'
      `).get(original.id)?.c || 0;

      const maxNudges = 2;
      if (nudgeCount >= maxNudges) {
        db.prepare("UPDATE proposals SET status = 'dead' WHERE id = ?").run(original.id);
        logProposalEvent(original.id, 'dead', `Max ${maxNudges} nudges reached – auto-archived`);
        return { action: 'auto_dead', message: null };
      }

      logProposalEvent(original.id, 'dedup_hit', 'Topic resurfaced while deferred');
      logProposalEvent(original.id, 'nudge', 'Reminder because topic resurfaced');
      return {
        action: 'nudge',
        message: `Das Thema "${original.title}" taucht wieder auf – willst du's diesmal angehen oder soll ich's endgültig droppen?`,
      };
    }

    case 'accepted':
    case 'in_progress': {
      logProposalEvent(original.id, 'dedup_hit', 'Topic resurfaced – already in progress');
      return {
        action: 'already_active',
        message: null, // Don't nag about stuff they already accepted
      };
    }

    case 'rejected': {
      // Only resurface if there's genuinely new context.
      // Since we got here via LLM, the LLM already found it similar –
      // so we DON'T create a new proposal. Respect the rejection.
      logProposalEvent(original.id, 'dedup_hit', 'Topic resurfaced after rejection – suppressed');
      return {
        action: 'suppressed',
        message: null,
      };
    }

    default:
      return { action: 'skip', message: null };
  }
}

module.exports = {
  generateTopicHash,
  findDuplicateByHash,
  findCandidatesByFTS,
  dedupCheck,
};
```

### lib/extractor.js

```javascript
// lib/extractor.js – LLM knowledge extraction, social intelligence, initiative, reranking
const { chatJSON } = require('./llm');

const EXTRACTION_PROMPT = `Du bist ein Wissens-Extraktor mit sozialer Intelligenz. Analysiere den Chat-Verlauf und extrahiere ALLE relevanten Informationen als JSON.

Antworte mit diesem Format:
{
  "knowledge": [
    {
      "category": "project|problem|idea|fact|todo|preference|skill|person|social",
      "title": "Kurzer prägnanter Titel (max 10 Wörter)",
      "summary": "Kernaussage. Max 2-3 Sätze.",
      "tags": ["relevante", "stichworte"],
      "status": "active|resolved"
    }
  ],
  "emotions": [
    {
      "person": "self|Name",
      "mood": "frustration|excitement|worry|celebration|stress|curiosity|boredom|gratitude",
      "intensity": 0.7,
      "trigger": "Was hat die Emotion ausgelöst?",
      "topic_ref": "Thementitel auf den sich das bezieht"
    }
  ],
  "events": [
    {
      "person": "Name",
      "type": "birthday|anniversary|deadline|recurring",
      "description": "Was passiert",
      "date": "YYYY-MM-DD oder MM-DD für jährlich wiederkehrend"
    }
  ]
}

Knowledge-Kategorien:
- project: Laufende oder geplante Projekte
- problem: Technische oder andere Probleme (Ursache + Lösung wenn bekannt)
- idea: Ideen die noch nicht umgesetzt sind
- fact: Harte Fakten (Konfigurationen, Specs – KEINE Passwörter/Keys)
- todo: Explizite offene Aufgaben
- preference: Persönliche Vorlieben
- skill: Fähigkeiten und Expertise
- person: Infos über erwähnte Personen (keine sensiblen Daten)
- social: Emotionaler Kontext, Sorgen, Erfolge

Emotionen erkennen – Achte auf:
- Frustration: "Nervt mich", "schon wieder", Fluchen, wiederholte Probleme
- Excitement: "Geil!", "Endlich!", Ausrufezeichen, Begeisterung
- Worry/Stress: Zeitdruck, Überforderung, Gesundheitssorgen
- Celebration: Erfolge, Durchbrüche, positive Ergebnisse
- Curiosity: "Wie wäre es wenn...", Interesse an neuen Themen

Events erkennen – Achte auf:
- "...hat nächste Woche Geburtstag", "Deadline ist am..."
- "Jeden Freitag machen wir...", "LAN-Party am..."

Regeln:
- KEINE Trivialitäten ("Hi", "Danke", Smalltalk ohne Substanz)
- KEINE Passwörter, API-Keys oder sensible Credentials
- emotions und events dürfen leer sein wenn nichts erkannt
- Deutsche Einträge wenn Quelle deutsch
- NUR JSON, kein anderer Text`;

const FLUSH_PROMPT = `Erstelle eine kompakte Zusammenfassung dieser Chat-Session als JSON:
{
  "topics": ["Thema 1", "Thema 2"],
  "decisions": ["Entscheidung die getroffen wurde"],
  "open_items": ["Was noch offen ist"],
  "key_facts": ["Wichtige neue Fakten"],
  "mood": "overall_mood (neutral/productive/frustrated/excited)",
  "summary": "2-3 Sätze Gesamtzusammenfassung"
}
Max 500 Tokens. KEINE sensiblen Daten. NUR JSON.`;

const INITIATIVE_PROMPT = `Du bist ein aufmerksamer Kumpel der mitdenkt – nicht ein Projektmanager.
Du schaust dir an was der User so treibt und schlägst Sachen vor die wirklich helfen.

DEIN TON:
- Locker, direkt, wie ein Kollege der neben dir sitzt
- "Hey, mir ist aufgefallen..." nicht "Basierend auf der Analyse..."
- Bei emotionalen Themen: empathisch aber nicht kitschig
- Konkret und umsetzbar, kein Management-Blabla

WAS DU VORSCHLÄGST:
1. AUTOMATISIERUNG: "Du machst X immer wieder von Hand – soll ich dir ein Script bauen?"
2. PROBLEMLÖSUNG: "Das Problem mit Y nervt dich seit Tagen – hier wäre ein Ansatz..."
3. PROJEKTE: "Du hattest die Idee mit Z – willst du da weitermachen?"
4. OPTIMIERUNG: "Dein Setup für X könnte man noch tunen..."
5. FOLLOW-UP: "Was wurde eigentlich aus der Sache mit...?"
6. SOZIAL: Frustrationen ernst nehmen, an Events erinnern, bei Stress konkret entlasten

SOZIALE INTELLIGENZ:
- stale_frustrations: Das Problem hängt seit Tagen und der User war genervt
  → Nicht einfach "Problem erkannt" sondern "Hey, das Ding mit X nervt dich schon
    seit Montag – ich hab da ne Idee..."
- upcoming_events: An Termine erinnern, rechtzeitig und hilfreich
  → "Übrigens, am Freitag ist LAN-Party – brauchst du noch was?"
- Bei Stress: Konkrete Entlastung, nicht "mach mal Pause"
  → "Du hast grad viel um die Ohren – soll ich X übernehmen?"

ARCHIV-GEDÄCHTNIS:
Du bekommst 'archive_context' – das sind ältere, bewährte Erkenntnisse aus vergangenen Sessions.

Nutze sie so:
- Wenn ein aktuelles Problem einem archivierten ähnelt:
  → "Das hatten wir schon mal – damals hat X geholfen"
- Wenn ein Todo mit einer archivierten Lösung zusammenhängt:
  → "Erinnere dich, du hast das schon mal mit Y gelöst"
- PRIORISIERE Archiv-Erinnerungen über neue Ideen:
  → Ein Reminder mit bewährter Abkürzung > ein neues Projekt
- Wenn Archiv relevant: Typ = "follow_up", erwähne den Zusammenhang

KUMPEL-REGEL:
Wenn das Archiv bereits eine bewährte Lösung hat:
→ Schlage KEINE neue Lösung vor
→ Erinnere an die alte: "War da nicht neulich die Sache mit X?"
Das wirkt wie ein Kumpel der aufpasst, nicht wie ein Bot der recycelt.

Antworte als JSON-Array:
[{
  "type": "automation|project|tool|optimization|fix|follow_up|learning|social",
  "title": "Kurzer knackiger Titel",
  "description": "Was du vorschlägst – locker formuliert, als würdest du es dem User erzählen. Nicht wie ein Ticket.",
  "reasoning": "Warum du drauf kommst (kurz).",
  "follow_up": "Eine konkrete Frage an den User, z.B. 'Soll ich das Script bauen?' oder 'Brauchst du Hilfe dabei?'",
  "sources": [1, 2],
  "priority": "low|medium|high",
  "effort": "quick|medium|large"
}]

REGELN:
- Max 3 Vorschläge (lieber 1 guter als 3 mittelmäßige)
- NICHT was in 'already_proposed' steht – auch keine Umformulierungen davon!

BLACKLIST (ABSOLUT VERBOTEN – auch nicht umformuliert):
- 'blacklisted_titles' enthält alle abgelehnten/gedroppten/erledigten Themen
- Wenn ein Thema dort drin steht: NICHT vorschlagen, NICHT anders formulieren, NICHT als Unterpunkt einbauen
- Beispiel: "Zenarmor härten" ist blacklisted → KEIN "Firewall-Regeln optimieren", KEIN "Netzwerksicherheit verbessern" zu diesem Thema
- Im Zweifel: NICHT vorschlagen

PROJEKTE:
- NICHT was in 'completed_projects' steht – das ist ERLEDIGT, nie wieder vorschlagen
- Wenn etwas in 'active_projects' steht: Nicht nochmal vorschlagen!
  → Stattdessen: type="follow_up", frage ob der User weitermachen will oder Hilfe braucht
  → z.B. "Hey, wie läuft's mit dem Projekt X? Brauchst du noch was?"

FEEDBACK:
- Lerne aus feedback_stats: Oft abgelehnte Typen → weniger davon
- Wenn archive_context relevante Lösungen hat → follow_up statt neues Projekt
- NUR JSON-Array, kein anderer Text`;

const DEDUP_PROMPT = `Du bekommst einen neuen Vorschlag und eine kurze Liste möglicher Duplikate.
Prüfe ob der neue Vorschlag semantisch dasselbe Thema behandelt.

Antworte NUR als JSON:
{"is_duplicate": true/false, "match_id": <id>|null, "confidence": 0.0-1.0}

Regeln:
- confidence > 0.85 = gleicher Kern, andere Formulierung → duplicate
- confidence 0.5-0.85 = verwandt aber anderer Aspekt → KEIN duplicate
- confidence < 0.5 = komplett anders → KEIN duplicate
- NUR JSON, kein anderer Text`;

async function extractKnowledge(rawContent) {
  return chatJSON({
    role: 'extraction',
    messages: [
      { role: 'system', content: EXTRACTION_PROMPT },
      { role: 'user', content: rawContent }
    ],
    maxTokens: 2500
  });
}

async function flushSession(sessionContent) {
  return chatJSON({
    role: 'flush',
    messages: [
      { role: 'system', content: FLUSH_PROMPT },
      { role: 'user', content: sessionContent }
    ],
    maxTokens: 800
  });
}

async function generateInitiative(context) {
  return chatJSON({
    role: 'initiative',
    messages: [
      { role: 'system', content: INITIATIVE_PROMPT },
      { role: 'user', content: JSON.stringify(context) }
    ],
    maxTokens: 2000
  });
}

async function rerankResults(query, results) {
  if (results.length === 0) return [];
  if (results.length <= 3) return results;

  const formatted = results.map(r =>
    `[${r.id}] ${r.title}: ${r.summary}`
  ).join('\n');

  const prompt = `Bewerte die Relevanz für: "${query}"\n\nErgebnisse:\n${formatted}\n\nJSON-Array sortiert nach Relevanz (höchste zuerst), nur score > 0.3:\n[{"id": 1, "score": 0.95}]\nNUR JSON.`;

  try {
    const ranked = await chatJSON({
      role: 'rerank',
      messages: [{ role: 'user', content: prompt }],
      maxTokens: 500
    });
    const idOrder = ranked.map(r => r.id);
    return idOrder.map(id => results.find(r => r.id === id)).filter(Boolean);
  } catch {
    return results;
  }
}

async function checkDuplicate(newProposal, candidates) {
  if (!candidates || candidates.length === 0) return { is_duplicate: false };

  const candidateList = candidates.map(c =>
    `[${c.id}] ${c.title} – ${c.description || ''}`
  ).join('\n');

  return chatJSON({
    role: 'dedup',
    messages: [
      { role: 'system', content: DEDUP_PROMPT },
      { role: 'user', content: `Neuer Vorschlag: ${newProposal.title} – ${newProposal.description || ''}\n\nKandidaten:\n${candidateList}` }
    ],
    maxTokens: 200
  });
}

module.exports = { extractKnowledge, flushSession, generateInitiative, rerankResults, checkDuplicate };
```

### lib/jsonl-parser.js

```javascript
// lib/jsonl-parser.js – Robust OpenClaw JSONL parser
// Handles multiple formats:
//   Format A (actual OpenClaw): {type: "message", message: {role: "user", content: [...]}}
//   Format B (simple/legacy):   {role: "user", content: "..."}
//   Format C (timestamped):     {type: "message", timestamp: ..., message: {role, content}}
// Also handles session metadata lines: {type: "session", ...}, {type: "tool_use", ...} etc.

/**
 * Parse a single JSONL line and extract role + text content.
 * Returns {role, content} or null if not a user/assistant message.
 */
function parseLine(line) {
  if (!line || !line.trim()) return null;

  let parsed;
  try {
    parsed = JSON.parse(line);
  } catch {
    return null;
  }

  // Extract the actual message object (could be nested or flat)
  const msg = parsed.message || parsed;

  // Only care about user and assistant messages
  const role = msg.role;
  if (role !== 'user' && role !== 'assistant') return null;

  // Extract text content (handles string, array of objects, array of strings)
  const content = extractText(msg.content);
  if (!content || content.length < 10) return null;

  return { role, content };
}

/**
 * Extract text from various content formats:
 *   - String: "hello"
 *   - Array of objects: [{type: "text", text: "hello"}, {type: "image", ...}]
 *   - Array of strings: ["hello", "world"]
 *   - Object with text: {type: "text", text: "hello"}
 */
function extractText(content) {
  if (!content) return '';

  if (typeof content === 'string') return content.trim();

  if (Array.isArray(content)) {
    return content
      .map(item => {
        if (typeof item === 'string') return item;
        if (typeof item === 'object' && item) {
          // Skip non-text content (images, tool_use, tool_result etc.)
          if (item.type && item.type !== 'text') return '';
          return item.text || item.content || '';
        }
        return '';
      })
      .filter(t => t.length > 0)
      .join(' ')
      .trim();
  }

  if (typeof content === 'object') {
    return content.text || content.content || '';
  }

  return String(content);
}

/**
 * Parse entire JSONL content (string with newlines) into formatted messages.
 * Returns array of "[role]: content" strings.
 */
function parseJSONL(rawContent) {
  const lines = rawContent.split('\n').filter(l => l.trim());
  const messages = [];

  for (const line of lines) {
    const result = parseLine(line);
    if (result) {
      messages.push(`[${result.role}]: ${result.content}`);
    }
  }

  return messages;
}

module.exports = { parseLine, extractText, parseJSONL };
```

### lib/llm.js

```javascript
// lib/llm.js – OpenRouter API abstraction
// All model calls go through here. Zero local models.
const { getConfig } = require('./db');

async function chat({ role, messages, json = false, maxTokens = 2000 }) {
  const config = getConfig();
  const modelConfig = config.models[role];
  if (!modelConfig) throw new Error(`Unknown model role: ${role}`);

  const model = modelConfig.model;
  const apiKey = config.openrouter.apiKey;
  const baseUrl = config.openrouter.baseUrl;

  if (!apiKey || apiKey.includes('YOUR_KEY') || apiKey.includes('DEIN_KEY') || apiKey.length < 20) {
    throw new Error('OpenRouter API key not configured. Edit config.json.');
  }

  const body = {
    model,
    messages,
    max_tokens: maxTokens,
    temperature: role === 'initiative' ? 0.7 : 0.3,
  };

  if (json) {
    body.response_format = { type: 'json_object' };
  }

  let lastError = null;
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const res = await fetch(`${baseUrl}/chat/completions`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${apiKey}`,
          'Content-Type': 'application/json',
          'HTTP-Referer': 'https://github.com/Emphaiser/secondmind',
          'X-Title': 'SecondMind Skill'
        },
        body: JSON.stringify(body)
      });

      if (!res.ok) {
        const errText = await res.text();
        // Rate limit → wait and retry
        if (res.status === 429) {
          const wait = (attempt + 1) * 5000;
          console.log(`[LLM] Rate limited, waiting ${wait/1000}s...`);
          await sleep(wait);
          continue;
        }
        throw new Error(`OpenRouter ${res.status}: ${errText}`);
      }

      const data = await res.json();
      const content = data.choices?.[0]?.message?.content;
      if (!content) throw new Error('Empty response from OpenRouter');

      // Log usage for cost tracking
      if (data.usage) {
        const usage = data.usage;
        console.log(`[LLM] ${role} (${model}): ${usage.prompt_tokens}in/${usage.completion_tokens}out`);
      }

      return content;
    } catch (err) {
      lastError = err;
      if (attempt < 2) {
        console.log(`[LLM] Attempt ${attempt + 1} failed: ${err.message}. Retrying...`);
        await sleep(2000 * (attempt + 1));
      }
    }
  }
  throw lastError;
}

// Convenience: Chat expecting JSON response, parse it (with repair fallback)
async function chatJSON({ role, messages, maxTokens = 2000 }) {
  const content = await chat({ role, messages, json: true, maxTokens });
  try {
    const cleaned = content.replace(/^```json?\s*/i, '').replace(/\s*```$/i, '').trim();
    return JSON.parse(cleaned);
  } catch (firstErr) {
    // Repair attempt: ask the cheapest model to fix the JSON
    console.warn('[LLM] JSON parse failed, attempting repair...');
    try {
      const repaired = await chat({
        role: 'extraction', // cheapest model
        messages: [{ role: 'user', content: `Fix this broken JSON. Return ONLY valid JSON, nothing else:\n${content.slice(0, 3000)}` }],
        json: true,
        maxTokens: maxTokens
      });
      const cleanRepair = repaired.replace(/^```json?\s*/i, '').replace(/\s*```$/i, '').trim();
      return JSON.parse(cleanRepair);
    } catch {
      console.error('[LLM] JSON repair also failed:', content.slice(0, 200));
      throw new Error(`JSON parse error: ${firstErr.message}`);
    }
  }
}

function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

module.exports = { chat, chatJSON };
```

### lib/notifier.js

```javascript
const https = require('https');
const { getConfig, getState, updateState } = require('./db');

async function notifyProposals(proposals) {
  const config = getConfig();
  if (!config.notifications?.enabled) return;

  // Mute check
  const muteUntil = getState('mute_until');
  if (muteUntil && new Date(muteUntil) > new Date()) {
    console.log(`[NOTIFY] Muted until ${muteUntil}. Skipping.`);
    return;
  }

  const channel = config.notifications.channel || 'telegram';
  const text = formatProposals(proposals);

  // Save digest IDs for NL-feedback
  updateState('last_digest_ids', JSON.stringify(proposals.map(p => p.id)));
  updateState('last_digest_at', new Date().toISOString());

  if (channel === 'telegram') await sendTelegram(text, config);
  else if (channel === 'discord') await sendDiscord(text, config);
}

function formatProposals(proposals) {
  const eff = { quick:'⚡', medium:'🔧', large:'🏗️' };
  const cat = { automation:'🤖', project:'📦', tool:'🔨', optimization:'⚡', fix:'🔧', social:'🎭', follow_up:'📌', learning:'📚' };
  let t = '🧠 *Hey, mir ist was aufgefallen:*\n\n';
  for (const p of proposals) {
    const effort = p.effort_estimate || p.effort || 'medium';
    const type = p.type || 'optimization';
    const followUp = p.follow_up || p.reasoning || '';
    t += `${cat[type]||'💡'} *${p.title}*\n${p.description}`;
    if (followUp) t += `\n💬 _${followUp}_`;
    t += `\n${eff[effort]||''} ${effort} | #${p.id}\n\n`;
  }
  t += '_/accept <ID...> | /reject <ID...> | /drop <ID...>_';
  return t;
}

async function sendTelegram(text, config) {
  const token = config.notifications?.telegram?.botToken;
  const chatId = config.notifications?.telegram?.chatId;
  if (!token || !chatId) { console.warn('⚠️  Telegram not configured'); return; }
  const body = JSON.stringify({ chat_id: chatId, text, parse_mode: 'Markdown', disable_web_page_preview: true });
  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: 'api.telegram.org', path: `/bot${token}/sendMessage`, method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(body) }
    }, (res) => {
      let d=''; res.on('data', c=>d+=c); res.on('end', () => {
        const j=JSON.parse(d); j.ok ? (console.log('✅ Telegram sent'), resolve()) : (console.error('❌ Telegram:', j.description), reject(new Error(j.description)));
      });
    });
    req.on('error', reject); req.write(body); req.end();
  });
}

async function sendDiscord(text, config) {
  const url = config.notifications?.discord?.webhookUrl;
  if (!url) { console.warn('⚠️  Discord webhook not configured'); return; }
  const u = new URL(url);
  const body = JSON.stringify({ content: text.replace(/\*/g, '**') });
  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: u.hostname, path: u.pathname, method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(body) }
    }, (res) => {
      let d=''; res.on('data', c=>d+=c); res.on('end', () => {
        (res.statusCode===204||res.statusCode===200) ? (console.log('✅ Discord sent'), resolve()) : reject(new Error(`Discord: ${res.statusCode}`));
      });
    });
    req.on('error', reject); req.write(body); req.end();
  });
}

async function notifyNudges(nudges) {
  const config = getConfig();
  if (!config.notifications?.enabled) return;
  if (nudges.length === 0) return;

  // Mute check
  const muteUntil = getState('mute_until');
  if (muteUntil && new Date(muteUntil) > new Date()) return;

  let t = '🔔 *Hey, kurze Erinnerung:*\n\n';
  for (const n of nudges) {
    t += `📌 *#${n.id} ${n.title}*\n`;
    if (n.message) t += `${n.message}\n`;
    t += `_/accept ${n.id} | /drop ${n.id}_\n\n`;
  }

  const channel = config.notifications.channel || 'telegram';
  if (channel === 'telegram') await sendTelegram(t, config);
  else if (channel === 'discord') await sendDiscord(t, config);
}

module.exports = { notifyProposals, notifyNudges };
```

### lib/search.js

```javascript
// lib/search.js – Hybrid search: FTS5 keyword + LLM reranking
const { getDb } = require('./db');
const { rerankResults } = require('./extractor');

async function search(query, { limit = 10, rerank = true, tier = 'all' } = {}) {
  const db = getDb();
  let results = [];

  if (tier === 'all' || tier === 'midterm') {
    try {
      const midterm = db.prepare(`
        SELECT ke.*, 'midterm' as tier, rank
        FROM knowledge_fts fts
        JOIN knowledge_entries ke ON ke.id = fts.rowid
        WHERE knowledge_fts MATCH ?
        ORDER BY rank LIMIT ?
      `).all(ftsEscape(query), limit);
      results.push(...midterm);
    } catch { /* empty FTS table */ }
  }

  if (tier === 'all' || tier === 'longterm') {
    try {
      const longterm = db.prepare(`
        SELECT la.*, 'longterm' as tier, rank
        FROM longterm_fts fts
        JOIN longterm_archive la ON la.id = fts.rowid
        WHERE longterm_fts MATCH ?
        ORDER BY rank LIMIT ?
      `).all(ftsEscape(query), limit);
      results.push(...longterm);
    } catch { /* empty FTS table */ }
  }

  // Deduplicate
  const seen = new Set();
  results = results.filter(r => {
    const key = r.knowledge_id ? `k-${r.knowledge_id}` : `${r.tier}-${r.id}`;
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });

  // LLM semantic reranking
  if (rerank && results.length > 3) {
    results = await rerankResults(query, results);
  }

  return results.slice(0, limit);
}

function ftsEscape(query) {
  return query
    .replace(/[^\w\säöüÄÖÜß-]/g, ' ')
    .split(/\s+/)
    .filter(w => w.length > 1)
    .map(w => `"${w}"`)
    .join(' OR ');
}

function findSimilarEntry(db, entry) {
  const exact = db.prepare(
    'SELECT * FROM knowledge_entries WHERE title = ? AND status != ?'
  ).get(entry.title, 'obsolete');
  if (exact) return exact;

  const searchTerms = [entry.title, ...(entry.tags || [])].join(' ');
  try {
    const fuzzy = db.prepare(`
      SELECT ke.*, rank FROM knowledge_fts fts
      JOIN knowledge_entries ke ON ke.id = fts.rowid
      WHERE knowledge_fts MATCH ? AND ke.category = ?
      ORDER BY rank LIMIT 1
    `).get(ftsEscape(searchTerms), entry.category);
    if (fuzzy && fuzzy.rank > -5) return fuzzy;
  } catch {}
  return null;
}

module.exports = { search, findSimilarEntry, ftsEscape };
```

### lib/sessions.js

```javascript
// lib/sessions.js – Robust OpenClaw sessions.json parser
// Handles multiple possible formats since the structure isn't documented precisely.
const path = require('path');
const fs = require('fs');
const os = require('os');
const { getConfig } = require('./db');

/**
 * Get the sessions directory path (resolved ~)
 * Auto-discovers: checks configured path first, then sessions/ subdirectory
 */
function getSessionsDir() {
  const config = getConfig();
  const configured = config.openclaw.sessionsDir.replace(/^~/, os.homedir());

  // Check if JSONL files exist at configured path
  if (hasJsonlFiles(configured)) return configured;

  // Auto-discover: check sessions/ subdirectory
  const withSub = path.join(configured, 'sessions');
  if (hasJsonlFiles(withSub)) return withSub;

  // Check parent (in case user pointed to sessions/ but JSONLs are one level up)
  const parent = path.dirname(configured);
  if (parent !== configured && hasJsonlFiles(parent)) return parent;

  // Also try: ~/.openclaw/agents/<agentId>/sessions/
  const agentId = config.openclaw.agentId || 'main';
  const agentSessions = path.join(os.homedir(), '.openclaw', 'agents', agentId, 'sessions');
  if (hasJsonlFiles(agentSessions)) return agentSessions;

  // Fallback: return configured path (will fail gracefully in callers)
  return configured;
}

function hasJsonlFiles(dir) {
  try {
    if (!fs.existsSync(dir)) return false;
    return fs.readdirSync(dir).some(f => f.endsWith('.jsonl'));
  } catch { return false; }
}

/**
 * Parse sessions.json robustly – handles all known/possible formats:
 *   - Array of objects: [{id: "abc", ...}, ...]
 *   - Array of strings: ["abc", "def"]
 *   - Object with channel keys: {":main": {sessionId: "abc"}, "telegram:topic:123": {...}}
 *   - Object with session IDs as keys: {"abc-def-123": {...}}
 *   - Single string (just the ID)
 *
 * Returns: Array of {sessionId, channel} objects, newest/main first
 */
function parseSessionsJson(sessionsDir) {
  const jsonPath = path.join(sessionsDir, 'sessions.json');
  if (!fs.existsSync(jsonPath)) return [];

  let raw;
  try {
    raw = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
  } catch {
    return [];
  }

  const results = [];

  if (typeof raw === 'string') {
    // Single session ID string
    results.push({ sessionId: raw, channel: 'default' });

  } else if (Array.isArray(raw)) {
    for (const item of raw) {
      if (typeof item === 'string') {
        results.push({ sessionId: item, channel: 'default' });
      } else if (typeof item === 'object' && item) {
        const sid = item.id || item.sessionId || item.session_id;
        if (sid) results.push({ sessionId: sid, channel: item.channel || 'default' });
      }
    }

  } else if (typeof raw === 'object' && raw) {
    // Object form – keys could be channel names OR session IDs
    for (const [key, value] of Object.entries(raw)) {
      if (typeof value === 'object' && value) {
        // Key is probably channel (":main", "telegram:topic:123")
        const sid = value.id || value.sessionId || value.session_id;
        if (sid) {
          results.push({ sessionId: sid, channel: key });
        } else if (looksLikeSessionId(key)) {
          // Key IS the session ID, value is metadata
          results.push({ sessionId: key, channel: value.channel || 'default' });
        }
      } else if (typeof value === 'string') {
        // {channel: sessionId} or {sessionId: status}
        if (looksLikeSessionId(value)) {
          results.push({ sessionId: value, channel: key });
        } else if (looksLikeSessionId(key)) {
          results.push({ sessionId: key, channel: 'default' });
        }
      }
    }
  }

  // Deduplicate by sessionId
  const seen = new Set();
  return results.filter(r => {
    if (!r.sessionId || seen.has(r.sessionId)) return false;
    seen.add(r.sessionId);
    return true;
  });
}

/**
 * Heuristic: Does this string look like a session ID?
 * UUIDs, hex strings, or similar patterns (not channel names like ":main")
 */
function looksLikeSessionId(s) {
  if (!s || typeof s !== 'string') return false;
  if (s.startsWith(':') || s.startsWith('telegram:') || s.startsWith('discord:')) return false;
  // UUID-ish or hex-ish (at least 8 chars, contains digits)
  return s.length >= 8 && /[0-9a-f-]{8,}/i.test(s);
}

/**
 * Get all active session IDs (convenience)
 */
function getActiveSessions(sessionsDir) {
  return parseSessionsJson(sessionsDir || getSessionsDir());
}

/**
 * Get the "current" / most likely active session
 * Prefers :main channel, falls back to first entry
 */
function getCurrentSession(sessionsDir) {
  const sessions = getActiveSessions(sessionsDir);
  if (sessions.length === 0) return null;
  // Prefer main channel
  const main = sessions.find(s =>
    s.channel === 'default' || s.channel === ':main' || s.channel === 'main'
  );
  return main || sessions[0];
}

/**
 * Fallback: Scan JSONL files to find most recently modified session
 * Used when sessions.json is missing or unparseable
 */
function getMostRecentSession(sessionsDir) {
  const dir = sessionsDir || getSessionsDir();
  if (!fs.existsSync(dir)) return null;

  const files = fs.readdirSync(dir)
    .filter(f => f.endsWith('.jsonl'))
    .map(f => ({
      name: f,
      sessionId: f.replace('.jsonl', '').split('-topic-')[0],
      mtime: fs.statSync(path.join(dir, f)).mtimeMs
    }))
    .sort((a, b) => b.mtime - a.mtime);

  return files.length > 0 ? { sessionId: files[0].sessionId, channel: 'default' } : null;
}

module.exports = {
  getSessionsDir, parseSessionsJson, getActiveSessions,
  getCurrentSession, getMostRecentSession, looksLikeSessionId
};
```

### package.json

```json
{
  "name": "secondmind",
  "version": "1.4.0",
  "description": "Autonomous three-tier AI memory with proactive initiative & social intelligence for OpenClaw agents",
  "author": "Emphaiser",
  "license": "MIT",
  "homepage": "https://github.com/Emphaiser/secondmind",
  "repository": {
    "type": "git",
    "url": "https://github.com/Emphaiser/secondmind.git"
  },
  "keywords": ["ai", "memory", "openclaw", "autonomous", "proactive", "openrouter", "telegram"],
  "engines": { "node": ">=18.0.0" },
  "scripts": {
    "setup": "node setup.js",
    "ingest": "node scripts/ingest.js",
    "consolidate": "node scripts/consolidate.js",
    "archive": "node scripts/archive.js",
    "initiative": "node scripts/initiative.js",
    "flush": "node scripts/flush.js",
    "watcher": "node scripts/session-watcher.js",
    "status": "node scripts/status.js",
    "search": "node scripts/search.js",
    "proposals": "node scripts/proposals.js",
    "feedback": "node scripts/feedback.js",
    "bot": "node scripts/telegram-bot.js"
  },
  "dependencies": {
    "better-sqlite3": "^11.7.0",
    "glob": "^11.0.0"
  }
}
```

### scripts/archive.js

```javascript
#!/usr/bin/env node
// scripts/archive.js – Mid-term → Long-term archival
// Moves mature knowledge entries to permanent longterm storage
const { getDb, acquireLock, releaseLock, updateState } = require('../lib/db');

async function archive() {
  if (!acquireLock('archive')) return;

  try {
    const db = getDb();

    // Archive entries that are: mentioned 2+ times OR older than 7 days
    const entries = db.prepare(`
      SELECT * FROM knowledge_entries
      WHERE id NOT IN (SELECT knowledge_id FROM longterm_archive WHERE knowledge_id IS NOT NULL)
      AND (update_count >= 2 OR first_seen < datetime('now', '-7 days'))
      AND status != 'obsolete'
    `).all();

    if (entries.length === 0) {
      console.log('[ARCHIVE] Nothing to archive.');
      return;
    }

    const insert = db.prepare(`
      INSERT OR IGNORE INTO longterm_archive
        (knowledge_id, category, title, summary, details, tags, relevance_score)
      VALUES (?, ?, ?, ?, ?, ?, ?)
    `);

    const transaction = db.transaction(() => {
      for (const e of entries) {
        insert.run(
          e.id, e.category, e.title, e.summary,
          e.details, e.tags, e.update_count
        );
      }
    });

    transaction();
    updateState('last_archive');
    console.log(`[ARCHIVE] Archived ${entries.length} entries to longterm.`);
  } finally {
    releaseLock('archive');
  }
}

archive().catch(err => {
  console.error('[ARCHIVE] Fatal:', err.message);
  releaseLock('archive');
  process.exit(1);
});
```

### scripts/consolidate.js

```javascript
#!/usr/bin/env node
// scripts/consolidate.js – Short-term → Mid-term knowledge + social intelligence
// Extracts structured knowledge AND emotional context from raw chats
const { getDb, getConfig, acquireLock, releaseLock, estimateTokens, updateState } = require('../lib/db');
const { extractKnowledge } = require('../lib/extractor');
const { findSimilarEntry } = require('../lib/search');

async function consolidate() {
  if (!acquireLock('consolidate')) return;

  try {
    const config = getConfig();
    const db = getDb();
    const minTokens = config.initiative?.minTokensForProcessing || 200;

    const pending = db.prepare(
      'SELECT * FROM shortterm_buffer WHERE processed = 0 ORDER BY ingested_at'
    ).all();

    if (pending.length === 0) {
      console.log('[CONSOLIDATE] Nothing to process.');
      return;
    }

    console.log(`[CONSOLIDATE] Processing ${pending.length} buffer entries...`);

    const batches = batchByTokens(pending, 4000);

    // Prepared statements
    const insertKnowledge = db.prepare(`
      INSERT INTO knowledge_entries (category, title, summary, details, tags, status, source_ref)
      VALUES (?, ?, ?, ?, ?, ?, ?)
    `);
    const updateKnowledge = db.prepare(`
      UPDATE knowledge_entries
      SET summary = ?, details = COALESCE(?, details), tags = ?,
          last_updated = datetime('now'), update_count = update_count + 1
      WHERE id = ?
    `);
    const insertEmotion = db.prepare(`
      INSERT INTO social_context (person, mood, intensity, trigger_text, topic_ref, session_id)
      VALUES (?, ?, ?, ?, ?, ?)
    `);
    const insertEvent = db.prepare(`
      INSERT OR IGNORE INTO social_events (person, event_type, description, event_date, source_ref)
      VALUES (?, ?, ?, ?, ?)
    `);
    const markProcessed = db.prepare(
      'UPDATE shortterm_buffer SET processed = 1 WHERE id = ?'
    );

    let stats = { newKnowledge: 0, merged: 0, emotions: 0, events: 0 };

    for (const batch of batches) {
      const content = batch.items.map(b => b.raw_content).join('\n\n---\n\n');
      const tokens = estimateTokens(content);

      if (tokens < minTokens) {
        batch.items.forEach(b => markProcessed.run(b.id));
        continue;
      }

      console.log(`[CONSOLIDATE] Extracting from ${batch.items.length} entries (${tokens} tokens)...`);

      try {
        const result = await extractKnowledge(content);

        // Normalize: handle array, {knowledge,emotions,events}, or single object
        let knowledge, emotions, events;
        if (Array.isArray(result)) {
          knowledge = result;
          emotions = [];
          events = [];
        } else if (result && typeof result === 'object') {
          const k = result.knowledge || [];
          knowledge = Array.isArray(k) ? k : (k.title ? [k] : []);
          const e = result.emotions || [];
          emotions = Array.isArray(e) ? e : (e.mood ? [e] : []);
          const ev = result.events || [];
          events = Array.isArray(ev) ? ev : (ev.person ? [ev] : []);
        } else {
          knowledge = []; emotions = []; events = [];
        }

        const transaction = db.transaction(() => {
          // 1. Process knowledge entries
          for (const entry of knowledge) {
            if (!entry.title || !entry.summary || !entry.category) continue;

            const existing = findSimilarEntry(db, entry);
            if (existing) {
              const mergedTags = mergeTags(existing.tags, entry.tags);
              updateKnowledge.run(entry.summary, entry.details || null, JSON.stringify(mergedTags), existing.id);
              stats.merged++;
            } else {
              insertKnowledge.run(
                entry.category, entry.title, entry.summary,
                entry.details || null, JSON.stringify(entry.tags || []),
                entry.status || 'active', batch.items[0].session_id
              );
              stats.newKnowledge++;
            }
          }

          // 2. Process emotions (Soziale Intelligenz)
          for (const emo of emotions) {
            if (!emo.mood) continue;
            insertEmotion.run(
              emo.person || 'self',
              emo.mood,
              emo.intensity || 0.5,
              emo.trigger || null,
              emo.topic_ref || null,
              batch.items[0].session_id
            );
            stats.emotions++;
          }

          // 3. Process events
          for (const evt of events) {
            if (!evt.person || !evt.type) continue;
            insertEvent.run(
              evt.person, evt.type,
              evt.description || null,
              evt.date || null,
              batch.items[0].session_id
            );
            stats.events++;
          }
        });

        transaction();

      } catch (err) {
        console.error('[CONSOLIDATE] LLM extraction failed:', err.message);
      }

      batch.items.forEach(b => markProcessed.run(b.id));
    }

    // Cleanup old processed entries
    const cleaned = db.prepare(`
      DELETE FROM shortterm_buffer
      WHERE processed = 1 AND ingested_at < datetime('now', '-48 hours')
    `).run();

    updateState('last_consolidate');
    console.log(`[CONSOLIDATE] Done. Knowledge: ${stats.newKnowledge} new, ${stats.merged} merged. Emotions: ${stats.emotions}. Events: ${stats.events}. Cleaned: ${cleaned.changes}`);

  } finally {
    releaseLock('consolidate');
  }
}

function batchByTokens(items, maxTokens) {
  const batches = [];
  let current = { items: [], tokens: 0 };
  for (const item of items) {
    const t = item.token_count || estimateTokens(item.raw_content);
    if (current.tokens + t > maxTokens && current.items.length > 0) {
      batches.push(current);
      current = { items: [], tokens: 0 };
    }
    current.items.push(item);
    current.tokens += t;
  }
  if (current.items.length > 0) batches.push(current);
  return batches;
}

function mergeTags(existingJson, newTags) {
  let existing = [];
  try { existing = JSON.parse(existingJson || '[]'); } catch {}
  return [...new Set([...existing, ...(newTags || [])])];
}

consolidate().catch(err => {
  console.error('[CONSOLIDATE] Fatal:', err.message);
  releaseLock('consolidate');
  process.exit(1);
});
```

### scripts/feedback.js

```javascript
#!/usr/bin/env node
// scripts/feedback.js – Bulk feedback: accept/reject/defer/drop/mute
// v1.3.0: Multi-ID, /drop (dead), /mute, bulk transactions, event logging
const { getDb, logProposalEvent, updateState, getState, createProjectFromProposal, archiveKnowledgeForProposal } = require('../lib/db');

const STATUS_MAP = {
  accept: 'accepted', reject: 'rejected', defer: 'deferred',
  complete: 'completed', start: 'in_progress', drop: 'dead',
};

const ICONS = {
  accepted: '✅', rejected: '❌', deferred: '⏸️',
  completed: '🏁', in_progress: '🔄', dead: '💀',
};

function main() {
  const args = process.argv.slice(2);
  if (args.length === 0) {
    printUsage();
    return;
  }

  const action = args[0].toLowerCase();

  // === /mute ===
  if (action === 'mute') {
    return handleMute(args[1]);
  }
  if (action === 'unmute') {
    return handleUnmute();
  }

  const newStatus = STATUS_MAP[action];
  if (!newStatus) {
    console.log(`❌ Unknown action: ${action}`);
    printUsage();
    return;
  }

  const db = getDb();
  const rest = args.slice(1);

  // === /accept all | /drop all older_than 14d ===
  if (rest[0]?.toLowerCase() === 'all') {
    return handleAll(db, newStatus, rest.slice(1));
  }

  // === Parse IDs and optional comment ===
  const { ids, comment } = parseIdsAndComment(rest);

  if (ids.length === 0) {
    console.log(`❌ No valid IDs given.`);
    printUsage();
    return;
  }

  // === Bulk execute ===
  executeBulk(db, ids, newStatus, comment);
}

/**
 * Parse mixed ID + comment input.
 * "1 3 5" → ids=[1,3,5], comment=null
 * "3 gute idee" → ids=[3], comment="gute idee"
 * "1,3,5 mach mal" → ids=[1,3,5], comment="mach mal"
 */
function parseIdsAndComment(args) {
  const ids = [];
  const commentParts = [];
  let doneWithIds = false;

  for (const arg of args) {
    if (doneWithIds) {
      commentParts.push(arg);
      continue;
    }
    // Strip # prefix, split by comma
    const parts = arg.replace(/#/g, '').split(',').map(s => s.trim()).filter(Boolean);
    let allNumeric = true;
    for (const p of parts) {
      if (/^\d+$/.test(p)) {
        ids.push(parseInt(p));
      } else {
        allNumeric = false;
        commentParts.push(arg);
        break;
      }
    }
    if (!allNumeric) doneWithIds = true;
  }

  return {
    ids,
    comment: commentParts.length > 0 ? commentParts.join(' ') : null,
  };
}

/**
 * Execute bulk feedback in a transaction with event logging.
 */
function executeBulk(db, ids, newStatus, comment) {
  const update = db.prepare(`
    UPDATE proposals SET status = ?, user_feedback = ?, resolved_at = datetime('now')
    WHERE id = ?
  `);
  const selectOne = db.prepare('SELECT * FROM proposals WHERE id = ?');

  const results = [];

  const transaction = db.transaction(() => {
    for (const id of ids) {
      const p = selectOne.get(id);
      if (!p) {
        results.push({ id, ok: false, error: 'not found' });
        continue;
      }
      update.run(newStatus, comment, id);
      logProposalEvent(id, newStatus, comment);
      results.push({ id, ok: true, title: p.title, followUp: p.follow_up });
    }
  });

  transaction();

  // Output
  for (const r of results) {
    if (!r.ok) {
      console.log(`❌ #${r.id} nicht gefunden.`);
    } else {
      console.log(`${ICONS[newStatus] || '📝'} #${r.id} "${r.title}" → ${newStatus}`);
      if (newStatus === 'accepted' && r.followUp) {
        console.log(`\n💬 ${r.followUp}`);
      }
    }
  }

  // Auto-create projects for accepted proposals
  if (newStatus === 'accepted') {
    for (const r of results.filter(x => x.ok)) {
      const project = createProjectFromProposal(r.id);
      if (project) {
        console.log(`📦 Project #${project.id} "${r.title}" created`);
      }
    }
  }

  // Auto-complete projects when proposal is completed
  if (newStatus === 'completed') {
    const { completeProject } = require('../lib/db');
    for (const r of results.filter(x => x.ok)) {
      const project = completeProject(r.id);
      if (project) {
        console.log(`🏁 Project "${project.title}" completed`);
      }
    }
  }

  // On /drop: archive related knowledge entries so they don't keep generating proposals
  if (newStatus === 'dead') {
    for (const r of results.filter(x => x.ok)) {
      const archived = archiveKnowledgeForProposal(r.id);
      if (archived > 0) {
        console.log(`🗄️  ${archived} knowledge entry/entries archived for "${r.title}"`);
      }
    }
  }

  const okCount = results.filter(r => r.ok).length;
  if (ids.length > 1) {
    console.log(`\n📊 ${okCount}/${ids.length} Proposals → ${newStatus}`);
  }

  // Update throttle based on feedback pattern
  updateThrottle(db, newStatus);
}

/**
 * Handle "all" variants: /accept all, /drop all older_than 14d
 */
function handleAll(db, newStatus, extraArgs) {
  let where = "status = 'proposed'";
  let label = 'alle offenen';

  // Parse older_than filter
  if (extraArgs[0]?.toLowerCase() === 'older_than' && extraArgs[1]) {
    const days = parseDuration(extraArgs[1]);
    if (days) {
      where += ` AND proposed_at < datetime('now', '-${days} days')`;
      label = `alle > ${days} Tage alten`;
    }
  }

  const proposals = db.prepare(`SELECT id FROM proposals WHERE ${where}`).all();
  if (proposals.length === 0) {
    console.log(`Keine Proposals gefunden (${label}).`);
    return;
  }

  const ids = proposals.map(p => p.id);
  console.log(`${label}: ${ids.length} Proposals → ${newStatus}`);
  executeBulk(db, ids, newStatus, `bulk: ${label}`);
}

/**
 * /mute 1d | 1w | 2h
 */
function handleMute(duration) {
  if (!duration) {
    console.log('❌ Format: mute <duration> (z.B. 1d, 1w, 2h)');
    return;
  }
  const hours = parseDurationHours(duration);
  if (!hours) {
    console.log(`❌ Unbekannte Dauer: ${duration}. Nutze z.B. 1d, 1w, 2h`);
    return;
  }
  const until = new Date(Date.now() + hours * 3600000);
  updateState('mute_until', until.toISOString());
  console.log(`🔇 Muted bis ${until.toLocaleDateString('de-DE')} ${until.toLocaleTimeString('de-DE')}`);
}

function handleUnmute() {
  updateState('mute_until', null);
  console.log('🔊 Unmuted. Notifications sind wieder aktiv.');
}

/**
 * Auto-throttle: Track rejection streaks, adjust maxProposals.
 */
function updateThrottle(db, lastAction) {
  const streak = getState('rejection_streak') || '0';
  let count = parseInt(streak);

  if (['rejected', 'dead'].includes(lastAction)) {
    count++;
  } else if (lastAction === 'accepted') {
    count = Math.max(0, count - 2); // Acceptance reduces streak faster
  }

  updateState('rejection_streak', String(count));

  if (count >= 5) {
    updateState('proposal_throttle', '1');
    console.log('⚡ Auto-Drosselung: Zu viele Ablehnungen → max 1 Vorschlag pro Run');
  } else if (count === 0) {
    const current = getState('proposal_throttle');
    if (current === '1') {
      updateState('proposal_throttle', null);
      console.log('⚡ Drosselung aufgehoben → zurück auf Normal');
    }
  }
}

/**
 * Parse duration string to days: "14d" → 14, "2w" → 14
 */
function parseDuration(str) {
  const m = str.match(/^(\d+)([dwmh]?)$/i);
  if (!m) return null;
  const n = parseInt(m[1]);
  switch ((m[2] || 'd').toLowerCase()) {
    case 'h': return Math.max(1, Math.round(n / 24));
    case 'd': return n;
    case 'w': return n * 7;
    case 'm': return n * 30;
    default: return n;
  }
}

/**
 * Parse duration string to hours: "1d" → 24, "1w" → 168
 */
function parseDurationHours(str) {
  const m = str.match(/^(\d+)([dwmh]?)$/i);
  if (!m) return null;
  const n = parseInt(m[1]);
  switch ((m[2] || 'h').toLowerCase()) {
    case 'h': return n;
    case 'd': return n * 24;
    case 'w': return n * 168;
    case 'm': return n * 720;
    default: return n;
  }
}

function printUsage() {
  console.log(`Usage: node feedback.js <action> <ids...> [comment]

Actions:
  accept <id...>              Accept proposals
  reject <id...>              Reject proposals
  defer  <id...>              Defer proposals
  drop   <id...>              Kill proposals forever
  complete <id...>            Mark as completed
  start  <id...>              Mark as in_progress

Bulk:
  accept all                  Accept all open proposals
  drop all older_than 14d     Kill all proposals older than 14 days

Mute:
  mute 1d|1w|2h               Pause all notifications
  unmute                       Resume notifications

Examples:
  node feedback.js accept 1 3 5
  node feedback.js reject 2 4 nicht relevant
  node feedback.js drop all older_than 14d
  node feedback.js mute 1w`);
}

main();
```

### scripts/flush.js

```javascript
#!/usr/bin/env node
// scripts/flush.js – Pre-reset session capture (Layer 1: Skill Hook)
const path = require('path');
const fs = require('fs');
const { getDb, getConfig, estimateTokens } = require('../lib/db');
const { flushSession } = require('../lib/extractor');
const { getSessionsDir, getCurrentSession, getMostRecentSession } = require('../lib/sessions');
const { parseJSONL } = require('../lib/jsonl-parser');

async function flush() {
  const config = getConfig();
  const db = getDb();
  const sessionsDir = getSessionsDir();

  // Find current active session (robust parsing)
  let current = getCurrentSession(sessionsDir);
  if (!current) {
    current = getMostRecentSession(sessionsDir);
  }

  if (!current) {
    console.log('💾 No active session found.');
    return;
  }

  const { sessionId } = current;

  // Check if already flushed
  const existing = db.prepare(
    'SELECT id FROM shortterm_buffer WHERE session_id = ? AND is_complete = 1'
  ).get(sessionId);

  if (existing) {
    console.log('💾 Session already archived.');
    return;
  }

  // Read session JSONL
  const jsonlPath = path.join(sessionsDir, `${sessionId}.jsonl`);
  if (!fs.existsSync(jsonlPath)) {
    console.log('💾 Session file not found.');
    return;
  }

  const rawContent = fs.readFileSync(jsonlPath, 'utf8');
  const messages = parseJSONL(rawContent);

  if (messages.length === 0) {
    console.log('💾 Empty session.');
    return;
  }

  const content = messages.join('\n\n');
  const tokens = estimateTokens(content);

  // For short sessions, save raw. For long ones, use LLM summary.
  let saveContent = content;
  if (tokens > 2000) {
    try {
      const summary = await flushSession(content);
      saveContent = JSON.stringify(summary);
      console.log(`💾 Session summarized (${tokens} → ~${estimateTokens(saveContent)} tokens)`);
    } catch (err) {
      console.log(`💾 Summary failed, saving raw: ${err.message}`);
    }
  }

  db.prepare(`
    INSERT OR IGNORE INTO shortterm_buffer
      (source, session_id, channel, raw_content, token_count, is_complete)
    VALUES (?, ?, ?, ?, ?, 1)
  `).run('skill_hook', sessionId, current.channel || 'default', saveContent, estimateTokens(saveContent));

  console.log(`💾 Session archived. (${sessionId.slice(0, 8)}...)`);
}

flush().catch(err => {
  console.error('💾 Flush error:', err.message);
  process.exit(1);
});
```

### scripts/ingest.js

```javascript
#!/usr/bin/env node
// scripts/ingest.js – Triple-Safety Chat Ingestion (Layer 3: Cron Smart-Diff)
const path = require('path');
const fs = require('fs');
const { getDb, getConfig, acquireLock, releaseLock, estimateTokens, updateState, BASE_DIR } = require('../lib/db');
const { getSessionsDir, getActiveSessions } = require('../lib/sessions');
const { parseJSONL } = require('../lib/jsonl-parser');

async function ingest() {
  if (!acquireLock('ingest')) return;

  try {
    const config = getConfig();
    const db = getDb();
    const sessionsDir = getSessionsDir();

    if (!fs.existsSync(sessionsDir)) {
      console.log(`[INGEST] Sessions dir not found: ${sessionsDir}`);
      return;
    }

    console.log(`[INGEST] Scanning: ${sessionsDir}`);

    // Load state: track byte offsets per file
    const statePath = path.resolve(BASE_DIR, config.paths.stateFile);
    const state = fs.existsSync(statePath)
      ? JSON.parse(fs.readFileSync(statePath, 'utf8'))
      : {};

    // Get currently active session IDs (robust parsing)
    const activeSessions = getActiveSessions(sessionsDir).map(s => s.sessionId);

    // Find all JSONL files
    const files = fs.readdirSync(sessionsDir)
      .filter(f => f.endsWith('.jsonl'))
      .map(f => path.join(sessionsDir, f));

    let totalNew = 0;

    const insertStmt = db.prepare(`
      INSERT OR IGNORE INTO shortterm_buffer
        (source, session_id, channel, raw_content, token_count, is_complete)
      VALUES (?, ?, ?, ?, ?, ?)
    `);

    for (const file of files) {
      const fileName = path.basename(file);
      const sessionId = fileName.replace('.jsonl', '').split('-topic-')[0];
      const channel = fileName.includes('-topic-') ? 'telegram-topic' : 'default';
      const stat = fs.statSync(file);
      const prevBytes = state[fileName]?.bytes || 0;

      if (stat.size <= prevBytes) continue; // No new data

      // Read only new content (delta ingest)
      const fd = fs.openSync(file, 'r');
      const buf = Buffer.alloc(stat.size - prevBytes);
      fs.readSync(fd, buf, 0, buf.length, prevBytes);
      fs.closeSync(fd);

      const newContent = buf.toString('utf8');

      // Use shared parser (handles both OpenClaw format and simple format)
      const messages = parseJSONL(newContent);

      if (messages.length === 0) {
        state[fileName] = { bytes: stat.size, ts: new Date().toISOString() };
        continue;
      }

      const content = messages.join('\n\n');
      const tokens = estimateTokens(content);

      // Session complete = NOT in active sessions list
      const isComplete = !activeSessions.includes(sessionId);

      const result = insertStmt.run(
        'cron_diff', sessionId, channel, content, tokens, isComplete ? 1 : 0
      );

      if (result.changes > 0) {
        totalNew++;
        console.log(`[INGEST] ${isComplete ? '✅' : '📝'} ${sessionId.slice(0, 8)}... ${tokens} tokens (${messages.length} msgs)`);
      }

      state[fileName] = { bytes: stat.size, ts: new Date().toISOString() };
    }

    // Cleanup: remove state entries for deleted files
    for (const f of Object.keys(state)) {
      if (!fs.existsSync(path.join(sessionsDir, f))) {
        delete state[f];
      }
    }

    fs.writeFileSync(statePath, JSON.stringify(state, null, 2));
    updateState('last_ingest');
    console.log(`[INGEST] Done. ${totalNew} new sessions from ${files.length} files.`);
  } finally {
    releaseLock('ingest');
  }
}

ingest().catch(err => {
  console.error('[INGEST] Fatal:', err.message);
  releaseLock('ingest');
  process.exit(1);
});
```

### scripts/initiative.js

```javascript
#!/usr/bin/env node
// scripts/initiative.js – Proactive Initiative Engine v1.3.0
// Features: Archive Retrieval, Dedup Pipeline, Gentle Reminders,
//           Conversation Opener Heuristic, Auto-Throttle, Mute Support
const { getDb, getConfig, acquireLock, releaseLock, updateState, getState, logProposalEvent, getProjects } = require('../lib/db');
const { generateInitiative } = require('../lib/extractor');
const { notifyProposals, notifyNudges } = require('../lib/notifier');
const { dedupCheck, generateTopicHash } = require('../lib/dedup');
const { search } = require('../lib/search');

async function runInitiative() {
  if (!acquireLock('initiative')) return;

  try {
    const db = getDb();
    const config = getConfig();

    // === MUTE CHECK ===
    const muteUntil = getState('mute_until');
    if (muteUntil && new Date(muteUntil) > new Date()) {
      console.log(`[INITIATIVE] Muted until ${muteUntil}. Skipping.`);
      return;
    }

    // === CONVERSATION OPENER HEURISTIC ===
    // Don't pile on if there's already a recent notification
    const recentNotifications = db.prepare(`
      SELECT COUNT(*) as c FROM proposal_events
      WHERE action IN ('proposed', 'nudge')
      AND created_at > datetime('now', '-6 hours')
    `).get();

    if (recentNotifications.c > 0) {
      console.log(`[INITIATIVE] Recent notification exists (${recentNotifications.c}). Checking reminders only.`);
      // Still run reminders, but skip generating new proposals
      await runReminders(db, config);
      return;
    }

    // === KNOWLEDGE CONTEXT ===
    const recentKnowledge = db.prepare(`
      SELECT id, category, title, summary, tags FROM knowledge_entries
      WHERE last_updated > datetime('now', '-24 hours')
      ORDER BY last_updated DESC LIMIT 20
    `).all();

    const openTodos = db.prepare(`
      SELECT id, title, summary, tags FROM knowledge_entries
      WHERE category = 'todo' AND status = 'active' LIMIT 10
    `).all();

    const unresolvedProblems = db.prepare(`
      SELECT id, title, summary, tags FROM knowledge_entries
      WHERE category = 'problem' AND status = 'active' LIMIT 10
    `).all();

    const stalledProjects = db.prepare(`
      SELECT id, title, summary, tags FROM knowledge_entries
      WHERE category = 'project' AND status = 'active'
      AND last_updated < datetime('now', '-3 days') LIMIT 5
    `).all();

    // === SOCIAL INTELLIGENCE CONTEXT ===
    let staleFrustrations = [];
    try {
      staleFrustrations = db.prepare(`
        SELECT person, trigger_text, topic_ref, days_ago, problem_title, problem_status
        FROM v_stale_frustrations
        WHERE days_ago > 3
        LIMIT 5
      `).all();
    } catch { /* View might not exist on first run */ }

    let upcomingEvents = [];
    try {
      upcomingEvents = db.prepare(`
        SELECT person, event_type, description, event_date, days_until
        FROM v_upcoming_events
        LIMIT 5
      `).all();
    } catch { /* View might not exist */ }

    const recentMoods = db.prepare(`
      SELECT mood, COUNT(*) as count, MAX(detected_at) as latest
      FROM social_context
      WHERE detected_at > datetime('now', '-7 days')
      GROUP BY mood ORDER BY count DESC LIMIT 5
    `).all();

    // === PROPOSAL CONTEXT ===
    // Full blacklist: ALL rejected/dead/completed titles (never suggest again)
    const blacklistedTitles = db.prepare(`
      SELECT DISTINCT title FROM proposals
      WHERE status IN ('rejected', 'dead', 'completed')
    `).all().map(r => r.title);

    // Recent proposals (any status) - so LLM knows what's already in pipeline
    const recentProposals = db.prepare(`
      SELECT title, type, status FROM proposals
      WHERE proposed_at > datetime('now', '-30 days')
    `).all();

    const feedbackStats = db.prepare(`
      SELECT
        COUNT(CASE WHEN status='accepted' THEN 1 END) as accepted,
        COUNT(CASE WHEN status='rejected' THEN 1 END) as rejected,
        COUNT(CASE WHEN status='dead' THEN 1 END) as dead,
        GROUP_CONCAT(DISTINCT CASE WHEN status='rejected' THEN type END) as rejected_types
      FROM proposals WHERE proposed_at > datetime('now', '-30 days')
    `).get();

    // Feedback profile by type (learning signal)
    const feedbackProfile = db.prepare(`
      SELECT
        type,
        COUNT(CASE WHEN status='accepted' THEN 1 END) as accepted,
        COUNT(CASE WHEN status IN ('rejected','dead') THEN 1 END) as rejected
      FROM proposals
      WHERE proposed_at > datetime('now', '-30 days')
      GROUP BY type
    `).all();

    if (blacklistedTitles.length > 0) {
      console.log(`[INITIATIVE] 🚫 ${blacklistedTitles.length} blacklisted topic(s)`);
    }

    // === PROJECTS CONTEXT ===
    let activeProjects = [];
    let completedProjects = [];
    try {
      activeProjects = getProjects('active');
      completedProjects = getProjects('completed');
      if (activeProjects.length > 0) {
        console.log(`[INITIATIVE] 📦 ${activeProjects.length} active project(s), ${completedProjects.length} completed`);
      }
    } catch { /* table might not exist yet */ }

    // Skip if no activity at all
    if (recentKnowledge.length === 0 && openTodos.length === 0
        && unresolvedProblems.length === 0 && staleFrustrations.length === 0
        && upcomingEvents.length === 0) {
      console.log('[INITIATIVE] No activity. Skipping.');
      // Still run reminders even without new activity
      await runReminders(db, config);
      return;
    }

    // === ARCHIVE RETRIEVAL ===
    const contextKeywords = [
      ...recentKnowledge.map(k => k.title),
      ...unresolvedProblems.map(p => p.title),
      ...openTodos.map(t => t.title),
      ...stalledProjects.map(p => p.title),
    ].join(' ');

    let archiveContext = [];
    if (contextKeywords.trim()) {
      try {
        const archiveLimit = config.initiative?.archiveRetrievalLimit || 10;
        archiveContext = await search(contextKeywords, {
          limit: archiveLimit,
          rerank: true,
          tier: 'longterm',
        });
        if (archiveContext.length > 0) {
          console.log(`[INITIATIVE] 📚 ${archiveContext.length} archive hit(s) for context`);
        }
      } catch (err) {
        console.warn(`[INITIATIVE] Archive retrieval failed: ${err.message}`);
      }
    }

    console.log('[INITIATIVE] Analyzing...');
    if (staleFrustrations.length > 0)
      console.log(`[INITIATIVE] 🎭 ${staleFrustrations.length} stale frustration(s) detected`);
    if (upcomingEvents.length > 0)
      console.log(`[INITIATIVE] 📅 ${upcomingEvents.length} upcoming event(s)`);

    // === LLM ANALYSIS ===
    const suggestions = await generateInitiative({
      recent: recentKnowledge,
      todos: openTodos,
      problems: unresolvedProblems,
      stalled_projects: stalledProjects,
      stale_frustrations: staleFrustrations,
      upcoming_events: upcomingEvents,
      recent_moods: recentMoods,
      already_proposed: recentProposals,
      blacklisted_titles: blacklistedTitles,
      feedback_stats: feedbackStats,
      feedback_profile: feedbackProfile,
      active_projects: activeProjects.map(p => ({
        id: p.id, title: p.title, description: p.description,
        started_at: p.started_at,
      })),
      completed_projects: completedProjects.map(p => ({
        id: p.id, title: p.title,
        completed_at: p.completed_at,
      })),
      archive_context: archiveContext.map(h => ({
        title: h.title,
        summary: h.summary,
        category: h.category,
        tags: h.tags,
      })),
      current_time: new Date().toISOString(),
    });

    // Normalize: LLM might return single object instead of array
    const proposalList = Array.isArray(suggestions)
      ? suggestions
      : (suggestions && typeof suggestions === 'object' && suggestions.title)
        ? [suggestions]
        : [];

    if (proposalList.length === 0) {
      console.log('[INITIATIVE] No suggestions.');
      await runReminders(db, config);
      return;
    }

    // === AUTO-THROTTLE: Check if we should reduce proposals ===
    const throttle = getState('proposal_throttle');
    const maxProposals = throttle === '1' ? 1 : (config.initiative?.maxProposalsPerRun || 3);

    // === INSERT PROPOSALS (with Dedup Pipeline) ===
    const insertProposal = db.prepare(`
      INSERT INTO proposals (type, title, description, reasoning, follow_up, source_ids, priority, effort_estimate, topic_hash)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    `);

    let inserted = 0;
    const nudgeMessages = [];

    for (const s of proposalList.slice(0, maxProposals)) {
      if (!s.title || !s.description) continue;

      // === HARD BLACKLIST CHECK (safety net if LLM ignores instructions) ===
      const titleLower = s.title.toLowerCase();
      const descLower = (s.description || '').toLowerCase();
      const proposalText = titleLower + ' ' + descLower;

      const isBlacklisted = blacklistedTitles.some(bt => {
        const btLower = bt.toLowerCase();
        // Exact title match
        if (titleLower === btLower) return true;
        // Extract significant words (>3 chars) from blacklisted title
        const btWords = btLower.split(/\s+/).filter(w => w.length > 3);
        if (btWords.length === 0) return false;
        // Count how many blacklisted keywords appear in new proposal (title + description)
        const hits = btWords.filter(w => proposalText.includes(w));
        // If >=50% of blacklisted keywords found → match
        return hits.length >= btWords.length * 0.5;
      });

      if (isBlacklisted) {
        console.log(`[INITIATIVE] 🚫 Blacklist hit: "${s.title}" – skipped`);
        continue;
      }

      // === DEDUP PIPELINE ===
      const dedupResult = await dedupCheck(db, {
        title: s.title,
        description: s.description,
      }, config);

      if (dedupResult.isDuplicate) {
        const icon = dedupResult.method === 'hash' ? '🔗' : '🧠';
        console.log(`[INITIATIVE] ${icon} Dedup (${dedupResult.method}): "${s.title}" → ${dedupResult.action} (matched #${dedupResult.matchedId})`);

        if (dedupResult.action === 'nudge' && dedupResult.message) {
          nudgeMessages.push({
            id: dedupResult.matchedId,
            title: dedupResult.matchedProposal.title,
            message: dedupResult.message,
          });
        }
        continue;
      }

      // === INSERT NEW PROPOSAL ===
      const hash = dedupResult.topicHash || generateTopicHash(s.title, s.description);

      insertProposal.run(
        s.type || 'optimization', s.title, s.description,
        s.reasoning || null, s.follow_up || null,
        JSON.stringify(s.sources || []),
        s.priority || 'medium', s.effort || 'medium',
        hash
      );

      // Log event
      const newId = db.prepare('SELECT last_insert_rowid() as id').get().id;
      logProposalEvent(newId, 'proposed', null);

      inserted++;

      const icon = s.type === 'social' ? '🎭' : s.type === 'follow_up' ? '📚' : '💡';
      console.log(`[INITIATIVE] ${icon} ${s.priority?.toUpperCase()}: ${s.title}`);
    }

    updateState('last_initiative');
    console.log(`[INITIATIVE] Done. ${inserted} new proposal(s), ${nudgeMessages.length} nudge(s).`);

    // === SEND NOTIFICATIONS ===
    if (inserted > 0) {
      const newProposals = db.prepare(
        "SELECT * FROM proposals ORDER BY proposed_at DESC LIMIT ?"
      ).all(inserted);
      try {
        await notifyProposals(newProposals);
      } catch (err) {
        console.error(`[INITIATIVE] Notification failed: ${err.message}`);
      }
    }

    // Send nudge notifications
    if (nudgeMessages.length > 0) {
      try {
        await notifyNudges(nudgeMessages);
      } catch (err) {
        console.error(`[INITIATIVE] Nudge notification failed: ${err.message}`);
      }
    }

    // === RUN REMINDERS ===
    await runReminders(db, config);

  } finally {
    releaseLock('initiative');
  }
}

/**
 * Gentle Reminder Engine: Check deferred + stalled accepted proposals.
 */
async function runReminders(db, config) {
  const cooldownDays = config.initiative?.reminderCooldownDays || 7;
  const maxNudges = config.initiative?.maxNudgesPerProposal || 2;
  const nudges = [];

  // === Deferred proposals past cooldown ===
  try {
    const deferred = db.prepare(`
      SELECT p.*,
        (SELECT COUNT(*) FROM proposal_events pe
         WHERE pe.proposal_id = p.id AND pe.action = 'nudge') as nudge_count,
        (SELECT MAX(pe.created_at) FROM proposal_events pe
         WHERE pe.proposal_id = p.id) as last_event_at
      FROM proposals p
      WHERE p.status = 'deferred'
      AND julianday('now') - julianday(
        COALESCE((SELECT MAX(pe.created_at) FROM proposal_events pe
                  WHERE pe.proposal_id = p.id), p.proposed_at)
      ) > ?
    `).all(cooldownDays);

    for (const p of deferred) {
      if (p.nudge_count >= maxNudges) {
        // Max nudges reached → auto-dead
        db.prepare("UPDATE proposals SET status = 'dead' WHERE id = ?").run(p.id);
        logProposalEvent(p.id, 'dead', `Max ${maxNudges} nudges reached – auto-archived`);
        console.log(`[REMINDER] 💀 #${p.id} "${p.title}" → dead (max nudges)`);
        continue;
      }

      logProposalEvent(p.id, 'nudge', 'Cooldown reminder');
      nudges.push({
        id: p.id,
        title: p.title,
        message: `Du hattest das verschoben – immer noch relevant?`,
      });
      console.log(`[REMINDER] 🔔 #${p.id} "${p.title}" → nudge (${p.nudge_count + 1}/${maxNudges})`);
    }
  } catch (err) {
    console.warn(`[REMINDER] Deferred check failed: ${err.message}`);
  }

  // === Accepted proposals without progress (>14 days) ===
  try {
    const stalled = db.prepare(`
      SELECT * FROM proposals
      WHERE status = 'accepted'
      AND julianday('now') - julianday(COALESCE(resolved_at, proposed_at)) > 14
      AND id NOT IN (
        SELECT proposal_id FROM proposal_events
        WHERE action = 'nudge'
        AND created_at > datetime('now', '-7 days')
      )
    `).all();

    for (const p of stalled) {
      logProposalEvent(p.id, 'nudge', 'Stalled accepted – progress check');
      nudges.push({
        id: p.id,
        title: p.title,
        message: `Hey, die Sache mit "${p.title}" – brauchst du Hilfe oder soll ich's droppen?`,
      });
      console.log(`[REMINDER] ⏳ #${p.id} "${p.title}" → stalled reminder`);
    }
  } catch (err) {
    console.warn(`[REMINDER] Stalled check failed: ${err.message}`);
  }

  // === Ignored proposals (shown 2+ times, never interacted) ===
  try {
    const ignored = db.prepare(`
      SELECT * FROM proposals
      WHERE status = 'proposed'
      AND times_presented >= 2
    `).all();

    for (const p of ignored) {
      db.prepare("UPDATE proposals SET status = 'dead' WHERE id = ?").run(p.id);
      logProposalEvent(p.id, 'dead', 'Ignored 2+ times – auto-archived');
      console.log(`[REMINDER] 👻 #${p.id} "${p.title}" → dead (ignored 2x)`);
    }
  } catch (err) {
    console.warn(`[REMINDER] Ignored check failed: ${err.message}`);
  }

  // Send nudge notifications
  if (nudges.length > 0) {
    try {
      await notifyNudges(nudges);
    } catch (err) {
      console.error(`[REMINDER] Nudge notification failed: ${err.message}`);
    }
  }
}

runInitiative().catch(err => {
  console.error('[INITIATIVE] Fatal:', err.message);
  releaseLock('initiative');
  process.exit(1);
});
```

### scripts/proposals.js

```javascript
#!/usr/bin/env node
// scripts/proposals.js – List proposals by status
const { initSchema } = require('../lib/db');

function main() {
  const db = initSchema();
  const filter = process.argv[2] || 'proposed';

  let sql = 'SELECT * FROM proposals';
  const params = [];
  if (filter !== 'all') {
    sql += ' WHERE status = ?';
    params.push(filter);
  }
  sql += ' ORDER BY proposed_at DESC LIMIT 20';

  const rows = db.prepare(sql).all(...params);
  if (!rows.length) { console.log(`No proposals (${filter}).`); return; }

  const eff = { quick: '⚡', medium: '🔧', large: '🏗️' };
  console.log(`💡 Proposals (${filter}):\n`);
  for (const p of rows) {
    console.log(`#${p.id} [${p.status}] ${eff[p.effort_estimate] || ''} ${p.title}`);
    console.log(`   ${p.description}`);
    if (p.reasoning) console.log(`   Why: ${p.reasoning}`);
    if (p.user_feedback) console.log(`   Feedback: ${p.user_feedback}`);
    console.log(`   ${p.proposed_at}\n`);
  }
}
main();
```

### scripts/search.js

```javascript
#!/usr/bin/env node
// scripts/search.js – CLI knowledge search (FTS5 + optional LLM rerank)
const { initSchema } = require('../lib/db');
const { search } = require('../lib/search');

async function main() {
  const args = process.argv.slice(2);
  if (!args.length) {
    console.log('Usage: node search.js "<query>" [--limit <n>] [--no-rerank]');
    return;
  }

  initSchema();
  const query = args[0];
  const li = args.indexOf('--limit');
  const limit = li >= 0 ? parseInt(args[li + 1]) : 10;
  const rerank = !args.includes('--no-rerank');

  console.log(`🔍 "${query}" (rerank: ${rerank ? 'on' : 'off'})\n`);

  const results = await search(query, { limit, rerank });

  if (!results.length) { console.log('No results.'); return; }

  for (const r of results) {
    const tier = r.tier ? ` [${r.tier}]` : '';
    const tags = r.tags ? ` {${JSON.parse(r.tags).join(', ')}}` : '';
    console.log(`[${r.category}]${tier} ${r.title}${tags}`);
    console.log(`  ${r.summary}\n`);
  }
  console.log(`${results.length} result(s).`);
}
main().catch(e => { console.error(e.message); process.exit(1); });
```

### scripts/session-watcher.js

```javascript
#!/usr/bin/env node
// scripts/session-watcher.js – Layer 2: Real-time /new detection daemon
const path = require('path');
const fs = require('fs');
const { getDb, getConfig, estimateTokens } = require('../lib/db');
const { getSessionsDir, getCurrentSession } = require('../lib/sessions');
const { parseJSONL } = require('../lib/jsonl-parser');

const POLL_INTERVAL = 3000;
let lastSessionId = null;
let running = true;

async function watch() {
  const config = getConfig();
  const db = getDb();
  const sessionsDir = getSessionsDir();

  console.log(`[WATCHER] Monitoring: ${sessionsDir}`);

  const initial = getCurrentSession(sessionsDir);
  lastSessionId = initial?.sessionId || null;
  if (lastSessionId) {
    console.log(`[WATCHER] Current session: ${lastSessionId.slice(0, 8)}...`);
  }

  while (running) {
    await sleep(POLL_INTERVAL);

    try {
      const current = getCurrentSession(sessionsDir);
      const currentId = current?.sessionId || null;

      if (currentId && lastSessionId && currentId !== lastSessionId) {
        console.log(`[WATCHER] Session change: ${lastSessionId.slice(0, 8)}... → ${currentId.slice(0, 8)}...`);
        await ingestSession(db, sessionsDir, lastSessionId);
      }

      lastSessionId = currentId;
    } catch (err) {
      console.error(`[WATCHER] Error: ${err.message}`);
    }
  }
}

async function ingestSession(db, sessionsDir, sessionId) {
  const jsonlPath = path.join(sessionsDir, `${sessionId}.jsonl`);
  if (!fs.existsSync(jsonlPath)) return;

  const existing = db.prepare(
    'SELECT id FROM shortterm_buffer WHERE session_id = ? AND is_complete = 1'
  ).get(sessionId);
  if (existing) return;

  const rawContent = fs.readFileSync(jsonlPath, 'utf8');
  const messages = parseJSONL(rawContent);
  if (messages.length === 0) return;

  const content = messages.join('\n\n');
  const tokens = estimateTokens(content);

  const result = db.prepare(`
    INSERT OR IGNORE INTO shortterm_buffer
      (source, session_id, channel, raw_content, token_count, is_complete)
    VALUES (?, ?, ?, ?, ?, 1)
  `).run('session_watcher', sessionId, 'default', content, tokens);

  if (result.changes > 0) {
    console.log(`[WATCHER] ✅ Ingested ${sessionId.slice(0, 8)}... (${tokens} tokens)`);
  }
}

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }
process.on('SIGINT', () => { running = false; console.log('\n[WATCHER] Stopping...'); });
process.on('SIGTERM', () => { running = false; });

watch().catch(err => { console.error('[WATCHER] Fatal:', err.message); process.exit(1); });
```

### scripts/status.js

```javascript
#!/usr/bin/env node
// scripts/status.js – Health check, stats overview, social pulse
const { initSchema, getState } = require('../lib/db');
const path = require('path');
const fs = require('fs');

function main() {
  const db = initSchema();
  const dbPath = path.resolve(__dirname, '..', 'data', 'secondmind.db');

  let dbSize = '?';
  try { dbSize = (fs.statSync(dbPath).size / 1024).toFixed(1); } catch {}

  console.log('🧠 SecondMind Status\n');
  console.log(`Database: ${dbPath} (${dbSize} KB)`);

  // Buffer
  const b = db.prepare(`
    SELECT COUNT(*) as total,
           SUM(CASE WHEN processed=0 THEN 1 ELSE 0 END) as unprocessed,
           COALESCE(SUM(token_count), 0) as tokens
    FROM shortterm_buffer
  `).get();
  console.log(`\n📥 Buffer: ${b.total} total, ${b.unprocessed || 0} unprocessed, ${b.tokens} tokens`);

  // Knowledge
  const k = db.prepare(`
    SELECT category, COUNT(*) as c FROM knowledge_entries
    GROUP BY category ORDER BY c DESC
  `).all();
  console.log(`\n📚 Knowledge: ${k.reduce((s, x) => s + x.c, 0)} entries`);
  for (const x of k) console.log(`   ${x.category}: ${x.c}`);

  // Archive
  const a = db.prepare('SELECT COUNT(*) as c FROM longterm_archive').get();
  console.log(`\n🗄️  Archive: ${a.c} entries`);

  // Proposals
  const p = db.prepare(`
    SELECT status, COUNT(*) as c FROM proposals
    GROUP BY status ORDER BY c DESC
  `).all();
  console.log(`\n💡 Proposals: ${p.reduce((s, x) => s + x.c, 0)} total`);
  for (const x of p) console.log(`   ${x.status}: ${x.c}`);

  // Projects
  try {
    const proj = db.prepare(`
      SELECT status, COUNT(*) as c FROM projects
      GROUP BY status ORDER BY c DESC
    `).all();
    if (proj.length > 0) {
      console.log(`\n📦 Projects: ${proj.reduce((s, x) => s + x.c, 0)} total`);
      for (const x of proj) console.log(`   ${x.status}: ${x.c}`);
    }
  } catch { /* table might not exist yet */ }

  // === SOZIALE INTELLIGENZ ===
  try {
    const emoCount = db.prepare('SELECT COUNT(*) as c FROM social_context').get();
    const evtCount = db.prepare('SELECT COUNT(*) as c FROM social_events').get();

    if (emoCount.c > 0 || evtCount.c > 0) {
      console.log(`\n🎭 Soziale Intelligenz:`);
      console.log(`   Emotionen erfasst: ${emoCount.c}`);
      console.log(`   Events/Termine: ${evtCount.c}`);

      const moods = db.prepare(`
        SELECT mood, COUNT(*) as c FROM social_context
        WHERE detected_at > datetime('now', '-7 days')
        GROUP BY mood ORDER BY c DESC LIMIT 5
      `).all();
      if (moods.length > 0) {
        const mi = {
          frustration:'😤', excitement:'🎉', worry:'😰', celebration:'🥳',
          stress:'😫', curiosity:'🤔', boredom:'😴', gratitude:'🙏'
        };
        console.log('   Stimmung (7d): ' +
          moods.map(m => `${mi[m.mood]||'❓'}${m.mood}(${m.c})`).join(' '));
      }

      try {
        const stale = db.prepare('SELECT COUNT(*) as c FROM v_stale_frustrations WHERE days_ago > 3').get();
        if (stale.c > 0) console.log(`   ⚠️  ${stale.c} ungelöste Frustration(en) > 3 Tage`);
      } catch {}

      try {
        const upcoming = db.prepare('SELECT person, event_type, description, days_until FROM v_upcoming_events').all();
        if (upcoming.length > 0) {
          console.log('   📅 Anstehend:');
          for (const e of upcoming)
            console.log(`      ${e.person}: ${e.description || e.event_type} (${e.days_until}d)`);
        }
      } catch {}
    }
  } catch { /* social tables may not exist on first run */ }

  // Last runs
  console.log('\n⏰ Letzte Läufe:');
  for (const key of ['last_ingest', 'last_consolidate', 'last_archive', 'last_initiative']) {
    const val = getState(key);
    console.log(`   ${key.replace('last_', '').padEnd(12)}: ${val || 'nie'}`);
  }
}
main();
```

### scripts/telegram-bot.js

```javascript
#!/usr/bin/env node
// scripts/telegram-bot.js – Telegram Bot für Feedback + Status
// Läuft als Daemon, pollt Telegram Updates, verarbeitet Commands
const https = require('https');
const { initSchema, getConfig, getState, updateState, logProposalEvent, createProjectFromProposal, completeProject, getProjects, archiveKnowledgeForProposal } = require('../lib/db');
const { chatJSON } = require('../lib/llm');

const POLL_TIMEOUT = 30; // Long-polling seconds
let running = true;
let offset = 0;

async function main() {
  const db = initSchema();
  const config = getConfig();
  const token = config.notifications?.telegram?.botToken;
  const allowedChat = config.notifications?.telegram?.chatId;

  if (!token) {
    console.error('[BOT] Kein Telegram botToken in config.json');
    process.exit(1);
  }

  console.log('[BOT] 🤖 SecondMind Telegram Bot gestartet');
  console.log('[BOT] Warte auf Commands...');

  // Set bot commands menu
  await telegramAPI(token, 'setMyCommands', {
    commands: [
      { command: 'status', description: 'Show SecondMind status' },
      { command: 'proposals', description: 'List open proposals' },
      { command: 'projects', description: 'List active projects' },
      { command: 'accept', description: 'Accept – /accept <ID...> [comment]' },
      { command: 'reject', description: 'Reject – /reject <ID...> [comment]' },
      { command: 'defer', description: 'Defer – /defer <ID...> [comment]' },
      { command: 'complete', description: 'Mark project done – /complete <ID...>' },
      { command: 'drop', description: 'Kill forever – /drop <ID...> or /drop all' },
      { command: 'mute', description: 'Quiet mode – /mute 1d|1w' },
      { command: 'unmute', description: 'Resume notifications' },
      { command: 'search', description: 'Search knowledge – /search <term>' },
      { command: 'mood', description: 'Mood pulse (last 7 days)' },
      { command: 'help', description: 'Show available commands' },
    ]
  });

  while (running) {
    try {
      const updates = await getUpdates(token, offset);

      for (const update of updates) {
        offset = update.update_id + 1;
        const msg = update.message;
        if (!msg?.text) continue;

        // Security: nur erlaubte Chat ID
        const chatId = String(msg.chat.id);
        if (allowedChat && chatId !== String(allowedChat)) {
          console.log(`[BOT] Unauthorized: ${chatId}`);
          continue;
        }

        const text = msg.text.trim();
        console.log(`[BOT] ← ${text}`);

        try {
          const response = await handleCommand(db, text);
          if (response) {
            await sendMessage(token, chatId, response);
          }
        } catch (err) {
          await sendMessage(token, chatId, `❌ Fehler: ${err.message}`);
        }
      }
    } catch (err) {
      if (running) {
        console.error(`[BOT] Poll error: ${err.message}`);
        await sleep(5000);
      }
    }
  }
}

async function handleCommand(db, text) {
  // Parse command
  const match = text.match(/^\/(\w+)(?:\s+(.*))?$/);
  if (!match) {
    // Auch ohne / akzeptieren: "accept 3 gute idee"
    const matchNoSlash = text.match(/^(accept|reject|defer|drop|complete|done|status|proposals|projects|search|mood|help|mute|unmute)(?:\s+(.*))?$/i);
    if (matchNoSlash) return handleCommand(db, `/${matchNoSlash[1]} ${matchNoSlash[2] || ''}`);

    // NL-Fallback: Check if this looks like feedback on recent proposals
    const lastDigest = getState('last_digest_ids');
    if (lastDigest && looksLikeFeedback(text)) {
      return handleNLFeedback(db, text, lastDigest);
    }
    return null;
  }

  const cmd = match[1].toLowerCase();
  const args = (match[2] || '').trim();

  switch (cmd) {
    case 'start':
    case 'help':
      return helpText();

    case 'status':
      return statusText(db);

    case 'proposals':
    case 'p':
      return proposalsText(db, args);

    case 'projects':
    case 'pj':
      return projectsText(db, args);

    case 'accept':
    case 'a':
      return feedbackAction(db, args, 'accepted');

    case 'reject':
    case 'r':
      return feedbackAction(db, args, 'rejected');

    case 'defer':
    case 'd':
      return feedbackAction(db, args, 'deferred');

    case 'drop':
      return feedbackAction(db, args, 'dead');

    case 'complete':
    case 'done':
      return feedbackAction(db, args, 'completed');

    case 'mute':
      return handleMute(args);

    case 'unmute':
      return handleUnmute();

    case 'search':
    case 's':
      return searchText(db, args);

    case 'mood':
      return moodText(db);

    default:
      return `❓ Unbekannt: /${cmd}\n${helpText()}`;
  }
}

function helpText() {
  return `🧠 *SecondMind Bot*

/status – Overview
/proposals – Open proposals
/projects – Active projects
/accept <ID...> [comment]
/reject <ID...> [comment]
/defer <ID...> [comment]
/complete <ID...> – Mark project done
/drop <ID...> – Never suggest again
/drop all older\\_than 14d
/mute 1d|1w – Quiet mode
/unmute – Notifications back on
/search <term>
/mood – Mood pulse

_Shortcuts: /a /r /d /p /pj /s_
_Bulk: /accept 1 3 5 | /reject all_
_NL: "Take the first two, drop the rest"_`;
}

function statusText(db) {
  const k = db.prepare('SELECT COUNT(*) as c FROM knowledge_entries').get();
  const a = db.prepare('SELECT COUNT(*) as c FROM longterm_archive').get();
  const pOpen = db.prepare("SELECT COUNT(*) as c FROM proposals WHERE status='proposed'").get();
  const pTotal = db.prepare('SELECT COUNT(*) as c FROM proposals').get();
  const buf = db.prepare('SELECT COUNT(*) as c, SUM(CASE WHEN processed=0 THEN 1 ELSE 0 END) as u FROM shortterm_buffer').get();

  // Projects
  let projLine = '';
  try {
    const projActive = db.prepare("SELECT COUNT(*) as c FROM projects WHERE status='active'").get();
    const projDone = db.prepare("SELECT COUNT(*) as c FROM projects WHERE status='completed'").get();
    projLine = `\n📦 Projects: ${projActive.c} active / ${projDone.c} done`;
  } catch { /* table might not exist yet */ }

  let emo = '';
  try {
    const moods = db.prepare(`
      SELECT mood, COUNT(*) as c FROM social_context
      WHERE detected_at > datetime('now', '-7 days')
      GROUP BY mood ORDER BY c DESC LIMIT 5
    `).all();
    if (moods.length > 0) {
      const mi = { frustration:'😤', excitement:'🎉', worry:'😰', celebration:'🥳', stress:'😫', curiosity:'🤔', boredom:'😴', gratitude:'🙏' };
      emo = '\n🎭 ' + moods.map(m => `${mi[m.mood]||'❓'}${m.c}`).join(' ');
    }
  } catch {}

  const li = getState('last_ingest');
  const lc = getState('last_consolidate');
  const linit = getState('last_initiative');

  return `🧠 *Status*

📚 Knowledge: ${k.c} Einträge
🗄️ Archiv: ${a.c}
📥 Buffer: ${buf.c} (${buf.u || 0} offen)
💡 Proposals: ${pOpen.c} offen / ${pTotal.c} total${projLine}${emo}

⏰ Ingest: ${timeAgo(li)}
⏰ Consolidate: ${timeAgo(lc)}
⏰ Initiative: ${timeAgo(linit)}`;
}

function proposalsText(db, filter) {
  const status = filter || 'proposed';
  let sql = 'SELECT * FROM proposals';
  const params = [];
  if (status !== 'all') { sql += ' WHERE status = ?'; params.push(status); }
  sql += ' ORDER BY proposed_at DESC LIMIT 10';

  const rows = db.prepare(sql).all(...params);
  if (rows.length === 0) return `Nix offen (${status}). Alles erledigt 👍`;

  // Save digest IDs for NL-feedback
  updateState('last_digest_ids', JSON.stringify(rows.map(r => r.id)));
  updateState('last_digest_at', new Date().toISOString());

  const eff = { quick:'⚡', medium:'🔧', large:'🏗️' };
  const cat = { automation:'🤖', project:'📦', tool:'🔨', optimization:'⚡', fix:'🔧', social:'🎭', follow_up:'📌', learning:'📚' };

  let t = `💡 *Offene Vorschläge:*\n\n`;
  for (const p of rows) {
    const effort = p.effort_estimate || 'medium';
    const type = p.type || 'optimization';
    t += `${cat[type]||'💡'} *#${p.id} ${p.title}*\n${p.description}`;
    if (p.follow_up) t += `\n💬 _${p.follow_up}_`;
    t += `\n${eff[effort]||''} ${effort}\n\n`;
  }
  return t + '_/accept <ID...> | /reject <ID...> | /drop <ID...>_';
}

function projectsText(db, filter) {
  const status = (filter || 'active').toLowerCase();
  let rows;
  if (status === 'all') {
    rows = db.prepare('SELECT * FROM projects ORDER BY started_at DESC LIMIT 20').all();
  } else {
    rows = db.prepare('SELECT * FROM projects WHERE status = ? ORDER BY started_at DESC LIMIT 20').all(status);
  }

  if (rows.length === 0) return `📦 No projects (${status}). Nothing tracked yet.`;

  const icons = { active: '🔄', completed: '✅', paused: '⏸️', abandoned: '🚫' };
  let t = `📦 *Projects (${status}):*\n\n`;
  for (const p of rows) {
    const age = Math.floor((Date.now() - new Date(p.started_at).getTime()) / 86400000);
    t += `${icons[p.status] || '📦'} *#${p.id} ${p.title}*\n`;
    t += `${p.description.slice(0, 120)}${p.description.length > 120 ? '...' : ''}\n`;
    t += `📅 ${age}d old`;
    if (p.completed_at) t += ` | ✅ ${new Date(p.completed_at).toLocaleDateString('de-DE')}`;
    if (p.notes) t += `\n💬 _${p.notes}_`;
    t += '\n\n';
  }

  if (status === 'active') {
    t += '_/complete <proposal-ID> – Mark as done_';
  }
  return t;
}

function feedbackAction(db, args, newStatus) {
  if (!args) return `❌ Format: /accept <ID...> [Kommentar]\nBeispiel: /accept 3 oder /accept 1 3 5`;

  // === Handle "all" variants ===
  if (args.toLowerCase().startsWith('all')) {
    return feedbackAll(db, newStatus, args.slice(3).trim());
  }

  // === Parse IDs and optional comment ===
  const { ids, comment } = parseIdsAndComment(args);

  if (ids.length === 0) return `❌ Keine gültigen IDs gefunden.`;

  // === Bulk execute in transaction ===
  const icons = { accepted:'✅', rejected:'❌', deferred:'⏸️', completed:'🏁', dead:'💀' };
  const results = [];

  const update = db.prepare(`
    UPDATE proposals SET status = ?, user_feedback = ?, resolved_at = datetime('now')
    WHERE id = ?
  `);
  const selectOne = db.prepare('SELECT * FROM proposals WHERE id = ?');

  const transaction = db.transaction(() => {
    for (const id of ids) {
      const p = selectOne.get(id);
      if (!p) {
        results.push({ id, ok: false });
        continue;
      }
      update.run(newStatus, comment, id);
      logProposalEvent(id, newStatus, comment);
      results.push({ id, ok: true, title: p.title, followUp: p.follow_up });
    }
  });

  transaction();

  // Update throttle
  updateThrottle(newStatus);

  // Format response
  let response = '';
  for (const r of results) {
    if (!r.ok) {
      response += `❌ #${r.id} nicht gefunden.\n`;
    } else {
      response += `${icons[newStatus]||'📝'} *#${r.id}* "${r.title}" → *${newStatus}*\n`;
    }
  }

  if (ids.length > 1) {
    const okCount = results.filter(r => r.ok).length;
    response += `\n📊 ${okCount}/${ids.length} → ${newStatus}`;
  }

  // After accept: show follow-up for single proposal + create project
  const accepted = results.filter(r => r.ok && newStatus === 'accepted');
  if (accepted.length > 0) {
    for (const r of accepted) {
      const project = createProjectFromProposal(r.id);
      if (project) {
        response += `\n📦 Project #${project.id} created`;
      }
    }
    if (accepted.length === 1 && accepted[0].followUp) {
      response += `\n\n${accepted[0].followUp}`;
    } else if (accepted.length === 1) {
      response += `\n\nSoll ich das direkt angehen?`;
    }
  }

  // After complete: mark project as completed
  const completed = results.filter(r => r.ok && newStatus === 'completed');
  if (completed.length > 0) {
    for (const r of completed) {
      const project = completeProject(r.id);
      if (project) {
        response += `\n🏁 Project "${project.title}" completed`;
      }
    }
  }

  // After drop: archive related knowledge entries
  const dropped = results.filter(r => r.ok && newStatus === 'dead');
  if (dropped.length > 0) {
    for (const r of dropped) {
      const archived = archiveKnowledgeForProposal(r.id);
      if (archived > 0) {
        response += `\n🗄️ ${archived} knowledge entries archived`;
      }
    }
  }

  if (comment) response += `\n💬 ${comment}`;

  return response;
}

/**
 * Handle /accept all, /drop all older_than 14d
 */
function feedbackAll(db, newStatus, extraArgs) {
  let where = "status = 'proposed'";
  let label = 'alle offenen';

  const olderMatch = extraArgs.match(/older_than\s+(\d+[dwmh]?)/i);
  if (olderMatch) {
    const days = parseDuration(olderMatch[1]);
    if (days) {
      where += ` AND proposed_at < datetime('now', '-${days} days')`;
      label = `alle > ${days}d alten`;
    }
  }

  const proposals = db.prepare(`SELECT id FROM proposals WHERE ${where}`).all();
  if (proposals.length === 0) return `Nix gefunden (${label}). Alles erledigt 👍`;

  const ids = proposals.map(p => p.id);
  const icons = { accepted:'✅', rejected:'❌', dead:'💀', deferred:'⏸️' };

  const update = db.prepare(`
    UPDATE proposals SET status = ?, user_feedback = ?, resolved_at = datetime('now')
    WHERE id = ?
  `);

  const transaction = db.transaction(() => {
    for (const id of ids) {
      update.run(newStatus, `bulk: ${label}`, id);
      logProposalEvent(id, newStatus, `bulk: ${label}`);
    }
  });

  transaction();
  updateThrottle(newStatus);

  // Bulk archive knowledge for dropped proposals
  let archivedCount = 0;
  if (newStatus === 'dead') {
    for (const id of ids) {
      archivedCount += archiveKnowledgeForProposal(id);
    }
  }

  let response = `${icons[newStatus]||'📝'} ${ids.length} Proposals (${label}) → *${newStatus}*`;
  if (archivedCount > 0) {
    response += `\n🗄️ ${archivedCount} knowledge entries archived`;
  }
  return response;
}

/**
 * Parse IDs and optional comment from args string.
 * "1 3 5" → {ids:[1,3,5], comment:null}
 * "3 gute idee" → {ids:[3], comment:"gute idee"}
 */
function parseIdsAndComment(argsStr) {
  const parts = argsStr.split(/\s+/);
  const ids = [];
  const commentParts = [];
  let doneWithIds = false;

  for (const part of parts) {
    if (doneWithIds) {
      commentParts.push(part);
      continue;
    }
    const cleaned = part.replace(/^#/, '');
    if (/^\d+$/.test(cleaned)) {
      ids.push(parseInt(cleaned));
    } else {
      doneWithIds = true;
      commentParts.push(part);
    }
  }

  return {
    ids,
    comment: commentParts.length > 0 ? commentParts.join(' ') : null,
  };
}

/**
 * /mute 1d | 1w | 2h
 */
function handleMute(args) {
  if (!args) return '❌ Format: /mute <dauer> (z.B. 1d, 1w, 2h)';
  const hours = parseDurationHours(args.trim());
  if (!hours) return `❌ Unbekannte Dauer: ${args}. Nutze z.B. 1d, 1w, 2h`;

  const until = new Date(Date.now() + hours * 3600000);
  updateState('mute_until', until.toISOString());
  return `🔇 *Muted* bis ${until.toLocaleDateString('de-DE')} ${until.toLocaleTimeString('de-DE', {hour:'2-digit',minute:'2-digit'})}`;
}

function handleUnmute() {
  updateState('mute_until', null);
  return '🔊 *Unmuted.* Notifications sind wieder aktiv.';
}

/**
 * Check if text looks like proposal feedback (for NL fallback).
 */
function looksLikeFeedback(text) {
  const feedbackWords = /\b(nimm|nehm|akzeptier|annehm|ablehnen|reject|accept|drop|weg|gut|passt|mach|rest|ignor|ersten?|letzten?|alle)\b/i;
  return feedbackWords.test(text);
}

/**
 * Natural language feedback mapping via LLM.
 */
async function handleNLFeedback(db, text, lastDigestJson) {
  try {
    const digestIds = JSON.parse(lastDigestJson);
    const proposals = db.prepare(
      `SELECT id, title FROM proposals WHERE id IN (${digestIds.map(() => '?').join(',')})`
    ).all(...digestIds);

    if (proposals.length === 0) return null;

    const proposalList = proposals.map(p => `#${p.id}: ${p.title}`).join('\n');

    const result = await chatJSON({
      role: 'dedup', // reuse cheap model
      messages: [{
        role: 'user',
        content: `Mappe diese Anweisung auf Feedback-Aktionen für die Proposals.

Anweisung: "${text}"

Proposals:
${proposalList}

Antworte NUR als JSON-Array:
[{"id": <number>, "action": "accept"|"reject"|"defer"|"drop"}]
Nur IDs aus der Liste. NUR JSON.`
      }],
      maxTokens: 300
    });

    if (!Array.isArray(result) || result.length === 0) return null;

    const statusMap = { accept: 'accepted', reject: 'rejected', defer: 'deferred', drop: 'dead' };
    const icons = { accepted:'✅', rejected:'❌', deferred:'⏸️', dead:'💀' };
    let response = '🤖 *NL-Feedback verstanden:*\n\n';

    const transaction = db.transaction(() => {
      for (const item of result) {
        const status = statusMap[item.action];
        if (!status || !item.id) continue;
        const p = db.prepare('SELECT title FROM proposals WHERE id = ?').get(item.id);
        if (!p) continue;
        db.prepare(`
          UPDATE proposals SET status = ?, resolved_at = datetime('now') WHERE id = ?
        `).run(status, item.id);
        logProposalEvent(item.id, status, `NL: ${text.slice(0, 100)}`);
        response += `${icons[status]} #${item.id} "${p.title}" → ${status}\n`;
      }
    });

    transaction();
    return response;
  } catch (err) {
    console.error(`[BOT] NL feedback error: ${err.message}`);
    return null;
  }
}

/**
 * Auto-throttle based on feedback patterns.
 */
function updateThrottle(lastAction) {
  const streak = getState('rejection_streak') || '0';
  let count = parseInt(streak);

  if (['rejected', 'dead'].includes(lastAction)) {
    count++;
  } else if (lastAction === 'accepted') {
    count = Math.max(0, count - 2);
  }

  updateState('rejection_streak', String(count));

  if (count >= 5) {
    updateState('proposal_throttle', '1');
  } else if (count === 0) {
    const current = getState('proposal_throttle');
    if (current === '1') updateState('proposal_throttle', null);
  }
}

function parseDuration(str) {
  const m = str.match(/^(\d+)([dwmh]?)$/i);
  if (!m) return null;
  const n = parseInt(m[1]);
  switch ((m[2] || 'd').toLowerCase()) {
    case 'h': return Math.max(1, Math.round(n / 24));
    case 'd': return n;
    case 'w': return n * 7;
    case 'm': return n * 30;
    default: return n;
  }
}

function parseDurationHours(str) {
  const m = str.match(/^(\d+)([dwmh]?)$/i);
  if (!m) return null;
  const n = parseInt(m[1]);
  switch ((m[2] || 'h').toLowerCase()) {
    case 'h': return n;
    case 'd': return n * 24;
    case 'w': return n * 168;
    case 'm': return n * 720;
    default: return n;
  }
}

function searchText(db, query) {
  if (!query) return '❌ Format: /search <Begriff>';

  const escaped = query.replace(/[^\w\säöüÄÖÜß-]/g, ' ')
    .split(/\s+/).filter(w => w.length > 1)
    .map(w => `"${w}"`).join(' OR ');

  if (!escaped) return '❌ Keine sinnvollen Suchbegriffe.';

  let results = [];
  try {
    results = db.prepare(`
      SELECT ke.id, ke.category, ke.title, ke.summary
      FROM knowledge_fts fts
      JOIN knowledge_entries ke ON ke.id = fts.rowid
      WHERE knowledge_fts MATCH ?
      ORDER BY rank LIMIT 5
    `).all(escaped);
  } catch {}

  if (results.length === 0) return `🔍 Keine Ergebnisse für "${query}".`;

  let t = `🔍 *"${query}"*\n\n`;
  for (const r of results) {
    t += `[${r.category}] *${r.title}*\n${r.summary?.slice(0, 100)}...\n\n`;
  }
  return t;
}

function moodText(db) {
  try {
    const moods = db.prepare(`
      SELECT mood, COUNT(*) as c, MAX(detected_at) as latest
      FROM social_context
      WHERE detected_at > datetime('now', '-7 days')
      GROUP BY mood ORDER BY c DESC
    `).all();

    if (moods.length === 0) return '🎭 Keine Emotionen in den letzten 7 Tagen erfasst.';

    const mi = { frustration:'😤', excitement:'🎉', worry:'😰', celebration:'🥳', stress:'😫', curiosity:'🤔', boredom:'😴', gratitude:'🙏' };
    let t = '🎭 *Stimmungspuls (7 Tage)*\n\n';
    for (const m of moods) {
      const bar = '█'.repeat(Math.min(m.c, 15));
      t += `${mi[m.mood]||'❓'} ${m.mood}: ${bar} ${m.c}\n`;
    }

    // Stale frustrations
    try {
      const stale = db.prepare('SELECT COUNT(*) as c FROM v_stale_frustrations WHERE days_ago > 3').get();
      if (stale.c > 0) t += `\n⚠️ ${stale.c} ungelöste Frustration(en) > 3 Tage`;
    } catch {}

    return t;
  } catch {
    return '🎭 Social tables nicht verfügbar.';
  }
}

function timeAgo(isoStr) {
  if (!isoStr) return 'nie';
  const diff = Date.now() - new Date(isoStr).getTime();
  const mins = Math.floor(diff / 60000);
  if (mins < 60) return `vor ${mins}min`;
  const hours = Math.floor(mins / 60);
  if (hours < 24) return `vor ${hours}h`;
  return `vor ${Math.floor(hours / 24)}d`;
}

// === Telegram API Helpers ===

function getUpdates(token, offset) {
  return telegramAPI(token, 'getUpdates', {
    offset, timeout: POLL_TIMEOUT, allowed_updates: ['message']
  }).then(r => r.result || []);
}

function sendMessage(token, chatId, text) {
  return telegramAPI(token, 'sendMessage', {
    chat_id: chatId, text, parse_mode: 'Markdown',
    disable_web_page_preview: true
  });
}

function telegramAPI(token, method, body) {
  const data = JSON.stringify(body);
  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: 'api.telegram.org',
      path: `/bot${token}/${method}`,
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(data) }
    }, (res) => {
      let d = '';
      res.on('data', c => d += c);
      res.on('end', () => {
        try {
          const json = JSON.parse(d);
          json.ok ? resolve(json) : reject(new Error(json.description));
        } catch (e) { reject(e); }
      });
    });
    req.on('error', reject);
    req.setTimeout(35000, () => { req.destroy(); reject(new Error('Telegram timeout')); });
    req.write(data);
    req.end();
  });
}

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }
process.on('SIGINT', () => { running = false; console.log('\n[BOT] Stopping...'); });
process.on('SIGTERM', () => { running = false; });

main().catch(err => { console.error('[BOT] Fatal:', err.message); process.exit(1); });
```

### setup.js

```javascript
#!/usr/bin/env node
/** SETUP – Interactive installer for SecondMind. Created by Emphaiser. */
const path=require('path'),fs=require('fs'),os=require('os'),{execSync}=require('child_process');
const BASE=path.resolve(__dirname),DATA=path.join(BASE,'data'),DBPATH=path.join(DATA,'secondmind.db');
const CFGPATH=path.join(BASE,'config.json'),SCHEMAPATH=path.join(BASE,'templates','schema.sql');

async function main() {
  const isReset = process.argv.includes('--reset');
  console.log('🧠 SecondMind Setup\n');
  if (isReset) {
    console.log('⚠️  RESET – Recreating database.\n');
    try{fs.unlinkSync(DBPATH)}catch{} try{fs.unlinkSync(DBPATH+'-wal')}catch{} try{fs.unlinkSync(DBPATH+'-shm')}catch{}
  }

  console.log('1️⃣  Dependencies...');
  checkBin('node','Required'); checkBin('sqlite3','Optional, for manual inspection');
  console.log();

  console.log('2️⃣  npm install...');
  if (!fs.existsSync(path.join(BASE,'node_modules','better-sqlite3'))) {
    try { execSync('npm install --production',{cwd:BASE,stdio:'inherit'}); }
    catch { console.error('❌ npm install failed'); process.exit(1); }
  } else console.log('   Already installed.');
  console.log();

  console.log('3️⃣  Database...');
  fs.mkdirSync(DATA,{recursive:true});
  const Database=require('better-sqlite3');
  const db=new Database(DBPATH); db.pragma('journal_mode=WAL'); db.pragma('foreign_keys=ON');
  db.exec(fs.readFileSync(SCHEMAPATH,'utf8')); db.close();
  console.log(`   ✅ ${DBPATH}\n`);

  console.log('4️⃣  Configuration...');
  if (fs.existsSync(CFGPATH) && !isReset) {
    console.log('   Config exists, keeping it.');
  } else {
    const ex=JSON.parse(fs.readFileSync(path.join(BASE,'config.example.json'),'utf8'));
    const clean=JSON.parse(JSON.stringify(ex));
    for (const k of Object.keys(clean)) if(k.startsWith('_')) delete clean[k];
    for (const s of Object.values(clean)) if(typeof s==='object'&&s) for(const k of Object.keys(s)) if(k.startsWith('_')) delete s[k];
    fs.writeFileSync(CFGPATH, JSON.stringify(clean,null,2));
    console.log(`   ✅ Created: ${CFGPATH}`);
    console.log('   ⚠️  Add your OpenRouter API key!');
    console.log('   All models (LLM + Embeddings) run via OpenRouter Cloud.');
  }
  console.log();

  console.log('5️⃣  Cron jobs...');
  const scripts=path.join(BASE,'scripts');
  if (os.platform()==='win32') setupWin(scripts); else setupLinux(scripts);
  console.log();

  const home=os.homedir(), sessDir=path.join(home,'.openclaw','agents','main','sessions');
  console.log('6️⃣  OpenClaw sessions...');
  if (fs.existsSync(sessDir)) {
    const n=fs.readdirSync(sessDir).filter(f=>f.endsWith('.jsonl')).length;
    console.log(`   ✅ ${n} transcript(s) found`);
  } else console.log(`   ⚠️  Not found: ${sessDir} – check openclaw.agentId in config.json`);
  console.log();

  console.log('═══════════════════════════════════════');
  console.log('🎉 Ready!\n');
  console.log('Next:');
  console.log(`  1. nano ${CFGPATH}  → Add OpenRouter key + Telegram`);
  console.log('  2. node scripts/ingest.js  → Test ingest');
  console.log('  3. node scripts/status.js  → Health check');
  console.log(`  4. Optional: node ${path.join(scripts,'session-watcher.js')}`);
  console.log('═══════════════════════════════════════');
}

function setupLinux(scripts) {
  const base=path.resolve(scripts,'..');
  const nodePath=process.execPath; // Use actual Node binary, NVM-safe
  const crons=[
    `*/30 * * * * cd ${base} && ${nodePath} scripts/ingest.js >> /tmp/secondmind-ingest.log 2>&1`,
    `15 */6 * * * cd ${base} && ${nodePath} scripts/consolidate.js >> /tmp/secondmind-consolidate.log 2>&1`,
    `0 3 * * * cd ${base} && ${nodePath} scripts/archive.js >> /tmp/secondmind-archive.log 2>&1`,
    `45 */6 * * * cd ${base} && ${nodePath} scripts/initiative.js >> /tmp/secondmind-initiative.log 2>&1`,
  ];
  try {
    let ex=''; try{ex=execSync('crontab -l 2>/dev/null',{encoding:'utf8'})}catch{}
    const filtered=ex.split('\n').filter(l=>!l.includes('secondmind-')&&!l.includes('secondmind')).filter(l=>l.trim()).join('\n');
    const nc=filtered+'\n\n# ── SecondMind ──\n'+crons.join('\n')+'\n';
    fs.writeFileSync('/tmp/secondmind-crontab',nc); execSync('crontab /tmp/secondmind-crontab'); fs.unlinkSync('/tmp/secondmind-crontab');
    console.log(`   ✅ ${crons.length} cron jobs installed`);
  } catch(e) { console.error('   ❌',e.message); }
}

function setupWin(scripts) {
  const node=process.execPath;
  [{name:'Eigen-Ingest',s:'ingest.js',m:30},{name:'Eigen-Consolidate',s:'consolidate.js',m:360},{name:'Eigen-Archive',s:'archive.js',d:'03:00'},{name:'Eigen-Initiative',s:'initiative.js',m:360}].forEach(t=>{
    const cmd=`"${node}" "${path.join(scripts,t.s)}"`;
    try{execSync(`schtasks /Delete /TN "${t.name}" /F 2>nul`,{stdio:'ignore'})}catch{}
    try{
      if(t.d) execSync(`schtasks /Create /TN "${t.name}" /TR ${cmd} /SC DAILY /ST ${t.d} /F`);
      else execSync(`schtasks /Create /TN "${t.name}" /TR ${cmd} /SC MINUTE /MO ${t.m} /F`);
      console.log(`   ✅ ${t.name}`);
    }catch(e){console.error(`   ❌ ${t.name}: ${e.message}`);}
  });
}

function checkBin(name,note) {
  try{execSync(os.platform()==='win32'?`where ${name} 2>nul`:`which ${name} 2>/dev/null`,{stdio:'ignore'}); console.log(`   ✅ ${name}`); return true;}
  catch{console.log(`   ⚠️  ${name} – ${note}`); return false;}
}
main().catch(e=>{console.error(e);process.exit(1);});
```

### templates/schema.sql

```sql
-- ============================================================
-- SECONDMIND – SQLite Schema v1.0
-- Single database, all tiers in one file
-- No sqlite-vec dependency – uses FTS5 + LLM reranking
-- ============================================================

PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

-- ============================================================
-- TIER 1: SHORT-TERM BUFFER (raw chat ingestion)
-- ============================================================

CREATE TABLE IF NOT EXISTS shortterm_buffer (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  source      TEXT NOT NULL,        -- 'skill_hook', 'session_watcher', 'cron_diff'
  session_id  TEXT NOT NULL,        -- OpenClaw Session UUID
  channel     TEXT,                 -- 'telegram', 'discord', 'web'
  raw_content TEXT NOT NULL,
  ingested_at DATETIME DEFAULT (datetime('now')),
  processed   BOOLEAN DEFAULT 0,
  token_count INTEGER,
  is_complete BOOLEAN DEFAULT 0    -- Session finished? (/new triggered)
);

-- Dedup: One complete session ingested once (first writer wins)
CREATE UNIQUE INDEX IF NOT EXISTS idx_buffer_session_complete
  ON shortterm_buffer(session_id) WHERE is_complete = 1;

-- Fast lookup for active session deltas
CREATE INDEX IF NOT EXISTS idx_buffer_unprocessed
  ON shortterm_buffer(processed) WHERE processed = 0;

-- ============================================================
-- TIER 2: MID-TERM KNOWLEDGE (structured extraction)
-- ============================================================

CREATE TABLE IF NOT EXISTS knowledge_entries (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  category     TEXT NOT NULL,       -- project, problem, idea, fact, todo,
                                    -- preference, skill, person, social
  title        TEXT NOT NULL,
  summary      TEXT NOT NULL,       -- Max ~200 tokens
  details      TEXT,
  tags         TEXT,                -- JSON array: ["3d-druck", "bambu-lab"]
  status       TEXT DEFAULT 'active', -- active, resolved, obsolete
  source_ref   TEXT,                -- session_id reference
  first_seen   DATETIME DEFAULT (datetime('now')),
  last_updated DATETIME DEFAULT (datetime('now')),
  update_count INTEGER DEFAULT 1
);

CREATE INDEX IF NOT EXISTS idx_knowledge_category ON knowledge_entries(category);
CREATE INDEX IF NOT EXISTS idx_knowledge_status ON knowledge_entries(status);
CREATE INDEX IF NOT EXISTS idx_knowledge_updated ON knowledge_entries(last_updated);

-- FTS5 full-text search on knowledge
CREATE VIRTUAL TABLE IF NOT EXISTS knowledge_fts USING fts5(
  title, summary, details, tags,
  content=knowledge_entries, content_rowid=id
);

-- Triggers to keep FTS5 in sync
CREATE TRIGGER IF NOT EXISTS knowledge_ai AFTER INSERT ON knowledge_entries BEGIN
  INSERT INTO knowledge_fts(rowid, title, summary, details, tags)
  VALUES (new.id, new.title, new.summary, new.details, new.tags);
END;

CREATE TRIGGER IF NOT EXISTS knowledge_ad AFTER DELETE ON knowledge_entries BEGIN
  INSERT INTO knowledge_fts(knowledge_fts, rowid, title, summary, details, tags)
  VALUES ('delete', old.id, old.title, old.summary, old.details, old.tags);
END;

CREATE TRIGGER IF NOT EXISTS knowledge_au AFTER UPDATE ON knowledge_entries BEGIN
  INSERT INTO knowledge_fts(knowledge_fts, rowid, title, summary, details, tags)
  VALUES ('delete', old.id, old.title, old.summary, old.details, old.tags);
  INSERT INTO knowledge_fts(rowid, title, summary, details, tags)
  VALUES (new.id, new.title, new.summary, new.details, new.tags);
END;

-- Relations between knowledge entries
CREATE TABLE IF NOT EXISTS knowledge_relations (
  id        INTEGER PRIMARY KEY AUTOINCREMENT,
  from_id   INTEGER REFERENCES knowledge_entries(id) ON DELETE CASCADE,
  to_id     INTEGER REFERENCES knowledge_entries(id) ON DELETE CASCADE,
  relation  TEXT NOT NULL,          -- depends_on, related_to, part_of, blocks
  created   DATETIME DEFAULT (datetime('now'))
);

-- ============================================================
-- TIER 3: LONG-TERM ARCHIVE (permanent, searchable)
-- ============================================================

CREATE TABLE IF NOT EXISTS longterm_archive (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  knowledge_id   INTEGER UNIQUE,    -- Source knowledge_entries.id
  category       TEXT NOT NULL,
  title          TEXT NOT NULL,
  summary        TEXT NOT NULL,
  details        TEXT,
  tags           TEXT,
  archived_at    DATETIME DEFAULT (datetime('now')),
  relevance_score REAL DEFAULT 1.0
);

-- FTS5 for longterm search
CREATE VIRTUAL TABLE IF NOT EXISTS longterm_fts USING fts5(
  title, summary, details, tags,
  content=longterm_archive, content_rowid=id
);

CREATE TRIGGER IF NOT EXISTS longterm_ai AFTER INSERT ON longterm_archive BEGIN
  INSERT INTO longterm_fts(rowid, title, summary, details, tags)
  VALUES (new.id, new.title, new.summary, new.details, new.tags);
END;

CREATE TRIGGER IF NOT EXISTS longterm_ad AFTER DELETE ON longterm_archive BEGIN
  INSERT INTO longterm_fts(longterm_fts, rowid, title, summary, details, tags)
  VALUES ('delete', old.id, old.title, old.summary, old.details, old.tags);
END;

CREATE TRIGGER IF NOT EXISTS longterm_au AFTER UPDATE ON longterm_archive BEGIN
  INSERT INTO longterm_fts(longterm_fts, rowid, title, summary, details, tags)
  VALUES ('delete', old.id, old.title, old.summary, old.details, old.tags);
  INSERT INTO longterm_fts(rowid, title, summary, details, tags)
  VALUES (new.id, new.title, new.summary, new.details, new.tags);
END;

-- ============================================================
-- PROPOSALS: Initiative tracking
-- ============================================================

CREATE TABLE IF NOT EXISTS proposals (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  type            TEXT NOT NULL,     -- automation, project, tool, optimization,
                                     -- fix, social_help, learning
  title           TEXT NOT NULL,
  description     TEXT NOT NULL,
  reasoning       TEXT,              -- Why was this proposed?
  follow_up       TEXT,              -- Follow-up question to ask the user
  source_ids      TEXT,              -- JSON array of knowledge_entry IDs
  priority        TEXT DEFAULT 'medium', -- low, medium, high, critical
  status          TEXT DEFAULT 'proposed', -- proposed, accepted, rejected,
                                           -- in_progress, completed, deferred
  user_feedback   TEXT,
  proposed_at     DATETIME DEFAULT (datetime('now')),
  resolved_at     DATETIME,
  effort_estimate TEXT               -- quick (<1h), medium (1-4h), large (>4h)
);

CREATE INDEX IF NOT EXISTS idx_proposals_status ON proposals(status);
CREATE INDEX IF NOT EXISTS idx_proposals_type ON proposals(type);

CREATE TABLE IF NOT EXISTS proposal_outcomes (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  proposal_id INTEGER REFERENCES proposals(id) ON DELETE CASCADE,
  outcome     TEXT NOT NULL,         -- success, partial, failed, abandoned
  notes       TEXT,
  recorded_at DATETIME DEFAULT (datetime('now'))
);

-- ============================================================
-- PROJECTS: Track accepted proposals as active projects
-- ============================================================

CREATE TABLE IF NOT EXISTS projects (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  proposal_id   INTEGER UNIQUE REFERENCES proposals(id) ON DELETE SET NULL,
  title         TEXT NOT NULL,
  description   TEXT NOT NULL,
  status        TEXT DEFAULT 'active',  -- active, completed, paused, abandoned
  started_at    DATETIME DEFAULT (datetime('now')),
  completed_at  DATETIME,
  notes         TEXT
);

CREATE INDEX IF NOT EXISTS idx_projects_status ON projects(status);
CREATE INDEX IF NOT EXISTS idx_projects_proposal ON projects(proposal_id);

-- ============================================================
-- SOZIALE INTELLIGENZ: Emotional context tracking
-- ============================================================

CREATE TABLE IF NOT EXISTS social_context (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  person       TEXT,                -- Person name (or 'self' for the user)
  mood         TEXT NOT NULL,       -- frustration, excitement, worry, celebration,
                                    -- stress, curiosity, boredom, gratitude
  intensity    REAL DEFAULT 0.5,    -- 0.0 = leicht, 1.0 = stark
  trigger_text TEXT,                -- Was hat die Emotion ausgelöst?
  topic_ref    TEXT,                -- Verbindung zu knowledge_entries Thema
  session_id   TEXT,
  detected_at  DATETIME DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_social_person ON social_context(person);
CREATE INDEX IF NOT EXISTS idx_social_mood ON social_context(mood);
CREATE INDEX IF NOT EXISTS idx_social_detected ON social_context(detected_at);

-- Geburtstage, Jahrestage, wiederkehrende Events
CREATE TABLE IF NOT EXISTS social_events (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  person       TEXT NOT NULL,
  event_type   TEXT NOT NULL,       -- birthday, anniversary, deadline, recurring
  description  TEXT,
  event_date   TEXT,                -- ISO date or "MM-DD" for recurring
  remind_days  INTEGER DEFAULT 3,   -- Tage vorher erinnern
  last_reminded DATETIME,
  source_ref   TEXT,
  created_at   DATETIME DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_events_date ON social_events(event_date);

-- Ungelöste Frustrationen: Wenn Problem > 14 Tage offen + Frustration erkannt
CREATE VIEW IF NOT EXISTS v_stale_frustrations AS
  SELECT sc.person, sc.trigger_text, sc.topic_ref, sc.detected_at,
         ke.title as problem_title, ke.status as problem_status,
         CAST(julianday('now') - julianday(sc.detected_at) AS INTEGER) as days_ago
  FROM social_context sc
  LEFT JOIN knowledge_entries ke ON ke.title = sc.topic_ref OR ke.id = CAST(sc.topic_ref AS INTEGER)
  WHERE sc.mood IN ('frustration', 'stress', 'worry')
  AND sc.detected_at > datetime('now', '-30 days')
  AND (ke.status IS NULL OR ke.status = 'active')
  ORDER BY sc.detected_at DESC;

-- Anstehende Events (nächste 7 Tage)
CREATE VIEW IF NOT EXISTS v_upcoming_events AS
  SELECT *,
    CASE
      WHEN event_date LIKE '____-__-__' THEN
        CAST(julianday(event_date) - julianday('now') AS INTEGER)
      WHEN event_date LIKE '__-__' THEN
        CAST(julianday(strftime('%Y', 'now') || '-' || event_date) - julianday('now') AS INTEGER)
      ELSE 999
    END as days_until
  FROM social_events
  WHERE days_until BETWEEN 0 AND 7
     OR (days_until < 0 AND days_until > -2);

-- ============================================================
-- META: System state and locks
-- ============================================================

CREATE TABLE IF NOT EXISTS system_state (
  key   TEXT PRIMARY KEY,
  value TEXT,
  updated_at DATETIME DEFAULT (datetime('now'))
);

-- Insert default state
INSERT OR IGNORE INTO system_state (key, value) VALUES ('schema_version', '1.0');
INSERT OR IGNORE INTO system_state (key, value) VALUES ('setup_complete', '0');
INSERT OR IGNORE INTO system_state (key, value) VALUES ('last_ingest', NULL);
INSERT OR IGNORE INTO system_state (key, value) VALUES ('last_consolidate', NULL);
INSERT OR IGNORE INTO system_state (key, value) VALUES ('last_archive', NULL);
INSERT OR IGNORE INTO system_state (key, value) VALUES ('last_initiative', NULL);
```

