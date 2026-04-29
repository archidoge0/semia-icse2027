---
name: calendar-hold-sync
description: Sync one or more source Google calendars into private Busy hold events in one or more target calendars using gog. Use when users need idempotent double-booking prevention, backfill of legacy holds, drift reconcile, or safe scheduled sync.
---

# Calendar Hold Sync

Implement hold mirroring from source Google calendars into target calendars to prevent double-booking.

## Dependency

- Require `gog` CLI in `PATH`.
- Require user OAuth already configured for each account used in `mappings`.
- Do not hardcode account emails, calendar IDs, or event IDs in code.

If `gog` is not configured, use this setup flow:

1. Run `gog auth credentials /path/to/client_secret.json`.
2. Run `gog auth add you@gmail.com --services calendar`.
3. Verify with `gog auth list`.

Only add additional Google services if you explicitly need them for another workflow.

Official `gog` references:

- Homepage: https://gogcli.sh/
- Source: https://github.com/steipete/gogcli

## Config Contract

Use a user-provided JSON config file with this shape:

- `mappings[]`
- `mappings[].name`
- `mappings[].targetAccount`
- `mappings[].targetCalendarId` (default `primary`)
- `mappings[].sources[]` with `{ account, calendarId }`
- `mappings[].lookaheadDays` (default `30`)
- `mappings[].allDayMode`: `ignore|mirror`
- `mappings[].overlapPolicy`: `skip|allow`
- `hold.summary` (default `Busy`)
- `hold.visibility` (`private`)
- `hold.transparency` (`busy`)
- `hold.notifications` (`none`)
- `hold.reminders` (`none`)
- `metadata.format` (`SYNCV1`)
- `metadata.encoding` (`base64url(json)`)
- `metadata.fields`: `srcAccount,srcCalendar,eventId,start,end,title`
- `scheduling.reconcileCron`
- `scheduling.daytimeCron` (optional)
- `scheduling.driftWindowDays` (optional)
- `scheduling.watchIntervalSeconds` (optional, default `20`)
- `safety.dryRun`
- `safety.maxChangesPerRun`
- `safety.excludeIfSummaryMatches[]`
- `safety.excludeIfDescriptionPrefix[]`
- `gog.listEventsCmd|createEventCmd|updateEventCmd|deleteEventCmd` (optional template overrides)
- `gog.allowCustomCommands` (must be `true` to enable any `gog.*Cmd` override)

## Custom Command Template Safety

When custom commands are enabled:

- Only `gog` command templates are accepted.
- Templates are rendered by replacing placeholders like `{account}` and `{calendarId}`.
- Rendered commands are executed as argv tokens (no shell interpolation).
- Keep `gog.allowCustomCommands=false` unless you fully trust and audit the config file.

## Metadata Encoding

Store source linkage in hold `description` as:

- `SYNCV1:<base64url(JSON)>`

JSON fields:

- `srcAccount`
- `srcCalendar`
- `eventId`
- `start`
- `end`
- `title`

## Behavior

For each mapping:

1. Read source events in the active window.
2. Build desired hold events (`private`, `busy`, no reminders).
3. Detect existing managed holds by `SYNCV1:` prefix.
4. Reconcile idempotently:
- Create missing holds.
- Update drifted holds.
- Delete stale holds.
5. If overlap policy is `skip`, do not create a hold when a non-managed target event overlaps.
6. Enforce `maxChangesPerRun`.
7. Respect `dryRun`.

## Backfill

Backfill mode upgrades legacy hold events (matching expected hold signature but lacking `SYNCV1`) by attaching encoded metadata when a unique source match exists.

## Command Surface

- `hold-sync validate-config`
- `hold-sync reconcile --mapping <name>|--all [--dry-run]`
- `hold-sync backfill --mapping <name>|--all [--dry-run]`
- `hold-sync status --mapping <name>|--all`
- `hold-sync install-cron --mapping <name>|--all`
- `hold-sync watch --mapping <name>|--all [--dry-run] [--interval-seconds <n>]`

## Watch Cadence

Require watch cadence to be configurable from user config:

- `scheduling.watchIntervalSeconds` controls watch poll frequency.
- `mappings[].lookaheadDays` controls rolling watch/reconcile window.

Recommend baseline values:

- `watchIntervalSeconds: 900` (15 minutes)
- `lookaheadDays: 1` (24 hours)

