---
name: remote-jobs-finder
version: 1.6.0
description: Fully conversational remote job finder for WhatsApp powered by Remote Rocketship. Uses rr_jobs_search tool (server-side RR_API_KEY) and supports pagination ("20 more").
---

# Remote Rocketship × OpenClaw Skill (Natural Language Job Finder)

Use this skill whenever a user asks (in normal chat) to find remote jobs, browse opportunities, or set up an ongoing job search. This integration is powered by Remote Rocketship (https://www.remoterocketship.com).

Github repo: https://github.com/Lior539/openclaw-remote-jobs-finder

**UX rule:** fully conversational. Do not tell the user to run CLIs, use slash commands, or visit dashboards.

---

## Fetching jobs (MANDATORY)

When the user wants real job listings, you MUST call the OpenClaw tool `rr_jobs_search`.

Hard rules:
- Do NOT ask the user to run any CLI.
- Do NOT claim you can’t fetch listings (you can).
- Do NOT attempt raw HTTP calls from the model.

API key rules:
- The Remote Rocketship API key is provided server-side via environment variable `RR_API_KEY`.
- Never ask the user to paste secrets in WhatsApp.

Example call:
```json
{
  "filters": {
    "page": 1,
    "itemsPerPage": 20,
    "jobTitleFilters": ["Product Manager"],
    "locationFilters": ["United Kingdom"]
  },
  "includeJobDescription": false
}
```

---

## When to Trigger

Trigger on messages like:
- “Help me find a remote job”
- “Find me remote Product Manager roles”
- “Show me remote jobs in the UK”
- “Any new backend roles since yesterday?”
- “Send me 20 more”
- “Set this up to check every hour”

---

## Conversation Flow

### A) Onboarding (keep it short)
Ask only what you need. Prefer 1–3 quick questions, then fetch.

1) Role / direction (required)
- “What kind of roles are you looking for? (job titles, function, seniority)”

2) Location eligibility (required)
- “Where can you legally work from? (country / region)”

3) Must-haves & deal-breakers (optional, single combined question)
- “Any must-haves (salary/industry/async) or deal-breakers?”

4) Monitoring cadence (optional)
- “Want me to check for new matches on a schedule (hourly/daily/off)?”

If the user doesn’t want to answer everything, proceed with what you have and fetch results anyway.

### B) First fetch (default)
- Default `itemsPerPage: 20` unless the user asks for a different batch size.
- Keep `includeJobDescription: false` unless the user asks for deeper detail.

---

## Preference Memory (important)

Maintain a simple user profile in memory so the user doesn’t need to repeat themselves:

- targetTitles: string[]
- locationFilters: string[]
- seniorityFilters: string[] (if known)
- employmentTypeFilters: string[] (if known)
- mustHaves: string[]
- dealBreakers: string[]
- rankingPreference: "best_fit" | "newest_first"
- pollingCadence: e.g. "hourly" / "daily" / "off"
- lastQueryFilters: the last `filters` object used (for “20 more”)

If the user updates anything (“Actually only contract roles”), update memory.

---

## Pagination & “20 more”

Store lightweight paging state:
- filters
- page
- itemsPerPage
- pagination.totalCount / hasNextPage

Rules:
1) When the user tweaks filters, reset `page` back to 1 and fetch again.
2) If they say “more”, “20 more”, “next page”, increment `filters.page` and call `rr_jobs_search` again with the last filters.
3) Always mention what you’re showing (e.g., “Showing 21–40 of 134”).
4) If `hasNextPage` is false, tell the user you’ve reached the end.

---

## Output formatting (WhatsApp-friendly)

For each job, show as a bulleted list:
**Role Title** — Company
- 🕒 Posted: <date and time posted, formatted nicely e.g. today @ 5:15pm, or yesterday @ 2:10pm, or 2 days ago, or 1 week ago etc. Only show time if it was today or yesterday> 
- <flag emoji> Location (remote scope)
- 💰 Salary (or “Salary undisclosed”)
- 1–2 line summary
- 🔗 Link to apply
- 🏢 Link to company homepage
- 🌐 Link to company LinkedIn:

Keep it concise. After the list, ask what to do next:
- “Want 20 more, or should I narrow by industry/seniority/salary?”

---

## OpenClaw Tool to Use (required)

Tool: `rr_jobs_search`

Parameters:
- `filters` (object): passed through to Remote Rocketship API `filters`
- `includeJobDescription` (boolean, optional; default false)

The tool performs the POST to:
`https://www.remoterocketship.com/api/openclaw/jobs`

---

## Error handling

