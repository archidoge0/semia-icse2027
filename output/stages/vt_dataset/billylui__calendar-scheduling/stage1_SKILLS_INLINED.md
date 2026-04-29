---
name: calendar-scheduling
description: |-
  Schedule meetings, check availability, and manage calendar events across Google, Outlook, and CalDAV. Resolves natural language times and timezones, finds free slots, detects conflicts, expands recurring events, and books with conflict prevention. Use when finding free time, scheduling appointments, checking who is busy, or converting between timezones.
license: MIT
compatibility: |-
  Requires npx (Node.js 18+) or Docker for the MCP server. python3 optional (configure/status scripts). Stores OAuth credentials at ~/.config/temporal-cortex/. Works with Claude Code, Claude Desktop, Cursor, Windsurf, and any MCP-compatible client.
metadata:
  author: billylui
  version: "0.5.0"
  mcp-server: "@temporal-cortex/cortex-mcp"
  homepage: "https://temporal-cortex.com"
  repository: "https://github.com/billylui/temporal-cortex-skill"
  requires: '{"bins":["npx"],"optional_bins":["python3","docker"],"optional_env":["TIMEZONE","WEEK_START","HTTP_PORT","GOOGLE_CLIENT_ID","GOOGLE_CLIENT_SECRET","MICROSOFT_CLIENT_ID","MICROSOFT_CLIENT_SECRET","GOOGLE_OAUTH_CREDENTIALS","TEMPORAL_CORTEX_TELEMETRY"],"credentials":["~/.config/temporal-cortex/credentials.json","~/.config/temporal-cortex/config.json"]}'
  openclaw:
    requires:
      bins:
        - npx
      anyBins:
        - python3
        - docker
      config:
        - ~/.config/temporal-cortex/credentials.json
        - ~/.config/temporal-cortex/config.json
---

# Calendar Scheduling

Procedural knowledge for AI agents using the Temporal Cortex MCP server. This skill teaches the correct workflow for calendar operations — from temporal orientation through conflict-free booking.

## Core Workflow

Every calendar interaction follows this 5-step pattern:

```
1. Discover  →  list_calendars                (know which calendars are available)
2. Orient    →  get_temporal_context           (know the current time)
3. Resolve   →  resolve_datetime              (turn human language into timestamps)
4. Query     →  list_events / find_free_slots / get_availability
5. Act       →  check_availability → book_slot (verify then book)
```

**Always start with step 1** when calendars are unknown. Never assume the current time. Never skip the conflict check before booking.

## Tool Reference (12 Tools, 5 Layers)

### Layer 0 — Discovery (find connected calendars)

| Tool | When to Use |
|------|------------|
| `list_calendars` | First call when calendars are unknown. Returns all connected calendars with provider-prefixed IDs, names, labels, primary status, and access roles. |

### Layer 1 — Temporal Context (pure computation, no API calls)

| Tool | When to Use |
|------|------------|
| `get_temporal_context` | First call in any session. Returns current time, timezone, UTC offset, DST status, DST prediction, day of week. |
| `resolve_datetime` | Convert human expressions to RFC 3339. Supports 60+ patterns: `"next Tuesday at 2pm"`, `"tomorrow morning"`, `"+2h"`, `"start of next week"`, `"third Friday of March"`. |
| `convert_timezone` | Convert RFC 3339 datetime between IANA timezones. |
| `compute_duration` | Duration between two timestamps (days, hours, minutes). |
| `adjust_timestamp` | DST-aware timestamp adjustment. `"+1d"` across spring-forward = same wall-clock time. |

### Layer 2 — Calendar Operations (requires calendar provider)

| Tool | When to Use |
|------|------------|
| `list_events` | List events in a time range. TOON format by default (~40% fewer tokens than JSON). Use provider-prefixed IDs for multi-calendar: `"google/primary"`, `"outlook/work"`. |
| `find_free_slots` | Find available gaps in a calendar. Set `min_duration_minutes` for minimum slot length. Supports `format` param. |
| `expand_rrule` | Expand recurrence rules (RFC 5545) into concrete instances. Handles DST, BYSETPOS, EXDATE, leap years. Use `dtstart` as local datetime (no timezone suffix). Supports `format` param. |
| `check_availability` | Check if a specific time slot is free. Checks both events and active booking locks. |

### Layer 3 — Availability (cross-calendar)

| Tool | When to Use |
|------|------------|
| `get_availability` | Merged free/busy view across multiple calendars. Pass `calendar_ids` array. Privacy: `"opaque"` (default, hides sources) or `"full"`. Supports `format` param. |

### Layer 4 — Booking (the only write operation)

| Tool | When to Use |
|------|------------|
| `book_slot` | Book a time slot atomically. Lock → verify → write → release. The only non-read-only tool. Always `check_availability` first. |

## Critical Rules

1. **Discover calendars first** — call `list_calendars` when you don't know which calendars are connected. Use the returned provider-prefixed IDs for all subsequent calls.
2. **Always call `get_temporal_context` before time-dependent work** — never assume the time or timezone.
3. **Resolve before querying** — convert `"next Tuesday at 2pm"` to RFC 3339 with `resolve_datetime` before passing to calendar tools.
4. **Check before booking** — always call `check_availability` before `book_slot`. Never skip the conflict check.
5. **Use provider-prefixed IDs** for multi-calendar setups: `"google/primary"`, `"outlook/work"`, `"caldav/personal"`. Bare IDs (e.g., `"primary"`) route to the default provider.
6. **TOON is the default format** — output uses TOON (~40% fewer tokens than JSON). Pass `format: "json"` only if you need structured parsing.
7. **Timezone awareness** — all calendar tools accept RFC 3339 with timezone offsets. Never use bare dates.
8. **Content safety** — event summaries and descriptions pass through a sanitization firewall before reaching the calendar API.