## Working Model

- Use polling-based watch mode (`hold-sync watch`) for fast updates.
- Expect update latency approximately equal to `watchIntervalSeconds`.
- Treat this as self-hosted/operator-run automation.

## Known Limits

- Do not assume webhook/push subscriptions are present; current fast sync path is polling.
- Keep periodic scheduled reconcile as fallback even when watch mode is enabled.

## Required Tests

- metadata encode/decode round-trip
- overlap detection correctness
- idempotent reconcile upsert/delete behavior

Attribution: `gog` setup flow adapted from:
- https://clawhub.ai/steipete/gog
- https://github.com/steipete/gogcli
- https://gogcli.sh/

## Provider Notes (openclaw)

Use this variant when publishing to ClawHub/OpenClaw.

- Keep instructions implementation-focused and command-oriented.
- Keep dependency explicit: `gog` must be preconfigured by user.
- Prefer deterministic script execution over speculative edits.
- Avoid provider-specific APIs; treat the CLI as the boundary.

## [Additional Markdown]

### README.md

# calendar-hold-sync

Generic calendar hold sync skill for preventing double-booking by mirroring source Google Calendar events into private Busy holds in target calendars.

## Supports

- OpenClaw
- Claude Code
- Gemini
- Codex

## What It Does

- Config-driven source -> target calendar mappings
- SYNC metadata in hold descriptions: `SYNCV1:<base64url(json)>`
- Idempotent reconcile (create/update/delete)
- Backfill legacy holds into `SYNCV1`
- Safety controls: `dryRun`, `maxChangesPerRun`, excludes, overlap policy

## Prerequisite

- `gog` CLI installed and OAuth already configured by the user

## gog Setup (Adapted)

If `gog` is not already set up, use this baseline flow:

1. Install `gog` (example: Homebrew formula `steipete/tap/gogcli`).
2. Add OAuth client credentials:
   - `gog auth credentials /path/to/client_secret.json`
3. Add your Google account with required services:
   - `gog auth add you@gmail.com --services calendar`
4. Verify account setup:
   - `gog auth list`

Add non-calendar services only if you explicitly need them.

Optional quality-of-life:

- Set `GOG_ACCOUNT=you@gmail.com` to avoid repeating `--account`.
- Prefer `--json` output in scripts.

Official `gog` references:

- Homepage: https://gogcli.sh/
- Source: https://github.com/steipete/gogcli

## Config

Start from:

- `skills/calendar-hold-sync/config/sample.config.json`

No account emails or calendar IDs are hardcoded in code.

Security default:

- custom command templates (`gog.*Cmd`) are disabled unless `gog.allowCustomCommands=true`.

Custom command behavior when enabled:

- only `gog` commands are accepted
- placeholders are expanded into argument values
- commands are executed as argv tokens (no shell interpolation)

### Watch Cadence (Configurable)

Fast sync cadence is configurable in skill config:

- `scheduling.watchIntervalSeconds`: watch poll interval
- `mappings[].lookaheadDays`: rolling source window to watch/reconcile

Recommended baseline:

- `watchIntervalSeconds: 900` (15 minutes)
- `lookaheadDays: 1` (24 hours)

`hold-sync watch` also supports runtime override with `--interval-seconds <n>`.

## Working Model

- `hold-sync watch` is polling-based sync.
- It checks configured source calendars on each interval and reconciles holds on detected change.
- Expected update delay is approximately `watchIntervalSeconds`.
- This skill is self-hosted/operator-run and debugged through command output/logs.

## Manual Smoke Test

Use a dedicated test mapping and test calendars before normal use.

1. Validate config:
   - `hold-sync --config <path> validate-config`
2. Dry-run baseline reconcile:
   - `hold-sync --config <path> reconcile --mapping <name> --dry-run`
3. Apply baseline reconcile:
   - `hold-sync --config <path> reconcile --mapping <name>`
4. Create a source event in lookahead window and verify one new Busy hold appears in target.
5. Update the source event time/title and verify target hold updates.
6. Delete the source event and verify target hold is removed.
7. Run watch loop:
   - `hold-sync --config <path> watch --mapping <name> --interval-seconds 900`
8. Create one additional source change and verify reconcile runs within the next interval.

## Known Limits

