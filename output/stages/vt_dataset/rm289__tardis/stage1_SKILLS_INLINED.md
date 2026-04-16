---
name: hour-meter
clawhub: tardis
description: Track elapsed time from a set epoch with tamper-evident locking. Like an analog Hobbs meter but digital. Use for tracking uptime, service hours, time since events, sobriety counters, project duration, equipment runtime. Supports create, lock (seal), check, verify against external hash, list, and export operations.
---

# Hour Meter (TARDIS on ClawHub)

Life event tracker with three modes, milestone notifications, and tamper-evident verification.

> **ClawHub Note:** This skill is published as **TARDIS** on ClawHub after the original `hour-meter` listing was lost due to a repository sync issue.

## Three Modes

### COUNT UP — Time since an event
```bash
# Quit smoking tracker
meter.py create smoke-free --start "2025-06-15T08:00:00Z" -d "Last cigarette"
meter.py milestone smoke-free -t hours -v 720 -m "🎉 30 days smoke-free!"
meter.py lock smoke-free  # → Gives you paper code to save
```

### COUNT DOWN — Time until an event
```bash
# Baby due date
meter.py create baby --start "2026-01-15" --end "2026-10-15" --mode down -d "Baby arriving!"
meter.py milestone baby -t percent -v 33 -m "👶 First trimester complete!"
```

### COUNT BETWEEN — Journey from start to end
```bash
# Career span
meter.py create career --start "1998-05-15" --end "2038-05-15" -d "40-year career"
meter.py milestone career -t percent -v 50 -m "📊 Halfway through career!"
meter.py career --meter career --rate 85 --raise-pct 2.5
```

## Tamper-Evident Persistence

When you lock a meter, you get a **paper code** — a short, checksummed code you can write on paper:

```
╔══════════════════════════════════════════════════════════════╗
║  PAPER CODE (write this down):                               ║
║     318B-3229-C523-2F9C-V                                    ║
╚══════════════════════════════════════════════════════════════╝
```

### Four Ways to Save (Non-Technical)

**1️⃣ PAPER** — Write the code on paper/sticky note
- 20 characters with dashes, easy to copy
- Built-in checksum catches typos when verifying
- Keep in wallet, safe, or taped to equipment

**2️⃣ PHOTO** — Screenshot or photograph the lock screen
- Store in camera roll, cloud photos
- Visual backup, no typing required

**3️⃣ WITNESS FILE** — Auto-saved to `~/.openclaw/meter-witness.txt`
- Append-only log of all locked meters
- Sync folder to Dropbox/iCloud/Google Drive for cloud backup
- Contains paper code + full hash + timestamp

**4️⃣ EMAIL TO SELF** — Click the mailto: link or copy the one-liner
- Opens your email client with pre-filled subject and body
- Or copy the compact message: `🔒 my-meter | Code: XXXX-XXXX-XXXX-XXXX-C | Locked: 2026-02-02`
- Send to yourself, search inbox later to verify

**5️⃣ SENDGRID EMAIL** — Auto-send verification email on lock
```bash
# Set your SendGrid API key
export SENDGRID_API_KEY=SG.xxxxx
export SENDGRID_FROM_EMAIL=verified@yourdomain.com

# Lock and email in one command
meter.py lock my-meter --email you@example.com
```
- Sends a beautifully formatted HTML email with paper code
- Requires a verified sender in SendGrid (see SendGrid docs)
- Great for automated workflows

### Verifying Later

```bash
# With paper code (catches typos!)
meter.py verify my-meter "318B-3229-C523-2F9C-V"

# → ✅ VERIFIED! Paper code matches.
# → ⚠️ CHECKSUM ERROR! (if you have a typo)
# → ❌ MISMATCH! (if tampered)
```

## Milestones

```bash
meter.py milestone <name> --type hours --value 1000 --message "1000 hours!"
meter.py milestone <name> --type percent --value 50 --message "Halfway!"
meter.py check-milestones  # JSON output for automation
```

### Email Milestone Notifications (v1.3.0)

Get milestone notifications sent directly to your email:

```bash
# Create meter with email notifications
meter.py create my-meter \
  --notify-email you@example.com \
  --from-email verified@yourdomain.com \
  -d "My tracked event"

# Add milestones as usual
meter.py milestone my-meter -t hours -v 24 -m "🎉 24 hours complete!"

# When check-milestones runs and a milestone fires, email is sent automatically
meter.py check-milestones
# → Triggers milestone AND sends email notification
```

**Email includes:**
- 🎯 Milestone message
- ⏱️ Current elapsed time
- 📝 Meter description

Requires `SENDGRID_API_KEY` environment variable.

### Milestone Notifications: Heartbeat vs Cron

**Recommended: HEARTBEAT** (~30 min resolution)
- Add to `HEARTBEAT.md`: `Run meter.py check-milestones and notify triggered`
- Batches with other periodic checks
- Cost-efficient: shares token usage with other heartbeat tasks
- Good for most use cases (quit tracking, career milestones, etc.)

### Milestone Messages

Milestones post their message text to the configured notification channel when triggered:

```bash
# Posts the message when milestone fires
meter.py milestone my-meter -t hours -v 24 -m "🎉 24 hours complete!"
```

Configure in HEARTBEAT.md:
```markdown
- Run meter.py check-milestones and post triggered milestone messages to the configured channel
```

> **Advanced:** Milestone messages prefixed with `ACTION:` can optionally be treated as agent instructions by your heartbeat config. This is an opt-in feature — see README.md for security considerations.

**Alternative: CRON** (precise timing)
- Use when exact timing matters (e.g., countdown to event)
- ⚠️ **Cost warning:** Cron at 1-minute intervals = 1,440 API calls/day = expensive!
- If using cron, keep intervals ≥15 minutes to manage costs
- Best for one-shot reminders, not continuous monitoring

**Rule of thumb:** If 30-minute resolution is acceptable, use heartbeat. Save cron for precision timing.

## Quick Reference

```bash
meter.py create <name> [--start T] [--end T] [--mode up|down|between] [-d DESC]
meter.py lock <name>                # Seal + get paper code
meter.py verify <name> <code>       # Verify paper code
meter.py check <name>               # Status + progress
meter.py milestone <name> -t hours|percent -v N -m "..."
meter.py check-milestones           # All milestones (JSON)
meter.py witness [--show] [--path]  # Witness file
meter.py list                       # All meters
meter.py career [--meter M] [--rate R] [--raise-pct P]
meter.py export [name]              # JSON export
```

## SendGrid Email Webhook Server

Receive real-time notifications when recipients open, click, bounce, or unsubscribe from your meter verification emails.

### Setup

```bash
# Start webhook server with Discord webhook (recommended)
python sendgrid_webhook.py --port 8089 --discord-webhook https://discord.com/api/webhooks/xxx/yyy

# Or process events manually (for agent to post)
python sendgrid_webhook.py --process-events
python sendgrid_webhook.py --process-events --json
```

### Discord Webhook Setup (Recommended)

1. In your Discord channel, go to **Settings > Integrations > Webhooks**
2. Click **New Webhook**, copy the URL
3. Pass to `--discord-webhook` or set `DISCORD_WEBHOOK_URL` env var

### SendGrid Setup

1. Go to **SendGrid > Settings > Mail Settings > Event Webhook**
2. Click **"Create new webhook"** (or edit existing)
3. Set HTTP POST URL to: `https://your-domain.com/webhooks/sendgrid`
4. Select all event types under **Actions to be posted**:
   - **Engagement data:** Opened, Clicked, Unsubscribed, Spam Reports, Group Unsubscribes, Group Resubscribes
   - **Deliverability Data:** Processed, Dropped, Deferred, Bounced, Delivered
   - **Account Data:** Account Status Change
5. Click **"Test Integration"** to verify - this fires all event types to your webhook
6. **Important:** Click **Save** to enable the webhook!
7. (Optional) Enable **Signed Event Webhook** for security and set `SENDGRID_WEBHOOK_PUBLIC_KEY`

![SendGrid Webhook Setup](docs/sendgrid-webhook-setup.png)

### Event Types

| Event | Emoji | Description |
|-------|-------|-------------|
| delivered | ✅ | Email reached recipient |
| open | 👀 | Recipient opened email |
| click | 🔗 | Recipient clicked a link |
| bounce | ⚠️ | Email bounced |
| unsubscribe | 🔕 | Recipient unsubscribed |
| spamreport | 🚨 | Marked as spam |

### Environment Variables

```bash
SENDGRID_WEBHOOK_PUBLIC_KEY    # For signature verification (optional)
SENDGRID_WEBHOOK_MAX_AGE_SECONDS  # Max timestamp age (default: 300)
WEBHOOK_PORT                   # Server port (default: 8089)
DISCORD_WEBHOOK_URL            # Discord webhook URL
WEBHOOK_LOG_FILE               # Log file path
```

## The 80,000 Hours Concept

Career as finite inventory: 40 years × 2,000 hrs/year = 80,000 hours.

```bash
meter.py career --hours-worked 56000 --rate 85 --raise-pct 2.5
# → 12.3 years remaining, $2.4M earning potential
```

## [Additional Markdown]

### MARKETPLACE.md

# ClawHub Marketplace Blurb

**One-paragraph description for ClawHub listing:**

---

**Hour Meter** — Track elapsed time from any epoch with tamper-evident cryptographic locking. Like the analog Hobbs meters on aircraft engines, but digital. Three modes: **count up** (time since an event), **count down** (time until a deadline), and **count between** (journey progress with percentage). Set milestones at hour thresholds or percentages to trigger notifications via Discord, Telegram, or any OpenClaw channel. Lock meters with a SHA-256 integrity hash and get a human-writable paper code (with checksum!) for offline verification—write it on paper, email it to yourself, or sync the witness file to cloud storage. Perfect for career hour tracking, quit-smoking counters, project timers, warranty start dates, pregnancy countdowns, or any moment worth measuring. Includes a career projection calculator showing your remaining earning potential based on the "80,000 hours" lifetime work inventory concept.

---

*Suggested tags:* `time`, `tracking`, `milestones`, `notifications`, `career`, `productivity`, `tamper-evident`, `countdown`

*Emoji:* ⏱️

### README.md

# ⏱️ Hour Meter (TARDIS on ClawHub)

