---
name: apple-mail-search
description: "Apple Mail search on macOS with fast metadata and full body lookup. Use for finding messages in Mail.app by subject/sender/recipient/date, opening messages, and reading full body text. "
homepage: https://clawdhub.com/gumadeiras/apple-mail-search-safe
repository: https://github.com/gumadeiras/fruitmail-cli
metadata: {"clawdbot":{"emoji":"📧","requires":{"bins":["fruitmail"]},"install":[{"id":"node","kind":"node","package":"apple-mail-search-cli","bins":["fruitmail"],"label":"Install fruitmail CLI (npm)"}]}}
---

# Fruitmail (Fast & Safe)

Fast SQLite-based search for Apple Mail.app with full body content support.

## Installation

```bash
npm install -g apple-mail-search-cli
```

## Usage

```bash
# Complex search
fruitmail search --subject "invoice" --days 30 --unread

# Search by sender
fruitmail sender "@amazon.com"

# List unread emails
fruitmail unread

# Read full email body (supports --json)
fruitmail body 94695

# Open in Mail.app
fruitmail open 94695

# Database stats
fruitmail stats
```

## Commands

| Command | Description |
|---------|-------------|
| `search` | Complex search with filters |
| `sender <query>` | Search by sender email |
| `unread` | List unread emails |
| `body <id>` | Read full email body (AppleScript) |
| `open <id>` | Open email in Mail.app |
| `stats` | Database statistics |

## Search Options

```
--subject <text>   Search subject lines
--days <n>         Last N days
--unread           Only unread emails
--limit <n>        Max results (default: 20)
--json             Output as JSON
--copy             Copy DB before query (safest mode)
```

## Examples

```bash
# Find bank statements from last month
fruitmail search --subject "statement" --days 30

# Get unread emails as JSON
fruitmail unread --json | jq '.[] | .subject'

# Find emails from Amazon
fruitmail sender "@amazon.com" --limit 50
```

## Performance

| Method | Time for 130k emails |
|--------|---------------------|
| AppleScript (full iteration) | 8+ minutes |
| SQLite (this tool) | **~50ms** |

## Technical Details

- **Database:** `~/Library/Mail/V{9,10,11}/MailData/Envelope Index`
- **Query method:** SQLite (read-only) + AppleScript (body content)
- **Safety:** Read-only mode prevents modification; optional `--copy` mode available

## Notes

- **macOS only** — queries Apple Mail.app's local database
- **Read-only** — can search/read but cannot compose/send
- **To send emails:** Use the `himalaya` skill (IMAP/SMTP)

## Source

https://github.com/gumadeiras/fruitmail-cli

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gumadeiras",
  "slug": "apple-mail-search-safe",
  "displayName": "Apple Mail Search Safe (fruitmail)",
  "latest": {
    "version": "5.0.4",
    "publishedAt": 1771448906975,
    "commit": "https://github.com/openclaw/skills/commit/45afb8536604df8f9b776c0206b77f77ef7e02f9"
  },
  "history": [
    {
      "version": "5.0.2",
      "publishedAt": 1771448707195,
      "commit": "https://github.com/openclaw/skills/commit/901183822d11f9c6477e67765b7ac9d91c9ae335"
    },
    {
      "version": "5.0.1",
      "publishedAt": 1771448528658,
      "commit": "https://github.com/openclaw/skills/commit/b9b0a2902580c45499b55439672ed312fe9e045c"
    },
    {
      "version": "4.0.0",
      "publishedAt": 1769425452939,
      "commit": "https://github.com/clawdbot/skills/commit/7e63505e925b67edf19e39c78fccbc9f8c11bb0a"
    },
    {
      "version": "2026.1.7",
      "publishedAt": 1768516491763,
      "commit": "https://github.com/clawdbot/skills/commit/f471fc8e947f0da9e1343ffa60e702fa302b1358"
    },
    {
      "version": "2026.1.6",
      "publishedAt": 1768516131776,
      "commit": "https://github.com/clawdbot/skills/commit/01dcd08d134ad50e8e7961e854ce24e66e3e5291"
    },
    {
      "version": "2026.1.5",
      "publishedAt": 1768508802009,
      "commit": "https://github.com/clawdbot/skills/commit/3a440c72c154cdd5ded89711200cb7d04a6b81da"
    }
  ]
}
```

