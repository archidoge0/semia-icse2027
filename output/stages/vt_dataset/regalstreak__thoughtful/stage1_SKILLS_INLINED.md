---
name: thoughtful
description: Your thoughtful companion for WhatsApp - remembers what matters, helps you stay present in your relationships.
metadata: {"openclaw":{"emoji":"💭","requires":{"bins":["wacli-readonly"]}}}
---

# thoughtful

**Your thoughtful companion for WhatsApp.**

Goes beyond simple message summaries - helps you maintain relationships, catch what's slipping through the cracks, and communicate with intention instead of just reacting.

## What It Does

### 📊 Smart Tracking
- **Pending tasks** - action items from any conversation, tracked until complete
- **Waiting on** - things you asked about, waiting for responses
- **Commitments** - promises you made, deadlines you mentioned
- **Relationship dynamics** - sentiment shifts, response patterns, quiet conversations
- **Important dates** - birthdays, events, deadlines mentioned in chat
- **Decisions** - choices you made that you might need to remember

### 🧠 Communication Coaching
Acts as your emotionally intelligent assistant to help you:
- Catch things left hanging that need reply or closure
- Notice when tone/sentiment shifts in relationships
- Find good moments to check in or express appreciation
- Re-engage quiet conversations without awkwardness
- Stay intentional, not reactive

### 📝 Daily Summaries
Warm, conversational catch-ups that feel like a friend briefing you, not a robot checklist.

**Includes:**
- What's new (last 24h)
- What's still pending (from days/weeks ago)
- Relationship insights
- Suggested conversation starters
- Communication nudges

## Storage

All data stored in: `${WORKDIR}/thoughtful-data/` (defaults to `~/clawd/thoughtful-data/`)

```
thoughtful-data/
├── config.json          # Your preferences
├── state.json           # Processing state
├── tasks.json           # Pending items, commitments, waiting-on
├── people.json          # Relationship tracking per contact
├── summaries/           # Historical summaries
└── context/             # Conversation context per chat
```

## Configuration

**Interactive Setup (Recommended):**
When first using the skill, the agent will guide you through setup via chat:
- Which WhatsApp groups to track (shows list, you select)
- Priority contacts to always highlight
- Summary timing preferences
- Tracking features to enable/disable

All configuration happens through conversation - no manual file editing needed.

**Manual Configuration (Advanced):**
Edit `${WORKDIR}/thoughtful-data/config.json` to:
- Add/remove groups from whitelist
- Mark priority contacts
- Adjust tracking preferences
- Set summary timing

## Communication Coach Prompting

The skill uses this framework (inspired by littlebird):

> **Act as a thoughtful communication coach with a practical, emotionally intelligent lens.**
>
> Help improve communication in relationships with peers, colleagues, and friends by:
>
> 1. **Reflecting on interactions** - Have I left anything hanging? Has tone shifted?
> 2. **Suggesting check-ins** - Good moments to reach out or show appreciation
> 3. **Providing conversation starters** - Thoughtful prompts to start/restart conversations
> 4. **Re-engagement guidance** - How to re-open quiet conversations without awkwardness
>
> **Tone:** Clear, warm, and direct. No fluff, not robotic. Practically useful.

## How It Works

### Data Collection
1. Fetches messages from wacli-readonly (last 24h + older pending items)
2. Processes DMs + whitelisted groups only
3. Extracts action items, sentiment, commitments, dates
4. Updates tracking files

### Analysis & Insights
Uses LLM to:
- Understand conversation context and tone
- Identify what needs attention vs what can wait
- Detect relationship patterns (someone getting frustrated, conversations going quiet)
- Suggest thoughtful responses and check-ins

### Summary Generation
Creates warm, human summary with:
- **What's new** - fresh messages and action items
- **Still pending** - older tasks not yet complete
- **Relationship insights** - "Alice has asked 3 times, might be frustrated"
- **Suggested actions** - "Good time to check in with Bob"
- **Conversation starters** - Specific prompts you can send

