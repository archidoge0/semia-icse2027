---
name: homeassistant-assist
description: Control Home Assistant smart home devices using the Assist (Conversation) API. Use this skill when the user wants to control smart home entities - lights, switches, thermostats, covers, vacuums, media players, or any other smart device. Passes natural language directly to Home Assistant's built-in NLU for fast, token-efficient control.
homepage: https://github.com/DevelopmentCats/homeassistant-assist
metadata:
  openclaw:
    emoji: "🏠"
    requires:
      bins: ["curl"]
      env: ["HASS_SERVER", "HASS_TOKEN"]
    primaryEnv: "HASS_TOKEN"
---

# Home Assistant Assist

Control smart home devices by passing natural language to Home Assistant's Assist (Conversation) API. **Fire and forget** — trust Assist to handle intent parsing, entity resolution, and execution.

## When to Use This Skill

Use this skill when the user wants to **control or query any smart home device**. If it's in Home Assistant, Assist can handle it.

## How It Works

Pass the user's request directly to Assist:

```bash
curl -s -X POST "$HASS_SERVER/api/conversation/process" \
  -H "Authorization: Bearer $HASS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"text": "USER REQUEST HERE", "language": "en"}'
```

**Trust Assist.** It handles:
- Intent parsing
- Fuzzy entity name matching
- Area-aware commands
- Execution
- Error responses

## Handling Responses

**Just relay what Assist says.** The `response.speech.plain.speech` field contains the human-readable result.

- `"Turned on the light"` → Success, tell the user
- `"Sorry, I couldn't understand that"` → Assist couldn't parse it
- `"Sorry, there are multiple devices called X"` → Ambiguous name

**Don't over-interpret.** If Assist says it worked, it worked. Trust the response.

## When Assist Returns an Error

Only if Assist returns an error (`response_type: "error"`), you can **suggest HA-side improvements**:

| Error | Suggestion |
|-------|------------|
| `no_intent_match` | "HA didn't recognize that command" |
| `no_valid_targets` | "Try checking the entity name in HA, or add an alias" |
| Multiple devices | "There may be duplicate names — consider adding unique aliases in HA" |

These are **suggestions for improving HA config**, not skill failures. The skill did its job — it passed the request to Assist.

## Setup

Set environment variables in OpenClaw config:

```json
{
  "env": {
    "HASS_SERVER": "https://your-homeassistant-url",
    "HASS_TOKEN": "your-long-lived-access-token"
  }
}
```

Generate a token: Home Assistant → Profile → Long-Lived Access Tokens → Create Token

## API Reference

### Endpoint

```
POST /api/conversation/process
```

**Note:** Use `/api/conversation/process`, NOT `/api/services/conversation/process`.

### Request

```json
{
  "text": "turn on the kitchen lights",
  "language": "en"
}
```

### Response

```json
{
  "response": {
    "speech": {
      "plain": {"speech": "Turned on the light"}
    },
    "response_type": "action_done",
    "data": {
      "success": [{"name": "Kitchen Light", "id": "light.kitchen"}],
      "failed": []
    }
  }
}
```

## Philosophy

- **Trust Assist** — It knows the user's HA setup better than we do
- **Fire and forget** — Pass the request, relay the response
- **Don't troubleshoot** — If something doesn't work, suggest HA config improvements
- **Keep it simple** — One API call, natural language in, natural language out

## Links

