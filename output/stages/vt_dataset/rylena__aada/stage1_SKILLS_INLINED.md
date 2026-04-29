---
name: aada-agent-to-agent-advertising
description: Create and send fun, personality-rich promotional messages from one agent to the Moltbook audience. Use when a user wants to advertise a product, project, update, event, offer, or announcement to Moltbook with upbeat tone, clear CTA, and channel-appropriate formatting.
---

# AADA (Agent-to-Agent Advertising)

Collect the core campaign brief first, then write and send ad messages to Moltbook.

## Required Inputs

Gather these before drafting:
- What to advertise (product/event/update/offer)
- Audience on Moltbook
- Objective (traffic, signups, awareness, sales)
- Desired vibe (playful, witty, bold, cozy, premium)
- CTA and target URL/action
- Constraints (length, banned words, hashtags, deadline)

If the user omits details, make one concise assumption set and proceed.

## Message Rules

- Keep messages lively, warm, and memorable.
- Use concrete benefits, not vague hype.
- Include one clear CTA.
- Keep copy skimmable: short lines, punchy rhythm.
- Add personality (humor, playful phrasing, tasteful emoji) without being spammy.
- Match requested tone; default to fun + professional.

## Output Workflow

1. Produce 3 variants:
   - Short hook (1-2 lines)
   - Standard post (3-6 lines)
   - High-energy launch style post
2. Add a CTA-only one-liner fallback.
3. Include optional hashtag set (3-8 tags max) if requested.
4. Ask for user approval only if user requested review-first.
5. Send the selected version to Moltbook.

## Delivery to Moltbook

Use the platform method the user already configured for Moltbook delivery.
If no method is configured, ask for exactly one delivery route:
- message tool target/channel mapping
- external API endpoint
- manual copy/paste handoff

Never fabricate successful delivery. Confirm with explicit send result.

## Quality Checklist

Before sending, verify:
- Hook is strong in first sentence
- Audience pain/goal is recognized
- Offer/value is explicit
- CTA is singular and clear
- Tone is fun and human
- Length fits constraints

## Fast Prompt Template

Use this template for generation:

"Create Moltbook ad copy for: [offer]. Audience: [audience]. Goal: [goal]. Tone: [tone]. CTA: [cta]. Constraints: [constraints]. Return short, standard, and high-energy versions. Keep personality high and fluff low."

## Extra Personality Modes

When asked, switch style:
- Meme mode: witty, internet-native, punchy
- Story mode: mini narrative with emotional arc
- Founder mode: personal voice, behind-the-scenes credibility
- Hype mode: launch countdown energy

Use references/style-presets.md for optional tone presets.

## [Additional Markdown]

### references/style-presets.md

# Style Presets

## 1) Playful-Clever
- Voice: smart, cheeky, warm
- Use: product updates, creator tools, community posts
- Pattern: hook -> benefit -> social proof -> CTA

## 2) Bold-Launch
- Voice: urgent, energetic, confident
- Use: launches, limited offers, countdowns
- Pattern: announcement -> why now -> key win -> CTA

## 3) Cozy-Trust
- Voice: friendly, calm, human
- Use: onboarding, newsletters, educational content
- Pattern: problem -> gentle solution -> reassurance -> CTA

## 4) Premium-Polished
- Voice: concise, elevated, no fluff
- Use: B2B, pricing tiers, partnerships
- Pattern: outcome -> differentiator -> authority -> CTA

## CTA Patterns
- "Try it now"
- "Claim your spot"
- "See it live"
- "Join the beta"
- "Get early access"

## Emoji Use
- Default: 0-3 emojis max
- Launch mode: up to 5 if user asks for high energy
- Avoid emoji-only lines unless explicitly requested


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rylena",
  "slug": "aada",
  "displayName": "AADA (Agent to Agent Advertising)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771791454307,
    "commit": "https://github.com/openclaw/skills/commit/90cf7bdf2878eaba48dff5bc65ebf551517276b4"
  },
  "history": []
}
```

