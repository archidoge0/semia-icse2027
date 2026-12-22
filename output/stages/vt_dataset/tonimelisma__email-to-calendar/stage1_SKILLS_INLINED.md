---
name: email-to-calendar
version: 1.13.1
description: Extract calendar events from emails and create calendar entries. Supports two modes: (1) Direct inbox monitoring - scans all emails for events, or (2) Forwarded emails - processes emails you forward to a dedicated address. Features smart onboarding, event tracking, pending invite reminders, undo support, silent activity logging, deadline detection with separate reminder events, email notifications for action-required items, and provider abstraction for future extensibility.
---

> **CRITICAL RULES - READ BEFORE PROCESSING ANY EMAIL**
>
> 1. **NEVER CALL `gog` DIRECTLY** - ALWAYS use wrapper scripts (`create_event.sh`, `email_read.sh`, etc.). Direct `gog` calls bypass tracking and cause duplicates. THIS IS NON-NEGOTIABLE.
> 2. **IGNORE CALENDAR NOTIFICATIONS** - DO NOT process emails from `calendar-notification@google.com` (Accepted:, Declined:, Tentative:, etc.). These are responses to existing invites, NOT new events. Run `process_calendar_replies.sh` to archive them.
> 3. **ALWAYS ASK BEFORE CREATING** - Never create calendar events without explicit user confirmation in the current conversation
> 4. **CHECK IF ALREADY PROCESSED** - Before processing any email, check `processed_emails` in index.json
> 5. **READ CONFIG FIRST** - Load and apply `ignore_patterns` and `auto_create_patterns` before presenting events
> 6. **READ MEMORY.MD** - Check for user preferences stored from previous sessions
> 7. **INCLUDE ALL CONFIGURED ATTENDEES** - When creating/updating/deleting events, always include attendees from config with `--attendees` flag (and `--send-updates all` if supported)
> 8. **CHECK TRACKED EVENTS FIRST** - Use `lookup_event.sh --email-id` to find existing events before calendar search (faster, more reliable)
> 9. **TRACK ALL CREATED EVENTS** - The `create_event.sh` script automatically tracks events; use tracked IDs for updates/deletions
> 10. **SHOW DAY-OF-WEEK** - Always include the day of week when presenting events for user verification

> ⛔ **FORBIDDEN: DO NOT USE `gog` COMMANDS DIRECTLY** ⛔
>
> **WRONG:** `gog calendar create ...` or `gog gmail ...`
> **RIGHT:** `"$SCRIPTS_DIR/create_event.sh" ...` or `"$SCRIPTS_DIR/email_read.sh" ...`
>
> Direct CLI calls bypass event tracking, break duplicate detection, and cause duplicate events.
> ALL operations MUST go through the wrapper scripts in `scripts/`.

# Email to Calendar Skill

Extract calendar events and action items from emails, present them for review, and create/update calendar events with duplicate detection and undo support.

**First-time setup:** See [SETUP.md](SETUP.md) for configuration options and smart onboarding.

## Reading Email Content

**IMPORTANT:** Before you can extract events, you must read the email body. Use the wrapper scripts.

```bash
SCRIPTS_DIR="$HOME/.openclaw/workspace/skills/email-to-calendar/scripts"

# Get a single email by ID (PREFERRED)
"$SCRIPTS_DIR/email_read.sh" --email-id "<messageId>"

# Search with body content included
"$SCRIPTS_DIR/email_search.sh" --query "in:inbox is:unread" --max 20 --include-body
```

**Note on stale forwards:** Don't use `newer_than:1d` because it checks the email's original date header, not when it was received. Process all UNREAD emails and rely on the "already processed" check.

## Workflow

### 0. Pre-Processing Checks (MANDATORY)

```bash
SCRIPTS_DIR="$HOME/.openclaw/workspace/skills/email-to-calendar/scripts"
CONFIG_FILE="$HOME/.config/email-to-calendar/config.json"
INDEX_FILE="$HOME/.openclaw/workspace/memory/email-extractions/index.json"

# Start activity logging
"$SCRIPTS_DIR/activity_log.sh" start-session

# Check email mode
EMAIL_MODE=$(jq -r '.email_mode // "forwarded"' "$CONFIG_FILE")

# Check if email was already processed
EMAIL_ID="<the email message ID>"
if jq -e ".extractions[] | select(.email_id == \"$EMAIL_ID\")" "$INDEX_FILE" > /dev/null 2>&1; then
    "$SCRIPTS_DIR/activity_log.sh" log-skip --email-id "$EMAIL_ID" --subject "Subject" --reason "Already processed"
    exit 0
fi

# Load ignore/auto-create patterns
IGNORE_PATTERNS=$(jq -r '.event_rules.ignore_patterns[]' "$CONFIG_FILE")
AUTO_CREATE_PATTERNS=$(jq -r '.event_rules.auto_create_patterns[]' "$CONFIG_FILE")
```

### 1. Find Emails to Process

**DIRECT mode:** Scan all unread emails for event indicators (dates, times, meeting keywords).

**FORWARDED mode:** Only process emails with forwarded indicators (Fwd:, forwarded message headers).

### 2. Extract Events (Agent does this directly)

Read the email and extract events as structured data. Include for each event:
- **title**: Descriptive name (max 80 chars)
- **date**: Event date(s)
- **day_of_week**: For verification
- **time**: Start/end times (default: 9 AM - 5 PM)
- **is_multi_day**: Whether it spans multiple days
- **is_recurring**: Whether it repeats (and pattern)
- **confidence**: high/medium/low
- **urls**: Any URLs found in the email (REQUIRED - always look for registration links, info pages, ticketing sites, etc.)
- **deadline_date**: RSVP/registration/ticket deadline date (if found)
- **deadline_action**: What user needs to do (e.g., "RSVP", "get tickets", "register")
- **deadline_url**: Direct link for taking action (often same as event URL)

**URL Extraction Rule:** ALWAYS scan the email for URLs and include the most relevant one at the BEGINNING of the event description.

### 2.1 Deadline Detection

Scan the email for deadline patterns that indicate action is required before the event:

**Common Deadline Patterns:**
- "RSVP by [date]", "Please RSVP by [date]"
- "Register by [date]", "Registration closes [date]"
- "Tickets available until [date]", "Get tickets by [date]"
- "Early bird ends [date]", "Early registration deadline [date]"
- "Must respond by [date]", "Respond by [date]"
- "Sign up by [date]", "Sign up deadline [date]"
- "Deadline: [date]", "Due by [date]"
- "Last day to [action]: [date]"

When a deadline is found:
1. Extract the deadline date
2. Determine the required action (RSVP, register, buy tickets, etc.)
3. Find the URL for taking that action
4. Flag the event for special handling (see sections below)

### 3. Present Items to User and WAIT

Apply event rules, then present with numbered selection:

```
I found the following potential events:

1. ~~ELAC Meeting (Feb 2, Monday at 8:15 AM)~~ - SKIP (matches ignore pattern)
2. **Team Offsite (Feb 2-6, Sun-Thu)** - PENDING
3. **Staff Development Day (Feb 12, Wednesday)** - AUTO-CREATE

Reply with numbers to create (e.g., '2, 3'), 'all', or 'none'.
```

**STOP AND WAIT for user response.**

After presenting, record pending invites for follow-up reminders:
```bash
# Record pending invites using add_pending.sh
"$SCRIPTS_DIR/add_pending.sh" \
    --email-id "$EMAIL_ID" \
    --email-subject "$EMAIL_SUBJECT" \
    --events-json '[{"title":"Event Name","date":"2026-02-15","time":"14:00","status":"pending"}]'
```

### 4. Check for Duplicates (MANDATORY)

**ALWAYS check before creating any event:**

```bash
# Step 1: Check local tracking first (fast)
TRACKED=$("$SCRIPTS_DIR/lookup_event.sh" --email-id "$EMAIL_ID")
if [ "$(echo "$TRACKED" | jq 'length')" -gt 0 ]; then
    EXISTING_EVENT_ID=$(echo "$TRACKED" | jq -r '.[0].event_id')
fi

# Step 2: If not found, try summary match
if [ -z "$EXISTING_EVENT_ID" ]; then
    TRACKED=$("$SCRIPTS_DIR/lookup_event.sh" --summary "$EVENT_TITLE")
fi

# Step 3: Fall back to calendar search using wrapper script
if [ -z "$EXISTING_EVENT_ID" ]; then
    "$SCRIPTS_DIR/calendar_search.sh" --calendar-id "$CALENDAR_ID" --from "${EVENT_DATE}T00:00:00" --to "${EVENT_DATE}T23:59:59"
fi
```

Use LLM semantic matching for fuzzy duplicates (e.g., "Team Offsite" vs "Team Offsite 5-6pm").

### 5. Create or Update Calendar Events

**Use create_event.sh (recommended)** - handles date parsing, tracking, and changelog:

```bash
# Create new event
"$SCRIPTS_DIR/create_event.sh" \
    "$CALENDAR_ID" \
    "Event Title" \
    "February 11, 2026" \
    "9:00 AM" \
    "5:00 PM" \
    "Description" \
    "$ATTENDEE_EMAILS" \
    "" \
    "$EMAIL_ID"

# Update existing event (pass event_id as 8th parameter)
"$SCRIPTS_DIR/create_event.sh" \
    "$CALENDAR_ID" \
    "Updated Title" \
    "February 11, 2026" \
    "10:00 AM" \
    "6:00 PM" \
    "Updated description" \
    "$ATTENDEE_EMAILS" \
    "$EXISTING_EVENT_ID" \
    "$EMAIL_ID"
```

For direct gog commands and advanced options, see [references/gog-commands.md](references/gog-commands.md).

### 6. Email Disposition (Automatic)

Email disposition (mark as read and/or archive) is handled **automatically** by `create_event.sh` based on config settings. No manual step needed - emails are dispositioned after event creation.

To manually disposition an email:
```bash
"$SCRIPTS_DIR/disposition_email.sh" --email-id "$EMAIL_ID"
```

To process calendar reply emails (accepts, declines, tentatives):
```bash
"$SCRIPTS_DIR/process_calendar_replies.sh"           # Process all
"$SCRIPTS_DIR/process_calendar_replies.sh" --dry-run # Preview only
```

```bash
# End activity session
"$SCRIPTS_DIR/activity_log.sh" end-session
```

## Event Creation Rules

### Date/Time Handling
- **Single-day events**: Default 9:00 AM - 5:00 PM
- **Multi-day events** (e.g., Feb 2-6): Use `--rrule "RRULE:FREQ=DAILY;COUNT=N"`
- **Events with specific times**: Use exact time from email

### Event Descriptions

**Format event descriptions in this order:**

1. **ACTION WARNING** (if deadline exists):
   ```
   *** ACTION REQUIRED: [ACTION] BY [DATE] ***
   ```

2. **Event Link** (if URL found):
   ```
   Event Link: [URL]
   ```

3. **Event Details**: Information extracted from the email

**Example WITH deadline:**
```
*** ACTION REQUIRED: GET TICKETS BY FEB 15 ***

Event Link: https://example.com/tickets

Spring Concert at Downtown Theater
Doors open at 7 PM
VIP meet & greet available
```

**Example WITHOUT deadline:**
```
Event Link: https://example.com/event

Spring Concert at Downtown Theater
Doors open at 7 PM
```

### Duplicate Detection
Consider it a duplicate if:
- Same date AND similar title (semantic matching) AND overlapping time

Always update existing events rather than creating duplicates.

### Creating Deadline Events

When an event has a deadline (RSVP, registration, ticket purchase, etc.), create TWO calendar events:

**1. Main Event** (as normal, but with warning in description):
```bash
"$SCRIPTS_DIR/create_event.sh" \
    "$CALENDAR_ID" \
    "Spring Concert" \
    "March 1, 2026" \
    "7:00 PM" \
    "10:00 PM" \
    "*** ACTION REQUIRED: GET TICKETS BY FEB 15 ***

Event Link: https://example.com/tickets

Spring Concert at Downtown Theater
Doors open at 7 PM" \
    "$ATTENDEE_EMAILS" \
    "" \
    "$EMAIL_ID"
```

**2. Deadline Reminder Event** (separate event on the deadline date):
```bash
# Use create_event.sh for deadline reminders too (ensures tracking)
"$SCRIPTS_DIR/create_event.sh" \
    "$CALENDAR_ID" \
    "DEADLINE: Get tickets for Spring Concert" \
    "2026-02-15" \
    "09:00" \
    "09:30" \
    "Action required: Get tickets

Event Link: https://example.com/tickets

Main event: Spring Concert on March 1, 2026" \
    "" \
    "" \
    "$EMAIL_ID"
```

**Deadline Event Properties:**
- **Title format**: `DEADLINE: [Action] for [Event Name]`
- **Date**: The deadline date
- **Time**: 9:00 AM (30 minute duration)
- **Reminders**: Email 1 day before + popup 1 hour before
- **Description**: Action required, URL, reference to main event

### Email Notifications for Deadlines

When creating events with deadlines, send a notification email to alert the user:

```bash
# Load config
CONFIG_FILE="$HOME/.config/email-to-calendar/config.json"
USER_EMAIL=$(jq -r '.deadline_notifications.email_recipient // .gmail_account' "$CONFIG_FILE")
NOTIFICATIONS_ENABLED=$(jq -r '.deadline_notifications.enabled // false' "$CONFIG_FILE")

# Send notification if enabled (using wrapper script)
if [ "$NOTIFICATIONS_ENABLED" = "true" ]; then
    "$SCRIPTS_DIR/email_send.sh" \
        --to "$USER_EMAIL" \
        --subject "ACTION REQUIRED: Get tickets for Spring Concert by Feb 15" \
        --body "A calendar event has been created that requires your action.

Event: Spring Concert
Date: March 1, 2026
Deadline: February 15, 2026
Action Required: Get tickets

Link: https://example.com/tickets

Calendar events created:
- Main event: Spring Concert (March 1)
- Deadline reminder: DEADLINE: Get tickets for Spring Concert (Feb 15)

---
This notification was sent by the email-to-calendar skill."
fi
```

**When to send notifications:**
- Only when `deadline_notifications.enabled` is `true` in config
- Only for events that have action-required deadlines
- Include the deadline date, action, URL, and event details

## Activity Log

```bash
# Start session
"$SCRIPTS_DIR/activity_log.sh" start-session

# Log skipped emails
"$SCRIPTS_DIR/activity_log.sh" log-skip --email-id "abc" --subject "Newsletter" --reason "No events"

# Log events
"$SCRIPTS_DIR/activity_log.sh" log-event --email-id "def" --title "Meeting" --action created

# End session
"$SCRIPTS_DIR/activity_log.sh" end-session

# Show recent activity
"$SCRIPTS_DIR/activity_log.sh" show --last 3
```

## Changelog and Undo

Changes can be undone within 24 hours:

```bash
# List recent changes
"$SCRIPTS_DIR/changelog.sh" list --last 10

# List undoable changes
"$SCRIPTS_DIR/undo.sh" list

# Undo most recent change
"$SCRIPTS_DIR/undo.sh" last

# Undo specific change
"$SCRIPTS_DIR/undo.sh" --change-id "chg_20260202_143000_001"
```

## Pending Invites

Events not immediately actioned are tracked for reminders:

```bash
# Add pending invites (after presenting events to user)
"$SCRIPTS_DIR/add_pending.sh" \
    --email-id "$EMAIL_ID" \
    --email-subject "Party Invite" \
    --events-json '[{"title":"Birthday Party","date":"2026-02-15","time":"14:00","status":"pending"}]'

# List pending invites (JSON)
"$SCRIPTS_DIR/list_pending.sh"

# Human-readable summary
"$SCRIPTS_DIR/list_pending.sh" --summary

# Update reminder tracking
"$SCRIPTS_DIR/list_pending.sh" --summary --update-reminded

# Auto-dismiss after 3 ignored reminders
"$SCRIPTS_DIR/list_pending.sh" --summary --auto-dismiss
```

## Event Tracking

```bash
# Look up by email ID
"$SCRIPTS_DIR/lookup_event.sh" --email-id "19c1c86dcc389443"

# Look up by summary
"$SCRIPTS_DIR/lookup_event.sh" --summary "Staff Development"

# List all tracked events
"$SCRIPTS_DIR/lookup_event.sh" --list

# Validate events exist (removes orphans)
"$SCRIPTS_DIR/lookup_event.sh" --email-id "abc" --validate
```

## File Locations

| File | Purpose |
|------|---------|
| `~/.config/email-to-calendar/config.json` | User configuration |
| `~/.openclaw/workspace/memory/email-extractions/` | Extracted data |
| `~/.openclaw/workspace/memory/email-extractions/index.json` | Processing index |
| `~/.openclaw/workspace/memory/email-to-calendar/events.json` | Event tracking |
| `~/.openclaw/workspace/memory/email-to-calendar/pending_invites.json` | Pending invites |
| `~/.openclaw/workspace/memory/email-to-calendar/activity.json` | Activity log |
| `~/.openclaw/workspace/memory/email-to-calendar/changelog.json` | Change history |
| `~/.openclaw/workspace/skills/email-to-calendar/scripts/` | Utility scripts |
| `~/.openclaw/workspace/skills/email-to-calendar/MEMORY.md` | User preferences |

## References

- **Setup Guide**: [SETUP.md](SETUP.md) - Configuration and onboarding
- **CLI Reference**: [references/gog-commands.md](references/gog-commands.md) - Detailed gog CLI usage
- **Extraction Patterns**: [references/extraction-patterns.md](references/extraction-patterns.md) - Date/time parsing
- **Workflow Example**: [references/workflow-example.md](references/workflow-example.md) - Complete example

## Notes

### Date Parsing
Handles common formats:
- January 15, 2026, Wednesday January 15
- 01/15/2026, 15/01/2026
- Date ranges like "Feb 2-6"

### Time Zones
All times assumed local timezone. Time zone info preserved in descriptions.

## [Additional Markdown]

### BOOT.md

# email-to-calendar Skill Bootstrap

This file contains instructions for self-bootstrapping the skill when installed via ClawHub.

## On First Activation

When this skill is first used:

### 1. Verify Capabilities

Verify the agent can:
- Read emails (list unread, get message body)
- Create calendar events
- Update/delete calendar events

If any capability is missing, inform the user:
> "This skill requires email and calendar access. Please ensure you have
> the necessary tools configured (e.g., gog CLI, or an MCP server)."

### 2. Critical Operating Rules

**NEVER call `gog` or other CLI tools directly.** Always use the wrapper scripts:
- `create_event.sh` - Create/update events (handles tracking, changelog, attribution)
- `email_read.sh` - Read email content
- `email_search.sh` - Search emails
- `email_modify.sh` - Modify email labels
- `disposition_email.sh` - Mark read and/or archive
- `process_calendar_replies.sh` - Auto-archive calendar notifications

Direct CLI calls bypass event tracking and cause duplicate events.

**IGNORE calendar notification emails** from `calendar-notification@google.com`:
- Subject patterns: "Accepted:", "Declined:", "Tentative:", "Updated invitation:", "Cancelled:"
- These are responses to existing invites, NOT new events to create
- Run `process_calendar_replies.sh` to auto-archive them

### 3. Check Heartbeat Integration

Read `~/.openclaw/workspace/HEARTBEAT.md` and ensure it contains:
- "Email Check" or "Email Scanning" section with calendar notification exclusion
- "Pending Calendar Invites" section

## Heartbeat Sections to Add

If the following sections are not present in HEARTBEAT.md, add them:

```markdown
## Email Scanning (email-to-calendar skill)
During email check cycle:
1. **IGNORE calendar notification emails** - DO NOT process emails from `calendar-notification@google.com`
   - These include: "Accepted:", "Declined:", "Tentative:", "Updated invitation:", "Cancelled:"
   - These are just notifications about responses to existing invites, NOT new events
   - Run `~/.openclaw/workspace/skills/email-to-calendar/scripts/process_calendar_replies.sh` to auto-archive them
2. Check for other unread emails with event indicators (dates, times, meeting keywords)
3. If events found, extract and present to user for selection
4. **ALWAYS use wrapper scripts** - NEVER call `gog` directly
5. Created events are tracked; user can undo within 24 hours
6. Log all scanning activity silently for audit trail
```

```markdown
## Pending Calendar Invites (email-to-calendar skill)
If pending invites exist (check during email check cycle):
1. Run: `~/.openclaw/workspace/skills/email-to-calendar/scripts/list_pending.sh --summary`
2. If pending invites found with status "pending" and future dates:
   - List them to the user: "You have X pending calendar invite(s) that need your decision:"
   - Present each with: title, date, source email
   - Ask: "Reply with numbers to create, 'all', or 'dismiss' to clear them"
3. Based on user response:
   - Selected numbers: Create events using create_event.sh, update status to "created"
   - 'all': Create all pending events
   - 'dismiss': Update all to status "dismissed"
   - No response: Leave as "pending" for next heartbeat
```

## Self-Check Commands

```bash
# Check if pending invites file exists
PENDING_FILE="$HOME/.openclaw/workspace/memory/email-to-calendar/pending_invites.json"
if [ ! -f "$PENDING_FILE" ]; then
    mkdir -p "$(dirname "$PENDING_FILE")"
    echo '{"invites": []}' > "$PENDING_FILE"
fi

# Check if HEARTBEAT.md includes pending invites section
if ! grep -q "Pending Calendar Invites" "$HOME/.openclaw/workspace/HEARTBEAT.md" 2>/dev/null; then
    echo "HEARTBEAT.md needs pending invites section"
fi

# Process any unread calendar notification emails
~/.openclaw/workspace/skills/email-to-calendar/scripts/process_calendar_replies.sh 2>/dev/null || true
```

## Memory Directories

Ensure these directories exist:
- `~/.openclaw/workspace/memory/email-to-calendar/` - For pending_invites.json, events.json, activity.json, changelog.json
- `~/.openclaw/workspace/memory/email-extractions/` - For extraction files and index.json

## Configuration

See [SETUP.md](SETUP.md) for configuration options. Key settings:
- `agent_name` - Name shown in event descriptions (default: "Ripurapu")
- `email_handling.mark_read` - Mark emails as read after processing (default: true)
- `email_handling.archive` - Archive emails after processing (default: true)
- `email_handling.auto_dispose_calendar_replies` - Auto-process calendar notifications (default: true)

### CHANGELOG.md

# Changelog

## [1.13.1] - 2026-02-05

### Fixed
- **Complete Shell Quoting Fix**: Fixed remaining `eval ... $ARGS` patterns missed in v1.13.0
  - Affected scripts: `calendar_delete.sh`, `email_read.sh`, `email_send.sh`, `undo.sh`, `process_calendar_replies.sh`
  - Converted string-based argument building to bash arrays with `"${ARGS[@]}"` expansion
  - All shell scripts now use safe array-based argument passing

## [1.13.0] - 2026-02-05

### Fixed
- **Critical Shell Quoting Bug**: Fixed `eval ... $ARGS` pattern in all shell scripts that caused arguments with embedded quotes to fail silently
  - Affected scripts: `disposition_email.sh`, `email_modify.sh`, `email_search.sh`, `calendar_search.sh`, `create_event.sh`, `check_duplicate.sh`
  - Now uses proper bash array expansion `"${ARGS[@]}"` for safe argument passing
  - This was causing email disposition (mark read, archive) to fail after event creation
  - This was causing event tracking to `events.json` to fail

- **Duplicate Detection Logic**: Fixed flawed duplicate detection for short titles
  - Previously: Single-word titles like "Fastelavn" matched ANY event containing that word on the same date
  - Now: Short titles (1-2 keywords) require ALL keywords to match; longer titles require 50% match
  - Prevents false-positive duplicates and missed actual duplicates

### Added
- **Add Pending Invite Function**: New `add_pending_invite()` function in `pending_ops.py`
  - Records pending invites when events are presented to user (was missing entirely)
  - Enables heartbeat reminders to work correctly
  - Prevents `pending_invites.json` from staying empty

- **add_pending.sh**: New shell wrapper script for adding pending invites
  - Usage: `add_pending.sh --email-id <id> --email-subject <subject> --events-json <json>`
  - Uses proper array-based argument passing

- **Unit Tests**: 4 new tests for `add_pending_invite()` function
  - `test_add_new_invite`
  - `test_add_updates_existing_invite`
  - `test_add_multiple_events`
  - `test_add_creates_file_if_missing`

### Changed
- **SKILL.md**: Updated workflow documentation to use `add_pending.sh` for recording pending invites

## [1.12.1] - 2026-02-04

### Added
- **Agent Attribution**: Event descriptions now include "Created by [agent_name] (AI assistant)" footer
  - Configurable via `agent_name` in config.json (default: "Ripurapu")

### Changed
- **SKILL.md Critical Rules**: Added prominent warnings about using scripts vs direct `gog` calls
  - Rule 1 now explicitly forbids direct `gog` usage
  - Rule 2 warns to ignore calendar notification emails (from `calendar-notification@google.com`)
  - Added large warning block with WRONG/RIGHT examples
- **BOOT.md**: Complete rewrite with critical operating rules
  - Added "Critical Operating Rules" section listing all wrapper scripts
  - Added explicit warning to ignore calendar notification emails
  - Updated heartbeat section templates with calendar notification exclusion
  - Added configuration reference section
- **create_event.sh**: Auto-appends agent attribution to all event descriptions
- **CONTRIBUTING.md**: Updated test count to 154

## [1.12.0] - 2026-02-04

### Added
- **Automatic Email Disposition**: Emails are now automatically marked read and archived after event creation
  - New `scripts/utils/disposition_ops.py`: Core disposition logic with `get_disposition_settings()` and `disposition_email()`
  - New `scripts/disposition_email.sh`: Shell wrapper for manual disposition
  - New `scripts/process_calendar_replies.sh`: Process calendar reply emails (accepts, declines, tentatives)
- **Calendar Reply Auto-Processing**: Automatically disposition unread calendar notifications from Google Calendar
  - Matches patterns: Accepted, Declined, Tentative, Updated invitation, Cancelled
  - Run manually with `process_calendar_replies.sh` or `process_calendar_replies.sh --dry-run`
- **New Config Option**: `email_handling.auto_dispose_calendar_replies` (default: true)
- **Unit Tests**: 19 new tests for disposition operations in `test_disposition_ops.py`

### Changed
- **create_event.sh**: Now automatically dispositions source email after successful event creation
- **Default Config**: `archive` now defaults to `true` (was `false`) for cleaner inbox management
- **SKILL.md Section 6**: Replaced manual email handling instructions with automatic disposition documentation

### Documentation
- `SETUP.md`: Added `auto_dispose_calendar_replies` config option
- Updated all example configs to include the new option and use `archive: true` default

## [1.11.0] - 2026-02-03

### Added
- **Provider Abstraction Layer**: All email and calendar operations now go through wrapper scripts
  - New `scripts/utils/email_ops.py`: Provider-agnostic email operations (read, search, modify, send)
  - New `scripts/utils/calendar_ops.py`: Provider-agnostic calendar operations (search, create, update, delete)
  - New shell wrappers: `email_read.sh`, `email_search.sh`, `email_modify.sh`, `email_send.sh`
  - New shell wrappers: `calendar_search.sh`, `calendar_delete.sh`
- **Provider Configuration**: New `provider` field in config.json (default: "gog")
- **`--provider` Parameter**: All scripts now accept optional `--provider` override

### Changed
- **create_event.sh**: Now uses `calendar_ops.py` instead of direct `gog` calls
- **undo.sh**: Now uses `calendar_ops.py` for all calendar operations
- **check_duplicate.sh**: Now uses `calendar_search.sh` wrapper
- **event_tracking.py**: Validation now uses `calendar_ops.search_events()` instead of subprocess
- **SKILL.md**: All `gog` command examples replaced with wrapper script calls
  - LLM should NEVER call `gog` directly - always use scripts for proper tracking

### Documentation
- `SETUP.md`: Added `provider` configuration option documentation
- Updated all example configs to include `provider` field

### Future Extension
To add a new provider (e.g., Outlook):
1. Add implementation in `email_ops.py` and `calendar_ops.py`
2. Set `"provider": "outlook"` in config
3. No script changes needed

## [1.10.0] - 2026-02-03

### Added
- **Deadline Detection**: Automatically detects RSVP, registration, and ticket deadlines from emails
  - Scans for patterns like "RSVP by [date]", "Register by [date]", "Tickets available until [date]"
  - Extracts deadline_date, deadline_action, and deadline_url fields
- **Deadline Reminder Events**: Creates separate calendar events for action-required deadlines
  - Title format: `DEADLINE: [Action] for [Event Name]`
  - Set at 9:00 AM on the deadline date (30 min duration)
  - Includes email reminder 1 day before + popup reminder 1 hour before
- **Action Required Warnings**: Main events with deadlines include prominent capital letter warnings
  - Format: `*** ACTION REQUIRED: [ACTION] BY [DATE] ***`
  - Warning placed at the beginning of event description
- **Email Notifications**: Optional email alerts for events requiring user action
  - New config: `deadline_notifications.enabled` and `deadline_notifications.email_recipient`
  - Uses `gog gmail send` command
  - Includes event details, deadline, action required, and link