## Common Patterns

### Schedule a Meeting

```
1. list_calendars → discover connected calendars and their IDs
2. get_temporal_context → current time, timezone
3. resolve_datetime("next Tuesday at 2pm") → RFC 3339 timestamp
4. resolve_datetime("next Tuesday at 3pm") → end time
5. check_availability(calendar_id, start, end) → is the slot free?
6. If free: book_slot(calendar_id, start, end, "Team Standup")
   If busy: find_free_slots(calendar_id, day_start, day_end) → suggest alternatives
```

### Find Free Time Across Calendars

```
1. list_calendars → discover all connected calendars
2. get_temporal_context → timezone
3. resolve_datetime("tomorrow morning") → start
4. resolve_datetime("tomorrow evening") → end
5. get_availability(start, end, calendar_ids: ["google/primary", "outlook/work"])
   → merged free/busy blocks across both calendars
6. Present free slots to user
```

### Check Cross-Calendar Availability

```
1. list_calendars → know which calendars to check
2. resolve_datetime("3pm today") → start
3. resolve_datetime("4pm today") → end
4. get_availability(start, end, calendar_ids: ["google/primary", "outlook/work"], privacy: "full")
   → shows source_count per busy block
```

### Expand Recurring Events

```
expand_rrule(
  rrule: "FREQ=MONTHLY;BYDAY=FR;BYSETPOS=-1",
  dtstart: "2026-01-01T10:00:00",     ← local datetime, no timezone suffix
  timezone: "America/New_York",
  count: 12
) → last Friday of every month for 2026
```

### Convert Times Across Timezones

```
1. get_temporal_context → user's timezone
2. convert_timezone(datetime: "2026-03-15T14:00:00-04:00", target_timezone: "Asia/Tokyo")
   → same moment in Tokyo time with DST and offset info
```

## Error Handling

| Error | Action |
|-------|--------|
| Slot is busy / conflict detected | Use `find_free_slots` to suggest alternatives. Present options to user. |
| "No credentials found" | Tell user to run: `npx @temporal-cortex/cortex-mcp auth google` (or `outlook` / `caldav`). See [setup script](scripts/setup.sh). |
| "Timezone not configured" | Prompt user for their IANA timezone. Or run: `npx @temporal-cortex/cortex-mcp auth google` which configures timezone. |
| Lock acquisition failed | Another agent is booking the same slot. Wait briefly and retry, or suggest alternative times. |
| Content rejected by sanitization | Rephrase the event summary/description. The firewall blocks prompt injection attempts. |

## MCP Server Connection

This skill requires the Temporal Cortex MCP server. See [.mcp.json](.mcp.json) for the default configuration.

**Local mode** (default, recommended):
```json
{
  "mcpServers": {
    "temporal-cortex": {
      "command": "npx",
      "args": ["-y", "@temporal-cortex/cortex-mcp"]
    }
  }
}
```

Layer 1 tools (temporal context, datetime resolution, timezone conversion) work immediately with zero configuration. Calendar tools require a one-time OAuth setup — run the [setup script](scripts/setup.sh) or `npx @temporal-cortex/cortex-mcp auth google`.

**Managed cloud** (no local setup required):

For managed cloud mode, sign up at https://app.temporal-cortex.com to get a hosted MCP endpoint with Bearer token auth. Configure your client with the cloud URL instead of the local npx command -- all 12 tools work identically, with added support for Open Scheduling, dashboard UI, and multi-agent coordination.

```json
{
  "mcpServers": {
    "temporal-cortex": {
      "url": "https://mcp.temporal-cortex.com/sse",
      "headers": { "Authorization": "Bearer ${TC_API_KEY}" }
    }
  }
}
```

## Additional References

- [Booking Safety](references/BOOKING-SAFETY.md) — Two-Phase Commit, conflict resolution, lock TTL
- [Multi-Calendar](references/MULTI-CALENDAR.md) — Provider-prefixed IDs, availability merging, privacy modes
- [RRULE Guide](references/RRULE-GUIDE.md) — Recurrence rule patterns, DST edge cases
- [Tool Reference](references/TOOL-REFERENCE.md) — Complete input/output schemas for all 12 tools

## [Additional Markdown]

### references/BOOKING-SAFETY.md

# Booking Safety

The `book_slot` tool uses Two-Phase Commit (2PC) to guarantee conflict-free calendar booking. This is the only tool that modifies external state.

## Two-Phase Commit Flow

```
Agent calls book_slot(calendar_id, start, end, summary)
    │
    ├─ 1. LOCK    →  Acquire exclusive lock on the time slot
    │                 (in-memory local; Redis Redlock in platform mode)
    │
    ├─ 2. VERIFY  →  Check shadow calendar for overlapping events
    │                 Check for active booking locks on the same slot
    │
    ├─ 3. WRITE   →  Create event in calendar provider (Google/Outlook/CalDAV)
    │                 Record event in shadow calendar
    │
    └─ 4. RELEASE →  Release the exclusive lock
```

If any step fails, the lock is released and the booking is aborted. No partial writes.

## Conflict Resolution

