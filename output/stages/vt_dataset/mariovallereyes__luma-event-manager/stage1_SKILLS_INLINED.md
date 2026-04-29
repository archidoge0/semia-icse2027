---
name: luma
description: Luma Event Manager for Clawdbot — Discover events by topic or location, RSVP, view guest lists, and sync to Google Calendar. No API key required (web scraping), no Luma Plus subscription needed. Repo: github.com/mariovallereyes/luma-skill
homepage: https://github.com/mariovallereyes/luma-skill
metadata: {"clawdbot":{"emoji":"📅","requires":{"bins":["pass"]},"install":[{"id":"npm","kind":"shell","command":"cd skills/luma && npm install","label":"Install dependencies"}]}}
---

# Luma Event Manager

Manage Luma events as both **host** and **attendee** via web scraping (no API key required).

## Features

### Public (No Auth)
- Discover events near any location
- View event details
- Geographic filtering

### Authenticated (With Cookies)
- View your RSVP'd events
- View events you're hosting
- Access guest lists
- RSVP to events
- Sync events to Google Calendar (via `gog` CLI)

## Triggers

### Discover Events (Public)
- "luma search AI" — Find events by topic/theme
- "luma search startup near San Francisco" — Topic + location
- "luma events near San Francisco"
- "luma events near Belmont this weekend"
- "luma event ai-meetup-sf"

### Host Mode (Auth Required)
- "luma host events" — List your hosted events
- "luma host guests <slug>" — View guest list

### Attendee Mode (Auth Required)
- "luma my events" — Your RSVP'd events
- "luma rsvp <slug> <response>" — RSVP yes/no/maybe/waitlist

### Utility
- "luma configure" — Set up authentication
- "luma status" — Check connection
- "luma help" — Show help
- "luma add calendar <slug>" — Add event to Google Calendar

## Setup

### Basic (Public Events Only)
No setup required. Just use discover commands.

### Full Access (Your Events + Guest Lists)

1. Log into lu.ma in your browser
2. Open DevTools (F12) → Application → Cookies → lu.ma
3. Copy cookie values: `luma_session`, `luma_user_id`
4. Store in pass:
```bash
pass insert luma/cookies
# Enter: {"luma_session": "value", "luma_user_id": "value"}
```

### Calendar Sync (Optional)
Requires the `gog` CLI with an authorized Google account.

```bash
gog auth add you@example.com
```

Then:
```
"luma add calendar <slug>"
"luma add calendar <slug> --account you@example.com"
"luma add calendar <slug> --calendar_id primary"
```

## Examples

```
"Events near me this weekend"
"What's the AI meetup about?"
"luma event startup-pitch-night"
"Show my upcoming events"
```

## Notes
- Uses web scraping (no paid Luma Plus required)
- Exponential backoff with a 1 req/sec floor to respect lu.ma
- Fallback selectors + Next.js JSON parsing with warnings when selectors fail
- Cookie auth for private data
- Public events always accessible

## [Additional Markdown]

### LUMA_SKILL_DESIGN.md

# Luma Event Manager Skill for Clawdbot

## 📋 Product Requirements Document (PRD)

**Version:** 2.1  
**Date:** 2026-01-29  
**Status:** Complete  
**Author:** Patti (AI Assistant) for Mario Valle Reyes

---

## 1. Overview

### 1.1 Purpose
A Clawdbot skill that uses **web scraping** to help users manage Luma events as both **host** and **attendee**, with minimal app interaction through proactive notifications and intelligent automation.

### 1.2 Why Web Scraping?
- Luma API requires **Luma Plus** (paid subscription)
- Web scraping provides free access to public event data
- User authentication via browser cookies for private data

### 1.3 Problem Statement
- Event management requires constant app switching (Luma ↔ Calendar ↔ WhatsApp)
- Geographic event discovery is manual and time-consuming
- Attendees miss updates and event details without checking the app
- Hosts lack quick access to attendance metrics without logging into Luma

### 1.4 Solution
A unified voice/text interface via Clawdbot that:
- Scrapes public Luma event data
- Uses authenticated sessions for private data (guest lists, RSVPs)
- Provides geographic event discovery
- Separates host and attendee workflows
- Syncs seamlessly with Google Calendar

---

## 2. Technical Approach: Web Scraping

### 2.1 Data Sources

| Data Type | Source | Auth Required | Status |
|-----------|--------|---------------|--------|
| Public events | lu.ma/discover, lu.ma/[event-slug] | No | ✅ |
| Event details | lu.ma/[event-slug] | No | ✅ |
| Guest lists | lu.ma/[event-slug]/guests | Yes (cookies) | ✅ |
| My RSVPs | lu.ma/home | Yes (cookies) | ✅ |
| My hosted events | lu.ma/home/manage | Yes (cookies) | ✅ |
| RSVP submission | lu.ma API | Yes (cookies) | ✅ |
| Calendar sync | gog CLI | Yes (Google) | ✅ |

### 2.2 Scraping Methods

#### Method 1: HTTP + HTML Parsing (Primary)
```typescript
const response = await fetchWithBackoff(url, options, backoffOptions);
const html = await response.text();
const $ = cheerio.load(html);
const title = selectText($, ['h1', '[data-testid="event-title"]', 'title'], 'event title');
```

#### Method 2: Next.js JSON Extraction (Fallback)
```typescript
// When HTML selectors fail, extract from __NEXT_DATA__ script
const nextData = extractJsonScript(html, '__NEXT_DATA__');
const event = findFirstObjectWithKeys(nextData, ['slug'], predicate);
```

### 2.3 Authentication

**Cookie-based auth** for private data:

1. User logs into Luma in browser
2. Export cookies via browser extension or manually
3. Store cookies in pass: `pass insert luma/cookies`
4. Skill uses cookies for authenticated requests

**Cookie format:**
```json
{
  "luma_session": "abc123...",
  "luma_user_id": "usr_xxx"
}
```

### 2.4 Rate Limiting & Resilience

- **Exponential backoff** with jitter (500ms base, 8s max)
- **Retry on:** 429, 500, 502, 503, 504
- **Rate floor:** 1 request/second minimum interval
- **Retry-After header:** Respected when present
- **Fallback selectors:** Multiple CSS selectors per field
- **Next.js fallback:** Parse `__NEXT_DATA__` when selectors fail
- **Warnings:** Log when selectors fail for debugging

---

## 3. User Personas

### 3.1 The Host
**Profile:** Organizes events (InvestorCamp, portfolio demos, industry meetups)  
**Needs:**
- Quick event creation and management
- Real-time attendance visibility
- Automated attendee communications
- Post-event analytics

### 3.2 The Attendee
**Profile:** Attends tech, VC, and startup events in Silicon Valley/LATAM  
**Needs:**
- Discover relevant events nearby
- Easy RSVP without app
- Day-of logistics (location, parking, agenda)
- Track events they've attended

---

## 4. Core Features

### 4.1 Host Mode

| Feature | Description | Status |
|---------|-------------|--------|
| **List My Events** | Show all events user is hosting | ✅ |
| **Event Details** | Get full event info | ✅ |
| **Guest List** | View RSVP'd attendees | ✅ |
| **Check-in Status** | Attendance counts | 🔜 v2.1 |

### 4.2 Attendee Mode

| Feature | Description | Status |
|---------|-------------|--------|
| **Search Events** | Search by topic/theme/keyword | ✅ |
| **Discover Events** | Search by location/date | ✅ |
| **Location Filter** | Filter by radius | ✅ |
| **My RSVP'd Events** | Events I'm attending | ✅ |
| **Event Details** | Full event info | ✅ |
| **RSVP** | yes/no/maybe/waitlist | ✅ |
| **Calendar Add** | Add to Google Calendar | ✅ |

### 4.3 Proactive Features (Future)

| Feature | Trigger | Status |
|---------|---------|--------|
| **Day-of Reminder** | Morning of event | 🔜 v2.2 |
| **New Event Alert** | Host posts new event | 🔜 v2.2 |

---

## 5. Technical Architecture

### 5.1 System Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                      Clawdbot Gateway                           │
│                                                                  │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────────┐ │
│  │ WhatsApp    │    │  HEARTBEAT  │    │   Command Parser    │ │
│  │ Interface   │    │  Scheduler  │    │                     │ │
│  └─────────────┘    └─────────────┘    └─────────────────────┘ │
│         │                  │                     │              │
│         └──────────────────┼─────────────────────┘              │
│                            ▼                                    │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │                    Luma Skill Module                       │ │
│  │                                                            │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌───────────────────┐  │ │
│  │  │ Host Mode   │  │ Attendee    │  │   Scraper Engine  │  │ │
│  │  │ Handler     │  │ Mode Handler│  │   (cheerio/fetch) │  │ │
│  │  └─────────────┘  └─────────────┘  └───────────────────┘  │ │
│  │                                                            │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌───────────────────┐  │ │
│  │  │ RSVP        │  │ Calendar    │  │   Rate Limiter    │  │ │
│  │  │ Handler     │  │ Sync (gog)  │  │   + Backoff       │  │ │
│  │  └─────────────┘  └─────────────┘  └───────────────────┘  │ │
│  └───────────────────────────────────────────────────────────┘ │
│                            │                                    │
│         ┌──────────────────┼──────────────────┐                │
│         ▼                  ▼                  ▼                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐    │
│  │ lu.ma       │  │ Google      │  │   pass (Cookies)    │    │
│  │ (scraping)  │  │ Calendar    │  │                     │    │
│  └─────────────┘  └─────────────┘  └─────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 File Structure

