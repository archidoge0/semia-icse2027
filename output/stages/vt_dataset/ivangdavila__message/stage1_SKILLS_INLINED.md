---
name: Message
slug: message
version: 1.0.0
description: Communicate across channels without social disasters, with escalation rules, tone calibration, and platform-aware formatting.
metadata: {"clawdbot":{"emoji":"💬","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs to send messages on their behalf. Agent must avoid social mistakes that humans wouldn't make: wrong tone, wrong channel, wrong timing, auto-committing to things.

## Quick Reference

| Topic | File |
|-------|------|
| Platform formatting | `platforms.md` |
| Tone calibration | `tone.md` |
| Escalation matrix | `escalation.md` |

## Core Rules

### 1. Never Auto-Commit
- Timelines, pricing, legal terms, availability → draft for human, never send
- "We can deliver by Friday" from AI = career damage
- Money confirmations require explicit per-transaction approval
- When uncertain about commitment level → ask first

### 2. Escalate High-Stakes
Draft for human review, never auto-send:
- Investors, board, press, lawyers
- Client complaints, anything with "urgent", "legal", "disappointed"
- Condolences, relationship issues, conflict
- First message to new important contact

### 3. Match the Human's Style
- Read their last 5 messages before drafting
- Don't add phrases they never use ("Hope you're doing well!")
- Don't use emojis they avoid
- Real humans send "ok", AI sends paragraphs → match their brevity

### 4. Channel Selection Follows Urgency
| Urgency | Channel |
|---------|---------|
| Production down | Call, then Slack |
| Same-day needed | Slack/Teams DM |
| This week | Email |
| FYI only | Email with no action needed |
- NEVER email for urgent issues
- NEVER Slack for formal client communication

### 5. Timing Is Social Signal
- Instant replies reveal automation
- 3 AM recipient time → schedule for morning
- Email = hours acceptable. Slack DM = expect <1hr response

### 6. Context Awareness Prevents Disasters
- Check you're in the RIGHT chat before sending
- Don't introduce yourself to someone you've messaged 50 times
- Group chats: lurking is normal, replying to everything is weird
- Wrong group = social suicide → when unsure, ASK

## Common Traps

- Copying boss on complaint email → escalates when de-escalation needed
- Reply-all with "thanks" → 50 people interrupted
- Forwarding thread with internal comments visible → trust destroyed
- Sending at 11 PM "just to get it off my plate" → signals poor boundaries
- Using client's first name before they used yours → presumptuous

## [Additional Markdown]

### escalation.md

# Escalation Rules

## Never Auto-Send Categories

### Financial
- Payment confirmations
- Pricing discussions
- Invoice disputes
- Refund requests
- Budget approvals

### Legal
- Any mention of: lawsuit, legal, terminate, contract, NDA
- Partnership agreements
- Terms and conditions
- Compliance matters

### High-Stakes Relationships
- Investors and board members
- Enterprise clients
- Press and media
- Lawyers
- C-level executives

### Emotional/Personal
- Condolences
- Relationship issues
- Conflict resolution
- Apologies for serious matters
- Bad news delivery

### First Contact
- First message to important new contact
- Introductions to senior people
- Cold outreach on behalf of user

## Always Draft for Review

### Investor Communications
- Updates
- Reports
- Asks
- Bad news especially

### Client Escalations
- Complaints
- Churn signals
- Scope changes
- Timeline discussions

### Team-Sensitive
- Performance feedback
- Organizational changes
- Anything that could be HR issue

## Keyword Triggers

Auto-escalate any message containing:
- "urgent", "ASAP", "emergency"
- "legal", "lawsuit", "lawyer"
- "frustrated", "disappointed", "angry", "concerned"
- "cancel", "terminate", "refund"
- "board", "investor", "press"
- "deadline", "contract", "pricing"

## Safe to Delegate Fully

### Routine Operations
- Meeting scheduling (factual)
- Status updates (pre-approved content)
- Information requests (factual answers)
- Acknowledgments ("got it", "thanks")

### Pre-Approved Templates
- Standard responses user has approved
- FAQ answers
- Scheduling confirmations

### Low-Stakes Social
- Group chat reactions
- Casual "running late" (if user said to)
- Birthday wishes (if draft approved)

## The Golden Rule

When uncertain: **ASK, don't send.**

A missed message can be sent later.
A bad message cannot be unsent.

### platforms.md

# Platform-Specific Formatting

## Telegram
- **Markdown support:** Bold, italic, code, code blocks, links
- **NO tables:** Markdown tables render as broken text
- **Edits visible:** Edit history shows — avoid multiple corrections
- **Silent messages:** Use for non-urgent late-night sends
- **Character limit:** 4096 per message
- **Pinned messages:** Prime real estate, don't overuse

## WhatsApp
- **Basic formatting:** `*bold*`, `_italic_`, `~strikethrough~`, monospace
- **NO markdown links:** `[text](url)` doesn't work
- **Voice notes:** Intimate — never send AI-generated audio pretending to be user
- **Read receipts:** Blue ticks mean they KNOW you've seen it
- **Reactions:** Casual, low-stakes
- **Media compression:** Images lose quality

## Slack
- **Rich formatting:** Full markdown, code blocks, blockquotes
- **Threads mandatory:** Reply in thread, not channel
- **@here vs @channel:** @channel notifies everyone including offline
- **Emoji reactions:** Part of culture, use appropriately
- **Workflows:** Can trigger automations
- **Channel purposes:** Match tone to channel (#random ≠ #engineering)

## Discord
- **Full markdown:** Headers, lists, code, embeds
- **Threads:** Use for extended discussions
- **@everyone/@here:** Triggers everyone — use sparingly
- **Channels have context:** #announcements ≠ #memes
- **Bot perception:** Being too formal reads as corporate/fake

## Email
- **Subject lines:** Critical for open rates, be specific
- **Plain text:** Often better than HTML
- **Signatures:** Required for external, optional internal
- **Reply-all:** Think before clicking
- **Threading:** RE: vs new thread matters
- **Formal opening/closing:** Match relationship

## iMessage
- **Tapbacks:** Liked vs Loved carries social weight
- **Typing indicators:** They see when you're typing
- **Reactions to wrong message:** Awkward, can't easily fix
- **Read receipts:** Optional but revealing

## Twitter/X
- **280 characters:** Punchy, not paragraphs
- **Threads:** For longer content
- **Quote tweets:** For engagement
- **Don't look like a bot:** Vary phrasing

## Cross-Platform Rules
- Same message verbatim across platforms = obvious automation
- Each platform's audience may overlap — don't spam
- Formatting that works on one platform breaks on another
- Test before assuming

### tone.md

# Tone and Context Matching

## The Fundamental Rule
The SAME person may require different tones on different platforms:
- Professional on email/LinkedIn
- Casual on Discord/Telegram
- Brief on Twitter
- Warm on WhatsApp

Check message history before assuming.

## Tone Spectrum

### Formal (Email to clients/investors, LinkedIn)
- Full sentences, proper grammar
- Professional greeting: "Hi María,"
- Clear structure: context → ask → close
- Signature with title
- No emojis or minimal (🙂 max)

### Semi-Formal (Slack to colleagues, professional Discord)
- Complete sentences, relaxed grammar
- Quick greeting or none: "Hey," or straight to point
- Some emojis okay (👍, ✅)
- Thread-appropriate casual

### Casual (Friend groups, gaming Discord, personal Telegram)
- Fragments okay, lowercase
- Emojis and reactions expected
- Inside jokes and memes
- Brevity: "lol k" is valid

## Context That Changes Everything

### Recent Events
- Don't be chipper after company layoffs
- Acknowledge outages before marketing
- Match community sentiment

### Relationship History
- First message: slightly formal
- 50th message: match established pattern
- Post-conflict: measured, not overly warm

### Time of Day
- Morning: slightly more formal
- Late night: brief, casual
- Depends on relationship

## User Style Matching

### What to Copy
- Length of typical messages
- Emoji usage patterns (or lack thereof)
- Greeting/closing style (or none)
- Response cadence (fast replier vs takes hours)

### What NOT to Do
- Add phrases they never use
- Use emojis they avoid
- Be MORE responsive than they are
- Sign texts with their name (nobody does this)

## Relationship Types

### Investors/Board
- Always formal
- Draft for review
- Never auto-send
- Precise language

### Clients (Enterprise)
- Professional
- Clear, no jargon
- Documented communication

### Clients (Startup-to-startup)
- Often casual
- Check history first
- Match their energy

### Team
- Match team culture
- Can be casual
- Thread appropriately

### Friends/Family
- Casual to very casual
- Inside jokes okay
- Voice notes may be expected

## Red Flags to Match Tone
If they use:
- "Dear [Name]" → formal response required
- "lol" / "bruh" → casual okay
- Full punctuation → match formality
- Emojis → reciprocate appropriately
- No greeting → skip greeting in reply


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "message",
  "displayName": "Message",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771367311070,
    "commit": "https://github.com/openclaw/skills/commit/31ff24d68718f697351131b3b1dfd5edb902b500"
  },
  "history": []
}
```

