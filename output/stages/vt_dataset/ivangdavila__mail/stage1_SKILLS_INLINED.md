---
name: Mail
slug: mail
version: 1.2.0
description: Execute email operations with platform-specific optimizations and secure credential handling.
changelog: Added explicit scope, requirements, and data access documentation
metadata: {"clawdbot":{"emoji":"📧","requires":{"bins":["himalaya"]},"os":["darwin","linux"]}}
---

## Requirements

**Binaries:**
- `himalaya` - IMAP/SMTP CLI (`brew install himalaya` or `cargo install himalaya`)
- `osascript` - macOS only, built-in

**Credentials:**
- App Password for Gmail (not regular password), stored in macOS Keychain
- Configure in `~/.config/himalaya/config.toml`

## Data Access

**Read-only paths:**
- `~/Library/Mail/V*/MailData/Envelope Index` - Apple Mail SQLite database (macOS only)
- `~/Library/Mail/V*/MAILBOX/Messages/` - attachment files (macOS only)

## Scope

This skill:
- ✅ Reads email via himalaya CLI or Apple Mail SQLite
- ✅ Sends email via himalaya (draft-review-send workflow)
- ✅ Searches and filters messages
- ❌ NEVER modifies credentials
- ❌ NEVER deletes emails without explicit confirmation
- ❌ NEVER auto-sends without user review

## Quick Reference

| Topic | File |
|-------|------|
| Apple Mail SQLite queries | `apple-mail.md` |
| himalaya CLI patterns | `himalaya.md` |
| Send/reply protocol | `sending.md` |

## Core Rules

### 1. Platform Detection
- **macOS with Apple Mail**: Use SQLite queries (100x faster than AppleScript)
- **Cross-platform**: Use himalaya CLI for full IMAP/SMTP
- **Never mix approaches** in same task - commit to one to avoid state conflicts

### 2. Apple Mail SQLite
- Query path: `~/Library/Mail/V*/MailData/Envelope\ Index`
- **Force sync first**: `osascript -e 'tell app "Mail" to check for new mail'` - SQLite reads stale data otherwise
- Recent mail filter: `WHERE date_received > strftime('%s','now','-7 days')`
- Join `messages→addresses` on `message_id` for sender lookup

### 3. himalaya CLI
- **Always use**: `--output json` flag for programmatic parsing
- List emails: `himalaya envelope list -o json` (NOT `message list`)
- Folder names are case-sensitive
- Run `himalaya folder list` after server-side folder changes

### 4. Send Protocol
- **Draft-review-send workflow**: Compose → show user full content → send after explicit OK
- Reply threading: Include `In-Reply-To` and `References` headers or thread breaks
- Some SMTP servers reject if From header doesn't match authenticated user

### 5. Credential Management
- macOS Keychain: `security add-internet-password -s imap.gmail.com -a user@gmail.com -w 'app-password'`
- Gmail/Google Workspace: Requires App Password with 2FA enabled
- OAuth: himalaya supports XOAUTH2 via token_cmd in config.toml

### 6. Thread Intelligence
- Thread by `In-Reply-To` chain, not subject matching
- "Re:" prefix is unreliable
- Polling intervals: 15-30 min max; use `himalaya envelope watch` for real-time

## [Additional Markdown]

### apple-mail.md

# Apple Mail SQLite Queries

## Database Location

```bash
# Find current version
ls ~/Library/Mail/V*/MailData/Envelope\ Index
# Usually V10 or V11
```

## Schema Essentials

| Table | Key Columns |
|-------|-------------|
| `messages` | subject, sender, date_received, attachment_count, message_id |
| `addresses` | address, comment (display name) |
| `mailboxes` | url (folder path), unread_count |

## Common Queries

### Recent emails (last 7 days)
```sql
SELECT m.subject, a.address, datetime(m.date_received, 'unixepoch')
FROM messages m
JOIN addresses a ON m.sender = a.ROWID
WHERE m.date_received > strftime('%s','now','-7 days')
ORDER BY m.date_received DESC
LIMIT 50;
```

