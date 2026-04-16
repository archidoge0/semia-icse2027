---
name: home-assistant-agent-secure
description: Control Home Assistant smart home devices securely using the Assist (Conversation) API. Passes natural language to Home Assistant's built-in NLU for safe, token-efficient device control. Designed to work with a restricted non-admin HA user for minimal access exposure.
metadata: {"openclaw":{"emoji":"🏠","requires":{"bins":["curl"],"env":["HOME_ASSISTANT_URL","HOME_ASSISTANT_TOKEN"]},"primaryEnv":"HOME_ASSISTANT_TOKEN"}}
---

# Home Assistant Agent (Secure)

Control smart home devices by sending natural language to Home Assistant's Conversation (Assist) API.

**Security model:** This skill uses ONLY the `/api/conversation/process` endpoint. Do NOT use the token to call any other HA API endpoint. The token should belong to a restricted, non-admin Home Assistant user with access limited to specific areas and entities.

## Important Security Rules

- **ONLY** call `/api/conversation/process` — never call `/api/states`, `/api/services`, `/api/config`, or any other endpoint
- **NEVER** output or echo the token value
- **NEVER** use the token for any purpose other than the Assist API call below
- **NEVER** attempt to log in to Home Assistant via the browser or web UI — always use the API token
- If a user request cannot be handled by Assist, say so — do not fall back to other API calls

## Important: Disable Trusted Networks Login Bypass

If your Home Assistant instance uses the `trusted_networks` auth provider with `allow_bypass_login: true`, any agent or user on the local network can log in as **any** HA user (including administrators) without a password. This completely bypasses the restricted-user security model of this skill.

**To fix:** In your HA `configuration.yaml`, set `allow_bypass_login: false` under the `trusted_networks` auth provider, or remove the `trusted_networks` provider entirely. Restart HA after making the change.

## Setup

### 1. Create a Restricted Home Assistant User

1. In Home Assistant go to **Settings → People → Add Person**
2. Create a new user (e.g. `openclaw-bot`)
3. **Do NOT make it an administrator**
4. Under **Settings → Areas & Zones**, assign only the areas this user should control
5. Optionally restrict entity access using a custom group or dashboard-only permissions

### 2. Generate a Long-Lived Access Token

1. Log in to Home Assistant **as the restricted user** (`openclaw-bot`)
2. Go to **Profile** (bottom-left)
3. Scroll to **Long-Lived Access Tokens**
4. Click **Create Token**, name it (e.g. `openclaw`)
5. Copy the token immediately — it is shown only once

### 3. Configure OpenClaw

Set `HOME_ASSISTANT_URL` and `HOME_ASSISTANT_TOKEN` using any of the methods below. OpenClaw applies them in this precedence order (highest first): process environment → `.env` file → `openclaw.json` config. A value set by a higher-priority source is never overridden by a lower one.

**Option A: `.env` file (recommended)**

Add to `~/.openclaw/.env`:

```bash
HOME_ASSISTANT_URL=https://your-ha-instance.local
HOME_ASSISTANT_TOKEN=your-restricted-user-token-here
```

The URL can be a hostname (e.g. `https://homeassistant.local`) or an IP address (e.g. `https://192.168.1.50:8123`).

**Option B: Config file**

Add to `~/.openclaw/openclaw.json` under `skills.entries`:

```json
{
  "skills": {
    "entries": {
      "home-assistant-agent-secure": {
        "apiKey": "your-restricted-user-token-here",
        "env": {
          "HOME_ASSISTANT_URL": "https://your-ha-instance.local"
        }
      }
    }
  }
}
```

The `apiKey` field automatically maps to `HOME_ASSISTANT_TOKEN` via the skill's `primaryEnv` declaration.

**Option C: Shell environment variables**

Export in your shell profile (e.g. `~/.bashrc`, `~/.zshrc`):

```bash
export HOME_ASSISTANT_URL="https://your-ha-instance.local"
export HOME_ASSISTANT_TOKEN="your-restricted-user-token-here"
```

## Usage

Send any smart home command in natural language. The skill passes it directly to HA Assist:

```bash
curl -sk -X POST "$HOME_ASSISTANT_URL/api/conversation/process" \
  -H "Authorization: Bearer $HOME_ASSISTANT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"text": "USER REQUEST HERE", "language": "DETECTED LANGUAGE CODE"}'
```

