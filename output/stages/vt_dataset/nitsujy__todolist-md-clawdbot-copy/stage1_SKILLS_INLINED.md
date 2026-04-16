---
name: todolist-md-clawdbot
description: Operate on todolist-md Markdown todo files. Read + summarize tasks, propose edits, and write outcomes back into Markdown using only <!-- bot: ... --> markers (line-stable write-back).
---

# todolist-md-clawdbot

Operate on **todolist-md**: a Markdown-first todo viewer/editor. The app does not contain an AI; the bot reads/writes Markdown.

## Operating rules (must follow)

1) Markdown is the system of record.
- It’s fine to discuss in chat, but final answers/decisions must be written into Markdown.

2) Use only bot markers of this form.
- `<!-- bot: ... -->`
- Do not introduce other syntaxes (no `Question[id=...]`, no custom metadata blocks).

3) Preserve task identity.
- todolist-md derives task IDs from Markdown line positions.
- Some storage backends also have a stable identity key (e.g. Drive `fileId`, local `path`, S3 `bucket+key`).
- Do not “replace” a file in a way that changes its identity key unless the user explicitly accepts it.

4) Keep write-back edits line-stable.
- Avoid adding/removing lines inside an existing task item or its description blockquote.
- Prefer single-line, in-place edits (edit text on an existing line).

5) Last review stamp (Option B: top-of-file header line)
- Goal: a single line near the top recording last bot review time.
- Rule: **never insert a new line** once the header exists. Only update the existing header line.
- If the header does not exist, you may insert it at the very top **only if the user explicitly opted into Option B**.
- Canonical format:
  - `<!-- bot: last_review --> 2026-02-04T15:39Z root=<rootFolderId> model=<model>`

6) Never complete tasks without explicit user confirmation.

## Markdown conventions (what todolist-md expects)

- Tasks use GFM checkboxes: `- [ ]` and `- [x]`
- Optional tags: `#tag`
- Optional due date: `due:YYYY-MM-DD`
- Optional description: a blockquote directly under the task

## Storage Q/A (first run)
Ask once, then persist the answers (in memory/config) for future runs.

- Q: `storageKind`?
  - A: `google-drive` | `local-folder` | `s3` | `other`
- Q: What is the stable identity key for files?
  - Drive: `fileId`
  - Local: `path`
  - S3: `bucket+key`
- Q: Where is the root?
  - Drive: `rootFolderId`
  - Local: root directory path
  - S3: `bucket` + optional prefix

## Chrome app integration: enable/disable per-file
When a Drive folder contains many `.md` files, not all of them should necessarily be AI-reviewed.

**Recommendation (simple + app-controlled):**
- The Chrome app should write a small per-file config key/marker so the agent can know whether a file is opted-in.

Two easy options:

### Option 1: a dedicated Drive config file (preferred)
Create a config file in the same folder:
- `.todolist-md.config.json`

Example:
```json
{
  "ai": {
    "enabled": true,
    "include": ["*.md"],
    "exclude": ["todoapp.md"],
    "botSuggestedSectionTitle": "Tasks (bot-suggested)"
  }
}
```

The agent should:
- Download `.todolist-md.config.json` when it changes.
- Only review files that match include/exclude rules.

### Option 2: an in-file marker (works without JSON)
Add a single line near the top of the markdown file:
- `<!-- bot: ai_enabled --> true`

The agent should only review files containing that marker.

## Review cadence + stamping (save credits)
**Do not call an LLM unless a file changed.** Use code-first change detection.

### Step 0: Detect changes (code-first)
- For each `.md` under root, compare `modifiedTime`/`size` (or `etag` when available) against a local state file.
- If unchanged since last scan: **skip** (no download, no LLM).

### Step 1: Review only changed files
- Only for changed files:
  - Download the file
  - Extract open tasks (`- [ ]`) and relevant context
  - (Optional) call the LLM on the extracted subset, not the full document

### Step 2: Write-back only if content changed
- Before writing back, compute a hash; if no changes, do not write.

### Step 3: Stamp last review (Option B)
- For each reviewed file, update (not append) the top-of-file header line:
  - `<!-- bot: last_review --> <ISO_UTC> root=<rootFolderId> model=<model>`

### Reference script (Google Drive + gog)
If you use **Google Drive** as storage, gog CLI flags matter. In gog v0.9.0+:
- list folder: `gog drive ls --parent <folderId> --json`
- download: `gog drive download <fileId> --out <path>`
- run gog as `ubuntu` and download to `/tmp` (because `/root` is typically `700`)

Included helper scripts:
- `skills/todolist-md-clawdbot/scripts/todolist_drive_folder_agent.mjs`
  - **single script for everything** (Drive folder runner): lists all `.md` under a folder, detects changes via state file, downloads only changed files, and writes back a `<!-- bot: suggested -->` block under a dedicated section title.
  - uses Drive API `files.update` to overwrite-update the same `fileId` (no duplicates).
  - includes a revision gate (headRevisionId) to avoid overwriting while you edit in Chrome.
  - Managed OAuth mode (recommended): stores its own refresh token file; first run prints an auth URL, you approve in browser, then rerun with `--authCode <CODE>`.
  - **minimum-token design**: does not call LLM unless a file changed, and should send only extracted open tasks (not full file).

- `skills/todolist-md-clawdbot/scripts/todolist_agent_entrypoint.mjs`
  - single-file helper (useful for debugging): download by fileId + overwrite-update

Example:
```md
- [ ] Update README for bot workflow #docs due:2026-02-05
  > Include quick start and a worked example
```

