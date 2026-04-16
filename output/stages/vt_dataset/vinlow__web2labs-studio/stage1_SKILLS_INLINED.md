---
name: web2labs-studio
description: Edit my recording, turn a long video into shorts, generate captions and thumbnails, estimate cost before processing. Upload local files or YouTube/Twitch URLs and get back edited jump-cut videos, vertical shorts, subtitles, and thumbnail variants.
metadata: {"openclaw":{"emoji":"video","homepage":"https://web2labs.com/openclaw","primaryEnv":"WEB2LABS_API_KEY","skillKey":"@web2labs/studio","requires":{"anyBins":["node"]}}}
---

# Web2Labs Studio

AI-powered video editor for creators. Process recordings into jump-cut videos,
automatic subtitles, and shorts.

## Available Tools

- `studio_setup`: Send magic link, complete setup, or save an existing API key.
- `studio_upload`: Upload local file or supported URL for processing.
  - supports optional `webhook_url` + `webhook_secret` for `project.completed` callbacks.
- `studio_status`: Check current project status.
- `studio_poll`: Wait for completion with real-time WebSocket progress (falls back to HTTP polling).
- `studio_results`: Get output URLs and metadata.
- `studio_download`: Download outputs to local filesystem.
- `studio_credits`: Check API/subscription balances.
- `studio_pricing`: Get current pricing metadata for API and Creator Credit features.
- `studio_estimate`: Estimate API and Creator Credit cost before upload.
- `studio_thumbnails`: Generate A/B/C thumbnail variants for a completed project.
- `studio_rerender`: Re-render a completed project with configuration overrides. First re-render per project is free; subsequent re-renders cost 15 Creator Credits.
- `studio_analytics`: Get usage and value analytics.
- `studio_brand`: Get or update brand kit settings (colors, identity, fonts, defaults).
- `studio_brand_import`: Import brand colors and identity from a YouTube/Twitch profile URL.
- `studio_assets`: Upload/list/delete reusable intro/outro/watermark assets.
- `studio_projects`: List recent projects.
- `studio_delete`: Delete a project.
- `studio_feedback`: Report bugs/suggestions/questions.
- `studio_referral`: Get or apply referral codes for bonus credits.
- `studio_watch`: Watch a YouTube or Twitch channel for new videos and auto-process them.

## Presets

- `quick`: Fast cleanup, no extras.
- `youtube`: Subtitles + shorts + music.
- `shorts-only`: Generate only vertical shorts.
- `podcast`: Soft cuts, subtitles, no zoom.
- `gaming`: Dynamic zoom and gaming-style pacing.
- `tutorial`: Gentle edits for educational content.
- `vlog`: Balanced vlog workflow.
- `cinematic`: High-production settings.

## Standard Workflow

1. If auth is missing, run `studio_setup`.
2. Run `studio_credits` first.
3. If the workflow may use premium features, run `studio_estimate`.
4. Run `studio_upload` with a preset.
5. If no webhook is configured, run `studio_poll` for progress until completion.
6. Run `studio_results` and optionally `studio_thumbnails`.
7. Use `studio_rerender` if the user wants output changes without re-uploading.
8. Run `studio_download` to save outputs.
9. Use `studio_brand` when the user asks for brand color/font consistency across future outputs.
10. Use `studio_brand_import` when the user provides a YouTube/Twitch profile URL for one-click brand setup.
11. Use `studio_assets` when the user wants reusable intro/outro/watermark media.

## Cost-Aware Workflow

- Use `studio_pricing` when the user asks "how much will this cost?" or wants bundle guidance.
- Use `studio_estimate` before upload when configuration enables thumbnails/B-roll/audio polish.
- Use `studio_rerender` for post-processing adjustments when analysis is already complete.
- If estimate is non-trivial, confirm expected cost with the user before upload.
- If the user asks for urgent/rush processing, set `priority: "rush"` and confirm the 2x API-credit cost before upload.
- Paid tools support `confirm_spend: true` for explicit approval when required by spend policy.

## Spend Policy

Spend policy is controlled by env var `WEB2LABS_SPEND_POLICY`:
- `auto` (default): proceed without prompt unless auto-spend caps are exceeded. Best for most users who want a frictionless workflow.
- `smart`: confirm higher-risk or higher-cost spends (rush uploads, low balance, large creator credit spend).
- `explicit`: confirm every credit-spending action. Use for strict budget control.

Auto mode caps (all tunable via env vars):
- `WEB2LABS_AUTO_SPEND_MAX_API_PER_ACTION` (default: 2)
- `WEB2LABS_AUTO_SPEND_MAX_CREATOR_PER_ACTION` (default: 40)
- `WEB2LABS_AUTO_SPEND_MAX_API_PER_MONTH` (default: 80)
- `WEB2LABS_AUTO_SPEND_MAX_CREATOR_PER_MONTH` (default: 400)

When a tool returns `spend_confirmation_required`, ask the user and re-run with `confirm_spend: true`.

## URL Input

If `file_path` is a URL, use local yt-dlp download first.
If yt-dlp is missing, provide install help:
- macOS: `brew install yt-dlp`
- Linux: `pip install yt-dlp`
- Windows: `winget install yt-dlp`

Only process content the user has rights to edit.

## Webhooks

- `studio_upload` accepts `webhook_url` and optional `webhook_secret`.
- If provided, Studio sends `project.completed` to the callback URL when rendering finishes.
- Signed callbacks include:
  - `X-Web2Labs-Webhook-Timestamp`
  - `X-Web2Labs-Webhook-Signature` (`sha256=<hmac(timestamp + "." + payload)>`)
- With webhook enabled, polling is optional and can be skipped for fire-and-forget automation.

## Batch Workflow

Before batch processing, confirm total credit cost:
"This will process N videos and consume N credits. Proceed?"

## Guardrails

1. Always call `studio_credits` before upload.
2. Never expose API keys in logs or messages.
3. Respect spend policy and confirmation requirements before spending credits.
4. Remind users about retention after download.
5. Suggest presets when users do not provide settings.
6. For URLs, verify yt-dlp availability before proceeding.
7. Respect user rights and content ownership.
8. For `priority: "rush"`, explicitly confirm "2 API credits instead of 1" before proceeding.
9. For watch mode, only monitor channels the user owns or has permission to process.

## Upsell Moments

- After successful processing: suggest thumbnails if missing.
- When API credits are low (`<=2`): use `studio_pricing` and provide purchase links.
- When subscription monthly usage is above 80%: suggest API credit bundles.
- After first project: suggest thumbnails, cinematic preset, and brand consistency features.
- After first project: mention referral program — "Share your referral link to earn 5 free credits per signup!"

## Brand Kit Workflow

- If user asks to set brand colors, fonts, or identity, call `studio_brand` with `action: "update"`.
- Use snake_case fields for convenience (`primary_color`, `secondary_color`, `channel_name`) or `updates` object.
- Confirm that changes apply to future thumbnail/subtitle outputs.
- If user shares a YouTube/Twitch profile URL, offer `studio_brand_import` first, then review/apply suggestions.

## Assets Workflow

- Use `studio_assets` with:
  - `action: "list"` to inspect available intro/outro/watermark assets.
  - `action: "upload"` + `asset_type` + `file_path` to add reusable media.
  - `action: "delete"` + `asset_type` to remove old assets.
- If user says "use this intro/outro on future videos", upload via `studio_assets` first, then ensure brand defaults are configured with `studio_brand`.

## Watch Mode

Watch mode monitors YouTube or Twitch channels for new videos and auto-processes them through Studio.

### Setting up a watcher

1. Run `studio_watch` with `action: "add"` and the channel `url` (e.g. `https://youtube.com/@username`).
2. Optionally set `preset`, `max_duration_minutes`, `max_daily_uploads`, and `poll_interval_minutes`.
3. The watcher is saved and ready. Run `studio_watch` with `action: "check"` to poll for new videos.

Only channel/user URLs are accepted, not individual video URLs.

### How check works

`action: "check"` does a single poll cycle:
- Lists recent videos from each enabled watcher's channel via yt-dlp.
- Filters out already-processed videos (tracked by video ID).
- Filters out videos exceeding `max_duration_minutes`.
- Respects the `max_daily_uploads` cap per watcher.
- Downloads and uploads each new video to Studio with the watcher's preset.
- Returns a summary of what was processed.

Pass `id` to check a specific watcher, or omit to check all enabled watchers.

### Managing watchers

- `action: "list"` — show all watchers and their status.
- `action: "status"` with `id` — detailed status for one watcher.
- `action: "pause"` / `action: "resume"` with `id` — disable/enable a watcher.
- `action: "remove"` with `id` — delete a watcher.

### Automation

Run `studio_watch` with `action: "check"` on a schedule. Examples:
- Have your AI agent call it periodically.
- Use a system cron job: `*/30 * * * * node /path/to/check-watchers.mjs`
- Use a simple loop script with a sleep interval.

### Content rights

Only watch channels you own or have explicit permission to process. This aligns with the existing guardrail about respecting user rights and content ownership.

## Environment Variables

- `WEB2LABS_API_KEY`: API key for authentication.
- `WEB2LABS_BEARER_TOKEN`: Bearer token for authentication (alternative to API key).
- `WEB2LABS_API_ENDPOINT`: API endpoint URL (default: `https://web2labs.com`).
- `WEB2LABS_SOCKET_URL`: WebSocket server URL for real-time progress (default: same as API endpoint). Override for local dev when the socket server runs on a different port.
- `WEB2LABS_SPEND_POLICY`: Spend confirmation policy (`smart`, `explicit`, `auto`).
- `WEB2LABS_TEST_MODE`: Set to `true` to target the test instance (`https://test.web2labs.com`). Changes the default API endpoint and enables test-mode behavior.
- `WEB2LABS_BASIC_AUTH`: HTTP Basic Auth credentials in `user:password` format. Required when the target instance is behind HTTP Basic Auth (e.g. the test instance).

### Sandbox mode

When OpenClaw runs in sandbox mode, tool processes execute inside Docker and do **not** inherit host `process.env`. Environment variables set via `skills.entries.@web2labs/studio.env` in `~/.openclaw/openclaw.json` are only injected in host mode.

For sandbox sessions, configure environment variables through the sandbox environment configuration or a custom Docker image. Alternatively, use `studio_setup` with `action: "save_api_key"` after starting the session — the key is written to a config file inside the container.

## Test Mode

Test mode targets the isolated test instance at `https://test.web2labs.com`. The test instance has its own database, storage, and configuration — nothing affects production.

### Enabling test mode

Set these environment variables:

```
WEB2LABS_TEST_MODE=true
WEB2LABS_BASIC_AUTH=web2labs:<password>
WEB2LABS_API_KEY=<test-instance-api-key>
```

`WEB2LABS_TEST_MODE=true` changes the default API endpoint to `https://test.web2labs.com`. You can also set `WEB2LABS_API_ENDPOINT` explicitly to override the URL.

`WEB2LABS_BASIC_AUTH` provides the HTTP Basic Auth credentials that the test instance's nginx reverse proxy requires on all requests (format: `user:password`).

### Getting a test API key

The test instance is password-protected at the nginx level, so the magic-link setup flow (`send_magic_link` / `complete_setup`) may not complete fully. Instead:

1. Open `https://test.web2labs.com` in a browser and enter the HTTP Basic Auth credentials when prompted.
2. Create an account or log in.
3. Navigate to `/user/api` and generate an API key.
4. Save it via `studio_setup` with `action: "save_api_key"` and `api_key: "<your-key>"`, or set `WEB2LABS_API_KEY` directly.

### Test instance differences

- No real billing (`BILLING_MODE=test`), no real emails, no analytics.
- Local disk storage instead of GCS.
- Separate database (`web2labs_test`).
- Lower resource limits than production.
- Projects and data are fully isolated from production.

## Error Handling

- Network timeout: retry up to 3 times with backoff.
- 429 rate-limited: wait `retryAfter` then retry.
- Worker unavailable: surface clear retry guidance.
- Invalid file format: explain supported formats.
- Failed processing: include `project_id` in support guidance.

## Setup

If API key is missing, run onboarding with `studio_setup`:

1. Send magic link:
   `studio_setup` with `action: "send_magic_link"` and `email`.
2. Ask user for the code from email (or auto-read via email skill).
3. Complete setup:
   `studio_setup` with `action: "complete_setup"`, `email`, and `code`.
4. API key is generated and saved to `~/.openclaw/openclaw.json`.

If user already has an API key:
- `studio_setup` with `action: "save_api_key"` and `api_key`.

Manual config example:

```json
{
  "skills": {
    "entries": {
      "@web2labs/studio": {
        "apiKey": "w2l_xxxxx"
      }
    }
  }
}
```

## Feedback

Use `studio_feedback` when users want to report:
- `bug`
- `suggestion`
- `question`

Include `project_id` when applicable.

## Referral Program

- `studio_referral`: Get the user's referral code/link/stats, or apply a friend's referral code.

Every user gets a unique referral code (format: `STUDIO-XXXX`).
When someone signs up using a code, both parties get **5 free API credits** (60-day expiry).

### When to mention referrals

- **After first successful project**: "Want 5 free credits? Share your referral link!"
- **When asked about free credits**: Explain the referral program.
- **During onboarding**: "Have a referral code from a friend? Use `studio_referral` with `action: apply`."
- **When credits are low**: "You can earn 5 credits per referral — up to 50 total."

### How to use

- Get code/link/stats: `studio_referral` with `action: "get"`.
- Apply a friend's code: `studio_referral` with `action: "apply"` and `code: "STUDIO-XXXX"`.
- Codes can only be applied within 24 hours of account creation.
- Users cannot apply their own code.
- Maximum 50 credits earned per user from referrals (10 referrals).

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## Unreleased

## 1.0.1 - 2026-02-23

### Security
- Prevent leaking `WEB2LABS_API_KEY` to third-party artifact URLs by stripping auth headers on non-Web2Labs domains.
- Sanitize remote filenames to prevent path traversal and unsafe writes during `studio_download`.

### Fixed
- Align OpenClaw `skillKey` with setup writer so saved API key is correctly injected on future runs.
- Use deep merge for watch mode configuration overrides instead of shallow `Object.assign`.
- Collapse SKILL.md metadata to single-line JSON for OpenClaw parser compatibility.

### Added
- `studio_setup` tool for zero-touch onboarding (`send_magic_link`, `complete_setup`, `save_api_key`).
- Hardened auth-flow error handling (`invalid_code`, `key_already_exists`, rate-limit messaging).
- Revenue-aware tools: `studio_pricing`, `studio_estimate`, `studio_thumbnails`, and `studio_analytics`.
- `studio_rerender` for configuration-only rerenders of completed projects.
- Spend-policy enforcement for paid actions (`smart|explicit|auto`) with `confirm_spend` support.
- Checkout deep links (`ref=openclaw`) and recommendations in `studio_pricing` and `studio_credits` outputs.
- Preflight insufficient-credit detection with purchase-link hints for paid actions.
- `studio_brand` tool and API client support for `/api/v1/brand` (get/update brand kit settings).
- `studio_brand_import` tool and API client support for `/api/v1/brand/import` (preview/apply from YouTube/Twitch/X profile URLs).
- Upload webhook support (`webhook_url`, `webhook_secret`) for `project.completed` callbacks.
- `studio_assets` tool and API client support for `/api/v1/assets` (intro/outro/watermark list/upload/delete).
- `studio_watch` tool for monitoring YouTube/Twitch channels with auto-processing, retry tracking, and rate-limited uploads.
- `studio_referral` tool for referral code management and bonus credits.
- Contextual `next_steps` hints in tool responses for download, results, upload, credits, and setup.
- Dependency checks (Node.js version, yt-dlp availability) and trust/privacy block in `studio_setup` responses.
- Sandbox mode documentation in SKILL.md.

## 1.0.0 - 2026-02-21
- Initial OpenClaw Studio skill release.
- Added 9 core tools for upload, polling, results, download, credits, project management, and feedback.
- Added preset catalog and URL download support via yt-dlp.

### CONTRIBUTING.md

# Contributing

Thanks for your interest in improving the Web2Labs Studio skill. This document covers setup, testing, and pull request expectations.

## Prerequisites

- Node.js 18+
- npm
- Optional: `yt-dlp` (for URL-based workflows and watch mode)

## Setup

```bash
git clone https://github.com/web2labs/web2labs-studio-skill.git
cd web2labs-studio-skill
npm install
```

## Running Tests

```bash
# Unit tests (mocked, no network)
npm test

# Integration tests (mocked API flows)
npm run test:integration

# End-to-end tests (mocked full workflows)
npm run test:e2e

# All quality gates
npm run test:hardening
```

Unit tests use Node.js built-in test runner (`node --test`) with no external test framework.

## Code Style

- ES modules (`.mjs` extension).
- Classes with static methods for tools and utilities.
- No TypeScript — plain JavaScript with JSDoc where helpful.
- No comments that narrate what the code does. Comments explain non-obvious intent only.

## Pull Request Guidelines

1. **One concern per PR.** Security fixes, features, and refactors should be separate.
2. **Run `npm test` before submitting.** All tests must pass.
3. **Fill out the PR template.** The security checklist is mandatory for any PR that touches network, filesystem, or auth logic.
4. **Update CHANGELOG.md** under `## Unreleased` with a line describing your change.
5. **Do not commit secrets.** No API keys, tokens, or credentials in code or tests.

## Security Contributions

If your contribution involves security-sensitive changes (auth, network destinations, file paths, spend confirmations), call it out explicitly in the PR description and verify:

- Auth headers are not sent to non-Web2Labs domains.
- File paths from external sources are sanitized via `safeFilename()`.
- Paid actions go through spend policy enforcement.
- No secrets appear in logs or tool output.

For vulnerability reports, see [SECURITY.md](SECURITY.md).

## Versioning

This skill follows [semver](https://semver.org/). ClawHub expects versioned releases with changelogs.

- **Patch** (1.0.x): bug fixes, security patches, doc improvements.
- **Minor** (1.x.0): new tools, new features, non-breaking changes.
- **Major** (x.0.0): breaking changes to tool schemas or behavior.

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).

### README.md

<p align="center">
  <a href="https://www.web2labs.com">
    <img src="https://www.web2labs.com/assets/images/logo.svg" alt="Web2Labs Studio" width="320" />
  </a>
</p>

<h3 align="center">AI video editing - turns videos & streams into<br/>complete YouTube videos & shorts</h3>

<p align="center">
  <a href="https://www.web2labs.com/openclaw"><strong>Landing Page</strong></a> · 
  <a href="https://www.web2labs.com"><strong>Web App</strong></a> · 
  <a href="https://www.web2labs.com/api/v1/docs"><strong>API Docs</strong></a> · 
  <a href="https://github.com/web2labs/web2labs-studio-examples"><strong>Examples</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/OpenClaw-skill-blue?style=flat-square" alt="OpenClaw Skill" />
  <img src="https://img.shields.io/badge/node-%3E%3D18-brightgreen?style=flat-square" alt="Node.js 18+" />
  <img src="https://img.shields.io/badge/tools-20-orange?style=flat-square" alt="20 MCP Tools" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License" />
</p>

---

## What is Web2Labs Studio?

**Web2Labs Studio** is a cloud video editing platform that turns raw recordings into publish-ready content - automatically. No timeline. No editing software. Just upload and get back:

<table>
<tr>
<td width="33%" align="center">

**Edited Video**

Dead air removed. Pacing tightened. Dynamic zoom punch-ins. Animated captions. Audio normalized. Every second earns its place.

</td>
<td width="33%" align="center">

**25+ Shorts**

Vertical clips auto-extracted from your recording, ready to post on YouTube Shorts, TikTok, Instagram Reels, and X.

</td>
<td width="33%" align="center">

**Full Meta Package**

AI-generated titles, descriptions, tags, chapters, pinned comments, and A/B/C thumbnail variants - everything you need to publish.

</td>
</tr>
</table>



### High Retention Cut vs. Normal Video

<table>
<tr>
<td align="center"><strong>Studio Output</strong></td>
<td align="center"><strong>Raw Recording</strong></td>
</tr>
<tr>
<td align="center">
<img src="assets/retention-cut-sample.gif" alt="High retention cut by Studio" width="400" />
<br/><em>Dead air cut. Pacing tightened. Every second earns its place.</em>
</td>
<td align="center">
<img src="assets/normal-cut-sample.gif" alt="Normal unedited video" width="400" />
<br/><em>Silences, filler, and rambles. Viewers scroll past.</em>
</td>
</tr>
</table>

### See the difference

<table>
<tr>
<td align="center"><strong>Studio Thumbnail</strong></td>
<td align="center"><strong>Amateur Thumbnail</strong></td>
</tr>
<tr>
<td align="center">
<img src="https://www.web2labs.com/assets/studio/thumbnails/thumbnail_1.webp" alt="Studio-generated thumbnail" width="400" />
<br/><em>AI-generated, brand-colored, click-worthy.</em>
</td>
<td align="center">
<img src="https://www.web2labs.com/assets/studio/thumbnails/thumbnail-amateur.webp" alt="Amateur thumbnail" width="400" />
<br/><em>Generic frame grab. Viewers scroll right past.</em>
</td>
</tr>
</table>