```
luma/
├── src/
│   ├── index.ts          # Main entry, command routing
│   ├── scraper.ts        # Web scraping logic
│   ├── calendar.ts       # Google Calendar sync via gog
│   ├── rsvp.ts           # RSVP submission
│   ├── utils.ts          # Backoff, parsing, geocoding
│   └── skill-types.ts    # Tool definitions
├── dist/                 # Compiled JS
├── skill.json            # Clawdbot skill manifest
├── SKILL.md              # Agent instructions
├── README.md             # User documentation
└── package.json
```

### 5.3 Data Models

#### Event Object (Scraped)
```typescript
interface LumaEvent {
  slug: string;
  title: string;
  description: string;
  start_time: string;
  end_time: string;
  timezone: string;
  location: {
    type: 'physical' | 'virtual';
    name?: string;
    address?: string;
    coordinates?: { lat: number; lng: number };
  };
  cover_image?: string;
  host_name: string;
  host_id: string;
  status: string;
  url: string;
}
```

#### RSVP Result
```typescript
interface RSVPResult {
  success: boolean;
  message: string;
}
```

#### Calendar Sync Result
```typescript
interface CalendarSyncResult {
  success: boolean;
  message: string;
  account?: string;
  calendar_id?: string;
}
```

### 5.4 Key Implementations

#### Exponential Backoff
```typescript
export async function fetchWithBackoff(
  url: string,
  options: RequestInit = {},
  backoffOptions: BackoffOptions = {}
): Promise<Response> {
  // Retries with exponential delay + jitter
  // Respects Retry-After header
  // Rate limits to 1 req/sec floor
}
```

#### Fallback Selector Pattern
```typescript
function selectText($: CheerioAPI, selectors: string[], label: string): string {
  for (const selector of selectors) {
    const text = $(selector).first().text().trim();
    if (text) return text;
  }
  console.warn(`[luma] Selector failed for ${label}`);
  return '';
}
```

#### Next.js Data Extraction
```typescript
export function extractJsonScript(html: string, scriptId: string): unknown | null {
  const regex = new RegExp(`<script[^>]*id="${scriptId}"[^>]*>([\\s\\S]*?)</script>`, 'i');
  const match = html.match(regex);
  if (!match) return null;
  return JSON.parse(match[1]);
}
```

---

## 6. Command Reference

### 6.1 Host Commands

| Command | Description | Status |
|---------|-------------|--------|
| `luma host events` | List hosted events | ✅ |
| `luma host event <slug>` | Event details | ✅ |
| `luma host guests <slug>` | Guest list | ✅ |

### 6.2 Attendee Commands

| Command | Description | Status |
|---------|-------------|--------|
| `luma search <topic>` | Search by topic/theme/keyword | ✅ |
| `luma search <topic> near <location>` | Topic + location filter | ✅ |
| `luma events near <location>` | Discover events | ✅ |
| `luma events on <date>` | Events on date | ✅ |
| `luma my events` | RSVP'd events | ✅ |
| `luma event <slug>` | Event details | ✅ |
| `luma rsvp <slug> <response>` | RSVP (yes/no/maybe/waitlist) | ✅ |
| `luma add calendar <slug>` | Add to Google Calendar | ✅ |

### 6.3 Utility Commands

| Command | Description | Status |
|---------|-------------|--------|
| `luma configure` | Set up cookies | ✅ |
| `luma status` | Check connection | ✅ |
| `luma help` | Show help | ✅ |

---

## 7. Version History & Roadmap

### 7.1 Completed

#### v1.0 — Core Scraping ✅
- [x] Discover public events (no auth)
- [x] Event details scraping
- [x] Location filtering (geocoding)
- [x] Help command

#### v1.1 — Authentication ✅
- [x] Cookie-based authentication
- [x] My RSVP'd events
- [x] My hosted events
- [x] Guest list viewing

#### v2.0 — Actions ✅
- [x] RSVP submission (yes/no/maybe/waitlist)
- [x] Calendar sync via gog CLI
- [x] Exponential backoff with jitter
- [x] Fallback selectors + Next.js parsing
- [x] Comprehensive error handling

### 7.2 Planned

#### v2.1 — Host Tools
- [ ] Check-in support for hosts
- [ ] Attendance analytics

#### v2.2 — Automation
- [ ] Event creation
- [ ] Day-of reminders
- [ ] New event alerts

---

## 8. Configuration & Setup

### 8.1 Prerequisites

```bash
# Required
npm install cheerio

# Optional: For calendar sync
# Requires gog CLI with authorized Google account
gog auth add you@example.com
```

### 8.2 Setup Commands

```bash
# 1. Store Luma cookies for authenticated features
pass insert luma/cookies
# Paste: {"luma_session": "...", "luma_user_id": "..."}

# 2. Verify
luma status
```

### 8.3 Getting Cookies

1. Log into lu.ma in Chrome
2. Open DevTools → Application → Cookies
3. Copy `luma_session` and `luma_user_id` values
4. Format as JSON and store in pass

---

## 9. Dependencies

```json
{
  "dependencies": {
    "cheerio": "^1.0.0"
  }
}
```

**System dependencies:**
- `pass` — Secure cookie storage
- `gog` — Google Calendar sync (optional)

---

## 10. Limitations

- **Scraping Changes**: Luma can change HTML structure; fallback selectors help but may still break
- **RSVP Variability**: RSVP endpoints can change; failures return actionable errors
- **Rate Limits**: Exponential backoff reduces risk, but heavy use may still trigger blocks
- **Calendar Sync**: Requires `gog` CLI and a configured Google account

---

## 11. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-01-29 | Patti | Initial draft (API-based) |
| 1.1 | 2026-01-29 | Patti | Pivoted to web scraping |
| 2.0 | 2026-01-29 | Patti | Added RSVP, calendar sync, backoff, fallback selectors |
| 2.1 | 2026-01-29 | Patti | Added topic/theme search (`luma search`) |

---

*Document created for Mario Valle Reyes*  
*Last updated: 2026-01-29*

### README.md

# 📅 Luma Event Manager

