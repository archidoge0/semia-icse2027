---
name: voice-email
version: 1.0.2
description: Send emails via natural voice commands - designed for accessibility
security:
  requires:
    - network
    - file_access
  credentials:
    - deepgram_api_key
    - telegram_bot_token
    - gmail_oauth  # via gogcli, stored in system keyring
  optional_credentials:
    - elevenlabs_api_key  # optional, for voice responses
  permissions:
    - modify_config
  env_vars:
    - DEEPGRAM_API_KEY
---

# Voice Email Skill

Send emails using natural voice commands. Perfect for accessibility use cases.

## What It Does

When you receive a voice message, parse and send an email:

**Input format:**
```
new email to [recipient], subject [subject], body [body], send
```

**Examples:**
- "new email to john@example.com, subject Hello, body How are you doing, send"
- "send email to mom@gmail.com, subject Dinner, body See you at 7pm, send"

## What This Skill CANNOT Do

- ❌ Execute arbitrary code
- ❌ Access files outside of logging/debugging
- ❌ Modify system files
- ❌ Access other accounts without explicit OAuth
- ❌ Send emails to unknown recipients without user confirmation

## Prerequisites

This skill requires:
1. **gogcli** - Google CLI for Gmail (must be installed separately)
2. **Deepgram** - For voice transcription (API key required)
3. **Telegram bot** - For receiving voice messages (already configured in OpenClaw)
4. **ElevenLabs** - Optional, for voice responses (not required)

### Install gogcli (once, manually)

**Option A - via npm (recommended):**
```bash
npm install -g gogcli
```

**Option B - via binary (verify source):**
Download from https://gogcli.ai and verify the binary

Then authenticate:
```bash
gog auth add your-email@gmail.com
```

### Configure Deepgram (REQUIRED)

Add to openclaw.json:
```json
{
  "tools": {
    "media": {
      "audio": {
        "enabled": true,
        "models": [{"provider": "deepgram", "model": "nova-3"}]
      }
    }
  },
  "env": {
    "DEEPGRAM_API_KEY": "your-deepgram-key"
  }
}
```

### Configure ElevenLabs (OPTIONAL)

For voice responses, add to openclaw.json:
```json
{
  "messages": {
    "tts": {
      "auto": "always",
      "provider": "elevenlabs",
      "elevenlabs": {
        "apiKey": "YOUR_ELEVENLABS_KEY",
        "voiceId": "YOUR_VOICE_ID"
      }
    }
  }
}
```

Without ElevenLabs, text responses still work.

## Usage

Simply send a voice message with the command. The agent will:
1. Transcribe it (via Deepgram)
2. Parse the fields
3. Send the email (via gogcli)
4. Confirm via text (or voice if ElevenLabs configured)

## Command Parser

The agent extracts:
- `to`: Email address (after "to", "email to", "send to")
- `subject`: Text after "subject"
- `body`: Text after "body" (before "send")

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| DEEPGRAM_API_KEY | Yes | For voice transcription |
| ELEVENLABS_API_KEY | No | For voice responses |
| ELEVENLABS_VOICE_ID | No | Voice to use |

## Security Notes

- **Network**: Requires access to Telegram API, Deepgram API, Gmail API
- **Credentials**: 
  - gogcli stores OAuth tokens in system keyring
  - Deepgram key in openclaw.json (or environment)
  - ElevenLabs key in openclaw.json (optional)
- **Data**: Voice recordings processed by Deepgram, emails sent via user's Gmail
- **Privilege**: Modifies openclaw.json to enable media/audio
- **Does NOT**: Execute arbitrary code, access unrelated files, or modify system

## Best Practices for Production

1. **Use test accounts**: Create dedicated Gmail account for testing
2. **Limit Gmail OAuth**: Use app-specific passwords if needed
3. **Scope Deepgram**: Use minimal quota for testing
4. **Review logs**: Check `/tmp/openclaw-*.log` for unexpected activity
5. **Backup config**: `cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak`

## Uninstall

```bash
clawhub uninstall voice-email
```

Then remove API keys from openclaw.json if desired.

## Validation / Testing

To verify the skill is working:

1. Test Deepgram directly:
```bash
curl -X POST "https://api.deepgram.com/v1/listen" \
  -H "Authorization: Token $DEEPGRAM_API_KEY" \
  -H "Content-Type: audio/ogg" \
  --data-binary @sample.ogg
```

2. Test gogcli:
```bash
gog auth status
gog gmail send --to "your-email@gmail.com" --subject "Test" --body "Working!"
```

3. Send a voice message on Telegram:
   "new email to your-email@gmail.com, subject test, body hello, send"

## [Additional Markdown]

### SETUP.md

# Voice Email System - Full Setup Guide

A voice-controlled email system for accessibility. Send emails via natural speech commands.

## Overview

- **Voice Input**: Speak a command like "new email to john@example.com, subject Hello, body How are you, send"
- **Transcription**: Deepgram converts speech to text
- **Parsing**: Extract recipient, subject, and body from natural language
- **Sending**: Send email via Gmail API (gogcli)