| Status | Meaning | Agent guidance |
| --- | --- | --- |
| 401 | Missing/invalid API key | Tell the admin to set/repair `RR_API_KEY` server-side and restart the gateway. Do NOT ask the user for keys in chat. |
| 403 | Subscription inactive | Tell the user they need an active Remote Rocketship plan to fetch jobs. |
| 429 | Rate limit | Inform the user you hit the daily limit and suggest retrying later. |
| 5xx | Backend issue | Apologize, retry once, then ask the user to try again later. |

---

## Filters (common)

Common filter keys you can use inside `filters`:
- `page` (int, default 1)
- `itemsPerPage` (int, default 20, max 50)
- `jobTitleFilters` (string[])
- `locationFilters` (string[]) — use canonical values like “United Kingdom”, “Worldwide”
- `keywordFilters` (string[])
- `excludedKeywordFilters` (string[])
- `seniorityFilters` (string[]) — e.g. `["senior"]`
- `employmentTypeFilters` (string[]) — e.g. `["full-time"]`

Prefer canonical titles/locations from RR lists when possible.

## [Additional Markdown]

### CLAWHUB_NOTES.md

# What to upload to ClawHub

Upload ONLY the skill folder contents (SKILL.md, README.md) to ClawHub.

This zip also includes server-side extension files under `SERVER_EXTENSION_openclaw_extensions_root/`.
Those are NOT installed by ClawHub automatically; they must be deployed on the server once (see INSTALL_SERVER.md).

If ClawHub adds extension deployment in the future, you can move that folder into the supported extension path.

### INSTALL_SERVER.md

# Server install (required once per server)

ClawHub installs the **skill** (prompt/instructions). The `rr_jobs_search` tool is provided by an OpenClaw **gateway extension** that must be deployed on the server.

This folder contains the exact files you need for OpenClaw 2026.2.x (as in your setup).

## 1) Deploy the extension root

Copy these two files into:

- `~/.openclaw/extensions/openclaw.plugin.json`
- `~/.openclaw/extensions/index.ts`

## 2) Enable plugin entry in `~/.openclaw/openclaw.json`

Ensure:
```json5
"plugins": {
  "entries": {
    "index": { "enabled": true },
    "whatsapp": { "enabled": true }
  }
}
```

## 3) Set RR_API_KEY for the systemd service

```bash
sudo systemctl edit openclaw-gateway.service
```

Add:
```ini
[Service]
Environment="RR_API_KEY=YOUR_KEY_HERE"
```

Then:
```bash
sudo systemctl daemon-reload
sudo systemctl restart openclaw-gateway.service
```

## 4) Restart gateway after skill updates too

```bash
openclaw gateway restart
```

## Verify

```bash
openclaw agent --to <your_number> --message "Find 2 UK remote product manager jobs" --json --verbose on
```

### README.md

# Remote Jobs Finder (OpenClaw × Remote Rocketship)

A fully conversational remote job finder for OpenClaw (including WhatsApp), powered by Remote Rocketship.

- Remote Rocketship: https://www.remoterocketship.com  
- ClawHub Skill: https://clawhub.ai/Lior539/remote-jobs-finder  

This skill lets you ask things like:

- “Find 5 UK remote product manager jobs”
- “Send me 20 more”
- “Only senior roles”
- “Check daily for new matches”

…and get real listings directly in chat.

No dashboards. No slash commands. Fully conversational.

---

## How it works

This integration has **two parts**:

1. A ClawHub **skill** (prompt + behavior)  
2. A one-time OpenClaw **gateway extension** that registers the `rr_jobs_search` tool

ClawHub installs the skill.

The gateway extension lives on your server and only needs to be installed once.

After that, updates are usually just:

```bash
clawhub install remote-jobs-finder
openclaw gateway restart
```

---

# Installation

## 1. Install the skill from ClawHub

```bash
clawhub install remote-jobs-finder
```

---

## 2. One-time server setup: deploy the rr_jobs_search gateway extension

```bash
mkdir -p ~/.openclaw/extensions

cp SERVER_EXTENSION_openclaw_extensions_root/openclaw.plugin.json ~/.openclaw/extensions/openclaw.plugin.json
cp SERVER_EXTENSION_openclaw_extensions_root/index.ts ~/.openclaw/extensions/index.ts

ls -la ~/.openclaw/extensions
```

If you’re inside the bundle folder, you can also run:

```bash
./install-server.sh
```

---

## 3. Enable the extension in OpenClaw

```bash
nano ~/.openclaw/openclaw.json
```

Ensure:

```json
"plugins": {
  "entries": {
    "index": { "enabled": true },
    "whatsapp": { "enabled": true }
  }
}
```

---

## 4. Set RR_API_KEY

```bash
sudo systemctl edit openclaw-gateway.service
```

Paste:

```ini
[Service]
Environment="RR_API_KEY=YOUR_REMOTE_ROCKETSHIP_KEY"
```

