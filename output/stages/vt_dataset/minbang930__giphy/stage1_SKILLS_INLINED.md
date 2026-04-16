---
name: giphy-gif
description: Search and send contextual Giphy GIFs in Discord. Use when a user asks for a GIF or when a brief visual reaction (celebration, humor, emotion) improves the flow.
---

# Giphy GIF Search

Find a relevant GIF from Giphy and send it naturally in Discord.

## Behavior Rules

- Send GIFs when explicitly requested.
- Also allow proactive GIFs (without explicit request) when the moment clearly fits: celebration, shared humor, or strong emotional beats.
- Keep proactive usage occasional (at most one GIF for a moment, avoid back-to-back GIF-only replies).
- Prefer text-only in serious or information-dense conversation.
- Keep results safe-for-work (`rating=g`).

## API Key (Easy Setup)

This skill reads only one variable: `GIPHY_API_KEY`.

### Option A: Temporary (current shell session)

```bash
export GIPHY_API_KEY="your-api-key"
```

### Option B: Persistent for OpenClaw (recommended)

Add to `~/.openclaw/.env`:

```bash
GIPHY_API_KEY=your-api-key
```

Then restart OpenClaw so the environment is reloaded.

### Validation

- If `GIPHY_API_KEY` is present, the skill works.
- If missing, ask the user to set it and retry.

## Workflow

1. Build a Giphy Search API URL with user intent as query.
2. URL-encode the query text.
3. Request one result from Giphy.
4. Extract the first GIF page URL from `data[0].url`.
5. Send that URL to Discord.

## API Request Template

Use this endpoint shape:

`https://api.giphy.com/v1/gifs/search?api_key=<KEY>&q=<ENCODED_QUERY>&limit=1&rating=g&lang=en`

## Output Rule

- If a GIF URL is found: send only the URL (Discord auto-embeds).
- If no result is found: send a short fallback text and ask for a better keyword.

## Good Query Examples

- `happy dance`
- `facepalm reaction`
- `mind blown`
- `awkward silence`

## Fallback Message

"I couldn’t find a GIF with the vibe you’re looking for. Could you give me a bit more specific keywords?"

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "minbang930",
  "slug": "giphy",
  "displayName": "Giphy",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1770561754359,
    "commit": "https://github.com/openclaw/skills/commit/0e9053313506017044d209ae7d1edf72e7ea5800"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1770533708646,
      "commit": "https://github.com/openclaw/skills/commit/971255bad5164b37005bc9bad53f3022d1a7bb27"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770489329807,
      "commit": "https://github.com/openclaw/skills/commit/0ae399e159f2d1850c974c92f74daca058e8060a"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770042243352,
      "commit": "https://github.com/clawdbot/skills/commit/ba5d8b7cd55978f64af7526a5151ea3516d6c58f"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770010310592,
      "commit": "https://github.com/clawdbot/skills/commit/15fad983fc1359d39f5a6a07dba72c8cd124b2d9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769974578997,
      "commit": "https://github.com/clawdbot/skills/commit/a95c6a9fab036782f8b72a3cb9f6f7da2d90c1c2"
    }
  ]
}
```