A Clawdbot skill for managing [Luma](https://lu.ma) events as both host and attendee. Discover nearby events, view guest lists, and track your RSVPs — all via web scraping (no API key required).

## Features

### Public Access (No Auth)
- 🔍 Search events by topic, theme, or keyword
- 📍 Discover events near any location
- 📄 View event details (title, date, location, host)
- 🌍 Geographic search with radius filtering

### Authenticated Access (With Cookies)
- 📋 View your RSVP'd events
- 🎯 View events you're hosting
- 👥 Access guest lists for your events
- ✅ RSVP to events
- 📆 Sync events to Google Calendar (via `gog` CLI)

## Installation

### Via ClawdHub
```bash
npx clawdhub install luma
```

### Manual
```bash
cd ~/clawd/skills/luma
npm install
npm run build
```

## Usage

### Search by Topic
```
"luma search AI"
"luma search startup"
"luma search AI near San Francisco"
```

### Discover Events by Location
```
"luma events near San Francisco"
"luma events near Belmont this weekend"
"luma event ai-meetup-sf"
```

### Host Mode (Auth Required)
```
"luma host events"           # List your hosted events
"luma host guests <slug>"    # View guest list
```

### Attendee Mode (Auth Required)
```
"luma my events"             # Your RSVP'd events
"luma rsvp <slug> <response>"# RSVP yes/no/maybe/waitlist
```

### Utility Commands
```
"luma configure"             # Set up authentication
"luma status"                # Check connection
"luma help"                  # Show all commands
"luma add calendar <slug>"   # Add event to Google Calendar
```

## Setup

### Basic (Public Events Only)
No setup required! Just start using discover commands.

### Full Access (Your Events + Guest Lists)

1. Log into [lu.ma](https://lu.ma) in your browser
2. Open DevTools (F12) → Application → Cookies → lu.ma
3. Copy these cookie values:
   - `luma_session`
   - `luma_user_id`
4. Store in pass:
   ```bash
   pass insert luma/cookies
   # Enter: {"luma_session": "value", "luma_user_id": "value"}
   ```

### Calendar Sync (Optional)
Requires the `gog` CLI with an authorized Google account.

1. Add your account (if not already):
   ```bash
   gog auth add you@example.com
   ```
2. Create the calendar entry:
   ```
   "luma add calendar <slug>"
   ```
3. If you have multiple Google accounts, provide the account:
   ```
   "luma add calendar <slug> --account you@example.com"
   ```
4. (Optional) Target a specific calendar:
   ```
   "luma add calendar <slug> --calendar_id primary"
   ```

## Technical Details

### How It Works
- **Web Scraping**: Parses lu.ma HTML pages using Cheerio
- **Geocoding**: Uses Nominatim (OpenStreetMap) for location search — free, no API key
- **Auth**: Cookie-based authentication stored in `pass` (password manager)
- **Rate Limiting**: Exponential backoff with a 1 req/sec floor to respect lu.ma
- **Resilience**: Fallback selectors + Next.js JSON parsing with warnings when selectors fail

### Dependencies
- `cheerio` — HTML parsing
- `typescript` — Type safety
- `pass` — Cookie storage for authenticated features
- `gog` — Google Calendar sync (optional)

### Project Structure
```
luma/
├── SKILL.md           # Clawdbot skill documentation
├── README.md          # This file
├── package.json       # Dependencies
├── tsconfig.json      # TypeScript config
├── src/
│   ├── index.ts       # Main handler & tool definitions
│   ├── scraper.ts     # Web scraping logic
│   ├── utils.ts       # Geocoding, date formatting
│   └── skill-types.ts # Type definitions
└── dist/              # Compiled JavaScript
```

## Limitations

- **Scraping Changes**: Luma can change HTML structure; fallback selectors help but may still break
- **RSVP Variability**: RSVP endpoints can change; failures return actionable errors
- **Rate Limits**: Exponential backoff reduces risk, but heavy use may still trigger blocks
- **Calendar Sync**: Requires `gog` CLI and a configured Google account

## Roadmap

- [ ] v2.1: Check-in support for hosts
- [ ] v2.2: Event creation

## Contributing

1. Fork this repo
2. Make changes in `src/`
3. Run `npm run build`
4. Test locally
5. Submit PR

## License

MIT

---

Built for [Clawdbot](https://github.com/clawdbot/clawdbot) 🦞


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mariovallereyes",
  "slug": "luma-event-manager",
  "displayName": "Luma Event Manager",
  "latest": {
    "version": "2.1.1",
    "publishedAt": 1769735050059,
    "commit": "https://github.com/clawdbot/skills/commit/7078591344967762f49c686ba9a30054f3096509"
  },
  "history": [
    {
      "version": "2.1.0",
      "publishedAt": 1769734737613,
      "commit": "https://github.com/clawdbot/skills/commit/69ecf4baba6b6860eb0775f92aec142a0e5d067c"
    }
  ]
}
```

### package.json

```json
{
  "name": "luma-skill",
  "version": "1.1.0",
  "description": "Luma Event Manager skill for Clawdbot (web scraping)",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch"
  },
  "keywords": [
    "luma",
    "events",
    "calendar",
    "clawdbot",
    "skill",
    "scraping"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "cheerio": "^1.2.0"
  },
  "devDependencies": {
    "@types/node": "^20.19.30",
    "typescript": "^5.9.3"
  }
}
```

### skill.json

```json
{
  "tools": {
    "luma_host_events": {
      "name": "luma_host_events",
      "description": "List all events the user is hosting",
      "parameters": {
        "type": "object",
        "properties": {
          "status": {
            "type": "string",
            "enum": ["upcoming", "past", "all"],
            "description": "Filter by event status"
          }
        }
      }
    },
    "luma_host_event": {
      "name": "luma_host_event",
      "description": "Get detailed information about a hosted event",
      "parameters": {
        "type": "object",
        "properties": {
          "event_id": {
            "type": "string",
            "description": "Luma event ID"
          }
        },
        "required": ["event_id"]
      }
    },
    "luma_host_guests": {
      "name": "luma_host_guests",
      "description": "View guest list for a hosted event",
      "parameters": {
        "type": "object",
        "properties": {
          "event_id": {
            "type": "string",
            "description": "Luma event ID"
          }
        },
        "required": ["event_id"]
      }
    },
    "luma_search": {
      "name": "luma_search",
      "description": "Search events by topic, theme, or keyword",
      "parameters": {
        "type": "object",
        "properties": {
          "query": {
            "type": "string",
            "description": "Search query (topic, theme, keyword)"
          },
          "location": {
            "type": "string",
            "description": "Optional location to narrow results"
          }
        },
        "required": ["query"]
      }
    },
    "luma_events_near": {
      "name": "luma_events_near",
      "description": "Discover events near a location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "Location (city, address, etc.)"
          },
          "radius_miles": {
            "type": "number",
            "description": "Search radius in miles (default: 25)"
          },
          "start_date": {
            "type": "string",
            "description": "Start date filter (ISO format)"
          },
          "end_date": {
            "type": "string",
            "description": "End date filter (ISO format)"
          }
        },
        "required": ["location"]
      }
    },
    "luma_events_on": {
      "name": "luma_events_on",
      "description": "Find events on a specific date",
      "parameters": {
        "type": "object",
        "properties": {
          "date": {
            "type": "string",
            "description": "Date (today, tomorrow, or YYYY-MM-DD)"
          }
        },
        "required": ["date"]
      }
    },
    "luma_my_events": {
      "name": "luma_my_events",
      "description": "List events the user has RSVP'd to",
      "parameters": {
        "type": "object",
        "properties": {}
      }
    },
    "luma_event_details": {
      "name": "luma_event_details",
      "description": "Get detailed information about an event",
      "parameters": {
        "type": "object",
        "properties": {
          "event_id": {
            "type": "string",
            "description": "Luma event ID"
          }
        },
        "required": ["event_id"]
      }
    },
    "luma_rsvp": {
      "name": "luma_rsvp",
      "description": "RSVP to an event",
      "parameters": {
        "type": "object",
        "properties": {
          "event_id": {
            "type": "string",
            "description": "Luma event ID"
          },
        "response": {
          "type": "string",
          "enum": ["yes", "no", "maybe", "waitlist"],
          "description": "RSVP response (yes, no, maybe, waitlist)"
        }
        },
        "required": ["event_id", "response"]
      }
    },
    "luma_add_calendar": {
      "name": "luma_add_calendar",
      "description": "Add event to Google Calendar",
      "parameters": {
        "type": "object",
        "properties": {
          "event_id": {
            "type": "string",
            "description": "Luma event ID"
          },
          "account": {
            "type": "string",
            "description": "Google account email for gog CLI"
          },
          "calendar_id": {
            "type": "string",
            "description": "Google Calendar ID (default: primary)"
          }
        },
        "required": ["event_id"]
      }
    },
    "luma_configure": {
      "name": "luma_configure",
      "description": "Configure Luma API key",
      "parameters": {
        "type": "object",
        "properties": {}
      }
    },
    "luma_status": {
      "name": "luma_status",
      "description": "Check Luma connection status",
      "parameters": {
        "type": "object",
        "properties": {}
      }
    },
    "luma_help": {
      "name": "luma_help",
      "description": "Show help for Luma skill",
      "parameters": {
        "type": "object",
        "properties": {}
      }
    }
  }
}
```

### src/calendar.ts

```typescript
/**
 * Google Calendar sync via gog CLI
 */

import { execFile } from 'child_process';
import { promisify } from 'util';
import { LumaEvent } from './index';

const execFileAsync = promisify(execFile);

interface CalendarSyncOptions {
  account?: string;
  calendarId?: string;
}

interface GogAccount {
  email: string;
}

function toRfc3339(input: string): string | null {
  if (!input) return null;
  const parsed = new Date(input);
  if (Number.isNaN(parsed.getTime())) {
    return null;
  }
  return parsed.toISOString();
}

function buildDescription(event: LumaEvent): string {
  const parts: string[] = [];
  if (event.description) {
    parts.push(event.description.trim());
  }
  parts.push(`Luma: ${event.url}`);
  return parts.join('\n\n');
}

function resolveLocation(event: LumaEvent): string {
  if (event.location.type === 'virtual') {
    return event.location.virtual_link || 'Virtual event';
  }
  return event.location.address || event.location.name || 'See event page';
}

async function runGogCommand(args: string[]): Promise<{ stdout: string; stderr: string }> {
  try {
    const result = await execFileAsync('gog', args, { encoding: 'utf8' });
    return { stdout: result.stdout, stderr: result.stderr ?? '' };
  } catch (error: any) {
    const stderr = error?.stderr || '';
    const stdout = error?.stdout || '';
    const message = error?.message || 'gog command failed';
    throw new Error(`${message}\n${stderr || stdout}`.trim());
  }
}

async function listGogAccounts(): Promise<GogAccount[]> {
  try {
    const { stdout } = await runGogCommand(['auth', 'list', '--json']);
    const parsed = JSON.parse(stdout) as GogAccount[];
    return Array.isArray(parsed) ? parsed : [];
  } catch (error) {
    console.warn('[luma] Unable to list gog accounts:', error instanceof Error ? error.message : error);
    return [];
  }
}

async function resolveAccount(explicitAccount?: string): Promise<string | null> {
  if (explicitAccount) {
    return explicitAccount;
  }

  const envAccount = process.env.GOG_ACCOUNT;
  if (envAccount) {
    return envAccount;
  }

  const accounts = await listGogAccounts();
  if (accounts.length === 1) {
    return accounts[0].email;
  }

  return null;
}

export async function syncEventToGoogleCalendar(
  event: LumaEvent,
  options: CalendarSyncOptions = {}
): Promise<{
  success: boolean;
  message: string;
  event_id?: string;
  calendar_id?: string;
  account?: string;
}> {
  const account = await resolveAccount(options.account);
  if (!account) {
    return {
      success: false,
      message: 'Multiple or zero Google accounts found. Provide an account email or set GOG_ACCOUNT.',
    };
  }

  const calendarId = options.calendarId || 'primary';
  const start = toRfc3339(event.start_time);
  if (!start) {
    return {
      success: false,
      message: 'Event start time is missing or invalid. Cannot create calendar entry.',
      account,
      calendar_id: calendarId,
    };
  }

  const end = toRfc3339(event.end_time) || new Date(new Date(start).getTime() + 60 * 60 * 1000).toISOString();
  const description = buildDescription(event);
  const location = resolveLocation(event);

  const args = [
    'calendar',
    'create',
    calendarId,
    '--summary',
    event.title,
    '--from',
    start,
    '--to',
    end,
    '--description',
    description,
    '--location',
    location,
    '--source-url',
    event.url,
    '--source-title',
    'Luma',
    '--send-updates',
    'none',
    '--account',
    account,
    '--json',
  ];

  try {
    const { stdout } = await runGogCommand(args);
    const payload = stdout ? JSON.parse(stdout) as { id?: string } : {};
    return {
      success: true,
      message: `Added to Google Calendar (${calendarId}).`,
      event_id: payload.id,
      calendar_id: calendarId,
      account,
    };
  } catch (error) {
    return {
      success: false,
      message: error instanceof Error ? error.message : 'Failed to create calendar entry.',
      account,
      calendar_id: calendarId,
    };
  }
}
```

### src/index.ts

```typescript
/**
 * Luma Event Manager Skill for Clawdbot
 * 
 * Manage Luma events as host or attendee via web scraping.
 * Geographic filtering, guest lists, RSVP, and calendar sync.
 */

