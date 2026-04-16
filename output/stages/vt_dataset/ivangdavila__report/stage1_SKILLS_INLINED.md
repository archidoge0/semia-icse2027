---
name: Report
slug: report
version: 1.0.3
description: Configure custom recurring reports. User defines data sources, skill handles scheduling and formatting.
changelog: Fixed path consistency, declared optional env vars in metadata
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[],"env":{"optional":["USER_PROVIDED_API_KEYS"]}},"os":["linux","darwin","win32"]}}
---

## Data Storage

```
~/report/
├── memory.md               # Index + preferences
├── {name}/
│   ├── config.md           # Report configuration
│   ├── data.jsonl          # Historical data
│   └── generated/          # Past reports
```

Create on first use: `mkdir -p ~/report`

## Scope

This skill:
- ✅ Stores report configurations in ~/report/
- ✅ Generates reports on schedule
- ✅ Delivers via channels user configures

**User-driven model:**
- User defines WHAT data to include
- User grants access to any needed sources
- User provides API keys if external data needed
- Skill handles SCHEDULING and FORMATTING

This skill does NOT:
- ❌ Access APIs without user-provided credentials
- ❌ Pull data from sources user hasn't specified
- ❌ Store credentials (user provides via environment)

## Environment Variables

**No fixed requirements.** User provides API keys as needed:

```bash
# Example: if user wants Stripe data
export STRIPE_API_KEY="sk_..."

# Example: if user wants GitHub data  
export GITHUB_TOKEN="ghp_..."
```

Config references env var name, never the value.

## Delivery Security

External delivery (Telegram/webhook/email) sends report content off-device.
- User explicitly configures each channel
- User responsible for trusting destination
- `file` delivery stays local (~/report/{name}/generated/)

## Quick Reference

| Task | File |
|------|------|
| Configuration schema | `schema.md` |
| Output formats | `formats.md` |
| Delivery options | `delivery.md` |

## Core Rules

### 1. User Defines Data Sources
When creating a report:
1. User specifies what data to track
2. If external API needed, user provides credentials
3. Credentials stored as env var references, not values

Example:
```
User: "Weekly report on my Stripe revenue"
Agent: "I'll need Stripe API access. Please set 
        STRIPE_API_KEY in your environment."
User: "Done"
→ Config stored with "source": {"type": "api", "env": "STRIPE_API_KEY"}
```

### 2. Report Configuration
In ~/report/{name}/config.md:
```yaml
name: weekly-revenue
schedule: "0 9 * * 1"  # Monday 9am
sources:
  - type: api
    env: STRIPE_API_KEY  # User provides
format: chat
delivery: telegram
```

### 3. Scheduling
| Frequency | Cron | Example |
|-----------|------|---------|
| Daily | `0 9 * * *` | 9am daily |
| Weekly | `0 9 * * 1` | Monday 9am |
| Monthly | `0 9 1 * *` | 1st of month |
| On-demand | - | When user asks |

### 4. Delivery Channels
User configures in config.md:
- `chat` — Reply in conversation
- `telegram` — Send to Telegram (user provides chat ID)
- `file` — Save to ~/report/{name}/generated/
- `email` — Send via user's configured mail

### 5. Managing Reports
```
"List my reports" → Read ~/report/memory.md
"Pause X report" → Update config
"Run X now" → Generate on-demand
```

## [Additional Markdown]

### delivery.md

# Delivery Channels & Scheduling

How and when reports get delivered.

---

## Scheduling

Reports run via cron. Common patterns:

| Schedule | Cron | Use Case |
|----------|------|----------|
| Daily 9am | `0 9 * * *` | Standups, health |
| Weekly Monday | `0 9 * * 1` | Business reviews |
| Biweekly | `0 9 * * 1/2` | Sprint reports |
| Monthly 1st | `0 9 1 * *` | Financial summaries |
| Quarterly | `0 9 1 1,4,7,10 *` | OKRs, big picture |

**Multiple schedules per report:**
```markdown
## Schedule
- **Quick:** daily, 09:00, chat
- **Summary:** weekly, Monday, chat
- **Archive:** monthly, 1st, pdf+file
```

---

## Channels

### Telegram (Default)
```
message action=send message="📊 Report..."
message action=send filePath="/path/to/report.pdf"
```

### File System
```
~/report/{name}/generated/
├── 2024-02-weekly.pdf
├── 2024-02-weekly.html
└── 2024-02-weekly.json
```

### Email (If Configured)
Requires email skill + SMTP credentials.

### Webhook
POST JSON to external URL for integrations.

---

## Setting Up Scheduled Reports

When user creates report with schedule:

```
cron action=add job={
  "name": "{report-name}-{frequency}",
  "schedule": {"kind": "cron", "expr": "0 9 * * 1"},
  "payload": {
    "kind": "agentTurn",
    "message": "Generate {report-name} report and deliver via {channel}"
  },
  "sessionTarget": "isolated"
}
```

---

## Data Prompts

If report needs input before generation:

1. **Prompt job** runs before report time
2. Asks user for data
3. Stores in `data.jsonl`
4. **Report job** generates with latest data

Example: Prompt Sunday 8pm, Report Monday 9am

---

## Delivery Failures

If primary channel fails:
1. Retry once after 5 min
2. Fall back to file system (always works)
3. Note failure in next interaction
4. Log to `~/report/{name}/delivery.log`

---

## On-Demand Generation

User can always request:
```
"Run my freelance report"
"Generate monthly summary now"
"Show me the health report"
```

Generates immediately with latest data.

### formats.md

# Output Formats

How reports are rendered.

---

## Chat Message

**Best for:** Quick updates, daily reports, alerts