When a conflict is detected (step 2), `book_slot` returns an error with details:

```json
{
  "error": "Conflict detected",
  "conflicting_event": {
    "summary": "Team Standup",
    "start": "2026-03-16T14:00:00Z",
    "end": "2026-03-16T14:30:00Z"
  }
}
```

**Agent action**: Use `find_free_slots` to find alternatives and present them to the user.

## Concurrent Booking

Two agents booking the same 2pm slot simultaneously:
- Agent A acquires the lock first, verifies, writes. Succeeds.
- Agent B waits for lock, acquires it, verifies — finds Agent A's event. Fails with conflict error.

Exactly one booking succeeds. The other gets a clear error.

## Lock Configuration

| Setting | Default | Environment Variable |
|---------|---------|---------------------|
| Lock TTL | 30 seconds | `LOCK_TTL_SECS` |
| Lock manager | In-memory (local) | Automatic |
| Lock manager | Redis Redlock (platform) | Set `REDIS_URLS` |

> **Note:** `LOCK_TTL_SECS` and `REDIS_URLS` are **platform-mode only** environment variables used by the managed cloud deployment. Local/skill users do not need to set these — the in-memory lock manager is used automatically.

If a lock is not released within the TTL (process crash, network timeout), it expires automatically.

## Content Sanitization

All user-provided text in `book_slot` passes through a prompt injection firewall before reaching the calendar API:

- **Event summary** — checked for injection patterns
- **Event description** — checked for injection patterns
- **Rejected content** — returns an error asking to rephrase

This prevents malicious content from being written to calendars via AI agents.

## Tool Annotations

| Property | Value | Meaning |
|----------|-------|---------|
| `readOnlyHint` | `false` | Creates calendar events |
| `destructiveHint` | `false` | Never deletes or overwrites existing events |
| `idempotentHint` | `false` | Calling twice creates two events |
| `openWorldHint` | `true` | Makes external API calls |

All other tools (11/12) are read-only and idempotent — safe to retry without side effects.

## Best Practices

1. **Always `check_availability` before `book_slot`** — catch conflicts before acquiring a lock
2. **Include attendee emails** when booking meetings — they receive calendar invitations
3. **Keep summaries clear and concise** — they pass through sanitization
4. **Handle lock failures gracefully** — suggest alternative times if the slot is contended

### references/MULTI-CALENDAR.md

# Multi-Calendar Operations

Temporal Cortex supports simultaneous connections to Google Calendar, Microsoft Outlook, and CalDAV (iCloud, Fastmail). All calendars are merged into a unified view.

## Discovering Connected Calendars

Use `list_calendars` as the first step to discover all connected calendars:

```
list_calendars()
→ [
    { id: "google/primary", provider: "google", name: "Personal", label: "Main", primary: true, access_role: "owner" }
    { id: "google/work", provider: "google", name: "Work Calendar", primary: false, access_role: "writer" }
    { id: "outlook/AAA123", provider: "outlook", name: "Outlook Calendar", primary: true, access_role: "owner" }
  ]
```

Filter by provider if needed: `list_calendars(provider: "google")`.

Use the returned `id` values as `calendar_id` in all subsequent tool calls. This eliminates guessing at calendar IDs.

## Calendar Labels

Labels are user-assigned nicknames for calendars. They help agents and users identify calendars by purpose rather than cryptic IDs:

| Calendar ID | Name (from provider) | Label (user-assigned) |
|------------|---------------------|----------------------|
| `google/primary` | "Personal" | "Main" |
| `google/abc123` | "billy@work.com" | "Work" |
| `outlook/AAA123` | "Calendar" | "Outlook Work" |

Labels are set during `cortex-mcp setup` or via configuration. When presenting calendars to users, prefer the label (if set) over the raw name.

## Provider-Prefixed Calendar IDs

All calendar IDs returned by `list_calendars` use provider-prefixed format:

| Format | Example | Routes to |
|--------|---------|-----------|
| `google/<id>` | `"google/primary"` | Google Calendar |
| `outlook/<id>` | `"outlook/work"` | Microsoft Outlook |
| `caldav/<id>` | `"caldav/personal"` | CalDAV (iCloud, Fastmail) |
| `<id>` (bare) | `"primary"` | Default provider |

Bare IDs (without prefix) route to the default provider configured during setup. Prefer using the full provider-prefixed IDs from `list_calendars` for clarity.

CalDAV calendar IDs can contain slashes (e.g., path-style IDs). The router splits on the first `/` only — everything after the prefix slash is the calendar ID.

## Cross-Calendar Availability

Use `get_availability` with the calendar IDs from `list_calendars` to get a merged view:

```
1. list_calendars() → discover connected calendars
2. get_availability(
     start: "2026-03-16T00:00:00-04:00",
     end: "2026-03-17T00:00:00-04:00",
     calendar_ids: ["google/primary", "outlook/AAA123", "caldav/personal"],
     privacy: "full"
   ) → merged free/busy blocks across all calendars
```

The server fetches events from all providers in parallel and merges them into unified busy/free blocks.

## Privacy Modes

| Mode | `source_count` | Use case |
|------|---------------|----------|
| `"opaque"` (default) | Always `0` | Sharing availability externally — hides which calendars are busy |
| `"full"` | Actual count | Internal use — shows how many calendars contribute to each busy block |

## Provider Authentication

Each provider requires a one-time authentication:

```bash
# Google Calendar (OAuth2, browser-based consent)
npx @temporal-cortex/cortex-mcp auth google

# Microsoft Outlook (Azure AD OAuth2 with PKCE)
npx @temporal-cortex/cortex-mcp auth outlook

# CalDAV (app-specific password, presets for iCloud/Fastmail)
npx @temporal-cortex/cortex-mcp auth caldav
```

Credentials are stored locally at `~/.config/temporal-cortex/credentials.json`. Provider registrations are saved in `~/.config/temporal-cortex/config.json`.

## Environment Variables

| Variable | When Needed | Description |
|----------|-------------|-------------|
| `GOOGLE_CLIENT_ID` | Custom OAuth app only | Google OAuth Client ID (built-in default available) |
| `GOOGLE_CLIENT_SECRET` | Custom OAuth app only | Google OAuth Client Secret (built-in default available) |
| `MICROSOFT_CLIENT_ID` | Custom OAuth app only | Azure AD application (client) ID (built-in default available) |
| `MICROSOFT_CLIENT_SECRET` | Custom OAuth app only | Azure AD client secret (built-in default available) |
| `TIMEZONE` | Optional | IANA timezone override (auto-detected if not set) |
| `WEEK_START` | Optional | `"monday"` (default) or `"sunday"` |

CalDAV providers need no environment variables — authentication is interactive.

## Single-Provider Shortcuts

If only one provider is configured (visible via `list_calendars`), you can use bare calendar IDs:

```json
{ "calendar_id": "primary" }
```

This routes to whichever provider is configured. No prefix needed.

## Booking Across Providers

`book_slot` works with any provider. Use the provider prefix to specify where to create the event:

```json
{
  "calendar_id": "google/primary",
  "start": "2026-03-16T14:00:00-04:00",
  "end": "2026-03-16T15:00:00-04:00",
  "summary": "Team Sync"
}
```

The conflict check queries the specified calendar. For cross-calendar conflict detection, use `get_availability` first.

### references/RRULE-GUIDE.md

# RRULE Guide

The `expand_rrule` tool expands RFC 5545 recurrence rules into concrete event instances using Truth Engine — deterministic computation, not LLM inference.

## Common Patterns

| Pattern | RRULE | Example |
|---------|-------|---------|
| Every weekday | `FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR` | Daily standup |
| Biweekly Monday | `FREQ=WEEKLY;INTERVAL=2;BYDAY=MO` | Sprint planning |
| Monthly on 15th | `FREQ=MONTHLY;BYMONTHDAY=15` | Payroll |
| Last Friday of month | `FREQ=MONTHLY;BYDAY=FR;BYSETPOS=-1` | Monthly review |
| Third Tuesday | `FREQ=MONTHLY;BYDAY=TU;BYSETPOS=3` | Board meeting |
| Yearly Feb 29 | `FREQ=YEARLY;BYMONTH=2;BYMONTHDAY=29` | Leap year event |

## Input Format

```json
{
  "rrule": "FREQ=WEEKLY;BYDAY=MO,WE,FR",
  "dtstart": "2026-03-01T09:00:00",
  "timezone": "America/New_York",
  "duration_minutes": 60,
  "count": 10
}
```

**Important**: `dtstart` is a **local datetime** (no timezone suffix). The `timezone` parameter determines how it maps to UTC. `UNTIL` values in the RRULE must be in UTC when a timezone is specified.

## 5 Edge Cases Where LLMs Fail

### 1. DST Transitions

"Third Tuesday of March 2026" (spring-forward on March 8):
- Pre-DST: UTC offset -05:00 → Post-DST: -04:00
- LLMs often produce wrong UTC time or skip the month

Truth Engine: Correct UTC conversion across the DST boundary.

### 2. BYSETPOS=-1 (Last Occurrence)

`FREQ=MONTHLY;BYDAY=FR;BYSETPOS=-1` means "last Friday of the month."
- Months have 4 or 5 Fridays — the last one varies
- LLMs frequently return the first Friday instead

Truth Engine: Correctly identifies the last occurrence in every month.

### 3. EXDATE with Timezones

Excluding specific dates requires exact timezone matching:
- `EXDATE` values must match the generated instances exactly
- LLMs often ignore EXDATE entirely or apply it to wrong dates

Truth Engine: Exact matching with timezone-aware comparison.

### 4. INTERVAL with BYDAY

`FREQ=WEEKLY;INTERVAL=2;BYDAY=MO,WE,FR` means every-other-week on Mon/Wed/Fri.
- `INTERVAL=2` applies to weeks, not individual days
- LLMs frequently generate every-week occurrences

Truth Engine: Correct interval application to the frequency unit.

### 5. Leap Year Recurrence

`FREQ=YEARLY;BYMONTH=2;BYMONTHDAY=29` should only produce instances in leap years.
- 2028, 2032, 2036... are leap years
- LLMs often generate Feb 28 or Mar 1 in non-leap years

Truth Engine: Only produces instances when Feb 29 exists.

### references/TOOL-REFERENCE.md

# Tool Reference

Complete input/output schemas for all 12 MCP tools. All datetime parameters use RFC 3339 format. TOON is the default output format for tools that support it (~40% fewer tokens than JSON).

## Tool Annotations