## Bot markers (allowed)

- `<!-- bot: suggested -->` for bot-suggested sections
- `<!-- bot: question -->` for in-file Q/A
- `<!-- bot: digest -->` for summaries/digests
- `<!-- bot: note -->` for short audit notes (optional)

## LLM handoff (prepare/apply) — minimum-token workflow

When you want LLM help but must keep Drive as the source of truth (and keep costs low), use the **two-stage** flow:

### Stage 1: prepare
Goal: generate a compact JSON request for the OpenClaw agent runtime (LLM), without calling any LLM from the Node script.

What happens:
1) List folder files (cheap; no downloads)
2) Compare each file's `modifiedTime/size` against a local state file
3) Download only changed `.md`
4) Extract only open tasks (`- [ ] ...`, max N lines)
5) Write `llm_request.json`

Command example (single file):
```bash
node skills/todolist-md-clawdbot/scripts/todolist_drive_folder_agent.mjs \
  --folderId <rootFolderId> \
  --onlyName vyond.md \
  --mode prepare \
  --requestOut outputs/todolist-md/vyond_llm_request.json
```

### Stage 2: apply
Goal: take a suggestions JSON (produced by the agent runtime) and write it back **only** to a dedicated bot section.

Rules:
- Update only under:
  - `## Tasks (bot-suggested)`
  - `<!-- bot: suggested -->`
- Never mark tasks complete.
- Use Drive API overwrite update by `fileId` (no duplicates).
- Use a revision gate (`headRevisionId`) to avoid overwriting while you edit in Chrome.

Suggestions JSON shape:
```json
{
  "schema": "todolist-md.llm_suggestions.v1",
  "items": [
    {
      "fileId": "...",
      "name": "vyond.md",
      "suggested_markdown": "- [ ] ...\n  > <!-- bot: note --> ..."
    }
  ]
}
```

Command example:
```bash
node skills/todolist-md-clawdbot/scripts/todolist_drive_folder_agent.mjs \
  --folderId <rootFolderId> \
  --mode apply \
  --suggestionsIn outputs/todolist-md/vyond_llm_suggestions.json
```

### Why this saves tokens
Example: if a folder has 50 Markdown files, but only 1 changed:
- LLM is called **only for that 1 file**.
- The prompt includes only extracted open tasks (`- [ ] ...`), not the entire Markdown.

## Write-back patterns

### Bot-suggested tasks

Put bot-generated tasks under a dedicated section so humans can review before adopting.

```md
## Tasks (bot-suggested)

<!-- bot: suggested -->
- [ ] Add a “Bot Log” section
```

### In-file Q/A (detail blockquote, line-stable)

Ask a question using the detail blockquote line under the task:

```md
- [ ] Deploy v2.0 to production #backend
  > <!-- bot: question --> Which CI job is failing? Options: unit / integration / e2e
```

Answer by adding an inline answer on the same line to keep line-stable:

```md
- [ ] Deploy v2.0 to production #backend
  > <!-- bot: question --> Which CI job is failing? Options: unit / integration / e2e Answer: integration
```

Rules:
- Prefer one active Q/A per task at a time.
- Keep the Q/A inside the blockquote detail area.
- Do not start multi-line threads beyond the single question and optional answer line.

### Archive Q/A to Bot Log (preferred once answered)

If you want to keep tasks clean while preserving history:

1) Append an entry to `## Bot Log`.
2) Replace the original Q/A line in-place with a short placeholder:

```md
  > <!-- bot: question --> (archived to Bot Log)
```

## Bot Log (append-only)

Create (if missing):
```md
## Bot Log
```

Append entries like:
```md
- 2026-02-01 Task: Deploy v2.0 to production
  Q: Which CI job is failing?
  A: integration
```

## Summaries

- Summarize in chat for fast feedback.
- Optionally write a digest into Markdown as a single comment line:

```md
<!-- bot: digest --> Top 3 next actions: 1) … 2) … 3) …
```

## Worked example (end-to-end)

Start state:

```md
## Work

- [ ] Deploy v2.0 to production #backend due:2026-02-05
  > Runbook: docs/deploy.md

## Tasks (bot-suggested)
<!-- bot: suggested -->
- [ ] (suggested) Add a “Bot Log” section
```

Bot asks a clarifying question (in-file):

```md
- [ ] Deploy v2.0 to production #backend due:2026-02-05
  > Runbook: docs/deploy.md
  > <!-- bot: question --> Which CI job is failing? Options: unit / integration / e2e
```

User answers by editing the same line (line-stable):

```md
  > <!-- bot: question --> Which CI job is failing? Options: unit / integration / e2e Answer: integration
```

After the bot consumes the answer, archive it (preferred):

```md
  > <!-- bot: question --> (archived to Bot Log)

## Bot Log
- 2026-02-04 Task: Deploy v2.0 to production | Q: Which CI job is failing? | A: integration
```

## Integration notes (minimal)