> The `-k` flag allows connections to HA instances using self-signed certificates. If your HA uses a trusted certificate (e.g. Let's Encrypt), you can remove it.

Set the `language` field based on the detected language of the user's input (e.g. `"pl"` for Polish, `"en"` for English, `"de"` for German, etc.).

### Examples

- "Turn on the living room lights" (English)
- "Włącz światło w salonie" (Polish)
- "Schalte das Licht im Wohnzimmer ein" (German)
- "Jaka jest temperatura w kuchni?" (Polish)
- "Turn off all lights in the bedroom" (English)

## Inflected Language Handling (Nominative Retry)

Many languages use grammatical cases or word inflection, causing entity names to change form in natural speech. Home Assistant entity names are typically in their base/dictionary form (nominative), but users naturally use other grammatical forms in commands.

This affects languages including (but not limited to):
- **Polish** — 7 cases (e.g. *drukarkę* → *drukarka*, *lampę* → *lampa*)
- **Czech** — 7 cases (e.g. *tiskárnu* → *tiskárna*, *lampu* → *lampa*)
- **German** — 4 cases + articles (e.g. *den Drucker* → *Drucker*, *die Lampe* → *Lampe*)
- **Finnish** — 15 cases (e.g. *tulostinta* → *tulostin*, *lamppua* → *lamppu*)
- **Hungarian** — 18 cases (e.g. *nyomtatót* → *nyomtató*, *lámpát* → *lámpa*)
- **Russian** — 6 cases (e.g. *принтер**у*** → *принтер*, *ламп**у*** → *лампа*)
- **Croatian/Serbian** — 7 cases, similar patterns to Polish and Czech

**Example:** A user says *"włącz drukarkę 3d"* (Polish accusative), but the entity is named *"drukarka 3d"* (nominative). HA Assist won't find it.

**Retry strategy:** If HA responds with an error (`no_valid_targets`, `no_intent_match`, or a message indicating the entity was not found), and the user's input is in an inflected language:

1. Identify the entity name within the command
2. Convert inflected words to their base/dictionary/nominative form
3. Retry the API call with the corrected form
4. If the retry also fails, report the error to the user

**Important:** Only retry **once**. Do not loop. If the nominative retry also fails, inform the user that the entity was not found.

## Handling Responses

The response is in `response.speech.plain.speech`. Relay it directly to the user:

- `"Turned on the light"` → success
- `"Sorry, I couldn't understand that"` → Assist couldn't parse the request
- `"Sorry, there are multiple devices called X"` → ambiguous entity name

### On errors (`response_type: "error"`)

| Error | What to tell the user |
|-------|----------------------|
| `no_intent_match` | Try nominative retry (if inflected language). If still fails: "Home Assistant didn't recognize that command." |
| `no_valid_targets` | Try nominative retry (if inflected language). If still fails: "Entity not found — check the device name or add an alias in HA." |
| Multiple matches | "Multiple devices share that name — consider adding unique aliases in HA." |

## Troubleshooting

- **401 Unauthorized**: Token is invalid or expired. Generate a new one from the restricted user's profile.
- **Connection refused**: Check that `HOME_ASSISTANT_URL` is correct and HA is reachable.
- **Command not understood**: Rephrase the request or check that the entity is exposed to the restricted user.
- **Entity not found**: The restricted user may not have access to that area/entity. Update permissions in HA.

## API Reference

### Endpoint

```
POST /api/conversation/process
```

**Note:** Use `/api/conversation/process`, NOT `/api/services/conversation/process`.

### Request Body

```json
{
  "text": "turn on the kitchen lights",
  "language": "en"
}
```

Polish example:

```json
{
  "text": "włącz światło w salonie",
  "language": "pl"
}
```

### Success Response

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

## [Additional Markdown]

### README.md

# home-assistant-agent-secure

An OpenClaw skill for controlling Home Assistant smart home devices securely using the Conversation (Assist) API.

## Why This Approach?

Unlike skills that use the full HA REST API, this skill **only** calls the `/api/conversation/process` endpoint. Combined with a restricted non-admin HA user, this limits the attack surface significantly:

- No access to configuration, logs, or add-on management
- No ability to call arbitrary services
- The Assist pipeline only handles recognized smart home intents
- Even if the token is leaked, the restricted user limits what can be accessed

## Requirements

- `curl` on PATH
- A running Home Assistant instance with HTTPS access
- A **restricted (non-admin)** HA user with a Long-Lived Access Token

> **Note:** If your HA instance uses a self-signed certificate, the skill uses curl's `-k` flag to allow the connection. If you use a trusted certificate (e.g. Let's Encrypt), you can remove the `-k` flag from the curl command in `SKILL.md`.

## Installation

### 1. Set Up Home Assistant

1. Create a non-admin user in HA (e.g. `openclaw-bot`) via **Settings > People > Add Person**
2. Log in as that user and go to **Profile > Long-Lived Access Tokens > Create Token**
3. Copy the token immediately

### 2. Install the Skill

Copy the skill folder into your OpenClaw skills directory:

