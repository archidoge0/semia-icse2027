---
name: student-timetable
description: Student timetable manager for self or parent-managed child profiles. Includes init flow + profile registry under schedules/profiles/.
---

# student-timetable

Design

- Supports two operating modes:
  - Self profile: a student manages their own schedule.
  - Child profiles: a parent/guardian manages one or more children.
- Uses a profile registry + per-profile data files so queries are consistent across kids and reusable in other automations.

Initialize

- Run interactive setup:
  - `node skills/student-timetable/cli.js init`
- This writes/updates:
  - `schedules/profiles/registry.json`
  - `schedules/profiles/<profile_id>/*`

Query

- `node skills/student-timetable/cli.js today --profile <id|name|alias>`
- `node skills/student-timetable/cli.js tomorrow --profile <id|name|alias>`
- `node skills/student-timetable/cli.js this_week --profile <id|name|alias>`
- `node skills/student-timetable/cli.js next_week --profile <id|name|alias>`

Tool entry

- `tool.js`

## [Additional Markdown]

### README.md

# student-timetable

A student timetable manager supporting:

- A student managing their own schedule (self profile)
- A parent/guardian managing one or more children (child profiles)

Data contract reference: `projects/StudentTimetable/docs/contracts/prd.md`.

## Data layout

All schedule data lives under:

- `schedules/profiles/registry.json`
- `schedules/profiles/<profile_id>/weekly.json`
- `schedules/profiles/<profile_id>/special_events.json`
- `schedules/profiles/<profile_id>/term_calendar.json`

## CLI

Interactive init:

- `node skills/student-timetable/cli.js init`

Query:

- `node skills/student-timetable/cli.js today --profile <id|name|alias>`
- `node skills/student-timetable/cli.js tomorrow --profile <id|name|alias>`
- `node skills/student-timetable/cli.js this_week --profile <id|name|alias>`
- `node skills/student-timetable/cli.js next_week --profile <id|name|alias>`

If you omit `--profile`, the CLI defaults to the self profile ONLY when a self profile exists in `schedules/profiles/registry.json`.

## Profile resolution rules

Matching order:

1. Exact match on `profile_id`
2. Exact match on display name
3. Exact match on an alias

Normalization:

- Case-insensitive
- Trim whitespace
- Collapse internal whitespace runs

Ambiguity handling:

- If multiple profiles match, the tool always asks for clarification.
- The tool never picks a profile based on ordering, recency, or heuristics.

Generic aliases (always require clarification):

- `me`, `myself`, `self`
- `kid`, `child`, `son`, `daughter`, `boy`, `girl`
- `older`, `younger`, `big`, `small`
- `primary`, `secondary`

Reserved words:

- `all`, `everyone`

## Migration

Non-destructive migration from the legacy `kid-schedule` layout:

- Dry run: `node skills/student-timetable/cli.js migrate kid-schedule --dry-run`
- Apply: `node skills/student-timetable/cli.js migrate kid-schedule`

Legacy "zian" single-JSON (heuristic):

- Dry run: `node skills/student-timetable/cli.js migrate legacy-zian --dry-run`
- Apply: `node skills/student-timetable/cli.js migrate legacy-zian`

Migration safety:

- Never deletes old data.
- Does not overwrite destination files if they already exist.
- Creates backups under `schedules/backups/` for any destination files it would overwrite (if present).

## Notes

- Time zone defaults to `Asia/Singapore` in templates.
- Biweekly support uses Monday as week start (per contract).

### schema_v2.md

# StudentTimetable Schema v2 (rules/exceptions/dated_items)

## Files

- schedules/profiles/registry.json
- schedules/profiles/<profile_id>/schedule.json (v2)

## schedule.json structure

{
  "version": 2,
  "profile_id": "zian",
  "timezone": "Asia/Singapore",
  "rules": {
    "weekly_rules": [
      {
        "id": "wr-math-mon-0900",
        "weekday": "mon",
        "start_time": "09:00",
        "end_time": "10:00",
        "title": "Math",
        "location": "",
        "notes": "",
        "tags": ["math"],
        "effective_from": "2026-01-01",
        "effective_to": "2026-03-31"
      }
    ],
    "dated_items": [
      {
        "id": "di-cca-band-20260201",
        "date": "2026-02-01",
        "start_time": "15:00",
        "end_time": "16:30",
        "title": "Band CCA",
        "location": "",
        "notes": "",
        "tags": ["cca"]
      }
    ],
    "weekly_exceptions": [
      {
        "id": "wx-20260223-cancel-math",
        "date": "2026-02-23",
        "kind": "cancel",
        "targets": {
          "rule_ids": ["wr-math-mon-0900"],
          "time_windows": []
        },
        "notes": "No class"
      }
    ]
  },
  "special_events": [
    {
      "id": "ev-chingay-briefing-2026-02-20",
      "date": "2026-02-20",
      "title": "Chingay Briefing",
      "start_time": "",
      "end_time": "",
      "location": "TBD",
      "notes": "time TBD",
      "tags": ["school"],
      "cancels_weekly": false
    }
  ],
  "updated_at": "2026-02-19T09:00:00+08:00"
}

## Semantics

- weekly_rules describe regular recurring items. effective_from/to are optional; when absent they are always active.
- weekly_exceptions apply on a specific date:
  - kind=cancel removes matching rule-derived items for that date.
  - Targeting:
    - Prefer rule_ids.
    - time_windows is a fallback (start/end + optional tags) when rule_id is unknown.
- dated_items are one-off timetable items that are part of the normal schedule but are inherently irregular.
- special_events are separate from timetable rules; they can have TBD time/location. They show up in outputs but do not modify rules unless explicit.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "extraterrest",
  "slug": "student-timetable",
  "displayName": "Student Timetable",
  "latest": {
    "version": "0.1.0-alpha.4",
    "publishedAt": 1771496784170,
    "commit": "https://github.com/openclaw/skills/commit/22e201c889f1d34e637cb233ee02418ca94e3a8d"
  },
  "history": [
    {
      "version": "0.1.0-alpha.3",
      "publishedAt": 1771467366775,
      "commit": "https://github.com/openclaw/skills/commit/18e5babf43524884a94011e01a78c6825497f0c7"
    },
    {
      "version": "0.1.0-alpha.2",
      "publishedAt": 1771342552498,
      "commit": "https://github.com/openclaw/skills/commit/31b3360736eeae7db4a4fb716bed620016bc29e4"
    }
  ]
}
```

### academic_calendar_import.js

```javascript
const { web_search, web_fetch } = require('./skill_runtime.js');

function normalizeToken(s) {
  return String(s || '').trim();
}

function hostFromUrl(u) {
  try {
    return new URL(u).hostname.toLowerCase();
  } catch {
    return '';
  }
}

function isOfficialSource(country, school, url) {
  const host = hostFromUrl(url);
  if (!host) return { ok: false, reason: 'invalid_url' };

  if (country === 'sg') {
    if (host === 'www.moe.gov.sg' || host.endsWith('.moe.gov.sg')) {
      return { ok: true, reason: 'sg_moe' };
    }
    if (school && host.includes(normalizeToken(school).toLowerCase().replace(/\s+/g, ''))) {
      return { ok: true, reason: 'sg_school_domain_heuristic' };
    }
    return { ok: false, reason: 'sg_not_official' };
  }

  if (country === 'cn') {
    if (host.endsWith('.gov.cn')) {
      return { ok: true, reason: 'cn_gov' };
    }
    if (host.endsWith('.edu.cn')) {
      return { ok: true, reason: 'cn_school_edu' };
    }
    if (school && host.includes(normalizeToken(school).toLowerCase().replace(/\s+/g, ''))) {
      return { ok: true, reason: 'cn_school_domain_heuristic' };
    }
    return { ok: false, reason: 'cn_not_official' };
  }

  return { ok: false, reason: 'country_unsupported' };
}

function extractDateRows(markdown) {
  const lines = String(markdown || '').split(/\r?\n/);
  const out = [];
  const re = /(20\d{2}[-/.]\d{1,2}[-/.]\d{1,2})\s*(?:to|~|-|至|到)?\s*(20\d{2}[-/.]\d{1,2}[-/.]\d{1,2})?/i;
  for (const line of lines) {
    const m = line.match(re);
    if (m) {
      out.push({ line: line.trim(), start: m[1], end: m[2] || m[1] });
    }
  }
  return out.slice(0, 24);
}

async function searchOfficialAcademicCalendar(baseInfo) {
  const country = String(baseInfo.country || '').trim().toLowerCase();
  const city = normalizeToken(baseInfo.city);
  const school = normalizeToken(baseInfo.school);

  const query = [school, city, country, 'academic calendar official'].filter(Boolean).join(' ');
  const searchResp = await web_search({ query, count: 5, search_lang: country === 'cn' ? 'zh' : 'en' });
  const results = Array.isArray(searchResp?.results) ? searchResp.results : [];

  const candidates = [];
  for (const r of results) {
    const url = r.url || r.link;
    const official = isOfficialSource(country, school, url);
    if (!official.ok) continue;

    const fetched = await web_fetch({ url, extractMode: 'markdown', maxChars: 12000 });
    const body = String(fetched?.content || '');
    const rows = extractDateRows(body);
    if (!rows.length) continue;

    candidates.push({
      source_url: url,
      source_reason: official.reason,
      title: r.title || '',
      dated_items_preview: rows.map((row, idx) => ({
        id: `ac-${Date.now()}-${idx + 1}`,
        date: String(row.start).replace(/\//g, '-').replace(/\./g, '-'),
        title: `Academic calendar item ${idx + 1}`,
        notes: row.line,
        source_url: url,
        disclaimer: 'Imported from official calendar source; verify details with school notices before relying.'
      }))
    });
  }

  return { ok: true, query, candidates };
}

module.exports = { searchOfficialAcademicCalendar, isOfficialSource };
```

### cli.js

```javascript
#!/usr/bin/env node

const { resolveWorkspaceRoot } = require('./workspace_root.js');
const { loadProfilesRegistry, resolveProfile, clarifyProfileMessage } = require('./profiles_registry.js');
const { dayScheduleForProfile, weekScheduleForProfile, todayDate } = require('./student_timetable_service.js');
const { addDays, formatISODate } = require('./date_utils.js');
const { interactiveInit } = require('./init.js');
const { migrateKidSchedule, migrateLegacyZian } = require('./migrate.js');

function usage() {
  process.stderr.write('student-timetable CLI\n');
  console.log('');
  console.log('Usage:');
  console.log('  node skills/student-timetable/cli.js <command> [--profile <id|name|alias>]');
  console.log('');
  console.log('Commands:');
  console.log('  init');
  console.log('  today');
  console.log('  tomorrow');
  console.log('  this_week');
  console.log('  next_week');
  console.log('  migrate kid-schedule [--dry-run]');
  console.log('  migrate legacy-zian [--dry-run]');
  console.log('  migrate v2 [--dry-run]');
  console.log('  migrate schema-v2 [--dry-run]');
  console.log('  wake add <keyword>');
  console.log('  wake list');
  console.log('  special upsert --profile <id|name|alias> --date YYYY-MM-DD --title "..." [--start HH:MM --end HH:MM --location "..."] [--notes "..."]');
}

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--profile') {
      args.profile = argv[i + 1];
      i++;
    } else if (a === '--date') {
      args.date = argv[i + 1];
      i++;
    } else if (a === '--dry-run') {
      args.dryRun = true;
    } else {
      args._.push(a);
    }
  }
  return args;
}