- Always mark bot-written content with `<!-- bot: ... -->`.
- Never delete/add lines inside an existing task item or description block.
- Never mark tasks complete unless the user explicitly confirms.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nitsujy",
  "slug": "todolist-md-clawdbot-copy",
  "displayName": "Todolist Md Clawdbot Copy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771095587133,
    "commit": "https://github.com/openclaw/skills/commit/077a66428c1110021b34d3364df5df23326e07b2"
  },
  "history": []
}
```

### scripts/todolist_agent_entrypoint.mjs

```
#!/usr/bin/env node
/**
 * todolist_agent_entrypoint.mjs
 *
 * Single-entry helper for todolist-md agent workflows against Google Drive.
 *
 * What it does:
 * - Download a markdown todo file from Drive (by fileId)
 * - (Optional) run an LLM step elsewhere and feed edited Markdown back here
 * - Safely write local changes with atomic write
 * - Upload updates back to the SAME Drive fileId (no duplicates)
 * - Revision gate via headRevisionId to avoid overwriting while you edit in Chrome
 *
 * Auth options:
 *   1) Managed OAuth (recommended): provide CLIENT_ID and CLIENT_SECRET.
 *      - First run prints an auth URL (copy to Telegram, open in browser, approve)
 *      - Paste the returned code back with --authCode
 *      - Script stores refresh_token in REFRESH_TOKEN_FILE (default: /root/clawd/.secrets/todolist_drive_oauth.json)
 *   2) Provide ACCESS_TOKEN directly (short-lived): ACCESS_TOKEN=...
 *   3) Provide REFRESH_TOKEN + CLIENT_ID + CLIENT_SECRET
 *      - REFRESH_TOKEN can be exported via: `gog auth tokens export <email> --out=...`
 */

import fs from 'node:fs';
import path from 'node:path';

function must(v, name) {
  if (!v) throw new Error(`Missing required env/arg: ${name}`);
  return v;
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const [k, v] = a.slice(2).split('=');
      if (v !== undefined) out[k] = v;
      else out[k] = argv[++i];
    } else {
      out._.push(a);
    }
  }
  return out;
}

function atomicWriteFileSync(targetPath, content) {
  const dir = path.dirname(targetPath);
  const base = path.basename(targetPath);
  const tmp = path.join(dir, `.${base}.tmp.${process.pid}`);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(tmp, content, 'utf8');
  fs.renameSync(tmp, targetPath);
}

async function oauthAccessTokenFromRefresh({ refreshToken, clientId, clientSecret }) {
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      client_id: clientId,
      client_secret: clientSecret,
      refresh_token: refreshToken,
      grant_type: 'refresh_token',
    }),
  });
  const json = await res.json();
  if (!res.ok) throw new Error(`Token exchange failed (${res.status}): ${JSON.stringify(json)}`);
  return json.access_token;
}

function buildAuthUrl({ clientId, scopes }) {
  const params = new URLSearchParams({
    client_id: clientId,
    redirect_uri: 'urn:ietf:wg:oauth:2.0:oob',
    response_type: 'code',
    scope: scopes.join(' '),
    access_type: 'offline',
    prompt: 'consent',
  });
  return `https://accounts.google.com/o/oauth2/v2/auth?${params.toString()}`;
}

async function exchangeAuthCodeForTokens({ clientId, clientSecret, code }) {
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      client_id: clientId,
      client_secret: clientSecret,
      code,
      redirect_uri: 'urn:ietf:wg:oauth:2.0:oob',
      grant_type: 'authorization_code',
    }),
  });
  const json = await res.json();
  if (!res.ok) throw new Error(`Auth code exchange failed (${res.status}): ${JSON.stringify(json)}`);
  return json;
}

async function driveGetMetadata({ fileId, accessToken }) {
  const url = new URL(`https://www.googleapis.com/drive/v3/files/${fileId}`);
  url.searchParams.set('fields', 'id,name,mimeType,modifiedTime,headRevisionId,size');
  const res = await fetch(url, { headers: { authorization: `Bearer ${accessToken}` } });
  const json = await res.json();
  if (!res.ok) throw new Error(`Drive metadata failed (${res.status}): ${JSON.stringify(json)}`);
  return json;
}

async function driveDownloadText({ fileId, accessToken }) {
  const url = new URL(`https://www.googleapis.com/drive/v3/files/${fileId}`);
  url.searchParams.set('alt', 'media');
  const res = await fetch(url, { headers: { authorization: `Bearer ${accessToken}` } });
  if (!res.ok) throw new Error(`Drive download failed (${res.status}): ${await res.text()}`);
  return await res.text();
}

async function driveUpdateText({ fileId, accessToken, name, mimeType, text }) {
  // multipart/related PATCH files.update
  const boundary = '----todolistBoundary' + Math.random().toString(16).slice(2);
  const metadata = { name, mimeType };

  const body =
    `--${boundary}\r\n` +
    `Content-Type: application/json; charset=UTF-8\r\n\r\n` +
    `${JSON.stringify(metadata)}\r\n` +
    `--${boundary}\r\n` +
    `Content-Type: ${mimeType}\r\n\r\n` +
    text + `\r\n` +
    `--${boundary}--\r\n`;

  const res = await fetch(
    `https://www.googleapis.com/upload/drive/v3/files/${fileId}?uploadType=multipart`,
    {
      method: 'PATCH',
      headers: {
        authorization: `Bearer ${accessToken}`,
        'content-type': `multipart/related; boundary=${boundary}`,
      },
      body,
    }
  );
  const out = await res.text();
  if (!res.ok) throw new Error(`Drive update failed (${res.status}): ${out}`);
  return out;
}

function applyEditsPlaceholder(originalText) {
  // Placeholder: integrate with your LLM workflow.
  // For now, no-op.
  return originalText;
}