### Unread count by folder
```sql
SELECT url, unread_count FROM mailboxes WHERE unread_count > 0;
```

### Search by sender domain
```sql
SELECT m.subject, a.address
FROM messages m
JOIN addresses a ON m.sender = a.ROWID
WHERE a.address LIKE '%@example.com';
```

## Traps

- **Stale data**: Force sync before query: `osascript -e 'tell app "Mail" to check for new mail'`
- **date_received is Unix timestamp**: Use `datetime(date_received, 'unixepoch')` to convert
- **attachment_count > 0**: Doesn't mean attachments are downloaded
- **Path escaping**: Use `Envelope\ Index` or quote the path

### himalaya.md

# himalaya CLI Patterns

## Installation

```bash
brew install himalaya
# or
cargo install himalaya
```

## Configuration

File: `~/.config/himalaya/config.toml`

```toml
[accounts.default]
default = true
email = "user@gmail.com"
display-name = "Your Name"

backend.type = "imap"
backend.host = "imap.gmail.com"
backend.port = 993
backend.encryption = "tls"
backend.login = "user@gmail.com"
backend.passwd.cmd = "security find-internet-password -s imap.gmail.com -a user@gmail.com -w"

sender.type = "smtp"
sender.host = "smtp.gmail.com"
sender.port = 587
sender.encryption = "starttls"
sender.login = "user@gmail.com"
sender.passwd.cmd = "security find-internet-password -s smtp.gmail.com -a user@gmail.com -w"
```

## Essential Commands

| Command | Purpose |
|---------|---------|
| `himalaya envelope list -o json` | List emails (NOT `message list`) |
| `himalaya message read <id>` | Read email body |
| `himalaya message send` | Send from stdin (RFC 2822) |
| `himalaya folder list` | List all folders |
| `himalaya message move <id> <folder>` | Move to folder (case-sensitive) |

## Traps

- **Always use `-o json`**: Plain text output is hard to parse
- **Folder names case-sensitive**: "INBOX" ≠ "inbox"
- **Cache refresh needed**: After server-side folder changes, run `himalaya folder list`
- **Send reads stdin**: Pipe RFC 2822 formatted message, don't pass as argument
- **OAuth setup**: Use `token_cmd` in config for XOAUTH2 flows

### sending.md

# Email Send Protocol

## Draft-Review-Send Workflow

**NEVER auto-send.** Always follow this flow:

1. **Compose**: Generate full email content
2. **Review**: Show user the complete message (To, Subject, Body)
3. **Confirm**: Wait for explicit "send" or "OK"
4. **Send**: Execute `himalaya message send`

## Reply Threading

Include these headers or thread breaks:

```
In-Reply-To: <original-message-id@domain.com>
References: <original-message-id@domain.com>
```

**Trap**: "Re:" subject prefix is unreliable for threading. Some clients add it, some don't.

## RFC 2822 Format

himalaya expects stdin in this format:

```
From: sender@example.com
To: recipient@example.com
Subject: Your Subject
In-Reply-To: <message-id> (if reply)
Content-Type: text/plain; charset=utf-8

Email body here.
```

## SMTP Rejection Cases

- **From mismatch**: Some servers reject if From header ≠ authenticated user
- **Missing headers**: Always include Date, Message-ID
- **Rate limits**: Gmail: 500/day personal, 2000/day Workspace

## Attachments

```bash
# himalaya attachment flow
himalaya message send < composed_email.eml
# Attachments via MIME multipart - complex, use library if needed
```

## Trap: Silent Failures

- himalaya may exit 0 even if SMTP rejected
- Check server response in verbose mode: `himalaya -v message send`
- Verify sent folder after important sends


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "mail",
  "displayName": "Mail",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771248225592,
    "commit": "https://github.com/openclaw/skills/commit/38e4b6129c2b6db7c44600a62f6c08f50ba232b0"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770666725687,
      "commit": "https://github.com/openclaw/skills/commit/b3b58d59a8167aeae8b0055a9660e0946ad06541"
    }
  ]
}
```

