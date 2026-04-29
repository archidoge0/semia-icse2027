---
name: briefing
description: "Daily briefing: gathers calendar (gcalcli-calendar), active todos (todo-management), and weather (openmeteo-sh-weather-simple) into a concise summary."
metadata: {"openclaw":{"emoji":"📋"}}
user-invocable: true
---

# Briefing

Compose a daily briefing using companion skills. Each source is optional — skip it if the skill is not available.

## Sources

Three companion skills. Skip any that are not in the available skills list:

- **Calendar** — `gcalcli-calendar`
- **Todos** — `todo-management`
- **Weather** — `openmeteo-sh-weather-simple` (requires a default city/country in session context)

If **none** of the three are available — tell the user you have nothing to build a briefing from and stop. Do not fabricate a briefing.

## Briefing day

Decide whether the user's day is effectively over based on current time and today's remaining calendar events.

- Day still active -> briefing covers **today**.
- Day winding down -> briefing covers **tomorrow**.

Todos are not date-bound — always show active items.

## Gather

For each available source, **read its `SKILL.md` before calling any commands**.

### Calendar

1. Read `gcalcli-calendar` SKILL.md.
2. Fetch the **briefing day's** agenda.
3. If no events — note it.

### Todos

1. Read `todo-management` SKILL.md.
2. List **active/pending** items.
3. If none — note it.

### Weather

1. Get the **briefing day's** conditions and forecast. Use the user's default city/country from session context.
2. Commands (always use `--llm`):
   - Today: `openmeteo weather --current --forecast-days=1 --city="{city}" --llm`
   - Tomorrow: `openmeteo weather --current --forecast-days=2 --forecast-since=2 --city="{city}" --llm`

### On errors

If a command fails, skip that section and mention the failure briefly. Do not retry more than once. Never fabricate data.

## Compose

Build a single message. Include only sections whose skill was available. If a skill returned no data, still include the section with a one-line note.

### Structure

1. **Title line** — compact: date, day-of-week, time. E.g. `Брифинг 14.02 (пт, 8:12)`. If briefing day is tomorrow, say so.
2. **Weather** — 1–2 lines: temperature, sky, anything notable.
3. **Calendar** — briefing day's events, chronologically. Format: `HH:MM — Title`. All-day events first. If empty: one line noting no events.
4. **Upcoming** — next 2-3 days' notable events (if any), one line per day. Omit if nothing notable.
5. **Todos** — active items, briefly. Higher priority first if supported. If empty: one line noting no todos.

### Example output

Follow this format exactly in the user's language:
```
Briefing 14.02 (Sat, 8:12)

**🌤 Weather (London, UK)**
+2°C, cloudy, wind 11 km/h. Daytime to -3°C, light rain.

**📅 Calendar**
09:00 — Standup
14:00 — Sprint review
18:30 — Driving school

**🔜 Upcoming**
• 15.02: Free day.
• 16.02: Daily standup 12:00, Driving school 18:30.

**✅ Todos**
• [work] Debug feature X.
• [personal] Book a doctor's appointment.
```
Note: bold header → content immediately on next line (zero blank lines); one blank line between sections; no trailing question or CTA.

### Formatting rules (strict)

These rules are critical for readability on mobile. Follow them exactly.

- **Between sections**: exactly one empty line.
- **Between a section header and its content**: zero empty lines. Content starts on the very next line.
- Right:
```
**Calendar**
09:00 — Standup
14:00 — Review
```
- Wrong:
```
**Calendar**

09:00 — Standup
14:00 — Review
```
- When briefing day is tomorrow, calendar and weather headers should reflect that.
- Do not shorten the user's city name.
- Match the language of the user's request.
- Simple formatting — optimize for mobile chat. Bold section headers, short lines.
- Concise, skimmable, no filler.

### Strict prohibitions

- No preamble — dive straight in.
- No call to action or question at the end. The briefing ends after the last section. No "What's next?", "What's first?", or similar.
- Never invent events, todos, or weather data. Only report what tools returned.

## [Additional Markdown]

### README.md

# briefing

A daily briefing skill for OpenClaw. Gathers calendar events, active todos, and weather into a single concise message — optimized for mobile chat.

## What it does

When invoked (typically via `/briefing`), the agent:

1. Checks which companion skills are available.
2. Determines whether the briefing covers **today** or **tomorrow** (based on current time and remaining events).
3. Fetches data from each available source (calendar, todos, weather).
4. Composes a single, skimmable message with emoji-prefixed sections.