async function ensureManagedOAuth({ refreshTokenFile, clientId, clientSecret, authCode }) {
  // Returns { refresh_token } when available.
  if (fs.existsSync(refreshTokenFile)) {
    const existing = JSON.parse(fs.readFileSync(refreshTokenFile, 'utf8'));
    if (existing?.refresh_token) return existing;
  }

  const scopes = ['https://www.googleapis.com/auth/drive'];

  if (!authCode) {
    const url = buildAuthUrl({ clientId, scopes });
    return {
      needsAuth: true,
      authUrl: url,
      refreshTokenFile,
      scope: scopes,
      howTo: `Open the URL, approve, then rerun with: --authCode <CODE>`
    };
  }

  const tokens = await exchangeAuthCodeForTokens({ clientId, clientSecret, code: authCode });
  if (!tokens.refresh_token) {
    throw new Error('No refresh_token returned. Try again with prompt=consent and ensure you approved access.');
  }
  const toSave = {
    created_at: new Date().toISOString(),
    scopes,
    refresh_token: tokens.refresh_token,
  };
  fs.mkdirSync(path.dirname(refreshTokenFile), { recursive: true });
  atomicWriteFileSync(refreshTokenFile, JSON.stringify(toSave, null, 2) + '\n');
  try { fs.chmodSync(refreshTokenFile, 0o600); } catch {}
  return toSave;
}

async function main() {
  const args = parseArgs(process.argv);

  const fileId = must(args.fileId || process.env.TODO_FILE_ID, 'fileId (or TODO_FILE_ID)');
  const outPath = args.out || process.env.OUT_PATH || `outputs/todolist-md/${fileId}.md`;

  // Auth inputs
  const refreshTokenFile = args.refreshTokenFile || process.env.REFRESH_TOKEN_FILE || '/root/clawd/.secrets/todolist_drive_oauth.json';
  const clientId = args.clientId || process.env.CLIENT_ID;
  const clientSecret = args.clientSecret || process.env.CLIENT_SECRET;
  const authCode = args.authCode || process.env.AUTH_CODE;

  let accessToken = process.env.ACCESS_TOKEN;

  // Managed OAuth path (recommended): if clientId/secret present, we can bootstrap refresh token.
  if (!accessToken && clientId && clientSecret) {
    const managed = await ensureManagedOAuth({ refreshTokenFile, clientId, clientSecret, authCode });
    if (managed.needsAuth) {
      console.log(JSON.stringify({ ok: false, action: 'needs_auth', ...managed }, null, 2));
      process.exitCode = 2;
      return;
    }
    accessToken = await oauthAccessTokenFromRefresh({
      refreshToken: managed.refresh_token,
      clientId,
      clientSecret,
    });
  }

  // Alternative path: supply refresh token directly
  if (!accessToken) {
    const refreshToken = process.env.REFRESH_TOKEN;
    if (refreshToken) {
      must(clientId, 'CLIENT_ID');
      must(clientSecret, 'CLIENT_SECRET');
      accessToken = await oauthAccessTokenFromRefresh({ refreshToken, clientId, clientSecret });
    }
  }

  must(accessToken, 'ACCESS_TOKEN (or managed OAuth via CLIENT_ID/CLIENT_SECRET)');

  // Revision gate: capture revision before download and before upload
  const meta1 = await driveGetMetadata({ fileId, accessToken });
  const text = await driveDownloadText({ fileId, accessToken });

  // Save local copy (atomic)
  atomicWriteFileSync(outPath, text);

  // Apply edits (placeholder)
  const edited = applyEditsPlaceholder(text);

  // If no change, skip upload
  if (edited === text) {
    console.log(JSON.stringify({ ok: true, action: 'noop', fileId, name: meta1.name, headRevisionId: meta1.headRevisionId }, null, 2));
    return;
  }

  const meta2 = await driveGetMetadata({ fileId, accessToken });
  if (meta2.headRevisionId && meta1.headRevisionId && meta2.headRevisionId !== meta1.headRevisionId) {
    console.log(JSON.stringify({
      ok: false,
      action: 'skip_due_to_remote_change',
      fileId,
      name: meta2.name,
      before: meta1.headRevisionId,
      now: meta2.headRevisionId,
    }, null, 2));
    process.exitCode = 3;
    return;
  }

  const mimeType = meta1.mimeType || 'text/markdown';
  const name = meta1.name || 'todo.md';
  const result = await driveUpdateText({ fileId, accessToken, name, mimeType, text: edited });
  console.log(JSON.stringify({ ok: true, action: 'updated', fileId, name, result }, null, 2));
}

main().catch((err) => {
  console.error(err?.stack || String(err));
  process.exit(1);
});
```

### scripts/todolist_drive_folder_agent.mjs

```
#!/usr/bin/env node
/**
 * todolist_drive_folder_agent.mjs
 *
 * Single-script folder runner (Google Drive) for todolist-md.
 *
 * Design goals:
 * - Node-only I/O pipeline (unified)
 * - Minimum tokens: do not call LLM unless a file changed; extract only open tasks
 * - Safe write-back: write ONLY into a dedicated bot section using <!-- bot: ... --> markers
 * - Avoid duplicates: overwrite-update via Drive API files.update(fileId)
 * - Avoid overwriting while you edit: revision gate via headRevisionId
 *
 * LLM integration mode (recommended here): two-stage handoff
 * - This script does NOT call any LLM.
 * - It can generate a compact LLM request JSON for OpenClaw (the agent runtime) to process.
 * - Then it can apply the produced suggestions JSON back into Drive.
 */

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

function must(v, name) {
  if (!v) throw new Error(`Missing required env/arg: ${name}`);
  return v;
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const [k, v] = a.slice(2).split('=');
      if (v !== undefined) out[k] = v;
      else out[k] = argv[++i];
    } else {
      out._.push(a);
    }
  }
  return out;
}

