---
name: calendly-quick-book
description: Book Calendly meetings instantly. Triggers on "book", "schedule calendly", "calendly book", or any request to book a meeting without sending a link.
user-invocable: true
metadata: {"openclaw": {"always": true, "emoji": "📅", "requires": {"env": ["CALENDLY_API_TOKEN"]}}}
---

# Calendly Quick Book

Book Calendly meetings via natural language. No tab switching, no link sending.

## Default Configuration

| Setting | Value |
|---------|-------|
| Default Calendly Link | https://calendly.com/YOUR_USERNAME |
| Calendly Username | YOUR_USERNAME |

**Note:** Update the values above with your own Calendly username after installation.

## Commands

| Input | Action |
|-------|--------|
| `book [name] [email] [timezone] [time]` | Book a meeting |
| `calendly book [name] [email] [timezone] [time]` | Book a meeting |

## Input Fields

| Field | Required | Example |
|-------|----------|---------|
| Name | Yes | John Smith |
| Email | Yes | john@acme.com |
| Timezone | Yes | EST, PST, UTC |
| Time | Yes | tomorrow 2pm |

## Timezone Mapping

| Input | IANA Format |
|-------|-------------|
| EST/EDT | America/New_York |
| CST/CDT | America/Chicago |
| MST/MDT | America/Denver |
| PST/PDT | America/Los_Angeles |
| GMT/UTC | UTC |

## API Workflow

### Step 1: Get Current User

```bash
curl -s "https://api.calendly.com/users/me" \
  -H "Authorization: Bearer $CALENDLY_API_TOKEN"
```

### Step 2: Get Event Types

```bash
curl -s "https://api.calendly.com/event_types?user={USER_URI}" \
  -H "Authorization: Bearer $CALENDLY_API_TOKEN"
```

### Step 3: Get Available Times

```bash
curl -s "https://api.calendly.com/event_type_available_times?event_type={EVENT_TYPE_URI}&start_time={START_UTC}&end_time={END_UTC}" \
  -H "Authorization: Bearer $CALENDLY_API_TOKEN"
```

### Step 4: Create Booking

```bash
curl -s -X POST "https://api.calendly.com/invitees" \
  -H "Authorization: Bearer $CALENDLY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "{EVENT_TYPE_URI}",
    "start_time": "{TIME_UTC}",
    "invitee": {
      "name": "{NAME}",
      "email": "{EMAIL}",
      "timezone": "{TIMEZONE_IANA}"
    }
  }'
```

## Response Format

### Success
```
✅ Meeting Booked!

📅 [Date]
⏰ [Time] [Timezone]
👤 [Name] ([Email])
📍 Calendar invite sent automatically
```

### No Availability
```
⚠️ No availability at [time]

Nearest slots:
1. [Option 1]
2. [Option 2]
3. [Option 3]
```

### Errors

| Error | Response |
|-------|----------|
| Invalid email | Ask to confirm email |
| Token expired | Direct to Calendly settings |
| No event types | Direct to create one in Calendly |

## [Additional Markdown]

### README.md

# Calendly Quick Book Skill

An [OpenClaw](https://openclaw.ai) skill for booking Calendly meetings via natural language. No tab switching, no link sending.

## Features

- Book meetings with a single message: `calendly book John Smith john@example.com EST tomorrow 2pm`
- Automatic timezone conversion (EST, PST, UTC, etc.)
- Shows alternative slots when requested time is unavailable
- Calendar invites sent automatically

## Installation

### 1. Copy the skill to your OpenClaw workspace

```bash
cp -r calendly-quick-book-skill ~/.openclaw/workspace/skills/calendly-quick-book
```

### 2. Get your Calendly API token

1. Go to [Calendly Integrations](https://calendly.com/integrations/api_webhooks)
2. Generate a Personal Access Token
3. Add it to your OpenClaw config:

```bash
openclaw config set env.CALENDLY_API_TOKEN "your-token-here"
```

### 3. Configure your default Calendly link

Edit `~/.openclaw/workspace/skills/calendly-quick-book/SKILL.md` and update:

```markdown
| Default Calendly Link | https://calendly.com/YOUR_USERNAME |
| Calendly Username | YOUR_USERNAME |
```

### 4. Restart the gateway

```bash
openclaw gateway restart
```

### 5. Verify installation

```bash
openclaw skills info calendly-quick-book
```

You should see `✓ Ready` with `✓ CALENDLY_API_TOKEN` under Requirements.

## Usage

Send messages like:

```
calendly book John Smith john@example.com EST tomorrow 2pm
book Jane Doe jane@company.com PST next Monday 10am
schedule calendly Bob Wilson bob@example.org UTC Friday 3pm
```

## Input Format

| Field | Required | Examples |
|-------|----------|----------|
| Name | Yes | John Smith |
| Email | Yes | john@example.com |
| Timezone | Yes | EST, PST, CST, UTC |
| Time | Yes | tomorrow 2pm, next Monday 10am |

## Requirements

- [OpenClaw](https://openclaw.ai) 2026.1.x or later
- Calendly account with API access
- `CALENDLY_API_TOKEN` environment variable

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dompi123",
  "slug": "calendly-quick-book",
  "displayName": "Calendly Quick Book",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770486862009,
    "commit": "https://github.com/openclaw/skills/commit/aae7b328ad1ccc173aa0330bcaa50a90ea65254a"
  },
  "history": []
}
```