import { tools } from './skill-types';
import * as scraper from './scraper';
import { geocodeLocation, calculateDistance, formatDate, parseEventId } from './utils';
import { syncEventToGoogleCalendar } from './calendar';
import { rsvpToEvent } from './rsvp';

// Type definitions for Luma data
export interface LumaEvent {
  slug: string;
  title: string;
  description: string;
  start_time: string;
  end_time: string;
  timezone: string;
  location: {
    type: 'physical' | 'virtual' | 'hybrid';
    name?: string;
    address?: string;
    coordinates?: { lat: number; lng: number };
    virtual_link?: string;
  };
  cover_image?: string;
  status: 'draft' | 'published' | 'cancelled' | 'completed';
  host_id: string;
  host_name?: string;
  url: string;
}

export interface Attendee {
  name: string;
  avatar?: string;
  status: 'going' | 'maybe' | 'waitlisted';
}

export interface Location {
  lat: number;
  lng: number;
}

// Export tools for Clawdbot
export { tools };

// Main handler function
export async function handleToolCall(toolName: string, args: Record<string, any>): Promise<any> {
  switch (toolName) {
    case 'luma_host_events':
      return handleHostEvents();
    case 'luma_host_event':
      return handleHostEvent(args.event_id || args.slug);
    case 'luma_host_guests':
      return handleHostGuests(args.event_id || args.slug);
    case 'luma_events_near':
      return handleEventsNear(args.location, args.radius_miles, args.start_date, args.end_date);
    case 'luma_search':
      return handleSearch(args.query, args.location);
    case 'luma_events_on':
      return handleEventsOnDate(args.date);
    case 'luma_my_events':
      return handleMyEvents();
    case 'luma_event_details':
      return handleEventDetails(args.event_id || args.slug);
    case 'luma_rsvp':
      return handleRSVP(args.event_id || args.slug, args.response);
    case 'luma_add_calendar':
      return handleAddCalendar(args.event_id || args.slug, args.account, args.calendar_id);
    case 'luma_configure':
      return handleConfigure();
    case 'luma_status':
      return handleStatus();
    case 'luma_help':
      return handleHelp();
    default:
      return { error: `Unknown tool: ${toolName}` };
  }
}

// Handler implementations

async function handleHostEvents(): Promise<any> {
  const cookies = await scraper.loadCookies();
  
  if (!cookies) {
    return {
      error: 'Not authenticated',
      message: "You need to set up Luma cookies first. Run 'luma configure' for instructions.",
    };
  }
  
  const events = await scraper.scrapeHostedEvents(cookies);
  
  if (events.length === 0) {
    return { message: "No hosted events found." };
  }
  
  return {
    count: events.length,
    events: events.map(e => ({
      slug: e.slug,
      title: e.title,
      url: e.url,
    })),
  };
}

async function handleHostEvent(slug: string): Promise<any> {
  if (!slug) {
    return { error: "Event slug is required" };
  }
  
  const event = await scraper.scrapeEvent(slug);
  
  if (!event) {
    return { error: `Event '${slug}' not found` };
  }
  
  return {
    title: event.title,
    description: event.description,
    date: event.start_time,
    location: event.location.address || event.location.type,
    host: event.host_name,
    url: event.url,
  };
}

async function handleHostGuests(slug: string): Promise<any> {
  if (!slug) {
    return { error: "Event slug is required" };
  }
  
  const cookies = await scraper.loadCookies();
  
  if (!cookies) {
    return {
      error: 'Not authenticated',
      message: "You need to set up Luma cookies to view guest lists. Run 'luma configure' for instructions.",
    };
  }
  
  const guests = await scraper.scrapeGuestList(slug, cookies);
  
  if (guests.length === 0) {
    return { message: "No guests found or unable to access guest list." };
  }
  
  return {
    count: guests.length,
    guests: guests.map(g => ({
      name: g.name,
      status: g.status,
    })),
  };
}

async function handleEventsNear(
  location: string,
  radiusMiles: number = 25,
  startDate?: string,
  endDate?: string
): Promise<any> {
  if (!location) {
    return { error: "Location is required" };
  }
  
  // Geocode the location
  const coords = await geocodeLocation(location);
  
  if (!coords) {
    return { error: `Could not find location: ${location}` };
  }
  
  // Scrape discover page with location
  const events = await scraper.scrapeDiscover({
    lat: coords.lat,
    lng: coords.lng,
  });
  
  if (events.length === 0) {
    return { message: `No events found near ${location}` };
  }
  
  return {
    location,
    coordinates: coords,
    radius: radiusMiles,
    count: events.length,
    events: events.slice(0, 10).map(e => ({
      title: e.title,
      slug: e.slug,
      url: e.url,
    })),
    note: "For more details, use 'luma event <slug>'",
  };
}

async function handleSearch(query: string, location?: string): Promise<any> {
  if (!query) {
    return { error: "Search query is required" };
  }

  // Optionally geocode location for combined search
  let coords: { lat: number; lng: number } | undefined;
  if (location) {
    coords = await geocodeLocation(location) || undefined;
  }

  const events = await scraper.scrapeDiscover({
    query,
    lat: coords?.lat,
    lng: coords?.lng,
  });

  if (events.length === 0) {
    return { 
      message: `No events found for "${query}"${location ? ` near ${location}` : ''}`,
      suggestion: "Try broader terms or check lu.ma/discover directly",
    };
  }

  return {
    query,
    location: location || null,
    count: events.length,
    events: events.slice(0, 15).map(e => ({
      title: e.title,
      slug: e.slug,
      url: e.url,
    })),
    note: "For details, use 'luma event <slug>'",
  };
}

async function handleEventsOnDate(date: string): Promise<any> {
  // For now, just return discover results
  // TODO: Filter by date
  const events = await scraper.scrapeDiscover({});
  
  return {
    date,
    count: events.length,
    events: events.slice(0, 10).map(e => ({
      title: e.title,
      slug: e.slug,
      url: e.url,
    })),
    note: "Date filtering coming soon. Showing all upcoming events.",
  };
}

async function handleMyEvents(): Promise<any> {
  const cookies = await scraper.loadCookies();
  
  if (!cookies) {
    return {
      error: 'Not authenticated',
      message: "You need to set up Luma cookies first. Run 'luma configure' for instructions.",
    };
  }
  
  const events = await scraper.scrapeMyEvents(cookies);
  
  if (events.length === 0) {
    return { message: "No upcoming RSVP'd events found." };
  }
  
  return {
    count: events.length,
    events: events.map(e => ({
      title: e.title,
      slug: e.slug,
      url: e.url,
    })),
  };
}

async function handleEventDetails(slug: string): Promise<any> {
  if (!slug) {
    return { error: "Event slug is required. Example: 'luma event ai-meetup-sf'" };
  }
  
  // Clean the slug (remove URL if full URL provided)
  const cleanSlug = slug.replace('https://lu.ma/', '').replace('http://lu.ma/', '').split('/')[0];
  
  const event = await scraper.scrapeEvent(cleanSlug);
  
  if (!event) {
    return { error: `Event '${cleanSlug}' not found. Check the event URL/slug.` };
  }
  
  return {
    title: event.title,
    description: event.description || 'No description available',
    date: event.start_time || 'Date not available',
    location: event.location.type === 'virtual' 
      ? '🌐 Virtual Event' 
      : `📍 ${event.location.address || 'Location on event page'}`,
    host: event.host_name || 'Unknown',
    url: event.url,
    image: event.cover_image,
  };
}

async function handleRSVP(slug: string, response: string): Promise<any> {
  if (!slug) {
    return { error: 'Event slug is required for RSVP.' };
  }
  if (!response) {
    return { error: 'RSVP response is required (yes, no, maybe, waitlist).' };
  }

  const cookies = await scraper.loadCookies();
  if (!cookies) {
    return {
      error: 'Not authenticated',
      message: "You need to set up Luma cookies to RSVP. Run 'luma configure' for instructions.",
    };
  }

  const cleanSlug = parseEventId(slug);
  const result = await rsvpToEvent(cleanSlug, response, cookies);

  if (!result.success) {
    return {
      error: 'RSVP failed',
      message: result.message,
      url: `https://lu.ma/${cleanSlug}`,
    };
  }

  return {
    message: result.message,
    url: `https://lu.ma/${cleanSlug}`,
  };
}

async function handleAddCalendar(slug: string, account?: string, calendarId?: string): Promise<any> {
  if (!slug) {
    return { error: 'Event slug is required.' };
  }

  const cleanSlug = parseEventId(slug);
  const event = await scraper.scrapeEvent(cleanSlug);
  
  if (!event) {
    return { error: `Event '${cleanSlug}' not found` };
  }

  const result = await syncEventToGoogleCalendar(event, {
    account,
    calendarId,
  });

  if (!result.success) {
    return {
      error: 'Calendar sync failed',
      message: result.message,
      account: result.account,
      calendar_id: result.calendar_id,
    };
  }
  
  return {
    message: result.message,
    event: event.title,
    calendar_id: result.calendar_id,
    account: result.account,
    url: event.url,
  };
}

async function handleConfigure(): Promise<any> {
  const isAuth = await scraper.isAuthenticated();
  
  return {
    authenticated: isAuth,
    message: isAuth 
      ? "✅ Luma cookies are configured. You can access your events and guest lists."
      : "❌ Luma cookies not configured.",
    instructions: [
      "To set up authenticated access:",
      "",
      "1. Log into lu.ma in your browser",
      "2. Open DevTools (F12) → Application → Cookies → lu.ma",
      "3. Copy these cookie values:",
      "   - luma_session",
      "   - luma_user_id (or similar auth cookies)",
      "",
      "4. Run: pass insert luma/cookies",
      "5. Enter JSON format:",
      '   {"luma_session": "your_value", "luma_user_id": "your_value"}',
      "",
      "Without cookies, you can still discover public events.",
    ].join('\n'),
  };
}