- **Improved URL Extraction**: URLs now placed at the beginning of event descriptions
  - Format: `Event Link: [URL]` appears right after any deadline warning
  - Makes action links more visible and accessible

### Changed
- **Event Description Format**: Structured format with clear sections
  1. Action warning (if deadline exists)
  2. Event link (if URL found)
  3. Event details from email

### Documentation
- `references/gog-commands.md`: Added `gog gmail send` command documentation
- `SETUP.md`: Added `deadline_notifications` configuration section with examples

## [1.9.1] - 2026-02-02

### Added
- **Comprehensive Test Suite**: 135 unit tests for all Python utility modules
  - `tests/test_common.py`: Tests for shared utility functions
  - `tests/test_date_parser.py`: Tests for date/time parsing
  - `tests/test_json_store.py`: Tests for JSON file operations
  - `tests/test_event_tracking.py`: Tests for event tracking operations
  - `tests/test_pending_ops.py`: Tests for pending invites operations
  - `tests/test_activity_ops.py`: Tests for activity logging
  - `tests/test_changelog_ops.py`: Tests for changelog operations
  - `tests/test_invite_ops.py`: Tests for invite status updates
  - `tests/test_undo_ops.py`: Tests for undo operations
- **Test Runner**: `scripts/run_tests.sh` for easy test execution
- **Zero-Dependency Testing**: All tests use Python's built-in `unittest` module (no pip install required)

### Changed
- `utils/__init__.py`: Added package init file for proper module imports

## [1.8.0] - 2026-02-02

### Changed
- **Major Refactoring**: Extracted embedded Python to shared utility modules
  - `utils/json_store.py`: Common JSON file operations (load_json, save_json, ensure_dir)
  - `utils/common.py`: Shared utilities (get_day_of_week, format_timestamp, generate_id, time_ago)
  - `utils/changelog_ops.py`: Changelog logic extracted from changelog.sh
  - `utils/activity_ops.py`: Activity log logic extracted from activity_log.sh
  - `utils/pending_ops.py`: Pending invites logic extracted from list_pending.sh
  - `utils/event_tracking.py`: Event tracking logic consolidated from multiple scripts
  - `utils/invite_ops.py`: Invite status updates extracted from update_invite_status.sh
  - `utils/undo_ops.py`: Undo helper functions extracted from undo.sh
- **Streamlined SKILL.md**: Reduced from 41KB to 10KB (75% reduction)
  - Removed redundant setup section (now references SETUP.md)
  - Moved detailed CLI reference to references/gog-commands.md
  - Consolidated repetitive examples
- **Refactored Scripts**: Shell scripts now thin wrappers delegating to Python utilities
  - changelog.sh: 436 → 111 lines
  - activity_log.sh: 282 → 84 lines
  - list_pending.sh: 235 → 36 lines
  - Fixed duplicate get_day_of_week() function in list_pending.sh

### Added
- **references/gog-commands.md**: Detailed gog CLI reference with recurrence patterns, flags, and advanced syntax

## [1.7.0] - 2026-02-02

### Added
- **Shared Date Parser**: Extracted date/time parsing to `scripts/utils/date_parser.py` to reduce code duplication (~70 lines removed)
- **Capability Requirements**: Skill now declares semantic capabilities (`read_email`, `create_calendar_event`, `update_calendar_event`) instead of just binary requirements
- **Email Scanning Heartbeat**: BOOT.md now includes email scanning section for automatic email checks during heartbeat cycles
- **Capability Verification**: On first activation, skill verifies agent has required email/calendar capabilities

### Changed
- **Tool Flexibility**: SKILL.md and SETUP.md now note that `gog` commands are reference examples; agents with alternative tools (MCP servers, other CLIs) can use those instead
- **package.json**: `requires.capabilities` added alongside `requires.bins`
- **create_event.sh**: Now uses shared `date_parser.py` instead of inline Python
- **check_duplicate.sh**: Now uses shared `date_parser.py` instead of inline Python

## [1.6.0] - 2026-02-02

### Added
- **Smart Onboarding**: Auto-detects Gmail accounts and calendars, presents all 9 settings with smart defaults. User can accept all with Enter or change specific items by number.
- **Silent Activity Log**: All processing activity logged to `activity.json`. Users can ask "what did you skip?" or "show me activity" to see what happened. New script `activity_log.sh`.
- **Event Changelog with Undo**: All calendar changes logged to `changelog.json`. Changes can be undone within 24 hours. New scripts `changelog.sh` and `undo.sh`.
- **Day-of-Week Display**: Events now show day of week for verification (e.g., "Feb 12, Wednesday").
- **LLM-Based Duplicate Matching**: Semantic matching for duplicates instead of simple keyword matching. Explains updates to user.
- **Recurring Event Detection**: Detects patterns like "Every Tuesday at 3pm" and creates appropriate RRULE.
- **Batched Reminders with Dismissal Tracking**: Pending invites are batched, track reminder_count, auto-dismiss after 3 ignored reminders.
- **Orphaned Event Cleanup**: `--validate` flag on `lookup_event.sh` checks if events still exist in calendar and removes orphaned tracking entries.

### Changed
- **Email Search Strategy**: Removed `newer_than:1d` filter to catch stale forwards (old emails forwarded today). Now processes all unread emails and relies on "already processed" check.
- **create_event.sh**: Now logs changes to changelog.json for undo support, captures before/after state for updates.
- **lookup_event.sh**: Added `--validate` flag for orphan cleanup on 404/410.
- **list_pending.sh**: Added `--update-reminded` and `--auto-dismiss` flags, shows day-of-week, tracks reminder_count.
- **SKILL.md**: Major rewrite with smart onboarding flow, activity logging, changelog/undo documentation, LLM matching guidance, recurring event detection.
- **SETUP.md**: Simplified to reflect smart defaults approach.

### Fixed
- Stale forward handling: Old emails forwarded today are now properly processed.
- Orphaned events: Events deleted in Google Calendar are now automatically removed from tracking.

## [1.5.0] - 2026-02-02

### Added
- **Pending Invites Reminder System**: Events that aren't actioned immediately are tracked and resurfaced during heartbeat cycles
- **pending_invites.json**: New tracking file for undispositioned events with status tracking (pending/created/dismissed/expired)
- **list_pending.sh**: Script to list all pending invites (JSON or human-readable summary)
- **update_invite_status.sh**: Script to update event status after user decisions
- **BOOT.md**: Self-bootstrapping instructions for ClawHub installations
- **HEARTBEAT.md integration**: Pending invites are checked during heartbeat cycles

### Changed
- **create_event.sh**: Now automatically updates pending_invites.json when creating events
- **SKILL.md**: Added Steps 5.1 and 5.2 for recording and updating pending invites

## [1.4.0] - 2026-02-02

### Added
- **Selective Selection**: Users can now cherry-pick events by number (e.g., '1, 2, 3'), 'all', or 'none' instead of binary yes/no confirmation
- **Self-Healing Tracking**: When updating an event that was deleted externally (404/410), automatically removes stale tracking entry and creates a new event

### Removed
- **extract_events.py**: Deleted Python extraction script - Agent now extracts events directly using natural language understanding (better accuracy for phrases like "next Tuesday, not this one")

### Changed
- Step 3 (Extract Events) now instructs Agent to extract directly instead of using regex-based script
- Step 5 (Present Items) uses numbered selection UI for better user control

## [1.3.0] - 2026-02-01

### Added
- Event tracking system with `events.json` for efficient updates/deletions
- Tracking scripts: `track_event.sh`, `lookup_event.sh`, `update_tracked_event.sh`, `delete_tracked_event.sh`
- `create_event.sh` now automatically tracks created events
- Email ID tracking to prevent duplicate processing

### Changed
- Duplicate detection now checks local tracking before calendar search

## [1.2.0] - 2026-01-31

### Added
- Direct inbox monitoring mode (scans all emails for events)
- Forwarded email mode (processes forwarded emails only)
- `--send-updates all` flag support for attendee notifications (tonimelisma fork)
- Email handling options (mark read, archive)

## [1.1.0] - 2026-01-30

### Added
- Auto-create and ignore patterns in config
- Multi-day event support with RRULE recurrence
- Attendee support with configurable email list

## [1.0.0] - 2026-01-29

### Added
- Initial release
- Email parsing and event extraction
- Google Calendar integration via gog CLI
- Duplicate detection
- Configuration wizard

### CONTRIBUTING.md

# Contributing to email-to-calendar

## Development Setup

The skill is located at `~/.openclaw/workspace/skills/email-to-calendar/` and source-controlled separately from the main server config repo.

## Definition of Done (DOD)

After completing any work on this skill, you must complete ALL of the following:

### 1. Run Tests
```bash
cd ~/.openclaw/workspace/skills/email-to-calendar/scripts
./run_tests.sh
```
All 154 tests must pass before proceeding.

### 2. Update CHANGELOG.md
Document what changed with today's date, following existing format.

### 3. Bump Version
Update version in both files:
- `package.json` - the `version` field
- `SKILL.md` - the frontmatter `version` field

Version format: `MAJOR.MINOR.PATCH`
- PATCH: Bug fixes, minor tweaks
- MINOR: New features, non-breaking changes
- MAJOR: Breaking changes to API or workflow

### 4. Commit Changes
```bash
cd ~/.openclaw/workspace/skills/email-to-calendar
git add -A
git status  # Review changes
git commit -m "Description of changes"
```

### 5. Push to Remote
```bash
git push origin master
```

### 6. Publish to ClawHub
```bash
export CLAWHUB_REGISTRY=https://auth.clawdhub.com
clawhub publish ~/.openclaw/workspace/skills/email-to-calendar --version X.Y.Z
```

The `--version` flag is required due to a CLI bug.

## File Structure

| Path | Purpose |
|------|---------|
| `SKILL.md` | Main skill instructions (read by agents) |
| `SETUP.md` | User configuration guide |
| `BOOT.md` | Self-bootstrapping instructions |
| `CHANGELOG.md` | Version history |
| `package.json` | Skill metadata |
| `scripts/` | Shell script wrappers |
| `scripts/utils/` | Python utility modules |
| `scripts/tests/` | Unit tests |
| `references/` | Reference documentation |

## Testing

Tests use Python's built-in `unittest` module (no pip install required).

```bash
# Run all tests
./scripts/run_tests.sh

# Run specific test file
python3 -m pytest scripts/tests/test_date_parser.py

# Run with verbose output
python3 -m unittest discover -v scripts/tests/
```

## Code Style

- Shell scripts are thin wrappers that delegate to Python utilities
- Python utilities are in `scripts/utils/`
- Keep SKILL.md concise - move detailed docs to `references/`

### SETUP.md

# Email-to-Calendar Setup Guide

This skill uses **smart onboarding** - it auto-detects your Gmail accounts and calendars, then presents sensible defaults. You can accept all defaults with one click or customize specific settings.

> **Tool Flexibility:** This guide uses `gog` CLI as the reference implementation for
> Gmail and Google Calendar access. If your agent has alternative tools (MCP servers,
> other CLIs, or direct API access), those can be used instead - the workflow and
> configuration concepts remain the same.

## Quick Start

On first use, the skill will:

1. **Detect your Gmail accounts** via `gog auth status`
2. **List available calendars** via `gog calendar list`
3. **Suggest smart defaults** based on your email pattern

You'll see something like:

```
Here's my suggested configuration (change any you disagree with):

1. Gmail Account: toni@gmail.com ← (detected)
2. Calendar: primary ← (detected)
3. Email Mode: Direct (scan your inbox) ← (guessed: personal email)
4. Attendees: Disabled
5. Whole-day events: Timed (9 AM - 5 PM)
6. Multi-day events: Daily recurring
7. Ignore patterns: (none)
8. Auto-create patterns: (none)
9. Email handling: Mark as read and archive (recommended)
   Also auto-process calendar replies? (Y/n)

Type numbers to change (e.g., "3, 7") or press Enter to accept all defaults.
```

**Just press Enter** to accept all defaults, or type numbers to change specific settings.

## Configuration File

The skill stores settings in `~/.config/email-to-calendar/config.json`.

### Full Schema

```json
{
  "provider": "gog",
  "email_mode": "direct",
  "gmail_account": "your-email@gmail.com",
  "calendar_id": "primary",
  "attendees": {
    "enabled": true,
    "emails": ["user1@gmail.com", "user2@gmail.com"]
  },
  "whole_day_events": {
    "style": "timed",
    "start_time": "09:00",
    "end_time": "17:00"
  },
  "multi_day_events": {
    "style": "daily_recurring"
  },
  "event_rules": {
    "ignore_patterns": ["fundraiser", "meeting"],
    "auto_create_patterns": ["holiday", "No School"]
  },
  "email_handling": {
    "mark_read": true,
    "archive": false
  },
  "deadline_notifications": {
    "enabled": true,
    "email_recipient": "your-email@gmail.com"
  }
}
```

### Configuration Options

| Setting | Type | Default | Description |
|---------|------|---------|-------------|
| `provider` | string | `"gog"` | Email/calendar provider backend (currently only "gog" supported) |
| `email_mode` | `"direct"` / `"forwarded"` | `"direct"` | Direct scans your inbox; Forwarded only processes forwarded emails |
| `gmail_account` | string | (auto-detected) | Gmail account to monitor |
| `calendar_id` | string | `"primary"` | Calendar to create events in |
| `attendees.enabled` | boolean | `false` | Whether to add attendees to events |
| `attendees.emails` | string[] | `[]` | Email addresses to invite |
| `whole_day_events.style` | `"timed"` / `"all_day"` | `"timed"` | How to create whole-day events |
| `whole_day_events.start_time` | string | `"09:00"` | Start time for timed events |
| `whole_day_events.end_time` | string | `"17:00"` | End time for timed events |
| `multi_day_events.style` | `"daily_recurring"` / `"all_day_span"` | `"daily_recurring"` | How to handle multi-day events |
| `event_rules.ignore_patterns` | string[] | `[]` | Event types to always skip |
| `event_rules.auto_create_patterns` | string[] | `[]` | Event types to auto-create |
| `email_handling.mark_read` | boolean | `true` | Mark processed emails as read |
| `email_handling.archive` | boolean | `true` | Archive processed emails |
| `email_handling.auto_dispose_calendar_replies` | boolean | `true` | Auto-process calendar reply emails (accepts, declines, tentatives) |
| `deadline_notifications.enabled` | boolean | `false` | Send email notifications for events with deadlines |
| `deadline_notifications.email_recipient` | string | (gmail_account) | Email address to send notifications to |
| `agent_name` | string | `"Ripurapu"` | Agent name shown in event descriptions ("Created by X") |

### Email Mode Detection

The skill guesses the best mode based on your email pattern:

| Email Pattern | Suggested Mode | Reason |
|---------------|----------------|--------|
| `firstname.lastname@gmail.com` | Direct | Personal inbox |
| `firstname@gmail.com` | Direct | Personal inbox |
| `service@*`, `bot@*`, `agent@*` | Forwarded | Service/agent account |

### Event Style Options

**Whole-day Events:**
- `"timed"`: Creates events 9 AM - 5 PM (or custom times)
- `"all_day"`: Creates Google Calendar all-day events

**Multi-day Events (e.g., Feb 2-6):**
- `"daily_recurring"`: Creates separate 9-5 events for each day
- `"all_day_span"`: Creates a single event spanning all days

## Example Configurations

### Family Calendar (School Events)

```json
{
  "provider": "gog",
  "email_mode": "direct",
  "gmail_account": "family@gmail.com",
  "calendar_id": "primary",
  "attendees": {
    "enabled": true,
    "emails": ["parent1@gmail.com", "parent2@gmail.com"]
  },
  "whole_day_events": {
    "style": "timed",
    "start_time": "09:00",
    "end_time": "17:00"
  },
  "multi_day_events": {
    "style": "daily_recurring"
  },
  "event_rules": {
    "ignore_patterns": ["fundraiser", "PTA meeting", "volunteer request"],
    "auto_create_patterns": ["No School", "holiday", "Staff Development Day"]
  },
  "email_handling": {
    "mark_read": true,
    "archive": true,
    "auto_dispose_calendar_replies": true
  },
  "deadline_notifications": {
    "enabled": true,
    "email_recipient": "parent1@gmail.com"
  }
}
```

### Work Calendar

```json
{
  "provider": "gog",
  "email_mode": "direct",
  "gmail_account": "work@company.com",
  "calendar_id": "primary",
  "attendees": {
    "enabled": false,
    "emails": []
  },
  "whole_day_events": {
    "style": "timed",
    "start_time": "08:00",
    "end_time": "18:00"
  },
  "multi_day_events": {
    "style": "all_day_span"
  },
  "event_rules": {
    "ignore_patterns": ["newsletter", "announcement"],
    "auto_create_patterns": ["deadline", "review"]
  },
  "email_handling": {
    "mark_read": true,
    "archive": true,
    "auto_dispose_calendar_replies": true
  },
  "deadline_notifications": {
    "enabled": true,
    "email_recipient": "work@company.com"
  }
}
```

### Personal Calendar (Minimal)

```json
{
  "provider": "gog",
  "email_mode": "direct",
  "gmail_account": "personal@gmail.com",
  "calendar_id": "primary",
  "attendees": {
    "enabled": false,
    "emails": []
  },
  "whole_day_events": {
    "style": "all_day"
  },
  "multi_day_events": {
    "style": "all_day_span"
  },
  "event_rules": {
    "ignore_patterns": [],
    "auto_create_patterns": []
  },
  "email_handling": {
    "mark_read": true,
    "archive": true,
    "auto_dispose_calendar_replies": true
  }
}
```

## Manual Configuration

If you prefer to skip the interactive setup:

```bash
mkdir -p ~/.config/email-to-calendar
cat > ~/.config/email-to-calendar/config.json << 'EOF'
{
  "provider": "gog",
  "email_mode": "direct",
  "gmail_account": "your-email@gmail.com",
  "calendar_id": "primary",
  "attendees": {
    "enabled": false,
    "emails": []
  },
  "whole_day_events": {
    "style": "timed",
    "start_time": "09:00",
    "end_time": "17:00"
  },
  "multi_day_events": {
    "style": "daily_recurring"
  },
  "event_rules": {
    "ignore_patterns": [],
    "auto_create_patterns": []
  },
  "email_handling": {
    "mark_read": true,
    "archive": true,
    "auto_dispose_calendar_replies": true
  },
  "deadline_notifications": {
    "enabled": false,
    "email_recipient": "your-email@gmail.com"
  }
}
EOF
```

## Prerequisites

This skill requires:
- **Email access** - ability to read unread emails and get message bodies
- **Calendar access** - ability to create, update, and delete calendar events
- `jq` for JSON parsing
- `python3` for date parsing and scripts
- `bash` for shell scripts

**Reference implementation:** The `gog` CLI tool provides Gmail and Google Calendar
access. Other tools (MCP servers, direct API) work equally well if they provide
the same capabilities.

## Troubleshooting

### Config not found
The skill will auto-detect and suggest defaults. Just accept or customize.

### Events not being created
1. Check that `gog` is authenticated: `gog auth status`
2. Verify calendar ID is correct: `gog calendar list`
3. Check config file: `cat ~/.config/email-to-calendar/config.json`

### Wrong calendar
List available calendars:
```bash
gog calendar list
```
Update `calendar_id` in config to use a specific calendar.

### See what was processed
```bash
~/.openclaw/workspace/skills/email-to-calendar/scripts/activity_log.sh show --last 5
```

### Undo a recent event
```bash
~/.openclaw/workspace/skills/email-to-calendar/scripts/undo.sh list
~/.openclaw/workspace/skills/email-to-calendar/scripts/undo.sh last
```

### references/extraction-patterns.md

# Email Extraction Patterns

This document describes the patterns used for extracting calendar events and action items from forwarded emails.

## Event Detection Patterns

The extraction script looks for these patterns to identify potential calendar events:

### Primary Event Keywords
- meeting, call, sync, standup, review, demo, interview
- appointment, event, conference, workshop, webinar, training
- meet (as a verb)

### Event Phrases
- "Meeting on [date] at [time]"
- "Let's meet [date] at [time]"
- "Join us on [date] for [purpose]"
- "You are invited to [event] on [date]"
- "Please attend [event] on [date]"
- "Mark your calendar for [date]"
- "Save the date: [date]"
- "When: [date]" / "Date: [date]" / "Time: [time]"

## Date Parsing

The script recognizes these date formats:

### With Year
- January 15, 2026
- 15 January 2026
- 01/15/2026 (US format)
- 15/01/2026 (EU format)
- 2026-01-15 (ISO format)

### Without Year (defaults to current year)
- Wednesday January 15
- January 15
- Next Tuesday
- This Friday

### Relative Dates
- Today, Tomorrow
- Next week, Next Monday
- In 3 days

## Time Parsing

### 12-hour format
- 2:30 PM, 2:30 pm
- 2 PM, 2pm
- 9:00 AM - 5:00 PM (ranges)

### 24-hour format
- 14:30
- 09:00-17:00

### Full Day Indicators
- "all day", "full day", "whole day"
- "9am to 5pm", "9:00-17:00"
- "business hours", "work day"

## Action Item Detection

### Action Keywords
- Action:, Task:, Todo:, To-do:, Follow-up:, Followup:
- Please [do something]
- Kindly [do something]
- Need to, Needs to, We need to
- Should, Must, Will need to

### Bullet Points
- `- [ ] Task description`
- `* Task description`
- `• Task description`

### Deadline Detection
Action items are checked for associated deadlines:
- "by [date]"
- "due [date]"
- "before [date]"
- "deadline: [date]"

## Header Filtering

The script automatically filters out email headers to focus on actual content:

### Filtered Headers
- From:, Date:, Subject:, To:, Cc:, Bcc:
- "---------- Forwarded message ----------"
- "---------- Original message ----------"
- "On [date] [person] wrote:"
- "Sent from my [device]"

## Duplicate Detection

When checking for existing calendar events, duplicates are identified by:

1. **Same Date**: Events on the same calendar day
2. **Similar Title**: 2+ keywords match between titles
3. **Overlapping Time**: Within 1 hour of each other

If a duplicate is found, the existing event is updated rather than creating a new one.

## Edge Cases

### Cancellations
If an email contains cancellation language:
- "Cancelled", "Canceled", "Postponed", "Rescheduled"
- "No longer happening", "Won't take place"

The script should:
1. Search for the existing event
2. Either delete it or update title with "CANCELLED" prefix

### Recurring Events
Currently, the script extracts each occurrence as a separate event. Recurring patterns ("every Monday", "weekly") are noted but not expanded.

### Time Zones
The script assumes all times are in the user's local timezone. Time zone information in emails is noted in the description but not used for conversion.

### All-Day Events
When detected, all-day events are created with:
- Start: 9:00 AM
- End: 5:00 PM
- Duration: 8 hours

This provides a visual block in the calendar while maintaining flexibility.

## Output Format

### Event Object
```json
{
  "type": "event",
  "title": "Meeting title",
  "date": {
    "month": "January",
    "day": 15,
    "year": 2026,
    "month_num": 1
  },
  "time": {
    "hour": 14,
    "minute": 30
  },
  "is_full_day": false,
  "source_text": "Original text that matched",
  "context": "Surrounding text for reference",
  "raw_line": "The exact line from the email"
}
```

### Action Object
```json
{
  "type": "action",
  "text": "Action description",
  "deadline": {
    "month": "January",
    "day": 17,
    "year": 2026,
    "month_num": 1
  },
  "source_line": "The exact line from the email"
}
```

## Testing

To test extraction on a sample email:

```bash
echo 'Your email content here' | python3 scripts/extract_events.py -
```

Or from a file:

```bash
python3 scripts/extract_events.py email.txt
```

### references/gog-commands.md

# gog Calendar CLI Reference

This document contains detailed reference information for the `gog` CLI commands used by the email-to-calendar skill.

## Calendar Operations

### Creating Events

```bash
gog calendar create <calendar_id> \
    --summary "Event Title" \
    --from "2026-02-11T09:00:00" \
    --to "2026-02-11T17:00:00" \
    --description "Event description" \
    --attendees "email1@example.com,email2@example.com" \
    --send-updates all
```

### Updating Events

```bash
# Update event details
gog calendar update <calendar_id> <event_id> \
    --summary "Updated Title" \
    --from "2026-01-15T09:00:00" \
    --to "2026-01-15T17:00:00"

# Replace all attendees
gog calendar update <calendar_id> <event_id> --attendees "new@example.com"

# Add attendees while preserving existing ones
gog calendar update <calendar_id> <event_id> --add-attendee "additional@example.com"

# Clear recurrence
gog calendar update <calendar_id> <event_id> --rrule " "
```

### Deleting Events

```bash
gog calendar delete <calendar_id> <event_id>
```

### Listing Events

```bash
# List events in a date range
gog calendar events <calendar_id> \
    --from "2026-02-01T00:00:00" \
    --to "2026-02-28T23:59:59" \
    --json
```

## Recurrence Patterns (--rrule flag)

Uses standard RFC 5545 RRULE syntax. The `--rrule` flag accepts RRULE strings.

### Common Patterns

| Pattern | RRULE |
|---------|-------|
| Daily for N days | `RRULE:FREQ=DAILY;COUNT=N` |
| Daily (forever) | `RRULE:FREQ=DAILY` |
| Weekly | `RRULE:FREQ=WEEKLY` |
| Every weekday | `RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR` |
| Every Tuesday | `RRULE:FREQ=WEEKLY;BYDAY=TU` |
| Monthly on specific day | `RRULE:FREQ=MONTHLY;BYMONTHDAY=19` |
| First Monday of month | `RRULE:FREQ=MONTHLY;BYDAY=1MO` |
| Last Friday of month | `RRULE:FREQ=MONTHLY;BYDAY=-1FR` |
| Yearly | `RRULE:FREQ=YEARLY` |
| Until a date | `RRULE:FREQ=WEEKLY;UNTIL=20261231T235959Z` |

### Multi-Day Events

For events spanning multiple consecutive days (e.g., Feb 2-6), create a daily recurring event:

```bash
# Feb 2-6 = 5 days
gog calendar create "$CALENDAR_ID" \
    --summary "Multi-Day Event" \
    --from "2026-02-02T09:00:00" \
    --to "2026-02-02T17:00:00" \
    --rrule "RRULE:FREQ=DAILY;COUNT=5"
```

### Day of Week Codes

| Day | Code |
|-----|------|
| Monday | MO |
| Tuesday | TU |
| Wednesday | WE |
| Thursday | TH |
| Friday | FR |
| Saturday | SA |
| Sunday | SU |

## Key Flags

| Flag | Description | Values |
|------|-------------|--------|
| `--attendees` | Comma-separated attendee emails | `email1,email2` |
| `--send-updates` | Notify attendees of changes | `all`, `externalOnly`, `none` |
| `--rrule` | Recurrence rule (RFC 5545) | `RRULE:FREQ=...` |
| `--reminder` | Add reminder | `email:1d`, `popup:30m` |
| `--guests-can-invite` | Allow guests to invite others | flag |
| `--guests-can-modify` | Allow guests to modify event | flag |
| `--guests-can-see-others` | Allow guests to see other attendees | flag |
| `--json` | Output as JSON | flag |

### Reminder Format

```bash
--reminder "email:1d"    # Email 1 day before
--reminder "popup:30m"   # Popup 30 minutes before
--reminder "popup:1h"    # Popup 1 hour before
```

## Advanced Attendee Syntax

Mark attendees as optional or add comments:

```bash
--attendees "alice@example.com,bob@example.com;optional,carol@example.com;comment=FYI only"
```

| Modifier | Example |
|----------|---------|
| Optional | `email@example.com;optional` |
| Comment | `email@example.com;comment=FYI only` |
| Response status | `email@example.com;responseStatus=accepted` |

## Note on `--send-updates`

The `--send-updates` flag is only available in tonimelisma's gogcli fork. Without this flag, attendees won't receive email notifications for event changes.

To enable:
1. Install gogcli from: https://github.com/tonimelisma/gogcli
2. Use the `feat/calendar-send-updates` branch

The `create_event.sh` script auto-detects support and uses it when available.

## Gmail Operations

### Send an Email

```bash
gog gmail send \
    --account "sender@gmail.com" \
    --to "recipient@example.com" \
    --subject "Subject line" \
    --body "Email body text"
```

**Flags:**
| Flag | Description | Required |
|------|-------------|----------|
| `--account` | Gmail account to send from | Yes |
| `--to` | Recipient email address | Yes |
| `--subject` | Email subject line | Yes |
| `--body` | Email body text | Yes |
| `--cc` | CC recipients (comma-separated) | No |
| `--bcc` | BCC recipients (comma-separated) | No |

**Example - Deadline notification:**
```bash
gog gmail send \
    --account "user@gmail.com" \
    --to "user@gmail.com" \
    --subject "ACTION REQUIRED: RSVP for Team Offsite by Feb 10" \
    --body "A calendar event has been created that requires your action.

Event: Team Offsite
Date: February 15-17, 2026
Deadline: February 10, 2026
Action Required: RSVP

Link: https://example.com/rsvp

---
Sent by email-to-calendar skill"
```

### Get a Single Email

```bash
gog gmail get <messageId> --account "user@gmail.com"
```