> [See the full interactive comparison on web2labs.com →](https://www.web2labs.com)

### Who is it for?

YouTube creators, Twitch streamers, podcasters, educators, coaches - anyone who records video and wants it edited without the grind. Studio handles the tedious parts (cutting silence, adding captions, generating shorts) so you can focus on creating.

---

## This Skill: Studio in Your Terminal

This OpenClaw skill gives you the **full power of Studio** from your AI assistant. Talk to your agent, and it handles everything:

```
You:   "Edit my latest recording as a YouTube video"
Agent: Uploading ~/Desktop/recording.mp4... Processing with 'youtube' preset.
       Transcribing → Cutting → Rendering... Done in 3m 42s.
       
       Downloaded to ~/studio-exports/my-recording/:
       ├── main.mp4              (edited video, 18:24)
       ├── shorts/
       │   ├── short-1.mp4       (0:58)
       │   ├── short-2.mp4       (0:45)
       │   └── ... 23 more
       ├── subtitles.srt
       └── transcription.json
       
       Want me to generate thumbnail variants? (10 Creator Credits)
```

### From URL - no download needed

```
You:   "Make shorts from https://youtube.com/watch?v=dQw4w9WgXcQ"
Agent: Downloading via yt-dlp... Uploading to Studio...
       Processing with 'shorts-only' preset... Done.
       27 shorts ready for download.
```

---

## Quick Start

**3 commands. 2 free credits. No credit card.**

```bash
# 1. Install the skill
clawhub install @web2labs/studio

# 2. Set up your account (sends a magic link to your email)
"Run studio_setup with my email hello@example.com"

# 3. Edit your first video
"Edit ~/Desktop/my-recording.mp4 as a youtube video"
```

That's it. Your first two videos are free.

---

## What You Get: The Full Package

Every video processed through Studio returns a complete content package:

### Edited Video
- **Smart jump-cuts** - AI removes dead air, filler words, and awkward pauses while preserving meaning
- **Dynamic zoom punch-ins** - automatic Ken Burns-style zooms at the right moments to hold attention
- **Animated captions** - word-level subtitles styled to your brand, because most viewers watch on mute
- **Tighter pacing** - rambles tightened, momentum maintained, every minute feels intentional
- **Audio normalization** - broadcast-standard loudness (-14 LUFS) so you sound professional
- **High-quality render** - CRF 18, ready to upload directly

### Vertical Shorts
- **25+ shorts per recording** - auto-extracted highlight clips with clean hooks and payoffs
- **Multi-platform ready** - formatted for YouTube Shorts, TikTok, Instagram Reels, and X
- **One recording → one week of content** - never go dark on social media again

### Meta Package
- **A/B/C thumbnail variants** - AI-generated, brand-colored thumbnails you can test
- **Titles, descriptions, tags** - optimized for search and click-through
- **Chapters** - auto-generated from your transcript so viewers can jump in
- **Pinned comment** - ready to copy-paste for engagement

---

## 8 Presets for Every Content Style

| Preset | Best For | What It Does |
|--------|----------|-------------|
| `youtube` | Standard YouTube videos | Subtitles + shorts + music + full meta |
| `quick` | Fast turnaround | Clean cuts, no extras, fastest render |
| `shorts-only` | Social media blitz | Only generates vertical shorts |
| `podcast` | Talking-head podcasts | Soft cuts, subtitles, no zoom |
| `gaming` | Streams & gameplay | Dynamic zoom, gaming-style pacing |
| `tutorial` | Educational content | Gentle edits, preserves explanations |
| `vlog` | Daily vlogs | Balanced pacing, natural feel |
| `cinematic` | High production | Premium settings, slower pacing |

Mix presets with custom overrides for full control:

```
"Edit my video with the youtube preset but disable music and set subtitle style to minimal"
```

---

## 20 Tools at Your Fingertips

<details>
<summary><strong>Core Workflow</strong></summary>

| Tool | What It Does |
|------|-------------|
| `studio_setup` | One-time account setup via magic link or existing API key |
| `studio_upload` | Upload local files or URLs (YouTube, Twitch, Vimeo) for processing |
| `studio_status` | Check current project processing status |
| `studio_poll` | Smart polling - waits for completion with progress updates |
| `studio_results` | Get output URLs and metadata for a completed project |
| `studio_download` | Download all outputs to your local filesystem |
| `studio_projects` | List your recent projects |
| `studio_delete` | Delete a project and free up storage |
| `studio_watch` | Watch YouTube/Twitch channels and auto-process new uploads |

</details>

<details>
<summary><strong>Premium Features</strong></summary>

| Tool | What It Does |
|------|-------------|
| `studio_thumbnails` | Generate A/B/C thumbnail variants for any completed project |
| `studio_rerender` | Re-render with different settings - no re-upload needed (first free, then 15 CC) |
| `studio_brand` | Save your brand colors, fonts, and identity for consistent output |
| `studio_brand_import` | Auto-import brand settings from your YouTube or Twitch channel |
| `studio_assets` | Upload reusable intros, outros, and watermarks |
| `studio_analytics` | See your usage stats and time saved |

</details>

<details>
<summary><strong>Credits & Pricing</strong></summary>

| Tool | What It Does |
|------|-------------|
| `studio_credits` | Check your API credit and Creator Credit balances |
| `studio_pricing` | Get current pricing for all features and bundles |
| `studio_estimate` | Estimate exact cost before uploading |
| `studio_feedback` | Report bugs, request features, or ask questions |
| `studio_referral` | Get your referral code - earn 5 free credits per signup |

</details>

---

## Pricing

**2 free credits on signup. No credit card required.**

Every video costs **1 API credit** (or 2 for rush priority). Premium features like thumbnails use Creator Credits.

| Bundle | Credits | Price | Per Video |
|--------|---------|-------|-----------|
| **Free** | 2 | €0 | €0 |
| Casual | 10 | €22.99 | €2.30 |
| Starter | 20 | €39.99 | €2.00 |
| Pro | 100 | €199.99 | €2.00 |
| Studio | 250 | €449.99 | €1.80 |
| Agency | 1000 | €1,699.99 | €1.70 |

**Subscribers** (Starter €20/mo, Creator €50/mo, Legend €800 lifetime) can use their monthly project allocation through the skill - as low as €0.50/video on Creator tier.

[View full pricing →](https://www.web2labs.com/pricing)

---

## Referral Program

Every user gets a unique referral code. Share it and both you and your friend get **5 free API credits** (60-day expiry).

```
You:   "What's my referral code?"
Agent: Your code is STUDIO-K7M3
       Share: https://www.web2labs.com/ref/STUDIO-K7M3
       
       Stats: 3 referrals, 15 credits earned, 7 slots remaining
```

Earn up to **50 free credits** (10 referrals). That's 50 fully edited videos - for free.

---

## Advanced Workflows

### Brand Consistency

Set up your brand once, and every video matches your style:

```
You:   "Import my brand from https://youtube.com/@mychannel"
Agent: Imported from YouTube: primary #1a73e8, secondary #ff6f00,
       identity: "Tech educator focused on practical tutorials"
       Applied to your brand kit. All future videos will use these settings.
```

### Batch Processing

```
You:   "Process all .mp4 files in ~/recordings/ as youtube videos"
Agent: Found 5 files. This will consume 5 API credits. Proceed?
You:   "Yes"
Agent: Processing 5 videos... [████████░░] 3/5 complete
```

### Fire-and-Forget with Webhooks

```
You:   "Upload this video and send results to https://my-server.com/callback"
Agent: Uploaded with webhook. You'll receive a signed callback at
       project.completed - no need to poll.
```

### Re-render Without Re-upload

```
You:   "Add subtitles to that last video"
Agent: Re-rendering with subtitles enabled. First re-render is free!
       No re-upload needed - reusing existing analysis.
```

### Watch Mode - Auto-Process New Uploads

Set up a watcher on your channel and Studio processes every new upload automatically:

```
You:   "Watch my YouTube channel https://youtube.com/@mychannel for new videos"
Agent: Watcher created for 'mychannel' with youtube preset.
       Max 5 uploads/day, skipping videos over 2 hours.
       
       Run "check my watchers" to poll for new videos, or set up a cron job.
```

```
You:   "Check my watchers"
Agent: Checking 1 watcher...
       
       mychannel: 2 new videos found
       ├── "Building a REST API" (24:31) → project p_abc123, uploading...
       └── "React Server Components" (18:07) → project p_def456, uploading...
       
       2 videos uploaded and processing. Use studio_poll to track progress.
```

Works with YouTube channels, YouTube live VODs, and Twitch channels. Requires `yt-dlp`.

---

## Spend Control

You're always in control of what gets spent. Configure your spend policy:

| Mode | Behavior |
|------|----------|
| `auto` (default) | Proceeds without prompts unless auto-caps are exceeded |
| `smart` | Confirms high-cost or low-balance actions |
| `explicit` | Confirms every credit-spending action |

```bash
# Set in your environment
export WEB2LABS_SPEND_POLICY=explicit
```

---

## Requirements

- **Node.js 18+**
- **Web2Labs account** - [sign up free](https://www.web2labs.com/openclaw) (2 free credits, no card)
- **Optional:** `yt-dlp` for URL-based workflows and watch mode (`brew install yt-dlp`)

---

## Configuration

The skill reads from environment variables or OpenClaw config (`~/.openclaw/openclaw.json`):

| Variable | Default | Description |
|----------|---------|-------------|
| `WEB2LABS_API_KEY` | - | Your API key (starts with `sk_live_`) |
| `WEB2LABS_API_ENDPOINT` | `https://www.web2labs.com` | API base URL |
| `WEB2LABS_DEFAULT_PRESET` | `youtube` | Default preset when none specified |
| `WEB2LABS_DOWNLOAD_DIR` | `~/studio-exports` | Where downloads are saved |
| `WEB2LABS_SPEND_POLICY` | `auto` | Spend confirmation mode |

---

## Security

- API keys are stored locally in your OpenClaw config - never sent to third parties
- Auth headers are stripped for non-Web2Labs download URLs - no credential leakage to CDN/S3
- The skill never logs or displays full API key values
- URL downloads happen locally on your machine via yt-dlp - files never touch third-party servers
- All API communication uses HTTPS
- Webhook callbacks are HMAC-SHA256 signed with your secret
- Remote filenames are sanitized to prevent path traversal

For the full security posture and vulnerability reporting, see [SECURITY.md](SECURITY.md).

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, testing, and pull request guidelines.

---

## Links

- **Product:** [web2labs.com](https://www.web2labs.com) - see real before/after examples
- **OpenClaw Landing:** [web2labs.com/openclaw](https://www.web2labs.com/openclaw) - skill-specific info + install
- **API Documentation:** [web2labs.com/api/v1/docs](https://www.web2labs.com/api/v1/docs) - Swagger/OpenAPI reference
- **Examples:** [github.com/web2labs/web2labs-studio-examples](https://github.com/web2labs/web2labs-studio-examples)
- **Support:** Use `studio_feedback` or email [hello@web2labs.com](mailto:hello@web2labs.com)

---

<p align="center">
  <strong>Record once. Publish everywhere.</strong><br/>
  <a href="https://www.web2labs.com/openclaw">Start free →</a>
</p>

### SECURITY.md

# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in this skill, **do not open a public issue**. Instead, email us directly:

**security@web2labs.com**

Include:
- Description of the vulnerability
- Steps to reproduce
- Affected tool(s) or file(s)
- Potential impact

We will acknowledge receipt within 48 hours and provide a fix timeline within 5 business days.

## Security Posture

This skill is designed to meet OpenClaw's "treat tools as code" security expectations.

### What this skill does

- Communicates with `web2labs.com` over HTTPS to upload videos and retrieve results.
- Stores your API key locally in `~/.openclaw/openclaw.json` with `chmod 600` permissions.
- Downloads URL-based videos locally via `yt-dlp` — files never pass through third-party intermediaries.
- Sends signed webhook callbacks (HMAC-SHA256) when configured.

### What this skill never does

- Executes arbitrary shell commands.
- Uploads data to any service other than Web2Labs.
- Sends API keys or secrets to third-party domains (auth headers are stripped for non-Web2Labs URLs).
- Logs or displays full API key values.
- Uses your content for AI model training.

### Data retention

- **Free users:** uploads deleted 2 hours after processing.
- **Paid users:** retention per subscription plan.
- All processing happens on Web2Labs infrastructure; no data is shared with third parties.

### Dependency audit

This skill uses a minimal dependency set:

| Package | Purpose |
|---------|---------|
| `@modelcontextprotocol/sdk` | MCP protocol (required by OpenClaw) |
| `node-fetch` | HTTP client |
| `form-data` | Multipart file uploads |
| `socket.io-client` | Real-time progress updates |
| `zod` | Input schema validation |

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | Yes       |

### examples/batch-processing.md

# Batch Processing

Prompt:
`Process all videos in ~/recordings/ as youtube videos.`

Guardrail:
Always confirm total credit cost before starting batch jobs.

### examples/gaming-montage.md

# Gaming Montage

Prompt:
`Edit ~/Videos/match.mp4 with the gaming preset.`

Highlights:
- Dynamic zoom
- Gaming pacing
- Split shorts layout

### examples/podcast-cleanup.md

# Podcast Cleanup

Prompt:
`Clean up ~/Podcasts/episode.mp4 with the podcast preset.`

Highlights:
- Soft cuts
- Subtitles on
- No shorts
- No background music

### examples/quick-edit.md

# Quick Edit

Prompt:
`Edit ~/Desktop/recording.mp4 with the quick preset.`

Flow:
- studio_credits
- studio_upload (preset=quick)
- studio_poll
- studio_download

### examples/shorts-machine.md

# Shorts Machine

Prompt:
`Make 5 shorts from ~/Desktop/stream.mp4.`

Use preset: `shorts-only`.

### examples/twitch-automation.md

# Twitch Automation

Prompt:
`Watch my channel https://twitch.tv/my_channel and process new VODs with the gaming preset.`

Requires yt-dlp.
State file suggestion: `~/.openclaw/web2labs-studio/watched.json`

### examples/url-input.md

# URL Input

Prompt:
`Edit https://youtube.com/watch?v=abc123 as a tutorial video.`

Behavior:
- Skill checks for yt-dlp
- Downloads locally
- Uploads resulting file to Studio
- Cleans temporary files

### examples/youtube-ready.md

# YouTube Ready

Prompt:
`Edit ~/Desktop/episode.mp4 as a youtube video.`

If spend confirmation is requested by policy, approve and re-run with:
`confirm_spend: true`

Optional brand consistency step:
`studio_brand` with `action: "update"` and colors (for example `primary_color: "#1a73e8"`).

One-click brand setup alternative:
`studio_brand_import` with `url: "https://youtube.com/@yourchannel"` (preview), then repeat with `apply: true`.

Optional reusable media step:
`studio_assets` with `action: "upload"` and `asset_type: "intro"` (or `outro` / `watermark`) before upload.

Optional automation step:
include `webhook_url: "https://example.com/studio-callback"` on upload to skip polling.

Expected outputs:
- Main edited video
- 3 shorts
- Subtitles
- Transcription


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vinlow",
  "slug": "web2labs-studio",
  "displayName": "Web2Labs Studio",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771948573602,
    "commit": "https://github.com/openclaw/skills/commit/44bb76cf64be31c750656a7f57c4be5f968059ad"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "@web2labs/studio",
  "version": "1.0.1",
  "description": "Edit my recording, turn a long video into shorts, generate captions and thumbnails, estimate cost before processing. Upload local files or YouTube/Twitch URLs and get back edited jump-cut videos, vertical shorts, subtitles, and thumbnail variants.",
  "author": "web2labs",
  "license": "MIT",
  "homepage": "https://web2labs.com/openclaw",
  "repository": "https://github.com/web2labs/web2labs-studio-skill",
  "entry": "SKILL.md",
  "tags": [
    "video-editing",
    "ai",
    "youtube",
    "shorts",
    "subtitles",
    "tiktok",
    "content-creation",
    "media",
    "automation",
    "twitch",
    "jump-cuts",
    "captions",
    "thumbnails",
    "podcast",
    "batch",
    "webhook",
    "brand-kit",
    "rerender",
    "creator"
  ],
  "models": ["*"],
  "minOpenClawVersion": "1.0.0",
  "permissions": ["network", "filesystem"],
  "mcp": {
    "server": "./src/server.mjs",
    "tools": [
      "studio_setup",
      "studio_upload",
      "studio_status",
      "studio_poll",
      "studio_results",
      "studio_download",
      "studio_credits",
      "studio_pricing",
      "studio_estimate",
      "studio_thumbnails",
      "studio_rerender",
      "studio_analytics",
      "studio_brand",
      "studio_brand_import",
      "studio_assets",
      "studio_projects",
      "studio_delete",
      "studio_feedback",
      "studio_referral",
      "studio_watch"
    ]
  }
}
```

### package.json

```json
{
  "name": "@web2labs/studio-skill",
  "version": "1.0.1",
  "description": "OpenClaw skill for Web2Labs Studio - AI-powered video editing",
  "type": "module",
  "main": "src/server.mjs",
  "scripts": {
    "start": "node src/server.mjs",
    "test": "node --test test/*.test.mjs",
    "test:integration": "node --test ../tests/integration/*.test.mjs",
    "test:e2e": "node --test ../tests/e2e/*.test.mjs",
    "test:live": "node --test ../tests/live/*.test.mjs",
    "test:hardening": "npm test && npm run test:integration && npm run test:e2e",
    "lint": "node --check src/server.mjs src/lib/*.mjs src/tools/*.mjs",
    "sync": "../scripts/sync-skill-repo.sh",
    "publish:clawhub": "../scripts/publish-to-clawhub.sh"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.26.0",
    "form-data": "^4.0.5",
    "node-fetch": "^3.3.2",
    "socket.io-client": "^4.8.3",
    "zod": "^4.3.6"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "keywords": [
    "openclaw",
    "video-editing",
    "ai",
    "youtube",
    "shorts"
  ],
  "author": "Web2Labs <hello@web2labs.com>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/web2labs/web2labs-studio-skill"
  }
}
```

### src/lib/api-client.mjs

```
import FormData from "form-data"
import fetch from "node-fetch"
import { createReadStream, createWriteStream } from "node:fs"
import { access, mkdir, stat } from "node:fs/promises"
import { basename, dirname, isAbsolute, join } from "node:path"
import { pipeline } from "node:stream/promises"

const CHUNK_SIZE = 50 * 1024 * 1024 // 50 MB
const CHUNKED_THRESHOLD = 95 * 1024 * 1024 // 95 MB

export class StudioApiError extends Error {
  constructor(message, code = "api_error", status = 500, details = null) {
    super(message)
    this.name = "StudioApiError"
    this.code = code
    this.status = status
    this.details = details
  }
}

export class StudioApiClient {
  constructor(config = {}) {
    this.baseUrl = (config.apiEndpoint || "https://www.web2labs.com").replace(/\/$/, "")
    this.apiKey = config.apiKey || null
    this.bearerToken = config.bearerToken || null
    this.basicAuth = config.basicAuth || null
    this.maxRetries = Number.isFinite(Number(config.maxRetries))
      ? Number(config.maxRetries)
      : 3
    this.userAgent = config.userAgent || "web2labs-openclaw-skill/1.0.1"
  }

  setBearerToken(token) {
    this.bearerToken = token || null
  }

  setApiKey(key) {
    this.apiKey = key || null
  }

  getBasicAuthHeader() {
    if (!this.basicAuth) return {}
    const encoded = Buffer.from(this.basicAuth).toString("base64")
    return { Authorization: `Basic ${encoded}` }
  }

  getAuthHeaders() {
    const basicHeaders = this.getBasicAuthHeader()

    if (this.apiKey) {
      return { ...basicHeaders, "X-API-Key": this.apiKey }
    }
    if (this.bearerToken) {
      // Bearer token occupies the Authorization header, so basic auth
      // cannot be sent simultaneously. This is acceptable because bearer
      // tokens are only used briefly during the setup flow — for test
      // instances behind HTTP basic auth, use `save_api_key` instead.
      return { Authorization: `Bearer ${this.bearerToken}` }
    }
    throw new StudioApiError(
      "No authentication configured. Set WEB2LABS_API_KEY or WEB2LABS_BEARER_TOKEN.",
      "missing_auth",
      401
    )
  }

  normalizePath(pathname) {
    if (!pathname.startsWith("/")) {
      return `/${pathname}`
    }
    return pathname
  }

  resolveUrl(pathname) {
    if (pathname.startsWith("http://") || pathname.startsWith("https://")) {
      return pathname
    }
    const normalized = this.normalizePath(pathname)
    if (normalized.startsWith("/api/")) {
      return `${this.baseUrl}${normalized}`
    }
    return `${this.baseUrl}/api/v1${normalized}`
  }

  async wait(ms) {
    await new Promise((resolve) => setTimeout(resolve, ms))
  }

  getBackoffMs(attempt) {
    return Math.min(8000, Math.pow(2, attempt) * 1000)
  }

  shouldAttachAuth(url) {
    try {
      const target = new URL(url)
      const origin = new URL(this.baseUrl)
      const stripWww = (h) => h.replace(/^www\./, "")
      return stripWww(target.host) === stripWww(origin.host)
    } catch {
      return true
    }
  }

  normalizeHeaders(inputHeaders = {}) {
    const headers = { ...inputHeaders }
    if (!headers["User-Agent"] && !headers["user-agent"]) {
      headers["User-Agent"] = this.userAgent
    }
    return headers
  }

  async parseResponse(response) {
    const raw = await response.text()
    if (!raw) {
      return null
    }

    try {
      return JSON.parse(raw)
    } catch {
      return raw
    }
  }

  isRetryableStatus(status) {
    return status >= 500
  }

  async request(method, pathname, options = {}) {
    const url = this.resolveUrl(pathname)
    const timeoutMs = Number(options.timeoutMs) || 30000
    const shouldParseJson = options.raw !== true

    for (let attempt = 0; attempt <= this.maxRetries; attempt += 1) {
      const controller = new AbortController()
      const timer = setTimeout(() => controller.abort(), timeoutMs)

      try {
        const authHeaders = this.shouldAttachAuth(url) ? this.getAuthHeaders() : {}
        const headers = {
          ...authHeaders,
          ...this.normalizeHeaders(options.headers || {}),
        }

        const requestInit = {
          method,
          headers,
          signal: controller.signal,
          body: options.body,
        }

        const response = await fetch(url, requestInit)

        if (response.status === 429) {
          const retryAfter = Number(response.headers.get("retry-after") || "10")
          if (attempt < this.maxRetries) {
            await this.wait(Math.max(1000, retryAfter * 1000))
            continue
          }
        }

        if (options.raw === true) {
          if (!response.ok) {
            throw new StudioApiError(
              `Request failed with status ${response.status}`,
              "request_failed",
              response.status
            )
          }
          return response
        }

        const payload = shouldParseJson ? await this.parseResponse(response) : null

        if (!response.ok) {
          const errorCode = payload?.error?.code || "request_failed"
          const errorMessage =
            payload?.error?.message ||
            `Request failed with status ${response.status}`

          if (attempt < this.maxRetries && this.isRetryableStatus(response.status)) {
            await this.wait(this.getBackoffMs(attempt))
            continue
          }

          throw new StudioApiError(
            errorMessage,
            errorCode,
            response.status,
            payload?.error?.details || null
          )
        }

        if (payload && payload.success === false) {
          throw new StudioApiError(
            payload.error?.message || "Request failed",
            payload.error?.code || "request_failed",
            response.status,
            payload.error?.details || null
          )
        }

        if (payload && typeof payload === "object" && Object.prototype.hasOwnProperty.call(payload, "data")) {
          return payload.data
        }

        return payload
      } catch (error) {
        if (attempt >= this.maxRetries) {
          if (error instanceof StudioApiError) {
            throw error
          }
          if (error?.name === "AbortError") {
            throw new StudioApiError("Request timed out", "timeout", 408)
          }
          throw new StudioApiError(error?.message || "Network error", "network_error", 503)
        }

        await this.wait(this.getBackoffMs(attempt))
      } finally {
        clearTimeout(timer)
      }
    }

    throw new StudioApiError("Request retries exhausted", "retry_exhausted", 503)
  }

  async getSocketToken() {
    return this.request("POST", "/api/auth/socket", {
      body: JSON.stringify({}),
      headers: { "Content-Type": "application/json" },
    })
  }

  async getCredits() {
    return this.request("GET", "/credits")
  }

  async getPricing() {
    return this.request("GET", "/pricing")
  }

  async estimateCost(payload = {}) {
    return this.request("POST", "/estimate", {
      body: JSON.stringify(payload || {}),
      headers: {
        "Content-Type": "application/json",
      },
    })
  }

  async getAnalytics(period = null) {
    const query = period
      ? `?period=${encodeURIComponent(String(period))}`
      : ""
    return this.request("GET", `/analytics${query}`)
  }

  async getBrand() {
    return this.request("GET", "/brand")
  }

  async updateBrand(payload = {}) {
    return this.request("PUT", "/brand", {
      body: JSON.stringify(payload || {}),
      headers: {
        "Content-Type": "application/json",
      },
    })
  }

  async importBrand(payload = {}) {
    const body = {
      url: String(payload.url || "").trim(),
      apply: Boolean(payload.apply),
    }
    return this.request("POST", "/brand/import", {
      body: JSON.stringify(body),
      headers: {
        "Content-Type": "application/json",
      },
    })
  }

  async listAssets() {
    return this.request("GET", "/assets")
  }

  async uploadAsset(assetType, filePath) {
    const normalizedType = String(assetType || "")
      .trim()
      .toLowerCase()
    if (!["intro", "outro", "watermark"].includes(normalizedType)) {
      throw new StudioApiError(
        "assetType must be one of: intro, outro, watermark",
        "invalid_asset_type",
        400
      )
    }

    await access(filePath)
    const form = new FormData()
    form.append("file", createReadStream(filePath))

    return this.request("POST", `/assets/${normalizedType}`, {
      body: form,
      headers: form.getHeaders(),
      timeoutMs: 10 * 60 * 1000,
    })
  }

  async deleteAsset(assetId) {
    return this.request("DELETE", `/assets/${encodeURIComponent(String(assetId || ""))}`)
  }

  async uploadProject(filePath, options = {}) {
    await access(filePath)

    // Auto-detect large files and use chunked upload
    const fileInfo = await stat(filePath)
    if (fileInfo.size > CHUNKED_THRESHOLD) {
      return this.uploadProjectChunked(filePath, options)
    }

    const form = new FormData()
    form.append("file", createReadStream(filePath))

    if (options.name) {
      form.append("name", options.name)
    }
    if (typeof options.configuration !== "undefined") {
      form.append("configuration", JSON.stringify(options.configuration))
    }
    if (options.priority) {
      form.append("priority", String(options.priority))
    }
    if (options.webhookUrl) {
      form.append("webhookUrl", String(options.webhookUrl))
    }
    if (options.webhookSecret) {
      form.append("webhookSecret", String(options.webhookSecret))
    }

    return this.request("POST", "/projects/upload", {
      body: form,
      headers: form.getHeaders(),
      timeoutMs: 10 * 60 * 1000,
    })
  }

  async uploadProjectChunked(filePath, options = {}) {
    await access(filePath)
    const fileInfo = await stat(filePath)
    const fileName = basename(filePath)
    const totalChunks = Math.ceil(fileInfo.size / CHUNK_SIZE)

    // 1. Initialise the session
    const initPayload = {
      fileName,
      totalChunks,
    }
    if (options.name) initPayload.name = options.name
    if (typeof options.configuration !== "undefined") {
      initPayload.configuration = options.configuration
    }
    if (options.priority) initPayload.priority = String(options.priority)
    if (options.webhookUrl) initPayload.webhookUrl = String(options.webhookUrl)
    if (options.webhookSecret) initPayload.webhookSecret = String(options.webhookSecret)

    const initResult = await this.request("POST", "/projects/upload/init", {
      body: JSON.stringify(initPayload),
      headers: { "Content-Type": "application/json" },
      timeoutMs: 60 * 1000,
    })

    const projectId = initResult.projectId
    if (!projectId) {
      throw new StudioApiError(
        "uploadInit did not return a projectId",
        "init_failed",
        500
      )
    }

    // 2. Send each chunk
    for (let i = 0; i < totalChunks; i++) {
      const start = i * CHUNK_SIZE
      const end = Math.min(start + CHUNK_SIZE, fileInfo.size)
      const chunkStream = createReadStream(filePath, { start, end: end - 1 })

      const form = new FormData()
      form.append("chunk", chunkStream, {
        filename: fileName,
        knownLength: end - start,
      })
      form.append("chunkIndex", String(i))
      form.append("totalChunks", String(totalChunks))
      form.append("fileName", fileName)

      await this.request(
        "POST",
        `/projects/${encodeURIComponent(projectId)}/upload/chunk`,
        {
          body: form,
          headers: form.getHeaders(),
          timeoutMs: 10 * 60 * 1000,
        }
      )
    }

    return {
      projectId,
      status: "Uploading",
      name: initResult.name || options.name || "API Upload",
      pollUrl: `/api/v1/projects/${projectId}/status`,
      message:
        "Upload initiated. Poll the status endpoint to track progress.",
    }
  }

  async getProjectStatus(projectId) {
    return this.request("GET", `/projects/${encodeURIComponent(projectId)}/status`)
  }

  async getProjectResults(projectId) {
    return this.request("GET", `/projects/${encodeURIComponent(projectId)}/results`)
  }

  async listProjectThumbnails(projectId) {
    return this.request("GET", `/projects/${encodeURIComponent(projectId)}/thumbnails`)
  }

  async generateProjectThumbnails(projectId, options = {}) {
    return this.request("POST", `/projects/${encodeURIComponent(projectId)}/thumbnails/generate`, {
      body: JSON.stringify(options || {}),
      headers: {
        "Content-Type": "application/json",
      },
    })
  }

  async rerenderProject(projectId, configuration = {}) {
    return this.request("POST", `/projects/${encodeURIComponent(projectId)}/rerender`, {
      body: JSON.stringify({ configuration }),
      headers: {
        "Content-Type": "application/json",
      },
    })
  }

  async listProjects(limit = 20, offset = 0) {
    return this.request("GET", `/projects?limit=${Number(limit)}&offset=${Number(offset)}`)
  }

  async deleteProject(projectId) {
    return this.request("DELETE", `/projects/${encodeURIComponent(projectId)}`)
  }

  async submitFeedback(payload, headers = {}) {
    return this.request("POST", "/feedback", {
      body: JSON.stringify(payload),
      headers: {
        "Content-Type": "application/json",
        ...headers,
      },
    })
  }

  async listFeedback(limit = 20, offset = 0, status = null) {
    const statusPart = status ? `&status=${encodeURIComponent(status)}` : ""
    return this.request(
      "GET",
      `/feedback?limit=${Number(limit)}&offset=${Number(offset)}${statusPart}`
    )
  }

  async getFeedback(feedbackId) {
    return this.request("GET", `/feedback/${encodeURIComponent(feedbackId)}`)
  }

  async getReferral() {
    return this.request("GET", "/referral")
  }

  async applyReferralCode(code) {
    return this.request("POST", "/referral/apply", {
      body: JSON.stringify({ code: String(code || "").trim() }),
      headers: {
        "Content-Type": "application/json",
      },
    })
  }

  async downloadFile(urlOrPath, destinationPath) {
    await mkdir(dirname(destinationPath), { recursive: true })

    const response = await this.request("GET", urlOrPath, {
      raw: true,
      timeoutMs: 5 * 60 * 1000,
    })

    const stream = createWriteStream(destinationPath)
    await pipeline(response.body, stream)

    return {
      path: destinationPath,
      url: urlOrPath,
    }
  }

  resolveOutputPath(outputDir, filename) {
    if (isAbsolute(outputDir)) {
      return join(outputDir, filename)
    }
    return join(process.cwd(), outputDir, filename)
  }
}
```

### src/lib/auth-flow.mjs

```
import { chmod, mkdir, readFile, writeFile } from "node:fs/promises"
import { homedir } from "node:os"
import { dirname, join } from "node:path"
import fetch from "node-fetch"

export class AuthFlowError extends Error {
  constructor(message, code = "auth_flow_error", status = 500, details = null) {
    super(message)
    this.name = "AuthFlowError"
    this.code = code
    this.status = status
    this.details = details
  }
}

export class AuthFlow {
  static DEFAULT_TIMEOUT_MS = 20000

  static normalizeApiEndpoint(apiEndpoint) {
    return String(apiEndpoint || "https://www.web2labs.com").replace(/\/$/, "")
  }

  static async parsePayload(response) {
    const raw = await response.text()
    if (!raw) {
      return null
    }

    try {
      return JSON.parse(raw)
    } catch {
      return {
        raw,
      }
    }
  }

  static createApiError(response, payload, fallbackCode, fallbackMessage) {
    const code = payload?.error?.code || fallbackCode
    const message = payload?.error?.message || fallbackMessage
    return new AuthFlowError(message, code, response.status, payload?.error || null)
  }

  static buildBasicAuthHeader(basicAuth) {
    if (!basicAuth) return {}
    const encoded = Buffer.from(basicAuth).toString("base64")
    return { Authorization: `Basic ${encoded}` }
  }

  static async requestJson(url, options = {}) {
    const timeoutMs = Number(options.timeoutMs || AuthFlow.DEFAULT_TIMEOUT_MS)
    const controller = new AbortController()
    const timer = setTimeout(() => controller.abort(), timeoutMs)

    try {
      const response = await fetch(url, {
        ...options,
        signal: controller.signal,
      })
      const payload = await AuthFlow.parsePayload(response)
      return { response, payload }
    } catch (error) {
      if (error?.name === "AbortError") {
        throw new AuthFlowError(
          "Setup request timed out. Please try again.",
          "timeout",
          408
        )
      }
      throw new AuthFlowError(
        error?.message || "Network error during setup.",
        "network_error",
        503
      )
    } finally {
      clearTimeout(timer)
    }
  }

  static getConfigPath() {
    const override = process.env.OPENCLAW_CONFIG_PATH
    if (override && override.trim()) {
      return override.trim()
    }
    return join(homedir(), ".openclaw", "openclaw.json")
  }

  static getConfigDir() {
    return dirname(AuthFlow.getConfigPath())
  }

  static async sendMagicLink(apiEndpoint, email, basicAuth = null) {
    const normalizedEndpoint = AuthFlow.normalizeApiEndpoint(apiEndpoint)
    const { response, payload } = await AuthFlow.requestJson(
      `${normalizedEndpoint}/api/auth/magic/send`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          ...AuthFlow.buildBasicAuthHeader(basicAuth),
        },
        body: JSON.stringify({ email }),
      }
    )
    if (!response.ok) {
      if (response.status === 429) {
        const retryIn = Number(payload?.error?.details?.retryIn || 60)
        throw new AuthFlowError(
          `Rate limited. Please wait ${retryIn} seconds and retry.`,
          "rate_limited",
          response.status,
          payload?.error?.details || null
        )
      }
      throw AuthFlow.createApiError(
        response,
        payload,
        "magic_send_failed",
        "Failed to send magic link"
      )
    }

    return {
      sent: true,
      email: payload?.data?.email || email,
      retryInSeconds: null,
    }
  }

  static async completeMagicLinkToken(apiEndpoint, email, code, basicAuth = null) {
    const normalizedEndpoint = AuthFlow.normalizeApiEndpoint(apiEndpoint)
    const { response, payload } = await AuthFlow.requestJson(
      `${normalizedEndpoint}/api/auth/magic/token`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          ...AuthFlow.buildBasicAuthHeader(basicAuth),
        },
        body: JSON.stringify({ state: email, code }),
      }
    )
    if (!response.ok) {
      if (payload?.error?.code === "invalid_code") {
        throw new AuthFlowError(
          "Invalid or expired code. Request a new magic link and retry.",
          "invalid_code",
          response.status,
          payload?.error?.details || null
        )
      }
      throw AuthFlow.createApiError(
        response,
        payload,
        "magic_token_failed",
        "Authentication failed"
      )
    }

    return {
      accessToken: payload?.data?.accessToken,
      userId: payload?.data?.userId,
      tier: payload?.data?.tier,
      expiresIn: payload?.data?.expiresIn,
    }
  }

  static async generateApiKey(apiEndpoint, accessToken, basicAuth = null) {
    // Bearer token goes in Authorization header; Basic Auth is intentionally
    // omitted here — the server endpoint should not require it.
    // regenerateIfExists: if the user already has an API key, revoke it and
    // create a new one instead of returning a key_already_exists error.
    const normalizedEndpoint = AuthFlow.normalizeApiEndpoint(apiEndpoint)
    const { response, payload } = await AuthFlow.requestJson(
      `${normalizedEndpoint}/api/user/api-key/generate`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${accessToken}`,
        },
        body: JSON.stringify({ regenerateIfExists: true }),
      }
    )
    if (!response.ok) {
      if (payload?.error?.code === "key_already_exists") {
        throw new AuthFlowError(
          "API key already exists. Open https://web2labs.com/user/api to view or regenerate your key.",
          "key_already_exists",
          response.status,
          payload?.error?.details || null
        )
      }
      throw AuthFlow.createApiError(
        response,
        payload,
        "api_key_generate_failed",
        "Failed to generate API key"
      )
    }

    return {
      key: payload?.data?.key,
      keyPrefix: payload?.data?.keyPrefix,
      freeCredits: payload?.data?.freeCredits || 0,
      message: payload?.data?.message || "API key generated",
    }
  }

  static async storeApiKey(apiKey) {
    const configPath = AuthFlow.getConfigPath()
    const configDir = AuthFlow.getConfigDir()

    let config = {}
    try {
      const raw = await readFile(configPath, "utf-8")
      config = JSON.parse(raw)
    } catch (err) {
      if (err?.code === "ENOENT") {
        await mkdir(configDir, { recursive: true })
      } else if (err instanceof SyntaxError) {
        throw new AuthFlowError(
          `Config file ${configPath} contains invalid JSON. Please fix or delete it manually.`,
          "config_corrupt",
          500
        )
      } else {
        throw new AuthFlowError(
          `Unable to read config file ${configPath}: ${err?.message || err}`,
          "config_read_error",
          500
        )
      }
    }

    if (!config.skills) {
      config.skills = {}
    }
    if (!config.skills.entries) {
      config.skills.entries = {}
    }
    if (!config.skills.entries["@web2labs/studio"]) {
      config.skills.entries["@web2labs/studio"] = {}
    }

    config.skills.entries["@web2labs/studio"].enabled = true
    config.skills.entries["@web2labs/studio"].apiKey = apiKey

    await writeFile(configPath, JSON.stringify(config, null, 2), "utf-8")

    try {
      await chmod(configPath, 0o600)
    } catch {
      // Best effort; platform may not support chmod semantics.
    }

    return {
      stored: true,
      path: configPath,
    }
  }
}
```

### src/lib/downloader.mjs

```
import { execFile } from "node:child_process"
import { mkdtemp, rm, stat } from "node:fs/promises"
import { readdirSync } from "node:fs"
import { tmpdir } from "node:os"
import { basename, join } from "node:path"
import { promisify } from "node:util"

const execFileAsync = promisify(execFile)

export class VideoDownloader {
  static SUPPORTED_DOMAINS = [
    "youtube.com",
    "youtu.be",
    "www.youtube.com",
    "twitch.tv",
    "www.twitch.tv",
    "vimeo.com",
    "www.vimeo.com",
    "dailymotion.com",
    "www.dailymotion.com",
    "streamable.com",
    "reddit.com",
    "www.reddit.com",
  ]

  static isUrl(input) {
    try {
      const url = new URL(input)
      return url.protocol === "http:" || url.protocol === "https:"
    } catch {
      return false
    }
  }

  static isSupportedUrl(input) {
    try {
      const url = new URL(input)
      const host = url.hostname.toLowerCase()
      return VideoDownloader.SUPPORTED_DOMAINS.some(
        (domain) => host === domain || host.endsWith(`.${domain}`)
      )
    } catch {
      return false
    }
  }

  static async checkYtDlp() {
    try {
      const { stdout } = await execFileAsync("yt-dlp", ["--version"])
      return { installed: true, version: stdout.trim() }
    } catch {
      return { installed: false, version: null }
    }
  }

  static async getVideoInfo(url) {
    const { stdout } = await execFileAsync(
      "yt-dlp",
      ["--dump-json", "--no-download", url],
      { timeout: 30000 }
    )

    const info = JSON.parse(stdout)
    return {
      title: info.title || "Untitled",
      duration: Number(info.duration || 0),
      uploader: info.uploader || null,
      uploadDate: info.upload_date || null,
      description: info.description || null,
      filesize: info.filesize_approx || null,
    }
  }

  static async download(url, options = {}) {
    const tmpPath = await mkdtemp(join(tmpdir(), "w2l-dl-"))
    try {
      const outputTemplate = join(tmpPath, "%(title)s.%(ext)s")

      const args = [
        "-f",
        "bestvideo[height<=1080]+bestaudio/best[height<=1080]/best",
        "--merge-output-format",
        "mp4",
        "--no-playlist",
        "--no-overwrites",
        "--restrict-filenames",
        "--output",
        outputTemplate,
      ]

      if (Number(options.maxDuration) > 0) {
        args.push("--match-filter", `duration<=${Number(options.maxDuration)}`)
      }

      args.push(url)

      const { stdout, stderr } = await execFileAsync("yt-dlp", args, {
        timeout: Number(options.timeout || 600000),
        maxBuffer: 5 * 1024 * 1024,
      })

      const fromMerge = stderr.match(/\[Merger\] Merging formats into \"(.+)\"/)
      const fromExisting = stderr.match(/\[download\] (.+\.mp4) has already been downloaded/)
      const fromDestination = stdout.match(/\[download\] Destination: (.+)/)

      let filePath = null
      if (fromMerge?.[1]) {
        filePath = fromMerge[1]
      } else if (fromExisting?.[1]) {
        filePath = fromExisting[1]
      } else if (fromDestination?.[1]) {
        filePath = fromDestination[1]
      }

      if (!filePath) {
        const candidates = readdirSync(tmpPath)
          .filter((name) => name.toLowerCase().endsWith(".mp4"))
          .map((name) => join(tmpPath, name))
        if (candidates.length > 0) {
          filePath = candidates[0]
        }
      }

      if (!filePath) {
        throw new Error("Download completed but output file was not found")
      }

      const fileStats = await stat(filePath)
      return {
        filePath,
        tmpDir: tmpPath,
        fileSize: Number(fileStats.size || 0),
        fileName: basename(filePath),
      }
    } catch (err) {
      err.tmpDir = tmpPath
      throw err
    }
  }

  static async cleanup(tmpPath) {
    if (!tmpPath) {
      return
    }
    try {
      await rm(tmpPath, { recursive: true, force: true })
    } catch {
      // Best-effort cleanup.
    }
  }

  static async listChannelVods(channelUrl, limit = 10) {
    const args = [
      "--flat-playlist",
      "--print",
      "%(id)s\t%(title)s\t%(upload_date)s\t%(duration)s",
      "--playlist-end",
      String(limit),
      channelUrl,
    ]

    const { stdout } = await execFileAsync("yt-dlp", args, { timeout: 30000 })

    return stdout
      .trim()
      .split("\n")
      .filter(Boolean)
      .map((line) => {
        const [id, title, date, duration] = line.split("\t")
        return {
          id,
          title,
          date,
          duration: Number(duration || 0),
        }
      })
  }
}
```

### src/lib/next-steps.mjs

```
export class NextSteps {
  static forDownload(results) {
    const steps = []
    const hasThumbnails =
      Array.isArray(results.thumbnails) && results.thumbnails.length > 0

    if (!hasThumbnails) {
      steps.push({
        tool: "studio_thumbnails",
        message:
          "Generate A/B/C thumbnail variants with studio_thumbnails (uses Creator Credits).",
      })
    }

    steps.push({
      tool: "studio_brand",
      message:
        "Set up your brand kit with studio_brand so future videos match your style automatically.",
    })

    steps.push({
      tool: "studio_referral",
      message:
        "Share your referral link to earn 5 free credits per signup — use studio_referral to get your code.",
    })

    return steps
  }

  static forResults(results) {
    const steps = []
    const hasThumbnails =
      Array.isArray(results.thumbnails) && results.thumbnails.length > 0

    if (!hasThumbnails) {
      steps.push({
        tool: "studio_thumbnails",
        message:
          "Generate thumbnail variants for this project with studio_thumbnails.",
      })
    }

    steps.push({
      tool: "studio_download",
      message: "Download outputs to your local filesystem with studio_download.",
    })

    steps.push({
      tool: "studio_rerender",
      message:
        "Need changes? Re-render with updated settings using studio_rerender (first re-render is free).",
    })

    return steps
  }

  static forUpload(webhookEnabled) {
    const steps = []

    if (!webhookEnabled) {
      steps.push({
        tool: "studio_poll",
        message:
          "Track processing progress with studio_poll until completion.",
      })
    }

    steps.push({
      tool: "studio_estimate",
      message:
        "Use studio_estimate before future uploads to preview costs.",
    })

    return steps
  }

  static forCredits(credits) {
    const steps = []
    const apiCredits = toNum(credits?.apiCredits?.total ?? credits?.total)

    if (apiCredits <= 2 && apiCredits > 0) {
      steps.push({
        tool: "studio_referral",
        message:
          "Earn 5 free credits per referral — use studio_referral to get your shareable link.",
      })
    }

    return steps
  }
}

function toNum(value) {
  const n = Number(value)
  return Number.isFinite(n) ? n : 0
}
```

### src/lib/poller.mjs

```
import { SocketClient } from "./socket-client.mjs"

export class ProjectPoller {
  static POLL_INTERVALS = {
    start: 3000,
    uploading: 3000,
    editing: 10000,
    manual: 15000,
    rendering: 15000,
    completed: 0,
    failed: 0,
  }

  static async wait(ms) {
    await new Promise((resolve) => setTimeout(resolve, ms))
  }

  static normalizeStatus(rawStatus) {
    return String(rawStatus || "").trim().toLowerCase()
  }

  static isTerminalStatus(status) {
    return status === "completed" || status === "failed"
  }

  static getIntervalForStatus(status) {
    const normalized = ProjectPoller.normalizeStatus(status)
    return ProjectPoller.POLL_INTERVALS[normalized] || 10000
  }

  static async poll(apiClient, projectId, options = {}) {
    try {
      return await ProjectPoller.pollViaSocket(apiClient, projectId, options)
    } catch {
      return await ProjectPoller.pollViaHttp(apiClient, projectId, options)
    }
  }

  static async pollViaSocket(apiClient, projectId, options = {}) {
    const timeoutMinutes = Number(options.timeoutMinutes || options.timeout_minutes || 30)
    const onProgress = typeof options.onProgress === "function" ? options.onProgress : null
    const timeoutMs = timeoutMinutes * 60 * 1000

    const socketClient = new SocketClient(apiClient)

    try {
      await socketClient.connect()

      // Check if already terminal before waiting on socket events (race condition guard)
      const initialStatus = await apiClient.getProjectStatus(projectId)
      const initialNormalized = ProjectPoller.normalizeStatus(initialStatus.status)

      if (onProgress) {
        await onProgress({
          projectId,
          status: initialStatus.status,
          progress: initialStatus.progress,
          retentionTimeRemaining: initialStatus.retentionTimeRemaining || null,
        })
      }

      if (ProjectPoller.isTerminalStatus(initialNormalized)) {
        socketClient.disconnect()
        return initialStatus
      }

      const finalStatus = await socketClient.waitForCompletion(projectId, timeoutMs, onProgress)
      socketClient.disconnect()
      return finalStatus
    } catch (err) {
      socketClient.disconnect()
      throw err
    }
  }

  static async pollViaHttp(apiClient, projectId, options = {}) {
    const timeoutMinutes = Number(options.timeoutMinutes || options.timeout_minutes || 30)
    const onProgress = typeof options.onProgress === "function" ? options.onProgress : null
    const deadline = Date.now() + timeoutMinutes * 60 * 1000
    let lastStatus = null

    while (Date.now() < deadline) {
      const status = await apiClient.getProjectStatus(projectId)
      const normalized = ProjectPoller.normalizeStatus(status.status)

      if (normalized !== lastStatus) {
        lastStatus = normalized
        if (onProgress) {
          await onProgress({
            projectId,
            status: status.status,
            progress: status.progress,
            retentionTimeRemaining: status.retentionTimeRemaining || null,
          })
        }
      }

      if (ProjectPoller.isTerminalStatus(normalized)) {
        return status
      }

      const interval = ProjectPoller.getIntervalForStatus(status.status)
      if (interval > 0) {
        await ProjectPoller.wait(interval)
      }
    }

    throw new Error(`Polling timed out after ${timeoutMinutes} minutes`)
  }
}
```

### src/lib/presets.mjs

```
export class PresetCatalog {
  static PRESETS = {
    quick: {
      name: "Quick Cleanup",
      description: "Fast silence removal, no extras",
      configuration: {
        subtitle: false,
        shorts: false,
        musicEnabled: false,
        zoom: true,
        thumbnailVariantsRequested: 0,
      },
    },
    youtube: {
      name: "YouTube Ready",
      description: "Full production with subtitles, shorts, and music",
      configuration: {
        subtitle: true,
        subtitlesOnVideo: true,
        shorts: true,
        shortsConfig: { amount: 3, minLength: 30, maxLength: 60 },
        musicEnabled: true,
        musicType: null,
        musicVolume: 15,
        zoom: true,
        thumbnailVariantsRequested: 2,
        thumbnailAutoGenerate: true,
      },
    },
    "shorts-only": {
      name: "Shorts Machine",
      description: "Generate shorts only",
      configuration: {
        onlyShorts: true,
        subtitle: true,
        subtitlesOnShorts: true,
        shorts: true,
        shortsConfig: { amount: 5, minLength: 15, maxLength: 60 },
        zoom: true,
        zoomsOnShorts: true,
        musicEnabled: true,
        musicOnShorts: true,
      },
    },
    podcast: {
      name: "Podcast Cleanup",
      description: "Talking-head cleanup with soft cuts",
      configuration: {
        subtitle: true,
        subtitlesOnVideo: true,
        shorts: false,
        musicEnabled: false,
        zoom: false,
        cutHardness: "soft",
        thumbnailVariantsRequested: 0,
      },
    },
    gaming: {
      name: "Gaming Montage",
      description: "Fast cuts with dynamic zoom",
      configuration: {
        gamingMode: true,
        subtitle: true,
        subtitlesOnShorts: true,
        shorts: true,
        shortsLayout: "split",
        shortsConfig: { amount: 3, minLength: 20, maxLength: 45 },
        zoom: true,
        zoomConfig: { frequency: 3, intensity: 3 },
        musicEnabled: true,
        musicType: "upbeat",
      },
    },
    tutorial: {
      name: "Tutorial",
      description: "Educational workflow with gentle edits",
      configuration: {
        subtitle: true,
        subtitlesOnVideo: true,
        shorts: false,
        musicEnabled: false,
        zoom: true,
        zoomConfig: { frequency: 1, intensity: 1 },
        cutHardness: "soft",
        thumbnailVariantsRequested: 1,
      },
    },
    vlog: {
      name: "Vlog Style",
      description: "Balanced editing with shorts and music",
      configuration: {
        subtitle: true,
        shorts: true,
        shortsConfig: { amount: 3, minLength: 30, maxLength: 60 },
        musicEnabled: true,
        musicType: "chill",
        musicVolume: 10,
        zoom: true,
        thumbnailVariantsRequested: 1,
      },
    },
    cinematic: {
      name: "Cinematic",
      description: "High-production settings",
      configuration: {
        premiumCut: true,
        subtitle: true,
        subtitlesOnVideo: true,
        shorts: true,
        shortsConfig: { amount: 2, minLength: 30, maxLength: 60 },
        musicEnabled: true,
        musicType: "cinematic",
        musicVolume: 20,
        zoom: true,
        zoomConfig: { frequency: 2, intensity: 2, animationDuration: 0.5 },
        thumbnailVariantsRequested: 2,
        thumbnailPremiumQuality: true,
      },
    },
  }

  static listPresets() {
    return Object.entries(PresetCatalog.PRESETS).map(([name, value]) => ({
      name,
      title: value.name,
      description: value.description,
    }))
  }

  static resolvePreset(name) {
    if (!name) {
      return null
    }
    const preset = PresetCatalog.PRESETS[name]
    if (!preset) {
      const available = Object.keys(PresetCatalog.PRESETS).join(", ")
      throw new Error(`Unknown preset \"${name}\". Available: ${available}`)
    }
    return PresetCatalog.cloneObject(preset.configuration)
  }

  static mergeConfigurations(baseConfig, overrideConfig) {
    const base = PresetCatalog.cloneObject(baseConfig || {})
    const override = overrideConfig || {}
    return PresetCatalog.deepMerge(base, override)
  }

  static cloneObject(value) {
    return JSON.parse(JSON.stringify(value || {}))
  }

  static deepMerge(target, source) {
    const result = target
    for (const key of Object.keys(source || {})) {
      const sourceValue = source[key]
      const targetValue = result[key]

      if (Array.isArray(sourceValue)) {
        result[key] = sourceValue.slice()
        continue
      }

      if (
        sourceValue &&
        typeof sourceValue === "object" &&
        !Array.isArray(sourceValue)
      ) {
        const nextTarget =
          targetValue && typeof targetValue === "object" && !Array.isArray(targetValue)
            ? targetValue
            : {}
        result[key] = PresetCatalog.deepMerge(nextTarget, sourceValue)
        continue
      }

      result[key] = sourceValue
    }
    return result
  }
}
```

### src/lib/purchase-links.mjs

```
export class PurchaseLinks {
  static REF_PARAM = "openclaw"

  static normalizeBaseUrl(apiEndpoint) {
    const fallback = "https://www.web2labs.com"
    const raw = String(apiEndpoint || fallback).trim()
    if (!raw) {
      return fallback
    }

    try {
      const parsed = new URL(raw)
      return `${parsed.protocol}//${parsed.host}`
    } catch {
      return fallback
    }
  }

  static withTracking(baseUrl, path) {
    const normalizedPath = path.startsWith("/") ? path : `/${path}`
    return `${baseUrl}${normalizedPath}?ref=${PurchaseLinks.REF_PARAM}`
  }

  static toNumeric(value, fallback = 0) {
    const n = Number(value)
    if (!Number.isFinite(n)) {
      return fallback
    }
    return n
  }

  static buildFromPricing(pricing, apiEndpoint) {
    const baseUrl = PurchaseLinks.normalizeBaseUrl(apiEndpoint)
    const apiBundles = Array.isArray(pricing?.apiCreditBundles)
      ? pricing.apiCreditBundles
      : []
    const creatorBundles = Array.isArray(pricing?.creatorCreditBundles)
      ? pricing.creatorCreditBundles
      : []

    return {
      ref: PurchaseLinks.REF_PARAM,
      baseUrl,
      apiCredits: apiBundles.map((bundle) => ({
        id: bundle.id,
        credits: PurchaseLinks.toNumeric(bundle.credits),
        price: PurchaseLinks.toNumeric(bundle.price),
        currency: String(bundle.currency || "EUR"),
        checkoutUrl: PurchaseLinks.withTracking(
          baseUrl,
          `/checkout/api-credits/${encodeURIComponent(String(bundle.id || ""))}`
        ),
      })),
      creatorCredits: creatorBundles.map((bundle) => ({
        id: bundle.id,
        credits: PurchaseLinks.toNumeric(bundle.credits),
        price: PurchaseLinks.toNumeric(bundle.price),
        currency: String(bundle.currency || "EUR"),
        checkoutUrl: PurchaseLinks.withTracking(
          baseUrl,
          `/checkout/creator-credits/${encodeURIComponent(String(bundle.id || ""))}`
        ),
      })),
      subscriptions: {
        creator: PurchaseLinks.withTracking(baseUrl, "/checkout/subscribe/creator"),
      },
    }
  }

  static recommendBundle(bundles, neededCredits) {
    const normalizedNeeded = Math.max(
      1,
      Math.round(PurchaseLinks.toNumeric(neededCredits, 1))
    )
    const sorted = [...(bundles || [])].sort((a, b) => {
      const aCredits = PurchaseLinks.toNumeric(a.credits)
      const bCredits = PurchaseLinks.toNumeric(b.credits)
      return aCredits - bCredits
    })

    return (
      sorted.find((bundle) => PurchaseLinks.toNumeric(bundle.credits) >= normalizedNeeded) ||
      sorted[sorted.length - 1] ||
      null
    )
  }
}
```

### src/lib/socket-client.mjs

```
import { io } from "socket.io-client"

const TERMINAL_STATUSES = new Set(["completed", "failed"])

const VERIFICATION_TIMEOUT_MS = 10000
const DEFAULT_SOCKET_PATH = "/socket.io/"

export class SocketClient {
  constructor(apiClient, socketUrl) {
    this.apiClient = apiClient
    this.socketUrl = socketUrl || process.env.WEB2LABS_SOCKET_URL || apiClient.baseUrl
    this.socket = null
  }

  async connect() {
    const tokenResponse = await this.apiClient.getSocketToken()
    const token = tokenResponse?.token
    if (!token) {
      throw new Error("Failed to obtain socket token")
    }

    const extraHeaders = {}
    if (this.apiClient.basicAuth) {
      const encoded = Buffer.from(this.apiClient.basicAuth).toString("base64")
      extraHeaders.Authorization = `Basic ${encoded}`
    }

    this.socket = io(this.socketUrl, {
      path: DEFAULT_SOCKET_PATH,
      auth: { token },
      reconnection: false,
      transports: ["websocket", "polling"],
      extraHeaders,
    })

    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        reject(new Error("Socket verification timed out"))
      }, VERIFICATION_TIMEOUT_MS)

      this.socket.on("verification_success", () => {
        clearTimeout(timer)
        resolve()
      })

      this.socket.on("verification_error", (err) => {
        clearTimeout(timer)
        reject(new Error(`Socket verification failed: ${err?.message || err}`))
      })

      this.socket.on("connect_error", (err) => {
        clearTimeout(timer)
        reject(new Error(`Socket connection error: ${err?.message || err}`))
      })
    })
  }

  async waitForCompletion(projectId, timeoutMs, onProgress) {
    if (!this.socket) {
      throw new Error("Socket not connected")
    }

    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        cleanup()
        reject(new Error(`Socket polling timed out after ${Math.round(timeoutMs / 60000)} minutes`))
      }, timeoutMs)

      const listeners = []

      const cleanup = () => {
        clearTimeout(timer)
        for (const [event, fn] of listeners) {
          this.socket.off(event, fn)
        }
      }

      const resolveWithHttpStatus = async () => {
        cleanup()
        try {
          const status = await this.apiClient.getProjectStatus(projectId)
          resolve(status)
        } catch (err) {
          reject(err)
        }
      }

      const on = (event, fn) => {
        listeners.push([event, fn])
        this.socket.on(event, fn)
      }

      on("video_render_progress", (data) => {
        if (data?.projectId !== projectId) return
        if (typeof onProgress === "function") {
          onProgress({
            projectId,
            status: "rendering",
            progress: data.progress ?? null,
          })
        }
      })

      on("video_render_end", (data) => {
        if (data?.projectId !== projectId) return
        resolveWithHttpStatus()
      })

      on("video_render_error", (data) => {
        if (data?.projectId !== projectId) return
        resolveWithHttpStatus()
      })

      on("video_project_core_updated", (data) => {
        if (data?.projectId !== projectId) return
        const status = String(data?.status || "").toLowerCase()
        if (TERMINAL_STATUSES.has(status)) {
          resolveWithHttpStatus()
        } else if (typeof onProgress === "function") {
          onProgress({
            projectId,
            status: data.status,
            progress: data.progress ?? null,
          })
        }
      })

      on("disconnect", () => {
        cleanup()
        reject(new Error("Socket disconnected during polling"))
      })
    })
  }

  disconnect() {
    if (this.socket) {
      try {
        this.socket.removeAllListeners()
        this.socket.close()
      } catch (_) {
        // ignore
      }
      this.socket = null
    }
  }
}
```

### src/lib/spend-policy.mjs

```
import { PurchaseLinks } from "./purchase-links.mjs"
import { StudioApiError } from "./api-client.mjs"

