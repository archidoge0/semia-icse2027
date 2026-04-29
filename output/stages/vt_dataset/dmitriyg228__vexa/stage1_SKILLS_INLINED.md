---
name: vexa
description: "Send Vexa bots to meetings and operate transcript workflows end-to-end (during and after meetings): parse meeting links, request/stop bots, read live/final transcripts, create basic meeting reports, set webhook delivery, and enrich meeting metadata. Use when a user drops a Google Meet/Teams link, asks to auto-join meetings from calendar events, or needs transcript retrieval/summarization/knowledge updates from Vexa. After a meeting ends, create a report with meeting info, transcript, and placeholders for summary/decisions/action items. Treat transcript purge (meeting delete) as destructive and require explicit confirmation."
---

## Chat-oriented interactions

Speak **directly to the user** as in a natural chat. Do not output internal reasoning, plan summaries, or procedural notes ("I need to...", "According to the skill...", "I will inform..."). Reply with only what you would say to the user — conversational, warm, and to the point.

Use the bundled CLI:
- `node skills/vexa/scripts/vexa.mjs ...`
- `node skills/vexa/scripts/onboard.mjs ...`
- `node skills/vexa/scripts/ingest.mjs ...`
- `node skills/vexa/scripts/audit.mjs`

## Environment

Set for the OpenClaw process (or shell):
- `VEXA_API_KEY` (required)
- `VEXA_BASE_URL` (optional, default `https://api.cloud.vexa.ai`)

## Secrets-first check (before any onboarding)

**Always check first:** `node skills/vexa/scripts/onboard.mjs --check-secrets`

- If output is `{"secrets_ok": true}` → secrets exist. Skip onboarding. Use normal flows.
- If output is `{"secrets_ok": false}` → run onboarding. Load `references/onboarding-flow.md`.

**Webhook — proactive setup:** Whenever secrets exist and you're working with Vexa, run `node skills/vexa/scripts/onboard.mjs --check-webhook`. If `webhook_configured` is false, advise adding the vexa mapping (see `references/webhook-setup.md`). For onboarding-only details (webhook requirements, pipeline validation, mock webhook), load `references/onboarding-flow.md`.

**When secrets are missing:** Ask them to get their key from https://vexa.ai/dashboard/api-keys and paste it in chat — you write it to `skills/vexa/secrets/vexa.env`. Alternatively, share the path and format so they can add it manually (better for security if they prefer not to paste the key).

**Secrets location:** `skills/vexa/secrets/` holds `vexa.env` (API key) and `vexa-state.json`. This dir is gitignored. When publishing the skill to ClawHub, ensure `secrets/` is excluded.

Non-interactive (for scripting): `onboard.mjs --api_key <key> --persist yes --meeting_url "<url>" --language en --wait_seconds 60 --poll_every_seconds 10`

## Quick workflows

### 1) User drops a meeting link → send bot

- After successfully sending the bot, **proactively** run `--check-webhook`. If not configured, offer to set it up so finished meetings auto-trigger reports.
- Parse/normalize link (or pass explicit ID):
  - `node skills/vexa/scripts/vexa.mjs parse:meeting-url --meeting_url "https://meet.google.com/abc-defg-hij"`
- Start bot directly from URL:
  - `node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "https://meet.google.com/abc-defg-hij" --bot_name "Claw" --language en`
  - `node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "https://teams.live.com/meet/9387167464734?p=qxJanYOcdjN4d6UlGa" --bot_name "Claw" --language en`

### 2) Start bot from calendar meeting links

If a calendar tool/skill is available (for example `gog`):
1. Fetch upcoming events.
2. Extract meeting links (Google Meet/Teams).
3. For each selected event, call `bots:start --meeting_url ...`.
4. Optionally save event title into Vexa metadata:
   - `meetings:update --name "<calendar title>" --notes "source: calendar"`

### 3) Read transcript during meeting or after meeting

- Poll current transcript:
  - `node skills/vexa/scripts/vexa.mjs transcripts:get --platform google_meet --native_meeting_id abc-defg-hij`
- For near real-time streaming, use Vexa WebSocket API (see `references/user-api-guide-notes.md` for endpoints and notes).
- After transcript is available, summarize and store key updates.

### 4) Stop bot

- `node skills/vexa/scripts/vexa.mjs bots:stop --meeting_url "<url>"`

### 5) Create meeting report (after meeting finished)

After stopping the bot (or once the meeting has ended and transcript is finalized), create a basic meeting report:

- `node skills/vexa/scripts/vexa.mjs report --meeting_url "https://meet.google.com/abc-defg-hij"`
- or `node skills/vexa/scripts/ingest.mjs --meeting_url "<url>"`

Writes to `memory/meetings/YYYY-MM-DD-<slug>.md` with: meeting info, summary placeholders, key decisions, action items, and full transcript.

## Core commands

- Bot status:
  - `node skills/vexa/scripts/vexa.mjs bots:status`
- Request bot (explicit fields):
  - `node skills/vexa/scripts/vexa.mjs bots:start --platform google_meet --native_meeting_id abc-defg-hij --bot_name "Claw" --language en`
- Update active bot language:
  - `node skills/vexa/scripts/vexa.mjs bots:config:update --platform google_meet --native_meeting_id abc-defg-hij --language es`
- List meetings:
  - `node skills/vexa/scripts/vexa.mjs meetings:list`
- Update metadata (title/participants/languages/notes):
  - `node skills/vexa/scripts/vexa.mjs meetings:update --platform google_meet --native_meeting_id abc-defg-hij --name "Weekly Product Sync" --participants "Alice,Bob" --languages "en" --notes "Action items captured"`
- Generate share URL:
  - `node skills/vexa/scripts/vexa.mjs transcripts:share --platform google_meet --native_meeting_id abc-defg-hij --ttl_seconds 3600`
- Set Vexa user webhook URL:
  - `node skills/vexa/scripts/vexa.mjs user:webhook:set --webhook_url https://your-public-url/hooks/vexa`

## Webhook (meeting finished → report)

When Vexa sends a "meeting finished" webhook, the transform (`scripts/vexa-transform.mjs`) instructs the agent to create a report. See `references/webhook-setup.md` for hooks mapping config. Requires `hooks.transformsDir` = workspace root and `transform.module` = `skills/vexa/scripts/vexa-transform.mjs`.

## OpenClaw ingestion helpers

- Create basic meeting report (meeting info, transcript, placeholders for summary/decisions/actions):
  - `node skills/vexa/scripts/vexa.mjs report --meeting_url "<url>"`
  - `node skills/vexa/scripts/ingest.mjs --meeting_url "<url>"` (or `--platform` + `--native_meeting_id`)
- Audit meetings for likely test calls / cleanup candidates:
  - `node skills/vexa/scripts/audit.mjs`

## Platform rules

- Supported: `google_meet`, `teams`
- Teams `native_meeting_id` must be numeric ID only.
- Teams bot join requires passcode (from `?p=` in Teams URL).

## Deletion safety (strict)

`DELETE /meetings/{platform}/{native_meeting_id}` purges transcripts and anonymizes data.

Rules:
1. Never call delete without explicit user request for that exact meeting.
2. Verify `platform` + `native_meeting_id` first.
3. Prefer non-destructive cleanup (`meetings:update`) whenever possible.
4. Require guard flag:
   - `node skills/vexa/scripts/vexa.mjs meetings:delete --platform google_meet --native_meeting_id abc-defg-hij --confirm DELETE`

## [Additional Markdown]

### references/onboarding-flow.md

# Vexa onboarding flow

Load this file **only when** `node skills/vexa/scripts/onboard.mjs --check-secrets` returns `{"secrets_ok": false}`. If secrets exist, skip onboarding entirely.

## Important: you do the setup, not the user

- **Never** ask the user to run scripts or edit files. You (the assistant) handle file creation.
- **Primary flow:** Ask the user to paste the API key in chat → you write it to `skills/vexa/secrets/vexa.env` (mode 600).
- **Alternative (security):** If the user prefers not to paste the key in chat, share the path and format: `skills/vexa/secrets/vexa.env` with content `export VEXA_API_KEY='<their_key>'` — they add it manually.

**Chat tone:** Reply as in a natural conversation. Do not output internal reasoning or meta-commentary ("I need to ask...", "According to..."). Speak directly to the user.

## Flow (conversational)

### 1. Get API key

