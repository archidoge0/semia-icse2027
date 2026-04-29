---
name: Vibe Marketing
slug: vibe-marketing
version: 1.0.0
description: Run marketing campaigns with AI automation. Covers content generation, workflow automation, copy that sounds human, and rapid testing.
metadata: {"clawdbot":{"emoji":"📣","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## What is Vibe Marketing

Marketing where you describe what you want and let AI generate content, copy, and campaigns. You iterate based on results rather than crafting every word manually. Inspired by vibe coding — same philosophy applied to marketing.

**Core principle:** Eliminate friction to achieve flow state. 80% time on creative direction, 20% on operations.

## Quick Reference

| Topic | File |
|-------|------|
| Content generation patterns | `content.md` |
| Workflow automation | `automation.md` |
| Copy that sounds human | `humanize.md` |
| Campaign testing framework | `testing.md` |
| Tools by use case | `tools.md` |

## Core Rules

### 1. Prompt with Brand Context
Generic prompts → generic output. Always include:
- Target audience (specific, not "everyone")
- Brand voice (3-5 adjectives or examples)
- Goal of the piece (awareness, conversion, engagement)
- Format constraints (length, platform, style)

Bad: "Write a LinkedIn post about our product"
Good: "LinkedIn post for B2B SaaS founders. Voice: direct, no fluff, slightly provocative. Goal: drive demo signups. Hook + 3 bullets + CTA. Under 200 words."

### 2. Show, Don't Describe Tone
Instead of saying "write in a friendly tone":
- Provide 2-3 examples of content you like
- Reference specific posts/ads that match desired vibe
- Give a "sounds like X, not like Y" comparison

### 3. Layer Human Elements
AI struggles with:
- Specific personal anecdotes
- Controversial or edgy takes
- Cultural references that resonate NOW
- Imperfect, authentic language

Always add: real stories, specific numbers from YOUR data, opinions only YOU can have.

### 4. Rapid Testing Over Perfection
Vibe marketing = speed + iteration. Launch fast, measure, adjust.
- Generate 5 variants, test 3, kill 2
- 48-hour feedback loops, not 2-week campaigns
- Use AI to generate A/B variants, not "final" copy

### 5. Automation with Checkpoints
Automate repetitive tasks but keep human approval on:
- Brand voice changes
- Controversial topics
- High-spend ad campaigns
- Customer-facing messaging

See `automation.md` for workflow patterns.

### 6. Detect AI-Sounding Copy
Red flags to edit out:
- "In today's fast-paced world..."
- "Let's dive in" / "Let's explore"
- "Game-changer" / "Revolutionary" / "Cutting-edge"
- Perfect parallel structure in every sentence
- Generic benefits without specifics
- Hedging language ("It's important to note...")

See `humanize.md` for fix patterns.

### 7. Platform-Native Content
Each platform has different vibes. Don't cross-post identical content:
- LinkedIn: Professional insight, personal story, contrarian take
- Twitter/X: Punchy, thread-friendly, engagement hooks
- Instagram: Visual-first, caption supports image
- Email: Personal, direct, one clear CTA

### 8. Compound Your Brand Knowledge
Create a "brand brief" document that grows:
- Voice examples that worked
- Phrases to avoid
- Audience insights from campaigns
- Winning hooks and CTAs

Feed this to AI in every session. Your competitive advantage = accumulated brand context.

### 9. When NOT to Vibe Market
- Crisis communications
- Legal/compliance-heavy content
- Deeply personal brand storytelling
- Sensitive customer issues

These need human judgment, not AI speed.

## [Additional Markdown]

### automation.md

# Workflow Automation

## The Vibe Marketing Stack

Three layers:
1. **LLMs** — Content generation (ChatGPT, Claude)
2. **Automation** — Workflow orchestration (Make, n8n, Zapier)
3. **Creative Tools** — Visual production (Canva, HeyGen)

## Common Automation Workflows

### Content Repurposing Pipeline
```
Trigger: New blog post published
→ AI: Extract 5 key insights
→ AI: Generate LinkedIn post from insight #1
→ AI: Generate Twitter thread from insights
→ Queue to scheduling tool
→ Human: Review before publish
```

### Social Listening + Response
```
Trigger: Brand mention detected
→ AI: Classify sentiment (positive/negative/question)
→ Branch:
  - Positive → Draft thank you reply
  - Question → Draft helpful response
  - Negative → Alert human, don't auto-reply
→ Human: Approve responses
```

### Email Nurture Generator
```
Trigger: New lead segment identified
→ AI: Generate 5-email sequence based on segment persona
→ Human: Review and edit
→ Load into email platform
→ Monitor: Flag low-performing emails for revision
```

### Ad Creative Scaling
```
Trigger: Weekly ad refresh needed
→ AI: Generate 10 headline variants
→ AI: Generate 5 description variants
→ Human: Select top combinations
→ Upload to ad platform
→ Monitor: Pause underperformers automatically
```

## Tools by Complexity

| Complexity | Tool | Best For |
|------------|------|----------|
| Simple | Zapier | Beginners, basic triggers |
| Medium | Make | Visual workflows, flexibility |
| Complex | n8n | Technical teams, self-hosted |
| Agent-based | Relay, Taskade | Multi-step autonomous tasks |

## Human Checkpoints

Always require human approval for:
- ❌ First message to a new audience
- ❌ Responses to complaints or negative feedback
- ❌ Content touching sensitive topics
- ❌ High-budget ad spend decisions
- ❌ Messaging that could be misread

Automate fully:
- ✅ Internal content digests
- ✅ Drafts for human review
- ✅ Data aggregation and reporting
- ✅ Scheduling and distribution
- ✅ A/B test variant generation

## Anti-Patterns

### Over-Automation
- Publishing without review leads to brand damage
- AI replies to customers feel cold
- Automation debt accumulates fast

### Under-Automation
- Still manually posting to 5 platforms
- Copy-pasting between tools
- Scheduling one post at a time

### Wrong Automation
- Automating things that need judgment
- Not automating things that are pure repetition

### content.md

# Content Generation Patterns

## The Context Stack

Build prompts in layers:

```
[Brand Context]
Company: [name], [what you do]
Audience: [specific persona]
Voice: [3-5 adjectives]
Examples of our voice: [2-3 links or pastes]

[Task Context]
Platform: [where this goes]
Goal: [what success looks like]
Format: [structure requirements]

[Specific Request]
Write: [exactly what you need]
```

## Content Type Patterns

### Social Posts
```
LinkedIn post for [persona].
Topic: [specific insight or story]
Structure: Hook (question or bold claim) + 3 supporting points + CTA
Tone: [adjective], like [example person/brand]
Length: [X] words max
```

### Email Sequences
```
Email [X] of [Y]-email sequence.
Goal of sequence: [nurture/convert/onboard]
This email's job: [specific action]
Previous email covered: [context]
Subject line style: [curiosity/benefit/urgency]
```

### Ad Copy
```
[Platform] ad for [audience].
Product: [what it does, core benefit]
Offer: [what they get]
Objection to overcome: [main hesitation]
Variations: Generate 3 with different hooks
```

### Blog/Long-form
```
Blog post outline for: [topic]
Target keyword: [if SEO]
Reader's current belief: [what they think now]
Reader's desired belief: [what we want them to think]
Unique angle: [why OUR take is different]
```

## Iteration Prompts

After first draft:
- "Make it shorter and punchier"
- "Remove any clichés or generic phrases"
- "Add a specific example or data point to paragraph 2"
- "Rewrite the hook with more tension"
- "Make it sound less like a marketer, more like a friend texting"

## Batch Generation

For content calendars:
```
Generate 10 LinkedIn post ideas for [topic cluster].
For each: one-line hook + 2-sentence expansion.
Mix: 3 contrarian takes, 3 how-tos, 2 personal stories, 2 observations.
```

Then select best 5 and expand individually.

### humanize.md

# Making AI Content Sound Human

## Red Flags: AI-Sounding Phrases

### Universal Openers (Delete These)
- "In today's fast-paced world..."
- "In the ever-evolving landscape of..."
- "It's no secret that..."
- "Have you ever wondered..."
- "Let me tell you a story..."
- "Picture this:"

### Buzzword Clusters (Replace with Specifics)
- "Game-changer" → What specifically changed?
- "Revolutionary" → How is it different?
- "Cutting-edge" → What edge? Why cutting?
- "Seamless" → Describe the actual experience
- "Unlock your potential" → Potential for what?
- "Take it to the next level" → What level? What changes?

### Hedging Language (Cut or Commit)
- "It's important to note that..."
- "It's worth mentioning..."
- "One could argue that..."
- "It's safe to say..."

Either say it directly or don't say it.

### Over-Structured Lists
AI loves perfect parallelism. Real humans don't always:
- Mix sentence lengths
- Break pattern occasionally
- Use fragments. Like this.
- Vary list item structure

## Humanization Techniques

### Add Imperfection
- Contractions (it's, don't, we're)
- Sentence fragments
- Starting sentences with "And" or "But"
- Conversational asides (in parentheses)

### Inject Specificity
Before: "We saw great results"
After: "We saw a 34% lift in 3 weeks"

Before: "Many customers love it"
After: "Sarah from Notion DM'd us: 'Finally something that works'"

### Add Opinion
AI hedges. Humans commit.
- "This is the best way to..." (not "This could be one approach...")
- "Don't do X" (not "You might want to consider avoiding X")
- "Most advice on this is wrong" (not "There are varying perspectives")

### Include Real Stories
AI can't make these up:
- "Last Tuesday, I got an email from..."
- "When we launched in 2023, we had 12 users..."
- "My co-founder's reaction was..."

## Edit Pass Checklist

After AI draft:
1. [ ] Read aloud — does it sound like you'd say it?
2. [ ] Find 3 generic phrases — replace with specifics
3. [ ] Add one personal detail or real number
4. [ ] Cut opening fluff — start with the point
5. [ ] Check: would you text this to a friend?

## Brand Voice Document

Keep a living doc with:
```
## We Sound Like
- [Example 1 with link]
- [Example 2 with link]

## We Don't Sound Like
- Corporate speak
- Buzzword-heavy marketing
- Overly enthusiastic

## Phrases We Use
- [Your signature phrases]

## Phrases We Avoid
- [Banned words/phrases]
```

Feed this to AI with every content request.

### testing.md

# Campaign Testing Framework

## The Vibe Testing Mindset

Traditional: Perfect → Launch → Hope
Vibe Marketing: Good enough → Launch → Learn → Iterate

Speed of learning > perfection of execution.

## 48-Hour Testing Cycles

### Day 1
Morning: Generate 5 variants with AI
Afternoon: Launch 3 best variants
Evening: First data starts coming in

### Day 2
Morning: Analyze early signals
Afternoon: Kill worst performer, double down on best
Evening: Generate next iteration based on learnings

### Day 3+
Repeat. Compound learnings.

## What to Test (Priority Order)

### High Impact
1. **Headlines/Hooks** — 80% of performance lives here
2. **Offers** — What you're promising
3. **Audiences** — Who sees it
4. **CTAs** — What you ask them to do

### Medium Impact
5. **Body copy** — Supporting content
6. **Images/Creative** — Visual elements
7. **Timing** — When it's delivered

### Low Impact (Stop A/B Testing)
- Button colors
- Minor word changes
- Font sizes

## AI-Assisted Variant Generation

```
I'm testing [ad/email/post] for [goal].
Current version: [paste]
Generate 4 variants:
1. Different emotional appeal
2. Different hook structure
3. Shorter/more direct version
4. Contrarian angle
```

## Interpreting Results

### Statistical Significance
- Minimum 100 conversions per variant for confidence
- 95% confidence = you can trust it
- <95% confidence = keep running or call it a tie

### Early Signals (Before Significance)
- CTR patterns after 1000 impressions
- Engagement rate differences >20%
- Clear winner emerging = can act early

### What to Track

| Funnel Stage | Metric |
|--------------|--------|
| Attention | Impressions, Reach |
| Interest | CTR, Engagement Rate |
| Desire | Time on page, Scroll depth |
| Action | Conversion rate, CPA |

## Learning Documentation

After each test:
```
## Test: [Name]
Date: [When]
Hypothesis: [What we thought]
Winner: [What won]
Margin: [By how much]
Learning: [Why we think it won]
Next test: [What this inspires]
```

Keep a "Test Learnings" doc. Over time, patterns emerge.

## Common Testing Mistakes

### Testing Too Many Variables
- Test ONE thing at a time
- Different headline + different image = you learn nothing

### Stopping Too Early
- "We got 10 conversions, B is winning!" ← No significance
- Wait for statistical confidence or time-box + accept uncertainty

### Not Acting on Results
- Test → Learn → Do nothing = waste
- Winner should become new control immediately

### Testing Low-Impact Elements
- Stop testing button colors
- Test your offer, not your font

### tools.md

# Vibe Marketing Tools

## Quick Selection Guide

| You need... | Best tool |
|-------------|-----------|
| Content writing | Claude, ChatGPT |
| Social trends + X posts | Grok |
| Simple automations | Zapier |
| Complex workflows | Make, n8n |
| Graphic design | Canva |
| Video generation | HeyGen |
| Brand identity | Looka |
| SEO content | Semrush |

## LLMs for Marketing

### ChatGPT
- **Best for:** General content, brainstorming, versatility
- **Strength:** Huge training data, image generation
- **Weakness:** Can be generic without strong prompting
- **Tip:** Use Custom GPTs for repeatable brand tasks

### Claude
- **Best for:** Long-form content, nuanced writing
- **Strength:** Better at tone matching, less robotic
- **Weakness:** Capacity limits on heavy use
- **Tip:** Use artifacts for iterative editing

### Grok
- **Best for:** Twitter/X content, real-time trends
- **Strength:** Direct X integration, trend awareness
- **Weakness:** Smaller general knowledge base
- **Tip:** Use for social listening and rapid-response content

## Automation Platforms

### Zapier
- **Best for:** Beginners, simple triggers
- **Strength:** 8000+ app integrations
- **Weakness:** Limited branching logic
- **Pricing:** Free tier, paid from $20/mo

### Make
- **Best for:** Visual thinkers, flexible workflows
- **Strength:** Powerful branching, good value
- **Weakness:** Learning curve for complex flows
- **Pricing:** Free tier, paid from $9/mo

### n8n
- **Best for:** Technical teams, privacy-conscious
- **Strength:** Self-hosted option, code-level control
- **Weakness:** Steeper learning curve
- **Pricing:** Free self-hosted, cloud from $20/mo

## Creative Tools

### Canva
- **Best for:** All visual content, non-designers
- **Strength:** Templates, Brand Kits, Magic Resize
- **Tip:** Set up Brand Kit first for consistency

### HeyGen
- **Best for:** Talking head videos without filming
- **Strength:** Realistic avatars, multiple languages
- **Use cases:** Explainer videos, social ads, tutorials

### Looka
- **Best for:** Brand identity from scratch
- **Strength:** AI logo + full brand kit generation
- **When to use:** New brands, rebrands on budget

## Workflow Examples

### Solo Marketer Stack
```
Claude (content) + Canva (design) + Zapier (automation)
Cost: ~$50/mo total
```

### Startup Team Stack
```
ChatGPT Teams + Make + Canva Pro + HeyGen
Cost: ~$150/mo total
```

### Agency/Advanced Stack
```
Multiple LLMs + n8n (self-hosted) + Full creative suite
Cost: Variable, but maximum flexibility
```

## Anti-Pattern: Tool Overload

More tools ≠ better marketing.
- Pick ONE LLM as primary
- Pick ONE automation platform
- Pick ONE design tool
- Add specialty tools only when needed

The goal is flow state, not tool switching.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "vibe-marketing",
  "displayName": "Vibe Marketing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771282748258,
    "commit": "https://github.com/openclaw/skills/commit/5dd8ee6ad4763133f63d5308809e616814fbf7a8"
  },
  "history": []
}
```

