---
name: concierge
description: Find accommodation contact details and run AI-assisted booking calls
version: 1.3.1
triggers:
  - find contact
  - hotel contact
  - accommodation contact
  - property contact
  - airbnb contact
  - booking contact
  - vrbo contact
  - expedia contact
  - direct booking
  - property email
  - property phone
  - call hotel
  - call property
  - direct booking call
---

# Travel Concierge

Find contact details (phone, email, WhatsApp, Instagram, etc.) for accommodation listings and place AI booking calls.

## Capabilities

### 1) Find contact details from a listing URL

```bash
concierge find-contact "<url>"
```

### 2) Place an autonomous phone call

```bash
concierge call "+1-555-123-4567" \
  --goal "Book a room for March 12-14" \
  --name "Derek Rein" \
  --email "alexanderderekrein@gmail.com" \
  --customer-phone "+1-555-000-1111" \
  --context "Prefer direct booking if rate beats Booking.com"
```

The `call` command now auto-manages infra by default: if local server is down, it starts `ngrok` + call server automatically and stops both when the call ends.

## Supported listing platforms

- **Airbnb**: `airbnb.com/rooms/...`
- **Booking.com**: `booking.com/hotel/...`
- **VRBO**: `vrbo.com/...`
- **Expedia**: `expedia.com/...Hotel...`

## Examples

### Find contacts for an Airbnb listing
Run:
```bash
concierge find-contact "https://www.airbnb.com/rooms/12345"
```

### Start a call and control turns manually
Run:
```bash
concierge call "+1-555-123-4567" \
  --goal "Negotiate a direct booking rate" \
  --name "Derek Rein" \
  --email "alexanderderekrein@gmail.com" \
  --customer-phone "+1-555-000-1111" \
  --interactive
```

### JSON output for scripting (contact lookup)
```bash
concierge find-contact --json "https://..."
```

### Verbose output
```bash
concierge --verbose find-contact "https://..."
```

## Configuration

The CLI stores configuration in:

`~/.config/concierge/config.json5`

### Optional for contact lookup

```bash
concierge config set googlePlacesApiKey "your-key"
```

### Required for AI phone calls

```bash
concierge config set twilioAccountSid "<sid>"
concierge config set twilioAuthToken "<token>"
concierge config set twilioPhoneNumber "+14155551234"
concierge config set deepgramApiKey "<key>"
concierge config set elevenLabsApiKey "<key>"
concierge config set elevenLabsVoiceId "EXAVITQu4vr4xnSDxMaL"
concierge config set anthropicApiKey "<key>"

# Optional for auto ngrok auth
concierge config set ngrokAuthToken "<token>"
```

Check values:

```bash
concierge config show
```

## Notes

- Contact extraction uses publicly available information.
- `call` validates local dependencies before dialing (`ffmpeg` with MP3 decode support, and `ngrok` when auto-infra is needed).
- `call` runs preflight checks for Twilio, Deepgram, and ElevenLabs quota before dialing.
- When auto infra is used, server/ngrok logs are written under `~/.config/concierge/call-runs/<run-id>/`.

## [Additional Markdown]

### CALL-SETUP.md

# Voice Call Setup Guide

This guide walks you through setting up the voice call system for concierge.

## Overview

The voice call system uses:
- **Twilio** - Phone number and call routing
- **Deepgram** - Real-time speech-to-text
- **ElevenLabs** - Text-to-speech with natural voices
- **Anthropic Claude** - AI conversation intelligence
- **ngrok** - Local tunnel for Twilio webhooks

## Step 1: Create Accounts

### Twilio (Phone Calls)

1. **Sign up** at https://www.twilio.com/try-twilio
   - Free trial includes $15.50 credit (enough for ~10 hours of calls)
   - You'll need to verify your email and phone number

