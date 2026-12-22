---
name: fastmail
description: Manages Fastmail email and calendar via JMAP and CalDAV APIs. Use for emails (read, send, reply, search, organize, bulk operations, threads) or calendar (events, reminders, RSVP invitations). Timezone auto-detected from system.
compatibility: opencode
metadata:
  author: witooh
  version: "2.1"
  api: JMAP, CalDAV
---

## Quick Start

Invoke tools via CLI:

```bash
# Install dependencies first
cd .opencode/skills/fastmail && bun install

# Email: List mailboxes
bunx fastmail list_mailboxes

# Email: Send
bunx fastmail send_email \
  '{"to": [{"email": "user@example.com"}], "subject": "Hi", "text_body": "Message"}'

# Calendar: List events
bunx fastmail list_events \
  '{"start_date": "2024-01-01", "end_date": "2024-01-31"}'

# Calendar: Create event with reminder
bunx fastmail create_event_with_reminder \
  '{"title": "Meeting", "start": "2024-01-15T10:00:00", "end": "2024-01-15T11:00:00", "reminder_minutes": [15, 60]}'

# List all available tools
bunx fastmail --list
```

## When to Use This Skill

- 📧 Check inbox or search emails
- 📧 Send, reply, or move emails
- 🏷️ Apply labels or organize mailbox
- 📅 View calendar or events
- 📅 Create, update, or delete events
- 🔔 Set event reminders or alarms

## Email Tools (10 total)

| Tool | Purpose |
|------|---------|
| `list_mailboxes` | List all folders |
| `list_emails` | List emails in mailbox |
| `get_email` | Get full email content |
| `get_thread` | Get all emails in a conversation thread |
| `search_emails` | Search by text query |
| `send_email` | Send new email |
| `reply_email` | Reply to email |
| `move_email` | Move to folder |
| `set_labels` | Apply labels ($seen, $flagged) |
| `delete_email` | Delete (move to trash) |

## Bulk Email Tools (3 total)

| Tool | Purpose |
|------|---------|
| `bulk_move_emails` | Move multiple emails at once |
| `bulk_set_labels` | Apply labels to multiple emails |
| `bulk_delete_emails` | Delete multiple emails at once |

## Calendar Tools (10 total)

| Tool | Purpose |
|------|---------|
| `list_calendars` | List all calendars |
| `list_events` | List events by date range |
| `get_event` | Get event details |
| `create_event` | Create new event |
| `update_event` | Update existing event |
| `delete_event` | Delete event |
| `search_events` | Search by title/description |
| `create_recurring_event` | Create repeating event |
| `list_invitations` | List calendar invitations |
| `respond_to_invitation` | Accept/decline/maybe invitations |

## Reminder Tools (4 total)

| Tool | Purpose |
|------|---------|
| `add_event_reminder` | Add reminder to event |
| `remove_event_reminder` | Remove reminder(s) |
| `list_event_reminders` | List reminders for event |
| `create_event_with_reminder` | Create event + reminder in one call |

## Common Examples

```bash
# Check inbox (limit 10)
bunx fastmail list_emails '{"limit": 10}'

# Search for emails
bunx fastmail search_emails '{"query": "invoice"}'

# Get specific email content
bunx fastmail get_email '{"email_id": "xxx"}'

# Get email thread/conversation
bunx fastmail get_thread '{"email_id": "xxx"}'

# Bulk operations
bunx fastmail bulk_move_emails '{"email_ids": ["id1", "id2"], "target_mailbox_id": "archive"}'
bunx fastmail bulk_delete_emails '{"email_ids": ["id1", "id2", "id3"]}'

# Create recurring event (daily for 10 days)
bunx fastmail create_recurring_event \
  '{"title": "Standup", "start": "2024-01-01T09:00:00", "end": "2024-01-01T09:30:00", "recurrence": "daily", "recurrence_count": 10}'

# Calendar invitations
bunx fastmail list_invitations
bunx fastmail respond_to_invitation '{"event_id": "xxx", "response": "accept"}'
```

## Decision Tree

**Need to manage email?**
- List/search → `list_emails` or `search_emails`
- Read content → `get_email`
- View conversation → `get_thread`
- Send/reply → `send_email` or `reply_email`
- Organize → `move_email`, `set_labels`, `delete_email`
- Bulk actions → `bulk_move_emails`, `bulk_set_labels`, `bulk_delete_emails`

**Need to manage calendar?**
- View → `list_calendars` or `list_events`
- Create → `create_event` or `create_recurring_event`
- Modify → `update_event`
- Delete → `delete_event`
- Invitations → `list_invitations`, `respond_to_invitation`

**Need reminders?**
- Add to existing event → `add_event_reminder`
- Create event + reminder → `create_event_with_reminder` (faster)
- Manage → `list_event_reminders`, `remove_event_reminder`

## Output Format

All tools return JSON:

```json
{
  "success": true,
  "data": { /* tool-specific response */ },
  "timestamp": "2024-01-15T10:00:00+07:00"
}
```

## Environment Variables

| Variable | Purpose | Required |
|----------|---------|----------|
| `FASTMAIL_API_TOKEN` | Email via JMAP | Yes (for email) |
| `FASTMAIL_USERNAME` | Calendar via CalDAV | Yes (for calendar) |
| `FASTMAIL_PASSWORD` | Calendar app password | Yes (for calendar) |
| `FASTMAIL_TIMEZONE` | Calendar timezone (IANA format) | No (auto-detected) |

**Setup:**
```bash
export FASTMAIL_API_TOKEN="your-api-token"
export FASTMAIL_USERNAME="your-email@fastmail.com"
export FASTMAIL_PASSWORD="your-app-password"
# Optional: Override timezone (defaults to system local timezone)
export FASTMAIL_TIMEZONE="America/New_York"  # or "Asia/Bangkok", "Europe/London", etc.
```

## Timezone Support

⏰ **Configurable calendar timezone**
- **Default:** Auto-detects your system's local timezone
- **Override:** Set `FASTMAIL_TIMEZONE` environment variable
- Uses IANA timezone identifiers (e.g., `America/New_York`, `Asia/Bangkok`, `Europe/London`)
- Input times assumed in configured timezone
- Output times shown in configured timezone
- Stored internally as UTC
- Handles Daylight Saving Time (DST) automatically

## See Also

- **Detailed reference:** `.opencode/skills/fastmail/references/TOOLS.md`
- **Full guide:** `.opencode/skills/fastmail/README.md`
- **Setup help:** Fastmail Settings → Privacy & Security → Integrations

## [Additional Markdown]

### README.md

# Fastmail Email & Calendar Management Skill

OpenCode skill for managing Fastmail email and calendar via JMAP and CalDAV APIs.

## Features

🔹 **9 Email Management Tools:**

| Tool | Description |
|------|-------------|
| `list_mailboxes` | List all folders/mailboxes |
| `list_emails` | List emails in inbox or specific folder |
| `get_email` | Get full email content |
| `search_emails` | Search emails by text query |
| `send_email` | Send new email |
| `reply_email` | Reply to email (with reply-all option) |
| `move_email` | Move email to different folder |
| `set_labels` | Set labels/keywords ($seen, $flagged, etc.) |
| `delete_email` | Delete email (move to trash) |

🔹 **8 Calendar Management Tools:**

| Tool | Description |
|------|-------------|
| `list_calendars` | List all calendars |
| `list_events` | List events in date range |
| `get_event` | Get event details |
| `create_event` | Create new event |
| `update_event` | Update existing event |
| `delete_event` | Delete event |
| `search_events` | Search events by title/description |
| `create_recurring_event` | Create recurring event |

🔹 **4 Reminder/Alarm Tools:**

| Tool | Description |
|------|-------------|
| `add_event_reminder` | Add reminder to existing event |
| `remove_event_reminder` | Remove reminder(s) from event |
| `list_event_reminders` | List reminders for event |
| `create_event_with_reminder` | Create event with reminder(s) |

**Total: 21 MCP Tools**

## Setup

### 1. Generate Fastmail API Token (For Email)