function printDay(items, label) {
  console.log(label);
  if (!items.length) {
    console.log('  (no items)');
    return;
  }
  for (const it of items) {
    const time = it.start_time ? `${it.start_time}-${it.end_time || ''}`.replace(/-$/, '') : 'TBD';
    const notes = it.notes ? ` | ${it.notes}` : '';
    console.log(`  ${time} | ${it.title}${notes} [${it.source}]`);
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const args = parseArgs(argv);
  const command = args._[0];

  if (!command) {
    usage();
    process.exit(1);
  }

  const workspaceRoot = resolveWorkspaceRoot();

  if (command === 'init') {
    await interactiveInit(workspaceRoot);
    return;
  }

  if (command === 'migrate') {
    const which = args._[1];
    if (which === 'kid-schedule') {
      const report = migrateKidSchedule(workspaceRoot, { dryRun: !!args.dryRun });
      console.log(JSON.stringify(report, null, 2));
      return;
    }
    if (which === 'legacy-zian') {
      const report = migrateLegacyZian(workspaceRoot, { dryRun: !!args.dryRun });
      console.log(JSON.stringify(report, null, 2));
      return;
    }
    if (which === 'v2') {
      const { migrateV2 } = require('./migrate_v2.js');
      const report = migrateV2(workspaceRoot, { dryRun: !!args.dryRun });
      console.log(JSON.stringify(report, null, 2));
      return;
    }
    if (which === 'schema-v2') {
      const { migrateAllProfilesToScheduleV2 } = require('./migrate_v3_schema.js');
      const report = migrateAllProfilesToScheduleV2(workspaceRoot, { dryRun: !!args.dryRun });
      console.log(JSON.stringify(report, null, 2));
      return;
    }
    usage();
    process.exit(1);
  }

  if (command === 'wake') {
    const sub = args._[1];
    const { addWakeKeyword, listWakeKeywords } = require('./wake_cli.js');
    if (sub === 'add') {
      const kw = args._[2] || '';
      const r = addWakeKeyword(workspaceRoot, kw);
      if (!r.ok) {
        console.error(`Error: ${r.error}`);
        process.exit(2);
      }
      console.log(`Added wake keyword: ${r.keyword}`);
      return;
    }
    if (sub === 'list') {
      const kws = listWakeKeywords(workspaceRoot);
      console.log(kws.join('\n'));
      return;
    }
    usage();
    process.exit(1);
  }

  if (command === 'special') {
    const sub = args._[1];
    if (sub !== 'upsert') {
      usage();
      process.exit(1);
    }

    const { loadProfilesRegistry, resolveProfile, clarifyProfileMessage } = require('./profiles_registry.js');
    const { upsertSpecialEvent } = require('./special_events_upsert.js');
    const { dayScheduleForProfile } = require('./student_timetable_service.js');
    const { detectConflicts } = require('./conflicts.js');

    const registry = loadProfilesRegistry(workspaceRoot);
    const resolved = resolveProfile(registry, args.profile, { allowDefaultToSelf: true });
    if (!resolved.ok) {
      resolved.input = args.profile;
      console.log(clarifyProfileMessage(resolved));
      process.exit(2);
    }

    const profile = resolved.profile;

    let date = args.date || '';
    let title = '';
    let start = '';
    let end = '';
    let location = '';
    let notes = '';

    for (let i = 0; i < argv.length; i++) {
      if (argv[i] === '--date') date = argv[i + 1] || '';
      if (argv[i] === '--title') title = argv[i + 1] || '';
      if (argv[i] === '--start') start = argv[i + 1] || '';
      if (argv[i] === '--end') end = argv[i + 1] || '';
      if (argv[i] === '--location') location = argv[i + 1] || '';
      if (argv[i] === '--notes') notes = argv[i + 1] || '';
    }

    if (!date || !title) {
      console.error('Error: --date and --title are required');
      process.exit(2);
    }

    const ev = { date, title, start_time: start, end_time: end, location, notes };
    const res = upsertSpecialEvent(workspaceRoot, profile.profile_id, ev);
    if (!res.ok) {
      console.error(`Error: ${res.error}`);
      process.exit(2);
    }

    const items = dayScheduleForProfile(workspaceRoot, profile.profile_id, new Date(`${date}T00:00:00`));
    const conflicts = detectConflicts(items.filter(i => i.source !== 'special'), Object.assign({ source: 'special' }, ev));

    if (conflicts.length) {
      console.log('Conflicts detected:');
      for (const c of conflicts) {
        console.log(`- ${c.with}: ${c.start_time}-${c.end_time} ${c.title}`);
      }
    }

    console.log(`Upsert OK: ${res.id}`);
    return;
  }

  const registry = loadProfilesRegistry(workspaceRoot);
  const allowDefaultToSelf = true;
  const resolved = resolveProfile(registry, args.profile, { allowDefaultToSelf });
  if (!resolved.ok) {
    resolved.input = args.profile;
    console.log(clarifyProfileMessage(resolved));
    process.exit(2);
  }

  const profile = resolved.profile;
  const today = todayDate();

  if (command === 'today') {
    const items = dayScheduleForProfile(workspaceRoot, profile.profile_id, today);
    printDay(items, `${profile.display_name || profile.profile_id} - Today (${formatISODate(today)})`);
    return;
  }

  if (command === 'tomorrow') {
    const d = addDays(today, 1);
    const items = dayScheduleForProfile(workspaceRoot, profile.profile_id, d);
    printDay(items, `${profile.display_name || profile.profile_id} - Tomorrow (${formatISODate(d)})`);
    return;
  }

  if (command === 'this_week' || command === 'next_week') {
    const which = command === 'next_week' ? 'next' : 'this';
    const wk = weekScheduleForProfile(workspaceRoot, profile.profile_id, today, which);
    console.log(`${profile.display_name || profile.profile_id} - ${command} (week of ${wk.week_start})`);
    for (const day of wk.days) {
      console.log('');
      printDay(day.items, `${day.weekday} (${day.date})`);
    }
    return;
  }

  usage();
  process.exit(1);
}

if (require.main === module) {
  main().catch(err => {
    console.error(err && err.stack ? err.stack : String(err));
    process.exit(1);
  });
}
```

### conflicts.js

```javascript
function parseHHMM(s) {
  const m = String(s || '').match(/^(\d{1,2}):(\d{2})$/);
  if (!m) return null;
  const hh = parseInt(m[1], 10);
  const mm = parseInt(m[2], 10);
  if (hh < 0 || hh > 23 || mm < 0 || mm > 59) return null;
  return hh * 60 + mm;
}

function overlapsRange(aStart, aEnd, bStart, bEnd) {
  if (aStart == null || aEnd == null || bStart == null || bEnd == null) return false;
  return Math.max(aStart, bStart) < Math.min(aEnd, bEnd);
}

function detectConflicts(existingItems, newEvent) {
  const out = [];
  const ns = parseHHMM(newEvent && newEvent.start_time);
  const ne = parseHHMM(newEvent && newEvent.end_time);

  // Only timed special events participate in overlap checks (v1).
  if (ns == null || ne == null) return out;

  for (const it of existingItems || []) {
    const isTimed = it && it.start_time && it.end_time;
    if (!isTimed) continue;
    const s = parseHHMM(it.start_time);
    const e = parseHHMM(it.end_time);
    if (overlapsRange(ns, ne, s, e)) {
      out.push({
        with: it.source || 'unknown',
        title: it.title || '',
        start_time: it.start_time || '',
        end_time: it.end_time || ''
      });
    }
  }
  return out;
}

module.exports = { detectConflicts };
```

### date_utils.js

```javascript
const DAY_NAMES = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];

function startOfDay(d) {
  return new Date(d.getFullYear(), d.getMonth(), d.getDate());
}

function addDays(d, n) {
  const x = new Date(d);
  x.setDate(x.getDate() + n);
  return x;
}

function dayName(d) {
  return DAY_NAMES[d.getDay()];
}

function formatISODate(d) {
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, '0');
  const dd = String(d.getDate()).padStart(2, '0');
  return `${y}-${m}-${dd}`;
}

function weekStartMonday(d) {
  const x = startOfDay(d);
  const dow = x.getDay(); // 0 Sunday
  const diff = dow === 0 ? -6 : 1 - dow;
  return addDays(x, diff);
}

module.exports = {
  startOfDay,
  addDays,
  dayName,
  formatISODate,
  weekStartMonday
};
```

### init.js

```javascript
const fs = require('fs');
const path = require('path');
const readline = require('readline');
const { inferTimezone, isValidTimeZone, normalizeCountry } = require('./timezone_infer.js');

function normalizeToken(s) {
  return String(s || '')
    .trim()
    .replace(/\s+/g, ' ');
}

function normalizeId(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '-')
    .replace(/[^a-z0-9\-]/g, '')
    .replace(/\-+/g, '-')
    .replace(/^\-+|\-+$/g, '') || 'profile';
}

function nowIso() {
  return new Date().toISOString();
}