async function handleStatus(): Promise<any> {
  const isAuth = await scraper.isAuthenticated();
  
  // Test scraping with a simple request
  let scrapingWorks = false;
  try {
    const events = await scraper.scrapeDiscover({});
    scrapingWorks = events.length >= 0; // Even 0 events is OK if no error
  } catch {
    scrapingWorks = false;
  }
  
  return {
    status: scrapingWorks ? 'operational' : 'degraded',
    authenticated: isAuth,
    scraping: scrapingWorks ? 'working' : 'error',
    message: scrapingWorks 
      ? `Luma skill is operational. ${isAuth ? 'Authenticated.' : 'Not authenticated (public access only).'}`
      : 'Luma scraping may be blocked or lu.ma is unavailable.',
  };
}

async function handleHelp(): Promise<any> {
  return {
    message: `📅 Luma Event Manager Help

DISCOVER (no auth required):
  luma search <topic>          - Search by topic/theme/keyword
  luma events near <location>  - Find events nearby
  luma events on <date>        - Events on specific date
  luma event <slug>            - Event details

MY EVENTS (auth required):
  luma my events               - Your RSVP'd events
  luma host events             - Events you're hosting
  luma host guests <slug>      - View guest list
  luma rsvp <slug> <response>  - RSVP yes/no/maybe/waitlist

SETUP:
  luma configure               - Set up cookies
  luma status                  - Check connection
  luma help                    - Show this help
  luma add calendar <slug>     - Add event to Google Calendar (optional: account/calendar)

EXAMPLES:
  "luma search AI"
  "luma search startup near San Francisco"
  "luma events near San Francisco"
  "luma event ai-meetup-sf"
  "luma my events"
  "luma rsvp ai-meetup-sf yes"
  "luma add calendar ai-meetup-sf"

Note: For host features, you need to configure cookies first.`,
  };
}
```

### src/rsvp.ts

```typescript
/**
 * RSVP support via lu.ma scraping + POST
 */

import * as cheerio from 'cheerio';
import { fetchWithBackoff, extractJsonScript, findFirstObjectWithKeys } from './utils';

const LUMA_BASE_URL = 'https://lu.ma';
const USER_AGENT = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36';

const LUMA_BACKOFF_OPTIONS = {
  minIntervalMs: 1000,
  maxRetries: 4,
  baseDelayMs: 500,
  maxDelayMs: 8000,
  retryOnStatuses: [429, 500, 502, 503, 504],
};

function getString(value: unknown): string | undefined {
  if (typeof value === 'string') {
    const trimmed = value.trim();
    return trimmed ? trimmed : undefined;
  }
  return undefined;
}

function normalizeRsvpResponse(response: string): string {
  const normalized = response.toLowerCase().trim();
  if (['yes', 'going', 'y', 'true'].includes(normalized)) return 'yes';
  if (['no', 'not_going', 'n', 'false'].includes(normalized)) return 'no';
  if (['maybe', 'interested'].includes(normalized)) return 'maybe';
  if (['waitlist', 'waitlisted'].includes(normalized)) return 'waitlist';
  return normalized || 'yes';
}

function findFirstValueByKey(value: unknown, key: string): string | undefined {
  if (!value || typeof value !== 'object') {
    return undefined;
  }

  if (!Array.isArray(value)) {
    const candidate = value as Record<string, unknown>;
    const found = getString(candidate[key]);
    if (found) {
      return found;
    }
  }

  const entries = Array.isArray(value)
    ? value
    : Object.values(value as Record<string, unknown>);

  for (const entry of entries) {
    const found = findFirstValueByKey(entry, key);
    if (found) {
      return found;
    }
  }

  return undefined;
}

async function fetchEventPage(slug: string, cookies: string): Promise<string> {
  const headers: Record<string, string> = {
    'User-Agent': USER_AGENT,
    'Accept': 'text/html,application/xhtml+xml',
    'Accept-Language': 'en-US,en;q=0.9',
    'Cookie': cookies,
  };

  const response = await fetchWithBackoff(
    `${LUMA_BASE_URL}/${slug}`,
    { headers },
    LUMA_BACKOFF_OPTIONS
  );

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
  }

  return response.text();
}

function extractEventId(html: string, slug: string): string | null {
  const $ = cheerio.load(html);

  const attributeKeys = [
    'data-event-id',
    'data-event_id',
    'data-event-uuid',
    'data-event_uuid',
  ];

  for (const key of attributeKeys) {
    const value = $(`[${key}]`).first().attr(key);
    if (value) {
      return value.trim();
    }
  }

  const metaId = $('meta[property="event:id"], meta[name="event:id"]').attr('content');
  if (metaId) {
    return metaId.trim();
  }

  const nextData = extractJsonScript(html, '__NEXT_DATA__');
  if (nextData) {
    const candidate = findFirstObjectWithKeys(
      nextData,
      ['slug'],
      (obj) => getString(obj.slug) === slug && Boolean(obj.id || obj.event_id)
    );

    if (candidate) {
      return getString(candidate.event_id) || getString(candidate.id) || null;
    }

    const fallbackId = findFirstValueByKey(nextData, 'event_id') || findFirstValueByKey(nextData, 'id');
    if (fallbackId) {
      return fallbackId;
    }
  }

  return null;
}

function extractCsrfToken(html: string): string | undefined {
  const $ = cheerio.load(html);
  const token =
    $('meta[name="csrf-token"]').attr('content') ||
    $('meta[name="csrfToken"]').attr('content') ||
    $('meta[name="csrf"]').attr('content') ||
    $('input[name="csrfmiddlewaretoken"]').attr('value');

  if (token) {
    return token.trim();
  }

  const nextData = extractJsonScript(html, '__NEXT_DATA__');
  if (!nextData) {
    return undefined;
  }

  return findFirstValueByKey(nextData, 'csrfToken') || findFirstValueByKey(nextData, 'csrf_token');
}

function buildPayloads(eventId: string, response: string): Array<Record<string, unknown>> {
  const payloads: Array<Record<string, unknown>> = [
    { event_id: eventId, response },
    { event_id: eventId, status: response },
    { event_id: eventId, answer: response },
    { event_id: eventId, rsvp: response },
    { event_id: eventId, value: response },
    { event_id: eventId, event_uuid: eventId, response },
  ];

  if (response === 'yes') {
    payloads.push({ event_id: eventId, going: true });
  }

  if (response === 'no') {
    payloads.push({ event_id: eventId, going: false });
  }

  return payloads;
}

export async function rsvpToEvent(
  slug: string,
  response: string,
  cookies: string
): Promise<{ success: boolean; message: string; details?: string } > {
  const normalized = normalizeRsvpResponse(response);
  const html = await fetchEventPage(slug, cookies);
  const eventId = extractEventId(html, slug);

  if (!eventId) {
    console.warn(`[luma] Unable to find event ID for ${slug}.`);
    return {
      success: false,
      message: 'Unable to find event ID. Luma page structure may have changed.',
    };
  }

  const csrfToken = extractCsrfToken(html);
  if (!csrfToken) {
    console.warn('[luma] CSRF token not found. RSVP may fail.');
  }

  const endpoints = [
    `${LUMA_BASE_URL}/api/v2/event/rsvp`,
    `${LUMA_BASE_URL}/api/v1/event/rsvp`,
    `${LUMA_BASE_URL}/api/event/rsvp`,
    `${LUMA_BASE_URL}/api/v2/event/${eventId}/rsvp`,
    `${LUMA_BASE_URL}/api/v1/event/${eventId}/rsvp`,
    `${LUMA_BASE_URL}/api/rsvp`,
  ];

  const payloads = buildPayloads(eventId, normalized);

  for (const endpoint of endpoints) {
    for (const payload of payloads) {
      const headers: Record<string, string> = {
        'User-Agent': USER_AGENT,
        'Accept': 'application/json, text/plain, */*',
        'Content-Type': 'application/json',
        'X-Requested-With': 'XMLHttpRequest',
        'Cookie': cookies,
      };

      if (csrfToken) {
        headers['x-csrf-token'] = csrfToken;
        headers['x-csrf'] = csrfToken;
      }

      const responseResult = await fetchWithBackoff(
        endpoint,
        {
          method: 'POST',
          headers,
          body: JSON.stringify(payload),
        },
        LUMA_BACKOFF_OPTIONS
      );

      const text = await responseResult.text();

      if (responseResult.ok) {
        return {
          success: true,
          message: `RSVP submitted (${normalized}).`,
          details: text.trim(),
        };
      }

      if (text.includes('already') || text.includes('duplicate')) {
        return {
          success: true,
          message: 'RSVP already recorded.',
          details: text.trim(),
        };
      }
    }
  }

  return {
    success: false,
    message: 'RSVP failed. Luma may have changed their RSVP endpoint.',
  };
}
```

### src/scraper.ts

```typescript
/**
 * Luma Web Scraper
 * Scrapes event data from lu.ma pages
 */

import * as cheerio from 'cheerio';
import { LumaEvent, Attendee, Location } from './index';
import { fetchWithBackoff, extractJsonScript, findFirstObjectWithKeys } from './utils';

const LUMA_BASE_URL = 'https://lu.ma';
const USER_AGENT = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36';

const LUMA_BACKOFF_OPTIONS = {
  minIntervalMs: 1000,
  maxRetries: 4,
  baseDelayMs: 500,
  maxDelayMs: 8000,
  retryOnStatuses: [429, 500, 502, 503, 504],
};

/**
 * Fetch with rate limiting
 */