### Interactive Task Management
Summary includes buttons to:
- ✅ Mark tasks done
- ⏭️ Still pending
- ❌ Won't do
- 💬 Draft reply

## Example Summary

```
Morning, Neil! ☀️

Here's your WhatsApp catch-up:

🆕 WHAT'S NEW (last 24h):

**Alice is waiting on you** (3 messages)
She's asked about Tuesday's meeting twice now and sent a restaurant link. 
Feels time-sensitive - she mentioned "need to know by tonight."

**Bob's getting urgent** (2 messages)
Those design files he asked for? Now needs them "before EOD." 
This has been pending for 2 days.

**House party group** (12 messages)
Weekend plans firming up. They're organizing who brings what.
Not urgent, but you might want to check in before Saturday.

⏰ STILL PENDING:

- Confirm Tuesday meeting - Alice (**5 days old**, asked 3x)
- Send design files - Bob (urgent, 2 days old)
- Review contract - Lawyer (low priority, 1 week old)

💡 COMMUNICATION INSIGHTS:

**Relationships that need attention:**
- Alice: Tone shifted from casual to "please let me know" - 
  she might be frustrated you haven't confirmed yet
- Bob: This is the second follow-up - shows it's important to him

**Quiet conversations worth reviving:**
- Haven't heard from Priya in 2 weeks (you asked about her project)
- Charlie went quiet after you said you'd think about his idea

📝 SUGGESTED ACTIONS:

**For Alice:**
"Hey! Sorry for the delay - yes, Tuesday works. That restaurant 
looks perfect, let's do 7pm?"

**For Bob:**
"On it - will have files to you by 3pm today. Thanks for the patience!"

**For Priya (re-engage):**
"Hey Priya! Been thinking about that project you mentioned - 
how's it going?"

Did you complete: "Confirm Tuesday meeting with Alice"?
[✅ Done] [⏭️ Still pending] [❌ Won't do] [💬 Draft reply]
```

## First-Time Setup

When a user first installs the skill, guide them through interactive setup:

1. **Authenticate wacli-readonly**
   - Run `wacli-readonly auth --qr-file /tmp/whatsapp-qr.png` (in sandbox)
   - Send QR code image to user
   - Wait for authentication confirmation

2. **List available groups**
   - Run `wacli-readonly groups list` (in sandbox)
   - Show user their WhatsApp groups
   - Ask which groups to include in summaries

3. **Configure preferences**
   - Ask about priority contacts
   - Confirm summary timing (default: 11am daily)
   - Confirm tracking features (sentiment, commitments, etc.)

4. **Create cron jobs**
   - Set up WhatsApp sync cron (10:30 AM, isolated session)
   - Set up daily summary cron (11:00 AM, isolated session)
   - Confirm both are scheduled correctly

5. **Test run**
   - Generate first summary to verify setup
   - Deliver via Telegram

## Usage

**IMPORTANT: All thoughtful operations run in sandbox.**

When generating summaries:

1. Use the `thoughtful` skill
2. Run scripts in sandbox: `exec("~/clawd/skills/thoughtful/scripts/generate-summary.sh", {host: "sandbox"})`
3. Read generated prompt from `thoughtful-data/context/last-prompt.txt`
4. Use OpenClaw's LLM for summary generation
5. Deliver via current channel

The skill will:
- Fetch messages from wacli-readonly (sandbox)
- Process and analyze conversations
- Generate thoughtful summary using OpenClaw LLM
- Track tasks and relationship insights
- Deliver warm, conversational summary

## Cron Setup

**IMPORTANT:** 
- **Always use `sessionTarget: "isolated"`** - runs independently
- **Never use `sessionTarget: "main"`** - will not deliver properly
- All operations run in sandbox
- **Two crons total:** sync + summary, each running 3x daily
- **Sync runs 30 minutes before each summary** to ensure fresh data