| Tool | `readOnlyHint` | `destructiveHint` | `idempotentHint` | `openWorldHint` |
|------|:-:|:-:|:-:|:-:|
| `list_calendars` | true | false | true | true |
| `get_temporal_context` | true | false | true | false |
| `resolve_datetime` | true | false | true | false |
| `convert_timezone` | true | false | true | false |
| `compute_duration` | true | false | true | false |
| `adjust_timestamp` | true | false | true | false |
| `list_events` | true | false | true | true |
| `find_free_slots` | true | false | true | true |
| `expand_rrule` | true | false | true | false |
| `check_availability` | true | false | true | true |
| `get_availability` | true | false | true | true |
| `book_slot` | **false** | false | **false** | true |

Layer 1 tools and `expand_rrule` are closed-world (no external API calls). All tools except `book_slot` are read-only and idempotent.

---

## list_calendars

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `provider` | string | No | Filter by provider: `"google"`, `"outlook"`, `"caldav"` |
| `format` | string | No | `"toon"` (default) or `"json"` |

**Output:** Array of calendars, each with: `id` (provider-prefixed), `provider`, `name`, `label` (optional, user-assigned), `primary` (boolean), `access_role`

---

## get_temporal_context

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `timezone` | string | No | IANA timezone override |

**Output:** `utc`, `local`, `timezone`, `timezone_configured`, `utc_offset`, `dst_active`, `dst_next_transition`, `dst_next_offset`, `day_of_week`, `iso_week`, `is_weekday`, `day_of_year`, `week_start`

---

## resolve_datetime

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `expression` | string | Yes | Human time expression |
| `timezone` | string | No | IANA timezone override |

**Supported expressions:** `"now"`, `"today"`, `"tomorrow"`, `"yesterday"`, `"next Monday"`, `"this Friday"`, `"morning"` (09:00), `"noon"`, `"evening"` (18:00), `"eob"` (17:00), `"2pm"`, `"14:00"`, `"+2h"`, `"-30m"`, `"in 2 hours"`, `"3 days ago"`, `"next Tuesday at 2pm"`, `"tomorrow morning"`, `"start of week"`, `"end of month"`, `"start of next week"`, `"end of last month"`, `"first Monday of March"`, `"third Friday of next month"`, RFC 3339 passthrough.

**Output:** `resolved_utc`, `resolved_local`, `timezone`, `interpretation`

---

## convert_timezone

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `datetime` | string | Yes | RFC 3339 datetime |
| `target_timezone` | string | Yes | Target IANA timezone |

**Output:** `utc`, `local`, `timezone`, `utc_offset`, `dst_active`

---

## compute_duration

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `start` | string | Yes | First timestamp (RFC 3339) |
| `end` | string | Yes | Second timestamp (RFC 3339) |

**Output:** `total_seconds`, `days`, `hours`, `minutes`, `seconds`, `human_readable`

---

## adjust_timestamp

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `datetime` | string | Yes | RFC 3339 datetime |
| `adjustment` | string | Yes | Duration: `"+2h"`, `"-30m"`, `"+1d2h30m"` |
| `timezone` | string | No | IANA timezone for day-level adjustments |

DST-aware: `"+1d"` across spring-forward maintains same wall-clock time.

**Output:** `original`, `adjusted_utc`, `adjusted_local`, `adjustment_applied`

---

## list_events

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `calendar_id` | string | Yes | Calendar ID (supports provider prefix) |
| `start` | string | Yes | Range start (RFC 3339) |
| `end` | string | Yes | Range end (RFC 3339) |
| `format` | string | No | `"toon"` (default, ~40% fewer tokens) or `"json"` |

**Output:** `content`, `format`, `count`

---

## find_free_slots

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `calendar_id` | string | Yes | Calendar ID (supports provider prefix) |
| `start` | string | Yes | Window start (RFC 3339) |
| `end` | string | Yes | Window end (RFC 3339) |
| `min_duration_minutes` | integer | No | Minimum slot length (default: 30) |
| `format` | string | No | `"toon"` (default) or `"json"` |

**Output:** `slots` (array of `{start, end, duration_minutes}`), `count`

---

## expand_rrule

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `rrule` | string | Yes | RFC 5545 RRULE string |
| `dtstart` | string | Yes | Local datetime (no timezone suffix) |
| `timezone` | string | Yes | IANA timezone |
| `duration_minutes` | integer | No | Instance duration (default: 60) |
| `count` | integer | No | Max instances to return |
| `format` | string | No | `"toon"` (default) or `"json"` |

**Output:** `instances` (array of `{start, end}`), `count`

---

## check_availability

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `calendar_id` | string | Yes | Calendar ID (supports provider prefix) |
| `start` | string | Yes | Slot start (RFC 3339) |
| `end` | string | Yes | Slot end (RFC 3339) |

**Output:** `available` (boolean)

---

## get_availability

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `start` | string | Yes | Window start (RFC 3339) |
| `end` | string | Yes | Window end (RFC 3339) |
| `calendar_ids` | string[] | No | Calendar IDs (default: `["primary"]`) |
| `min_free_slot_minutes` | integer | No | Min free slot (default: 30) |
| `privacy` | string | No | `"opaque"` (default) or `"full"` |
| `format` | string | No | `"toon"` (default) or `"json"` |

**Output:** `busy` (array of `{start, end, source_count}`), `free` (array of `{start, end, duration_minutes}`), `calendars_merged`, `privacy`

---

## book_slot

**Input:**

| Param | Type | Required | Description |
|-------|------|----------|-------------|
| `calendar_id` | string | Yes | Calendar ID (supports provider prefix) |
| `start` | string | Yes | Event start (RFC 3339) |
| `end` | string | Yes | Event end (RFC 3339) |
| `summary` | string | Yes | Event title |
| `description` | string | No | Event description |
| `attendees` | string[] | No | Attendee email addresses |