Ask the user to get their API key from **https://vexa.ai/dashboard/api-keys** (include this link when asking). Then they paste it in chat and you save it.

### 2. Set it up immediately (you do it)

When the user provides the key in chat, **you** write it to `skills/vexa/secrets/vexa.env` (mode 600). No confirmation — do it right away. Do not ask the user to run `onboard.mjs` or edit files.

Then ask: **"Do you want to test it right now with a meeting? If yes, paste a Google Meet or Teams link. Quick option: create one instantly at https://meet.new"**

Use the full URL **https://meet.new** (not plain "meet.new") so it renders as a clickable link in chat.

If **no** → do step 8 (webhook), then explain they can run `source skills/vexa/secrets/vexa.env` before vexa commands, and stop.

If **yes** → ensure the shell has the key (e.g. `source skills/vexa/secrets/vexa.env`) and continue.

### 3. Create a test meeting

Ask the user to create a Google Meet or MS Teams meeting. Suggest the simplest way:

- **Google Meet:** Open **https://meet.new** in the browser — it creates a new meeting instantly. Copy the meeting URL.
- **MS Teams:** Use the Teams app to start a new meeting and copy the meeting URL.

Have the user paste the meeting URL.

### 4. Start the bot

Run:
```bash
node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "<pasted_url>" --bot_name "Claw" --language en
```

Ensure `VEXA_API_KEY` is set (from env or `source skills/vexa/secrets/vexa.env`).

### 5. Test the transcript

Ask the user to **talk for a bit** (e.g. say their name and what they’re testing). Wait a short while, then fetch the transcript:

```bash
node skills/vexa/scripts/vexa.mjs transcripts:get --meeting_url "<same_url>"
```

Summarize what was transcribed so you both confirm it’s working.

### 6. Stop the bot

Always stop the bot when done. Hanging bots are bad practice:

```bash
node skills/vexa/scripts/vexa.mjs bots:stop --meeting_url "<same_url>"
```

Then do step 8 (webhook).

### 7. Key persistence

The key was saved in step 2. No further action needed.

### 8. Webhook (meeting finished → report) — **proactive**

**Always** check and offer webhook setup so that when a Vexa bot finishes a meeting, OpenClaw automatically receives the notification and creates the report. Do not wait for the user to ask.

**First check** if webhook is already configured:

```bash
node skills/vexa/scripts/onboard.mjs --check-webhook
```

- If output is `{"webhook_configured": true}` → hooks mapping exists. Still run step 9 (validate pipeline).
- If `{"webhook_configured": false}` → advise: *"I can set up the webhook so finished meetings auto-trigger reports. Want me to add it?"* Then **you** try to add the vexa webhook config to `openclaw.json`:
  - Set `hooks.transformsDir` to the workspace root (path to the workspace directory).
  - Add the vexa mapping under `hooks.mappings` — see `references/webhook-setup.md` for the exact JSON.

**If you cannot write to openclaw.json** (e.g. file not exposed, no write access): Tell the user that the webhook is **not** set up and that they need to add it manually — share `references/webhook-setup.md` and the exact JSON to add.

**If webhook config is added successfully:** Tell the user the hooks mapping is ready. **Webhook can only be set when the user has a public URL** — Vexa rejects internal URLs (localhost). Run `user:webhook:set` only if the user has a reachable public domain (e.g. cloudflared tunnel):

```bash
node skills/vexa/scripts/vexa.mjs user:webhook:set --webhook_url https://their-public-url/hooks/vexa
```

**Be explicit:** If the user has no public URL or the tunnel is not running, say: *"The webhook can't be set until you have a public URL reachable from the internet (e.g. via cloudflared). Until then, create reports manually with `vexa.mjs report`."* Point them to `references/webhook-setup.md` — section "Publishing the webhook (cloudflared tunnel)" — for steps to run the tunnel and set the Vexa URL.

### 9. Validate pipeline (after bot stopped)

**Proactively** run this to confirm the meeting finalized and a report was created:

```bash
node skills/vexa/scripts/onboard.mjs --validate-webhook --meeting_url "<same_url>"
```

This waits for the meeting to reach "completed" in Vexa (up to ~2 min), creates the report via ingest, and outputs `{"ok": true, "report_file": "..."}`. **If the real webhook was not received** (no public URL / tunnel down), it sends a **mock webhook** to the local hooks endpoint — this validates only the **local pipeline** (transform + report), not webhook delivery from Vexa. **Important (onboarding only):** Tell the user what to expect: *"Report created at [path]. The webhook needs a public URL (e.g. cloudflared) to work — until you have that, I'll create reports manually when you ask."* This sets expectations so the user knows why auto-reports may not fire.

### references/user-api-guide-notes.md

# Vexa API reference notes (repo research)

Primary docs reviewed:
- `docs/user_api_guide.md`
- `docs/websocket.md`
- `README.md`

## Auth + base URL

- Header: `X-API-Key: <key>`
- Hosted base URL: `https://api.cloud.vexa.ai`
- Self-hosted base URL: your Vexa deployment URL

## REST endpoints used by this skill

- `POST /bots` — request bot (`platform`, `native_meeting_id`, optional `language`, `bot_name`; Teams also needs `passcode`)
- `GET /bots/status` — list running bots
- `PUT /bots/{platform}/{native_meeting_id}/config` — update active bot config (e.g., language)
- `DELETE /bots/{platform}/{native_meeting_id}` — stop bot
- `GET /transcripts/{platform}/{native_meeting_id}` — transcript (during or after meeting)
- `POST /transcripts/{platform}/{native_meeting_id}/share` — temporary share URL
- `GET /meetings` — meeting history
- `PATCH /meetings/{platform}/{native_meeting_id}` — update metadata (`data.name`, `data.participants`, `data.languages`, `data.notes`)
- `DELETE /meetings/{platform}/{native_meeting_id}` — purge transcript + anonymize finalized meeting only
- `PUT /user/webhook` — set user webhook URL

## Meeting ID normalization

- Google Meet: code like `abc-defg-hij`
- Teams: numeric meeting ID from `/meet/<id>` and passcode from `?p=...`

## Real-time transcripts

- For low-latency updates, connect to `/ws` with the same API key header.
- Subscribe payload:
  - `{ "action": "subscribe", "meetings": [{ "platform": "google_meet", "native_id": "abc-defg-hij" }] }`
- Main stream event to process: `transcript.mutable`
- Recommended flow from docs:
  1. Bootstrap from REST transcript endpoint.
  2. Merge WebSocket segments by `absolute_start_time`.
  3. Prefer latest `updated_at` when segment versions conflict.

## Safety

- Treat `DELETE /meetings/...` as destructive.
- Require explicit user confirmation for exact meeting identity.
- If delete returns `409`, the meeting is not finalized yet.

### references/webhook-setup.md

# Vexa webhook setup (meeting finished → report)

When a meeting finishes, Vexa can POST to your OpenClaw hooks endpoint. The bundled transform processes the webhook and triggers creation of a basic meeting report.

## Setup

1. **Set Vexa webhook URL** (points to your public OpenClaw hooks endpoint):

   `node skills/vexa/scripts/vexa.mjs user:webhook:set --webhook_url https://your-domain/hooks/vexa`

2. **Add hooks mapping** in `openclaw.json` (under `hooks.mappings`):

   ```json
   {
     "id": "vexa",
     "match": { "path": "vexa" },
     "action": "agent",
     "wakeMode": "now",
     "name": "Vexa meeting report",
     "transform": {
       "module": "skills/vexa/scripts/vexa-transform.mjs"
     }
   }
   ```

3. **Set transformsDir** to your workspace root so the transform path resolves:

   ```json
   "hooks": {
     "transformsDir": "/path/to/your/workspace",
     "mappings": [ ... ]
   }
   ```

## Behavior

- The transform runs when a webhook is received at `POST /hooks/vexa`.
- It processes only "meeting finished" events (skips in-progress, heartbeats).
- On meeting finished: injects a message instructing the agent to run `vexa.mjs report` and enrich the output (summary, entities).
- The transform lives inside the skill (`scripts/vexa-transform.mjs`) so it packs with the skill for ClawHub.

## Webhook requires a public domain

The webhook **cannot be set** without a public URL — Vexa rejects internal URLs (e.g. localhost). The webhook **cannot be validated** end-to-end without a reachable public domain; Vexa must POST to it. If there is no public URL or the tunnel (e.g. cloudflared) is not running, **Claw should be explicit**: *"The webhook can't be set until you have a public URL reachable from the internet. Until then, create reports manually with `vexa.mjs report`."*