```bash
cp -r home-assistant-agent-secure ~/.openclaw/skills/home-assistant-agent-secure
```

### 3. Configure Secrets

OpenClaw picks up environment variables in this order (highest priority first): process environment → `.env` file → `openclaw.json` config. Use whichever method you prefer.

**Option A: `.env` file (recommended)**

Add to `~/.openclaw/.env` alongside your other API keys:

```bash
HOME_ASSISTANT_URL=https://your-ha-instance
HOME_ASSISTANT_TOKEN=your-restricted-user-token
```

The URL can be a hostname (e.g. `https://homeassistant.local`) or an IP address (e.g. `https://192.168.1.50:8123`).

**Option B: Config file**

Add to `~/.openclaw/openclaw.json` under `skills.entries`:

```json
{
  "skills": {
    "entries": {
      "home-assistant-agent-secure": {
        "apiKey": "your-restricted-user-token",
        "env": {
          "HOME_ASSISTANT_URL": "https://your-ha-instance"
        }
      }
    }
  }
}
```

The `apiKey` field maps to `HOME_ASSISTANT_TOKEN` automatically via the skill's `primaryEnv` declaration.

**Option C: Shell environment variables**

Export in your shell profile (e.g. `~/.bashrc`, `~/.zshrc`):

```bash
export HOME_ASSISTANT_URL="https://your-ha-instance"
export HOME_ASSISTANT_TOKEN="your-restricted-user-token"
```

### 4. Verify

Ask OpenClaw to control a device (e.g. "turn on the living room lights"). It should relay the command through HA Assist and return the result.

## Usage Examples

Works in any language supported by Home Assistant:

- "Turn on the living room lights" (English)
- "Włącz światło w salonie" (Polish)
- "Schalte das Licht im Wohnzimmer ein" (German)
- "Jaka jest temperatura w kuchni?" (Polish)
- "Turn off all lights in the bedroom" (English)

### Entity Aliases (Recommended)

The Assist API matches commands against entity names. By default, entities often have technical names (e.g. `light.relay_1`) that are hard to use in conversation. **Setting up aliases is crucial** for this skill to work well.

To add aliases in Home Assistant:

1. Go to **Settings > Devices & Services > Entities**
2. Click on an entity
3. Click the gear icon to edit
4. Add one or more **Aliases** — these are alternative names Assist will recognize

**Tips:**
- Use natural, conversational names (e.g. "living room light", "bedroom lamp")
- Add aliases in every language you plan to use (e.g. "salon light" and "światło w salonie")
- For inflected languages, use the nominative/base form — the skill handles case conversion automatically
- Add multiple aliases if a device has common nicknames (e.g. "TV", "telewizor", "television")

### Inflected Language Support

Many languages (Polish, Czech, German, Finnish, Hungarian, Russian, etc.) change word forms based on grammatical case. Since Home Assistant entity names are in base/nominative form, the skill automatically retries with the nominative form if HA can't find an entity on the first attempt. For example, *"włącz drukarkę 3d"* (accusative) is retried as *"włącz drukarka 3d"* (nominative).

## Security Notes

- The skill instructs the agent to **never** call any HA endpoint other than `/api/conversation/process`
- The token should belong to a **non-admin** user with limited area/entity access
- The token is **never** echoed or logged by the skill
- If Assist can't handle a request, the skill reports the error rather than falling back to other API calls
- **Important caveat:** The Long-Lived Access Token is not technically scoped to the Conversation API — it grants access to all HA API endpoints available to that user. The endpoint restriction is enforced by the skill instructions, not by the token itself. This is why using a **restricted non-admin user** is critical — it limits the blast radius even if the token is misused

### Trusted Networks Warning

If your HA uses the `trusted_networks` auth provider with `allow_bypass_login: true`, anyone on the local network (including OpenClaw) can log in as **any** user without a password — including admin accounts. This bypasses all restricted-user protections.

**Fix:** Set `allow_bypass_login: false` in your HA `configuration.yaml`, or remove the `trusted_networks` auth provider entirely. Restart HA after the change.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| 401 Unauthorized | Token expired or invalid — regenerate from the restricted user's profile |
| Connection refused | Check `HOME_ASSISTANT_URL` is correct and HA is reachable |
| Command not understood | Rephrase, or check the entity is exposed to the restricted user |
| Entity not found | The restricted user may lack access — update permissions in HA |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "szafranski",
  "slug": "home-assistant-agent-secure",
  "displayName": "Home Assistant Agent (Secure)",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771238551873,
    "commit": "https://github.com/openclaw/skills/commit/ad5b198f7227c01e82eb9b755c1413956500967a"
  },
  "history": []
}
```