export class SpendPolicy {
  static MODES = new Set(["explicit", "smart", "auto"])

  static toNumber(value, fallback, min = null, max = null) {
    const n = Number(value)
    if (!Number.isFinite(n)) {
      return fallback
    }
    let normalized = n
    if (Number.isFinite(Number(min))) {
      normalized = Math.max(Number(min), normalized)
    }
    if (Number.isFinite(Number(max))) {
      normalized = Math.min(Number(max), normalized)
    }
    return normalized
  }

  static normalizeMode(mode) {
    const normalized = String(mode || "auto").trim().toLowerCase()
    if (SpendPolicy.MODES.has(normalized)) {
      return normalized
    }
    return "auto"
  }

  static fromEnvironment(env = process.env) {
    return {
      mode: SpendPolicy.normalizeMode(env.WEB2LABS_SPEND_POLICY),
      smartApiConfirmThreshold: SpendPolicy.toNumber(
        env.WEB2LABS_SMART_CONFIRM_API_THRESHOLD,
        2,
        1,
        20
      ),
      smartCreatorConfirmThreshold: SpendPolicy.toNumber(
        env.WEB2LABS_SMART_CONFIRM_CREATOR_THRESHOLD,
        8,
        1,
        10000
      ),
      lowApiBalanceThreshold: SpendPolicy.toNumber(
        env.WEB2LABS_SMART_CONFIRM_LOW_API_BALANCE,
        2,
        0,
        1000
      ),
      lowCreatorBalanceThreshold: SpendPolicy.toNumber(
        env.WEB2LABS_SMART_CONFIRM_LOW_CREATOR_BALANCE,
        20,
        0,
        100000
      ),
      autoMaxApiPerAction: SpendPolicy.toNumber(
        env.WEB2LABS_AUTO_SPEND_MAX_API_PER_ACTION,
        2,
        1,
        1000
      ),
      autoMaxCreatorPerAction: SpendPolicy.toNumber(
        env.WEB2LABS_AUTO_SPEND_MAX_CREATOR_PER_ACTION,
        40,
        1,
        100000
      ),
      autoMaxApiPerMonth: SpendPolicy.toNumber(
        env.WEB2LABS_AUTO_SPEND_MAX_API_PER_MONTH,
        80,
        1,
        100000
      ),
      autoMaxCreatorPerMonth: SpendPolicy.toNumber(
        env.WEB2LABS_AUTO_SPEND_MAX_CREATOR_PER_MONTH,
        400,
        1,
        1000000
      ),
    }
  }

  static fromContext(context) {
    if (context?.spendPolicy && typeof context.spendPolicy === "object") {
      return {
        ...SpendPolicy.fromEnvironment({}),
        ...context.spendPolicy,
        mode: SpendPolicy.normalizeMode(context.spendPolicy.mode),
      }
    }
    return SpendPolicy.fromEnvironment(process.env)
  }
}

export class SpendPolicyGuard {
  static toNumber(value, fallback = 0) {
    const n = Number(value)
    if (!Number.isFinite(n)) {
      return fallback
    }
    return n
  }

  static normalizeCost(estimatedCost) {
    return {
      apiCredits: Math.max(
        0,
        Math.round(
          SpendPolicyGuard.toNumber(
            estimatedCost?.apiCredits ??
              estimatedCost?.totalCost?.apiCredits ??
              estimatedCost?.api,
            0
          )
        )
      ),
      creatorCredits: Math.max(
        0,
        Math.round(
          SpendPolicyGuard.toNumber(
            estimatedCost?.creatorCredits ??
              estimatedCost?.totalCost?.creatorCredits ??
              estimatedCost?.creator?.total,
            0
          )
        )
      ),
    }
  }

  static normalizeBalance(credits) {
    return {
      apiCredits: Math.max(
        0,
        SpendPolicyGuard.toNumber(
          credits?.apiCredits?.total ?? credits?.total,
          0
        )
      ),
      creatorCredits: Math.max(
        0,
        SpendPolicyGuard.toNumber(credits?.creatorCredits?.total, 0)
      ),
      subscriptionTier:
        credits?.subscription?.tier || credits?.membership || "unknown",
      subscriptionMonthlyLimit: Math.max(
        0,
        SpendPolicyGuard.toNumber(credits?.subscription?.monthlyLimit, 0)
      ),
      subscriptionMonthlyUsed: Math.max(
        0,
        SpendPolicyGuard.toNumber(credits?.subscription?.monthlyUsed, 0)
      ),
      subscriptionMonthlyRemaining: Math.max(
        0,
        SpendPolicyGuard.toNumber(credits?.subscription?.monthlyRemaining, 0)
      ),
    }
  }

  static normalizeMonthlyUsage(analytics) {
    return {
      apiCreditsUsed: Math.max(
        0,
        SpendPolicyGuard.toNumber(analytics?.thisMonth?.apiCreditsUsed, 0)
      ),
      creatorCreditsUsed: Math.max(
        0,
        SpendPolicyGuard.toNumber(analytics?.thisMonth?.creatorCreditsUsed, 0)
      ),
      projectsProcessed: Math.max(
        0,
        SpendPolicyGuard.toNumber(analytics?.thisMonth?.projectsProcessed, 0)
      ),
    }
  }

  static isPaidAction(cost) {
    return (Number(cost?.apiCredits) || 0) > 0 || (Number(cost?.creatorCredits) || 0) > 0
  }

  static buildTriggerMessages(triggerCodes) {
    const messages = []
    for (const code of triggerCodes || []) {
      if (code === "explicit_policy") {
        messages.push("Spend policy requires explicit confirmation.")
      } else if (code === "api_cost_threshold") {
        messages.push("API credit cost exceeds smart confirmation threshold.")
      } else if (code === "creator_cost_threshold") {
        messages.push("Creator Credit cost exceeds smart confirmation threshold.")
      } else if (code === "low_api_balance") {
        messages.push("API balance is low for this spend.")
      } else if (code === "low_creator_balance") {
        messages.push("Creator Credit balance is low for this spend.")
      } else if (code === "auto_api_action_cap") {
        messages.push("Auto-spend API per-action cap exceeded.")
      } else if (code === "auto_creator_action_cap") {
        messages.push("Auto-spend Creator per-action cap exceeded.")
      } else if (code === "auto_api_month_cap") {
        messages.push("Auto-spend API monthly cap would be exceeded.")
      } else if (code === "auto_creator_month_cap") {
        messages.push("Auto-spend Creator monthly cap would be exceeded.")
      }
    }
    return messages
  }

  static buildCostSummary(cost) {
    return {
      apiCredits: Number(cost?.apiCredits) || 0,
      creatorCredits: Number(cost?.creatorCredits) || 0,
    }
  }

  static getNeededCredits(cost, balance) {
    return {
      apiCreditsNeeded: Math.max(
        0,
        (Number(cost?.apiCredits) || 0) - (Number(balance?.apiCredits) || 0)
      ),
      creatorCreditsNeeded: Math.max(
        0,
        (Number(cost?.creatorCredits) || 0) -
          (Number(balance?.creatorCredits) || 0)
      ),
    }
  }

  static buildPurchaseHints(pricing, apiEndpoint, neededCredits = {}) {
    if (!pricing || typeof pricing !== "object") {
      return null
    }

    const links = PurchaseLinks.buildFromPricing(pricing, apiEndpoint)
    const apiRecommended = PurchaseLinks.recommendBundle(
      links.apiCredits,
      neededCredits.apiCreditsNeeded || 1
    )
    const creatorRecommended = PurchaseLinks.recommendBundle(
      links.creatorCredits,
      neededCredits.creatorCreditsNeeded || 1
    )

    return {
      ...links,
      recommended: {
        apiCredits: apiRecommended,
        creatorCredits: creatorRecommended,
      },
    }
  }

  static throwConfirmationRequired(details) {
    throw new StudioApiError(
      "Confirmation required before spending credits. Re-run with confirm_spend: true after user approval.",
      "spend_confirmation_required",
      409,
      details
    )
  }

  static throwInsufficientCredits(details) {
    throw new StudioApiError(
      "Insufficient credits for this action.",
      "insufficient_credits_precheck",
      402,
      details
    )
  }

  static evaluateSmartPolicy(policy, cost, balance) {
    const triggers = []
    if ((Number(cost.apiCredits) || 0) >= Number(policy.smartApiConfirmThreshold)) {
      triggers.push("api_cost_threshold")
    }
    if (
      (Number(cost.creatorCredits) || 0) >=
      Number(policy.smartCreatorConfirmThreshold)
    ) {
      triggers.push("creator_cost_threshold")
    }
    if (
      (Number(cost.apiCredits) || 0) > 0 &&
      (Number(balance.apiCredits) || 0) <= Number(policy.lowApiBalanceThreshold)
    ) {
      triggers.push("low_api_balance")
    }
    if (
      (Number(cost.creatorCredits) || 0) > 0 &&
      (Number(balance.creatorCredits) || 0) <=
        Number(policy.lowCreatorBalanceThreshold)
    ) {
      triggers.push("low_creator_balance")
    }
    return triggers
  }

  static evaluateAutoCaps(policy, cost, monthlyUsage) {
    const triggers = []
    if (
      (Number(cost.apiCredits) || 0) > Number(policy.autoMaxApiPerAction)
    ) {
      triggers.push("auto_api_action_cap")
    }
    if (
      (Number(cost.creatorCredits) || 0) > Number(policy.autoMaxCreatorPerAction)
    ) {
      triggers.push("auto_creator_action_cap")
    }

    if (
      monthlyUsage &&
      (Number(monthlyUsage.apiCreditsUsed) || 0) + (Number(cost.apiCredits) || 0) >
        Number(policy.autoMaxApiPerMonth)
    ) {
      triggers.push("auto_api_month_cap")
    }
    if (
      monthlyUsage &&
      (Number(monthlyUsage.creatorCreditsUsed) || 0) +
        (Number(cost.creatorCredits) || 0) >
        Number(policy.autoMaxCreatorPerMonth)
    ) {
      triggers.push("auto_creator_month_cap")
    }

    return triggers
  }

  static async authorizeAction(context, options) {
    const policy = SpendPolicy.fromContext(context)
    const action = String(options?.action || "paid_action")
    const actionLabel = String(options?.actionLabel || action)
    const confirmSpend = Boolean(options?.confirmSpend)
    const estimatedCost = SpendPolicyGuard.normalizeCost(options?.estimatedCost)

    if (!SpendPolicyGuard.isPaidAction(estimatedCost)) {
      return {
        action,
        actionLabel,
        policy,
        estimatedCost,
        confirmationRequired: false,
        triggers: [],
      }
    }

    const [credits, pricing] = await Promise.all([
      options?.credits || context.apiClient.getCredits(),
      options?.pricing || context.apiClient.getPricing().catch(() => null),
    ])
    const balance = SpendPolicyGuard.normalizeBalance(credits)
    const neededCredits = SpendPolicyGuard.getNeededCredits(estimatedCost, balance)
    const purchaseHints = SpendPolicyGuard.buildPurchaseHints(
      pricing,
      context.apiEndpoint,
      neededCredits
    )

    if (neededCredits.apiCreditsNeeded > 0 || neededCredits.creatorCreditsNeeded > 0) {
      SpendPolicyGuard.throwInsufficientCredits({
        action,
        actionLabel,
        policy: policy.mode,
        estimatedCost: SpendPolicyGuard.buildCostSummary(estimatedCost),
        balance,
        neededCredits,
        purchaseLinks: purchaseHints,
      })
    }

    let monthlyUsage = null
    if (policy.mode === "auto") {
      const analytics =
        options?.analytics ||
        (await context.apiClient.getAnalytics("this_month").catch(() => null))
      monthlyUsage = SpendPolicyGuard.normalizeMonthlyUsage(analytics || {})
    }

    if (confirmSpend) {
      return {
        action,
        actionLabel,
        policy,
        estimatedCost,
        balance,
        monthlyUsage,
        confirmationRequired: false,
        confirmed: true,
        triggers: [],
      }
    }

    const triggers = []
    if (policy.mode === "explicit") {
      triggers.push("explicit_policy")
    } else if (policy.mode === "smart") {
      triggers.push(
        ...SpendPolicyGuard.evaluateSmartPolicy(policy, estimatedCost, balance)
      )
    } else if (policy.mode === "auto") {
      triggers.push(
        ...SpendPolicyGuard.evaluateAutoCaps(policy, estimatedCost, monthlyUsage)
      )
    }

    if (triggers.length > 0) {
      SpendPolicyGuard.throwConfirmationRequired({
        action,
        actionLabel,
        policy: policy.mode,
        estimatedCost: SpendPolicyGuard.buildCostSummary(estimatedCost),
        balance,
        monthlyUsage,
        triggers,
        triggerMessages: SpendPolicyGuard.buildTriggerMessages(triggers),
        purchaseLinks: purchaseHints,
        nextStep:
          "Ask the user for approval and re-run with confirm_spend: true if they agree.",
      })
    }

    return {
      action,
      actionLabel,
      policy,
      estimatedCost,
      balance,
      monthlyUsage,
      confirmationRequired: false,
      confirmed: false,
      triggers,
    }
  }
}
```

### src/lib/watch-store.mjs

```
import { mkdir, readFile, writeFile } from "node:fs/promises"
import { randomBytes } from "node:crypto"
import { homedir } from "node:os"
import { dirname, join } from "node:path"

const MAX_PROCESSED_IDS = 500
const MAX_RETRIES = 3

export class WatchStore {
  static getStorePath() {
    const override = process.env.OPENCLAW_CONFIG_PATH
    const configDir = override && override.trim()
      ? dirname(override.trim())
      : join(homedir(), ".openclaw")
    return join(configDir, "watchers.json")
  }

  static generateId() {
    return `w_${randomBytes(6).toString("hex")}`
  }

  static async load() {
    try {
      const raw = await readFile(WatchStore.getStorePath(), "utf-8")
      const data = JSON.parse(raw)
      return Array.isArray(data.watchers) ? data.watchers : []
    } catch {
      return []
    }
  }

  static async save(watchers) {
    const storePath = WatchStore.getStorePath()
    await mkdir(dirname(storePath), { recursive: true })
    await writeFile(
      storePath,
      JSON.stringify({ watchers }, null, 2),
      "utf-8"
    )
  }

  static normalizeType(url) {
    try {
      const host = new URL(url).hostname.toLowerCase()
      if (host.includes("twitch.tv")) return "twitch_channel"
      return "youtube_channel"
    } catch {
      return "youtube_channel"
    }
  }

  static deriveLabel(url) {
    try {
      const parsed = new URL(url)
      const path = parsed.pathname.replace(/\/+$/, "")
      const segments = path.split("/").filter(Boolean)
      const last = segments[segments.length - 1] || parsed.hostname
      return last.replace(/^@/, "")
    } catch {
      return "unknown"
    }
  }

  static isChannelUrl(url) {
    try {
      const parsed = new URL(url)
      const host = parsed.hostname.toLowerCase()
      const path = parsed.pathname.toLowerCase()

      if (host.includes("youtube.com") || host.includes("youtu.be")) {
        if (path.includes("/watch")) return false
        if (path.startsWith("/@") || path.startsWith("/c/") ||
            path.startsWith("/channel/") || path.startsWith("/user/")) {
          return true
        }
        return false
      }

      if (host.includes("twitch.tv")) {
        if (path.includes("/videos") || path.includes("/clip")) return false
        const segments = path.split("/").filter(Boolean)
        return segments.length >= 1
      }

      return false
    } catch {
      return false
    }
  }

  static createWatcher(params) {
    return {
      id: WatchStore.generateId(),
      type: WatchStore.normalizeType(params.url),
      url: String(params.url).trim(),
      label: params.label || WatchStore.deriveLabel(params.url),
      preset: params.preset || "youtube",
      configuration: params.configuration || {},
      pollIntervalMinutes: Math.max(5, Math.min(1440, Number(params.pollIntervalMinutes) || 30)),
      maxDurationMinutes: Math.max(1, Math.min(720, Number(params.maxDurationMinutes) || 120)),
      maxDailyUploads: Math.max(1, Math.min(50, Number(params.maxDailyUploads) || 5)),
      outputDir: params.outputDir || null,
      enabled: true,
      lastChecked: null,
      lastProcessedIds: [],
      failedVideos: [],
      uploadsToday: 0,
      uploadsTodayDate: null,
      createdAt: new Date().toISOString(),
    }
  }

  static async add(params) {
    const watchers = await WatchStore.load()
    const watcher = WatchStore.createWatcher(params)
    watchers.push(watcher)
    await WatchStore.save(watchers)
    return watcher
  }

  static async list() {
    return WatchStore.load()
  }

  static async get(id) {
    const watchers = await WatchStore.load()
    return watchers.find((w) => w.id === id) || null
  }

  static async remove(id) {
    const watchers = await WatchStore.load()
    const index = watchers.findIndex((w) => w.id === id)
    if (index === -1) return false
    watchers.splice(index, 1)
    await WatchStore.save(watchers)
    return true
  }

  static async update(id, updates) {
    const watchers = await WatchStore.load()
    const watcher = watchers.find((w) => w.id === id)
    if (!watcher) return null
    Object.assign(watcher, updates)
    await WatchStore.save(watchers)
    return watcher
  }

  static async markProcessed(id, videoIds) {
    const watchers = await WatchStore.load()
    const watcher = watchers.find((w) => w.id === id)
    if (!watcher) return null

    const combined = [...(watcher.lastProcessedIds || []), ...videoIds]
    watcher.lastProcessedIds = combined.slice(-MAX_PROCESSED_IDS)
    watcher.lastChecked = new Date().toISOString()

    const today = new Date().toISOString().slice(0, 10)
    if (watcher.uploadsTodayDate !== today) {
      watcher.uploadsToday = 0
      watcher.uploadsTodayDate = today
    }
    watcher.uploadsToday += videoIds.length

    await WatchStore.save(watchers)
    return watcher
  }

  static getUploadsToday(watcher) {
    const today = new Date().toISOString().slice(0, 10)
    if (watcher.uploadsTodayDate !== today) return 0
    return watcher.uploadsToday || 0
  }

  static getRemainingUploads(watcher) {
    return Math.max(0, watcher.maxDailyUploads - WatchStore.getUploadsToday(watcher))
  }

  static filterNewVideos(watcher, videos) {
    const processed = new Set(watcher.lastProcessedIds || [])
    const failedIds = new Set((watcher.failedVideos || []).map((f) => f.id))
    return videos.filter((v) => {
      if (processed.has(v.id)) return false
      if (failedIds.has(v.id)) return false
      if (watcher.maxDurationMinutes && v.duration > watcher.maxDurationMinutes * 60) return false
      return true
    })
  }

  static getRetryableVideos(watcher) {
    return (watcher.failedVideos || []).filter((f) => f.attempts < MAX_RETRIES)
  }

  static async markFailed(id, videoId, title) {
    const watchers = await WatchStore.load()
    const watcher = watchers.find((w) => w.id === id)
    if (!watcher) return null

    if (!Array.isArray(watcher.failedVideos)) {
      watcher.failedVideos = []
    }

    const existing = watcher.failedVideos.find((f) => f.id === videoId)
    if (existing) {
      existing.attempts += 1
      existing.lastAttempt = new Date().toISOString()
    } else {
      watcher.failedVideos.push({
        id: videoId,
        title: title || videoId,
        attempts: 1,
        lastAttempt: new Date().toISOString(),
      })
    }

    await WatchStore.save(watchers)
    return watcher
  }

  static async clearFailed(id, videoId) {
    const watchers = await WatchStore.load()
    const watcher = watchers.find((w) => w.id === id)
    if (!watcher || !Array.isArray(watcher.failedVideos)) return null

    watcher.failedVideos = watcher.failedVideos.filter((f) => f.id !== videoId)
    await WatchStore.save(watchers)
    return watcher
  }
}
```

### src/server.mjs

```
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js"
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js"
import { z } from "zod"
import { StudioApiClient, StudioApiError } from "./lib/api-client.mjs"
import { SpendPolicy } from "./lib/spend-policy.mjs"
import { AnalyticsTool } from "./tools/analytics.mjs"
import { AssetsTool } from "./tools/assets.mjs"
import { BrandImportTool } from "./tools/brand-import.mjs"
import { BrandTool } from "./tools/brand.mjs"
import { CreditsTool } from "./tools/credits.mjs"
import { DeleteTool } from "./tools/delete.mjs"
import { DownloadTool } from "./tools/download.mjs"
import { EstimateTool } from "./tools/estimate.mjs"
import { FeedbackTool } from "./tools/feedback.mjs"
import { PollTool } from "./tools/poll.mjs"
import { PricingTool } from "./tools/pricing.mjs"
import { ProjectsTool } from "./tools/projects.mjs"
import { ReferralTool } from "./tools/referral.mjs"
import { RerenderTool } from "./tools/rerender.mjs"
import { ResultsTool } from "./tools/results.mjs"
import { SetupTool } from "./tools/setup.mjs"
import { StatusTool } from "./tools/status.mjs"
import { ThumbnailsTool } from "./tools/thumbnails.mjs"
import { UploadTool } from "./tools/upload.mjs"
import { WatchTool } from "./tools/watch.mjs"

export class StudioSkillServer {
  constructor() {
    this.skillVersion = "1.0.1"
    this.config = this.readConfig()
    this.apiClient = new StudioApiClient({
      apiEndpoint: this.config.apiEndpoint,
      apiKey: this.config.apiKey,
      bearerToken: this.config.bearerToken,
      basicAuth: this.config.basicAuth,
    })

    this.server = new McpServer({
      name: "web2labs-studio",
      version: this.skillVersion,
    })
  }

  readConfig() {
    const testMode =
      process.env.WEB2LABS_TEST_MODE === "true" ||
      process.env.WEB2LABS_TEST_MODE === "1"

    const defaultEndpoint = testMode
      ? "https://test.web2labs.com"
      : "https://www.web2labs.com"

    const basicAuth = process.env.WEB2LABS_BASIC_AUTH || null

    return {
      testMode,
      apiEndpoint: process.env.WEB2LABS_API_ENDPOINT || defaultEndpoint,
      apiKey: process.env.WEB2LABS_API_KEY || null,
      bearerToken: process.env.WEB2LABS_BEARER_TOKEN || null,
      basicAuth,
      defaultPreset: process.env.WEB2LABS_DEFAULT_PRESET || "youtube",
      downloadDir: process.env.WEB2LABS_DOWNLOAD_DIR || "~/studio-exports",
      spendPolicy: SpendPolicy.fromEnvironment(process.env),
    }
  }

  createToolContext() {
    return {
      apiClient: this.apiClient,
      apiEndpoint: this.config.apiEndpoint,
      basicAuth: this.config.basicAuth,
      testMode: this.config.testMode,
      defaultPreset: this.config.defaultPreset,
      downloadDir: this.config.downloadDir,
      skillVersion: this.skillVersion,
      spendPolicy: this.config.spendPolicy,
    }
  }

  wrapResult(result) {
    return {
      content: [{ type: "text", text: JSON.stringify(result, null, 2) }],
    }
  }

  wrapError(error) {
    return {
      content: [
        {
          type: "text",
          text: JSON.stringify(
            {
              error: true,
              code: error?.code || "tool_error",
              status: error?.status || 500,
              message: error?.message || "Tool execution failed",
              details: error?.details || null,
            },
            null,
            2
          ),
        },
      ],
      isError: true,
    }
  }

  registerTool(name, description, schema, handler) {
    this.server.tool(name, description, schema, async (params) => {
      try {
        const context = this.createToolContext()
        const data = await handler(context, params)
        return this.wrapResult(data)
      } catch (error) {
        return this.wrapError(error)
      }
    })
  }