## Publishing the webhook (cloudflared tunnel)

To make the webhook reachable, run a cloudflared tunnel pointing at the OpenClaw gateway (port 18789):

1. **Ensure OpenClaw gateway is running** (it serves hooks on 127.0.0.1:18789).

2. **Ensure cloudflared credentials exist** at `~/.cloudflared/<tunnel-id>.json`. If not:
   - `cloudflared tunnel login`
   - `cloudflared tunnel create openclaw-hooks` (or use an existing tunnel)

3. **Run the tunnel** (from workspace root):
   ```bash
   cloudflared tunnel --config cloudflared-config.yml run
   ```
   Config example (`cloudflared-config.yml`):
   ```yaml
   tunnel: <your-tunnel-id>
   credentials-file: ~/.cloudflared/<tunnel-id>.json
   ingress:
     - hostname: openclaw-hooks.vexa.ai
       service: http://127.0.0.1:18789
     - service: http_status:404
   ```

4. **Ensure DNS**: In Cloudflare, add a CNAME for `openclaw-hooks.vexa.ai` → `<tunnel-id>.cfargotunnel.com`.

5. **Set the Vexa webhook URL** (public hostname from your tunnel):
   ```bash
   node skills/vexa/scripts/vexa.mjs user:webhook:set --webhook_url https://openclaw-hooks.vexa.ai/hooks/vexa
   ```

## Mock webhook for local pipeline only

During `--validate-webhook`, if the real webhook was not received (no public URL / tunnel down), the script sends a **mock webhook** to `http://127.0.0.1:<gateway.port>/hooks/vexa`. This validates only the **local pipeline** (transform → report), **not** webhook delivery from Vexa. Use `--send-mock-webhook` standalone to trigger this manually.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dmitriyg228",
  "slug": "vexa",
  "displayName": "Google Meet and MS Teams  meeting assistant",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770507651956,
    "commit": "https://github.com/openclaw/skills/commit/195da40f29e3f97c99217bd8b671e3725d51cf45"
  },
  "history": []
}
```

### scripts/audit.mjs

```
#!/usr/bin/env node
/**
 * Audit Vexa meetings for cleanup/rename.
 * Outputs a JSON report with:
 * - status/duration
 * - segment count + short snippet (first non-empty text)
 * - simple heuristics for "test" (short duration, keyword hits)
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SECRETS_FILE_SKILL = path.join(__dirname, '..', 'secrets', 'vexa.env');
const SECRETS_FILE_HOME = path.join(os.homedir(), '.openclaw', 'secrets', 'vexa.env');

function loadVexaEnv() {
  if (process.env.VEXA_API_KEY?.trim()) return;
  for (const file of [SECRETS_FILE_SKILL, SECRETS_FILE_HOME]) {
    try {
      const raw = fs.readFileSync(file, 'utf8');
      for (const line of raw.split('\n')) {
        const rest = line.replace(/^\s*export\s+/, '').trim();
        const m = rest.match(/^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$/);
        if (m && !process.env[m[1]]) {
          process.env[m[1]] = m[2].replace(/^["']|["']$/g, '').trim();
        }
      }
      break;
    } catch {}
  }
}

loadVexaEnv();

const BASE_URL = (process.env.VEXA_BASE_URL || 'https://api.cloud.vexa.ai').replace(/\/$/, '');
const API_KEY = process.env.VEXA_API_KEY;

function die(msg, code = 1) {
  console.error(msg);
  process.exit(code);
}

async function vexaFetch(p, { method = 'GET', body } = {}) {
  if (!API_KEY) die('Missing VEXA_API_KEY. Source skills/vexa/secrets/vexa.env or run: node skills/vexa/scripts/onboard.mjs');
  const url = `${BASE_URL}${p}`;
  const headers = { 'X-API-Key': API_KEY, 'Accept': 'application/json' };
  if (body !== undefined) headers['Content-Type'] = 'application/json';
  const res = await fetch(url, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
  const text = await res.text();
  let json;
  try { json = text ? JSON.parse(text) : null; } catch { json = { raw: text }; }
  if (!res.ok) throw new Error(`Vexa API error ${res.status} ${res.statusText}: ${text}`);
  return json;
}

function parseDate(s) {
  const d = s ? new Date(s) : null;
  return d && !Number.isNaN(d.getTime()) ? d : null;
}

function durSeconds(start, end) {
  const a = parseDate(start);
  const b = parseDate(end);
  if (!a || !b) return null;
  return Math.max(0, Math.round((b.getTime() - a.getTime()) / 1000));
}

function firstSnippet(segments) {
  if (!Array.isArray(segments)) return null;
  for (const s of segments) {
    const t = String(s?.text || '').trim();
    if (t) return t.slice(0, 200);
  }
  return null;
}

function isTestHeuristic(meeting, transcript) {
  const d = durSeconds(meeting?.start_time, meeting?.end_time);
  const segCount = Array.isArray(transcript?.segments) ? transcript.segments.filter(s => String(s?.text||'').trim()).length : 0;
  const snip = (firstSnippet(transcript?.segments) || '').toLowerCase();
  const kws = ['youtube', 'test', 'demo', 'in no shape or form do we advocate', 'it\'s been a long time'];
  const kwHit = kws.some(k => snip.includes(k));
  // very short meetings or keyword hit are likely tests
  const short = d !== null && d <= 120;
  return { likelyTest: Boolean(short || kwHit), short, kwHit, segCount, durationSec: d, snippet: snip ? snip.slice(0,200) : null };
}

async function main() {
  const meetingsResp = await vexaFetch('/meetings');
  const meetings = Array.isArray(meetingsResp?.meetings) ? meetingsResp.meetings : [];

  const out = [];

  // Limit transcript pulls to completed/failed to reduce noise.
  for (const m of meetings) {
    const platform = m?.platform;
    const native = m?.native_meeting_id;
    const status = m?.status;
    let transcript = null;
    if (platform && native && (status === 'completed' || status === 'failed')) {
      try {
        transcript = await vexaFetch(`/transcripts/${encodeURIComponent(platform)}/${encodeURIComponent(native)}`);
      } catch (e) {
        transcript = { error: String(e?.message || e) };
      }
    }

    const heur = isTestHeuristic(m, transcript);
    out.push({
      id: m?.id,
      platform,
      native_meeting_id: native,
      status,
      url: m?.constructed_meeting_url,
      start_time: m?.start_time,
      end_time: m?.end_time,
      completion_reason: m?.data?.completion_reason,
      name: m?.data?.name ?? null,
      transcript_error: transcript?.error ?? null,
      transcript_segment_count: heur.segCount,
      duration_seconds: heur.durationSec,
      snippet: heur.snippet,
      likely_test: heur.likelyTest,
      likely_test_reasons: { short: heur.short, keyword: heur.kwHit }
    });
  }

  out.sort((a,b)=>{
    const da = parseDate(a.start_time)?.getTime() ?? 0;
    const db = parseDate(b.start_time)?.getTime() ?? 0;
    return db - da;
  });

  process.stdout.write(JSON.stringify({ ok: true, count: out.length, meetings: out }, null, 2) + '\n');
}

main().catch((e) => {
  console.error(e?.stack || String(e));
  process.exit(1);
});
```

### scripts/ingest.mjs

```
#!/usr/bin/env node
/**
 * Vexa meeting ingest helper for OpenClaw.
 * - Pull meeting + transcript from Vexa API
 * - Write a markdown report into workspace/memory/meetings/
 *
 * Env:
 * - VEXA_BASE_URL (default https://vexa-lite.fly.dev)
 * - VEXA_API_KEY (required)
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SECRETS_FILE_SKILL = path.join(__dirname, '..', 'secrets', 'vexa.env');
const SECRETS_FILE_HOME = path.join(os.homedir(), '.openclaw', 'secrets', 'vexa.env');

function loadVexaEnv() {
  if (process.env.VEXA_API_KEY?.trim()) return;
  for (const file of [SECRETS_FILE_SKILL, SECRETS_FILE_HOME]) {
    try {
      const raw = fs.readFileSync(file, 'utf8');
      for (const line of raw.split('\n')) {
        const rest = line.replace(/^\s*export\s+/, '').trim();
        const m = rest.match(/^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$/);
        if (m && !process.env[m[1]]) {
          process.env[m[1]] = m[2].replace(/^["']|["']$/g, '').trim();
        }
      }
      break;
    } catch {}
  }
}

loadVexaEnv();

const BASE_URL = (process.env.VEXA_BASE_URL || 'https://api.cloud.vexa.ai').replace(/\/$/, '');
const API_KEY = process.env.VEXA_API_KEY;

function die(msg, code = 1) {
  console.error(msg);
  process.exit(code);
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const k = a.slice(2);
      const v = argv[i + 1];
      if (v == null || v.startsWith('--')) out[k] = true;
      else {
        out[k] = v;
        i++;
      }
    } else out._.push(a);
  }
  return out;
}

async function vexaFetch(p, { method = 'GET', body } = {}) {
  if (!API_KEY) die('Missing VEXA_API_KEY. Source skills/vexa/secrets/vexa.env or run: node skills/vexa/scripts/onboard.mjs');
  const url = `${BASE_URL}${p}`;
  const headers = { 'X-API-Key': API_KEY, 'Accept': 'application/json' };
  if (body !== undefined) headers['Content-Type'] = 'application/json';
  const res = await fetch(url, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
  const text = await res.text();
  let json;
  try { json = text ? JSON.parse(text) : null; } catch { json = { raw: text }; }
  if (!res.ok) throw new Error(`Vexa API error ${res.status} ${res.statusText}: ${text}`);
  return json;
}

function ymd(d = new Date()) {
  return d.toISOString().slice(0, 10);
}

function safeSlug(s) {
  return String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '').slice(0, 80);
}

function ensureDir(dir) {
  fs.mkdirSync(dir, { recursive: true });
}

function secondsToTimestamp(sec) {
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

function parseMeetingInput({ meeting_url, platform, native_meeting_id }) {
  if (platform && native_meeting_id) {
    return { platform, native_meeting_id: String(native_meeting_id) };
  }
  if (!meeting_url) return null;
  const v = String(meeting_url).trim();
  const g = /^[a-z]{3}-[a-z]{4}-[a-z]{3}$/i.test(v)
    ? v.toLowerCase()
    : (() => {
        try {
          const u = new URL(v);
          if (!/meet\.google\.com$/i.test(u.hostname)) return null;
          const m = u.pathname.match(/\/([a-z]{3}-[a-z]{4}-[a-z]{3})/i);
          return m?.[1]?.toLowerCase() || null;
        } catch { return null; }
      })();
  if (g) return { platform: 'google_meet', native_meeting_id: g };
  try {
    const u = new URL(v);
    if (!/teams\./i.test(u.hostname)) return null;
    const m = u.pathname.match(/\/meet\/(\d{10,15})/i);
    return m?.[1] ? { platform: 'teams', native_meeting_id: m[1] } : null;
  } catch { return null; }
}

function formatDuration(startTime, endTime) {
  if (!startTime || !endTime) return null;
  const a = new Date(startTime);
  const b = new Date(endTime);
  if (Number.isNaN(a.getTime()) || Number.isNaN(b.getTime())) return null;
  const mins = Math.round((b - a) / 60000);
  if (mins < 0) return null;
  return mins < 60 ? `${mins} min` : `${Math.floor(mins / 60)}h ${mins % 60}m`;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const parsed = parseMeetingInput({
    meeting_url: args.meeting_url,
    platform: args.platform,
    native_meeting_id: args.native_meeting_id
  });
  if (!parsed) {
    die('Usage: node skills/vexa/scripts/ingest.mjs (--meeting_url <url> | --platform <google_meet|teams> --native_meeting_id <id>)');
  }
  const { platform, native_meeting_id } = parsed;

  // Fetch transcript
  const transcript = await vexaFetch(`/transcripts/${encodeURIComponent(platform)}/${encodeURIComponent(native_meeting_id)}`);

  // Fetch meeting list and pick the matching meeting for richer metadata
  const meetings = await vexaFetch('/meetings');
  const meeting = meetings?.meetings?.find?.((m) => m?.platform === platform && m?.native_meeting_id === native_meeting_id) || null;

  const day = ymd();
  const outDir = path.join(process.cwd(), 'memory', 'meetings');
  ensureDir(outDir);

  const status = meeting?.status ?? transcript?.status ?? '';
  const meetingName = meeting?.data?.name || meeting?.name || '';
  const title = meetingName || `${platform} ${native_meeting_id}`;
  const file = path.join(outDir, `${day}-${safeSlug(meetingName || platform)}-${safeSlug(native_meeting_id)}.md`);

  const segs = Array.isArray(transcript?.segments) ? transcript.segments : [];
  const fullTranscript = segs
    .filter((s) => (s?.text || '').trim())
    .map((s) => {
      const start = secondsToTimestamp(Number(s.start || 0));
      const speaker = (s.speaker || '').trim();
      const who = speaker ? `**${speaker}:**` : '';
      return `- [${start}] ${who} ${String(s.text).trim()}`;
    })
    .join('\n');

  const duration = formatDuration(meeting?.start_time, meeting?.end_time);

  const md = [
    `# Meeting report: ${title}`,
    ``,
    `## Meeting info`,
    ``,
    `| Field | Value |`,
    `|-------|-------|`,
    `| Platform | ${platform} |`,
    `| Meeting ID | ${native_meeting_id} |`,
    `| Status | ${status || '(unknown)'} |`,
    meeting?.start_time ? `| Start | ${meeting.start_time} |` : null,
    meeting?.end_time ? `| End | ${meeting.end_time} |` : null,
    duration ? `| Duration | ${duration} |` : null,
    meeting?.constructed_meeting_url ? `| URL | ${meeting.constructed_meeting_url} |` : null,
    meeting?.data?.participants ? `| Participants | ${meeting.data.participants} |` : null,
    ``,
    `## Summary`,
    ``,
    `_Add a brief summary of the meeting here._`,
    ``,
    `## Key decisions`,
    ``,
    `_List key decisions made._`,
    ``,
    `## Action items`,
    ``,
    `_List action items and owners._`,
    ``,
    `## Transcript`,
    ``,
    fullTranscript || '_No transcript yet._',
    ``
  ].filter(Boolean).join('\n');

  fs.writeFileSync(file, md, 'utf8');
  process.stdout.write(JSON.stringify({ ok: true, file, platform, native_meeting_id, status, title }, null, 2) + '\n');
}

main().catch((e) => {
  console.error(e?.stack || String(e));
  process.exit(1);
});
```

### scripts/onboard.mjs

```
#!/usr/bin/env node
/**
 * Vexa onboarding helper:
 * 1) Capture API key and optionally persist it in skills/vexa/secrets/vexa.env (chmod 600)
 * 2) Start a bot for a test meeting
 * 3) Poll transcript briefly
 * 4) Stop bot
 */