2. **Get your credentials** from the Console Dashboard (https://console.twilio.com):
   - **Account SID** - Visible on the dashboard, starts with `AC`
   - **Auth Token** - Click "Show" to reveal, starts with a lowercase letter

3. **Buy a phone number** (this is your outbound caller ID):
   - Go to: Console → Phone Numbers → Manage → Buy a number
   - Or direct link: https://console.twilio.com/us1/develop/phone-numbers/manage/search
   - Click "Buy a number" (blue button)
   - Search options:
     - Country: Select your country (US numbers work best)
     - Capabilities: Check "Voice" (required), SMS optional
     - Number type: "Local" is cheapest (~$1.15/month)
   - Click "Search" to see available numbers
   - Pick any number and click "Buy" → "Buy +1XXX..."
   - Cost: ~$1.15/month (deducted from your trial credit)

4. **Verify the number is ready**:
   - Go to: Console → Phone Numbers → Manage → Active numbers
   - You should see your new number listed
   - Copy the full number in E.164 format (e.g., `+14155551234`)

### Deepgram (Speech-to-Text)

1. Sign up at https://console.deepgram.com/signup
   - Free tier includes $200 credit
2. Create an API key:
   - API Keys → Create a New API Key
   - Copy the key (only shown once!)

### ElevenLabs (Text-to-Speech)

1. Sign up at https://elevenlabs.io/sign-up
   - Free tier: 10,000 characters/month
2. Get your API key:
   - Profile Settings → API Keys → Create API Key
3. Choose a voice:
   - Voice Library → Pick a voice
   - Copy the Voice ID from the URL or voice details
   - Recommended: "Rachel" (`EXAVITQu4vr4xnSDxMaL`) or "Adam" (`pNInz6obpgDQGcFmaJgB`)

### Anthropic (AI Conversation)

1. Sign up at https://console.anthropic.com
2. Get your API key:
   - Go to API Keys section
   - Create a new key and copy it

### ngrok (Local Tunnel)

1. Sign up at https://ngrok.com
   - Free tier works fine
2. Install ngrok:
   ```bash
   # macOS
   brew install ngrok

   # Or download from https://ngrok.com/download
   ```
3. Authenticate:
   ```bash
   ngrok config add-authtoken <your-token>
   ```

## Step 2: Configure concierge

Set all required configuration values:

```bash
# Twilio credentials (from https://console.twilio.com)
concierge config set twilioAccountSid ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
concierge config set twilioAuthToken xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
# Use the full E.164 format with country code, e.g., +14155551234
concierge config set twilioPhoneNumber +14155551234

# Deepgram
concierge config set deepgramApiKey xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# ElevenLabs
concierge config set elevenLabsApiKey xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
concierge config set elevenLabsVoiceId EXAVITQu4vr4xnSDxMaL

# Anthropic (for AI conversation)
concierge config set anthropicApiKey sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Optional: custom port (default: 3000)
concierge config set callServerPort 3000
```

Verify your configuration:
```bash
concierge config show
```

## Step 3: Start the Server

1. **Start ngrok** (keep this running):
   ```bash
   ngrok http 3000
   ```
   Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

2. **Start the call server**:
   ```bash
   concierge server start --public-url https://abc123.ngrok.io
   ```

3. **Verify it's running**:
   ```bash
   concierge server status
   ```

## Step 4: Test a Call

Call your own phone to test:

```bash
concierge call "+1-YOUR-PHONE-NUMBER" \
  --goal "Test the connection" \
  --context "This is a test call"
```

You should:
1. Receive a call from your Twilio number
2. Hear the AI voice when you answer
3. See transcriptions in your terminal

## Usage Examples

### Book a hotel room
```bash
concierge call "+1-800-HILTON" \
  --goal "Book a room for 2 nights" \
  --context "Check-in: Feb 15, Guest: John Smith, King bed, non-smoking"
```

### Make a restaurant reservation
```bash
concierge call "+1-555-RESTAURANT" \
  --goal "Make a dinner reservation" \
  --context "Party of 4, 7:30 PM Saturday, name: Garcia"
```

### Interactive mode
For real-time control over what the AI says:
```bash
concierge call "+1-555-1234" \
  --goal "Custom conversation" \
  --interactive
```

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  concierge call                                           │
│  "Call the hotel at +1-555-1234 and book a room for Feb 15"     │
└──────────────────────────────┬──────────────────────────────────┘
                               │ HTTP/WebSocket
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│  Call Server (Node.js)                                           │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  Call Session                                                ││
│  │  ├── Deepgram STT: human speech → text                      ││
│  │  ├── ConversationAI: text → Claude → AI response            ││
│  │  └── ElevenLabs TTS: AI response → speech                   ││
│  └─────────────────────────────────────────────────────────────┘│
│  - POST /call - Initiate calls                                   │
│  - WS /control - Command channel                                 │
│  - WS /media-stream - Twilio audio stream                        │
└──────────────────────────────┬──────────────────────────────────┘
                               │ ngrok tunnel
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│  Twilio Media Streams                                            │
│  - Real-time bidirectional audio                                 │
│  - 8kHz mulaw format                                             │
└─────────────────────────────────────────────────────────────────┘
```

The call flow:
1. Human speaks → Twilio captures audio → Deepgram transcribes
2. Transcript sent to Claude with the call's goal
3. Claude generates contextual response
4. ElevenLabs converts response to speech
5. Audio sent back through Twilio to the caller

## Troubleshooting

### "Server is not running"
Start the server first:
```bash
concierge server start --public-url <your-ngrok-url>
```

### "Missing required configuration"
Check which keys are missing:
```bash
concierge config show
```

### Call doesn't connect
1. Check Twilio console for errors
2. Verify ngrok is running and URL is correct
3. Check Twilio account balance

### Poor audio quality
- This is expected - phone audio is 8kHz
- The system uses models optimized for telephony

### High latency
Target is <500ms voice-to-voice. If higher:
1. Check internet connection
2. Try a different ElevenLabs voice
3. Ensure server is running locally, not remotely

## Costs

Approximate costs per call (varies by region and duration):

| Service | Cost |
|---------|------|
| Twilio outbound call | ~$0.02/min |
| Twilio phone number | ~$1.15/month |
| Deepgram | ~$0.0043/min |
| ElevenLabs | ~$0.18/1000 chars |
| Anthropic Claude | ~$0.003/1000 tokens |

A typical 5-minute call costs approximately $0.30-0.50.

## Security Notes

- API keys are stored in `~/.config/concierge/config.json5`
- Keys are masked when displayed with `config show`
- The server runs locally - don't expose it directly to the internet
- Use ngrok only for development; consider proper hosting for production

### README.md

# Travel Concierge

Find accommodation contact details and place AI-powered booking calls.

## Installation

```bash
skill install @skillhq/concierge
```

## Features

- **Contact Extraction**: Find phone, email, WhatsApp, and social media contacts from Airbnb, Booking.com, VRBO, and Expedia listings
- **AI Phone Calls**: Place autonomous phone calls with a goal-driven AI agent that handles the conversation until the goal is achieved

## System Dependencies (AI Calls)

AI calls require local binaries in addition to API keys:

- `ffmpeg` (must include MP3 decode support)
- `ngrok` (used when `call` auto-starts infrastructure)

Install examples:

```bash
# macOS
brew install ffmpeg ngrok

# Ubuntu/Debian (including ARM VPS)
sudo apt-get update
sudo apt-get install -y ffmpeg
# install ngrok from ngrok docs, then verify `ngrok version`
```

Verify locally:

```bash
ffmpeg -version
ffmpeg -decoders | rg -i mp3
ngrok version
```

The call preflight now fails fast with a clear error if these dependencies are missing or if ffmpeg cannot decode MP3.

## Quick Start

### Find contacts for a listing

```bash
concierge find-contact "https://www.airbnb.com/rooms/12345"
```

### Place an AI booking call

```bash
concierge call "+1-555-123-4567" \
  --goal "Book a room for March 12-14" \
  --name "John Smith" \
  --email "john@example.com" \
  --customer-phone "+1-555-000-1111"
```

## Configuration

Configuration is stored in `~/.config/concierge/config.json5`.

### For contact lookup (optional)

```bash
concierge config set googlePlacesApiKey "your-key"
```

### For AI phone calls (required)

```bash
concierge config set twilioAccountSid "<sid>"
concierge config set twilioAuthToken "<token>"
concierge config set twilioPhoneNumber "+14155551234"
concierge config set deepgramApiKey "<key>"
concierge config set elevenLabsApiKey "<key>"
concierge config set elevenLabsVoiceId "EXAVITQu4vr4xnSDxMaL"
concierge config set anthropicApiKey "<key>"
```

## Documentation

See [SKILL.md](./SKILL.md) and [CALL-SETUP.md](./CALL-SETUP.md) for full setup and troubleshooting.

## License

MIT

### skills/phone-call/SKILL.md

---
name: phone-call
description: Make autonomous phone calls with AI voice using Twilio, Deepgram, and ElevenLabs
version: 1.2.0
triggers:
  - call
  - phone
  - dial
  - make a call
  - book by phone
  - call the hotel
  - call the restaurant
---

# Phone Call Skill

Make autonomous phone calls with a goal-driven AI agent. The AI handles the conversation until the goal is achieved.

## Prerequisites

1. **Required configuration:**
   ```bash
   concierge config set twilioAccountSid <your-sid>
   concierge config set twilioAuthToken <your-token>
   concierge config set twilioPhoneNumber <your-number>
   concierge config set deepgramApiKey <your-key>
   concierge config set elevenLabsApiKey <your-key>
   concierge config set elevenLabsVoiceId <voice-id>
   concierge config set anthropicApiKey <your-key>
   ```

2. **Optional for auto-managed ngrok:**
   ```bash
   concierge config set ngrokAuthToken <your-ngrok-token>
   ```

## Usage

### Basic call
```bash
concierge call "+1-555-123-4567" \
  --goal "Book a hotel room for February 15" \
  --name "John Smith" \
  --email "john@example.com" \
  --customer-phone "+1-555-444-1212" \
  --context "2 nights, king bed preferred"
```

### Interactive mode
```bash
concierge call "+1-555-123-4567" \
  --goal "Make a reservation" \
  --name "John Smith" \
  --email "john@example.com" \
  --customer-phone "+1-555-444-1212" \
  --interactive
```
In interactive mode, you type what the AI should say in real-time.

### Infrastructure behavior

- By default, `call` auto-starts `ngrok` and `server` if server is unavailable.
- Use `--no-auto-infra` to disable this and run everything manually.
- Auto-managed processes are stopped automatically when the call ends.
- Log files are written to:
  - `~/.config/concierge/call-runs/<run-id>/server.log`
  - `~/.config/concierge/call-runs/<run-id>/ngrok.log`

### Server management
```bash
# Check server status
concierge server status

# Start server
concierge server start --public-url <ngrok-url>

# Stop server
concierge server stop
```

## Preflight checks

Before dialing, the system validates:
- Local runtime dependencies (`ffmpeg` binary + MP3 decode support, plus `ngrok` if auto-infra is used)
- Twilio credentials/account status/from-number availability
- Deepgram API key/auth reachability
- ElevenLabs character quota sufficiency (estimated call budget)

## How It Works

1. CLI sends a call request with goal + customer identity details
2. The server places the call via Twilio
3. Audio streams bidirectionally via WebSocket
4. Deepgram transcribes human speech in real-time
5. Claude generates appropriate responses
6. ElevenLabs synthesizes speech for responses
7. Call continues until goal is achieved or human hangs up

## Examples

### Book a hotel reservation
```bash
concierge call "+1-800-HILTON" \
  --goal "Book a room for 2 nights" \
  --name "Sarah Johnson" \
  --email "sarah@example.com" \
  --customer-phone "+1-555-000-2222" \
  --context "Check-in: March 10, Guest: Sarah Johnson, King bed, non-smoking"
```

### Make a restaurant reservation
```bash
concierge call "+1-555-DINER" \
  --goal "Reserve a table for dinner" \
  --name "Garcia" \
  --email "garcia@example.com" \
  --customer-phone "+1-555-000-3333" \
  --context "Party of 4, 7:30 PM, Saturday, name: Garcia"
```

### Cancel an appointment
```bash
concierge call "+1-555-DOCTOR" \
  --goal "Cancel appointment" \
  --name "Mike Chen" \
  --email "mike@example.com" \
  --customer-phone "+1-555-000-4444" \
  --context "Patient: Mike Chen, Appointment on Tuesday at 2 PM"
```

## Supported Voice IDs

Some popular ElevenLabs voices:
- `EXAVITQu4vr4xnSDxMaL` - Rachel (default, conversational female)
- `pNInz6obpgDQGcFmaJgB` - Adam (conversational male)
- `21m00Tcm4TlvDq8ikWAM` - Rachel (narration)
- `AZnzlk1XvdvUeBnXmlld` - Domi (young female)

Set your preferred voice:
```bash
concierge config set elevenLabsVoiceId <voice-id>
```

## Latency

Target voice-to-voice latency: < 500ms

- Deepgram STT: ~150ms
- Response generation: ~100-200ms
- ElevenLabs TTS: ~75ms
- Network: ~50ms

## Troubleshooting

### Server won't start
- Check all config keys are set: `concierge config show`
- If using manual mode, ensure ngrok is running and URL is correct
- Check port 3000 is available

### Call not connecting
- Verify Twilio phone number is active
- Check Twilio account has sufficient balance
- Ensure ngrok URL is publicly accessible (manual mode)

### TTS fails mid-call
- Check ElevenLabs quota/credits.
- New preflight usually catches this before dialing.
- If it still happens, reduce prompt/context length or top up ElevenLabs.

### Audio quality issues
- ElevenLabs uses optimized phone call settings
- Deepgram uses the phone call model
- Audio is at 8kHz (telephone quality)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arein",
  "slug": "concierge",
  "displayName": "Travel Concierge CLI",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1770266807890,
    "commit": "https://github.com/clawdbot/skills/commit/1e548164fc2ed4c892c9c7a9e2a5263b274c9a45"
  },
  "history": []
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: false,
    environment: 'node',
    include: ['tests/**/*.test.ts'],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'json', 'html'],
      include: ['src/**/*.ts'],
      exclude: ['src/cli.ts', 'src/index.ts'],
    },
  },
});
```