If a companion skill is missing, that section is simply omitted. If none are available, the agent tells the user and stops — it never fabricates data.

## Companion skills

This skill orchestrates three companion skills. All are optional — the briefing adapts to whatever is available.

- [**`gcalcli-calendar`**](https://clawhub.ai/lstpsche/gcalcli-calendar) — Calendar events via [gcalcli](https://github.com/insanum/gcalcli). Provides today's agenda and upcoming events.
- [**`todo-management`**](https://clawhub.ai/lstpsche/todo-management) — Active/pending todo items. Provides task list for the briefing.
- [**`openmeteo-sh-weather-simple`**](https://clawhub.ai/lstpsche/openmeteo-sh-weather-simple) — Current weather and forecast via [openmeteo-sh](https://github.com/lstpsche/openmeteo-sh) CLI. Requires a default city in the user's session context.

### Using different companion skills

The companion skill names are hardcoded in `SKILL.md`. If you use different skills for calendar, todos, or weather, edit the `## Sources` section and the corresponding `## Gather` subsections to match your skill names and CLI commands.

For example, to use a different weather skill:
1. Replace `openmeteo-sh-weather-simple` in the Sources list.
2. Update the weather commands in the `### Weather` gather section.

## Model requirements

**This skill requires a capable model.** It involves multi-step tool orchestration: the agent must detect available skills, read their docs, make 3+ tool calls, and compose structured output.

Tested and working:
- Grok 4.1 Fast — works well
- Gemini 2.5 Flash — works (may need retries on weather CLI syntax)

Not recommended:
- Small/nano models (GPT-5 Nano, OLMo 32B, etc.) — struggle with multi-tool orchestration
- Search-optimized models (Perplexity Sonar) — not designed for agent workflows

If the briefing produces poor results, try a more capable model before adjusting the skill.

## Commands executed

The skill instructs the agent to run:

- **`openmeteo weather`** — fetches current conditions and forecast from the [Open-Meteo API](https://open-meteo.com/) via the `openmeteo-sh` CLI. Uses `--llm` for compact, token-efficient output. The city name is quoted in the command to prevent shell interpretation.
- Calendar and todo commands are delegated to their respective companion skills (the agent reads their `SKILL.md` for instructions).

## Network access

Indirect, via companion skills:
- `openmeteo-sh` connects to `api.open-meteo.com` (free, no API key required).
- `gcalcli` connects to Google Calendar API (requires user's own OAuth credentials, configured outside this skill).
- `todo-management` is local (SQLite database, no network).

This skill itself makes no network requests and reads no files directly.

## Invocation

This skill is triggered by the user via `/briefing` command. It is also available for the agent to invoke when contextually appropriate (e.g. as part of a scheduled cron job).

## Recommended: scheduled daily briefing

This skill works best as a **scheduled cron job** that fires every morning at your wake time. Instead of manually typing `/briefing` each day, let OpenClaw send it for you.

### Setup via CLI

```
openclaw cron add \
  --name "Morning briefing" \
  --cron "0 7 * * *" \
  --tz "Europe/London" \
  --session isolated \
  --message 'Use the "briefing" skill for this request.' \
  --deliver \
  --channel telegram
```

Adjust to your needs:
- `--cron "0 7 * * *"` — 07:00 daily. Change the hour/minute to match your wake time. Uses standard [cron syntax](https://crontab.guru/).
- `--tz` — your IANA timezone (e.g. `America/New_York`, `Asia/Tokyo`).
- `--session isolated` — runs in a fresh session, so it doesn't interfere with ongoing conversations.
- `--channel` — the channel where the briefing should be delivered (e.g. `telegram`, `discord`, `slack`).
- `--deliver` — ensures the output is sent to your channel.

### Verify

```
openclaw cron list
```

### Notes

- This uses OpenClaw's built-in cron scheduler — no external tools or system crontabs needed.
- The cron job sends `/briefing` as a user message, which triggers the skill normally.
- The job runs with the same agent permissions as a regular session. No elevated access is granted.
- If the gateway restarts, cron jobs are reloaded automatically from `~/.openclaw/cron/jobs.json`.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lstpsche",
  "slug": "briefing",
  "displayName": "Briefing (Calendar Agenda, Weather, Pending To-Dos)",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1771080012958,
    "commit": "https://github.com/openclaw/skills/commit/bdd90af287e3d1b57fc120dce0a4310cfcf4c8d6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770767518149,
      "commit": "https://github.com/openclaw/skills/commit/288d966efdffef872c265f3abbbafebc2dcd8b51"
    }
  ]
}
```