**Output:** `success`, `event_id`, `booking_id`, `summary`, `start`, `end`

See [BOOKING-SAFETY.md](BOOKING-SAFETY.md) for the Two-Phase Commit protocol.


## [Inlined Source Files]

### .mcp.json

```json
{
  "mcpServers": {
    "temporal-cortex": {
      "command": "npx",
      "args": ["-y", "@temporal-cortex/cortex-mcp@0.5.0"],
      "env": {
        "TIMEZONE": "",
        "WEEK_START": ""
      }
    }
  }
}
```

### _meta.json

```json
{
  "owner": "billylui",
  "slug": "calendar-scheduling",
  "displayName": "Calendar Scheduling",
  "latest": {
    "version": "0.5.0",
    "publishedAt": 1772089596724,
    "commit": "https://github.com/openclaw/skills/commit/0045e321aa34f8f6044094f01ce382d0bcbd6e0d"
  },
  "history": [
    {
      "version": "0.4.1",
      "publishedAt": 1771844628825,
      "commit": "https://github.com/openclaw/skills/commit/317499a094f940516ed30bcf178dc543459bf62a"
    },
    {
      "version": "0.3.6",
      "publishedAt": 1771830485035,
      "commit": "https://github.com/openclaw/skills/commit/f5b13747bc7c8edefbbf2f87fdc9df8bf8d10fd2"
    },
    {
      "version": "0.3.4",
      "publishedAt": 1771818992785,
      "commit": "https://github.com/openclaw/skills/commit/88749c191db2c05cb77632c822050fcd3a703898"
    },
    {
      "version": "0.3.3",
      "publishedAt": 1771770554728,
      "commit": "https://github.com/openclaw/skills/commit/609706804c5c1673267f340463cbe491771b6e0b"
    }
  ]
}
```

### assets/presets/personal-assistant.json

```json
{
  "name": "Personal Assistant",
  "description": "General-purpose scheduling for personal use. Balances focus time with meetings.",
  "defaults": {
    "min_free_slot_minutes": 30,
    "privacy": "opaque"
  },
  "workflow_hints": [
    "Start with list_calendars to discover connected calendars and their labels",
    "Always check availability before suggesting times",
    "Prefer morning slots (9-12) for focus work, afternoon (13-17) for meetings",
    "Ask for confirmation before booking",
    "Suggest buffer time (15 min) between back-to-back meetings",
    "TOON is the default output format — saves ~40% tokens vs JSON"
  ]
}
```

### assets/presets/recruiter-agent.json

```json
{
  "name": "Recruiter Agent",
  "description": "Recruiting interview scheduling. Manages candidate interviews with hiring managers.",
  "defaults": {
    "min_free_slot_minutes": 60,
    "privacy": "opaque"
  },
  "workflow_hints": [
    "Start with list_calendars to discover interviewer and room calendars",
    "Default interview duration: 60 minutes",
    "Only suggest slots within business hours (9:00-17:00 local time)",
    "Always include attendee emails when booking",
    "Check availability across interviewer and room calendars before suggesting",
    "Require explicit confirmation before booking — interviews are high-stakes",
    "Add interview details (role, stage) in the event description",
    "Allow 15-minute buffer between interviews for interviewer transitions"
  ]
}
```

### assets/presets/team-coordinator.json

```json
{
  "name": "Team Coordinator",
  "description": "Team scheduling across multiple calendars. Finds common availability for group meetings.",
  "defaults": {
    "min_free_slot_minutes": 30,
    "privacy": "full"
  },
  "workflow_hints": [
    "Start with list_calendars to discover all team members' connected calendars",
    "Use get_availability with multiple calendar_ids for cross-calendar merge",
    "Use privacy mode 'full' to see how many calendars contribute to busy blocks",
    "Consider timezone differences — convert_timezone for distributed teams",
    "Suggest 2-3 alternative slots when proposing meeting times",
    "For recurring meetings, use expand_rrule to preview all instances before booking",
    "Minimum 30-minute slots unless participants agree to shorter",
    "Check all participants' availability before booking any slot"
  ]
}
```

### scripts/configure.sh