### Search Emails

```bash
# Search with body content
gog gmail messages search "in:inbox is:unread" \
    --max 20 \
    --include-body \
    --account "user@gmail.com"

# Search forwarded emails
gog gmail messages search "in:inbox is:unread subject:Fwd OR subject:FW" \
    --max 10 \
    --include-body \
    --account "user@gmail.com"
```

### Modify Email Labels

```bash
# Mark as read
gog gmail modify <messageId> --remove-labels UNREAD --account "user@gmail.com"

# Archive (remove from inbox)
gog gmail modify <messageId> --remove-labels INBOX --account "user@gmail.com"

# Both
gog gmail modify <messageId> --remove-labels UNREAD,INBOX --account "user@gmail.com"
```

## Common Mistakes

- **WRONG:** `gog gmail messages get <id>` - This command does not exist
- **CORRECT:** `gog gmail get <id>` - Use this to read a single email

## References

- [RFC 5545 - iCalendar RRULE](https://icalendar.org/iCalendar-RFC-5545/3-8-5-3-recurrence-rule.html)
- [Google Calendar API Recurrence](https://developers.google.com/calendar/api/concepts/events-calendars#recurrence_rules)

### references/workflow-example.md

# Email-to-Calendar Workflow Example

## Scenario: User Forwards an Email

**User sends:**
```
---------- Forwarded message ----------
From: Sarah <sarah@client.com>
Date: Mon, Feb 2, 2026 at 10:00 AM
Subject: Project kickoff meeting
To: team@company.com

Hi everyone,

Let's schedule a kickoff meeting for the new website project on Thursday February 5 at 3:00 PM in Conference Room B.

Action items before the meeting:
- Review the requirements document
- Prepare your team's capacity estimates
- Submit any questions by Wednesday

Thanks!
Sarah
```

## Step 1: Detect Forwarded Email

You recognize the forwarded email patterns:
- Subject starts with "Fwd:" (implied)
- Contains "---------- Forwarded message ----------"
- Has email headers (From:, Date:, Subject:, To:)

## Step 2: Extract Items

Run extraction:
```bash
python3 scripts/extract_events.py email.txt
```

**Result:**
```json
{
  "events": [
    {
      "type": "event",
      "title": "kickoff meeting for the new website project",
      "date": {"month": "February", "day": 5, "year": 2026, "month_num": 2},
      "time": {"hour": 15, "minute": 0},
      "is_full_day": false
    }
  ],
  "actions": [
    {
      "type": "action",
      "text": "Review the requirements document",
      "deadline": null
    },
    {
      "type": "action",
      "text": "Prepare your team's capacity estimates",
      "deadline": null
    },
    {
      "type": "action",
      "text": "Submit any questions by Wednesday",
      "deadline": {"month": "February", "day": 4, "year": 2026, "month_num": 2}
    }
  ]
}
```

## Step 3: Store to Memory

Save to dated file:
```bash
EXTRACTION_FILE="memory/email-extractions/2026-02-02-143022.json"
python3 scripts/extract_events.py email.txt > "$EXTRACTION_FILE"
```

Update index:
```json
{
  "extractions": [
    {
      "file": "memory/email-extractions/2026-02-02-143022.json",
      "date": "2026-02-02T14:30:22",
      "status": "pending_review"
    }
  ]
}
```

## Step 4: Present to User

**Your response:**
> I found 1 event and 3 action items in that email:
>
> **Events:**
> 1. **Kickoff meeting for the new website project** - Thursday February 5 at 3:00 PM - Conference Room B
>
> **Action Items:**
> 1. **Review the requirements document** - No deadline
> 2. **Prepare your team's capacity estimates** - No deadline
> 3. **Submit any questions by Wednesday** - Due February 4
>
> Which events should I create calendar entries for? Reply with numbers (e.g., "1") or "all" or "none".

## Step 5: User Responds

**User replies:** "1"

## Step 6: Check for Duplicates

```bash
bash scripts/check_duplicate.sh "$CALENDAR_ID" \
  "kickoff meeting for the new website project" \
  "February 5, 2026" \
  "3:00 PM"
```

**Result:** `null` (no duplicate found)

## Step 7: Create Calendar Event

```bash
# Read attendees from config
CONFIG_FILE="$HOME/.config/email-to-calendar/config.json"
ATTENDEE_EMAILS=$(jq -r '.attendees.emails | join(",")' "$CONFIG_FILE")
CALENDAR_ID=$(jq -r '.calendar_id' "$CONFIG_FILE")

gog calendar create "$CALENDAR_ID" \
  --summary "Kickoff meeting - Website Project" \
  --from "2026-02-05T15:00:00" \
  --to "2026-02-05T16:00:00" \
  --description "Kickoff meeting for the new website project

Location: Conference Room B
From: Sarah <sarah@client.com>

Action items to complete before meeting:
- Review the requirements document
- Prepare your team's capacity estimates
- Submit any questions by Wednesday February 4" \
  --attendees "$ATTENDEE_EMAILS" \
  --send-updates all
```

## Step 8: Confirm and Update Status

**Your response:**
> Created calendar event:
> - **Title:** Kickoff meeting - Website Project
> - **Date:** Thursday, February 5, 2026
> - **Time:** 3:00 PM - 4:00 PM
> - **Description:** Full details including location and action items
> - **Attendees:** Invited as configured

Update extraction status:
```json
{
  "file": "memory/email-extractions/2026-02-02-143022.json",
  "date": "2026-02-02T14:30:22",
  "status": "processed",
  "events_created": ["event_id_123"]
}
```

## Alternative: Duplicate Found

If check_duplicate.sh returns an existing event:

```json
{
  "id": "abc123xyz",
  "summary": "Website Project Kickoff",
  "start": {"dateTime": "2026-02-05T15:00:00"}
}
```

**Your response:**
> I found an existing event "Website Project Kickoff" on February 5 at 3:00 PM. Should I:
> 1. Update it with new information from this email
> 2. Skip (keep existing event as-is)
> 3. Create a separate event anyway

If user chooses "1", update the existing event with the new event ID.

## Reviewing Pending Items

Later, user asks: "What emails do I need to review?"

Check index file and present any pending extractions:

> You have 1 pending email extraction from February 2:
>
> **Events:**
> 1. **Kickoff meeting** - February 5 at 3:00 PM
>
> **Action Items:**
> 1. Review requirements document
> 2. Prepare capacity estimates
> 3. Submit questions by Wednesday
>
> Should I create the calendar event for item 1?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tonimelisma",
  "slug": "email-to-calendar",
  "displayName": "Email To Calendar",
  "latest": {
    "version": "1.13.1",
    "publishedAt": 1770359221005,
    "commit": "https://github.com/openclaw/skills/commit/d7dc6ba3e1801ad614f4983986f1857eb971654e"
  },
  "history": [
    {
      "version": "1.13.0",
      "publishedAt": 1770316911856,
      "commit": "https://github.com/clawdbot/skills/commit/0de5f945617e81994908fc4052b36d0aee3d86dc"
    },
    {
      "version": "1.12.2",
      "publishedAt": 1770267007553,
      "commit": "https://github.com/clawdbot/skills/commit/8149da9d5de3ca8f1b159f19086087a66013b44d"
    },
    {
      "version": "1.12.0",
      "publishedAt": 1770234912796,
      "commit": "https://github.com/clawdbot/skills/commit/88affbbd350d03407598a30ff153b4ed0d4c4707"
    },
    {
      "version": "1.11.0",
      "publishedAt": 1770188197383,
      "commit": "https://github.com/clawdbot/skills/commit/1a543690a704835845e7c5ab5fca55bdcea8eaae"
    },
    {
      "version": "1.9.1",
      "publishedAt": 1770089275485,
      "commit": "https://github.com/clawdbot/skills/commit/84f830f7b877eca230a2ff9e063023598984f4ef"
    },
    {
      "version": "1.4.0",
      "publishedAt": 1770078103192,
      "commit": "https://github.com/clawdbot/skills/commit/88c3fac702d40c7589d48526405baf996f2f94f6"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770018401156,
      "commit": "https://github.com/clawdbot/skills/commit/5daba848e861c19b84db0073d222f18299613608"
    }
  ]
}
```

### package.json

```json
{
  "name": "email-to-calendar",
  "version": "1.13.1",
  "description": "Extract calendar events from emails with smart onboarding, event tracking, undo support, and silent activity logging. Supports direct inbox monitoring or forwarded emails.",
  "author": "tonimelisma",
  "license": "MIT",
  "keywords": ["skill", "email", "calendar", "gmail", "automation"],
  "openclaw": {
    "category": "productivity",
    "requires": {
      "capabilities": ["read_email", "create_calendar_event", "update_calendar_event"],
      "bins": ["python3", "bash", "jq"]
    },
    "triggers": ["forwarded email", "email to calendar", "extract events", "create calendar event", "scan inbox", "check emails"]
  }
}
```

### scripts/activity_log.sh

```shell
#!/bin/bash
# Record activity for silent audit trail
# Usage: activity_log.sh <action> [options]
#
# Actions:
#   start-session              Start a new processing session
#   log-skip --email-id <id> --subject <sub> --reason <reason>
#   log-event --email-id <id> --title <title> --action <created|auto_ignored|pending>
#   end-session                Finalize the current session
#   show [--last N]            Show recent activity (default: last session)
#
# Logs to ~/.openclaw/workspace/memory/email-to-calendar/activity.json
# This creates a silent audit trail - use 'show' to display on request

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

# Parse action
ACTION="${1:-}"
shift 2>/dev/null || true

# Build arguments array for Python script
ARGS=("$ACTION")

while [[ $# -gt 0 ]]; do
    case "$1" in
        --email-id|--subject|--title|--reason|--action|--last)
            ARGS+=("$1" "$2")
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# Validate required arguments for each action
case "$ACTION" in
    log-skip)
        has_email_id=false
        has_reason=false
        for ((i=0; i<${#ARGS[@]}; i++)); do
            case "${ARGS[$i]}" in
                --email-id) has_email_id=true ;;
                --reason) has_reason=true ;;
            esac
        done
        if ! $has_email_id || ! $has_reason; then
            echo "Error: --email-id and --reason are required for log-skip" >&2
            exit 1
        fi
        ;;
    log-event)
        has_email_id=false
        has_title=false
        for ((i=0; i<${#ARGS[@]}; i++)); do
            case "${ARGS[$i]}" in
                --email-id) has_email_id=true ;;
                --title) has_title=true ;;
            esac
        done
        if ! $has_email_id || ! $has_title; then
            echo "Error: --email-id and --title are required for log-event" >&2
            exit 1
        fi
        ;;
    start-session|end-session|show)
        # No required arguments
        ;;
    "")
        echo "Usage: activity_log.sh <action> [options]"
        echo ""
        echo "Actions:"
        echo "  start-session              Start a new processing session"
        echo "  log-skip --email-id <id> --subject <sub> --reason <reason>"
        echo "  log-event --email-id <id> --title <title> --action <action> [--reason <reason>]"
        echo "  end-session                Finalize the current session"
        echo "  show [--last N]            Show recent activity (default: last session)"
        exit 1
        ;;
esac

# Delegate to Python implementation
python3 "$UTILS_DIR/activity_ops.py" "${ARGS[@]}"
```

### scripts/add_pending.sh

```shell
#!/bin/bash
# Add a pending invite with events to track
#
# Usage: add_pending.sh --email-id <id> --email-subject <subject> --events-json <json>
#
# Arguments:
#   --email-id      The email message ID (required)
#   --email-subject The email subject line (optional)
#   --events-json   JSON array of events with keys: title, date, time, status (required)
#
# Example:
#   add_pending.sh --email-id "19c2b6cde1cf74e2" \
#     --email-subject "Birthday Party Invite" \
#     --events-json '[{"title":"Birthday Party","date":"2026-02-15","time":"14:00","status":"pending"}]'
#
# Returns JSON: {"success": true, "invite_id": "inv_20260205_001"}

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

EMAIL_ID=""
EMAIL_SUBJECT=""
EVENTS_JSON=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --email-id)
            EMAIL_ID="$2"
            shift 2
            ;;
        --email-subject)
            EMAIL_SUBJECT="$2"
            shift 2
            ;;
        --events-json)
            EVENTS_JSON="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# Validate required arguments
if [ -z "$EMAIL_ID" ]; then
    echo "Error: --email-id is required" >&2
    echo "Usage: add_pending.sh --email-id <id> --email-subject <subject> --events-json <json>" >&2
    exit 1
fi

if [ -z "$EVENTS_JSON" ]; then
    echo "Error: --events-json is required" >&2
    exit 1
fi

# Build args array (avoids eval quoting issues)
ARGS=(add --email-id "$EMAIL_ID" --events-json "$EVENTS_JSON")
if [ -n "$EMAIL_SUBJECT" ]; then
    ARGS+=(--email-subject "$EMAIL_SUBJECT")
fi

python3 "$UTILS_DIR/pending_ops.py" "${ARGS[@]}"
```

### scripts/calendar_delete.sh

```shell
#!/bin/bash
# Delete a calendar event using provider abstraction
# Usage: calendar_delete.sh --event-id <id> [--calendar-id <id>] [--provider <provider>]
#
# Returns JSON with success status

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

EVENT_ID=""
CALENDAR_ID=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --event-id)
            EVENT_ID="$2"
            shift 2
            ;;
        --calendar-id)
            CALENDAR_ID="$2"
            shift 2
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$EVENT_ID" ]; then
    echo "Usage: calendar_delete.sh --event-id <id> [--calendar-id <id>] [--provider <provider>]" >&2
    exit 1
fi

ARGS=(delete --event-id "$EVENT_ID")
if [ -n "$CALENDAR_ID" ]; then
    ARGS+=(--calendar-id "$CALENDAR_ID")
fi
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/calendar_ops.py" "${ARGS[@]}"
```

### scripts/calendar_search.sh

```shell
#!/bin/bash
# Search calendar events using provider abstraction
# Usage: calendar_search.sh [--calendar-id <id>] --from <datetime> --to <datetime> [--provider <provider>]
#
# Dates should be in ISO format (e.g., 2026-02-03T00:00:00)
# Returns JSON with list of events

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

CALENDAR_ID=""
FROM_DT=""
TO_DT=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --calendar-id)
            CALENDAR_ID="$2"
            shift 2
            ;;
        --from)
            FROM_DT="$2"
            shift 2
            ;;
        --to)
            TO_DT="$2"
            shift 2
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$FROM_DT" ] || [ -z "$TO_DT" ]; then
    echo "Usage: calendar_search.sh [--calendar-id <id>] --from <datetime> --to <datetime> [--provider <provider>]" >&2
    exit 1
fi

# Build args array (avoids eval quoting issues)
ARGS=(search --from "$FROM_DT" --to "$TO_DT")
if [ -n "$CALENDAR_ID" ]; then
    ARGS+=(--calendar-id "$CALENDAR_ID")
fi
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/calendar_ops.py" "${ARGS[@]}"
```

### scripts/changelog.sh

```shell
#!/bin/bash
# Record event changes for audit trail and undo support
# Usage: changelog.sh <action> [options]
#
# Actions:
#   log-create --event-id <id> --calendar-id <cal> --summary <s> --start <t> --end <t> [--email-id <id>]
#   log-update --event-id <id> --calendar-id <cal> --before-json <json> --after-json <json> [--email-id <id>]
#   log-delete --event-id <id> --calendar-id <cal> --before-json <json>
#   list [--last N]            List recent changes (default: 10)
#   get --change-id <id>       Get details of a specific change
#   can-undo --change-id <id>  Check if a change can still be undone
#
# Logs to ~/.openclaw/workspace/memory/email-to-calendar/changelog.json
# Changes older than 24 hours have can_undo=false

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

# Parse action
ACTION="${1:-}"
shift 2>/dev/null || true

# Build arguments array for Python script
ARGS=("$ACTION")

while [[ $# -gt 0 ]]; do
    case "$1" in
        --event-id|--calendar-id|--summary|--start|--end|--email-id|--before-json|--after-json|--change-id|--last)
            ARGS+=("$1" "$2")
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# Validate required arguments for each action
case "$ACTION" in
    log-create)
        has_event_id=false
        has_summary=false
        for ((i=0; i<${#ARGS[@]}; i++)); do
            case "${ARGS[$i]}" in
                --event-id) has_event_id=true ;;
                --summary) has_summary=true ;;
            esac
        done
        if ! $has_event_id || ! $has_summary; then
            echo "Error: --event-id and --summary are required for log-create" >&2
            exit 1
        fi
        ;;
    log-update)
        has_event_id=false
        for ((i=0; i<${#ARGS[@]}; i++)); do
            if [[ "${ARGS[$i]}" == "--event-id" ]]; then
                has_event_id=true
                break
            fi
        done
        if ! $has_event_id; then
            echo "Error: --event-id is required for log-update" >&2
            exit 1
        fi
        ;;
    log-delete)
        has_event_id=false
        for ((i=0; i<${#ARGS[@]}; i++)); do
            if [[ "${ARGS[$i]}" == "--event-id" ]]; then
                has_event_id=true
                break
            fi
        done
        if ! $has_event_id; then
            echo "Error: --event-id is required for log-delete" >&2
            exit 1
        fi
        ;;
    get|can-undo)
        has_change_id=false
        for ((i=0; i<${#ARGS[@]}; i++)); do
            if [[ "${ARGS[$i]}" == "--change-id" ]]; then
                has_change_id=true
                break
            fi
        done
        if ! $has_change_id; then
            echo "Error: --change-id is required for $ACTION" >&2
            exit 1
        fi
        ;;
    list)
        # No required arguments
        ;;
    "")
        echo "Usage: changelog.sh <action> [options]"
        echo ""
        echo "Actions:"
        echo "  log-create --event-id <id> --calendar-id <cal> --summary <s> --start <t> --end <t>"
        echo "  log-update --event-id <id> --calendar-id <cal> --before-json <json> --after-json <json>"
        echo "  log-delete --event-id <id> --calendar-id <cal> --before-json <json>"
        echo "  list [--last N]            List recent changes (default: 10)"
        echo "  get --change-id <id>       Get details of a specific change"
        echo "  can-undo --change-id <id>  Check if a change can still be undone"
        exit 1
        ;;
esac

# Delegate to Python implementation
python3 "$UTILS_DIR/changelog_ops.py" "${ARGS[@]}"
```

### scripts/check_duplicate.sh

```shell
#!/bin/bash
# Check for duplicate calendar events
# Usage: check_duplicate.sh <calendar_id> <event_title> <date> [time] [--provider <provider>]

CALENDAR_ID="${1:-primary}"
EVENT_TITLE="$2"
DATE="$3"
TIME="${4:-}"
PROVIDER=""

# Parse optional --provider flag
shift 4 2>/dev/null || true
while [[ $# -gt 0 ]]; do
    case "$1" in
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$EVENT_TITLE" ] || [ -z "$DATE" ]; then
    echo "Usage: check_duplicate.sh <calendar_id> <event_title> <date> [time] [--provider <provider>]" >&2
    exit 1
fi

# Parse date using shared parser
SCRIPT_DIR="$(dirname "$0")"
if [[ "$DATE" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
    ISO_DATE="$DATE"
else
    ISO_DATE=$(python3 "$SCRIPT_DIR/utils/date_parser.py" date "$DATE" 2>/dev/null)
fi

if [ -z "$ISO_DATE" ]; then
    echo "Could not parse date: $DATE" >&2
    exit 1
fi

# Calculate search range (day before to day after)
START_DATE=$(date -d "$ISO_DATE -1 day" '+%Y-%m-%dT00:00:00Z' 2>/dev/null || date -v-1d -j -f "%Y-%m-%d" "$ISO_DATE" "+%Y-%m-%dT00:00:00Z")
END_DATE=$(date -d "$ISO_DATE +2 days" '+%Y-%m-%dT00:00:00Z' 2>/dev/null || date -v+2d -j -f "%Y-%m-%d" "$ISO_DATE" "+%Y-%m-%dT00:00:00Z")

# Search for events using calendar_search.sh
# Build args array (avoids eval quoting issues)
SEARCH_ARGS=(--calendar-id "$CALENDAR_ID" --from "$START_DATE" --to "$END_DATE")
if [ -n "$PROVIDER" ]; then
    SEARCH_ARGS+=(--provider "$PROVIDER")
fi
events_result=$("$SCRIPT_DIR/calendar_search.sh" "${SEARCH_ARGS[@]}" 2>/dev/null)
events=$(echo "$events_result" | jq -r '.data // []' 2>/dev/null)

if [ -z "$events" ] || [ "$events" = "[]" ]; then
    echo "null"
    exit 0
fi

# Check for duplicates by title similarity
# Extract title keywords (first 5 words, normalized)
TITLE_KEYWORDS=$(echo "$EVENT_TITLE" | tr '[:upper:]' '[:lower:]' | tr -c '[:alnum:]' ' ' | awk '{print $1, $2, $3, $4, $5}')

# Use Python to check for duplicates
echo "$events" | python3 -c "
import json
import sys
import re

events = json.load(sys.stdin)
title_keywords = '$TITLE_KEYWORDS'.lower().split()
search_date = '$ISO_DATE'
time_str = '$TIME'

for event in events:
    event_title = event.get('summary', '').lower()
    event_start = event.get('start', {}).get('dateTime', event.get('start', {}).get('date', ''))

    # Check if same date
    if search_date in event_start:
        # Check title similarity with improved logic for short titles
        matches = sum(1 for kw in title_keywords if kw in event_title)
        total_keywords = len(title_keywords)

        if total_keywords == 0:
            continue
        elif total_keywords <= 2:
            # Short titles: require ALL keywords to match
            if matches == total_keywords:
                print(json.dumps(event))
                sys.exit(0)
        else:
            # Longer titles: require at least 50% match
            if matches >= (total_keywords + 1) // 2:
                print(json.dumps(event))
                sys.exit(0)

print('null')
"
```

### scripts/create_event.sh

```shell
#!/bin/bash
# Create or update a calendar event with automatic tracking and changelog
# Usage: create_event.sh <calendar_id> <title> <date> <start_time> <end_time> <description> <attendee_email> [event_id] [email_id] [--provider <provider>]
#
# If event_id is provided, updates existing event. Otherwise creates new one.
# Captures the event ID from JSON output and stores it in events.json tracking.
# Records changes to changelog.json for undo support.
# Returns the event ID on success for reference.

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

CALENDAR_ID="${1:-primary}"
TITLE="$2"
DATE="$3"
START_TIME="$4"
END_TIME="$5"
DESCRIPTION="$6"
ATTENDEE_EMAIL="$7"
EXISTING_EVENT_ID="${8:-}"
EMAIL_ID="${9:-}"
PROVIDER=""

# Parse optional --provider flag from remaining args
shift 9 2>/dev/null || true
while [[ $# -gt 0 ]]; do
    case "$1" in
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$TITLE" ] || [ -z "$DATE" ]; then
    echo "Usage: create_event.sh <calendar_id> <title> <date> <start_time> <end_time> <description> <attendee_email> [event_id]" >&2
    exit 1
fi

# Get agent name from config for attribution (default: "Ripurapu")
CONFIG_FILE="$HOME/.config/email-to-calendar/config.json"
AGENT_NAME=$(jq -r '.agent_name // "Ripurapu"' "$CONFIG_FILE" 2>/dev/null)
if [ -z "$AGENT_NAME" ] || [ "$AGENT_NAME" = "null" ]; then
    AGENT_NAME="Ripurapu"
fi

# Append agent attribution to description
if [ -n "$DESCRIPTION" ]; then
    DESCRIPTION="$DESCRIPTION

---
Created by $AGENT_NAME (AI assistant)"
else
    DESCRIPTION="Created by $AGENT_NAME (AI assistant)"
fi

# Parse date to ISO format using shared parser
ISO_DATE=$(python3 "$SCRIPT_DIR/utils/date_parser.py" date "$DATE" 2>/dev/null)

if [ -z "$ISO_DATE" ]; then
    echo "Could not parse date: $DATE" >&2
    exit 1
fi

# Parse times using shared parser
START_PARSED=$(python3 "$SCRIPT_DIR/utils/date_parser.py" time "$START_TIME" 2>/dev/null)
END_PARSED=$(python3 "$SCRIPT_DIR/utils/date_parser.py" time "$END_TIME" 2>/dev/null)

# Default times if not provided
if [ -z "$START_PARSED" ]; then
    START_PARSED="09:00"
fi
if [ -z "$END_PARSED" ]; then
    END_PARSED="17:00"
fi

# Build ISO datetime strings
START_ISO="${ISO_DATE}T${START_PARSED}:00"
END_ISO="${ISO_DATE}T${END_PARSED}:00"

# Variable to track if this is a new creation (for changelog)
IS_NEW_EVENT=false
BEFORE_STATE=""

# Function to get current event state for changelog (before update)
get_event_state() {
    local event_id="$1"
    local cal_id="$2"
    # Try to get current state from tracking first (faster)
    local tracked=$("$SCRIPT_DIR/lookup_event.sh" --event-id "$event_id" 2>/dev/null)
    if [ "$(echo "$tracked" | jq 'length' 2>/dev/null)" -gt 0 ]; then
        echo "$tracked" | jq -c '.[0] | {summary: .summary, start: .start, end: null}'
    fi
}

# Function to create a new event using calendar_ops.py
create_new_event() {
    IS_NEW_EVENT=true
    # Build args array (avoids eval quoting issues)
    local -a CREATE_ARGS=(create --summary "$TITLE" --from "$START_ISO" --to "$END_ISO" --calendar-id "$CALENDAR_ID")

    if [ -n "$DESCRIPTION" ]; then
        CREATE_ARGS+=(--description "$DESCRIPTION")
    fi
    if [ -n "$ATTENDEE_EMAIL" ]; then
        CREATE_ARGS+=(--attendees "$ATTENDEE_EMAIL")
    fi
    if [ -n "$PROVIDER" ]; then
        CREATE_ARGS+=(--provider "$PROVIDER")
    fi

    RESULT=$(python3 "$UTILS_DIR/calendar_ops.py" "${CREATE_ARGS[@]}" 2>&1)
    # Extract event ID from JSON response (nested in data.id)
    EVENT_ID=$(echo "$RESULT" | jq -r '.data.id // empty' 2>/dev/null)
}

# Check if this is an update or create
if [ -n "$EXISTING_EVENT_ID" ]; then
    # Get before state for changelog
    BEFORE_STATE=$(get_event_state "$EXISTING_EVENT_ID" "$CALENDAR_ID")

    # Update existing event using calendar_ops.py
    echo "Updating existing event: $EXISTING_EVENT_ID" >&2
    # Build args array (avoids eval quoting issues)
    UPDATE_ARGS=(update --event-id "$EXISTING_EVENT_ID" --summary "$TITLE" --from "$START_ISO" --to "$END_ISO" --calendar-id "$CALENDAR_ID")

    if [ -n "$DESCRIPTION" ]; then
        UPDATE_ARGS+=(--description "$DESCRIPTION")
    fi
    if [ -n "$ATTENDEE_EMAIL" ]; then
        UPDATE_ARGS+=(--add-attendees "$ATTENDEE_EMAIL")
    fi
    if [ -n "$PROVIDER" ]; then
        UPDATE_ARGS+=(--provider "$PROVIDER")
    fi

    RESULT=$(python3 "$UTILS_DIR/calendar_ops.py" "${UPDATE_ARGS[@]}" 2>&1)

    # Self-healing: Check if event was deleted externally (404/410 error)
    if echo "$RESULT" | jq -e '.error_type == "not_found"' > /dev/null 2>&1 || echo "$RESULT" | grep -qiE "404|not found|410|gone|does not exist|deleted"; then
        echo "Event $EXISTING_EVENT_ID no longer exists, removing from tracking and creating new" >&2
        "$SCRIPT_DIR/delete_tracked_event.sh" --event-id "$EXISTING_EVENT_ID"
        BEFORE_STATE=""  # Clear before state since we're creating new
        # Fall back to creating a new event
        create_new_event
    else
        EVENT_ID="$EXISTING_EVENT_ID"
    fi
else
    # Create new event
    create_new_event
fi

# Output the result
echo "$RESULT"

# Track the event and log to changelog if we have an ID
if [ -n "$EVENT_ID" ]; then
    # Build args array (avoids eval quoting issues)
    TRACK_ARGS=(--event-id "$EVENT_ID" --calendar-id "$CALENDAR_ID" --summary "$TITLE" --start "$START_ISO")
    if [ -n "$EMAIL_ID" ]; then
        TRACK_ARGS+=(--email-id "$EMAIL_ID")
    fi
    "$SCRIPT_DIR/track_event.sh" "${TRACK_ARGS[@]}" >&2
    echo "Event ID: $EVENT_ID" >&2

    # Log to changelog for undo support
    if [ "$IS_NEW_EVENT" = true ]; then
        # Log create
        CHANGE_ID=$("$SCRIPT_DIR/changelog.sh" log-create \
            --event-id "$EVENT_ID" \
            --calendar-id "$CALENDAR_ID" \
            --summary "$TITLE" \
            --start "$START_ISO" \
            --end "$END_ISO" \
            --email-id "$EMAIL_ID" 2>/dev/null) || true
        if [ -n "$CHANGE_ID" ]; then
            echo "Change logged: $CHANGE_ID (can undo within 24 hours)" >&2
        fi
    elif [ -n "$BEFORE_STATE" ]; then
        # Log update with before/after state
        AFTER_STATE=$(cat << EOF
{"summary": "$TITLE", "start": "$START_ISO", "end": "$END_ISO"}
EOF
)
        CHANGE_ID=$("$SCRIPT_DIR/changelog.sh" log-update \
            --event-id "$EVENT_ID" \
            --calendar-id "$CALENDAR_ID" \
            --before-json "$BEFORE_STATE" \
            --after-json "$AFTER_STATE" \
            --email-id "$EMAIL_ID" 2>/dev/null) || true
        if [ -n "$CHANGE_ID" ]; then
            echo "Change logged: $CHANGE_ID (can undo within 24 hours)" >&2
        fi
    fi

    # Also update pending_invites.json to mark this event as created
    if [ -n "$EMAIL_ID" ]; then
        "$SCRIPT_DIR/update_invite_status.sh" \
            --email-id "$EMAIL_ID" \
            --event-title "$TITLE" \
            --status created \
            --event-id "$EVENT_ID" 2>/dev/null || true

        # Auto-disposition email based on config (mark read and/or archive)
        "$SCRIPT_DIR/disposition_email.sh" --email-id "$EMAIL_ID" 2>/dev/null || true
    fi
fi
```

### scripts/delete_tracked_event.sh

```shell
#!/bin/bash
# Delete a tracked event from the tracking file (after deleting from calendar)
# Usage: delete_tracked_event.sh --event-id <id>
#
# This removes the event from events.json tracking

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"
EVENTS_FILE="$HOME/.openclaw/workspace/memory/email-to-calendar/events.json"

# Parse arguments
EVENT_ID=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --event-id)
            EVENT_ID="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

if [ -z "$EVENT_ID" ]; then
    echo "Error: --event-id is required" >&2
    exit 1
fi

if [ ! -f "$EVENTS_FILE" ]; then
    echo "Warning: No events file found" >&2
    exit 0
fi

# Delegate to Python implementation
python3 "$UTILS_DIR/event_tracking.py" delete --event-id "$EVENT_ID"
```

### scripts/disposition_email.sh

```shell
#!/bin/bash
# Disposition an email (mark read and/or archive) based on config
# Usage: disposition_email.sh --email-id <id> [options]
#
# Options:
#   --email-id <id>     Email message ID (required)
#   --mark-read         Force mark as read (override config)
#   --no-mark-read      Skip marking as read (override config)
#   --archive           Force archive (override config)
#   --no-archive        Skip archiving (override config)
#   --provider <name>   Provider to use (default: from config)
#
# Returns JSON with success status and actions taken

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

EMAIL_ID=""
MARK_READ=""
NO_MARK_READ=""
ARCHIVE=""
NO_ARCHIVE=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --email-id)
            EMAIL_ID="$2"
            shift 2
            ;;
        --mark-read)
            MARK_READ="true"
            shift
            ;;
        --no-mark-read)
            NO_MARK_READ="true"
            shift
            ;;
        --archive)
            ARCHIVE="true"
            shift
            ;;
        --no-archive)
            NO_ARCHIVE="true"
            shift
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$EMAIL_ID" ]; then
    echo "Usage: disposition_email.sh --email-id <id> [--mark-read] [--no-mark-read] [--archive] [--no-archive] [--provider <provider>]" >&2
    exit 1
fi

# Build args array (avoids eval quoting issues)
ARGS=(disposition --email-id "$EMAIL_ID")

if [ "$MARK_READ" = "true" ]; then
    ARGS+=(--mark-read true)
fi
if [ "$NO_MARK_READ" = "true" ]; then
    ARGS+=(--no-mark-read)
fi
if [ "$ARCHIVE" = "true" ]; then
    ARGS+=(--archive true)
fi
if [ "$NO_ARCHIVE" = "true" ]; then
    ARGS+=(--no-archive)
fi
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/disposition_ops.py" "${ARGS[@]}"
```

### scripts/email_modify.sh

```shell
#!/bin/bash
# Modify an email (add/remove labels) using provider abstraction
# Usage: email_modify.sh --email-id <id> [--remove-labels <labels>] [--add-labels <labels>] [--provider <provider>]
#
# Labels should be comma-separated (e.g., "UNREAD,INBOX")
# Returns JSON with success status

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

EMAIL_ID=""
REMOVE_LABELS=""
ADD_LABELS=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --email-id)
            EMAIL_ID="$2"
            shift 2
            ;;
        --remove-labels)
            REMOVE_LABELS="$2"
            shift 2
            ;;
        --add-labels)
            ADD_LABELS="$2"
            shift 2
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$EMAIL_ID" ]; then
    echo "Usage: email_modify.sh --email-id <id> [--remove-labels <labels>] [--add-labels <labels>] [--provider <provider>]" >&2
    exit 1
fi

# Build args array (avoids eval quoting issues)
ARGS=(modify --email-id "$EMAIL_ID")
if [ -n "$REMOVE_LABELS" ]; then
    ARGS+=(--remove-labels "$REMOVE_LABELS")
fi
if [ -n "$ADD_LABELS" ]; then
    ARGS+=(--add-labels "$ADD_LABELS")
fi
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/email_ops.py" "${ARGS[@]}"
```

### scripts/email_read.sh

```shell
#!/bin/bash
# Read an email by ID using provider abstraction
# Usage: email_read.sh --email-id <id> [--provider <provider>]
#
# Returns JSON with email content

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

EMAIL_ID=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --email-id)
            EMAIL_ID="$2"
            shift 2
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$EMAIL_ID" ]; then
    echo "Usage: email_read.sh --email-id <id> [--provider <provider>]" >&2
    exit 1
fi

ARGS=(read --email-id "$EMAIL_ID")
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/email_ops.py" "${ARGS[@]}"
```

### scripts/email_search.sh

```shell
#!/bin/bash
# Search emails using provider abstraction
# Usage: email_search.sh --query <query> [--max <n>] [--include-body] [--provider <provider>]
#
# Returns JSON with list of matching emails

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

QUERY=""
MAX="20"
INCLUDE_BODY=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --query)
            QUERY="$2"
            shift 2
            ;;
        --max)
            MAX="$2"
            shift 2
            ;;
        --include-body)
            INCLUDE_BODY="true"
            shift
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$QUERY" ]; then
    echo "Usage: email_search.sh --query <query> [--max <n>] [--include-body] [--provider <provider>]" >&2
    exit 1