### WhatsApp Sync (3x daily)
Runs at 10:30 AM, 5:30 PM, 10:30 PM
```json
{
  "name": "wacli-sync-daily",
  "schedule": {"kind": "cron", "expr": "30 10,17,22 * * *", "tz": "Asia/Calcutta"},
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Run WhatsApp sync:\n\n1. Kill any stuck wacli processes: `pkill -9 wacli-readonly` (sandbox)\n2. Run `wacli-readonly sync` in sandbox (let it complete)\n3. Report: 'WhatsApp sync completed' or any errors",
    "deliver": true,
    "channel": "telegram",
    "to": "-1003893728810:topic:38"
  }
}
```

### Thoughtful Summary (3x daily)
Runs at 11:00 AM, 6:00 PM, 11:00 PM
```json
{
  "name": "thoughtful-daily",
  "schedule": {"kind": "cron", "expr": "0 11,18,23 * * *", "tz": "Asia/Calcutta"},
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Run thoughtful summary:\n\n1. Kill any stuck wacli processes: `pkill -9 wacli-readonly` (sandbox)\n2. Run `~/clawd/skills/thoughtful/scripts/generate-summary.sh` in sandbox\n3. Read the generated prompt from `thoughtful-data/context/last-prompt.txt`\n4. Create a warm, thoughtful summary following the communication coach framework\n5. Deliver via Telegram to Clawdgroup topic",
    "deliver": true,
    "channel": "telegram",
    "to": "-1003893728810:topic:38"
  }
}
```

**Why 3x daily?**
- Catch messages throughout the day without missing important updates
- Morning (11 AM): Start your day informed
- Evening (6 PM): Stay on top of afternoon conversations
- Night (11 PM): End-of-day catch-up before bed

**Why separate sync + summary?**
- WhatsApp sync can take time and needs fresh data before analysis
- 30-minute gap allows sync to complete before summary generation
- Using comma-separated hours in cron keeps it simple (2 crons total)

**Note:** The agent will set this up automatically during first-time configuration. Users can adjust the timing during setup.

## Privacy & Security

- All data stored locally in `~/clawd/whatsapp/`
- wacli-readonly database in `~/.wacli` (read-only, no sending)
- No external services except OpenClaw LLM for summaries
- All operations run in sandbox for isolation

## Tracking Features Explained

### Sentiment Trends
Detects if someone's tone is shifting:
- "Getting frustrated" (multiple follow-ups, shorter messages)
- "Going quiet" (reduced frequency, shorter replies)
- "More engaged" (longer messages, asking questions)

### Response Time Patterns
Tracks how long you typically take to reply per person:
- Helps identify if you're slower than usual with someone
- Flags when your delay might be noticed

### Recurring Topics
Notices patterns like:
- "Bob always asks about project updates on Fridays"
- "Alice sends restaurant links before dinner plans"

### Commitment Tracking
Extracts promises you made:
- "I'll send that by Tuesday"
- "Let me think about it and get back to you"
- "I'll check and let you know"

Flags if you haven't followed through.

### Important Dates
Catches mentions of:
- Birthdays, anniversaries
- Deadlines, launch dates
- Meetings, events
- "Next week," "end of month," etc.

### Decision Tracking
Remembers choices you made:
- "Let's go with Option A"
- "I decided not to attend"
- "We agreed on 7pm"

Helps you stay consistent and avoid contradicting yourself later.

## Tips for Best Results

1. **Whitelist carefully** - Only add groups you actively care about
2. **Mark priority contacts** - VIPs always show in summary
3. **Review summaries daily** - Interactive task completion keeps tracking accurate
4. **Use conversation starters** - They're tailored to your actual context
5. **Act on relationship insights** - Small check-ins prevent bigger issues

## Philosophy

This isn't about productivity hacks or inbox zero. It's about staying human in your digital communication:

- **Remember what matters** to people
- **Show up consistently** in relationships
- **Communicate with intention**, not just reaction
- **Catch small things** before they become big things

Your relationships deserve better than "sorry, forgot to reply." This helps you be the communicator you want to be.

## [Additional Markdown]

### README.md

# Thoughtful - Skill Directory

This directory contains scripts and documentation for the thoughtful skill.

Data is stored separately in `${WORKDIR}/thoughtful-data/` (defaults to `~/clawd/thoughtful-data/`).

## Structure

**Skill directory:** `${WORKDIR}/skills/thoughtful/`
```
skills/thoughtful/
├── SKILL.md
├── README.md
└── scripts/
    ├── generate-summary.sh
    └── process-and-summarize.js
```

**Data directory:** `${WORKDIR}/thoughtful-data/`
```
thoughtful-data/
├── config.json          # Your preferences and settings
├── state.json           # Processing state (last run, counts)
├── tasks.json           # Pending tasks, commitments, waiting-on items
├── people.json          # Relationship tracking per contact
├── summaries/           # Historical summaries (one per day)
└── context/             # Temporary processing data
    ├── recent-messages.json
    ├── recent-chats.json
    └── last-prompt.txt
```

## Quick Start

### 1. Configure Whitelisted Groups

Edit `config.json` and add groups you want to track:

```json
{
  "whitelistGroups": [
    {
      "jid": "120363421500795949@g.us",
      "name": "House party",
      "priority": "medium"
    }
  ]
}
```

To find group JIDs:
```bash
wacli-readonly groups list --json | jq '.[] | {jid: .JID, name: .Name}'
```

### 2. Generate Summary Manually

```bash
cd ~/clawd/skills/thoughtful/scripts
./generate-summary.sh
```

This will:
1. Fetch messages from wacli-readonly
2. Process and filter based on config
3. Generate prompt for LLM
4. Save to `context/last-prompt.txt`

### 3. Review the Prompt

```bash
cat ~/clawd/thoughtful-data/context/last-prompt.txt
```

This is what will be sent to the LLM to generate your summary.

### 4. Set Up Daily Cron

Create a cron job in OpenClaw:

```json
{
  "name": "thoughtful-daily",
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *",
    "tz": "Asia/Calcutta"
  },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Generate WhatsApp communication summary using the thoughtful skill",
    "deliver": true,
    "channel": "telegram"
  }
}
```

## Configuration Options

### Chat Filtering

```json
{
  "includeAllDMs": true,          // Include all direct messages
  "whitelistGroups": [...],       // Only these groups
  "blacklistGroups": [...],       // Never these groups (overrides whitelist)
  "priorityContacts": [...]       // Always highlight these people
}
```

### Tracking Features

```json
{
  "trackSentiment": true,         // Detect tone shifts
  "trackResponseTime": true,      // Your reply patterns
  "trackRecurringTopics": true,   // Conversation patterns
  "trackCommitments": true,       // Promises you made
  "trackImportantDates": true,    // Events, deadlines
  "trackDecisions": true          // Choices you made
}
```

### Summary Options

```json
{
  "defaultTimeRange": "24h",
  "includeWaitingOn": true,
  "includePendingTasks": true,
  "includeRelationshipInsights": true,
  "communicationCoachMode": true,
  "tone": "warm, direct, emotionally intelligent"
}
```

## Data Files Explained

### tasks.json

Tracks action items across conversations:

- **tasks**: Things you need to do
- **waitingOn**: Things you're waiting for others to do
- **scheduled**: Meetings/events mentioned
- **commitments**: Promises you made
- **decisions**: Choices you made

### people.json

Per-contact relationship tracking:

- Response time patterns
- Sentiment trends
- Conversation frequency
- Important notes

### state.json

Processing metadata:

- Last processed timestamp
- Total messages processed
- Chats tracked
- First run flag