import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import readline from 'node:readline/promises';
import { stdin as input, stdout as output } from 'node:process';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const SKILL_ROOT = path.join(__dirname, '..');
const SKILL_SECRETS_DIR = path.join(SKILL_ROOT, 'secrets');
const STATE_FILE_SKILL = path.join(SKILL_SECRETS_DIR, 'vexa-state.json');
const SECRETS_FILE_SKILL = path.join(SKILL_SECRETS_DIR, 'vexa.env');
const STATE_FILE_HOME = path.join(os.homedir(), '.openclaw', 'secrets', 'vexa-state.json');
const SECRETS_FILE_HOME = path.join(os.homedir(), '.openclaw', 'secrets', 'vexa.env');

const BASE_URL = (process.env.VEXA_BASE_URL || 'https://api.cloud.vexa.ai').replace(/\/$/, '');

function die(msg, code = 1) {
  console.error(msg);
  process.exit(code);
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const k = a.slice(2);
      const v = argv[i + 1];
      if (v == null || v.startsWith('--')) out[k] = true;
      else {
        out[k] = v;
        i++;
      }
    } else out._.push(a);
  }
  return out;
}

function parseBool(v) {
  if (v === true) return true;
  if (v === false || v == null) return undefined;
  const s = String(v).trim().toLowerCase();
  if (["1", "true", "yes", "y", "on"].includes(s)) return true;
  if (["0", "false", "no", "n", "off"].includes(s)) return false;
  return undefined;
}