function writeJsonAtomic(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}-${Date.now()}`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2));
  fs.renameSync(tmp, p);
}

function exists(p) {
  try {
    fs.accessSync(p);
    return true;
  } catch {
    return false;
  }
}

function ask(rl, q) {
  return new Promise((resolve) => rl.question(q, (ans) => resolve(ans)));
}

function emptyWeek() {
  return { mon: [], tue: [], wed: [], thu: [], fri: [], sat: [], sun: [] };
}

async function interactiveInit(workspaceRoot) {
  const registryPath = path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');
  const registry = exists(registryPath)
    ? JSON.parse(fs.readFileSync(registryPath, 'utf8'))
    : { version: 1, dataRoot: 'schedules/profiles', profiles: [] };

  const existingIds = new Set((registry.profiles || []).map(p => String(p.profile_id || '')).filter(Boolean));

  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  try {
    console.log('student-timetable init');
    console.log('');
    console.log('Who is this timetable for?');
    console.log('  1) Myself (student)');
    console.log('  2) My child / children (parent/guardian)');
    const mode = normalizeToken(await ask(rl, 'Choose 1 or 2: '));

    let profilesToCreate = [];

    console.log('');
    console.log('Base profile info (stored as metadata):');
    const countryRaw = normalizeToken(await ask(rl, 'Country (e.g. SG, CN): '));
    const country = normalizeCountry(countryRaw);
    const city = normalizeToken(await ask(rl, 'City (optional): '));
    const school = normalizeToken(await ask(rl, 'School (optional): '));
    const grade = normalizeToken(await ask(rl, 'Grade (optional): '));
    const klass = normalizeToken(await ask(rl, 'Class (optional): '));

    const tzGuess = inferTimezone(country, city, '');
    console.log(`Timezone inferred: ${tzGuess.timezone} (${tzGuess.source})`);
    const tzOverride = normalizeToken(await ask(rl, 'Timezone override (IANA, optional, enter to accept inferred): '));
    let timezone = tzGuess.timezone;
    if (tzOverride) {
      if (!isValidTimeZone(tzOverride)) {
        throw new Error(`Invalid timezone override: ${tzOverride}`);
      }
      timezone = tzOverride;
    }

    console.log('');
    console.log('Global wake keywords (optional):');
    console.log('These are shared across all profiles and can be used for routing/triggering later.');
    const wakeRaw = normalizeToken(await ask(rl, 'Wake keywords (comma-separated, optional): '));
    const wakeKeywords = wakeRaw ? wakeRaw.split(',').map(a => normalizeToken(a)).filter(Boolean) : [];

    if (mode === '1') {
      const name = normalizeToken(await ask(rl, 'Your name (display name): '));
      const aliasesRaw = normalizeToken(await ask(rl, 'Aliases (optional, comma-separated): '));
      const aliases = aliasesRaw ? aliasesRaw.split(',').map(a => normalizeToken(a)).filter(Boolean) : [];
      let profileId = normalizeId(name || 'self');
      if (existingIds.has(profileId)) {
        let i = 2;
        while (existingIds.has(`${profileId}-${i}`)) i++;
        profileId = `${profileId}-${i}`;
      }
      existingIds.add(profileId);
      profilesToCreate.push({ profile_id: profileId, type: 'self', display_name: name || 'Self', aliases });
    } else if (mode === '2') {
      const nRaw = normalizeToken(await ask(rl, 'How many children? '));
      const n = Math.max(1, parseInt(nRaw, 10) || 1);
      for (let i = 0; i < n; i++) {
        const name = normalizeToken(await ask(rl, `Child ${i + 1} name (display name): `));
        const aliasesRaw = normalizeToken(await ask(rl, 'Aliases (optional, comma-separated): '));
        const aliases = aliasesRaw ? aliasesRaw.split(',').map(a => normalizeToken(a)).filter(Boolean) : [];
        let profileId = normalizeId(name || `child-${i + 1}`);
        if (existingIds.has(profileId)) {
          let j = 2;
          while (existingIds.has(`${profileId}-${j}`)) j++;
          profileId = `${profileId}-${j}`;
        }
        existingIds.add(profileId);
        profilesToCreate.push({ profile_id: profileId, type: 'child', display_name: name || `Child ${i + 1}`, aliases });
      }
    } else {
      throw new Error('Invalid choice.');
    }

    console.log('');
    console.log('Recurrence:');
    console.log('  1) every_week');
    console.log('  2) biweekly (Week A / Week B)');
    const recChoice = normalizeToken(await ask(rl, 'Choose 1 or 2: '));

    let recurrence = { type: 'every_week' };
    if (recChoice === '2') {
      const startDate = normalizeToken(await ask(rl, 'Biweekly start_date (YYYY-MM-DD): '));
      recurrence = { type: 'biweekly', start_date: startDate };
    }

    // Minimal ingest: create empty templates; users edit JSON by hand or extend later.
    const createdAt = nowIso();
    for (const p of profilesToCreate) {
      const entry = {
        profile_id: p.profile_id,
        type: p.type,
        display_name: p.display_name,
        aliases: p.aliases,
        base_info: {
          country: country || '',
          city: city || '',
          school: school || '',
          grade: grade || '',
          timezone: timezone || '',
          class: klass || ''
        },
        created_at: createdAt,
        updated_at: createdAt
      };
      registry.profiles.push(entry);

      const base = path.join(workspaceRoot, 'schedules', 'profiles', p.profile_id);
      const weeklyPath = path.join(base, 'weekly.json');
      const specialPath = path.join(base, 'special_events.json');
      const termPath = path.join(base, 'term_calendar.json');

      if (!exists(weeklyPath)) {
        const weeks = recurrence.type === 'biweekly'
          ? { week_a: emptyWeek(), week_b: emptyWeek() }
          : { default: emptyWeek() };
        writeJsonAtomic(weeklyPath, {
          version: 1,
          profile_id: p.profile_id,
          recurrence,
          timezone,
          weeks
        });
      }

      if (!exists(specialPath)) {
        writeJsonAtomic(specialPath, { version: 1, profile_id: p.profile_id, events: [] });
      }

      if (!exists(termPath)) {
        writeJsonAtomic(termPath, { version: 1, profile_id: p.profile_id, timezone, terms: [], no_school_days: [] });
      }

      console.log(`Created/verified: schedules/profiles/${p.profile_id}/weekly.json`);
      console.log(`Created/verified: schedules/profiles/${p.profile_id}/special_events.json`);
      console.log(`Created/verified: schedules/profiles/${p.profile_id}/term_calendar.json`);
      console.log('');
    }

    registry.version = 1;
    registry.dataRoot = 'schedules/profiles';
    registry.global = registry.global || {};
    if (!Array.isArray(registry.global.wake_keywords)) {
      registry.global.wake_keywords = [];
    }
    for (const kw of wakeKeywords) {
      if (!registry.global.wake_keywords.includes(kw)) {
        registry.global.wake_keywords.push(kw);
      }
    }
    writeJsonAtomic(registryPath, registry);

    console.log(`Registry written: schedules/profiles/registry.json`);
  } finally {
    rl.close();
  }
}

module.exports = { interactiveInit };
```

### migrate.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function writeJsonAtomic(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}-${Date.now()}`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2));
  fs.renameSync(tmp, p);
}

function exists(p) {
  try {
    fs.accessSync(p);
    return true;
  } catch {
    return false;
  }
}

function normalizeId(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '-')
    .replace(/[^a-z0-9\-]/g, '')
    .replace(/\-+/g, '-')
    .replace(/^\-+|\-+$/g, '') || 'profile';
}

function nowIso() {
  return new Date().toISOString();
}

function ensureUniqueId(existingIds, desired) {
  let base = desired;
  let out = base;
  let i = 2;
  while (existingIds.has(out)) {
    out = `${base}-${i}`;
    i++;
  }
  existingIds.add(out);
  return out;
}