## Requirements

1. Linux (tested on Ubuntu/Linux Mint)
2. OpenClaw gateway installed and running
3. Node.js 18+ (for gogcli)
4. gogcli with Gmail access
5. Deepgram API key for voice transcription

## Security Considerations

This skill requires:
- **Network access** - to reach Telegram, Deepgram, and Gmail APIs
- **Credential storage** - API keys in environment variables
- **Config modification** - enabling media/audio in OpenClaw

### Recommended: Use Test Accounts

For testing, create dedicated accounts:
- **Gmail**: Create a test Gmail account for development
- **Deepgram**: Use free tier with limited quota
- **Telegram**: Use a dedicated bot token

## Installation

### 1. Install OpenClaw (if not already)

```bash
npm install -g openclaw
openclaw gateway start
```

### 2. Install gogcli (safer method)

**Option A - via npm (recommended):**
```bash
npm install -g gogcli
```

**Option B - via binary:**
Download from https://gogcli.ai and verify the binary checksum.

### 3. Authenticate Gmail

```bash
gog auth add your-email@gmail.com
```

This opens a browser for OAuth. Complete the authentication.

**Note**: Use a dedicated test account for development.

### 4. Get Deepgram API Key

1. Go to https://console.deepgram.com
2. Sign up / Log in
3. Create a new project
4. Copy your API key (starts with `DG.`)
5. Add to environment or OpenClaw config (see below)

### 5. Configure OpenClaw

Edit `~/.openclaw/openclaw.json`:

```json
{
  "tools": {
    "media": {
      "audio": {
        "enabled": true,
        "models": [
          { "provider": "deepgram", "model": "nova-3" }
        ]
      }
    }
  },
  "env": {
    "DEEPGRAM_API_KEY": "YOUR_DEEPGRAM_KEY"
  }
}
```

### 6. (Optional) Configure ElevenLabs for Voice Responses

If you want voice responses:

```json
{
  "messages": {
    "tts": {
      "auto": "always",
      "provider": "elevenlabs",
      "elevenlabs": {
        "apiKey": "YOUR_ELEVENLABS_KEY",
        "voiceId": "YOUR_VOICE_ID"
      }
    }
  }
}
```

### 7. Install the Voice-Email Skill

```bash
clawhub install voice-email
```

### 8. Restart OpenClaw

```bash
openclaw gateway restart
```

## Usage

### Sending a Voice Email

1. Send a voice message on Telegram with this format:
   ```
   new email to [recipient], subject [subject], body [body], send
   ```

2. Examples:
   - "new email to john@example.com, subject Hello, body How are you, send"
   - "send email to mom@gmail.com, subject Dinner, body See you at 7pm, send"
   - "email to boss@company.com, subject Project Update, body Phase one complete, send"

3. The system will:
   - Transcribe your voice
   - Parse recipient, subject, and body
   - Send the email
   - Confirm the action (text or voice)

### Command Format

The parser looks for:
- **To**: Email address (after "to", "email to", "send to")
- **Subject**: Text after "subject"
- **Body**: Text after "body" (before "send")

## Testing / Validation

### Test Deepgram

```bash
# Replace with your key
export DEEPGRAM_API_KEY="YOUR_KEY"

# Test with a sample audio file
curl -X POST "https://api.deepgram.com/v1/listen" \
  -H "Authorization: Token $DEEPGRAM_API_KEY" \
  -H "Content-Type: audio/ogg" \
  --data-binary @test.ogg
```

### Test gogcli

```bash
gog auth status
gog gmail send --to "your-email@gmail.com" --subject "Test" --body "Voice email system working!"
```

### Test Full Pipeline

Send a voice message on Telegram:
```
new email to your-email@gmail.com, subject test, body hello world, send
```

## Troubleshooting

### Voice not being transcribed

Check Deepgram configuration:
```bash
echo $DEEPGRAM_API_KEY
```

### Email not sending

Check gogcli authentication:
```bash
gog auth status
```

Re-authenticate if needed:
```bash
gog auth add your-email@gmail.com
```

### Network issues

If voice messages fail to download:
- Check DNS: `resolvectl status`
- Try Cloudflare DNS: `sudo resolvectl dns tailscale0 1.1.1.1 1.0.0.1`
- Restart gateway: `openclaw gateway restart`

## Cost

- **gogcli**: Free (uses your Google account)
- **Deepgram**: Free tier available, then pay-per-use
- **ElevenLabs**: Pay-per-character (optional, for voice responses)

## Uninstall

```bash
clawhub uninstall voice-email
```

Then remove API keys from openclaw.json if desired.

## Backup

Before installing, backup your config:
```bash
cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sundiver1",
  "slug": "voice-email",
  "displayName": "voice-email",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771603216238,
    "commit": "https://github.com/openclaw/skills/commit/61d24ca0c951b209b9333c0e6745cb6530ff1a69"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771600694527,
      "commit": "https://github.com/openclaw/skills/commit/afd19e09804a1dc0cd96403fb05e69772edc0d55"
    }
  ]
}
```