function secretsExist() {
  if (process.env.VEXA_API_KEY?.trim()) return true;
  for (const file of [SECRETS_FILE_SKILL, SECRETS_FILE_HOME]) {
    try {
      const raw = fs.readFileSync(file, 'utf8');
      const m = raw.match(/VEXA_API_KEY\s*=\s*(\S+)/);
      if (m?.[1]?.trim()) return true;
    } catch {}
  }
  return false;
}

function getStateFile() {
  return fs.existsSync(STATE_FILE_SKILL) ? STATE_FILE_SKILL : STATE_FILE_HOME;
}

function readState() {
  try {
    const raw = fs.readFileSync(getStateFile(), 'utf8');
    const parsed = JSON.parse(raw);
    return { first_use: parsed?.first_use !== false };
  } catch {
    return { first_use: true };
  }
}

function writeState(state) {
  fs.mkdirSync(SKILL_SECRETS_DIR, { recursive: true });
  fs.writeFileSync(STATE_FILE_SKILL, JSON.stringify(state, null, 2) + '\n', { mode: 0o600 });
  try { fs.chmodSync(STATE_FILE_SKILL, 0o600); } catch {}
}

function normalizeGoogleMeetId(raw) {
  if (!raw) return null;
  const v = String(raw).trim();
  if (/^[a-z]{3}-[a-z]{4}-[a-z]{3}$/i.test(v)) return v.toLowerCase();
  try {
    const u = new URL(v);
    if (!/meet\.google\.com$/i.test(u.hostname)) return null;
    const m = u.pathname.match(/\/([a-z]{3}-[a-z]{4}-[a-z]{3})/i);
    return m?.[1]?.toLowerCase() || null;
  } catch { return null; }
}

function normalizeTeamsInfo(raw) {
  if (!raw) return null;
  const v = String(raw).trim();
  if (/^\d{10,15}$/.test(v)) return { native_meeting_id: v, passcode: null };
  try {
    const u = new URL(v);
    if (!/teams\./i.test(u.hostname)) return null;
    const m = u.pathname.match(/\/meet\/(\d{10,15})/i);
    const native_meeting_id = m?.[1] || null;
    const passcode = u.searchParams.get('p') || null;
    if (!native_meeting_id) return null;
    return { native_meeting_id, passcode };
  } catch { return null; }
}

function parseMeetingInput({ meeting_url, platform, native_meeting_id, passcode }) {
  if (platform && native_meeting_id) {
    return { platform, native_meeting_id: String(native_meeting_id), passcode: passcode ? String(passcode) : undefined };
  }
  if (!meeting_url) return null;
  const g = normalizeGoogleMeetId(meeting_url);
  if (g) return { platform: 'google_meet', native_meeting_id: g };
  const t = normalizeTeamsInfo(meeting_url);
  if (t) return { platform: 'teams', native_meeting_id: t.native_meeting_id, passcode: t.passcode || passcode || undefined };
  return null;
}

