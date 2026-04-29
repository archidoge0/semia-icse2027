---
name: emotionwise
description: Analyze text for emotions and sarcasm using the EmotionWise API (28 labels, EN/ES).
metadata:
  openclaw:
    emoji: "🧠"
    requires:
      env: ["EMOTIONWISE_API_KEY"]
    primaryEnv: "EMOTIONWISE_API_KEY"
user-invocable: true
homepage: https://emotionwise.ai
---

# EmotionWise Skill

Use this skill when the user asks to:
- detect emotions in text
- detect sarcasm in text
- summarize emotional trends across multiple messages

## API

Endpoint:
`POST https://api.emotionwise.ai/api/v1/tools/emotion-detector`

Headers:
- `X-API-Key: $EMOTIONWISE_API_KEY`
- `Content-Type: application/json`

Body:
```json
{ "message": "<text>" }
```

## Response (expected fields)

```json
{
  "emotions": ["joy", "admiration"],
  "confidence_scores": { "joy": 0.87, "admiration": 0.72 },
  "sarcasm_detected": false,
  "sarcasm_score": 0.04
}
```

## Output format

Return:
- top emotions with confidence
- sarcasm flag + score
- short practical interpretation for developer use

## Error handling

- `401/403`: Tell the user API key is missing/invalid and suggest reconfiguration.
- `429`: Tell the user quota/rate limit was hit and suggest retry later.
- `5xx`: Tell the user the API is temporarily unavailable and suggest retry.

## [Additional Markdown]

### PROJECT_GOALS.md




### README.md

# EmotionWise OpenClaw Skill

Official OpenClaw skill for EmotionWise API.

## Features
- Emotion detection for text (28 labels)
- Sarcasm detection
- Developer-friendly summaries

## Requirements
- OpenClaw installed
- EmotionWise API key from https://emotionwise.ai

## Setup

### 1) Configure API key
In your OpenClaw config (usually `~/.openclaw/openclaw.json`):

```json
{
  "skills": {
    "entries": {
      "emotionwise": {
        "enabled": true,
        "env": {
          "EMOTIONWISE_API_KEY": "YOUR_EMOTIONWISE_API_KEY"
        }
      }
    }
  }
}
```

### 2) Install skill locally
```bash
openclaw skills install /absolute/path/to/emotionwise-openclaw-skill
```

If you cloned this repository:

```bash
git clone https://github.com/timexicali/emotionwise-openclaw-skill.git
cd emotionwise-openclaw-skill
openclaw skills install "$(pwd)"
```

## Usage examples
- "Analyze emotions in: I’m excited but a little nervous about launch day."
- "Check if this is sarcastic: Great, another bug right before deploy."
- "Summarize emotional tone from these 10 support comments."

## API endpoint used
`POST https://api.emotionwise.ai/api/v1/tools/emotion-detector`

## Notes
- Keep your API key private.
- For public distribution, publish this repo as a skill package in ClawHub.

## Publish to ClawHub

### 1) Install and login
```bash
npm i -g clawhub
clawhub login
```

### 2) Publish first version
Run from this project directory:

```bash
cd "/path/to/emotionwise-openclaw-skill"
clawhub publish . \
  --slug emotionwise \
  --name "EmotionWise API" \
  --version 0.1.0 \
  --changelog "Initial public release" \
  --tags latest,api,nlp,sentiment
```

### 3) Publish updates
```bash
cd "/path/to/emotionwise-openclaw-skill"
clawhub publish . \
  --slug emotionwise \
  --version 0.1.1 \
  --changelog "Improved instructions and error handling"
```

### changelog.md

# Changelog

## 0.1.1
- Improved instructions and publish guidance

## 0.1.0
- Initial public version
- Emotion + sarcasm analysis via EmotionWise API
- Basic error handling guidance

### examples/basic-analysis.md

# Basic Analysis Example

Prompt:
"Analyze emotions in: I'm proud of the team, but worried about production risks."

Expected behavior:
- Return top emotions and confidence
- Flag sarcasm if present
- Give short interpretation

### examples/batch-analysis.md

# Batch Analysis Example

Prompt:
"Analyze the emotional tone in these comments and summarize trends."

Expected behavior:
- Analyze each item
- Aggregate dominant emotions
- Provide short trend summary

### reviews/mcp_emotions_review.md

# MCP Emotions Review (Backend + Frontend)

Date: 2026-02-03
Repo: /users/danielgomez/code/mcp_server/mcp_emotions

## Backend findings (from prior review)
1. [P0] Secrets committed in docker-compose.yml (DB URL + frontend API key).
2. [P0] Frontend API key committed in backend .env.
3. [P1] API key validation dependency not executed in /tools/emotion-detector.
4. [P1] API key usage logger likely fails (invalid async usage + insert on string table).

## Frontend findings (this review)
1. [P0] Frontend API key committed in frontend .env (client-exposed secret).
2. [P1] Frontend API key is used as a shared secret on all requests; because it ships to browsers, it cannot secure backend access. Consider moving to server-to-server authentication or using user JWT only.
3. [P2] JWT stored in localStorage (susceptible to XSS token theft). Consider HttpOnly cookies + CSRF protection.

## Notes
- The UI is polished and comprehensive; the app flow is coherent (detect -> results -> feedback -> history).
- Authentication UX is clean, but refresh token support is stubbed; login failures force a full sign-in.



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "timexicali",
  "slug": "emotionwise",
  "displayName": "EmotionWise API",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771997553101,
    "commit": "https://github.com/openclaw/skills/commit/e6d16ae0a111bb7ed21bc115a4922f6caed38ff0"
  },
  "history": []
}
```