1. Log in to [Fastmail](https://www.fastmail.com)
2. Go to **Settings** → **Privacy & Security** → **Integrations**
3. Click **New API token**
4. Name it: `OpenCode Nisha` (or any name you prefer)
5. Click **Generate**
6. **Copy the token** - you won't see it again!

### 2. Generate App Password (For Calendar)

1. Go to **Settings** → **Privacy & Security** → **Integrations**
2. Click **New app password**
3. Name it: `Calendar Sync`
4. **Copy the password** - this is different from your main password!

### 3. Set Environment Variables

Add to your shell profile (`~/.zshrc`, `~/.bashrc`, etc.):

```bash
# For Email (JMAP)
export FASTMAIL_API_TOKEN="your-api-token-here"

# For Calendar (CalDAV)
export FASTMAIL_USERNAME="your-email@fastmail.com"
export FASTMAIL_PASSWORD="your-app-password-here"
```

Or create a `.env` file:

```bash
echo "FASTMAIL_API_TOKEN=your-api-token-here" >> .env
echo "FASTMAIL_USERNAME=your-email@fastmail.com" >> .env
echo "FASTMAIL_PASSWORD=your-app-password-here" >> .env
```

Then reload:
```bash
source ~/.zshrc  # or source ~/.bashrc
```

### 4. Verify Installation

```bash
cd .opencode/skills/fastmail
bun install
bunx fastmail --help
```

## Usage Examples

### Email Commands

**Check your inbox:**
```
User: "Show me my latest emails"
User: "What's in my inbox?"
```

**Search emails:**
```
User: "Search for emails from john@example.com"
User: "Find emails about 'project alpha'"
```

**Send email:**
```
User: "Send email to sarah@example.com with subject 'Meeting Tomorrow' and body 'Let's meet at 2pm'"
```

**Reply to email:**
```
User: "Reply to the email from John saying 'Thanks, sounds good!'"
```

### Calendar Commands (Thai)

**ดูปฏิทิน:**
```
User: "แสดงปฏิทินทั้งหมด"
User: "มีกี่ปฏิทิน"
```

**ดูกิจกรรม:**
```
User: "ดูกิจกรรมวันนี้"
User: "มีนัดอะไรสัปดาห์นี้"
User: "แสดงกิจกรรมเดือนนี้"
```

**สร้างกิจกรรม:**
```
User: "สร้างนัดหมายชื่อ 'ประชุมทีม' วันพรุ่งนี้ 10:00-11:00"
User: "เพิ่มกิจกรรม 'พบลูกค้า' วันที่ 15 กุมภาพันธ์ 14:00-15:30"
```

**ค้นหากิจกรรม:**
```
User: "ค้นหากิจกรรมที่มีคำว่า 'ประชุม'"
User: "หานัดที่เกี่ยวกับโครงการ A"
```

**ลบกิจกรรม:**
```
User: "ลบกิจกรรม [event-id]"
```

### Reminder Commands (Thai)

**เพิ่ม reminder:**
```
User: "เพิ่ม reminder ก่อน event [id] 15 นาที"
User: "ตั้ง reminder ก่อน 1 ชั่วโมง"
```

**ดู reminders:**
```
User: "แสดง reminders ของ event [id]"
```

**ลบ reminder:**
```
User: "ลบ reminder ออกจาก event [id]"
```

**สร้าง event พร้อม reminder:**
```
User: "สร้างนัด 'ประชุมทีม' พรุ่งนี้ 10:00-11:00 เตือนก่อน 15 นาทีและ 1 ชั่วโมง"
```

## Timezone Information

**Calendar times use your local timezone by default**

You can configure the timezone with the `FASTMAIL_TIMEZONE` environment variable:

```bash
# Use local system timezone (default - no configuration needed)
# Or explicitly set a timezone:
export FASTMAIL_TIMEZONE="America/New_York"  # or "Asia/Bangkok", "Europe/London", etc.
```

- **Default:** Auto-detects your system's local timezone
- **Input:** Accept times in configured timezone format
- **Storage:** Stored as UTC internally
- **Display:** Converted to configured timezone for display
- **DST:** Handles Daylight Saving Time automatically

Example (with Asia/Bangkok timezone):
- You say: "สร้างนัด 10:00" (assumed local timezone)
- Stored as: 03:00 UTC
- Displayed as: 10:00+07:00

## Technical Details

### Architecture

```
.opencode/skills/fastmail/
├── SKILL.md                    # Skill metadata
├── README.md                   # Documentation
├── package.json                # Dependencies
├── tsconfig.json               # TypeScript config
├── scripts/                    # Executable code
│   ├── cli.ts                 # CLI entry point (21 tools)
│   ├── jmap-client.ts         # JMAP API client (email)
│   ├── caldav-client.ts       # CalDAV client (calendar)
│   └── tools/
│       ├── email.ts           # Email operations
│       └── calendar.ts        # Calendar operations
└── references/
    └── TOOLS.md               # Detailed tool reference
```

### APIs Used

**Email - JMAP:**
- Modern JSON-based protocol
- Fast batch operations
- Efficient syncing

**Calendar - CalDAV:**
- Industry standard protocol
- iCalendar (ICS) format
- Full recurring event support

### Dependencies

```json
{
  "@modelcontextprotocol/sdk": "^1.0.0",
  "tsdav": "^2.1.2",      // CalDAV client
  "uuid": "^9.0.0"         // Event ID generation
}
```

### Requirements

- [Bun](https://bun.sh/) - JavaScript runtime (install with `curl -fsSL https://bun.sh/install | bash`)

## Troubleshooting

### Email Issues

**Error: "FASTMAIL_API_TOKEN environment variable is required"**

**Solution:** Set the environment variable (see Setup above)

Verify it's set:
```bash
echo $FASTMAIL_API_TOKEN
```

**Error: "Failed to get session: 401 Unauthorized"**

**Cause:** Invalid or expired API token

**Solution:** Generate new token from Fastmail Settings

### Calendar Issues

**Error: "Calendar support disabled"**

**Cause:** FASTMAIL_USERNAME or FASTMAIL_PASSWORD not set

**Solution:** Set both environment variables

**Error: "401 Unauthorized" when using calendar**

**Cause:** Invalid app password

**Solution:** 
1. Check you're using app password (not main password)
2. Generate new app password from Fastmail Settings
3. Verify FASTMAIL_USERNAME includes full email

**Error: "Calendar not found"**

**Solution:** Use `list_calendars` to see available calendars

### TypeScript Build Errors

**Solution:** Rebuild the project:
```bash
cd .opencode/skills/fastmail
bun run build
```

## Development

### Run in Dev Mode

```bash
cd .opencode/skills/fastmail
bunx fastmail --help
```

### Build

```bash
bun run build
```

### Project Structure

- **`scripts/cli.ts`** - CLI entry point with 21 tool definitions
- **`scripts/jmap-client.ts`** - JMAP API client for email
- **`scripts/caldav-client.ts`** - CalDAV client for calendar
- **`scripts/tools/email.ts`** - Email operations (9 methods)
- **`scripts/tools/calendar.ts`** - Calendar operations (8 methods)

## Limitations

- **Fastmail only:** Uses Fastmail-specific APIs
- **No attachments:** File upload/download not yet implemented
- **No contacts:** Contact management not yet implemented
- **CalDAV only:** JMAP Calendar not yet available from Fastmail

## Security

- ✅ API token via environment variable (never hardcoded)
- ✅ App password for calendar (separate from main password)
- ✅ HTTPS for all API calls
- ✅ No sensitive data in logs
- ⚠️ Tokens have full account access - keep them secret!

**Best practices:**
- Use `.env` file (add to `.gitignore`)
- Rotate tokens if compromised
- Use unique token per application
- Use app passwords (not main password) for calendar

## Resources

- [Fastmail API Documentation](https://www.fastmail.com/dev/)
- [JMAP Specification](https://jmap.io/spec.html)
- [CalDAV RFC](https://datatracker.ietf.org/doc/html/rfc4791)
- [iCalendar Format](https://icalendar.org/)

## Support

For issues or questions:
1. Check `.sisyphus/notepads/fastmail-agent-skill/` for detailed docs
2. Review `issues.md` for common problems
3. Check Fastmail API status: https://fastmailstatus.com/

## License

Part of OpenCode project - follows project licensing.

---

Built with ❤️ using JMAP, CalDAV, and TypeScript

### references/TOOLS.md

# Fastmail Tools Reference

Complete documentation for all 27 Fastmail tools organized by category. Each tool includes detailed parameter documentation, type definitions, and usage examples.

---

## Table of Contents

1. [Email Tools (10)](#email-tools-10)
2. [Bulk Email Tools (3)](#bulk-email-tools-3)
3. [Calendar Tools (10)](#calendar-tools-10)
4. [Reminder Tools (4)](#reminder-tools-4)

---

## Email Tools (10)

### 1. fastmail_list_mailboxes

**Description:** Display list of all mailboxes/folders

**Parameters:** None (no parameters required)

**Returns:**
- Array of mailbox objects with `id`, `name`, `role`, `totalEmails`, `unreadEmails`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_mailboxes
```

**Example Response:**
```json
{
  "mailboxes": [
    {
      "id": "u123",
      "name": "Inbox",
      "role": "inbox",
      "totalEmails": 45,
      "unreadEmails": 3
    },
    {
      "id": "u124",
      "name": "Sent",
      "role": "sent",
      "totalEmails": 128,
      "unreadEmails": 0
    }
  ]
}
```

---

### 2. fastmail_list_emails

**Description:** Display list of emails in a mailbox (default: Inbox)

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `mailbox_id` | string | No | Inbox ID | ID of the mailbox to list |
| `limit` | number | No | 20 | Number of emails to display |

**Returns:**
- Array of email objects with `id`, `from`, `subject`, `date`, `preview`, `isRead`

**Example Usage:**
```bash
# List 10 emails from Inbox
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_emails '{"limit": 10}'

# List emails from specific mailbox
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_emails '{"mailbox_id": "u456", "limit": 15}'
```

**Example Response:**
```json
{
  "emails": [
    {
      "id": "msg001",
      "from": {"name": "John Doe", "email": "john@example.com"},
      "subject": "Project Update",
      "date": "2024-01-15T14:30:00+07:00",
      "preview": "Here's the latest update on the project...",
      "isRead": false
    }
  ],
  "total": 45
}
```

---

### 3. fastmail_get_email

**Description:** Read full content of a specific email

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_id` | string | Yes | ID of the email to retrieve |

**Returns:**
- Email object with full content: `id`, `from`, `to`, `cc`, `subject`, `body`, `html`, `attachments`, `date`, `isRead`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_get_email '{"email_id": "msg001"}'
```

**Example Response:**
```json
{
  "id": "msg001",
  "from": {"name": "John Doe", "email": "john@example.com"},
  "to": [{"name": "You", "email": "your@fastmail.com"}],
  "cc": [],
  "subject": "Project Update",
  "body": "Full email text content here...",
  "html": "<html>HTML version of email</html>",
  "attachments": [
    {
      "id": "att001",
      "filename": "report.pdf",
      "size": 2048000,
      "type": "application/pdf"
    }
  ],
  "date": "2024-01-15T14:30:00+07:00",
  "isRead": false
}
```

---

### 4. fastmail_search_emails

**Description:** Search for emails by text query

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `query` | string | Yes | - | Search terms (searches in subject, body, and sender) |
| `limit` | number | No | 20 | Number of results to return |

**Returns:**
- Array of email objects matching the query

**Example Usage:**
```bash
# Search for "invoice"
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_search_emails '{"query": "invoice"}'

# Search with limit
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_search_emails '{"query": "john@example.com", "limit": 50}'
```

**Example Response:**
```json
{
  "emails": [
    {
      "id": "msg002",
      "from": {"name": "Finance", "email": "finance@example.com"},
      "subject": "Invoice #12345",
      "date": "2024-01-10T10:00:00+07:00",
      "preview": "Your invoice is ready...",
      "isRead": true
    }
  ],
  "total": 3
}
```

---

### 5. fastmail_send_email

**Description:** Send a new email

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `to` | array | Yes | Array of recipient objects: `[{name?: string, email: string}]` |
| `cc` | array | No | Array of CC recipient objects: `[{name?: string, email: string}]` |
| `bcc` | array | No | Array of BCC recipient objects: `[{name?: string, email: string}]` |
| `subject` | string | Yes | Email subject line |
| `body` | string | Yes | Email body text content |
| `html` | string | No | Email body as HTML (optional, for rich formatting) |

**Returns:**
- Success object with `success: true`, `emailId`, `timestamp`

**Example Usage:**
```bash
# Send simple email
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_send_email '{
  "to": [{"email": "user@example.com"}],
  "subject": "Hello",
  "body": "Message content here"
}'

# Send with CC and multiple recipients
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_send_email '{
  "to": [
    {"name": "John", "email": "john@example.com"},
    {"email": "jane@example.com"}
  ],
  "cc": [{"email": "manager@example.com"}],
  "subject": "Project Status",
  "body": "Here is the latest status..."
}'
```

**Example Response:**
```json
{
  "success": true,
  "emailId": "msg_new_001",
  "timestamp": "2024-01-15T15:45:30+07:00"
}
```

---

### 6. fastmail_reply_email

**Description:** Reply to an existing email (supports Reply or Reply All)

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `email_id` | string | Yes | - | ID of the email to reply to |
| `body` | string | Yes | - | Reply message content |
| `reply_all` | boolean | No | false | If true, reply to all recipients; if false, reply only to sender |

**Returns:**
- Success object with `success: true`, `emailId`, `timestamp`

**Example Usage:**
```bash
# Reply to sender only
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_reply_email '{
  "email_id": "msg001",
  "body": "Thanks for the update!"
}'

# Reply to all recipients
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_reply_email '{
  "email_id": "msg001",
  "body": "I agree with this proposal",
  "reply_all": true
}'
```

**Example Response:**
```json
{
  "success": true,
  "emailId": "msg_reply_001",
  "timestamp": "2024-01-15T16:00:00+07:00"
}
```

---

### 7. fastmail_move_email

**Description:** Move email to a different mailbox/folder

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_id` | string | Yes | ID of the email to move |
| `target_mailbox_id` | string | Yes | ID of the destination mailbox (get from `fastmail_list_mailboxes`) |

**Returns:**
- Success object with `success: true`, `movedCount: 1`

**Example Usage:**
```bash
# Move email to Archive (mailbox_id: u789)
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_move_email '{
  "email_id": "msg001",
  "target_mailbox_id": "u789"
}'
```

**Example Response:**
```json
{
  "success": true,
  "movedCount": 1
}
```

---

### 8. fastmail_set_labels

**Description:** Set labels/keywords on an email (e.g., mark as read, flag, custom labels)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_id` | string | Yes | ID of the email |
| `labels` | object | Yes | Label object: `{label_name: true/false}` - set to `true` to add, `false` to remove |

**Common Labels:**
- `$seen` - Mark as read (true) or unread (false)
- `$flagged` - Mark as important/starred
- Custom labels can be added as strings

**Returns:**
- Success object with `success: true`, `labelsSet: {...}`

**Example Usage:**
```bash
# Mark email as read
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_set_labels '{
  "email_id": "msg001",
  "labels": {"$seen": true}
}'

# Flag email as important
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_set_labels '{
  "email_id": "msg001",
  "labels": {"$flagged": true}
}'

# Add custom label
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_set_labels '{
  "email_id": "msg001",
  "labels": {"Project-A": true, "$seen": true}
}'
```

**Example Response:**
```json
{
  "success": true,
  "labelsSet": {
    "$seen": true,
    "$flagged": true
  }
}
```

---

### 9. fastmail_delete_email

**Description:** Delete email (moves to Trash/Deleted Items)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_id` | string | Yes | ID of the email to delete |

**Returns:**
- Success object with `success: true`, `deletedCount: 1`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_delete_email '{"email_id": "msg001"}'
```

**Example Response:**
```json
{
  "success": true,
  "deletedCount": 1
}
```

---

### 10. fastmail_get_thread

**Description:** Get all emails in a conversation thread

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_id` | string | Yes | ID of any email in the thread |

**Returns:**
- Thread object with `id`, `emails[]`, `subject`, `participants[]`, `latestDate`, `emailCount`

**Example Usage:**
```bash
bunx fastmail get_thread '{"email_id": "msg001"}'
```

**Example Response:**
```json
{
  "id": "thread001",
  "subject": "Project Discussion",
  "emails": [...],
  "participants": [
    {"name": "John", "email": "john@example.com"},
    {"name": "Jane", "email": "jane@example.com"}
  ],
  "latestDate": "2024-01-15T14:30:00+07:00",
  "emailCount": 5
}
```

---

## Bulk Email Tools (3)

### 11. fastmail_bulk_move_emails

**Description:** Move multiple emails to a folder at once

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_ids` | string[] | Yes | Array of email IDs to move |
| `target_mailbox_id` | string | Yes | Destination folder ID |
| `source_mailbox_id` | string | No | Source folder ID (optional) |

**Returns:**
- Object with `succeeded[]` and `failed[]` arrays

**Example Usage:**
```bash
bunx fastmail bulk_move_emails '{
  "email_ids": ["msg001", "msg002", "msg003"],
  "target_mailbox_id": "archive-folder-id"
}'
```

**Example Response:**
```json
{
  "succeeded": ["msg001", "msg002", "msg003"],
  "failed": []
}
```

---

### 12. fastmail_bulk_set_labels

**Description:** Apply labels to multiple emails at once

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_ids` | string[] | Yes | Array of email IDs |
| `keywords` | object | Yes | Labels to apply: `{label: true/false}` |

**Example Usage:**
```bash
bunx fastmail bulk_set_labels '{
  "email_ids": ["msg001", "msg002"],
  "keywords": {"$seen": true, "$flagged": true}
}'
```

**Example Response:**
```json
{
  "succeeded": ["msg001", "msg002"],
  "failed": []
}
```

---

### 13. fastmail_bulk_delete_emails

**Description:** Delete multiple emails at once (move to trash)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email_ids` | string[] | Yes | Array of email IDs to delete |

**Example Usage:**
```bash
bunx fastmail bulk_delete_emails '{"email_ids": ["msg001", "msg002", "msg003"]}'
```

**Example Response:**
```json
{
  "succeeded": ["msg001", "msg002", "msg003"],
  "failed": []
}
```

---

## Calendar Tools (10)

### 14. fastmail_list_calendars

**Description:** Display list of all available calendars

**Parameters:** None (no parameters required)

**Returns:**
- Array of calendar objects with `id`, `name`, `color`, `isReadOnly`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_calendars
```

**Example Response:**
```json
{
  "calendars": [
    {
      "id": "cal001",
      "name": "Personal",
      "color": "#FF6B6B",
      "isReadOnly": false
    },
    {
      "id": "cal002",
      "name": "Work",
      "color": "#4ECDC4",
      "isReadOnly": false
    }
  ]
}
```

---

### 15. fastmail_list_events

**Description:** Display events in a date range (times shown in configured timezone)

| Parameter | Type | Required | Format | Description |
|-----------|------|----------|--------|-------------|
| `calendar_id` | string | No | - | ID of specific calendar (lists all if omitted) |
| `start_date` | string | Yes | YYYY-MM-DD or ISO 8601 | Start date for range |
| `end_date` | string | Yes | YYYY-MM-DD or ISO 8601 | End date for range |

**Returns:**
- Array of event objects with `id`, `title`, `start`, `end`, `description`, `location`, `isAllDay`

**Example Usage:**
```bash
# List events for January 2024
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_events '{
  "start_date": "2024-01-01",
  "end_date": "2024-01-31"
}'

# List events from specific calendar
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_events '{
  "calendar_id": "cal002",
  "start_date": "2024-01-01",
  "end_date": "2024-01-31"
}'

# Using ISO 8601 format
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_events '{
  "start_date": "2024-01-15T00:00:00+07:00",
  "end_date": "2024-01-20T23:59:59+07:00"
}'
```

**Example Response:**
```json
{
  "events": [
    {
      "id": "evt001",
      "title": "Team Meeting",
      "start": "2024-01-15T10:00:00+07:00",
      "end": "2024-01-15T11:00:00+07:00",
      "description": "Weekly sync",
      "location": "Conference Room A",
      "isAllDay": false
    },
    {
      "id": "evt002",
      "title": "Project Deadline",
      "start": "2024-01-20T00:00:00+07:00",
      "end": "2024-01-21T00:00:00+07:00",
      "description": "",
      "location": "",
      "isAllDay": true
    }
  ],
  "total": 8
}
```

---

### 16. fastmail_get_event

**Description:** Get detailed information about a specific event (time shown in configured timezone)

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `event_id` | string | Yes | ID of the event to retrieve |

**Returns:**
- Event object with full details: `id`, `title`, `start`, `end`, `description`, `location`, `isAllDay`, `calendar_id`, `reminders`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_get_event '{"event_id": "evt001"}'
```

**Example Response:**
```json
{
  "id": "evt001",
  "title": "Team Meeting",
  "start": "2024-01-15T10:00:00+07:00",
  "end": "2024-01-15T11:00:00+07:00",
  "description": "Weekly sync - discuss project progress",
  "location": "Conference Room A",
  "isAllDay": false,
  "calendar_id": "cal002",
  "reminders": [
    {
      "id": "rem001",
      "minutesBefore": 15,
      "action": "display"
    }
  ]
}
```

---

### 17. fastmail_create_event

**Description:** Create a new calendar event (input time in configured timezone)

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `calendar_id` | string | No | Personal | ID of calendar to create in |
| `title` | string | Yes | - | Event title |
| `start` | string | Yes | - | Start time (ISO 8601) |
| `end` | string | Yes | - | End time (ISO 8601) |
| `description` | string | No | "" | Event description |
| `location` | string | No | "" | Event location |
| `all_day` | boolean | No | false | If true, event is all-day event |

**Returns:**
- Success object with `success: true`, `eventId`, `timestamp`

**Example Usage:**
```bash
# Create simple event
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_event '{
  "title": "Doctor Appointment",
  "start": "2024-01-20T14:00:00+07:00",
  "end": "2024-01-20T15:00:00+07:00"
}'

# Create event with location and description
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_event '{
  "calendar_id": "cal001",
  "title": "Project Review",
  "start": "2024-01-25T10:00:00+07:00",
  "end": "2024-01-25T12:00:00+07:00",
  "description": "Quarterly project review with stakeholders",
  "location": "Building B, Floor 3"
}'