function backupDirName() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, '0');
  const stamp = `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
  return `student-timetable-migrate-${stamp}`;
}

function copyFileIfExists(src, dst) {
  if (!exists(src)) return false;
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
  return true;
}

function loadKidRegistry(workspaceRoot) {
  const p = path.join(workspaceRoot, 'schedules', 'kids', 'registry.json');
  if (!exists(p)) return { kids: [], _path: p };
  const data = readJson(p);
  if (Array.isArray(data)) return { kids: data, _path: p };
  return { kids: Array.isArray(data.kids) ? data.kids : [], _path: p };
}

function detectLegacyZianJson(workspaceRoot) {
  const schedulesDir = path.join(workspaceRoot, 'schedules');
  if (!exists(schedulesDir)) return [];
  const entries = fs.readdirSync(schedulesDir);
  const candidates = [];
  for (const name of entries) {
    if (!/^zian_.*\.json$/i.test(name)) continue;
    const p = path.join(schedulesDir, name);
    if (!exists(p)) continue;
    try {
      const data = readJson(p);
      if (data && (data.weekly_timetable || data.special_events || data.term_calendar || data.events || data.terms)) {
        candidates.push({ path: p, data });
      }
    } catch {
      // ignore
    }
  }
  return candidates;
}

function convertOldWeeklyToNew(oldWeekly, profileId) {
  const weeklyTimetable = (oldWeekly && (oldWeekly.weekly_timetable || oldWeekly.weekly)) || {};
  // old keys like Monday
  const mapDay = {
    Monday: 'mon', Tuesday: 'tue', Wednesday: 'wed', Thursday: 'thu', Friday: 'fri', Saturday: 'sat', Sunday: 'sun'
  };
  const week = { mon: [], tue: [], wed: [], thu: [], fri: [], sat: [], sun: [] };

  for (const [k, items] of Object.entries(weeklyTimetable)) {
    const dk = mapDay[k] || String(k || '').toLowerCase().slice(0, 3);
    if (!week[dk] || !Array.isArray(items)) continue;
    for (const it of items) {
      const title = it && (it.title || it.subject || it.activity || it.name) ? String(it.title || it.subject || it.activity || it.name) : '';
      let start = '';
      let end = '';
      if (it && it.time) {
        const m = String(it.time).match(/(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})/);
        if (m) {
          start = m[1];
          end = m[2];
        }
      }
      week[dk].push({
        title,
        start_time: start,
        end_time: end,
        location: it && it.location ? String(it.location) : '',
        notes: it && it.notes ? String(it.notes) : ''
      });
    }
  }

  return {
    version: 1,
    profile_id: profileId,
    recurrence: { type: 'every_week' },
    timezone: 'Asia/Singapore',
    weeks: { default: week }
  };
}

function convertOldSpecialToNew(oldSpecial, profileId) {
  const events = Array.isArray(oldSpecial && oldSpecial.events) ? oldSpecial.events : [];
  const out = [];
  for (const ev of events) {
    const date = ev && ev.date ? String(ev.date) : (ev && ev.event_details && ev.event_details.date ? String(ev.event_details.date) : '');
    if (!date) continue;
    let start = '';
    let end = '';
    const time = ev.time || (ev.event_details && ev.event_details.time) || '';
    if (time) {
      const m = String(time).match(/(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})/);
      if (m) {
        start = m[1];
        end = m[2];
      }
    }
    out.push({
      id: ev.id ? String(ev.id) : `legacy-${normalizeId((ev.name || ev.title || 'event') + '-' + date)}`,
      date,
      title: ev.title ? String(ev.title) : (ev.name ? String(ev.name) : 'Special event'),
      start_time: ev.start_time ? String(ev.start_time) : start,
      end_time: ev.end_time ? String(ev.end_time) : end,
      location: ev.location ? String(ev.location) : '',
      notes: ev.notes ? String(ev.notes) : (ev.description ? String(ev.description) : ''),
      tags: Array.isArray(ev.tags) ? ev.tags.slice() : [],
      cancels_weekly: !!ev.cancels_weekly
    });
  }

  return { version: 1, profile_id: profileId, events: out };
}

function convertOldTermToNew(oldTerm, profileId) {
  return {
    version: 1,
    profile_id: profileId,
    timezone: 'Asia/Singapore',
    terms: Array.isArray(oldTerm && oldTerm.terms) ? oldTerm.terms : [],
    no_school_days: Array.isArray(oldTerm && oldTerm.holidays) ? oldTerm.holidays.map(h => ({ date: h.date || h, name: h.name || '' })) : []
  };
}

function loadNewRegistry(workspaceRoot) {
  const p = path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');
  if (!exists(p)) return { version: 1, dataRoot: 'schedules/profiles', profiles: [], _path: p };
  const data = readJson(p);
  return {
    version: typeof data.version === 'number' ? data.version : 1,
    dataRoot: data.dataRoot ? String(data.dataRoot) : 'schedules/profiles',
    profiles: Array.isArray(data.profiles) ? data.profiles : [],
    _path: p
  };
}

function migrateKidSchedule(workspaceRoot, opts = {}) {
  const dryRun = !!opts.dryRun;
  const backupsRoot = path.join(workspaceRoot, 'schedules', 'backups', backupDirName());

  const oldReg = loadKidRegistry(workspaceRoot);
  const newReg = loadNewRegistry(workspaceRoot);

  const existingIds = new Set((newReg.profiles || []).map(p => String(p.profile_id || '')).filter(Boolean));
  const report = { source: 'kid-schedule', dryRun, migrated: [], skipped: [], warnings: [], backupsRoot };

  for (const kid of oldReg.kids || []) {
    const oldId = kid && kid.id ? String(kid.id) : '';
    if (!oldId) continue;

    let profileId = normalizeId(oldId);

    // Special-case: historical kid-schedule data sometimes used zian-2/zian-3 etc.
    // Consolidate all of those into the canonical Zian child profile_id.
    if (profileId === 'zian-2' || profileId === 'zian-3' || profileId === 'zian-specialevents') {
      profileId = 'zian';
    }

    const already = (newReg.profiles || []).some(p => String(p.profile_id || '') === profileId);
    if (already) {
      report.skipped.push({ oldId, reason: 'already_migrated', profileId });
      continue;
    }

    profileId = ensureUniqueId(existingIds, profileId);

    const createdAt = nowIso();
    const prof = {
      profile_id: profileId,
      type: 'child',
      display_name: kid.display_name ? String(kid.display_name) : oldId,
      aliases: Array.isArray(kid.aliases) ? kid.aliases.slice() : [],
      created_at: createdAt,
      updated_at: createdAt
    };

    const oldBase = path.join(workspaceRoot, 'schedules', 'kids', oldId);
    const oldWeeklyPath = path.join(oldBase, 'weekly.json');
    const oldSpecialPath = path.join(oldBase, 'special_events.json');
    const oldTermPath = path.join(oldBase, 'term_calendar.json');

    const newBase = path.join(workspaceRoot, 'schedules', 'profiles', profileId);
    const newWeeklyPath = path.join(newBase, 'weekly.json');
    const newSpecialPath = path.join(newBase, 'special_events.json');
    const newTermPath = path.join(newBase, 'term_calendar.json');

    if (dryRun) {
      report.migrated.push({ oldId, profileId, outputs: [newWeeklyPath, newSpecialPath, newTermPath] });
      continue;
    }

    // backup any destination files that exist
    const bWeekly = path.join(backupsRoot, 'profiles', profileId, 'weekly.json');
    const bSpecial = path.join(backupsRoot, 'profiles', profileId, 'special_events.json');
    const bTerm = path.join(backupsRoot, 'profiles', profileId, 'term_calendar.json');
    copyFileIfExists(newWeeklyPath, bWeekly);
    copyFileIfExists(newSpecialPath, bSpecial);
    copyFileIfExists(newTermPath, bTerm);

    const oldWeekly = exists(oldWeeklyPath) ? readJson(oldWeeklyPath) : null;
    const oldSpecial = exists(oldSpecialPath) ? readJson(oldSpecialPath) : null;
    const oldTerm = exists(oldTermPath) ? readJson(oldTermPath) : null;

    const newWeekly = convertOldWeeklyToNew(oldWeekly, profileId);
    const newSpecial = convertOldSpecialToNew(oldSpecial, profileId);
    const newTerm = convertOldTermToNew(oldTerm, profileId);

    // only write if missing (idempotent + non-destructive)
    if (!exists(newWeeklyPath)) writeJsonAtomic(newWeeklyPath, newWeekly);
    if (!exists(newSpecialPath)) writeJsonAtomic(newSpecialPath, newSpecial);
    if (!exists(newTermPath)) writeJsonAtomic(newTermPath, newTerm);

    newReg.profiles.push(prof);

    report.migrated.push({ oldId, profileId, outputs: [newWeeklyPath, newSpecialPath, newTermPath] });
  }

  if (!dryRun) {
    // backup registry if it exists
    const bReg = path.join(backupsRoot, 'profiles', 'registry.json');
    copyFileIfExists(newReg._path, bReg);

    // write registry
    const regOut = {
      version: 1,
      dataRoot: 'schedules/profiles',
      profiles: newReg.profiles
    };
    writeJsonAtomic(newReg._path, regOut);
  }

  return report;
}

function migrateLegacyZian(workspaceRoot, opts = {}) {
  const dryRun = !!opts.dryRun;
  const backupsRoot = path.join(workspaceRoot, 'schedules', 'backups', backupDirName());

  const newReg = loadNewRegistry(workspaceRoot);
  const existingIds = new Set((newReg.profiles || []).map(p => String(p.profile_id || '')).filter(Boolean));

  const candidates = detectLegacyZianJson(workspaceRoot);
  const report = { source: 'legacy-zian-json', dryRun, migrated: [], skipped: [], warnings: [], backupsRoot };

  if (!candidates.length) return report;

  // For v1: migrate all legacy zian JSON into a single canonical child profile.
  // profile_id represents the person (Zian), not the data source.
  const profileId = 'zian';

  if ((newReg.profiles || []).some(p => String(p.profile_id || '') === profileId)) {
    report.skipped.push({ profileId, reason: 'profile_exists' });
    return report;
  }

  const createdAt = nowIso();
  const prof = {
    profile_id: profileId,
    type: 'child',
    display_name: 'Zian',
    aliases: ['zian'],
    created_at: createdAt,
    updated_at: createdAt
  };

  const newBase = path.join(workspaceRoot, 'schedules', 'profiles', profileId);
  const newWeeklyPath = path.join(newBase, 'weekly.json');
  const newSpecialPath = path.join(newBase, 'special_events.json');
  const newTermPath = path.join(newBase, 'term_calendar.json');

  if (dryRun) {
    report.migrated.push({ profileId, inputs: candidates.map(c => c.path), outputs: [newWeeklyPath, newSpecialPath, newTermPath] });
    return report;
  }

  // backup any destination files that exist
  copyFileIfExists(newWeeklyPath, path.join(backupsRoot, 'profiles', profileId, 'weekly.json'));
  copyFileIfExists(newSpecialPath, path.join(backupsRoot, 'profiles', profileId, 'special_events.json'));
  copyFileIfExists(newTermPath, path.join(backupsRoot, 'profiles', profileId, 'term_calendar.json'));

  // best-effort merge: pick first candidate with those keys
  let oldWeekly = null;
  let oldSpecial = null;
  let oldTerm = null;
  for (const c of candidates) {
    const d = c.data;
    if (!oldWeekly && d && d.weekly_timetable) oldWeekly = d;
    if (!oldSpecial && d && (d.special_events || d.events)) oldSpecial = d.special_events ? d.special_events : d;
    if (!oldTerm && d && (d.term_calendar || d.terms)) oldTerm = d.term_calendar ? d.term_calendar : d;
  }

  // If destination exists, we still proceed safely:
  // - create backups
  // - overwrite destination so legacy zian content can be migrated even under "missing-only" behavior
  writeJsonAtomic(newWeeklyPath, convertOldWeeklyToNew(oldWeekly, profileId));
  writeJsonAtomic(newSpecialPath, convertOldSpecialToNew(oldSpecial, profileId));
  writeJsonAtomic(newTermPath, convertOldTermToNew(oldTerm, profileId));

  newReg.profiles.push(prof);

  // backup registry if it exists
  copyFileIfExists(newReg._path, path.join(backupsRoot, 'profiles', 'registry.json'));
  writeJsonAtomic(newReg._path, { version: 1, dataRoot: 'schedules/profiles', profiles: newReg.profiles });

  report.migrated.push({ profileId, inputs: candidates.map(c => c.path), outputs: [newWeeklyPath, newSpecialPath, newTermPath] });
  report.warnings.push('Legacy zian migration writes to canonical profile_id "zian" (child).');
  return report;
}

module.exports = { migrateKidSchedule, migrateLegacyZian };
```

### migrate_cli.js

```javascript
#!/usr/bin/env node

const { resolveWorkspaceRoot } = require('./workspace_root.js');
const { migrateKidSchedule, migrateLegacyZian } = require('./migrate.js');

function usage() {
  process.stdout.write('student-timetable migrate\n');
  process.stdout.write('Usage:\n');
  process.stdout.write('  node skills/student-timetable/migrate_cli.js kid-schedule [--dry-run]\n');
  process.stdout.write('  node skills/student-timetable/migrate_cli.js legacy-zian [--dry-run]\n');
}

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dry-run') args.dryRun = true;
    else args._.push(a);
  }
  return args;
}

(async function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];
  if (!cmd) {
    usage();
    process.exit(1);
  }

  const workspaceRoot = resolveWorkspaceRoot();
  let report;
  if (cmd === 'kid-schedule') {
    report = migrateKidSchedule(workspaceRoot, { dryRun: !!args.dryRun });
  } else if (cmd === 'legacy-zian') {
    report = migrateLegacyZian(workspaceRoot, { dryRun: !!args.dryRun });
  } else {
    usage();
    process.exit(1);
  }

  process.stdout.write(JSON.stringify(report, null, 2) + '\n');
})();
```

### migrate_v2.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function writeJsonAtomic(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}-${Date.now()}`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2));
  fs.renameSync(tmp, p);
}

function exists(p) {
  try {
    fs.accessSync(p);
    return true;
  } catch {
    return false;
  }
}

function normalizeToken(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, ' ');
}

function backupDirName() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, '0');
  const stamp = `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
  return `student-timetable-migrate-v2-${stamp}`;
}

function copyFileIfExists(src, dst) {
  if (!exists(src)) return false;
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
  return true;
}

function ensureRegistryShape(reg) {
  const out = reg && typeof reg === 'object' ? reg : {};
  out.version = typeof out.version === 'number' ? out.version : 1;
  out.dataRoot = out.dataRoot ? String(out.dataRoot) : 'schedules/profiles';
  out.profiles = Array.isArray(out.profiles) ? out.profiles : [];
  out.global = out.global && typeof out.global === 'object' ? out.global : {};
  if (!Array.isArray(out.global.wake_keywords)) out.global.wake_keywords = [];
  // normalize + dedupe
  const dedup = [];
  for (const kw of out.global.wake_keywords) {
    const n = normalizeToken(kw);
    if (!n) continue;
    if (!dedup.includes(n)) dedup.push(n);
  }
  out.global.wake_keywords = dedup;
  return out;
}

function ensureProfileShape(p) {
  const out = p && typeof p === 'object' ? p : {};
  out.profile_id = out.profile_id ? String(out.profile_id) : '';
  out.type = out.type ? String(out.type) : 'child';
  out.display_name = out.display_name ? String(out.display_name) : out.profile_id;
  out.aliases = Array.isArray(out.aliases) ? out.aliases : [];
  out.base_info = out.base_info && typeof out.base_info === 'object' ? out.base_info : {};
  out.base_info.school = out.base_info.school ? String(out.base_info.school) : '';
  out.base_info.grade = out.base_info.grade ? String(out.base_info.grade) : '';
  out.base_info.class = out.base_info.class ? String(out.base_info.class) : '';
  return out;
}

function migrateV2(workspaceRoot, opts = {}) {
  const dryRun = !!opts.dryRun;
  const registryPath = path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');

  const report = {
    source: 'student-timetable-v2',
    dryRun,
    changed: false,
    backupsRoot: path.join(workspaceRoot, 'schedules', 'backups', backupDirName()),
    warnings: []
  };

  if (!exists(registryPath)) {
    report.warnings.push('registry.json not found; nothing to migrate.');
    return report;
  }

  let reg;
  try {
    reg = readJson(registryPath);
  } catch {
    report.warnings.push('registry.json unreadable; abort.');
    return report;
  }

  const before = JSON.stringify(reg);
  reg = ensureRegistryShape(reg);
  reg.profiles = (reg.profiles || []).map(ensureProfileShape);
  const after = JSON.stringify(reg);

  if (before !== after) {
    report.changed = true;
    if (!dryRun) {
      copyFileIfExists(registryPath, path.join(report.backupsRoot, 'profiles', 'registry.json'));
      writeJsonAtomic(registryPath, reg);
    }
  }

  return report;
}

module.exports = { migrateV2 };
```