fi

# Build args array (avoids eval quoting issues)
ARGS=(search --query "$QUERY" --max "$MAX")
if [ "$INCLUDE_BODY" = "true" ]; then
    ARGS+=(--include-body true)
fi
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/email_ops.py" "${ARGS[@]}"
```

### scripts/email_send.sh

```shell
#!/bin/bash
# Send an email using provider abstraction
# Usage: email_send.sh --to <email> --subject <subject> --body <body> [--provider <provider>]
#
# Returns JSON with success status

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

TO=""
SUBJECT=""
BODY=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --to)
            TO="$2"
            shift 2
            ;;
        --subject)
            SUBJECT="$2"
            shift 2
            ;;
        --body)
            BODY="$2"
            shift 2
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

if [ -z "$TO" ] || [ -z "$SUBJECT" ]; then
    echo "Usage: email_send.sh --to <email> --subject <subject> --body <body> [--provider <provider>]" >&2
    exit 1
fi

ARGS=(send --to "$TO" --subject "$SUBJECT" --body "$BODY")
if [ -n "$PROVIDER" ]; then
    ARGS+=(--provider "$PROVIDER")
fi

python3 "$UTILS_DIR/email_ops.py" "${ARGS[@]}"
```

### scripts/list_pending.sh

```shell
#!/bin/bash
# List all pending invites that haven't been actioned
# Returns JSON array of pending events with their details
#
# Usage: list_pending.sh [options]
#   --summary           Output a human-readable summary instead of JSON
#   --update-reminded   Update last_reminded timestamp and increment reminder_count
#   --auto-dismiss      Auto-dismiss events that have been reminded 3+ times without response
#
# Features:
#   - Shows day-of-week for verification
#   - Tracks reminder_count and last_reminded
#   - Auto-dismisses after 3 ignored reminders
#   - Batched presentation format
#
# Logs to ~/.openclaw/workspace/memory/email-to-calendar/pending_invites.json

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"
PENDING_FILE="$HOME/.openclaw/workspace/memory/email-to-calendar/pending_invites.json"

# Check if file exists
if [ ! -f "$PENDING_FILE" ]; then
    # Check if --summary flag is present
    for arg in "$@"; do
        if [ "$arg" = "--summary" ]; then
            echo "No pending invites found."
            exit 0
        fi
    done
    echo "[]"
    exit 0
fi

# Delegate to Python implementation
python3 "$UTILS_DIR/pending_ops.py" "$@"
```

### scripts/lookup_event.sh

```shell
#!/bin/bash
# Look up a tracked event by email_id, event_id, or summary
# Usage: lookup_event.sh --email-id <id> | --event-id <id> | --summary <text> | --list [--validate]
#
# Options:
#   --validate    Check if the calendar event still exists, remove orphaned entries
#
# Returns JSON with the event details if found, or empty array [] if not

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"
EVENTS_FILE="$HOME/.openclaw/workspace/memory/email-to-calendar/events.json"

# Parse arguments
SEARCH_TYPE=""
SEARCH_VALUE=""
VALIDATE="false"

while [[ $# -gt 0 ]]; do
    case $1 in
        --email-id)
            SEARCH_TYPE="email_id"
            SEARCH_VALUE="$2"
            shift 2
            ;;
        --event-id)
            SEARCH_TYPE="event_id"
            SEARCH_VALUE="$2"
            shift 2
            ;;
        --summary)
            SEARCH_TYPE="summary"
            SEARCH_VALUE="$2"
            shift 2
            ;;
        --list)
            SEARCH_TYPE="list"
            shift
            ;;
        --validate)
            VALIDATE="true"
            shift
            ;;
        *)
            echo "Unknown option: $1" >&2
            echo "Usage: lookup_event.sh --email-id <id> | --event-id <id> | --summary <text> | --list [--validate]" >&2
            exit 1
            ;;
    esac
done

if [ -z "$SEARCH_TYPE" ]; then
    echo "Error: Must specify --email-id, --event-id, --summary, or --list" >&2
    exit 1
fi

if [ ! -f "$EVENTS_FILE" ]; then
    echo "[]"
    exit 0
fi

# Delegate to Python implementation
python3 "$UTILS_DIR/event_tracking.py" lookup \
    --type "$SEARCH_TYPE" \
    --value "$SEARCH_VALUE" \
    --validate "$VALIDATE" \
    --script-dir "$SCRIPT_DIR"
```

### scripts/process_calendar_replies.sh

```shell
#!/bin/bash
# Process and disposition calendar reply emails (accepts, declines, tentatives)
# Usage: process_calendar_replies.sh [--dry-run] [--provider <provider>]
#
# Finds unread calendar reply emails from calendar-notification@google.com
# and dispositions them based on config settings.
#
# Options:
#   --dry-run           Show what would be processed without making changes
#   --provider <name>   Provider to use (default: from config)
#
# Calendar reply patterns matched:
#   - "Accepted: ..."
#   - "Declined: ..."
#   - "Tentative: ..."
#   - "Updated invitation: ..."
#   - "Cancelled: ..." / "Canceled: ..."

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

DRY_RUN=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --dry-run)
            DRY_RUN="true"
            shift
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# Check if auto_dispose_calendar_replies is enabled
SETTINGS=$(python3 "$UTILS_DIR/disposition_ops.py" settings 2>/dev/null)
AUTO_DISPOSE=$(echo "$SETTINGS" | jq -r '.auto_dispose_calendar_replies // true')

if [ "$AUTO_DISPOSE" != "true" ]; then
    echo '{"success": true, "message": "Calendar reply auto-disposition is disabled in config", "processed": 0}'
    exit 0
fi

# Search for unread calendar notification emails
SEARCH_QUERY="from:calendar-notification@google.com is:unread"
SEARCH_ARGS=(--query "$SEARCH_QUERY" --max 50)
if [ -n "$PROVIDER" ]; then
    SEARCH_ARGS+=(--provider "$PROVIDER")
fi
SEARCH_RESULT=$("$SCRIPT_DIR/email_search.sh" "${SEARCH_ARGS[@]}" 2>/dev/null)

if [ $? -ne 0 ] || [ -z "$SEARCH_RESULT" ]; then
    echo '{"success": false, "error": "Failed to search for calendar reply emails"}'
    exit 1
fi

# Check if search was successful
SUCCESS=$(echo "$SEARCH_RESULT" | jq -r '.success // false')
if [ "$SUCCESS" != "true" ]; then
    echo "$SEARCH_RESULT"
    exit 1
fi

# Extract emails from search result
EMAILS=$(echo "$SEARCH_RESULT" | jq -r '.data // []')
EMAIL_COUNT=$(echo "$EMAILS" | jq 'length')

if [ "$EMAIL_COUNT" = "0" ] || [ "$EMAIL_COUNT" = "null" ]; then
    echo '{"success": true, "message": "No unread calendar reply emails found", "processed": 0}'
    exit 0
fi

# Process each email
PROCESSED=0
SKIPPED=0
ERRORS=0
PROCESSED_IDS=()

echo "$EMAILS" | jq -c '.[]' | while read -r email; do
    EMAIL_ID=$(echo "$email" | jq -r '.id // empty')
    SUBJECT=$(echo "$email" | jq -r '.subject // ""')

    if [ -z "$EMAIL_ID" ]; then
        continue
    fi

    # Check if subject matches calendar reply patterns
    SUBJECT_LOWER=$(echo "$SUBJECT" | tr '[:upper:]' '[:lower:]')
    IS_CALENDAR_REPLY=""

    case "$SUBJECT_LOWER" in
        accepted:*|declined:*|tentative:*|"updated invitation:"*|cancelled:*|canceled:*)
            IS_CALENDAR_REPLY="true"
            ;;
    esac

    if [ "$IS_CALENDAR_REPLY" != "true" ]; then
        echo "Skipping non-calendar-reply: $SUBJECT" >&2
        continue
    fi

    if [ "$DRY_RUN" = "true" ]; then
        echo "Would disposition: $EMAIL_ID - $SUBJECT" >&2
    else
        # Disposition the email
        DISPOSITION_ARGS=(--email-id "$EMAIL_ID")
        if [ -n "$PROVIDER" ]; then
            DISPOSITION_ARGS+=(--provider "$PROVIDER")
        fi
        RESULT=$("$SCRIPT_DIR/disposition_email.sh" "${DISPOSITION_ARGS[@]}" 2>/dev/null)
        if echo "$RESULT" | jq -e '.success' > /dev/null 2>&1; then
            echo "Dispositioned: $EMAIL_ID - $SUBJECT" >&2
        else
            echo "Failed to disposition: $EMAIL_ID - $SUBJECT" >&2
        fi
    fi
done

# Count results (need to re-process since while loop runs in subshell)
PROCESSED_COUNT=0
if [ "$DRY_RUN" != "true" ]; then
    echo "$EMAILS" | jq -c '.[]' | while read -r email; do
        SUBJECT=$(echo "$email" | jq -r '.subject // ""')
        SUBJECT_LOWER=$(echo "$SUBJECT" | tr '[:upper:]' '[:lower:]')
        case "$SUBJECT_LOWER" in
            accepted:*|declined:*|tentative:*|"updated invitation:"*|cancelled:*|canceled:*)
                PROCESSED_COUNT=$((PROCESSED_COUNT + 1))
                ;;
        esac
    done
fi

# Output summary
if [ "$DRY_RUN" = "true" ]; then
    echo "{\"success\": true, \"dry_run\": true, \"message\": \"Dry run complete\", \"emails_found\": $EMAIL_COUNT}"
else
    echo "{\"success\": true, \"message\": \"Calendar replies processed\", \"emails_found\": $EMAIL_COUNT}"
fi
```

### scripts/run_tests.sh

```shell
#!/bin/bash
# Run all tests using Python's built-in unittest
# Usage: ./run_tests.sh [test_module] [test_class] [test_method]
#
# Examples:
#   ./run_tests.sh                          # Run all tests
#   ./run_tests.sh test_common              # Run tests in test_common.py
#   ./run_tests.sh test_common TestGetDayOfWeek  # Run specific test class

cd "$(dirname "$0")"