# Create all-day event
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_event '{
  "title": "Company Holiday",
  "start": "2024-02-14",
  "end": "2024-02-15",
  "all_day": true
}'
```

**Example Response:**
```json
{
  "success": true,
  "eventId": "evt_new_001",
  "timestamp": "2024-01-15T16:30:00+07:00"
}
```

---

### 18. fastmail_update_event

**Description:** Update an existing calendar event

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `event_id` | string | Yes | ID of the event to update |
| `title` | string | No | New event title |
| `start` | string | No | New start time (ISO 8601) |
| `end` | string | No | New end time (ISO 8601) |
| `description` | string | No | New description |
| `location` | string | No | New location |

**Returns:**
- Success object with `success: true`, `eventId`, `timestamp`

**Example Usage:**
```bash
# Update event time
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_update_event '{
  "event_id": "evt001",
  "start": "2024-01-15T11:00:00+07:00",
  "end": "2024-01-15T12:00:00+07:00"
}'

# Update multiple fields
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_update_event '{
  "event_id": "evt001",
  "title": "Team Standup",
  "location": "Zoom: https://zoom.us/j/..."
}'
```

**Example Response:**
```json
{
  "success": true,
  "eventId": "evt001",
  "timestamp": "2024-01-15T16:35:00+07:00"
}
```

---

### 19. fastmail_delete_event

**Description:** Delete a calendar event

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `event_id` | string | Yes | ID of the event to delete |

**Returns:**
- Success object with `success: true`, `deletedCount: 1`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_delete_event '{"event_id": "evt001"}'
```

**Example Response:**
```json
{
  "success": true,
  "deletedCount": 1
}
```

---

### 20. fastmail_search_events

**Description:** Search for events by title or description

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `query` | string | Yes | - | Search terms |
| `start_date` | string | No | - | Start date for search range (YYYY-MM-DD or ISO 8601) |
| `end_date` | string | No | - | End date for search range (YYYY-MM-DD or ISO 8601) |

**Returns:**
- Array of matching event objects

**Example Usage:**
```bash
# Search all events
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_search_events '{"query": "meeting"}'

# Search within date range
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_search_events '{
  "query": "project",
  "start_date": "2024-01-01",
  "end_date": "2024-01-31"
}'
```

**Example Response:**
```json
{
  "events": [
    {
      "id": "evt003",
      "title": "Project Kickoff",
      "start": "2024-01-18T09:00:00+07:00",
      "end": "2024-01-18T10:30:00+07:00",
      "description": "Begin new project Alpha",
      "location": "",
      "isAllDay": false
    }
  ],
  "total": 3
}
```

---

### 21. fastmail_create_recurring_event

**Description:** Create a calendar event with recurrence (daily/weekly/monthly/yearly)

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `calendar_id` | string | No | Personal | ID of calendar to create in |
| `title` | string | Yes | - | Event title |
| `start` | string | Yes | - | Start time (ISO 8601) |
| `end` | string | Yes | - | End time (ISO 8601) |
| `description` | string | No | "" | Event description |
| `location` | string | No | "" | Event location |
| `recurrence` | string | Yes | - | Frequency: `daily`, `weekly`, `monthly`, or `yearly` |
| `recurrence_count` | number | No | - | Number of times to repeat (if not using `recurrence_until`) |
| `recurrence_until` | string | No | - | End date for recurrence (YYYY-MM-DD) |

**Returns:**
- Success object with `success: true`, `eventId`, `timestamp`

**Example Usage:**
```bash
# Create daily recurring event (5 times)
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_recurring_event '{
  "title": "Daily Standup",
  "start": "2024-01-15T09:00:00+07:00",
  "end": "2024-01-15T09:30:00+07:00",
  "recurrence": "daily",
  "recurrence_count": 5
}'

# Create weekly recurring event (until date)
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_recurring_event '{
  "title": "Team Meeting",
  "start": "2024-01-15T10:00:00+07:00",
  "end": "2024-01-15T11:00:00+07:00",
  "location": "Conference Room A",
  "recurrence": "weekly",
  "recurrence_until": "2024-03-31"
}'

# Create monthly recurring event
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_recurring_event '{
  "title": "Budget Review",
  "start": "2024-01-01T14:00:00+07:00",
  "end": "2024-01-01T15:00:00+07:00",
  "description": "Monthly budget and expense review",
  "recurrence": "monthly",
  "recurrence_count": 12
}'
```

**Example Response:**
```json
{
  "success": true,
  "eventId": "evt_recurring_001",
  "timestamp": "2024-01-15T16:40:00+07:00"
}
```

---

### 22. fastmail_list_invitations

**Description:** List all calendar invitations (events where you're an attendee)

**Parameters:** None

**Returns:**
- Array of invitation objects with `eventId`, `calendarId`, `title`, `organizer`, `start`, `end`, `myStatus`

**Example Usage:**
```bash
bunx fastmail list_invitations
```

**Example Response:**
```json
{
  "invitations": [
    {
      "eventId": "evt001",
      "calendarId": "cal001",
      "title": "Team Meeting",
      "organizer": {"name": "John", "email": "john@example.com"},
      "start": "2024-01-20T10:00:00+07:00",
      "end": "2024-01-20T11:00:00+07:00",
      "myStatus": "needs-action"
    }
  ]
}
```

---

### 23. fastmail_respond_to_invitation

**Description:** Accept, decline, or tentatively accept a calendar invitation

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `event_id` | string | Yes | ID of the invitation event |
| `response` | string | Yes | One of: `accept`, `decline`, `tentative` |

**Example Usage:**
```bash
bunx fastmail respond_to_invitation '{
  "event_id": "evt001",
  "response": "accept"
}'
```

**Example Response:**
```json
{
  "success": true,
  "result": {
    "message": "Invitation accepted"
  }
}
```

---

## Reminder Tools (4)

### 24. fastmail_add_event_reminder

**Description:** Add a reminder/alarm to an existing event

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `event_id` | string | Yes | - | ID of the event |
| `minutes_before` | number | No | - | Remind X minutes before event |
| `hours_before` | number | No | - | Remind X hours before event |
| `days_before` | number | No | - | Remind X days before event |
| `action` | string | No | `display` | Type of reminder: `display`, `audio`, or `email` |
| `description` | string | No | - | Custom reminder message/description |

**Note:** Use one of `minutes_before`, `hours_before`, or `days_before` (not multiple)

**Returns:**
- Success object with `success: true`, `reminderId`, `timestamp`

**Example Usage:**
```bash
# Add 15-minute reminder
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_add_event_reminder '{
  "event_id": "evt001",
  "minutes_before": 15
}'

# Add 1-hour reminder with audio
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_add_event_reminder '{
  "event_id": "evt001",
  "hours_before": 1,
  "action": "audio"
}'

# Add 1-day reminder with email notification
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_add_event_reminder '{
  "event_id": "evt002",
  "days_before": 1,
  "action": "email",
  "description": "Project deadline approaching"
}'
```

**Example Response:**
```json
{
  "success": true,
  "reminderId": "rem_new_001",
  "timestamp": "2024-01-15T16:45:00+07:00"
}
```

---

### 25. fastmail_remove_event_reminder

**Description:** Remove reminder(s) from an event

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `event_id` | string | Yes | ID of the event |
| `reminder_id` | string | No | ID of specific reminder to remove (removes all if omitted) |

**Returns:**
- Success object with `success: true`, `removedCount`

**Example Usage:**
```bash
# Remove specific reminder
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_remove_event_reminder '{
  "event_id": "evt001",
  "reminder_id": "rem001"
}'

# Remove all reminders from event
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_remove_event_reminder '{
  "event_id": "evt001"
}'
```

**Example Response:**
```json
{
  "success": true,
  "removedCount": 1
}
```

---

### 26. fastmail_list_event_reminders

**Description:** Display all reminders for an event

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `event_id` | string | Yes | ID of the event |

**Returns:**
- Array of reminder objects with `id`, `minutesBefore`, `hoursBefore`, `daysBefore`, `action`, `description`

**Example Usage:**
```bash
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_list_event_reminders '{"event_id": "evt001"}'
```

**Example Response:**
```json
{
  "reminders": [
    {
      "id": "rem001",
      "minutesBefore": 15,
      "action": "display"
    },
    {
      "id": "rem002",
      "hoursBefore": 1,
      "action": "audio"
    }
  ],
  "total": 2
}
```

---

### 27. fastmail_create_event_with_reminder

**Description:** Create a new event with reminder(s) in one operation

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `calendar_id` | string | No | Personal | ID of calendar to create in |
| `title` | string | Yes | - | Event title |
| `start` | string | Yes | - | Start time (ISO 8601) |
| `end` | string | Yes | - | End time (ISO 8601) |
| `description` | string | No | "" | Event description |
| `location` | string | No | "" | Event location |
| `reminder_minutes` | array | No | `[15]` | Array of minute values before event (e.g., `[15, 60, 1440]`) |

**Returns:**
- Success object with `success: true`, `eventId`, `reminders`, `timestamp`

**Example Usage:**
```bash
# Create event with single reminder
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_event_with_reminder '{
  "title": "Doctor Appointment",
  "start": "2024-02-10T14:00:00+07:00",
  "end": "2024-02-10T15:00:00+07:00",
  "location": "City Hospital",
  "reminder_minutes": [15, 1440]
}'

# Create event with multiple reminders
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_event_with_reminder '{
  "calendar_id": "cal002",
  "title": "Important Meeting",
  "start": "2024-02-15T10:00:00+07:00",
  "end": "2024-02-15T11:30:00+07:00",
  "description": "Quarterly planning session",
  "location": "Conference Room B",
  "reminder_minutes": [15, 60, 1440]
}'

# Create with default reminder (15 minutes)
npx tsx .opencode/skills/fastmail/scripts/cli.ts fastmail_create_event_with_reminder '{
  "title": "Team Sync",
  "start": "2024-02-20T09:00:00+07:00",
  "end": "2024-02-20T09:30:00+07:00"
}'
```

**Example Response:**
```json
{
  "success": true,
  "eventId": "evt_with_rem_001",
  "reminders": [
    {
      "id": "rem001",
      "minutesBefore": 15,
      "action": "display"
    },
    {
      "id": "rem002",
      "minutesBefore": 60,
      "action": "display"
    },
    {
      "id": "rem003",
      "minutesBefore": 1440,
      "action": "display"
    }
  ],
  "timestamp": "2024-01-15T16:50:00+07:00"
}
```

---

## Summary

| Category | Count | Tools |
|----------|-------|-------|
| Email | 10 | list_mailboxes, list_emails, get_email, get_thread, search_emails, send_email, reply_email, move_email, set_labels, delete_email |
| Bulk Email | 3 | bulk_move_emails, bulk_set_labels, bulk_delete_emails |
| Calendar | 10 | list_calendars, list_events, get_event, create_event, update_event, delete_event, search_events, create_recurring_event, list_invitations, respond_to_invitation |
| Reminders | 4 | add_event_reminder, remove_event_reminder, list_event_reminders, create_event_with_reminder |
| **Total** | **27** | **All tools documented** |

---

## Common Patterns

### Time Format (Configurable Timezone)
All calendar times use ISO 8601 format with your configured timezone:
```
2024-01-15T14:30:00+07:00  (with time - timezone offset shown)
2024-01-15                 (date only, treated as start of day)
```

**Timezone Configuration:**
- **Default:** Auto-detects your system's local timezone
- **Override:** Set `FASTMAIL_TIMEZONE` environment variable (IANA format)
- **Examples:** `America/New_York`, `Asia/Bangkok`, `Europe/London`, `UTC`
- **DST:** Automatically handles Daylight Saving Time

### Recipient Format (Email)
Recipients can be specified as arrays:
```json
[
  {"email": "user@example.com"},
  {"name": "John Doe", "email": "john@example.com"}
]
```

### Label Format (Email)
Labels are objects with boolean values:
```json
{
  "$seen": true,
  "$flagged": true,
  "custom_label": true
}
```

### Error Handling
All tools return success/error responses:
```json
{
  "success": true,
  "data": {...}
}
// or
{
  "success": false,
  "error": "Error message"
}
```

---

## Related Documentation

- **SKILL.md** - Skill overview and setup instructions
- **README.md** - Feature guide and troubleshooting
- **Fastmail API Docs** - https://www.fastmail.com/dev/
- **JMAP Spec** - https://jmap.io/
- **CalDAV RFC** - https://datatracker.ietf.org/doc/html/rfc4791


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "witooh",
  "slug": "fastmail",
  "displayName": "Fastmail",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770278389513,
    "commit": "https://github.com/clawdbot/skills/commit/d2260049d61344ba359f7f0b5bd668c00ad5d5e7"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "fastmail",
  "version": "2.0.0",
  "description": "Fastmail email and calendar management via JMAP and CalDAV APIs",
  "type": "module",
  "bin": {
    "fastmail": "./scripts/cli.ts"
  },
  "dependencies": {
    "tsdav": "^2.1.6",
    "uuid": "^13.0.0"
  },
  "devDependencies": {
    "@types/uuid": "^10.0.0",
    "typescript": "^5.0.0"
  }
}
```

### scripts/caldav-client.ts

```typescript
import { createDAVClient, DAVCalendar, DAVCalendarObject } from 'tsdav';

