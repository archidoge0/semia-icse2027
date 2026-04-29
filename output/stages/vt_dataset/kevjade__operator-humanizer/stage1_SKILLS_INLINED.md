---
name: humanizer-pro
description: Transform AI-generated text into authentic human writing. Detects and removes 24 AI patterns, replaces 500+ AI vocabulary terms, analyzes statistical signals (burstiness, vocabulary diversity), and injects personality through strategic misspellings, parenthetical asides, tangents, and random thoughts. Use when humanizing content, checking for AI tells, removing robotic patterns, adding natural voice, making text sound less polished, or when asked to write like a specific person. Works with social posts, articles, emails, marketing copy, documentation—any text that needs to sound genuinely human.
---

# Humanizer Pro

Transform AI-generated text into authentic human writing by removing robotic patterns and injecting natural personality.

## What This Skill Does

**Core Capabilities:**
- Detects 24 AI writing patterns (significance inflation, promotional language, filler phrases, etc.)
- Identifies 500+ AI vocabulary terms across 3 severity tiers
- Analyzes statistical signals (burstiness, type-token ratio, sentence uniformity)
- Removes chatbot artifacts and sycophantic tone
- **NEW:** Injects personality through parenthetical asides, strategic typos, tangents, and random thoughts

**Based on:** Wikipedia's "Signs of AI writing", Copyleaks research, and real-world pattern analysis.

## Quick Start

### Basic Humanization

When asked to humanize text:

1. **Scan for patterns** → Check all 24 patterns in `references/patterns.md`
2. **Check vocabulary** → Flag Tier 1/2/3 terms from `references/vocabulary.md`
3. **Analyze statistics** → Compute burstiness, TTR, sentence variance
4. **Rewrite** → Remove AI-isms, add personality
5. **Verify** → Read aloud, check if it sounds natural

### Adding Personality

Use the new personality injection features from `references/personality-injection.md`:

- **Parenthetical asides** → (honestly, this part gets me every time)
- **Strategic misspellings** → Natural typos that don't hurt credibility
- **Tangents** → "wait, that reminds me..." moments
- **Random thoughts** → Going off script with authentic reactions

## When to Use Each Component

### Always Check (Core Patterns)

- **Tier 1 vocabulary** → DEAD GIVEAWAYS, ban completely (delve, tapestry, vibrant, seamless, etc.)
- **Filler phrases** → "in order to" → "to", "due to the fact that" → "because"
- **Chatbot artifacts** → "Great question!", "I hope this helps!", "Let me know if..."
- **Generic conclusions** → "The future looks bright", "Exciting times lie ahead"

### Check When Relevant

- **Promotional language** → If writing about places, products, services
- **Significance inflation** → If discussing history, events, milestones
- **Vague attributions** → If making claims without sources
- **Em dash overuse** → If text has many — dashes — everywhere

### Advanced Analysis

For comprehensive humanization or when scoring text:

1. Read `references/patterns.md` → All 24 patterns with examples
2. Read `references/vocabulary.md` → Complete AI term database
3. Read `references/statistical-signals.md` → Burstiness, TTR, readability formulas
4. Read `references/personality-injection.md` → How to add human touches

## Core Principles

### Write Like a Human, Not a Press Release

- Use "is" and "has" freely — "serves as" is pretentious
- One qualifier per claim — don't stack hedges
- Name your sources or drop the claim
- End with something specific, not vague optimism

### Add Actual Personality

- **Have opinions** → React to facts, don't just report them
- **Vary rhythm** → Short. Then longer ones that meander a bit.
- **Acknowledge complexity** → "I genuinely don't know how to feel about this"
- **Let mess in** → Perfect structure feels algorithmic
- **Use contractions** → "don't", "won't", "it's" (natural speech)
- **Sentence fragments** → When it makes sense. Like this.

### Cut the Fat

Remove these automatically:
- "In order to" → "to"
- "Due to the fact that" → "because"
- "At this point in time" → "now"
- "It is important to note that" → (just say it)
- "In the event that" → "if"

## The 24 Patterns (Quick Reference)

For full details with examples, see `references/patterns.md`.

| # | Pattern | What to Watch For |
|---|---------|-------------------|
| 1 | Significance inflation | "marking a pivotal moment in the evolution of..." |
| 2 | Notability name-dropping | Listing media outlets without specific claims |
| 3 | Superficial -ing analyses | "...showcasing... reflecting... highlighting..." |
| 4 | Promotional language | "nestled", "breathtaking", "stunning", "renowned" |
| 5 | Vague attributions | "Experts believe", "Studies show", "Industry reports" |
| 6 | Formulaic challenges | "Despite challenges... continues to thrive" |
| 7 | AI vocabulary (500+ words) | "delve", "tapestry", "landscape", "showcase" |
| 8 | Copula avoidance | "serves as", "boasts" instead of "is", "has" |
| 9 | Negative parallelisms | "It's not just X, it's Y" |
| 10 | Rule of three | "innovation, inspiration, and insights" |
| 11 | Synonym cycling | "protagonist... main character... central figure..." |
| 12 | False ranges | "from the Big Bang to dark matter" |
| 13 | Em dash overuse | Too many — dashes — everywhere |
| 14 | Boldface overuse | Mechanical emphasis everywhere |
| 15 | Inline-header lists | "- Topic: Topic is discussed here" |
| 16 | Title Case headings | Every Main Word Capitalized |
| 17 | Emoji overuse | 🚀💡✅ decorating professional text |
| 18 | Curly quotes | "smart quotes" instead of "straight quotes" |
| 19 | Chatbot artifacts | "I hope this helps!", "Let me know if..." |
| 20 | Cutoff disclaimers | "As of my last training...", "While details are limited..." |
| 21 | Sycophantic tone | "Great question!", "You're absolutely right!" |
| 22 | Filler phrases | "In order to", "Due to the fact that" |
| 23 | Excessive hedging | "could potentially possibly", "might arguably" |
| 24 | Generic conclusions | "The future looks bright", "Exciting times lie ahead" |

## Vocabulary Tiers

### Tier 1 (Dead Giveaways - NEVER USE)
delve, tapestry, vibrant, crucial, comprehensive, meticulous, embark, robust, seamless, groundbreaking, leverage, synergy, transformative, paramount, multifaceted, myriad, cornerstone, reimagine, empower, catalyst, invaluable, bustling, nestled, realm

### Tier 2 (Suspicious - Use Sparingly)
furthermore, moreover, paradigm, holistic, utilize, facilitate, nuanced, illuminate, encompasses, catalyze, proactive, ubiquitous, quintessential

### Tier 3 (Context-Dependent - Watch Density)
landscape (abstract), journey (metaphorical), ecosystem, framework, roadmap, touchpoint, pain point, streamline, optimize, scalable

**See `references/vocabulary.md` for the complete 500+ term database.**

## Statistical Signals

Check these when doing comprehensive analysis:

| Signal | Human | AI | Why |
|--------|-------|----|----|
| Burstiness | 0.5-1.0 | 0.1-0.3 | Humans write in bursts; AI is metronomic |
| Type-token ratio | 0.5-0.7 | 0.3-0.5 | AI reuses vocabulary |
| Sentence length CoV | High | Low | AI makes same-length sentences |
| Trigram repetition | <0.05 | >0.10 | AI reuses 3-word phrases |

**See `references/statistical-signals.md` for formulas and implementation.**

## Personality Injection (NEW)

When asked to add human touches or make text sound less perfect:

### 1. Parenthetical Asides
Add authentic reactions in parentheses:
- **(honestly, this part gets me every time)**
- **(which, let's be real, is kind of absurd)**
- **(I still don't fully understand why)**

**Rule:** Use for genuine reactions, not filler. 1-3 per 500 words max.

### 2. Strategic Misspellings
Natural typos that don't hurt credibility:
- Acceptable: "teh" → "the", "recieve" → "receive", "definately" → "definitely"
- Avoid: Professional contexts, names, technical terms, key claims

**Rule:** 1-2 per 1000 words in casual contexts only.

### 3. Tangents and Going Off Script
Let thoughts wander naturally:
- "Speaking of which..."
- "That reminds me..."
- "Okay, slight tangent..."
- "Wait, this connects to..."

**Rule:** Allow 1-2 per longer piece (1000+ words).

### 4. Random Thoughts
Inject authentic human processing:
- "Honestly didn't think this would work but..."
- "I keep coming back to..."
- "There's something unsettling about..."
- "I genuinely don't know how to feel about this"

**Rule:** Use when genuine uncertainty or strong reaction fits.

**See `references/personality-injection.md` for comprehensive examples and context guidance.**

## Process

1. **Read the input text carefully**
2. **Identify all pattern instances** (use the 24-pattern checklist)
3. **Flag vocabulary issues** (Tier 1 = remove, Tier 2 = reduce, Tier 3 = watch density)
4. **Check statistics** (if comprehensive analysis requested)
5. **Rewrite problematic sections**
6. **Add personality** (if requested or if text is sterile)
7. **Verify naturally** (read aloud, check rhythm)
8. **Present humanized version** with brief change summary

## Example Transformation

### Before (AI-sounding)
Great question! Here is an overview of sustainable energy. Sustainable energy serves as an enduring testament to humanity's commitment to environmental stewardship, marking a pivotal moment in the evolution of global energy policy. In today's rapidly evolving landscape, these groundbreaking technologies are reshaping how nations approach energy production, underscoring their vital role in combating climate change. The future looks bright. I hope this helps!

### After (Humanized)
Solar panel costs dropped 90% between 2010 and 2023 (according to IRENA data). That single fact explains why adoption took off—it stopped being an ideological choice and became an economic one.

Germany gets 46% of its electricity from renewables now. The transition is happening, but it's messy and uneven, and the storage problem is still mostly unsolved.

### Changes Made
- Removed "Great question!" and "I hope this helps!" (chatbot artifacts)
- Removed "serves as an enduring testament" (significance inflation)
- Removed "marking a pivotal moment" (AI vocabulary)
- Removed "rapidly evolving landscape" (AI vocabulary)
- Removed "groundbreaking", "underscoring", "vital" (AI vocabulary)
- Removed "The future looks bright" (generic conclusion)
- Added specific data points and sources
- Added personal observation (parenthetical)
- Added acknowledgment of complexity
- Varied sentence rhythm

## Using the CLI Tool

The `scripts/humanize.js` tool provides command-line access:

```bash
# Score text (0-100, higher = more AI-like)
node scripts/humanize.js score "Your text here"

# Full analysis report
node scripts/humanize.js analyze -f draft.md

# Humanization suggestions
node scripts/humanize.js suggest article.txt

# Auto-fix common patterns
node scripts/humanize.js fix --autofix -f article.txt
```

## Always-On Mode

To make this skill's rules your default writing style (not just when explicitly asked to humanize):

1. Ban Tier 1 vocabulary completely from all writing
2. Kill filler phrases automatically
3. No sycophancy, chatbot artifacts, or generic conclusions
4. Vary sentence length, have opinions, use concrete specifics
5. If you wouldn't say it in conversation, don't write it

These rules can be added to SOUL.md or agent personality config for permanent application.

## Tips for Effective Humanization

- **Start with Tier 1 vocabulary** → Easiest wins, most obvious AI tells
- **Check for em dashes** → Quick scan for — overuse
- **Read the last paragraph** → Generic conclusions are common
- **Listen to rhythm** → Read aloud, hear if it sounds robotic
- **Don't over-polish** → Some imperfection is human
- **Match the context** → Formal documents need different treatment than social posts
- **Preserve meaning** → Remove patterns without changing core message

## Troubleshooting

**Text still sounds robotic after fixing patterns?**
→ You removed AI tells but didn't add personality. Review `references/personality-injection.md`.

**Humanization made text too casual?**
→ Personality injection should match context. Use fewer asides/typos in formal writing.

**Text is TOO perfect now?**
→ Add strategic imperfection: vary sentence length, include a tangent, acknowledge uncertainty.

**Not sure if a word is AI vocabulary?**
→ Check `references/vocabulary.md`. When in doubt, ask "Would I say this in conversation?"

## [Additional Markdown]

### references/examples.md

# Humanization Examples

Comprehensive before/after transformations showing how to detect and remove AI patterns while injecting personality.

---

## EXAMPLE 1: Blog Post (Full Transformation)

### Before (AI-generated, 87/100 AI score)

Great question! Here is a comprehensive overview of sustainable energy solutions. Sustainable energy serves as an enduring testament to humanity's commitment to environmental stewardship, marking a pivotal moment in the evolution of global energy policy. In today's rapidly evolving landscape, these groundbreaking technologies are reshaping how nations approach energy production—underscoring their vital role in combating climate change.

Moreover, the integration of renewable resources encompasses a multifaceted approach. Solar panels leverage photovoltaic technology to harness the power of sunlight. Wind turbines utilize aerodynamic principles to generate electricity. Additionally, hydroelectric systems facilitate clean energy production by harnessing water flow.

It's not just about reducing emissions; it's about transforming our entire energy paradigm. Industry reports suggest that renewable adoption will accelerate significantly. Experts believe this represents a major shift toward sustainability. The future looks bright as we continue this journey toward a cleaner tomorrow. I hope this helps!

### After (Humanized, 23/100 AI score)

Solar panel costs dropped 90% between 2010 and 2023, according to IRENA data. That single fact explains why adoption took off—it stopped being an ideological choice and became an economic one.

Germany gets 46% of its electricity from renewables now. The US hit 22% in 2023. China installed more solar in one year than most countries have total. (Honestly didn't think we'd move this fast.)

But here's the thing—the storage problem is still mostly unsolved. Solar works great during the day, but what about night? Batteries are getting cheaper, sure, but they're not cheap enough yet. I keep coming back to this: we're building a system that produces power when we don't need it and goes dark when we do.

Speaking of which, I talked to a grid engineer last month who said the real challenge isn't generation, it's distribution. How do you redesign a 100-year-old grid for two-way power flow? That's the question nobody's really answering yet.

The transition is happening, but it's messy and uneven. Some places are crushing it, others are barely started. Probably gonna take another 20-30 years to really sort out. (If we're being realistic, which most climate discourse isn't.)

### Changes Made

**Removed patterns:**
- ✅ "Great question!" and "I hope this helps!" (chatbot artifacts)
- ✅ "serves as an enduring testament" (significance inflation)
- ✅ "marking a pivotal moment" (significance inflation)
- ✅ "In today's rapidly evolving landscape" (AI phrase)
- ✅ "groundbreaking", "underscoring", "vital" (AI vocabulary)
- ✅ "Moreover", "Additionally" (AI transitions)
- ✅ "encompasses a multifaceted approach" (AI vocabulary stack)
- ✅ "leverage", "harness", "utilize", "facilitate" (copula avoidance)
- ✅ "It's not just about X, it's about Y" (negative parallelism)
- ✅ "paradigm" (Tier 2 vocabulary)
- ✅ "Industry reports suggest", "Experts believe" (vague attribution)
- ✅ "represents a major shift" (significance inflation)
- ✅ "The future looks bright", "journey toward" (generic conclusion)

**Added personality:**
- ✅ Specific data with sources (90% drop, IRENA)
- ✅ Parenthetical aside: (Honestly didn't think we'd move this fast)
- ✅ "here's the thing" (conversational transition)
- ✅ Authentic question: "but what about night?"
- ✅ Personal reaction: "I keep coming back to this"
- ✅ Tangent: "Speaking of which, I talked to..."
- ✅ Honest assessment: "messy and uneven"
- ✅ Strategic typo: "gonna" instead of "going to"
- ✅ Self-aware aside: (If we're being realistic...)

---

## EXAMPLE 2: Professional Email

### Before (AI-generated, 72/100 AI score)

Dear Team,

I hope this message finds you well. I wanted to reach out regarding the upcoming project initiative. As we embark on this transformative journey, it is crucial that we align our efforts to ensure seamless collaboration across all stakeholders.

The comprehensive roadmap we've developed serves as a testament to our commitment to excellence. Moreover, this innovative framework will facilitate enhanced productivity while fostering a culture of continuous improvement.

I look forward to leveraging this opportunity to drive meaningful impact. Please let me know if you have any questions or concerns. Thank you for your continued dedication.

Best regards

### After (Humanized, 31/100 AI score)

Team,

Quick update on the Q2 project: we've got the timeline finalized and need everyone aligned by Friday.

The plan is straightforward:
- March 15: Kick-off meeting
- April 1: First checkpoint
- May 15: Final delivery

I've shared the full project doc in the #projects channel. The key thing is making sure we're all on the same page about deliverables and who owns what.

Let me know by EOD Thursday if anything looks off or if you need more context on your piece. We've got a tight schedule but it's doable if we stay coordinated.

Thanks,

### Changes Made

**Removed patterns:**
- ✅ "I hope this message finds you well" (generic opening)
- ✅ "embark on this transformative journey" (AI phrase stack)
- ✅ "it is crucial that we align" (AI vocabulary)
- ✅ "ensure seamless collaboration" (AI vocabulary)
- ✅ "stakeholders" (overused)
- ✅ "comprehensive roadmap serves as a testament" (AI phrase)
- ✅ "Moreover" (AI transition)
- ✅ "innovative framework will facilitate" (AI vocabulary stack)
- ✅ "fostering a culture of" (AI phrase)
- ✅ "leverage this opportunity to drive meaningful impact" (AI word salad)
- ✅ "Please let me know if you have any questions" (generic)
- ✅ "continued dedication" (filler)

**Added personality:**
- ✅ Direct opening: "Quick update on..."
- ✅ Specific timeline with dates
- ✅ Conversational: "The plan is straightforward"
- ✅ Concrete action: "shared the full project doc"
- ✅ Plain language: "making sure we're all on the same page"
- ✅ Specific deadline: "EOD Thursday"
- ✅ Honest assessment: "tight schedule but it's doable"

---

## EXAMPLE 3: Social Media Post

### Before (AI-generated, 91/100 AI score)

In today's rapidly evolving digital landscape, content creation serves as a crucial cornerstone for success. Leveraging innovative AI tools can help streamline your workflow—enhancing productivity while fostering creativity.

It's not just about creating content; it's about crafting meaningful narratives that resonate with your audience. By harnessing these groundbreaking technologies, creators can unlock new opportunities for engagement and growth.

The future of content creation looks bright! 🚀✨

### After (Humanized, 18/100 AI score)

i just built a content database that remembers everything i've ever posted.
⁣
cost me like $6/month on supabase. took maybe 3 hours to set up. (honestly didn't think this would work but here we are)
⁣
now when i write something new, i can search my entire archive. no more rewriting the same thread 5 different ways because i forgot i already said it.
⁣
side note—realizing i've been saying basically the same 10 things for 2 years. kinda humbling ngl.
⁣
anyone else track their content like this or just me?

### Changes Made

**Removed patterns:**
- ✅ "In today's rapidly evolving digital landscape" (AI opening)
- ✅ "serves as a crucial cornerstone" (AI phrase)
- ✅ "Leveraging innovative AI tools" (AI vocabulary)
- ✅ "streamline your workflow" (generic business speak)
- ✅ "enhancing productivity while fostering creativity" (AI phrase)
- ✅ Em dash usage
- ✅ "It's not just about X, it's about Y" (negative parallelism)
- ✅ "crafting meaningful narratives" (vague AI speak)
- ✅ "harnessing these groundbreaking technologies" (AI vocabulary stack)
- ✅ "unlock new opportunities" (generic phrase)
- ✅ "The future looks bright!" (generic conclusion)
- ✅ Emoji overuse (🚀✨)

**Added personality:**
- ✅ Lowercase "i" (casual social style)
- ✅ ⁣ spacing (Kevin's signature format)
- ✅ Specific tech stack: "supabase"
- ✅ Specific cost: "$6/month"
- ✅ Specific time: "3 hours to set up"
- ✅ Parenthetical aside: (honestly didn't think this would work)
- ✅ Tangent: "side note—realizing..."
- ✅ Self-aware admission: "kinda humbling"
- ✅ Strategic typos: "ngl" (not gonna lie)
- ✅ Engagement question: "anyone else... or just me?"

---

## EXAMPLE 4: Technical Documentation

### Before (AI-generated, 68/100 AI score)

The Authentication Module serves as the cornerstone of our security architecture, providing robust user verification mechanisms. This comprehensive solution encompasses multiple authentication strategies—including OAuth 2.0, JWT tokens, and session-based approaches—facilitating seamless integration across all platforms.

Our innovative framework leverages industry best practices to ensure optimal security while maintaining a user-friendly experience. Moreover, the system boasts advanced features such as two-factor authentication, rate limiting, and automated threat detection.

Implementation is straightforward. Simply integrate the module into your existing codebase, and the authentication pipeline will handle all security concerns automatically.

### After (Humanized, 29/100 AI score)

## Authentication Module

Handles user login, session management, and token verification.

**Supported methods:**
- OAuth 2.0 (Google, GitHub, Microsoft)
- JWT tokens (access + refresh)
- Session cookies (legacy support)

**Security features:**
- Two-factor authentication (TOTP)
- Rate limiting (10 attempts per minute)
- Automatic threat detection (flags suspicious IPs)

### Installation

```bash
npm install @yourorg/auth
```

### Basic usage

```javascript
const auth = require('@yourorg/auth');

auth.configure({
  providers: ['google', 'github'],
  jwt: { secret: process.env.JWT_SECRET },
  session: { maxAge: 7200 }
});
```

The module automatically handles token refresh, session cleanup, and logout. See the API reference for advanced configuration options.

### Changes Made

**Removed patterns:**
- ✅ "serves as the cornerstone" (copula avoidance)
- ✅ "providing robust user verification mechanisms" (AI vocabulary)
- ✅ "comprehensive solution encompasses" (AI phrase)
- ✅ Em dashes
- ✅ "facilitating seamless integration" (AI vocabulary)
- ✅ "innovative framework leverages" (AI vocabulary stack)
- ✅ "industry best practices" (generic phrase)
- ✅ "ensure optimal security" (AI phrase)
- ✅ "Moreover" (AI transition)
- ✅ "boasts advanced features" (promotional language)

**Added clarity:**
- ✅ Direct heading structure
- ✅ Plain language description
- ✅ Specific providers listed
- ✅ Concrete limits: "(10 attempts per minute)"
- ✅ Code examples with actual implementation
- ✅ Simple installation instructions
- ✅ Clear feature list without hype

---

## EXAMPLE 5: Product Description

### Before (AI-generated, 94/100 AI score)

Introducing our groundbreaking productivity platform—a seamless, intuitive, and powerful solution designed to transform how teams collaborate. Nestled at the intersection of innovation and usability, this revolutionary tool serves as a testament to our commitment to excellence.

Our comprehensive suite boasts cutting-edge features that empower users to unlock their full potential. Leveraging AI-driven insights, the platform facilitates enhanced decision-making while fostering a culture of continuous improvement. It's not just software; it's a paradigm shift in productivity.

With our robust framework, teams can streamline workflows, optimize processes, and drive meaningful impact across all touchpoints. The future of work is here—and it's transformative. Join thousands of satisfied customers on this exciting journey toward operational excellence.

### After (Humanized, 22/100 AI score)

## Teamwork - Project management that actually makes sense

Most project tools are either too simple (glorified to-do lists) or too complex (takes a week to learn). We built something in the middle.

**What it does:**
- Tracks tasks, deadlines, and who's working on what
- Shows project status at a glance (no digging through menus)
- Syncs with Slack, email, and calendar
- AI suggests deadlines based on your team's actual speed (not fantasy timelines)

**Who it's for:**
- Teams of 5-50 people
- Anyone tired of 17 different tools for one project
- People who want to spend less time updating status and more time actually working

**What people say:**
"Switched from Asana and our status meetings went from 45 minutes to 10." - Sarah K., Design lead

"Finally, a tool that doesn't require a PhD to use." - Mike T., Engineering manager

Try it free for 14 days. No credit card, no sales call required. If it doesn't work for you, no hard feelings.

### Changes Made

**Removed patterns:**
- ✅ "groundbreaking", "seamless", "intuitive", "powerful" (promotional stack)
- ✅ "Nestled at the intersection of" (AI phrase)
- ✅ "revolutionary tool serves as a testament" (significance inflation)
- ✅ "comprehensive suite boasts" (promotional language)
- ✅ "cutting-edge features that empower" (AI vocabulary)
- ✅ "unlock their full potential" (generic phrase)
- ✅ "Leveraging AI-driven insights" (AI vocabulary)
- ✅ "facilitates enhanced decision-making" (AI phrase)
- ✅ "fostering a culture of" (AI phrase)
- ✅ "It's not just X, it's Y" (negative parallelism)
- ✅ "paradigm shift" (Tier 2 vocabulary)
- ✅ "robust framework" (AI vocabulary)
- ✅ "streamline workflows, optimize processes" (generic business speak)
- ✅ "drive meaningful impact across all touchpoints" (AI word salad)
- ✅ "The future is here", "transformative", "journey", "excellence" (generic conclusion)

**Added personality:**
- ✅ Honest positioning: "in the middle"
- ✅ Self-aware: "(glorified to-do lists)" and "(fantasy timelines)"
- ✅ Specific use case: "Teams of 5-50 people"
- ✅ Real customer quotes with names and roles
- ✅ Conversational tone: "no hard feelings"
- ✅ Concrete benefit: "45 minutes to 10"
- ✅ Parenthetical asides throughout

---

## EXAMPLE 6: Academic Abstract (Context-Appropriate)

### Before (AI-generated, 71/100 AI score)

This groundbreaking study delves into the intricate tapestry of neural network architectures, underscoring their pivotal role in modern machine learning. Leveraging a comprehensive dataset, we showcase how innovative approaches can facilitate enhanced model performance. Our robust framework encompasses multiple paradigms, fostering deeper insights into the evolving landscape of AI research. The findings serve as a testament to the transformative potential of this methodology, marking a significant milestone in the field.

### After (Humanized, 34/100 AI score)

We trained three neural network architectures (ResNet-50, EfficientNet, and Vision Transformer) on ImageNet-1K to compare performance under different computational constraints. Results show that Vision Transformers achieve 2.3% higher accuracy than ResNet-50 when using equivalent FLOPs, but require 40% more training time.

We also tested scaling behavior: ViT performance improves consistently with dataset size, while ResNet plateaus after 500K samples. This suggests transformer-based architectures are better suited for large-scale applications where training time is less constrained.

The complete training logs, model weights, and evaluation scripts are available at github.com/username/nn-comparison.

### Changes Made

**Note:** Academic writing requires more formality, so we removed AI tells while preserving appropriate technical language.

**Removed patterns:**
- ✅ "groundbreaking study delves into" (AI opening)
- ✅ "intricate tapestry of" (AI metaphor)
- ✅ "underscoring their pivotal role" (significance inflation)
- ✅ "Leveraging" (overused verb)
- ✅ "showcase how innovative approaches can facilitate" (AI phrase)
- ✅ "robust framework encompasses multiple paradigms" (AI vocabulary stack)
- ✅ "fostering deeper insights" (AI phrase)
- ✅ "evolving landscape of" (AI phrase)
- ✅ "serves as a testament to" (significance inflation)
- ✅ "transformative potential" (AI vocabulary)
- ✅ "marking a significant milestone" (AI phrase)

**Added clarity:**
- ✅ Specific architectures named upfront
- ✅ Concrete dataset (ImageNet-1K)
- ✅ Quantified results (2.3%, 40%, 500K)
- ✅ Clear finding statements
- ✅ Reproducibility information (GitHub link)
- ✅ Direct language without hype

**Preserved appropriate academic elements:**
- ✅ Third-person voice
- ✅ Technical terminology
- ✅ Formal structure
- ✅ Passive voice where standard

---

## QUICK REFERENCE: Pattern Detection

Use this checklist on any text:

**30-second scan:**
- [ ] Check first sentence for "In today's..." or chatbot greeting
- [ ] Scan for "serves as", "boasts", "leverage", "delve", "tapestry"
- [ ] Count em dashes (—)
- [ ] Check last paragraph for "future looks bright"

**2-minute scan:**
- [ ] Search for all Tier 1 vocabulary
- [ ] Look for "It's not just X, it's Y" patterns
- [ ] Check for vague attributions ("experts believe", "studies show")
- [ ] Count groups of three
- [ ] Look for promotional adjectives (nestled, breathtaking, vibrant)

**If 5+ patterns detected:** Very likely AI. Rewrite completely.
**If 2-4 patterns detected:** Possibly AI or AI-assisted. Fix the patterns.
**If 0-1 patterns detected:** Likely human or well-edited AI.

### references/patterns.md

# The 24 AI Writing Patterns

Comprehensive guide to detecting and removing AI writing patterns. Based on Wikipedia's "Signs of AI writing" page and Copyleaks research.

---

## CONTENT PATTERNS

### Pattern 1: Undue Emphasis on Significance, Legacy, and Broader Trends

**What it is:** LLM writing puffs up importance by adding statements about how arbitrary aspects represent or contribute to a broader topic.

**Words to watch:**
- stands/serves as
- is a testament/reminder
- a vital/significant/crucial/pivotal/key role/moment
- underscores/highlights its importance/significance
- reflects broader
- symbolizing its ongoing/enduring/lasting
- contributing to the
- setting the stage for
- marking/shaping the
- represents/marks a shift
- key turning point
- evolving landscape
- focal point
- indelible mark
- deeply rooted

**Before:**
The Statistical Institute of Catalonia was officially established in 1989, marking a pivotal moment in the evolution of regional statistics in Spain. This initiative was part of a broader movement across Spain to decentralize administrative functions and enhance regional governance.

**After:**
The Statistical Institute of Catalonia was established in 1989 to collect and publish regional statistics independently from Spain's national statistics office.

**Why it works:** Removes inflated significance, states facts directly, drops vague "broader movement" claims.

---

### Pattern 2: Undue Emphasis on Notability and Media Coverage

**What it is:** LLMs hit readers over the head with claims of notability, often listing sources without context.

**Words to watch:**
- independent coverage
- local/regional/national media outlets
- written by a leading expert
- active social media presence
- featured in [list of outlets]

**Before:**
Her views have been cited in The New York Times, BBC, Financial Times, and The Hindu. She maintains an active social media presence with over 500,000 followers.

**After:**
In a 2024 New York Times interview, she argued that AI regulation should focus on outcomes rather than methods.

**Why it works:** Cites specific coverage with actual content instead of name-dropping outlets. Removes social media follower count (irrelevant metric).

---

### Pattern 3: Superficial Analyses with -ing Endings

**What it is:** AI chatbots tack present participle ("-ing") phrases onto sentences to add fake depth.

**Words to watch:**
- highlighting/underscoring/emphasizing...
- ensuring...
- reflecting/symbolizing...
- contributing to...
- cultivating/fostering...
- encompassing...
- showcasing...

**Before:**
The temple's color palette of blue, green, and gold resonates with the region's natural beauty, symbolizing Texas bluebonnets, the Gulf of Mexico, and the diverse Texan landscapes, reflecting the community's deep connection to the land.

**After:**
The temple uses blue, green, and gold colors. The architect said these were chosen to reference local bluebonnets and the Gulf coast.

**Why it works:** Removes stacked -ing phrases, attributes claim to specific source, cuts vague "deep connection" language.

---

### Pattern 4: Promotional and Advertisement-like Language

**What it is:** LLMs have serious problems keeping a neutral tone, especially for "cultural heritage" topics.

**Words to watch:**
- boasts a
- vibrant
- rich (figurative)
- profound
- enhancing its
- showcasing
- exemplifies
- commitment to
- natural beauty
- nestled
- in the heart of
- groundbreaking (figurative)
- renowned
- breathtaking
- must-visit
- stunning

**Before:**
Nestled within the breathtaking region of Gonder in Ethiopia, Alamata Raya Kobo stands as a vibrant town with a rich cultural heritage and stunning natural beauty.

**After:**
Alamata Raya Kobo is a town in the Gonder region of Ethiopia, known for its weekly market and 18th-century church.

**Why it works:** Removes promotional adjectives (breathtaking, vibrant, stunning), replaces with specific notable features.

---

### Pattern 5: Vague Attributions and Weasel Words

**What it is:** AI chatbots attribute opinions to vague authorities without specific sources.

**Words to watch:**
- Industry reports
- Observers have cited
- Experts argue
- Some critics argue
- several sources/publications (when few cited)
- Studies show
- Research indicates
- It is widely believed

**Before:**
Due to its unique characteristics, the Haolai River is of interest to researchers and conservationists. Experts believe it plays a crucial role in the regional ecosystem.

**After:**
The Haolai River supports several endemic fish species, according to a 2019 survey by the Chinese Academy of Sciences.

**Why it works:** Names specific source, cites specific finding, removes vague "experts believe" claim.

---

### Pattern 6: Outline-like "Challenges and Future Prospects" Sections

**What it is:** Many LLM-generated articles include formulaic "Challenges" sections.

**Words to watch:**
- Despite its... faces several challenges...
- Despite these challenges
- Challenges and Legacy
- Future Outlook
- Looking ahead
- Moving forward

**Before:**
Despite its industrial prosperity, Korattur faces challenges typical of urban areas, including traffic congestion and water scarcity. Despite these challenges, with its strategic location and ongoing initiatives, Korattur continues to thrive as an integral part of Chennai's growth.

**After:**
Traffic congestion increased after 2015 when three new IT parks opened. The municipal corporation began a stormwater drainage project in 2022 to address recurring floods.

**Why it works:** Replaces formulaic structure with specific facts, dates, and causes. Removes "thriving" boilerplate.

---

## LANGUAGE AND GRAMMAR PATTERNS

### Pattern 7: Overused "AI Vocabulary" Words

**What it is:** These words appear far more frequently in post-2023 text. They often co-occur.

**High-frequency AI words:**
- Additionally
- align with
- crucial
- delve
- emphasizing
- enduring
- enhance
- fostering
- garner
- highlight (verb)
- interplay
- intricate/intricacies
- key (adjective)
- landscape (abstract noun)
- pivotal
- showcase
- tapestry (abstract noun)
- testament
- underscore (verb)
- valuable
- vibrant

**Before:**
Additionally, a distinctive feature of Somali cuisine is the incorporation of camel meat. An enduring testament to Italian colonial influence is the widespread adoption of pasta in the local culinary landscape, showcasing how these dishes have integrated into the traditional diet.

**After:**
Somali cuisine also includes camel meat, which is considered a delicacy. Pasta dishes, introduced during Italian colonization, remain common, especially in the south.

**Why it works:** Replaces "Additionally" with "also", removes "enduring testament", "landscape", "showcasing", uses simple "is" and "includes".

---

### Pattern 8: Avoidance of "is"/"are" (Copula Avoidance)

**What it is:** LLMs substitute elaborate constructions for simple copulas.

**Words to watch:**
- serves as/stands as/marks/represents [a]
- boasts/features/offers [a]

**Before:**
Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet.

**After:**
Gallery 825 is LAAA's exhibition space for contemporary art. The gallery has four rooms totaling 3,000 square feet.

**Why it works:** Uses simple "is" and "has" instead of elaborate "serves as", "features", "boasts".

---

### Pattern 9: Negative Parallelisms

**What it is:** Constructions like "Not only...but..." or "It's not just about..., it's..." are overused.

**Phrases to watch:**
- It's not just X, it's Y
- Not only X, but Y
- It's not about X, it's about Y
- Not merely X, but Y

**Before:**
It's not just about the beat riding under the vocals; it's part of the aggression and atmosphere. It's not merely a song, it's a statement.

**After:**
The heavy beat adds to the aggressive tone.

**Why it works:** Direct statement instead of rhetorical contrast. Cuts unnecessary emphasis.

---

### Pattern 10: Rule of Three Overuse

**What it is:** LLMs force ideas into groups of three to appear comprehensive.

**Before:**
The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights.

**After:**
The event includes talks and panels. There's also time for informal networking between sessions.

**Why it works:** Natural grouping (talks + panels), doesn't force third item. Second sentence varied structure.

---

### Pattern 11: Elegant Variation (Synonym Cycling)

**What it is:** AI has repetition-penalty code causing excessive synonym substitution.

**Before:**
The protagonist faces many challenges. The main character must overcome obstacles. The central figure eventually triumphs. The hero returns home.

**After:**
The protagonist faces many challenges but eventually triumphs and returns home.

**Why it works:** Uses one consistent term instead of cycling through synonyms unnecessarily.

---

### Pattern 12: False Ranges

**What it is:** LLMs use "from X to Y" constructions where X and Y aren't on a meaningful scale.

**Before:**
Our journey through the universe has taken us from the singularity of the Big Bang to the grand cosmic web, from the birth and death of stars to the enigmatic dance of dark matter.

**After:**
The book covers the Big Bang, star formation, and current theories about dark matter.

**Why it works:** Lists topics directly instead of forcing them into false "from X to Y" ranges.

---

## STYLE PATTERNS

### Pattern 13: Em Dash Overuse

**What it is:** LLMs use em dashes (—) more than humans, mimicking "punchy" sales writing.

**Before:**
The term is primarily promoted by Dutch institutions—not by the people themselves. You don't say "Netherlands, Europe" as an address—yet this mislabeling continues—even in official documents.

**After:**
The term is primarily promoted by Dutch institutions, not by the people themselves. You don't say "Netherlands, Europe" as an address, yet this mislabeling continues in official documents.

**Why it works:** Uses commas and periods instead of em dashes. Maintains flow without over-punctuation.

---

### Pattern 14: Overuse of Boldface

**What it is:** AI chatbots emphasize phrases in boldface mechanically.

**Before:**
It blends **OKRs** (Objectives and Key Results), **KPIs** (Key Performance Indicators), and visual strategy tools such as the **Business Model Canvas (BMC)** and **Balanced Scorecard (BSC)**.

**After:**
It blends OKRs, KPIs, and visual strategy tools like the Business Model Canvas and Balanced Scorecard.

**Why it works:** Removes unnecessary bold emphasis, lets content speak for itself.

---

### Pattern 15: Inline-Header Vertical Lists

**What it is:** AI outputs lists where items start with bolded headers followed by colons.

**Before:**
- **User Experience:** The user experience has been significantly improved with a new interface.
- **Performance:** Performance has been enhanced through optimized algorithms.
- **Security:** Security has been strengthened with end-to-end encryption.

**After:**
The update improves the interface, speeds up load times through optimized algorithms, and adds end-to-end encryption.

**Why it works:** Converts mechanical list to natural prose. Removes redundant header words.

---

### Pattern 16: Title Case in Headings

**What it is:** AI chatbots capitalize all main words in headings.

**Before:**
## Strategic Negotiations And Global Partnerships

**After:**
## Strategic negotiations and global partnerships

**Why it works:** Uses sentence case (only first word capitalized), which is more common in modern writing.

---

### Pattern 17: Emojis

**What it is:** AI chatbots often decorate headings or bullet points with emojis.

**Before:**
🚀 Launch Phase: The product launches in Q3
💡 Key Insight: Users prefer simplicity
✅ Next Steps: Schedule follow-up meeting

**After:**
The product launches in Q3. User research showed a preference for simplicity. Next step: schedule a follow-up meeting.

**Why it works:** Removes decorative emojis, converts to natural prose.

---

### Pattern 18: Curly Quotation Marks

**What it is:** ChatGPT uses curly quotes ("...") instead of straight quotes ("...").

**Before:**
He said "the project is on track" but others disagreed.

**After:**
He said "the project is on track" but others disagreed.

**Why it works:** Uses straight quotes (standard in most writing).

---

## COMMUNICATION PATTERNS

### Pattern 19: Collaborative Communication Artifacts

**What it is:** Text meant as chatbot correspondence gets pasted as content.

**Words to watch:**
- I hope this helps
- Of course!
- Certainly!
- You're absolutely right!
- Would you like...
- let me know
- here is a...

**Before:**
Here is an overview of the French Revolution. I hope this helps! Let me know if you'd like me to expand on any section.

**After:**
The French Revolution began in 1789 when financial crisis and food shortages led to widespread unrest.

**Why it works:** Removes chatbot framing, presents content directly.

---

### Pattern 20: Knowledge-Cutoff Disclaimers

**What it is:** AI disclaimers about incomplete information get left in text.

**Words to watch:**
- as of [date]
- Up to my last training update
- While specific details are limited/scarce...
- based on available information...

**Before:**
While specific details about the company's founding are not extensively documented in readily available sources, it appears to have been established sometime in the 1990s.

**After:**
The company was founded in 1994, according to its registration documents.

**Why it works:** Removes uncertainty disclaimer, provides specific fact with source.

---

### Pattern 21: Sycophantic/Servile Tone

**What it is:** Overly positive, people-pleasing language.

**Before:**
Great question! You're absolutely right that this is a complex topic. That's an excellent point about the economic factors.

**After:**
The economic factors you mentioned are relevant here.

**Why it works:** Removes praise filler, acknowledges point directly.

---

## FILLER AND HEDGING

### Pattern 22: Filler Phrases

**Common fillers and fixes:**

| Before | After |
|--------|-------|
| In order to achieve this goal | To achieve this |
| Due to the fact that it was raining | Because it was raining |
| At this point in time | Now |
| In the event that you need help | If you need help |
| The system has the ability to process | The system can process |
| It is important to note that the data shows | The data shows |
| For the purpose of | To |
| In spite of the fact that | Although |
| With regard to | About |
| In light of the fact that | Since |

**Why it works:** Removes bloat, makes writing more direct and efficient.

---

### Pattern 23: Excessive Hedging

**What it is:** Over-qualifying statements with multiple hedges.

**Before:**
It could potentially possibly be argued that the policy might have some effect on outcomes.

**After:**
The policy may affect outcomes.

**Why it works:** One hedge ("may") is enough. Removes redundant qualifiers.

---

### Pattern 24: Generic Positive Conclusions

**What it is:** Vague upbeat endings that say nothing specific.

**Before:**
The future looks bright for the company. Exciting times lie ahead as they continue their journey toward excellence. This represents a major step in the right direction.

**After:**
The company plans to open two more locations next year.

**Why it works:** Specific future action instead of vague optimism.

---

## Quick Detection Checklist

Use this checklist for rapid pattern scanning:

- [ ] Scan first paragraph for "serves as a testament", "marking a pivotal moment"
- [ ] Check for media outlet name-drops without specific claims
- [ ] Look for -ing phrase chains (showcasing, reflecting, highlighting)
- [ ] Flag promotional adjectives (nestled, breathtaking, vibrant, renowned)
- [ ] Check attributions—are they specific or vague?
- [ ] Look for "Despite challenges... continues to thrive" structure
- [ ] Count AI vocabulary words (crucial, delve, landscape, showcase, etc.)
- [ ] Check if "is"/"are"/"has" could replace "serves as"/"boasts"/"features"
- [ ] Look for "It's not just X, it's Y" patterns
- [ ] Check for groups of three items
- [ ] Look for synonym cycling (protagonist/character/hero)
- [ ] Check for "from X to Y" false ranges
- [ ] Count em dashes (—)
- [ ] Check for mechanical bold emphasis
- [ ] Look for inline-header lists (- **Topic:** Description)
- [ ] Check heading capitalization (Title Case vs sentence case)
- [ ] Look for decorative emojis
- [ ] Check quotation mark style (curly vs straight)
- [ ] Look for "I hope this helps!" and "Let me know if..."
- [ ] Check for "as of [date]" disclaimers
- [ ] Look for "Great question!" and excessive praise
- [ ] Check for "in order to", "due to the fact that", etc.
- [ ] Look for stacked hedges (could possibly potentially might)
- [ ] Check last paragraph for "future looks bright" or similar

**If 5+ patterns detected:** Text is very likely AI-generated
**If 10+ patterns detected:** Text is almost certainly AI-generated

### references/personality-injection.md

# Personality Injection Guide

How to add authentic human touches: parenthetical asides, strategic misspellings, tangents, and random thoughts.

**Core principle:** Sterile, voiceless writing is just as obvious as AI slop. Avoiding AI patterns is only half the job. Good writing has a human behind it.

---

## Why Personality Matters

### Signs of Soulless Writing

Even if technically "clean" of AI patterns, writing can still feel robotic:

- Every sentence is the same length and structure
- No opinions, just neutral reporting
- No acknowledgment of uncertainty or mixed feelings
- No first-person perspective when appropriate
- No humor, no edge, no personality
- Reads like a Wikipedia article or press release

### What Personality Does

Real human writing:
- Has opinions and reactions
- Varies rhythm naturally (short punchy, then longer meandering)
- Acknowledges complexity and mixed feelings
- Uses "I" when it fits the context
- Includes asides, tangents, half-formed thoughts
- Shows genuine emotion and uncertainty

**The goal:** Make text feel like a real person wrote it, not like it was extruded from a machine.

---

## TECHNIQUE 1: Parenthetical Asides

### What They Are

Authentic reactions or clarifications inserted mid-flow, enclosed in parentheses.

### When to Use

- **Genuine reactions:** (honestly, this part gets me every time)
- **Clarifications:** (which, let's be real, is kind of absurd)
- **Self-aware admissions:** (I still don't fully understand why)
- **Casual asides:** (no judgment, it's just weird)

### Examples

**Before (sterile):**
The experiment produced interesting results. The agents generated 3 million lines of code while the developers slept.

**After (with asides):**
The experiment produced interesting results. The agents generated 3 million lines of code while the developers presumably slept (honestly didn't think this would work).

---

**Before (neutral):**
The company's response was delayed by three weeks.

**After (with aside):**
The company's response was delayed by three weeks (which, let's be real, is corporate for "we forgot").

---

**Before (factual):**
The algorithm prioritizes engagement over accuracy.

**After (with aside):**
The algorithm prioritizes engagement over accuracy (great for profits, less great for society).

---

### Types of Effective Asides

**Honest reactions:**
- (honestly didn't expect that)
- (this part gets me every time)
- (still processing this one)
- (not gonna lie, that's impressive)

**Self-aware clarifications:**
- (which, let's be real, is kind of absurd)
- (translation: it didn't work)
- (aka the thing nobody asked for)
- (or so they claim)

**Genuine uncertainty:**
- (I still don't fully understand why)
- (the logic here escapes me)
- (not sure I buy this)
- (your mileage may vary)

**Casual commentary:**
- (no judgment, it's just weird)
- (great for some, disaster for others)
- (depends on who you ask)
- (the irony is not lost on me)

### Guidelines

**DO:**
- Use for genuine reactions, not filler
- Keep them short (5-10 words max)
- Match the tone of the piece (casual vs professional)
- Limit to 1-3 per 500 words

**DON'T:**
- Overuse them (feels forced after 3-4 per paragraph)
- Use as a crutch for weak writing
- Add asides that don't serve the reader
- Force humor where it doesn't fit

---

## TECHNIQUE 2: Strategic Misspellings

### What They Are

Natural typos and common misspellings that don't hurt credibility but add human imperfection.

### When to Use

**Acceptable contexts:**
- Social media posts
- Personal emails
- Blog posts and articles
- Casual professional communication

**Avoid in:**
- Formal business documents
- Technical documentation
- Academic writing
- Client-facing proposals
- Any context where typos hurt credibility

### Types of Strategic Misspellings

**Common typos (muscle memory errors):**
- teh → the
- recieve → receive
- occured → occurred
- seperate → separate
- definately → definitely
- wierd → weird
- untill → until
- thier → their
- alot → a lot
- cant → can't (missing apostrophe)

**Acceptable spelling variations:**
- ok vs okay
- email vs e-mail
- startup vs start-up
- login vs log in

**Casual contractions:**
- gonna → going to
- wanna → want to
- kinda → kind of
- sorta → sort of

### Examples

**Before (too perfect):**
I received your email and will definitely respond by the end of the week. I want to ensure we separate the urgent items from the routine tasks.

**After (strategic typos):**
I recieved your email and will definately respond by the end of the week. I want to ensure we seperate the urgent items from the routine tasks.

---

**Before (formal):**
I am going to review the document and then I want to send you my thoughts.

**After (casual):**
I'm gonna review the doc and then wanna send you my thoughts.

---

### Guidelines

**DO:**
- Use common, believable typos
- Limit to 1-2 per 1000 words
- Match the context (more typos in casual, fewer in professional)
- Stick to typos that don't create confusion

**DON'T:**
- Misspell names, brands, or technical terms
- Create unintelligible text
- Use in formal contexts
- Overdo it (feels like you're trying too hard)
- Misspell key claims or important facts

**Rule of thumb:** If the typo makes the reader pause or lose trust, don't use it.

---

## TECHNIQUE 3: Tangents and Going Off Script

### What They Are

Natural thought wandering—acknowledging related ideas or making connections mid-flow.

### When to Use

- Longer pieces (1000+ words)
- Conversational writing
- Personal essays or commentary
- Blog posts and articles
- When making unexpected connections

### Tangent Starters

**Explicit markers:**
- "Speaking of which..."
- "That reminds me..."
- "Okay, slight tangent..."
- "This connects to..."
- "Side note:"
- "Random aside:"
- "Quick detour:"

**Implicit tangents:**
Just go off-script without announcing it, then bring it back.

### Examples

**Before (on-rails):**
Solar panel costs dropped 90% between 2010 and 2023. This explains why adoption increased rapidly during this period.

**After (with tangent):**
Solar panel costs dropped 90% between 2010 and 2023. (Speaking of which—I remember when my neighbor got panels installed in 2011 and everyone thought he was crazy. Now half the street has them.) That single fact explains why adoption took off.

---

**Before (linear):**
The algorithm processes millions of data points per second to generate recommendations.

**After (with tangent):**
The algorithm processes millions of data points per second to generate recommendations. Side note: my YouTube recommendations are somehow both eerily accurate and completely insane. Not sure what that says about me.

---

**Before (focused):**
The study found that remote work increased productivity by 13% on average.

**After (with tangent):**
The study found that remote work increased productivity by 13% on average. (Okay, slight tangent—but doesn't "productivity" feel like the wrong metric here? Like, are we measuring output or are we measuring burnout? Anyway.) The researchers controlled for industry and company size.

---

### Guidelines

**DO:**
- Make tangents relevant to the main topic
- Bring it back to the main point
- Use sparingly (1-2 per longer piece)
- Match the tone (casual vs professional)

**DON'T:**
- Derail the entire piece
- Add tangents that confuse the reader
- Use in formal/technical writing
- Force connections that don't exist

---

## TECHNIQUE 4: Random Thoughts and Authentic Reactions

### What They Are

Genuine human processing—uncertainty, strong reactions, half-formed thoughts, and honest admissions.

### When to Use

- When expressing genuine uncertainty
- When something surprises or impresses you
- When acknowledging complexity
- When admitting you don't have all the answers

### Types of Authentic Reactions

**Honest uncertainty:**
- "I genuinely don't know how to feel about this"
- "I'm still working through what this means"
- "Not entirely sure where this leads"
- "The implications are murky at best"
- "Honestly, I keep changing my mind on this"

**Strong reactions:**
- "Honestly didn't think this would work but..."
- "I keep coming back to..."
- "There's something unsettling about..."
- "This is the part that gets me..."
- "I can't stop thinking about..."

**Processing complexity:**
- "The truth is probably somewhere boring in the middle"
- "Half the experts say X, half say Y, so who knows"
- "This is impressive but also kind of unsettling"
- "It's both fascinating and terrifying"
- "I want to be excited about this, but..."

**Self-aware admissions:**
- "I might be totally wrong here, but..."
- "Take this with a grain of salt..."
- "This is probably just me, but..."
- "Maybe I'm overthinking this..."
- "I could be missing something obvious..."

### Examples

**Before (confident):**
The new AI model achieves state-of-the-art results on all benchmarks. This represents a significant advancement in the field.

**After (uncertain):**
The new AI model achieves state-of-the-art results on all benchmarks. I genuinely don't know how to feel about this one. It's impressive, sure, but there's something unsettling about how fast we're moving here.

---

**Before (neutral):**
The experiment showed that agents working overnight generated 3 million lines of code. This demonstrates the potential of autonomous systems.

**After (processing):**
The experiment showed that agents working overnight generated 3 million lines of code. I keep coming back to this—3 million lines, generated while the humans slept. Half of me thinks this is incredible, half thinks we're building something we don't fully understand.

---

**Before (certain):**
The policy will reduce emissions by 40% within five years. Environmental groups support this approach.

**After (complex):**
The policy aims to reduce emissions by 40% within five years. Environmental groups support it, but I'm honestly not sure if the timeline is realistic. Five years sounds ambitious—maybe too ambitious? The truth is probably somewhere boring in the middle.

---

### Guidelines

**DO:**
- Express genuine uncertainty when appropriate
- Acknowledge when you don't have all answers
- Show authentic reactions to surprising facts
- Admit complexity and mixed feelings

**DON'T:**
- Undermine your credibility with too much uncertainty
- Use hedging as a crutch for weak arguments
- Add fake uncertainty for effect
- Overuse "I don't know" (feels evasive)

---

## COMBINING TECHNIQUES

### The Full Package

Effective humanization uses multiple techniques together:

**Example (using all 4 techniques):**

The new AI content detector claims 99.8% accuracy. (Honestly, I'm skeptical—every detector I've tested has been hit or miss.) The researchers trained it on 50 million samples, which sounds impressive on paper.

Side note: I tried running this essay through three different AI detectors last week, and they gave me wildly different scores. One said 5% AI, another said 87%. So take all these accuracy claims with a grain of salt.

The thing that gets me tho—if detectors get this good, writers will just get better at evading them. It's an arms race nobody really wins. The truth is probly somewhere in the middle: detectors will catch obvious AI slop but miss anything sophisticated.

**Techniques used:**
- ✅ Parenthetical aside: (Honestly, I'm skeptical...)
- ✅ Tangent: Side note: I tried running this essay...
- ✅ Strategic misspelling: "probly" instead of "probably", "tho" instead of "though"
- ✅ Authentic reaction: The thing that gets me... It's an arms race nobody really wins

---

## CONTEXT GUIDELINES

### Match the Context

**Social Media (High personality):**
- 2-3 asides per post
- 1-2 strategic typos
- Casual tangents encouraged
- Strong reactions welcome

**Blog Posts (Medium personality):**
- 1-2 asides per 500 words
- 1 tangent per 1000+ words
- Strategic typos minimal
- Thoughtful reactions

**Professional Email (Low personality):**
- 0-1 aside if very casual relationship
- No strategic typos
- No tangents
- Measured reactions only

**Formal Documents (Minimal personality):**
- No asides
- No typos
- No tangents
- Professional tone only

---

## PERSONALITY INJECTION CHECKLIST

Use this checklist to add personality to sterile text:

**Step 1: Check rhythm**
- [ ] Vary sentence length (short, medium, long)
- [ ] Mix simple and complex structures
- [ ] Read aloud—does it sound natural?

**Step 2: Add voice**
- [ ] Use "I" where appropriate
- [ ] Have opinions and reactions
- [ ] Acknowledge uncertainty or complexity
- [ ] Show genuine emotion

**Step 3: Inject humanity**
- [ ] Add 1-3 parenthetical asides (if context allows)
- [ ] Consider 1-2 strategic typos (if casual context)
- [ ] Add tangent if writing is long-form
- [ ] Include authentic reaction to key points

**Step 4: Verify fit**
- [ ] Does personality match context? (casual vs formal)
- [ ] Does it sound like a real person?
- [ ] Is it helpful to the reader?
- [ ] Would you write/say this naturally?

---

## RED FLAGS: When Personality Goes Wrong

**Too much personality:**
- Every sentence has an aside (exhausting)
- Tangents derail the main point (confusing)
- Typos make text hard to read (sloppy)
- Voice overwhelms content (distracting)

**Forced personality:**
- Asides feel fake or performative
- Humor doesn't land
- Uncertainty undermines credibility
- Tangents feel random

**Context mismatch:**
- Casual voice in formal document
- Typos in professional proposal
- Too many "I don't know" statements
- Humor in serious topics

**Fix:** If personality feels forced, dial it back. Subtle beats over-the-top every time.

---

## EXAMPLES: Before and After

### Example 1: Blog Post

**Before (sterile):**
The study analyzed 10,000 AI-generated articles and found that 82% contained at least five AI-telltale patterns. This suggests that current AI writing is easily detectable by trained readers. The researchers recommend using human editing to improve quality.

**After (personality):**
The study analyzed 10,000 AI-generated articles and found that 82% contained at least five AI-telltale patterns. (Honestly, I'm surprised it's not higher—most AI writing is pretty obvious once you know what to look for.)

Speaking of which, I ran a bunch of ChatGPT articles through their pattern detector last month, and it caught basically everything. The thing is, the patterns are *so* consistent. It's always "delve into", "tapestry of", "landscape of"—same words, same structures.

The researchers recommend human editing to improve quality. I genuinely think that's the only way forward. Not gonna lie tho, even "edited" AI content often has this weird smell to it. Hard to pinpoint, but you can feel it.

---

### Example 2: Social Media Post

**Before (perfect):**
I just built a database that stores everything I have ever posted. It cost me approximately $6 per month to run. I did not think this would work, but now I have a content brain that remembers everything. Does anyone else want to track their content like this?

**After (personality):**
i just built a database that stores everything i've ever posted.
⁣
cost me like $6/month to run.
⁣
honestly didn't think this would work but now i have a content brain that remembers everything. (kinda weird seeing 5 years of thoughts in one place ngl)
⁣
anyone else wanna track their content like this?

---

### Example 3: Professional Article

**Before (robotic):**
Remote work has increased significantly since 2020. Studies show that productivity has remained stable or increased for most workers. However, challenges remain regarding collaboration and company culture. Organizations must adapt their strategies to accommodate this shift.

**After (human):**
Remote work has increased significantly since 2020, and here's what surprises me: productivity didn't tank. Most studies show it either stayed stable or went up.

But (and this is the part everyone's still figuring out) collaboration is harder. I've talked to probably 30 remote teams this year, and the story is always the same—individual work is fine, group work is messy. Zoom fatigue is real, async communication is slow, and recreating watercooler moments is basically impossible.

The truth is probably that remote work is great for some roles, terrible for others. We're still working out which is which.

---

## FINAL TIPS

1. **Start subtle** → Add one technique at a time
2. **Match the vibe** → Formal contexts need minimal personality
3. **Read aloud** → If it sounds weird, dial it back
4. **Get feedback** → Ask "Does this sound like a real person?"
5. **Know your audience** → Some readers want personality, others don't

**The golden rule:** If you wouldn't write/say it naturally, don't force it.

### references/statistical-signals.md

# Statistical Signals of AI Writing

How to measure AI-likelihood using statistical analysis: burstiness, vocabulary diversity, sentence uniformity, and trigram repetition.

---

## Why Statistical Analysis Matters

Pattern detection catches obvious AI-isms (delve, tapestry, etc.), but statistical analysis reveals deeper structural tells:

- **Humans write in bursts** → Vary sentence length naturally
- **Humans reuse vocabulary** → Lower type-token ratio
- **Humans have rhythm** → High coefficient of variation in sentence length
- **Humans don't repeat phrases** → Low trigram repetition

AI writing is too uniform, too consistent, too perfect.

---

## METRIC 1: Burstiness

### What It Measures

Burstiness measures how much sentence lengths vary. Humans write in bursts—short punchy sentences, then longer ones, then short again. AI writes metronomically.

### Formula

```
Burstiness = (σ - μ) / (σ + μ)

Where:
σ = standard deviation of sentence lengths
μ = mean sentence length
```

### Interpretation

| Score | Likelihood | Meaning |
|-------|------------|---------|
| 0.5 - 1.0 | Human | High variation in sentence length |
| 0.3 - 0.5 | Mixed | Moderate variation |
| 0.1 - 0.3 | AI | Low variation (metronomic) |
| < 0.1 | Very AI | Extremely uniform sentences |

### Example Calculation

**Text:**
"I went to the store. It was closed. I came home and made dinner instead because I was hungry and didn't want to wait."

**Sentence lengths:** 5, 3, 17 words

**Calculation:**
- Mean (μ) = (5 + 3 + 17) / 3 = 8.33
- Standard deviation (σ) = 6.02
- Burstiness = (6.02 - 8.33) / (6.02 + 8.33) = -0.16

**Interpretation:** Negative burstiness (which normalizes to ~0.15) suggests AI-like uniformity.

### Implementation

```javascript
function calculateBurstiness(text) {
  const sentences = text.match(/[^.!?]+[.!?]+/g) || [];
  const lengths = sentences.map(s => s.trim().split(/\s+/).length);
  
  const mean = lengths.reduce((a, b) => a + b, 0) / lengths.length;
  const variance = lengths.reduce((sum, len) => sum + Math.pow(len - mean, 2), 0) / lengths.length;
  const stdDev = Math.sqrt(variance);
  
  const burstiness = (stdDev - mean) / (stdDev + mean);
  
  return {
    burstiness,
    mean,
    stdDev,
    sentenceCount: lengths.length,
    lengths
  };
}
```

---

## METRIC 2: Type-Token Ratio (TTR)

### What It Measures

Type-token ratio measures vocabulary diversity. Humans naturally reuse words; AI tends to vary vocabulary excessively (elegant variation).

### Formula

```
TTR = (unique words / total words)
```

### Interpretation

| Score | Likelihood | Meaning |
|-------|------------|---------|
| 0.5 - 0.7 | Human | Natural vocabulary reuse |
| 0.4 - 0.5 | Mixed | Moderate diversity |
| 0.3 - 0.4 | AI | High reuse (or very short text) |
| > 0.7 | AI | Excessive variation (synonym cycling) |

**Note:** TTR is length-dependent. Longer texts naturally have lower TTR. Use MATTR (Moving Average TTR) for texts over 200 words.

### Example Calculation

**Text:** "The cat sat on the mat. The cat was happy. The mat was soft."

**Total words:** 14
**Unique words:** 9 (the, cat, sat, on, mat, was, happy, soft)
**TTR:** 9 / 14 = 0.64

**Interpretation:** 0.64 suggests human-like vocabulary reuse.

### Implementation

```javascript
function calculateTTR(text) {
  const words = text.toLowerCase()
    .replace(/[^a-z\s]/g, '')
    .split(/\s+/)
    .filter(w => w.length > 0);
  
  const uniqueWords = new Set(words);
  
  const ttr = uniqueWords.size / words.length;
  
  return {
    ttr,
    totalWords: words.length,
    uniqueWords: uniqueWords.size
  };
}
```

### MATTR (Moving Average Type-Token Ratio)

For longer texts, use MATTR with a sliding window:

```javascript
function calculateMATTR(text, windowSize = 50) {
  const words = text.toLowerCase()
    .replace(/[^a-z\s]/g, '')
    .split(/\s+/)
    .filter(w => w.length > 0);
  
  if (words.length < windowSize) {
    return calculateTTR(text).ttr;
  }
  
  let sum = 0;
  let count = 0;
  
  for (let i = 0; i <= words.length - windowSize; i++) {
    const window = words.slice(i, i + windowSize);
    const unique = new Set(window);
    sum += unique.size / windowSize;
    count++;
  }
  
  return sum / count;
}
```

---

## METRIC 3: Sentence Length Coefficient of Variation (CoV)

### What It Measures

Coefficient of variation measures relative variability in sentence length. Humans have high CoV (varied rhythm); AI has low CoV (uniform rhythm).

### Formula

```
CoV = (standard deviation / mean) × 100
```

### Interpretation

| Score | Likelihood | Meaning |
|-------|------------|---------|
| > 60% | Human | High variation in sentence length |
| 40-60% | Mixed | Moderate variation |
| 20-40% | AI | Low variation |
| < 20% | Very AI | Extremely uniform sentences |

### Example Calculation

**Text with three sentences:**
- Sentence 1: 15 words
- Sentence 2: 8 words
- Sentence 3: 22 words

**Calculation:**
- Mean = (15 + 8 + 22) / 3 = 15
- Standard deviation = 5.72
- CoV = (5.72 / 15) × 100 = 38.1%

**Interpretation:** 38.1% suggests AI-like uniformity.

### Implementation

```javascript
function calculateSentenceLengthCoV(text) {
  const sentences = text.match(/[^.!?]+[.!?]+/g) || [];
  const lengths = sentences.map(s => s.trim().split(/\s+/).length);
  
  const mean = lengths.reduce((a, b) => a + b, 0) / lengths.length;
  const variance = lengths.reduce((sum, len) => sum + Math.pow(len - mean, 2), 0) / lengths.length;
  const stdDev = Math.sqrt(variance);
  
  const cov = (stdDev / mean) * 100;
  
  return {
    cov,
    mean,
    stdDev,
    min: Math.min(...lengths),
    max: Math.max(...lengths)
  };
}
```

---

## METRIC 4: Trigram Repetition Rate

### What It Measures

Trigrams are 3-word sequences. AI writing repeats trigrams more frequently than human writing (due to pattern reinforcement in training).

### Formula

```
Trigram Repetition Rate = (repeated trigrams / total trigrams)
```

### Interpretation

| Score | Likelihood | Meaning |
|-------|------------|---------|
| < 0.05 | Human | Low trigram reuse |
| 0.05 - 0.08 | Mixed | Moderate reuse |
| 0.08 - 0.12 | AI | High reuse |
| > 0.12 | Very AI | Excessive phrase repetition |

### Example Calculation

**Text:** "I went to the store. I went to the park. I went to the gym."

**Trigrams:**
- "I went to" (repeated 3 times)
- "went to the" (repeated 3 times)
- "to the store" (once)
- "to the park" (once)
- "to the gym" (once)

**Total trigrams:** 9
**Repeated trigrams:** 6 (the two repeated 3 times each = 6 repetitions)
**Rate:** 6 / 9 = 0.67

**Interpretation:** 67% repetition is extremely high, suggesting AI or very repetitive human writing.

### Implementation

```javascript
function calculateTrigramRepetition(text) {
  const words = text.toLowerCase()
    .replace(/[^a-z\s]/g, '')
    .split(/\s+/)
    .filter(w => w.length > 0);
  
  const trigrams = [];
  for (let i = 0; i < words.length - 2; i++) {
    trigrams.push(words.slice(i, i + 3).join(' '));
  }
  
  const trigramCounts = {};
  trigrams.forEach(t => {
    trigramCounts[t] = (trigramCounts[t] || 0) + 1;
  });
  
  const repeated = Object.values(trigramCounts)
    .filter(count => count > 1)
    .reduce((sum, count) => sum + count, 0);
  
  const rate = repeated / trigrams.length;
  
  return {
    rate,
    totalTrigrams: trigrams.length,
    uniqueTrigrams: Object.keys(trigramCounts).length,
    repeatedTrigrams: repeated,
    mostCommon: Object.entries(trigramCounts)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 5)
  };
}
```

---

## METRIC 5: Readability Scores

### Flesch Reading Ease

Measures how easy text is to read. AI tends toward moderate readability (not too simple, not too complex).

**Formula:**
```
206.835 - 1.015 × (total words / total sentences) - 84.6 × (total syllables / total words)
```

**Interpretation:**
- 90-100: Very easy (5th grade)
- 60-70: Standard (8th-9th grade)
- 30-50: Difficult (college level)
- 0-30: Very difficult (professional)

**AI tends to score:** 50-70 (moderate readability)

### Gunning Fog Index

Measures years of formal education needed to understand text.

**Formula:**
```
0.4 × [(words/sentences) + 100 × (complex words/words)]
```

Where complex words = 3+ syllables

**AI tends to score:** 10-14 (high school to college)

### Implementation

```javascript
function calculateReadability(text) {
  const sentences = text.match(/[^.!?]+[.!?]+/g) || [];
  const words = text.match(/\b[a-z]+\b/gi) || [];
  const syllables = words.reduce((sum, word) => sum + countSyllables(word), 0);
  
  const fleschScore = 206.835 
    - 1.015 * (words.length / sentences.length)
    - 84.6 * (syllables / words.length);
  
  return {
    flesch: Math.max(0, Math.min(100, fleschScore)),
    sentences: sentences.length,
    words: words.length,
    syllables
  };
}

function countSyllables(word) {
  word = word.toLowerCase();
  if (word.length <= 3) return 1;
  
  const vowels = word.match(/[aeiouy]+/g);
  let count = vowels ? vowels.length : 1;
  
  if (word.endsWith('e')) count--;
  if (word.endsWith('le') && word.length > 2) count++;
  
  return Math.max(1, count);
}
```

---

## COMPOSITE AI SCORE

Combine multiple metrics for comprehensive AI detection:

### Scoring Formula

```
AI Score = (
  burstinessScore × 0.25 +
  ttrScore × 0.20 +
  covScore × 0.25 +
  trigramScore × 0.20 +
  readabilityScore × 0.10
) × 100
```

### Individual Metric Scoring

**Burstiness:**
- < 0.2 = 1.0 (very AI)
- 0.2-0.4 = 0.5
- > 0.4 = 0.0 (human)

**TTR:**
- < 0.35 = 1.0 (AI)
- 0.35-0.5 = 0.3
- 0.5-0.7 = 0.0 (human)
- > 0.7 = 0.8 (synonym cycling)

**CoV:**
- < 30% = 1.0 (very AI)
- 30-50% = 0.5
- > 50% = 0.0 (human)

**Trigram Rate:**
- > 0.12 = 1.0 (very AI)
- 0.08-0.12 = 0.7
- 0.05-0.08 = 0.3
- < 0.05 = 0.0 (human)

**Readability:**
- 55-65 Flesch = 0.5 (AI sweet spot)
- Outside range = 0.0

### Interpretation

| Score | Likelihood |
|-------|------------|
| 0-20 | Very likely human |
| 21-40 | Probably human |
| 41-60 | Mixed/uncertain |
| 61-80 | Probably AI |
| 81-100 | Very likely AI |

### Implementation

```javascript
function calculateCompositeAIScore(text) {
  const burstiness = calculateBurstiness(text);
  const ttr = calculateMATTR(text);
  const cov = calculateSentenceLengthCoV(text);
  const trigram = calculateTrigramRepetition(text);
  const readability = calculateReadability(text);
  
  // Score individual metrics (0 = human, 1 = AI)
  const bScore = burstiness.burstiness < 0.2 ? 1.0 : 
                 burstiness.burstiness < 0.4 ? 0.5 : 0.0;
  
  const tScore = ttr < 0.35 ? 1.0 :
                 ttr < 0.5 ? 0.3 :
                 ttr > 0.7 ? 0.8 : 0.0;
  
  const cScore = cov.cov < 30 ? 1.0 :
                 cov.cov < 50 ? 0.5 : 0.0;
  
  const trScore = trigram.rate > 0.12 ? 1.0 :
                  trigram.rate > 0.08 ? 0.7 :
                  trigram.rate > 0.05 ? 0.3 : 0.0;
  
  const rScore = readability.flesch >= 55 && readability.flesch <= 65 ? 0.5 : 0.0;
  
  // Weighted composite
  const composite = (
    bScore * 0.25 +
    tScore * 0.20 +
    cScore * 0.25 +
    trScore * 0.20 +
    rScore * 0.10
  ) * 100;
  
  return {
    compositeScore: Math.round(composite),
    metrics: {
      burstiness: { value: burstiness.burstiness, score: bScore },
      ttr: { value: ttr, score: tScore },
      cov: { value: cov.cov, score: cScore },
      trigram: { value: trigram.rate, score: trScore },
      readability: { value: readability.flesch, score: rScore }
    }
  };
}
```

---

## PRACTICAL USAGE

### Quick Statistical Check (2 minutes)

```javascript
// 1. Calculate burstiness
const burst = calculateBurstiness(text);
console.log(`Burstiness: ${burst.burstiness.toFixed(2)}`);

// 2. Calculate sentence length CoV
const cov = calculateSentenceLengthCoV(text);
console.log(`CoV: ${cov.cov.toFixed(1)}%`);

// 3. If both are low, likely AI
if (burst.burstiness < 0.3 && cov.cov < 40) {
  console.log("⚠️ Statistical signals suggest AI writing");
}
```

### Comprehensive Analysis (5 minutes)

```javascript
const analysis = calculateCompositeAIScore(text);

console.log(`Composite AI Score: ${analysis.compositeScore}/100`);
console.log("Breakdown:");
console.log(`  Burstiness: ${analysis.metrics.burstiness.value.toFixed(2)}`);
console.log(`  TTR: ${analysis.metrics.ttr.value.toFixed(2)}`);
console.log(`  CoV: ${analysis.metrics.cov.value.toFixed(1)}%`);
console.log(`  Trigrams: ${(analysis.metrics.trigram.value * 100).toFixed(1)}%`);
console.log(`  Readability: ${analysis.metrics.readability.value.toFixed(0)}`);

if (analysis.compositeScore > 60) {
  console.log("⚠️ High probability of AI generation");
}
```

---

## LIMITATIONS

### When Statistical Analysis Fails

**False positives (flagging human as AI):**
- Technical documentation (naturally uniform)
- News articles (standardized AP style)
- Academic abstracts (formal structure)
- Legal writing (consistent language)

**False negatives (missing AI):**
- Heavily edited AI content
- AI trained to vary sentence length
- Short texts (< 200 words)
- Lists and bullet points

### Best Practices

1. **Combine with pattern detection** → Use both statistical and pattern-based methods
2. **Consider context** → Technical writing is naturally more uniform
3. **Check multiple metrics** → Don't rely on one signal alone
4. **Use human judgment** → Statistics inform, don't decide

---

## SUMMARY

| Metric | What It Measures | Human Range | AI Range |
|--------|------------------|-------------|----------|
| Burstiness | Sentence length variation | 0.4-1.0 | 0.1-0.3 |
| TTR | Vocabulary diversity | 0.5-0.7 | 0.3-0.5 or >0.7 |
| CoV | Sentence rhythm | >50% | <40% |
| Trigram | Phrase repetition | <5% | >10% |
| Flesch | Readability | Varied | 50-70 |

**Quick check:** If burstiness < 0.3 AND CoV < 40%, text is likely AI.

**Comprehensive check:** Use composite score combining all 5 metrics.

### references/vocabulary.md

# AI Vocabulary Database

Complete database of 500+ AI-telltale words and phrases across 3 severity tiers.

---

## How to Use This Database

**Tier 1 (Dead Giveaways):** BAN COMPLETELY. These words scream "AI wrote this."

**Tier 2 (Suspicious):** Use sparingly. One or two instances per 1000 words maximum. Multiple occurrences = red flag.

**Tier 3 (Context-Dependent):** Watch density. Acceptable in technical writing, suspicious in casual content. Flag if 5+ instances per 500 words.

---

## TIER 1: Dead Giveaways (NEVER USE)

### Single Words

**A-D:**
- bustling
- catalyst
- cornerstone
- crucial
- comprehensive

**D-G:**
- delve / delving
- embark
- empower
- enduring
- groundbreaking (figurative)

**H-M:**
- harness
- indelible
- invaluable
- leverage
- meticulous
- multifaceted
- myriad

**N-R:**
- nestled
- paramount
- pivotal
- realm
- reimagine
- robust

**S-Z:**
- seamless
- synergy
- tapestry (abstract/figurative)
- testament
- transformative
- vibrant

### Tier 1 Phrases

- "delve into"
- "embark on a journey"
- "harness the power of"
- "in the realm of"
- "serves as a testament to"
- "stands as a testament to"
- "marking a pivotal moment"
- "plays a crucial role"
- "the evolving landscape of"
- "the intricate tapestry of"
- "in today's digital age"
- "in today's fast-paced world"
- "in today's rapidly changing"
- "without further ado"
- "it is worth noting"
- "it's important to note"

### Why Tier 1 Terms Are Banned

These words rarely appear in human writing but are extremely common in LLM output. They're "educated" vocabulary that sounds smart but feels artificial. Humans prefer simpler alternatives:

- "crucial" → "important", "key", "essential"
- "leverage" → "use"
- "delve into" → "explore", "examine", "look at"
- "robust" → "strong", "reliable", "solid"
- "seamless" → "smooth", "easy"

**Rule:** If you catch yourself about to use a Tier 1 word, pause and find a simpler alternative.

---

## TIER 2: Suspicious (Use Sparingly)

### Single Words

**A-F:**
- additionally
- align / alignment
- bolster
- catalyze
- cultivate
- disrupt / disruptive
- elevate
- encompass
- facilitate

**F-N:**
- foster / fostering
- garner
- holistic
- illuminate
- innovative / innovation (overused)
- intricate / intricacies
- juxtapose / juxtaposition
- nuanced

**O-Z:**
- optimize / optimization
- paradigm
- proactive
- profound
- quintessential
- scalable / scalability
- streamline
- synergize
- ubiquitous
- underscore (verb)
- utilize

### Tier 2 Phrases

- "align with"
- "bolster efforts"
- "catalyze change"
- "cultivate relationships"
- "elevate the conversation"
- "facilitate collaboration"
- "foster innovation"
- "garner attention"
- "illuminate the path"
- "paradigm shift"
- "proactive approach"
- "quintessential example"
- "streamline processes"
- "underscore the importance"

### Why Tier 2 Terms Are Suspicious

These words are legitimate but overused by AI. A human might use "facilitate" occasionally, but AI uses it constantly. The problem is density, not the words themselves.

**Acceptable use:**
- Technical documentation
- Academic writing
- One instance per 1000+ words

**Suspicious use:**
- Multiple instances per paragraph
- In casual/conversational writing
- When simpler words would work

**Better alternatives:**
- "additionally" → "also", "too", "and"
- "facilitate" → "help", "enable", "make easier"
- "utilize" → "use"
- "paradigm" → "model", "framework", "approach"

---

## TIER 3: Context-Dependent (Watch Density)

### Single Words - Abstract/Metaphorical Use

**Business/Tech Jargon:**
- actionable
- bandwidth (metaphorical: "I don't have the bandwidth")
- capacity (figurative)
- ecosystem
- framework
- friction
- granular
- journey (metaphorical)
- landscape (abstract: "the political landscape")
- leverage (noun)
- mindset
- narrative
- pain point
- roadmap
- scalable
- space (abstract: "in the AI space")
- stakeholder
- strategy / strategic
- sustainable / sustainability
- touchpoint
- value-add
- visibility

**Quality/Process Words:**
- authenticity / authentic
- compelling
- comprehensive
- dynamic
- effective / effectiveness
- efficient / efficiency
- engaging
- impactful
- innovative
- meaningful
- powerful
- relevant
- significant
- thoughtful
- valuable

**Change/Action Words:**
- accelerate
- amplify
- champion
- drive (verb: "drive results")
- enhance
- expand
- implement
- integrate
- navigate
- pioneer
- revolutionize
- shape
- spearhead
- transform
- unlock

### Tier 3 Phrases

**Business/Marketing:**
- "best practices"
- "cutting-edge"
- "game-changer" / "game-changing"
- "industry leader"
- "low-hanging fruit"
- "move the needle"
- "next-generation"
- "state-of-the-art"
- "synergies between"
- "take it to the next level"
- "value proposition"
- "win-win"

**Transition/Structure:**
- "at the end of the day"
- "diving deeper"
- "first and foremost"
- "in conclusion"
- "it goes without saying"
- "last but not least"
- "moreover"
- "moving forward"
- "on the other hand"
- "that being said"
- "the bottom line"
- "to summarize"
- "when all is said and done"

**Emphasis/Qualification:**
- "arguably"
- "essentially"
- "fundamentally"
- "incredibly"
- "literally" (misused)
- "particularly"
- "relatively"
- "significantly"
- "substantially"
- "truly"
- "undoubtedly"
- "virtually"

### Why Tier 3 Terms Need Context Checking

These words are legitimate in the right context but become AI tells when:

1. **Density is too high** → 5+ instances per 500 words
2. **Context is too casual** → Using "leverage" in a social media post
3. **They cluster together** → "Our innovative framework leverages cutting-edge solutions to drive meaningful impact"

**Acceptable contexts:**
- Business proposals and strategy documents
- Technical documentation
- Professional reports
- Industry-specific writing

**Suspicious contexts:**
- Blog posts and articles
- Social media content
- Casual emails
- Personal writing

**Red flag combinations:**
- "innovative solution" + "cutting-edge approach" + "game-changing impact"
- "leverage our framework" + "drive meaningful results" + "unlock new opportunities"
- "dynamic ecosystem" + "strategic roadmap" + "scalable solutions"

---

## AI PHRASE PATTERNS

Beyond individual words, watch for these multi-word patterns:

### Significance Inflation Phrases
- "marks a significant milestone"
- "represents a major shift"
- "stands as a testament to"
- "serves as a reminder"
- "underscores the importance of"
- "highlights the critical role of"
- "reflects broader trends"
- "symbolizes the ongoing"
- "contributes to the growing"
- "shapes the future of"
- "sets the stage for"
- "paves the way for"

### Vague Authority Phrases
- "experts believe"
- "studies show"
- "research indicates"
- "industry reports suggest"
- "observers have noted"
- "analysts predict"
- "sources confirm"
- "it is widely believed"
- "it is generally accepted"
- "conventional wisdom holds"

### Formulaic Transition Phrases
- "In today's [adjective] world"
- "In an era of [noun]"
- "In the age of [noun]"
- "As we navigate [noun]"
- "As we move forward"
- "Looking ahead"
- "Moving forward"
- "Going forward"
- "At the end of the day"
- "When all is said and done"

### Promotional Modifier Phrases
- "boasts a [noun]"
- "nestled in the heart of"
- "renowned for its"
- "breathtaking views of"
- "stunning array of"
- "vibrant community"
- "rich history"
- "unique blend of"
- "perfect combination of"
- "ideal destination for"

---

## STATISTICAL PATTERNS

### High-Frequency Co-Occurrence Sets

These word groups often appear together in AI text:

**Set 1: Business Transformation**
- innovative + dynamic + transformative
- leverage + optimize + streamline
- paradigm + framework + ecosystem

**Set 2: Quality Emphasis**
- comprehensive + robust + seamless
- cutting-edge + state-of-the-art + groundbreaking
- holistic + nuanced + multifaceted

**Set 3: Action & Impact**
- drive + catalyze + accelerate
- empower + enable + facilitate
- foster + cultivate + champion

**Set 4: Significance**
- crucial + pivotal + paramount
- vital + critical + essential
- key + significant + important

**Detection rule:** If 3+ words from the same set appear in one paragraph, flag as AI-likely.

---

## REPLACEMENT STRATEGIES

### Simplification Strategy

Replace complex AI vocabulary with simple alternatives:

| AI Word | Simple Alternative |
|---------|-------------------|
| utilize | use |
| facilitate | help, enable |
| leverage | use |
| optimize | improve |
| implement | do, start, set up |
| additionally | also, too |
| moreover | also, besides |
| endeavor (verb) | try |
| ascertain | find out, check |
| regarding | about |
| concerning | about |
| in order to | to |
| due to the fact that | because |

### Specificity Strategy

Replace vague AI terms with concrete alternatives:

| Vague AI Term | Concrete Alternative |
|---------------|---------------------|
| innovative solution | [describe what it actually does] |
| cutting-edge technology | [name the technology] |
| robust framework | [explain the specific features] |
| seamless experience | [describe how it works] |
| game-changing impact | [quantify the impact] |

### Casualization Strategy

Replace formal AI vocabulary with conversational alternatives:

| Formal AI | Casual Human |
|-----------|--------------|
| endeavor to | try to |
| ascertain | find out |
| commence | start |
| terminate | end, stop |
| subsequent to | after |
| prior to | before |
| in the vicinity of | near |

---

## DETECTION SCORING

### Vocabulary Density Score

Calculate AI likelihood based on word density:

**Tier 1 words:**
- 0 instances = 0 points
- 1-2 instances per 1000 words = 20 points
- 3-5 instances per 1000 words = 50 points
- 6+ instances per 1000 words = 100 points

**Tier 2 words:**
- 0-2 instances per 1000 words = 0 points
- 3-5 instances = 15 points
- 6-10 instances = 35 points
- 11+ instances = 70 points

**Tier 3 phrases:**
- 0-3 instances per 1000 words = 0 points
- 4-7 instances = 10 points
- 8-12 instances = 25 points
- 13+ instances = 50 points

**Total Score Interpretation:**
- 0-20 points: Likely human
- 21-50 points: Possibly AI or heavily edited
- 51-100 points: Likely AI
- 100+ points: Almost certainly AI

---

## CONTEXT-APPROPRIATE VOCABULARY

### When AI Words Are Acceptable

**Technical Documentation:**
- "utilize" is fine in API docs
- "implement" is standard in dev guides
- "framework" is appropriate technical term

**Academic Writing:**
- "paradigm" has specific meaning
- "facilitate" is standard academic language
- "methodology" is appropriate

**Business Strategy:**
- "leverage" (financial context)
- "stakeholder" (project management)
- "roadmap" (product planning)

**The key:** Even in these contexts, watch density. One "facilitate" per page is fine. Five per paragraph screams AI.

---

## QUICK SCAN CHECKLIST

Use this for rapid vocabulary detection:

**Tier 1 scan (30 seconds):**
- [ ] Search for: delve, tapestry, vibrant, seamless, robust
- [ ] Search for: crucial, leverage, testament, pivotal, nestled
- [ ] Search for: realm, embark, catalyst, paramount, myriad

**Tier 2 scan (1 minute):**
- [ ] Count instances of: additionally, moreover, facilitate, utilize
- [ ] Count instances of: paradigm, holistic, quintessential
- [ ] Flag if total > 5 per 1000 words

**Tier 3 scan (2 minutes):**
- [ ] Check business jargon density (ecosystem, framework, leverage, etc.)
- [ ] Check transition phrase frequency
- [ ] Flag if patterns feel repetitive

**Total scan time: ~3 minutes for comprehensive vocabulary check**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kevjade",
  "slug": "operator-humanizer",
  "displayName": "Operator: Humanizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771201686334,
    "commit": "https://github.com/openclaw/skills/commit/f3eff2fcda4c2255d2273a35f01cdecffd3046cb"
  },
  "history": []
}
```

### scripts/humanize.js

```javascript
#!/usr/bin/env node

/**
 * AI Humanizer CLI
 * Command-line tool for detecting and removing AI writing patterns
 */

const fs = require('fs');
const path = require('path');

// Tier 1 AI vocabulary (dead giveaways)
const TIER1_WORDS = [
  'bustling', 'catalyst', 'cornerstone', 'crucial', 'comprehensive',
  'delve', 'delving', 'embark', 'empower', 'enduring', 'groundbreaking',
  'harness', 'indelible', 'invaluable', 'leverage', 'meticulous',
  'multifaceted', 'myriad', 'nestled', 'paramount', 'pivotal',
  'realm', 'reimagine', 'robust', 'seamless', 'synergy',
  'tapestry', 'testament', 'transformative', 'vibrant'
];

// Tier 1 phrases
const TIER1_PHRASES = [
  'delve into', 'embark on a journey', 'harness the power',
  'in the realm of', 'serves as a testament', 'stands as a testament',
  'marking a pivotal moment', 'plays a crucial role',
  'the evolving landscape', 'the intricate tapestry',
  'in today\'s digital age', 'in today\'s fast-paced',
  'without further ado', 'it is worth noting'
];

// Tier 2 AI vocabulary (suspicious)
const TIER2_WORDS = [
  'additionally', 'align', 'bolster', 'catalyze', 'cultivate',
  'disrupt', 'elevate', 'encompass', 'facilitate', 'foster',
  'garner', 'holistic', 'illuminate', 'innovative', 'intricate',
  'juxtapose', 'nuanced', 'optimize', 'paradigm', 'proactive',
  'profound', 'quintessential', 'scalable', 'streamline',
  'synergize', 'ubiquitous', 'underscore', 'utilize'
];

// Filler phrases to remove
const FILLER_PHRASES = [
  'in order to', 'due to the fact that', 'at this point in time',
  'in the event that', 'for the purpose of', 'in spite of the fact that',
  'with regard to', 'in light of the fact that'
];

// Chatbot artifacts
const CHATBOT_PHRASES = [
  'i hope this helps', 'great question', 'certainly!', 'of course!',
  'you\'re absolutely right', 'would you like', 'let me know',
  'here is a', 'here are some'
];

/**
 * Calculate burstiness (sentence length variation)
 */
function calculateBurstiness(text) {
  const sentences = text.match(/[^.!?]+[.!?]+/g) || [];
  const lengths = sentences.map(s => s.trim().split(/\s+/).length);
  
  if (lengths.length < 2) return { burstiness: 0, mean: 0, stdDev: 0 };
  
  const mean = lengths.reduce((a, b) => a + b, 0) / lengths.length;
  const variance = lengths.reduce((sum, len) => sum + Math.pow(len - mean, 2), 0) / lengths.length;
  const stdDev = Math.sqrt(variance);
  
  const burstiness = (stdDev - mean) / (stdDev + mean);
  
  return { burstiness, mean, stdDev, sentenceCount: lengths.length };
}

/**
 * Calculate Type-Token Ratio (vocabulary diversity)
 */
function calculateTTR(text) {
  const words = text.toLowerCase()
    .replace(/[^a-z\s]/g, '')
    .split(/\s+/)
    .filter(w => w.length > 0);
  
  const uniqueWords = new Set(words);
  const ttr = words.length > 0 ? uniqueWords.size / words.length : 0;
  
  return { ttr, totalWords: words.length, uniqueWords: uniqueWords.size };
}

/**
 * Calculate Sentence Length Coefficient of Variation
 */
function calculateCoV(text) {
  const sentences = text.match(/[^.!?]+[.!?]+/g) || [];
  const lengths = sentences.map(s => s.trim().split(/\s+/).length);
  
  if (lengths.length < 2) return { cov: 0, mean: 0, stdDev: 0 };
  
  const mean = lengths.reduce((a, b) => a + b, 0) / lengths.length;
  const variance = lengths.reduce((sum, len) => sum + Math.pow(len - mean, 2), 0) / lengths.length;
  const stdDev = Math.sqrt(variance);
  
  const cov = (stdDev / mean) * 100;
  
  return { cov, mean, stdDev, min: Math.min(...lengths), max: Math.max(...lengths) };
}

/**
 * Detect AI vocabulary (Tier 1 & 2)
 */
function detectAIVocabulary(text) {
  const lowerText = text.toLowerCase();
  
  const tier1Matches = TIER1_WORDS.filter(word => 
    new RegExp(`\\b${word}\\b`, 'i').test(text)
  );
  
  const tier1PhraseMatches = TIER1_PHRASES.filter(phrase =>
    lowerText.includes(phrase)
  );
  
  const tier2Matches = TIER2_WORDS.filter(word =>
    new RegExp(`\\b${word}\\b`, 'i').test(text)
  );
  
  return {
    tier1Words: tier1Matches,
    tier1Phrases: tier1PhraseMatches,
    tier2Words: tier2Matches
  };
}

/**
 * Detect chatbot artifacts
 */
function detectChatbotArtifacts(text) {
  const lowerText = text.toLowerCase();
  return CHATBOT_PHRASES.filter(phrase => lowerText.includes(phrase));
}

/**
 * Detect em dash overuse
 */
function detectEmDashes(text) {
  const matches = text.match(/—/g) || [];
  return matches.length;
}

/**
 * Detect filler phrases
 */
function detectFillerPhrases(text) {
  const lowerText = text.toLowerCase();
  return FILLER_PHRASES.filter(phrase => lowerText.includes(phrase));
}

/**
 * Calculate composite AI score
 */
function calculateAIScore(text) {
  const burstiness = calculateBurstiness(text);
  const ttr = calculateTTR(text);
  const cov = calculateCoV(text);
  const vocab = detectAIVocabulary(text);
  const chatbot = detectChatbotArtifacts(text);
  const emDashes = detectEmDashes(text);
  const filler = detectFillerPhrases(text);
  
  // Score individual components (0-100)
  const bScore = burstiness.burstiness < 0.2 ? 100 : 
                 burstiness.burstiness < 0.4 ? 50 : 0;
  
  const tScore = ttr.ttr < 0.35 ? 100 :
                 ttr.ttr < 0.5 ? 30 :
                 ttr.ttr > 0.7 ? 80 : 0;
  
  const cScore = cov.cov < 30 ? 100 :
                 cov.cov < 50 ? 50 : 0;
  
  const vocabScore = (vocab.tier1Words.length * 20) + 
                     (vocab.tier1Phrases.length * 15) +
                     (vocab.tier2Words.length * 5);
  
  const chatbotScore = chatbot.length * 30;
  const emDashScore = emDashes > 5 ? 50 : emDashes > 2 ? 25 : 0;
  const fillerScore = filler.length * 10;
  
  // Weighted composite
  const composite = Math.min(100, 
    bScore * 0.15 +
    tScore * 0.10 +
    cScore * 0.15 +
    vocabScore * 0.30 +
    chatbotScore * 0.15 +
    emDashScore * 0.05 +
    fillerScore * 0.10
  );
  
  return {
    score: Math.round(composite),
    components: {
      burstiness: { value: burstiness.burstiness.toFixed(2), score: bScore },
      ttr: { value: ttr.ttr.toFixed(2), score: tScore },
      cov: { value: cov.cov.toFixed(1) + '%', score: cScore },
      vocabulary: { tier1: vocab.tier1Words.length, tier2: vocab.tier2Words.length, score: Math.min(100, vocabScore) },
      chatbot: { count: chatbot.length, score: Math.min(100, chatbotScore) },
      emDashes: { count: emDashes, score: emDashScore },
      filler: { count: filler.length, score: Math.min(100, fillerScore) }
    },
    details: {
      burstiness,
      ttr,
      cov,
      vocab,
      chatbot,
      filler
    }
  };
}

/**
 * Generate humanization suggestions
 */
function generateSuggestions(analysis) {
  const suggestions = [];
  
  if (analysis.details.chatbot.length > 0) {
    suggestions.push({
      priority: 'HIGH',
      category: 'Chatbot Artifacts',
      issue: `Found ${analysis.details.chatbot.length} chatbot phrase(s): ${analysis.details.chatbot.join(', ')}`,
      fix: 'Remove these completely. They\'re dead giveaways.'
    });
  }
  
  if (analysis.details.vocab.tier1Words.length > 0) {
    suggestions.push({
      priority: 'HIGH',
      category: 'Tier 1 Vocabulary',
      issue: `Found ${analysis.details.vocab.tier1Words.length} Tier 1 word(s): ${analysis.details.vocab.tier1Words.join(', ')}`,
      fix: 'Replace with simpler alternatives (e.g., "leverage" → "use", "delve" → "explore")'
    });
  }
  
  if (analysis.details.vocab.tier1Phrases.length > 0) {
    suggestions.push({
      priority: 'HIGH',
      category: 'Tier 1 Phrases',
      issue: `Found ${analysis.details.vocab.tier1Phrases.length} Tier 1 phrase(s): ${analysis.details.vocab.tier1Phrases.join(', ')}`,
      fix: 'Rewrite these sections with direct language'
    });
  }
  
  if (analysis.details.filler.length > 0) {
    suggestions.push({
      priority: 'MEDIUM',
      category: 'Filler Phrases',
      issue: `Found ${analysis.details.filler.length} filler phrase(s): ${analysis.details.filler.join(', ')}`,
      fix: 'Simplify (e.g., "in order to" → "to", "due to the fact that" → "because")'
    });
  }
  
  if (analysis.components.cov.score > 50) {
    suggestions.push({
      priority: 'MEDIUM',
      category: 'Sentence Rhythm',
      issue: `Low sentence variation (CoV: ${analysis.components.cov.value})`,
      fix: 'Vary sentence length. Mix short punchy sentences with longer ones.'
    });
  }
  
  if (analysis.components.burstiness.score > 50) {
    suggestions.push({
      priority: 'MEDIUM',
      category: 'Burstiness',
      issue: `Low burstiness (${analysis.components.burstiness.value})`,
      fix: 'Sentences are too uniform. Write more naturally—short, then long, then short.'
    });
  }
  
  if (analysis.details.vocab.tier2Words.length > 5) {
    suggestions.push({
      priority: 'LOW',
      category: 'Tier 2 Vocabulary',
      issue: `Found ${analysis.details.vocab.tier2Words.length} Tier 2 words (suspicious density)`,
      fix: 'Reduce usage. Use simpler alternatives where possible.'
    });
  }
  
  if (analysis.components.emDashes.count > 2) {
    suggestions.push({
      priority: 'LOW',
      category: 'Em Dashes',
      issue: `Found ${analysis.components.emDashes.count} em dashes (—)`,
      fix: 'Replace with commas, periods, or parentheses'
    });
  }
  
  return suggestions;
}

/**
 * Print analysis report
 */
function printReport(analysis) {
  console.log('\n=== AI DETECTION REPORT ===\n');
  console.log(`Overall AI Score: ${analysis.score}/100`);
  
  let likelihood;
  if (analysis.score < 20) likelihood = '✅ Very likely HUMAN';
  else if (analysis.score < 40) likelihood = '🟢 Probably HUMAN';
  else if (analysis.score < 60) likelihood = '🟡 MIXED/Uncertain';
  else if (analysis.score < 80) likelihood = '🟠 Probably AI';
  else likelihood = '🔴 Very likely AI';
  
  console.log(`Likelihood: ${likelihood}\n`);
  
  console.log('--- Statistical Metrics ---');
  console.log(`Burstiness: ${analysis.components.burstiness.value} (${analysis.components.burstiness.score}/100)`);
  console.log(`Type-Token Ratio: ${analysis.components.ttr.value} (${analysis.components.ttr.score}/100)`);
  console.log(`Sentence CoV: ${analysis.components.cov.value} (${analysis.components.cov.score}/100)\n`);
  
  console.log('--- Pattern Detection ---');
  console.log(`Tier 1 Vocabulary: ${analysis.components.vocabulary.tier1} words (${Math.min(100, analysis.components.vocabulary.tier1 * 20)}/100)`);
  console.log(`Tier 2 Vocabulary: ${analysis.components.vocabulary.tier2} words (${Math.min(100, analysis.components.vocabulary.tier2 * 5)}/100)`);
  console.log(`Chatbot Artifacts: ${analysis.components.chatbot.count} (${analysis.components.chatbot.score}/100)`);
  console.log(`Filler Phrases: ${analysis.components.filler.count} (${Math.min(100, analysis.components.filler.score)}/100)`);
  console.log(`Em Dashes: ${analysis.components.emDashes.count} (${analysis.components.emDashes.score}/100)\n`);
}

/**
 * Print suggestions
 */
function printSuggestions(suggestions) {
  console.log('=== HUMANIZATION SUGGESTIONS ===\n');
  
  const high = suggestions.filter(s => s.priority === 'HIGH');
  const medium = suggestions.filter(s => s.priority === 'MEDIUM');
  const low = suggestions.filter(s => s.priority === 'LOW');
  
  if (high.length > 0) {
    console.log('🔴 HIGH PRIORITY:\n');
    high.forEach((s, i) => {
      console.log(`${i + 1}. [${s.category}] ${s.issue}`);
      console.log(`   Fix: ${s.fix}\n`);
    });
  }
  
  if (medium.length > 0) {
    console.log('🟠 MEDIUM PRIORITY:\n');
    medium.forEach((s, i) => {
      console.log(`${i + 1}. [${s.category}] ${s.issue}`);
      console.log(`   Fix: ${s.fix}\n`);
    });
  }
  
  if (low.length > 0) {
    console.log('🟡 LOW PRIORITY:\n');
    low.forEach((s, i) => {
      console.log(`${i + 1}. [${s.category}] ${s.issue}`);
      console.log(`   Fix: ${s.fix}\n`);
    });
  }
  
  if (suggestions.length === 0) {
    console.log('✅ No major issues detected. Text appears human-like.\n');
  }
}

/**
 * Main CLI
 */
function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  
  if (!command || command === 'help' || command === '--help' || command === '-h') {
    console.log(`
AI Humanizer CLI

Usage:
  node humanize.js <command> [options]

Commands:
  score <text>           Calculate AI likelihood score (0-100)
  analyze [options]      Full analysis with breakdown
  suggest [options]      Generate humanization suggestions
  help                   Show this help message

Options:
  -f, --file <path>      Read text from file
  --json                 Output as JSON

Examples:
  node humanize.js score "Your text here"
  node humanize.js analyze -f article.txt
  node humanize.js suggest -f draft.md --json
    `);
    return;
  }
  
  let text = '';
  
  // Check for file input
  const fileIndex = args.indexOf('-f') !== -1 ? args.indexOf('-f') : args.indexOf('--file');
  if (fileIndex !== -1 && args[fileIndex + 1]) {
    const filePath = args[fileIndex + 1];
    try {
      text = fs.readFileSync(filePath, 'utf8');
    } catch (err) {
      console.error(`Error reading file: ${err.message}`);
      process.exit(1);
    }
  } else if (args[1]) {
    text = args.slice(1).join(' ');
  } else {
    console.error('Error: No text provided. Use -f <file> or provide text as argument.');
    process.exit(1);
  }
  
  const jsonOutput = args.includes('--json');
  
  if (command === 'score') {
    const analysis = calculateAIScore(text);
    if (jsonOutput) {
      console.log(JSON.stringify({ score: analysis.score }, null, 2));
    } else {
      console.log(`AI Score: ${analysis.score}/100`);
      if (analysis.score < 20) console.log('✅ Very likely HUMAN');
      else if (analysis.score < 40) console.log('🟢 Probably HUMAN');
      else if (analysis.score < 60) console.log('🟡 MIXED/Uncertain');
      else if (analysis.score < 80) console.log('🟠 Probably AI');
      else console.log('🔴 Very likely AI');
    }
  } else if (command === 'analyze') {
    const analysis = calculateAIScore(text);
    if (jsonOutput) {
      console.log(JSON.stringify(analysis, null, 2));
    } else {
      printReport(analysis);
    }
  } else if (command === 'suggest') {
    const analysis = calculateAIScore(text);
    const suggestions = generateSuggestions(analysis);
    if (jsonOutput) {
      console.log(JSON.stringify({ score: analysis.score, suggestions }, null, 2));
    } else {
      printReport(analysis);
      printSuggestions(suggestions);
    }
  } else {
    console.error(`Unknown command: ${command}`);
    console.error('Run "node humanize.js help" for usage information.');
    process.exit(1);
  }
}

main();
```