function atomicWriteFileSync(targetPath, content) {
  const dir = path.dirname(targetPath);
  const base = path.basename(targetPath);
  const tmp = path.join(dir, `.${base}.tmp.${process.pid}`);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(tmp, content, 'utf8');
  fs.renameSync(tmp, targetPath);
}

async function oauthAccessTokenFromRefresh({ refreshToken, clientId, clientSecret }) {
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      client_id: clientId,
      client_secret: clientSecret,
      refresh_token: refreshToken,
      grant_type: 'refresh_token',
    }),
  });
  const json = await res.json();
  if (!res.ok) throw new Error(`Token exchange failed (${res.status}): ${JSON.stringify(json)}`);
  return json.access_token;
}

function buildAuthUrl({ clientId, scopes }) {
  const params = new URLSearchParams({
    client_id: clientId,
    redirect_uri: 'urn:ietf:wg:oauth:2.0:oob',
    response_type: 'code',
    scope: scopes.join(' '),
    access_type: 'offline',
    prompt: 'consent',
  });
  return `https://accounts.google.com/o/oauth2/v2/auth?${params.toString()}`;
}

async function exchangeAuthCodeForTokens({ clientId, clientSecret, code }) {
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      client_id: clientId,
      client_secret: clientSecret,
      code,
      redirect_uri: 'urn:ietf:wg:oauth:2.0:oob',
      grant_type: 'authorization_code',
    }),
  });
  const json = await res.json();
  if (!res.ok) throw new Error(`Auth code exchange failed (${res.status}): ${JSON.stringify(json)}`);
  return json;
}

async function ensureManagedOAuth({ refreshTokenFile, clientId, clientSecret, authCode }) {
  if (fs.existsSync(refreshTokenFile)) {
    const existing = JSON.parse(fs.readFileSync(refreshTokenFile, 'utf8'));
    if (existing?.refresh_token) return existing;
  }

  const scopes = ['https://www.googleapis.com/auth/drive'];

  if (!authCode) {
    const url = buildAuthUrl({ clientId, scopes });
    return {
      needsAuth: true,
      authUrl: url,
      refreshTokenFile,
      scope: scopes,
      howTo: `Open the URL, approve, then rerun with: --authCode <CODE>`
    };
  }

  const tokens = await exchangeAuthCodeForTokens({ clientId, clientSecret, code: authCode });
  if (!tokens.refresh_token) {
    throw new Error('No refresh_token returned. Try again with prompt=consent and ensure you approved access.');
  }
  const toSave = {
    created_at: new Date().toISOString(),
    scopes,
    refresh_token: tokens.refresh_token,
  };
  fs.mkdirSync(path.dirname(refreshTokenFile), { recursive: true });
  atomicWriteFileSync(refreshTokenFile, JSON.stringify(toSave, null, 2) + '\n');
  try { fs.chmodSync(refreshTokenFile, 0o600); } catch {}
  return toSave;
}

async function driveGetMetadata({ fileId, accessToken }) {
  const url = new URL(`https://www.googleapis.com/drive/v3/files/${fileId}`);
  url.searchParams.set('fields', 'id,name,mimeType,modifiedTime,headRevisionId,size');
  const res = await fetch(url, { headers: { authorization: `Bearer ${accessToken}` } });
  const json = await res.json();
  if (!res.ok) throw new Error(`Drive metadata failed (${res.status}): ${JSON.stringify(json)}`);
  return json;
}

async function driveDownloadText({ fileId, accessToken }) {
  const url = new URL(`https://www.googleapis.com/drive/v3/files/${fileId}`);
  url.searchParams.set('alt', 'media');
  const res = await fetch(url, { headers: { authorization: `Bearer ${accessToken}` } });
  if (!res.ok) throw new Error(`Drive download failed (${res.status}): ${await res.text()}`);
  return await res.text();
}

async function driveUpdateText({ fileId, accessToken, name, mimeType, text }) {
  const boundary = '----todolistBoundary' + Math.random().toString(16).slice(2);
  const metadata = { name, mimeType };

  const body =
    `--${boundary}\r\n` +
    `Content-Type: application/json; charset=UTF-8\r\n\r\n` +
    `${JSON.stringify(metadata)}\r\n` +
    `--${boundary}\r\n` +
    `Content-Type: ${mimeType}\r\n\r\n` +
    text + `\r\n` +
    `--${boundary}--\r\n`;

  const res = await fetch(
    `https://www.googleapis.com/upload/drive/v3/files/${fileId}?uploadType=multipart`,
    {
      method: 'PATCH',
      headers: {
        authorization: `Bearer ${accessToken}`,
        'content-type': `multipart/related; boundary=${boundary}`,
      },
      body,
    }
  );
  const out = await res.text();
  if (!res.ok) throw new Error(`Drive update failed (${res.status}): ${out}`);
  return out;
}

function gogDriveLs(folderId) {
  const gogBin = process.env.GOG_BIN || '/home/linuxbrew/.linuxbrew/bin/gog';
  const envFile = '/root/clawd/.secrets/gog.env';

  let account = process.env.GOG_ACCOUNT || '';
  let pw = process.env.GOG_KEYRING_PASSWORD || '';

  if ((!account || !pw) && fs.existsSync(envFile)) {
    const text = fs.readFileSync(envFile, 'utf8');
    for (const line of text.split(/\r?\n/)) {
      const m = line.match(/^\s*([A-Z0-9_]+)=(.*)\s*$/);
      if (!m) continue;
      const k = m[1];
      let v = m[2];
      v = v.replace(/^"|"$/g, '');
      if (k === 'GOG_ACCOUNT' && !account) account = v;
      if (k === 'GOG_KEYRING_PASSWORD' && !pw) pw = v;
      if (k === 'GOG_BIN' && !process.env.GOG_BIN) process.env.GOG_BIN = v;
    }
  }

  if (!account) throw new Error('missing GOG_ACCOUNT (or set default via gog auth manage, or provide /root/clawd/.secrets/gog.env)');

  const cmd = [
    'sudo','-u','ubuntu','-H','env',
    `GOG_ACCOUNT=${account}`,
    `GOG_KEYRING_PASSWORD=${pw}`,
    gogBin,
    'drive','ls','--parent', folderId,'--json'
  ];
  const raw = execFileSync(cmd[0], cmd.slice(1), { encoding: 'utf8' });
  return JSON.parse(raw);
}