## Manual Testing

### Test Summary Generation

```bash
# Generate and view prompt
~/clawd/skills/thoughtful/scripts/generate-summary.sh
cat ~/clawd/thoughtful-data/context/last-prompt.txt

# Test with different time ranges
~/clawd/skills/thoughtful/scripts/generate-summary.sh "3 days"
```

### View Recent Messages

```bash
wacli-readonly messages list --limit 50
```

### View Chats

```bash
wacli-readonly chats list --limit 20
```

### Search for Specific Keywords

```bash
wacli-readonly messages search "meeting" --limit 10
```

## Integration with OpenClaw

The skill is designed to work with OpenClaw's LLM capabilities. The processing script:

1. Fetches and filters messages
2. Builds structured data
3. Generates communication coach prompt
4. (Future) Calls OpenClaw LLM API
5. Delivers summary via Telegram

For now, the prompt is saved to `context/last-prompt.txt` for manual testing.

## Privacy & Security

- All data stored locally (no cloud sync)
- wacli-readonly is read-only (can't send messages)
- Scripts run in sandbox for isolation
- No external API calls except OpenClaw LLM

## Troubleshooting

### No messages found

- Check wacli-readonly is authenticated: `wacli-readonly auth status`
- Verify sync is working: `wacli-readonly chats list`

### Groups not showing

- Add JID to whitelistGroups in config.json
- Get JIDs: `wacli-readonly groups list --json`

### Script fails

- Check Node.js is installed: `node --version`
- Make scripts executable: `chmod +x ~/clawd/skills/thoughtful/scripts/*.sh`
- Run in sandbox: use proper exec call with host="sandbox"

## Next Steps

1. Test manual summary generation
2. Review and adjust config
3. Set up daily cron
4. Integrate LLM API call in process-and-summarize.js
5. Add interactive task completion (Telegram buttons)

## Philosophy

This isn't just a notification system - it's a communication partner that helps you:

- Remember what matters to people
- Show up consistently in relationships
- Communicate with intention, not just reaction
- Catch small things before they become big things

Your relationships deserve better than "sorry, forgot to reply."


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "regalstreak",
  "slug": "thoughtful",
  "displayName": "Thoughtful",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770385130274,
    "commit": "https://github.com/openclaw/skills/commit/853a36f014ec1689b78e1ffc0f48053f9a7dc302"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770039511441,
      "commit": "https://github.com/clawdbot/skills/commit/b444d6e71e557447545b81b642fb820cf2d63151"
    }
  ]
}
```

### scripts/generate-summary.sh

```shell
#!/bin/bash
# Thoughtful - Summary Generator
# Fetches messages, analyzes, generates human summary

set -euo pipefail

# Use OpenClaw workdir or fallback to ~/clawd
WORKDIR="${OPENCLAW_WORKDIR:-$HOME/clawd}"
DATA_DIR="$WORKDIR/thoughtful-data"
SKILL_DIR="$WORKDIR/skills/thoughtful"
WACLI="wacli-readonly"

# Default time range
SINCE="${1:-24h}"

# Create data dir if doesn't exist
mkdir -p "$DATA_DIR/context"

echo "🔄 Generating thoughtful summary (since: $SINCE)..."

# 1. Fetch new messages
echo "📥 Fetching messages..."
$WACLI messages list --json --limit 1000 > "$DATA_DIR/context/recent-messages.json"

# 2. Fetch chats
echo "💬 Fetching chats..."
$WACLI chats list --json --limit 100 > "$DATA_DIR/context/recent-chats.json"

# 3. Process data and generate summary
echo "🧠 Analyzing and generating summary..."
node "$SKILL_DIR/scripts/process-and-summarize.js" "$DATA_DIR" "$SINCE"

