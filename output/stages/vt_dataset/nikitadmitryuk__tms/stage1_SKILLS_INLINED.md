---
name: tms
version: "1.0.5"
description: Manage downloads via Telegram Media Server (TMS) REST API — add by URL (video/magnet/torrent), list, delete, search torrents.
metadata:
  {"openclaw":{"requires":{"env":[]},"primaryEnv":"TMS_API_URL"}}
---

# TMS (Telegram Media Server) API skill

Use this skill when the user wants to add downloads, check download status, stop a download, or search for torrents via the TMS backend. All requests go to the TMS REST API.

**How to use:** This skill does not add a "tms" command. The agent must make HTTP requests (GET/POST/DELETE) to the endpoints below. **Base URL:** use env `TMS_API_URL` if set; otherwise when TMS and OpenClaw run on the **same host**, use default **`http://127.0.0.1:8080`** (TMS default API listen). Do not add a trailing slash. To get the full API contract, fetch **`{base_url}/api/v1/openapi-llm.yaml`** (e.g. `http://127.0.0.1:8080/api/v1/openapi-llm.yaml`).

## Configuration

- **Base URL:** optional. From env `TMS_API_URL` (e.g. `http://tms-host:8080`). When not set and agent runs on the same host as TMS, use **`http://127.0.0.1:8080`** (TMS default).
- **Authentication:** optional. When TMS and OpenClaw run on the **same host**, TMS accepts requests from localhost without a key — `TMS_API_KEY` can be omitted. When OpenClaw runs on another host (or you want auth), set `TMS_API_KEY` and send every API request with either `Authorization: Bearer <TMS_API_KEY>` or header `X-API-Key: <TMS_API_KEY>`.

## Operations

1. **Health check** — `GET {TMS_API_URL}/api/v1/health` — returns `{"status":"ok"}` if the API is up.

2. **List downloads** — `GET {TMS_API_URL}/api/v1/downloads` — returns a JSON array of downloads with `id`, `title`, `status` (queued, downloading, converting, completed, failed, stopped), `progress`, `conversion_progress`, `error` (if failed), `position_in_queue` (if queued). Snapshot is best-effort.

3. **Add download** — `POST {TMS_API_URL}/api/v1/downloads` with JSON body `{"url": "<url>", "title": "<optional>"}`. URL can be: video URL (yt-dlp), magnet link (`magnet:...`), .torrent file URL, or (when Prowlarr is configured on TMS) Prowlarr proxy download URL. Prefer **magnet** from search results when adding a torrent. Optional `title` overrides the display name (e.g. from search result). For magnets without a display name in the link, the default title is "Magnet download"; size may show 0 until metadata is received; the status circle is yellow until resolved. Response: `201` with `{"id": <number>, "title": "<string>"}`. Use `id` for delete or status.

4. **Delete download** — `DELETE {TMS_API_URL}/api/v1/downloads/{id}` — stops and removes the download. Response: `204` no body. `id` is the numeric id from the add response or list.

5. **Search torrents** — `GET {TMS_API_URL}/api/v1/search?q=<query>&limit=20&quality=1080` — requires Prowlarr configured on TMS. `q` is required; `limit` (1–100, default 20) and `quality` (optional filter) may be used. Returns array of `{title, size, magnet, torrent_url, indexer_name, peers}`. When adding a download from search, use the **magnet** field in POST /downloads (or torrent_url if it is a direct .torrent link). You may pass `title` from the result for a clearer name in the list.

## Full API spec for tools

**Exact URL:** `{base_url}/api/v1/openapi-llm.yaml` where base_url is `TMS_API_URL` if set, else `http://127.0.0.1:8080` for same-host. Example: `http://127.0.0.1:8080/api/v1/openapi-llm.yaml`. Use this to get the full contract (parameters, schemas, examples) when building or invoking API calls.

## Webhook (optional)

If TMS is configured with `TMS_WEBHOOK_URL` pointing to an endpoint OpenClaw can receive, TMS will POST to that URL when a download completes, fails, or is stopped. Body: `id`, `title`, `status` (completed|failed|stopped), `error` (if failed), `event_id` (UUID). When `TMS_WEBHOOK_TOKEN` is set in TMS config, TMS sends `Authorization: Bearer <TMS_WEBHOOK_TOKEN>` (required for OpenClaw gateway hooks). Delivery is best-effort (no guaranteed delivery). Use this to notify the user in chat when a download finishes.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this skill are documented here.

## [1.0.4] - Optional TMS_API_URL (default for same-host)