const CALDAV_SERVER = 'https://caldav.fastmail.com';

// Type for the client returned by createDAVClient
type CalDAVClientType = ReturnType<typeof createDAVClient> extends Promise<infer T> ? T : never;

export class CalDAVClient {
  private client: CalDAVClientType | null = null;
  private calendars: DAVCalendar[] | null = null;
  
  constructor(
    private username: string,
    private password: string
  ) {}
  
  async connect(): Promise<void> {
    if (this.client) return;
    
    this.client = await createDAVClient({
      serverUrl: CALDAV_SERVER,
      credentials: {
        username: this.username,
        password: this.password,
      },
      authMethod: 'Basic',
      defaultAccountType: 'caldav',
    });
    
    console.error('✅ Connected to Fastmail CalDAV');
  }
  
  async getCalendars(): Promise<DAVCalendar[]> {
    await this.connect();
    
    if (!this.calendars) {
      this.calendars = await this.client!.fetchCalendars();
    }
    
    return this.calendars;
  }
  
  async getCalendarById(calendarId: string): Promise<DAVCalendar | undefined> {
    const calendars = await this.getCalendars();
    return calendars.find(cal => cal.url === calendarId || cal.displayName === calendarId);
  }
  
  async fetchCalendarObjects(
    calendar: DAVCalendar,
    timeRange?: { start: string; end: string }
  ): Promise<DAVCalendarObject[]> {
    await this.connect();
    
    return await this.client!.fetchCalendarObjects({
      calendar,
      timeRange: timeRange || {
        start: new Date().toISOString(),
        end: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString(),
      },
    });
  }
  
  async createEvent(
    calendar: DAVCalendar,
    icsData: string,
    eventId: string
  ): Promise<void> {
    await this.connect();
    
    const eventUrl = `${calendar.url}${eventId}.ics`;
    
    await this.client!.createCalendarObject({
      calendar,
      filename: `${eventId}.ics`,
      iCalString: icsData,
    });
  }
  
  async updateEvent(
    calendar: DAVCalendar,
    event: DAVCalendarObject,
    icsData: string
  ): Promise<void> {
    await this.connect();
    
    await this.client!.updateCalendarObject({
      calendarObject: {
        ...event,
        data: icsData,
      },
    });
  }
  
  async deleteEvent(event: DAVCalendarObject): Promise<void> {
    await this.connect();
    
    await this.client!.deleteCalendarObject({
      calendarObject: event,
    });
  }
  
  getClient(): CalDAVClientType {
    if (!this.client) {
      throw new Error('CalDAV client not connected. Call connect() first.');
    }
    return this.client;
  }
}
```

### scripts/cli.ts

```typescript
#!/usr/bin/env bun

import { JMAPClient } from './jmap-client.js';
import { EmailTools } from './tools/email.js';
import { CalDAVClient } from './caldav-client.js';
import { CalendarTools } from './tools/calendar.js';
import { formatError, ValidationError, BulkOperationError } from './errors.js';

// Types
interface ToolResult {
  success: boolean;
  result?: unknown;
  error?: string;
}

// Lazy-initialized clients
let jmapClient: JMAPClient | null = null;
let emailTools: EmailTools | null = null;
let caldavClient: CalDAVClient | null = null;
let calendarTools: CalendarTools | null = null;

// Initialize JMAP clients (for email)
function getEmailTools(): EmailTools {
  if (!emailTools) {
    const token = process.env.FASTMAIL_API_TOKEN;
    if (!token) {
      throw new Error('FASTMAIL_API_TOKEN environment variable is required');
    }
    jmapClient = new JMAPClient(token);
    emailTools = new EmailTools(jmapClient);
  }
  return emailTools;
}

// Initialize CalDAV clients (for calendar)
function getCalendarTools(): CalendarTools {
  if (!calendarTools) {
    const username = process.env.FASTMAIL_USERNAME;
    const password = process.env.FASTMAIL_PASSWORD;
    if (!username || !password) {
      throw new Error('FASTMAIL_USERNAME and FASTMAIL_PASSWORD environment variables are required');
    }
    caldavClient = new CalDAVClient(username, password);
    calendarTools = new CalendarTools(caldavClient);
  }
  return calendarTools;
}

// Tool handler
async function handleTool(toolName: string, args: Record<string, unknown>): Promise<ToolResult> {
  try {
    // Normalize command: support both 'list_emails' and 'fastmail_list_emails' formats
    let normalizedToolName = toolName;
    if (!toolName.startsWith('fastmail_')) {
      normalizedToolName = `fastmail_${toolName}`;
    }

    switch (normalizedToolName) {
      // EMAIL TOOLS (9)
      case 'fastmail_list_mailboxes': {
        const email = getEmailTools();
        const result = await email.getMailboxes();
        return { success: true, result };
      }

      case 'fastmail_list_emails': {
        const email = getEmailTools();
        const mailboxId = args.mailbox_id as string | undefined;
        const limit = (args.limit as number) || 20;
        const result = await email.listEmails(mailboxId, limit);
        return { success: true, result };
      }

      case 'fastmail_get_email': {
        const email = getEmailTools();
        const emailId = args.email_id as string;
        if (!emailId) throw new Error('email_id is required');
        const result = await email.getEmail(emailId);
        return { success: true, result };
      }

      case 'fastmail_search_emails': {
        const email = getEmailTools();
        const query = args.query as string;
        if (!query) throw new Error('query is required');
        const limit = (args.limit as number) || 20;
        const result = await email.searchEmails(query, limit);
        return { success: true, result };
      }

      case 'fastmail_send_email': {
        const email = getEmailTools();
        const to = args.to as { name?: string; email: string }[];
        const subject = args.subject as string;
        const textBody = args.text_body as string;
        const htmlBody = args.html_body as string | undefined;
        const cc = args.cc as { name?: string; email: string }[] | undefined;
        const bcc = args.bcc as { name?: string; email: string }[] | undefined;
        const inReplyTo = args.in_reply_to as string | undefined;
        const references = args.references as string[] | undefined;

        if (!to || !subject || !textBody) {
          throw new Error('to, subject, and text_body are required');
        }

        const result = await email.sendEmail({
          to,
          cc,
          bcc,
          subject,
          textBody,
          htmlBody,
          inReplyTo,
          references,
        });
        return { success: true, result };
      }

      case 'fastmail_move_email': {
        const email = getEmailTools();
        const emailId = args.email_id as string;
        const targetMailboxId = args.target_mailbox_id as string;
        const sourceMailboxId = args.source_mailbox_id as string | undefined;

        if (!emailId || !targetMailboxId) {
          throw new Error('email_id and target_mailbox_id are required');
        }

        await email.moveToFolder(emailId, targetMailboxId, sourceMailboxId);
        return { success: true, result: { message: 'Email moved' } };
      }

      case 'fastmail_set_labels': {
        const email = getEmailTools();
        const emailId = args.email_id as string;
        const keywords = args.keywords as Record<string, boolean>;

        if (!emailId || !keywords) {
          throw new Error('email_id and keywords are required');
        }

        await email.setKeywords(emailId, keywords);
        return { success: true, result: { message: 'Labels set' } };
      }

      case 'fastmail_delete_email': {
        const email = getEmailTools();
        const emailId = args.email_id as string;

        if (!emailId) throw new Error('email_id is required');

        await email.deleteEmail(emailId);
        return { success: true, result: { message: 'Email deleted' } };
      }

      case 'fastmail_reply_email': {
        const email = getEmailTools();
        const emailId = args.email_id as string;
        const textBody = args.text_body as string;
        const htmlBody = args.html_body as string | undefined;
        const subject = args.subject as string | undefined;
        const cc = args.cc as { name?: string; email: string }[] | undefined;
        const bcc = args.bcc as { name?: string; email: string }[] | undefined;
        const replyAll = args.reply_all as boolean | undefined;

        if (!emailId || !textBody) {
          throw new Error('email_id and text_body are required');
        }

        // Get original email to extract sender info
        const originalEmail = await email.getEmail(emailId);
        const from = originalEmail.from?.[0];

        if (!from) {
          throw new Error('Could not find sender information in original email');
        }

        const to = [from];
        const inReplyTo = emailId;

        // If reply-all is enabled, include all recipients
        let additionalTo: { name?: string; email: string }[] = [];
        if (replyAll) {
          if (originalEmail.to) additionalTo.push(...originalEmail.to);
          if (originalEmail.cc) additionalTo.push(...originalEmail.cc);
        }

        const result = await email.sendEmail({
          to: [...to, ...additionalTo],
          cc,
          bcc,
          subject: subject || `Re: ${originalEmail.subject}`,
          textBody,
          htmlBody,
          inReplyTo,
        });

        return { success: true, result };
      }

      // CALENDAR TOOLS (8)
      case 'fastmail_list_calendars': {
        const calendar = getCalendarTools();
        const result = await calendar.listCalendars();
        return { success: true, result };
      }

      case 'fastmail_list_events': {
        const calendar = getCalendarTools();
        const calendarId = args.calendar_id as string | undefined;
        const startDate = args.start_date as string | undefined;
        const endDate = args.end_date as string | undefined;
        const result = await calendar.listEvents(calendarId, startDate, endDate);
        return { success: true, result };
      }

      case 'fastmail_get_event': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;
        if (!eventId) throw new Error('event_id is required');
        const result = await calendar.getEvent(eventId);
        return { success: true, result };
      }

      case 'fastmail_create_event': {
        const calendar = getCalendarTools();
        const calendarId = args.calendar_id as string | undefined;
        const title = args.title as string;
        const start = args.start as string;
        const end = args.end as string;
        const description = args.description as string | undefined;
        const location = args.location as string | undefined;
        const allDay = args.all_day as boolean | undefined;
        const attendees = args.attendees as { name?: string; email: string }[] | undefined;
        const reminders = args.reminders as Array<{
          minutesBefore?: number;
          hoursBefore?: number;
          daysBefore?: number;
          action?: 'display' | 'audio' | 'email';
          description?: string;
        }> | undefined;

        if (!title || !start || !end) {
          throw new Error('title, start, and end are required');
        }

        const result = await calendar.createEvent(calendarId, {
          title,
          start,
          end,
          description,
          location,
          allDay,
          attendees,
          reminders,
        });
        return { success: true, result };
      }

      case 'fastmail_update_event': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;
        const title = args.title as string | undefined;
        const start = args.start as string | undefined;
        const end = args.end as string | undefined;
        const description = args.description as string | undefined;
        const location = args.location as string | undefined;
        const allDay = args.all_day as boolean | undefined;
        const attendees = args.attendees as { name?: string; email: string }[] | undefined;

        if (!eventId) throw new Error('event_id is required');

        const updates: Record<string, unknown> = {};
        if (title !== undefined) updates.title = title;
        if (start !== undefined) updates.start = start;
        if (end !== undefined) updates.end = end;
        if (description !== undefined) updates.description = description;
        if (location !== undefined) updates.location = location;
        if (allDay !== undefined) updates.allDay = allDay;
        if (attendees !== undefined) updates.attendees = attendees;

        await calendar.updateEvent(eventId, updates);
        return { success: true, result: { message: 'Event updated' } };
      }

      case 'fastmail_delete_event': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;

        if (!eventId) throw new Error('event_id is required');

        await calendar.deleteEvent(eventId);
        return { success: true, result: { message: 'Event deleted' } };
      }

      case 'fastmail_search_events': {
        const calendar = getCalendarTools();
        const query = args.query as string;
        const startDate = args.start_date as string | undefined;
        const endDate = args.end_date as string | undefined;

        if (!query) throw new Error('query is required');

        const result = await calendar.searchEvents(query, startDate, endDate);
        return { success: true, result };
      }

      // REMINDER TOOLS (4)
      case 'fastmail_create_recurring_event': {
        const calendar = getCalendarTools();
        const calendarId = args.calendar_id as string | undefined;
        const title = args.title as string;
        const start = args.start as string;
        const end = args.end as string;
        const recurrence = args.recurrence as 'daily' | 'weekly' | 'monthly' | 'yearly';
        const description = args.description as string | undefined;
        const location = args.location as string | undefined;
        const allDay = args.all_day as boolean | undefined;
        const attendees = args.attendees as { name?: string; email: string }[] | undefined;
        const recurrenceCount = args.recurrence_count as number | undefined;
        const recurrenceUntil = args.recurrence_until as string | undefined;
        const reminders = args.reminders as Array<{
          minutesBefore?: number;
          hoursBefore?: number;
          daysBefore?: number;
          action?: 'display' | 'audio' | 'email';
          description?: string;
        }> | undefined;

        if (!title || !start || !end || !recurrence) {
          throw new Error('title, start, end, and recurrence are required');
        }

        const result = await calendar.createRecurringEvent(calendarId, {
          title,
          start,
          end,
          recurrence,
          description,
          location,
          allDay,
          attendees,
          recurrenceCount,
          recurrenceUntil,
          reminders,
        });
        return { success: true, result };
      }

      case 'fastmail_add_event_reminder': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;
        const minutesBefore = args.minutes_before as number | undefined;
        const hoursBefore = args.hours_before as number | undefined;
        const daysBefore = args.days_before as number | undefined;
        const action = args.action as 'display' | 'audio' | 'email' | undefined;
        const description = args.description as string | undefined;

        if (!eventId) throw new Error('event_id is required');

        const result = await calendar.addReminder(eventId, {
          minutesBefore,
          hoursBefore,
          daysBefore,
          action,
          description,
        });
        return { success: true, result };
      }

      case 'fastmail_remove_event_reminder': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;
        const reminderId = args.reminder_id as string | undefined;

        if (!eventId) throw new Error('event_id is required');

        await calendar.removeReminder(eventId, reminderId);
        return { success: true, result: { message: 'Reminder removed' } };
      }

      case 'fastmail_list_event_reminders': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;

        if (!eventId) throw new Error('event_id is required');

        const result = await calendar.listReminders(eventId);
        return { success: true, result };
      }

      case 'fastmail_create_event_with_reminder': {
        const calendar = getCalendarTools();
        const calendarId = args.calendar_id as string | undefined;
        const title = args.title as string;
        const start = args.start as string;
        const end = args.end as string;
        const description = args.description as string | undefined;
        const location = args.location as string | undefined;
        const allDay = args.all_day as boolean | undefined;
        const attendees = args.attendees as { name?: string; email: string }[] | undefined;
        const reminders = args.reminders as Array<{
          minutesBefore?: number;
          hoursBefore?: number;
          daysBefore?: number;
          action?: 'display' | 'audio' | 'email';
          description?: string;
        }> | undefined;

        if (!title || !start || !end) {
          throw new Error('title, start, and end are required');
        }

        if (!reminders || reminders.length === 0) {
          throw new Error('At least one reminder is required');
        }

        const result = await calendar.createEvent(calendarId, {
          title,
          start,
          end,
          description,
          location,
          allDay,
          attendees,
          reminders,
        });

         return { success: true, result };
       }

      case 'fastmail_get_thread': {
        const email = getEmailTools();
        const emailId = args.email_id as string;
        if (!emailId) throw new Error('email_id is required');
        const result = await email.getThread(emailId);
        return { success: true, result };
      }

      case 'fastmail_bulk_move_emails': {
        const email = getEmailTools();
        const emailIds = args.email_ids as string[];
        const targetMailboxId = args.target_mailbox_id as string;
        const sourceMailboxId = args.source_mailbox_id as string | undefined;
        
        if (!emailIds || !Array.isArray(emailIds) || emailIds.length === 0) {
          throw new Error('email_ids must be a non-empty array of email IDs');
        }
        if (!targetMailboxId) {
          throw new Error('target_mailbox_id is required');
        }
        
        const result = await email.bulkMoveToFolder(emailIds, targetMailboxId, sourceMailboxId);
        return { success: true, result };
      }

      case 'fastmail_bulk_set_labels': {
        const email = getEmailTools();
        const emailIds = args.email_ids as string[];
        const keywords = args.keywords as Record<string, boolean>;
        
        if (!emailIds || !Array.isArray(emailIds) || emailIds.length === 0) {
          throw new Error('email_ids must be a non-empty array of email IDs');
        }
        if (!keywords || typeof keywords !== 'object') {
          throw new Error('keywords must be an object with label:boolean pairs');
        }
        
        const result = await email.bulkSetKeywords(emailIds, keywords);
        return { success: true, result };
      }

      case 'fastmail_bulk_delete_emails': {
        const email = getEmailTools();
        const emailIds = args.email_ids as string[];
        
        if (!emailIds || !Array.isArray(emailIds) || emailIds.length === 0) {
          throw new Error('email_ids must be a non-empty array of email IDs');
        }
        
        const result = await email.bulkDeleteEmails(emailIds);
        return { success: true, result };
      }

      case 'fastmail_list_invitations': {
        const calendar = getCalendarTools();
        const result = await calendar.listInvitations();
        return { success: true, result };
      }

      case 'fastmail_respond_to_invitation': {
        const calendar = getCalendarTools();
        const eventId = args.event_id as string;
        const response = args.response as 'accept' | 'decline' | 'tentative';
        
        if (!eventId) throw new Error('event_id is required');
        if (!response || !['accept', 'decline', 'tentative'].includes(response)) {
          throw new Error('response must be one of: accept, decline, tentative');
        }
        
        await calendar.respondToInvitation(eventId, response);
        return { success: true, result: { message: `Invitation ${response}ed` } };
      }

        default:
         return { success: false, error: `Unknown tool: ${normalizedToolName}` };
    }
  } catch (error) {
    return formatError(error);
  }
}