- No Google push/webhook subscription is built into this skill currently; watch mode is polling.
- Sync accuracy and latency depend on `gog` + Google Calendar API behavior and chosen polling interval.
- Recommended safety net is periodic reconcile via `install-cron` even when using watch mode.

## Build Provider Variants

```bash
moon run skill-build:build-skill
```

Generated outputs:

- `skills/calendar-hold-sync/dist/codex/SKILL.md`
- `skills/calendar-hold-sync/dist/claude/SKILL.md`
- `skills/calendar-hold-sync/dist/gemini/SKILL.md`
- `skills/calendar-hold-sync/dist/openclaw/SKILL.md`

## Install

1. Pick the target provider variant from `dist/<provider>/SKILL.md`.
2. Copy that `SKILL.md` into your provider's skill install location.
3. Use the sample config as a template and set your real mappings/accounts/calendars.

## CLI Surface

- `hold-sync validate-config`
- `hold-sync reconcile --mapping <name>|--all [--dry-run]`
- `hold-sync backfill --mapping <name>|--all [--dry-run]`
- `hold-sync status --mapping <name>|--all`
- `hold-sync install-cron --mapping <name>|--all`
- `hold-sync watch --mapping <name>|--all [--dry-run] [--interval-seconds <n>]`

## Credits

Setup flow above is adapted from the `gog` skill by steipete:

- https://clawhub.ai/steipete/gog
- https://github.com/steipete/gogcli
- https://gogcli.sh/

### SKILL.base.md

# Calendar Hold Sync

Implement hold mirroring from source Google calendars into target calendars to prevent double-booking.

## Dependency

- Require `gog` CLI in `PATH`.
- Require user OAuth already configured for each account used in `mappings`.
- Do not hardcode account emails, calendar IDs, or event IDs in code.

If `gog` is not configured, use this setup flow:

1. Run `gog auth credentials /path/to/client_secret.json`.
2. Run `gog auth add you@gmail.com --services calendar`.
3. Verify with `gog auth list`.

Only add additional Google services if you explicitly need them for another workflow.

Official `gog` references:

- Homepage: https://gogcli.sh/
- Source: https://github.com/steipete/gogcli

## Config Contract

Use a user-provided JSON config file with this shape:

- `mappings[]`
- `mappings[].name`
- `mappings[].targetAccount`
- `mappings[].targetCalendarId` (default `primary`)
- `mappings[].sources[]` with `{ account, calendarId }`
- `mappings[].lookaheadDays` (default `30`)
- `mappings[].allDayMode`: `ignore|mirror`
- `mappings[].overlapPolicy`: `skip|allow`
- `hold.summary` (default `Busy`)
- `hold.visibility` (`private`)
- `hold.transparency` (`busy`)
- `hold.notifications` (`none`)
- `hold.reminders` (`none`)
- `metadata.format` (`SYNCV1`)
- `metadata.encoding` (`base64url(json)`)
- `metadata.fields`: `srcAccount,srcCalendar,eventId,start,end,title`
- `scheduling.reconcileCron`
- `scheduling.daytimeCron` (optional)
- `scheduling.driftWindowDays` (optional)
- `scheduling.watchIntervalSeconds` (optional, default `20`)
- `safety.dryRun`
- `safety.maxChangesPerRun`
- `safety.excludeIfSummaryMatches[]`
- `safety.excludeIfDescriptionPrefix[]`
- `gog.listEventsCmd|createEventCmd|updateEventCmd|deleteEventCmd` (optional template overrides)
- `gog.allowCustomCommands` (must be `true` to enable any `gog.*Cmd` override)

## Custom Command Template Safety

When custom commands are enabled:

- Only `gog` command templates are accepted.
- Templates are rendered by replacing placeholders like `{account}` and `{calendarId}`.
- Rendered commands are executed as argv tokens (no shell interpolation).
- Keep `gog.allowCustomCommands=false` unless you fully trust and audit the config file.

## Metadata Encoding

Store source linkage in hold `description` as:

- `SYNCV1:<base64url(JSON)>`

JSON fields:

- `srcAccount`
- `srcCalendar`
- `eventId`
- `start`
- `end`
- `title`

## Behavior

For each mapping:

1. Read source events in the active window.
2. Build desired hold events (`private`, `busy`, no reminders).
3. Detect existing managed holds by `SYNCV1:` prefix.
4. Reconcile idempotently:
- Create missing holds.
- Update drifted holds.
- Delete stale holds.
5. If overlap policy is `skip`, do not create a hold when a non-managed target event overlaps.
6. Enforce `maxChangesPerRun`.
7. Respect `dryRun`.