### migrate_v3_schema.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function writeJsonAtomic(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}-${Date.now()}`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2));
  fs.renameSync(tmp, p);
}

function exists(p) {
  try {
    fs.accessSync(p);
    return true;
  } catch {
    return false;
  }
}

function backupDirName() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, '0');
  const stamp = `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
  return `student-timetable-migrate-v3-${stamp}`;
}

function copyFileIfExists(src, dst) {
  if (!exists(src)) return false;
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
  return true;
}

function ensureArray(x) {
  return Array.isArray(x) ? x : [];
}

function normalizeId(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '-')
    .replace(/[^a-z0-9\-]/g, '')
    .replace(/\-+/g, '-')
    .replace(/^\-+|\-+$/g, '') || 'id';
}

function emptyRules() {
  return { weekly_rules: [], dated_items: [], weekly_exceptions: [] };
}

function loadRegistry(workspaceRoot) {
  const p = path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');
  if (!exists(p)) return { profiles: [], _path: p };
  const reg = readJson(p);
  const profiles = ensureArray(reg && reg.profiles);
  return { profiles, _path: p };
}

function migrateProfileToScheduleV2(workspaceRoot, profileId, opts = {}) {
  const dryRun = !!opts.dryRun;
  const base = path.join(workspaceRoot, 'schedules', 'profiles', profileId);
  const weeklyPath = path.join(base, 'weekly.json');
  const specialPath = path.join(base, 'special_events.json');
  const scheduleV2Path = path.join(base, 'schedule.json');

  const report = { profile_id: profileId, dryRun, changed: false, backupsRoot: path.join(workspaceRoot, 'schedules', 'backups', backupDirName()), outputs: [scheduleV2Path], warnings: [] };

  if (exists(scheduleV2Path)) {
    report.warnings.push('schedule.json already exists; skip to keep idempotent.');
    return report;
  }

  const weekly = exists(weeklyPath) ? readJson(weeklyPath) : null;
  const specialStore = exists(specialPath) ? readJson(specialPath) : null;

  const rules = emptyRules();

  // Convert weekly.json v1 -> weekly_rules (only supports every_week default for now)
  if (weekly && weekly.weeks && weekly.weeks.default) {
    const def = weekly.weeks.default;
    for (const day of Object.keys(def)) {
      const items = ensureArray(def[day]);
      for (const it of items) {
        const title = it && it.title ? String(it.title) : '';
        const st = it && it.start_time ? String(it.start_time) : '';
        const en = it && it.end_time ? String(it.end_time) : '';
        const id = `wr-${normalizeId(`${title}-${day}-${st}`)}`;
        rules.weekly_rules.push({
          id,
          weekday: day,
          start_time: st,
          end_time: en,
          title,
          location: it && it.location ? String(it.location) : '',
          notes: it && it.notes ? String(it.notes) : '',
          tags: []
        });
      }
    }
  } else {
    report.warnings.push('No weekly.json default week found; weekly_rules empty.');
  }

  const specialEvents = ensureArray(specialStore && specialStore.events).map(ev => ({
    id: ev && ev.id ? String(ev.id) : '',
    date: ev && ev.date ? String(ev.date) : '',
    title: ev && ev.title ? String(ev.title) : 'Special event',
    start_time: ev && ev.start_time ? String(ev.start_time) : '',
    end_time: ev && ev.end_time ? String(ev.end_time) : '',
    location: ev && ev.location ? String(ev.location) : '',
    notes: ev && ev.notes ? String(ev.notes) : '',
    tags: ensureArray(ev && ev.tags).map(String),
    cancels_weekly: !!(ev && ev.cancels_weekly)
  }));

  const schedule = {
    version: 2,
    profile_id: profileId,
    timezone: (weekly && weekly.timezone) ? String(weekly.timezone) : 'Asia/Singapore',
    rules,
    special_events: specialEvents,
    updated_at: new Date().toISOString()
  };

  report.changed = true;

  if (dryRun) return report;

  copyFileIfExists(weeklyPath, path.join(report.backupsRoot, 'profiles', profileId, 'weekly.json'));
  copyFileIfExists(specialPath, path.join(report.backupsRoot, 'profiles', profileId, 'special_events.json'));

  writeJsonAtomic(scheduleV2Path, schedule);
  return report;
}

function migrateAllProfilesToScheduleV2(workspaceRoot, opts = {}) {
  const dryRun = !!opts.dryRun;
  const reg = loadRegistry(workspaceRoot);
  const report = { source: 'student-timetable-v3-schema', dryRun, per_profile: [], warnings: [] };

  for (const p of reg.profiles) {
    const id = p && p.profile_id ? String(p.profile_id) : '';
    if (!id) continue;
    report.per_profile.push(migrateProfileToScheduleV2(workspaceRoot, id, { dryRun }));
  }

  return report;
}

module.exports = { migrateAllProfilesToScheduleV2, migrateProfileToScheduleV2 };
```

### profiles_registry.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function normalizeToken(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, ' ');
}

const GENERIC_ALIASES = new Set([
  'me', 'myself', 'self',
  'kid', 'child', 'son', 'daughter', 'boy', 'girl',
  'older', 'younger', 'big', 'small',
  'primary', 'secondary'
]);

const RESERVED_WORDS = new Set(['all', 'everyone']);

function loadProfilesRegistry(workspaceRoot) {
  const registryPath = path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');
  if (!fs.existsSync(registryPath)) {
    return { version: 1, dataRoot: 'schedules/profiles', profiles: [], _path: registryPath };
  }

  const data = readJson(registryPath);
  const profiles = Array.isArray(data && data.profiles) ? data.profiles : [];
  const version = typeof (data && data.version) === 'number' ? data.version : 1;
  const dataRoot = (data && data.dataRoot) ? String(data.dataRoot) : 'schedules/profiles';
  return { version, dataRoot, profiles, _path: registryPath };
}

function findSelfProfile(registry) {
  return (registry.profiles || []).find(p => p && p.type === 'self') || null;
}

function resolveProfile(registry, rawIdent, opts = {}) {
  const ident = normalizeToken(rawIdent);
  const allowDefaultToSelf = !!opts.allowDefaultToSelf;

  if (!ident) {
    if (allowDefaultToSelf) {
      const self = findSelfProfile(registry);
      if (self) {
        return { ok: true, profile: self, reason: 'default_to_self' };
      }
    }
    return { ok: false, reason: 'missing', candidates: registry.profiles || [] };
  }

  if (RESERVED_WORDS.has(ident)) {
    return { ok: false, reason: 'reserved', candidates: registry.profiles || [] };
  }

  if (GENERIC_ALIASES.has(ident)) {
    return { ok: false, reason: 'generic_alias', candidates: registry.profiles || [] };
  }

  const profiles = registry.profiles || [];

  const byId = profiles.filter(p => normalizeToken(p && p.profile_id) === ident);
  if (byId.length === 1) return { ok: true, profile: byId[0], reason: 'profile_id' };
  if (byId.length > 1) return { ok: false, reason: 'ambiguous', candidates: byId };

  const byName = profiles.filter(p => normalizeToken(p && p.display_name) === ident);
  if (byName.length === 1) return { ok: true, profile: byName[0], reason: 'display_name' };
  if (byName.length > 1) return { ok: false, reason: 'ambiguous', candidates: byName };

  const byAlias = profiles.filter(p => {
    const aliases = Array.isArray(p && p.aliases) ? p.aliases : [];
    return aliases.some(a => normalizeToken(a) === ident);
  });
  if (byAlias.length === 1) return { ok: true, profile: byAlias[0], reason: 'alias' };
  if (byAlias.length > 1) return { ok: false, reason: 'ambiguous', candidates: byAlias };

  return { ok: false, reason: 'unmatched', candidates: profiles };
}

function clarifyProfileMessage(result) {
  const candidates = (result && result.candidates) ? result.candidates : [];
  const names = candidates
    .map(p => {
      const disp = p && p.display_name ? String(p.display_name) : '';
      const id = p && p.profile_id ? String(p.profile_id) : '';
      if (disp && id && disp.toLowerCase() !== id.toLowerCase()) return `${disp} (${id})`;
      return disp || id;
    })
    .filter(Boolean);

  let hint = '';
  if (names.length) {
    hint = `Available profiles: ${names.join(', ')}.`;
  } else {
    hint = 'No profiles found in schedules/profiles/registry.json.';
  }

  if (result && result.reason === 'generic_alias') {
    return `Which profile did you mean? Generic aliases like "${String(result.input || '').trim()}" require clarification. ${hint}`;
  }

  if (result && result.reason === 'reserved') {
    return `"${String(result.input || '').trim()}" is reserved; please choose a specific profile. ${hint}`;
  }

  return `Which profile? Please pass --profile <id|name|alias>. ${hint}`;
}

module.exports = {
  loadProfilesRegistry,
  resolveProfile,
  clarifyProfileMessage,
  GENERIC_ALIASES,
  RESERVED_WORDS,
  normalizeToken
};
```

### recurrence.js

```javascript
function isoDate(date) {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

function parseISODate(s) {
  if (!s) return null;
  const m = String(s).trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!m) return null;
  const dt = new Date(`${m[1]}-${m[2]}-${m[3]}T00:00:00`);
  if (Number.isNaN(dt.getTime())) return null;
  return dt;
}

function daysBetween(a, b) {
  const ms = 24 * 60 * 60 * 1000;
  const da = new Date(a.getFullYear(), a.getMonth(), a.getDate());
  const db = new Date(b.getFullYear(), b.getMonth(), b.getDate());
  return Math.floor((db.getTime() - da.getTime()) / ms);
}

function occursOnDate(item, date) {
  const rec = item && item.recurrence ? item.recurrence : { type: 'every_week' };
  const type = rec.type || 'every_week';

  if (type === 'every_week') {
    return true;
  }

  if (type === 'biweekly') {
    const start = parseISODate(rec.start_date);
    if (!start) {
      return true;
    }
    const diffDays = daysBetween(start, date);
    if (diffDays < 0) {
      return false;
    }
    const weeks = Math.floor(diffDays / 7);
    return weeks % 2 === 0;
  }

  return true;
}

module.exports = { occursOnDate, isoDate, parseISODate };
```

### resolver_v2.js

```javascript
const { formatISODate, addDays, weekStartMonday, startOfDay } = require('./date_utils.js');

const DOW_KEYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'];

function weekdayKey(date) {
  const js = date.getDay();
  if (js === 0) return 'sun';
  if (js === 1) return 'mon';
  if (js === 2) return 'tue';
  if (js === 3) return 'wed';
  if (js === 4) return 'thu';
  if (js === 5) return 'fri';
  return 'sat';
}