// Help text
function showHelp(): void {
  console.log(`
Fastmail CLI - Email & Calendar Management

USAGE:
  bunx fastmail <command> [options]

COMMANDS:
  --help                     Show this help message
  --list                     List all available tools
  
  list_mailboxes
  list_emails [--mailbox-id ID] [--limit N]
  get_email --email-id ID
  search_emails --query TEXT [--limit N]
  send_email --to EMAIL [--to EMAIL...] --subject SUBJECT --text-body BODY [--html-body BODY]
  move_email --email-id ID --target-mailbox-id ID [--source-mailbox-id ID]
  set_labels --email-id ID --keywords JSON
  delete_email --email-id ID
  reply_email --email-id ID --text-body BODY [--subject SUBJECT] [--reply-all]
  
  list_calendars
  list_events [--calendar-id ID] [--start-date DATE] [--end-date DATE]
  get_event --event-id ID
  create_event --title TITLE --start DATE --end DATE [--description DESC] [--location LOC] [--all-day]
  update_event --event-id ID [--title TITLE] [--start DATE] [--end DATE]
  delete_event --event-id ID
  search_events --query TEXT [--start-date DATE] [--end-date DATE]
  
  create_recurring_event --title TITLE --start DATE --end DATE --recurrence FREQ [--reminders JSON]
  add_event_reminder --event-id ID [--minutes-before N] [--hours-before N] [--days-before N]
  remove_event_reminder --event-id ID [--reminder-id ID]
  list_event_reminders --event-id ID
  create_event_with_reminder --title TITLE --start DATE --end DATE [--reminders JSON]

ENVIRONMENT:
  FASTMAIL_API_TOKEN         Required for email operations
  FASTMAIL_USERNAME          Required for calendar operations
  FASTMAIL_PASSWORD          Required for calendar operations

OUTPUT:
  JSON format with structure: { success: boolean, result?: any, error?: string }
`);
}

// List available tools
function showList(): void {
  const tools = [
    // Email tools (10)
    'list_mailboxes',
    'list_emails',
    'get_email',
    'get_thread',
    'search_emails',
    'send_email',
    'move_email',
    'set_labels',
    'delete_email',
    'reply_email',
    // Bulk email tools (3)
    'bulk_move_emails',
    'bulk_set_labels',
    'bulk_delete_emails',
    // Calendar tools (10)
    'list_calendars',
    'list_events',
    'get_event',
    'create_event',
    'update_event',
    'delete_event',
    'search_events',
    'create_recurring_event',
    'list_invitations',
    'respond_to_invitation',
    // Reminder tools (4)
    'add_event_reminder',
    'remove_event_reminder',
    'list_event_reminders',
    'create_event_with_reminder',
  ];

  console.log('Available Tools (27 total):');
  console.log('\nEmail Tools (10):');
  tools.slice(0, 10).forEach((tool, i) => console.log(`  ${i + 1}. ${tool}`));
  
  console.log('\nBulk Email Tools (3):');
  tools.slice(10, 13).forEach((tool, i) => console.log(`  ${i + 11}. ${tool}`));

  console.log('\nCalendar Tools (10):');
  tools.slice(13, 23).forEach((tool, i) => console.log(`  ${i + 14}. ${tool}`));

  console.log('\nReminder Tools (4):');
  tools.slice(23).forEach((tool, i) => console.log(`  ${i + 24}. ${tool}`));
}

// Parse command line arguments
function parseArgs(args: string[]): { command: string; params: Record<string, unknown> } {
  const command = args[0];
  const params: Record<string, unknown> = {};

  for (let i = 1; i < args.length; i++) {
    const arg = args[i];

    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      let value: unknown = true;

      // Handle key=value format
      if (key.includes('=')) {
        const [k, v] = key.split('=', 2);
        const param = k.replace(/-/g, '_');
        try {
          params[param] = JSON.parse(v);
        } catch {
          params[param] = v;
        }
      } else {
        // Handle next arg as value
        if (i + 1 < args.length && !args[i + 1].startsWith('--')) {
          const nextArg = args[i + 1];
          try {
            value = JSON.parse(nextArg);
          } catch {
            value = nextArg;
          }
          i++;
        }
        const param = key.replace(/-/g, '_');
        params[param] = value;
      }
    }
  }

  return { command, params };
}

// Parse JSON argument if provided as single argument
function parseJsonArg(args: string[]): { command: string; params: Record<string, unknown> } | null {
  if (args.length >= 2) {
    // Check if second argument looks like JSON (starts with { or [)
    const possibleJson = args[1];
    if (possibleJson && (possibleJson.startsWith('{') || possibleJson.startsWith('['))) {
      try {
        const params = JSON.parse(possibleJson);
        if (typeof params === 'object' && params !== null && !Array.isArray(params)) {
          return { command: args[0], params };
        }
      } catch {
        // Not valid JSON, fall through to normal parsing
      }
    }
  }
  return null;
}

// Main entry point
async function main(): Promise<void> {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === '--help') {
    showHelp();
    process.exit(0);
  }

  if (args[0] === '--list') {
    showList();
    process.exit(0);
  }

  // Try JSON parsing first, then fall back to normal parsing
  const jsonParsed = parseJsonArg(args);
  const { command, params } = jsonParsed || parseArgs(args);

  if (!command) {
    console.error('Error: No command specified');
    showHelp();
    process.exit(1);
  }

  const result = await handleTool(command, params);
  console.log(JSON.stringify(result, null, 2));

  process.exit(result.success ? 0 : 1);
}

main().catch((error) => {
  console.error('Fatal error:', error);
  process.exit(1);
});
```

### scripts/errors.ts

```typescript
/**
 * Custom error classes with user-friendly messages and suggestions
 */

export class FastmailError extends Error {
  public readonly code: string;
  public readonly suggestion?: string;
  public readonly details?: unknown;

  constructor(
    message: string,
    code: string,
    suggestion?: string,
    details?: unknown
  ) {
    super(message);
    this.name = 'FastmailError';
    this.code = code;
    this.suggestion = suggestion;
    this.details = details;
  }

  toJSON() {
    return {
      error: this.message,
      code: this.code,
      suggestion: this.suggestion,
      details: this.details,
    };
  }
}

// Authentication errors
export class AuthenticationError extends FastmailError {
  constructor(type: 'email' | 'calendar', originalError?: string) {
    const messages = {
      email: {
        message: 'Failed to authenticate with Fastmail email API',
        suggestion: 'Check your FASTMAIL_API_TOKEN environment variable. Generate a new token at Fastmail Settings → Privacy & Security → Integrations → API tokens',
      },
      calendar: {
        message: 'Failed to authenticate with Fastmail calendar',
        suggestion: 'Check your FASTMAIL_USERNAME and FASTMAIL_PASSWORD environment variables. Use an app password, not your main password. Generate at Fastmail Settings → Privacy & Security → Integrations → App passwords',
      },
    };

    super(
      messages[type].message,
      'AUTH_ERROR',
      messages[type].suggestion,
      { originalError }
    );
    this.name = 'AuthenticationError';
  }
}

// Missing configuration errors
export class ConfigurationError extends FastmailError {
  constructor(missingVars: string[]) {
    const varList = missingVars.join(', ');
    super(
      `Missing required environment variable(s): ${varList}`,
      'CONFIG_ERROR',
      missingVars.includes('FASTMAIL_API_TOKEN')
        ? 'Set FASTMAIL_API_TOKEN for email operations. Get your token from Fastmail Settings → Privacy & Security → Integrations'
        : 'Set FASTMAIL_USERNAME and FASTMAIL_PASSWORD for calendar operations. Create an app password at Fastmail Settings → Privacy & Security → Integrations'
    );
    this.name = 'ConfigurationError';
  }
}

// Not found errors
export class NotFoundError extends FastmailError {
  constructor(
    resourceType: 'email' | 'mailbox' | 'calendar' | 'event' | 'thread' | 'reminder',
    resourceId: string
  ) {
    const suggestions: Record<string, string> = {
      email: `Use list_emails to see available emails, or search_emails to find specific ones`,
      mailbox: `Use list_mailboxes to see available folders/mailboxes`,
      calendar: `Use list_calendars to see available calendars`,
      event: `Use list_events with a date range to find events, or search_events to search by text`,
      thread: `The email thread may have been deleted or the email_id is incorrect. Use list_emails to verify`,
      reminder: `Use list_event_reminders to see reminders for an event`,
    };

    super(
      `${resourceType.charAt(0).toUpperCase() + resourceType.slice(1)} not found: ${resourceId}`,
      'NOT_FOUND',
      suggestions[resourceType]
    );
    this.name = 'NotFoundError';
  }
}

// Validation errors
export class ValidationError extends FastmailError {
  constructor(field: string, reason: string, expectedFormat?: string) {
    super(
      `Invalid ${field}: ${reason}`,
      'VALIDATION_ERROR',
      expectedFormat ? `Expected format: ${expectedFormat}` : undefined
    );
    this.name = 'ValidationError';
  }
}

// API errors
export class APIError extends FastmailError {
  constructor(
    operation: string,
    statusCode: number,
    statusText: string,
    responseBody?: string
  ) {
    let suggestion: string;
    
    if (statusCode === 401) {
      suggestion = 'Your authentication token may have expired. Generate a new one at Fastmail Settings';
    } else if (statusCode === 403) {
      suggestion = 'Your API token may not have sufficient permissions. Create a new token with full access';
    } else if (statusCode === 404) {
      suggestion = 'The requested resource does not exist or has been deleted';
    } else if (statusCode === 429) {
      suggestion = 'Rate limit exceeded. Wait a few seconds and try again';
    } else if (statusCode >= 500) {
      suggestion = 'Fastmail server error. Check https://fastmailstatus.com/ for service status';
    } else {
      suggestion = 'Check the API documentation or try the operation again';
    }

    super(
      `${operation} failed: ${statusCode} ${statusText}`,
      'API_ERROR',
      suggestion,
      { statusCode, responseBody }
    );
    this.name = 'APIError';
  }
}

// Bulk operation error (partial success)
export class BulkOperationError extends FastmailError {
  public readonly succeeded: string[];
  public readonly failed: { id: string; error: string }[];

  constructor(
    operation: string,
    succeeded: string[],
    failed: { id: string; error: string }[]
  ) {
    super(
      `${operation} partially completed: ${succeeded.length} succeeded, ${failed.length} failed`,
      'BULK_PARTIAL',
      'Review the failed items and retry them individually if needed',
      { succeeded, failed }
    );
    this.succeeded = succeeded;
    this.failed = failed;
    this.name = 'BulkOperationError';
  }
}

// Format error response for CLI output
export function formatError(error: unknown): {
  success: false;
  error: string;
  code?: string;
  suggestion?: string;
  details?: unknown;
} {
  if (error instanceof FastmailError) {
    return {
      success: false,
      error: error.message,
      code: error.code,
      suggestion: error.suggestion,
      details: error.details,
    };
  }

  if (error instanceof Error) {
    const message = error.message;
    
    if (message.includes('401') || message.includes('Unauthorized')) {
      return formatError(new AuthenticationError('email', message));
    }
    
    if (message.includes('FASTMAIL_API_TOKEN')) {
      return formatError(new ConfigurationError(['FASTMAIL_API_TOKEN']));
    }
    
    if (message.includes('FASTMAIL_USERNAME') || message.includes('FASTMAIL_PASSWORD')) {
      return formatError(new ConfigurationError(['FASTMAIL_USERNAME', 'FASTMAIL_PASSWORD']));
    }

    return {
      success: false,
      error: message,
      suggestion: 'If this error persists, check your environment variables and network connection',
    };
  }

  return {
    success: false,
    error: String(error),
  };
}
```

### scripts/jmap-client.ts

```typescript
interface JMAPSession {
  apiUrl: string;
  downloadUrl: string;
  uploadUrl: string;
  accounts: Record<string, {
    name: string;
    isPersonal: boolean;
    accountCapabilities: Record<string, unknown>;
  }>;
  primaryAccounts: Record<string, string>;
}