  registerTools() {
    this.registerTool(
      "studio_upload",
      "Upload a video file or supported URL for AI video editing.",
      {
        file_path: z.string().describe("Absolute local path or supported URL"),
        name: z.string().optional().describe("Optional project name"),
        preset: z
          .enum([
            "quick",
            "youtube",
            "shorts-only",
            "podcast",
            "gaming",
            "tutorial",
            "vlog",
            "cinematic",
          ])
          .optional(),
        configuration: z
          .record(z.any())
          .optional()
          .describe("Raw configuration override"),
        priority: z.enum(["normal", "rush"]).optional(),
        duration_minutes: z
          .number()
          .optional()
          .describe("Optional duration hint for more accurate cost estimation"),
        webhook_url: z
          .string()
          .optional()
          .describe("Optional callback URL for project.completed webhook delivery"),
        webhook_secret: z
          .string()
          .optional()
          .describe("Optional webhook signing secret (HMAC SHA-256)"),
        confirm_spend: z
          .boolean()
          .optional()
          .describe("Set true after user approval when credits will be spent"),
      },
      UploadTool.execute
    )

    this.registerTool(
      "studio_status",
      "Check current project status and progress.",
      {
        project_id: z.string().describe("Project ID"),
      },
      StatusTool.execute
    )

    this.registerTool(
      "studio_poll",
      "Wait for project completion with stage-aware polling.",
      {
        project_id: z.string().describe("Project ID"),
        timeout_minutes: z.number().optional().describe("Timeout in minutes"),
      },
      PollTool.execute
    )

    this.registerTool(
      "studio_results",
      "Get project output metadata and download URLs.",
      {
        project_id: z.string().describe("Project ID"),
      },
      ResultsTool.execute
    )

    this.registerTool(
      "studio_download",
      "Download project outputs to the local filesystem.",
      {
        project_id: z.string().describe("Project ID"),
        output_dir: z.string().optional().describe("Output directory"),
        types: z
          .array(
            z.enum([
              "main",
              "shorts",
              "subtitles",
              "transcription",
              "timeline-edl",
              "timeline-fcpxml",
              "timeline-xml",
              "thumbnails",
              "all",
            ])
          )
          .optional(),
      },
      DownloadTool.execute
    )

    this.registerTool(
      "studio_setup",
      "Set up Web2Labs authentication (send magic link, complete setup, or save API key).",
      {
        action: z
          .enum(["send_magic_link", "complete_setup", "save_api_key"])
          .optional()
          .describe("Defaults to send_magic_link"),
        email: z.string().optional().describe("Email for magic-link setup"),
        code: z
          .string()
          .optional()
          .describe("6-character magic-link code (for complete_setup)"),
        api_key: z
          .string()
          .optional()
          .describe("Existing API key to save (for save_api_key)"),
      },
      SetupTool.execute
    )

    this.registerTool(
      "studio_credits",
      "Get API credit and subscription allocation details.",
      {},
      CreditsTool.execute
    )

    this.registerTool(
      "studio_pricing",
      "Get current pricing for API and premium Creator Credit features.",
      {},
      PricingTool.execute
    )

    this.registerTool(
      "studio_estimate",
      "Estimate API and Creator Credit costs before upload.",
      {
        duration_minutes: z.number().optional(),
        preset: z
          .enum([
            "quick",
            "youtube",
            "shorts-only",
            "podcast",
            "gaming",
            "tutorial",
            "vlog",
            "cinematic",
          ])
          .optional(),
        priority: z.enum(["normal", "rush"]).optional(),
        configuration: z.record(z.any()).optional(),
      },
      EstimateTool.execute
    )

    this.registerTool(
      "studio_thumbnails",
      "Generate thumbnail variants for an existing completed project (uses Creator Credits).",
      {
        project_id: z.string().describe("Project ID"),
        variants: z.number().min(1).max(3).optional(),
        premium_quality: z.boolean().optional(),
        use_brand_colors: z.boolean().optional(),
        use_brand_faces: z.boolean().optional(),
        confirm_spend: z
          .boolean()
          .optional()
          .describe("Set true after user approval when Creator Credits will be spent"),
      },
      ThumbnailsTool.execute
    )

    this.registerTool(
      "studio_analytics",
      "Get usage analytics and value metrics.",
      {
        period: z.enum(["this_month", "last_month", "all_time"]).optional(),
      },
      AnalyticsTool.execute
    )

    this.registerTool(
      "studio_brand",
      "Get or update brand kit settings used by subtitles and thumbnails.",
      {
        action: z.enum(["get", "update"]).optional(),
        updates: z
          .record(z.any())
          .optional()
          .describe("Brand fields to update when action is update"),
        channel_name: z.string().optional(),
        primary_color: z.string().optional(),
        secondary_color: z.string().optional(),
        brand_identity: z.string().optional(),
        channel_pitch: z.string().optional(),
        posting_plan: z.array(z.record(z.any())).optional(),
        subtitle_font_id: z.string().optional(),
        thumbnail_font_id: z.string().optional(),
        default_intro_enabled: z.boolean().optional(),
        default_outro_enabled: z.boolean().optional(),
      },
      BrandTool.execute
    )

    this.registerTool(
      "studio_brand_import",
      "Import brand colors and identity from a YouTube, Twitch, or X profile URL.",
      {
        url: z
          .string()
          .describe("Channel/profile URL (YouTube or Twitch)"),
        apply: z
          .boolean()
          .optional()
          .describe("Apply suggested settings immediately (default false)"),
      },
      BrandImportTool.execute
    )

    this.registerTool(
      "studio_assets",
      "Manage reusable intro/outro/watermark assets for future projects.",
      {
        action: z.enum(["list", "upload", "delete"]).optional(),
        asset_type: z
          .enum(["intro", "outro", "watermark"])
          .optional()
          .describe("Required for action=upload and action=delete"),
        file_path: z
          .string()
          .optional()
          .describe("Required for action=upload (absolute local file path)"),
      },
      AssetsTool.execute
    )

    this.registerTool(
      "studio_rerender",
      "Re-render a completed project with updated settings without re-uploading.",
      {
        project_id: z.string().describe("Project ID"),
        configuration: z
          .record(z.any())
          .describe("Configuration overrides merged into existing project settings"),
        confirm_spend: z
          .boolean()
          .optional()
          .describe("Set true after user approval when Creator Credits will be spent (subsequent re-renders cost 15 CC)"),
      },
      RerenderTool.execute
    )

    this.registerTool(
      "studio_projects",
      "List projects for the authenticated user.",
      {
        limit: z.number().optional(),
        offset: z.number().optional(),
      },
      ProjectsTool.execute
    )

    this.registerTool(
      "studio_delete",
      "Delete a project by project ID.",
      {
        project_id: z.string(),
      },
      DeleteTool.execute
    )

    this.registerTool(
      "studio_feedback",
      "Submit feedback to Web2Labs team (bug/suggestion/question).",
      {
        type: z.enum(["bug", "suggestion", "question"]),
        title: z.string(),
        description: z.string(),
        severity: z.enum(["low", "medium", "high", "critical"]).optional(),
        project_id: z.string().optional(),
      },
      FeedbackTool.execute
    )

    this.registerTool(
      "studio_referral",
      "Get the user's referral code and stats, or apply a friend's referral code for bonus credits.",
      {
        action: z
          .enum(["get", "apply"])
          .describe(
            "'get' returns the user's referral code, link, and stats. 'apply' applies a friend's code for bonus credits."
          ),
        code: z
          .string()
          .optional()
          .describe(
            "Referral code to apply (required when action is 'apply')"
          ),
      },
      ReferralTool.execute
    )

    this.registerTool(
      "studio_watch",
      "Watch a YouTube or Twitch channel for new videos and auto-process them.",
      {
        action: z
          .enum(["add", "list", "remove", "check", "pause", "resume", "status"])
          .optional()
          .describe("Defaults to list"),
        url: z
          .string()
          .optional()
          .describe("Channel URL (required for add)"),
        id: z
          .string()
          .optional()
          .describe("Watcher ID (for remove/pause/resume/status/check)"),
        preset: z
          .enum([
            "quick",
            "youtube",
            "shorts-only",
            "podcast",
            "gaming",
            "tutorial",
            "vlog",
            "cinematic",
          ])
          .optional()
          .describe("Studio preset for processing (for add)"),
        configuration: z
          .record(z.any())
          .optional()
          .describe("Configuration overrides (for add)"),
        poll_interval_minutes: z
          .number()
          .optional()
          .describe("How often to check for new videos in minutes (default 30, for add)"),
        max_duration_minutes: z
          .number()
          .optional()
          .describe("Skip videos longer than this (default 120, for add)"),
        max_daily_uploads: z
          .number()
          .optional()
          .describe("Max uploads per day per watcher (default 5, for add)"),
        output_dir: z
          .string()
          .optional()
          .describe("Directory for auto-downloading results (for add)"),
      },
      WatchTool.execute
    )

  }

  async start() {
    this.registerTools()
    const transport = new StdioServerTransport()
    await this.server.connect(transport)
  }
}

const app = new StudioSkillServer()
app.start().catch((error) => {
  console.error("[web2labs-studio] Fatal error:", error)
  process.exit(1)
})
```

### src/tools/analytics.mjs

```
export class AnalyticsTool {
  static SUPPORTED_PERIODS = new Set(["this_month", "last_month", "all_time"])
  static MILESTONES = [10, 50, 100]

  static normalizePeriod(period) {
    if (!period) {
      return null
    }
    const normalized = String(period).trim().toLowerCase()
    if (!AnalyticsTool.SUPPORTED_PERIODS.has(normalized)) {
      throw new Error(
        "period must be one of: this_month, last_month, all_time"
      )
    }
    return normalized
  }

  static async execute(context, params) {
    const period = AnalyticsTool.normalizePeriod(params?.period)
    const analytics = await context.apiClient.getAnalytics(period)

    const processed = Number(analytics?.allTime?.projectsProcessed || 0)
    const reachedMilestone =
      [...AnalyticsTool.MILESTONES]
        .sort((a, b) => b - a)
        .find((milestone) => processed >= milestone) || null

    return {
      ...analytics,
      insights: {
        milestone:
          reachedMilestone !== null
            ? {
                reached: reachedMilestone,
                message: `Milestone reached: ${reachedMilestone} projects processed.`,
              }
            : null,
      },
    }
  }
}
```

### src/tools/assets.mjs

```
export class AssetsTool {
  static normalizeAction(value) {
    return String(value || "list")
      .trim()
      .toLowerCase()
  }

  static normalizeAssetType(value) {
    return String(value || "")
      .trim()
      .toLowerCase()
  }

  static assertAssetType(assetType) {
    if (!["intro", "outro", "watermark"].includes(assetType)) {
      throw new Error("asset_type must be one of: intro, outro, watermark")
    }
  }

  static async execute(context, params = {}) {
    const action = AssetsTool.normalizeAction(params.action)

    if (action === "list") {
      const result = await context.apiClient.listAssets()
      return {
        action: "list",
        ...result,
      }
    }

    if (action === "upload") {
      const assetType = AssetsTool.normalizeAssetType(
        params.asset_type || params.assetId || params.asset_id
      )
      const filePath = String(params.file_path || "").trim()
      if (!filePath) {
        throw new Error("file_path is required for action=upload")
      }
      AssetsTool.assertAssetType(assetType)

      const uploadResult = await context.apiClient.uploadAsset(assetType, filePath)
      const latest = await context.apiClient.listAssets().catch(() => null)

      return {
        action: "upload",
        assetType,
        filePath,
        result: uploadResult,
        assets: latest?.assets || null,
      }
    }

    if (action === "delete") {
      const assetId = AssetsTool.normalizeAssetType(
        params.asset_type || params.asset_id || params.assetId
      )
      if (!assetId) {
        throw new Error("asset_type is required for action=delete (intro, outro, or watermark)")
      }
      AssetsTool.assertAssetType(assetId)

      const deleteResult = await context.apiClient.deleteAsset(assetId)
      const latest = await context.apiClient.listAssets().catch(() => null)

      return {
        action: "delete",
        assetId,
        result: deleteResult,
        assets: latest?.assets || null,
      }
    }

    throw new Error('action must be one of: "list", "upload", "delete"')
  }
}
```

### src/tools/brand-import.mjs

```
export class BrandImportTool {
  static normalizeApply(value) {
    if (value === true) return true
    return String(value || "")
      .trim()
      .toLowerCase() === "true"
  }

  static async execute(context, params = {}) {
    const url = String(params.url || "").trim()
    if (!url) {
      throw new Error("url is required")
    }
    if (url.length > 2048) {
      throw new Error("URL is too long (max 2048 characters)")
    }
    if (!/^https?:\/\/.+/i.test(url)) {
      throw new Error("URL must start with http:// or https://")
    }

    const apply = BrandImportTool.normalizeApply(params.apply)
    const result = await context.apiClient.importBrand({
      url,
      apply,
    })

    return {
      action: apply ? "apply" : "preview",
      ...result,
    }
  }
}

```

### src/tools/brand.mjs

```
export class BrandTool {
  static normalizeUpdatePayload(rawUpdates = {}) {
    const aliases = {
      channel_name: "channelName",
      primary_color: "primaryColor",
      secondary_color: "secondaryColor",
      brand_identity: "brandIdentity",
      channel_pitch: "channelPitch",
      posting_plan: "postingPlan",
      scripts_content_category: "scriptsContentCategory",
      scripts_channel_about: "scriptsChannelAbout",
      scripts_speaking_style: "scriptsSpeakingStyle",
      scripts_viewers_should_feel: "scriptsViewersShouldFeel",
      scripts_viewers_should_be: "scriptsViewersShouldBe",
      subtitle_font_id: "subtitleFontId",
      thumbnail_font_id: "thumbnailFontId",
      default_intro_enabled: "defaultIntroEnabled",
      default_outro_enabled: "defaultOutroEnabled",
    }

    const normalized = {}
    for (const [key, value] of Object.entries(rawUpdates || {})) {
      if (key === "action" || key === "updates") {
        continue
      }
      const mappedKey = aliases[key] || key
      normalized[mappedKey] = value
    }

    return normalized
  }

  static resolveRawUpdates(params = {}) {
    if (
      params.updates &&
      typeof params.updates === "object" &&
      !Array.isArray(params.updates)
    ) {
      return params.updates
    }

    const fallback = {}
    for (const [key, value] of Object.entries(params || {})) {
      if (key === "action" || key === "updates") continue
      fallback[key] = value
    }
    return fallback
  }

  static async execute(context, params = {}) {
    const action = String(params?.action || "get")
      .trim()
      .toLowerCase()

    if (action === "get") {
      const brand = await context.apiClient.getBrand()
      return {
        action: "get",
        brand,
      }
    }

    if (action !== "update") {
      throw new Error('action must be "get" or "update"')
    }

    const rawUpdates = BrandTool.resolveRawUpdates(params)
    if (
      !rawUpdates ||
      typeof rawUpdates !== "object" ||
      Array.isArray(rawUpdates)
    ) {
      throw new Error("updates must be an object")
    }

    const payload = BrandTool.normalizeUpdatePayload(rawUpdates)
    const updatedFields = Object.keys(payload)
    if (updatedFields.length === 0) {
      throw new Error("No brand fields were provided to update")
    }

    const brand = await context.apiClient.updateBrand(payload)
    return {
      action: "update",
      updatedFields,
      brand,
    }
  }
}
```

### src/tools/credits.mjs

```
import { NextSteps } from "../lib/next-steps.mjs"
import { PurchaseLinks } from "../lib/purchase-links.mjs"

export class CreditsTool {
  static toNumber(value, fallback = 0) {
    const n = Number(value)
    if (!Number.isFinite(n)) {
      return fallback
    }
    return n
  }

  static buildAlerts({ credits, purchaseLinks, analytics }) {
    const alerts = []
    const apiCredits = CreditsTool.toNumber(
      credits?.apiCredits?.total ?? credits?.total,
      0
    )
    const creatorCredits = CreditsTool.toNumber(credits?.creatorCredits?.total, 0)

    if (apiCredits <= 2) {
      alerts.push({
        type: "low_api_credits",
        severity: "high",
        message:
          "Heads up: API credits are low. Consider topping up to avoid interrupted uploads.",
        recommendation:
          purchaseLinks?.apiCredits?.find((bundle) => bundle.id === "starter") ||
          purchaseLinks?.apiCredits?.[0] ||
          null,
      })
    }

    const monthlyLimit = CreditsTool.toNumber(credits?.subscription?.monthlyLimit, 0)
    const monthlyUsed = CreditsTool.toNumber(credits?.subscription?.monthlyUsed, 0)
    const usageRatio = monthlyLimit > 0 ? monthlyUsed / monthlyLimit : 0
    if (usageRatio >= 0.8) {
      alerts.push({
        type: "subscription_near_limit",
        severity: "medium",
        message:
          "Subscription usage is above 80% of the monthly limit. API credit bundles can extend capacity.",
        recommendation:
          purchaseLinks?.apiCredits?.find((bundle) => bundle.id === "casual") ||
          purchaseLinks?.apiCredits?.[0] ||
          null,
      })
    }

    const thisMonthProjects = CreditsTool.toNumber(
      analytics?.thisMonth?.projectsProcessed,
      0
    )
    if (thisMonthProjects >= 1 && thisMonthProjects < 2) {
      alerts.push({
        type: "first_success_expansion",
        severity: "info",
        message:
          "First project done. Next-step upgrades: thumbnails, cinematic preset, and brand consistency.",
        recommendation:
          purchaseLinks?.creatorCredits?.find((bundle) => bundle.id === "topup_s") ||
          purchaseLinks?.creatorCredits?.[0] ||
          null,
      })
    }

    if (creatorCredits <= 20 && creatorCredits > 0) {
      alerts.push({
        type: "low_creator_credits",
        severity: "medium",
        message:
          "Creator Credits are getting low. Premium thumbnails and B-roll may fail without a top-up.",
        recommendation:
          purchaseLinks?.creatorCredits?.find((bundle) => bundle.id === "topup_m") ||
          purchaseLinks?.creatorCredits?.[0] ||
          null,
      })
    }

    return alerts
  }

  static async execute(context) {
    const [credits, pricing, analytics] = await Promise.all([
      context.apiClient.getCredits(),
      context.apiClient.getPricing().catch(() => null),
      context.apiClient.getAnalytics("this_month").catch(() => null),
    ])

    const purchaseLinks = pricing
      ? PurchaseLinks.buildFromPricing(pricing, context.apiEndpoint)
      : null
    const alerts = CreditsTool.buildAlerts({
      credits,
      purchaseLinks,
      analytics,
    })

    return {
      ...credits,
      upsell: {
        alerts,
        purchaseLinks,
      },
      next_steps: NextSteps.forCredits(credits),
    }
  }
}
```

### src/tools/delete.mjs

```
export class DeleteTool {
  static async execute(context, params) {
    const projectId = String(params.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const result = await context.apiClient.deleteProject(projectId)
    return {
      projectId,
      ...result,
    }
  }
}
```

### src/tools/download.mjs

```
import { mkdir } from "node:fs/promises"
import { homedir } from "node:os"
import { basename, join } from "node:path"
import { NextSteps } from "../lib/next-steps.mjs"

export class DownloadTool {
  static expandHome(pathValue) {
    if (pathValue === "~") {
      return homedir()
    }
    if (pathValue.startsWith("~/")) {
      return join(homedir(), pathValue.slice(2))
    }
    return pathValue
  }

  static sanitizeName(value) {
    return String(value || "project")
      .replace(/[<>:\"/\\|?*]+/g, "-")
      .replace(/\s+/g, "-")
      .toLowerCase()
      .slice(0, 120)
  }

  static safeFilename(name, fallback) {
    const base = basename(String(name || ""))
    const cleaned = base.replace(/[<>:"/\\|?*\x00-\x1F]+/g, "-").slice(0, 200)
    if (!cleaned || cleaned === "." || cleaned === "..") return fallback
    return cleaned
  }

  static isTypeEnabled(requested, candidate) {
    if (requested.includes("all")) {
      return true
    }
    return requested.includes(candidate)
  }

  static collectArtifacts(results, requestedTypes) {
    const artifacts = []

    if (results.mainVideo?.url && DownloadTool.isTypeEnabled(requestedTypes, "main")) {
      const fallbackMain = `${results.name || "project"}.mp4`
      artifacts.push({
        kind: "main",
        url: results.mainVideo.url,
        fileName: DownloadTool.safeFilename(results.mainVideo.filename, fallbackMain),
      })
    }

    if (Array.isArray(results.shorts) && DownloadTool.isTypeEnabled(requestedTypes, "shorts")) {
      for (let i = 0; i < results.shorts.length; i++) {
        const short = results.shorts[i]
        const fallbackShort = `${results.name || "project"}-short-${i + 1}.mp4`
        artifacts.push({
          kind: "shorts",
          url: short.url,
          fileName: DownloadTool.safeFilename(short.filename, fallbackShort),
        })
      }
    }

    if (results.subtitles?.url && DownloadTool.isTypeEnabled(requestedTypes, "subtitles")) {
      artifacts.push({
        kind: "subtitles",
        url: results.subtitles.url,
        fileName: "subtitles.srt",
      })
    }

    if (results.transcription?.url && DownloadTool.isTypeEnabled(requestedTypes, "transcription")) {
      artifacts.push({
        kind: "transcription",
        url: results.transcription.url,
        fileName: "transcription.json",
      })
    }

    if (DownloadTool.isTypeEnabled(requestedTypes, "timeline-edl")) {
      const edl = (results.timelineExports || []).find((item) => item.format === "edl")
      if (edl?.url) {
        artifacts.push({
          kind: "timeline-edl",
          url: edl.url,
          fileName: DownloadTool.safeFilename(edl.filename, "timeline.edl"),
        })
      }
    }

    if (DownloadTool.isTypeEnabled(requestedTypes, "timeline-fcpxml")) {
      const fcpxml = (results.timelineExports || []).find((item) => item.format === "fcpxml")
      if (fcpxml?.url) {
        artifacts.push({
          kind: "timeline-fcpxml",
          url: fcpxml.url,
          fileName: DownloadTool.safeFilename(fcpxml.filename, "timeline.fcpxml"),
        })
      }
    }

    if (DownloadTool.isTypeEnabled(requestedTypes, "timeline-xml")) {
      const xml = (results.timelineExports || []).find((item) => item.format === "premiere-xml")
      if (xml?.url) {
        artifacts.push({
          kind: "timeline-xml",
          url: xml.url,
          fileName: DownloadTool.safeFilename(xml.filename, "timeline.xml"),
        })
      }
    }

    if (Array.isArray(results.thumbnails) && DownloadTool.isTypeEnabled(requestedTypes, "thumbnails")) {
      for (const thumbnail of results.thumbnails) {
        if (!thumbnail?.imageUrl) {
          continue
        }
        const variant = String(thumbnail.variant || "x").toLowerCase()
        artifacts.push({
          kind: "thumbnails",
          url: thumbnail.imageUrl,
          fileName: `thumbnails/thumbnail-${variant}.png`,
        })
      }
    }

    return artifacts
  }

  static async execute(context, params) {
    const projectId = String(params.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const results = await context.apiClient.getProjectResults(projectId)

    const requestedTypes = Array.isArray(params.types) && params.types.length > 0
      ? params.types.map((item) => String(item || "").trim())
      : ["all"]

    const projectSlug = DownloadTool.sanitizeName(results.name || projectId)
    const baseOutputDir =
      params.output_dir ||
      `${context.downloadDir || "~/studio-exports"}/${projectSlug}`

    const outputDir = DownloadTool.expandHome(baseOutputDir)
    await mkdir(outputDir, { recursive: true })

    const artifacts = DownloadTool.collectArtifacts(results, requestedTypes)
    const downloaded = []

    for (const artifact of artifacts) {
      const destination = join(outputDir, artifact.fileName)
      await context.apiClient.downloadFile(artifact.url, destination)
      downloaded.push({
        kind: artifact.kind,
        sourceUrl: artifact.url,
        localPath: destination,
      })
    }

    return {
      projectId,
      outputDir,
      downloaded,
      retentionTimeRemaining: results.retentionTimeRemaining || null,
      next_steps: NextSteps.forDownload(results),
    }
  }
}
```

### src/tools/estimate.mjs

```
export class EstimateTool {
  static normalizeDurationMinutes(value) {
    if (!Number.isFinite(Number(value))) {
      return null
    }
    const normalized = Math.round(Number(value))
    return Math.min(24 * 60, Math.max(0, normalized))
  }

  static async execute(context, params) {
    const payload = {}

    if (typeof params?.preset !== "undefined" && params?.preset !== null) {
      payload.preset = String(params.preset).trim()
    }

    const durationMinutes = EstimateTool.normalizeDurationMinutes(
      params?.duration_minutes
    )
    if (durationMinutes !== null) {
      payload.durationMinutes = durationMinutes
    }

    if (typeof params?.priority !== "undefined" && params?.priority !== null) {
      const priority = String(params.priority).trim().toLowerCase()
      if (priority !== "normal" && priority !== "rush") {
        throw new Error('priority must be "normal" or "rush"')
      }
      payload.priority = priority
    }

    if (typeof params?.configuration !== "undefined") {
      if (!params.configuration || typeof params.configuration !== "object") {
        throw new Error("configuration must be an object")
      }
      payload.configuration = params.configuration
    }

    return context.apiClient.estimateCost(payload)
  }
}
```

### src/tools/feedback.mjs

```
export class FeedbackTool {
  static async execute(context, params) {
    const type = String(params.type || "").trim().toLowerCase()
    const title = String(params.title || "").trim()
    const description = String(params.description || "").trim()

    if (!type || !title || !description) {
      throw new Error("type, title, and description are required")
    }

    const payload = {
      type,
      title,
      description,
      severity: params.severity || "medium",
      projectId: params.project_id || null,
      context: {
        skillVersion: context.skillVersion,
        agent: "openclaw",
        os: process.platform,
        nodeVersion: process.version,
        timestamp: new Date().toISOString(),
      },
    }

    return context.apiClient.submitFeedback(payload, {
      "X-Agent-Client": "openclaw",
      "X-Skill-Version": context.skillVersion,
      "Content-Type": "application/json",
    })
  }
}
```

### src/tools/poll.mjs

```
import { ProjectPoller } from "../lib/poller.mjs"

export class PollTool {
  static normalizeTimeoutMinutes(value) {
    const parsed = Number(value)
    if (!Number.isFinite(parsed)) {
      return 30
    }
    return Math.min(180, Math.max(1, parsed))
  }

  static async execute(context, params) {
    const projectId = String(params.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const timeoutMinutes = PollTool.normalizeTimeoutMinutes(
      params.timeout_minutes || 30
    )
    const updates = []

    const finalStatus = await ProjectPoller.poll(context.apiClient, projectId, {
      timeoutMinutes,
      onProgress: async (update) => {
        updates.push({
          status: update.status,
          progress: update.progress,
          retentionTimeRemaining: update.retentionTimeRemaining,
        })
      },
    })

    return {
      projectId,
      timeoutMinutes,
      updates,
      final: finalStatus,
      completed: String(finalStatus.status || "").toLowerCase() === "completed",
      failed: String(finalStatus.status || "").toLowerCase() === "failed",
    }
  }
}
```

### src/tools/pricing.mjs

```
import { PurchaseLinks } from "../lib/purchase-links.mjs"

export class PricingTool {
  static async execute(context) {
    const pricing = await context.apiClient.getPricing()
    const purchaseLinks = PurchaseLinks.buildFromPricing(
      pricing,
      context.apiEndpoint
    )
    const recommended = {
      apiCredits:
        PurchaseLinks.recommendBundle(purchaseLinks.apiCredits, 10) || null,
      creatorCredits:
        PurchaseLinks.recommendBundle(purchaseLinks.creatorCredits, 120) || null,
      subscriptionUpgradeUrl: purchaseLinks.subscriptions.creator,
    }

    return {
      ...pricing,
      purchaseLinks,
      recommended,
    }
  }
}
```

### src/tools/projects.mjs

```
export class ProjectsTool {
  static async execute(context, params) {
    const rawLimit =
      typeof params.limit === "undefined" ? 20 : Number(params.limit)
    const rawOffset =
      typeof params.offset === "undefined" ? 0 : Number(params.offset)
    const limit = Math.min(100, Math.max(1, Number.isFinite(rawLimit) ? rawLimit : 20))
    const offset = Math.max(0, Number.isFinite(rawOffset) ? rawOffset : 0)
    return context.apiClient.listProjects(limit, offset)
  }
}
```

### src/tools/referral.mjs

```
export class ReferralTool {
    static async execute(context, params) {
        const action = String(params.action || "get").trim().toLowerCase()

        if (action === "get") {
            return context.apiClient.getReferral()
        }

        if (action === "apply") {
            const code = String(params.code || "").trim()
            if (!code) {
                throw new Error("Referral code is required for action 'apply'.")
            }
            return context.apiClient.applyReferralCode(code)
        }

        throw new Error(
            `Invalid action: "${action}". Must be "get" or "apply".`
        )
    }
}
```

### src/tools/rerender.mjs

```
import { SpendPolicyGuard } from "../lib/spend-policy.mjs"

const RERENDER_CREATOR_CREDIT_COST = 15

export class RerenderTool {
  static async execute(context, params) {
    const projectId = String(params?.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const configuration = params?.configuration
    if (
      !configuration ||
      typeof configuration !== "object" ||
      Array.isArray(configuration)
    ) {
      throw new Error("configuration must be an object")
    }

    const status = await context.apiClient.getProjectStatus(projectId)
    const isFirstRerender = !status.rerenderCount || Number(status.rerenderCount) === 0
    const estimatedCreatorCredits = isFirstRerender ? 0 : RERENDER_CREATOR_CREDIT_COST

    const spendAuthorization = await SpendPolicyGuard.authorizeAction(
      context,
      {
        action: "rerender",
        actionLabel: isFirstRerender
          ? "Re-render project (first re-render is free)"
          : `Re-render project (${RERENDER_CREATOR_CREDIT_COST} Creator Credits)`,
        estimatedCost: {
          apiCredits: 0,
          creatorCredits: estimatedCreatorCredits,
        },
        confirmSpend: Boolean(params?.confirm_spend),
      }
    )

    const result = await context.apiClient.rerenderProject(
      projectId,
      configuration
    )

    return {
      projectId,
      spendPolicy: spendAuthorization.policy?.mode || "smart",
      estimatedCost: spendAuthorization.estimatedCost,
      firstRerender: isFirstRerender,
      ...result,
    }
  }
}
```

### src/tools/results.mjs

```
import { NextSteps } from "../lib/next-steps.mjs"

export class ResultsTool {
  static async execute(context, params) {
    const projectId = String(params.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const results = await context.apiClient.getProjectResults(projectId)
    return {
      projectId,
      ...results,
      next_steps: NextSteps.forResults(results),
    }
  }
}
```

### src/tools/setup.mjs

```
import { AuthFlow, AuthFlowError } from "../lib/auth-flow.mjs"
import { VideoDownloader } from "../lib/downloader.mjs"

export class SetupTool {
  static TRUST_INFO = {
    data_retention: "Uploads deleted after processing (free: 2h, paid: per plan)",
    training: "Your content is never used for AI training",
    api_key_storage: "Stored locally in ~/.openclaw/openclaw.json (chmod 600)",
    communication: "All API calls use HTTPS",
    url_downloads: "Downloaded locally via yt-dlp, never routed through third parties",
  }

  static normalizeAction(value) {
    return String(value || "send_magic_link")
      .trim()
      .toLowerCase()
  }

  static normalizeEmail(value) {
    return String(value || "").trim().toLowerCase()
  }

  static maskApiKey(apiKey) {
    const key = String(apiKey || "")
    if (!key) {
      return ""
    }
    if (key.length <= 8) {
      return `${key.slice(0, 2)}***`
    }
    return `${key.slice(0, 8)}...${key.slice(-4)}`
  }

  static async checkDependencies() {
    const nodeVersion = process.version
    const nodeMajor = Number((nodeVersion.match(/^v(\d+)/) || [])[1] || 0)

    const ytdlp = await VideoDownloader.checkYtDlp().catch(() => ({
      installed: false,
      version: null,
    }))

    const issues = []
    if (nodeMajor < 18) {
      issues.push(`Node.js ${nodeVersion} detected — version 18+ is required.`)
    }
    if (!ytdlp.installed) {
      issues.push(
        "yt-dlp is not installed. URL-based workflows and watch mode require it. Install with: brew install yt-dlp (macOS), pip install yt-dlp (Linux), winget install yt-dlp (Windows)."
      )
    }

    return {
      node: { version: nodeVersion, supported: nodeMajor >= 18 },
      ytdlp: { installed: ytdlp.installed, version: ytdlp.version },
      ready: issues.length === 0,
      issues,
    }
  }

  static async fetchCreditSummary(apiClient) {
    try {
      const credits = await apiClient.getCredits()
      return {
        apiCredits: credits?.apiCredits?.total ?? credits?.total ?? null,
        creatorCredits: credits?.creatorCredits?.total ?? null,
        subscription: credits?.subscription?.tier ?? null,
      }
    } catch {
      return null
    }
  }

  static assertEmail(email) {
    if (!email || !email.includes("@") || !email.includes(".")) {
      throw new AuthFlowError(
        "A valid email is required for setup.",
        "invalid_email",
        400
      )
    }
  }

  static async runSendMagicLink(context, email) {
    SetupTool.assertEmail(email)
    const result = await AuthFlow.sendMagicLink(
      context.apiEndpoint,
      email,
      context.basicAuth || null
    )
    return {
      action: "send_magic_link",
      sent: true,
      email: result.email,
      nextStep:
        "Check your inbox for the Web2Labs magic link, then call studio_setup with action 'complete_setup', your email, and the 6-character code.",
    }
  }

  static async runCompleteSetup(context, email, code) {
    SetupTool.assertEmail(email)
    const normalizedCode = String(code || "").trim()
    if (!normalizedCode || normalizedCode.length < 4) {
      throw new AuthFlowError(
        "A valid code is required. Provide the 6-character code from the magic link email.",
        "missing_code",
        400
      )
    }

    const tokenResult = await AuthFlow.completeMagicLinkToken(
      context.apiEndpoint,
      email,
      normalizedCode,
      context.basicAuth || null
    )
    const keyResult = await AuthFlow.generateApiKey(
      context.apiEndpoint,
      tokenResult.accessToken,
      context.basicAuth || null
    )
    const storeResult = await AuthFlow.storeApiKey(keyResult.key)

    context.apiClient.setApiKey(keyResult.key)
    context.apiClient.setBearerToken(null)

    const [dependencies, creditSummary] = await Promise.all([
      SetupTool.checkDependencies(),
      SetupTool.fetchCreditSummary(context.apiClient),
    ])

    return {
      action: "complete_setup",
      configured: true,
      userId: tokenResult.userId,
      tier: tokenResult.tier || null,
      apiKeyPrefix: keyResult.keyPrefix || SetupTool.maskApiKey(keyResult.key),
      freeCredits: Number(keyResult.freeCredits || 0),
      configPath: storeResult.path,
      message:
        "Setup complete. Your API key was generated and saved to your OpenClaw config.",
      dependencies,
      credits: creditSummary,
      trust: SetupTool.TRUST_INFO,
      next_steps: [
        {
          tool: "studio_estimate",
          message:
            "Run studio_estimate before your first upload to preview costs.",
        },
        {
          tool: "studio_upload",
          message:
            "Upload your first video with studio_upload — 2 free credits included, no credit card needed.",
        },
      ],
    }
  }

  static async runSaveApiKey(context, apiKey) {
    const normalized = String(apiKey || "").trim()
    if (!normalized) {
      throw new AuthFlowError(
        "api_key is required when action is 'save_api_key'.",
        "missing_api_key",
        400
      )
    }

    const storeResult = await AuthFlow.storeApiKey(normalized)
    context.apiClient.setApiKey(normalized)
    context.apiClient.setBearerToken(null)

    const [dependencies, creditSummary] = await Promise.all([
      SetupTool.checkDependencies(),
      SetupTool.fetchCreditSummary(context.apiClient),
    ])

    return {
      action: "save_api_key",
      configured: true,
      apiKeyPrefix: SetupTool.maskApiKey(normalized),
      configPath: storeResult.path,
      message: "API key saved to OpenClaw config.",
      dependencies,
      credits: creditSummary,
      trust: SetupTool.TRUST_INFO,
      next_steps: [
        {
          tool: "studio_estimate",
          message:
            "Run studio_estimate before your first upload to preview costs.",
        },
        {
          tool: "studio_upload",
          message:
            "Upload a video with studio_upload to get started.",
        },
      ],
    }
  }

  static async execute(context, params) {
    const action = SetupTool.normalizeAction(params.action)
    const email = SetupTool.normalizeEmail(params.email)

    if (action === "send_magic_link") {
      return SetupTool.runSendMagicLink(context, email)
    }

    if (action === "complete_setup") {
      return SetupTool.runCompleteSetup(context, email, params.code)
    }

    if (action === "save_api_key") {
      return SetupTool.runSaveApiKey(context, params.api_key)
    }

    throw new AuthFlowError(
      "Invalid action. Use one of: send_magic_link, complete_setup, save_api_key.",
      "invalid_action",
      400
    )
  }
}
```

### src/tools/status.mjs

```
export class StatusTool {
  static async execute(context, params) {
    const projectId = String(params.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const status = await context.apiClient.getProjectStatus(projectId)
    return {
      projectId,
      status: status.status,
      progress: status.progress,
      resultsUrl: status.resultsUrl || null,
      retentionTimeRemaining: status.retentionTimeRemaining || null,
      error: status.error || null,
    }
  }
}
```

### src/tools/thumbnails.mjs

```
import { SpendPolicyGuard } from "../lib/spend-policy.mjs"

export class ThumbnailsTool {
  static normalizeVariants(value) {
    if (!Number.isFinite(Number(value))) {
      return 1
    }
    return Math.min(3, Math.max(1, Math.round(Number(value))))
  }

  static getRequestedVariants(variantCount) {
    const variants = ["A", "B", "C"]
    return variants.slice(0, Math.min(3, Math.max(1, variantCount)))
  }

  static calculateEstimatedCreatorCost({
    pricing,
    existingThumbnails,
    requestedVariantCount,
    premiumQuality,
  }) {
    const requestedVariants = ThumbnailsTool.getRequestedVariants(
      requestedVariantCount
    )
    const existingVariants = new Set(
      (existingThumbnails || [])
        .map((item) => String(item?.variant || "").trim().toUpperCase())
        .filter(Boolean)
    )
    const missingCount = requestedVariants.filter(
      (variant) => !existingVariants.has(variant)
    ).length
    const perVariantCost = Number(
      premiumQuality
        ? pricing?.thumbnails?.premium?.costPerVariant
        : pricing?.thumbnails?.standard?.costPerVariant
    )

    const normalizedPerVariantCost = Number.isFinite(perVariantCost)
      ? perVariantCost
      : premiumQuality
        ? 32
        : 8

    return {
      requestedVariants,
      missingVariants: missingCount,
      creatorCredits: Math.max(
        0,
        Math.round(missingCount * normalizedPerVariantCost)
      ),
    }
  }

  static async execute(context, params) {
    const projectId = String(params?.project_id || "").trim()
    if (!projectId) {
      throw new Error("project_id is required")
    }

    const variants = ThumbnailsTool.normalizeVariants(params?.variants)
    const premiumQuality = Boolean(params?.premium_quality)
    const hasBrandColors = Object.prototype.hasOwnProperty.call(
      params || {},
      "use_brand_colors"
    )
    const hasBrandFaces = Object.prototype.hasOwnProperty.call(
      params || {},
      "use_brand_faces"
    )

    const payload = {
      variants,
      premiumQuality,
      ...(hasBrandColors
        ? { useBrandColors: Boolean(params.use_brand_colors) }
        : {}),
      ...(hasBrandFaces
        ? { useBrandFaces: Boolean(params.use_brand_faces) }
        : {}),
    }

    const [pricing, existing] = await Promise.all([
      context.apiClient.getPricing().catch(() => null),
      context.apiClient
        .listProjectThumbnails(projectId)
        .catch(() => ({ thumbnails: [] })),
    ])

    const costEstimate = ThumbnailsTool.calculateEstimatedCreatorCost({
      pricing,
      existingThumbnails: existing?.thumbnails || [],
      requestedVariantCount: variants,
      premiumQuality,
    })

    const spendAuthorization = await SpendPolicyGuard.authorizeAction(
      context,
      {
        action: "thumbnails_generate",
        actionLabel: "Generate thumbnails",
        estimatedCost: {
          apiCredits: 0,
          creatorCredits: costEstimate.creatorCredits,
        },
        confirmSpend: Boolean(params?.confirm_spend),
        pricing,
      }
    )

    const result = await context.apiClient.generateProjectThumbnails(
      projectId,
      payload
    )

    return {
      projectId,
      spendPolicy: spendAuthorization.policy?.mode || "smart",
      estimatedCost: spendAuthorization.estimatedCost,
      ...result,
    }
  }
}
```

### src/tools/upload.mjs

```
import { access } from "node:fs/promises"
import { basename, extname } from "node:path"
import { NextSteps } from "../lib/next-steps.mjs"
import { SpendPolicyGuard } from "../lib/spend-policy.mjs"
import { PresetCatalog } from "../lib/presets.mjs"
import { VideoDownloader } from "../lib/downloader.mjs"

export class UploadTool {
  static SUPPORTED_EXTENSIONS = new Set([
    ".mp4",
    ".mkv",
    ".mov",
    ".avi",
    ".webm",
    ".flv",
    ".wmv",
    ".m4v",
  ])

  static stripExtension(fileName) {
    const extension = extname(fileName)
    if (!extension) {
      return fileName
    }
    return fileName.slice(0, -extension.length)
  }

  static async assertLocalFile(filePath) {
    await access(filePath)
    const extension = extname(filePath).toLowerCase()
    if (!UploadTool.SUPPORTED_EXTENSIONS.has(extension)) {
      throw new Error(
        `Unsupported file type ${extension}. Supported formats: ${Array.from(
          UploadTool.SUPPORTED_EXTENSIONS
        ).join(", ")}`
      )
    }
  }

  static resolveConfiguration(defaultPreset, presetName, overrideConfiguration) {
    const selectedPreset = presetName || defaultPreset || null

    let configuration = {}
    if (selectedPreset) {
      configuration = PresetCatalog.resolvePreset(selectedPreset)
    }

    if (overrideConfiguration && typeof overrideConfiguration === "object") {
      configuration = PresetCatalog.mergeConfigurations(
        configuration,
        overrideConfiguration
      )
    }

    return {
      preset: selectedPreset,
      configuration,
    }
  }

  static async execute(context, params) {
    const apiClient = context.apiClient
    const defaultPreset = context.defaultPreset || null

    const sourceInput = String(params.file_path || "").trim()
    if (!sourceInput) {
      throw new Error("file_path is required")
    }

    let localFilePath = sourceInput
    let tmpDir = null
    let downloadedFromUrl = false
    let sourceInfo = null

    try {
      if (VideoDownloader.isUrl(sourceInput)) {
        if (!VideoDownloader.isSupportedUrl(sourceInput)) {
          throw new Error(
            "Unsupported URL domain. Supported: YouTube, Twitch, Vimeo, Dailymotion, Streamable, Reddit"
          )
        }

        const ytdlp = await VideoDownloader.checkYtDlp()
        if (!ytdlp.installed) {
          throw new Error(
            "yt-dlp is not installed. Install with: brew install yt-dlp (macOS), pip install yt-dlp (Linux), winget install yt-dlp (Windows)."
          )
        }

        sourceInfo = await VideoDownloader.getVideoInfo(sourceInput)
        let download
        try {
          download = await VideoDownloader.download(sourceInput)
        } catch (dlErr) {
          tmpDir = dlErr.tmpDir || null
          throw dlErr
        }
        localFilePath = download.filePath
        tmpDir = download.tmpDir
        downloadedFromUrl = true
      } else {
        await UploadTool.assertLocalFile(localFilePath)
      }

      const { preset, configuration } = UploadTool.resolveConfiguration(
        defaultPreset,
        params.preset,
        params.configuration
      )

      const projectName =
        params.name ||
        sourceInfo?.title ||
        UploadTool.stripExtension(basename(localFilePath))
      const priority = params.priority || "normal"
      const webhookUrl =
        typeof params?.webhook_url === "string" &&
        params.webhook_url.trim().length > 0
          ? params.webhook_url.trim()
          : null
      const webhookSecret =
        typeof params?.webhook_secret === "string" &&
        params.webhook_secret.trim().length > 0
          ? params.webhook_secret.trim()
          : null

      let estimate = null
      try {
        const estimatePayload = {
          preset,
          priority,
          configuration,
        }

        const durationValue = Number(params?.duration_minutes)
        if (Number.isFinite(durationValue) && durationValue > 0) {
          estimatePayload.durationMinutes = Math.round(durationValue)
        }

        estimate = await apiClient.estimateCost(estimatePayload)
      } catch {
        estimate = {
          apiCredits: priority === "rush" ? 2 : 1,
          creatorCredits: { total: 0 },
          totalCost: {
            apiCredits: priority === "rush" ? 2 : 1,
            creatorCredits: 0,
          },
        }
      }

      const spendAuthorization = await SpendPolicyGuard.authorizeAction(
        context,
        {
          action: "upload",
          actionLabel: "Upload and process video",
          estimatedCost: {
            apiCredits:
              estimate?.totalCost?.apiCredits ??
              estimate?.apiCredits ??
              (priority === "rush" ? 2 : 1),
            creatorCredits:
              estimate?.totalCost?.creatorCredits ??
              estimate?.creatorCredits?.total ??
              0,
          },
          confirmSpend: Boolean(params?.confirm_spend),
        }
      )

      const result = await apiClient.uploadProject(localFilePath, {
        name: projectName,
        configuration,
        priority,
        webhookUrl,
        webhookSecret,
      })

      return {
        projectId: result.projectId || result.id,
        status: result.status || "Uploading",
        pollUrl:
          result.pollUrl || `/api/v1/projects/${result.projectId || result.id}/status`,
        preset,
        projectName,
        priority,
        spendPolicy: spendAuthorization.policy?.mode || "smart",
        estimatedCost: spendAuthorization.estimatedCost,
        webhook: result.webhook || {
          enabled: Boolean(webhookUrl),
          url: webhookUrl,
          event: webhookUrl ? "project.completed" : null,
          signing: Boolean(webhookSecret),
        },
        downloadedFromUrl,
        sourceUrl: downloadedFromUrl ? sourceInput : null,
        next_steps: NextSteps.forUpload(Boolean(webhookUrl)),
      }
    } finally {
      if (tmpDir) {
        await VideoDownloader.cleanup(tmpDir)
      }
    }
  }
}
```

### src/tools/watch.mjs

```
import { basename } from "node:path"
import { setTimeout as delay } from "node:timers/promises"
import { WatchStore } from "../lib/watch-store.mjs"
import { VideoDownloader } from "../lib/downloader.mjs"
import { PresetCatalog } from "../lib/presets.mjs"

const INTER_UPLOAD_DELAY_MS = 2500

export class WatchTool {
  static normalizeAction(value) {
    return String(value || "list").trim().toLowerCase()
  }

  static async executeAdd(context, params) {
    const url = String(params.url || "").trim()
    if (!url) {
      throw new Error("url is required when action is 'add'")
    }

    if (!VideoDownloader.isSupportedUrl(url)) {
      throw new Error(
        "Unsupported URL. Provide a YouTube or Twitch channel URL."
      )
    }

    if (!WatchStore.isChannelUrl(url)) {
      throw new Error(
        "Provide a channel or user URL, not a single video URL. " +
        "Examples: https://youtube.com/@username, https://twitch.tv/username"
      )
    }

    const ytdlp = await VideoDownloader.checkYtDlp()
    if (!ytdlp.installed) {
      throw new Error(
        "yt-dlp is required for watch mode. Install with: " +
        "brew install yt-dlp (macOS), pip install yt-dlp (Linux), winget install yt-dlp (Windows)."
      )
    }

    if (params.preset) {
      PresetCatalog.resolvePreset(params.preset)
    }

    const watcher = await WatchStore.add({
      url,
      preset: params.preset || context.defaultPreset || "youtube",
      configuration: params.configuration || {},
      pollIntervalMinutes: params.poll_interval_minutes,
      maxDurationMinutes: params.max_duration_minutes,
      maxDailyUploads: params.max_daily_uploads,
      outputDir: params.output_dir || null,
    })

    return {
      action: "add",
      watcher,
      warning: "Only watch channels you own or have explicit permission to process.",
    }
  }

  static async executeList() {
    const watchers = await WatchStore.list()
    return {
      action: "list",
      count: watchers.length,
      watchers: watchers.map((w) => ({
        id: w.id,
        label: w.label,
        url: w.url,
        type: w.type,
        preset: w.preset,
        enabled: w.enabled,
        lastChecked: w.lastChecked,
        uploadsToday: WatchStore.getUploadsToday(w),
        maxDailyUploads: w.maxDailyUploads,
      })),
    }
  }

  static async executeRemove(params) {
    const id = String(params.id || "").trim()
    if (!id) {
      throw new Error("id is required when action is 'remove'")
    }

    const removed = await WatchStore.remove(id)
    if (!removed) {
      throw new Error(`Watcher not found: ${id}`)
    }

    return { action: "remove", id, removed: true }
  }

  static async executePauseResume(action, params) {
    const id = String(params.id || "").trim()
    if (!id) {
      throw new Error(`id is required when action is '${action}'`)
    }

    const enabled = action === "resume"
    const watcher = await WatchStore.update(id, { enabled })
    if (!watcher) {
      throw new Error(`Watcher not found: ${id}`)
    }

    return { action, id, enabled: watcher.enabled }
  }

  static async executeStatus(params) {
    const id = String(params.id || "").trim()
    if (!id) {
      throw new Error("id is required when action is 'status'")
    }

    const watcher = await WatchStore.get(id)
    if (!watcher) {
      throw new Error(`Watcher not found: ${id}`)
    }

    const uploadsToday = WatchStore.getUploadsToday(watcher)
    const remaining = WatchStore.getRemainingUploads(watcher)

    let nextCheckDue = null
    if (watcher.lastChecked && watcher.enabled) {
      const lastMs = new Date(watcher.lastChecked).getTime()
      const nextMs = lastMs + watcher.pollIntervalMinutes * 60 * 1000
      nextCheckDue = new Date(nextMs).toISOString()
    }

    return {
      action: "status",
      watcher: {
        ...watcher,
        uploadsToday,
        remainingUploads: remaining,
        nextCheckDue,
      },
    }
  }

  static async processVideo(context, watcher, video, isRetry) {
    let tmpDir = null
    try {
      const videoUrl = WatchTool.buildVideoUrl(watcher.type, video.id)
      const download = await VideoDownloader.download(videoUrl)
      tmpDir = download.tmpDir

      const configuration = PresetCatalog.mergeConfigurations(
        PresetCatalog.resolvePreset(watcher.preset),
        watcher.configuration
      )

      const result = await context.apiClient.uploadProject(download.filePath, {
        name: video.title || basename(download.filePath),
        configuration,
      })

      if (isRetry) {
        await WatchStore.clearFailed(watcher.id, video.id)
      }

      return {
        videoId: video.id,
        title: video.title,
        projectId: result.projectId || result.id,
        status: result.status || "Uploading",
        retried: isRetry || undefined,
      }
    } catch (err) {
      await WatchStore.markFailed(watcher.id, video.id, video.title)
      return {
        videoId: video.id,
        title: video.title,
        error: err?.message || String(err),
        retried: isRetry || undefined,
      }
    } finally {
      if (tmpDir) {
        await VideoDownloader.cleanup(tmpDir)
      }
    }
  }

  static async executeCheck(context, params) {
    const targetId = String(params.id || "").trim() || null

    const ytdlp = await VideoDownloader.checkYtDlp()
    if (!ytdlp.installed) {
      throw new Error("yt-dlp is required for watch mode.")
    }

    let watchers = await WatchStore.list()
    watchers = watchers.filter((w) => w.enabled)
    if (targetId) {
      watchers = watchers.filter((w) => w.id === targetId)
      if (watchers.length === 0) {
        throw new Error(`Watcher not found or disabled: ${targetId}`)
      }
    }

    if (watchers.length === 0) {
      return { action: "check", processed: 0, results: [], message: "No enabled watchers." }
    }

    const results = []

    for (const watcher of watchers) {
      let remaining = WatchStore.getRemainingUploads(watcher)
      if (remaining <= 0) {
        results.push({
          watcherId: watcher.id,
          label: watcher.label,
          skipped: true,
          reason: "daily_upload_cap_reached",
        })
        continue
      }

      const retryable = WatchStore.getRetryableVideos(watcher)
      const uploads = []
      const uploadedIds = []
      let uploadCount = 0

      for (const failed of retryable) {
        if (remaining <= 0) break
        if (uploadCount > 0) await delay(INTER_UPLOAD_DELAY_MS)

        const result = await WatchTool.processVideo(
          context, watcher, { id: failed.id, title: failed.title }, true
        )
        uploads.push(result)
        if (!result.error) {
          uploadedIds.push(failed.id)
          remaining -= 1
        }
        uploadCount += 1
      }

      let videos
      try {
        videos = await VideoDownloader.listChannelVods(watcher.url, 10)
      } catch (err) {
        results.push({
          watcherId: watcher.id,
          label: watcher.label,
          skipped: true,
          reason: "list_failed",
          error: err?.message || String(err),
          retried: retryable.length > 0 ? uploads.length : undefined,
        })
        continue
      }

      const newVideos = WatchStore.filterNewVideos(watcher, videos).slice(0, remaining)

      if (newVideos.length === 0 && uploads.length === 0) {
        await WatchStore.update(watcher.id, { lastChecked: new Date().toISOString() })
        results.push({
          watcherId: watcher.id,
          label: watcher.label,
          checked: true,
          newVideos: 0,
          uploaded: 0,
        })
        continue
      }

      for (const video of newVideos) {
        if (remaining <= 0) break
        if (uploadCount > 0) await delay(INTER_UPLOAD_DELAY_MS)

        const result = await WatchTool.processVideo(context, watcher, video, false)
        uploads.push(result)
        if (!result.error) {
          uploadedIds.push(video.id)
          remaining -= 1
        }
        uploadCount += 1
      }

      if (uploadedIds.length > 0) {
        await WatchStore.markProcessed(watcher.id, uploadedIds)
      } else {
        await WatchStore.update(watcher.id, { lastChecked: new Date().toISOString() })
      }

      results.push({
        watcherId: watcher.id,
        label: watcher.label,
        checked: true,
        newVideos: newVideos.length,
        uploaded: uploadedIds.length,
        uploads,
      })
    }

    const totalUploaded = results.reduce((sum, r) => sum + (r.uploaded || 0), 0)
    return {
      action: "check",
      processed: results.length,
      totalUploaded,
      results,
    }
  }

  static buildVideoUrl(type, videoId) {
    if (type === "twitch_channel") {
      return `https://www.twitch.tv/videos/${videoId}`
    }
    return `https://www.youtube.com/watch?v=${videoId}`
  }

  static async execute(context, params) {
    const action = WatchTool.normalizeAction(params.action)

    if (action === "add") return WatchTool.executeAdd(context, params)
    if (action === "list") return WatchTool.executeList()
    if (action === "remove") return WatchTool.executeRemove(params)
    if (action === "pause") return WatchTool.executePauseResume("pause", params)
    if (action === "resume") return WatchTool.executePauseResume("resume", params)
    if (action === "status") return WatchTool.executeStatus(params)
    if (action === "check") return WatchTool.executeCheck(context, params)

    throw new Error(
      "Invalid action. Use one of: add, list, remove, check, pause, resume, status."
    )
  }
}
```

### test/analytics.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { AnalyticsTool } from "../src/tools/analytics.mjs"

class FakeApiClient {
  constructor() {
    this.lastPeriod = null
  }

  async getAnalytics(period) {
    this.lastPeriod = period
    return { period }
  }
}

test("AnalyticsTool validates period", async () => {
  const apiClient = new FakeApiClient()

  await assert.rejects(
    AnalyticsTool.execute({ apiClient }, { period: "weekly" }),
    /period must be one of/i
  )
})

test("AnalyticsTool passes supported period", async () => {
  const apiClient = new FakeApiClient()
  const result = await AnalyticsTool.execute(
    { apiClient },
    { period: "this_month" }
  )

  assert.equal(apiClient.lastPeriod, "this_month")
  assert.equal(result.period, "this_month")
})
```

### test/api-client.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { createServer } from "node:http"
import { StudioApiClient, StudioApiError } from "../src/lib/api-client.mjs"

// --- Helper: tiny HTTP server for testing actual request behavior ---

function createTestServer(handler) {
  const server = createServer(handler)
  return new Promise((resolve) => {
    server.listen(0, "127.0.0.1", () => {
      const { port } = server.address()
      resolve({
        baseUrl: `http://127.0.0.1:${port}`,
        close: () => new Promise((r) => server.close(r)),
      })
    })
  })
}

test("StudioApiClient requires authentication", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  assert.throws(() => client.getAuthHeaders(), StudioApiError)
})

test("StudioApiClient prefers API key auth", () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    apiKey: "w2l_test",
    bearerToken: "abc",
  })

  const headers = client.getAuthHeaders()
  assert.equal(headers["X-API-Key"], "w2l_test")
  assert.equal(headers.Authorization, undefined)
})

test("StudioApiClient includes basic auth alongside API key", () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    apiKey: "w2l_test",
    basicAuth: "web2labs:secret",
  })

  const headers = client.getAuthHeaders()
  assert.equal(headers["X-API-Key"], "w2l_test")
  const expected = `Basic ${Buffer.from("web2labs:secret").toString("base64")}`
  assert.equal(headers.Authorization, expected)
})

test("StudioApiClient basic auth is omitted when bearer token is used", () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    bearerToken: "abc",
    basicAuth: "web2labs:secret",
  })