function parseHHMM(s) {
  const m = String(s || '').match(/^(\d{1,2}):(\d{2})$/);
  if (!m) return null;
  const hh = parseInt(m[1], 10);
  const mm = parseInt(m[2], 10);
  if (hh < 0 || hh > 23 || mm < 0 || mm > 59) return null;
  return hh * 60 + mm;
}

function overlapsRange(aStart, aEnd, bStart, bEnd) {
  if (aStart == null || aEnd == null || bStart == null || bEnd == null) return false;
  return Math.max(aStart, bStart) < Math.min(aEnd, bEnd);
}

function inDateRange(dateISO, fromISO, toISO) {
  if (!fromISO && !toISO) return true;
  if (fromISO && dateISO < fromISO) return false;
  if (toISO && dateISO > toISO) return false;
  return true;
}

function normalizeTags(tags) {
  if (!Array.isArray(tags)) return [];
  const out = [];
  for (const t of tags) {
    const s = String(t || '').trim().toLowerCase();
    if (!s) continue;
    if (!out.includes(s)) out.push(s);
  }
  return out;
}

function ruleMatchesTimeWindow(rule, win) {
  if (!win) return false;
  const s = String(win.start_time || '').trim();
  const e = String(win.end_time || '').trim();
  if (s && String(rule.start_time || '').trim() !== s) return false;
  if (e && String(rule.end_time || '').trim() !== e) return false;

  const requiredTags = normalizeTags(win.tags);
  if (!requiredTags.length) return true;

  const rt = normalizeTags(rule.tags);
  return requiredTags.every(t => rt.includes(t));
}

function applyWeeklyExceptions(dateISO, items, weeklyExceptions) {
  const ex = Array.isArray(weeklyExceptions) ? weeklyExceptions : [];
  const todays = ex.filter(e => e && String(e.date || '') === dateISO);
  if (!todays.length) return items;

  let out = items.slice();

  for (const e of todays) {
    const kind = String(e.kind || '').toLowerCase();
    if (kind !== 'cancel') continue;

    const targets = e.targets || {};
    const ruleIds = Array.isArray(targets.rule_ids) ? targets.rule_ids.map(String) : [];
    const wins = Array.isArray(targets.time_windows) ? targets.time_windows : [];

    out = out.filter(it => {
      if (it.source !== 'weekly_rule') return true;
      if (ruleIds.length && it.rule_id && ruleIds.includes(String(it.rule_id))) return false;
      for (const w of wins) {
        if (ruleMatchesTimeWindow(it.raw_rule || {}, w)) return false;
      }
      return true;
    });
  }

  return out;
}

function sortByTime(items) {
  return items.slice().sort((a, b) => {
    const am = parseHHMM(a.start_time);
    const bm = parseHHMM(b.start_time);
    if (am == null && bm == null) return String(a.title).localeCompare(String(b.title));
    if (am == null) return 1;
    if (bm == null) return -1;
    if (am !== bm) return am - bm;
    return String(a.title).localeCompare(String(b.title));
  });
}

function resolveDayV2(schedule, date) {
  const dateISO = formatISODate(date);
  const wk = weekdayKey(date);

  const rules = schedule && schedule.rules ? schedule.rules : {};
  const weeklyRules = Array.isArray(rules.weekly_rules) ? rules.weekly_rules : [];
  const datedItems = Array.isArray(rules.dated_items) ? rules.dated_items : [];
  const weeklyExceptions = Array.isArray(rules.weekly_exceptions) ? rules.weekly_exceptions : [];
  const specialEvents = Array.isArray(schedule && schedule.special_events) ? schedule.special_events : [];

  const fromWeekly = weeklyRules
    .filter(r => r && String(r.weekday || '') === wk)
    .filter(r => inDateRange(dateISO, r.effective_from, r.effective_to))
    .map(r => ({
      date: dateISO,
      weekday: wk,
      rule_id: r.id ? String(r.id) : '',
      title: r.title ? String(r.title) : '',
      start_time: r.start_time ? String(r.start_time) : '',
      end_time: r.end_time ? String(r.end_time) : '',
      location: r.location ? String(r.location) : '',
      notes: r.notes ? String(r.notes) : '',
      tags: normalizeTags(r.tags),
      source: 'weekly_rule',
      raw_rule: r
    }));

  const fromDated = datedItems
    .filter(d => d && String(d.date || '') === dateISO)
    .map(d => ({
      date: dateISO,
      weekday: wk,
      id: d.id ? String(d.id) : '',
      title: d.title ? String(d.title) : '',
      start_time: d.start_time ? String(d.start_time) : '',
      end_time: d.end_time ? String(d.end_time) : '',
      location: d.location ? String(d.location) : '',
      notes: d.notes ? String(d.notes) : '',
      tags: normalizeTags(d.tags),
      source: 'dated_item',
      raw: d
    }));

  const fromSpecial = specialEvents
    .filter(e => e && String(e.date || '') === dateISO)
    .map(e => ({
      date: dateISO,
      weekday: wk,
      id: e.id ? String(e.id) : '',
      title: e.title ? String(e.title) : 'Special event',
      start_time: e.start_time ? String(e.start_time) : '',
      end_time: e.end_time ? String(e.end_time) : '',
      location: e.location ? String(e.location) : '',
      notes: e.notes ? String(e.notes) : '',
      tags: normalizeTags(e.tags),
      cancels_weekly: !!e.cancels_weekly,
      source: 'special',
      raw: e
    }));

  let combined = fromWeekly.concat(fromDated);
  combined = applyWeeklyExceptions(dateISO, combined, weeklyExceptions);

  // Legacy cancels_weekly behavior for special events.
  const cancelers = fromSpecial.filter(e => e && e.cancels_weekly);
  if (cancelers.length) {
    const cancelsAllDay = cancelers.some(c => !c.start_time || !c.end_time);
    if (cancelsAllDay) {
      combined = combined.filter(it => it.source !== 'weekly_rule');
    } else {
      combined = combined.filter(it => {
        if (it.source !== 'weekly_rule') return true;
        const itS = parseHHMM(it.start_time);
        const itE = parseHHMM(it.end_time);
        for (const c of cancelers) {
          const cS = parseHHMM(c.start_time);
          const cE = parseHHMM(c.end_time);
          if (overlapsRange(itS, itE, cS, cE)) return false;
        }
        return true;
      });
    }
  }

  return sortByTime(combined.concat(fromSpecial));
}

function resolveWeekV2(schedule, anchorDate, which) {
  const monday = weekStartMonday(anchorDate);
  const start = which === 'next' ? addDays(monday, 7) : monday;
  const days = [];
  for (let i = 0; i < 7; i++) {
    const d = addDays(start, i);
    days.push({
      date: formatISODate(d),
      weekday: weekdayKey(d),
      items: resolveDayV2(schedule, d)
    });
  }
  return { week_start: formatISODate(start), days };
}

function todayDate() {
  return startOfDay(new Date());
}

module.exports = { resolveDayV2, resolveWeekV2, todayDate, weekdayKey };
```

### schedule_store.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function loadProfileScheduleFiles(workspaceRoot, profileId) {
  const base = path.join(workspaceRoot, 'schedules', 'profiles', profileId);
  const weeklyPath = path.join(base, 'weekly.json');
  const specialPath = path.join(base, 'special_events.json');
  const termPath = path.join(base, 'term_calendar.json');
  const scheduleV2Path = path.join(base, 'schedule.json');

  const weekly = fs.existsSync(weeklyPath) ? readJson(weeklyPath) : null;
  const special = fs.existsSync(specialPath) ? readJson(specialPath) : null;
  const term = fs.existsSync(termPath) ? readJson(termPath) : null;
  const scheduleV2 = fs.existsSync(scheduleV2Path) ? readJson(scheduleV2Path) : null;

  return { weekly, special, term, scheduleV2, paths: { weeklyPath, specialPath, termPath, scheduleV2Path } };
}

module.exports = { loadProfileScheduleFiles };
```

### schedule_v2_store.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function exists(p) {
  try {
    fs.accessSync(p);
    return true;
  } catch {
    return false;
  }
}

function loadScheduleV2(workspaceRoot, profileId) {
  const base = path.join(workspaceRoot, 'schedules', 'profiles', profileId);
  const schedulePath = path.join(base, 'schedule.json');
  if (!exists(schedulePath)) {
    return { schedule: null, paths: { schedulePath } };
  }
  return { schedule: readJson(schedulePath), paths: { schedulePath } };
}

module.exports = { loadScheduleV2 };
```

### skill_runtime.js

```javascript
async function web_search(_args) {
  throw new Error('web_search runtime is not available in local node tests.');
}

async function web_fetch(_args) {
  throw new Error('web_fetch runtime is not available in local node tests.');
}

module.exports = { web_search, web_fetch };
```

### special_events_upsert.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function writeJsonAtomic(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}-${Date.now()}`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2));
  fs.renameSync(tmp, p);
}

function exists(p) {
  try {
    fs.accessSync(p);
    return true;
  } catch {
    return false;
  }
}

function normalizeId(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '-')
    .replace(/[^a-z0-9\-]/g, '')
    .replace(/\-+/g, '-')
    .replace(/^\-+|\-+$/g, '') || 'event';
}

function ensureStore(store) {
  const out = store && typeof store === 'object' ? store : {};
  if (typeof out.version !== 'number') out.version = 1;
  if (!Array.isArray(out.events)) out.events = [];
  return out;
}

function ensureTBD(s) {
  const v = String(s || '').trim();
  return v || '';
}

function upsertSpecialEvent(workspaceRoot, profileId, event) {
  const base = path.join(workspaceRoot, 'schedules', 'profiles', profileId);
  const specialPath = path.join(base, 'special_events.json');

  const store = exists(specialPath) ? ensureStore(readJson(specialPath)) : ensureStore({ version: 1, profile_id: profileId, events: [] });

  const date = String(event && event.date ? event.date : '').trim();
  if (!date) return { ok: false, error: 'missing_date' };

  const title = String(event && event.title ? event.title : 'Special event');

  const id = event && event.id
    ? String(event.id)
    : `ev-${normalizeId(`${title}-${date}`)}`;

  const next = {
    id,
    date,
    title,
    start_time: ensureTBD(event && event.start_time),
    end_time: ensureTBD(event && event.end_time),
    location: ensureTBD(event && event.location),
    notes: ensureTBD(event && event.notes),
    tags: Array.isArray(event && event.tags) ? event.tags.slice() : [],
    cancels_weekly: !!(event && event.cancels_weekly)
  };

  const idx = store.events.findIndex(e => e && String(e.id) === id);
  if (idx >= 0) store.events[idx] = next;
  else store.events.push(next);

  writeJsonAtomic(specialPath, store);
  return { ok: true, id, path: specialPath };
}

module.exports = { upsertSpecialEvent };
```

### student_timetable_service.js

```javascript
const { loadProfileScheduleFiles } = require('./schedule_store.js');
const { formatISODate, addDays, weekStartMonday, startOfDay } = require('./date_utils.js');
const { resolveDayV2, resolveWeekV2 } = require('./resolver_v2.js');

const DOW_KEYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'];