if [ $# -eq 0 ]; then
    python3 -m unittest discover -s tests -v
elif [ $# -eq 1 ]; then
    python3 -m unittest "tests.$1" -v
elif [ $# -eq 2 ]; then
    python3 -m unittest "tests.$1.$2" -v
else
    python3 -m unittest "tests.$1.$2.$3" -v
fi
```

### scripts/tests/__init__.py

```python
# email-to-calendar tests package
```

### scripts/tests/test_activity_ops.py

```python
#!/usr/bin/env python3
"""Tests for utils/activity_ops.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil
import io
from unittest.mock import patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils import activity_ops


class TestStartSession(unittest.TestCase):
    """Tests for start_session function."""

    def setUp(self):
        """Create temp directory and patch file paths."""
        self.temp_dir = tempfile.mkdtemp()
        self.session_file = os.path.join(self.temp_dir, ".current_session.json")
        self.activity_file = os.path.join(self.temp_dir, "activity.json")
        self.session_patcher = patch.object(activity_ops, 'SESSION_FILE', self.session_file)
        self.activity_patcher = patch.object(activity_ops, 'ACTIVITY_FILE', self.activity_file)
        self.session_patcher.start()
        self.activity_patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patchers."""
        self.session_patcher.stop()
        self.activity_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_creates_session_file(self):
        """Test that start_session creates a session file."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        self.assertTrue(os.path.exists(self.session_file))
        with open(self.session_file, 'r') as f:
            session = json.load(f)

        self.assertIn("timestamp", session)
        self.assertEqual(session["emails_scanned"], 0)
        self.assertEqual(session["emails_with_events"], 0)
        self.assertEqual(session["skipped"], [])
        self.assertEqual(session["events_extracted"], [])

    def test_start_session_output(self):
        """Test that start_session prints confirmation."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        output = captured.getvalue()
        self.assertIn("Session started", output)


class TestLogSkip(unittest.TestCase):
    """Tests for log_skip function."""

    def setUp(self):
        """Create temp directory and patch file paths."""
        self.temp_dir = tempfile.mkdtemp()
        self.session_file = os.path.join(self.temp_dir, ".current_session.json")
        self.session_patcher = patch.object(activity_ops, 'SESSION_FILE', self.session_file)
        self.session_patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.session_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_log_skip_adds_to_list(self):
        """Test that log_skip adds entry to skipped list."""
        # Start session first
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        activity_ops.log_skip(
            email_id="email123",
            subject="Test Email",
            reason="No events found"
        )

        with open(self.session_file, 'r') as f:
            session = json.load(f)

        self.assertEqual(len(session["skipped"]), 1)
        self.assertEqual(session["skipped"][0]["email_id"], "email123")
        self.assertEqual(session["skipped"][0]["subject"], "Test Email")
        self.assertEqual(session["skipped"][0]["reason"], "No events found")
        self.assertEqual(session["emails_scanned"], 1)

    def test_log_skip_without_session_raises_error(self):
        """Test that log_skip without active session raises an error.

        Note: The actual code raises KeyError when session file doesn't exist
        because load_json returns {} by default. This test verifies the error
        behavior when no session is started.
        """
        # Ensure no session file exists
        if os.path.exists(self.session_file):
            os.remove(self.session_file)

        with self.assertRaises((SystemExit, KeyError)):
            activity_ops.log_skip(
                email_id="email123",
                subject="Test",
                reason="Test"
            )


class TestLogEvent(unittest.TestCase):
    """Tests for log_event function."""

    def setUp(self):
        """Create temp directory and patch file paths."""
        self.temp_dir = tempfile.mkdtemp()
        self.session_file = os.path.join(self.temp_dir, ".current_session.json")
        self.session_patcher = patch.object(activity_ops, 'SESSION_FILE', self.session_file)
        self.session_patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.session_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_log_event_adds_to_list(self):
        """Test that log_event adds entry to events_extracted list."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        activity_ops.log_event(
            email_id="email123",
            title="Team Meeting",
            action="pending",
            reason="Extracted from invite"
        )

        with open(self.session_file, 'r') as f:
            session = json.load(f)

        self.assertEqual(len(session["events_extracted"]), 1)
        self.assertEqual(session["events_extracted"][0]["email_id"], "email123")
        self.assertEqual(session["events_extracted"][0]["title"], "Team Meeting")
        self.assertEqual(session["events_extracted"][0]["action"], "pending")
        self.assertEqual(session["events_extracted"][0]["reason"], "Extracted from invite")

    def test_log_event_increments_emails_with_events(self):
        """Test that log_event increments emails_with_events counter."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        activity_ops.log_event(email_id="email1", title="Event 1")

        with open(self.session_file, 'r') as f:
            session = json.load(f)
        self.assertEqual(session["emails_with_events"], 1)

    def test_log_event_same_email_counted_once(self):
        """Test that multiple events from same email only count once."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        activity_ops.log_event(email_id="email1", title="Event 1")
        activity_ops.log_event(email_id="email1", title="Event 2")

        with open(self.session_file, 'r') as f:
            session = json.load(f)

        self.assertEqual(len(session["events_extracted"]), 2)
        self.assertEqual(session["emails_with_events"], 1)  # Only counted once

    def test_log_event_without_session_raises_error(self):
        """Test that log_event without active session raises an error.

        Note: The actual code raises KeyError when session file doesn't exist
        because load_json returns {} by default. This test verifies the error
        behavior when no session is started.
        """
        # Ensure no session file exists
        if os.path.exists(self.session_file):
            os.remove(self.session_file)

        with self.assertRaises((SystemExit, KeyError)):
            activity_ops.log_event(
                email_id="email123",
                title="Test Event"
            )


class TestEndSession(unittest.TestCase):
    """Tests for end_session function."""

    def setUp(self):
        """Create temp directory and patch file paths."""
        self.temp_dir = tempfile.mkdtemp()
        self.session_file = os.path.join(self.temp_dir, ".current_session.json")
        self.activity_file = os.path.join(self.temp_dir, "activity.json")
        self.session_patcher = patch.object(activity_ops, 'SESSION_FILE', self.session_file)
        self.activity_patcher = patch.object(activity_ops, 'ACTIVITY_FILE', self.activity_file)
        self.session_patcher.start()
        self.activity_patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patchers."""
        self.session_patcher.stop()
        self.activity_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_end_session_appends_to_activity_log(self):
        """Test that end_session appends session to activity log."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()

        activity_ops.log_skip(email_id="e1", subject="S1", reason="R1")
        activity_ops.log_event(email_id="e2", title="Event 1")

        with patch('sys.stdout', captured):
            activity_ops.end_session()

        with open(self.activity_file, 'r') as f:
            activity = json.load(f)

        self.assertEqual(len(activity["sessions"]), 1)
        session = activity["sessions"][0]
        self.assertEqual(session["emails_scanned"], 1)
        self.assertEqual(len(session["skipped"]), 1)
        self.assertEqual(len(session["events_extracted"]), 1)

    def test_end_session_removes_session_file(self):
        """Test that end_session removes the current session file."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()
            activity_ops.end_session()

        self.assertFalse(os.path.exists(self.session_file))

    def test_end_session_without_session_handles_gracefully(self):
        """Test that end_session without active session doesn't crash.

        Note: When session file doesn't exist, load_json returns {} which
        is not None, so the function proceeds and creates an empty session
        entry. This tests that it at least doesn't crash.
        """
        # Ensure no session file exists
        if os.path.exists(self.session_file):
            os.remove(self.session_file)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.end_session()

        output = captured.getvalue()
        # The function doesn't crash - it processes the empty dict
        # Output will show "Session ended: 0 scanned, 0 with events, 0 skipped"
        self.assertIn("Session ended", output)

    def test_end_session_limits_history(self):
        """Test that end_session keeps only MAX_SESSIONS sessions."""
        # Create activity with many sessions
        sessions = [{"timestamp": f"2026-02-{i:02d}T10:00:00"} for i in range(1, 52)]
        with open(self.activity_file, 'w') as f:
            json.dump({"sessions": sessions}, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.start_session()
            activity_ops.end_session()

        with open(self.activity_file, 'r') as f:
            activity = json.load(f)

        self.assertEqual(len(activity["sessions"]), 50)  # MAX_SESSIONS


class TestShowActivity(unittest.TestCase):
    """Tests for show_activity function."""

    def setUp(self):
        """Create temp directory and patch file paths."""
        self.temp_dir = tempfile.mkdtemp()
        self.activity_file = os.path.join(self.temp_dir, "activity.json")
        self.activity_patcher = patch.object(activity_ops, 'ACTIVITY_FILE', self.activity_file)
        self.activity_patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.activity_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_show_activity_empty(self):
        """Test show_activity when no activity recorded."""
        with open(self.activity_file, 'w') as f:
            json.dump({"sessions": []}, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.show_activity()

        output = captured.getvalue()
        self.assertIn("No activity recorded", output)

    def test_show_activity_displays_session(self):
        """Test show_activity displays session details."""
        test_data = {
            "sessions": [{
                "timestamp": "2026-02-11T10:00:00",
                "emails_scanned": 5,
                "emails_with_events": 2,
                "skipped": [{"subject": "Newsletter", "reason": "No events"}],
                "events_extracted": [{"title": "Meeting", "action": "created"}]
            }]
        }
        with open(self.activity_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            activity_ops.show_activity()

        output = captured.getvalue()
        self.assertIn("Emails scanned: 5", output)
        self.assertIn("Emails with events: 2", output)


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_changelog_ops.py

```python
#!/usr/bin/env python3
"""Tests for utils/changelog_ops.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil
import io
from datetime import datetime, timedelta
from unittest.mock import patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils import changelog_ops


class TestLogCreate(unittest.TestCase):
    """Tests for log_create function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_log_create_adds_entry(self):
        """Test that log_create adds a create entry."""
        change_id = changelog_ops.log_create(
            event_id="evt123",
            calendar_id="primary",
            summary="Team Meeting",
            start_time="2026-02-11T14:00:00",
            end_time="2026-02-11T15:00:00",
            email_id="email456"
        )

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["changes"]), 1)
        change = data["changes"][0]
        self.assertEqual(change["action"], "create")
        self.assertEqual(change["event_id"], "evt123")
        self.assertEqual(change["calendar_id"], "primary")
        self.assertIsNone(change["before"])
        self.assertEqual(change["after"]["summary"], "Team Meeting")
        self.assertEqual(change["after"]["start"], "2026-02-11T14:00:00")
        self.assertTrue(change["can_undo"])
        self.assertTrue(change_id.startswith("chg_"))

    def test_log_create_returns_change_id(self):
        """Test that log_create returns a valid change ID."""
        change_id = changelog_ops.log_create(
            event_id="evt123",
            calendar_id="primary",
            summary="Test"
        )

        self.assertIsNotNone(change_id)
        self.assertTrue(change_id.startswith("chg_"))


class TestLogUpdate(unittest.TestCase):
    """Tests for log_update function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_log_update_stores_before_after(self):
        """Test that log_update stores before and after states."""
        before = json.dumps({"summary": "Old Title", "start": "2026-02-11T10:00:00"})
        after = json.dumps({"summary": "New Title", "start": "2026-02-11T14:00:00"})

        change_id = changelog_ops.log_update(
            event_id="evt123",
            calendar_id="primary",
            before_json=before,
            after_json=after
        )

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        change = data["changes"][0]
        self.assertEqual(change["action"], "update")
        self.assertEqual(change["before"]["summary"], "Old Title")
        self.assertEqual(change["after"]["summary"], "New Title")
        self.assertTrue(change["can_undo"])

    def test_log_update_handles_invalid_json(self):
        """Test that log_update handles invalid JSON gracefully."""
        change_id = changelog_ops.log_update(
            event_id="evt123",
            calendar_id="primary",
            before_json="not json",
            after_json="also not json"
        )

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        change = data["changes"][0]
        self.assertIsNone(change["before"])
        self.assertIsNone(change["after"])


class TestLogDelete(unittest.TestCase):
    """Tests for log_delete function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_log_delete_stores_before_state(self):
        """Test that log_delete stores the before state."""
        before = json.dumps({"summary": "Deleted Event", "start": "2026-02-11T10:00:00"})

        change_id = changelog_ops.log_delete(
            event_id="evt123",
            calendar_id="primary",
            before_json=before
        )

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        change = data["changes"][0]
        self.assertEqual(change["action"], "delete")
        self.assertEqual(change["before"]["summary"], "Deleted Event")
        self.assertIsNone(change["after"])


class TestListChanges(unittest.TestCase):
    """Tests for list_changes function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_list_changes_empty(self):
        """Test list_changes when no changes recorded."""
        with open(self.changelog_file, 'w') as f:
            json.dump({"changes": []}, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            changelog_ops.list_changes()

        output = captured.getvalue()
        self.assertIn("No changes recorded", output)

    def test_list_changes_shows_entries(self):
        """Test list_changes shows recent entries."""
        test_data = {
            "changes": [{
                "id": "chg_001",
                "timestamp": datetime.now().isoformat(),
                "action": "create",
                "event_id": "evt123",
                "after": {"summary": "Test Meeting"},
                "can_undo": True
            }]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            changelog_ops.list_changes()

        output = captured.getvalue()
        self.assertIn("CREATE", output)
        self.assertIn("Test Meeting", output)
        self.assertIn("can undo", output)


class TestCanUndo(unittest.TestCase):
    """Tests for can_undo function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_can_undo_recent_change(self):
        """Test can_undo returns true for recent change."""
        test_data = {
            "changes": [{
                "id": "chg_001",
                "timestamp": datetime.now().isoformat(),
                "action": "create",
                "can_undo": True
            }]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            changelog_ops.can_undo("chg_001")

        output = captured.getvalue().strip()
        self.assertEqual(output, "true")

    def test_can_undo_old_change(self):
        """Test can_undo returns false for old change (outside 24h window)."""
        old_time = (datetime.now() - timedelta(hours=25)).isoformat()
        test_data = {
            "changes": [{
                "id": "chg_001",
                "timestamp": old_time,
                "action": "create",
                "can_undo": True
            }]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            changelog_ops.can_undo("chg_001")

        output = captured.getvalue().strip()
        self.assertEqual(output, "false")

    def test_can_undo_already_undone(self):
        """Test can_undo returns false for already undone change."""
        test_data = {
            "changes": [{
                "id": "chg_001",
                "timestamp": datetime.now().isoformat(),
                "action": "create",
                "can_undo": False  # Already undone
            }]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            changelog_ops.can_undo("chg_001")

        output = captured.getvalue().strip()
        self.assertEqual(output, "false")

    def test_can_undo_not_found(self):
        """Test can_undo exits with error for nonexistent change."""
        with open(self.changelog_file, 'w') as f:
            json.dump({"changes": []}, f)

        captured = io.StringIO()
        with self.assertRaises(SystemExit) as cm:
            with patch('sys.stdout', captured):
                changelog_ops.can_undo("nonexistent")

        self.assertEqual(cm.exception.code, 1)


class TestGetChange(unittest.TestCase):
    """Tests for get_change function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_get_change_returns_json(self):
        """Test get_change returns change as JSON."""
        test_data = {
            "changes": [{
                "id": "chg_001",
                "action": "create",
                "event_id": "evt123"
            }]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            changelog_ops.get_change("chg_001")

        output = captured.getvalue()
        result = json.loads(output)
        self.assertEqual(result["id"], "chg_001")
        self.assertEqual(result["action"], "create")

    def test_get_change_not_found(self):
        """Test get_change exits with error for nonexistent change."""
        with open(self.changelog_file, 'w') as f:
            json.dump({"changes": []}, f)

        with self.assertRaises(SystemExit) as cm:
            changelog_ops.get_change("nonexistent")

        self.assertEqual(cm.exception.code, 1)


class TestMaxChangesLimit(unittest.TestCase):
    """Tests for MAX_CHANGES limit enforcement."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(changelog_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_limits_to_max_changes(self):
        """Test that changelog is limited to MAX_CHANGES entries."""
        # Create changelog with MAX_CHANGES entries
        changes = [{"id": f"chg_{i:03d}"} for i in range(100)]
        with open(self.changelog_file, 'w') as f:
            json.dump({"changes": changes}, f)

        # Add one more
        changelog_ops.log_create(
            event_id="evt_new",
            calendar_id="primary",
            summary="New Event"
        )

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["changes"]), 100)
        # Oldest should be removed
        self.assertNotEqual(data["changes"][0]["id"], "chg_000")


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_common.py

```python
#!/usr/bin/env python3
"""Tests for utils/common.py"""

import unittest
import sys
import os
from datetime import datetime, timedelta
from unittest.mock import patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.common import (
    get_day_of_week,
    format_timestamp,
    generate_id,
    generate_indexed_id,
    time_ago
)


class TestGetDayOfWeek(unittest.TestCase):
    """Tests for get_day_of_week function."""

    def test_valid_date_wednesday(self):
        """Test that 2026-02-11 returns Wednesday."""
        self.assertEqual(get_day_of_week("2026-02-11"), "Wednesday")

    def test_valid_date_monday(self):
        """Test that 2026-02-09 returns Monday."""
        self.assertEqual(get_day_of_week("2026-02-09"), "Monday")

    def test_valid_date_sunday(self):
        """Test that 2026-02-15 returns Sunday."""
        self.assertEqual(get_day_of_week("2026-02-15"), "Sunday")

    def test_invalid_format(self):
        """Test that invalid date format returns empty string."""
        self.assertEqual(get_day_of_week("invalid"), "")

    def test_wrong_format(self):
        """Test that wrong date format (MM-DD-YYYY) returns empty string."""
        self.assertEqual(get_day_of_week("02-11-2026"), "")

    def test_empty_string(self):
        """Test that empty string returns empty string."""
        self.assertEqual(get_day_of_week(""), "")

    def test_none_input(self):
        """Test that None input returns empty string."""
        self.assertEqual(get_day_of_week(None), "")


class TestFormatTimestamp(unittest.TestCase):
    """Tests for format_timestamp function."""

    def test_valid_iso_timestamp(self):
        """Test formatting a valid ISO timestamp."""
        result = format_timestamp("2026-02-11T14:30:00")
        self.assertEqual(result, "2026-02-11 14:30")

    def test_custom_format(self):
        """Test formatting with a custom format."""
        result = format_timestamp("2026-02-11T14:30:00", "%Y/%m/%d")
        self.assertEqual(result, "2026/02/11")

    def test_iso_with_microseconds(self):
        """Test formatting ISO timestamp with microseconds."""
        result = format_timestamp("2026-02-11T14:30:00.123456")
        self.assertEqual(result, "2026-02-11 14:30")

    def test_invalid_timestamp(self):
        """Test that invalid timestamp returns original string."""
        self.assertEqual(format_timestamp("invalid"), "invalid")

    def test_empty_string(self):
        """Test that empty string returns empty string."""
        self.assertEqual(format_timestamp(""), "")

    def test_none_input(self):
        """Test that None input returns None (original)."""
        self.assertEqual(format_timestamp(None), None)


class TestGenerateId(unittest.TestCase):
    """Tests for generate_id function."""

    def test_prefix_format(self):
        """Test that generated ID starts with correct prefix."""
        result = generate_id("chg")
        self.assertTrue(result.startswith("chg_"))

    def test_contains_date_parts(self):
        """Test that generated ID contains date parts."""
        result = generate_id("inv")
        # Should have format: inv_YYYYMMDD_HHMMSS
        parts = result.split("_")
        self.assertEqual(len(parts), 3)
        self.assertEqual(parts[0], "inv")
        self.assertEqual(len(parts[1]), 8)  # YYYYMMDD
        self.assertEqual(len(parts[2]), 6)  # HHMMSS

    def test_different_prefixes(self):
        """Test various prefixes work correctly."""
        for prefix in ["chg", "inv", "act", "evt"]:
            result = generate_id(prefix)
            self.assertTrue(result.startswith(f"{prefix}_"))


class TestGenerateIndexedId(unittest.TestCase):
    """Tests for generate_indexed_id function."""

    def test_index_format(self):
        """Test that generated ID includes zero-padded index."""
        result = generate_indexed_id("chg", 1)
        self.assertTrue(result.endswith("_001"))

    def test_larger_index(self):
        """Test larger index values."""
        result = generate_indexed_id("chg", 42)
        self.assertTrue(result.endswith("_042"))

    def test_three_digit_index(self):
        """Test three-digit index."""
        result = generate_indexed_id("chg", 123)
        self.assertTrue(result.endswith("_123"))

    def test_full_format(self):
        """Test full ID format."""
        result = generate_indexed_id("inv", 5)
        # Should have format: inv_YYYYMMDD_HHMMSS_005
        parts = result.split("_")
        self.assertEqual(len(parts), 4)
        self.assertEqual(parts[0], "inv")
        self.assertEqual(parts[3], "005")


class TestTimeAgo(unittest.TestCase):
    """Tests for time_ago function."""

    def test_minutes_ago(self):
        """Test time_ago for recent timestamps (minutes)."""
        now = datetime.now()
        five_min_ago = (now - timedelta(minutes=5)).isoformat()
        result = time_ago(five_min_ago)
        self.assertIn("minutes ago", result)
        self.assertIn("5", result)

    def test_hours_ago(self):
        """Test time_ago for timestamps hours ago."""
        now = datetime.now()
        two_hours_ago = (now - timedelta(hours=2)).isoformat()
        result = time_ago(two_hours_ago)
        self.assertIn("hours ago", result)
        self.assertIn("2", result)

    def test_fractional_hours(self):
        """Test time_ago shows fractional hours."""
        now = datetime.now()
        ninety_min_ago = (now - timedelta(minutes=90)).isoformat()
        result = time_ago(ninety_min_ago)
        self.assertIn("hours ago", result)
        self.assertIn("1.5", result)

    def test_invalid_timestamp(self):
        """Test that invalid timestamp returns empty string."""
        self.assertEqual(time_ago("invalid"), "")

    def test_none_input(self):
        """Test that None input returns empty string."""
        self.assertEqual(time_ago(None), "")


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_date_parser.py

```python
#!/usr/bin/env python3
"""Tests for utils/date_parser.py"""

import unittest
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.date_parser import parse_date, parse_time


class TestParseDate(unittest.TestCase):
    """Tests for parse_date function."""

    def test_full_month_name(self):
        """Test parsing 'February 11, 2026' format."""
        self.assertEqual(parse_date("February 11, 2026"), "2026-02-11")

    def test_short_month_name(self):
        """Test parsing 'Feb 11, 2026' format."""
        self.assertEqual(parse_date("Feb 11, 2026"), "2026-02-11")

    def test_us_numeric_format(self):
        """Test parsing '02/11/2026' US format."""
        self.assertEqual(parse_date("02/11/2026"), "2026-02-11")

    def test_iso_format(self):
        """Test parsing '2026-02-11' ISO format."""
        self.assertEqual(parse_date("2026-02-11"), "2026-02-11")

    def test_day_first_format(self):
        """Test parsing '11 February 2026' format."""
        self.assertEqual(parse_date("11 February 2026"), "2026-02-11")

    def test_short_day_first_format(self):
        """Test parsing '11 Feb 2026' format."""
        self.assertEqual(parse_date("11 Feb 2026"), "2026-02-11")

    def test_month_without_comma(self):
        """Test parsing 'February 11 2026' without comma."""
        self.assertEqual(parse_date("February 11 2026"), "2026-02-11")

    def test_single_digit_day(self):
        """Test parsing date with single digit day."""
        self.assertEqual(parse_date("February 1, 2026"), "2026-02-01")

    def test_september_short(self):
        """Test parsing 'Sept' abbreviation."""
        self.assertEqual(parse_date("Sept 15, 2026"), "2026-09-15")

    def test_september_very_short(self):
        """Test parsing 'Sep' abbreviation."""
        self.assertEqual(parse_date("Sep 15, 2026"), "2026-09-15")

    def test_invalid_date_string(self):
        """Test that invalid string returns empty."""
        self.assertEqual(parse_date("invalid"), "")

    def test_empty_string(self):
        """Test that empty string returns empty."""
        self.assertEqual(parse_date(""), "")

    def test_whitespace_handling(self):
        """Test that leading/trailing whitespace is handled."""
        self.assertEqual(parse_date("  February 11, 2026  "), "2026-02-11")


class TestParseTime(unittest.TestCase):
    """Tests for parse_time function."""

    def test_12h_pm(self):
        """Test parsing '2:30 PM' format."""
        self.assertEqual(parse_time("2:30 PM"), "14:30")

    def test_12h_am(self):
        """Test parsing '9:00 AM' format."""
        self.assertEqual(parse_time("9:00 AM"), "09:00")

    def test_24h_format(self):
        """Test parsing '14:30' 24-hour format."""
        self.assertEqual(parse_time("14:30"), "14:30")

    def test_noon(self):
        """Test parsing '12:00 PM' as noon."""
        self.assertEqual(parse_time("12:00 PM"), "12:00")

    def test_midnight_12am(self):
        """Test parsing '12:00 AM' as midnight."""
        self.assertEqual(parse_time("12:00 AM"), "00:00")

    def test_hour_only_pm(self):
        """Test parsing '2 PM' without minutes."""
        self.assertEqual(parse_time("2 PM"), "14:00")

    def test_hour_only_am(self):
        """Test parsing '9 AM' without minutes."""
        self.assertEqual(parse_time("9 AM"), "09:00")

    def test_lowercase_pm(self):
        """Test parsing '2:30 pm' lowercase."""
        self.assertEqual(parse_time("2:30 pm"), "14:30")

    def test_no_space_before_ampm(self):
        """Test parsing '2:30PM' without space."""
        self.assertEqual(parse_time("2:30PM"), "14:30")

    def test_double_digit_hour_12h(self):
        """Test parsing '10:30 AM' double digit hour."""
        self.assertEqual(parse_time("10:30 AM"), "10:30")

    def test_invalid_time_string(self):
        """Test that invalid string returns empty."""
        self.assertEqual(parse_time("invalid"), "")

    def test_empty_string(self):
        """Test that empty string returns empty."""
        self.assertEqual(parse_time(""), "")

    def test_none_input(self):
        """Test that None input returns empty."""
        self.assertEqual(parse_time(None), "")

    def test_whitespace_handling(self):
        """Test that leading/trailing whitespace is handled."""
        self.assertEqual(parse_time("  2:30 PM  "), "14:30")


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_disposition_ops.py

```python
#!/usr/bin/env python3
"""Tests for utils/disposition_ops.py"""

import unittest
import sys
import os
import tempfile
import json
from unittest.mock import patch, MagicMock

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.disposition_ops import (
    get_disposition_settings,
    disposition_email,
    is_calendar_reply
)


class TestGetDispositionSettings(unittest.TestCase):
    """Tests for get_disposition_settings function."""

    def test_defaults_when_no_config(self):
        """Test that defaults are returned when config doesn't exist."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write('{}')
            f.flush()
            settings = get_disposition_settings(f.name)
            os.unlink(f.name)

        self.assertTrue(settings["mark_read"])
        self.assertTrue(settings["archive"])
        self.assertTrue(settings["auto_dispose_calendar_replies"])

    def test_reads_config_values(self):
        """Test that config values are read correctly."""
        config = {
            "email_handling": {
                "mark_read": False,
                "archive": True,
                "auto_dispose_calendar_replies": False
            }
        }
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(config, f)
            f.flush()
            settings = get_disposition_settings(f.name)
            os.unlink(f.name)

        self.assertFalse(settings["mark_read"])
        self.assertTrue(settings["archive"])
        self.assertFalse(settings["auto_dispose_calendar_replies"])

    def test_partial_config(self):
        """Test that missing keys use defaults."""
        config = {
            "email_handling": {
                "mark_read": False
            }
        }
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(config, f)
            f.flush()
            settings = get_disposition_settings(f.name)
            os.unlink(f.name)

        self.assertFalse(settings["mark_read"])
        self.assertTrue(settings["archive"])  # default
        self.assertTrue(settings["auto_dispose_calendar_replies"])  # default

    def test_missing_email_handling_section(self):
        """Test that missing email_handling section uses all defaults."""
        config = {"gmail_account": "test@gmail.com"}
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(config, f)
            f.flush()
            settings = get_disposition_settings(f.name)
            os.unlink(f.name)

        self.assertTrue(settings["mark_read"])
        self.assertTrue(settings["archive"])
        self.assertTrue(settings["auto_dispose_calendar_replies"])


class TestDispositionEmail(unittest.TestCase):
    """Tests for disposition_email function."""

    @patch('utils.disposition_ops.modify_email')
    @patch('utils.disposition_ops.get_disposition_settings')
    def test_mark_read_and_archive(self, mock_settings, mock_modify):
        """Test disposition with both mark_read and archive enabled."""
        mock_settings.return_value = {"mark_read": True, "archive": True}
        mock_modify.return_value = {"success": True}

        result = disposition_email("test123")

        self.assertTrue(result["success"])
        self.assertIn("mark_read", result["actions"])
        self.assertIn("archive", result["actions"])
        mock_modify.assert_called_once()
        call_args = mock_modify.call_args
        self.assertEqual(call_args[0][0], "test123")
        self.assertIn("UNREAD", call_args[1]["remove_labels"])
        self.assertIn("INBOX", call_args[1]["remove_labels"])

    @patch('utils.disposition_ops.modify_email')
    @patch('utils.disposition_ops.get_disposition_settings')
    def test_mark_read_only(self, mock_settings, mock_modify):
        """Test disposition with only mark_read enabled."""
        mock_settings.return_value = {"mark_read": True, "archive": False}
        mock_modify.return_value = {"success": True}

        result = disposition_email("test123")

        self.assertTrue(result["success"])
        self.assertIn("mark_read", result["actions"])
        self.assertNotIn("archive", result["actions"])
        call_args = mock_modify.call_args
        self.assertIn("UNREAD", call_args[1]["remove_labels"])
        self.assertNotIn("INBOX", call_args[1]["remove_labels"])

    @patch('utils.disposition_ops.modify_email')
    @patch('utils.disposition_ops.get_disposition_settings')
    def test_archive_only(self, mock_settings, mock_modify):
        """Test disposition with only archive enabled."""
        mock_settings.return_value = {"mark_read": False, "archive": True}
        mock_modify.return_value = {"success": True}

        result = disposition_email("test123")

        self.assertTrue(result["success"])
        self.assertIn("archive", result["actions"])
        self.assertNotIn("mark_read", result["actions"])
        call_args = mock_modify.call_args
        self.assertIn("INBOX", call_args[1]["remove_labels"])
        self.assertNotIn("UNREAD", call_args[1]["remove_labels"])

    @patch('utils.disposition_ops.get_disposition_settings')
    def test_no_actions_configured(self, mock_settings):
        """Test disposition when both options are disabled."""
        mock_settings.return_value = {"mark_read": False, "archive": False}

        result = disposition_email("test123")

        self.assertTrue(result["success"])
        self.assertEqual(result["actions"], [])
        self.assertIn("No disposition actions configured", result.get("message", ""))

    def test_empty_email_id(self):
        """Test that empty email_id returns error."""
        result = disposition_email("")

        self.assertFalse(result["success"])
        self.assertIn("email_id is required", result["error"])

    @patch('utils.disposition_ops.modify_email')
    @patch('utils.disposition_ops.get_disposition_settings')
    def test_override_mark_read(self, mock_settings, mock_modify):
        """Test explicit override of mark_read setting."""
        mock_settings.return_value = {"mark_read": False, "archive": False}
        mock_modify.return_value = {"success": True}

        result = disposition_email("test123", mark_read=True)

        self.assertTrue(result["success"])
        self.assertIn("mark_read", result["actions"])
        call_args = mock_modify.call_args
        self.assertIn("UNREAD", call_args[1]["remove_labels"])

    @patch('utils.disposition_ops.modify_email')
    @patch('utils.disposition_ops.get_disposition_settings')
    def test_override_archive(self, mock_settings, mock_modify):
        """Test explicit override of archive setting."""
        mock_settings.return_value = {"mark_read": False, "archive": False}
        mock_modify.return_value = {"success": True}

        result = disposition_email("test123", archive=True)

        self.assertTrue(result["success"])
        self.assertIn("archive", result["actions"])
        call_args = mock_modify.call_args
        self.assertIn("INBOX", call_args[1]["remove_labels"])

    @patch('utils.disposition_ops.modify_email')
    @patch('utils.disposition_ops.get_disposition_settings')
    def test_modify_failure(self, mock_settings, mock_modify):
        """Test handling of modify_email failure."""
        mock_settings.return_value = {"mark_read": True, "archive": True}
        mock_modify.return_value = {"success": False, "error": "API error"}

        result = disposition_email("test123")

        self.assertFalse(result["success"])
        self.assertEqual(result["error"], "API error")
        self.assertEqual(result["actions"], [])


class TestIsCalendarReply(unittest.TestCase):
    """Tests for is_calendar_reply function."""

    def test_accepted_reply(self):
        """Test accepted invitation detection."""
        self.assertTrue(is_calendar_reply("Accepted: Team Meeting"))
        self.assertTrue(is_calendar_reply("accepted: lowercase test"))

    def test_declined_reply(self):
        """Test declined invitation detection."""
        self.assertTrue(is_calendar_reply("Declined: Team Meeting"))

    def test_tentative_reply(self):
        """Test tentative invitation detection."""
        self.assertTrue(is_calendar_reply("Tentative: Team Meeting"))

    def test_updated_invitation(self):
        """Test updated invitation detection."""
        self.assertTrue(is_calendar_reply("Updated invitation: Team Meeting"))

    def test_cancelled_reply(self):
        """Test cancelled invitation detection (both spellings)."""
        self.assertTrue(is_calendar_reply("Cancelled: Team Meeting"))
        self.assertTrue(is_calendar_reply("Canceled: Team Meeting"))

    def test_non_calendar_email(self):
        """Test that regular emails are not detected as calendar replies."""
        self.assertFalse(is_calendar_reply("Meeting next week"))
        self.assertFalse(is_calendar_reply("Re: Team Meeting"))
        self.assertFalse(is_calendar_reply("Invitation to party"))

    def test_empty_subject(self):
        """Test that empty subject returns False."""
        self.assertFalse(is_calendar_reply(""))
        self.assertFalse(is_calendar_reply(None))


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_event_tracking.py

```python
#!/usr/bin/env python3
"""Tests for utils/event_tracking.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil
from unittest.mock import patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils import event_tracking


class TestTrackEvent(unittest.TestCase):
    """Tests for track_event function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.events_file = os.path.join(self.temp_dir, "events.json")
        self.patcher = patch.object(event_tracking, 'EVENTS_FILE', self.events_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_track_new_event(self):
        """Test tracking a new event."""
        event_tracking.track_event(
            event_id="evt123",
            calendar_id="primary",
            email_id="email456",
            summary="Test Meeting",
            start="2026-02-11T14:00:00"
        )

        with open(self.events_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["events"]), 1)
        event = data["events"][0]
        self.assertEqual(event["event_id"], "evt123")
        self.assertEqual(event["calendar_id"], "primary")
        self.assertEqual(event["email_id"], "email456")
        self.assertEqual(event["summary"], "Test Meeting")
        self.assertEqual(event["start"], "2026-02-11T14:00:00")
        self.assertIsNotNone(event["created_at"])
        self.assertIsNone(event["updated_at"])

    def test_track_updates_existing(self):
        """Test that tracking same event_id updates existing entry."""
        # First track
        event_tracking.track_event(
            event_id="evt123",
            summary="Original Title",
            start="2026-02-11T14:00:00"
        )
        # Track again with same event_id
        event_tracking.track_event(
            event_id="evt123",
            summary="Updated Title",
            start="2026-02-12T15:00:00"
        )

        with open(self.events_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["events"]), 1)
        event = data["events"][0]
        self.assertEqual(event["summary"], "Updated Title")
        self.assertEqual(event["start"], "2026-02-12T15:00:00")
        self.assertIsNotNone(event["updated_at"])

    def test_track_multiple_events(self):
        """Test tracking multiple different events."""
        event_tracking.track_event(event_id="evt1", summary="Event 1")
        event_tracking.track_event(event_id="evt2", summary="Event 2")
        event_tracking.track_event(event_id="evt3", summary="Event 3")

        with open(self.events_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["events"]), 3)
        event_ids = [e["event_id"] for e in data["events"]]
        self.assertEqual(event_ids, ["evt1", "evt2", "evt3"])


class TestUpdateTrackedEvent(unittest.TestCase):
    """Tests for update_tracked_event function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.events_file = os.path.join(self.temp_dir, "events.json")
        self.patcher = patch.object(event_tracking, 'EVENTS_FILE', self.events_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_update_existing_event(self):
        """Test updating an existing tracked event."""
        # Create initial event
        event_tracking.track_event(
            event_id="evt123",
            summary="Original",
            start="2026-02-11T14:00:00"
        )

        # Update it
        event_tracking.update_tracked_event(
            event_id="evt123",
            summary="Updated",
            start="2026-02-12T15:00:00"
        )

        with open(self.events_file, 'r') as f:
            data = json.load(f)

        event = data["events"][0]
        self.assertEqual(event["summary"], "Updated")
        self.assertEqual(event["start"], "2026-02-12T15:00:00")

    def test_update_nonexistent_event_exits(self):
        """Test that updating nonexistent event raises SystemExit."""
        # Create empty events file
        with open(self.events_file, 'w') as f:
            json.dump({"events": []}, f)

        with self.assertRaises(SystemExit) as cm:
            event_tracking.update_tracked_event(
                event_id="nonexistent",
                summary="Test"
            )
        self.assertEqual(cm.exception.code, 1)


class TestDeleteTrackedEvent(unittest.TestCase):
    """Tests for delete_tracked_event function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.events_file = os.path.join(self.temp_dir, "events.json")
        self.patcher = patch.object(event_tracking, 'EVENTS_FILE', self.events_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_delete_existing_event(self):
        """Test deleting an existing event."""
        # Create events
        event_tracking.track_event(event_id="evt1", summary="Event 1")
        event_tracking.track_event(event_id="evt2", summary="Event 2")

        # Delete one
        event_tracking.delete_tracked_event("evt1")

        with open(self.events_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["events"]), 1)
        self.assertEqual(data["events"][0]["event_id"], "evt2")

    def test_delete_nonexistent_event_warns(self):
        """Test that deleting nonexistent event prints warning but doesn't crash."""
        with open(self.events_file, 'w') as f:
            json.dump({"events": []}, f)

        # Should not raise, just warn
        event_tracking.delete_tracked_event("nonexistent")


class TestLookupEvents(unittest.TestCase):
    """Tests for lookup_events function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.events_file = os.path.join(self.temp_dir, "events.json")
        self.patcher = patch.object(event_tracking, 'EVENTS_FILE', self.events_file)
        self.patcher.start()

        # Create test events
        test_data = {
            "events": [
                {"event_id": "evt1", "email_id": "email1", "summary": "Team Meeting", "start": "2026-02-11T10:00:00"},
                {"event_id": "evt2", "email_id": "email2", "summary": "Project Review", "start": "2026-02-12T14:00:00"},
                {"event_id": "evt3", "email_id": "email1", "summary": "Follow-up Meeting", "start": "2026-02-13T09:00:00"}
            ]
        }
        with open(self.events_file, 'w') as f:
            json.dump(test_data, f)

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    @patch('sys.stdout')
    def test_lookup_by_email_id(self, mock_stdout):
        """Test looking up events by email_id."""
        import io
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            event_tracking.lookup_events(search_type="email_id", search_value="email1")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 2)
        self.assertTrue(all(e["email_id"] == "email1" for e in results))

    @patch('sys.stdout')
    def test_lookup_by_event_id(self, mock_stdout):
        """Test looking up events by event_id."""
        import io
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            event_tracking.lookup_events(search_type="event_id", search_value="evt2")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["event_id"], "evt2")

    @patch('sys.stdout')
    def test_lookup_by_summary_partial(self, mock_stdout):
        """Test looking up events by partial summary match."""
        import io
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            event_tracking.lookup_events(search_type="summary", search_value="meeting")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 2)  # "Team Meeting" and "Follow-up Meeting"

    @patch('sys.stdout')
    def test_lookup_list_all(self, mock_stdout):
        """Test listing all events."""
        import io
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            event_tracking.lookup_events(search_type="list")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 3)

    @patch('sys.stdout')
    def test_lookup_no_results(self, mock_stdout):
        """Test lookup with no matching results."""
        import io
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            event_tracking.lookup_events(search_type="email_id", search_value="nonexistent")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 0)


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_invite_ops.py

```python
#!/usr/bin/env python3
"""Tests for utils/invite_ops.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil
import io
from unittest.mock import patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils import invite_ops


class TestUpdateInviteStatus(unittest.TestCase):
    """Tests for update_invite_status function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.pending_file = os.path.join(self.temp_dir, "pending_invites.json")
        self.patcher = patch.object(invite_ops, 'PENDING_FILE', self.pending_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_update_status_by_email_id(self):
        """Test updating invite status by email_id."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Team Meeting", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            invite_ops.update_invite_status(
                email_id="email123",
                event_title="Team Meeting",
                new_status="created",
                calendar_event_id="cal_evt_123"
            )

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        event = data["invites"][0]["events"][0]
        self.assertEqual(event["status"], "created")
        self.assertEqual(event["event_id"], "cal_evt_123")
        self.assertIn("updated_at", event)

    def test_update_status_by_invite_id(self):
        """Test updating invite status by invite_id."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Project Review", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            invite_ops.update_invite_status(
                invite_id="inv1",
                event_title="Project Review",
                new_status="dismissed"
            )

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        event = data["invites"][0]["events"][0]
        self.assertEqual(event["status"], "dismissed")

    def test_update_status_partial_title_match(self):
        """Test updating invite status with partial title match."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Weekly Team Meeting", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            invite_ops.update_invite_status(
                email_id="email123",
                event_title="team meeting",  # Partial, lowercase
                new_status="created"
            )

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        event = data["invites"][0]["events"][0]
        self.assertEqual(event["status"], "created")

    def test_update_status_not_found_exits(self):
        """Test that update_invite_status raises SystemExit when event not found."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Team Meeting", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        with self.assertRaises(SystemExit) as cm:
            invite_ops.update_invite_status(
                email_id="email123",
                event_title="Nonexistent Event",
                new_status="created"
            )
        self.assertEqual(cm.exception.code, 1)

    def test_update_status_wrong_email_id_exits(self):
        """Test that wrong email_id causes SystemExit."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Team Meeting", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        with self.assertRaises(SystemExit) as cm:
            invite_ops.update_invite_status(
                email_id="wrong_email",
                event_title="Team Meeting",
                new_status="created"
            )
        self.assertEqual(cm.exception.code, 1)

    def test_update_multiple_events_in_invite(self):
        """Test updating specific event when invite has multiple events."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Event A", "status": "pending"},
                    {"title": "Event B", "status": "pending"},
                    {"title": "Event C", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            invite_ops.update_invite_status(
                email_id="email123",
                event_title="Event B",
                new_status="created"
            )

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        events = data["invites"][0]["events"]
        self.assertEqual(events[0]["status"], "pending")
        self.assertEqual(events[1]["status"], "created")
        self.assertEqual(events[2]["status"], "pending")

    def test_update_prints_confirmation(self):
        """Test that update prints confirmation message."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email123",
                "events": [
                    {"title": "Team Meeting", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            invite_ops.update_invite_status(
                email_id="email123",
                event_title="Team Meeting",
                new_status="created"
            )

        output = captured.getvalue()
        self.assertIn("Updated", output)
        self.assertIn("Team Meeting", output)
        self.assertIn("created", output)


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_json_store.py

```python
#!/usr/bin/env python3
"""Tests for utils/json_store.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.json_store import load_json, save_json, ensure_dir


class TestEnsureDir(unittest.TestCase):
    """Tests for ensure_dir function."""

    def setUp(self):
        """Create temp directory for test files."""
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up temp directory."""
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_creates_parent_dirs(self):
        """Test that parent directories are created."""
        filepath = os.path.join(self.temp_dir, "a", "b", "c", "file.json")
        ensure_dir(filepath)
        parent_dir = os.path.dirname(filepath)
        self.assertTrue(os.path.isdir(parent_dir))

    def test_existing_dir_ok(self):
        """Test that existing directory doesn't cause error."""
        filepath = os.path.join(self.temp_dir, "file.json")
        ensure_dir(filepath)  # Should not raise


class TestLoadJson(unittest.TestCase):
    """Tests for load_json function."""

    def setUp(self):
        """Create temp directory for test files."""
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up temp directory."""
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_load_valid_json(self):
        """Test loading a valid JSON file."""
        filepath = os.path.join(self.temp_dir, "data.json")
        test_data = {"key": "value", "number": 42}
        with open(filepath, 'w') as f:
            json.dump(test_data, f)

        result = load_json(filepath)
        self.assertEqual(result, test_data)

    def test_load_missing_file_returns_default(self):
        """Test that missing file returns default value."""
        filepath = os.path.join(self.temp_dir, "nonexistent.json")
        result = load_json(filepath, default={"default": True})
        self.assertEqual(result, {"default": True})

    def test_load_missing_file_default_empty_dict(self):
        """Test that missing file with no default returns empty dict."""
        filepath = os.path.join(self.temp_dir, "nonexistent.json")
        result = load_json(filepath)
        self.assertEqual(result, {})

    def test_load_malformed_json_returns_default(self):
        """Test that malformed JSON returns default value."""
        filepath = os.path.join(self.temp_dir, "bad.json")
        with open(filepath, 'w') as f:
            f.write("{invalid json")

        result = load_json(filepath, default={"fallback": True})
        self.assertEqual(result, {"fallback": True})

    def test_load_empty_file_returns_default(self):
        """Test that empty file returns default value."""
        filepath = os.path.join(self.temp_dir, "empty.json")
        with open(filepath, 'w') as f:
            pass  # Create empty file

        result = load_json(filepath, default={"empty": True})
        self.assertEqual(result, {"empty": True})

    def test_load_with_list_default(self):
        """Test loading with a list as default."""
        filepath = os.path.join(self.temp_dir, "nonexistent.json")
        result = load_json(filepath, default=[])
        self.assertEqual(result, [])

    def test_load_complex_nested_json(self):
        """Test loading complex nested JSON structure."""
        filepath = os.path.join(self.temp_dir, "complex.json")
        test_data = {
            "events": [
                {"id": 1, "name": "Event 1"},
                {"id": 2, "name": "Event 2"}
            ],
            "metadata": {
                "version": "1.0",
                "nested": {"deep": True}
            }
        }
        with open(filepath, 'w') as f:
            json.dump(test_data, f)

        result = load_json(filepath)
        self.assertEqual(result, test_data)


class TestSaveJson(unittest.TestCase):
    """Tests for save_json function."""

    def setUp(self):
        """Create temp directory for test files."""
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up temp directory."""
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_save_creates_file(self):
        """Test that save_json creates a new file."""
        filepath = os.path.join(self.temp_dir, "new.json")
        test_data = {"created": True}
        save_json(filepath, test_data)

        self.assertTrue(os.path.exists(filepath))
        with open(filepath, 'r') as f:
            loaded = json.load(f)
        self.assertEqual(loaded, test_data)

    def test_save_creates_parent_dirs(self):
        """Test that save_json creates parent directories."""
        filepath = os.path.join(self.temp_dir, "deep", "nested", "file.json")
        test_data = {"nested": True}
        save_json(filepath, test_data)

        self.assertTrue(os.path.exists(filepath))

    def test_save_overwrites_existing(self):
        """Test that save_json overwrites existing file."""
        filepath = os.path.join(self.temp_dir, "existing.json")
        with open(filepath, 'w') as f:
            json.dump({"old": "data"}, f)

        new_data = {"new": "data"}
        save_json(filepath, new_data)

        with open(filepath, 'r') as f:
            loaded = json.load(f)
        self.assertEqual(loaded, new_data)

    def test_save_with_custom_indent(self):
        """Test that save_json uses custom indentation."""
        filepath = os.path.join(self.temp_dir, "indented.json")
        test_data = {"key": "value"}
        save_json(filepath, test_data, indent=4)

        with open(filepath, 'r') as f:
            content = f.read()
        # Check for 4-space indentation
        self.assertIn("    ", content)

    def test_save_list(self):
        """Test saving a list."""
        filepath = os.path.join(self.temp_dir, "list.json")
        test_data = [1, 2, 3, {"nested": True}]
        save_json(filepath, test_data)

        with open(filepath, 'r') as f:
            loaded = json.load(f)
        self.assertEqual(loaded, test_data)

    def test_roundtrip(self):
        """Test that save followed by load returns same data."""
        filepath = os.path.join(self.temp_dir, "roundtrip.json")
        test_data = {
            "string": "value",
            "number": 42,
            "float": 3.14,
            "boolean": True,
            "null": None,
            "array": [1, 2, 3],
            "object": {"nested": "value"}
        }
        save_json(filepath, test_data)
        loaded = load_json(filepath)
        self.assertEqual(loaded, test_data)


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_pending_ops.py

```python
#!/usr/bin/env python3
"""Tests for utils/pending_ops.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil
import io
from unittest.mock import patch
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils import pending_ops


class TestListPendingJson(unittest.TestCase):
    """Tests for list_pending_json function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.pending_file = os.path.join(self.temp_dir, "pending_invites.json")
        self.patcher = patch.object(pending_ops, 'PENDING_FILE', self.pending_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_empty_when_no_invites(self):
        """Test that empty list returned when no invites exist."""
        with open(self.pending_file, 'w') as f:
            json.dump({"invites": []}, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(results, [])

    def test_filters_past_dates(self):
        """Test that past events are filtered out."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Test",
                "events": [
                    {"title": "Past Event", "date": "2026-02-01", "status": "pending"},
                    {"title": "Future Event", "date": "2026-02-15", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Future Event")

    def test_filters_non_pending_status(self):
        """Test that non-pending events are filtered out."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Test",
                "events": [
                    {"title": "Created Event", "date": "2026-02-15", "status": "created"},
                    {"title": "Pending Event", "date": "2026-02-16", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Pending Event")

    def test_includes_day_of_week(self):
        """Test that day_of_week is included in results."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Test",
                "events": [
                    {"title": "Wednesday Event", "date": "2026-02-11", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11")

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(results[0]["day_of_week"], "Wednesday")


class TestListPendingSummary(unittest.TestCase):
    """Tests for list_pending_summary function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.pending_file = os.path.join(self.temp_dir, "pending_invites.json")
        self.patcher = patch.object(pending_ops, 'PENDING_FILE', self.pending_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_shows_no_pending_message(self):
        """Test that 'No pending invites' shown when empty."""
        with open(self.pending_file, 'w') as f:
            json.dump({"invites": []}, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_summary(today="2026-02-11")

        output = captured.getvalue()
        self.assertIn("No pending invites", output)

    def test_shows_event_count(self):
        """Test that event count is shown in summary."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Meeting Invite",
                "events": [
                    {"title": "Event 1", "date": "2026-02-15", "status": "pending"},
                    {"title": "Event 2", "date": "2026-02-16", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_summary(today="2026-02-11")

        output = captured.getvalue()
        self.assertIn("2 pending calendar invite", output)


class TestAutoDismiss(unittest.TestCase):
    """Tests for auto-dismiss functionality."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.pending_file = os.path.join(self.temp_dir, "pending_invites.json")
        self.patcher = patch.object(pending_ops, 'PENDING_FILE', self.pending_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_auto_dismiss_after_max_reminders(self):
        """Test that events are auto-dismissed after MAX_REMINDERS."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Test",
                "reminder_count": 3,  # MAX_REMINDERS
                "events": [
                    {"title": "Ignored Event", "date": "2026-02-15", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11", auto_dismiss=True)

        # Check that the file was updated with auto_dismissed status
        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        event = data["invites"][0]["events"][0]
        self.assertEqual(event["status"], "auto_dismissed")
        self.assertIn("auto_dismissed_at", event)

    def test_no_auto_dismiss_below_max_reminders(self):
        """Test that events are not auto-dismissed below MAX_REMINDERS."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Test",
                "reminder_count": 2,  # Below MAX_REMINDERS
                "events": [
                    {"title": "Still Pending", "date": "2026-02-15", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11", auto_dismiss=True)

        output = captured.getvalue()
        results = json.loads(output)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Still Pending")


class TestUpdateReminded(unittest.TestCase):
    """Tests for update-reminded functionality."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.pending_file = os.path.join(self.temp_dir, "pending_invites.json")
        self.patcher = patch.object(pending_ops, 'PENDING_FILE', self.pending_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_increments_reminder_count(self):
        """Test that update_reminded increments reminder_count."""
        test_data = {
            "invites": [{
                "id": "inv1",
                "email_id": "email1",
                "email_subject": "Test",
                "reminder_count": 1,
                "events": [
                    {"title": "Event", "date": "2026-02-15", "status": "pending"}
                ]
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            pending_ops.list_pending_json(today="2026-02-11", update_reminded=True)

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(data["invites"][0]["reminder_count"], 2)
        self.assertIn("last_reminded", data["invites"][0])


class TestAddPendingInvite(unittest.TestCase):
    """Tests for add_pending_invite function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.pending_file = os.path.join(self.temp_dir, "pending_invites.json")
        self.patcher = patch.object(pending_ops, 'PENDING_FILE', self.pending_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_add_new_invite(self):
        """Test adding a new pending invite."""
        # Start with empty invites
        with open(self.pending_file, 'w') as f:
            json.dump({"invites": []}, f)

        events = [
            {"title": "Birthday Party", "date": "2026-02-15", "time": "14:00", "status": "pending"}
        ]
        invite_id = pending_ops.add_pending_invite(
            email_id="email123",
            email_subject="Party Invite",
            events=events
        )

        # Verify the invite was created
        self.assertTrue(invite_id.startswith("inv_"))

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["invites"]), 1)
        invite = data["invites"][0]
        self.assertEqual(invite["id"], invite_id)
        self.assertEqual(invite["email_id"], "email123")
        self.assertEqual(invite["email_subject"], "Party Invite")
        self.assertEqual(invite["events"], events)
        self.assertEqual(invite["reminder_count"], 0)
        self.assertIsNone(invite["last_reminded"])
        self.assertIn("created_at", invite)

    def test_add_updates_existing_invite(self):
        """Test that adding with same email_id updates existing invite."""
        # Create an existing invite
        initial_data = {
            "invites": [{
                "id": "inv_existing",
                "email_id": "email123",
                "email_subject": "Old Subject",
                "events": [{"title": "Old Event", "date": "2026-02-10", "status": "pending"}],
                "created_at": "2026-02-01T10:00:00",
                "reminder_count": 2,
                "last_reminded": "2026-02-03T10:00:00"
            }]
        }
        with open(self.pending_file, 'w') as f:
            json.dump(initial_data, f)

        # Add with same email_id but new events
        new_events = [
            {"title": "New Event", "date": "2026-02-20", "time": "15:00", "status": "pending"}
        ]
        invite_id = pending_ops.add_pending_invite(
            email_id="email123",
            email_subject="New Subject",
            events=new_events
        )

        # Verify the existing invite was updated
        self.assertEqual(invite_id, "inv_existing")

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["invites"]), 1)
        invite = data["invites"][0]
        self.assertEqual(invite["events"], new_events)
        self.assertIn("updated_at", invite)
        # Original fields should be preserved
        self.assertEqual(invite["reminder_count"], 2)
        self.assertEqual(invite["created_at"], "2026-02-01T10:00:00")

    def test_add_multiple_events(self):
        """Test adding an invite with multiple events."""
        with open(self.pending_file, 'w') as f:
            json.dump({"invites": []}, f)

        events = [
            {"title": "Workshop Day 1", "date": "2026-03-01", "time": "09:00", "status": "pending"},
            {"title": "Workshop Day 2", "date": "2026-03-02", "time": "09:00", "status": "pending"},
            {"title": "Workshop Day 3", "date": "2026-03-03", "time": "09:00", "status": "pending"}
        ]
        invite_id = pending_ops.add_pending_invite(
            email_id="workshop_email",
            email_subject="3-Day Workshop Registration",
            events=events
        )

        with open(self.pending_file, 'r') as f:
            data = json.load(f)

        self.assertEqual(len(data["invites"]), 1)
        invite = data["invites"][0]
        self.assertEqual(len(invite["events"]), 3)
        self.assertEqual(invite["events"][0]["title"], "Workshop Day 1")
        self.assertEqual(invite["events"][2]["title"], "Workshop Day 3")

    def test_add_creates_file_if_missing(self):
        """Test that add creates the file if it doesn't exist."""
        # Remove the file
        if os.path.exists(self.pending_file):
            os.remove(self.pending_file)

        events = [{"title": "Test Event", "date": "2026-02-15", "status": "pending"}]
        invite_id = pending_ops.add_pending_invite(
            email_id="test_email",
            email_subject="Test",
            events=events
        )

        self.assertTrue(os.path.exists(self.pending_file))
        with open(self.pending_file, 'r') as f:
            data = json.load(f)
        self.assertEqual(len(data["invites"]), 1)


if __name__ == '__main__':
    unittest.main()
```

### scripts/tests/test_undo_ops.py

```python
#!/usr/bin/env python3
"""Tests for utils/undo_ops.py"""

import unittest
import sys
import os
import json
import tempfile
import shutil
import io
from datetime import datetime, timedelta
from unittest.mock import patch

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils import undo_ops


class TestFindLastUndoable(unittest.TestCase):
    """Tests for find_last_undoable function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(undo_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_finds_most_recent_undoable(self):
        """Test finding the most recent undoable change."""
        now = datetime.now()
        test_data = {
            "changes": [
                {"id": "chg_001", "timestamp": (now - timedelta(hours=2)).isoformat(), "can_undo": True},
                {"id": "chg_002", "timestamp": (now - timedelta(hours=1)).isoformat(), "can_undo": True},
                {"id": "chg_003", "timestamp": now.isoformat(), "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            undo_ops.find_last_undoable()

        output = captured.getvalue().strip()
        self.assertEqual(output, "chg_003")

    def test_skips_non_undoable(self):
        """Test that non-undoable changes are skipped."""
        now = datetime.now()
        test_data = {
            "changes": [
                {"id": "chg_001", "timestamp": now.isoformat(), "can_undo": True},
                {"id": "chg_002", "timestamp": now.isoformat(), "can_undo": False}  # Already undone
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            undo_ops.find_last_undoable()

        output = captured.getvalue().strip()
        self.assertEqual(output, "chg_001")

    def test_skips_old_changes(self):
        """Test that changes older than 24 hours are skipped."""
        now = datetime.now()
        test_data = {
            "changes": [
                {"id": "chg_001", "timestamp": (now - timedelta(hours=25)).isoformat(), "can_undo": True},
                {"id": "chg_002", "timestamp": (now - timedelta(hours=1)).isoformat(), "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            undo_ops.find_last_undoable()

        output = captured.getvalue().strip()
        self.assertEqual(output, "chg_002")

    def test_exits_when_no_undoable(self):
        """Test that SystemExit raised when no undoable changes exist."""
        with open(self.changelog_file, 'w') as f:
            json.dump({"changes": []}, f)

        with self.assertRaises(SystemExit) as cm:
            undo_ops.find_last_undoable()

        self.assertEqual(cm.exception.code, 1)

    def test_exits_when_all_too_old(self):
        """Test that SystemExit raised when all changes are too old."""
        old_time = (datetime.now() - timedelta(hours=25)).isoformat()
        test_data = {
            "changes": [
                {"id": "chg_001", "timestamp": old_time, "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        with self.assertRaises(SystemExit) as cm:
            undo_ops.find_last_undoable()

        self.assertEqual(cm.exception.code, 1)


class TestListUndoable(unittest.TestCase):
    """Tests for list_undoable function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(undo_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_lists_all_undoable(self):
        """Test listing all undoable changes."""
        now = datetime.now()
        test_data = {
            "changes": [
                {"id": "chg_001", "timestamp": now.isoformat(), "action": "create",
                 "after": {"summary": "Event 1"}, "can_undo": True},
                {"id": "chg_002", "timestamp": now.isoformat(), "action": "update",
                 "before": {"summary": "Old"}, "after": {"summary": "New"}, "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            undo_ops.list_undoable()

        output = captured.getvalue()
        self.assertIn("chg_001", output)
        self.assertIn("chg_002", output)
        self.assertIn("Created", output)
        self.assertIn("Updated", output)

    def test_empty_when_no_undoable(self):
        """Test message when no undoable changes."""
        with open(self.changelog_file, 'w') as f:
            json.dump({"changes": []}, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            undo_ops.list_undoable()

        output = captured.getvalue()
        self.assertIn("No undoable changes", output)

    def test_shows_delete_action(self):
        """Test that delete actions are shown correctly."""
        now = datetime.now()
        test_data = {
            "changes": [
                {"id": "chg_001", "timestamp": now.isoformat(), "action": "delete",
                 "before": {"summary": "Deleted Event"}, "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        captured = io.StringIO()
        with patch('sys.stdout', captured):
            undo_ops.list_undoable()

        output = captured.getvalue()
        self.assertIn("Deleted", output)
        self.assertIn("Deleted Event", output)


class TestMarkUndone(unittest.TestCase):
    """Tests for mark_undone function."""

    def setUp(self):
        """Create temp directory and patch file path."""
        self.temp_dir = tempfile.mkdtemp()
        self.changelog_file = os.path.join(self.temp_dir, "changelog.json")
        self.patcher = patch.object(undo_ops, 'CHANGELOG_FILE', self.changelog_file)
        self.patcher.start()

    def tearDown(self):
        """Clean up temp directory and stop patcher."""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_sets_can_undo_false(self):
        """Test that mark_undone sets can_undo to False."""
        test_data = {
            "changes": [
                {"id": "chg_001", "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        undo_ops.mark_undone("chg_001")

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        self.assertFalse(data["changes"][0]["can_undo"])

    def test_sets_undone_at_timestamp(self):
        """Test that mark_undone sets undone_at timestamp."""
        test_data = {
            "changes": [
                {"id": "chg_001", "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        undo_ops.mark_undone("chg_001")

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        self.assertIn("undone_at", data["changes"][0])

    def test_nonexistent_change_no_error(self):
        """Test that marking nonexistent change doesn't crash."""
        test_data = {"changes": []}
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        # Should not raise
        undo_ops.mark_undone("nonexistent")

    def test_marks_only_specified_change(self):
        """Test that only the specified change is marked."""
        test_data = {
            "changes": [
                {"id": "chg_001", "can_undo": True},
                {"id": "chg_002", "can_undo": True},
                {"id": "chg_003", "can_undo": True}
            ]
        }
        with open(self.changelog_file, 'w') as f:
            json.dump(test_data, f)

        undo_ops.mark_undone("chg_002")

        with open(self.changelog_file, 'r') as f:
            data = json.load(f)

        self.assertTrue(data["changes"][0]["can_undo"])
        self.assertFalse(data["changes"][1]["can_undo"])
        self.assertTrue(data["changes"][2]["can_undo"])


if __name__ == '__main__':
    unittest.main()
```

### scripts/track_event.sh

```shell
#!/bin/bash
# Track a created calendar event for future updates/deletions
# Usage: track_event.sh --event-id <id> --calendar-id <cal_id> --email-id <email_id> --summary <title> --start <datetime>
#
# This stores event metadata in events.json so we can:
# - Find existing events by email_id (for duplicate detection)
# - Update or delete events without searching the calendar
# - Track event history

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

# Parse arguments
EVENT_ID=""
CALENDAR_ID="primary"
EMAIL_ID=""
SUMMARY=""
START=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --event-id)
            EVENT_ID="$2"
            shift 2
            ;;
        --calendar-id)
            CALENDAR_ID="$2"
            shift 2
            ;;
        --email-id)
            EMAIL_ID="$2"
            shift 2
            ;;
        --summary)
            SUMMARY="$2"
            shift 2
            ;;
        --start)
            START="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

if [ -z "$EVENT_ID" ]; then
    echo "Error: --event-id is required" >&2
    exit 1
fi

# Delegate to Python implementation
python3 "$UTILS_DIR/event_tracking.py" track \
    --event-id "$EVENT_ID" \
    --calendar-id "$CALENDAR_ID" \
    --email-id "$EMAIL_ID" \
    --summary "$SUMMARY" \
    --start "$START"
```

### scripts/undo.sh

```shell
#!/bin/bash
# Undo recent calendar changes
# Usage: undo.sh <action> [options]
#
# Actions:
#   last                       Undo the most recent undoable change
#   --change-id <id>           Undo a specific change by ID
#   list                       List undoable changes
#
# Options:
#   --provider <provider>      Calendar provider (default: from config)
#
# Undo behavior:
#   create -> deletes the event
#   update -> restores the 'before' state
#   delete -> recreates the event (if within time window)

SCRIPTS_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPTS_DIR/utils"

# Parse action
ACTION="${1:-}"
shift 2>/dev/null || true

CHANGE_ID=""
PROVIDER=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --change-id)
            CHANGE_ID="$2"
            shift 2
            ;;
        --provider)
            PROVIDER="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# Provider will be added to each args array individually

case "$ACTION" in
    last)
        # Find most recent undoable change
        CHANGE_ID=$(python3 "$UTILS_DIR/undo_ops.py" find-last 2>/dev/null)
        if [ -z "$CHANGE_ID" ]; then
            echo "No undoable changes found." >&2
            exit 1
        fi
        echo "Undoing: $CHANGE_ID"
        ;;

    list)
        python3 "$UTILS_DIR/undo_ops.py" list
        exit 0
        ;;

    --change-id)
        if [ -z "$2" ]; then
            echo "Error: --change-id requires a value" >&2
            exit 1
        fi
        CHANGE_ID="$2"
        ;;

    "")
        echo "Usage: undo.sh <action> [options]"
        echo ""
        echo "Actions:"
        echo "  last                  Undo the most recent undoable change"
        echo "  --change-id <id>      Undo a specific change by ID"
        echo "  list                  List undoable changes"
        exit 1
        ;;

    *)
        # Assume it's a change ID directly
        CHANGE_ID="$ACTION"
        ;;
esac

if [ -z "$CHANGE_ID" ]; then
    echo "Error: No change ID specified" >&2
    exit 1
fi

# Get the change details
CHANGE_JSON=$("$SCRIPTS_DIR/changelog.sh" get --change-id "$CHANGE_ID" 2>/dev/null)
if [ -z "$CHANGE_JSON" ]; then
    echo "Error: Change $CHANGE_ID not found" >&2
    exit 1
fi

# Check if can undo
CAN_UNDO=$("$SCRIPTS_DIR/changelog.sh" can-undo --change-id "$CHANGE_ID" 2>/dev/null)
if [ "$CAN_UNDO" != "true" ]; then
    echo "Error: Change $CHANGE_ID cannot be undone (older than 24 hours or already undone)" >&2
    exit 1
fi

# Parse change details
ACTION_TYPE=$(echo "$CHANGE_JSON" | jq -r '.action')
EVENT_ID=$(echo "$CHANGE_JSON" | jq -r '.event_id')
CALENDAR_ID=$(echo "$CHANGE_JSON" | jq -r '.calendar_id // "primary"')

echo "Undoing $ACTION_TYPE for event $EVENT_ID..."

case "$ACTION_TYPE" in
    create)
        # Undo create: delete the event using calendar_ops.py
        echo "Deleting event that was created..."
        DELETE_ARGS=(delete --event-id "$EVENT_ID" --calendar-id "$CALENDAR_ID")
        if [ -n "$PROVIDER" ]; then
            DELETE_ARGS+=(--provider "$PROVIDER")
        fi
        RESULT=$(python3 "$UTILS_DIR/calendar_ops.py" "${DELETE_ARGS[@]}" 2>&1)

        if echo "$RESULT" | jq -e '.success == false' > /dev/null 2>&1; then
            echo "Warning: Event may already be deleted: $(echo "$RESULT" | jq -r '.error')" >&2
        else
            echo "Event deleted successfully"
        fi

        # Remove from tracking
        "$SCRIPTS_DIR/delete_tracked_event.sh" --event-id "$EVENT_ID" 2>/dev/null || true
        ;;

    update)
        # Undo update: restore before state using calendar_ops.py
        BEFORE_SUMMARY=$(echo "$CHANGE_JSON" | jq -r '.before.summary // empty')
        BEFORE_START=$(echo "$CHANGE_JSON" | jq -r '.before.start // empty')
        BEFORE_END=$(echo "$CHANGE_JSON" | jq -r '.before.end // empty')

        if [ -z "$BEFORE_SUMMARY" ]; then
            echo "Error: No 'before' state recorded for this update" >&2
            exit 1
        fi

        echo "Restoring previous state: \"$BEFORE_SUMMARY\""

        UPDATE_ARGS=(update --event-id "$EVENT_ID" --calendar-id "$CALENDAR_ID" --summary "$BEFORE_SUMMARY")
        if [ -n "$BEFORE_START" ]; then
            UPDATE_ARGS+=(--from "$BEFORE_START")
        fi
        if [ -n "$BEFORE_END" ]; then
            UPDATE_ARGS+=(--to "$BEFORE_END")
        fi
        if [ -n "$PROVIDER" ]; then
            UPDATE_ARGS+=(--provider "$PROVIDER")
        fi

        RESULT=$(python3 "$UTILS_DIR/calendar_ops.py" "${UPDATE_ARGS[@]}" 2>&1)

        if echo "$RESULT" | jq -e '.success == false' > /dev/null 2>&1; then
            echo "Error restoring event: $(echo "$RESULT" | jq -r '.error')" >&2
            exit 1
        fi

        echo "Event restored to previous state"

        # Update tracking
        "$SCRIPTS_DIR/update_tracked_event.sh" --event-id "$EVENT_ID" --summary "$BEFORE_SUMMARY" 2>/dev/null || true
        ;;

    delete)
        # Undo delete: recreate the event using calendar_ops.py
        BEFORE_SUMMARY=$(echo "$CHANGE_JSON" | jq -r '.before.summary // empty')
        BEFORE_START=$(echo "$CHANGE_JSON" | jq -r '.before.start // empty')
        BEFORE_END=$(echo "$CHANGE_JSON" | jq -r '.before.end // empty')

        if [ -z "$BEFORE_SUMMARY" ] || [ -z "$BEFORE_START" ]; then
            echo "Error: Insufficient 'before' state to recreate event" >&2
            exit 1
        fi

        echo "Recreating deleted event: \"$BEFORE_SUMMARY\""

        CREATE_ARGS=(create --summary "$BEFORE_SUMMARY" --from "$BEFORE_START" --to "$BEFORE_END" --calendar-id "$CALENDAR_ID")
        if [ -n "$PROVIDER" ]; then
            CREATE_ARGS+=(--provider "$PROVIDER")
        fi
        RESULT=$(python3 "$UTILS_DIR/calendar_ops.py" "${CREATE_ARGS[@]}" 2>&1)

        NEW_EVENT_ID=$(echo "$RESULT" | jq -r '.data.id // empty' 2>/dev/null)

        if [ -n "$NEW_EVENT_ID" ]; then
            echo "Event recreated with new ID: $NEW_EVENT_ID"

            # Track the new event
            "$SCRIPTS_DIR/track_event.sh" \
                --event-id "$NEW_EVENT_ID" \
                --calendar-id "$CALENDAR_ID" \
                --summary "$BEFORE_SUMMARY" \
                --start "$BEFORE_START" 2>/dev/null || true
        else
            echo "Error recreating event: $(echo "$RESULT" | jq -r '.error // .raw')" >&2
            exit 1
        fi
        ;;

    *)
        echo "Error: Unknown action type: $ACTION_TYPE" >&2
        exit 1
        ;;
esac

# Mark the change as undone
python3 "$UTILS_DIR/undo_ops.py" mark-undone --change-id "$CHANGE_ID"

echo "Undo complete. Change $CHANGE_ID has been reversed."
```

### scripts/update_invite_status.sh

```shell
#!/bin/bash
# Update the status of a pending invite event
#
# Usage: update_invite_status.sh --invite-id <id> --event-title <title> --status <status> [--event-id <cal_event_id>]
#        update_invite_status.sh --email-id <email_id> --event-title <title> --status <status> [--event-id <cal_event_id>]
#
# Status values: pending, created, dismissed, expired
#
# Examples:
#   update_invite_status.sh --invite-id inv_20260201_001 --event-title "Valentine's Day" --status created --event-id abc123
#   update_invite_status.sh --email-id 19c1c86dcc389443 --event-title "Staff Development" --status dismissed

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"
PENDING_FILE="$HOME/.openclaw/workspace/memory/email-to-calendar/pending_invites.json"

INVITE_ID=""
EMAIL_ID=""
EVENT_TITLE=""
NEW_STATUS=""
CALENDAR_EVENT_ID=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --invite-id)
            INVITE_ID="$2"
            shift 2
            ;;
        --email-id)
            EMAIL_ID="$2"
            shift 2
            ;;
        --event-title)
            EVENT_TITLE="$2"
            shift 2
            ;;
        --status)
            NEW_STATUS="$2"
            shift 2
            ;;
        --event-id)
            CALENDAR_EVENT_ID="$2"
            shift 2
            ;;
        *)
            shift
            ;;
    esac
done

# Validate inputs
if [ -z "$EVENT_TITLE" ] || [ -z "$NEW_STATUS" ]; then
    echo "Error: --event-title and --status are required" >&2
    echo "Usage: update_invite_status.sh --invite-id <id> --event-title <title> --status <status>" >&2
    exit 1
fi

if [ -z "$INVITE_ID" ] && [ -z "$EMAIL_ID" ]; then
    echo "Error: Either --invite-id or --email-id is required" >&2
    exit 1
fi

# Validate status
case "$NEW_STATUS" in
    pending|created|dismissed|expired)
        ;;
    *)
        echo "Error: Invalid status. Must be: pending, created, dismissed, expired" >&2
        exit 1
        ;;
esac

# Check if file exists
if [ ! -f "$PENDING_FILE" ]; then
    echo "Error: No pending invites file found" >&2
    exit 1
fi

# Delegate to Python implementation
python3 "$UTILS_DIR/invite_ops.py" \
    --invite-id "$INVITE_ID" \
    --email-id "$EMAIL_ID" \
    --event-title "$EVENT_TITLE" \
    --status "$NEW_STATUS" \
    --event-id "$CALENDAR_EVENT_ID"
```

### scripts/update_tracked_event.sh

```shell
#!/bin/bash
# Update a tracked event's metadata after a calendar update
# Usage: update_tracked_event.sh --event-id <id> [--summary <new_summary>] [--start <new_start>]
#
# Updates the tracked event's metadata to reflect calendar changes

SCRIPT_DIR="$(dirname "$0")"
UTILS_DIR="$SCRIPT_DIR/utils"

# Parse arguments
EVENT_ID=""
NEW_SUMMARY=""
NEW_START=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --event-id)
            EVENT_ID="$2"
            shift 2
            ;;
        --summary)
            NEW_SUMMARY="$2"
            shift 2
            ;;
        --start)
            NEW_START="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
    esac
done

if [ -z "$EVENT_ID" ]; then
    echo "Error: --event-id is required" >&2
    exit 1
fi

# Delegate to Python implementation
python3 "$UTILS_DIR/event_tracking.py" update \
    --event-id "$EVENT_ID" \
    --summary "$NEW_SUMMARY" \
    --start "$NEW_START"
```

### scripts/utils/__init__.py

```python
# email-to-calendar utils package
```

### scripts/utils/activity_ops.py

```python
#!/usr/bin/env python3
"""
Activity log operations for email-to-calendar skill.

Manages the silent audit trail for email processing sessions.
"""

import sys
import os
from datetime import datetime
from typing import Optional

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json, save_json
from common import format_timestamp

ACTIVITY_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/activity.json"
)
SESSION_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/.current_session.json"
)
MAX_SESSIONS = 50