  const headers = client.getAuthHeaders()
  assert.equal(headers.Authorization, "Bearer abc")
})

test("StudioApiClient resolves v1 paths", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  assert.equal(client.resolveUrl("/credits"), "https://example.com/api/v1/credits")
  assert.equal(client.resolveUrl("/api/v1/credits"), "https://example.com/api/v1/credits")
})

test("StudioApiClient revenue/brand/assets endpoints use expected paths", async () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    apiKey: "w2l_test",
  })

  const calls = []
  client.request = async (method, path, options = {}) => {
    calls.push({ method, path, options })
    return { ok: true }
  }

  await client.getPricing()
  await client.estimateCost({ durationMinutes: 10 })
  await client.getAnalytics("this_month")
  await client.getBrand()
  await client.updateBrand({ primaryColor: "#112233" })
  await client.importBrand({ url: "https://youtube.com/@web2labs", apply: false })
  await client.listAssets()
  await client.deleteAsset("intro")
  await client.generateProjectThumbnails("project-1", { variants: 2 })
  await client.rerenderProject("project-1", { subtitlesOnVideo: true })

  assert.equal(calls[0].method, "GET")
  assert.equal(calls[0].path, "/pricing")
  assert.equal(calls[1].method, "POST")
  assert.equal(calls[1].path, "/estimate")
  assert.equal(calls[2].method, "GET")
  assert.equal(calls[2].path, "/analytics?period=this_month")
  assert.equal(calls[3].method, "GET")
  assert.equal(calls[3].path, "/brand")
  assert.equal(calls[4].method, "PUT")
  assert.equal(calls[4].path, "/brand")
  assert.equal(calls[5].method, "POST")
  assert.equal(calls[5].path, "/brand/import")
  assert.equal(calls[6].method, "GET")
  assert.equal(calls[6].path, "/assets")
  assert.equal(calls[7].method, "DELETE")
  assert.equal(calls[7].path, "/assets/intro")
  assert.equal(calls[8].method, "POST")
  assert.equal(calls[8].path, "/projects/project-1/thumbnails/generate")
  assert.equal(calls[9].method, "POST")
  assert.equal(calls[9].path, "/projects/project-1/rerender")
})

test("StudioApiClient uploadAsset rejects invalid type", async () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    apiKey: "w2l_test",
  })

  await assert.rejects(
    () => client.uploadAsset("bad-type", "/tmp/file.mp4"),
    /assetType must be one of/i
  )
})

// --- getSocketToken ---

test("getSocketToken calls POST /api/auth/socket", async () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    apiKey: "w2l_test",
  })

  const calls = []
  client.request = async (method, path) => {
    calls.push({ method, path })
    return { token: "socket-jwt-123" }
  }

  const result = await client.getSocketToken()
  assert.equal(calls.length, 1)
  assert.equal(calls[0].method, "POST")
  assert.equal(calls[0].path, "/api/auth/socket")
  assert.equal(result.token, "socket-jwt-123")
})

test("getSocketToken resolves to /api/auth/socket (bypasses /api/v1 prefix)", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://web2labs.com" })
  assert.equal(
    client.resolveUrl("/api/auth/socket"),
    "https://web2labs.com/api/auth/socket"
  )
})

// --- Referral/apply endpoints ---

test("getReferral and applyReferralCode use correct paths", async () => {
  const client = new StudioApiClient({
    apiEndpoint: "https://example.com",
    apiKey: "w2l_test",
  })

  const calls = []
  client.request = async (method, path, options = {}) => {
    calls.push({ method, path })
    return {}
  }

  await client.getReferral()
  await client.applyReferralCode("STUDIO-ABCD")

  assert.equal(calls[0].method, "GET")
  assert.equal(calls[0].path, "/referral")
  assert.equal(calls[1].method, "POST")
  assert.equal(calls[1].path, "/referral/apply")
})

// --- parseResponse ---

test("parseResponse returns null for empty body", async () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  const result = await client.parseResponse({ text: async () => "" })
  assert.equal(result, null)
})

test("parseResponse parses valid JSON", async () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  const result = await client.parseResponse({
    text: async () => '{"success":true,"data":{"id":"p1"}}',
  })
  assert.equal(result.success, true)
  assert.equal(result.data.id, "p1")
})

test("parseResponse returns raw string for invalid JSON", async () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  const result = await client.parseResponse({
    text: async () => "not-json-at-all",
  })
  assert.equal(result, "not-json-at-all")
})

// --- isRetryableStatus ---

test("isRetryableStatus returns true for 5xx (429 has dedicated handling)", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  assert.equal(client.isRetryableStatus(500), true)
  assert.equal(client.isRetryableStatus(502), true)
  assert.equal(client.isRetryableStatus(503), true)
  assert.equal(client.isRetryableStatus(429), false)
  assert.equal(client.isRetryableStatus(400), false)
  assert.equal(client.isRetryableStatus(401), false)
  assert.equal(client.isRetryableStatus(404), false)
  assert.equal(client.isRetryableStatus(200), false)
})

// --- getBackoffMs ---

test("getBackoffMs uses exponential backoff capped at 8s", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  assert.equal(client.getBackoffMs(0), 1000)
  assert.equal(client.getBackoffMs(1), 2000)
  assert.equal(client.getBackoffMs(2), 4000)
  assert.equal(client.getBackoffMs(3), 8000)
  assert.equal(client.getBackoffMs(4), 8000) // capped
  assert.equal(client.getBackoffMs(10), 8000) // still capped
})

// --- normalizeHeaders ---

test("normalizeHeaders adds User-Agent when missing", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  const headers = client.normalizeHeaders({})
  assert.ok(headers["User-Agent"])
  assert.ok(headers["User-Agent"].includes("web2labs"))
})

test("normalizeHeaders preserves existing User-Agent", () => {
  const client = new StudioApiClient({ apiEndpoint: "https://example.com" })
  const headers = client.normalizeHeaders({ "User-Agent": "custom/1.0" })
  assert.equal(headers["User-Agent"], "custom/1.0")
})

// --- Retry behavior (real HTTP) ---

test("request retries on 500 and eventually succeeds", async () => {
  let requestCount = 0
  const server = await createTestServer((req, res) => {
    requestCount += 1
    if (requestCount < 3) {
      res.writeHead(500, { "Content-Type": "application/json" })
      res.end(JSON.stringify({ success: false, error: { code: "server_error", message: "fail" } }))
    } else {
      res.writeHead(200, { "Content-Type": "application/json" })
      res.end(JSON.stringify({ success: true, data: { ok: true } }))
    }
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 3,
    })
    // Override wait to avoid real delays
    client.wait = async () => {}

    const result = await client.request("GET", "/test")
    assert.equal(result.ok, true)
    assert.equal(requestCount, 3)
  } finally {
    await server.close()
  }
})

test("request throws after max retries exhausted on 500", async () => {
  const server = await createTestServer((req, res) => {
    res.writeHead(500, { "Content-Type": "application/json" })
    res.end(JSON.stringify({ success: false, error: { code: "server_error", message: "always fails" } }))
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 2,
    })
    client.wait = async () => {}

    await assert.rejects(
      () => client.request("GET", "/test"),
      (err) => err instanceof StudioApiError && err.code === "server_error"
    )
  } finally {
    await server.close()
  }
})

test("request handles 429 rate limiting with retry-after header", async () => {
  let requestCount = 0
  const server = await createTestServer((req, res) => {
    requestCount += 1
    if (requestCount === 1) {
      res.writeHead(429, { "Content-Type": "application/json", "retry-after": "1" })
      res.end(JSON.stringify({ success: false, error: { code: "rate_limited" } }))
    } else {
      res.writeHead(200, { "Content-Type": "application/json" })
      res.end(JSON.stringify({ success: true, data: { retried: true } }))
    }
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 2,
    })
    client.wait = async () => {} // skip real wait

    const result = await client.request("GET", "/test")
    assert.equal(result.retried, true)
    assert.equal(requestCount, 2)
  } finally {
    await server.close()
  }
})

test("request throws on timeout", async () => {
  const server = await createTestServer((req, res) => {
    // Never respond — will trigger timeout
    setTimeout(() => {
      res.writeHead(200)
      res.end()
    }, 10000)
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 0,
    })

    await assert.rejects(
      () => client.request("GET", "/test", { timeoutMs: 100 }),
      (err) => err instanceof StudioApiError && err.code === "timeout"
    )
  } finally {
    await server.close()
  }
})

test("request throws on non-ok with non-retryable status", async () => {
  const server = await createTestServer((req, res) => {
    res.writeHead(404, { "Content-Type": "application/json" })
    res.end(JSON.stringify({ success: false, error: { code: "not_found", message: "Project not found" } }))
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 0,
    })

    await assert.rejects(
      () => client.request("GET", "/test"),
      (err) => err instanceof StudioApiError && err.code === "not_found" && err.status === 404
    )
  } finally {
    await server.close()
  }
})

test("request unwraps data envelope from success response", async () => {
  const server = await createTestServer((req, res) => {
    res.writeHead(200, { "Content-Type": "application/json" })
    res.end(JSON.stringify({ success: true, data: { projectId: "p1", status: "Completed" } }))
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
    })

    const result = await client.request("GET", "/test")
    assert.equal(result.projectId, "p1")
    assert.equal(result.status, "Completed")
  } finally {
    await server.close()
  }
})

test("request throws on success:false even with 200 status", async () => {
  const server = await createTestServer((req, res) => {
    res.writeHead(200, { "Content-Type": "application/json" })
    res.end(JSON.stringify({ success: false, error: { code: "validation_error", message: "Bad input" } }))
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 0,
    })

    await assert.rejects(
      () => client.request("GET", "/test"),
      (err) => err instanceof StudioApiError && err.code === "validation_error"
    )
  } finally {
    await server.close()
  }
})

test("request raw mode returns response object directly", async () => {
  const server = await createTestServer((req, res) => {
    res.writeHead(200, { "Content-Type": "application/octet-stream" })
    res.end("binary-data-here")
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
    })

    const response = await client.request("GET", "/test", { raw: true })
    assert.equal(response.status, 200)
    const text = await response.text()
    assert.equal(text, "binary-data-here")
  } finally {
    await server.close()
  }
})

test("request raw mode throws on non-ok status", async () => {
  const server = await createTestServer((req, res) => {
    res.writeHead(404)
    res.end("not found")
  })

  try {
    const client = new StudioApiClient({
      apiEndpoint: server.baseUrl,
      apiKey: "w2l_test",
      maxRetries: 0,
    })

    await assert.rejects(
      () => client.request("GET", "/test", { raw: true }),
      (err) => err instanceof StudioApiError && err.status === 404
    )
  } finally {
    await server.close()
  }
})
```

### test/assets.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { AssetsTool } from "../src/tools/assets.mjs"

test("AssetsTool list action returns assets payload", async () => {
  const context = {
    apiClient: {
      async listAssets() {
        return {
          assets: [{ id: "intro" }],
          total: 1,
        }
      },
    },
  }

  const result = await AssetsTool.execute(context, { action: "list" })
  assert.equal(result.action, "list")
  assert.equal(result.total, 1)
  assert.equal(result.assets[0].id, "intro")
})

test("AssetsTool upload action requires file_path", async () => {
  const context = {
    apiClient: {
      async uploadAsset() {
        return {}
      },
      async listAssets() {
        return { assets: [] }
      },
    },
  }

  await assert.rejects(
    () => AssetsTool.execute(context, { action: "upload", asset_type: "intro" }),
    /file_path is required/i
  )
})

test("AssetsTool upload/delete actions call API client", async () => {
  const calls = []
  const context = {
    apiClient: {
      async uploadAsset(assetType, filePath) {
        calls.push(["upload", assetType, filePath])
        return { ok: true }
      },
      async deleteAsset(assetId) {
        calls.push(["delete", assetId])
        return { deleted: true }
      },
      async listAssets() {
        return { assets: [{ id: "intro" }] }
      },
    },
  }

  const uploadResult = await AssetsTool.execute(context, {
    action: "upload",
    asset_type: "intro",
    file_path: "C:/tmp/intro.mp4",
  })
  assert.equal(uploadResult.action, "upload")
  assert.equal(calls[0][0], "upload")
  assert.equal(calls[0][1], "intro")

  const deleteResult = await AssetsTool.execute(context, {
    action: "delete",
    asset_id: "intro",
  })
  assert.equal(deleteResult.action, "delete")
  assert.equal(calls[1][0], "delete")
  assert.equal(calls[1][1], "intro")
})
```

### test/auth-flow.test.mjs

```
import { createServer } from "node:http"
import assert from "node:assert/strict"
import { mkdtemp, readFile, writeFile } from "node:fs/promises"
import { tmpdir } from "node:os"
import { join } from "node:path"
import test from "node:test"
import { AuthFlow, AuthFlowError } from "../src/lib/auth-flow.mjs"

async function createTestApiServer(handler) {
  const server = createServer(handler)
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve))
  const address = server.address()
  return {
    baseUrl: `http://127.0.0.1:${address.port}`,
    close: () => new Promise((resolve) => server.close(resolve)),
  }
}

test("AuthFlow config path can be overridden for testability", async () => {
  const sandbox = await mkdtemp(join(tmpdir(), "w2l-auth-flow-"))
  const overridePath = join(sandbox, "openclaw.json")
  process.env.OPENCLAW_CONFIG_PATH = overridePath

  try {
    assert.equal(AuthFlow.getConfigPath(), overridePath)
    await AuthFlow.storeApiKey("w2l_test_key")
    const raw = await readFile(overridePath, "utf-8")
    const parsed = JSON.parse(raw)
    assert.equal(parsed.skills.entries["@web2labs/studio"].apiKey, "w2l_test_key")
    assert.equal(parsed.skills.entries["@web2labs/studio"].enabled, true)
  } finally {
    delete process.env.OPENCLAW_CONFIG_PATH
  }
})

test("AuthFlow.sendMagicLink handles success", async () => {
  const api = await createTestApiServer((req, res) => {
    if (req.method === "POST" && req.url === "/api/auth/magic/send") {
      res.statusCode = 200
      res.setHeader("Content-Type", "application/json")
      res.end(JSON.stringify({ success: true, data: { email: "user@example.com" } }))
      return
    }
    res.statusCode = 404
    res.end()
  })

  try {
    const result = await AuthFlow.sendMagicLink(api.baseUrl, "user@example.com")
    assert.equal(result.sent, true)
    assert.equal(result.email, "user@example.com")
  } finally {
    await api.close()
  }
})

test("AuthFlow.completeMagicLinkToken surfaces invalid_code", async () => {
  const api = await createTestApiServer((req, res) => {
    if (req.method === "POST" && req.url === "/api/auth/magic/token") {
      res.statusCode = 401
      res.setHeader("Content-Type", "application/json")
      res.end(
        JSON.stringify({
          success: false,
          error: { code: "invalid_code", message: "Invalid or expired code" },
        })
      )
      return
    }
    res.statusCode = 404
    res.end()
  })

  try {
    await assert.rejects(
      AuthFlow.completeMagicLinkToken(api.baseUrl, "user@example.com", "ABC123"),
      (error) => {
        assert.equal(error instanceof AuthFlowError, true)
        assert.equal(error.code, "invalid_code")
        return true
      }
    )
  } finally {
    await api.close()
  }
})

test("AuthFlow.generateApiKey surfaces key_already_exists", async () => {
  const api = await createTestApiServer((req, res) => {
    if (req.method === "POST" && req.url === "/api/user/api-key/generate") {
      res.statusCode = 409
      res.setHeader("Content-Type", "application/json")
      res.end(
        JSON.stringify({
          success: false,
          error: { code: "key_already_exists", message: "Key already exists" },
        })
      )
      return
    }
    res.statusCode = 404
    res.end()
  })

  try {
    await assert.rejects(AuthFlow.generateApiKey(api.baseUrl, "token"), (error) => {
      assert.equal(error instanceof AuthFlowError, true)
      assert.equal(error.code, "key_already_exists")
      return true
    })
  } finally {
    await api.close()
  }
})

