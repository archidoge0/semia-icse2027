---
name: gmail-inbox-zero
description: Gmail Inbox Zero Triage - Interactive inbox management using gog CLI with Telegram buttons. Use when the user wants to achieve inbox zero, triage their Gmail inbox interactively, process ALL inbox messages (read and unread) with AI summaries and batch actions (archive, filter, unsubscribe). OAuth-based, no passwords needed.
---

# Gmail Inbox Zero Triage

Achieve inbox zero with AI-powered email triage! Process ALL Gmail inbox messages interactively with summaries and batch actions using OAuth (no passwords needed).

## Features

✅ **OAuth-based** - No passwords, secure authentication via gog  
✅ **AI summaries** - Quick 1-line summary of each email  
✅ **Batch processing** - Queue actions instantly, execute at the end  
✅ **Telegram buttons** - Archive, Filter, Unsubscribe, View  
✅ **Inbox zero focus** - Process ALL inbox messages (read + unread)  
✅ **Fast workflow** - No waiting between actions

## Workflow

1. **User triggers:** "Triage my emails" or "Process my inbox"
2. **Fetch ALL inbox messages** from Gmail (up to 20 at a time)
3. **Display all emails at once** with:
   - Subject and sender
   - AI-generated summary (1 line)
   - Telegram inline buttons for actions
4. **User clicks actions** for each email (queued instantly, no API calls yet)
5. **User clicks "Done"** button to execute all queued actions in batch
6. **Repeat until inbox zero!** 🎯

## Prerequisites

**Requires:** `gog` CLI with authenticated Gmail account.

Check if already set up:
```bash
gog auth list
```

If not set up, user needs to run `gog auth add` (see gog skill for OAuth setup).

Set environment variable for keyring password:
```bash
export GOG_KEYRING_PASSWORD="your-password"
```

## Telegram Button Layout

Each email displays with 4 action buttons:

```
[📥 Archive] [🔍 Filter]
[🚫 Unsub]   [📧 View]
```

- **📥 Archive** - Remove from inbox, mark as read
- **🔍 Filter** - Create filter to auto-archive future emails from sender
- **🚫 Unsubscribe** - Find and open unsubscribe link
- **📧 View** - Show full email content
- **No click** = Skip (leave in inbox)

At the end:
```
[✅ Done - Execute All Actions]
```

## Action Queue System

Actions are queued using short callback codes to avoid Telegram's 64-char limit:

- `q:a:0` = queue archive, message index 0
- `q:f:0` = queue filter, message index 0  
- `q:u:0` = queue unsubscribe, message index 0
- `q:v:0` = view full email, message index 0 (executes immediately)
- `q:done` = execute all queued actions

Queue is managed via `scripts/queue_manager.py` and stored in `action_queue.json`.

## Scripts

### gog_processor.py

Main processor for Gmail operations via gog CLI.

**List inbox messages:**
```bash
python3 scripts/gog_processor.py list <account> [limit]
```

**Archive a message:**
```bash
python3 scripts/gog_processor.py archive <account> <msg_id>
```

**Find unsubscribe link:**
```bash
python3 scripts/gog_processor.py unsubscribe <account> <msg_id>
```

**Create filter:**
```bash
python3 scripts/gog_processor.py filter <account> "<from_header>"
```

**Get message body:**
```bash
python3 scripts/gog_processor.py body <account> <msg_id>
```

### queue_manager.py

Manages action queue for batch execution.

**Add action to queue:**
```bash
python3 scripts/queue_manager.py add <action> <msg_id> [from_header]
```

**Get queue:**
```bash
python3 scripts/queue_manager.py get
```

**Clear queue:**
```bash
python3 scripts/queue_manager.py clear
```

### execute_queue.py

Executes all queued actions in batch.

```bash
python3 scripts/execute_queue.py <account>
```

Returns JSON with results of all executed actions.

## Implementation Steps

1. **Load current batch:** Fetch inbox messages and save to `current_batch.json`
2. **Display all emails:** Show each with summary and buttons
3. **Handle button callbacks:**
   - Archive/Filter/Unsub: Add to queue via `queue_manager.py`
   - View: Fetch and display full email immediately
   - Done: Execute queue via `execute_queue.py`
4. **Show results:** Report archived count and remaining inbox count
5. **Repeat if needed:** Fetch next batch or celebrate inbox zero

## AI Summary Guidelines

Generate concise 1-line summaries:

- **Receipts/Invoices:** "Payment receipt for $X. Financial record."
- **Security alerts:** "Security notification about [action]. [Important/Standard] alert."
- **Newsletters:** "Newsletter about [topic]. No action required."
- **Calendar:** "Calendar [event type] for [date/time]."
- **Legal:** "Legal [document type]. [Brief context]."

Keep it simple, factual, and action-oriented.

## Security Notes

- **OAuth-based authentication** - No passwords needed, uses gog's OAuth tokens
- **Tokens stored securely** by gog CLI in system keychain
- **Read/modify permissions** - gog only gets access to what user grants
- **Queue stored locally** - Action queue is temporary, cleared after execution

## Error Handling

Common issues:
- **gog not authenticated:** Run `gog auth add <account>`
- **Account not found:** Check `gog auth list` for available accounts
- **No inbox messages:** Success state - inbox zero achieved!
- **Permission denied:** User may need to re-authenticate with gog
- **Keyring password:** Set `GOG_KEYRING_PASSWORD` environment variable

## Dependencies

- **gog CLI** - Must be installed and authenticated (see gog skill)
- **Python 3** - Standard library only (subprocess, json, re, pathlib)

No additional pip packages needed.

## Tips for Best Experience

- **Process regularly:** Triage inbox daily to maintain inbox zero
- **Use filters liberally:** Auto-archive recurring newsletters and notifications
- **Archive aggressively:** If you don't need it now, archive it (searchable in All Mail)
- **Batch mode is fast:** Process 10-20 emails in under a minute
- **Trust the summaries:** AI summaries are accurate for quick decisions

## [Additional Markdown]

### CLAWHUB-SUBMISSION.md

# Gmail Inbox Zero Triage - ClawdHub Submission

## Basic Info

**Skill Name:** Gmail Inbox Zero Triage  
**Category:** Productivity / Email Management  
**Version:** 1.0.0  
**Author:** Ryan Burns (@poisondminds)  
**License:** MIT (or as per Clawdbot skills)

## Short Description (1 line)

Achieve inbox zero 10x faster with AI-powered Gmail triage and Telegram batch actions.

## Long Description

Gmail Inbox Zero Triage helps you process your Gmail inbox efficiently with AI-powered summaries and interactive Telegram buttons.

**Key Features:**
- 🤖 AI summaries - Get 1-line summaries of each email for quick decisions
- ⚡ Batch processing - Queue actions instantly, execute all at once
- 📱 Telegram buttons - Archive, Filter, Unsubscribe, View with one tap
- 🎯 Inbox zero - Process ALL messages (read + unread) until inbox is empty
- 🔒 OAuth secure - No passwords, uses gog CLI for authentication
- 🚀 10x faster - Process 10-20 emails in 60-90 seconds vs 5+ minutes

**How It Works:**
1. Say "triage my emails" to your Clawdbot agent
2. See all inbox emails at once with AI summaries
3. Click action buttons to queue decisions
4. Hit "Done" to execute everything in batch
5. Achieve inbox zero! 🎉

**Perfect for:**
- Busy professionals drowning in email
- Inbox zero enthusiasts
- Anyone who wants to process email faster
- People comfortable with AI-assisted decisions

## Screenshots/Demo

(Recommended to include)

**Text example:**
```
📬 Inbox Triage - 5 messages

1/5 Amazon: Your order has shipped
💡 Shipping notification. Package arrives Thursday.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

2/5 LinkedIn: New job recommendations  
💡 Newsletter with job suggestions. No action required.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

...

[✅ Done - Execute All Actions]

---
🎉 Done! Archived 4 emails.
📬 Inbox: 1 message remaining
```

## Requirements

**Platform:**
- Clawdbot with Telegram channel configured