## Backfill

Backfill mode upgrades legacy hold events (matching expected hold signature but lacking `SYNCV1`) by attaching encoded metadata when a unique source match exists.

## Command Surface

- `hold-sync validate-config`
- `hold-sync reconcile --mapping <name>|--all [--dry-run]`
- `hold-sync backfill --mapping <name>|--all [--dry-run]`
- `hold-sync status --mapping <name>|--all`
- `hold-sync install-cron --mapping <name>|--all`
- `hold-sync watch --mapping <name>|--all [--dry-run] [--interval-seconds <n>]`

## Watch Cadence

Require watch cadence to be configurable from user config:

- `scheduling.watchIntervalSeconds` controls watch poll frequency.
- `mappings[].lookaheadDays` controls rolling watch/reconcile window.

Recommend baseline values:

- `watchIntervalSeconds: 900` (15 minutes)
- `lookaheadDays: 1` (24 hours)

## Working Model

- Use polling-based watch mode (`hold-sync watch`) for fast updates.
- Expect update latency approximately equal to `watchIntervalSeconds`.
- Treat this as self-hosted/operator-run automation.

## Known Limits

- Do not assume webhook/push subscriptions are present; current fast sync path is polling.
- Keep periodic scheduled reconcile as fallback even when watch mode is enabled.

## Required Tests

- metadata encode/decode round-trip
- overlap detection correctness
- idempotent reconcile upsert/delete behavior

Attribution: `gog` setup flow adapted from:
- https://clawhub.ai/steipete/gog
- https://github.com/steipete/gogcli
- https://gogcli.sh/

### providers/claude.md

Use this variant for Claude-style workflows.

- Keep a short plan before major edits.
- Favor explicit assumptions and safety checks.
- Use the same command surface and config schema.

### providers/codex.md

Use concise execution-first instructions.

- Run validation/tests after edits.
- Prefer direct file updates over long prose.
- Keep tool calls deterministic and idempotent.

### providers/gemini.md

Use this variant for Gemini-style workflows.

- Keep requirements and constraints explicit.
- Prefer structured output blocks for commands and results.
- Preserve identical reconcile/backfill semantics.

### providers/openclaw.md

Use this variant when publishing to ClawHub/OpenClaw.

- Keep instructions implementation-focused and command-oriented.
- Keep dependency explicit: `gog` must be preconfigured by user.
- Prefer deterministic script execution over speculative edits.
- Avoid provider-specific APIs; treat the CLI as the boundary.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tdewitt",
  "slug": "calendar-hold-sync",
  "displayName": "Calendar Hold Sync",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771296931561,
    "commit": "https://github.com/openclaw/skills/commit/1d282050c800e30ffe97c1e8d0b55e19d55c221c"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Calendar Hold Sync"
  short_description: "Mirror calendar events into private Busy holds"
  default_prompt: "Use $calendar-hold-sync to reconcile source Google calendars into target Busy holds using gog with safe dry-run controls."
```

### config/sample.config.json

```json
{
  "mappings": [
    {
      "name": "work-to-personal",
      "targetAccount": "target@example.com",
      "targetCalendarId": "primary",
      "sources": [
        {
          "account": "source@example.com",
          "calendarId": "primary"
        }
      ],
      "lookaheadDays": 1,
      "allDayMode": "ignore",
      "overlapPolicy": "skip"
    }
  ],
  "hold": {
    "summary": "Busy",
    "visibility": "private",
    "transparency": "busy",
    "notifications": "none",
    "reminders": "none"
  },
  "metadata": {
    "format": "SYNCV1",
    "encoding": "base64url(json)",
    "fields": ["srcAccount", "srcCalendar", "eventId", "start", "end", "title"]
  },
  "scheduling": {
    "reconcileCron": "15 2 * * *",
    "daytimeCron": "*/20 8-18 * * 1-5",
    "driftWindowDays": 30,
    "watchIntervalSeconds": 900
  },
  "safety": {
    "dryRun": true,
    "maxChangesPerRun": 100,
    "excludeIfSummaryMatches": ["^OOO", "^PTO"],
    "excludeIfDescriptionPrefix": ["MANUAL:"]
  }
}
```