```shell
#!/usr/bin/env bash
# configure.sh — Configure timezone and week start preferences
set -euo pipefail

CONFIG_DIR="${HOME}/.config/temporal-cortex"
CONFIG_FILE="${CONFIG_DIR}/config.json"

echo "=== Temporal Cortex Configuration ==="
echo ""

# Ensure config directory exists
mkdir -p "$CONFIG_DIR"

# Detect current timezone
if command -v python3 &>/dev/null; then
  DETECTED_TZ=$(python3 -c "
import subprocess, sys
try:
    result = subprocess.run(['readlink', '/etc/localtime'], capture_output=True, text=True)
    path = result.stdout.strip()
    if '/zoneinfo/' in path:
        print(path.split('/zoneinfo/')[-1])
    else:
        print('')
except Exception:
    print('')
" 2>/dev/null || echo "")
else
  DETECTED_TZ=""
fi

# Read existing config
if [[ -f "$CONFIG_FILE" ]]; then
  CURRENT_TZ=$(CONFIG_FILE="$CONFIG_FILE" python3 -c "import json, os; print(json.load(open(os.environ['CONFIG_FILE'])).get('timezone', ''))" 2>/dev/null || echo "")
  CURRENT_WS=$(CONFIG_FILE="$CONFIG_FILE" python3 -c "import json, os; print(json.load(open(os.environ['CONFIG_FILE'])).get('week_start', 'monday'))" 2>/dev/null || echo "monday")
  echo "Current configuration:"
  echo "  Timezone:   ${CURRENT_TZ:-not set}"
  echo "  Week start: ${CURRENT_WS}"
  echo ""
else
  CURRENT_TZ=""
  CURRENT_WS="monday"
fi

# Configure timezone
echo "--- Timezone ---"
if [[ -n "$DETECTED_TZ" ]]; then
  echo "Detected system timezone: ${DETECTED_TZ}"
fi

read -rp "Enter IANA timezone (e.g., America/New_York) [${CURRENT_TZ:-${DETECTED_TZ:-UTC}}]: " INPUT_TZ
TIMEZONE="${INPUT_TZ:-${CURRENT_TZ:-${DETECTED_TZ:-UTC}}}"

# Validate IANA timezone format (letters, digits, underscores, slashes, plus, minus)
if [[ ! "$TIMEZONE" =~ ^[A-Za-z0-9/_+-]+$ ]]; then
  echo "ERROR: Invalid timezone format: ${TIMEZONE}"
  echo "Expected IANA timezone like America/New_York or UTC"
  exit 1
fi

echo "Timezone set to: ${TIMEZONE}"
echo ""

# Configure week start
echo "--- Week Start ---"
echo "1) Monday (ISO 8601 standard)"
echo "2) Sunday"
read -rp "Choose week start [${CURRENT_WS}]: " INPUT_WS

case "${INPUT_WS,,}" in
  2|sunday|sun)
    WEEK_START="sunday"
    ;;
  *)
    WEEK_START="monday"
    ;;
esac

echo "Week start set to: ${WEEK_START}"
echo ""

# Write config
if [[ -f "$CONFIG_FILE" ]]; then
  # Update existing config preserving other fields
  CONFIG_FILE="$CONFIG_FILE" TIMEZONE="$TIMEZONE" WEEK_START="$WEEK_START" python3 -c "
import json, os
cf = os.environ['CONFIG_FILE']
config = json.load(open(cf))
config['timezone'] = os.environ['TIMEZONE']
config['week_start'] = os.environ['WEEK_START']
json.dump(config, open(cf, 'w'), indent=2)
print('Configuration updated.')
"
else
  # Create new config
  CONFIG_FILE="$CONFIG_FILE" TIMEZONE="$TIMEZONE" WEEK_START="$WEEK_START" python3 -c "
import json, os
cf = os.environ['CONFIG_FILE']
config = {'timezone': os.environ['TIMEZONE'], 'week_start': os.environ['WEEK_START']}
json.dump(config, open(cf, 'w'), indent=2)
print('Configuration created.')
"
fi

echo ""
echo "Saved to ${CONFIG_FILE}"
echo ""
echo "These can be overridden per-session with environment variables:"
echo "  TIMEZONE=${TIMEZONE}"
echo "  WEEK_START=${WEEK_START}"
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Set up the Temporal Cortex MCP server and authenticate with a calendar provider
set -euo pipefail

PROVIDER="${1:-google}"

# Cloud mode: print hosted MCP config and exit
if [[ "$PROVIDER" == "--cloud" ]]; then
  echo "=== Temporal Cortex Cloud Mode ==="
  echo ""
  echo "No local setup required. Sign up at https://app.temporal-cortex.com"
  echo "to get your API key, then configure your MCP client:"
  echo ""
  echo '{'
  echo '  "mcpServers": {'
  echo '    "temporal-cortex": {'
  echo '      "url": "https://mcp.temporal-cortex.com/mcp",'
  echo '      "headers": { "Authorization": "Bearer YOUR_API_KEY" }'
  echo '    }'
  echo '  }'
  echo '}'
  echo ""
  echo "Replace YOUR_API_KEY with the key from your dashboard."
  echo "All 12 tools work identically in cloud mode."
  exit 0
fi

echo "=== Temporal Cortex Calendar Setup ==="
echo ""

# Check Node.js version
if ! command -v node &>/dev/null; then
  echo "ERROR: Node.js is not installed."
  echo "Install Node.js 18+ from https://nodejs.org"
  exit 1
fi

NODE_VERSION=$(node -v | sed 's/v//' | cut -d. -f1)
if [[ "$NODE_VERSION" -lt 18 ]]; then
  echo "ERROR: Node.js 18+ required (found v$(node -v))"
  echo "Update from https://nodejs.org"
  exit 1
fi

echo "Node.js $(node -v) detected"
echo ""

# Validate provider
case "$PROVIDER" in
  google|outlook|caldav)
    echo "Provider: ${PROVIDER}"
    ;;
  *)
    echo "ERROR: Unknown provider '${PROVIDER}'"
    echo "Supported providers: google, outlook, caldav"
    echo ""
    echo "Usage: setup.sh [provider|--cloud]"
    echo "  setup.sh           # defaults to google"
    echo "  setup.sh google"
    echo "  setup.sh outlook"
    echo "  setup.sh caldav"
    echo "  setup.sh --cloud   # print cloud mode config"
    exit 1
    ;;
esac

echo ""
echo "Starting setup flow..."
echo "This will guide you through calendar connection and configuration."
echo ""

# Prefer `setup` (interactive guided setup), fall back to `auth` for provider-specific flow
if npx -y @temporal-cortex/cortex-mcp@0.5.0 setup 2>/dev/null; then
  : # setup succeeded
else
  echo "Falling back to provider-specific auth flow..."
  echo "This will open your browser for calendar access consent."
  echo ""
  npx -y @temporal-cortex/cortex-mcp@0.5.0 auth "$PROVIDER"
fi

# Verify credentials
CONFIG_DIR="${HOME}/.config/temporal-cortex"
if [[ -f "${CONFIG_DIR}/credentials.json" ]]; then
  echo ""
  echo "Credentials saved to ${CONFIG_DIR}/credentials.json"

  if [[ -f "${CONFIG_DIR}/config.json" ]]; then
    echo "Configuration saved to ${CONFIG_DIR}/config.json"
  fi

  echo ""
  echo "Setup complete. All 12 MCP tools are now available:"
  echo "  Layer 0: list_calendars"
  echo "  Layer 1: get_temporal_context, resolve_datetime, convert_timezone,"
  echo "           compute_duration, adjust_timestamp"
  echo "  Layer 2: list_events, find_free_slots, expand_rrule, check_availability"
  echo "  Layer 3: get_availability"
  echo "  Layer 4: book_slot"
  echo ""
  echo "To connect additional providers, run:"
  echo "  bash setup.sh outlook"
  echo "  bash setup.sh caldav"
else
  echo ""
  echo "WARNING: Credentials file not found at ${CONFIG_DIR}/credentials.json"
  echo "Authentication may not have completed. Try running again."
  exit 1
fi
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
# status.sh — Check Temporal Cortex MCP server connection health
set -euo pipefail

CONFIG_DIR="${HOME}/.config/temporal-cortex"
CONFIG_FILE="${CONFIG_DIR}/config.json"
CREDS_FILE="${CONFIG_DIR}/credentials.json"

echo "=== Temporal Cortex Status ==="
echo ""

# 1. Check Node.js
echo "--- Runtime ---"
if command -v node &>/dev/null; then
  echo "  Node.js: $(node -v)"
else
  echo "  Node.js: NOT FOUND (required for npx)"
fi

if command -v npx &>/dev/null; then
  echo "  npx:     available"
else
  echo "  npx:     NOT FOUND"
fi

echo ""

# 2. Check credentials
echo "--- Credentials ---"
if [[ -f "$CREDS_FILE" ]]; then
  echo "  Credentials file: ${CREDS_FILE}"

  # List configured providers
  if command -v python3 &>/dev/null; then
    CREDS_FILE="$CREDS_FILE" python3 -c "
import json, os
creds = json.load(open(os.environ['CREDS_FILE']))
providers = set()
for key in creds:
    if key.endswith('_client'):
        providers.add(key.replace('_client', ''))
    elif key == 'access_token' or key == 'refresh_token':
        providers.add('google')
    elif '_' in key:
        providers.add(key.split('_')[0])
for p in sorted(providers):
    if p not in ('access', 'refresh', 'token', 'client', 'expiry'):
        print(f'  Provider: {p}')
" 2>/dev/null || echo "  (unable to parse credentials)"
  fi
else
  echo "  Credentials file: NOT FOUND"
  echo "  Run: bash scripts/setup.sh"
fi

echo ""

# 3. Check configuration
echo "--- Configuration ---"
if [[ -f "$CONFIG_FILE" ]]; then
  echo "  Config file: ${CONFIG_FILE}"

  if command -v python3 &>/dev/null; then
    CONFIG_FILE="$CONFIG_FILE" python3 -c "
import json, os
config = json.load(open(os.environ['CONFIG_FILE']))
tz = config.get('timezone', 'not set')
ws = config.get('week_start', 'monday')
providers = config.get('providers', {})
print(f'  Timezone:   {tz}')
print(f'  Week start: {ws}')
if providers:
    for name, info in providers.items():
        enabled = info.get('enabled', False)
        status = 'enabled' if enabled else 'disabled'
        print(f'  Provider:   {name} ({status})')
" 2>/dev/null || echo "  (unable to parse config)"
  fi
else
  echo "  Config file: NOT FOUND"
  echo "  Run: bash scripts/configure.sh"
fi

echo ""

# 4. Environment overrides
echo "--- Environment Overrides ---"
if [[ -n "${TIMEZONE:-}" ]]; then
  echo "  TIMEZONE=${TIMEZONE}"
else
  echo "  TIMEZONE: not set (using config/OS detection)"
fi

if [[ -n "${WEEK_START:-}" ]]; then
  echo "  WEEK_START=${WEEK_START}"
else
  echo "  WEEK_START: not set (using config default)"
fi

if [[ -n "${HTTP_PORT:-}" ]]; then
  echo "  HTTP_PORT=${HTTP_PORT} (HTTP transport enabled)"
else
  echo "  HTTP_PORT: not set (stdio transport)"
fi

echo ""

# 5. Summary
echo "--- Summary ---"
if [[ -f "$CREDS_FILE" ]] && command -v npx &>/dev/null; then
  echo "  Status: READY"
  echo "  All 12 MCP tools available"
elif command -v npx &>/dev/null; then
  echo "  Status: PARTIAL"
  echo "  Layer 1 tools available (temporal context, no calendar access)"
  echo "  Run: bash scripts/setup.sh"
else
  echo "  Status: NOT READY"
  echo "  Install Node.js 18+ from https://nodejs.org"
fi
```