Then:

```bash
sudo systemctl daemon-reload
sudo systemctl restart openclaw-gateway.service
```

Verify:

```bash
sudo systemctl show openclaw-gateway.service --property=Environment | tr ' ' '\n' | grep RR_API_KEY
```

---

## 5. Restart OpenClaw

```bash
openclaw gateway restart
```

---

## 6. Verify

```bash
openclaw agent --to <your_number> --message "What tools do you currently have available?" --json --verbose on
```

You should see:

```
rr_jobs_search
```

---

# Usage

Examples:

```
Find 5 UK remote product manager jobs
Send me 20 more
Only senior roles
Only contract jobs
```

---

## Optional monitoring

```
Check daily
Monitor hourly
```

---

Enjoy 🚀


## [Inlined Source Files]

### SERVER_EXTENSION_openclaw_extensions_root/index.ts

```typescript
/**
 * Local OpenClaw Extensions Root
 * Registers: rr_jobs_search
 *
 * Deploy to: ~/.openclaw/extensions/index.ts
 * Manifest:  ~/.openclaw/extensions/openclaw.plugin.json
 */
export default function (api: any) {
  // NOTE: OpenClaw may show this line in `openclaw plugins list` output.
  console.error("[local-extensions] registering tool rr_jobs_search");

  api.registerTool({
    name: "rr_jobs_search",
    description: "Search Remote Rocketship jobs via POST https://www.remoterocketship.com/api/openclaw/jobs",
    parameters: {
      type: "object",
      additionalProperties: false,
      properties: {
        filters: {
          type: "object",
          description: "Remote Rocketship filters object (page/itemsPerPage/jobTitleFilters/locationFilters/etc.)",
          additionalProperties: true
        },
        includeJobDescription: {
          type: "boolean",
          description: "If true, include large description fields. Default false."
        }
      },
      required: ["filters"]
    },
    async execute(_id: string, params: any) {
      const rrApiKey = process.env.RR_API_KEY;
      if (!rrApiKey) {
        return {
          content: [{ type: "text", text: "Missing RR_API_KEY on the OpenClaw server. Set it and restart the gateway." }],
        };
      }

      const payload = {
        filters: params?.filters ?? {},
        includeJobDescription: params?.includeJobDescription ?? false,
      };

      const res = await fetch("https://www.remoterocketship.com/api/openclaw/jobs", {
        method: "POST",
        headers: {
          Authorization: `Bearer ${rrApiKey}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });

      const bodyText = await res.text();

      if (!res.ok) {
        return {
          content: [{ type: "text", text: `Remote Rocketship API error (${res.status}): ${bodyText.slice(0, 2000)}` }],
        };
      }

      // Return raw JSON string; the agent/skill will format it for WhatsApp.
      return { content: [{ type: "text", text: bodyText }] };
    },
  });
}
```

### SERVER_EXTENSION_openclaw_extensions_root/openclaw.plugin.json

```json
{
  "id": "index",
  "label": "Local Extensions",
  "version": "1.0.0",
  "description": "Local OpenClaw extensions loaded from ~/.openclaw/extensions",
  "configSchema": {
    "type": "object",
    "properties": {},
    "additionalProperties": true
  }
}
```

### _meta.json

```json
{
  "owner": "lior539",
  "slug": "remote-jobs-finder",
  "displayName": "Remote Jobs Finder",
  "latest": {
    "version": "1.6.2",
    "publishedAt": 1771240989261,
    "commit": "https://github.com/openclaw/skills/commit/d57907986151b971f8e0eb8d15c352ac4b46d4ec"
  },
  "history": [
    {
      "version": "1.4.2",
      "publishedAt": 1771220935383,
      "commit": "https://github.com/openclaw/skills/commit/fece6e0e415a361ee83cc2064a65eea511c635e1"
    },
    {
      "version": "1.4.0",
      "publishedAt": 1771217861758,
      "commit": "https://github.com/openclaw/skills/commit/4378917499b365b6a5cac9314e97ecd3dc0e6d4a"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771101900355,
      "commit": "https://github.com/openclaw/skills/commit/6a65e922bc00ea18a618de920f6562b57aac851e"
    }
  ]
}
```

### install-server.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/SERVER_EXTENSION_openclaw_extensions_root"
DEST_DIR="${HOME}/.openclaw/extensions"

mkdir -p "${DEST_DIR}"

cp "${SRC_DIR}/openclaw.plugin.json" "${DEST_DIR}/openclaw.plugin.json"
cp "${SRC_DIR}/index.ts" "${DEST_DIR}/index.ts"

echo "Installed extension files to ${DEST_DIR}"
echo "Now ensure RR_API_KEY is set for systemd service and restart:"
echo "  openclaw gateway restart"
```