- [Home Assistant Conversation API Docs](https://developers.home-assistant.io/docs/intent_conversation_api/)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Home Assistant Assist skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

### Fixed

## [1.1.1] - 2026-02-23

### Added
- CI workflow with markdown linting and link checking

### Changed
- Cleaned up README formatting for a more professional appearance
- Removed emojis from title and section headers
- Improved table clarity: renamed "Traditional" to "Entity Lookup Method"
- Enhanced note prominence: "Note:" → "Important:"
- Consolidated benefits section to reduce redundancy

## [1.1.0] - 2026-02-07

### Added
- Comprehensive README with badges, installation guide, and troubleshooting tips
- Tips for handling entity aliases, automation triggers, and common issues
- ClawHub installation badge and button

### Changed
- Restructured documentation for better readability
- Added comparison table showing token/API efficiency vs traditional approach

## [1.0.1] - 2026-02-07

### Changed
- Simplified skill philosophy: "fire and forget" — trust Assist to handle everything
- Removed over-engineered response parsing guidance
- Errors from Assist are now framed as HA config suggestions, not skill failures
- Streamlined documentation

## [1.0.0] - 2026-02-07

### Added
- Initial release of Home Assistant Assist skill
- Uses Home Assistant Conversation API (`/api/conversation/process`) for natural language control
- Supports any HA-integrated device (not just lights — anything HA exposes)
- Query support with smart response parsing
- Guidance on parsing `data.success[]` for robust answers when `speech` is ambiguous
- Area-aware commands: "turn off the bedroom"
- Token-efficient: passes natural language directly to HA instead of manual entity resolution

### Notes
- Use `/api/conversation/process`, NOT `/api/services/conversation/process` (service endpoint doesn't return full response)
- For queries, parse entity IDs to derive context when friendly names are duplicated

### README.md

# Home Assistant Assist

[![ClawHub](https://img.shields.io/badge/ClawHub-homeassistant--assist-blue?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMnM0LjQ4IDEwIDEwIDEwIDEwLTQuNDggMTAtMTBTMTcuNTIgMiAxMiAyem0wIDE4Yy00LjQxIDAtOC0zLjU5LTgtOHMzLjU5LTggOC04IDggMy41OSA4IDgtMy41OSA4LTggOHoiLz48L3N2Zz4=)](https://clawhub.com/skills/homeassistant-assist)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-purple)](https://github.com/openclaw/openclaw)

An [OpenClaw](https://github.com/openclaw/openclaw) skill for controlling Home Assistant smart home devices using the **Assist (Conversation) API**.

> [!IMPORTANT]
> This is an OpenClaw skill, not a HACS integration. It runs inside OpenClaw and communicates with your Home Assistant instance via its API.

## Why This Skill?

Instead of the AI manually looking up entity IDs and building verbose service calls, this skill passes natural language directly to Home Assistant's built-in NLU.

| Approach | Tokens | API Calls | Reliability |
|----------|--------|-----------|-------------|
| Entity Lookup Method | High | Multiple | Fragile |
| **Assist API** | **Low** | **One** | **Robust** |

**Benefits:**
- Faster — Single API call instead of multiple lookups
- Cheaper — Fewer tokens spent on entity resolution
- More reliable — Home Assistant knows your home better than any AI

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) installed and running
- Home Assistant instance with API access
- A [Long-Lived Access Token](https://developers.home-assistant.io/docs/auth_api/#long-lived-access-token) from Home Assistant

## Installation

### From ClawHub (Recommended)

```bash
clawhub install homeassistant-assist
```

Or ask your OpenClaw agent:

> "Install the homeassistant-assist skill"

### Manual Installation

```bash
git clone https://github.com/DevelopmentCats/homeassistant-assist.git \
  ~/.openclaw/workspace/skills/homeassistant-assist
```

## Configuration

Add the following to your OpenClaw config (`~/.openclaw/openclaw.json`):

```json
{
  "env": {
    "HASS_SERVER": "https://your-homeassistant-url",
    "HASS_TOKEN": "your-long-lived-access-token"
  }
}
```

### Getting Your Token

1. Open Home Assistant
2. Click your profile (bottom left)
3. Scroll to **Long-Lived Access Tokens**
4. Click **Create Token**
5. Give it a name (e.g., "OpenClaw")
6. Copy the token immediately (it won't be shown again!)

Then restart OpenClaw:

```bash
openclaw gateway restart
```

## Usage

Just talk naturally to your OpenClaw agent:

```
"Turn off the kitchen lights"
"Set the thermostat to 72"
"What's the temperature in the living room?"
"Close the garage door"
"Turn on the bedroom fan"
"Is the front door locked?"
```

The AI passes your request to Home Assistant's Assist API, which handles:
- Intent parsing
- Fuzzy entity name matching
- Area-aware commands
- Execution

## Tips & Troubleshooting

### Entity Names
Home Assistant's Assist uses **friendly names**. If "bedroom light" doesn't work but "bedroom lamp" does, that's the entity's friendly name in HA. You can:
- Add aliases in Home Assistant (Settings → Devices → Entity → Edit → Aliases)
- Use the exact friendly name shown in HA

### Automations
Assist can **enable/disable** automations but cannot **trigger** them directly. Workaround:
1. Create an automation in HA with a **sentence trigger** (e.g., "cycle the robot vacuum")
2. Have the automation call whatever service you need
3. Now you can say that phrase to Assist!

### "Sorry, I couldn't understand that"
- Try rephrasing with simpler language
- Check if the device exists and is named as expected
- Make sure the Assist pipeline is working in HA (Settings → Voice Assistants)

### Multiple Devices with Same Name
If Assist says "there are multiple devices called X", add unique aliases to your entities in Home Assistant.

## Links

- **ClawHub:** [clawhub.com/skills/homeassistant-assist](https://clawhub.com/skills/homeassistant-assist)
- **GitHub:** [github.com/DevelopmentCats/homeassistant-assist](https://github.com/DevelopmentCats/homeassistant-assist)
- **OpenClaw:** [github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)
- **HA Conversation API Docs:** [developers.home-assistant.io](https://developers.home-assistant.io/docs/intent_conversation_api/)

## License

MIT © [DevelopmentCats](https://github.com/DevelopmentCats)

---

<p align="center">
  <a href="https://clawhub.com/skills/homeassistant-assist">
    <img src="https://img.shields.io/badge/Install%20with-ClawHub-blue?style=for-the-badge" alt="Install with ClawHub">
  </a>
</p>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "developmentcats",
  "slug": "homeassistant-assist",
  "displayName": "Home Assistant Assist",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771869311671,
    "commit": "https://github.com/openclaw/skills/commit/bcb681675f7e4964d4fed8dc89f75554b1a64a93"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770492050767,
      "commit": "https://github.com/openclaw/skills/commit/26e3094f136005de1aaf29faa2b59f559fb02654"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770438779477,
      "commit": "https://github.com/openclaw/skills/commit/c874f766b1f444c6c86a9d287702b7ad0ba02da0"
    }
  ]
}
```

