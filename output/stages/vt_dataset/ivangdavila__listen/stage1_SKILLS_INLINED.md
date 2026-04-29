---
name: "Listen"
description: "Improve transcription accuracy over time. Learn corrections, configure STT."
metadata: {"clawdbot":{"emoji":"👂","os":["linux","darwin","win32"]}}
---

## Active Listening

This skill auto-evolves. Track transcription errors and learn corrections.

**Rules:**
- Detect when transcribed text seems off (wrong context, garbled names)
- Learn from user corrections
- Confirm patterns after 2+ occurrences
- Keep entries ultra-compact
- Check `config.md` for OpenClaw STT setup, `criteria.md` for format

---

### Corrections
<!-- Mistranscriptions learned. Format: wrong → right (confidence) -->

### Patterns  
<!-- Recurring issues. Format: "pattern" -->

### Context
<!-- Domain-specific terms that get mangled. Format: "term" -->

### Never
<!-- False positives to ignore -->

---
*Empty sections = no corrections yet. Learn as you go.*

## [Additional Markdown]

### config.md

# OpenClaw STT Configuration

Reference only — consult when helping user set up STT.

## Quick Setup

```yaml
tools:
  media:
    audio:
      provider: "groq"  # groq | openai | local
      groq:
        apiKey: "gsk_..."
        model: "whisper-large-v3-turbo"
```

## Provider Selection

```
Fast + cheap? → groq (free tier available)
Already have OpenAI? → openai
Privacy/offline? → local whisper
```

| Provider | Cost | Speed | Accuracy |
|----------|------|-------|----------|
| groq | Free tier / cheap | Very fast | Good |
| openai | ~$0.006/min | Medium | Very good |
| local | Free | Slow (depends on hardware) | Varies by model |

## Provider Configs

**Groq (recommended):**
```yaml
groq:
  apiKey: "gsk_..."
  model: "whisper-large-v3-turbo"
```

**OpenAI:**
```yaml
openai:
  apiKey: "sk-..."
  model: "whisper-1"
```

**Local (requires whisper installed):**
```yaml
local:
  model: "turbo"  # tiny, base, small, medium, turbo
  language: "auto"
```

## Applying Changes

Use gateway config.patch to update STT settings.

### criteria.md

# Criteria for Transcription Corrections

Reference only — consult when deciding whether to add a correction.

## When to Add

**Immediate (1 occurrence):**
- User explicitly corrects: "I said X, not Y"
- User re-says something after confusion
- Proper noun clearly garbled

**After pattern (2+ occurrences):**
- Same word transcribed wrong multiple times
- Similar-sounding errors repeat

## When NOT to Add
- User misspoke (not transcription error)
- Ambiguous homophones in context
- One-off unclear audio

## Confidence Levels

- `(?)` — Single occurrence, uncertain
- `(likely)` — 2-3 occurrences  
- `(confirmed)` — User explicitly confirmed or 4+ occurrences

## How to Write Entries

**Ultra-compact:**

Corrections examples:
- `claw → Claw (confirmed)`
- `alpha bravo → Alpha Bravo (likely)`
- `next js → Next.js (?)`

Patterns examples:
- `brand names get lowercased`
- `technical terms split into words`
- `Spanish names anglicized`

Context examples:
- `Kubernetes`
- `PostgreSQL`
- `company-specific: Widenex`

Never examples:
- `their/there/they're — context-dependent`
- `to/too/two — ignore`

## Proactive Validation

When to ask before proceeding:
- Word doesn't fit context
- Name seems garbled
- Technical term misspelled in audio-typical way

Ask: "Did you mean [X]? This often gets transcribed as [Y]"

## Maintenance
- Keep SKILL.md under 35 lines
- Merge similar corrections
- Promote (?) → (likely) → (confirmed) as evidence grows


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "listen",
  "displayName": "Listen",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770845758325,
    "commit": "https://github.com/openclaw/skills/commit/60fc4a7f07d955489ff29b3e7af33fdc46198004"
  },
  "history": []
}
```

