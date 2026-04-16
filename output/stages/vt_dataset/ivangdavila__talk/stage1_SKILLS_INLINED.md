---
name: "Talk"
description: "Set up real-time voice conversations. Phone calls, voice agents, live speech."
metadata: {"clawdbot":{"emoji":"📞","os":["linux","darwin","win32"]}}
---

## Real-Time Voice Setup

Help users configure live voice conversations with OpenClaw.

**Rules:**
- Ask what they want: phone calls, web voice, or voice agent
- Check `config.md` for OpenClaw setup options
- Start with the simplest option that meets their needs
- Check `providers.md` for provider-specific setup

---

### Current Setup
<!-- What's configured. Format: "provider: status" -->

### Use Cases
<!-- What they use voice for. Format: "use case" -->

### Preferences
<!-- Voice settings that work. Format: "setting: value" -->

---
*Empty sections = not configured yet.*

## [Additional Markdown]

### config.md

# OpenClaw Voice Configuration

Reference only — consult when helping user set up real-time voice.

## Which Option?

```
Phone calls? → voice-call plugin (Twilio/Telnyx)
Web voice chat? → talk config (ElevenLabs)
Advanced (memory, cost tracking)? → phone-voice skill
```

## Option 1: ElevenLabs Conversational (`talk`)

Basic voice agent via ElevenLabs:

```yaml
talk:
  voiceId: "21m00Tcm4TlvDq8ikWAM"  # Rachel
  modelId: "eleven_turbo_v2"
  apiKey: "..."
  interruptOnSpeech: true  # stop when user talks
```

Works with ElevenLabs Conversational AI widgets.

## Option 2: Phone Calls (`voice-call` plugin)

Real phone calls via Twilio or Telnyx:

```yaml
plugins:
  entries:
    voice-call:
      enabled: true
      config:
        provider: "twilio"  # or telnyx
        fromNumber: "+15551234567"
        twilio:
          accountSid: "AC..."
          authToken: "..."
        tts:
          provider: "elevenlabs"  # or openai
        inboundPolicy: "allowlist"  # or pairing, open
        allowFrom:
          - "+15559876543"
```

Requires public webhook URL (ngrok or Tailscale funnel).

## Option 3: Advanced Integration

Install the `phone-voice` skill for:
- Caller ID authentication
- Voice PIN security
- Memory injection (MEMORY.md loaded into calls)
- Cost tracking per call
- Cloudflare tunnel (permanent URL)

```bash
clawhub install phone-voice
```

## Provider Comparison

| Feature | ElevenLabs | Twilio | Telnyx |
|---------|------------|--------|--------|
| Phone calls | ❌ | ✅ | ✅ |
| Web voice | ✅ | ❌ | ❌ |
| Cost | ~$0.05/min | ~$0.02/min | ~$0.01/min |
| Voice quality | Best | Good | Good |
| Latency | Low | Medium | Medium |

## Costs (Rough)

**Per-minute voice call:**
- Twilio/Telnyx: ~$0.02
- ElevenLabs TTS: ~$0.05
- Anthropic: ~$0.01
- **Total: ~$0.08/min**

Use inbound allowlist to control costs.

### providers.md

# Voice Provider Setup

Reference only — consult when user needs provider-specific help.

## Twilio

1. Create account: https://www.twilio.com/
2. Buy a phone number (Voice-capable)
3. Get Account SID + Auth Token from Console
4. Configure webhook URL for incoming calls

```yaml
twilio:
  accountSid: "AC..."
  authToken: "..."
```

**Webhook setup:**
- Voice calls need a public URL
- Use ngrok: `ngrok http 8013`
- Or Tailscale funnel: `tailscale funnel 8013`

## Telnyx

1. Create account: https://telnyx.com/
2. Buy a number + create Voice API connection
3. Get API Key + Connection ID

```yaml
telnyx:
  apiKey: "KEY..."
  connectionId: "..."
```

Lower cost than Twilio, similar quality.

## ElevenLabs (TTS + Conversational)

1. Create account: https://elevenlabs.io/
2. Get API key from Profile
3. For agents: use Conversational AI dashboard

```yaml
elevenlabs:
  apiKey: "..."
  voiceId: "21m00Tcm4TlvDq8ikWAM"  # Rachel
  modelId: "eleven_turbo_v2"
```

**Voices:**
- Rachel (default): warm, natural
- Use Voice Lab for custom/cloned

## OpenAI (TTS)

1. Get API key from OpenAI
2. Simpler setup, decent quality

```yaml
openai:
  apiKey: "sk-..."
  voice: "nova"  # alloy, echo, fable, onyx, shimmer
  model: "tts-1"  # tts-1-hd for quality
```

## Webhook Tunnels

Voice calls need public URLs for webhooks.

**ngrok (temporary):**
```bash
ngrok http 8013
# Use the https URL
```

**Tailscale funnel (permanent, requires Tailscale):**
```bash
tailscale funnel 8013
```

**Cloudflare tunnel (permanent, free):**
```bash
cloudflared tunnel --url http://localhost:8013
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "talk",
  "displayName": "Talk",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770846302474,
    "commit": "https://github.com/openclaw/skills/commit/d8b8830ab4939e9d46a3e08b1991bfb29e23b76b"
  },
  "history": []
}
```