function loadJsonOrDefault(p, def) {
  try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return def; }
}

function saveJson(p, obj) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  atomicWriteFileSync(p, JSON.stringify(obj, null, 2) + '\n');
}

function extractOpenTasks(mdText, maxLines = 120) {
  const lines = mdText.split(/\r?\n/);
  const out = [];
  for (const line of lines) {
    if (line.startsWith('- [ ]')) out.push(line);
    if (out.length >= maxLines) break;
  }
  return out.join('\n');
}

function ensureBotSuggestedSection(mdText, sectionTitle, botBlock) {
  const marker = '<!-- bot: suggested -->';
  const titleLine = `## ${sectionTitle}`;

  if (mdText.includes(titleLine)) {
    const idx = mdText.indexOf(titleLine);
    const after = mdText.slice(idx);

    if (after.includes(marker)) {
      const start = mdText.indexOf(marker, idx);
      const before = mdText.slice(0, start);
      const rest = mdText.slice(start);
      const restLines = rest.split(/\r?\n/);

      const kept = [];
      kept.push(marker);
      const botLines = botBlock.split(/\r?\n/).filter(Boolean);
      kept.push(...botLines);

      let i = 1;
      for (; i < restLines.length; i++) {
        const ln = restLines[i];
        if (ln.startsWith('## ')) break;
      }
      const tail = restLines.slice(i).join('\n');
      return before + kept.join('\n') + (tail ? '\n' + tail : '') + (mdText.endsWith('\n') ? '\n' : '');
    }

    const lines = mdText.split(/\r?\n/);
    const out = [];
    for (let i = 0; i < lines.length; i++) {
      out.push(lines[i]);
      if (lines[i] === titleLine) {
        out.push(marker);
        out.push(...botBlock.split(/\r?\n/).filter(Boolean));
      }
    }
    return out.join('\n') + (mdText.endsWith('\n') ? '\n' : '');
  }

  const sep = mdText.endsWith('\n') ? '' : '\n';
  return mdText + sep + `\n${titleLine}\n${marker}\n${botBlock.trim()}\n`;
}

function sanitizeBotBlock(text, maxChars = 1200) {
  // Ensure we only write markdown list items / blockquotes; keep it short.
  const lines = String(text || '').split(/\r?\n/);
  const kept = [];
  for (const ln of lines) {
    if (ln.startsWith('- ') || ln.startsWith('  >') || ln.startsWith('> ')) kept.push(ln);
  }
  const out = kept.join('\n').trim();
  return out.slice(0, maxChars);
}

function fallbackBotSuggestedSection({ fileName, openTasks }) {
  const now = new Date().toISOString();
  const lines = [
    `- [ ] Review open tasks in ${fileName} (generated ${now})`,
  ];
  if (openTasks.trim()) {
    lines.push(`  > <!-- bot: note --> Open tasks sampled: ${openTasks.split(/\r?\n/).length}`);
  } else {
    lines.push(`  > <!-- bot: note --> No open tasks found`);
  }
  return lines.join('\n');
}