echo "✅ Summary generated!"
```

### scripts/process-and-summarize.js

```javascript
#!/usr/bin/env node
/**
 * Thoughtful - Summary Processor
 * 
 * Analyzes messages, tracks tasks/relationships, generates human summary
 */

const fs = require('fs');
const path = require('path');

// Get data directory from command line argument
const DATA_DIR = process.argv[2] || path.join(process.env.HOME, 'clawd', 'thoughtful-data');

// Load tracking data
function loadJSON(filename) {
  const filepath = path.join(DATA_DIR, filename);
  if (!fs.existsSync(filepath)) {
    console.error(`Missing file: ${filepath}`);
    return null;
  }
  return JSON.parse(fs.readFileSync(filepath, 'utf8'));
}

function saveJSON(filename, data) {
  const filepath = path.join(DATA_DIR, filename);
  fs.writeFileSync(filepath, JSON.stringify(data, null, 2));
}

async function main() {
  console.log('📊 Loading tracking data...');
  
  const config = loadJSON('config.json');
  const state = loadJSON('state.json');
  const tasks = loadJSON('tasks.json');
  const people = loadJSON('people.json');
  
  console.log('📥 Loading messages...');
  const messagesData = loadJSON('context/recent-messages.json');
  const chatsData = loadJSON('context/recent-chats.json');
  
  if (!messagesData || !chatsData) {
    console.error('Failed to load message data');
    process.exit(1);
  }
  
  // Extract messages and chats from wacli-readonly JSON structure
  const messages = messagesData.data?.messages || [];
  const chats = chatsData.data || [];
  
  console.log(`Loaded ${messages.length} messages from ${chats.length} chats`);
  
  // Filter messages based on config
  const filteredMessages = filterMessages(messages, chats, config);
  console.log(`Filtered to ${filteredMessages.length} relevant messages`);
  
  // Build structured data for LLM
  const summaryInput = buildSummaryInput(filteredMessages, chats, tasks, people, config);
  
  // Generate summary prompt
  const prompt = buildCommunicationCoachPrompt(summaryInput);
  
  // Save prompt for manual testing
  fs.writeFileSync(path.join(DATA_DIR, 'context/last-prompt.txt'), prompt);
  console.log(`💾 Saved prompt to ${DATA_DIR}/context/last-prompt.txt`);
  
  console.log('\n📝 Summary input ready!');
  console.log('Next step: Use OpenClaw LLM to generate summary from prompt');
  console.log('\nTo test manually:');
  console.log(`  cat ${DATA_DIR}/context/last-prompt.txt`);
  
  // TODO: Call OpenClaw LLM API here
  // For now, we just prepare the data
  
  // Update state
  state.lastProcessed = new Date().toISOString();
  state.totalMessagesProcessed += filteredMessages.length;
  state.chatsTracked = chats.length;
  state.firstRun = false;
  saveJSON('state.json', state);
}

function filterMessages(messages, chats, config) {
  // Filter based on config: all DMs + whitelisted groups
  const whitelistJIDs = new Set(config.chats.whitelistGroups.map(g => g.jid));
  
  return messages.filter(msg => {
    const chat = chats.find(c => c.JID === msg.ChatJID);
    if (!chat) return false;
    
    // Include all DMs
    if (chat.Kind === 'dm') return true;
    
    // Include whitelisted groups
    if (chat.Kind === 'group' && whitelistJIDs.has(chat.JID)) return true;
    
    return false;
  });
}