- **TMS_API_URL is optional:** When agent and TMS run on the same host, default base URL is `http://127.0.0.1:8080` (TMS default API listen). No env vars are required for same-host; skill metadata `requires.env` is now `[]`.

## [1.0.3] - Optional API key, clearer spec URL

- **TMS_API_KEY is optional:** When TMS and OpenClaw run on the same host, requests from localhost are accepted without a key; only `TMS_API_URL` was required (now also optional).
- **OpenAPI spec for agents:** SKILL.md now states exactly where to get the API contract: `{base_url}/api/v1/openapi-llm.yaml` (with default for same-host).

## [1.0.2] - Version bump

- Version bump (1.0.1 was already released).

## [1.0.1] - Webhook auth for OpenClaw

- **Webhook:** TMS now supports optional `TMS_WEBHOOK_TOKEN`; when set, TMS sends `Authorization: Bearer <token>` when calling `TMS_WEBHOOK_URL`, so OpenClaw gateway hooks can authenticate the request. Skill README and SKILL.md updated with webhook setup (URL + token, hooks mapping).

## [1.0.0] - Initial release

- TMS REST API skill: add downloads (video URL, magnet, .torrent), list downloads, delete download, search torrents (Prowlarr).
- Configuration via `TMS_API_URL` and `TMS_API_KEY`.
- Optional webhook support for completion/failure/stopped events.

### README.md

# OpenClaw skill: TMS (Telegram Media Server)

This skill teaches OpenClaw to use the **Telegram Media Server (TMS)** REST API: add downloads by URL (video, magnet, .torrent), list downloads, delete a download, and search torrents. You need a running TMS instance; this skill only sends HTTP requests to it.

## What is Telegram Media Server?

**Telegram Media Server** is a Telegram bot that accepts links to streaming video or torrent files, downloads them (via yt-dlp and aria2), and can distribute content on your local network via a DLNA server (e.g. minidlna). It supports yt-dlp–compatible video URLs, magnet links, and .torrent files, with optional Prowlarr integration for torrent search.

This **OpenClaw skill** talks to the same TMS backend over its REST API. Instead of using the Telegram bot, you can ask your OpenClaw agent to add downloads, list status, remove a download, or search torrents — all via natural language in chat. When agent and TMS run on the same host, no config is required (default API URL `http://127.0.0.1:8080`, no key). The skill does not install any code or run binaries.

**Install Telegram Media Server** (required before using this skill):