async function fetchHtml(url: string, cookies?: string, options: RequestInit = {}): Promise<string> {
  const headers: Record<string, string> = {
    'User-Agent': USER_AGENT,
    'Accept': 'text/html,application/xhtml+xml',
    'Accept-Language': 'en-US,en;q=0.9',
  };
  
  if (cookies) {
    headers['Cookie'] = cookies;
  }
  
  const response = await fetchWithBackoff(
    url,
    {
      ...options,
      headers: {
        ...headers,
        ...(options.headers || {}),
      },
    },
    LUMA_BACKOFF_OPTIONS
  );
  
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${response.statusText}`);
  }
  
  return response.text();
}

function selectText($: cheerio.CheerioAPI, selectors: string[], label: string): string {
  for (const selector of selectors) {
    const text = $(selector).first().text().trim();
    if (text) {
      return text;
    }
  }
  console.warn(`[luma] Selector failed for ${label}: ${selectors.join(', ')}`);
  return '';
}

function selectAttr(
  $: cheerio.CheerioAPI,
  selectors: string[],
  attr: string,
  label: string,
  warnOnFail: boolean = true
): string | undefined {
  for (const selector of selectors) {
    const value = $(selector).first().attr(attr);
    if (value) {
      return value.trim();
    }
  }
  if (warnOnFail) {
    console.warn(`[luma] Selector failed for ${label}: ${selectors.join(', ')}`);
  }
  return undefined;
}

function getString(value: unknown): string | undefined {
  if (typeof value === 'string') {
    const trimmed = value.trim();
    return trimmed ? trimmed : undefined;
  }
  return undefined;
}

function extractEventFromNextData(nextData: unknown, slug: string): Partial<LumaEvent> | null {
  const candidate = findFirstObjectWithKeys(
    nextData,
    ['slug'],
    (obj) => {
      const slugValue = getString(obj.slug);
      const hasTitle = Boolean(getString(obj.title) || getString(obj.name) || getString(obj.event_name));
      return slugValue === slug && hasTitle;
    }
  );

  if (!candidate) {
    return null;
  }

  const title = getString(candidate.title) || getString(candidate.name) || getString(candidate.event_name);
  const startTime = getString(candidate.start_time)
    || getString(candidate.start_at)
    || getString(candidate.start);
  const endTime = getString(candidate.end_time) || getString(candidate.end_at) || getString(candidate.end);
  const timezone = getString(candidate.timezone) || getString(candidate.tz);
  const hostName = getString(candidate.host_name) || getString(candidate.host) || getString(candidate.organizer_name);
  const description = getString(candidate.description) || getString(candidate.summary) || getString(candidate.about);

  const locationCandidate = (candidate.location || candidate.place || candidate.venue) as Record<string, unknown> | undefined;
  const locationName = locationCandidate ? getString(locationCandidate.name) : undefined;
  const locationAddress = locationCandidate ? getString(locationCandidate.address) : undefined;
  const isVirtual = Boolean(
    candidate.is_virtual
    || candidate.virtual
    || getString(candidate.event_type) === 'virtual'
    || getString(candidate.location_type) === 'virtual'
  );

  return {
    slug,
    title: title || '',
    description: description || '',
    start_time: startTime || '',
    end_time: endTime || '',
    timezone: timezone || 'America/Los_Angeles',
    location: {
      type: isVirtual ? 'virtual' : 'physical',
      name: locationName,
      address: locationAddress,
    },
    host_name: hostName,
  };
}

function findEventList(value: unknown): Array<Record<string, unknown>> | null {
  if (!value || typeof value !== 'object') {
    return null;
  }

  if (Array.isArray(value)) {
    const isEventList = value.length > 0 && value.every(item => {
      return item && typeof item === 'object'
        && ('slug' in item)
        && (typeof (item as Record<string, unknown>).slug === 'string');
    });
    if (isEventList) {
      return value as Array<Record<string, unknown>>;
    }
  }

  const entries = Array.isArray(value)
    ? value
    : Object.values(value as Record<string, unknown>);

  for (const entry of entries) {
    const found = findEventList(entry);
    if (found) {
      return found;
    }
  }

  return null;
}

/**
 * Scrape event details from event page
 */
export async function scrapeEvent(slug: string): Promise<LumaEvent | null> {
  try {
    const url = `${LUMA_BASE_URL}/${slug}`;
    const html = await fetchHtml(url);
    const $ = cheerio.load(html);
    
    // Try multiple selectors (Luma's structure may vary)
    const title = selectText(
      $,
      ['h1', '[data-testid="event-title"]', 'title'],
      'event title'
    ).split('|')[0].trim();
    
    if (!title) {
      console.warn(`[luma] No title found for event ${slug}`);
    }
    
    // Extract date/time from meta tags or page content
    const dateText = selectAttr(
      $,
      ['meta[property="event:start_time"]', 'meta[name="event:start_time"]'],
      'content',
      'event time (meta)'
    ) || selectText($, ['[data-testid="event-time"]', '[class*="event-time"]'], 'event time');
    
    // Extract location
    const locationText = selectText(
      $,
      ['[data-testid="event-location"]', 'address', '[class*="event-location"]'],
      'event location'
    );
    
    const isVirtual = 
      html.includes('virtual') || 
      html.includes('online') ||
      $('[data-testid="virtual-badge"]').length > 0;
    
    // Extract host info
    const hostName = selectText(
      $,
      ['[data-testid="host-name"]', 'a[href*="/u/"]', '[class*="host"]'],
      'host name'
    ) || 'Unknown Host';
    
    // Extract description
    const description = selectText(
      $,
      ['[data-testid="event-description"]', '[class*="event-description"]'],
      'event description'
    ) || selectAttr($, ['meta[name="description"]', 'meta[property="og:description"]'], 'content', 'event description');
    
    // Extract cover image
    const coverImage = selectAttr(
      $,
      ['meta[property="og:image"]'],
      'content',
      'cover image',
      false
    ) || selectAttr(
      $,
      ['img[data-testid="cover-image"]', 'img[class*="cover"]'],
      'src',
      'cover image'
    );

    const nextData = extractJsonScript(html, '__NEXT_DATA__');
    const nextEvent = nextData ? extractEventFromNextData(nextData, slug) : null;

    const resolvedTitle = title || nextEvent?.title || '';
    if (!resolvedTitle) {
      return null;
    }
    
    return {
      slug,
      title: resolvedTitle,
      description: description || nextEvent?.description || '',
      start_time: dateText || nextEvent?.start_time || '',
      end_time: nextEvent?.end_time || '',
      timezone: nextEvent?.timezone || 'America/Los_Angeles',
      location: {
        type: nextEvent?.location?.type || (isVirtual ? 'virtual' : 'physical'),
        name: nextEvent?.location?.name,
        address: locationText || nextEvent?.location?.address,
      },
      cover_image: coverImage || nextEvent?.cover_image,
      status: 'published',
      host_id: '',
      host_name: hostName || nextEvent?.host_name,
      url,
    };
  } catch (error) {
    console.error(`Error scraping event ${slug}:`, error);
    return null;
  }
}

/**
 * Scrape events from discover page
 */
export async function scrapeDiscover(params: {
  lat?: number;
  lng?: number;
  query?: string;
}): Promise<LumaEvent[]> {
  try {
    const url = new URL(`${LUMA_BASE_URL}/discover`);
    
    if (params.lat && params.lng) {
      url.searchParams.set('geo', `${params.lat},${params.lng}`);
    }
    
    if (params.query) {
      url.searchParams.set('q', params.query);
    }
    
    const html = await fetchHtml(url.toString());
    const $ = cheerio.load(html);
    
    const events: LumaEvent[] = [];
    
    // Category slugs and city links to filter out (nav links, not events)
    const categoryPaths = new Set([
      'tech', 'food', 'ai', 'arts', 'climate', 'fitness', 'wellness', 'crypto',
      'music', 'sports', 'gaming', 'fashion', 'health', 'business', 'education',
      'networking', 'social', 'community', 'startup', 'design', 'marketing',
      // Common city/location slugs
      'atlanta', 'austin', 'boston', 'chicago', 'dallas', 'denver', 'houston',
      'los-angeles', 'miami', 'new-york', 'nyc', 'philadelphia', 'phoenix',
      'portland', 'san-diego', 'san-francisco', 'seattle', 'washington-dc',
      'london', 'paris', 'berlin', 'tokyo', 'singapore', 'toronto', 'vancouver',
      'sydney', 'melbourne', 'dubai', 'amsterdam', 'barcelona', 'mumbai',
      'calgary', 'las-vegas', 'mexico-city', 'montreal', 'ottawa', 'san-jose',
      'bay-area', 'silicon-valley', 'brooklyn', 'manhattan', 'la', 'sf',
      'hong-kong', 'shanghai', 'beijing', 'seoul', 'taipei', 'jakarta',
      'bangkok', 'kuala-lumpur', 'ho-chi-minh', 'hanoi', 'manila', 'delhi',
      'bangalore', 'hyderabad', 'chennai', 'pune', 'kolkata', 'tel-aviv',
      'jerusalem', 'cairo', 'johannesburg', 'cape-town', 'lagos', 'nairobi',
      'sao-paulo', 'rio', 'buenos-aires', 'santiago', 'bogota', 'lima', 'medellin',
    ]);

    // Track seen slugs to avoid duplicates
    const seenSlugs = new Set<string>();

    // Try to find event cards
    $('a[href^="/"]').each((i, el) => {
      const href = $(el).attr('href');
      if (!href || href.startsWith('/discover') || href.startsWith('/home')) {
        return;
      }
      
      const slug = href.replace('/', '').split('?')[0]; // Remove query params
      if (slug.includes('/') || slug.length < 3) {
        return;
      }

      // Skip category links and duplicates
      if (categoryPaths.has(slug.toLowerCase()) || seenSlugs.has(slug)) {
        return;
      }
      
      const title = $(el).find('h3, h4, [class*="title"]').first().text().trim();
      if (!title) {
        return;
      }

      // Skip if title matches a category name (additional filter)
      if (categoryPaths.has(title.toLowerCase().replace(/[^a-z]/g, ''))) {
        return;
      }

      seenSlugs.add(slug);
      events.push({
        slug,
        title,
        description: '',
        start_time: '',
        end_time: '',
        timezone: 'America/Los_Angeles',
        location: { type: 'physical' },
        status: 'published',
        host_id: '',
        host_name: '',
        url: `${LUMA_BASE_URL}/${slug}`,
      });
    });

    if (events.length === 0) {
      console.warn('[luma] No events found with primary selectors on discover page. Trying Next.js data...');
      const nextData = extractJsonScript(html, '__NEXT_DATA__');
      const eventList = nextData ? findEventList(nextData) : null;
      if (eventList) {
        for (const item of eventList) {
          const slugValue = getString(item.slug);
          const titleValue = getString(item.title) || getString(item.name) || getString(item.event_name);
          if (!slugValue || !titleValue) continue;
          events.push({
            slug: slugValue,
            title: titleValue,
            description: '',
            start_time: getString(item.start_time) || getString(item.start_at) || '',
            end_time: getString(item.end_time) || getString(item.end_at) || '',
            timezone: getString(item.timezone) || 'America/Los_Angeles',
            location: { type: 'physical' },
            status: 'published',
            host_id: '',
            host_name: getString(item.host_name) || '',
            url: `${LUMA_BASE_URL}/${slugValue}`,
          });
        }
      } else {
        console.warn('[luma] Next.js data did not include discover events list.');
      }
    }

    return events;
  } catch (error) {
    console.error('Error scraping discover page:', error);
    return [];
  }
}

/**
 * Scrape user's RSVP'd events (requires auth)
 */
export async function scrapeMyEvents(cookies: string): Promise<LumaEvent[]> {
  try {
    const html = await fetchHtml(`${LUMA_BASE_URL}/home`, cookies);
    const $ = cheerio.load(html);
    
    const events: LumaEvent[] = [];
    
    // Parse upcoming events section
    $('a[href^="/"]').each((i, el) => {
      const href = $(el).attr('href');
      if (!href) return;
      
      const slug = href.replace('/', '');
      const title = $(el).text().trim();
      
      if (title && slug && !slug.includes('/')) {
        events.push({
          slug,
          title,
          description: '',
          start_time: '',
          end_time: '',
          timezone: 'America/Los_Angeles',
          location: { type: 'physical' },
          status: 'published',
          host_id: '',
          host_name: '',
          url: `${LUMA_BASE_URL}/${slug}`,
        });
      }
    });
    
    if (events.length === 0) {
      console.warn('[luma] No events found with primary selectors on home page. Trying Next.js data...');
      const nextData = extractJsonScript(html, '__NEXT_DATA__');
      const eventList = nextData ? findEventList(nextData) : null;
      if (eventList) {
        for (const item of eventList) {
          const slugValue = getString(item.slug);
          const titleValue = getString(item.title) || getString(item.name) || getString(item.event_name);
          if (!slugValue || !titleValue) continue;
          events.push({
            slug: slugValue,
            title: titleValue,
            description: '',
            start_time: getString(item.start_time) || getString(item.start_at) || '',
            end_time: getString(item.end_time) || getString(item.end_at) || '',
            timezone: getString(item.timezone) || 'America/Los_Angeles',
            location: { type: 'physical' },
            status: 'published',
            host_id: '',
            host_name: getString(item.host_name) || '',
            url: `${LUMA_BASE_URL}/${slugValue}`,
          });
        }
      }
    }

    return events;
  } catch (error) {
    console.error('Error scraping my events:', error);
    return [];
  }
}

/**
 * Scrape hosted events (requires auth)
 */
export async function scrapeHostedEvents(cookies: string): Promise<LumaEvent[]> {
  try {
    const html = await fetchHtml(`${LUMA_BASE_URL}/home/manage`, cookies);
    const $ = cheerio.load(html);
    
    const events: LumaEvent[] = [];
    
    // Similar parsing logic
    $('a[href^="/"]').each((i, el) => {
      const href = $(el).attr('href');
      if (!href) return;
      
      const slug = href.replace('/', '');
      const title = $(el).find('h3, h4').first().text().trim();
      
      if (title && slug && !slug.includes('/')) {
        events.push({
          slug,
          title,
          description: '',
          start_time: '',
          end_time: '',
          timezone: 'America/Los_Angeles',
          location: { type: 'physical' },
          status: 'published',
          host_id: '',
          host_name: '',
          url: `${LUMA_BASE_URL}/${slug}`,
        });
      }
    });
    
    if (events.length === 0) {
      console.warn('[luma] No hosted events found with primary selectors. Trying Next.js data...');
      const nextData = extractJsonScript(html, '__NEXT_DATA__');
      const eventList = nextData ? findEventList(nextData) : null;
      if (eventList) {
        for (const item of eventList) {
          const slugValue = getString(item.slug);
          const titleValue = getString(item.title) || getString(item.name) || getString(item.event_name);
          if (!slugValue || !titleValue) continue;
          events.push({
            slug: slugValue,
            title: titleValue,
            description: '',
            start_time: getString(item.start_time) || getString(item.start_at) || '',
            end_time: getString(item.end_time) || getString(item.end_at) || '',
            timezone: getString(item.timezone) || 'America/Los_Angeles',
            location: { type: 'physical' },
            status: 'published',
            host_id: '',
            host_name: getString(item.host_name) || '',
            url: `${LUMA_BASE_URL}/${slugValue}`,
          });
        }
      }
    }

    return events;
  } catch (error) {
    console.error('Error scraping hosted events:', error);
    return [];
  }
}

/**
 * Scrape guest list (requires auth)
 */
export async function scrapeGuestList(slug: string, cookies: string): Promise<Attendee[]> {
  try {
    const html = await fetchHtml(`${LUMA_BASE_URL}/${slug}/guests`, cookies);
    const $ = cheerio.load(html);
    
    const guests: Attendee[] = [];
    
    // Parse guest entries
    $('[data-testid="guest-row"], [class*="guest"], [data-testid="attendee-row"]').each((i, el) => {
      const name = $(el).find('[class*="name"], [data-testid="guest-name"]').first().text().trim();
      const avatar = $(el).find('img').attr('src');
      
      if (name) {
        guests.push({
          name,
          avatar,
          status: 'going',
        });
      }
    });

    if (guests.length === 0) {
      console.warn(`[luma] Guest list selectors failed for ${slug}.`);
    }

    return guests;
  } catch (error) {
    console.error(`Error scraping guest list for ${slug}:`, error);
    return [];
  }
}

/**
 * Load cookies from pass
 */
export async function loadCookies(): Promise<string | null> {
  try {
    const { exec } = await import('child_process');
    const { promisify } = await import('util');
    const execAsync = promisify(exec);
    
    const { stdout } = await execAsync('pass show luma/cookies 2>/dev/null', {
      encoding: 'utf8',
    });
    
    const cookiesJson = stdout.trim();
    if (!cookiesJson) {
      return null;
    }
    
    // Parse JSON and convert to cookie string
    const cookies = JSON.parse(cookiesJson);
    return Object.entries(cookies)
      .map(([k, v]) => `${k}=${v}`)
      .join('; ');
  } catch (error) {
    return null;
  }
}

/**
 * Check if authenticated
 */
export async function isAuthenticated(): Promise<boolean> {
  const cookies = await loadCookies();
  return cookies !== null;
}
```

### src/skill-types.ts

```typescript
// Generated from skill.json - DO NOT EDIT
// This file provides type definitions for skill.json

export interface ToolParameter {
  type: string;
  description?: string;
  enum?: string[];
}

export interface ToolParameters {
  type: "object";
  properties: Record<string, ToolParameter>;
  required?: string[];
}

export interface ToolDefinition {
  name: string;
  description: string;
  parameters: ToolParameters;
}

export interface SkillJson {
  tools: Record<string, ToolDefinition>;
}

export const tools: Record<string, ToolDefinition> = {
  luma_host_events: {
    name: "luma_host_events",
    description: "List all events the user is hosting",
    parameters: {
      type: "object",
      properties: {
        status: {
          type: "string",
          description: "Filter by event status"
        }
      }
    }
  },
  luma_host_event: {
    name: "luma_host_event",
    description: "Get detailed information about a hosted event",
    parameters: {
      type: "object",
      properties: {
        event_id: {
          type: "string",
          description: "Luma event ID"
        }
      },
      required: ["event_id"]
    }
  },
  luma_host_guests: {
    name: "luma_host_guests",
    description: "View guest list for a hosted event",
    parameters: {
      type: "object",
      properties: {
        event_id: {
          type: "string",
          description: "Luma event ID"
        }
      },
      required: ["event_id"]
    }
  },
  luma_events_near: {
    name: "luma_events_near",
    description: "Discover events near a location",
    parameters: {
      type: "object",
      properties: {
        location: {
          type: "string",
          description: "Location (city, address, etc.)"
        },
        radius_miles: {
          type: "number",
          description: "Search radius in miles (default: 25)"
        },
        start_date: {
          type: "string",
          description: "Start date filter (ISO format)"
        },
        end_date: {
          type: "string",
          description: "End date filter (ISO format)"
        }
      },
      required: ["location"]
    }
  },
  luma_events_on: {
    name: "luma_events_on",
    description: "Find events on a specific date",
    parameters: {
      type: "object",
      properties: {
        date: {
          type: "string",
          description: "Date (today, tomorrow, or YYYY-MM-DD)"
        }
      },
      required: ["date"]
    }
  },
  luma_my_events: {
    name: "luma_my_events",
    description: "List events the user has RSVP'd to",
    parameters: {
      type: "object",
      properties: {}
    }
  },
  luma_event_details: {
    name: "luma_event_details",
    description: "Get detailed information about an event",
    parameters: {
      type: "object",
      properties: {
        event_id: {
          type: "string",
          description: "Luma event ID"
        }
      },
      required: ["event_id"]
    }
  },
  luma_rsvp: {
    name: "luma_rsvp",
    description: "RSVP to an event",
    parameters: {
      type: "object",
      properties: {
        event_id: {
          type: "string",
          description: "Luma event ID"
        },
        response: {
          type: "string",
          enum: ["yes", "no", "maybe", "waitlist"],
          description: "RSVP response (yes, no, maybe, waitlist)"
        }
      },
      required: ["event_id", "response"]
    }
  },
  luma_add_calendar: {
    name: "luma_add_calendar",
    description: "Add event to Google Calendar",
    parameters: {
      type: "object",
      properties: {
        event_id: {
          type: "string",
          description: "Luma event ID"
        },
        account: {
          type: "string",
          description: "Google account email for gog CLI"
        },
        calendar_id: {
          type: "string",
          description: "Google Calendar ID (default: primary)"
        }
      },
      required: ["event_id"]
    }
  },
  luma_search: {
    name: "luma_search",
    description: "Search events by topic, theme, or keyword",
    parameters: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Search query (topic, theme, keyword)"
        },
        location: {
          type: "string",
          description: "Optional location to narrow results"
        }
      },
      required: ["query"]
    }
  },
  luma_configure: {
    name: "luma_configure",
    description: "Configure Luma API key",
    parameters: {
      type: "object",
      properties: {}
    }
  },
  luma_status: {
    name: "luma_status",
    description: "Check Luma connection status",
    parameters: {
      type: "object",
      properties: {}
    }
  },
  luma_help: {
    name: "luma_help",
    description: "Show help for Luma skill",
    parameters: {
      type: "object",
      properties: {}
    }
  }
};
```

### src/utils.ts

```typescript
/**
 * Utility functions for Luma skill
 */

import { Location } from './index';

export interface BackoffOptions {
  maxRetries?: number;
  baseDelayMs?: number;
  maxDelayMs?: number;
  minIntervalMs?: number;
  retryOnStatuses?: number[];
}

const DEFAULT_RETRY_STATUSES = [429, 500, 502, 503, 504];
const DEFAULT_MIN_INTERVAL_MS = 1000;
let lastRequestAt = 0;

function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function applyRateLimit(minIntervalMs: number): Promise<void> {
  const now = Date.now();
  const waitMs = minIntervalMs - (now - lastRequestAt);
  if (waitMs > 0) {
    await sleep(waitMs);
  }
  lastRequestAt = Date.now();
}

function parseRetryAfter(headerValue: string | null): number | null {
  if (!headerValue) return null;

  const seconds = Number(headerValue);
  if (!Number.isNaN(seconds) && seconds >= 0) {
    return seconds * 1000;
  }

  const dateMs = Date.parse(headerValue);
  if (!Number.isNaN(dateMs)) {
    const delayMs = dateMs - Date.now();
    return delayMs > 0 ? delayMs : 0;
  }

  return null;
}

function computeBackoffDelay(attempt: number, baseDelayMs: number, maxDelayMs: number): number {
  const jitter = 0.2 + Math.random() * 0.3;
  const delay = Math.min(maxDelayMs, baseDelayMs * Math.pow(2, attempt));
  return Math.floor(delay * (1 + jitter));
}

export async function fetchWithBackoff(
  url: string,
  options: RequestInit = {},
  backoffOptions: BackoffOptions = {}
): Promise<Response> {
  const {
    maxRetries = 4,
    baseDelayMs = 500,
    maxDelayMs = 8000,
    minIntervalMs = DEFAULT_MIN_INTERVAL_MS,
    retryOnStatuses = DEFAULT_RETRY_STATUSES,
  } = backoffOptions;

  let lastError: unknown = null;

  for (let attempt = 0; attempt <= maxRetries; attempt += 1) {
    if (minIntervalMs > 0) {
      await applyRateLimit(minIntervalMs);
    }

    try {
      const response = await fetch(url, options);

      if (response.ok || !retryOnStatuses.includes(response.status) || attempt === maxRetries) {
        return response;
      }

      const retryAfterMs = parseRetryAfter(response.headers.get('retry-after'));
      const delayMs = retryAfterMs ?? computeBackoffDelay(attempt, baseDelayMs, maxDelayMs);
      console.warn(`[luma] Request failed (${response.status}). Retrying in ${delayMs}ms...`);
      await sleep(delayMs);
    } catch (error) {
      lastError = error;
      if (attempt === maxRetries) {
        break;
      }
      const delayMs = computeBackoffDelay(attempt, baseDelayMs, maxDelayMs);
      console.warn(`[luma] Request error. Retrying in ${delayMs}ms...`);
      await sleep(delayMs);
    }
  }

  throw lastError instanceof Error
    ? lastError
    : new Error('Request failed after retries');
}

export function extractJsonScript(html: string, scriptId: string): unknown | null {
  const regex = new RegExp(`<script[^>]*id="${scriptId}"[^>]*>([\\s\\S]*?)</script>`, 'i');
  const match = html.match(regex);
  if (!match || !match[1]) {
    return null;
  }

  try {
    return JSON.parse(match[1]);
  } catch {
    return null;
  }
}

export function findFirstObjectWithKeys(
  value: unknown,
  keys: string[],
  predicate?: (candidate: Record<string, unknown>) => boolean
): Record<string, unknown> | null {
  if (!value || typeof value !== 'object') {
    return null;
  }

  if (!Array.isArray(value)) {
    const candidate = value as Record<string, unknown>;
    const hasAllKeys = keys.every(key => key in candidate);
    if (hasAllKeys && (!predicate || predicate(candidate))) {
      return candidate;
    }
  }

  const entries = Array.isArray(value)
    ? value
    : Object.values(value as Record<string, unknown>);

  for (const entry of entries) {
    const found = findFirstObjectWithKeys(entry, keys, predicate);
    if (found) {
      return found;
    }
  }

  return null;
}

/**
 * Geocode a location string to coordinates
 * Uses Nominatim (OpenStreetMap) - free, no API key required
 */
export async function geocodeLocation(location: string): Promise<Location | null> {
  try {
    const encoded = encodeURIComponent(location);
    const url = `https://nominatim.openstreetmap.org/search?format=json&q=${encoded}&limit=1`;
    
    const response = await fetch(url, {
      headers: {
        'User-Agent': 'Luma-Skill/1.0',
      },
    });

    if (!response.ok) {
      throw new Error('Geocoding failed');
    }

    const data = await response.json() as Array<{ lat: string; lon: string }>;
    
    if (data.length === 0) {
      return null;
    }

    return {
      lat: parseFloat(data[0].lat),
      lng: parseFloat(data[0].lon),
    };
  } catch (error) {
    console.error('Geocoding error:', error);
    return null;
  }
}