function buildSummaryInput(messages, chats, tasks, people, config) {
  // Group messages by chat
  const messagesByChat = {};
  messages.forEach(msg => {
    if (!messagesByChat[msg.ChatJID]) {
      messagesByChat[msg.ChatJID] = [];
    }
    messagesByChat[msg.ChatJID].push(msg);
  });
  
  // Build structured input
  const dms = [];
  const groups = [];
  
  Object.entries(messagesByChat).forEach(([chatJID, chatMessages]) => {
    const chat = chats.find(c => c.JID === chatJID);
    if (!chat) return;
    
    const chatSummary = {
      jid: chatJID,
      name: chat.Name || chatJID,
      kind: chat.Kind,
      messageCount: chatMessages.length,
      messages: chatMessages.map(m => ({
        from: m.ChatName || 'Unknown',
        text: m.Text || m.DisplayText || '[media]',
        timestamp: m.Timestamp,
        fromMe: m.FromMe
      })),
      lastMessage: chat.LastMessageTS
    };
    
    if (chat.Kind === 'dm') {
      dms.push(chatSummary);
    } else {
      groups.push(chatSummary);
    }
  });
  
  return {
    timeRange: '24 hours',
    dms,
    groups,
    pendingTasks: tasks.tasks.filter(t => t.status === 'pending'),
    waitingOn: tasks.waitingOn || [],
    scheduled: tasks.scheduled || [],
    commitments: tasks.commitments || [],
    totalMessages: messages.length,
    config: {
      includeRelationshipInsights: config.summary.includeRelationshipInsights,
      communicationCoachMode: config.summary.communicationCoachMode,
      tone: config.summary.tone
    }
  };
}

function buildCommunicationCoachPrompt(input) {
  return `You are a thoughtful communication coach with a practical, emotionally intelligent lens.

Your role is to help Neil improve how he communicates in his relationships with peers, colleagues, and friends.

## Context

You have access to Neil's WhatsApp messages from the last ${input.timeRange}. Here's the data:

### Direct Messages (${input.dms.length} conversations):
${JSON.stringify(input.dms, null, 2)}

### Groups (${input.groups.length} conversations):
${JSON.stringify(input.groups, null, 2)}

### Pending Tasks (${input.pendingTasks.length} items):
${JSON.stringify(input.pendingTasks, null, 2)}

### Waiting On (${input.waitingOn.length} items):
${JSON.stringify(input.waitingOn, null, 2)}

## Your Task

Create a warm, conversational summary that helps Neil:

1. **Catch what's slipping** - Has he left anything hanging that needs a reply or closure?
2. **Notice tone shifts** - Has the tone or sentiment in any relationship shifted that he hasn't acknowledged?
3. **Find good moments** - Are there good opportunities to check in or express appreciation?
4. **Get conversation starters** - Provide specific prompts he can send to start/restart conversations
5. **Re-engage without awkwardness** - Guide him on which quiet conversations to revive and how

## Format

Use this structure:

**Morning, Neil! ☀️**

Here's your WhatsApp catch-up:

**🆕 WHAT'S NEW (last ${input.timeRange}):**

[For each DM with activity, write 2-3 sentences about what happened and if action is needed. Be specific, warm, and point out urgency/tone.]

[For groups, briefly summarize. Only detail if something needs attention.]

**⏰ STILL PENDING:**

[List pending tasks from earlier. Note how long they've been pending. Flag if someone has followed up multiple times.]

**💡 COMMUNICATION INSIGHTS:**

[Analyze relationship dynamics. Has anyone's tone shifted? Are conversations going quiet? Who might need attention?]

**Quiet conversations worth reviving:**
[List people who went silent after Neil asked them something or after they asked him something.]

**📝 SUGGESTED ACTIONS:**

[For 2-3 most important items, provide specific message drafts Neil can send. Make them sound like him - warm but direct.]

**For re-engaging quiet conversations:**
[Provide natural, non-apologetic ways to restart conversations that went quiet.]

---

Did you complete: "[most urgent pending task]"?
[Note: The user will respond with buttons in Telegram]

## Tone

${input.config.tone}

- No fluff, but not robotic
- Like a work buddy catching you up after lunch
- Point out patterns ("Alice has asked 3 times...")
- Gentle nudges on pending stuff
- Natural, conversational language

Generate the summary now:`;
}

main().catch(err => {
  console.error('Error:', err);
  process.exit(1);
});
```