async function vexaFetch(apiKey, endpoint, { method = 'GET', body } = {}) {
  const url = `${BASE_URL}${endpoint}`;
  const headers = { 'X-API-Key': apiKey, Accept: 'application/json' };
  if (body !== undefined) headers['Content-Type'] = 'application/json';
  const res = await fetch(url, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
  const text = await res.text();
  let json;
  try { json = text ? JSON.parse(text) : null; } catch { json = { raw: text }; }
  if (!res.ok) throw new Error(`Vexa API error ${res.status} ${res.statusText}: ${JSON.stringify(json)}`);
  return json;
}

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

function persistKey(apiKey) {
  fs.mkdirSync(SKILL_SECRETS_DIR, { recursive: true });
  fs.writeFileSync(SECRETS_FILE_SKILL, `VEXA_API_KEY=${apiKey}\n`, { mode: 0o600 });
  try { fs.chmodSync(SECRETS_FILE_SKILL, 0o600); } catch {}
  return SECRETS_FILE_SKILL;
}

function checkWebhookReceived(withinMinutes = 10) {
  const sessionsPaths = [
    path.join(os.homedir(), '.openclaw', 'agents', 'main', 'sessions', 'sessions.json'),
    process.env.OPENCLAW_HOME ? path.join(process.env.OPENCLAW_HOME, 'agents', 'main', 'sessions', 'sessions.json') : ''
  ].filter(Boolean);
  const cutoff = Date.now() - withinMinutes * 60 * 1000;
  for (const p of sessionsPaths) {
    try {
      const raw = fs.readFileSync(p, 'utf8');
      const data = JSON.parse(raw);
      const keys = Object.keys(data || {});
      const vexaHookKeys = keys.filter((k) => k.startsWith('agent:main:hook:vexa:meeting:'));
      const recent = vexaHookKeys.filter((k) => {
        const updatedAt = data[k]?.updatedAt;
        return typeof updatedAt === 'number' && updatedAt >= cutoff;
      });
      return {
        webhook_received: recent.length > 0,
        recent_vexa_sessions: recent,
        within_minutes: withinMinutes
      };
    } catch (e) {
      if (e?.code === 'ENOENT') continue;
      return { webhook_received: false, error: String(e?.message || e) };
    }
  }
  return { webhook_received: false, error: 'sessions.json not found' };
}

function checkWebhookConfig() {
  const configPaths = [
    path.join(os.homedir(), '.openclaw', 'openclaw.json'),
    process.env.OPENCLAW_CONFIG || '',
    process.env.OPENCLAW_HOME ? path.join(process.env.OPENCLAW_HOME, 'openclaw.json') : ''
  ].filter(Boolean);
  for (const p of configPaths) {
    try {
      const raw = fs.readFileSync(p, 'utf8');
      const cfg = JSON.parse(raw);
      const mappings = cfg?.hooks?.mappings || [];
      const hasVexa = Array.isArray(mappings) && mappings.some((m) => m?.id === 'vexa');
      return { webhook_configured: hasVexa, config_path: p };
    } catch (e) {
      if (e?.code === 'ENOENT') continue;
      return { webhook_configured: false, error: String(e?.message || e) };
    }
  }
  return { webhook_configured: false, error: 'openclaw.json not found' };
}

function firstNonEmptyTranscriptText(resp) {
  const segs = Array.isArray(resp?.segments) ? resp.segments : [];
  for (const s of segs) {
    const t = String(s?.text || '').trim();
    if (t) return t;
  }
  return null;
}

function loadVexaEnv() {
  if (process.env.VEXA_API_KEY?.trim()) return;
  for (const file of [SECRETS_FILE_SKILL, SECRETS_FILE_HOME]) {
    try {
      const raw = fs.readFileSync(file, 'utf8');
      for (const line of raw.split('\n')) {
        const rest = line.replace(/^\s*export\s+/, '').trim();
        const m = rest.match(/^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$/);
        if (m && !process.env[m[1]]) {
          process.env[m[1]] = m[2].replace(/^["']|["']$/g, '').trim();
        }
      }
      break;
    } catch {}
  }
}

async function validateWebhook(parsed, apiKey) {
  loadVexaEnv();
  const k = apiKey || process.env.VEXA_API_KEY;
  if (!k) return { ok: false, error: 'Missing VEXA_API_KEY' };

  const maxWait = 120 * 1000;
  const pollMs = 5000;
  const deadline = Date.now() + maxWait;
  let status = null;

  while (Date.now() < deadline) {
    try {
      const meetings = await vexaFetch(k, '/meetings');
      const m = meetings?.meetings?.find?.((x) => x?.platform === parsed.platform && x?.native_meeting_id === parsed.native_meeting_id);
      status = m?.status || null;
      if (status === 'completed' || status === 'failed') break;
    } catch {}
    await sleep(pollMs);
  }

  if (status !== 'completed' && status !== 'failed') {
    return { ok: false, error: 'Meeting did not finalize in time', status };
  }

  const ingestScript = path.join(__dirname, 'ingest.mjs');
  const result = spawnSync(process.execPath, [ingestScript, '--platform', parsed.platform, '--native_meeting_id', parsed.native_meeting_id], {
    encoding: 'utf8',
    env: { ...process.env, VEXA_API_KEY: k }
  });

  if (result.status !== 0) {
    return { ok: false, error: result.stderr || result.stdout || 'ingest failed' };
  }

  let reportFile = null;
  try {
    const out = JSON.parse(result.stdout.trim());
    reportFile = out?.file || null;
  } catch {}

  return { ok: true, webhook_validated: true, meeting_finalized: true, report_file: reportFile, status };
}

function getHookConfig() {
  const configPaths = [
    path.join(os.homedir(), '.openclaw', 'openclaw.json'),
    process.env.OPENCLAW_CONFIG || '',
    process.env.OPENCLAW_HOME ? path.join(process.env.OPENCLAW_HOME, 'openclaw.json') : ''
  ].filter(Boolean);
  for (const p of configPaths) {
    try {
      const raw = fs.readFileSync(p, 'utf8');
      const cfg = JSON.parse(raw);
      const port = cfg?.gateway?.port ?? 18789;
      const token = cfg?.hooks?.token ?? '';
      return { port, token, config_path: p };
    } catch (e) {
      if (e?.code === 'ENOENT') continue;
    }
  }
  return { port: 18789, token: '', config_path: null };
}

async function sendMockWebhook(parsed) {
  const { port, token } = getHookConfig();
  if (!token) return { ok: false, error: 'No hooks.token in openclaw.json' };
  const payload = {
    platform: parsed.platform,
    native_meeting_id: parsed.native_meeting_id,
    status: 'completed',
    meeting: { platform: parsed.platform, native_meeting_id: parsed.native_meeting_id, status: 'completed' }
  };
  const url = `http://127.0.0.1:${port}/hooks/vexa`;
  const res = await fetch(url, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  });
  if (!res.ok) {
    const text = await res.text();
    return { ok: false, error: `HTTP ${res.status} ${text}` };
  }
  return { ok: true, mock_webhook_sent: true };
}

async function main() {
  const args = parseArgs(process.argv.slice(2));

  if (args['check-secrets'] || args.check_secrets) {
    const ok = secretsExist();
    process.stdout.write(JSON.stringify({ secrets_ok: ok }) + '\n');
    process.exit(ok ? 0 : 1);
  }

  if (args['check-webhook'] || args.check_webhook) {
    const result = checkWebhookConfig();
    process.stdout.write(JSON.stringify(result) + '\n');
    process.exit(result.webhook_configured ? 0 : 1);
  }

  if (args['check-webhook-received'] || args.check_webhook_received) {
    const within = Number(args.within_minutes || args.withinMinutes || 10) || 10;
    const result = checkWebhookReceived(within);
    process.stdout.write(JSON.stringify(result) + '\n');
    process.exit(result.webhook_received ? 0 : 1);
  }

  if (args['validate-webhook'] || args.validate_webhook) {
    loadVexaEnv();
    const apiKey = args.api_key || process.env.VEXA_API_KEY;
    if (!apiKey) die('Missing VEXA_API_KEY for --validate-webhook');
    const parsed = parseMeetingInput({
      meeting_url: args.meeting_url,
      platform: args.platform,
      native_meeting_id: args.native_meeting_id,
      passcode: args.passcode
    });
    if (!parsed) die('Usage: --validate-webhook (--meeting_url <url> | --platform X --native_meeting_id Y)');

    const webhookReceived = checkWebhookReceived(2);
    if (!webhookReceived.webhook_received) {
      const mock = await sendMockWebhook(parsed);
      if (!mock.ok) {
        process.stdout.write(JSON.stringify({ ok: false, error: mock.error, hint: 'Webhook not received; mock webhook failed. Ensure OpenClaw gateway is running.' }, null, 2) + '\n');
        process.exit(1);
      }
    }

    const result = await validateWebhook(parsed, apiKey);
    if (result.ok && !webhookReceived.webhook_received) {
      result.mock_webhook_sent = true;
      result.note = 'Local pipeline validated via mock webhook. Real webhook requires a public URL — cannot be set or validated with internal URL.';
    }
    process.stdout.write(JSON.stringify(result, null, 2) + '\n');
    process.exit(result.ok ? 0 : 1);
  }

  if (args['send-mock-webhook'] || args.send_mock_webhook) {
    const parsed = parseMeetingInput({
      meeting_url: args.meeting_url,
      platform: args.platform,
      native_meeting_id: args.native_meeting_id,
      passcode: args.passcode
    });
    if (!parsed) die('Usage: --send-mock-webhook (--meeting_url <url> | --platform X --native_meeting_id Y)');
    const result = await sendMockWebhook(parsed);
    process.stdout.write(JSON.stringify(result, null, 2) + '\n');
    process.exit(result.ok ? 0 : 1);
  }

  const rl = readline.createInterface({ input, output });

  try {
    let apiKey = args.api_key || process.env.VEXA_API_KEY;
    if (!apiKey) {
      apiKey = (await rl.question('Paste your Vexa API key (from https://vexa.ai/dashboard/api-keys): ')).trim();
    }
    if (!apiKey) die('API key is required.');

    // Set up API key immediately when provided
    const persist = parseBool(args.persist) ?? true;
    const persistedPath = persist ? persistKey(apiKey) : null;
    if (persistedPath) {
      console.error('API key saved to', persistedPath);
    }

    const state = readState();

    const meeting_url = args.meeting_url || (await rl.question('Meeting link or ID for test (Google Meet or Teams): ')).trim();
    const language = args.language || (await rl.question('Preferred spoken language code (optional, e.g. en, pt, es): ')).trim() || undefined;

    const parsed = parseMeetingInput({
      meeting_url,
      platform: args.platform,
      native_meeting_id: args.native_meeting_id,
      passcode: args.passcode
    });

    if (!parsed) die('Could not parse meeting input. Provide a valid Google Meet/Teams URL or explicit --platform + --native_meeting_id.');
    if (parsed.platform === 'teams' && !parsed.passcode) die('Teams requires passcode. Provide Teams URL with ?p=... or --passcode.');

    const bot = await vexaFetch(apiKey, '/bots', {
      method: 'POST',
      body: {
        platform: parsed.platform,
        native_meeting_id: parsed.native_meeting_id,
        passcode: parsed.passcode,
        language,
        bot_name: args.bot_name || 'Claw'
      }
    });

    const waitSeconds = Number(args.wait_seconds || 60);
    const pollEvery = Number(args.poll_every_seconds || 10);
    const deadline = Date.now() + waitSeconds * 1000;

    let transcript = null;
    while (Date.now() < deadline) {
      try {
        const t = await vexaFetch(apiKey, `/transcripts/${encodeURIComponent(parsed.platform)}/${encodeURIComponent(parsed.native_meeting_id)}`);
        transcript = t;
        if (firstNonEmptyTranscriptText(t)) break;
      } catch {}
      await sleep(pollEvery * 1000);
    }

    const stop = await vexaFetch(apiKey, `/bots/${encodeURIComponent(parsed.platform)}/${encodeURIComponent(parsed.native_meeting_id)}`, { method: 'DELETE' });

    const snippet = firstNonEmptyTranscriptText(transcript);

    writeState({
      first_use: false,
      configured_at: new Date().toISOString(),
      api_key_saved: Boolean(persistedPath)
    });

    process.stdout.write(JSON.stringify({
      ok: true,
      base_url: BASE_URL,
      persisted_api_key: Boolean(persistedPath),
      persisted_path: persistedPath,
      state_path: STATE_FILE_SKILL,
      meeting: parsed,
      language: language || null,
      bot_start_response: bot,
      transcript_snippet: snippet,
      transcript_segments: Array.isArray(transcript?.segments) ? transcript.segments.length : 0,
      bot_stop_response: stop,
      next_step: persistedPath
        ? `Load key in future shells with: source ${persistedPath}`
        : 'Set VEXA_API_KEY before running vexa commands.'
    }, null, 2) + '\n');
  } finally {
    rl.close();
  }
}

main().catch((e) => {
  console.error(e?.stack || String(e));
  process.exit(1);
});
```

### scripts/vexa-transform.mjs

```
// OpenClaw hook transform for Vexa webhooks.
// Purpose: process only "meeting finished" events and create a basic meeting report.
// Skips: empty payloads, heartbeats, in-progress meetings.
//
// When meeting is finished: injects explicit report command so the agent creates
// the report via `vexa.mjs report`.

export default async function transform(ctx) {
  const p = ctx?.payload || {};

  // Extract platform + native_meeting_id from common payload shapes
  const platform =
    (typeof p.platform === 'string' && p.platform) ||
    (typeof p.meeting?.platform === 'string' && p.meeting.platform) ||
    (typeof p.data?.platform === 'string' && p.data.platform) ||
    '';

  const nativeMeetingId =
    (typeof p.native_meeting_id === 'string' && p.native_meeting_id) ||
    (typeof p.meeting?.native_meeting_id === 'string' && p.meeting.native_meeting_id) ||
    (typeof p.data?.native_meeting_id === 'string' && p.data.native_meeting_id) ||
    '';

  if (!platform || !nativeMeetingId) {
    return null; // skip — no meeting identity
  }

  // Only process when meeting is finished (skip in-progress / heartbeat)
  const status = (
    (typeof p.status === 'string' && p.status) ||
    (typeof p.meeting?.status === 'string' && p.meeting.status) ||
    (typeof p.data?.status === 'string' && p.data.status) ||
    ''
  ).toLowerCase();

  const event = (
    (typeof p.event === 'string' && p.event) ||
    (typeof p.event_type === 'string' && p.event_type) ||
    ''
  ).toLowerCase();

  const completionReason = p.data?.completion_reason ?? p.meeting?.data?.completion_reason;

  const isFinished =
    ['completed', 'finalized', 'done'].includes(status) ||
    (event && (event.includes('complete') || event.includes('final'))) ||
    Boolean(completionReason);

  const isInProgress = ['active', 'in_progress', 'running'].includes(status);

  if (isInProgress) {
    return null; // skip — meeting still running
  }
  if (!isFinished && (status || event)) {
    return null; // skip — has status/event but not finished
  }

  // Meeting finished — inject explicit report command
  const reportCmd = `node skills/vexa/scripts/vexa.mjs report --platform ${platform} --native_meeting_id ${nativeMeetingId}`;

  const message = `Vexa meeting finished webhook received.

**Extracted:** platform=${platform}, native_meeting_id=${nativeMeetingId}

**Task:**
1. Run: \`${reportCmd}\` (creates basic meeting report in memory/meetings/)
2. Open the generated report and add a \`## Summary\` section with 5–10 bullets
3. Update/create entity files under memory/entities/ (products, companies, people) referenced in the report
4. Reply with: report path + entities updated + any issues

Raw payload (for reference):
\`\`\`json
${JSON.stringify(p, null, 2)}
\`\`\``;

  return { message };
}
```

### scripts/vexa.mjs

```
#!/usr/bin/env node
/**
 * Vexa API CLI (reusable skill helper)
 *
 * Env:
 * - VEXA_API_KEY (required)
 * - VEXA_BASE_URL (optional, default https://api.cloud.vexa.ai)
 */

import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const SKILL_ROOT = path.join(__dirname, "..");
const SKILL_SECRETS_DIR = path.join(SKILL_ROOT, "secrets");
const SECRETS_FILE_SKILL = path.join(SKILL_SECRETS_DIR, "vexa.env");
const STATE_FILE_SKILL = path.join(SKILL_SECRETS_DIR, "vexa-state.json");
const SECRETS_FILE_HOME = path.join(os.homedir(), ".openclaw", "secrets", "vexa.env");
const STATE_FILE_HOME = path.join(os.homedir(), ".openclaw", "secrets", "vexa-state.json");

function getStateFile() {
  return fs.existsSync(STATE_FILE_SKILL) ? STATE_FILE_SKILL : STATE_FILE_HOME;
}

function getStateWriteFile() {
  return STATE_FILE_SKILL;
}

function loadVexaEnv() {
  if (process.env.VEXA_API_KEY?.trim()) return;
  for (const file of [SECRETS_FILE_SKILL, SECRETS_FILE_HOME]) {
    try {
      const raw = fs.readFileSync(file, "utf8");
      for (const line of raw.split("\n")) {
        const rest = line.replace(/^\s*export\s+/, "").trim();
        const m = rest.match(/^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$/);
        if (m && !process.env[m[1]]) {
          process.env[m[1]] = m[2].replace(/^["']|["']$/g, "").trim();
        }
      }
      break;
    } catch {}
  }
}

loadVexaEnv();

const BASE_URL = (process.env.VEXA_BASE_URL || "https://api.cloud.vexa.ai").replace(/\/$/, "");
const API_KEY = process.env.VEXA_API_KEY;

function die(msg, code = 1) {
  console.error(msg);
  process.exit(code);
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith("--")) {
      const k = a.slice(2);
      const v = argv[i + 1];
      if (v == null || v.startsWith("--")) out[k] = true;
      else {
        out[k] = v;
        i++;
      }
    } else {
      out._.push(a);
    }
  }
  return out;
}

function readState() {
  const stateFile = getStateFile();
  try {
    const raw = fs.readFileSync(stateFile, "utf8");
    const parsed = JSON.parse(raw);
    return { first_use: parsed?.first_use !== false };
  } catch {
    return { first_use: true };
  }
}

function writeState(state) {
  const stateFile = getStateWriteFile();
  const dir = path.dirname(stateFile);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(stateFile, JSON.stringify(state, null, 2) + "\n", { mode: 0o600 });
  try { fs.chmodSync(stateFile, 0o600); } catch {}
}

function forwardOnboardingArgs(args) {
  const keys = ["api_key", "meeting_url", "platform", "native_meeting_id", "passcode", "language", "bot_name", "persist", "wait_seconds", "poll_every_seconds"];
  const out = [];
  for (const k of keys) {
    if (args[k] === undefined) continue;
    out.push(`--${k}`);
    if (args[k] !== true) out.push(String(args[k]));
  }
  return out;
}

function runOnboardingAndExit(args) {
  const onboardScript = path.join(__dirname, "onboard.mjs");
  const result = spawnSync(process.execPath, [onboardScript, ...forwardOnboardingArgs(args)], {
    stdio: "inherit",
    env: process.env
  });
  process.exit(result.status ?? 1);
}

function ensureConfiguredOrOnboard(cmd) {
  if (cmd === "parse:meeting-url" || cmd === "onboard") return;

  const state = readState();

  if (API_KEY) {
    if (state.first_use) {
      writeState({ first_use: false, configured_at: new Date().toISOString() });
    }
    return;
  }

  die("Missing VEXA_API_KEY. Source skills/vexa/secrets/vexa.env or run: node skills/vexa/scripts/onboard.mjs");
}

function csv(value) {
  if (value == null || value === true) return undefined;
  return String(value).split(",").map((s) => s.trim()).filter(Boolean);
}

function assertDeleteGuard(args, scopeLabel) {
  if (!args.confirm) die(`Refusing destructive call (${scopeLabel}). Re-run with --confirm DELETE.`);
  if (String(args.confirm) !== "DELETE") die("Invalid --confirm value. Expected exactly: DELETE");
}

function normalizeGoogleMeetId(raw) {
  if (!raw) return null;
  const v = String(raw).trim();
  if (/^[a-z]{3}-[a-z]{4}-[a-z]{3}$/i.test(v)) return v.toLowerCase();
  try {
    const u = new URL(v);
    if (!/meet\.google\.com$/i.test(u.hostname)) return null;
    const m = u.pathname.match(/\/([a-z]{3}-[a-z]{4}-[a-z]{3})/i);
    return m?.[1]?.toLowerCase() || null;
  } catch {
    return null;
  }
}

function normalizeTeamsInfo(raw) {
  if (!raw) return null;
  const v = String(raw).trim();
  if (/^\d{10,15}$/.test(v)) return { native_meeting_id: v, passcode: null };
  try {
    const u = new URL(v);
    if (!/teams\./i.test(u.hostname)) return null;
    const m = u.pathname.match(/\/meet\/(\d{10,15})/i);
    const native_meeting_id = m?.[1] || null;
    const passcode = u.searchParams.get("p") || null;
    if (!native_meeting_id) return null;
    return { native_meeting_id, passcode };
  } catch {
    return null;
  }
}

function parseMeetingInput({ meeting_url, platform, native_meeting_id, passcode }) {
  // Explicit platform/id wins.
  if (platform && native_meeting_id) {
    return {
      platform,
      native_meeting_id: String(native_meeting_id),
      passcode: passcode ? String(passcode) : undefined
    };
  }

  if (!meeting_url) return null;

  const g = normalizeGoogleMeetId(meeting_url);
  if (g) return { platform: "google_meet", native_meeting_id: g };

  const t = normalizeTeamsInfo(meeting_url);
  if (t) return {
    platform: "teams",
    native_meeting_id: t.native_meeting_id,
    passcode: t.passcode || (passcode ? String(passcode) : undefined)
  };

  return null;
}

async function vexaFetch(path, { method = "GET", body } = {}) {
  if (!API_KEY) die("Missing VEXA_API_KEY. Source ~/.openclaw/secrets/vexa.env or run: node skills/vexa/scripts/onboard.mjs");

  const url = `${BASE_URL}${path}`;
  const headers = {
    "X-API-Key": API_KEY,
    Accept: "application/json"
  };
  if (body !== undefined) headers["Content-Type"] = "application/json";

  const res = await fetch(url, {
    method,
    headers,
    body: body === undefined ? undefined : JSON.stringify(body)
  });

  const text = await res.text();
  let json;
  try { json = text ? JSON.parse(text) : null; } catch { json = { raw: text }; }

  if (!res.ok) {
    const msg = typeof json === "object" ? JSON.stringify(json, null, 2) : String(json);
    die(`Vexa API error ${res.status} ${res.statusText}\n${msg}`);
  }

  return json;
}

function print(obj) {
  process.stdout.write(JSON.stringify(obj, null, 2) + "\n");
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];

  ensureConfiguredOrOnboard(cmd);

  switch (cmd) {
    case "onboard": {
      runOnboardingAndExit(args);
      return;
    }
    case "parse:meeting-url": {
      const parsed = parseMeetingInput({
        meeting_url: args.meeting_url,
        platform: args.platform,
        native_meeting_id: args.native_meeting_id,
        passcode: args.passcode
      });
      if (!parsed) {
        die("Unable to parse meeting input. Pass --meeting_url (Google Meet/Teams) or --platform + --native_meeting_id.");
      }
      return print({ ok: true, ...parsed });
    }

    case "bots:status": {
      return print(await vexaFetch("/bots/status"));
    }

    case "meetings:list": {
      return print(await vexaFetch("/meetings"));
    }

    case "bots:start": {
      const parsed = parseMeetingInput({
        meeting_url: args.meeting_url,
        platform: args.platform,
        native_meeting_id: args.native_meeting_id,
        passcode: args.passcode
      });

      if (!parsed) {
        die("Usage: bots:start (--meeting_url <url> | --platform <google_meet|teams> --native_meeting_id <id>) [--passcode ...] [--bot_name ...] [--language ...]");
      }

      if (parsed.platform === "teams" && !parsed.passcode) {
        die("Teams bot join requires passcode. Provide --passcode or a Teams URL containing ?p=...");
      }

      const body = {
        platform: parsed.platform,
        native_meeting_id: parsed.native_meeting_id,
        passcode: parsed.passcode ?? undefined,
        bot_name: args.bot_name ?? undefined,
        language: args.language ?? undefined
      };

      return print(await vexaFetch("/bots", { method: "POST", body }));
    }

    case "bots:stop": {
      const parsed = parseMeetingInput({
        meeting_url: args.meeting_url,
        platform: args.platform,
        native_meeting_id: args.native_meeting_id,
        passcode: args.passcode
      });
      if (!parsed) {
        die("Usage: bots:stop (--meeting_url <url> | --platform <google_meet|teams> --native_meeting_id <id>)");
      }
      return print(await vexaFetch(`/bots/${encodeURIComponent(parsed.platform)}/${encodeURIComponent(parsed.native_meeting_id)}`, { method: "DELETE" }));
    }

    case "bots:config:update": {
      const { platform, native_meeting_id, language } = args;
      if (!platform || !native_meeting_id || !language) {
        die("Usage: bots:config:update --platform <google_meet|teams> --native_meeting_id <id> --language <code>");
      }
      return print(await vexaFetch(`/bots/${encodeURIComponent(platform)}/${encodeURIComponent(native_meeting_id)}/config`, {
        method: "PUT",
        body: { language }
      }));
    }

    case "transcripts:get": {
      const parsed = parseMeetingInput({
        meeting_url: args.meeting_url,
        platform: args.platform,
        native_meeting_id: args.native_meeting_id,
        passcode: args.passcode
      });
      if (!parsed) {
        die("Usage: transcripts:get (--meeting_url <url> | --platform <google_meet|teams> --native_meeting_id <id>)");
      }
      return print(await vexaFetch(`/transcripts/${encodeURIComponent(parsed.platform)}/${encodeURIComponent(parsed.native_meeting_id)}`));
    }

    case "transcripts:share": {
      const { platform, native_meeting_id, meeting_id, ttl_seconds } = args;
      if (!platform || !native_meeting_id) {
        die("Usage: transcripts:share --platform <google_meet|teams> --native_meeting_id <id> [--meeting_id <int>] [--ttl_seconds <int>]");
      }
      const qs = new URLSearchParams();
      if (meeting_id !== undefined) qs.set("meeting_id", String(meeting_id));
      if (ttl_seconds !== undefined) qs.set("ttl_seconds", String(ttl_seconds));
      const suffix = qs.toString() ? `?${qs.toString()}` : "";
      return print(await vexaFetch(`/transcripts/${encodeURIComponent(platform)}/${encodeURIComponent(native_meeting_id)}/share${suffix}`, { method: "POST" }));
    }

    case "meetings:update": {
      const { platform, native_meeting_id, name, notes } = args;
      const participants = csv(args.participants);
      const languages = csv(args.languages);
      if (!platform || !native_meeting_id) {
        die("Usage: meetings:update --platform <google_meet|teams> --native_meeting_id <id> [--name ...] [--participants a,b] [--languages en,es] [--notes ...]");
      }
      const data = {};
      if (name !== undefined) data.name = String(name);
      if (notes !== undefined) data.notes = String(notes);
      if (participants !== undefined) data.participants = participants;
      if (languages !== undefined) data.languages = languages;
      if (Object.keys(data).length === 0) die("Nothing to update. Provide at least one updatable field.");
      return print(await vexaFetch(`/meetings/${encodeURIComponent(platform)}/${encodeURIComponent(native_meeting_id)}`, {
        method: "PATCH",
        body: { data }
      }));
    }

    case "meetings:delete": {
      const { platform, native_meeting_id } = args;
      if (!platform || !native_meeting_id) {
        die("Usage: meetings:delete --platform <google_meet|teams> --native_meeting_id <id> --confirm DELETE");
      }
      assertDeleteGuard(args, `meeting ${platform}/${native_meeting_id}`);
      return print(await vexaFetch(`/meetings/${encodeURIComponent(platform)}/${encodeURIComponent(native_meeting_id)}`, { method: "DELETE" }));
    }

    case "report":
    case "meetings:report": {
      const parsed = parseMeetingInput({
        meeting_url: args.meeting_url,
        platform: args.platform,
        native_meeting_id: args.native_meeting_id
      });
      if (!parsed) {
        die("Usage: report (--meeting_url <url> | --platform <google_meet|teams> --native_meeting_id <id>)");
      }
      const ingestScript = path.join(__dirname, "ingest.mjs");
      const ingestArgs = args.meeting_url
        ? ["--meeting_url", args.meeting_url]
        : ["--platform", parsed.platform, "--native_meeting_id", parsed.native_meeting_id];
      const result = spawnSync(process.execPath, [ingestScript, ...ingestArgs], {
        stdio: "inherit",
        env: process.env
      });
      process.exit(result.status ?? 1);
    }

    case "user:webhook:set": {
      const { webhook_url } = args;
      if (!webhook_url) die("Usage: user:webhook:set --webhook_url https://example.com/path");
      return print(await vexaFetch("/user/webhook", { method: "PUT", body: { webhook_url: String(webhook_url) } }));
    }

    default: {
      die([
        "Unknown or missing command.",
        "Commands:",
        "  parse:meeting-url --meeting_url <url>",
        "  bots:status",
        "  bots:start (--meeting_url <url> | --platform ... --native_meeting_id ...) [--passcode ...] [--bot_name ...] [--language ...]",
        "  bots:stop --platform ... --native_meeting_id ...",
        "  bots:config:update --platform ... --native_meeting_id ... --language ...",
        "  meetings:list",
        "  meetings:update --platform ... --native_meeting_id ... [--name ...] [--participants a,b] [--languages en,es] [--notes ...]",
        "  meetings:delete --platform ... --native_meeting_id ... --confirm DELETE",
        "  report (--meeting_url <url> | --platform ... --native_meeting_id ...)",
        "  transcripts:get --platform ... --native_meeting_id ...",
        "  transcripts:share --platform ... --native_meeting_id ... [--meeting_id ...] [--ttl_seconds ...]",
        "  user:webhook:set --webhook_url https://...",
      ].join("\n"));
    }
  }
}

main().catch((err) => {
  console.error(err?.stack || String(err));
  process.exit(1);
});
```

