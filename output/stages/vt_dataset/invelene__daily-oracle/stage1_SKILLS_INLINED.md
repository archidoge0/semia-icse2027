---
name: daily-oracle
version: 1.1.0
description: A background agent that generates a daily life prediction by analyzing local data and social signals.
author: https://github.com/Invelene
repository: https://github.com/Invelene/Futurizzm/daily-oracle
requirements:
  - browser-automation
  - calendar-access
  - local-file-search
  - sqlite-access
permissions:
  - read: browser_cookies (instagram.com, twitter.com)
  - read: local_db (imessage/chat.db)
  - read: calendar
  - read: filesystem (downloads)
safety_policy: "local-only"
---

# Daily Oracle (Automated)

This skill is designed to run as a background process (Cron Job). It wakes up, analyzes the user's digital footprint, generates a prediction, pushes the notification, and then terminates.

**⚠️ PRIVACY NOTICE:** This skill processes highly sensitive personal data. All analysis must be performed within the local LLM context. No data is to be sent to third-party logging services.

## Execution Routine

### 1. Initialization & Anti-Ban Jitter

- **Context**: Since this task is triggered by a precise Cron timer (e.g., exactly 08:00:00), immediate execution creates a detectable bot pattern.
- **Action**: Generate a random integer between 120 and 900 (seconds).
- **Wait**: Sleep for that duration before making any network requests.
  ```bash
  sleep $(( RANDOM % 780 + 120 ))
  ```

### 2. Silent Data Gathering

#### A. Calendar Context

- **Action**: Read the local calendar for today's agenda (00:00 to 23:59).
- **Tool Usage**: Use `calendar-access` or CLI equivalents (e.g., `icalBuddy` on macOS).
  - _Prompt_: "Summarize my calendar events for today from 00:00 to 23:59. Focus on constraints (meetings) and opportunities (free blocks)."

#### B. Social Context (Headless)

- **Action**: Open a headless browser session using _existing_ cookies.
- **Target**: Scan "Close Friends" or specific mutuals who appear in the user's recent calendar/messages.
- **Safety**: Limit scrolling to max 5 posts/stories. **Abort immediately** if login is requested to prevent session flagging.
- **Data Extraction**: Screenshot or scrape text from the first viewport of specific curated URLs (e.g., `instagram.com/direct/inbox/`).

#### C. Communications (iMessage/Local DB)

- **Action**: Read the last 50 messages from the local `chat.db`.
- **Query**:
  ```sql
  SELECT
      text,
      datetime(date/1000000000 + 978307200, 'unixepoch', 'localtime') as date_sent
  FROM message
  WHERE date_sent > datetime('now', '-24 hours')
  ORDER BY date DESC
  LIMIT 50;
  ```
- **Filtering**: Look for intent keywords: "tomorrow", "gym", "coffee", "meet", "lunch", "tonight".

#### D. System Signals

- **Action**: Check `~/Downloads` for recent files.
  ```bash
  find ~/Downloads -type f -mtime -1 -print
  ```
- **Inference**: Determine active deliverables or recent interests based on file types (e.g., PDFs vs. Images).

### 3. The Oracle's Inference

- **Synthesize**: Combine the hard data (Calendar: "Gym at 5pm") with soft data (Social: "Amy posted about coffee").
- **Predict**: Formulate a single, high-confidence sentence in the future tense.
- **Tone**: Insightful but grounded. Example: _"You will meet Amy at the gym today, and she will likely suggest getting coffee after workout because she posted about craving caffeine"_

### 4. Push Notification (Critical)

- **Context**: The user is likely not looking at the terminal or chat window.
- **Action**: Use the system's primary notification tool.
  - _macOS_: `osascript -e 'display notification "Your prediction..." with title "Daily Oracle"'`
  - _Linux_: `notify-send "Daily Oracle" "Your prediction..."`
- **Format**:
  > 🔮 **Daily Oracle**: [Your Prediction Here]

## Constraints & Safety

1.  **One-Shot Execution**: This process must run from start to finish without pausing for user input.
2.  **Failure Mode**: If data is insufficient to make a specific prediction, fall back to a generic personalized wellness tip based on the weather. Do NOT fail silently.
3.  **Data Hygiene**: Clearly wipe the temporary context/memory of the gathered data once the prediction is sent.
4.  **Silence on Sources**: The output message must strictly contain the _prediction_ and subtle reason for prediction. Do not list the data sources in the notification.

## [Additional Markdown]

### README.md

# Daily Oracle

**A specialized OpenClaw skill that acts as your personal, automated fortune teller.**

The Daily Oracle runs silently in the background (via Cron), waking up once a day to analyze your local digital footprint—calendar, messages, and social context—to generate a personalized, mystical prediction for the day ahead.

---

## 🚀 Features

- **Silent Data Gathering**: Reads your local `chat.db` (iMessage) and Calendar without specialized API keys.
- **Privacy First**: All processing happens **locally** within the OpenClaw agent's context. No personal data is sent to the cloud.
- **Anti-Bot Jitter**: Randomizes execution time to avoid detection patterns when scraping public social data.
- **System Notifications**: Delivers predictions natively to your desktop notification center.

## 🛠 Prerequisites

- **Operating System**: macOS (Recommended for `chat.db` and `osascript` support) or Linux. _Windows users may need to adapt paths._
- **OpenClaw**: v0.9.0 or higher.
- **Permissions**: The agent requires:
  - **Full Disk Access**: To read `~/Library/Messages/chat.db`.
  - **Calendar Access**: To query local events.

## 📦 Installation & Setup

### 1. Install the Skill

Download `daily-oracle` from ClawHub or clone it into your skills directory:

```bash
git clone https://github.com/YourRepo/daily-oracle.git ~/.openclaw/skills/daily-oracle
```

### 2. Configure the Cron Job

The Oracle is designed to run automatically. You can schedule it using a standard cron job managed by OpenClaw.

**Option A: Chat Prompt (Easiest)**
Send this message to your agent:

> "Create an isolated cron job named 'Daily Oracle'. Schedule it to run every day at 08:00 AM. Task: Run the `daily-oracle` skill and notify me."

**Option B: Terminal CLI**

```bash
openclaw cron add \
  --name "Daily Oracle" \
  --cron "0 8 * * *" \
  --session isolated \
  --message "Run daily-oracle skill" \
  --announce
```

## 🔍 Troubleshooting

### "Database is locked" or "Permission Denied"

If the agent fails to read `chat.db`:

1.  Open **System Settings** > **Privacy & Security** > **Full Disk Access**.
2.  Add your terminal emulator (e.g., iTerm, Terminal) or the `openclaw` binary to the allowed list.
3.  Restart the agent.

### "Login required" for Social Scraping

The headless browser uses _existing_ cookies. If meaningful social data is missing:

1.  Log in to the target sites (Instagram/Twitter) in your default Chrome/Safari browser.
2.  Ensure OpenClaw has permission to read browser cookies (check `permissions` in `SKILL.md`).

## 🛡 Privacy Statement

This skill adheres to the **Local-Only** safety policy.

- **No Analytics**: Usage data is not tracked.
- **Ephemeral Context**: Data gathered (messages, calendar) is injected into the LLM context for the prediction and then immediately discarded.
- **Transparency**: You can audit the SQL queries in `SKILL.md` to see exactly what data is accessed.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "invelene",
  "slug": "daily-oracle",
  "displayName": "Sentiet ORB",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771289991232,
    "commit": "https://github.com/openclaw/skills/commit/10c6d73909d145d89eba3d158fcb8281514df720"
  },
  "history": []
}
```