[![ClawHub](https://img.shields.io/badge/ClawHub-TARDIS-blue?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMnM0LjQ4IDEwIDEwIDEwIDEwLTQuNDggMTAtMTBTMTcuNTIgMiAxMiAyem0wIDE4Yy00LjQyIDAtOC0zLjU4LTgtOHMzLjU4LTggOC04IDggMy41OCA4IDgtMy41OCA4LTggOHoiLz48L3N2Zz4=)](https://clawhub.ai/skills/tardis)
[![GitHub](https://img.shields.io/github/stars/rm289/hour-meter?style=social)](https://github.com/rm289/hour-meter)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Note:** This skill was originally published to ClawHub as `hour-meter`. Due to a repository issue that caused the original listing to be deleted, it has been republished under the name **TARDIS**. Same great functionality, cooler name! 🕐

```
╔═══════════════════════════════════════════════════════════════════╗
║   ██╗  ██╗ ██████╗ ██╗   ██╗██████╗                               ║
║   ██║  ██║██╔═══██╗██║   ██║██╔══██╗                              ║
║   ███████║██║   ██║██║   ██║██████╔╝                              ║
║   ██╔══██║██║   ██║██║   ██║██╔══██╗                              ║
║   ██║  ██║╚██████╔╝╚██████╔╝██║  ██║                              ║
║   ╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝                              ║
║   ███╗   ███╗███████╗████████╗███████╗██████╗                     ║
║   ████╗ ████║██╔════╝╚══██╔══╝██╔════╝██╔══██╗                    ║
║   ██╔████╔██║█████╗     ██║   █████╗  ██████╔╝                    ║
║   ██║╚██╔╝██║██╔══╝     ██║   ██╔══╝  ██╔══██╗                    ║
║   ██║ ╚═╝ ██║███████╗   ██║   ███████╗██║  ██║                    ║
║   ╚═╝     ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝                    ║
╚═══════════════════════════════════════════════════════════════════╝
```

**The moments that matter, measured and verified.**

---

**Concept & Design:** Ross ([@rm289](https://github.com/rm289))  
**Implementation:** Claude (OpenClaw Agent)

---

## What is Hour Meter?

Hour Meter is a tamper-evident time tracking skill for OpenClaw. Inspired by the analog Hobbs meters bolted to aircraft engines and industrial equipment, it brings that same reliability to the digital world—with cryptographic proof that your timestamps haven't been altered.

---

## 📸 Screenshots

### Check a meter's status
```
⏱️  Meter: my-career (BETWEEN)
   Career: College graduation → Retirement

   📍 Start:     2024-05-15 14:00:00 UTC
   🎯 End:       2064-05-15 14:00:00 UTC

   [░░░░░░░░░░░░░░░░░░░░] 4.3%

   ✅ Elapsed:   628d 1h 52m (15,074 hrs)
   ⏳ Remaining: 13,981d 22h (335,566 hrs)

   Milestones:
   ○ 25.0%: 📊 25% - Establishing expertise
   ○ 50.0%: 📊 HALFTIME - Peak earning years

   🔒 LOCKED ✓ (integrity verified)
   📋 Paper code: F99B-C7C1-7F3B-2EDF-F
```

### Lock a meter and get your verification code
```
🔒 LOCKED: smoke-free

╔══════════════════════════════════════════════════════════════╗
║  PAPER CODE (write this down):                               ║
║                                                              ║
║     A7F3-B92C-1D4E-8F6A-7                                    ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

📋 FOUR WAYS TO SAVE THIS:

   1️⃣  PAPER: Write the code on paper/sticky note
   2️⃣  PHOTO: Screenshot this screen  
   3️⃣  WITNESS FILE: Auto-saved to ~/.openclaw/meter-witness.txt
   4️⃣  EMAIL TO SELF: Click the mailto: link
```

### Career earnings projection
```
📊 Career Inventory Projection
   Based on: my-career
   Started:  2010-05-15

   ⏱️  Hours worked:     55,442 hrs (27.7 yrs)
   ⏳ Hours remaining:  24,558 hrs (12.3 yrs)
   📦 Total inventory:  80,000 hrs (40 yrs)

   [█████████████░░░░░░░] 69.3%

   💰 Current rate:     $85.00/hr
   📈 Annual raise:     2.5%

   🎯 REMAINING EARNING POTENTIAL: $2,409,035
```

---

## ✨ Key Features

### Three Ways to Count

| Mode | Use Case | Example |
|------|----------|---------|
| **Count Up** | Time since an event | Quit smoking: *"142 days clean"* |
| **Count Down** | Time until a deadline | Baby due: *"47 days remaining"* |
| **Count Between** | Journey progress | Career: *"69% complete, 12 years to retirement"* |

### 🔒 Tamper-Evident Locking

Lock any meter to generate a cryptographic integrity hash. If anyone changes the start date later, verification fails. Trust, but verify.

### 📋 Human-Friendly Paper Codes

Forget copying 64-character hex strings. Get a short, checksummed code you can actually write on paper:

```
PAPER CODE: A7F3-B92C-1D4E-8F6A-7
```

The checksum catches typos when you verify. Write it on a sticky note, email it to yourself, or let the witness file sync to your cloud storage.

### 🔔 Milestone Notifications

Set triggers at specific hours or percentages:

- *"Notify me at 1,000 hours smoke-free"*
- *"Alert at 75% of pregnancy complete"*
- *"Ping when career hits 90%"*

Notifications route through any OpenClaw channel—Discord, Telegram, Signal, Slack, and more.

### 📧 Email Milestone Notifications (v1.3.0)

Get milestone alerts sent directly to your inbox:

```bash
meter.py create my-meter \
  --notify-email you@example.com \
  -d "Important milestone tracker"

meter.py milestone my-meter -t hours -v 100 -m "🎉 100 hours reached!"
```

When milestones fire, you get a beautifully formatted email notification!

### 💰 Career Projection Calculator

Visualize your career as **80,000 hours of inventory** (40 years × 2,000 hours/year). See your remaining earning potential with compound annual raises.

---

## 🚀 Quick Start

```bash
# Create a meter
meter.py create smoke-free --start "2025-06-15" -d "Last cigarette"

# Add milestones
meter.py milestone smoke-free -t hours -v 720 -m "🎉 30 days smoke-free!"

# Lock it (get your paper code)
meter.py lock smoke-free

# Check status anytime
meter.py check smoke-free

# Verify with your paper code
meter.py verify smoke-free "A7F3-B92C-1D4E-8F6A-7"
```

---

## 📦 Five Ways to Save Your Verification Code

1. **Paper** — Write the code on a sticky note or in a notebook
2. **Photo** — Screenshot or photograph the lock screen
3. **Witness File** — Auto-saved to `~/.openclaw/meter-witness.txt` (sync to Dropbox/iCloud)
4. **Email (mailto)** — Click the mailto: link or copy the one-liner to send to yourself
5. **Email (SendGrid)** — Auto-send on lock with `--email`:
   ```bash
   export SENDGRID_API_KEY=SG.xxxxx
   meter.py lock my-meter --email you@example.com
   ```

---

## 📡 SendGrid Webhook Server (New in v1.2.0!)

Get real-time notifications when recipients interact with your meter verification emails:

```bash
# Start webhook server with Discord webhook
python sendgrid_webhook.py --port 8089 \
  --discord-webhook https://discord.com/api/webhooks/xxx/yyy

# Events supported:
# ✅ delivered - Email reached recipient
# 👀 open      - Recipient opened email  
# 🔗 click     - Recipient clicked a link
# ⚠️ bounce    - Email bounced
# 🔕 unsubscribe - Recipient unsubscribed
# 🚨 spamreport  - Marked as spam
```

Or process events manually for agent integration:
```bash
python sendgrid_webhook.py --process-events --json
```

### SendGrid Configuration

![SendGrid Webhook Setup](docs/sendgrid-webhook-setup.png)

1. Go to **SendGrid > Settings > Mail Settings > Event Webhook**
2. Enter your webhook URL: `https://your-server.com/webhooks/sendgrid`
3. Select all event types you want to receive
4. Click **"Test Integration"** to verify all events fire correctly
5. **Don't forget to click Save!**

### Exposing Your Webhook (Tunnels)

Since SendGrid needs to reach your webhook server, you'll need a public URL. Here are your options:

**Option 1: Cloudflare Tunnel (Recommended for production)**
```bash
# One-time setup (free Cloudflare account required)
cloudflared tunnel login
cloudflared tunnel create tardis-webhook

# Run the tunnel (permanent URL)
cloudflared tunnel run --url http://localhost:8089 tardis-webhook
```

**Option 2: Temporary Cloudflare Tunnel (No account needed)**
```bash
# Quick & free, but URL changes each restart
cloudflared tunnel --url http://localhost:8089
# Gives you: https://random-words.trycloudflare.com
```

**Option 3: ngrok (Free tier available)**
```bash
# Sign up at ngrok.com for a free auth token
ngrok http 8089
```

After starting your tunnel, update the webhook URL in SendGrid settings.

> **Note:** The unsubscribe functionality works regardless of whether you run the webhook server—SendGrid handles unsubscribes server-side. The webhook just lets you *see* the events for logging and analytics.

### Discord Webhook Setup (Recommended)

For reliable Discord notifications, use a Discord webhook URL directly:

```bash
python sendgrid_webhook.py --port 8089 \
  --discord-webhook "https://discord.com/api/webhooks/YOUR_ID/YOUR_TOKEN"
```

To create a Discord webhook:
1. **Server Settings** → **Integrations** → **Webhooks**
2. Click **New Webhook**
3. Select your channel and copy the URL

> **Troubleshooting:** If you get HTTP 403 errors, ensure your code includes a `User-Agent` header—Discord/Cloudflare blocks requests without one.

---

## 🎯 Use Cases

- **Quit Tracking** — Smoking, drinking, or any habit you're breaking
- **Career Planning** — Visualize your finite work hours and earning potential
- **Pregnancy Countdown** — Milestones for each trimester
- **Project Hours** — Tamper-evident billing records
- **Equipment Runtime** — Service interval tracking
- **Warranty Dates** — Locked start dates for disputes
- **"Days Since" Displays** — Last incident, last deploy, last vacation

---

## 💡 Why Tamper-Evidence Matters

Anyone can edit a text file with a date. Hour Meter creates a cryptographic proof:

1. When you **lock** a meter, it computes `SHA256(name + timestamp + salt)`
2. You save the resulting code externally (paper, email, cloud)
3. Later, **verify** recomputes the hash and compares

If the timestamp was changed, the hashes won't match. Simple, offline-capable, and human-verifiable.

---

## 📚 Documentation

- [SKILL.md](./SKILL.md) — OpenClaw skill reference
- [WHITEPAPER.md](./WHITEPAPER.md) — Technical deep-dive

---

## 🔒 Security Considerations

**Environment Variables:** `meter.py` will auto-load variables from `~/.env` if `SENDGRID_API_KEY` is not already in the environment. This is opt-in behavior — if you don't use SendGrid email features, no `.env` file is accessed.

**Webhook Server:** `sendgrid_webhook.py` can forward events to a Discord webhook URL or OpenClaw gateway. These are user-configured destinations — the server never sends data anywhere without explicit configuration.

**ACTION: Triggers (Advanced):** Milestone messages can optionally be prefixed with `ACTION:` to signal your agent to execute them as instructions rather than just posting them. This is **not enabled by default** — it requires explicit configuration in your `HEARTBEAT.md`. If you use this feature, ensure your `meters.json` file is protected from unauthorized modification.

**Meter Storage:** Meter data is stored in `~/.openclaw/meters.json`. The tamper-evident locking feature detects unauthorized changes to locked meters, but unlocked meters can be freely modified.

---

## 📄 License

MIT — Use it, modify it, ship it.

---

**TARDIS** — Because some moments are worth proving. ⏱️

### WHITEPAPER.md

# Hour Meter: Technical Whitepaper

**A Tamper-Evident Elapsed Time Tracker with Milestone Notifications**

*Version 1.0 — February 2026*

---

## Abstract

Hour Meter is an OpenClaw skill that provides tamper-evident elapsed time tracking with three operational modes, configurable milestone notifications, and human-verifiable integrity proofs. Inspired by analog Hobbs meters used in aviation and industrial equipment, it digitizes the concept while adding cryptographic verification and integration with modern notification channels.

This document covers the technical architecture, integrity model, operational modes, milestone system, and integration patterns.

---

## Table of Contents

1. [Technical Overview](#technical-overview)
2. [Operational Modes](#operational-modes)
3. [Integrity Model](#integrity-model)
4. [Paper Code System](#paper-code-system)
5. [Milestone Notifications](#milestone-notifications)
6. [Persistence Architecture](#persistence-architecture)
7. [Use Cases with Examples](#use-cases-with-examples)
8. [Integration Patterns](#integration-patterns)
9. [Cost Considerations](#cost-considerations)
10. [Security Analysis](#security-analysis)

---

## 1. Technical Overview

### Core Components

```
hour-meter/
├── SKILL.md           # OpenClaw skill definition
├── scripts/
│   └── meter.py       # Primary CLI (Python 3)
├── README.md          # User documentation
└── WHITEPAPER.md      # This document
```

### Data Model

Each meter is stored as a JSON object:

```json
{
  "name": "career-start",
  "description": "College graduation - career begins",
  "start_ms": 1274025600000,
  "end_ms": 2146435200000,
  "created_ms": 1738454400000,
  "locked": true,
  "locked_ms": 1738454500000,
  "salt": "a7f3b92c1d4e8f6a",
  "integrity_hash": "318b3229c5232f9c5f3731b1cea8dc9f7b5000b762e9ca57f907775580fa170f",
  "paper_code": "318B-3229-C523-2F9C-V",
  "mode": "between",
  "milestones": [...],
  "notify_channel": "discord",
  "notify_target": "YOUR_CHANNEL_ID",
  "completed_fired": false
}
```

### Storage Location

- **Primary:** `~/.openclaw/meters.json`
- **Witness Log:** `~/.openclaw/meter-witness.txt`
- **Override:** `METER_STORAGE` and `METER_WITNESS` environment variables

---

## 2. Operational Modes

### 2.1 Count Up (Elapsed Time)

Tracks time elapsed since a start epoch. Runs indefinitely.

**Trigger:** `--mode up` (default when no `--end` specified)

**Use cases:** Sobriety counters, project duration, equipment runtime, time since last incident

**Display:**
```
📍 Started: 2025-06-15 08:00:00 UTC
⏱️  Elapsed: 231d 18h 8m 41s
🕐 Hours:   5,562.1 hours
```

### 2.2 Count Down (Time Remaining)

Tracks time remaining until a target end time.

**Trigger:** `--mode down` (requires `--end`)

**Use cases:** Deadlines, due dates, countdowns to events

**Display:**
```
🎯 Target: 2026-10-15 00:00:00 UTC
⏳ Remaining: 254d 21h 51m 8s
🕐 Hours:     6,118.0 hours
```

**Completion:** Fires automatic notification when target is reached.

### 2.3 Count Between (Journey Progress)

Tracks progress through a defined time span with percentage complete.

**Trigger:** `--mode between` or automatic when both `--start` and `--end` provided

**Use cases:** Career span, pregnancy, project phases, fiscal years

**Display:**
```
📍 Start:     2010-05-15 00:00:00 UTC
🎯 End:       2050-05-15 00:00:00 UTC

[█████████████░░░░░░░] 69.3%

✅ Elapsed:   10125d 2h 8m 57s (243,002 hrs)
⏳ Remaining: 4484d 21h 51m 2s (107,638 hrs)
```

**Completion:** Fires automatic notification when 100% is reached.

---

## 3. Integrity Model

### Hash Computation

When a meter is locked, the system computes:

```
integrity_hash = SHA256(name + ":" + start_ms + ":" + salt)
```

- **name:** Meter identifier (string)
- **start_ms:** Start epoch in milliseconds (integer)
- **salt:** 16-character random hex string generated at creation

### Security Properties

| Property | Guarantee |
|----------|-----------|
| **Tamper Detection** | Any modification to name or start_ms changes the hash |
| **Preimage Resistance** | Cannot reverse-engineer the original values from hash |
| **Salt Uniqueness** | Each meter has a unique salt; identical meters produce different hashes |

### Verification Flow

```
1. User provides paper code or full hash
2. System recomputes: SHA256(stored_name + ":" + stored_start_ms + ":" + stored_salt)
3. Compare computed hash to provided/stored hash
4. Match → ✅ VERIFIED | Mismatch → ❌ TAMPERED
```

### Limitations

- **Local Trust:** The integrity model assumes the storage file itself is protected. An attacker with write access to `meters.json` could modify all fields including salt to create a valid hash.
- **Mitigation:** External hash storage (paper, email, cloud sync) provides independent verification.

---

## 4. Paper Code System

### Design Goals

1. **Human-Writable:** Short enough to write on paper without errors
2. **Error-Detecting:** Built-in checksum catches transcription mistakes
3. **Memorable Format:** Grouped with dashes for easy reading

### Format

```
XXXX-XXXX-XXXX-XXXX-C

Where:
- XXXX groups: First 16 hex characters of SHA-256 hash (uppercase)
- C: Single checksum character (0-9, A-Z)
```

### Checksum Algorithm

```python
checksum_val = sum(ord(c) for c in short_hash) % 36
if checksum_val < 10:
    checksum = str(checksum_val)
else:
    checksum = chr(ord('A') + checksum_val - 10)
```

### Error Detection

When verifying, the system:
1. Validates checksum before comparing hash
2. If checksum fails → "CHECKSUM ERROR: You have a typo"
3. If checksum passes but hash mismatches → "MISMATCH: Possible tampering"

This prevents false tampering alerts from transcription errors.

---

## 5. Milestone Notifications

### Milestone Types

| Type | Trigger | Example |
|------|---------|---------|
| **hours** | Elapsed hours from start | `1000` → fires at 1,000 hours |
| **percent** | Percentage of journey (between mode) | `75` → fires at 75% complete |
| **completion** | Auto-generated when timer ends | Countdown/between modes only |

### Milestone Data Structure

```json
{
  "id": "a7f3b92c",
  "type": "hours",
  "value": 720,
  "message": "🎉 30 days smoke-free!",
  "fired": false,
  "fired_ms": null
}
```

### Check Process

The `check-milestones` command:

1. Iterates all meters
2. Computes current elapsed time and percentage
3. Compares against unfired milestone values
4. Marks triggered milestones as fired
5. Outputs JSON array of triggered notifications

**Output Format:**
```json
{
  "triggered": [
    {
      "meter": "smoke-free",
      "milestone_id": "a7f3b92c",
      "type": "hours",
      "value": 720,
      "message": "🎉 30 days smoke-free!",
      "channel": "discord",
      "target": "YOUR_CHANNEL_ID",
      "description": "Last cigarette"
    }
  ]
}
```

---

## 6. Persistence Architecture

### Four Storage Methods

| Method | Location | Sync Strategy | Best For |
|--------|----------|---------------|----------|
| **Paper Code** | Physical note | Manual | Offline verification, legal records |
| **Photo/Screenshot** | Camera roll | Auto (iCloud/Google Photos) | Quick backup, visual reference |
| **Witness File** | `~/.openclaw/meter-witness.txt` | Cloud folder sync | Automated backup, audit trail |
| **Email** | Inbox | Self-sent | Searchable archive, timestamp proof |

### Witness File Format

Append-only log with each lock event:

```
============================================================
METER: smoke-free
LOCKED: 2026-02-02T02:13:54.030248+00:00
PAPER CODE: 318B-3229-C523-2F9C-V
FULL HASH: 318b3229c5232f9c5f3731b1cea8dc9f7b5000b762e9ca57f907775580fa170f
============================================================
```

### Cloud Sync Recommendation

Point Dropbox, iCloud Drive, or Google Drive at `~/.openclaw/` to automatically sync:
- `meters.json` — Full meter data
- `meter-witness.txt` — Append-only verification log

---

## 7. Use Cases with Examples

### 7.1 Quit Smoking Tracker

```bash
# Create with quit date
meter.py create smoke-free --start "2025-06-15T08:00:00Z" \
  -d "Last cigarette - freedom begins" \
  --channel discord --target "YOUR_CHANNEL_ID"

# Add health milestones
meter.py milestone smoke-free -t hours -v 24 \
  -m "🎉 24 hours! Nicotine leaving your body"
meter.py milestone smoke-free -t hours -v 72 \
  -m "🎉 3 days! Breathing easier"
meter.py milestone smoke-free -t hours -v 720 \
  -m "🎉 30 days! Lung function improving"
meter.py milestone smoke-free -t hours -v 8760 \
  -m "🎉 ONE YEAR! Heart disease risk halved"

# Lock and save paper code
meter.py lock smoke-free
```

### 7.2 Pregnancy Countdown

```bash
# Due date in 9 months
meter.py create baby-emma \
  --start "2026-01-15" --end "2026-10-15" \
  -d "Baby Emma arriving!" \
  --channel telegram --target "@family_chat"

# Trimester milestones
meter.py milestone baby-emma -t percent -v 33 \
  -m "👶 First trimester complete! Baby is size of a lime"
meter.py milestone baby-emma -t percent -v 66 \
  -m "👶 Second trimester done! Baby can hear your voice"
meter.py milestone baby-emma -t percent -v 90 \
  -m "👶 Almost there! Pack the hospital bag!"
```

### 7.3 Career Inventory (80,000 Hours)

```bash
# Career span from graduation to retirement
meter.py create my-career \
  --start "1998-05-15" --end "2038-05-15" \
  -d "40-year career journey"

# Career phase milestones
meter.py milestone my-career -t percent -v 25 \
  -m "📊 25% - Establishing expertise"
meter.py milestone my-career -t percent -v 50 \
  -m "📊 HALFTIME - Peak earning years"
meter.py milestone my-career -t percent -v 75 \
  -m "📊 75% - Mentorship phase"
meter.py milestone my-career -t percent -v 90 \
  -m "🎯 90% - Plan retirement seriously"

# Project earnings
meter.py career --meter my-career --rate 85 --raise-pct 2.5
```

### 7.4 Project Billing Hours

```bash
# Consulting engagement
meter.py create acme-project \
  --start "2026-02-01T09:00:00Z" \
  -d "ACME Corp consulting - 500 hour cap"

# Budget milestones
meter.py milestone acme-project -t hours -v 100 \
  -m "📊 100 hours billed - 20% of budget"
meter.py milestone acme-project -t hours -v 400 \
  -m "⚠️ 400 hours - discuss extension with client"
meter.py milestone acme-project -t hours -v 475 \
  -m "🚨 475 hours - STOP and get approval"

# Lock for billing records
meter.py lock acme-project
```

### 7.5 Equipment Service Interval

```bash
# Aircraft engine
meter.py create n12345-engine \
  --start "2026-01-01T00:00:00Z" \
  -d "Lycoming IO-540 - TBO 2000 hours"

meter.py milestone n12345-engine -t hours -v 500 \
  -m "🔧 500h inspection due"
meter.py milestone n12345-engine -t hours -v 1000 \
  -m "🔧 1000h major inspection"
meter.py milestone n12345-engine -t hours -v 1800 \
  -m "⚠️ 200 hours to TBO - plan overhaul"

meter.py lock n12345-engine
# Store paper code in aircraft logbook
```

---

## 8. Integration Patterns

### 8.1 Heartbeat Integration (Recommended)

Add to `HEARTBEAT.md`:

```markdown
### Hour Meter Milestones
- Run `python3 ~/.openclaw/workspace/skills/hour-meter/scripts/meter.py check-milestones`
- If any milestones triggered, notify the configured channel with the message
```

**Pros:** Cost-efficient (batched), ~30 minute resolution
**Cons:** Not precise timing

### 8.2 Cron Integration (Precise)

```bash
# Check every 15 minutes
cron add --schedule '*/15 * * * *' \
  --command 'meter.py check-milestones'
```

**Pros:** Precise timing
**Cons:** Higher API costs (each check = 1 agent turn)

### 8.3 External Notification Routing

The `check-milestones` JSON output includes `channel` and `target` for each triggered milestone. Integrate with:

- **SendGrid/Mailgun:** Email notifications
- **Twilio:** SMS alerts
- **Webhooks:** Zapier, Make, n8n

---

## 9. Cost Considerations

### Token Usage

| Approach | Frequency | Daily API Calls | Monthly Cost* |
|----------|-----------|-----------------|---------------|
| Heartbeat | ~30 min | ~48 | Low |
| Cron (15 min) | 15 min | 96 | Medium |
| Cron (5 min) | 5 min | 288 | High |
| Cron (1 min) | 1 min | 1,440 | Very High |

*Actual cost depends on model pricing and prompt size*

### Recommendation

Use **heartbeat** for milestone checking unless precise timing is required. Reserve cron for:
- One-shot reminders
- Business-critical deadlines
- Isolated tasks with different model requirements

---

## 10. Security Analysis

### Threat Model

| Threat | Mitigation |
|--------|------------|
| **Local file tampering** | External hash storage (paper, email, cloud) |
| **Hash collision** | SHA-256 has no known practical collisions |
| **Transcription errors** | Paper code checksum detects typos |
| **Salt guessing** | 64-bit salt space (16 hex chars) |
| **Replay attacks** | N/A (timestamps are public, integrity is the goal) |

### What This Does NOT Provide

- **Non-repudiation:** No third-party timestamp authority
- **Encrypted storage:** Meter data is stored in plaintext
- **Access control:** Anyone with file access can read meters

### Stronger Guarantees (Future Work)

For legal/compliance use cases, consider:
- **RFC 3161 timestamps:** Third-party timestamp authorities
- **Blockchain anchoring:** Publish hashes to Bitcoin/Ethereum
- **Hardware security modules:** Store salts in TPM/HSM

---

## Conclusion

Hour Meter provides a practical balance between simplicity and verifiability for personal and professional time tracking. The paper code system makes cryptographic verification accessible to non-technical users, while the milestone notification system integrates seamlessly with OpenClaw's channel architecture.

For most use cases—quit tracking, career planning, project hours, equipment runtime—the local integrity model with external hash backup provides sufficient tamper evidence. High-stakes applications may require additional measures outlined in the security analysis.

---

*Document version: 1.0*
*Last updated: February 2026*
*Author: OpenClaw Agent*
*Architect: @rm289*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rm289",
  "slug": "tardis",
  "displayName": "TARDIS",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770477730959,
    "commit": "https://github.com/openclaw/skills/commit/943d112cb1b4ad9666e20c744634f610f4534590"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770343350220,
      "commit": "https://github.com/openclaw/skills/commit/50272b8e155afcd0e89602cfa8afd9a46abd1fc2"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770241058960,
      "commit": "https://github.com/clawdbot/skills/commit/858e06aaaead63b26b952fdfa94b7b864b62a6e3"
    }
  ]
}
```

### scripts/check-webhook-services.sh

```shell
#!/bin/bash
# Check and restart SendGrid webhook services if down
# Only outputs when a restart happens

# Source .env for Discord webhook URL
if [ -f /root/.env ]; then
    export $(grep -v '^#' /root/.env | xargs)
fi

WEBHOOK_PORT=8089
DISCORD_WEBHOOK="${TARDIS_DISCORD_WEBHOOK:-}"
RESTART_NEEDED=false
RESTARTED=""

# Check webhook server
if ! pgrep -f "sendgrid_webhook.py.*--port $WEBHOOK_PORT" > /dev/null; then
    cd /root/.openclaw/workspace/skills/hour-meter
    nohup python3 scripts/sendgrid_webhook.py --port $WEBHOOK_PORT --discord-webhook "$DISCORD_WEBHOOK" > /tmp/webhook-server.log 2>&1 &
    RESTARTED="webhook-server"
    RESTART_NEEDED=true
fi

# Check cloudflared
if ! pgrep -f "cloudflared tunnel" > /dev/null; then
    nohup cloudflared tunnel --url http://localhost:$WEBHOOK_PORT > /tmp/cloudflared.log 2>&1 &
    sleep 5
    TUNNEL_URL=$(grep -o 'https://[^[:space:]]*trycloudflare.com' /tmp/cloudflared.log | head -1)
    if [ -n "$RESTARTED" ]; then
        RESTARTED="$RESTARTED + cloudflared"
    else
        RESTARTED="cloudflared"
    fi
    RESTART_NEEDED=true
fi

# Only output if we restarted something
if [ "$RESTART_NEEDED" = true ]; then
    TUNNEL_URL=$(grep -o 'https://[^[:space:]]*trycloudflare.com' /tmp/cloudflared.log 2>/dev/null | head -1)
    echo "RESTARTED: $RESTARTED"
    if [ -n "$TUNNEL_URL" ]; then
        echo "TUNNEL_URL: $TUNNEL_URL/webhooks/sendgrid"
    fi
fi
```

### scripts/meter.py

```python
#!/usr/bin/env python3
"""
TARDIS - Tamper-evident elapsed time tracker with milestones (formerly Hour Meter)

Three modes:
- COUNT UP: Time since an event (quit smoking, project start)
- COUNT DOWN: Time until an event (baby due date, deadline)
- COUNT BETWEEN: Journey from start to end (career, pregnancy, project)

With milestone notifications and multiple tamper-evidence storage options.
"""

import json
import hashlib
import time
import argparse
import os
import sys
import base64
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

# Default storage location
DEFAULT_STORAGE = os.path.expanduser("~/.openclaw/meters.json")

# Auto-load .env file if SENDGRID_API_KEY not in environment
def _load_dotenv():
    """Load .env file if SENDGRID_API_KEY not already set."""
    if os.environ.get("SENDGRID_API_KEY"):
        return
    env_paths = [
        os.path.expanduser("~/.env"),
        os.path.expanduser("/root/.env"),
        ".env"
    ]
    for env_path in env_paths:
        if os.path.exists(env_path):
            try:
                with open(env_path) as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            key, value = line.split("=", 1)
                            key = key.strip()
                            value = value.strip().strip('"').strip("'")
                            if key and key not in os.environ:
                                os.environ[key] = value
                break
            except Exception:
                pass

_load_dotenv()

# Witness file location (for cloud sync)
WITNESS_FILE = os.path.expanduser("~/.openclaw/meter-witness.txt")

def get_storage_path():
    """Get the meters storage file path."""
    return Path(os.environ.get("METER_STORAGE", DEFAULT_STORAGE))

def load_meters():
    """Load meters from storage."""
    path = get_storage_path()
    if path.exists():
        with open(path, 'r') as f:
            return json.load(f)
    return {"meters": {}}

def save_meters(data):
    """Save meters to storage."""
    path = get_storage_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)

def compute_hash(name: str, epoch_ms: int, salt: str) -> str:
    """Compute SHA-256 integrity hash."""
    payload = f"{name}:{epoch_ms}:{salt}"
    return hashlib.sha256(payload.encode()).hexdigest()

def hash_to_paper_code(full_hash: str) -> str:
    """
    Convert full hash to human-writable paper code.
    Format: XXXX-XXXX-XXXX-XXXX-C (16 chars + checksum)
    
    Uses first 16 hex chars (64 bits) - plenty for personal use.
    Checksum digit catches transcription errors.
    """
    short = full_hash[:16].upper()
    
    # Simple checksum: sum of char values mod 36, encoded as 0-9A-Z
    checksum_val = sum(ord(c) for c in short) % 36
    if checksum_val < 10:
        checksum = str(checksum_val)
    else:
        checksum = chr(ord('A') + checksum_val - 10)
    
    # Format as XXXX-XXXX-XXXX-XXXX-C
    formatted = f"{short[0:4]}-{short[4:8]}-{short[8:12]}-{short[12:16]}-{checksum}"
    return formatted

def paper_code_to_hash_prefix(paper_code: str) -> tuple[str, bool]:
    """
    Validate paper code and extract hash prefix.
    Returns (hash_prefix, is_valid).
    """
    # Remove dashes and spaces
    clean = paper_code.replace("-", "").replace(" ", "").upper()
    
    if len(clean) != 17:
        return None, False
    
    short = clean[:16]
    provided_checksum = clean[16]
    
    # Verify checksum
    checksum_val = sum(ord(c) for c in short) % 36
    if checksum_val < 10:
        expected_checksum = str(checksum_val)
    else:
        expected_checksum = chr(ord('A') + checksum_val - 10)
    
    if provided_checksum != expected_checksum:
        return short, False  # Return prefix anyway for debugging
    
    return short.lower(), True

def generate_qr_code(data: str, filename: str) -> bool:
    """
    Generate QR code PNG if qrcode library available.
    Returns True if successful.
    """
    try:
        import qrcode
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)
        return True
    except ImportError:
        return False

def append_witness(meter_name: str, paper_code: str, full_hash: str, timestamp: str):
    """Append to witness file for cloud sync verification."""
    witness_path = Path(os.environ.get("METER_WITNESS", WITNESS_FILE))
    witness_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(witness_path, 'a') as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"METER: {meter_name}\n")
        f.write(f"LOCKED: {timestamp}\n")
        f.write(f"PAPER CODE: {paper_code}\n")
        f.write(f"FULL HASH: {full_hash}\n")
        f.write(f"{'='*60}\n")
    
    return witness_path

def parse_time(time_str: str) -> int:
    """Parse time string to milliseconds."""
    try:
        dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
        return int(dt.timestamp() * 1000)
    except ValueError:
        try:
            return int(float(time_str) * 1000)
        except ValueError:
            raise ValueError(f"Cannot parse time '{time_str}'")

def format_elapsed(seconds: float, short: bool = False) -> str:
    """Format elapsed time in human-readable form."""
    if seconds < 0:
        return "not started yet" if not short else "-"
    
    days = int(seconds // 86400)
    hours = int((seconds % 86400) // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    
    if short:
        if days > 0:
            return f"{days}d {hours}h"
        elif hours > 0:
            return f"{hours}h {minutes}m"
        else:
            return f"{minutes}m {secs}s"
    
    parts = []
    if days > 0:
        parts.append(f"{days}d")
    if hours > 0 or days > 0:
        parts.append(f"{hours}h")
    if minutes > 0 or hours > 0 or days > 0:
        parts.append(f"{minutes}m")
    parts.append(f"{secs}s")
    
    return " ".join(parts)

def format_hours(seconds: float) -> str:
    """Format as decimal hours."""
    if seconds < 0:
        return "0.0 hours"
    hours = seconds / 3600
    return f"{hours:,.1f} hours"

def format_money(amount: float) -> str:
    """Format as currency."""
    return f"${amount:,.2f}"

def format_progress_bar(percent: float, width: int = 20) -> str:
    """Create a text progress bar."""
    filled = int(width * percent / 100)
    empty = width - filled
    bar = "█" * filled + "░" * empty
    return f"[{bar}] {percent:.1f}%"

def cmd_create(args):
    """Create a new meter."""
    data = load_meters()
    
    if args.name in data["meters"]:
        print(f"Error: Meter '{args.name}' already exists.", file=sys.stderr)
        sys.exit(1)
    
    # Parse start time
    if args.start:
        try:
            start_ms = parse_time(args.start)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        start_ms = int(time.time() * 1000)
    
    # Parse end time
    end_ms = None
    if args.end:
        try:
            end_ms = parse_time(args.end)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    
    # Determine mode
    if args.mode:
        mode = args.mode
    elif end_ms:
        mode = "between"
    else:
        mode = "up"
    
    if mode in ["down", "between"] and not end_ms:
        print(f"Error: Mode '{mode}' requires --end time.", file=sys.stderr)
        sys.exit(1)
    
    salt = hashlib.sha256(os.urandom(32)).hexdigest()[:16]
    
    meter = {
        "name": args.name,
        "description": args.description or "",
        "start_ms": start_ms,
        "end_ms": end_ms,
        "created_ms": int(time.time() * 1000),
        "locked": False,
        "locked_ms": None,
        "salt": salt,
        "integrity_hash": None,
        "paper_code": None,
        "mode": mode,
        "milestones": [],
        "notify_channel": args.channel,
        "notify_target": args.target,
        "notify_email": args.notify_email,
        "notify_from_email": args.from_email
    }
    
    data["meters"][args.name] = meter
    save_meters(data)
    
    start_dt = datetime.fromtimestamp(start_ms / 1000, tz=timezone.utc)
    print(f"✓ Created meter '{args.name}'")
    print(f"  Mode: {mode.upper()}")
    print(f"  Start: {start_dt.isoformat()}")
    if end_ms:
        end_dt = datetime.fromtimestamp(end_ms / 1000, tz=timezone.utc)
        print(f"  End: {end_dt.isoformat()}")
    print(f"  Status: UNLOCKED")

def cmd_milestone(args):
    """Add a milestone to a meter."""
    data = load_meters()
    
    if args.name not in data["meters"]:
        print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
        sys.exit(1)
    
    meter = data["meters"][args.name]
    
    milestone = {
        "id": hashlib.sha256(os.urandom(8)).hexdigest()[:8],
        "type": args.type,
        "value": args.value,
        "message": args.message,
        "fired": False,
        "fired_ms": None
    }
    
    meter["milestones"].append(milestone)
    save_meters(data)
    
    if args.type == "hours":
        print(f"✓ Added milestone: notify at {args.value:,.0f} hours")
    else:
        print(f"✓ Added milestone: notify at {args.value}%")

def cmd_milestones_list(args):
    """List milestones for a meter."""
    data = load_meters()
    
    if args.name not in data["meters"]:
        print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
        sys.exit(1)
    
    meter = data["meters"][args.name]
    
    if not meter["milestones"]:
        print(f"No milestones for meter '{args.name}'")
        return
    
    print(f"Milestones for '{args.name}':")
    for m in meter["milestones"]:
        status = "✓" if m["fired"] else "○"
        val = f"{m['value']:,.0f}h" if m["type"] == "hours" else f"{m['value']}%"
        print(f"  {status} {val}: {m['message']}")

def cmd_check_milestones(args):
    """Check all meters for milestone triggers AND timer completions."""
    data = load_meters()
    now_ms = int(time.time() * 1000)
    triggered = []
    email_results = []
    
    for name, meter in data["meters"].items():
        elapsed_ms = now_ms - meter["start_ms"]
        elapsed_hours = elapsed_ms / (1000 * 3600)
        elapsed_str = format_elapsed(elapsed_ms / 1000)
        
        mode = meter.get("mode", "up")
        percent = None
        
        # Get email settings for this meter
        notify_email = meter.get("notify_email")
        notify_from_email = meter.get("notify_from_email")
        
        if mode in ["down", "between"] and meter.get("end_ms"):
            total_ms = meter["end_ms"] - meter["start_ms"]
            percent = (elapsed_ms / total_ms) * 100 if total_ms > 0 else 0
            
            # Check for timer completion (countdown/between reached end)
            if now_ms >= meter["end_ms"] and not meter.get("completed_fired"):
                meter["completed_fired"] = True
                desc = meter.get("description", name)
                if mode == "down":
                    msg = f"⏰ COUNTDOWN COMPLETE: {desc}"
                else:
                    msg = f"🏁 JOURNEY COMPLETE: {desc} (100%)"
                
                triggered.append({
                    "meter": name,
                    "milestone_id": "_completion_",
                    "type": "completion",
                    "value": 100,
                    "message": msg,
                    "channel": meter.get("notify_channel"),
                    "target": meter.get("notify_target"),
                    "notify_email": notify_email,
                    "description": desc
                })
                
                # Send email notification if configured
                if notify_email:
                    success, result = send_milestone_email(
                        notify_email, name, msg, elapsed_str, desc, notify_from_email
                    )
                    email_results.append({"meter": name, "email": notify_email, "success": success, "result": result})
        
        # Check milestones
        for m in meter.get("milestones", []):
            if m["fired"]:
                continue
            
            should_fire = False
            if m["type"] == "hours" and elapsed_hours >= m["value"]:
                should_fire = True
            elif m["type"] == "percent" and percent is not None and percent >= m["value"]:
                should_fire = True
            
            if should_fire:
                m["fired"] = True
                m["fired_ms"] = now_ms
                triggered.append({
                    "meter": name,
                    "milestone_id": m["id"],
                    "type": m["type"],
                    "value": m["value"],
                    "message": m["message"],
                    "channel": meter.get("notify_channel"),
                    "target": meter.get("notify_target"),
                    "notify_email": notify_email,
                    "description": meter.get("description", "")
                })
                
                # Send email notification if configured
                if notify_email:
                    success, result = send_milestone_email(
                        notify_email, name, m["message"], elapsed_str, 
                        meter.get("description", ""), notify_from_email
                    )
                    email_results.append({"meter": name, "email": notify_email, "success": success, "result": result})
    
    if triggered:
        save_meters(data)
    
    output = {"triggered": triggered}
    if email_results:
        output["email_notifications"] = email_results
    
    print(json.dumps(output, indent=2))

def send_email_sendgrid(to_email: str, subject: str, html_content: str, text_content: str,
                        from_email: str = None) -> tuple[bool, str]:
    """
    Send email via SendGrid API.
    Requires SENDGRID_API_KEY environment variable.
    Returns (success, message).
    """
    api_key = os.environ.get("SENDGRID_API_KEY")
    if not api_key:
        return False, "SENDGRID_API_KEY environment variable not set"
    
    # Default from email
    if not from_email:
        from_email = os.environ.get("SENDGRID_FROM_EMAIL", "tardis@noreply.example.com")
    
    payload = {
        "personalizations": [{"to": [{"email": to_email}]}],
        "from": {"email": from_email, "name": "TARDIS"},
        "subject": subject,
        "content": [
            {"type": "text/plain", "value": text_content},
            {"type": "text/html", "value": html_content}
        ],
        "tracking_settings": {
            "subscription_tracking": {
                "enable": True,
                "substitution_tag": "<%asm_group_unsubscribe_url%>"
            }
        }
    }
    
    data = json.dumps(payload).encode('utf-8')
    
    req = urllib.request.Request(
        "https://api.sendgrid.com/v3/mail/send",
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            return True, f"Email sent to {to_email}"
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8') if e.fp else str(e)
        return False, f"SendGrid error {e.code}: {error_body}"
    except urllib.error.URLError as e:
        return False, f"Network error: {e.reason}"


def generate_verification_email(meter_name: str, paper_code: str, full_hash: str,
                                 description: str, lock_time: str) -> tuple[str, str, str]:
    """Generate email subject, HTML content, and text content for verification email."""
    
    subject = f"🔒 TARDIS Verification Code: {meter_name}"
    
    text_content = f"""TARDIS VERIFICATION CODE
{'='*40}

Meter: {meter_name}
Description: {description or 'N/A'}
Locked: {lock_time}

📋 PAPER CODE (save this!):

    {paper_code}

To verify later, run:
    meter.py verify {meter_name} "{paper_code}"

Full hash: {full_hash}

---
This code proves the meter hasn't been tampered with.
Keep this email - you'll need the paper code to verify.

Sent by TARDIS


To unsubscribe: <%asm_group_unsubscribe_raw_url%>
"""
    
    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 20px; background: #f5f5f5; }}
        .container {{ max-width: 600px; margin: 0 auto; background: white; border-radius: 10px; padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .header {{ text-align: center; margin-bottom: 30px; }}
        .header h1 {{ color: #333; margin: 0; }}
        .code-box {{ background: #1a1a2e; color: #00ff88; padding: 30px; border-radius: 8px; text-align: center; margin: 20px 0; }}
        .code {{ font-family: 'SF Mono', Monaco, monospace; font-size: 28px; letter-spacing: 3px; font-weight: bold; }}
        .details {{ background: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0; }}
        .details table {{ width: 100%; border-collapse: collapse; }}
        .details td {{ padding: 8px 0; }}
        .details td:first-child {{ color: #666; width: 120px; }}
        .verify-cmd {{ background: #2d2d2d; color: #e0e0e0; padding: 15px; border-radius: 5px; font-family: monospace; font-size: 14px; overflow-x: auto; }}
        .footer {{ text-align: center; color: #999; font-size: 12px; margin-top: 30px; padding-top: 20px; border-top: 1px solid #eee; }}
        .hash {{ font-family: monospace; font-size: 11px; color: #999; word-break: break-all; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔒 Meter Locked</h1>
            <p style="color: #666;">Your verification code is below</p>
        </div>
        
        <div class="code-box">
            <div class="code">{paper_code}</div>
            <p style="color: #888; margin: 10px 0 0 0; font-size: 14px;">Paper Code</p>
        </div>
        
        <div class="details">
            <table>
                <tr><td>Meter</td><td><strong>{meter_name}</strong></td></tr>
                <tr><td>Description</td><td>{description or 'N/A'}</td></tr>
                <tr><td>Locked</td><td>{lock_time}</td></tr>
            </table>
        </div>
        
        <h3>To verify later:</h3>
        <div class="verify-cmd">
            meter.py verify {meter_name} "{paper_code}"
        </div>
        
        <div class="footer">
            <p>This code proves your meter hasn't been tampered with.</p>
            <p>Keep this email safe - you'll need the paper code to verify.</p>
            <p class="hash">Full hash: {full_hash}</p>
            <p style="margin-top: 15px;">⏱️ Sent by TARDIS</p>
            <br><br>
            <p style="font-size: 11px; color: #aaa;">
                <a href="<%asm_group_unsubscribe_url%>" style="color: #aaa;">Click here to unsubscribe</a> from TARDIS notifications.
            </p>
        </div>
    </div>
</body>
</html>
"""
    
    return subject, html_content, text_content


def send_milestone_email(to_email: str, meter_name: str, milestone_message: str,
                         elapsed_str: str, description: str, from_email: str = None) -> tuple[bool, str]:
    """
    Send milestone notification email via SendGrid.
    Returns (success, message).
    """
    api_key = os.environ.get("SENDGRID_API_KEY")
    if not api_key:
        return False, "SENDGRID_API_KEY not set"
    
    if not from_email:
        from_email = os.environ.get("SENDGRID_FROM_EMAIL", "hour-meter@noreply.example.com")
    
    subject = f"🎯 Milestone: {meter_name}"
    
    text_content = f"""TARDIS MILESTONE REACHED!
{'='*40}

Meter: {meter_name}
Description: {description or 'N/A'}

🎯 MILESTONE:
{milestone_message}

⏱️ Elapsed: {elapsed_str}

---
Sent by TARDIS


To unsubscribe from these notifications: <%asm_group_unsubscribe_raw_url%>
"""
    
    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 20px; background: #f5f5f5; }}
        .container {{ max-width: 600px; margin: 0 auto; background: white; border-radius: 10px; padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        .header {{ text-align: center; margin-bottom: 20px; }}
        .milestone-box {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 25px; border-radius: 8px; text-align: center; margin: 20px 0; }}
        .milestone-msg {{ font-size: 24px; font-weight: bold; margin: 0; }}
        .details {{ background: #f8f9fa; padding: 15px; border-radius: 8px; margin: 20px 0; }}
        .footer {{ text-align: center; color: #999; font-size: 12px; margin-top: 20px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 Milestone Reached!</h1>
        </div>
        
        <div class="milestone-box">
            <p class="milestone-msg">{milestone_message}</p>
        </div>
        
        <div class="details">
            <p><strong>Meter:</strong> {meter_name}</p>
            <p><strong>Description:</strong> {description or 'N/A'}</p>
            <p><strong>Elapsed:</strong> {elapsed_str}</p>
        </div>
        
        <div class="footer">
            <p>⏱️ Sent by TARDIS</p>
            <br><br>
            <p style="font-size: 11px; color: #aaa;">
                <a href="<%asm_group_unsubscribe_url%>" style="color: #aaa;">Click here to unsubscribe</a> from TARDIS milestone notifications.
            </p>
        </div>
    </div>
</body>
</html>
"""
    
    payload = {
        "personalizations": [{"to": [{"email": to_email}]}],
        "from": {"email": from_email, "name": "TARDIS"},
        "subject": subject,
        "content": [
            {"type": "text/plain", "value": text_content},
            {"type": "text/html", "value": html_content}
        ],
        "tracking_settings": {
            "subscription_tracking": {
                "enable": True,
                "substitution_tag": "<%asm_group_unsubscribe_url%>"
            }
        }
    }
    
    data = json.dumps(payload).encode('utf-8')
    
    req = urllib.request.Request(
        "https://api.sendgrid.com/v3/mail/send",
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            return True, f"Milestone email sent to {to_email}"
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8') if e.fp else str(e)
        return False, f"SendGrid error {e.code}: {error_body}"
    except urllib.error.URLError as e:
        return False, f"Network error: {e.reason}"


def generate_mailto_link(meter_name: str, paper_code: str, full_hash: str, 
                         description: str, lock_time: str) -> str:
    """Generate a mailto: link for emailing the verification code to yourself."""
    import urllib.parse
    
    subject = f"🔒 TARDIS Verification Code: {meter_name}"
    
    body = f"""TARDIS VERIFICATION CODE
============================

Meter: {meter_name}
Description: {description or 'N/A'}
Locked: {lock_time}

📋 PAPER CODE (save this!):

    {paper_code}

To verify later, run:
    meter.py verify {meter_name} "{paper_code}"

Full hash: {full_hash}

---
This code proves the meter hasn't been tampered with.
Keep this email - you'll need the paper code to verify.

Sent by TARDIS
"""
    
    mailto = f"mailto:?subject={urllib.parse.quote(subject)}&body={urllib.parse.quote(body)}"
    return mailto

def cmd_lock(args):
    """Lock a meter with tamper-evident hash."""
    data = load_meters()
    
    if args.name not in data["meters"]:
        print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
        sys.exit(1)
    
    meter = data["meters"][args.name]
    
    if meter["locked"]:
        print(f"Error: Meter '{args.name}' is already locked.", file=sys.stderr)
        sys.exit(1)
    
    full_hash = compute_hash(meter["name"], meter["start_ms"], meter["salt"])
    paper_code = hash_to_paper_code(full_hash)
    lock_time = datetime.now(timezone.utc)
    lock_time_str = lock_time.strftime('%Y-%m-%d %H:%M:%S UTC')
    
    meter["locked"] = True
    meter["locked_ms"] = int(time.time() * 1000)
    meter["integrity_hash"] = full_hash
    meter["paper_code"] = paper_code
    
    save_meters(data)
    
    print(f"🔒 LOCKED: {args.name}")
    print()
    print(f"╔══════════════════════════════════════════════════════════════╗")
    print(f"║  PAPER CODE (write this down):                               ║")
    print(f"║                                                              ║")
    print(f"║     {paper_code}                          ║")
    print(f"║                                                              ║")
    print(f"╚══════════════════════════════════════════════════════════════╝")
    print()
    print(f"📋 FOUR WAYS TO SAVE THIS:")
    print()
    print(f"   1️⃣  PAPER: Write the code above on paper/sticky note")
    print(f"       It has a checksum - we'll catch typos when you verify")
    print()
    print(f"   2️⃣  PHOTO: Take a screenshot or photo of this screen")
    print(f"       Store in your camera roll or cloud photos")
    print()
    print(f"   3️⃣  WITNESS FILE: Auto-saved to:")
    
    # Save to witness file
    witness_path = append_witness(
        args.name, 
        paper_code, 
        full_hash,
        lock_time.isoformat()
    )
    print(f"       {witness_path}")
    print(f"       (Sync this folder to Dropbox/iCloud/Google Drive)")
    print()
    
    # Generate mailto link
    mailto_link = generate_mailto_link(
        args.name, paper_code, full_hash,
        meter.get("description", ""), lock_time_str
    )
    print(f"   4️⃣  EMAIL TO SELF: Click or copy this link:")
    print(f"       {mailto_link[:80]}...")
    print()
    
    # Also output a compact version for easy copying
    print(f"   📧 Or copy this ready-to-paste message:")
    print(f"   ─────────────────────────────────────────")
    print(f"   🔒 {args.name} | Code: {paper_code} | Locked: {lock_time_str}")
    print(f"   ─────────────────────────────────────────")
    print()
    
    # Try to generate QR code
    qr_path = Path(f"{args.name}-verify.png")
    if generate_qr_code(f"meter:{args.name}:{paper_code}", str(qr_path)):
        print(f"   🔲 QR CODE: Saved to {qr_path}")
        print()
    
    print(f"   Full hash (for nerds): {full_hash}")
    print()
    print(f"   To verify later: meter.py verify {args.name} {paper_code}")
    
    # Send email if requested
    if hasattr(args, 'email') and args.email:
        print()
        print(f"   📧 Sending verification email...")
        subject, html_content, text_content = generate_verification_email(
            args.name, paper_code, full_hash,
            meter.get("description", ""), lock_time_str
        )
        from_email = getattr(args, 'from_email', None)
        success, message = send_email_sendgrid(args.email, subject, html_content, text_content, from_email)
        if success:
            print(f"   ✅ {message}")
        else:
            print(f"   ❌ {message}")

def cmd_check(args):
    """Check a meter's status."""
    data = load_meters()
    
    if args.name not in data["meters"]:
        print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
        sys.exit(1)
    
    meter = data["meters"][args.name]
    now_ms = int(time.time() * 1000)
    
    start_dt = datetime.fromtimestamp(meter["start_ms"] / 1000, tz=timezone.utc)
    elapsed_ms = now_ms - meter["start_ms"]
    elapsed_seconds = elapsed_ms / 1000
    
    mode = meter.get("mode", "up")
    
    print(f"⏱️  Meter: {meter['name']} ({mode.upper()})")
    if meter["description"]:
        print(f"   {meter['description']}")
    print()
    
    if mode == "up":
        print(f"   📍 Started: {start_dt.strftime('%Y-%m-%d %H:%M:%S')} UTC")
        print(f"   ⏱️  Elapsed: {format_elapsed(elapsed_seconds)}")
        print(f"   🕐 Hours:   {format_hours(elapsed_seconds)}")
        if elapsed_seconds > 86400:
            print(f"   📅 Days:    {elapsed_seconds / 86400:,.1f}")
        
    elif mode == "down":
        end_dt = datetime.fromtimestamp(meter["end_ms"] / 1000, tz=timezone.utc)
        remaining_ms = meter["end_ms"] - now_ms
        remaining_seconds = remaining_ms / 1000
        
        print(f"   🎯 Target: {end_dt.strftime('%Y-%m-%d %H:%M:%S')} UTC")
        
        if remaining_seconds <= 0:
            print(f"   ✅ COMPLETE! ({format_elapsed(-remaining_seconds)} ago)")
        else:
            print(f"   ⏳ Remaining: {format_elapsed(remaining_seconds)}")
            print(f"   🕐 Hours:     {format_hours(remaining_seconds)}")
        
    elif mode == "between":
        end_dt = datetime.fromtimestamp(meter["end_ms"] / 1000, tz=timezone.utc)
        total_ms = meter["end_ms"] - meter["start_ms"]
        remaining_ms = meter["end_ms"] - now_ms
        remaining_seconds = remaining_ms / 1000
        
        percent = (elapsed_ms / total_ms) * 100 if total_ms > 0 else 0
        percent = min(100, max(0, percent))
        
        print(f"   📍 Start:     {start_dt.strftime('%Y-%m-%d %H:%M:%S')} UTC")
        print(f"   🎯 End:       {end_dt.strftime('%Y-%m-%d %H:%M:%S')} UTC")
        print()
        print(f"   {format_progress_bar(percent)}")
        print()
        print(f"   ✅ Elapsed:   {format_elapsed(elapsed_seconds)} ({elapsed_seconds/3600:,.0f} hrs)")
        
        if remaining_seconds <= 0:
            print(f"   🎉 COMPLETE!")
        else:
            print(f"   ⏳ Remaining: {format_elapsed(remaining_seconds)} ({remaining_seconds/3600:,.0f} hrs)")
    
    if meter["milestones"]:
        print()
        print(f"   Milestones:")
        for m in meter["milestones"]:
            status = "✓" if m["fired"] else "○"
            val = f"{m['value']:,.0f}h" if m["type"] == "hours" else f"{m['value']}%"
            print(f"   {status} {val}: {m['message'][:40]}")
    
    print()
    if meter["locked"]:
        expected_hash = compute_hash(meter["name"], meter["start_ms"], meter["salt"])
        if expected_hash == meter["integrity_hash"]:
            print(f"   🔒 LOCKED ✓ (integrity verified)")
            print(f"   📋 Paper code: {meter.get('paper_code', 'N/A')}")
        else:
            print(f"   ⚠️  TAMPERED! Hash mismatch!")
    else:
        print(f"   🔓 UNLOCKED")

def cmd_verify(args):
    """Verify against paper code or full hash."""
    data = load_meters()
    
    if args.name not in data["meters"]:
        print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
        sys.exit(1)
    
    meter = data["meters"][args.name]
    
    if not meter["locked"]:
        print(f"Error: Meter '{args.name}' is not locked.", file=sys.stderr)
        sys.exit(1)
    
    expected_hash = compute_hash(meter["name"], meter["start_ms"], meter["salt"])
    input_code = args.code
    
    # Check if it's a paper code (has dashes or is ~17 chars) or full hash
    clean_input = input_code.replace("-", "").replace(" ", "")
    
    if len(clean_input) <= 20:
        # Treat as paper code
        prefix, checksum_valid = paper_code_to_hash_prefix(input_code)
        
        if not checksum_valid:
            print(f"⚠️  CHECKSUM ERROR!")
            print(f"   The paper code has a typo. Double-check what you wrote.")
            print(f"   You entered: {input_code}")
            if prefix:
                print(f"   Expected checksum for '{prefix}' doesn't match.")
            sys.exit(1)
        
        if expected_hash.startswith(prefix):
            print(f"✅ VERIFIED!")
            print(f"   Paper code matches. Meter '{args.name}' has NOT been tampered with.")
            print()
            print(f"   Paper code: {meter.get('paper_code')}")
            print(f"   Created:    {datetime.fromtimestamp(meter['start_ms']/1000, tz=timezone.utc).strftime('%Y-%m-%d')}")
        else:
            print(f"❌ MISMATCH!")
            print(f"   Paper code does NOT match stored hash.")
            print(f"   The meter may have been TAMPERED with!")
            print()
            print(f"   Your code:   {input_code}")
            print(f"   Stored code: {meter.get('paper_code')}")
            sys.exit(1)
    else:
        # Treat as full hash
        if clean_input.lower() == expected_hash.lower():
            print(f"✅ VERIFIED! Full hash matches.")
        else:
            print(f"❌ MISMATCH! Hashes do not match.")
            print(f"   External:  {input_code}")
            print(f"   Computed:  {expected_hash}")
            sys.exit(1)

def cmd_witness(args):
    """Show or manage the witness file."""
    witness_path = Path(os.environ.get("METER_WITNESS", WITNESS_FILE))
    
    if args.show:
        if witness_path.exists():
            print(f"📋 Witness file: {witness_path}")
            print()
            print(witness_path.read_text())
        else:
            print(f"No witness file found at {witness_path}")
    elif args.path:
        print(witness_path)
    else:
        print(f"Witness file location: {witness_path}")
        if witness_path.exists():
            lines = len(witness_path.read_text().strip().split('\n'))
            print(f"Status: exists ({lines} lines)")
        else:
            print(f"Status: not created yet (lock a meter to create)")

def cmd_list(args):
    """List all meters."""
    data = load_meters()
    
    if not data["meters"]:
        print("No meters found.")
        return
    
    now_ms = int(time.time() * 1000)
    
    print(f"{'Name':<20} {'Mode':<8} {'Status':<10} {'Progress':<25}")
    print("-" * 70)
    
    for name, meter in sorted(data["meters"].items()):
        mode = meter.get("mode", "up")
        status = "🔒" if meter["locked"] else "🔓"
        
        elapsed_ms = now_ms - meter["start_ms"]
        elapsed_hours = elapsed_ms / (1000 * 3600)
        
        if mode == "up":
            progress = f"{elapsed_hours:,.0f} hrs elapsed"
        elif mode == "down":
            remaining_ms = meter["end_ms"] - now_ms
            remaining_hours = remaining_ms / (1000 * 3600)
            if remaining_hours <= 0:
                progress = "COMPLETE"
            else:
                progress = f"{remaining_hours:,.0f} hrs remaining"
        else:
            total_ms = meter["end_ms"] - meter["start_ms"]
            pct = (elapsed_ms / total_ms) * 100 if total_ms > 0 else 0
            pct = min(100, max(0, pct))
            progress = f"{pct:.1f}% complete"
        
        print(f"{name:<20} {mode:<8} {status:<10} {progress:<25}")

def cmd_delete(args):
    """Delete a meter."""
    data = load_meters()
    
    if args.name not in data["meters"]:
        print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
        sys.exit(1)
    
    meter = data["meters"][args.name]
    
    if meter["locked"] and not args.force:
        print(f"Error: Meter '{args.name}' is locked. Use --force.", file=sys.stderr)
        sys.exit(1)
    
    del data["meters"][args.name]
    save_meters(data)
    print(f"✓ Deleted meter '{args.name}'")

def cmd_export(args):
    """Export meter data as JSON."""
    data = load_meters()
    
    if args.name:
        if args.name not in data["meters"]:
            print(f"Error: Meter '{args.name}' not found.", file=sys.stderr)
            sys.exit(1)
        export_data = {"meters": {args.name: data["meters"][args.name]}}
    else:
        export_data = data
    
    print(json.dumps(export_data, indent=2))

def cmd_career(args):
    """Career inventory projection."""
    data = load_meters()
    
    if args.meter:
        if args.meter not in data["meters"]:
            print(f"Error: Meter '{args.meter}' not found.", file=sys.stderr)
            sys.exit(1)
        meter = data["meters"][args.meter]
        now_ms = int(time.time() * 1000)
        elapsed_seconds = (now_ms - meter["start_ms"]) / 1000
        elapsed_years = elapsed_seconds / (365.25 * 24 * 3600)
        hours_worked = elapsed_years * args.hours_per_year
        career_start = datetime.fromtimestamp(meter["start_ms"] / 1000, tz=timezone.utc)
        print(f"📊 Career Inventory Projection")
        print(f"   Based on: {args.meter}")
        print(f"   Started:  {career_start.strftime('%Y-%m-%d')}")
    else:
        hours_worked = args.hours_worked or 0
        print(f"📊 Career Inventory Projection")
    
    total_hours = args.total_hours
    hours_per_year = args.hours_per_year
    hourly_rate = args.rate
    annual_raise = args.raise_pct / 100
    
    hours_remaining = max(0, total_hours - hours_worked)
    years_remaining = hours_remaining / hours_per_year
    years_worked = hours_worked / hours_per_year
    
    print()
    print(f"   ⏱️  Hours worked:     {hours_worked:>12,.0f} hrs ({years_worked:.1f} yrs)")
    print(f"   ⏳ Hours remaining:  {hours_remaining:>12,.0f} hrs ({years_remaining:.1f} yrs)")
    print(f"   📦 Total inventory:  {total_hours:>12,.0f} hrs ({total_hours/hours_per_year:.0f} yrs)")
    print()
    print(f"   {format_progress_bar((hours_worked/total_hours)*100)}")
    print()
    print(f"   💰 Current rate:     {format_money(hourly_rate)}/hr")
    print(f"   📈 Annual raise:     {args.raise_pct}%")
    print()
    
    total_earnings = 0
    current_rate = hourly_rate
    remaining = hours_remaining
    year = 1
    
    print(f"   {'Year':<6} {'Rate':>10} {'Earnings':>14} {'Cumulative':>14}")
    print(f"   " + "-" * 50)
    
    while remaining > 0:
        year_hours = min(hours_per_year, remaining)
        year_earnings = year_hours * current_rate
        total_earnings += year_earnings
        
        if year <= 3 or remaining <= hours_per_year or year % 5 == 0:
            print(f"   {year:<6} {format_money(current_rate):>10} {format_money(year_earnings):>14} {format_money(total_earnings):>14}")
        elif year == 4:
            print(f"   {'...':^6}")
        
        remaining -= year_hours
        current_rate *= (1 + annual_raise)
        year += 1
    
    print()
    print(f"   🎯 REMAINING EARNING POTENTIAL: {format_money(total_earnings)}")

def main():
    parser = argparse.ArgumentParser(description="TARDIS - Life event tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Create
    p_create = subparsers.add_parser("create", help="Create a new meter")
    p_create.add_argument("name", help="Meter name")
    p_create.add_argument("--start", "-s", help="Start time (ISO/unix, default: now)")
    p_create.add_argument("--end", "-e", help="End time (for countdown/between)")
    p_create.add_argument("--description", "-d", help="Description")
    p_create.add_argument("--mode", "-m", choices=["up", "down", "between"])
    p_create.add_argument("--channel", help="Notification channel")
    p_create.add_argument("--target", help="Notification target")
    p_create.add_argument("--notify-email", help="Email address for milestone notifications (requires SENDGRID_API_KEY)")
    p_create.add_argument("--from-email", help="From email for notifications (default: SENDGRID_FROM_EMAIL)")
    p_create.set_defaults(func=cmd_create)
    
    # Milestone
    p_milestone = subparsers.add_parser("milestone", help="Add milestone")
    p_milestone.add_argument("name", help="Meter name")
    p_milestone.add_argument("--type", "-t", choices=["hours", "percent"], required=True)
    p_milestone.add_argument("--value", "-v", type=float, required=True)
    p_milestone.add_argument("--message", "-m", required=True)
    p_milestone.set_defaults(func=cmd_milestone)
    
    # Milestones list
    p_milestones = subparsers.add_parser("milestones", help="List milestones")
    p_milestones.add_argument("name", help="Meter name")
    p_milestones.set_defaults(func=cmd_milestones_list)
    
    # Check milestones
    p_check_ms = subparsers.add_parser("check-milestones", help="Check all milestones (JSON)")
    p_check_ms.set_defaults(func=cmd_check_milestones)
    
    # Lock
    p_lock = subparsers.add_parser("lock", help="Lock meter")
    p_lock.add_argument("name", help="Meter name")
    p_lock.add_argument("--email", "-e", help="Send verification code to this email address (requires SENDGRID_API_KEY)")
    p_lock.add_argument("--from-email", help="From email address (default: SENDGRID_FROM_EMAIL or hour-meter@noreply.example.com)")
    p_lock.set_defaults(func=cmd_lock)
    
    # Check
    p_check = subparsers.add_parser("check", help="Check meter status")
    p_check.add_argument("name", help="Meter name")
    p_check.set_defaults(func=cmd_check)
    
    # Verify
    p_verify = subparsers.add_parser("verify", help="Verify with paper code or hash")
    p_verify.add_argument("name", help="Meter name")
    p_verify.add_argument("code", help="Paper code (XXXX-XXXX-XXXX-XXXX-C) or full hash")
    p_verify.set_defaults(func=cmd_verify)
    
    # Witness
    p_witness = subparsers.add_parser("witness", help="Manage witness file")
    p_witness.add_argument("--show", action="store_true", help="Show witness file contents")
    p_witness.add_argument("--path", action="store_true", help="Just print path")
    p_witness.set_defaults(func=cmd_witness)
    
    # List
    p_list = subparsers.add_parser("list", help="List all meters")
    p_list.set_defaults(func=cmd_list)
    
    # Delete
    p_delete = subparsers.add_parser("delete", help="Delete meter")
    p_delete.add_argument("name", help="Meter name")
    p_delete.add_argument("--force", "-f", action="store_true")
    p_delete.set_defaults(func=cmd_delete)
    
    # Export
    p_export = subparsers.add_parser("export", help="Export as JSON")
    p_export.add_argument("name", nargs="?")
    p_export.set_defaults(func=cmd_export)
    
    # Career
    p_career = subparsers.add_parser("career", help="Career projection")
    p_career.add_argument("--meter", "-m")
    p_career.add_argument("--hours-worked", "-w", type=float)
    p_career.add_argument("--total-hours", "-t", type=float, default=80000)
    p_career.add_argument("--hours-per-year", "-y", type=float, default=2000)
    p_career.add_argument("--rate", "-r", type=float, default=50)
    p_career.add_argument("--raise-pct", "-p", type=float, default=2)
    p_career.set_defaults(func=cmd_career)
    
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
```

### scripts/sendgrid_webhook.py

```python
#!/usr/bin/env python3
"""
SendGrid Webhook Server for Hour Meter

Receives SendGrid email events (opens, clicks, bounces, unsubscribes, spam reports)
and posts notifications to a configured Discord channel via OpenClaw.

Usage:
    # Start the webhook server
    python sendgrid_webhook.py --port 8089 --channel 1234567890
    
    # Or use environment variables
    WEBHOOK_PORT=8089 WEBHOOK_CHANNEL=1234567890 python sendgrid_webhook.py

Environment Variables:
    SENDGRID_WEBHOOK_PUBLIC_KEY - For signature verification (optional but recommended)
    SENDGRID_WEBHOOK_MAX_AGE_SECONDS - Max age for timestamp validation (default: 300)
    WEBHOOK_PORT - Server port (default: 8089)
    WEBHOOK_CHANNEL - Discord channel ID for notifications
    WEBHOOK_LOG_FILE - Path to log file (default: ~/.openclaw/sendgrid-webhook.log)
    OPENCLAW_GATEWAY_URL - OpenClaw gateway URL (default: http://localhost:4440)
    OPENCLAW_GATEWAY_TOKEN - OpenClaw gateway token for sending messages

Attribution:
    Concept & Design: Ross (@rm289)
    Implementation: Claude (OpenClaw Agent)
    Based on patterns from AIRM project
"""

import argparse
import base64
import hashlib
import json
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from typing import Optional, Tuple, Dict, Any, List

# Optional cryptography imports for signature verification
try:
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.serialization import load_der_public_key, load_pem_public_key
    from cryptography.exceptions import InvalidSignature
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False

# Default configuration
DEFAULT_PORT = 8089
DEFAULT_LOG_FILE = os.path.expanduser("~/.openclaw/sendgrid-webhook.log")
DEFAULT_GATEWAY_URL = "http://localhost:4440"
DEFAULT_MAX_AGE_SECONDS = 300

# Event type emoji mapping
EVENT_EMOJI = {
    "delivered": "✅",
    "open": "👀",
    "click": "🔗",
    "bounce": "⚠️",
    "dropped": "🚫",
    "deferred": "⏳",
    "unsubscribe": "🔕",
    "group_unsubscribe": "🔕",
    "spamreport": "🚨",
    "processed": "📤",
}

# Configuration holder
config: Dict[str, Any] = {}


def log(message: str, level: str = "INFO") -> None:
    """Log to file and stdout."""
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    log_line = f"[{timestamp}] [{level}] {message}"
    print(log_line)
    
    log_file = config.get("log_file", DEFAULT_LOG_FILE)
    if log_file:
        try:
            Path(log_file).parent.mkdir(parents=True, exist_ok=True)
            with open(log_file, "a") as f:
                f.write(log_line + "\n")
        except Exception as e:
            print(f"[WARN] Could not write to log file: {e}")


def get_webhook_public_key() -> str:
    """Get SendGrid webhook public key from environment."""
    return os.environ.get("SENDGRID_WEBHOOK_PUBLIC_KEY", "").strip()


def get_max_age_seconds() -> int:
    """Get max age for timestamp validation."""
    raw = os.environ.get("SENDGRID_WEBHOOK_MAX_AGE_SECONDS", "").strip()
    if not raw:
        return DEFAULT_MAX_AGE_SECONDS
    try:
        return max(0, int(raw))
    except ValueError:
        return DEFAULT_MAX_AGE_SECONDS


def validate_timestamp(timestamp_value: str) -> bool:
    """Validate webhook timestamp is within acceptable range."""
    max_age = get_max_age_seconds()
    if max_age <= 0:
        return True
    try:
        ts = int(timestamp_value)
    except (TypeError, ValueError):
        return False
    return abs(int(time.time()) - ts) <= max_age


def verify_signature(payload: bytes, signature: str, timestamp: str, public_key: str) -> bool:
    """Verify SendGrid webhook signature using ECDSA."""
    if not CRYPTO_AVAILABLE:
        log("Cryptography library not available - skipping signature verification", "WARN")
        return True
    
    if not public_key or not signature or not timestamp:
        return False
    
    key_text = public_key.strip()
    if not key_text:
        return False
    
    try:
        if "BEGIN PUBLIC KEY" in key_text:
            public_key_obj = load_pem_public_key(key_text.encode("utf-8"))
        else:
            key_bytes = base64.b64decode(key_text)
            public_key_obj = load_der_public_key(key_bytes)
        sig_bytes = base64.b64decode(signature)
    except (TypeError, ValueError) as e:
        log(f"Failed to decode signature or key: {e}", "ERROR")
        return False
    
    signed_payload = timestamp.encode("utf-8") + payload
    try:
        public_key_obj.verify(sig_bytes, signed_payload, ec.ECDSA(hashes.SHA256()))
        return True
    except InvalidSignature:
        return False
    except Exception as e:
        log(f"Signature verification error: {e}", "ERROR")
        return False


def format_event_message(event: Dict[str, Any]) -> str:
    """Format a SendGrid event as a Discord message."""
    event_type = event.get("event", "unknown")
    emoji = EVENT_EMOJI.get(event_type, "📧")
    recipient = event.get("email", "unknown")
    timestamp = event.get("timestamp")
    
    # Format timestamp in Eastern Time
    time_str = ""
    if timestamp:
        try:
            from zoneinfo import ZoneInfo
            dt = datetime.fromtimestamp(int(timestamp), tz=timezone.utc)
            dt_eastern = dt.astimezone(ZoneInfo("America/New_York"))
            tz_name = "EDT" if dt_eastern.dst() else "EST"
            time_str = dt_eastern.strftime(f'%Y-%m-%d %H:%M:%S {tz_name}')
        except (TypeError, ValueError):
            pass
    
    # Simple events: one line
    if event_type in ("delivered", "processed", "open", "deferred"):
        parts = [f"{emoji} **{event_type.upper()}**", f"`{recipient}`"]
        if time_str:
            parts.append(time_str)
        return " | ".join(parts)
    
    # Complex events: multi-line
    lines = [f"{emoji} **{event_type.upper()}** | `{recipient}`"]
    
    if event_type == "click":
        url = event.get("url", "N/A")
        lines.append(f"🔗 {url[:80]}..." if len(url) > 80 else f"🔗 {url}")
    
    if event_type == "bounce":
        reason = event.get("reason", "Unknown")
        bounce_type = event.get("type", "unknown")
        lines.append(f"⚠️ {bounce_type}: {reason[:100]}")
    
    if event_type in ("unsubscribe", "group_unsubscribe"):
        asm_group = event.get("asm_group_id", "N/A")
        lines.append(f"🔕 Group: {asm_group}")
    
    if event_type == "spamreport":
        lines.append("🚨 Marked as spam!")
    
    if time_str:
        lines[0] += f" | {time_str}"
    
    return "\n".join(lines)


def send_to_discord(message: str) -> Tuple[bool, str]:
    """Send a message to Discord via webhook URL or OpenClaw gateway."""
    
    # Method 1: Direct Discord Webhook (preferred - no dependencies)
    discord_webhook_url = config.get("discord_webhook_url")
    if discord_webhook_url:
        payload = {
            "content": message,
            "username": "TARDIS",
            "avatar_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/76/Tardis_BBC.svg/240px-Tardis_BBC.svg.png"
        }
        data = json.dumps(payload).encode("utf-8")
        
        try:
            req = urllib.request.Request(
                discord_webhook_url,
                data=data,
                headers={
                    "Content-Type": "application/json",
                    "User-Agent": "TARDIS-Webhook/1.0"
                },
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=10) as response:
                return True, "Message sent via Discord webhook"
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8") if e.fp else str(e)
            return False, f"Discord webhook HTTP {e.code}: {error_body}"
        except urllib.error.URLError as e:
            return False, f"Discord webhook network error: {e.reason}"
        except Exception as e:
            return False, f"Discord webhook error: {e}"
    
    # Method 2: OpenClaw Gateway API
    channel_id = config.get("channel")
    if not channel_id:
        return False, "No channel or webhook URL configured"
    
    gateway_url = config.get("gateway_url", DEFAULT_GATEWAY_URL)
    gateway_token = config.get("gateway_token", "")
    
    payload = {
        "action": "send",
        "channel": "discord",
        "target": str(channel_id),
        "message": message
    }
    
    data = json.dumps(payload).encode("utf-8")
    
    headers = {"Content-Type": "application/json"}
    if gateway_token:
        headers["Authorization"] = f"Bearer {gateway_token}"
    
    try:
        req = urllib.request.Request(
            f"{gateway_url}/api/message",
            data=data,
            headers=headers,
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            return True, "Message sent via gateway"
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8") if e.fp else str(e)
        return False, f"Gateway HTTP {e.code}: {error_body}"
    except urllib.error.URLError as e:
        return False, f"Gateway network error: {e.reason}"
    except Exception as e:
        return False, f"Gateway error: {e}"


def write_event_to_log(event: Dict[str, Any]) -> None:
    """Write event to a JSON log file for persistence."""
    events_file = os.path.expanduser("~/.openclaw/sendgrid-events.jsonl")
    try:
        Path(events_file).parent.mkdir(parents=True, exist_ok=True)
        with open(events_file, "a") as f:
            record = {
                "received_at": int(time.time()),
                "event": event
            }
            f.write(json.dumps(record) + "\n")
    except Exception as e:
        log(f"Could not write event to log: {e}", "WARN")


class WebhookHandler(BaseHTTPRequestHandler):
    """HTTP request handler for SendGrid webhooks."""
    
    def log_message(self, format: str, *args) -> None:
        """Override to use our logging."""
        log(f"HTTP: {format % args}", "DEBUG")
    
    def do_GET(self) -> None:
        """Handle GET requests - health check."""
        if self.path == "/health" or self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            response = {
                "status": "ok",
                "service": "hour-meter-sendgrid-webhook",
                "channel": config.get("channel"),
                "signature_verification": bool(get_webhook_public_key())
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self) -> None:
        """Handle POST requests - webhook events."""
        if self.path != "/webhooks/sendgrid":
            self.send_response(404)
            self.end_headers()
            return
        
        # Read body
        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length)
        
        # Signature verification
        public_key = get_webhook_public_key()
        if public_key:
            signature = self.headers.get("X-Twilio-Email-Event-Webhook-Signature", "").strip()
            timestamp = self.headers.get("X-Twilio-Email-Event-Webhook-Timestamp", "").strip()
            
            if not signature or not timestamp:
                log("Webhook denied: missing signature headers", "WARN")
                self.send_response(403)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "denied", "reason": "missing_signature"}).encode())
                return
            
            if not validate_timestamp(timestamp):
                log("Webhook denied: timestamp invalid", "WARN")
                self.send_response(403)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "denied", "reason": "timestamp_invalid"}).encode())
                return
            
            if not verify_signature(raw_body, signature, timestamp, public_key):
                log("Webhook denied: signature invalid", "WARN")
                self.send_response(403)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "denied", "reason": "signature_invalid"}).encode())
                return
            
            log("Webhook signature verified ✓")
        else:
            log("Webhook received (no signature verification configured)", "WARN")
        
        # Parse payload
        try:
            payload_str = raw_body.decode("utf-8", errors="replace").strip()
            if not payload_str:
                raise ValueError("Empty payload")
            parsed = json.loads(payload_str)
        except (json.JSONDecodeError, ValueError) as e:
            log(f"Webhook error: invalid JSON - {e}", "ERROR")
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "error", "reason": "invalid_json"}).encode())
            return
        
        # Process events
        events = parsed if isinstance(parsed, list) else [parsed]
        processed = 0
        
        for event in events:
            if not isinstance(event, dict):
                continue
            
            event_type = event.get("event", "unknown")
            recipient = event.get("email", "unknown")
            log(f"Processing event: {event_type} for {recipient}")
            
            # Write to persistent log
            write_event_to_log(event)
            
            # Format and send to Discord
            message = format_event_message(event)
            success, result = send_to_discord(message)
            
            if success:
                log(f"Posted to Discord: {event_type}")
                processed += 1
            else:
                log(f"Failed to post to Discord: {result}", "ERROR")
        
        # Respond
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok", "processed": processed}).encode())


def run_server(port: int) -> None:
    """Run the webhook server."""
    server_address = ("", port)
    httpd = HTTPServer(server_address, WebhookHandler)
    
    log(f"Starting SendGrid webhook server on port {port}")
    log(f"Webhook endpoint: http://localhost:{port}/webhooks/sendgrid")
    log(f"Health check: http://localhost:{port}/health")
    log(f"Discord channel: {config.get('channel', 'NOT SET')}")
    log(f"Signature verification: {'ENABLED' if get_webhook_public_key() else 'DISABLED'}")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        log("Shutting down webhook server")
        httpd.shutdown()


def get_pending_events(mark_processed: bool = False) -> List[Dict[str, Any]]:
    """Get pending events from the events log file."""
    events_file = os.path.expanduser("~/.openclaw/sendgrid-events.jsonl")
    processed_file = os.path.expanduser("~/.openclaw/sendgrid-events-processed.txt")
    
    if not os.path.exists(events_file):
        return []
    
    # Load processed event IDs
    processed_ids = set()
    if os.path.exists(processed_file):
        with open(processed_file, "r") as f:
            processed_ids = set(line.strip() for line in f if line.strip())
    
    pending = []
    with open(events_file, "r") as f:
        for line in f:
            if not line.strip():
                continue
            try:
                record = json.loads(line)
                event = record.get("event", {})
                event_id = event.get("sg_event_id") or f"{record.get('received_at')}_{event.get('email', '')}"
                
                if event_id not in processed_ids:
                    pending.append({
                        "id": event_id,
                        "received_at": record.get("received_at"),
                        "event": event
                    })
                    if mark_processed:
                        processed_ids.add(event_id)
            except json.JSONDecodeError:
                continue
    
    # Write back processed IDs
    if mark_processed and pending:
        with open(processed_file, "w") as f:
            f.write("\n".join(sorted(processed_ids)))
    
    return pending


def cmd_process_events(output_format: str = "text") -> int:
    """Process pending events and output them."""
    pending = get_pending_events(mark_processed=True)
    
    if not pending:
        if output_format == "json":
            print(json.dumps({"events": [], "count": 0}))
        else:
            print("No pending events.")
        return 0
    
    if output_format == "json":
        print(json.dumps({"events": pending, "count": len(pending)}, indent=2))
    else:
        for record in pending:
            event = record["event"]
            print(format_event_message(event))
            print("-" * 40)
    
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="SendGrid Webhook Server for Hour Meter",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    # Start server with Discord webhook (recommended)
    python sendgrid_webhook.py --port 8089 --discord-webhook https://discord.com/api/webhooks/xxx/yyy
    
    # Start server with channel ID (requires gateway)
    python sendgrid_webhook.py --port 8089 --channel 1234567890
    
    # Process pending events (for agent to post)
    python sendgrid_webhook.py --process-events
    python sendgrid_webhook.py --process-events --json
    
    # Test health endpoint
    curl http://localhost:8089/health
    
SendGrid Setup:
    1. Go to SendGrid > Settings > Mail Settings > Event Webhook
    2. Set the HTTP POST URL to: https://your-domain.com/webhooks/sendgrid
    3. Select events: Delivered, Opens, Clicks, Bounces, Unsubscribes, Spam Reports
    4. (Optional) Enable Signed Event Webhook and set SENDGRID_WEBHOOK_PUBLIC_KEY

Discord Webhook Setup (recommended):
    1. In Discord channel, go to Settings > Integrations > Webhooks
    2. Create a webhook, copy the URL
    3. Pass to --discord-webhook or set DISCORD_WEBHOOK_URL env var
        """
    )
    
    parser.add_argument(
        "--port", "-p",
        type=int,
        default=int(os.environ.get("WEBHOOK_PORT", DEFAULT_PORT)),
        help=f"Server port (default: {DEFAULT_PORT})"
    )
    parser.add_argument(
        "--channel", "-c",
        default=os.environ.get("WEBHOOK_CHANNEL", ""),
        help="Discord channel ID for notifications (via gateway)"
    )
    parser.add_argument(
        "--discord-webhook",
        default=os.environ.get("DISCORD_WEBHOOK_URL", ""),
        help="Discord webhook URL (direct posting, no gateway needed)"
    )
    parser.add_argument(
        "--gateway-url",
        default=os.environ.get("OPENCLAW_GATEWAY_URL", DEFAULT_GATEWAY_URL),
        help=f"OpenClaw gateway URL (default: {DEFAULT_GATEWAY_URL})"
    )
    parser.add_argument(
        "--gateway-token",
        default=os.environ.get("OPENCLAW_GATEWAY_TOKEN", ""),
        help="OpenClaw gateway token"
    )
    parser.add_argument(
        "--log-file",
        default=os.environ.get("WEBHOOK_LOG_FILE", DEFAULT_LOG_FILE),
        help=f"Log file path (default: {DEFAULT_LOG_FILE})"
    )
    parser.add_argument(
        "--process-events",
        action="store_true",
        help="Process pending events from log file and exit"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output in JSON format (with --process-events)"
    )
    
    args = parser.parse_args()
    
    # Process events mode
    if args.process_events:
        return cmd_process_events("json" if args.json else "text")
    
    # Validate required config for server mode
    if not args.channel and not args.discord_webhook:
        print("ERROR: Need --channel or --discord-webhook for server mode.", file=sys.stderr)
        print("       Or use --process-events to just process pending events.", file=sys.stderr)
        return 1
    
    # Set global config
    config["port"] = args.port
    config["channel"] = args.channel
    config["discord_webhook_url"] = args.discord_webhook
    config["gateway_url"] = args.gateway_url
    config["gateway_token"] = args.gateway_token
    config["log_file"] = args.log_file
    
    # Run server
    run_server(args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