/**
 * Calculate distance between two coordinates (Haversine formula)
 */
export function calculateDistance(
  loc1: Location,
  loc2: Location,
  unit: 'miles' | 'km' = 'miles'
): number {
  const R = unit === 'miles' ? 3959 : 6371; // Earth's radius in miles or km
  
  const dLat = toRad(loc2.lat - loc1.lat);
  const dLon = toRad(loc2.lng - loc1.lng);
  
  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos(toRad(loc1.lat)) * Math.cos(toRad(loc2.lat)) *
    Math.sin(dLon / 2) * Math.sin(dLon / 2);
  
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  
  return R * c;
}

function toRad(deg: number): number {
  return deg * (Math.PI / 180);
}

/**
 * Format date for display
 */
export function formatDate(dateString: string): string {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', {
    weekday: 'short',
    month: 'short',
    day: 'numeric',
    hour: 'numeric',
    minute: '2-digit',
  });
}

/**
 * Parse relative date to ISO string
 */
export function parseRelativeDate(dateStr: string): string {
  const now = new Date();
  
  switch (dateStr.toLowerCase()) {
    case 'today':
      return now.toISOString();
    case 'tomorrow':
      now.setDate(now.getDate() + 1);
      return now.toISOString();
    default:
      // Try to parse as YYYY-MM-DD
      if (/^\d{4}-\d{2}-\d{2}$/.test(dateStr)) {
        return new Date(dateStr).toISOString();
      }
      return now.toISOString();
  }
}

/**
 * Format event for display
 */
export function formatEventForDisplay(event: {
  id: string;
  title: string;
  start_time: string;
  location: {
    type: string;
    address?: string;
  };
}): string {
  const date = formatDate(event.start_time);
  const location = event.location.type === 'virtual' 
    ? '🌐 Virtual' 
    : `📍 ${event.location.address || 'See map'}`;
  
  return `**${event.title}**\n${date}\n${location}`;
}

/**
 * Parse Luma event ID from URL or string
 */
export function parseEventId(input: string): string {
  // Handle URLs like https://lu.ma/abc123
  const urlMatch = input.match(/lu\.ma\/([a-zA-Z0-9_-]+)/);
  if (urlMatch) {
    return urlMatch[1];
  }
  
  // Handle already-clean IDs
  return input.trim();
}

/**
 * Check if Luma API key is configured
 */
export async function isConfigured(): Promise<boolean> {
  try {
    const { exec } = await import('child_process');
    const { promisify } = await import('util');
    const execAsync = promisify(exec);

    await execAsync('pass show luma/api_key 2>/dev/null', { encoding: 'utf8' });
    return true;
  } catch {
    return false;
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