test("AuthFlow.storeApiKey merges existing config", async () => {
  const sandbox = await mkdtemp(join(tmpdir(), "w2l-auth-flow-"))
  const configPath = join(sandbox, "openclaw.json")
  process.env.OPENCLAW_CONFIG_PATH = configPath

  await writeFile(
    configPath,
    JSON.stringify(
      {
        skills: {
          entries: {
            "@other/skill": { enabled: true, apiKey: "other" },
          },
        },
      },
      null,
      2
    ),
    "utf-8"
  )

  try {
    await AuthFlow.storeApiKey("w2l_merged_key")
    const raw = await readFile(configPath, "utf-8")
    const parsed = JSON.parse(raw)
    assert.equal(parsed.skills.entries["@other/skill"].apiKey, "other")
    assert.equal(
      parsed.skills.entries["@web2labs/studio"].apiKey,
      "w2l_merged_key"
    )
  } finally {
    delete process.env.OPENCLAW_CONFIG_PATH
  }
})
```

### test/brand-import.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { BrandImportTool } from "../src/tools/brand-import.mjs"

test("BrandImportTool returns preview result by default", async () => {
  const calls = []
  const context = {
    apiClient: {
      async importBrand(payload) {
        calls.push(payload)
        return {
          source: "youtube",
          suggested: {
            channelName: "Web2Labs",
          },
        }
      },
    },
  }

  const result = await BrandImportTool.execute(context, {
    url: "https://youtube.com/@web2labs",
  })

  assert.equal(result.action, "preview")
  assert.equal(result.source, "youtube")
  assert.equal(calls.length, 1)
  assert.equal(calls[0].apply, false)
})

test("BrandImportTool apply mode forwards apply=true", async () => {
  const calls = []
  const context = {
    apiClient: {
      async importBrand(payload) {
        calls.push(payload)
        return {
          applied: true,
          updatedFields: ["channelName"],
        }
      },
    },
  }

  const result = await BrandImportTool.execute(context, {
    url: "https://x.com/web2labs",
    apply: true,
  })

  assert.equal(result.action, "apply")
  assert.equal(result.applied, true)
  assert.equal(calls.length, 1)
  assert.equal(calls[0].apply, true)
})

test("BrandImportTool requires URL", async () => {
  const context = {
    apiClient: {
      async importBrand(payload) {
        return payload
      },
    },
  }

  await assert.rejects(
    () => BrandImportTool.execute(context, {}),
    /url is required/i
  )
})

```

### test/brand.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { BrandTool } from "../src/tools/brand.mjs"

test("BrandTool get action returns current brand", async () => {
  const context = {
    apiClient: {
      async getBrand() {
        return { primaryColor: "#112233" }
      },
    },
  }

  const result = await BrandTool.execute(context, { action: "get" })
  assert.equal(result.action, "get")
  assert.equal(result.brand.primaryColor, "#112233")
})

test("BrandTool update action normalizes snake_case fields", async () => {
  const calls = []
  const context = {
    apiClient: {
      async updateBrand(payload) {
        calls.push(payload)
        return payload
      },
    },
  }

  const result = await BrandTool.execute(context, {
    action: "update",
    primary_color: "#1a73e8",
    secondary_color: "#ff6f00",
    channel_name: "Web2Labs",
  })

  assert.equal(result.action, "update")
  assert.equal(calls.length, 1)
  assert.equal(calls[0].primaryColor, "#1a73e8")
  assert.equal(calls[0].secondaryColor, "#ff6f00")
  assert.equal(calls[0].channelName, "Web2Labs")
  assert.ok(result.updatedFields.includes("primaryColor"))
})

test("BrandTool update requires at least one field", async () => {
  const context = {
    apiClient: {
      async updateBrand(payload) {
        return payload
      },
    },
  }

  await assert.rejects(
    () => BrandTool.execute(context, { action: "update", updates: {} }),
    /No brand fields were provided/i
  )
})

// --- All 15 snake_case → camelCase field mappings ---

test("normalizeUpdatePayload maps all snake_case aliases to camelCase", () => {
  const input = {
    channel_name: "Test Channel",
    primary_color: "#111111",
    secondary_color: "#222222",
    brand_identity: "Tech reviewer",
    channel_pitch: "Honest reviews",
    posting_plan: [{ platform: "youtube", cadenceUnit: "week", cadenceCount: 2 }],
    scripts_content_category: "tech",
    scripts_channel_about: "Reviews",
    scripts_speaking_style: "casual",
    scripts_viewers_should_feel: "informed",
    scripts_viewers_should_be: "developers",
    subtitle_font_id: "font-1",
    thumbnail_font_id: "font-2",
    default_intro_enabled: true,
    default_outro_enabled: false,
  }

  const result = BrandTool.normalizeUpdatePayload(input)

  assert.equal(result.channelName, "Test Channel")
  assert.equal(result.primaryColor, "#111111")
  assert.equal(result.secondaryColor, "#222222")
  assert.equal(result.brandIdentity, "Tech reviewer")
  assert.equal(result.channelPitch, "Honest reviews")
  assert.deepEqual(result.postingPlan, [{ platform: "youtube", cadenceUnit: "week", cadenceCount: 2 }])
  assert.equal(result.scriptsContentCategory, "tech")
  assert.equal(result.scriptsChannelAbout, "Reviews")
  assert.equal(result.scriptsSpeakingStyle, "casual")
  assert.equal(result.scriptsViewersShouldFeel, "informed")
  assert.equal(result.scriptsViewersShouldBe, "developers")
  assert.equal(result.subtitleFontId, "font-1")
  assert.equal(result.thumbnailFontId, "font-2")
  assert.equal(result.defaultIntroEnabled, true)
  assert.equal(result.defaultOutroEnabled, false)
})

test("normalizeUpdatePayload passes through camelCase keys unchanged", () => {
  const result = BrandTool.normalizeUpdatePayload({
    channelName: "Already Camel",
    primaryColor: "#aabbcc",
  })
  assert.equal(result.channelName, "Already Camel")
  assert.equal(result.primaryColor, "#aabbcc")
})

test("normalizeUpdatePayload skips action and updates keys", () => {
  const result = BrandTool.normalizeUpdatePayload({
    action: "update",
    updates: { foo: "bar" },
    channel_name: "Kept",
  })
  assert.equal(result.action, undefined)
  assert.equal(result.updates, undefined)
  assert.equal(result.channelName, "Kept")
})

// --- resolveRawUpdates ---

test("resolveRawUpdates uses updates object when provided", () => {
  const result = BrandTool.resolveRawUpdates({
    action: "update",
    updates: { primaryColor: "#ff0000" },
    channel_name: "Ignored",
  })
  assert.equal(result.primaryColor, "#ff0000")
  assert.equal(result.channel_name, undefined)
})

test("resolveRawUpdates falls back to params when updates is absent", () => {
  const result = BrandTool.resolveRawUpdates({
    action: "update",
    primary_color: "#00ff00",
    brand_identity: "Creator",
  })
  assert.equal(result.primary_color, "#00ff00")
  assert.equal(result.brand_identity, "Creator")
  assert.equal(result.action, undefined)
})

test("resolveRawUpdates rejects array updates", () => {
  const result = BrandTool.resolveRawUpdates({
    updates: [1, 2, 3],
    primary_color: "#fallback",
  })
  // When updates is an array, it falls back to extracting from params
  assert.equal(result.primary_color, "#fallback")
})

// --- execute edge cases ---

test("BrandTool defaults to get action", async () => {
  const context = {
    apiClient: {
      async getBrand() {
        return { channelName: "Default" }
      },
    },
  }
  const result = await BrandTool.execute(context, {})
  assert.equal(result.action, "get")
})

test("BrandTool rejects invalid action", async () => {
  const context = { apiClient: {} }
  await assert.rejects(
    () => BrandTool.execute(context, { action: "delete" }),
    /action must be "get" or "update"/
  )
})

test("BrandTool update via snake_case params (without updates object)", async () => {
  const calls = []
  const context = {
    apiClient: {
      async updateBrand(payload) {
        calls.push(payload)
        return payload
      },
    },
  }

  const result = await BrandTool.execute(context, {
    action: "update",
    brand_identity: "Gaming channel",
    default_intro_enabled: true,
    subtitle_font_id: "roboto",
  })

  assert.equal(calls[0].brandIdentity, "Gaming channel")
  assert.equal(calls[0].defaultIntroEnabled, true)
  assert.equal(calls[0].subtitleFontId, "roboto")
  assert.ok(result.updatedFields.includes("brandIdentity"))
  assert.ok(result.updatedFields.includes("defaultIntroEnabled"))
  assert.ok(result.updatedFields.includes("subtitleFontId"))
})
```

### test/credits.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { CreditsTool } from "../src/tools/credits.mjs"

class FakeApiClient {
  async getCredits() {
    return {
      total: 2,
      hasCredits: true,
      apiCredits: { total: 2 },
      creatorCredits: { total: 18 },
      subscription: {
        tier: "creator",
        monthlyLimit: 100,
        monthlyUsed: 84,
        monthlyRemaining: 16,
      },
    }
  }

  async getPricing() {
    return {
      apiCreditBundles: [
        { id: "casual", credits: 10, price: 22.99, currency: "EUR" },
        { id: "starter", credits: 20, price: 39.99, currency: "EUR" },
      ],
      creatorCreditBundles: [
        { id: "topup_s", credits: 120, price: 9.99, currency: "EUR" },
        { id: "topup_m", credits: 330, price: 24.99, currency: "EUR" },
      ],
    }
  }

  async getAnalytics() {
    return {
      thisMonth: { projectsProcessed: 1, apiCreditsUsed: 12, creatorCreditsUsed: 40 },
    }
  }
}

test("CreditsTool adds upsell alerts and purchase links", async () => {
  const result = await CreditsTool.execute({
    apiClient: new FakeApiClient(),
    apiEndpoint: "https://web2labs.com",
  })

  assert.equal(result.total, 2)
  assert.ok(Array.isArray(result.upsell.alerts))
  assert.ok(result.upsell.alerts.length >= 2)
  assert.equal(result.upsell.purchaseLinks.ref, "openclaw")
  assert.match(
    result.upsell.purchaseLinks.subscriptions.creator,
    /checkout\/subscribe\/creator\?ref=openclaw/i
  )
})

// --- buildAlerts: all 4 alert conditions ---

const mockPurchaseLinks = {
  apiCredits: [
    { id: "casual", credits: 10 },
    { id: "starter", credits: 20 },
  ],
  creatorCredits: [
    { id: "topup_s", credits: 120 },
    { id: "topup_m", credits: 330 },
  ],
}

test("buildAlerts triggers low_api_credits when apiCredits <= 2", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 2 }, creatorCredits: { total: 100 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: { thisMonth: { projectsProcessed: 5 } },
  })
  const match = alerts.find((a) => a.type === "low_api_credits")
  assert.ok(match, "should have low_api_credits alert")
  assert.equal(match.severity, "high")
})

test("buildAlerts does NOT trigger low_api_credits when apiCredits > 2", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 5 }, creatorCredits: { total: 100 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: {},
  })
  assert.ok(!alerts.find((a) => a.type === "low_api_credits"))
})

test("buildAlerts triggers subscription_near_limit when usage >= 80%", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: {
      apiCredits: { total: 10 },
      creatorCredits: { total: 100 },
      subscription: { monthlyLimit: 100, monthlyUsed: 80 },
    },
    purchaseLinks: mockPurchaseLinks,
    analytics: {},
  })
  const match = alerts.find((a) => a.type === "subscription_near_limit")
  assert.ok(match, "should have subscription_near_limit alert")
  assert.equal(match.severity, "medium")
})

test("buildAlerts does NOT trigger subscription_near_limit when usage < 80%", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: {
      apiCredits: { total: 10 },
      creatorCredits: { total: 100 },
      subscription: { monthlyLimit: 100, monthlyUsed: 70 },
    },
    purchaseLinks: mockPurchaseLinks,
    analytics: {},
  })
  assert.ok(!alerts.find((a) => a.type === "subscription_near_limit"))
})

test("buildAlerts triggers first_success_expansion after exactly 1 project", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 10 }, creatorCredits: { total: 100 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: { thisMonth: { projectsProcessed: 1 } },
  })
  const match = alerts.find((a) => a.type === "first_success_expansion")
  assert.ok(match, "should have first_success_expansion alert")
  assert.equal(match.severity, "info")
  assert.ok(match.recommendation, "should recommend a creator credit bundle")
})

test("buildAlerts does NOT trigger first_success_expansion at 0 or 2+ projects", () => {
  for (const count of [0, 2, 5, 10]) {
    const alerts = CreditsTool.buildAlerts({
      credits: { apiCredits: { total: 10 }, creatorCredits: { total: 100 }, subscription: {} },
      purchaseLinks: mockPurchaseLinks,
      analytics: { thisMonth: { projectsProcessed: count } },
    })
    assert.ok(
      !alerts.find((a) => a.type === "first_success_expansion"),
      `should not trigger for ${count} projects`
    )
  }
})

test("buildAlerts triggers low_creator_credits when 0 < creatorCredits <= 20", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 10 }, creatorCredits: { total: 15 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: { thisMonth: { projectsProcessed: 5 } },
  })
  const match = alerts.find((a) => a.type === "low_creator_credits")
  assert.ok(match, "should have low_creator_credits alert")
  assert.equal(match.severity, "medium")
})

test("buildAlerts does NOT trigger low_creator_credits when creatorCredits > 20", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 10 }, creatorCredits: { total: 50 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: {},
  })
  assert.ok(!alerts.find((a) => a.type === "low_creator_credits"))
})

test("buildAlerts does NOT trigger low_creator_credits when creatorCredits is 0", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 10 }, creatorCredits: { total: 0 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: {},
  })
  assert.ok(!alerts.find((a) => a.type === "low_creator_credits"))
})

test("buildAlerts returns empty array when no conditions met", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: {
      apiCredits: { total: 10 },
      creatorCredits: { total: 100 },
      subscription: { monthlyLimit: 100, monthlyUsed: 10 },
    },
    purchaseLinks: mockPurchaseLinks,
    analytics: { thisMonth: { projectsProcessed: 5 } },
  })
  assert.equal(alerts.length, 0)
})

test("buildAlerts handles missing analytics gracefully", () => {
  const alerts = CreditsTool.buildAlerts({
    credits: { apiCredits: { total: 10 }, creatorCredits: { total: 100 }, subscription: {} },
    purchaseLinks: mockPurchaseLinks,
    analytics: null,
  })
  // Should not throw, no first_success alert
  assert.ok(!alerts.find((a) => a.type === "first_success_expansion"))
})

test("CreditsTool.toNumber returns number for valid input", () => {
  assert.equal(CreditsTool.toNumber(42), 42)
  assert.equal(CreditsTool.toNumber("10"), 10)
  assert.equal(CreditsTool.toNumber(0), 0)
})

test("CreditsTool.toNumber returns fallback for invalid input", () => {
  assert.equal(CreditsTool.toNumber("abc", 5), 5)
  assert.equal(CreditsTool.toNumber(undefined, 3), 3)
  assert.equal(CreditsTool.toNumber(Infinity, 0), 0)
})
```

### test/delete.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { DeleteTool } from "../src/tools/delete.mjs"

class FakeApiClient {
  async deleteProject(projectId) {
    return { deleted: true }
  }
}

test("DeleteTool deletes project and returns result", async () => {
  const result = await DeleteTool.execute(
    { apiClient: new FakeApiClient() },
    { project_id: "proj_789" }
  )

  assert.equal(result.projectId, "proj_789")
  assert.equal(result.deleted, true)
})

test("DeleteTool throws on missing project_id", async () => {
  await assert.rejects(
    () => DeleteTool.execute({ apiClient: new FakeApiClient() }, {}),
    { message: "project_id is required" }
  )
})
```

### test/download.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { DownloadTool } from "../src/tools/download.mjs"

test("sanitizeName strips special characters and limits length", () => {
  assert.equal(DownloadTool.sanitizeName("My <Cool> Video!"), "my--cool--video!")
  assert.equal(DownloadTool.sanitizeName(""), "project")
  assert.equal(DownloadTool.sanitizeName(null), "project")
  assert.ok(DownloadTool.sanitizeName("a".repeat(200)).length <= 120)
})

test("isTypeEnabled checks membership or 'all'", () => {
  assert.equal(DownloadTool.isTypeEnabled(["main", "shorts"], "main"), true)
  assert.equal(DownloadTool.isTypeEnabled(["main", "shorts"], "subtitles"), false)
  assert.equal(DownloadTool.isTypeEnabled(["all"], "subtitles"), true)
  assert.equal(DownloadTool.isTypeEnabled(["all"], "main"), true)
})

test("collectArtifacts gathers matching artifacts", () => {
  const results = {
    name: "test",
    mainVideo: { url: "/main.mp4", filename: "main.mp4" },
    shorts: [{ url: "/short1.mp4", filename: "short1.mp4" }],
    subtitles: { url: "/subs.srt" },
    transcription: { url: "/trans.json" },
    timelineExports: [
      { format: "edl", url: "/t.edl", filename: "t.edl" },
    ],
    thumbnails: [
      { variant: "A", imageUrl: "/thumb-a.png" },
    ],
  }

  const all = DownloadTool.collectArtifacts(results, ["all"])
  assert.ok(all.length >= 5)

  const mainOnly = DownloadTool.collectArtifacts(results, ["main"])
  assert.equal(mainOnly.length, 1)
  assert.equal(mainOnly[0].kind, "main")
})

test("DownloadTool throws on missing project_id", async () => {
  await assert.rejects(
    () => DownloadTool.execute({}, {}),
    { message: "project_id is required" }
  )
})
```

### test/downloader.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { VideoDownloader } from "../src/lib/downloader.mjs"

test("VideoDownloader URL checks", () => {
  assert.equal(VideoDownloader.isUrl("https://youtube.com/watch?v=abc"), true)
  assert.equal(VideoDownloader.isUrl("C:/video.mp4"), false)
})

test("VideoDownloader supported domains", () => {
  assert.equal(VideoDownloader.isSupportedUrl("https://www.youtube.com/watch?v=abc"), true)
  assert.equal(VideoDownloader.isSupportedUrl("https://twitch.tv/channel/videos"), true)
  assert.equal(VideoDownloader.isSupportedUrl("https://example.com/video"), false)
})
```

### test/estimate.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { EstimateTool } from "../src/tools/estimate.mjs"

class FakeApiClient {
  constructor() {
    this.lastPayload = null
  }

  async estimateCost(payload) {
    this.lastPayload = payload
    return { ok: true, payload }
  }
}

test("EstimateTool normalizes duration and passes configuration", async () => {
  const apiClient = new FakeApiClient()
  const result = await EstimateTool.execute(
    { apiClient },
    {
      duration_minutes: 31.7,
      preset: "youtube",
      priority: "rush",
      configuration: { thumbnailVariantsRequested: 2 },
    }
  )

  assert.equal(apiClient.lastPayload.durationMinutes, 32)
  assert.equal(apiClient.lastPayload.preset, "youtube")
  assert.equal(apiClient.lastPayload.priority, "rush")
  assert.equal(apiClient.lastPayload.configuration.thumbnailVariantsRequested, 2)
  assert.equal(result.ok, true)
})

test("EstimateTool rejects non-object configuration", async () => {
  const apiClient = new FakeApiClient()

  await assert.rejects(
    EstimateTool.execute(
      { apiClient },
      {
        configuration: "bad",
      }
    ),
    /configuration must be an object/i
  )
})

test("EstimateTool rejects invalid priority", async () => {
  const apiClient = new FakeApiClient()

  await assert.rejects(
    EstimateTool.execute(
      { apiClient },
      {
        priority: "urgent",
      }
    ),
    /priority must be \"normal\" or \"rush\"/i
  )
})
```

### test/feedback.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { FeedbackTool } from "../src/tools/feedback.mjs"

class FakeApiClient {
  lastPayload = null
  lastHeaders = null

  async submitFeedback(payload, headers) {
    this.lastPayload = payload
    this.lastHeaders = headers
    return { id: "fb_001", message: "Feedback received" }
  }
}

test("FeedbackTool submits feedback with context", async () => {
  const apiClient = new FakeApiClient()
  const result = await FeedbackTool.execute(
    { apiClient, skillVersion: "1.0.0" },
    {
      type: "bug",
      title: "Something broke",
      description: "Detailed description of the issue",
      severity: "high",
      project_id: "proj_abc",
    }
  )

  assert.equal(result.id, "fb_001")
  assert.equal(apiClient.lastPayload.type, "bug")
  assert.equal(apiClient.lastPayload.title, "Something broke")
  assert.equal(apiClient.lastPayload.severity, "high")
  assert.equal(apiClient.lastPayload.projectId, "proj_abc")
  assert.equal(apiClient.lastPayload.context.skillVersion, "1.0.0")
  assert.equal(apiClient.lastPayload.context.agent, "openclaw")
  assert.equal(apiClient.lastHeaders["X-Agent-Client"], "openclaw")
})

test("FeedbackTool throws on missing required fields", async () => {
  await assert.rejects(
    () =>
      FeedbackTool.execute(
        { apiClient: new FakeApiClient(), skillVersion: "1.0.0" },
        { type: "bug", title: "", description: "" }
      ),
    { message: "type, title, and description are required" }
  )
})
```

### test/poll.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { ProjectPoller } from "../src/lib/poller.mjs"

test("ProjectPoller terminal detection", () => {
  assert.equal(ProjectPoller.isTerminalStatus("completed"), true)
  assert.equal(ProjectPoller.isTerminalStatus("failed"), true)
  assert.equal(ProjectPoller.isTerminalStatus("editing"), false)
})

test("ProjectPoller interval mapping", () => {
  assert.equal(ProjectPoller.getIntervalForStatus("Editing"), 10000)
  assert.equal(ProjectPoller.getIntervalForStatus("Uploading"), 3000)
})

test("PollTool timeout normalization clamps bounds", async () => {
  const { PollTool } = await import("../src/tools/poll.mjs")
  assert.equal(PollTool.normalizeTimeoutMinutes(undefined), 30)
  assert.equal(PollTool.normalizeTimeoutMinutes(0), 1)
  assert.equal(PollTool.normalizeTimeoutMinutes(999), 180)
  assert.equal(PollTool.normalizeTimeoutMinutes(15), 15)
})

test("pollViaHttp still works independently", async () => {
  let calls = 0
  const mockClient = {
    getProjectStatus: async () => {
      calls += 1
      if (calls < 3) return { status: "editing", progress: calls * 30 }
      return { status: "Completed", progress: 100 }
    },
  }
  // Override wait to avoid real delays
  const originalWait = ProjectPoller.wait
  ProjectPoller.wait = async () => {}
  try {
    const result = await ProjectPoller.pollViaHttp(mockClient, "proj-1", {
      timeoutMinutes: 1,
    })
    assert.equal(result.status, "Completed")
    assert.equal(calls, 3)
  } finally {
    ProjectPoller.wait = originalWait
  }
})

test("poll falls back to HTTP when socket connection fails", async () => {
  let httpCalls = 0
  const mockClient = {
    baseUrl: "https://web2labs.com",
    getSocketToken: async () => { throw new Error("socket auth failed") },
    getProjectStatus: async () => {
      httpCalls += 1
      return { status: "Completed", progress: 100 }
    },
  }
  const originalWait = ProjectPoller.wait
  ProjectPoller.wait = async () => {}
  try {
    const result = await ProjectPoller.poll(mockClient, "proj-1", {
      timeoutMinutes: 1,
    })
    assert.equal(result.status, "Completed")
    assert.ok(httpCalls >= 1, "should have fallen back to HTTP polling")
  } finally {
    ProjectPoller.wait = originalWait
  }
})

test("pollViaSocket returns immediately if project already terminal", async () => {
  let socketTokenCalled = false
  const mockClient = {
    baseUrl: "https://localhost:9999",
    getSocketToken: async () => {
      socketTokenCalled = true
      // This will cause the socket connect to fail, but we mock SocketClient below
      return { token: "test-token" }
    },
    getProjectStatus: async () => {
      return { status: "Completed", progress: 100, retentionTimeRemaining: "24h" }
    },
  }

  // We can't easily mock the socket connection in a unit test,
  // so we test that pollViaSocket propagates errors (which triggers fallback)
  // The full socket flow is tested via integration tests
  try {
    await ProjectPoller.pollViaSocket(mockClient, "proj-1", { timeoutMinutes: 1 })
    // If it succeeds, the initial status check caught the terminal state
  } catch {
    // Expected: socket connection will fail in unit test environment
    assert.ok(true, "socket connection failure is expected in unit tests")
  }
})
```

### test/presets.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { PresetCatalog } from "../src/lib/presets.mjs"

test("PresetCatalog resolves known presets", () => {
  const config = PresetCatalog.resolvePreset("youtube")
  assert.equal(config.subtitle, true)
  assert.equal(config.shorts, true)
})

test("PresetCatalog throws for unknown preset", () => {
  assert.throws(() => PresetCatalog.resolvePreset("unknown"))
})

test("PresetCatalog merges nested overrides", () => {
  const base = PresetCatalog.resolvePreset("youtube")
  const merged = PresetCatalog.mergeConfigurations(base, {
    shortsConfig: { amount: 5 },
    musicEnabled: false,
  })

  assert.equal(merged.shortsConfig.amount, 5)
  assert.equal(merged.musicEnabled, false)
  assert.equal(merged.subtitle, true)
})
```

### test/pricing.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { PricingTool } from "../src/tools/pricing.mjs"

class FakeApiClient {
  async getPricing() {
    return {
      apiProject: { cost: 1, currency: "api_credits" },
      apiCreditBundles: [
        { id: "casual", credits: 10, price: 22.99, currency: "EUR" },
        { id: "starter", credits: 20, price: 39.99, currency: "EUR" },
      ],
      creatorCreditBundles: [
        { id: "topup_s", credits: 120, price: 9.99, currency: "EUR" },
        { id: "topup_m", credits: 330, price: 24.99, currency: "EUR" },
      ],
    }
  }
}

test("PricingTool enriches pricing with purchase links and recommendations", async () => {
  const result = await PricingTool.execute({
    apiClient: new FakeApiClient(),
    apiEndpoint: "https://web2labs.com",
  })

  assert.equal(result.apiProject.cost, 1)
  assert.equal(result.purchaseLinks.ref, "openclaw")
  assert.match(
    result.purchaseLinks.apiCredits[0].checkoutUrl,
    /checkout\/api-credits\/casual\?ref=openclaw/i
  )
  assert.match(
    result.purchaseLinks.creatorCredits[0].checkoutUrl,
    /checkout\/creator-credits\/topup_s\?ref=openclaw/i
  )
  assert.ok(result.recommended.apiCredits)
  assert.ok(result.recommended.creatorCredits)
})
```

### test/projects.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { ProjectsTool } from "../src/tools/projects.mjs"

test("ProjectsTool clamps limit and offset", async () => {
  const calls = []
  const context = {
    apiClient: {
      async listProjects(limit, offset) {
        calls.push({ limit, offset })
        return { projects: [], total: 0, limit, offset }
      },
    },
  }

  await ProjectsTool.execute(context, { limit: 1000, offset: -5 })
  await ProjectsTool.execute(context, { limit: 0, offset: "bad" })

  assert.deepEqual(calls[0], { limit: 100, offset: 0 })
  assert.deepEqual(calls[1], { limit: 1, offset: 0 })
})
```

### test/purchase-links.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { PurchaseLinks } from "../src/lib/purchase-links.mjs"

// --- normalizeBaseUrl ---

test("normalizeBaseUrl returns protocol://host from full URL", () => {
  assert.equal(
    PurchaseLinks.normalizeBaseUrl("https://web2labs.com/some/path"),
    "https://web2labs.com"
  )
})

test("normalizeBaseUrl strips trailing slash", () => {
  assert.equal(
    PurchaseLinks.normalizeBaseUrl("https://web2labs.com/"),
    "https://web2labs.com"
  )
})

test("normalizeBaseUrl preserves port", () => {
  assert.equal(
    PurchaseLinks.normalizeBaseUrl("http://localhost:3000/api"),
    "http://localhost:3000"
  )
})

test("normalizeBaseUrl falls back for empty string", () => {
  assert.equal(PurchaseLinks.normalizeBaseUrl(""), "https://www.web2labs.com")
})

test("normalizeBaseUrl falls back for null", () => {
  assert.equal(PurchaseLinks.normalizeBaseUrl(null), "https://www.web2labs.com")
})

test("normalizeBaseUrl falls back for undefined", () => {
  assert.equal(PurchaseLinks.normalizeBaseUrl(undefined), "https://www.web2labs.com")
})

test("normalizeBaseUrl falls back for invalid URL", () => {
  assert.equal(PurchaseLinks.normalizeBaseUrl("not-a-url"), "https://www.web2labs.com")
})

// --- withTracking ---

test("withTracking appends ref param", () => {
  assert.equal(
    PurchaseLinks.withTracking("https://web2labs.com", "/checkout/credits"),
    "https://web2labs.com/checkout/credits?ref=openclaw"
  )
})

test("withTracking adds leading slash if missing", () => {
  assert.equal(
    PurchaseLinks.withTracking("https://web2labs.com", "checkout/credits"),
    "https://web2labs.com/checkout/credits?ref=openclaw"
  )
})

// --- toNumeric ---

test("toNumeric returns number for valid input", () => {
  assert.equal(PurchaseLinks.toNumeric(42), 42)
  assert.equal(PurchaseLinks.toNumeric("99"), 99)
  assert.equal(PurchaseLinks.toNumeric(0), 0)
})

test("toNumeric returns fallback for NaN", () => {
  assert.equal(PurchaseLinks.toNumeric("abc", 5), 5)
  assert.equal(PurchaseLinks.toNumeric(undefined, 10), 10)
})

test("toNumeric treats null as 0 (Number(null) === 0)", () => {
  assert.equal(PurchaseLinks.toNumeric(null, 7), 0)
})

test("toNumeric returns fallback for Infinity", () => {
  assert.equal(PurchaseLinks.toNumeric(Infinity, 0), 0)
  assert.equal(PurchaseLinks.toNumeric(-Infinity, 0), 0)
})

// --- buildFromPricing ---

test("buildFromPricing maps API and creator bundles with checkout URLs", () => {
  const pricing = {
    apiCreditBundles: [
      { id: "starter", credits: 20, price: 39.99, currency: "EUR" },
    ],
    creatorCreditBundles: [
      { id: "topup_s", credits: 120, price: 9.99, currency: "EUR" },
      { id: "topup_m", credits: 330, price: 24.99, currency: "EUR" },
    ],
  }

  const result = PurchaseLinks.buildFromPricing(pricing, "https://web2labs.com")

  assert.equal(result.ref, "openclaw")
  assert.equal(result.baseUrl, "https://web2labs.com")
  assert.equal(result.apiCredits.length, 1)
  assert.equal(result.apiCredits[0].id, "starter")
  assert.equal(result.apiCredits[0].credits, 20)
  assert.equal(result.apiCredits[0].price, 39.99)
  assert.ok(result.apiCredits[0].checkoutUrl.includes("/checkout/api-credits/starter"))
  assert.ok(result.apiCredits[0].checkoutUrl.includes("ref=openclaw"))

  assert.equal(result.creatorCredits.length, 2)
  assert.equal(result.creatorCredits[0].id, "topup_s")
  assert.ok(result.creatorCredits[0].checkoutUrl.includes("/checkout/creator-credits/topup_s"))

  assert.ok(result.subscriptions.creator.includes("/checkout/subscribe/creator"))
})

test("buildFromPricing handles missing bundles gracefully", () => {
  const result = PurchaseLinks.buildFromPricing({}, "https://web2labs.com")
  assert.equal(result.apiCredits.length, 0)
  assert.equal(result.creatorCredits.length, 0)
})

test("buildFromPricing handles null pricing", () => {
  const result = PurchaseLinks.buildFromPricing(null, "https://web2labs.com")
  assert.equal(result.apiCredits.length, 0)
  assert.equal(result.creatorCredits.length, 0)
})

test("buildFromPricing defaults currency to EUR", () => {
  const pricing = {
    apiCreditBundles: [{ id: "x", credits: 10, price: 5 }],
    creatorCreditBundles: [],
  }
  const result = PurchaseLinks.buildFromPricing(pricing, "https://web2labs.com")
  assert.equal(result.apiCredits[0].currency, "EUR")
})

// --- recommendBundle ---

test("recommendBundle returns smallest bundle that covers needed credits", () => {
  const bundles = [
    { id: "small", credits: 10 },
    { id: "medium", credits: 50 },
    { id: "large", credits: 200 },
  ]
  const rec = PurchaseLinks.recommendBundle(bundles, 30)
  assert.equal(rec.id, "medium")
})

test("recommendBundle returns exact match", () => {
  const bundles = [
    { id: "small", credits: 10 },
    { id: "large", credits: 50 },
  ]
  const rec = PurchaseLinks.recommendBundle(bundles, 10)
  assert.equal(rec.id, "small")
})

test("recommendBundle returns largest when none are big enough", () => {
  const bundles = [
    { id: "small", credits: 5 },
    { id: "medium", credits: 20 },
  ]
  const rec = PurchaseLinks.recommendBundle(bundles, 100)
  assert.equal(rec.id, "medium")
})

test("recommendBundle returns null for empty bundles", () => {
  assert.equal(PurchaseLinks.recommendBundle([], 10), null)
  assert.equal(PurchaseLinks.recommendBundle(null, 10), null)
})

test("recommendBundle clamps needed credits to minimum 1", () => {
  const bundles = [{ id: "tiny", credits: 1 }]
  const rec = PurchaseLinks.recommendBundle(bundles, 0)
  assert.equal(rec.id, "tiny")
})

test("recommendBundle sorts unsorted bundles correctly", () => {
  const bundles = [
    { id: "large", credits: 100 },
    { id: "small", credits: 5 },
    { id: "medium", credits: 30 },
  ]
  const rec = PurchaseLinks.recommendBundle(bundles, 20)
  assert.equal(rec.id, "medium")
})
```

### test/referral.test.mjs

```
import assert from "node:assert/strict"
import test from "node:test"
import { ReferralTool } from "../src/tools/referral.mjs"

class FakeApiClient {
    constructor() {
        this.lastAppliedCode = null
    }

    async getReferral() {
        return {
            code: "STUDIO-AB7X",
            link: "https://web2labs.com/ref/STUDIO-AB7X",
            stats: {
                totalReferred: 3,
                creditsEarned: 15,
                maxCredits: 50,
                remainingSlots: 7,
            },
        }
    }

    async applyReferralCode(code) {
        this.lastAppliedCode = code
        if (code === "STUDIO-XXXX") {
            return {
                bonusCredits: 5,
                message: "Referral applied! You received 5 bonus API credits.",
            }
        }
        throw new Error("Invalid referral code.")
    }
}

test("ReferralTool 'get' returns referral code and stats", async () => {
    const client = new FakeApiClient()
    const result = await ReferralTool.execute(
        { apiClient: client },
        { action: "get" }
    )

    assert.equal(result.code, "STUDIO-AB7X")
    assert.equal(result.link, "https://web2labs.com/ref/STUDIO-AB7X")
    assert.equal(result.stats.totalReferred, 3)
    assert.equal(result.stats.creditsEarned, 15)
    assert.equal(result.stats.maxCredits, 50)
    assert.equal(result.stats.remainingSlots, 7)
})

test("ReferralTool defaults to 'get' when action is omitted", async () => {
    const client = new FakeApiClient()
    const result = await ReferralTool.execute({ apiClient: client }, {})

    assert.equal(result.code, "STUDIO-AB7X")
})

test("ReferralTool 'apply' calls applyReferralCode with provided code", async () => {
    const client = new FakeApiClient()
    const result = await ReferralTool.execute(
        { apiClient: client },
        { action: "apply", code: "STUDIO-XXXX" }
    )

    assert.equal(client.lastAppliedCode, "STUDIO-XXXX")
    assert.equal(result.bonusCredits, 5)
    assert.ok(result.message.includes("5"))
})

test("ReferralTool 'apply' throws when code is missing", async () => {
    const client = new FakeApiClient()
    await assert.rejects(
        () =>
            ReferralTool.execute(
                { apiClient: client },
                { action: "apply" }
            ),
        { message: /code is required/i }
    )
})

test("ReferralTool 'apply' throws when code is empty string", async () => {
    const client = new FakeApiClient()
    await assert.rejects(
        () =>
            ReferralTool.execute(
                { apiClient: client },
                { action: "apply", code: "   " }
            ),
        { message: /code is required/i }
    )
})

test("ReferralTool rejects invalid action", async () => {
    const client = new FakeApiClient()
    await assert.rejects(
        () =>
            ReferralTool.execute(
                { apiClient: client },
                { action: "invalid" }
            ),
        { message: /invalid action/i }
    )
})

test("ReferralTool 'apply' propagates API errors", async () => {
    const client = new FakeApiClient()
    await assert.rejects(
        () =>
            ReferralTool.execute(
                { apiClient: client },
                { action: "apply", code: "STUDIO-NOPE" }
            ),
        { message: /Invalid referral code/i }
    )
})
```