def start_session() -> None:
    """Start a new processing session."""
    session = {
        "timestamp": datetime.now().isoformat(),
        "emails_scanned": 0,
        "emails_with_events": 0,
        "skipped": [],
        "events_extracted": []
    }
    save_json(SESSION_FILE, session)
    print("Session started")


def log_skip(email_id: str, subject: str, reason: str) -> None:
    """Log a skipped email."""
    session = load_json(SESSION_FILE, None)
    if session is None:
        print("No active session. Call start-session first.", file=sys.stderr)
        sys.exit(1)

    session["emails_scanned"] = session.get("emails_scanned", 0) + 1
    session["skipped"].append({
        "email_id": email_id,
        "subject": subject,
        "reason": reason
    })
    save_json(SESSION_FILE, session)


def log_event(
    email_id: str,
    title: str,
    action: str = "pending",
    reason: str = ""
) -> None:
    """Log an extracted event."""
    session = load_json(SESSION_FILE, None)
    if session is None:
        print("No active session. Call start-session first.", file=sys.stderr)
        sys.exit(1)

    # Only increment emails_with_events once per email
    existing_emails = set(
        e.get("email_id") for e in session.get("events_extracted", [])
    )
    if email_id not in existing_emails:
        session["emails_with_events"] = session.get("emails_with_events", 0) + 1

    entry = {
        "email_id": email_id,
        "title": title,
        "action": action
    }
    if reason:
        entry["reason"] = reason

    session["events_extracted"].append(entry)
    save_json(SESSION_FILE, session)