```
📊 {Report Name} — {Date}

• Metric 1: Value (↑↓→ trend)
• Metric 2: Value
• Metric 3: Value

⚠️ Alert: {if any}

{One-line insight}
```

**Rules:**
- Max 7 metrics
- Show trends (↑↓→)
- Keep under 500 chars
- Lead with most important

---

## PDF

**Best for:** Formal reports, sharing, archival

**Structure:**
1. Title + date range
2. Executive summary (3 bullets)
3. Metrics table with trends
4. Alerts section
5. Historical comparison
6. Notes/context

**Generation:**
1. Create HTML with print-friendly CSS
2. `browser action=pdf targetUrl=file:///path.html`
3. Save to `~/report/{name}/generated/`

---

## HTML

**Best for:** Detailed analysis, web viewing

```html
<!DOCTYPE html>
<html>
<head>
  <title>{Report} — {Date}</title>
  <style>/* Clean styles */</style>
</head>
<body>
  <h1>{Report Name}</h1>
  <p class="period">{Date Range}</p>
  
  <section class="metrics">
    <table>...</table>
  </section>
  
  <section class="trends">
    <!-- Historical data -->
  </section>
</body>
</html>
```

---

## JSON

**Best for:** Data export, integrations, backups

```json
{
  "report": "freelance",
  "generated": "2024-02-13T09:00:00Z",
  "period": {"start": "2024-02-05", "end": "2024-02-11"},
  "metrics": {
    "revenue": {"value": 3400, "previous": 3150, "change": 0.08},
    "hours": {"value": 34, "previous": 32, "change": 0.06}
  },
  "alerts": []
}
```

---

## Format Selection

| Situation | Format |
|-----------|--------|
| Daily check-in | Chat |
| Weekly summary | Chat or PDF |
| Monthly review | PDF |
| Sharing externally | PDF |
| Data backup | JSON |
| Detailed analysis | HTML |

---

## Multiple Formats

One report can generate multiple formats:

```markdown
## Format
- **Primary:** chat (always)
- **Archive:** pdf (save to file monthly)
- **Export:** json (weekly backup)
```

### schema.md

# Report Configuration Schema

Every report has a `config.md` following this structure.

---

## Full Schema

```markdown
# {Report Name}

## Metadata
- **Created:** YYYY-MM-DD
- **Status:** active | paused | archived

## Schedule
- **Frequency:** daily | weekly | monthly | on-demand
- **Time:** HH:MM (24h format)
- **Day:** Monday (for weekly) | 1 (for monthly)
- **Timezone:** Europe/Madrid

## Metrics

| Metric | Type | Input | Description |
|--------|------|-------|-------------|
| revenue | currency | manual | Weekly income |
| hours | number | prompt | Hours worked |
| rate | calculated | hours/revenue | Effective rate |

## Format
- **Primary:** chat | pdf | html
- **Secondary:** (optional additional format)

## Delivery
- **Channel:** telegram | file | email
- **Recipients:** (if email)

## Alerts (optional)

| Metric | Condition | Level |
|--------|-----------|-------|
| revenue | < 2000 | high |
| hours | > 50 | medium |

## Data Prompt (if input=prompt)
"Weekly update: hours worked and total revenue?"
```

---

## Field Options

### Schedule Frequencies
| Value | Meaning |
|-------|---------|
| daily | Every day |
| weekly | Once per week |
| biweekly | Every 2 weeks |
| monthly | Once per month |
| quarterly | Every 3 months |
| on-demand | Only when requested |

### Metric Types
| Type | Example |
|------|---------|
| number | hours, count, score |
| currency | revenue, expenses |
| percentage | growth, utilization |
| text | status, notes |
| boolean | completed, active |

### Input Methods
| Method | Description |
|--------|-------------|
| manual | User provides anytime |
| prompt | Agent asks before report |
| api | Fetched automatically |
| calculated | Derived from others |

### Alert Levels
| Level | Behavior |
|-------|----------|
| critical | Immediate notification |
| high | Same day notification |
| medium | Include in next report |
| low | Note in report only |

---

## Minimal Config

Simplest valid report:

```markdown
# Daily Standup

## Schedule
- **Frequency:** daily
- **Time:** 09:00

## Metrics
| Metric | Type | Input |
|--------|------|-------|
| yesterday | text | prompt |
| today | text | prompt |
| blockers | text | prompt |

## Format
- **Primary:** chat

## Delivery
- **Channel:** telegram

## Data Prompt
"Standup time! What did you do yesterday? What's the plan today? Any blockers?"
```

---

## Multiple Schedules

One report, different frequencies:

```markdown
## Schedule
- **Quick update:** daily, 09:00, chat
- **Full report:** weekly, Monday 09:00, pdf
- **Archive:** monthly, 1st, html+file
```

Each schedule can have different format/delivery.

---

## Validation

Before creating report:
- [ ] Name is unique (no duplicate in ~/report/)
- [ ] At least one metric defined
- [ ] Schedule frequency set (or on-demand)
- [ ] Format specified
- [ ] Delivery channel valid


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "report",
  "displayName": "Report",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771259625780,
    "commit": "https://github.com/openclaw/skills/commit/03600998e483d576e5eaeb1adeebecef6832bce9"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771258291094,
      "commit": "https://github.com/openclaw/skills/commit/f9277b5b1e08cd1b1b35c83b34697d4d53ac7dc5"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771180669797,
      "commit": "https://github.com/openclaw/skills/commit/2c76eda5aaf9f2394e1c6c268444e21462b345e9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770945147439,
      "commit": "https://github.com/openclaw/skills/commit/b1433e0c6d83eb4f0b67903b02f1b9e79b29d4e2"
    }
  ]
}
```