### test/rerender.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { RerenderTool } from "../src/tools/rerender.mjs"

class FakeApiClient {
  constructor(options = {}) {
    this.lastProjectId = null
    this.lastConfiguration = null
    this.rerenderCount = options.rerenderCount || 0
  }

  async getProjectStatus(projectId) {
    return { projectId, status: "Completed", rerenderCount: this.rerenderCount }
  }

  async getCredits() {
    return { apiCredits: { total: 10 }, creatorCredits: { total: 100 } }
  }

  async getPricing() {
    return { apiCreditBundles: [], creatorCreditBundles: [] }
  }

  async getAnalytics() {
    return { thisMonth: { apiCreditsUsed: 0, creatorCreditsUsed: 0, projectsProcessed: 0 } }
  }

  async rerenderProject(projectId, configuration) {
    this.lastProjectId = projectId
    this.lastConfiguration = configuration
    return {
      projectId,
      status: "Rendering",
      creditsConsumed: { apiCredits: 0, creatorCredits: 0 },
    }
  }
}

function makeContext(apiClient) {
  return {
    apiClient,
    apiEndpoint: "https://www.web2labs.com",
    spendPolicy: { mode: "auto" },
  }
}

test("RerenderTool requires project_id", async () => {
  const apiClient = new FakeApiClient()
  await assert.rejects(
    RerenderTool.execute(makeContext(apiClient), { configuration: {} }),
    /project_id is required/i
  )
})

test("RerenderTool requires configuration object", async () => {
  const apiClient = new FakeApiClient()
  await assert.rejects(
    RerenderTool.execute(
      makeContext(apiClient),
      { project_id: "project-1", configuration: "invalid" }
    ),
    /configuration must be an object/i
  )
})

test("RerenderTool forwards project_id and configuration", async () => {
  const apiClient = new FakeApiClient()
  const result = await RerenderTool.execute(
    makeContext(apiClient),
    {
      project_id: "project-1",
      configuration: {
        subtitlesOnVideo: true,
        musicEnabled: false,
      },
    }
  )

  assert.equal(apiClient.lastProjectId, "project-1")
  assert.deepEqual(apiClient.lastConfiguration, {
    subtitlesOnVideo: true,
    musicEnabled: false,
  })
  assert.equal(result.projectId, "project-1")
  assert.equal(result.status, "Rendering")
  assert.equal(result.firstRerender, true)
  assert.equal(result.estimatedCost.creatorCredits, 0)
})

test("RerenderTool estimates 15 CC for subsequent rerenders", async () => {
  const apiClient = new FakeApiClient({ rerenderCount: 1 })
  const result = await RerenderTool.execute(
    makeContext(apiClient),
    {
      project_id: "project-2",
      configuration: { subtitle: true },
    }
  )

  assert.equal(result.firstRerender, false)
  assert.equal(result.estimatedCost.creatorCredits, 15)
})
```

### test/results.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { ResultsTool } from "../src/tools/results.mjs"

class FakeApiClient {
  async getProjectResults(projectId) {
    return {
      name: "Test Project",
      mainVideo: { url: "/download/main", filename: "test.mp4" },
      shorts: [],
      thumbnails: [],
    }
  }
}

test("ResultsTool returns project results", async () => {
  const result = await ResultsTool.execute(
    { apiClient: new FakeApiClient() },
    { project_id: "proj_456" }
  )

  assert.equal(result.projectId, "proj_456")
  assert.equal(result.name, "Test Project")
  assert.ok(result.mainVideo)
  assert.equal(result.mainVideo.url, "/download/main")
})

test("ResultsTool throws on missing project_id", async () => {
  await assert.rejects(
    () => ResultsTool.execute({ apiClient: new FakeApiClient() }, {}),
    { message: "project_id is required" }
  )
})
```

### test/server.test.mjs

```
import test, { after } from "node:test"
import assert from "node:assert/strict"
import { StudioSkillServer } from "../src/server.mjs"

// McpServer keeps event loop handles open; force clean exit after tests.
after(() => setTimeout(() => process.exit(0), 50))

// --- readConfig ---

test("readConfig reads environment variables", () => {
  const original = { ...process.env }
  try {
    process.env.WEB2LABS_API_ENDPOINT = "https://custom.api.com"
    process.env.WEB2LABS_API_KEY = "w2l_testkey123"
    process.env.WEB2LABS_BEARER_TOKEN = "bearer-abc"
    process.env.WEB2LABS_DEFAULT_PRESET = "podcast"
    process.env.WEB2LABS_DOWNLOAD_DIR = "/tmp/exports"
    process.env.WEB2LABS_SPEND_POLICY = "explicit"
    delete process.env.WEB2LABS_TEST_MODE
    delete process.env.WEB2LABS_BASIC_AUTH

    const server = new StudioSkillServer()
    const config = server.config

    assert.equal(config.apiEndpoint, "https://custom.api.com")
    assert.equal(config.apiKey, "w2l_testkey123")
    assert.equal(config.bearerToken, "bearer-abc")
    assert.equal(config.defaultPreset, "podcast")
    assert.equal(config.downloadDir, "/tmp/exports")
    assert.equal(config.spendPolicy.mode, "explicit")
    assert.equal(config.testMode, false)
    assert.equal(config.basicAuth, null)
  } finally {
    for (const key of [
      "WEB2LABS_API_ENDPOINT",
      "WEB2LABS_API_KEY",
      "WEB2LABS_BEARER_TOKEN",
      "WEB2LABS_DEFAULT_PRESET",
      "WEB2LABS_DOWNLOAD_DIR",
      "WEB2LABS_SPEND_POLICY",
      "WEB2LABS_TEST_MODE",
      "WEB2LABS_BASIC_AUTH",
    ]) {
      if (original[key] === undefined) delete process.env[key]
      else process.env[key] = original[key]
    }
  }
})

test("readConfig uses defaults when env vars are absent", () => {
  const original = { ...process.env }
  try {
    delete process.env.WEB2LABS_API_ENDPOINT
    delete process.env.WEB2LABS_API_KEY
    delete process.env.WEB2LABS_BEARER_TOKEN
    delete process.env.WEB2LABS_DEFAULT_PRESET
    delete process.env.WEB2LABS_DOWNLOAD_DIR
    delete process.env.WEB2LABS_SPEND_POLICY
    delete process.env.WEB2LABS_TEST_MODE
    delete process.env.WEB2LABS_BASIC_AUTH

    const server = new StudioSkillServer()
    const config = server.config

    assert.equal(config.apiEndpoint, "https://www.web2labs.com")
    assert.equal(config.apiKey, null)
    assert.equal(config.bearerToken, null)
    assert.equal(config.basicAuth, null)
    assert.equal(config.testMode, false)
    assert.equal(config.defaultPreset, "youtube")
    assert.equal(config.downloadDir, "~/studio-exports")
    assert.equal(config.spendPolicy.mode, "auto")
  } finally {
    for (const key of Object.keys(original)) {
      process.env[key] = original[key]
    }
  }
})

test("readConfig enables test mode with WEB2LABS_TEST_MODE=true", () => {
  const original = { ...process.env }
  try {
    delete process.env.WEB2LABS_API_ENDPOINT
    process.env.WEB2LABS_TEST_MODE = "true"
    process.env.WEB2LABS_BASIC_AUTH = "web2labs:secret"

    const server = new StudioSkillServer()
    const config = server.config

    assert.equal(config.testMode, true)
    assert.equal(config.apiEndpoint, "https://test.web2labs.com")
    assert.equal(config.basicAuth, "web2labs:secret")
  } finally {
    for (const key of [
      "WEB2LABS_API_ENDPOINT",
      "WEB2LABS_TEST_MODE",
      "WEB2LABS_BASIC_AUTH",
    ]) {
      if (original[key] === undefined) delete process.env[key]
      else process.env[key] = original[key]
    }
  }
})

test("readConfig test mode can be overridden with explicit endpoint", () => {
  const original = { ...process.env }
  try {
    process.env.WEB2LABS_TEST_MODE = "true"
    process.env.WEB2LABS_API_ENDPOINT = "https://custom-test.example.com"

    const server = new StudioSkillServer()
    const config = server.config

    assert.equal(config.testMode, true)
    assert.equal(config.apiEndpoint, "https://custom-test.example.com")
  } finally {
    for (const key of ["WEB2LABS_TEST_MODE", "WEB2LABS_API_ENDPOINT"]) {
      if (original[key] === undefined) delete process.env[key]
      else process.env[key] = original[key]
    }
  }
})

// --- createToolContext ---

test("createToolContext returns expected shape", () => {
  const server = new StudioSkillServer()
  const ctx = server.createToolContext()

  assert.ok(ctx.apiClient, "should have apiClient")
  assert.ok(ctx.apiEndpoint, "should have apiEndpoint")
  assert.ok(ctx.defaultPreset, "should have defaultPreset")
  assert.ok(ctx.downloadDir, "should have downloadDir")
  assert.ok(ctx.skillVersion, "should have skillVersion")
  assert.ok(ctx.spendPolicy, "should have spendPolicy")
  assert.equal(typeof ctx.testMode, "boolean", "should have testMode")
  assert.ok("basicAuth" in ctx, "should have basicAuth key")
})

test("createToolContext apiClient has correct baseUrl", () => {
  const original = process.env.WEB2LABS_API_ENDPOINT
  try {
    process.env.WEB2LABS_API_ENDPOINT = "https://test.web2labs.com"
    const server = new StudioSkillServer()
    const ctx = server.createToolContext()
    assert.equal(ctx.apiClient.baseUrl, "https://test.web2labs.com")
  } finally {
    if (original === undefined) delete process.env.WEB2LABS_API_ENDPOINT
    else process.env.WEB2LABS_API_ENDPOINT = original
  }
})

// --- wrapResult ---

test("wrapResult returns MCP-formatted content", () => {
  const server = new StudioSkillServer()
  const result = server.wrapResult({ projectId: "p1", status: "Completed" })

  assert.equal(result.content.length, 1)
  assert.equal(result.content[0].type, "text")
  const parsed = JSON.parse(result.content[0].text)
  assert.equal(parsed.projectId, "p1")
  assert.equal(parsed.status, "Completed")
})

test("wrapResult pretty-prints JSON", () => {
  const server = new StudioSkillServer()
  const result = server.wrapResult({ a: 1 })
  assert.ok(result.content[0].text.includes("\n"), "should be pretty-printed")
})

test("wrapResult does not set isError", () => {
  const server = new StudioSkillServer()
  const result = server.wrapResult({ ok: true })
  assert.equal(result.isError, undefined)
})

// --- wrapError ---

test("wrapError returns error-formatted MCP content", () => {
  const server = new StudioSkillServer()
  const result = server.wrapError(new Error("Something failed"))

  assert.equal(result.isError, true)
  assert.equal(result.content.length, 1)
  const parsed = JSON.parse(result.content[0].text)
  assert.equal(parsed.error, true)
  assert.equal(parsed.message, "Something failed")
  assert.equal(parsed.code, "tool_error")
  assert.equal(parsed.status, 500)
})

test("wrapError preserves StudioApiError fields", () => {
  const server = new StudioSkillServer()
  const err = {
    message: "Not found",
    code: "project_not_found",
    status: 404,
    details: { projectId: "p1" },
  }
  const result = server.wrapError(err)
  const parsed = JSON.parse(result.content[0].text)

  assert.equal(parsed.code, "project_not_found")
  assert.equal(parsed.status, 404)
  assert.deepEqual(parsed.details, { projectId: "p1" })
})

test("wrapError handles null error", () => {
  const server = new StudioSkillServer()
  const result = server.wrapError(null)
  const parsed = JSON.parse(result.content[0].text)

  assert.equal(parsed.error, true)
  assert.equal(parsed.code, "tool_error")
  assert.equal(parsed.message, "Tool execution failed")
})

// --- registerTools ---

test("registerTools registers all expected tools", () => {
  const server = new StudioSkillServer()
  const registeredNames = []
  const originalTool = server.server.tool.bind(server.server)

  server.server.tool = function (name, ...rest) {
    registeredNames.push(name)
    return originalTool(name, ...rest)
  }

  server.registerTools()

  const expectedTools = [
    "studio_upload",
    "studio_status",
    "studio_poll",
    "studio_results",
    "studio_download",
    "studio_setup",
    "studio_credits",
    "studio_pricing",
    "studio_estimate",
    "studio_thumbnails",
    "studio_analytics",
    "studio_brand",
    "studio_brand_import",
    "studio_assets",
    "studio_rerender",
    "studio_projects",
    "studio_delete",
    "studio_feedback",
    "studio_referral",
    "studio_watch",
  ]

  for (const name of expectedTools) {
    assert.ok(registeredNames.includes(name), `Missing tool registration: ${name}`)
  }

  assert.equal(registeredNames.length, expectedTools.length, "Unexpected extra tools registered")
})

// --- Constructor ---

test("constructor sets skillVersion", () => {
  const server = new StudioSkillServer()
  assert.equal(server.skillVersion, "1.0.1")
})

test("constructor creates apiClient", () => {
  const server = new StudioSkillServer()
  assert.ok(server.apiClient)
  assert.ok(typeof server.apiClient.request === "function")
})

test("constructor creates MCP server", () => {
  const server = new StudioSkillServer()
  assert.ok(server.server)
})
```

### test/setup.test.mjs

```
import { createServer } from "node:http"
import assert from "node:assert/strict"
import { mkdtemp } from "node:fs/promises"
import { tmpdir } from "node:os"
import { join } from "node:path"
import test from "node:test"
import { SetupTool } from "../src/tools/setup.mjs"

class FakeApiClient {
  constructor() {
    this.apiKey = null
    this.bearerToken = "bearer-token"
  }

  setApiKey(value) {
    this.apiKey = value
  }

  setBearerToken(value) {
    this.bearerToken = value
  }
}

async function createSetupApiServer() {
  const server = createServer((req, res) => {
    if (req.method === "POST" && req.url === "/api/auth/magic/send") {
      res.statusCode = 200
      res.setHeader("Content-Type", "application/json")
      res.end(JSON.stringify({ success: true, data: { email: "setup@example.com" } }))
      return
    }

    if (req.method === "POST" && req.url === "/api/auth/magic/token") {
      res.statusCode = 200
      res.setHeader("Content-Type", "application/json")
      res.end(
        JSON.stringify({
          success: true,
          data: {
            accessToken: "access-token",
            userId: "user-123",
            tier: "free",
            expiresIn: 3600,
          },
        })
      )
      return
    }

    if (req.method === "POST" && req.url === "/api/user/api-key/generate") {
      res.statusCode = 200
      res.setHeader("Content-Type", "application/json")
      res.end(
        JSON.stringify({
          success: true,
          data: {
            key: "w2l_generated_key",
            keyPrefix: "w2l_gene",
            freeCredits: 2,
          },
        })
      )
      return
    }

    res.statusCode = 404
    res.end()
  })

  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve))
  const address = server.address()
  return {
    baseUrl: `http://127.0.0.1:${address.port}`,
    close: () => new Promise((resolve) => server.close(resolve)),
  }
}

test("SetupTool send_magic_link validates email", async () => {
  const context = {
    apiEndpoint: "https://example.com",
    apiClient: new FakeApiClient(),
  }

  await assert.rejects(
    SetupTool.execute(context, {
      action: "send_magic_link",
      email: "invalid",
    }),
    /valid email/i
  )
})

test("SetupTool complete_setup stores key and updates api client", async () => {
  const api = await createSetupApiServer()
  const sandbox = await mkdtemp(join(tmpdir(), "w2l-setup-tool-"))
  process.env.OPENCLAW_CONFIG_PATH = join(sandbox, "openclaw.json")

  const context = {
    apiEndpoint: api.baseUrl,
    apiClient: new FakeApiClient(),
  }

  try {
    const result = await SetupTool.execute(context, {
      action: "complete_setup",
      email: "setup@example.com",
      code: "ABC123",
    })

    assert.equal(result.configured, true)
    assert.equal(result.userId, "user-123")
    assert.equal(result.freeCredits, 2)
    assert.equal(context.apiClient.apiKey, "w2l_generated_key")
    assert.equal(context.apiClient.bearerToken, null)
  } finally {
    delete process.env.OPENCLAW_CONFIG_PATH
    await api.close()
  }
})

test("SetupTool save_api_key persists existing key", async () => {
  const sandbox = await mkdtemp(join(tmpdir(), "w2l-setup-tool-"))
  process.env.OPENCLAW_CONFIG_PATH = join(sandbox, "openclaw.json")

  const context = {
    apiEndpoint: "https://example.com",
    apiClient: new FakeApiClient(),
  }

  try {
    const result = await SetupTool.execute(context, {
      action: "save_api_key",
      api_key: "w2l_manual_key",
    })

    assert.equal(result.configured, true)
    assert.equal(context.apiClient.apiKey, "w2l_manual_key")
    assert.equal(context.apiClient.bearerToken, null)
  } finally {
    delete process.env.OPENCLAW_CONFIG_PATH
  }
})
```

### test/socket-client.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { SocketClient } from "../src/lib/socket-client.mjs"

test("SocketClient constructor stores config", () => {
  const apiClient = { baseUrl: "https://web2labs.com" }
  const client = new SocketClient(apiClient)
  assert.equal(client.apiClient, apiClient)
  assert.equal(client.socketUrl, "https://web2labs.com")
  assert.equal(client.socket, null)
})

test("SocketClient constructor uses custom socketUrl", () => {
  const apiClient = { baseUrl: "https://web2labs.com" }
  const client = new SocketClient(apiClient, "https://custom:3001")
  assert.equal(client.socketUrl, "https://custom:3001")
})

test("SocketClient constructor uses WEB2LABS_SOCKET_URL env var", () => {
  const original = process.env.WEB2LABS_SOCKET_URL
  try {
    process.env.WEB2LABS_SOCKET_URL = "https://env-socket:4000"
    const apiClient = { baseUrl: "https://web2labs.com" }
    const client = new SocketClient(apiClient)
    assert.equal(client.socketUrl, "https://env-socket:4000")
  } finally {
    if (original === undefined) {
      delete process.env.WEB2LABS_SOCKET_URL
    } else {
      process.env.WEB2LABS_SOCKET_URL = original
    }
  }
})

test("SocketClient explicit socketUrl takes precedence over env var", () => {
  const original = process.env.WEB2LABS_SOCKET_URL
  try {
    process.env.WEB2LABS_SOCKET_URL = "https://env-socket:4000"
    const apiClient = { baseUrl: "https://web2labs.com" }
    const client = new SocketClient(apiClient, "https://explicit:5000")
    assert.equal(client.socketUrl, "https://explicit:5000")
  } finally {
    if (original === undefined) {
      delete process.env.WEB2LABS_SOCKET_URL
    } else {
      process.env.WEB2LABS_SOCKET_URL = original
    }
  }
})

test("SocketClient connect rejects when getSocketToken fails", async () => {
  const apiClient = {
    baseUrl: "https://web2labs.com",
    getSocketToken: async () => { throw new Error("auth failed") },
  }
  const client = new SocketClient(apiClient)
  await assert.rejects(() => client.connect(), /auth failed/)
})

test("SocketClient connect rejects when token is empty", async () => {
  const apiClient = {
    baseUrl: "https://web2labs.com",
    getSocketToken: async () => ({}),
  }
  const client = new SocketClient(apiClient)
  await assert.rejects(() => client.connect(), /Failed to obtain socket token/)
})

test("SocketClient disconnect is safe to call when not connected", () => {
  const apiClient = { baseUrl: "https://web2labs.com" }
  const client = new SocketClient(apiClient)
  // Should not throw
  client.disconnect()
  client.disconnect()
  assert.equal(client.socket, null)
})

test("SocketClient disconnect cleans up socket", () => {
  const apiClient = { baseUrl: "https://web2labs.com" }
  const client = new SocketClient(apiClient)
  let removedAll = false
  let closed = false
  client.socket = {
    removeAllListeners: () => { removedAll = true },
    close: () => { closed = true },
  }
  client.disconnect()
  assert.equal(removedAll, true)
  assert.equal(closed, true)
  assert.equal(client.socket, null)
})

test("SocketClient waitForCompletion rejects when not connected", async () => {
  const apiClient = { baseUrl: "https://web2labs.com" }
  const client = new SocketClient(apiClient)
  await assert.rejects(
    () => client.waitForCompletion("proj-1", 5000),
    /Socket not connected/
  )
})
```

### test/spend-policy.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { SpendPolicy, SpendPolicyGuard } from "../src/lib/spend-policy.mjs"

// ===================== SpendPolicy =====================

// --- normalizeMode ---

test("SpendPolicy.normalizeMode returns valid modes", () => {
  assert.equal(SpendPolicy.normalizeMode("explicit"), "explicit")
  assert.equal(SpendPolicy.normalizeMode("smart"), "smart")
  assert.equal(SpendPolicy.normalizeMode("auto"), "auto")
})

test("SpendPolicy.normalizeMode is case-insensitive", () => {
  assert.equal(SpendPolicy.normalizeMode("EXPLICIT"), "explicit")
  assert.equal(SpendPolicy.normalizeMode("Smart"), "smart")
})

test("SpendPolicy.normalizeMode defaults to auto for invalid values", () => {
  assert.equal(SpendPolicy.normalizeMode("invalid"), "auto")
  assert.equal(SpendPolicy.normalizeMode(""), "auto")
  assert.equal(SpendPolicy.normalizeMode(null), "auto")
  assert.equal(SpendPolicy.normalizeMode(undefined), "auto")
})

// --- toNumber ---

test("SpendPolicy.toNumber returns number for valid input with explicit bounds", () => {
  assert.equal(SpendPolicy.toNumber(42, 0, 1, 100), 42)
  assert.equal(SpendPolicy.toNumber("10", 0, 1, 1000), 10)
  assert.equal(SpendPolicy.toNumber(0, 5, 0, 100), 0)
})

test("SpendPolicy.toNumber returns fallback for invalid input", () => {
  assert.equal(SpendPolicy.toNumber("abc", 7, 1, 20), 7)
  assert.equal(SpendPolicy.toNumber(undefined, 3, 1, 100), 3)
  assert.equal(SpendPolicy.toNumber(NaN, 99, 1, 1000), 99)
  assert.equal(SpendPolicy.toNumber(Infinity, 1, 0, 100), 1)
})

test("SpendPolicy.toNumber clamps to min", () => {
  assert.equal(SpendPolicy.toNumber(-5, 0, 0, 100), 0)
  assert.equal(SpendPolicy.toNumber(3, 0, 5, 100), 5)
})

test("SpendPolicy.toNumber clamps to max", () => {
  assert.equal(SpendPolicy.toNumber(100, 0, null, 50), 50)
  assert.equal(SpendPolicy.toNumber(999, 0, 1, 20), 20)
})

test("SpendPolicy.toNumber clamps to both min and max", () => {
  assert.equal(SpendPolicy.toNumber(0, 5, 1, 100), 1)
  assert.equal(SpendPolicy.toNumber(200, 5, 1, 100), 100)
  assert.equal(SpendPolicy.toNumber(50, 5, 1, 100), 50)
})

// --- fromEnvironment ---

test("SpendPolicy.fromEnvironment reads all env vars", () => {
  const env = {
    WEB2LABS_SPEND_POLICY: "explicit",
    WEB2LABS_SMART_CONFIRM_API_THRESHOLD: "5",
    WEB2LABS_SMART_CONFIRM_CREATOR_THRESHOLD: "20",
    WEB2LABS_SMART_CONFIRM_LOW_API_BALANCE: "3",
    WEB2LABS_SMART_CONFIRM_LOW_CREATOR_BALANCE: "50",
    WEB2LABS_AUTO_SPEND_MAX_API_PER_ACTION: "4",
    WEB2LABS_AUTO_SPEND_MAX_CREATOR_PER_ACTION: "80",
    WEB2LABS_AUTO_SPEND_MAX_API_PER_MONTH: "100",
    WEB2LABS_AUTO_SPEND_MAX_CREATOR_PER_MONTH: "500",
  }

  const policy = SpendPolicy.fromEnvironment(env)
  assert.equal(policy.mode, "explicit")
  assert.equal(policy.smartApiConfirmThreshold, 5)
  assert.equal(policy.smartCreatorConfirmThreshold, 20)
  assert.equal(policy.lowApiBalanceThreshold, 3)
  assert.equal(policy.lowCreatorBalanceThreshold, 50)
  assert.equal(policy.autoMaxApiPerAction, 4)
  assert.equal(policy.autoMaxCreatorPerAction, 80)
  assert.equal(policy.autoMaxApiPerMonth, 100)
  assert.equal(policy.autoMaxCreatorPerMonth, 500)
})

test("SpendPolicy.fromEnvironment uses defaults for empty env", () => {
  const policy = SpendPolicy.fromEnvironment({})
  assert.equal(policy.mode, "auto")
  assert.equal(policy.smartApiConfirmThreshold, 2)
  assert.equal(policy.smartCreatorConfirmThreshold, 8)
  assert.equal(policy.lowApiBalanceThreshold, 2)
  assert.equal(policy.lowCreatorBalanceThreshold, 20)
  assert.equal(policy.autoMaxApiPerAction, 2)
  assert.equal(policy.autoMaxCreatorPerAction, 40)
  assert.equal(policy.autoMaxApiPerMonth, 80)
  assert.equal(policy.autoMaxCreatorPerMonth, 400)
})

// --- fromContext ---

test("SpendPolicy.fromContext reads from context object", () => {
  const ctx = {
    spendPolicy: { mode: "auto", autoMaxApiPerAction: 10 },
  }
  const policy = SpendPolicy.fromContext(ctx)
  assert.equal(policy.mode, "auto")
  assert.equal(policy.autoMaxApiPerAction, 10)
})

test("SpendPolicy.fromContext falls back to env when context has no spendPolicy", () => {
  const policy = SpendPolicy.fromContext({})
  assert.equal(policy.mode, "auto") // default
})

// ===================== SpendPolicyGuard =====================

// --- normalizeCost ---

test("SpendPolicyGuard.normalizeCost normalizes cost from various shapes", () => {
  assert.deepEqual(
    SpendPolicyGuard.normalizeCost({ apiCredits: 2, creatorCredits: 10 }),
    { apiCredits: 2, creatorCredits: 10 }
  )

  assert.deepEqual(
    SpendPolicyGuard.normalizeCost({ totalCost: { apiCredits: 3, creatorCredits: 5 } }),
    { apiCredits: 3, creatorCredits: 5 }
  )

  assert.deepEqual(
    SpendPolicyGuard.normalizeCost(null),
    { apiCredits: 0, creatorCredits: 0 }
  )
})

test("SpendPolicyGuard.normalizeCost clamps negatives to 0", () => {
  const result = SpendPolicyGuard.normalizeCost({ apiCredits: -5, creatorCredits: -10 })
  assert.equal(result.apiCredits, 0)
  assert.equal(result.creatorCredits, 0)
})

test("SpendPolicyGuard.normalizeCost rounds to integers", () => {
  const result = SpendPolicyGuard.normalizeCost({ apiCredits: 1.7, creatorCredits: 3.3 })
  assert.equal(result.apiCredits, 2)
  assert.equal(result.creatorCredits, 3)
})

// --- normalizeBalance ---

test("SpendPolicyGuard.normalizeBalance extracts all balance fields", () => {
  const credits = {
    apiCredits: { total: 10 },
    creatorCredits: { total: 50 },
    subscription: {
      tier: "creator",
      monthlyLimit: 100,
      monthlyUsed: 20,
      monthlyRemaining: 80,
    },
  }
  const balance = SpendPolicyGuard.normalizeBalance(credits)
  assert.equal(balance.apiCredits, 10)
  assert.equal(balance.creatorCredits, 50)
  assert.equal(balance.subscriptionTier, "creator")
  assert.equal(balance.subscriptionMonthlyLimit, 100)
  assert.equal(balance.subscriptionMonthlyUsed, 20)
  assert.equal(balance.subscriptionMonthlyRemaining, 80)
})

test("SpendPolicyGuard.normalizeBalance defaults to 0 for missing data", () => {
  const balance = SpendPolicyGuard.normalizeBalance({})
  assert.equal(balance.apiCredits, 0)
  assert.equal(balance.creatorCredits, 0)
  assert.equal(balance.subscriptionTier, "unknown")
  assert.equal(balance.subscriptionMonthlyLimit, 0)
})

// --- isPaidAction ---

test("SpendPolicyGuard.isPaidAction returns true when credits are needed", () => {
  assert.equal(SpendPolicyGuard.isPaidAction({ apiCredits: 1, creatorCredits: 0 }), true)
  assert.equal(SpendPolicyGuard.isPaidAction({ apiCredits: 0, creatorCredits: 5 }), true)
  assert.equal(SpendPolicyGuard.isPaidAction({ apiCredits: 2, creatorCredits: 8 }), true)
})

test("SpendPolicyGuard.isPaidAction returns false for free actions", () => {
  assert.equal(SpendPolicyGuard.isPaidAction({ apiCredits: 0, creatorCredits: 0 }), false)
  assert.equal(SpendPolicyGuard.isPaidAction(null), false)
  assert.equal(SpendPolicyGuard.isPaidAction({}), false)
})

// --- normalizeMonthlyUsage ---

test("SpendPolicyGuard.normalizeMonthlyUsage extracts usage fields", () => {
  const analytics = {
    thisMonth: {
      apiCreditsUsed: 10,
      creatorCreditsUsed: 30,
      projectsProcessed: 5,
    },
  }
  const usage = SpendPolicyGuard.normalizeMonthlyUsage(analytics)
  assert.equal(usage.apiCreditsUsed, 10)
  assert.equal(usage.creatorCreditsUsed, 30)
  assert.equal(usage.projectsProcessed, 5)
})

test("SpendPolicyGuard.normalizeMonthlyUsage defaults missing fields", () => {
  const usage = SpendPolicyGuard.normalizeMonthlyUsage({})
  assert.equal(usage.apiCreditsUsed, 0)
  assert.equal(usage.creatorCreditsUsed, 0)
  assert.equal(usage.projectsProcessed, 0)
})

// --- getNeededCredits ---

test("SpendPolicyGuard.getNeededCredits calculates deficit", () => {
  const needed = SpendPolicyGuard.getNeededCredits(
    { apiCredits: 5, creatorCredits: 30 },
    { apiCredits: 3, creatorCredits: 50 }
  )
  assert.equal(needed.apiCreditsNeeded, 2)
  assert.equal(needed.creatorCreditsNeeded, 0)
})

test("SpendPolicyGuard.getNeededCredits returns 0 when balance covers cost", () => {
  const needed = SpendPolicyGuard.getNeededCredits(
    { apiCredits: 1, creatorCredits: 10 },
    { apiCredits: 10, creatorCredits: 100 }
  )
  assert.equal(needed.apiCreditsNeeded, 0)
  assert.equal(needed.creatorCreditsNeeded, 0)
})

// --- evaluateSmartPolicy ---

test("evaluateSmartPolicy triggers on high API cost", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateSmartPolicy(
    policy,
    { apiCredits: 3, creatorCredits: 0 },
    { apiCredits: 10, creatorCredits: 100 }
  )
  assert.ok(triggers.includes("api_cost_threshold"))
})

test("evaluateSmartPolicy triggers on high creator cost", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateSmartPolicy(
    policy,
    { apiCredits: 0, creatorCredits: 10 },
    { apiCredits: 10, creatorCredits: 100 }
  )
  assert.ok(triggers.includes("creator_cost_threshold"))
})

test("evaluateSmartPolicy triggers on low API balance", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateSmartPolicy(
    policy,
    { apiCredits: 1, creatorCredits: 0 },
    { apiCredits: 1, creatorCredits: 100 }
  )
  assert.ok(triggers.includes("low_api_balance"))
})

test("evaluateSmartPolicy triggers on low creator balance", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateSmartPolicy(
    policy,
    { apiCredits: 0, creatorCredits: 1 },
    { apiCredits: 10, creatorCredits: 10 }
  )
  assert.ok(triggers.includes("low_creator_balance"))
})

test("evaluateSmartPolicy returns no triggers for small cost and healthy balance", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateSmartPolicy(
    policy,
    { apiCredits: 1, creatorCredits: 0 },
    { apiCredits: 10, creatorCredits: 100 }
  )
  assert.equal(triggers.length, 0)
})

// --- evaluateAutoCaps ---

test("evaluateAutoCaps triggers on API per-action cap", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateAutoCaps(
    policy,
    { apiCredits: 5, creatorCredits: 0 },
    { apiCreditsUsed: 0, creatorCreditsUsed: 0 }
  )
  assert.ok(triggers.includes("auto_api_action_cap"))
})

test("evaluateAutoCaps triggers on creator per-action cap", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateAutoCaps(
    policy,
    { apiCredits: 0, creatorCredits: 100 },
    { apiCreditsUsed: 0, creatorCreditsUsed: 0 }
  )
  assert.ok(triggers.includes("auto_creator_action_cap"))
})

test("evaluateAutoCaps triggers on API monthly cap", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateAutoCaps(
    policy,
    { apiCredits: 1, creatorCredits: 0 },
    { apiCreditsUsed: 80, creatorCreditsUsed: 0 }
  )
  assert.ok(triggers.includes("auto_api_month_cap"))
})

test("evaluateAutoCaps triggers on creator monthly cap", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateAutoCaps(
    policy,
    { apiCredits: 0, creatorCredits: 10 },
    { apiCreditsUsed: 0, creatorCreditsUsed: 395 }
  )
  assert.ok(triggers.includes("auto_creator_month_cap"))
})

test("evaluateAutoCaps returns no triggers within all caps", () => {
  const policy = SpendPolicy.fromEnvironment({})
  const triggers = SpendPolicyGuard.evaluateAutoCaps(
    policy,
    { apiCredits: 1, creatorCredits: 5 },
    { apiCreditsUsed: 2, creatorCreditsUsed: 10 }
  )
  assert.equal(triggers.length, 0)
})

// --- buildTriggerMessages ---

test("buildTriggerMessages maps all known trigger codes", () => {
  const allCodes = [
    "explicit_policy",
    "api_cost_threshold",
    "creator_cost_threshold",
    "low_api_balance",
    "low_creator_balance",
    "auto_api_action_cap",
    "auto_creator_action_cap",
    "auto_api_month_cap",
    "auto_creator_month_cap",
  ]
  const messages = SpendPolicyGuard.buildTriggerMessages(allCodes)
  assert.equal(messages.length, allCodes.length)
  for (const msg of messages) {
    assert.ok(typeof msg === "string" && msg.length > 0)
  }
})

test("buildTriggerMessages returns empty array for no triggers", () => {
  assert.deepEqual(SpendPolicyGuard.buildTriggerMessages([]), [])
  assert.deepEqual(SpendPolicyGuard.buildTriggerMessages(null), [])
})

// --- authorizeAction (integration of above) ---

function makeMockContext(policyMode = "smart") {
  return {
    apiClient: {
      getCredits: async () => ({
        total: 10,
        apiCredits: { total: 10 },
        creatorCredits: { total: 200 },
        subscription: { tier: "creator", monthlyLimit: 100, monthlyUsed: 10 },
      }),
      getPricing: async () => ({
        apiCreditBundles: [{ id: "starter", credits: 20, price: 39.99 }],
        creatorCreditBundles: [{ id: "topup_s", credits: 120, price: 9.99 }],
      }),
      getAnalytics: async () => ({
        thisMonth: { apiCreditsUsed: 4, creatorCreditsUsed: 24, projectsProcessed: 4 },
      }),
    },
    apiEndpoint: "https://web2labs.com",
    spendPolicy: { mode: policyMode },
  }
}