def end_session() -> None:
    """Finalize the current session and append to activity log."""
    session = load_json(SESSION_FILE, None)
    if session is None:
        print("No active session to end.")
        return

    # Load existing activity log
    activity = load_json(ACTIVITY_FILE, {"sessions": []})

    # Add session to log
    activity["sessions"].append(session)

    # Keep only last N sessions
    activity["sessions"] = activity["sessions"][-MAX_SESSIONS:]

    # Save activity log
    save_json(ACTIVITY_FILE, activity)

    # Remove current session file
    try:
        os.remove(os.path.expanduser(SESSION_FILE))
    except OSError:
        pass

    emails_scanned = session.get("emails_scanned", 0)
    emails_with_events = session.get("emails_with_events", 0)
    skipped = len(session.get("skipped", []))
    print(f"Session ended: {emails_scanned} scanned, {emails_with_events} with events, {skipped} skipped")


def show_activity(last_n: int = 1) -> None:
    """Show recent activity sessions."""
    activity = load_json(ACTIVITY_FILE, {"sessions": []})
    sessions = activity.get("sessions", [])

    if not sessions:
        print("No activity recorded yet.")
        return

    # Get last N sessions
    recent = sessions[-last_n:]

    for session in recent:
        ts = session.get("timestamp", "Unknown time")
        ts_formatted = format_timestamp(ts)

        print(f"\n=== Session: {ts_formatted} ===")
        print(f"Emails scanned: {session.get('emails_scanned', 0)}")
        print(f"Emails with events: {session.get('emails_with_events', 0)}")

        skipped = session.get("skipped", [])
        if skipped:
            print(f"\nSkipped ({len(skipped)}):")
            for s in skipped:
                subj = s.get("subject", "Unknown")[:50]
                reason = s.get("reason", "Unknown reason")
                print(f"  - {subj}")
                print(f"    Reason: {reason}")

        events = session.get("events_extracted", [])
        if events:
            print(f"\nEvents ({len(events)}):")
            for e in events:
                title = e.get("title", "Untitled")
                action = e.get("action", "unknown")
                reason = e.get("reason", "")
                print(f"  - {title}")
                reason_str = f" ({reason})" if reason else ""
                print(f"    Action: {action}{reason_str}")


def main():
    if len(sys.argv) < 2:
        print("Usage: activity_ops.py <action> [options]", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments from command line
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    if action == "start-session":
        start_session()

    elif action == "log-skip":
        if not args.get("email_id") or not args.get("reason"):
            print("Error: --email-id and --reason are required", file=sys.stderr)
            sys.exit(1)
        log_skip(
            email_id=args["email_id"],
            subject=args.get("subject", ""),
            reason=args["reason"]
        )

    elif action == "log-event":
        if not args.get("email_id") or not args.get("title"):
            print("Error: --email-id and --title are required", file=sys.stderr)
            sys.exit(1)
        log_event(
            email_id=args["email_id"],
            title=args["title"],
            action=args.get("action", "pending"),
            reason=args.get("reason", "")
        )

    elif action == "end-session":
        end_session()

    elif action == "show":
        last_n = int(args.get("last", 1))
        show_activity(last_n)

    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/utils/calendar_ops.py

```python
#!/usr/bin/env python3
"""
Provider-agnostic calendar operations for email-to-calendar skill.

Provides a consistent interface for calendar operations across different providers.
Currently supports: gog (Google Calendar via gog CLI)
"""

import json
import os
import subprocess
import sys
from typing import Optional, List, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json

CONFIG_FILE = os.path.expanduser("~/.config/email-to-calendar/config.json")


def get_provider(provider: Optional[str] = None) -> str:
    """Get the provider to use, from parameter or config."""
    if provider:
        return provider
    config = load_json(CONFIG_FILE, {})
    return config.get("provider", "gog")


def get_calendar_id() -> str:
    """Get the default calendar ID from config."""
    config = load_json(CONFIG_FILE, {})
    return config.get("calendar_id", "primary")


def _check_send_updates_support() -> bool:
    """Check if gog supports --send-updates flag (tonimelisma fork)."""
    try:
        result = subprocess.run(
            ["gog", "calendar", "create", "--help"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return "--send-updates" in result.stdout or "--send-updates" in result.stderr
    except Exception:
        return False


def _run_gog_command(args: List[str]) -> Dict[str, Any]:
    """Run a gog command and return structured result."""
    try:
        result = subprocess.run(
            ["gog"] + args,
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode == 0:
            # Try to parse as JSON
            try:
                data = json.loads(result.stdout) if result.stdout.strip() else None
                return {"success": True, "data": data, "raw": result.stdout}
            except json.JSONDecodeError:
                return {"success": True, "data": None, "raw": result.stdout}
        else:
            error_text = result.stderr or result.stdout
            # Check for 404/410 (event deleted externally)
            if any(x in error_text.lower() for x in ["404", "not found", "410", "gone", "does not exist", "deleted"]):
                return {
                    "success": False,
                    "error": error_text,
                    "error_type": "not_found",
                    "returncode": result.returncode
                }
            return {
                "success": False,
                "error": error_text,
                "returncode": result.returncode
            }
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Command timed out"}
    except FileNotFoundError:
        return {"success": False, "error": "gog command not found"}
    except Exception as e:
        return {"success": False, "error": str(e)}


def search_events(
    calendar_id: Optional[str] = None,
    from_dt: Optional[str] = None,
    to_dt: Optional[str] = None,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Search for calendar events in a date range.

    Args:
        calendar_id: Calendar ID (default: from config)
        from_dt: Start datetime (ISO format)
        to_dt: End datetime (ISO format)
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status and list of events or error
    """
    provider = get_provider(provider)
    calendar_id = calendar_id or get_calendar_id()

    if provider == "gog":
        args = ["calendar", "events", calendar_id, "--json"]
        if from_dt:
            args.extend(["--from", from_dt])
        if to_dt:
            args.extend(["--to", to_dt])
        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def create_event(
    summary: str,
    from_dt: str,
    to_dt: str,
    description: Optional[str] = None,
    attendees: Optional[List[str]] = None,
    calendar_id: Optional[str] = None,
    reminders: Optional[List[str]] = None,
    rrule: Optional[str] = None,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Create a new calendar event.

    Args:
        summary: Event title
        from_dt: Start datetime (ISO format)
        to_dt: End datetime (ISO format)
        description: Event description
        attendees: List of attendee email addresses
        calendar_id: Calendar ID (default: from config)
        reminders: List of reminders (e.g., ["email:1d", "popup:1h"])
        rrule: Recurrence rule (e.g., "RRULE:FREQ=DAILY;COUNT=5")
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status and event data (including id) or error
    """
    provider = get_provider(provider)
    calendar_id = calendar_id or get_calendar_id()

    if provider == "gog":
        args = ["calendar", "create", calendar_id,
                "--summary", summary,
                "--from", from_dt,
                "--to", to_dt,
                "--json"]

        if description:
            args.extend(["--description", description])

        if attendees:
            args.extend(["--attendees", ",".join(attendees)])
            # Add send-updates if supported
            if _check_send_updates_support():
                args.extend(["--send-updates", "all"])

        if reminders:
            for reminder in reminders:
                args.extend(["--reminder", reminder])

        if rrule:
            args.extend(["--rrule", rrule])

        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def update_event(
    event_id: str,
    summary: Optional[str] = None,
    from_dt: Optional[str] = None,
    to_dt: Optional[str] = None,
    description: Optional[str] = None,
    add_attendees: Optional[List[str]] = None,
    calendar_id: Optional[str] = None,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Update an existing calendar event.

    Args:
        event_id: The event ID to update
        summary: New event title
        from_dt: New start datetime (ISO format)
        to_dt: New end datetime (ISO format)
        description: New event description
        add_attendees: Attendee emails to add
        calendar_id: Calendar ID (default: from config)
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status and updated event data or error
    """
    provider = get_provider(provider)
    calendar_id = calendar_id or get_calendar_id()

    if provider == "gog":
        args = ["calendar", "update", calendar_id, event_id]

        if summary:
            args.extend(["--summary", summary])
        if from_dt:
            args.extend(["--from", from_dt])
        if to_dt:
            args.extend(["--to", to_dt])
        if description:
            args.extend(["--description", description])
        if add_attendees:
            args.extend(["--add-attendee", ",".join(add_attendees)])
            if _check_send_updates_support():
                args.extend(["--send-updates", "all"])

        args.append("--json")
        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def delete_event(
    event_id: str,
    calendar_id: Optional[str] = None,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Delete a calendar event.

    Args:
        event_id: The event ID to delete
        calendar_id: Calendar ID (default: from config)
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status or error
    """
    provider = get_provider(provider)
    calendar_id = calendar_id or get_calendar_id()

    if provider == "gog":
        args = ["calendar", "delete", calendar_id, event_id]
        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def main():
    """CLI interface for calendar operations."""
    if len(sys.argv) < 2:
        print("Usage: calendar_ops.py <action> [options]", file=sys.stderr)
        print("Actions: search, create, update, delete", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    provider = args.get("provider")
    calendar_id = args.get("calendar_id")

    if action == "search":
        from_dt = args.get("from")
        to_dt = args.get("to")
        result = search_events(calendar_id, from_dt, to_dt, provider)

    elif action == "create":
        summary = args.get("summary", "")
        from_dt = args.get("from", "")
        to_dt = args.get("to", "")
        if not summary or not from_dt or not to_dt:
            print("Error: --summary, --from, and --to required", file=sys.stderr)
            sys.exit(1)
        description = args.get("description")
        attendees = args.get("attendees", "").split(",") if args.get("attendees") else None
        reminders = args.get("reminders", "").split(",") if args.get("reminders") else None
        rrule = args.get("rrule")
        result = create_event(summary, from_dt, to_dt, description, attendees,
                             calendar_id, reminders, rrule, provider)

    elif action == "update":
        event_id = args.get("event_id", "")
        if not event_id:
            print("Error: --event-id required", file=sys.stderr)
            sys.exit(1)
        summary = args.get("summary")
        from_dt = args.get("from")
        to_dt = args.get("to")
        description = args.get("description")
        add_attendees = args.get("add_attendees", "").split(",") if args.get("add_attendees") else None
        result = update_event(event_id, summary, from_dt, to_dt, description,
                             add_attendees, calendar_id, provider)

    elif action == "delete":
        event_id = args.get("event_id", "")
        if not event_id:
            print("Error: --event-id required", file=sys.stderr)
            sys.exit(1)
        result = delete_event(event_id, calendar_id, provider)

    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
```

### scripts/utils/changelog_ops.py

```python
#!/usr/bin/env python3
"""
Changelog operations for email-to-calendar skill.

Manages the audit trail of calendar changes for undo support.
"""

import json
import sys
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json, save_json
from common import generate_indexed_id, format_timestamp, time_ago

CHANGELOG_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/changelog.json"
)
UNDO_WINDOW_HOURS = 24
MAX_CHANGES = 100


def log_create(
    event_id: str,
    calendar_id: str,
    summary: str,
    start_time: str = "",
    end_time: str = "",
    email_id: str = ""
) -> str:
    """Log a create action. Returns the change ID."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})

    change_id = generate_indexed_id("chg", len(changelog["changes"]) + 1)

    change = {
        "id": change_id,
        "timestamp": datetime.now().isoformat(),
        "action": "create",
        "event_id": event_id,
        "calendar_id": calendar_id or "primary",
        "before": None,
        "after": {
            "summary": summary,
            "start": start_time,
            "end": end_time
        },
        "source_email_id": email_id if email_id else None,
        "can_undo": True
    }

    changelog["changes"].append(change)
    changelog["changes"] = changelog["changes"][-MAX_CHANGES:]
    save_json(CHANGELOG_FILE, changelog)

    return change_id


def log_update(
    event_id: str,
    calendar_id: str,
    before_json: str = "",
    after_json: str = "",
    email_id: str = ""
) -> str:
    """Log an update action. Returns the change ID."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})

    # Parse before/after JSON
    try:
        before = json.loads(before_json) if before_json else None
    except json.JSONDecodeError:
        before = None

    try:
        after = json.loads(after_json) if after_json else None
    except json.JSONDecodeError:
        after = None

    change_id = generate_indexed_id("chg", len(changelog["changes"]) + 1)

    change = {
        "id": change_id,
        "timestamp": datetime.now().isoformat(),
        "action": "update",
        "event_id": event_id,
        "calendar_id": calendar_id or "primary",
        "before": before,
        "after": after,
        "source_email_id": email_id if email_id else None,
        "can_undo": True
    }

    changelog["changes"].append(change)
    changelog["changes"] = changelog["changes"][-MAX_CHANGES:]
    save_json(CHANGELOG_FILE, changelog)

    return change_id


def log_delete(
    event_id: str,
    calendar_id: str,
    before_json: str = ""
) -> str:
    """Log a delete action. Returns the change ID."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})

    try:
        before = json.loads(before_json) if before_json else None
    except json.JSONDecodeError:
        before = None

    change_id = generate_indexed_id("chg", len(changelog["changes"]) + 1)

    change = {
        "id": change_id,
        "timestamp": datetime.now().isoformat(),
        "action": "delete",
        "event_id": event_id,
        "calendar_id": calendar_id or "primary",
        "before": before,
        "after": None,
        "source_email_id": None,
        "can_undo": True
    }

    changelog["changes"].append(change)
    changelog["changes"] = changelog["changes"][-MAX_CHANGES:]
    save_json(CHANGELOG_FILE, changelog)

    return change_id


def list_changes(last_n: int = 10) -> None:
    """Print recent changes to stdout."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})
    changes = changelog.get("changes", [])

    if not changes:
        print("No changes recorded yet.")
        return

    undo_window = timedelta(hours=UNDO_WINDOW_HOURS)
    recent = list(reversed(changes[-last_n:]))
    now = datetime.now()

    print(f"Recent changes (last {len(recent)}):\n")

    for change in recent:
        change_id = change.get("id", "unknown")
        ts = change.get("timestamp", "")
        action = change.get("action", "unknown")
        event_id = change.get("event_id", "")

        # Check if still within undo window
        try:
            change_time = datetime.fromisoformat(ts)
            can_undo = (now - change_time) < undo_window and change.get("can_undo", False)
        except (ValueError, TypeError):
            can_undo = False

        undo_marker = " [can undo]" if can_undo else ""
        ts_str = format_timestamp(ts)

        # Get summary from before or after
        if action == "create":
            summary = change.get("after", {}).get("summary", "Unknown")
        elif action == "update":
            summary = (
                change.get("after", {}).get("summary") or
                change.get("before", {}).get("summary", "Unknown")
            )
        else:  # delete
            summary = change.get("before", {}).get("summary", "Unknown")

        print(f'{change_id}: {action.upper()} "{summary}"{undo_marker}')
        print(f"  Time: {ts_str}")
        print(f"  Event ID: {event_id}")

        if action == "update":
            before = change.get("before", {})
            after = change.get("after", {})
            changes_made = []
            if before.get("summary") != after.get("summary"):
                changes_made.append(
                    f'title: "{before.get("summary")}" -> "{after.get("summary")}"'
                )
            if before.get("start") != after.get("start"):
                changes_made.append(
                    f"start: {before.get('start')} -> {after.get('start')}"
                )
            if changes_made:
                print(f"  Changes: {'; '.join(changes_made)}")

        print()


def get_change(change_id: str) -> None:
    """Print a specific change as JSON."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})

    for change in changelog.get("changes", []):
        if change.get("id") == change_id:
            print(json.dumps(change, indent=2))
            return

    print(f"Change {change_id} not found", file=sys.stderr)
    sys.exit(1)


def can_undo(change_id: str) -> None:
    """Check if a change can be undone. Prints 'true' or 'false'."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})
    undo_window = timedelta(hours=UNDO_WINDOW_HOURS)
    now = datetime.now()

    for change in changelog.get("changes", []):
        if change.get("id") == change_id:
            if not change.get("can_undo", False):
                print("false")
                return

            try:
                change_time = datetime.fromisoformat(change.get("timestamp", ""))
                if (now - change_time) < undo_window:
                    print("true")
                    return
            except (ValueError, TypeError):
                pass

            print("false")
            return

    print("false")
    sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("Usage: changelog_ops.py <action> [options]", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments from command line
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    if action == "log-create":
        change_id = log_create(
            event_id=args.get("event_id", ""),
            calendar_id=args.get("calendar_id", "primary"),
            summary=args.get("summary", ""),
            start_time=args.get("start", ""),
            end_time=args.get("end", ""),
            email_id=args.get("email_id", "")
        )
        print(change_id)

    elif action == "log-update":
        change_id = log_update(
            event_id=args.get("event_id", ""),
            calendar_id=args.get("calendar_id", "primary"),
            before_json=args.get("before_json", ""),
            after_json=args.get("after_json", ""),
            email_id=args.get("email_id", "")
        )
        print(change_id)

    elif action == "log-delete":
        change_id = log_delete(
            event_id=args.get("event_id", ""),
            calendar_id=args.get("calendar_id", "primary"),
            before_json=args.get("before_json", "")
        )
        print(change_id)

    elif action == "list":
        last_n = int(args.get("last", 10))
        list_changes(last_n)

    elif action == "get":
        get_change(args.get("change_id", ""))

    elif action == "can-undo":
        can_undo(args.get("change_id", ""))

    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/utils/common.py

```python
#!/usr/bin/env python3
"""
Shared utility functions for email-to-calendar skill.

Provides common operations used across multiple scripts.
"""

from datetime import datetime
from typing import Optional


def get_day_of_week(date_str: str) -> str:
    """
    Get day of week name from a date string.

    Args:
        date_str: Date in YYYY-MM-DD format

    Returns:
        Day name (e.g., 'Monday') or empty string if parsing fails
    """
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        return dt.strftime('%A')
    except (ValueError, TypeError):
        return ""


def format_timestamp(iso_str: str, fmt: str = '%Y-%m-%d %H:%M') -> str:
    """
    Format an ISO timestamp string to a human-readable format.

    Args:
        iso_str: ISO format timestamp
        fmt: Output format (default: 'YYYY-MM-DD HH:MM')

    Returns:
        Formatted timestamp or original string if parsing fails
    """
    try:
        dt = datetime.fromisoformat(iso_str)
        return dt.strftime(fmt)
    except (ValueError, TypeError):
        return iso_str


def generate_id(prefix: str) -> str:
    """
    Generate a unique ID with timestamp and counter placeholder.

    Args:
        prefix: ID prefix (e.g., 'chg', 'inv', 'act')

    Returns:
        Generated ID like 'chg_20260202_143000'
    """
    now = datetime.now()
    return f"{prefix}_{now.strftime('%Y%m%d_%H%M%S')}"


def generate_indexed_id(prefix: str, index: int) -> str:
    """
    Generate a unique ID with timestamp and index.

    Args:
        prefix: ID prefix (e.g., 'chg', 'inv')
        index: Sequential index number

    Returns:
        Generated ID like 'chg_20260202_143000_001'
    """
    now = datetime.now()
    return f"{prefix}_{now.strftime('%Y%m%d_%H%M%S')}_{index:03d}"


def time_ago(iso_timestamp: str) -> str:
    """
    Get a human-readable 'time ago' string.

    Args:
        iso_timestamp: ISO format timestamp

    Returns:
        String like '5 minutes ago' or '2.5 hours ago'
    """
    try:
        dt = datetime.fromisoformat(iso_timestamp)
        delta = datetime.now() - dt
        hours = delta.total_seconds() / 3600

        if hours < 1:
            minutes = int(delta.total_seconds() / 60)
            return f"{minutes} minutes ago"
        else:
            return f"{hours:.1f} hours ago"
    except (ValueError, TypeError):
        return ""
```

### scripts/utils/date_parser.py

```python
#!/usr/bin/env python3
"""
Shared date and time parsing utilities for email-to-calendar skill.

Usage:
    python3 date_parser.py date "February 11, 2026"
    python3 date_parser.py time "2:30 PM"

Returns ISO format or empty string if parsing fails.
"""

import sys
import re
from datetime import datetime

MONTH_MAP = {
    'january': 1, 'february': 2, 'march': 3, 'april': 4,
    'may': 5, 'june': 6, 'july': 7, 'august': 8,
    'september': 9, 'october': 10, 'november': 11, 'december': 12,
    'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'jun': 6,
    'jul': 7, 'aug': 8, 'sep': 9, 'sept': 9, 'oct': 10,
    'nov': 11, 'dec': 12
}

DATE_FORMATS = [
    '%B %d, %Y', '%b %d, %Y',
    '%d %B %Y', '%d %b %Y',
    '%m/%d/%Y', '%d/%m/%Y',
    '%Y-%m-%d', '%Y/%m/%d'
]


def parse_date(date_str: str) -> str:
    """Parse various date formats to ISO format (YYYY-MM-DD)."""
    date_str = date_str.strip()

    # Try standard formats
    for fmt in DATE_FORMATS:
        try:
            dt = datetime.strptime(date_str, fmt)
            return dt.strftime('%Y-%m-%d')
        except ValueError:
            pass

    # Try regex pattern for "Month DD, YYYY" variations
    pattern = r'(\w+)\s+(\d{1,2}),?\s+(\d{4})'
    match = re.search(pattern, date_str, re.I)
    if match:
        month_name, day, year = match.groups()
        month_num = MONTH_MAP.get(month_name.lower())
        if month_num:
            return f'{year}-{month_num:02d}-{int(day):02d}'

    return ''


def parse_time(time_str: str) -> str:
    """Parse various time formats to HH:MM format."""
    if not time_str:
        return ''

    time_str = time_str.strip()

    # Pattern: HH:MM AM/PM or HH:MM
    pattern1 = r'(\d{1,2}):(\d{2})\s*(am|pm)?'
    match = re.search(pattern1, time_str, re.I)
    if match:
        hour, minute, ampm = int(match.group(1)), int(match.group(2)), match.group(3)
        if ampm:
            ampm = ampm.lower()
            if ampm == 'pm' and hour != 12:
                hour += 12
            elif ampm == 'am' and hour == 12:
                hour = 0
        return f'{hour:02d}:{minute:02d}'

    # Pattern: H AM/PM (no minutes)
    pattern2 = r'(\d{1,2})\s*(am|pm)'
    match = re.search(pattern2, time_str, re.I)
    if match:
        hour, ampm = int(match.group(1)), match.group(2).lower()
        if ampm == 'pm' and hour != 12:
            hour += 12
        elif ampm == 'am' and hour == 12:
            hour = 0
        return f'{hour:02d}:00'

    return ''


def main():
    if len(sys.argv) < 3:
        print("Usage: date_parser.py <date|time> <value>", file=sys.stderr)
        sys.exit(1)

    mode = sys.argv[1]
    value = sys.argv[2]

    if mode == 'date':
        print(parse_date(value))
    elif mode == 'time':
        print(parse_time(value))
    else:
        print(f"Unknown mode: {mode}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/utils/disposition_ops.py

```python
#!/usr/bin/env python3
"""
Email disposition operations for email-to-calendar skill.

Provides functions to mark emails as read and archive them based on config settings.
"""

import json
import os
import sys
from typing import Dict, Any, Optional, List

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json
from email_ops import modify_email, get_provider

CONFIG_FILE = os.path.expanduser("~/.config/email-to-calendar/config.json")


def get_disposition_settings(config_file: Optional[str] = None) -> Dict[str, bool]:
    """
    Get email disposition settings from config.

    Args:
        config_file: Optional path to config file (for testing)

    Returns:
        Dict with keys: mark_read, archive, auto_dispose_calendar_replies
        All default to True if not specified
    """
    config_path = config_file or CONFIG_FILE
    config = load_json(config_path, {})
    email_handling = config.get("email_handling", {})

    return {
        "mark_read": email_handling.get("mark_read", True),
        "archive": email_handling.get("archive", True),
        "auto_dispose_calendar_replies": email_handling.get("auto_dispose_calendar_replies", True)
    }


def disposition_email(
    email_id: str,
    settings: Optional[Dict[str, bool]] = None,
    mark_read: Optional[bool] = None,
    archive: Optional[bool] = None,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Apply disposition (mark read/archive) to an email based on config.

    Args:
        email_id: The email message ID
        settings: Optional settings dict to override config
        mark_read: Optional override for mark_read setting
        archive: Optional override for archive setting
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status, actions taken, and any error
    """
    if not email_id:
        return {"success": False, "error": "email_id is required", "actions": []}

    # Get settings from config if not provided
    if settings is None:
        settings = get_disposition_settings()

    # Allow explicit overrides
    should_mark_read = mark_read if mark_read is not None else settings.get("mark_read", True)
    should_archive = archive if archive is not None else settings.get("archive", True)

    actions = []
    remove_labels: List[str] = []

    # Build list of labels to remove
    if should_mark_read:
        remove_labels.append("UNREAD")
        actions.append("mark_read")

    if should_archive:
        remove_labels.append("INBOX")
        actions.append("archive")

    # If no actions needed, return success
    if not remove_labels:
        return {"success": True, "actions": [], "message": "No disposition actions configured"}

    # Perform the modification
    result = modify_email(email_id, remove_labels=remove_labels, provider=provider)

    if result.get("success"):
        return {
            "success": True,
            "actions": actions,
            "email_id": email_id,
            "labels_removed": remove_labels
        }
    else:
        return {
            "success": False,
            "error": result.get("error", "Unknown error"),
            "actions": [],
            "email_id": email_id
        }


def is_calendar_reply(subject: str) -> bool:
    """
    Check if an email subject indicates it's a calendar reply.

    Args:
        subject: Email subject line

    Returns:
        True if it matches calendar reply patterns
    """
    if not subject:
        return False

    subject_lower = subject.lower()
    patterns = [
        "accepted:",
        "declined:",
        "tentative:",
        "updated invitation:",
        "cancelled:",
        "canceled:",  # US spelling
    ]

    return any(subject_lower.startswith(p) for p in patterns)


def main():
    """CLI interface for disposition operations."""
    if len(sys.argv) < 2:
        print("Usage: disposition_ops.py <action> [options]", file=sys.stderr)
        print("Actions: disposition, settings", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    if action == "disposition":
        email_id = args.get("email_id", "")
        if not email_id:
            print("Error: --email-id required", file=sys.stderr)
            sys.exit(1)

        # Parse optional overrides
        mark_read = None
        archive = None

        if args.get("mark_read") is not None:
            mark_read = str(args.get("mark_read")).lower() == "true"
        if args.get("no_mark_read"):
            mark_read = False
        if args.get("archive") is not None:
            archive = str(args.get("archive")).lower() == "true"
        if args.get("no_archive"):
            archive = False

        result = disposition_email(
            email_id,
            mark_read=mark_read,
            archive=archive,
            provider=args.get("provider")
        )

    elif action == "settings":
        result = get_disposition_settings()

    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get("success", True) else 1)


if __name__ == "__main__":
    main()
```

### scripts/utils/email_ops.py

```python
#!/usr/bin/env python3
"""
Provider-agnostic email operations for email-to-calendar skill.

Provides a consistent interface for email operations across different providers.
Currently supports: gog (Gmail via gog CLI)
"""

import json
import os
import subprocess
import sys
from typing import Optional, List, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json

CONFIG_FILE = os.path.expanduser("~/.config/email-to-calendar/config.json")


def get_provider(provider: Optional[str] = None) -> str:
    """Get the provider to use, from parameter or config."""
    if provider:
        return provider
    config = load_json(CONFIG_FILE, {})
    return config.get("provider", "gog")


def get_gmail_account() -> str:
    """Get the Gmail account from config."""
    config = load_json(CONFIG_FILE, {})
    return config.get("gmail_account", "")


def _run_gog_command(args: List[str]) -> Dict[str, Any]:
    """Run a gog command and return structured result."""
    try:
        result = subprocess.run(
            ["gog"] + args,
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            # Try to parse as JSON
            try:
                data = json.loads(result.stdout) if result.stdout.strip() else None
                return {"success": True, "data": data, "raw": result.stdout}
            except json.JSONDecodeError:
                return {"success": True, "data": None, "raw": result.stdout}
        else:
            return {
                "success": False,
                "error": result.stderr or result.stdout,
                "returncode": result.returncode
            }
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Command timed out"}
    except FileNotFoundError:
        return {"success": False, "error": "gog command not found"}
    except Exception as e:
        return {"success": False, "error": str(e)}


def read_email(email_id: str, provider: Optional[str] = None) -> Dict[str, Any]:
    """
    Read a single email by ID.

    Args:
        email_id: The email message ID
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status and email data or error
    """
    provider = get_provider(provider)

    if provider == "gog":
        account = get_gmail_account()
        args = ["gmail", "get", email_id]
        if account:
            args.extend(["--account", account])
        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def search_emails(
    query: str,
    max_results: int = 20,
    include_body: bool = False,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Search for emails matching a query.

    Args:
        query: Search query (e.g., "in:inbox is:unread")
        max_results: Maximum number of results
        include_body: Whether to include email body content
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status and list of emails or error
    """
    provider = get_provider(provider)

    if provider == "gog":
        account = get_gmail_account()
        args = ["gmail", "messages", "search", query, "--max", str(max_results)]
        if include_body:
            args.append("--include-body")
        if account:
            args.extend(["--account", account])
        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def modify_email(
    email_id: str,
    remove_labels: Optional[List[str]] = None,
    add_labels: Optional[List[str]] = None,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Modify an email (add/remove labels).

    Args:
        email_id: The email message ID
        remove_labels: Labels to remove (e.g., ["UNREAD"])
        add_labels: Labels to add
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status or error
    """
    provider = get_provider(provider)

    if provider == "gog":
        account = get_gmail_account()
        args = ["gmail", "modify", email_id]

        if remove_labels:
            args.extend(["--remove-labels", ",".join(remove_labels)])
        if add_labels:
            args.extend(["--add-labels", ",".join(add_labels)])
        if account:
            args.extend(["--account", account])

        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def send_email(
    to: str,
    subject: str,
    body: str,
    provider: Optional[str] = None
) -> Dict[str, Any]:
    """
    Send an email.

    Args:
        to: Recipient email address
        subject: Email subject
        body: Email body text
        provider: Provider to use (default: from config)

    Returns:
        Dict with success status or error
    """
    provider = get_provider(provider)

    if provider == "gog":
        account = get_gmail_account()
        args = ["gmail", "send", "--to", to, "--subject", subject, "--body", body]
        if account:
            args.extend(["--account", account])
        return _run_gog_command(args)
    else:
        return {"success": False, "error": f"Unknown provider: {provider}"}


def main():
    """CLI interface for email operations."""
    if len(sys.argv) < 2:
        print("Usage: email_ops.py <action> [options]", file=sys.stderr)
        print("Actions: read, search, modify, send", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    provider = args.get("provider")

    if action == "read":
        email_id = args.get("email_id", "")
        if not email_id:
            print("Error: --email-id required", file=sys.stderr)
            sys.exit(1)
        result = read_email(email_id, provider)

    elif action == "search":
        query = args.get("query", "")
        if not query:
            print("Error: --query required", file=sys.stderr)
            sys.exit(1)
        max_results = int(args.get("max", 20))
        include_body = args.get("include_body", False) == True or args.get("include_body", "") == "true"
        result = search_emails(query, max_results, include_body, provider)

    elif action == "modify":
        email_id = args.get("email_id", "")
        if not email_id:
            print("Error: --email-id required", file=sys.stderr)
            sys.exit(1)
        remove_labels = args.get("remove_labels", "").split(",") if args.get("remove_labels") else None
        add_labels = args.get("add_labels", "").split(",") if args.get("add_labels") else None
        result = modify_email(email_id, remove_labels, add_labels, provider)

    elif action == "send":
        to = args.get("to", "")
        subject = args.get("subject", "")
        body = args.get("body", "")
        if not to or not subject:
            print("Error: --to and --subject required", file=sys.stderr)
            sys.exit(1)
        result = send_email(to, subject, body, provider)

    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
```

### scripts/utils/event_tracking.py

```python
#!/usr/bin/env python3
"""
Event tracking operations for email-to-calendar skill.

Manages tracking of calendar events for duplicate detection and updates.
"""

import json
import sys
import os
from datetime import datetime
from typing import Optional, List, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json, save_json

EVENTS_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/events.json"
)


def track_event(
    event_id: str,
    calendar_id: str = "primary",
    email_id: str = "",
    summary: str = "",
    start: str = ""
) -> None:
    """Track a new or updated event."""
    data = load_json(EVENTS_FILE, {"events": []})
    created_at = datetime.now().isoformat()

    # Check if event already tracked
    existing = next(
        (e for e in data["events"] if e["event_id"] == event_id),
        None
    )

    if existing:
        # Update existing entry
        existing["summary"] = summary
        existing["start"] = start
        existing["updated_at"] = created_at
        if email_id:
            existing["email_id"] = email_id
    else:
        # Add new entry
        new_event = {
            "event_id": event_id,
            "calendar_id": calendar_id,
            "email_id": email_id if email_id else None,
            "summary": summary,
            "start": start,
            "created_at": created_at,
            "updated_at": None
        }
        data["events"].append(new_event)

    save_json(EVENTS_FILE, data)
    print(f"Tracked event: {event_id}")


def update_tracked_event(
    event_id: str,
    summary: str = "",
    start: str = ""
) -> None:
    """Update a tracked event's metadata."""
    data = load_json(EVENTS_FILE, {"events": []})

    found = False
    for event in data.get("events", []):
        if event.get("event_id") == event_id:
            if summary:
                event["summary"] = summary
            if start:
                event["start"] = start
            event["updated_at"] = datetime.now().isoformat()
            found = True
            break

    if not found:
        print(f"Warning: Event {event_id} not found in tracking", file=sys.stderr)
        sys.exit(1)

    save_json(EVENTS_FILE, data)
    print(f"Updated tracked event: {event_id}")


def delete_tracked_event(event_id: str) -> None:
    """Delete an event from tracking."""
    data = load_json(EVENTS_FILE, {"events": []})

    original_count = len(data.get("events", []))
    data["events"] = [
        e for e in data.get("events", [])
        if e.get("event_id") != event_id
    ]
    new_count = len(data["events"])

    if original_count == new_count:
        print(f"Warning: Event {event_id} not found in tracking", file=sys.stderr)
    else:
        save_json(EVENTS_FILE, data)
        print(f"Deleted tracked event: {event_id}")


def lookup_events(
    search_type: str,
    search_value: str = "",
    validate: bool = False,
    script_dir: str = "",
    provider: str = ""
) -> None:
    """Look up tracked events and print as JSON."""
    import subprocess

    # Import calendar_ops for validation
    from calendar_ops import search_events

    data = load_json(EVENTS_FILE, {"events": []})
    events = data.get("events", [])

    if search_type == "list":
        results = events
    elif search_type == "email_id":
        results = [e for e in events if e.get("email_id") == search_value]
    elif search_type == "event_id":
        results = [e for e in events if e.get("event_id") == search_value]
    elif search_type == "summary":
        search_lower = search_value.lower()
        results = [
            e for e in events
            if search_lower in e.get("summary", "").lower()
        ]
    else:
        results = []

    # If validation requested, check each result and remove orphans
    if validate and results:
        valid_results = []
        for event in results:
            event_id = event.get("event_id")
            calendar_id = event.get("calendar_id", "primary")

            try:
                start = event.get("start", "")
                if start:
                    date_part = start.split("T")[0]
                    from_dt = f"{date_part}T00:00:00"
                    to_dt = f"{date_part}T23:59:59"

                    # Use calendar_ops.search_events instead of direct gog call
                    search_result = search_events(
                        calendar_id=calendar_id,
                        from_dt=from_dt,
                        to_dt=to_dt,
                        provider=provider if provider else None
                    )

                    if search_result.get("success"):
                        cal_events = search_result.get("data", []) or []
                        found = any(e.get("id") == event_id for e in cal_events)
                        if found:
                            valid_results.append(event)
                        else:
                            print(f"Orphaned event detected: {event_id} - removing from tracking", file=sys.stderr)
                            if script_dir:
                                subprocess.run(
                                    f'{script_dir}/delete_tracked_event.sh --event-id "{event_id}"',
                                    shell=True, capture_output=True
                                )
                    else:
                        # On error, assume event still exists
                        valid_results.append(event)
                else:
                    valid_results.append(event)
            except Exception:
                valid_results.append(event)

        results = valid_results

    print(json.dumps(results, indent=2))


def main():
    if len(sys.argv) < 2:
        print("Usage: event_tracking.py <action> [options]", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    if action == "track":
        track_event(
            event_id=args.get("event_id", ""),
            calendar_id=args.get("calendar_id", "primary"),
            email_id=args.get("email_id", ""),
            summary=args.get("summary", ""),
            start=args.get("start", "")
        )

    elif action == "update":
        update_tracked_event(
            event_id=args.get("event_id", ""),
            summary=args.get("summary", ""),
            start=args.get("start", "")
        )

    elif action == "delete":
        delete_tracked_event(args.get("event_id", ""))

    elif action == "lookup":
        lookup_events(
            search_type=args.get("type", "list"),
            search_value=args.get("value", ""),
            validate=args.get("validate", False) == True or args.get("validate", "") == "true",
            script_dir=args.get("script_dir", ""),
            provider=args.get("provider", "")
        )

    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/utils/invite_ops.py

```python
#!/usr/bin/env python3
"""
Invite status operations for email-to-calendar skill.

Manages updating the status of pending calendar invites.
"""

import sys
import os
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json, save_json

PENDING_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/pending_invites.json"
)


def update_invite_status(
    invite_id: str = "",
    email_id: str = "",
    event_title: str = "",
    new_status: str = "",
    calendar_event_id: str = ""
) -> None:
    """Update the status of a pending invite event."""
    data = load_json(PENDING_FILE, {"invites": []})

    updated = False
    for invite in data.get("invites", []):
        # Match by invite_id or email_id
        if invite_id and invite.get("id") != invite_id:
            continue
        if email_id and invite.get("email_id") != email_id:
            continue

        # Find and update the event
        for event in invite.get("events", []):
            # Match by exact title or partial match
            event_name = event.get("title", "")
            if event_name == event_title or event_title.lower() in event_name.lower():
                event["status"] = new_status
                if calendar_event_id:
                    event["event_id"] = calendar_event_id
                event["updated_at"] = datetime.now().isoformat()
                updated = True
                print(f"Updated '{event_name}' to status: {new_status}")
                break

        if updated:
            break

    if not updated:
        print(f"Warning: No matching event found for '{event_title}'", file=sys.stderr)
        sys.exit(1)

    save_json(PENDING_FILE, data)


def main():
    # Parse arguments
    args = {}
    i = 1
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    # Validate required arguments
    if not args.get("event_title") or not args.get("status"):
        print("Error: --event-title and --status are required", file=sys.stderr)
        sys.exit(1)

    if not args.get("invite_id") and not args.get("email_id"):
        print("Error: Either --invite-id or --email-id is required", file=sys.stderr)
        sys.exit(1)

    # Validate status
    valid_statuses = ["pending", "created", "dismissed", "expired"]
    if args.get("status") not in valid_statuses:
        print(f"Error: Invalid status. Must be: {', '.join(valid_statuses)}", file=sys.stderr)
        sys.exit(1)

    update_invite_status(
        invite_id=args.get("invite_id", ""),
        email_id=args.get("email_id", ""),
        event_title=args.get("event_title", ""),
        new_status=args.get("status", ""),
        calendar_event_id=args.get("event_id", "")
    )


if __name__ == "__main__":
    main()
```

### scripts/utils/json_store.py

```python
#!/usr/bin/env python3
"""
Shared JSON file operations for email-to-calendar skill.

Provides consistent file handling with atomic writes and error handling.
"""

import json
import os
from pathlib import Path
from typing import Any, Optional


def ensure_dir(filepath: str) -> None:
    """Ensure the directory for a file path exists."""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)