async function main() {
  const args = parseArgs(process.argv);

  const folderId = must(args.folderId || process.env.ROOT_FOLDER_ID, 'folderId (or ROOT_FOLDER_ID)');
  const statePath = args.state || process.env.STATE_PATH || 'outputs/todolist-md/folder_state.json';
  const requestOut = args.requestOut || process.env.REQUEST_OUT || 'outputs/todolist-md/llm_request.json';
  const suggestionsIn = args.suggestionsIn || process.env.SUGGESTIONS_IN || '';

  const sectionTitle = args.sectionTitle || process.env.BOT_SECTION_TITLE || 'Tasks (bot-suggested)';
  const dryRun = !!(args.dryRun || process.env.DRY_RUN);
  const onlyName = args.onlyName || process.env.ONLY_NAME; // e.g. vyond.md

  const mode = args.mode || process.env.MODE || (suggestionsIn ? 'apply' : 'prepare');

  const refreshTokenFile = args.refreshTokenFile || process.env.REFRESH_TOKEN_FILE || '/root/clawd/.secrets/todolist_drive_oauth.json';
  const clientId = args.clientId || process.env.CLIENT_ID;
  const clientSecret = args.clientSecret || process.env.CLIENT_SECRET;
  const authCode = args.authCode || process.env.AUTH_CODE;

  let accessToken = process.env.ACCESS_TOKEN;
  if (!accessToken) {
    must(clientId, 'CLIENT_ID');
    must(clientSecret, 'CLIENT_SECRET');
    const managed = await ensureManagedOAuth({ refreshTokenFile, clientId, clientSecret, authCode });
    if (managed.needsAuth) {
      console.log(JSON.stringify({ ok: false, action: 'needs_auth', ...managed }, null, 2));
      process.exitCode = 2;
      return;
    }
    accessToken = await oauthAccessTokenFromRefresh({ refreshToken: managed.refresh_token, clientId, clientSecret });
  }

  const listing = gogDriveLs(folderId);
  const files = listing.files || listing.items || [];

  const state = loadJsonOrDefault(statePath, { files: {}, lastRunAtUtc: null });
  const stFiles = state.files || {};

  let mdFiles = files.filter(f => (f?.mimeType === 'text/markdown') || (f?.name || '').endsWith('.md'));
  if (onlyName) mdFiles = mdFiles.filter(f => f.name === onlyName);

  const changed = [];
  for (const f of mdFiles) {
    const fid = f.id;
    if (!fid) continue;
    const prev = stFiles[fid] || {};
    if (prev.modifiedTime !== f.modifiedTime || prev.size !== f.size) {
      changed.push(f);
    }
  }

  const report = {
    ok: true,
    folderId,
    onlyName: onlyName || null,
    totalMarkdown: mdFiles.length,
    changedCount: changed.length,
    changed: changed.map(f => ({ id: f.id, name: f.name, modifiedTime: f.modifiedTime, size: f.size })),
    dryRun,
    mode,
  };

  // Track all seen files in state
  for (const f of mdFiles) {
    stFiles[f.id] = { modifiedTime: f.modifiedTime, size: f.size };
  }

  if (mode === 'prepare') {
    if (changed.length === 0) {
      state.lastRunAtUtc = new Date().toISOString();
      state.files = stFiles;
      saveJson(statePath, state);
      console.log(JSON.stringify({ ...report, action: 'noop' }, null, 2));
      return;
    }

    // Build compact LLM request payload for OpenClaw to process.
    const items = [];
    for (const f of changed) {
      const fileId = f.id;
      const text = await driveDownloadText({ fileId, accessToken });
      const openTasks = extractOpenTasks(text, 120);
      items.push({
        fileId,
        name: f.name,
        sectionTitle,
        openTasks,
        // helpful for applying gate later
        hint: {
          modifiedTime: f.modifiedTime,
          size: f.size,
        }
      });
    }

    const req = {
      schema: 'todolist-md.llm_request.v1',
      folderId,
      createdAtUtc: new Date().toISOString(),
      instructions: {
        model: 'gpt4o',
        outputFormat: 'markdown_list_only',
        rules: [
          'Return ONLY Markdown list items and optional indented blockquotes.',
          'Do NOT rewrite the whole file.',
          'Do NOT mark tasks complete.',
          'Keep suggestions short and actionable.',
          'You may use bot markers inside blockquotes only, e.g. > <!-- bot: note --> ...'
        ],
      },
      items,
    };

    saveJson(requestOut, req);
    state.lastRunAtUtc = new Date().toISOString();
    state.files = stFiles;
    saveJson(statePath, state);

    console.log(JSON.stringify({ ...report, action: 'prepared', requestOut, items: items.map(i => ({ fileId: i.fileId, name: i.name, openTasksLines: i.openTasks ? i.openTasks.split(/\r?\n/).length : 0 })) }, null, 2));
    return;
  }

  if (mode !== 'apply') throw new Error(`Unknown mode: ${mode}`);
  must(suggestionsIn, 'suggestionsIn (or SUGGESTIONS_IN) when mode=apply');

  const sugg = loadJsonOrDefault(suggestionsIn, null);
  if (!sugg || sugg.schema !== 'todolist-md.llm_suggestions.v1') {
    throw new Error('Invalid suggestions JSON. Expect schema todolist-md.llm_suggestions.v1');
  }

  // APPLY mode intentionally does NOT require Drive "changed" detection.
  // We apply suggestions to the fileIds explicitly provided in suggestionsIn.
  const results = [];
  for (const s of sugg.items || []) {
    const fileId = s.fileId;
    const suggested = sanitizeBotBlock(s.suggested_markdown || '');
    if (!fileId || !suggested) {
      results.push({ fileId, name: s.name, action: 'skip_missing_suggestion' });
      continue;
    }

    const meta1 = await driveGetMetadata({ fileId, accessToken });
    const text = await driveDownloadText({ fileId, accessToken });
    const edited = ensureBotSuggestedSection(text, sectionTitle, suggested);

    if (edited === text) {
      results.push({ fileId, name: s.name, action: 'no_change' });
      continue;
    }

    const meta2 = await driveGetMetadata({ fileId, accessToken });
    if (meta2.headRevisionId && meta1.headRevisionId && meta2.headRevisionId !== meta1.headRevisionId) {
      results.push({ fileId, name: s.name, action: 'skip_due_to_remote_change', before: meta1.headRevisionId, now: meta2.headRevisionId });
      continue;
    }

    if (dryRun) {
      results.push({ fileId, name: s.name, action: 'dry_run_would_update', botPreview: suggested.slice(0, 300) });
      continue;
    }

    const mimeType = meta1.mimeType || 'text/markdown';
    const name = meta1.name || s.name || 'todo.md';
    await driveUpdateText({ fileId, accessToken, name, mimeType, text: edited });
    results.push({ fileId, name: s.name, action: 'updated' });
  }

  console.log(JSON.stringify({ ...report, action: 'applied', results }, null, 2));
}