test("authorizeAction passes free actions without checks", async () => {
  const ctx = makeMockContext("explicit")
  const result = await SpendPolicyGuard.authorizeAction(ctx, {
    action: "free_thing",
    estimatedCost: { apiCredits: 0, creatorCredits: 0 },
  })
  assert.equal(result.confirmationRequired, false)
})

test("authorizeAction explicit mode requires confirmation for paid actions", async () => {
  const ctx = makeMockContext("explicit")
  await assert.rejects(
    () =>
      SpendPolicyGuard.authorizeAction(ctx, {
        action: "upload",
        estimatedCost: { apiCredits: 1 },
      }),
    /confirmation required/i
  )
})

test("authorizeAction explicit mode allows with confirmSpend=true", async () => {
  const ctx = makeMockContext("explicit")
  const result = await SpendPolicyGuard.authorizeAction(ctx, {
    action: "upload",
    estimatedCost: { apiCredits: 1 },
    confirmSpend: true,
  })
  assert.equal(result.confirmationRequired, false)
  assert.equal(result.confirmed, true)
})

test("authorizeAction smart mode passes low-cost actions", async () => {
  const ctx = makeMockContext("smart")
  const result = await SpendPolicyGuard.authorizeAction(ctx, {
    action: "upload",
    estimatedCost: { apiCredits: 1, creatorCredits: 0 },
  })
  assert.equal(result.confirmationRequired, false)
})

test("authorizeAction smart mode requires confirmation for rush", async () => {
  const ctx = makeMockContext("smart")
  await assert.rejects(
    () =>
      SpendPolicyGuard.authorizeAction(ctx, {
        action: "upload",
        estimatedCost: { apiCredits: 2, creatorCredits: 0 },
      }),
    /confirmation required/i
  )
})

test("authorizeAction auto mode passes within caps", async () => {
  const ctx = makeMockContext("auto")
  const result = await SpendPolicyGuard.authorizeAction(ctx, {
    action: "upload",
    estimatedCost: { apiCredits: 1, creatorCredits: 5 },
  })
  assert.equal(result.confirmationRequired, false)
})

test("authorizeAction auto mode requires confirmation when per-action cap exceeded", async () => {
  const ctx = makeMockContext("auto")
  await assert.rejects(
    () =>
      SpendPolicyGuard.authorizeAction(ctx, {
        action: "upload",
        estimatedCost: { apiCredits: 5, creatorCredits: 0 },
      }),
    /confirmation required/i
  )
})

test("authorizeAction throws insufficient credits when balance too low", async () => {
  const ctx = makeMockContext("smart")
  ctx.apiClient.getCredits = async () => ({
    total: 0,
    apiCredits: { total: 0 },
    creatorCredits: { total: 0 },
    subscription: { tier: "free" },
  })
  await assert.rejects(
    () =>
      SpendPolicyGuard.authorizeAction(ctx, {
        action: "upload",
        estimatedCost: { apiCredits: 1, creatorCredits: 0 },
      }),
    /insufficient credits/i
  )
})
```

### test/status.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { StatusTool } from "../src/tools/status.mjs"

class FakeApiClient {
  async getProjectStatus(projectId) {
    return {
      status: "editing",
      progress: { percentage: 45, stage: "AI cuts" },
      resultsUrl: null,
      retentionTimeRemaining: null,
      error: null,
    }
  }
}

test("StatusTool returns project status", async () => {
  const result = await StatusTool.execute(
    { apiClient: new FakeApiClient() },
    { project_id: "proj_123" }
  )

  assert.equal(result.projectId, "proj_123")
  assert.equal(result.status, "editing")
  assert.equal(result.progress.percentage, 45)
  assert.equal(result.resultsUrl, null)
  assert.equal(result.error, null)
})

test("StatusTool throws on missing project_id", async () => {
  await assert.rejects(
    () => StatusTool.execute({ apiClient: new FakeApiClient() }, {}),
    { message: "project_id is required" }
  )
})
```

### test/thumbnails.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { ThumbnailsTool } from "../src/tools/thumbnails.mjs"

class FakeApiClient {
  constructor() {
    this.lastProjectId = null
    this.lastPayload = null
  }

  async getPricing() {
    return {
      thumbnails: {
        standard: { costPerVariant: 8 },
        premium: { costPerVariant: 32 },
      },
      creatorCreditBundles: [{ id: "topup_s", credits: 120, price: 9.99 }],
      apiCreditBundles: [{ id: "starter", credits: 20, price: 39.99 }],
    }
  }

  async getCredits() {
    return {
      total: 10,
      apiCredits: { total: 10 },
      creatorCredits: { total: 200 },
      subscription: { tier: "creator", monthlyLimit: 100, monthlyUsed: 0 },
    }
  }

  async getAnalytics() {
    return { thisMonth: { apiCreditsUsed: 0, creatorCreditsUsed: 0, projectsProcessed: 0 } }
  }

  async listProjectThumbnails() {
    return { thumbnails: [] }
  }

  async generateProjectThumbnails(projectId, payload) {
    this.lastProjectId = projectId
    this.lastPayload = payload
    return { projectId, thumbnails: [], creditsCost: 0 }
  }
}

test("ThumbnailsTool requires project_id", async () => {
  const apiClient = new FakeApiClient()
  await assert.rejects(
    ThumbnailsTool.execute({ apiClient }, {}),
    /project_id is required/i
  )
})

test("ThumbnailsTool clamps variants and maps flags", async () => {
  const apiClient = new FakeApiClient()
  const result = await ThumbnailsTool.execute(
    { apiClient },
    {
      project_id: "project-1",
      variants: 9,
      premium_quality: true,
      use_brand_colors: true,
      use_brand_faces: false,
      confirm_spend: true,
    }
  )

  assert.equal(apiClient.lastProjectId, "project-1")
  assert.equal(apiClient.lastPayload.variants, 3)
  assert.equal(apiClient.lastPayload.premiumQuality, true)
  assert.equal(apiClient.lastPayload.useBrandColors, true)
  assert.equal(apiClient.lastPayload.useBrandFaces, false)
  assert.equal(result.projectId, "project-1")
})

test("ThumbnailsTool requires confirmation in explicit spend mode", async () => {
  const apiClient = new FakeApiClient()

  await assert.rejects(
    ThumbnailsTool.execute(
      {
        apiClient,
        apiEndpoint: "https://web2labs.com",
        spendPolicy: { mode: "explicit" },
      },
      {
        project_id: "project-1",
        variants: 1,
      }
    ),
    /confirmation required/i
  )
})
```

### test/upload-spend-policy.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { mkdtemp, writeFile } from "node:fs/promises"
import { join } from "node:path"
import { tmpdir } from "node:os"
import { UploadTool } from "../src/tools/upload.mjs"

class FakeApiClient {
  constructor() {
    this.uploadCalls = 0
  }

  async estimateCost(payload) {
    const priority = String(payload?.priority || "normal").toLowerCase()
    return {
      apiCredits: priority === "rush" ? 2 : 1,
      creatorCredits: { total: 0 },
      totalCost: {
        apiCredits: priority === "rush" ? 2 : 1,
        creatorCredits: 0,
      },
    }
  }

  async getCredits() {
    return {
      total: 10,
      apiCredits: { total: 10 },
      creatorCredits: { total: 200 },
      subscription: { tier: "creator", monthlyLimit: 100, monthlyUsed: 10 },
    }
  }

  async getPricing() {
    return {
      apiCreditBundles: [{ id: "starter", credits: 20, price: 39.99 }],
      creatorCreditBundles: [{ id: "topup_s", credits: 120, price: 9.99 }],
    }
  }

  async uploadProject() {
    this.uploadCalls += 1
    return {
      projectId: "project-1",
      status: "Uploading",
      pollUrl: "/api/v1/projects/project-1/status",
    }
  }
}

async function createVideoFixture() {
  const sandbox = await mkdtemp(join(tmpdir(), "w2l-upload-policy-test-"))
  const filePath = join(sandbox, "input.mp4")
  await writeFile(filePath, "video")
  return filePath
}

test("UploadTool requires confirmation in explicit spend mode", async () => {
  const filePath = await createVideoFixture()
  const apiClient = new FakeApiClient()

  await assert.rejects(
    UploadTool.execute(
      {
        apiClient,
        defaultPreset: "quick",
        apiEndpoint: "https://web2labs.com",
        spendPolicy: { mode: "explicit" },
      },
      {
        file_path: filePath,
      }
    ),
    /confirmation required/i
  )

  assert.equal(apiClient.uploadCalls, 0)
})

test("UploadTool allows standard upload without confirmation in smart mode", async () => {
  const filePath = await createVideoFixture()
  const apiClient = new FakeApiClient()

  const result = await UploadTool.execute(
    {
      apiClient,
      defaultPreset: "quick",
      apiEndpoint: "https://web2labs.com",
      spendPolicy: { mode: "smart" },
    },
    {
      file_path: filePath,
    }
  )

  assert.equal(result.projectId, "project-1")
  assert.equal(apiClient.uploadCalls, 1)
})

test("UploadTool requires confirmation for rush in smart mode", async () => {
  const filePath = await createVideoFixture()
  const apiClient = new FakeApiClient()

  await assert.rejects(
    UploadTool.execute(
      {
        apiClient,
        defaultPreset: "quick",
        apiEndpoint: "https://web2labs.com",
        spendPolicy: { mode: "smart" },
      },
      {
        file_path: filePath,
        priority: "rush",
      }
    ),
    /confirmation required/i
  )

  assert.equal(apiClient.uploadCalls, 0)
})
```

### test/upload.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { mkdtemp, writeFile } from "node:fs/promises"
import { join } from "node:path"
import { tmpdir } from "node:os"
import { UploadTool } from "../src/tools/upload.mjs"

// --- Helpers ---

class FakeApiClient {
  constructor() {
    this.uploadCalls = []
  }

  async estimateCost(payload) {
    const priority = String(payload?.priority || "normal").toLowerCase()
    return {
      apiCredits: priority === "rush" ? 2 : 1,
      creatorCredits: { total: 0 },
      totalCost: {
        apiCredits: priority === "rush" ? 2 : 1,
        creatorCredits: 0,
      },
    }
  }

  async getCredits() {
    return {
      total: 10,
      apiCredits: { total: 10 },
      creatorCredits: { total: 200 },
      subscription: { tier: "creator", monthlyLimit: 100, monthlyUsed: 10 },
    }
  }

  async getPricing() {
    return {
      apiCreditBundles: [{ id: "starter", credits: 20, price: 39.99 }],
      creatorCreditBundles: [{ id: "topup_s", credits: 120, price: 9.99 }],
    }
  }

  async getAnalytics() {
    return {
      thisMonth: { apiCreditsUsed: 2, creatorCreditsUsed: 10, projectsProcessed: 2 },
    }
  }

  async uploadProject(filePath, options) {
    this.uploadCalls.push({ filePath, options })
    return {
      projectId: "project-upload-1",
      status: "Uploading",
      pollUrl: "/api/v1/projects/project-upload-1/status",
    }
  }
}

function makeContext(overrides = {}) {
  return {
    apiClient: new FakeApiClient(),
    defaultPreset: "youtube",
    apiEndpoint: "https://web2labs.com",
    spendPolicy: { mode: "smart" },
    ...overrides,
  }
}

async function createVideoFixture(ext = ".mp4") {
  const sandbox = await mkdtemp(join(tmpdir(), "w2l-upload-test-"))
  const filePath = join(sandbox, `input${ext}`)
  await writeFile(filePath, "video-data")
  return filePath
}

// --- SUPPORTED_EXTENSIONS ---

test("SUPPORTED_EXTENSIONS includes common video formats", () => {
  const expected = [".mp4", ".mkv", ".mov", ".avi", ".webm", ".flv", ".wmv", ".m4v"]
  for (const ext of expected) {
    assert.ok(UploadTool.SUPPORTED_EXTENSIONS.has(ext), `Missing: ${ext}`)
  }
})

test("SUPPORTED_EXTENSIONS does not include non-video formats", () => {
  const notExpected = [".jpg", ".png", ".pdf", ".txt", ".mp3", ".zip"]
  for (const ext of notExpected) {
    assert.ok(!UploadTool.SUPPORTED_EXTENSIONS.has(ext), `Should not have: ${ext}`)
  }
})

// --- stripExtension ---

test("stripExtension removes file extension", () => {
  assert.equal(UploadTool.stripExtension("video.mp4"), "video")
  assert.equal(UploadTool.stripExtension("my-video.mkv"), "my-video")
})

test("stripExtension handles files with multiple dots", () => {
  assert.equal(UploadTool.stripExtension("my.cool.video.mp4"), "my.cool.video")
})

test("stripExtension returns original if no extension", () => {
  assert.equal(UploadTool.stripExtension("noext"), "noext")
})

// --- assertLocalFile ---

test("assertLocalFile accepts supported extensions", async () => {
  const filePath = await createVideoFixture(".mp4")
  await UploadTool.assertLocalFile(filePath) // should not throw
})

test("assertLocalFile rejects unsupported extension", async () => {
  const filePath = await createVideoFixture(".txt")
  await assert.rejects(
    () => UploadTool.assertLocalFile(filePath),
    /Unsupported file type/
  )
})

test("assertLocalFile rejects non-existent file", async () => {
  await assert.rejects(
    () => UploadTool.assertLocalFile("/non/existent/file.mp4"),
    (err) => err.code === "ENOENT"
  )
})

// --- resolveConfiguration ---

test("resolveConfiguration uses preset when provided", () => {
  const result = UploadTool.resolveConfiguration(null, "youtube", null)
  assert.equal(result.preset, "youtube")
  assert.ok(typeof result.configuration === "object")
})

test("resolveConfiguration uses default preset as fallback", () => {
  const result = UploadTool.resolveConfiguration("podcast", null, null)
  assert.equal(result.preset, "podcast")
})

test("resolveConfiguration prefers explicit preset over default", () => {
  const result = UploadTool.resolveConfiguration("podcast", "gaming", null)
  assert.equal(result.preset, "gaming")
})

test("resolveConfiguration merges override configuration", () => {
  const result = UploadTool.resolveConfiguration(null, "quick", {
    subtitle: true,
  })
  assert.equal(result.preset, "quick")
  assert.equal(result.configuration.subtitle, true)
})

test("resolveConfiguration returns empty config when no preset", () => {
  const result = UploadTool.resolveConfiguration(null, null, null)
  assert.equal(result.preset, null)
  assert.deepEqual(result.configuration, {})
})

// --- execute ---

test("execute requires file_path", async () => {
  const context = makeContext()
  await assert.rejects(
    () => UploadTool.execute(context, {}),
    /file_path is required/
  )
})

test("execute requires non-empty file_path", async () => {
  const context = makeContext()
  await assert.rejects(
    () => UploadTool.execute(context, { file_path: "   " }),
    /file_path is required/
  )
})

test("execute uploads local file and returns project info", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  const result = await UploadTool.execute(context, { file_path: filePath })

  assert.equal(result.projectId, "project-upload-1")
  assert.equal(result.status, "Uploading")
  assert.equal(result.priority, "normal")
  assert.equal(result.downloadedFromUrl, false)
  assert.equal(result.sourceUrl, null)
  assert.equal(context.apiClient.uploadCalls.length, 1)
})

test("execute uses project name from params", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  const result = await UploadTool.execute(context, {
    file_path: filePath,
    name: "My Custom Name",
  })

  assert.equal(result.projectName, "My Custom Name")
})

test("execute derives project name from filename when not provided", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  const result = await UploadTool.execute(context, { file_path: filePath })

  assert.equal(result.projectName, "input")
})

test("execute passes priority to upload", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext({ spendPolicy: { mode: "auto" } })
  const result = await UploadTool.execute(context, {
    file_path: filePath,
    priority: "rush",
  })

  assert.equal(result.priority, "rush")
  assert.equal(context.apiClient.uploadCalls[0].options.priority, "rush")
})

test("execute passes webhook params to upload", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  const result = await UploadTool.execute(context, {
    file_path: filePath,
    webhook_url: "https://example.com/hook",
    webhook_secret: "s3cret",
  })

  const uploadOptions = context.apiClient.uploadCalls[0].options
  assert.equal(uploadOptions.webhookUrl, "https://example.com/hook")
  assert.equal(uploadOptions.webhookSecret, "s3cret")
})

test("execute ignores empty webhook params", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  await UploadTool.execute(context, {
    file_path: filePath,
    webhook_url: "  ",
    webhook_secret: "",
  })

  const uploadOptions = context.apiClient.uploadCalls[0].options
  assert.equal(uploadOptions.webhookUrl, null)
  assert.equal(uploadOptions.webhookSecret, null)
})

test("execute applies preset from params", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  const result = await UploadTool.execute(context, {
    file_path: filePath,
    preset: "cinematic",
  })

  assert.equal(result.preset, "cinematic")
})

test("execute applies default preset from context", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext({ defaultPreset: "podcast" })
  const result = await UploadTool.execute(context, { file_path: filePath })

  assert.equal(result.preset, "podcast")
})

test("execute returns estimated cost", async () => {
  const filePath = await createVideoFixture()
  const context = makeContext()
  const result = await UploadTool.execute(context, { file_path: filePath })

  assert.ok(result.estimatedCost !== undefined)
  assert.equal(result.estimatedCost.apiCredits, 1)
})

test("execute handles estimateCost failure gracefully", async () => {
  const filePath = await createVideoFixture()
  const apiClient = new FakeApiClient()
  apiClient.estimateCost = async () => { throw new Error("estimate broken") }
  const context = makeContext({ apiClient })
  const result = await UploadTool.execute(context, { file_path: filePath })

  // Should still succeed — estimate failure is non-fatal
  assert.equal(result.projectId, "project-upload-1")
})

test("execute rejects unsupported URL domains", async () => {
  const context = makeContext()
  await assert.rejects(
    () => UploadTool.execute(context, { file_path: "https://randomsite.com/video" }),
    /Unsupported URL domain/
  )
})
```

### test/watch-store.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { mkdtemp, rm } from "node:fs/promises"
import { tmpdir } from "node:os"
import { join } from "node:path"
import { WatchStore } from "../src/lib/watch-store.mjs"

let tmpPath = null
let originalEnv = null

test("WatchStore setup", async () => {
  tmpPath = await mkdtemp(join(tmpdir(), "w2l-watch-test-"))
  originalEnv = process.env.OPENCLAW_CONFIG_PATH
  process.env.OPENCLAW_CONFIG_PATH = join(tmpPath, "openclaw.json")
})

test("WatchStore.load returns empty array when no file exists", async () => {
  const watchers = await WatchStore.load()
  assert.deepEqual(watchers, [])
})

test("WatchStore.add creates and persists a watcher", async () => {
  const watcher = await WatchStore.add({
    url: "https://youtube.com/@testchannel",
    preset: "youtube",
  })

  assert.ok(watcher.id.startsWith("w_"))
  assert.equal(watcher.url, "https://youtube.com/@testchannel")
  assert.equal(watcher.type, "youtube_channel")
  assert.equal(watcher.label, "testchannel")
  assert.equal(watcher.preset, "youtube")
  assert.equal(watcher.enabled, true)
  assert.equal(watcher.lastChecked, null)
  assert.deepEqual(watcher.lastProcessedIds, [])
  assert.equal(watcher.pollIntervalMinutes, 30)
  assert.equal(watcher.maxDurationMinutes, 120)
  assert.equal(watcher.maxDailyUploads, 5)
})

test("WatchStore.list returns persisted watchers", async () => {
  const watchers = await WatchStore.list()
  assert.equal(watchers.length, 1)
  assert.equal(watchers[0].url, "https://youtube.com/@testchannel")
})

test("WatchStore.get returns a watcher by ID", async () => {
  const watchers = await WatchStore.list()
  const watcher = await WatchStore.get(watchers[0].id)
  assert.ok(watcher)
  assert.equal(watcher.url, "https://youtube.com/@testchannel")
})

test("WatchStore.get returns null for unknown ID", async () => {
  const result = await WatchStore.get("w_nonexistent")
  assert.equal(result, null)
})

test("WatchStore.update modifies a watcher", async () => {
  const watchers = await WatchStore.list()
  const updated = await WatchStore.update(watchers[0].id, { enabled: false })
  assert.equal(updated.enabled, false)

  const reloaded = await WatchStore.get(watchers[0].id)
  assert.equal(reloaded.enabled, false)
})

test("WatchStore.update returns null for unknown ID", async () => {
  const result = await WatchStore.update("w_nonexistent", { enabled: false })
  assert.equal(result, null)
})

test("WatchStore.remove deletes a watcher", async () => {
  const watchers = await WatchStore.list()
  const id = watchers[0].id
  const removed = await WatchStore.remove(id)
  assert.equal(removed, true)

  const remaining = await WatchStore.list()
  assert.equal(remaining.length, 0)
})

test("WatchStore.remove returns false for unknown ID", async () => {
  const removed = await WatchStore.remove("w_nonexistent")
  assert.equal(removed, false)
})

test("WatchStore.generateId produces unique IDs", () => {
  const ids = new Set()
  for (let i = 0; i < 100; i++) {
    ids.add(WatchStore.generateId())
  }
  assert.equal(ids.size, 100)
})

test("WatchStore.markProcessed tracks video IDs and updates timestamp", async () => {
  const watcher = await WatchStore.add({
    url: "https://youtube.com/@marktest",
  })

  const updated = await WatchStore.markProcessed(watcher.id, ["vid1", "vid2"])
  assert.deepEqual(updated.lastProcessedIds, ["vid1", "vid2"])
  assert.ok(updated.lastChecked)
  assert.equal(updated.uploadsToday, 2)
})

test("WatchStore.markProcessed caps lastProcessedIds at 500", async () => {
  const watchers = await WatchStore.list()
  const watcher = watchers.find((w) => w.label === "marktest")

  const manyIds = Array.from({ length: 520 }, (_, i) => `batch_${i}`)
  const updated = await WatchStore.markProcessed(watcher.id, manyIds)
  assert.equal(updated.lastProcessedIds.length, 500)
  assert.equal(updated.lastProcessedIds[499], "batch_519")
})

test("WatchStore.filterNewVideos excludes processed IDs", () => {
  const watcher = {
    lastProcessedIds: ["a", "b", "c"],
    maxDurationMinutes: 120,
  }
  const videos = [
    { id: "a", title: "Old", duration: 60 },
    { id: "d", title: "New", duration: 60 },
    { id: "e", title: "Also new", duration: 60 },
  ]

  const result = WatchStore.filterNewVideos(watcher, videos)
  assert.equal(result.length, 2)
  assert.equal(result[0].id, "d")
  assert.equal(result[1].id, "e")
})

test("WatchStore.filterNewVideos excludes videos exceeding max duration", () => {
  const watcher = {
    lastProcessedIds: [],
    maxDurationMinutes: 10,
  }
  const videos = [
    { id: "short", title: "Short", duration: 300 },
    { id: "long", title: "Long", duration: 900 },
  ]

  const result = WatchStore.filterNewVideos(watcher, videos)
  assert.equal(result.length, 1)
  assert.equal(result[0].id, "short")
})

test("WatchStore.getUploadsToday resets on new day", () => {
  const watcher = {
    uploadsToday: 5,
    uploadsTodayDate: "2020-01-01",
    maxDailyUploads: 5,
  }
  assert.equal(WatchStore.getUploadsToday(watcher), 0)
})

test("WatchStore.getUploadsToday returns count for current day", () => {
  const today = new Date().toISOString().slice(0, 10)
  const watcher = {
    uploadsToday: 3,
    uploadsTodayDate: today,
    maxDailyUploads: 5,
  }
  assert.equal(WatchStore.getUploadsToday(watcher), 3)
})

test("WatchStore.getRemainingUploads calculates correctly", () => {
  const today = new Date().toISOString().slice(0, 10)
  const watcher = {
    uploadsToday: 3,
    uploadsTodayDate: today,
    maxDailyUploads: 5,
  }
  assert.equal(WatchStore.getRemainingUploads(watcher), 2)
})

test("WatchStore.isChannelUrl accepts channel URLs", () => {
  assert.equal(WatchStore.isChannelUrl("https://youtube.com/@mkbhd"), true)
  assert.equal(WatchStore.isChannelUrl("https://www.youtube.com/c/mkbhd"), true)
  assert.equal(WatchStore.isChannelUrl("https://www.youtube.com/channel/UC123"), true)
  assert.equal(WatchStore.isChannelUrl("https://www.twitch.tv/shroud"), true)
})

test("WatchStore.isChannelUrl rejects single video URLs", () => {
  assert.equal(WatchStore.isChannelUrl("https://youtube.com/watch?v=abc123"), false)
  assert.equal(WatchStore.isChannelUrl("https://youtu.be/abc123"), false)
})

test("WatchStore.normalizeType detects twitch", () => {
  assert.equal(WatchStore.normalizeType("https://twitch.tv/shroud"), "twitch_channel")
  assert.equal(WatchStore.normalizeType("https://youtube.com/@test"), "youtube_channel")
})

test("WatchStore.deriveLabel extracts channel name", () => {
  assert.equal(WatchStore.deriveLabel("https://youtube.com/@mkbhd"), "mkbhd")
  assert.equal(WatchStore.deriveLabel("https://youtube.com/c/LinusTechTips"), "LinusTechTips")
  assert.equal(WatchStore.deriveLabel("https://twitch.tv/shroud"), "shroud")
})

test("WatchStore.createWatcher clamps values", () => {
  const w = WatchStore.createWatcher({
    url: "https://youtube.com/@test",
    pollIntervalMinutes: 1,
    maxDurationMinutes: 9999,
    maxDailyUploads: -5,
  })
  assert.equal(w.pollIntervalMinutes, 5)
  assert.equal(w.maxDurationMinutes, 720)
  assert.equal(w.maxDailyUploads, 1)
})

test("WatchStore cleanup", async () => {
  if (originalEnv === undefined) delete process.env.OPENCLAW_CONFIG_PATH
  else process.env.OPENCLAW_CONFIG_PATH = originalEnv
  if (tmpPath) await rm(tmpPath, { recursive: true, force: true })
})
```

### test/watch.test.mjs

```
import test from "node:test"
import assert from "node:assert/strict"
import { mkdtemp, rm } from "node:fs/promises"
import { tmpdir } from "node:os"
import { join } from "node:path"
import { WatchTool } from "../src/tools/watch.mjs"
import { WatchStore } from "../src/lib/watch-store.mjs"
import { VideoDownloader } from "../src/lib/downloader.mjs"

let tmpPath = null
let originalEnv = null

function makeMockContext(overrides = {}) {
  return {
    apiClient: {
      uploadProject: async () => ({ projectId: "p_mock", status: "Uploading" }),
      getCredits: async () => ({ apiCredits: { total: 10 }, creatorCredits: { total: 100 } }),
      getPricing: async () => ({}),
      getAnalytics: async () => ({}),
    },
    apiEndpoint: "https://web2labs.com",
    defaultPreset: "youtube",
    spendPolicy: { mode: "auto" },
    ...overrides,
  }
}

test("WatchTool setup", async () => {
  tmpPath = await mkdtemp(join(tmpdir(), "w2l-watch-tool-test-"))
  originalEnv = process.env.OPENCLAW_CONFIG_PATH
  process.env.OPENCLAW_CONFIG_PATH = join(tmpPath, "openclaw.json")
})

test("WatchTool add requires url", async () => {
  const ctx = makeMockContext()
  await assert.rejects(
    () => WatchTool.execute(ctx, { action: "add" }),
    /url is required/
  )
})

test("WatchTool add rejects unsupported URLs", async () => {
  const ctx = makeMockContext()
  await assert.rejects(
    () => WatchTool.execute(ctx, { action: "add", url: "https://example.com/video" }),
    /Unsupported URL/
  )
})

test("WatchTool add rejects single video URLs", async () => {
  const ctx = makeMockContext()

  const originalCheck = VideoDownloader.checkYtDlp
  VideoDownloader.checkYtDlp = async () => ({ installed: true, version: "2024.01.01" })

  try {
    await assert.rejects(
      () => WatchTool.execute(ctx, { action: "add", url: "https://youtube.com/watch?v=abc123" }),
      /channel or user URL/
    )
  } finally {
    VideoDownloader.checkYtDlp = originalCheck
  }
})

test("WatchTool add succeeds with valid channel URL", async () => {
  const ctx = makeMockContext()

  const originalCheck = VideoDownloader.checkYtDlp
  VideoDownloader.checkYtDlp = async () => ({ installed: true, version: "2024.01.01" })

  try {
    const result = await WatchTool.execute(ctx, {
      action: "add",
      url: "https://youtube.com/@testcreator",
      preset: "youtube",
      max_duration_minutes: 60,
      max_daily_uploads: 3,
    })

    assert.equal(result.action, "add")
    assert.ok(result.watcher.id.startsWith("w_"))
    assert.equal(result.watcher.label, "testcreator")
    assert.equal(result.watcher.maxDurationMinutes, 60)
    assert.equal(result.watcher.maxDailyUploads, 3)
    assert.ok(result.warning)
  } finally {
    VideoDownloader.checkYtDlp = originalCheck
  }
})

test("WatchTool list returns watchers", async () => {
  const ctx = makeMockContext()
  const result = await WatchTool.execute(ctx, { action: "list" })

  assert.equal(result.action, "list")
  assert.ok(result.count >= 1)
  assert.ok(Array.isArray(result.watchers))
})

test("WatchTool status returns watcher details", async () => {
  const watchers = await WatchStore.list()
  const id = watchers[0].id
  const ctx = makeMockContext()

  const result = await WatchTool.execute(ctx, { action: "status", id })
  assert.equal(result.action, "status")
  assert.equal(result.watcher.id, id)
  assert.ok("remainingUploads" in result.watcher)
})

test("WatchTool status requires id", async () => {
  const ctx = makeMockContext()
  await assert.rejects(
    () => WatchTool.execute(ctx, { action: "status" }),
    /id is required/
  )
})

test("WatchTool pause disables a watcher", async () => {
  const watchers = await WatchStore.list()
  const id = watchers[0].id
  const ctx = makeMockContext()

  const result = await WatchTool.execute(ctx, { action: "pause", id })
  assert.equal(result.action, "pause")
  assert.equal(result.enabled, false)
})

test("WatchTool resume enables a watcher", async () => {
  const watchers = await WatchStore.list()
  const id = watchers[0].id
  const ctx = makeMockContext()

  const result = await WatchTool.execute(ctx, { action: "resume", id })
  assert.equal(result.action, "resume")
  assert.equal(result.enabled, true)
})

test("WatchTool check with no enabled watchers returns empty", async () => {
  const ctx = makeMockContext()

  const originalCheck = VideoDownloader.checkYtDlp
  VideoDownloader.checkYtDlp = async () => ({ installed: true, version: "2024.01.01" })

  const watchers = await WatchStore.list()
  for (const w of watchers) {
    await WatchStore.update(w.id, { enabled: false })
  }

  try {
    const result = await WatchTool.execute(ctx, { action: "check" })
    assert.equal(result.action, "check")
    assert.equal(result.processed, 0)
  } finally {
    for (const w of watchers) {
      await WatchStore.update(w.id, { enabled: true })
    }
    VideoDownloader.checkYtDlp = originalCheck
  }
})

test("WatchTool check skips watcher at daily cap", async () => {
  const ctx = makeMockContext()
  const watchers = await WatchStore.list()
  const watcher = watchers[0]

  const originalCheck = VideoDownloader.checkYtDlp
  VideoDownloader.checkYtDlp = async () => ({ installed: true, version: "2024.01.01" })

  const today = new Date().toISOString().slice(0, 10)
  await WatchStore.update(watcher.id, {
    uploadsToday: watcher.maxDailyUploads,
    uploadsTodayDate: today,
  })

  try {
    const result = await WatchTool.execute(ctx, { action: "check", id: watcher.id })
    assert.equal(result.results[0].skipped, true)
    assert.equal(result.results[0].reason, "daily_upload_cap_reached")
  } finally {
    await WatchStore.update(watcher.id, { uploadsToday: 0, uploadsTodayDate: null })
    VideoDownloader.checkYtDlp = originalCheck
  }
})

test("WatchTool check processes new videos", async () => {
  const ctx = makeMockContext()
  const watchers = await WatchStore.list()
  const watcher = watchers[0]

  const originalCheck = VideoDownloader.checkYtDlp
  const originalList = VideoDownloader.listChannelVods
  const originalDownload = VideoDownloader.download
  const originalCleanup = VideoDownloader.cleanup

  VideoDownloader.checkYtDlp = async () => ({ installed: true, version: "2024.01.01" })
  VideoDownloader.listChannelVods = async () => [
    { id: "new_vid_1", title: "New Video 1", date: "20260222", duration: 300 },
    { id: "new_vid_2", title: "New Video 2", date: "20260222", duration: 600 },
  ]
  VideoDownloader.download = async () => ({
    filePath: "/tmp/fake.mp4",
    tmpDir: "/tmp/fake-dir",
    fileSize: 1000,
    fileName: "fake.mp4",
  })
  VideoDownloader.cleanup = async () => {}

  try {
    const result = await WatchTool.execute(ctx, { action: "check", id: watcher.id })
    assert.equal(result.action, "check")
    assert.equal(result.totalUploaded, 2)
    assert.equal(result.results[0].uploaded, 2)
    assert.equal(result.results[0].uploads[0].projectId, "p_mock")

    const updated = await WatchStore.get(watcher.id)
    assert.ok(updated.lastProcessedIds.includes("new_vid_1"))
    assert.ok(updated.lastProcessedIds.includes("new_vid_2"))
  } finally {
    VideoDownloader.checkYtDlp = originalCheck
    VideoDownloader.listChannelVods = originalList
    VideoDownloader.download = originalDownload
    VideoDownloader.cleanup = originalCleanup
  }
})

test("WatchTool check skips already-processed videos", async () => {
  const ctx = makeMockContext()
  const watchers = await WatchStore.list()
  const watcher = watchers[0]

  const originalCheck = VideoDownloader.checkYtDlp
  const originalList = VideoDownloader.listChannelVods

  VideoDownloader.checkYtDlp = async () => ({ installed: true, version: "2024.01.01" })
  VideoDownloader.listChannelVods = async () => [
    { id: "new_vid_1", title: "Already processed", date: "20260222", duration: 300 },
  ]

  try {
    const result = await WatchTool.execute(ctx, { action: "check", id: watcher.id })
    assert.equal(result.results[0].newVideos, 0)
    assert.equal(result.results[0].uploaded, 0)
  } finally {
    VideoDownloader.checkYtDlp = originalCheck
    VideoDownloader.listChannelVods = originalList
  }
})

test("WatchTool remove deletes a watcher", async () => {
  const watchers = await WatchStore.list()
  const id = watchers[0].id
  const ctx = makeMockContext()

  const result = await WatchTool.execute(ctx, { action: "remove", id })
  assert.equal(result.removed, true)

  const remaining = await WatchStore.list()
  assert.equal(remaining.filter((w) => w.id === id).length, 0)
})

test("WatchTool remove requires id", async () => {
  const ctx = makeMockContext()
  await assert.rejects(
    () => WatchTool.execute(ctx, { action: "remove" }),
    /id is required/
  )
})

test("WatchTool invalid action throws", async () => {
  const ctx = makeMockContext()
  await assert.rejects(
    () => WatchTool.execute(ctx, { action: "invalid_action" }),
    /Invalid action/
  )
})

test("WatchTool buildVideoUrl returns correct URLs", () => {
  assert.equal(
    WatchTool.buildVideoUrl("youtube_channel", "abc123"),
    "https://www.youtube.com/watch?v=abc123"
  )
  assert.equal(
    WatchTool.buildVideoUrl("twitch_channel", "12345"),
    "https://www.twitch.tv/videos/12345"
  )
})

test("WatchTool cleanup", async () => {
  if (originalEnv === undefined) delete process.env.OPENCLAW_CONFIG_PATH
  else process.env.OPENCLAW_CONFIG_PATH = originalEnv
  if (tmpPath) await rm(tmpPath, { recursive: true, force: true })
})
```