**Dependencies:**
- gog CLI (https://gogcli.sh) - OAuth for Gmail
- Python 3 (standard library only, no pip packages)
- Gmail account

**Setup Time:** ~5 minutes

## Installation Instructions

1. Install gog CLI:
   ```bash
   brew install steipete/tap/gogcli
   ```

2. Authenticate Gmail:
   ```bash
   gog auth add your@gmail.com --services gmail
   export GOG_KEYRING_PASSWORD="your-password"
   ```

3. Install skill:
   ```bash
   clawdbot skills install gmail-inbox-zero.skill
   ```

4. Use it:
   Say "triage my emails" or "process my inbox"

Full setup guide included in download.

## Tags/Keywords

inbox-zero, gmail, email, productivity, triage, telegram, batch-processing, ai-summaries, oauth, workflow, automation

## Technical Details

**Scripts:**
- `gog_processor.py` - Gmail operations via gog CLI
- `queue_manager.py` - Action queue management
- `execute_queue.py` - Batch execution engine

**Actions:**
- Archive (remove from inbox)
- Filter (auto-archive future emails from sender)
- Unsubscribe (find and show unsubscribe link)
- View (display full email content)

**Security:**
- OAuth-based authentication (no passwords)
- Tokens stored securely in system keychain
- No user data stored in skill
- All actions require user confirmation via buttons

## Support

**Documentation:** Included in skill package  
**Issues:** https://github.com/clawdbot/clawdbot/issues  
**Community:** https://discord.com/invite/clawd  

## File

**Filename:** gmail-inbox-zero.skill  
**Size:** 17 KB  
**Format:** .skill (Clawdbot skill package)

## Additional Links

- **gog CLI:** https://gogcli.sh
- **Clawdbot Docs:** https://docs.clawd.bot
- **Setup Guide:** (include SETUP.md link)

## Why This Skill?

Traditional email clients force you to process emails one-by-one with constant loading delays. Gmail Inbox Zero Triage shows ALL your emails at once with AI summaries, lets you queue actions instantly, and executes everything in batch at the end.

**Result:** 10x faster email processing and consistent inbox zero! ⚡

---

## Submission Checklist

- [x] Skill file ready (gmail-inbox-zero.skill)
- [x] Description complete
- [x] Screenshots/demo text provided
- [x] Installation instructions clear
- [x] Dependencies listed
- [x] Support links included
- [x] Tags/keywords added
- [x] No sensitive data in package
- [x] Tested and working

**Status:** Ready to submit! ✅

### OVERVIEW.md

# Gmail Inbox Zero Triage - Publishing Package

## Skill Overview

**Name:** Gmail Inbox Zero Triage  
**File:** `gmail-inbox-zero.skill`  
**Type:** Email productivity / Inbox management  
**Platform:** Gmail via gog CLI + Telegram

## What It Does

Interactive AI-powered email triage that helps users achieve and maintain inbox zero by:
- Processing ALL inbox messages (read + unread) at once
- Providing AI-generated summaries for quick decisions
- Offering interactive Telegram buttons for batch actions
- Executing all actions at the end (fast, efficient)

## Key Features

✅ **OAuth-based** - Secure, no passwords needed (uses gog CLI)  
✅ **AI summaries** - 1-line summary per email for quick triage  
✅ **Batch processing** - Queue actions instantly, execute at end  
✅ **Telegram buttons** - Archive, Filter, Unsubscribe, View  
✅ **Inbox zero focus** - Process everything until inbox is empty  
✅ **Fast workflow** - No API calls between actions

## Files Included

```
gmail-inbox-zero/
├── SKILL.md                   # Main skill documentation
├── README.md                  # User-facing readme
├── scripts/
│   ├── gog_processor.py       # Gmail operations via gog
│   ├── queue_manager.py       # Action queue management
│   └── execute_queue.py       # Batch execution
├── references/
│   └── gmail-filters.md       # Gmail filter creation guide
├── action_queue.json          # Queue state (empty template)
└── current_batch.json         # Current batch state (empty template)
```

## User Experience

1. User says: "Triage my emails"
2. Agent shows all inbox emails with summaries and buttons
3. User clicks actions (Archive/Filter/Unsub/View) - queued instantly
4. User clicks "Done" - all actions execute in batch
5. Agent reports results and new inbox count
6. Repeat until inbox zero! 🎉

## Sample Output

```
📬 Inbox Triage - 5 messages

1/5 Amazon: Your order has shipped
💡 Shipping notification. Package arrives Thursday.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

2/5 LinkedIn: New job recommendations  
💡 Newsletter with job suggestions. No action required.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

3/5 Stripe: Payment receipt #12345
💡 Payment receipt for $20. Financial record.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

---

⚡ Click actions above, then hit Done to execute!
💡 Don't click anything to skip an email

[✅ Done - Execute All Actions]
```

## Dependencies

- **gog CLI** - https://gogcli.sh (OAuth for Gmail)
- **Python 3** - Standard library only (no pip packages)
- **Telegram** - For inline buttons (works with Clawdbot Telegram channel)

## Setup Requirements

1. Install gog CLI (`brew install steipete/tap/gogcli`)
2. Authenticate Gmail: `gog auth add your@gmail.com --services gmail`
3. Set keyring password: `export GOG_KEYRING_PASSWORD="password"`
4. Install skill: Extract to Clawdbot skills directory

## Testing Checklist

✅ Fetches all inbox messages (read + unread)  
✅ Displays AI summaries for each email  
✅ Telegram buttons work (Archive/Filter/Unsub/View)  
✅ Actions queue correctly  
✅ "Done" button executes all queued actions  
✅ Archive removes emails from inbox  
✅ View shows full email content  
✅ Handles empty inbox gracefully  
✅ Reports correct inbox count after execution  
✅ Works with OAuth (no passwords)

## Performance

- **Fetch emails:** ~1-2 seconds (Gmail API)
- **Display batch:** Instant (all at once)
- **Queue actions:** Instant (no API calls)
- **Execute batch:** ~1-2 seconds per action (Gmail API)
- **Total time for 10 emails:** ~60-90 seconds (vs 5+ minutes one-by-one)

## Use Cases

- Daily inbox maintenance
- Clearing backlog after vacation
- Quick email triage sessions
- Achieving and maintaining inbox zero
- Processing newsletters and notifications efficiently

## Target Audience

- Busy professionals with email overload
- Inbox zero enthusiasts
- Anyone who wants to process email faster
- Gmail users comfortable with archiving
- People who trust AI summaries for quick decisions

## Publishing Checklist

- [x] Skill validated and packaged
- [x] Documentation complete (SKILL.md, README.md)
- [x] Setup guide written
- [x] All features tested and working
- [x] Dependencies documented
- [x] Error handling in place
- [x] Security notes included
- [x] Example output provided

## Distribution Files

1. **gmail-inbox-zero.skill** - Main skill package (ready to install)
2. **GMAIL-INBOX-ZERO-SETUP.md** - Setup guide for users
3. **GMAIL-INBOX-ZERO-SUMMARY.md** - This file (publishing overview)

## Installation Command

```bash
# Option 1: Install from file
clawdbot skills install gmail-inbox-zero.skill

# Option 2: Extract manually
python3 -m zipfile -e gmail-inbox-zero.skill /path/to/clawdbot/skills/
```

## Support & Links

- **Documentation:** Included in skill (SKILL.md)
- **gog CLI:** https://gogcli.sh
- **Clawdbot:** https://docs.clawd.bot
- **Community:** https://discord.com/invite/clawd
- **Issues:** https://github.com/clawdbot/clawdbot/issues

---

**Status:** ✅ Ready for publishing  
**Version:** 1.0.0  
**Last Updated:** 2026-02-09  
**Tested:** ✅ All features working

### README.md

# Gmail Inbox Zero Triage - Release Package

📬 **Achieve inbox zero with AI-powered email triage for Gmail!**

## 📦 What's Included

- **gmail-inbox-zero.skill** - The skill package (ready to install)
- **SHARE.md** - Public sharing page (post this online)
- **SETUP.md** - Complete setup guide for users
- **OVERVIEW.md** - Technical details and publishing info

## 🚀 Quick Start

**For users:**
1. Download `gmail-inbox-zero.skill`
2. Install: `clawdbot skills install gmail-inbox-zero.skill`
3. Follow **SETUP.md** for configuration
4. Say "triage my emails" to start!

**For sharing:**
- Post **SHARE.md** as your public description
- Link to `gmail-inbox-zero.skill` for download
- Point users to **SETUP.md** for help

## ✨ What It Does

- Process ALL Gmail inbox messages with AI summaries
- Interactive Telegram buttons (Archive/Filter/Unsubscribe/View)
- Batch execution - queue actions, execute at the end
- OAuth-based - secure, no passwords
- Fast workflow - 10x faster than traditional email

## 📊 File Sizes

```
gmail-inbox-zero.skill    17 KB  (compressed)
SHARE.md                   4 KB  (public page)
SETUP.md                   3 KB  (user guide)
OVERVIEW.md                5 KB  (technical)
```

## 🔒 Security

✅ No user data included  
✅ No credentials or keys  
✅ OAuth-based authentication  
✅ Safe to share publicly  

## 📋 Sharing Checklist

- [x] Skill packaged and validated
- [x] All documentation complete
- [x] Security verified (no sensitive data)
- [x] Setup guide written
- [x] Public description ready (SHARE.md)
- [x] Ready for distribution

## 🌐 Where To Share

Suggested platforms:
- **GitHub** - Create a release with the .skill file
- **ClawdHub** - https://clawdhub.com (skill marketplace)
- **Discord** - Clawdbot community server
- **Reddit** - r/productivity, r/Gmail
- **Twitter/X** - Demo video + download link
- **Your blog/website** - Full write-up

## 📝 Suggested Post

Use **SHARE.md** as your template, or this quick version:

> 📬 **Gmail Inbox Zero Triage** - New Clawdbot skill!
> 
> Process your Gmail inbox 10x faster with AI summaries and batch actions.
> 
> ✨ Features:
> - AI-powered email summaries
> - Telegram inline buttons
> - Batch processing (queue → execute)
> - Inbox zero focus
> 
> Download: [link to gmail-inbox-zero.skill]
> Setup guide: [link to SETUP.md]
> 
> Get to inbox zero in minutes! ⚡

## 🔗 Useful Links

- **Clawdbot:** https://clawd.bot
- **Docs:** https://docs.clawd.bot
- **Community:** https://discord.com/invite/clawd
- **ClawdHub:** https://clawdhub.com
- **gog CLI:** https://gogcli.sh

## 🙏 Credits

Built for the Clawdbot community with ❤️

---

**Ready to share!** 🚀

Pick a platform and post **SHARE.md** with the `gmail-inbox-zero.skill` download link!

### SETUP.md

# Gmail Inbox Zero Triage - Setup Guide

## Installation

```bash
clawdbot skills install gmail-inbox-zero.skill
```

## Prerequisites

### 1. Install gog CLI

**Mac (Homebrew):**
```bash
brew install steipete/tap/gogcli
```

**Other platforms:** See https://gogcli.sh

### 2. Authenticate Gmail Account

```bash
# Add your Gmail account with OAuth
gog auth add your@gmail.com --services gmail

# Set keyring password (required for non-interactive use)
export GOG_KEYRING_PASSWORD="your-keyring-password"
```

**Note:** The keyring password is what you set when first adding the account. If you don't remember it, you may need to re-add the account.

### 3. Verify Setup

```bash
# Check authenticated accounts
gog auth list

# Test Gmail access
gog gmail search "in:inbox" --max 5 --account your@gmail.com
```

## Usage

Just say to your Clawdbot agent:
- "Triage my emails"
- "Process my inbox"
- "Help me achieve inbox zero"

The agent will:
1. Fetch all inbox messages (read + unread)
2. Show each with an AI summary and action buttons
3. Let you click through quickly
4. Execute all actions in batch when you hit "Done"

## Actions Explained

- **📥 Archive** - Removes from inbox (still searchable in All Mail)
- **🔍 Filter** - Creates Gmail filter to auto-archive future emails from this sender
- **🚫 Unsubscribe** - Finds and shows unsubscribe link
- **📧 View** - Shows full email content
- **Don't click** - Skips the email (leaves in inbox)

## Tips

- **Archive aggressively** - If you don't need immediate action, archive it
- **Use filters** - Auto-archive recurring newsletters and notifications
- **Process daily** - Maintain inbox zero by triaging regularly
- **Trust AI summaries** - They're accurate enough for quick decisions
- **Batch is fast** - Process 10-20 emails in under a minute

## Troubleshooting

### "gog not authenticated"
```bash
gog auth add your@gmail.com --services gmail
```

### "No TTY for keyring password"
```bash
export GOG_KEYRING_PASSWORD="your-password"
```

### "Permission denied"
Re-authenticate with more permissions:
```bash
gog auth add your@gmail.com --services gmail --force
```

### Emails still showing after archive
Gmail can take 10-30 seconds to sync. Refresh your Gmail app or wait a moment.

## Advanced: Environment Variables

For persistent setup, add to your shell profile (`~/.bashrc` or `~/.zshrc`):

```bash
export HOME=/root
export GOG_KEYRING_PASSWORD="your-password"
```

Then restart your terminal or run `source ~/.bashrc`.

## Support

- Skill issues: https://github.com/clawdbot/clawdbot/issues
- gog CLI: https://gogcli.sh
- Community: https://discord.com/invite/clawd

---

Happy inbox zero! 📬✨

### SHARE.md

# 📬 Gmail Inbox Zero Triage - Clawdbot Skill

Achieve inbox zero with AI-powered email triage for Gmail!

## 🎯 What It Does

Interactive Gmail inbox management that helps you process emails 10x faster:
- 🤖 **AI summaries** - Quick 1-line summary of each email
- ⚡ **Batch processing** - Queue actions instantly, execute at the end
- 📱 **Telegram buttons** - Archive, Filter, Unsubscribe, View
- 🎯 **Inbox zero focus** - Process ALL messages until inbox is empty
- 🔒 **Secure OAuth** - No passwords needed (uses gog CLI)

## 🚀 Quick Demo

```
📬 Inbox Triage - 5 messages

1/5 Amazon: Your order has shipped
💡 Shipping notification. Package arrives Thursday.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

2/5 LinkedIn: New job recommendations  
💡 Newsletter with job suggestions. No action required.
[📥 Archive] [🔍 Filter] [🚫 Unsub] [📧 View]

...

[✅ Done - Execute All Actions]
```

Click through all emails, hit Done, and watch your inbox clear in seconds! ⚡

## 📦 Installation

1. **Download:** `gmail-inbox-zero.skill`

2. **Install:**
   ```bash
   clawdbot skills install gmail-inbox-zero.skill
   ```

3. **Setup gog:**
   ```bash
   brew install steipete/tap/gogcli
   gog auth add your@gmail.com --services gmail
   export GOG_KEYRING_PASSWORD="your-password"
   ```

4. **Use it:**
   Just say: *"Triage my emails"*

Full setup guide: [SETUP.md](SETUP.md)

## ✨ Features

- **Fast workflow** - No waiting between actions (batch execution)
- **Smart summaries** - AI explains each email in one line
- **Multiple actions** - Archive, Filter, Unsubscribe, View full email
- **Inbox zero** - Processes ALL messages (read + unread)
- **Safe** - OAuth authentication, no passwords stored
- **Telegram-native** - Uses inline buttons for instant actions

## 📋 Requirements

- Clawdbot with Telegram channel configured
- `gog` CLI (https://gogcli.sh)
- Gmail account
- Python 3 (included with Clawdbot)

## 🎮 How To Use

1. Say *"Triage my emails"* or *"Process my inbox"*
2. Review emails with AI summaries
3. Click actions on each (Archive/Filter/Unsub/View)
4. Hit **"Done"** when finished
5. All actions execute in batch - inbox cleaned! 🎉

## 💡 Tips

- **Archive aggressively** - If you don't need it now, archive it (still searchable)
- **Use filters** - Auto-archive recurring emails from senders
- **Process daily** - Maintain inbox zero with regular 5-minute sessions
- **Trust AI** - Summaries are accurate for quick decisions

## 📚 Documentation

- **SETUP.md** - Complete setup guide
- **OVERVIEW.md** - Technical details and features
- **SKILL.md** - Full documentation (included in .skill file)

## 🔧 Troubleshooting

**"gog not authenticated"**
```bash
gog auth add your@gmail.com --services gmail
```

**"No TTY for keyring password"**
```bash
export GOG_KEYRING_PASSWORD="your-password"
```

Full troubleshooting: See SETUP.md

## 🌟 Why This Skill?

Traditional email clients make you process emails one-by-one. This skill:
- Shows ALL emails at once with summaries
- Queues actions instantly (no API delays)
- Executes everything in batch (10-20 emails in 60 seconds)
- Uses AI to help you make faster decisions

**Result:** Clear your inbox in minutes, not hours! ⚡

## 📊 Performance

- Process 10 emails: ~60 seconds
- Process 20 emails: ~90 seconds
- vs traditional: 5+ minutes for 10 emails

**10x faster** than processing one-by-one! 🚀

## 🤝 Support

- **Issues:** https://github.com/clawdbot/clawdbot/issues
- **Community:** https://discord.com/invite/clawd
- **Docs:** https://docs.clawd.bot
- **gog CLI:** https://gogcli.sh

## 📄 License

Part of Clawdbot skills collection. See Clawdbot license.

## 🙏 Credits

Built with:
- [Clawdbot](https://clawd.bot) - AI assistant platform
- [gog CLI](https://gogcli.sh) - Google Workspace CLI
- Anthropic Claude - AI summaries

---

**Ready to achieve inbox zero?** 📬✨

Download `gmail-inbox-zero.skill` and start triaging! 

---

*Made with ❤️ for inbox zero enthusiasts*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "poisondminds",
  "slug": "gmail-inbox-zero-triage",
  "displayName": "Gmail Inbox Zero Traige",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770712359113,
    "commit": "https://github.com/openclaw/skills/commit/796df28b0cae755a925c4b8a7dca854cfd55eaff"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770610918073,
      "commit": "https://github.com/openclaw/skills/commit/dbf173f753bd4fb328c63cb59e1c8890b7710f4a"
    }
  ]
}
```