function weekdayKey(date) {
  const js = date.getDay();
  // JS: 0 Sun .. 6 Sat
  if (js === 0) return 'sun';
  if (js === 1) return 'mon';
  if (js === 2) return 'tue';
  if (js === 3) return 'wed';
  if (js === 4) return 'thu';
  if (js === 5) return 'fri';
  return 'sat';
}

function parseHHMM(s) {
  const m = String(s || '').match(/^(\d{1,2}):(\d{2})$/);
  if (!m) return null;
  const hh = parseInt(m[1], 10);
  const mm = parseInt(m[2], 10);
  if (hh < 0 || hh > 23 || mm < 0 || mm > 59) return null;
  return hh * 60 + mm;
}

function overlapsRange(aStart, aEnd, bStart, bEnd) {
  if (aStart == null || aEnd == null || bStart == null || bEnd == null) return false;
  return Math.max(aStart, bStart) < Math.min(aEnd, bEnd);
}

function weekIndexForDate(startDateISO, date) {
  const anchor = new Date(`${startDateISO}T00:00:00`);
  const aMon = weekStartMonday(anchor);
  const dMon = weekStartMonday(date);
  const diffMs = dMon.getTime() - aMon.getTime();
  const diffDays = Math.round(diffMs / (24 * 60 * 60 * 1000));
  return Math.floor(diffDays / 7);
}

function normalizeWeeklyEvents(weekly, date) {
  if (!weekly) return [];
  const rec = weekly.recurrence || { type: 'every_week' };
  const type = rec.type || 'every_week';
  const key = weekdayKey(date);

  let dayItems = [];

  if (type === 'every_week') {
    const w = weekly.weeks && weekly.weeks.default ? weekly.weeks.default : null;
    dayItems = (w && Array.isArray(w[key])) ? w[key] : [];
  } else if (type === 'biweekly') {
    const startDate = rec.start_date;
    if (!startDate) return [];
    const idx = weekIndexForDate(startDate, date);
    const which = (idx % 2 === 0) ? 'week_a' : 'week_b';
    const w = weekly.weeks && weekly.weeks[which] ? weekly.weeks[which] : null;
    dayItems = (w && Array.isArray(w[key])) ? w[key] : [];
  } else {
    return [];
  }

  const out = [];
  for (const it of dayItems) {
    out.push({
      date: formatISODate(date),
      weekday: key,
      title: it && it.title ? String(it.title) : '',
      start_time: it && it.start_time ? String(it.start_time) : '',
      end_time: it && it.end_time ? String(it.end_time) : '',
      location: it && it.location ? String(it.location) : '',
      notes: it && it.notes ? String(it.notes) : '',
      source: 'weekly',
      raw: it
    });
  }
  return out;
}

function specialEventsOnDate(special, date) {
  if (!special) return [];
  const target = formatISODate(date);
  const events = Array.isArray(special.events) ? special.events : [];
  const out = [];
  for (const ev of events) {
    if (!ev || String(ev.date || '') !== target) continue;
    out.push({
      date: target,
      weekday: weekdayKey(date),
      id: ev.id ? String(ev.id) : '',
      title: ev.title ? String(ev.title) : 'Special event',
      start_time: ev.start_time ? String(ev.start_time) : '',
      end_time: ev.end_time ? String(ev.end_time) : '',
      location: ev.location ? String(ev.location) : '',
      notes: ev.notes ? String(ev.notes) : '',
      tags: Array.isArray(ev.tags) ? ev.tags.slice() : [],
      cancels_weekly: !!ev.cancels_weekly,
      source: 'special',
      raw: ev
    });
  }
  return out;
}

function applyCancelsWeekly(weeklyItems, specialItems) {
  const cancelers = specialItems.filter(e => e && e.cancels_weekly);
  if (!cancelers.length) return weeklyItems;

  // v1: if cancel event has no times, cancel all weekly items for that day.
  const cancelsAllDay = cancelers.some(c => !c.start_time || !c.end_time);
  if (cancelsAllDay) return [];

  return weeklyItems.filter(w => {
    const wS = parseHHMM(w.start_time);
    const wE = parseHHMM(w.end_time);
    for (const c of cancelers) {
      const cS = parseHHMM(c.start_time);
      const cE = parseHHMM(c.end_time);
      if (overlapsRange(wS, wE, cS, cE)) return false;
    }
    return true;
  });
}

function sortByTime(items) {
  return items.slice().sort((a, b) => {
    const am = parseHHMM(a.start_time);
    const bm = parseHHMM(b.start_time);
    if (am == null && bm == null) return String(a.title).localeCompare(String(b.title));
    if (am == null) return 1;
    if (bm == null) return -1;
    if (am !== bm) return am - bm;
    return String(a.title).localeCompare(String(b.title));
  });
}

function dayScheduleForProfile(workspaceRoot, profileId, date) {
  const { weekly, special, scheduleV2 } = loadProfileScheduleFiles(workspaceRoot, profileId);
  if (scheduleV2 && scheduleV2.version === 2) {
    return resolveDayV2(scheduleV2, date);
  }

  const weeklyItems = normalizeWeeklyEvents(weekly, date);
  const specialItems = specialEventsOnDate(special, date);
  const keptWeekly = applyCancelsWeekly(weeklyItems, specialItems);
  return sortByTime(keptWeekly.concat(specialItems));
}

function weekScheduleForProfile(workspaceRoot, profileId, anchorDate, which) {
  const { scheduleV2 } = loadProfileScheduleFiles(workspaceRoot, profileId);
  if (scheduleV2 && scheduleV2.version === 2) {
    return resolveWeekV2(scheduleV2, anchorDate, which);
  }

  const monday = weekStartMonday(anchorDate);
  const start = which === 'next' ? addDays(monday, 7) : monday;
  const days = [];
  for (let i = 0; i < 7; i++) {
    const d = addDays(start, i);
    days.push({ date: formatISODate(d), weekday: weekdayKey(d), items: dayScheduleForProfile(workspaceRoot, profileId, d) });
  }
  return { week_start: formatISODate(start), days };
}

function todayDate() {
  return startOfDay(new Date());
}

module.exports = {
  dayScheduleForProfile,
  weekScheduleForProfile,
  todayDate,
  weekdayKey
};
```

### tests/student_timetable.test.js

```javascript
const assert = require('assert');
const fs = require('fs');
const path = require('path');

const { loadProfilesRegistry, resolveProfile } = require('../profiles_registry.js');
const { dayScheduleForProfile } = require('../student_timetable_service.js');
const { migrateV2 } = require('../migrate_v2.js');
const { resolveDayV2 } = require('../resolver_v2.js');

function withTempDir(fn) {
  const tmpBase = fs.mkdtempSync(path.join(require('os').tmpdir(), 'student-timetable-'));
  try {
    return fn(tmpBase);
  } finally {
    fs.rmSync(tmpBase, { recursive: true, force: true });
  }
}

function writeJson(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, JSON.stringify(obj, null, 2));
}

(function testProfileResolutionOrderAndAmbiguity() {
  const registry = {
    version: 1,
    dataRoot: 'schedules/profiles',
    profiles: [
      { profile_id: 'kai', type: 'child', display_name: 'Kai', aliases: ['kk'] },
      { profile_id: 'p2', type: 'child', display_name: 'kai', aliases: [] }
    ]
  };

  // exact profile_id wins over display_name
  const r1 = resolveProfile(registry, 'kai', { allowDefaultToSelf: false });
  assert.equal(r1.ok, true);
  assert.equal(r1.profile.profile_id, 'kai');

  // ambiguous: "kai" matches profile_id of first profile; should still resolve
  const r2 = resolveProfile(registry, 'kai ', { allowDefaultToSelf: false });
  assert.equal(r2.ok, true);
})();

(function testGenericAliasForcesClarification() {
  const registry = {
    version: 1,
    dataRoot: 'schedules/profiles',
    profiles: [{ profile_id: 'aidan', type: 'child', display_name: 'Aidan', aliases: ['kid'] }]
  };

  const r = resolveProfile(registry, 'kid', { allowDefaultToSelf: false });
  assert.equal(r.ok, false);
  assert.equal(r.reason, 'generic_alias');
})();

(function testDefaultToSelfOnlyWhenConfigured() {
  const regNoSelf = { version: 1, dataRoot: 'schedules/profiles', profiles: [{ profile_id: 'a', type: 'child', display_name: 'A', aliases: [] }] };
  const r1 = resolveProfile(regNoSelf, null, { allowDefaultToSelf: true });
  assert.equal(r1.ok, false);

  const regSelf = { version: 1, dataRoot: 'schedules/profiles', profiles: [{ profile_id: 'me', type: 'self', display_name: 'Me', aliases: [] }] };
  const r2 = resolveProfile(regSelf, null, { allowDefaultToSelf: true });
  assert.equal(r2.ok, true);
  assert.equal(r2.profile.type, 'self');
})();

(function testDayScheduleWeeklyPlusSpecialAndCancelsWeekly() {
  withTempDir((ws) => {
    fs.mkdirSync(path.join(ws, 'skills'), { recursive: true });

    writeJson(path.join(ws, 'schedules/profiles/registry.json'), {
      version: 1,
      dataRoot: 'schedules/profiles',
      profiles: [{ profile_id: 'zian', type: 'self', display_name: 'Zian', aliases: ['z'] }]
    });

    writeJson(path.join(ws, 'schedules/profiles/zian/weekly.json'), {
      version: 1,
      profile_id: 'zian',
      recurrence: { type: 'every_week' },
      timezone: 'Asia/Singapore',
      weeks: {
        default: {
          mon: [{ title: 'Math', start_time: '09:00', end_time: '10:00', location: '', notes: '' }],
          tue: [], wed: [], thu: [], fri: [], sat: [], sun: []
        }
      }
    });

    writeJson(path.join(ws, 'schedules/profiles/zian/special_events.json'), {
      version: 1,
      profile_id: 'zian',
      events: [{ id: 'c', date: '2026-02-16', title: 'Holiday', cancels_weekly: true }]
    });

    const items = dayScheduleForProfile(ws, 'zian', new Date('2026-02-16T00:00:00'));
    assert.equal(items.some(i => i.title === 'Math'), false);
    assert.equal(items.some(i => i.title === 'Holiday'), true);
  });
})();

(function testMigrateV2AddsGlobalWakeKeywordsAndBaseInfo() {
  withTempDir((ws) => {
    writeJson(path.join(ws, 'schedules/profiles/registry.json'), {
      version: 1,
      dataRoot: 'schedules/profiles',
      profiles: [{ profile_id: 'z', type: 'child', display_name: 'Z', aliases: [] }]
    });

    const report = migrateV2(ws, { dryRun: false });
    assert.equal(typeof report.changed, 'boolean');

    const reg2 = JSON.parse(fs.readFileSync(path.join(ws, 'schedules/profiles/registry.json'), 'utf8'));
    assert.equal(!!reg2.global, true);
    assert.equal(Array.isArray(reg2.global.wake_keywords), true);
    assert.equal(!!reg2.profiles[0].base_info, true);
  });
})();