- **Repository:** [github.com/NikitaDmitryuk/telegram-media-server](https://github.com/NikitaDmitryuk/telegram-media-server)
- Clone, build, and configure as described in the project [README](https://github.com/NikitaDmitryuk/telegram-media-server#readme). The TMS REST API is enabled by default. When TMS and OpenClaw run on the same host, requests from localhost are accepted without a key; for access from another host set `TMS_API_KEY` in TMS `.env` and ensure the API listen address (`TMS_API_LISTEN`) is reachable from where OpenClaw runs.

## What it does

The skill lets your OpenClaw agent talk to a running TMS instance over its REST API. The agent can:

- **Add downloads** — by video URL (yt-dlp), magnet link, or .torrent URL.
- **List downloads** — see status (queued, downloading, converting, completed, failed, stopped), progress, and errors.
- **Delete a download** — stop and remove by ID.
- **Search torrents** — when TMS has Prowlarr configured, search indexers and add results as downloads.

All requests use the TMS API base URL and API key you configure. The skill does not emulate the Telegram bot; it uses the same backend via HTTP.

## Requirements

- A running **Telegram Media Server** with the API enabled (`TMS_API_ENABLED=true`) and network access from the machine where OpenClaw runs. When TMS and OpenClaw are on the same host, `TMS_API_KEY` is not required (localhost requests are accepted without auth); for remote access set `TMS_API_KEY` in TMS config.
- **Environment variables** for the agent: both optional when TMS and OpenClaw are on the same host — then default base URL is `http://127.0.0.1:8080` and no key is needed. Otherwise: `TMS_API_URL` (e.g. `http://tms-host:8080`) and optionally `TMS_API_KEY` (same value as in TMS config; never logged or exposed in prompts).
- **Optional:** Prowlarr configured on TMS for torrent search. **Optional:** `TMS_WEBHOOK_URL` in TMS config so OpenClaw can be notified when a download completes, fails, or is stopped.

## Installation

1. **Copy the skill** into your OpenClaw skills directory:
   - Workspace (per-agent): copy `openclaw-skill-tms` to your agent's `/skills` (e.g. `./skills/tms` or the folder that maps to `/skills`).
   - Managed (all agents): copy to `~/.openclaw/skills/tms`.

2. **Configure environment** (optional when agent and TMS are on the same host):
   - `TMS_API_URL` — **optional.** Base URL of TMS API. When not set and agent runs on the same host as TMS, default is `http://127.0.0.1:8080`. Set when TMS is on another host (e.g. `http://tms-host:8080`).
   - `TMS_API_KEY` — **optional.** Omit when TMS and OpenClaw run on the same host (localhost is accepted without auth). Set when accessing TMS from another host (same value as `TMS_API_KEY` in TMS config).

   In `~/.openclaw/openclaw.json` you can set per-skill env. For same-host you can leave env empty or set only URL:
   ```json5
   {
     skills: {
       entries: {
         tms: {
           enabled: true
           // env: {}   // optional: default http://127.0.0.1:8080, no key
           // Or for another host: env: { TMS_API_URL: "http://tms:8080", TMS_API_KEY: "..." }
         }
       }
     }
   }
   ```

3. **Optional — Webhook:** To have OpenClaw notified when a download completes (and e.g. post to Telegram), enable gateway hooks in OpenClaw and add a `tms` mapping, then in TMS set:
   - `TMS_WEBHOOK_URL` — e.g. `http://127.0.0.1:18789/hooks/tms` (gateway port and path from your OpenClaw config).
   - `TMS_WEBHOOK_TOKEN` — same value as `hooks.token` in OpenClaw (TMS sends it as `Authorization: Bearer <token>`). Generate with `openssl rand -hex 32` if you create a new token.
   TMS will POST JSON `{ id, title, status, error?, event_id }` on completion/failure/stopped.

## How to use

After installation and config, ask the agent in natural language. Examples:

- *"Add a download for this video: https://..."*
- *"Show my current downloads"* / *"List downloads"*
- *"Delete download 3"*
- *"Search torrents for Inception 1080p"* (requires Prowlarr on TMS)

The agent will use the TMS API (health, list, add, delete, search) as described in SKILL.md and in the OpenAPI spec at `{base_url}/api/v1/openapi-llm.yaml` (base_url is `TMS_API_URL` if set, else `http://127.0.0.1:8080` for same-host).

## Examples

| User says | Agent action |
|-----------|--------------|
| *"Add this link: https://youtube.com/watch?v=..."* | `POST /api/v1/downloads` with `{"url": "..."}`; reports back id and title. |
| *"What's downloading?"* | `GET /api/v1/downloads`; summarizes list with status and progress. |
| *"Remove download 2"* | `DELETE /api/v1/downloads/2`; confirms removal. |
| *"Find torrents for Matrix 1080p"* | `GET /api/v1/search?q=Matrix%201080p`; can then add one via `POST /downloads` with magnet or torrent URL. |

## ClawHub

If this skill is published to [ClawHub](https://clawhub.ai/), install the CLI (`npm i -g clawhub` — not available via Homebrew), then:

```bash
clawhub install tms
```

After publication, the skill page on ClawHub may list the exact slug if it differs.

## API docs

- Human-readable Swagger UI: `{TMS_API_URL}/api/v1/docs`
- OpenAPI YAML (human): `{TMS_API_URL}/api/v1/openapi.yaml`
- OpenAPI YAML (LLM-oriented): `{TMS_API_URL}/api/v1/openapi-llm.yaml`

## Troubleshooting

- **"API unreachable" / connection errors** — Check `TMS_API_URL` (no trailing slash), firewall, and that TMS is running with API enabled. Test: `curl "$TMS_API_URL/api/v1/health"` (from same host) or with key: `curl -H "Authorization: Bearer $TMS_API_KEY" "$TMS_API_URL/api/v1/health"`.
- **401 Unauthorized** — When calling from another host, `TMS_API_KEY` must be set and match the key in TMS config. From localhost, the key can be omitted.
- **Search returns nothing or times out** — TMS must have Prowlarr configured (`PROWLARR_URL`, `PROWLARR_API_KEY`). Search has a timeout (e.g. 15s); slow indexers may not respond in time.
- **Swagger / OpenAPI not loading** — When no API key is set, doc routes accept only localhost; if they fail, check base URL and that the API process is bound to the expected host/port.

## Security and trust

This skill is **instruction-only**: it contains no install scripts, no code to execute, and no extra binaries. OpenClaw uses it to decide when and how to call your TMS API. No env required when agent and TMS run on the same host (default `http://127.0.0.1:8080`, no key). Optional: `TMS_API_URL` (base URL), `TMS_API_KEY` (for auth from another host). These are used solely for HTTP requests to the TMS endpoints described in SKILL.md (health, list, add, delete, search). The full OpenAPI spec is at `{base_url}/api/v1/openapi-llm.yaml`. The skill does not read unrelated files, harvest other env vars, or send data to third-party endpoints. Optional webhook support is configured on the TMS side (`TMS_WEBHOOK_URL`, and `TMS_WEBHOOK_TOKEN` for OpenClaw hooks auth), not by the skill.

**Before installing:**

1. **Trusted TMS host** — Ensure `TMS_API_URL` points to a TMS instance you control or trust, and that the network path (e.g. LAN or VPN) is what you expect.
2. **API key** — Use a TMS API key with the minimal permissions you need; avoid reusing a key that has broader or admin access elsewhere.
3. **Webhooks** — If you set `TMS_WEBHOOK_URL` on TMS, you are exposing an endpoint that will receive completion/failure/stopped events. Secure and authenticate that endpoint.
4. **Autonomous invocation** — By default the agent can invoke this skill on its own (e.g. start or stop downloads). If you want to allow only explicit user requests, disable model invocation for this skill or restrict when it is enabled.
5. **Secrets** — Store `TMS_API_KEY` in per-skill or agent config (e.g. `openclaw.json`), not in public repos. Rotate the key if it may have been compromised.

The skill may be subject to security scanning (e.g. VirusTotal, OpenClaw checks) as part of the ClawHub listing; its behavior is limited to the described API client role.

## License

This skill is part of the [telegram-media-server](https://github.com/NikitaDmitryuk/telegram-media-server) repository and is under the same [MIT License](https://github.com/NikitaDmitryuk/telegram-media-server/blob/main/LICENSE) as the project.

## Publishing (for maintainers)

To publish or update this skill on ClawHub from the repo root:

1. Install CLI via npm (ClawHub is not in Homebrew): `npm i -g clawhub` or `pnpm add -g clawhub`.
2. Log in: `clawhub login` (or `clawhub login --token <token>`).
3. Publish:  
   `clawhub publish ./openclaw-skill-tms --slug tms --name "TMS (Telegram Media Server)" --version 1.0.0 --changelog "Initial release" --tags latest`
4. For updates: bump version and changelog, then run `clawhub publish` again with new `--version` and `--changelog`.

See [CHANGELOG.md](CHANGELOG.md) for version history.

### screenshots/README.md

# Screenshots for ClawHub

Place 3–5 PNG screenshots here for the ClawHub listing (1920×1080 or 1280×720). Suggested content:

1. **Hero** — OpenClaw chat: user asks to add a download or list downloads; agent response with result.
2. **Config** — Fragment of `openclaw.json` showing `skills.entries.tms` with `TMS_API_URL` and `TMS_API_KEY`.
3. **Output** — Example of list/download status or search results in chat.
4. **Optional** — TMS Swagger UI (`{TMS_API_URL}/api/v1/docs`) or API response.

When publishing, attach these files to the skill listing on ClawHub.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nikitadmitryuk",
  "slug": "tms",
  "displayName": "TMS (Telegram Media Server)",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771799810352,
    "commit": "https://github.com/openclaw/skills/commit/10b1ddd80168a1b8378fe14965c337c413eacdcb"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771796288930,
      "commit": "https://github.com/openclaw/skills/commit/c4f76c77e8eb9c37535b3635edae96fb562beeef"
    }
  ]
}
```

### clawhub.json

```json
{
  "name": "TMS (Telegram Media Server)",
  "tagline": "Manage media downloads via REST API: video URLs, magnets, torrents, and search.",
  "description": "Telegram Media Server (TMS) is a Telegram bot that downloads streaming video and torrents (yt-dlp, aria2) and can serve them via DLNA. Install TMS from https://github.com/NikitaDmitryuk/telegram-media-server (see repo README). This skill teaches OpenClaw to control a running TMS via its REST API: add downloads by URL (video, magnet, .torrent), list downloads, delete a download, and search torrents when Prowlarr is configured. Instruction-only — no install scripts or code execution; only TMS_API_URL and TMS_API_KEY are required. Use it to manage media downloads from OpenClaw chat instead of the Telegram bot.",
  "category": "utility",
  "tags": ["downloads", "media", "api", "torrent", "yt-dlp", "tms"],
  "version": "1.0.2",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/NikitaDmitryuk/telegram-media-server/issues",
  "homepage": "https://github.com/NikitaDmitryuk/telegram-media-server/tree/main/openclaw-skill-tms"
}
```

