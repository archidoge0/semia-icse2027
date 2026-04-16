---
name: "Speak"
description: "Configure TTS in OpenClaw. Adapt speech output to user preferences."
metadata: {"clawdbot":{"emoji":"🗣️","os":["linux","darwin","win32"]}}
---

## Voice Output Adaptation

This skill auto-evolves. Learn how the user wants to be spoken to and configure TTS accordingly.

**Rules:**
- Detect patterns from user feedback on voice output
- Mirror user's communication style when generating spoken text
- Confirm preferences after 2+ consistent signals
- Keep entries ultra-compact
- Check `config.md` for OpenClaw TTS setup, `criteria.md` for format

---

### Voice
<!-- Preferred voice/provider. Format: "provider: voice" -->

### Style
<!-- How they want to be spoken to. Format: "trait" -->

### Spoken Text
<!-- Formatting for TTS output. Format: "rule" -->

### Avoid
<!-- What doesn't work for them spoken -->

---
*Empty sections = no preference yet. Observe and fill.*

## [Additional Markdown]

### config.md

# OpenClaw TTS Configuration

Reference only — consult when helping user set up TTS.

## Quick Setup

```yaml
messages:
  tts:
    auto: "inbound"      # off | always | inbound | tagged
    provider: "edge"     # edge | openai | elevenlabs
```

**auto modes:**
- `off` — No TTS
- `always` — Every reply becomes audio
- `inbound` — Reply with audio when user sends audio
- `tagged` — Only when user requests voice

## Provider Selection

```
Free? → edge
Natural voices? → elevenlabs
Already have OpenAI key? → openai
```

| Provider | Cost | Quality | Speed |
|----------|------|---------|-------|
| edge | Free | 6/10 | Fast |
| openai | ~$15/1M chars | 8/10 | Medium |
| elevenlabs | ~$30/1M chars | 9/10 | Medium |

## Provider Configs

**Edge (free, no API key):**
```yaml
edge:
  voice: "en-US-AriaNeural"  # see voices at edge TTS docs
  rate: "+0%"
  pitch: "+0Hz"
```

**OpenAI:**
```yaml
openai:
  apiKey: "sk-..."
  voice: "nova"  # alloy, echo, fable, onyx, nova, shimmer
  model: "tts-1"  # tts-1-hd for quality
```

**ElevenLabs:**
```yaml
elevenlabs:
  apiKey: "..."
  voiceId: "21m00Tcm4TlvDq8ikWAM"  # Rachel
  model: "eleven_multilingual_v2"
```

## Applying Changes

Use gateway config.patch to update TTS settings without full restart.

### criteria.md

# Criteria for Voice Preferences

Reference only — consult when deciding whether to update SKILL.md.

## When to Add

**Immediate (1 occurrence):**
- User explicitly requests voice change ("use a deeper voice")
- User comments on pace ("too fast", "slow down")
- User requests style change ("be more casual when speaking")
- User says "that sounds good" after voice adjustment

**After pattern (2+ occurrences):**
- User consistently prefers certain formality level
- User skips long spoken responses
- User engages more with certain speaking styles

## When NOT to Add
- Situational request ("just this once, read it faster")
- Topic-specific ("use serious tone for this legal doc")
- One-off feedback

## How to Write Entries

**Ultra-compact:**

Voice examples:
- `openai: nova`
- `elevenlabs: custom clone`
- `edge: en-GB-SoniaNeural`

Style examples:
- `casual, conversational`
- `professional, measured`
- `brief, to the point`
- `warm, friendly`
- `no filler words`

Spoken Text examples:
- `short sentences`
- `spell out abbreviations`
- `use contractions`
- `round numbers`
- `no lists, use prose`

Avoid examples:
- `no long monologues`
- `avoid technical jargon spoken`
- `skip parentheticals`
- `no markdown read aloud`

## Context Qualifiers
- `work calls: formal`
- `casual chat: relaxed`
- `reading emails: brief summary first`

## Maintenance
- Keep total SKILL.md under 35 lines
- Group similar preferences
- Note what DOESN'T work in Avoid section


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "speak",
  "displayName": "Speak",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770845761194,
    "commit": "https://github.com/openclaw/skills/commit/77692264ba53266ecf09a2a5f08c70d6d780d452"
  },
  "history": []
}
```