interface JMAPRequest {
  using: string[];
  methodCalls: [string, Record<string, unknown>, string][];
}

interface JMAPResponse {
  methodResponses: [string, Record<string, unknown>, string][];
  sessionState: string;
}

export class JMAPClient {
  private session: JMAPSession | null = null;
  private token: string;
  
  constructor(token: string) {
    this.token = token;
  }
  
  async getSession(): Promise<JMAPSession> {
    if (this.session) return this.session;
    
    const response = await fetch('https://api.fastmail.com/jmap/session', {
      headers: {
        'Authorization': `Bearer ${this.token}`,
      },
    });
    
    if (!response.ok) {
      throw new Error(`Failed to get session: ${response.statusText}`);
    }
    
    this.session = await response.json();
    return this.session!;
  }
  
  async call(methodCalls: [string, Record<string, unknown>, string][]): Promise<JMAPResponse> {
    const session = await this.getSession();
    
    const request: JMAPRequest = {
      using: [
        'urn:ietf:params:jmap:core',
        'urn:ietf:params:jmap:mail',
        'urn:ietf:params:jmap:submission',
      ],
      methodCalls,
    };
    
    const response = await fetch(session.apiUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${this.token}`,
      },
      body: JSON.stringify(request),
    });
    
    if (!response.ok) {
      throw new Error(`JMAP call failed: ${response.statusText}`);
    }
    
    return response.json();
  }
  
  async getAccountId(): Promise<string> {
    const session = await this.getSession();
    return session.primaryAccounts['urn:ietf:params:jmap:mail'];
  }
}
```

### scripts/tools/calendar.ts

```typescript
import { CalDAVClient } from '../caldav-client.js';
import { DAVCalendar } from 'tsdav';
import { v4 as uuidv4 } from 'uuid';
import { NotFoundError } from '../errors.js';

// ============================================================================
// Timezone Configuration
// ============================================================================

/**
 * Get the configured timezone for calendar operations.
 * Priority:
 *   1. FASTMAIL_TIMEZONE environment variable (e.g., "Asia/Bangkok", "America/New_York")
 *   2. System local timezone (auto-detected)
 * 
 * @returns IANA timezone identifier (e.g., "Asia/Bangkok", "America/New_York")
 */
export function getConfiguredTimezone(): string {
  return process.env.FASTMAIL_TIMEZONE || Intl.DateTimeFormat().resolvedOptions().timeZone;
}

/**
 * Get the timezone offset in milliseconds for a given timezone.
 * Uses the current date to account for DST changes.
 * 
 * @param timezone IANA timezone identifier
 * @param date Optional date to calculate offset for (defaults to now)
 * @returns Offset in milliseconds from UTC
 */
function getTimezoneOffsetMs(timezone: string, date: Date = new Date()): number {
  // Get the offset by comparing UTC and local time representations
  const utcDate = new Date(date.toLocaleString('en-US', { timeZone: 'UTC' }));
  const tzDate = new Date(date.toLocaleString('en-US', { timeZone: timezone }));
  return tzDate.getTime() - utcDate.getTime();
}

/**
 * Format timezone offset for display (e.g., "+07:00", "-05:00")
 */
function formatTimezoneOffset(offsetMs: number): string {
  const totalMinutes = Math.round(offsetMs / (60 * 1000));
  const sign = totalMinutes >= 0 ? '+' : '-';
  const hours = Math.floor(Math.abs(totalMinutes) / 60);
  const minutes = Math.abs(totalMinutes) % 60;
  return `${sign}${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}`;
}

export interface Calendar {
  id: string;
  name: string;
  description?: string;
  color?: string;
  timezone?: string;
}

// Reminder/Alarm types
export interface Reminder {
  id: string;           // Unique ID for this reminder
  trigger: string;      // Duration before event (e.g., "-PT15M", "-PT1H", "-P1D")
  action: 'display' | 'audio' | 'email';  // Alarm action type
  description?: string; // Reminder description
  minutesBefore?: number; // Parsed minutes for easy access
}

export interface CreateReminderOptions {
  minutesBefore?: number;  // Minutes before event (e.g., 15, 30, 60)
  hoursBefore?: number;    // Hours before event (e.g., 1, 2, 24)
  daysBefore?: number;     // Days before event (e.g., 1, 7)
  action?: 'display' | 'audio' | 'email';  // Default: 'display'
  description?: string;    // Reminder description
}

export interface CalendarEvent {
  id: string;
  calendarId: string;
  title: string;
  description?: string;
  location?: string;
  start: string;      // ISO 8601 in configured timezone
  end: string;        // ISO 8601 in configured timezone
  isAllDay: boolean;
  recurrence?: string;
  attendees?: { name?: string; email: string }[];
  etag?: string;
  url?: string;
  reminders?: Reminder[];  // List of reminders/alarms
}

export interface CreateEventOptions {
  title: string;
  start: string;      // ISO 8601 in configured timezone
  end: string;        // ISO 8601 in configured timezone
  description?: string;
  location?: string;
  allDay?: boolean;
  attendees?: { name?: string; email: string }[];
  reminders?: CreateReminderOptions[];  // Optional reminders to add
}

export interface CreateRecurringEventOptions extends CreateEventOptions {
  recurrence: 'daily' | 'weekly' | 'monthly' | 'yearly';
  recurrenceCount?: number;
  recurrenceUntil?: string;  // YYYY-MM-DD
}

export interface CalendarInvitation {
  eventId: string;
  calendarId: string;
  title: string;
  organizer: { name?: string; email: string };
  start: string;
  end: string;
  description?: string;
  location?: string;
  myStatus: 'needs-action' | 'accepted' | 'declined' | 'tentative';
}

export class CalendarTools {
  private timezone: string;
  
  constructor(private client: CalDAVClient) {
    this.timezone = getConfiguredTimezone();
  }

  /**
   * Get the current timezone being used for calendar operations.
   */
  getTimezone(): string {
    return this.timezone;
  }

  // Convert local timezone datetime to UTC for storage
  private toUTC(localDate: string): string {
    let dateStr = localDate;
    
    // Remove any timezone indicator if present (we'll use configured timezone)
    // Match patterns like +07:00, -05:00, +0700, -0500, Z
    dateStr = dateStr.replace(/[+-]\d{2}:\d{2}$/, '');
    dateStr = dateStr.replace(/[+-]\d{4}$/, '');
    dateStr = dateStr.replace(/Z$/, '');
    
    // Parse the datetime components
    const [datePart, timePart] = dateStr.split('T');
    const [year, month, day] = datePart.split('-').map(Number);
    const [hour, minute, second] = (timePart || '00:00:00').split(':').map(Number);
    
    // Create a date representing this time in the configured timezone
    // First, create a UTC date with these values
    const dateAsUtc = new Date(Date.UTC(year, month - 1, day, hour, minute, second || 0));
    
    // Get the timezone offset for this specific date (handles DST)
    const offsetMs = getTimezoneOffsetMs(this.timezone, dateAsUtc);
    
    // Subtract the offset to convert from local time to UTC
    const utcDate = new Date(dateAsUtc.getTime() - offsetMs);
    
    return utcDate.toISOString();
  }

  // Format date to iCalendar format (UTC)
  private formatICalDate(date: Date, isAllDay: boolean = false): string {
    if (isAllDay) {
      return date.toISOString().split('T')[0].replace(/-/g, '');
    }
    return date.toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z';
  }

  // Parse iCalendar date string and convert to configured timezone string
  private parseICalDate(icalDate: string, isAllDay: boolean = false): string {
    if (isAllDay) {
      const year = icalDate.slice(0, 4);
      const month = icalDate.slice(4, 6);
      const day = icalDate.slice(6, 8);
      // All-day events don't need timezone conversion
      return `${year}-${month}-${day}`;
    }
    // Parse YYYYMMDDTHHMMSSZ format (UTC)
    const year = icalDate.slice(0, 4);
    const month = icalDate.slice(4, 6);
    const day = icalDate.slice(6, 8);
    const hour = icalDate.slice(9, 11);
    const minute = icalDate.slice(11, 13);
    const second = icalDate.slice(13, 15);
    
    // Parse as UTC
    const utcDate = new Date(`${year}-${month}-${day}T${hour}:${minute}:${second}Z`);
    
    // Get the timezone offset for this specific date (handles DST)
    const offsetMs = getTimezoneOffsetMs(this.timezone, utcDate);
    
    // Add the offset to convert from UTC to local time
    const localDate = new Date(utcDate.getTime() + offsetMs);
    
    // Format as ISO string with timezone offset
    const tzOffset = formatTimezoneOffset(offsetMs);
    const isoWithoutTz = localDate.toISOString().replace('Z', '');
    return isoWithoutTz.slice(0, -4) + tzOffset; // Remove .000 and add offset
  }

  // Parse ISO 8601 duration to minutes
  private parseDurationToMinutes(duration: string): number {
    // Handle negative triggers (before event)
    const isNegative = duration.startsWith('-');
    const cleanDuration = duration.replace(/^-/, '');
    
    let minutes = 0;
    
    // Parse P[n]D format (days)
    const dayMatch = cleanDuration.match(/P(\d+)D/);
    if (dayMatch) {
      minutes += parseInt(dayMatch[1]) * 24 * 60;
    }
    
    // Parse PT[n]H[n]M format (hours/minutes)
    const hourMatch = cleanDuration.match(/(\d+)H/);
    if (hourMatch) {
      minutes += parseInt(hourMatch[1]) * 60;
    }
    
    const minMatch = cleanDuration.match(/(\d+)M/);
    if (minMatch) {
      minutes += parseInt(minMatch[1]);
    }
    
    return isNegative ? minutes : -minutes; // Negative duration = before event
  }

  // Convert CreateReminderOptions to trigger string
  private buildTrigger(options: CreateReminderOptions): string {
    let totalMinutes = 0;
    
    if (options.daysBefore) {
      totalMinutes += options.daysBefore * 24 * 60;
    }
    if (options.hoursBefore) {
      totalMinutes += options.hoursBefore * 60;
    }
    if (options.minutesBefore) {
      totalMinutes += options.minutesBefore;
    }
    
    // Default to 15 minutes if nothing specified
    if (totalMinutes === 0) {
      totalMinutes = 15;
    }
    
    // Build ISO 8601 duration
    const days = Math.floor(totalMinutes / (24 * 60));
    const hours = Math.floor((totalMinutes % (24 * 60)) / 60);
    const minutes = totalMinutes % 60;
    
    let trigger = '-P';
    if (days > 0) {
      trigger += `${days}D`;
    }
    if (hours > 0 || minutes > 0) {
      trigger += 'T';
      if (hours > 0) trigger += `${hours}H`;
      if (minutes > 0) trigger += `${minutes}M`;
    }
    
    return trigger;
  }

  // Build VALARM string
  private buildVAlarm(reminder: CreateReminderOptions, reminderId: string): string {
    const trigger = this.buildTrigger(reminder);
    const action = (reminder.action || 'display').toUpperCase();
    const description = reminder.description || 'Event reminder';
    
    return `BEGIN:VALARM
ACTION:${action}
TRIGGER:${trigger}
DESCRIPTION:${description}
X-WR-ALARMUID:${reminderId}
END:VALARM`;
  }

  // Parse VALARM from ICS data
  private parseVAlarms(icsData: string): Reminder[] {
    const reminders: Reminder[] = [];
    const alarmRegex = /BEGIN:VALARM[\s\S]*?END:VALARM/g;
    const alarms = icsData.match(alarmRegex) || [];
    
    for (const alarm of alarms) {
      const lines = alarm.split('\n');
      let reminder: Partial<Reminder> = {};
      
      for (const line of lines) {
        const trimmed = line.trim();
        
        if (trimmed.startsWith('TRIGGER:')) {
          reminder.trigger = trimmed.slice(8);
          reminder.minutesBefore = this.parseDurationToMinutes(reminder.trigger);
        } else if (trimmed.startsWith('ACTION:')) {
          reminder.action = trimmed.slice(7).toLowerCase() as 'display' | 'audio' | 'email';
        } else if (trimmed.startsWith('DESCRIPTION:')) {
          reminder.description = trimmed.slice(12);
        } else if (trimmed.startsWith('X-WR-ALARMUID:')) {
          reminder.id = trimmed.slice(14);
        }
      }
      
      // Generate ID if not found
      if (!reminder.id) {
        reminder.id = uuidv4();
      }
      
      if (reminder.trigger) {
        reminders.push(reminder as Reminder);
      }
    }
    
    return reminders;
  }

  // Extract event data from iCalendar string
  private parseEventData(icsData: string, calendarId: string, url: string, etag: string): CalendarEvent {
    const lines = icsData.split('\n');
    let event: Partial<CalendarEvent> = { calendarId, url, etag };
    let inEvent = false;
    let isAllDay = false;

    for (const line of lines) {
      const trimmed = line.trim();
      
      if (trimmed === 'BEGIN:VEVENT') {
        inEvent = true;
        continue;
      }
      if (trimmed === 'END:VEVENT') {
        break;
      }
      if (!inEvent) continue;

      if (trimmed.startsWith('UID:')) {
        event.id = trimmed.slice(4);
      } else if (trimmed.startsWith('SUMMARY:')) {
        event.title = trimmed.slice(8);
      } else if (trimmed.startsWith('DESCRIPTION:')) {
        event.description = trimmed.slice(12);
      } else if (trimmed.startsWith('LOCATION:')) {
        event.location = trimmed.slice(9);
      } else if (trimmed.startsWith('DTSTART;VALUE=DATE:')) {
        isAllDay = true;
        const dateStr = trimmed.slice(19);
        event.start = this.parseICalDate(dateStr, true);
      } else if (trimmed.startsWith('DTSTART:')) {
        const dateStr = trimmed.slice(8);
        event.start = this.parseICalDate(dateStr, false);
      } else if (trimmed.startsWith('DTEND;VALUE=DATE:')) {
        const dateStr = trimmed.slice(17);
        event.end = this.parseICalDate(dateStr, true);
      } else if (trimmed.startsWith('DTEND:')) {
        const dateStr = trimmed.slice(6);
        event.end = this.parseICalDate(dateStr, false);
      } else if (trimmed.startsWith('RRULE:')) {
        event.recurrence = trimmed.slice(6);
      }
    }

    event.isAllDay = isAllDay;
    
    // Parse reminders/alarms
    event.reminders = this.parseVAlarms(icsData);
    
    return event as CalendarEvent;
  }

  // Build iCalendar string from event data
  private buildICalEvent(
    event: CreateEventOptions, 
    eventId: string, 
    recurrence?: string,
    reminders?: CreateReminderOptions[]
  ): string {
    const startUTC = this.toUTC(event.start);
    const endUTC = this.toUTC(event.end);
    const startDate = new Date(startUTC);
    const endDate = new Date(endUTC);

    let icsData = `BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Fastmail MCP Server//EN
CALSCALE:GREGORIAN
BEGIN:VEVENT
UID:${eventId}
`;

    if (event.allDay) {
      icsData += `DTSTART;VALUE=DATE:${this.formatICalDate(startDate, true)}
DTEND;VALUE=DATE:${this.formatICalDate(endDate, true)}
`;
    } else {
      icsData += `DTSTART:${this.formatICalDate(startDate)}
DTEND:${this.formatICalDate(endDate)}
`;
    }

    icsData += `SUMMARY:${event.title}
`;

    if (event.description) {
      icsData += `DESCRIPTION:${event.description}\n`;
    }

    if (event.location) {
      icsData += `LOCATION:${event.location}\n`;
    }

    if (recurrence) {
      icsData += `RRULE:${recurrence}\n`;
    }

    if (event.attendees && event.attendees.length > 0) {
      for (const attendee of event.attendees) {
        const attendeeStr = attendee.name
          ? `CN="${attendee.name}":mailto:${attendee.email}`
          : `mailto:${attendee.email}`;
        icsData += `ATTENDEE;${attendeeStr}\n`;
      }
    }

    // Add reminders/alarms
    const alarmsToAdd = reminders || event.reminders || [];
    for (const reminder of alarmsToAdd) {
      const reminderId = uuidv4();
      icsData += this.buildVAlarm(reminder, reminderId) + '\n';
    }

    icsData += `STATUS:CONFIRMED
SEQUENCE:0
END:VEVENT
END:VCALENDAR`;

    return icsData;
  }

  async listCalendars(): Promise<Calendar[]> {
    const calendars = await this.client.getCalendars();
    
    return calendars.map(cal => ({
      id: cal.url,
      name: typeof cal.displayName === 'string' ? cal.displayName : 'Unnamed Calendar',
      description: cal.description,
      color: cal.calendarColor,
      timezone: cal.timezone,
    }));
  }

  async listEvents(
    calendarId?: string,
    startDate?: string,
    endDate?: string
  ): Promise<CalendarEvent[]> {
    const calendars = await this.client.getCalendars();
    let targetCalendars: DAVCalendar[];

    if (calendarId) {
      const cal = calendars.find(c => c.url === calendarId || c.displayName === calendarId);
      if (!cal) throw new Error(`Calendar not found: ${calendarId}`);
      targetCalendars = [cal];
    } else {
      targetCalendars = calendars;
    }

    // Normalize date range to cover full days
    let effectiveStartDate = startDate;
    let effectiveEndDate = endDate;

    if (startDate) {
      // If startDate has no time component (just YYYY-MM-DD), add start of day time
      if (!startDate.includes('T')) {
        effectiveStartDate = `${startDate}T00:00:00`;
      }
    }

    if (endDate) {
      // If endDate has no time component (just YYYY-MM-DD), add end of day time
      if (!endDate.includes('T')) {
        effectiveEndDate = `${endDate}T23:59:59`;
      }
    } else if (startDate && !endDate) {
      // If only startDate provided (single day query), set end to end of that day
      const datePart = startDate.split('T')[0];
      effectiveEndDate = `${datePart}T23:59:59`;
    }

    const timeRange = {
      start: effectiveStartDate ? this.toUTC(effectiveStartDate) : new Date().toISOString(),
      end: effectiveEndDate ? this.toUTC(effectiveEndDate) : new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString(),
    };

    const allEvents: CalendarEvent[] = [];

    for (const calendar of targetCalendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar, timeRange);
        
        for (const obj of objects) {
          if (obj.data && obj.url && obj.etag) {
            const event = this.parseEventData(obj.data, calendar.url, obj.url, obj.etag);
            allEvents.push(event);
          }
        }
      } catch (error) {
        console.error(`Error fetching events from ${calendar.displayName}:`, error);
      }
    }

    // Sort by start date
    return allEvents.sort((a, b) => new Date(a.start).getTime() - new Date(b.start).getTime());
  }

  async getEvent(eventId: string): Promise<CalendarEvent> {
    const calendars = await this.client.getCalendars();
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.url?.includes(eventId) && obj.data && obj.etag) {
            return this.parseEventData(obj.data, calendar.url, obj.url, obj.etag);
          }
        }
      } catch (error) {
        console.error(`Error searching in ${calendar.displayName}:`, error);
      }
    }

    throw new Error(`Event not found: ${eventId}`);
  }

  async createEvent(
    calendarId: string | undefined,
    options: CreateEventOptions
  ): Promise<{ id: string }> {
    const calendars = await this.client.getCalendars();
    let calendar: DAVCalendar;

    if (calendarId) {
      const cal = calendars.find(c => c.url === calendarId || c.displayName === calendarId);
      if (!cal) throw new Error(`Calendar not found: ${calendarId}`);
      calendar = cal;
    } else {
      // Find a proper calendar (not a task calendar)
      calendar = calendars.find(c => 
        c.displayName && 
        !(c.displayName as string).toLowerCase().includes('task') &&
        !(c.displayName as string).toLowerCase().includes('default')
      ) || calendars[0];
      if (!calendar) throw new Error('No calendars found');
    }

    const eventId = uuidv4();
    const icsData = this.buildICalEvent(options, eventId);

    await this.client.createEvent(calendar, icsData, eventId);

    return { id: eventId };
  }

  async updateEvent(
    eventId: string,
    updates: Partial<CreateEventOptions>
  ): Promise<void> {
    const calendars = await this.client.getCalendars();
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.url?.includes(eventId) && obj.data && obj.etag) {
            // Parse existing event
            const existing = this.parseEventData(obj.data, calendar.url, obj.url, obj.etag);
            
            // Merge updates
            const updated: CreateEventOptions = {
              title: updates.title || existing.title,
              start: updates.start || existing.start,
              end: updates.end || existing.end,
              description: updates.description !== undefined ? updates.description : existing.description,
              location: updates.location !== undefined ? updates.location : existing.location,
              allDay: updates.allDay !== undefined ? updates.allDay : existing.isAllDay,
              attendees: updates.attendees || existing.attendees,
            };

            const icsData = this.buildICalEvent(updated, eventId, existing.recurrence);
            
            await this.client.updateEvent(calendar, obj, icsData);
            return;
          }
        }
      } catch (error) {
        console.error(`Error searching in ${calendar.displayName}:`, error);
      }
    }

    throw new Error(`Event not found: ${eventId}`);
  }

  async deleteEvent(eventId: string): Promise<void> {
    const calendars = await this.client.getCalendars();
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.url?.includes(eventId)) {
            await this.client.deleteEvent(obj);
            return;
          }
        }
      } catch (error) {
        console.error(`Error searching in ${calendar.displayName}:`, error);
      }
    }

    throw new Error(`Event not found: ${eventId}`);
  }

  async searchEvents(
    query: string,
    startDate?: string,
    endDate?: string
  ): Promise<CalendarEvent[]> {
    const events = await this.listEvents(undefined, startDate, endDate);
    const lowerQuery = query.toLowerCase();
    
    return events.filter(event => 
      event.title.toLowerCase().includes(lowerQuery) ||
      (event.description && event.description.toLowerCase().includes(lowerQuery)) ||
      (event.location && event.location.toLowerCase().includes(lowerQuery))
    );
  }

  async createRecurringEvent(
    calendarId: string | undefined,
    options: CreateRecurringEventOptions
  ): Promise<{ id: string }> {
    const calendars = await this.client.getCalendars();
    let calendar: DAVCalendar;

    if (calendarId) {
      const cal = calendars.find(c => c.url === calendarId || c.displayName === calendarId);
      if (!cal) throw new Error(`Calendar not found: ${calendarId}`);
      calendar = cal;
    } else {
      // Find a proper calendar (not a task calendar)
      calendar = calendars.find(c =>
        c.displayName &&
        !(c.displayName as string).toLowerCase().includes('task') &&
        !(c.displayName as string).toLowerCase().includes('default')
      ) || calendars[0];
      if (!calendar) throw new Error('No calendars found');
    }

    // Build RRULE
    let rrule = `FREQ=${options.recurrence.toUpperCase()}`;
    
    if (options.recurrenceCount) {
      rrule += `;COUNT=${options.recurrenceCount}`;
    } else if (options.recurrenceUntil) {
      // Convert to UTC for RRULE
      const untilUTC = this.toUTC(options.recurrenceUntil + 'T23:59:59');
      const untilDate = new Date(untilUTC);
      rrule += `;UNTIL=${this.formatICalDate(untilDate)}`;
    }

    const eventId = uuidv4();
    const icsData = this.buildICalEvent(options, eventId, rrule);

    await this.client.createEvent(calendar, icsData, eventId);

    return { id: eventId };
  }

  async addReminder(
    eventId: string,
    options: CreateReminderOptions
  ): Promise<{ id: string }> {
    const calendars = await this.client.getCalendars();
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.url?.includes(eventId) && obj.data && obj.etag) {
            // Parse existing event
            const existing = this.parseEventData(obj.data, calendar.url, obj.url, obj.etag);
            
            // Add new reminder
            const existingReminders = existing.reminders?.map(r => ({
              minutesBefore: r.minutesBefore,
              action: r.action,
              description: r.description,
            })) || [];
            
            const allReminders = [...existingReminders, options];
            
            // Rebuild event with reminders
            const updated: CreateEventOptions = {
              title: existing.title,
              start: existing.start,
              end: existing.end,
              description: existing.description,
              location: existing.location,
              allDay: existing.isAllDay,
              attendees: existing.attendees,
            };

            const icsData = this.buildICalEvent(updated, eventId, existing.recurrence, allReminders);
            
            await this.client.updateEvent(calendar, obj, icsData);
            
            const newReminderId = uuidv4();
            return { id: newReminderId };
          }
        }
      } catch (error) {
        console.error(`Error searching in ${calendar.displayName}:`, error);
      }
    }

    throw new Error(`Event not found: ${eventId}`);
  }

  async removeReminder(eventId: string, reminderId?: string): Promise<void> {
    const calendars = await this.client.getCalendars();
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.url?.includes(eventId) && obj.data && obj.etag) {
            // Parse existing event
            const existing = this.parseEventData(obj.data, calendar.url, obj.url, obj.etag);
            
            // Filter out the reminder
            let remainingReminders: CreateReminderOptions[] = [];
            
            if (reminderId && existing.reminders) {
              remainingReminders = existing.reminders
                .filter(r => r.id !== reminderId)
                .map(r => ({
                  minutesBefore: r.minutesBefore,
                  action: r.action,
                  description: r.description,
                }));
            }
            // If no reminderId, remove all reminders (remainingReminders stays empty)
            
            // Rebuild event
            const updated: CreateEventOptions = {
              title: existing.title,
              start: existing.start,
              end: existing.end,
              description: existing.description,
              location: existing.location,
              allDay: existing.isAllDay,
              attendees: existing.attendees,
            };

            const icsData = this.buildICalEvent(updated, eventId, existing.recurrence, remainingReminders);
            
            await this.client.updateEvent(calendar, obj, icsData);
            return;
          }
        }
      } catch (error) {
        console.error(`Error searching in ${calendar.displayName}:`, error);
      }
    }

    throw new Error(`Event not found: ${eventId}`);
  }

  async listReminders(eventId: string): Promise<Reminder[]> {
    const event = await this.getEvent(eventId);
    return event.reminders || [];
  }

  // Helper to parse organizer from ICS
  private parseOrganizer(icsData: string): { name?: string; email: string } | null {
    const match = icsData.match(/ORGANIZER(?:;CN="?([^":]*)"?)?:mailto:([^\r\n]+)/i);
    if (match) {
      return {
        name: match[1] || undefined,
        email: match[2],
      };
    }
    return null;
  }

  // Helper to parse my attendee status
  private parseMyAttendeeStatus(icsData: string): 'needs-action' | 'accepted' | 'declined' | 'tentative' | null {
    // Look for PARTSTAT in attendee lines
    const attendeeMatch = icsData.match(/ATTENDEE[^:]*PARTSTAT=([^;:\r\n]+)/i);
    if (attendeeMatch) {
      const status = attendeeMatch[1].toLowerCase();
      if (status === 'accepted' || status === 'declined' || status === 'tentative' || status === 'needs-action') {
        return status as 'needs-action' | 'accepted' | 'declined' | 'tentative';
      }
    }
    return 'needs-action';
  }

  async listInvitations(): Promise<CalendarInvitation[]> {
    const calendars = await this.client.getCalendars();
    const invitations: CalendarInvitation[] = [];
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.data) {
            // Check if this event has an organizer (invitation)
            const hasOrganizer = obj.data.includes('ORGANIZER');
            const hasAttendee = obj.data.includes('ATTENDEE');
            
            if (hasOrganizer && hasAttendee) {
              const event = this.parseEventData(obj.data, calendar.url, obj.url || '', obj.etag || '');
              
              // Parse organizer and attendee status
              const organizer = this.parseOrganizer(obj.data);
              const myStatus = this.parseMyAttendeeStatus(obj.data);
              
              if (organizer && myStatus) {
                invitations.push({
                  eventId: event.id,
                  calendarId: calendar.url,
                  title: event.title,
                  organizer,
                  start: event.start,
                  end: event.end,
                  description: event.description,
                  location: event.location,
                  myStatus,
                });
              }
            }
          }
        }
      } catch (error) {
        console.error(`Error fetching invitations from ${calendar.displayName}:`, error);
      }
    }
    
    return invitations;
  }

  async respondToInvitation(
    eventId: string,
    response: 'accept' | 'decline' | 'tentative'
  ): Promise<void> {
    const calendars = await this.client.getCalendars();
    
    const partstatMap = {
      accept: 'ACCEPTED',
      decline: 'DECLINED',
      tentative: 'TENTATIVE',
    };
    
    const newPartstat = partstatMap[response];
    
    for (const calendar of calendars) {
      try {
        const objects = await this.client.fetchCalendarObjects(calendar);
        
        for (const obj of objects) {
          if (obj.url?.includes(eventId) && obj.data && obj.etag) {
            // Update the PARTSTAT in the attendee line
            let updatedIcs = obj.data;
            
            // Replace PARTSTAT value
            updatedIcs = updatedIcs.replace(
              /ATTENDEE([^:]*?)PARTSTAT=[^;:\r\n]+/gi,
              `ATTENDEE$1PARTSTAT=${newPartstat}`
            );
            
            // If no PARTSTAT found, add it
            if (!updatedIcs.includes(`PARTSTAT=${newPartstat}`)) {
              updatedIcs = updatedIcs.replace(
                /ATTENDEE([^:]*):mailto:/gi,
                `ATTENDEE$1;PARTSTAT=${newPartstat}:mailto:`
              );
            }
            
            await this.client.updateEvent(calendar, obj, updatedIcs);
            return;
          }
        }
      } catch (error) {
        console.error(`Error in ${calendar.displayName}:`, error);
      }
    }
    
    throw new NotFoundError('event', eventId);
  }
}
```

### scripts/tools/email.ts

```typescript
import { JMAPClient } from '../jmap-client.js';
import { NotFoundError } from '../errors.js';

export interface Email {
  id: string;
  blobId: string;
  threadId: string;
  mailboxIds: Record<string, boolean>;
  subject: string;
  from: { name: string; email: string }[] | null;
  to: { name: string; email: string }[] | null;
  cc: { name: string; email: string }[] | null;
  receivedAt: string;
  preview: string;
  hasAttachment: boolean;
  keywords: Record<string, boolean>;
}

export interface Mailbox {
  id: string;
  name: string;
  role: string | null;
  totalEmails: number;
  unreadEmails: number;
}

export interface EmailThread {
  id: string;
  emails: Email[];
  subject: string;
  participants: { name: string; email: string }[];
  latestDate: string;
  emailCount: number;
}

export class EmailTools {
  constructor(private client: JMAPClient) {}
  
  async getMailboxes(): Promise<Mailbox[]> {
    const accountId = await this.client.getAccountId();
    
    const response = await this.client.call([
      ['Mailbox/get', { accountId, properties: ['id', 'name', 'role', 'totalEmails', 'unreadEmails'] }, 'a'],
    ]);
    
    const result = response.methodResponses[0][1] as { list: Mailbox[] };
    return result.list;
  }
  
  async getInboxId(): Promise<string> {
    const mailboxes = await this.getMailboxes();
    const inbox = mailboxes.find(m => m.role === 'inbox');
    if (!inbox) throw new Error('Inbox not found');
    return inbox.id;
  }
  
  async listEmails(mailboxId?: string, limit = 20): Promise<Email[]> {
    const accountId = await this.client.getAccountId();
    const targetMailbox = mailboxId || await this.getInboxId();
    
    const response = await this.client.call([
      ['Email/query', {
        accountId,
        filter: { inMailbox: targetMailbox },
        sort: [{ property: 'receivedAt', isAscending: false }],
        limit,
      }, 'a'],
      ['Email/get', {
        accountId,
        '#ids': { resultOf: 'a', name: 'Email/query', path: '/ids' },
        properties: ['id', 'blobId', 'threadId', 'mailboxIds', 'subject', 'from', 'to', 'cc', 'receivedAt', 'preview', 'hasAttachment', 'keywords'],
      }, 'b'],
    ]);
    
    const result = response.methodResponses[1][1] as { list: Email[] };
    return result.list;
  }
  
  async getEmail(emailId: string): Promise<Email & { textBody: string; htmlBody: string }> {
    const accountId = await this.client.getAccountId();
    
    const response = await this.client.call([
      ['Email/get', {
        accountId,
        ids: [emailId],
        properties: ['id', 'blobId', 'threadId', 'mailboxIds', 'subject', 'from', 'to', 'cc', 'receivedAt', 'preview', 'hasAttachment', 'keywords', 'textBody', 'htmlBody', 'bodyValues'],
        fetchTextBodyValues: true,
        fetchHTMLBodyValues: true,
      }, 'a'],
    ]);
    
    const result = response.methodResponses[0][1] as { list: (Email & { textBody: string; htmlBody: string })[] };
    if (result.list.length === 0) throw new Error('Email not found');
    return result.list[0];
  }
  
  async searchEmails(query: string, limit = 20): Promise<Email[]> {
    const accountId = await this.client.getAccountId();
    
    const response = await this.client.call([
      ['Email/query', {
        accountId,
        filter: { text: query },
        sort: [{ property: 'receivedAt', isAscending: false }],
        limit,
      }, 'a'],
      ['Email/get', {
        accountId,
        '#ids': { resultOf: 'a', name: 'Email/query', path: '/ids' },
        properties: ['id', 'blobId', 'threadId', 'mailboxIds', 'subject', 'from', 'to', 'cc', 'receivedAt', 'preview', 'hasAttachment', 'keywords'],
      }, 'b'],
    ]);
    
    const result = response.methodResponses[1][1] as { list: Email[] };
    return result.list;
  }
  
  async sendEmail(options: {
    to: { name?: string; email: string }[];
    cc?: { name?: string; email: string }[];
    bcc?: { name?: string; email: string }[];
    subject: string;
    textBody: string;
    htmlBody?: string;
    inReplyTo?: string;
    references?: string[];
  }): Promise<{ emailId: string; submissionId: string }> {
    const accountId = await this.client.getAccountId();
    
    // Get identity for sending
    const identityResponse = await this.client.call([
      ['Identity/get', { accountId }, 'a'],
    ]);
    
    const identities = (identityResponse.methodResponses[0][1] as { list: { id: string; email: string }[] }).list;
    if (identities.length === 0) throw new Error('No identity found');
    const identityId = identities[0].id;
    
    // Create email
    const emailCreate: Record<string, unknown> = {
      'mailboxIds': {}, // Will be set by submission
      'to': options.to,
      'subject': options.subject,
      'bodyValues': {
        'body': { value: options.textBody, isEncodingProblem: false, isTruncated: false },
      },
      'textBody': [{ partId: 'body', type: 'text/plain' }],
    };
    
    if (options.cc) emailCreate['cc'] = options.cc;
    if (options.bcc) emailCreate['bcc'] = options.bcc;
    if (options.inReplyTo) emailCreate['inReplyTo'] = [options.inReplyTo];
    if (options.references) emailCreate['references'] = options.references;
    
    if (options.htmlBody) {
      emailCreate['bodyValues'] = {
        'textBody': { value: options.textBody, isEncodingProblem: false, isTruncated: false },
        'htmlBody': { value: options.htmlBody, isEncodingProblem: false, isTruncated: false },
      };
      emailCreate['textBody'] = [{ partId: 'textBody', type: 'text/plain' }];
      emailCreate['htmlBody'] = [{ partId: 'htmlBody', type: 'text/html' }];
    }
    
    const response = await this.client.call([
      ['Email/set', {
        accountId,
        create: { 'draft': emailCreate },
      }, 'a'],
      ['EmailSubmission/set', {
        accountId,
        create: {
          'send': {
            identityId,
            emailId: '#draft',
          },
        },
        onSuccessUpdateEmail: {
          '#send': {
            'mailboxIds/drafts': null,
            'mailboxIds/sent': true,
            'keywords/$draft': null,
          },
        },
      }, 'b'],
    ]);
    
    const emailResult = response.methodResponses[0][1] as { created?: { draft: { id: string } } };
    const submissionResult = response.methodResponses[1][1] as { created?: { send: { id: string } } };
    
    return {
      emailId: emailResult.created?.draft?.id || '',
      submissionId: submissionResult.created?.send?.id || '',
    };
  }
  
  async moveToFolder(emailId: string, targetMailboxId: string, sourceMailboxId?: string): Promise<void> {
    const accountId = await this.client.getAccountId();
    
    const patch: Record<string, boolean | null> = {
      [`mailboxIds/${targetMailboxId}`]: true,
    };
    
    const mailboxesToRemove = new Set<string>();
    if (sourceMailboxId) {
      mailboxesToRemove.add(sourceMailboxId);
    } else {
      const currentEmail = await this.getEmail(emailId);
      for (const mailboxId of Object.keys(currentEmail.mailboxIds || {})) {
        if (mailboxId !== targetMailboxId) {
          mailboxesToRemove.add(mailboxId);
        }
      }
    }
    for (const mailboxId of mailboxesToRemove) {
      patch[`mailboxIds/${mailboxId}`] = null;
    }
    
    await this.client.call([
      ['Email/set', {
        accountId,
        update: {
          [emailId]: patch,
        },
      }, 'a'],
    ]);
  }
  
  async setKeywords(emailId: string, keywords: Record<string, boolean>): Promise<void> {
    const accountId = await this.client.getAccountId();
    
    const patch: Record<string, boolean | null> = {};
    for (const [keyword, value] of Object.entries(keywords)) {
      patch[`keywords/${keyword}`] = value || null;
    }
    
    await this.client.call([
      ['Email/set', {
        accountId,
        update: {
          [emailId]: patch,
        },
      }, 'a'],
    ]);
  }
  
  async deleteEmail(emailId: string): Promise<void> {
    // Move to trash
    const mailboxes = await this.getMailboxes();
    const trash = mailboxes.find(m => m.role === 'trash');
    if (!trash) throw new Error('Trash folder not found');
    
    await this.moveToFolder(emailId, trash.id);
  }

  async getThread(emailId: string): Promise<EmailThread> {
    const accountId = await this.client.getAccountId();
    
    // First get the email to find its threadId
    const response = await this.client.call([
      ['Email/get', {
        accountId,
        ids: [emailId],
        properties: ['id', 'threadId'],
      }, 'a'],
    ]);
    
    const emailResult = response.methodResponses[0][1] as { list: { id: string; threadId: string }[] };
    if (emailResult.list.length === 0) {
      throw new NotFoundError('email', emailId);
    }
    
    const threadId = emailResult.list[0].threadId;
    
    // Now get all emails in this thread
    const threadResponse = await this.client.call([
      ['Email/query', {
        accountId,
        filter: { inThread: threadId },
        sort: [{ property: 'receivedAt', isAscending: true }], // Oldest first in thread
      }, 'a'],
      ['Email/get', {
        accountId,
        '#ids': { resultOf: 'a', name: 'Email/query', path: '/ids' },
        properties: ['id', 'blobId', 'threadId', 'mailboxIds', 'subject', 'from', 'to', 'cc', 'receivedAt', 'preview', 'hasAttachment', 'keywords'],
      }, 'b'],
    ]);
    
    const emails = (threadResponse.methodResponses[1][1] as { list: Email[] }).list;
    
    if (emails.length === 0) {
      throw new NotFoundError('thread', threadId);
    }
    
    // Extract unique participants
    const participantMap = new Map<string, { name: string; email: string }>();
    for (const email of emails) {
      const addParticipant = (p: { name: string; email: string } | null) => {
        if (p && !participantMap.has(p.email)) {
          participantMap.set(p.email, p);
        }
      };
      
      email.from?.forEach(addParticipant);
      email.to?.forEach(addParticipant);
      email.cc?.forEach(addParticipant);
    }
    
    return {
      id: threadId,
      emails,
      subject: emails[0].subject,
      participants: Array.from(participantMap.values()),
      latestDate: emails[emails.length - 1].receivedAt,
      emailCount: emails.length,
    };
  }

  async bulkMoveToFolder(
    emailIds: string[],
    targetMailboxId: string,
    sourceMailboxId?: string
  ): Promise<{ succeeded: string[]; failed: { id: string; error: string }[] }> {
    const accountId = await this.client.getAccountId();
    
    // Build update object for all emails
    const update: Record<string, Record<string, boolean | null>> = {};
    
    for (const emailId of emailIds) {
      update[emailId] = {
        [`mailboxIds/${targetMailboxId}`]: true,
      };
      
      if (sourceMailboxId) {
        update[emailId][`mailboxIds/${sourceMailboxId}`] = null;
      }
    }
    
    const response = await this.client.call([
      ['Email/set', {
        accountId,
        update,
      }, 'a'],
    ]);
    
    const result = response.methodResponses[0][1] as {
      updated?: Record<string, unknown>;
      notUpdated?: Record<string, { type: string; description: string }>;
    };
    
    const succeeded = Object.keys(result.updated || {});
    const failed = Object.entries(result.notUpdated || {}).map(([id, err]) => ({
      id,
      error: err.description || err.type,
    }));
    
    return { succeeded, failed };
  }

  async bulkSetKeywords(
    emailIds: string[],
    keywords: Record<string, boolean>
  ): Promise<{ succeeded: string[]; failed: { id: string; error: string }[] }> {
    const accountId = await this.client.getAccountId();
    
    // Build patch for keywords
    const patch: Record<string, boolean | null> = {};
    for (const [keyword, value] of Object.entries(keywords)) {
      patch[`keywords/${keyword}`] = value || null;
    }
    
    // Apply to all emails
    const update: Record<string, Record<string, boolean | null>> = {};
    for (const emailId of emailIds) {
      update[emailId] = { ...patch };
    }
    
    const response = await this.client.call([
      ['Email/set', {
        accountId,
        update,
      }, 'a'],
    ]);
    
    const result = response.methodResponses[0][1] as {
      updated?: Record<string, unknown>;
      notUpdated?: Record<string, { type: string; description: string }>;
    };
    
    const succeeded = Object.keys(result.updated || {});
    const failed = Object.entries(result.notUpdated || {}).map(([id, err]) => ({
      id,
      error: err.description || err.type,
    }));
    
    return { succeeded, failed };
  }

  async bulkDeleteEmails(
    emailIds: string[]
  ): Promise<{ succeeded: string[]; failed: { id: string; error: string }[] }> {
    // Get trash folder
    const mailboxes = await this.getMailboxes();
    const trash = mailboxes.find(m => m.role === 'trash');
    if (!trash) {
      throw new NotFoundError('mailbox', 'Trash');
    }
    
    return this.bulkMoveToFolder(emailIds, trash.id);
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022"],
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "esModuleInterop": true,
    "strict": true,
    "outDir": "dist",
    "rootDir": "scripts",
    "declaration": true,
    "skipLibCheck": true
  },
  "include": ["scripts/**/*"]
}
```