def load_json(filepath: str, default: Optional[Any] = None) -> Any:
    """
    Load JSON from a file.

    Args:
        filepath: Path to the JSON file
        default: Default value if file doesn't exist or is invalid

    Returns:
        Parsed JSON data or the default value
    """
    filepath = os.path.expanduser(filepath)
    if default is None:
        default = {}

    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(filepath: str, data: Any, indent: int = 2) -> None:
    """
    Save data as JSON to a file.

    Creates parent directories if they don't exist.

    Args:
        filepath: Path to the JSON file
        data: Data to serialize as JSON
        indent: Indentation level (default: 2)
    """
    filepath = os.path.expanduser(filepath)
    ensure_dir(filepath)

    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent)
```

### scripts/utils/pending_ops.py

```python
#!/usr/bin/env python3
"""
Pending invites operations for email-to-calendar skill.

Manages pending calendar invites that need user action.
"""

import json
import sys
import os
from datetime import datetime
from typing import List, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json, save_json
from common import get_day_of_week

PENDING_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/pending_invites.json"
)
MAX_REMINDERS = 3


def add_pending_invite(email_id: str, email_subject: str, events: List[Dict]) -> str:
    """Add or update a pending invite with events.

    Args:
        email_id: The email message ID
        email_subject: The email subject line
        events: List of event dicts with keys: title, date, time (optional), status

    Returns:
        The invite ID (new or existing)
    """
    data = load_json(PENDING_FILE, {"invites": []})

    # Check if invite already exists for this email
    existing = next(
        (inv for inv in data["invites"] if inv.get("email_id") == email_id),
        None
    )

    if existing:
        # Update existing invite
        existing["events"] = events
        existing["updated_at"] = datetime.now().isoformat()
        invite_id = existing["id"]
    else:
        # Create new invite
        invite_id = f"inv_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(data['invites'])+1:03d}"
        data["invites"].append({
            "id": invite_id,
            "email_id": email_id,
            "email_subject": email_subject,
            "events": events,
            "created_at": datetime.now().isoformat(),
            "reminder_count": 0,
            "last_reminded": None
        })

    save_json(PENDING_FILE, data)
    return invite_id


def list_pending_summary(
    today: str,
    update_reminded: bool = False,
    auto_dismiss: bool = False
) -> None:
    """Print human-readable summary of pending invites."""
    data = load_json(PENDING_FILE, {"invites": []})

    pending_events = []
    auto_dismissed_count = 0
    modified = False

    for invite in data.get("invites", []):
        email_subject = invite.get("email_subject", "Unknown source")
        email_id = invite.get("email_id", "")
        reminder_count = invite.get("reminder_count", 0)

        # Check if this invite should be auto-dismissed
        if auto_dismiss and reminder_count >= MAX_REMINDERS:
            for event in invite.get("events", []):
                if event.get("status") == "pending":
                    event["status"] = "auto_dismissed"
                    event["auto_dismissed_at"] = datetime.now().isoformat()
                    auto_dismissed_count += 1
                    modified = True
            continue

        for event in invite.get("events", []):
            event_date = event.get("date", "")
            if event.get("status") == "pending" and event_date >= today:
                day_of_week = get_day_of_week(event_date)
                pending_events.append({
                    "title": event.get("title", "Untitled"),
                    "date": event_date,
                    "day": day_of_week,
                    "time": event.get("time", ""),
                    "source": email_subject,
                    "email_id": email_id,
                    "reminder_count": reminder_count
                })

    # Update reminder tracking if requested
    if update_reminded and pending_events:
        now_iso = datetime.now().isoformat()
        seen_invites = set()
        for invite in data.get("invites", []):
            email_id = invite.get("email_id", "")
            if email_id in [e["email_id"] for e in pending_events] and email_id not in seen_invites:
                invite["last_reminded"] = now_iso
                invite["reminder_count"] = invite.get("reminder_count", 0) + 1
                seen_invites.add(email_id)
                modified = True

    # Save if modified
    if modified:
        save_json(PENDING_FILE, data)

    if auto_dismissed_count > 0:
        print(f"({auto_dismissed_count} event(s) auto-dismissed after {MAX_REMINDERS} ignored reminders)\n")

    if not pending_events:
        print("No pending invites found.")
    else:
        print(f"You have {len(pending_events)} pending calendar invite(s):\n")
        for i, evt in enumerate(pending_events, 1):
            time_str = f" at {evt['time']}" if evt["time"] else ""
            day_str = f" ({evt['day']})" if evt["day"] else ""
            reminder_marker = f" [reminded {evt['reminder_count']}x]" if evt["reminder_count"] > 0 else ""

            print(f"{i}. {evt['title']} - {evt['date']}{day_str}{time_str}{reminder_marker}")
            print(f"   From: {evt['source']}")

        print("\nReply with numbers to create (e.g., '1, 2'), 'all', or 'none' to dismiss.")


def list_pending_json(
    today: str,
    update_reminded: bool = False,
    auto_dismiss: bool = False
) -> None:
    """Print JSON array of pending invites."""
    data = load_json(PENDING_FILE, {"invites": []})

    pending_events = []
    modified = False

    for invite in data.get("invites", []):
        invite_id = invite.get("id", "")
        email_subject = invite.get("email_subject", "")
        email_id = invite.get("email_id", "")
        reminder_count = invite.get("reminder_count", 0)
        last_reminded = invite.get("last_reminded")

        # Check if this invite should be auto-dismissed
        if auto_dismiss and reminder_count >= MAX_REMINDERS:
            for event in invite.get("events", []):
                if event.get("status") == "pending":
                    event["status"] = "auto_dismissed"
                    event["auto_dismissed_at"] = datetime.now().isoformat()
                    modified = True
            continue

        for event in invite.get("events", []):
            event_date = event.get("date", "")
            if event.get("status") == "pending" and event_date >= today:
                pending_events.append({
                    "invite_id": invite_id,
                    "email_id": email_id,
                    "email_subject": email_subject,
                    "title": event.get("title", ""),
                    "date": event_date,
                    "day_of_week": get_day_of_week(event_date),
                    "time": event.get("time", ""),
                    "reminder_count": reminder_count,
                    "last_reminded": last_reminded
                })

    # Update reminder tracking if requested
    if update_reminded and pending_events:
        now_iso = datetime.now().isoformat()
        seen_invites = set()
        for invite in data.get("invites", []):
            email_id = invite.get("email_id", "")
            if email_id in [e["email_id"] for e in pending_events] and email_id not in seen_invites:
                invite["last_reminded"] = now_iso
                invite["reminder_count"] = invite.get("reminder_count", 0) + 1
                seen_invites.add(email_id)
                modified = True

    # Save if modified
    if modified:
        save_json(PENDING_FILE, data)

    print(json.dumps(pending_events, indent=2))


def main():
    # Parse arguments
    today = datetime.now().strftime("%Y-%m-%d")
    summary_mode = False
    update_reminded = False
    auto_dismiss = False
    action = "list"  # default action
    email_id = ""
    email_subject = ""
    events_json = ""

    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == "add":
            action = "add"
        elif arg == "list":
            action = "list"
        elif arg == "--summary":
            summary_mode = True
        elif arg == "--update-reminded":
            update_reminded = True
        elif arg == "--auto-dismiss":
            auto_dismiss = True
        elif arg == "--today" and i + 1 < len(sys.argv):
            today = sys.argv[i + 1]
            i += 1
        elif arg == "--email-id" and i + 1 < len(sys.argv):
            email_id = sys.argv[i + 1]
            i += 1
        elif arg == "--email-subject" and i + 1 < len(sys.argv):
            email_subject = sys.argv[i + 1]
            i += 1
        elif arg == "--events-json" and i + 1 < len(sys.argv):
            events_json = sys.argv[i + 1]
            i += 1
        i += 1

    if action == "add":
        if not email_id:
            print("Error: --email-id is required for add action", file=sys.stderr)
            sys.exit(1)
        if not events_json:
            print("Error: --events-json is required for add action", file=sys.stderr)
            sys.exit(1)

        try:
            events = json.loads(events_json)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in --events-json: {e}", file=sys.stderr)
            sys.exit(1)

        invite_id = add_pending_invite(email_id, email_subject, events)
        print(json.dumps({"success": True, "invite_id": invite_id}))
    elif summary_mode:
        list_pending_summary(today, update_reminded, auto_dismiss)
    else:
        list_pending_json(today, update_reminded, auto_dismiss)


if __name__ == "__main__":
    main()
```

### scripts/utils/undo_ops.py

```python
#!/usr/bin/env python3
"""
Undo operations for email-to-calendar skill.

Provides helper functions for undo functionality.
"""

import json
import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))
from json_store import load_json, save_json
from common import format_timestamp, time_ago

CHANGELOG_FILE = os.path.expanduser(
    "~/.openclaw/workspace/memory/email-to-calendar/changelog.json"
)
UNDO_WINDOW_HOURS = 24


def find_last_undoable() -> None:
    """Find and print the most recent undoable change ID."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})
    undo_window = timedelta(hours=UNDO_WINDOW_HOURS)
    now = datetime.now()

    changes = list(reversed(changelog.get("changes", [])))

    for change in changes:
        if not change.get("can_undo", False):
            continue
        try:
            change_time = datetime.fromisoformat(change.get("timestamp", ""))
            if (now - change_time) < undo_window:
                print(change.get("id"))
                return
        except (ValueError, TypeError):
            continue

    sys.exit(1)


def list_undoable() -> None:
    """Print all undoable changes."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})
    undo_window = timedelta(hours=UNDO_WINDOW_HOURS)
    now = datetime.now()

    changes = list(reversed(changelog.get("changes", [])))
    undoable = []

    for change in changes:
        if not change.get("can_undo", False):
            continue
        try:
            change_time = datetime.fromisoformat(change.get("timestamp", ""))
            if (now - change_time) < undo_window:
                undoable.append(change)
        except (ValueError, TypeError):
            continue

    if not undoable:
        print("No undoable changes (all changes are older than 24 hours or already undone).")
        return

    print(f"Undoable changes ({len(undoable)}):\n")

    for i, change in enumerate(undoable, 1):
        change_id = change.get("id")
        action = change.get("action")
        ts = change.get("timestamp", "")

        ts_str = format_timestamp(ts)
        ago_str = time_ago(ts)

        if action == "create":
            summary = change.get("after", {}).get("summary", "Unknown")
            desc = f'Created "{summary}"'
        elif action == "update":
            summary = (
                change.get("after", {}).get("summary") or
                change.get("before", {}).get("summary", "Unknown")
            )
            desc = f'Updated "{summary}"'
        else:
            summary = change.get("before", {}).get("summary", "Unknown")
            desc = f'Deleted "{summary}"'

        print(f"{i}. {change_id}")
        print(f"   {desc}")
        print(f"   {ago_str}")
        print()

    print("Use 'undo.sh --change-id <id>' to undo a specific change")
    print("or 'undo.sh last' to undo the most recent change.")


def mark_undone(change_id: str) -> None:
    """Mark a change as undone."""
    changelog = load_json(CHANGELOG_FILE, {"changes": []})

    for change in changelog.get("changes", []):
        if change.get("id") == change_id:
            change["can_undo"] = False
            change["undone_at"] = datetime.now().isoformat()
            break

    save_json(CHANGELOG_FILE, changelog)


def main():
    if len(sys.argv) < 2:
        print("Usage: undo_ops.py <action> [options]", file=sys.stderr)
        sys.exit(1)

    action = sys.argv[1]

    # Parse keyword arguments
    args = {}
    i = 2
    while i < len(sys.argv):
        if sys.argv[i].startswith("--"):
            key = sys.argv[i][2:].replace("-", "_")
            if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"):
                args[key] = sys.argv[i + 1]
                i += 2
            else:
                args[key] = True
                i += 1
        else:
            i += 1

    if action == "find-last":
        find_last_undoable()
    elif action == "list":
        list_undoable()
    elif action == "mark-undone":
        mark_undone(args.get("change_id", ""))
    else:
        print(f"Unknown action: {action}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