(function testResolverV2WeeklyRuleWithEffectiveDatesAndExceptionCancel() {
  const schedule = {
    version: 2,
    profile_id: 'p',
    timezone: 'Asia/Singapore',
    rules: {
      weekly_rules: [
        {
          id: 'wr1',
          weekday: 'mon',
          start_time: '09:00',
          end_time: '10:00',
          title: 'Math',
          effective_from: '2026-01-01',
          effective_to: '2026-03-31',
          tags: ['math']
        }
      ],
      dated_items: [],
      weekly_exceptions: [
        {
          id: 'wx1',
          date: '2026-02-23',
          kind: 'cancel',
          targets: { rule_ids: ['wr1'], time_windows: [] }
        }
      ]
    },
    special_events: []
  };

  const d1 = resolveDayV2(schedule, new Date('2026-02-16T00:00:00'));
  assert.equal(d1.some(i => i.title === 'Math'), true);

  const d2 = resolveDayV2(schedule, new Date('2026-02-23T00:00:00'));
  assert.equal(d2.some(i => i.title === 'Math'), false);

  const d3 = resolveDayV2(schedule, new Date('2026-04-06T00:00:00'));
  assert.equal(d3.some(i => i.title === 'Math'), false);
})();

console.log('student-timetable tests: OK');
```

### timezone_infer.js

```javascript
const CITY_TZ = {
  sg: {
    singapore: 'Asia/Singapore'
  },
  cn: {
    beijing: 'Asia/Shanghai',
    shanghai: 'Asia/Shanghai',
    guangzhou: 'Asia/Shanghai',
    shenzhen: 'Asia/Shanghai',
    chengdu: 'Asia/Shanghai',
    hangzhou: 'Asia/Shanghai',
    wuhan: 'Asia/Shanghai',
    nanjing: 'Asia/Shanghai',
    tianjin: 'Asia/Shanghai',
    chongqing: 'Asia/Shanghai',
    xian: 'Asia/Shanghai',
    suzhou: 'Asia/Shanghai',
    xiamen: 'Asia/Shanghai',
    ningbo: 'Asia/Shanghai',
    qingdao: 'Asia/Shanghai'
  }
};

const COUNTRY_DEFAULT_TZ = {
  sg: 'Asia/Singapore',
  singapore: 'Asia/Singapore',
  cn: 'Asia/Shanghai',
  china: 'Asia/Shanghai'
};

function normalizeToken(s) {
  return String(s || '').trim().toLowerCase().replace(/\s+/g, ' ');
}

function normalizeCountry(s) {
  const c = normalizeToken(s);
  if (c === 'sg' || c === 'singapore') return 'sg';
  if (c === 'cn' || c === 'china' || c === 'prc' || c === 'people\'s republic of china') return 'cn';
  return c;
}

function normalizeCityKey(city) {
  return normalizeToken(city).replace(/[^a-z0-9 ]/g, '');
}

function isValidTimeZone(tz) {
  try {
    Intl.DateTimeFormat('en-US', { timeZone: tz });
    return true;
  } catch {
    return false;
  }
}

function inferTimezone(country, city, overrideTimezone) {
  const override = String(overrideTimezone || '').trim();
  if (override) {
    if (isValidTimeZone(override)) {
      return { timezone: override, source: 'override', confidence: 'exact' };
    }
    return { timezone: null, source: 'override_invalid', confidence: 'none' };
  }

  const c = normalizeCountry(country);
  const cityKey = normalizeCityKey(city);
  if (CITY_TZ[c] && CITY_TZ[c][cityKey]) {
    return { timezone: CITY_TZ[c][cityKey], source: 'country_city', confidence: 'exact' };
  }

  if (COUNTRY_DEFAULT_TZ[c]) {
    return { timezone: COUNTRY_DEFAULT_TZ[c], source: 'country_default', confidence: 'default' };
  }

  return { timezone: 'UTC', source: 'safe_default', confidence: 'fallback' };
}

module.exports = { inferTimezone, isValidTimeZone, normalizeCountry };
```

### tool.js

```javascript
const { resolveWorkspaceRoot } = require('./workspace_root.js');
const { loadProfilesRegistry, resolveProfile, clarifyProfileMessage } = require('./profiles_registry.js');
const { dayScheduleForProfile, weekScheduleForProfile, todayDate } = require('./student_timetable_service.js');
const { addDays } = require('./date_utils.js');
const { loadWakeKeywords, matchesWakeKeyword } = require('./wake_keywords.js');

function parseIntent(input) {
  const s = String(input || '').toLowerCase();
  if (s.includes('tomorrow') || s.includes('明天')) return 'tomorrow';
  if (s.includes('today') || s.includes('今天')) return 'today';
  if (s.includes('next week') || s.includes('下周')) return 'next_week';
  if (s.includes('this week') || s.includes('本周') || s.includes('这周')) return 'this_week';
  return 'today';
}

function extractProfileIdent(input) {
  const m = String(input || '').match(/--profile\s+([^\s]+)/i);
  if (m) return m[1];
  return null;
}

function renderDay(items) {
  if (!items.length) {
    return '(no items)';
  }
  return items.map(it => {
    const time = it.start_time ? `${it.start_time}-${it.end_time || ''}`.replace(/-$/, '') : 'TBD';
    const notes = it.notes ? ` | ${it.notes}` : '';
    return `${time} | ${it.title}${notes}`;
  }).join('\n');
}

async function run(input) {
  const workspaceRoot = resolveWorkspaceRoot();
  const wakeKeywords = loadWakeKeywords(workspaceRoot);
  const wakeMatched = matchesWakeKeyword(input, wakeKeywords);

  const registry = loadProfilesRegistry(workspaceRoot);

  const ident = extractProfileIdent(input);
  const resolved = resolveProfile(registry, ident, { allowDefaultToSelf: true });
  if (!resolved.ok) {
    resolved.input = ident;
    return { ok: false, message: clarifyProfileMessage(resolved) };
  }

  const profile = resolved.profile;
  const intent = parseIntent(input);

  if (wakeMatched && intent === 'today') {
    // Wake keyword matched but no specific intent; default to today's schedule.
  }
  const today = todayDate();

  if (intent === 'today') {
    const items = dayScheduleForProfile(workspaceRoot, profile.profile_id, today);
    const wakeNote = wakeMatched ? ` (wake matched)` : '';
    return { ok: true, message: `${profile.display_name || profile.profile_id}${wakeNote} today\n${renderDay(items)}` };
  }

  if (intent === 'tomorrow') {
    const d = addDays(today, 1);
    const items = dayScheduleForProfile(workspaceRoot, profile.profile_id, d);
    return { ok: true, message: `${profile.display_name || profile.profile_id} tomorrow\n${renderDay(items)}` };
  }

  if (intent === 'this_week' || intent === 'next_week') {
    const which = intent === 'next_week' ? 'next' : 'this';
    const wk = weekScheduleForProfile(workspaceRoot, profile.profile_id, today, which);
    const lines = [];
    lines.push(`${profile.display_name || profile.profile_id} ${intent} (week of ${wk.week_start})`);
    for (const day of wk.days) {
      lines.push('');
      lines.push(`${day.weekday} ${day.date}`);
      lines.push(renderDay(day.items));
    }
    return { ok: true, message: lines.join('\n') };
  }

  return { ok: false, message: 'Unsupported request.' };
}

module.exports = { run };
```

### wake_cli.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function writeJsonAtomic(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const tmp = `${p}.tmp-${process.pid}-${Date.now()}`;
  fs.writeFileSync(tmp, JSON.stringify(obj, null, 2));
  fs.renameSync(tmp, p);
}

function normalizeToken(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, ' ');
}

function registryPathFor(workspaceRoot) {
  return path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');
}

function ensureRegistry(workspaceRoot) {
  const p = registryPathFor(workspaceRoot);
  if (!fs.existsSync(p)) {
    return { version: 1, dataRoot: 'schedules/profiles', profiles: [], global: { wake_keywords: [] }, _path: p };
  }

  let data;
  try {
    data = readJson(p);
  } catch {
    return { version: 1, dataRoot: 'schedules/profiles', profiles: [], global: { wake_keywords: [] }, _path: p };
  }

  const out = data && typeof data === 'object' ? data : {};
  out.version = typeof out.version === 'number' ? out.version : 1;
  out.dataRoot = out.dataRoot ? String(out.dataRoot) : 'schedules/profiles';
  out.profiles = Array.isArray(out.profiles) ? out.profiles : [];
  out.global = out.global && typeof out.global === 'object' ? out.global : {};
  if (!Array.isArray(out.global.wake_keywords)) out.global.wake_keywords = [];
  out._path = p;
  return out;
}

function listWakeKeywords(workspaceRoot) {
  const reg = ensureRegistry(workspaceRoot);
  return (reg.global.wake_keywords || []).map(k => normalizeToken(k)).filter(Boolean);
}

function addWakeKeyword(workspaceRoot, keyword) {
  const kw = normalizeToken(keyword);
  if (!kw) return { ok: false, error: 'empty_keyword' };

  const reg = ensureRegistry(workspaceRoot);

  const existing = (reg.global.wake_keywords || []).map(k => normalizeToken(k)).filter(Boolean);
  if (existing.includes(kw)) return { ok: true, keyword: kw, already: true };

  reg.global.wake_keywords.push(kw);
  writeJsonAtomic(reg._path, reg);
  return { ok: true, keyword: kw, already: false };
}

module.exports = { listWakeKeywords, addWakeKeyword };
```

### wake_keywords.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function normalizeToken(s) {
  return String(s || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, ' ');
}

function loadWakeKeywords(workspaceRoot) {
  const registryPath = path.join(workspaceRoot, 'schedules', 'profiles', 'registry.json');
  if (!fs.existsSync(registryPath)) return [];

  let data;
  try {
    data = readJson(registryPath);
  } catch {
    return [];
  }

  const raw = data && data.global && Array.isArray(data.global.wake_keywords)
    ? data.global.wake_keywords
    : [];

  const out = [];
  for (const kw of raw) {
    const n = normalizeToken(kw);
    if (!n) continue;
    if (!out.includes(n)) out.push(n);
  }
  return out;
}

function matchesWakeKeyword(message, wakeKeywords) {
  const s = normalizeToken(message);
  if (!s) return false;
  const kws = Array.isArray(wakeKeywords) ? wakeKeywords : [];
  for (const kw of kws) {
    const k = normalizeToken(kw);
    if (!k) continue;
    if (s.includes(k)) return true;
  }
  return false;
}

module.exports = { loadWakeKeywords, matchesWakeKeyword };
```

### workspace_root.js

```javascript
const fs = require('fs');
const path = require('path');

function fileExists(p) {
  try {
    fs.accessSync(p, fs.constants.F_OK);
    return true;
  } catch (_) {
    return false;
  }
}

function resolveWorkspaceRoot() {
  const envRoot = process.env.OPENCLAW_WORKSPACE;
  if (envRoot && fileExists(envRoot)) {
    return path.resolve(envRoot);
  }

  let cur = process.cwd();
  while (true) {
    const skillsDir = path.join(cur, 'skills');
    const schedulesDir = path.join(cur, 'schedules');
    if (fileExists(skillsDir) && fileExists(schedulesDir)) {
      return cur;
    }

    const parent = path.dirname(cur);
    if (parent === cur) {
      break;
    }
    cur = parent;
  }

  return process.cwd();
}

module.exports = { resolveWorkspaceRoot };
```