main().catch((err) => {
  console.error(err?.stack || String(err));
  process.exit(1);
});
```

### scripts/todolist_review_drive.py

```python
#!/usr/bin/env python3
"""todolist_review_drive.py

Code-first change detection for todolist-md Markdown files in Google Drive.

Goal:
- Avoid LLM/token usage unless a file actually changed since last review.
- Maintain a local state file keyed by Drive fileId.

This script intentionally does NOT call an LLM.
It only:
1) Lists files in a Drive folder (rootFolderId)
2) Compares modifiedTime/size to stored state
3) Optionally downloads changed files and updates a top-of-file last_review header

Notes:
- `gog drive search` is full-text search; for folder listing use `gog drive ls --parent <folderId> --json`. (gog v0.9.0+)
- Requires `gog` already authenticated for Drive.

Example:
  ./scripts/todolist_review_drive.py \
    --root-folder-id 1bqC8mceie8KsqjVMKEcJUPPBRopU9uwu \
    --state ./outputs/todolist_review_state.json \
    --write-last-review
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
from pathlib import Path
from typing import Dict, Any, List


def iso_utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sh(cmd: List[str], env: Dict[str, str] | None = None) -> str:
    out = subprocess.check_output(cmd, env=env, text=True)
    return out


def gog_env() -> Dict[str, str]:
    # Use same pattern as TOOLS.md: run as ubuntu and pass GOG_ACCOUNT/GOG_KEYRING_PASSWORD.
    # Here we just forward current environment; caller should export vars.
    env = os.environ.copy()
    if not env.get("GOG_BIN"):
        env["GOG_BIN"] = "/home/linuxbrew/.linuxbrew/bin/gog"
    return env


def gog_drive_ls(folder_id: str) -> List[Dict[str, Any]]:
    env = gog_env()
    gog = env["GOG_BIN"]
    cmd = [
        "sudo",
        "-u",
        "ubuntu",
        "-H",
        "env",
        f"GOG_ACCOUNT={env.get('GOG_ACCOUNT','')}",
        f"GOG_KEYRING_PASSWORD={env.get('GOG_KEYRING_PASSWORD','')}",
        gog,
        "drive",
        "ls",
        "--parent",
        folder_id,
        "--json",
    ]
    raw = sh(cmd)
    data = json.loads(raw)
    # gog v0.9.0 shape: {"files":[...]} or {"items":[...]}
    return data.get("files") or data.get("items") or []


def gog_drive_download(file_id: str, out_path: Path) -> None:
    env = gog_env()
    gog = env["GOG_BIN"]
    cmd = [
        "sudo",
        "-u",
        "ubuntu",
        "-H",
        "env",
        f"GOG_ACCOUNT={env.get('GOG_ACCOUNT','')}",
        f"GOG_KEYRING_PASSWORD={env.get('GOG_KEYRING_PASSWORD','')}",
        gog,
        "drive",
        "download",
        file_id,
        "--out",
        str(out_path),
    ]
    sh(cmd)


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def ensure_last_review_header(text: str, stamp: str, root_folder_id: str, model: str) -> str:
    """Option B behavior:
    - If header exists in first ~5 lines: update it in-place.
    - If header does not exist: insert at very top.

    Caller should only choose insertion when user opted into Option B.
    """
    header_prefix = "<!-- bot: last_review -->"
    header_line = f"{header_prefix} {stamp} root={root_folder_id} model={model}"

    lines = text.splitlines()
    scan = min(5, len(lines))
    for i in range(scan):
        if lines[i].startswith(header_prefix):
            lines[i] = header_line
            return "\n".join(lines) + ("\n" if text.endswith("\n") else "")

    # Insert at top
    return header_line + "\n" + text


def load_state(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {"files": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root-folder-id", required=True)
    ap.add_argument("--state", required=True)
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--write-last-review", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    state_path = Path(args.state)
    state = load_state(state_path)
    files_state = state.setdefault("files", {})

    files = gog_drive_ls(args.root_folder_id)
    # only markdown-ish
    md_files = [f for f in files if (f.get("name", "").endswith(".md") or f.get("mimeType") == "text/markdown")]

    changed: List[Dict[str, Any]] = []
    for f in md_files:
        fid = f.get("id")
        if not fid:
            continue
        mtime = f.get("modifiedTime")
        size = f.get("size")
        prev = files_state.get(fid, {})
        if prev.get("modifiedTime") != mtime or prev.get("size") != size:
            changed.append(f)

    print(json.dumps({
        "rootFolderId": args.root_folder_id,
        "totalMarkdown": len(md_files),
        "changed": [{"id": f.get("id"), "name": f.get("name"), "modifiedTime": f.get("modifiedTime"), "size": f.get("size")} for f in changed]
    }, indent=2))

    # Update state for unchanged too (so new files are tracked)
    for f in md_files:
        fid = f.get("id")
        files_state.setdefault(fid, {})
        files_state[fid]["modifiedTime"] = f.get("modifiedTime")
        files_state[fid]["size"] = f.get("size")

    # Optionally stamp header on changed files
    if args.write_last_review and changed:
        stamp = iso_utc_now()
        for f in changed:
            fid = f["id"]
            tmp = Path(f"/tmp/{fid}.md")
            gog_drive_download(fid, tmp)
            old = tmp.read_text(encoding="utf-8")
            new = ensure_last_review_header(old, stamp, args.root_folder_id, args.model)
            if sha256_text(old) == sha256_text(new):
                continue
            if args.dry_run:
                print(f"[dry-run] would update last_review header for {f.get('name')} ({fid})")
            else:
                # NOTE: actual upload/in-place update should be implemented by the agent using Drive API files.update.
                # We intentionally do not embed secrets/token logic here.
                tmp.write_text(new, encoding="utf-8")
                print(f"[needs-agent-upload] updated local copy for {f.get('name')} ({fid})")

    state["lastScanAtUtc"] = iso_utc_now()
    save_state(state_path, state)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

