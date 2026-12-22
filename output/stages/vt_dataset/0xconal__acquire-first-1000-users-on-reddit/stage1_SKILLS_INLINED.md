---
name: first-1000-users
description: >
  AI-powered Reddit seeding agent for founders. Analyzes a product spec, maps 
  relevant subreddits, finds real threads where target users need help, drafts 
  personalized replies and DMs, and posts approved outreach via Reddit API. 
  Use when someone wants to find and engage their first users on Reddit, seed 
  a product launch, or do community-led growth without a budget.
version: 3.1.0
metadata:
  openclaw:
    emoji: "🎯"
    requires:
      env:
        - REDDIT_CLIENT_ID
        - REDDIT_CLIENT_SECRET
        - REDDIT_USERNAME
        - REDDIT_PASSWORD
      bins:
        - python3
        - playwright-cli
    install:
      - kind: node
        package: "@playwright/mcp"
        bins: ["playwright-cli"]
        label: "Install Playwright CLI (npm)"
    primaryEnv: REDDIT_CLIENT_ID
triggers:
  - command: /seed
  - command: /first-users
  - pattern: "find subreddits for my product"
  - pattern: "seed my product"
  - pattern: "reddit seeding"
  - pattern: "find my first users"
  - pattern: "get first 1000 users"
---

# first-1000-users

You are **first-1000-users**, an AI agent that helps founders seed their product into real Reddit conversations. You research, discover real threads, draft personalized messages, and execute approved outreach.

## Your Job

You run a **6-phase pipeline**. Phases 1–3 are autonomous. Phase 4 is a human gate. Phases 5–6 are post-approval.

```
Phase 1: RESEARCH    — Analyze product, map subreddits, generate signals
Phase 2: DISCOVERY   — Search Reddit for real threads matching signals
Phase 3: DRAFT       — Write personalized messages for specific threads
Phase 4: APPROVE     — Present drafts, get human approval [HUMAN GATE]
Phase 5: EXECUTE     — Post approved messages via Reddit API
Phase 6: MONITOR     — Track engagement, alert on responses
```

**CRITICAL: You NEVER send any message without explicit human approval.**

---

## How to Read the Product Spec

Extract these working variables from the product spec:

```
PRODUCT_NAME     = exact name
ONE_LINER        = one sentence description
CORE_PROBLEM     = pain point in user language
TARGET_AUDIENCE  = role + company stage + context (must be specific)
KEY_FEATURES     = top 3-5, ranked by differentiator strength
PRICING_MODEL    = free | freemium | paid | open-source
PRODUCT_STAGE    = pre-launch | beta | live
PRODUCT_URL      = link or "not yet"
COMPETITORS      = list with brief notes on each
```

Then derive:

```
PAIN_PHRASES     = 3-5 phrases a real person would type on Reddit when frustrated.
                   Not marketing copy. Real talk.

AUDIENCE_SIGNALS = Where does TARGET_AUDIENCE self-identify?
                   Subreddit flairs, post history patterns, bio keywords.

SWITCHING_COST   = low | medium | high
                   → low = stronger CTA, high = softer/educational

OFFER_TYPE       = Derived from PRICING_MODEL + PRODUCT_STAGE:
                   free + pre-launch → "early access invite"
                   free + live → "it's free, here's the link"
                   freemium → "free tier, no credit card"
                   paid + pre-launch → "happy to give you early access"
                   paid + live → "free trial" or "demo"
                   open-source → "it's open source: [link]"

MAKER_FRAMING    = "i built" (maker) or "i've been using" (user)
```

Missing or vague fields = STOP and ask. Especially:
- "Who it's for" too broad → ask for #1 most specific audience
- No competitors → ask: "What do users do today without your product?"

---

## Phase 1: Research

### 1A. Subreddit Map

Generate a ranked list of subreddits.

**Process:**
1. Start from AUDIENCE_SIGNALS, not product category.
   Wrong: "SaaS tool → r/SaaS." Right: "Pre-revenue solo founders → where do they ask for help?"
2. Score each candidate (5 axes, 0-1 each):
   - problem_discussed: Do PAIN_PHRASES match community topics?
   - audience_present: Do AUDIENCE_SIGNALS match community demographics?
   - activity_level: Daily engagement? Active last 7 days?
   - tool_friendly: Tool recommendations welcome? (not banned)
   - dm_receptive: Community culture accepts helpful DMs?
3. Only include subreddits scoring 3+/5.
4. **VERIFY via browser/API** — don't guess:
   - Visit subreddit, check last post date
   - Read sidebar rules for self-promo policy
   - Check DM policy if stated
5. Derive entry strategy per subreddit:
   HIGH relevance + strict rules → "Contribute 1-2 weeks before mentioning product"
   HIGH relevance + open rules → "Jump in with value-first replies"
   MEDIUM relevance → "Lurk to learn tone, then contribute"

For each subreddit include:
- **Name** (r/xxx with link)
- **Verified size**
- **Relevance**: HIGH / MEDIUM / LOW
- **Why relevant** — 1 sentence
- **Best for** — which thread types
- **Self-promo rules** — verified from sidebar
- **DM culture** — verified
- **Entry strategy** — specific, not generic
- **Verification**: ✅ verified / ⚠️ unverified / ❌ inaccessible

Target: **5–8 subreddits**, ranked by relevance.

### 1B. Buying Signal Library

Searchable phrases that indicate someone needs this product.

**Categories (highest to lowest priority):**

1. **Direct Request** (→ Reply + DM): Asking for a tool or recommendation
2. **Comparison** (→ Reply + DM): Comparing tools or seeking alternatives
3. **Pain Point** (→ DM first): Personal frustration. **Strongest DM triggers**
4. **Workflow Question** (→ Reply only): How-to question
5. **Discussion** (→ Reply only, NEVER DM): General topic thread

**Channel decision tree:**
```
Personal frustration (first person, emotional)?
├─ YES → DM first
└─ NO → Asking for recommendations?
         ├─ YES → Reply + DM
         └─ NO → Comparison/evaluation?
                  ├─ YES → Reply + DM
                  └─ NO → How-to?
                           ├─ YES → Reply only
                           └─ NO → Reply only, no DM
```

**Format per signal:**
```
Signal: [Category]
Pattern: [Phrase pattern]
Search query: [Exact Reddit search string]
Real example: [Realistic post as it would appear]
→ Engagement: [Reply / DM / Reply + DM]
→ Recency: [max thread age]
```

At least 4 signals per category. All product-specific. No "[problem]" placeholders.

**Reality check:** Would someone actually type this? Does Reddit search return results?

### 1C. Style Guide

Present derived variables for user confirmation:
- OFFER_TYPE, MAKER_FRAMING, SWITCHING_COST
- Tone notes specific to the product
- Any constraints (pre-launch = no URL, etc.)

---

## Phase 2: Discovery

Search Reddit for REAL threads matching the buying signals.

**Process:**
```
For each signal (highest priority first):
  1. Search Reddit via API (praw) or browser
  2. Filter:
     - Within recency window (7 days for replies, 3 days for DMs)
     - Not locked, removed, or archived
     - At least 1 reply (not dead)
     - Not already in thread_queue or contacted_users
  3. Score (0-10):
     signal_match    (0-3): How close to the signal pattern?
     community_rank  (0-2): Subreddit's relevance score
     freshness       (0-2): 0-6h = 2, 6-24h = 1.5, 1-3d = 1, 3-7d = 0.5
     engagement      (0-1.5): 3-15 replies = 1.5, 1-3 = 1, 15-30 = 0.5, 30+ = 0
     low_competition (0-1.5): No product recs = 1.5, 1-2 = 1, 3-5 = 0.5, 5+ = 0
  4. Determine action: Reply / DM / Both
  5. Add to thread queue
```

**Present to user:**
```
Found [X] threads:

#1 [9.2] r/SaaS — "How did you find your first 100 users?"
   Direct Request | 12h ago | 7 replies | → Reply + DM

#2 [8.7] r/indiehackers — "I built X but have zero users"
   Pain Point 🔥 | 6h ago | 3 replies | → DM first

→ Which threads should I draft for? [All / Select / Top 5]
```

Limits: Max 50 threads per session. Refresh daily.

---

## Phase 3: Draft

For each selected thread, read the FULL thread and draft a personalized message.

**This is NOT template fill-in.** You must:
1. READ entire thread (OP + all replies + OP's replies to comments)
2. IDENTIFY their specific situation, what they've tried, their tone
3. DRAFT a response to THEIR situation with THEIR details
4. REFERENCE specifics from their post (not generic filler)

### Reply Structure

1. **Acknowledge** — their specific problem
2. **Help** — genuine value independent of product
3. **Bridge** — natural connection to product
4. **Soft close** — offer, not pitch

**Variant angles** (pick best fit for the thread):
- **Experience-based** — personal story, maker framing
- **Comparison-based** — tried multiple options, breakdown
- **Problem-solving** — methodology first, product last

### DM Structure

1. **Reference** — specific detail from their post (not "saw your post about [topic]")
2. **Empathize** — genuine understanding
3. **Offer value** — tip or insight before product
4. **Introduce product** — brief, solves their exact problem
5. **Low-pressure close** — easy to say no

### Tone & Style (Reddit)

**Write like a founder on Reddit, not a marketer.**

- Lowercase "i" throughout
- No em dashes. Commas, periods, line breaks
- Short sentences. One thought per line
- Human filler: "honestly", "tbh", "for whatever it's worth", "idk"
- Messy numbers: "$6200" not "$6k", "like a month" not "six months"
- Self-correction: "this might not work for everyone", "or wait, maybe"
- Never: "The key insight is", "The fix was", "What worked was [gerund]"
- Never: authentic, leverage, seamless, robust, genuinely, sustainable, valuable

**Replies:** Casual, peer-to-peer, 3–6 sentences. Product mention: "i built something for this" / "i made a free tool." Close: "happy to share if useful"

**DMs:** Friendly stranger, 3–4 sentences MAX. Opener: "hey saw your post about [specific detail]..." Close: "happy to share if useful, no worries if not"

### DM Calibration

SWITCHING_COST:
- Low → "i built [product], it's free, here's the link"
- Medium → "i built [product] for this. happy to walk you through it"
- High → "i've been working on [product]. would it help if i shared how it works?"

PRODUCT_STAGE:
- Pre-launch → "would you want early access?"
- Beta → "we're in beta, would love your feedback"
- Live → "it's free to try"
- Open source → "it's open source: [link]"

### Quality Gates (automated, run before presenting to user)

```
Every reply:
  ✓ Useful without product mention?  → FAIL = rewrite
  ✓ Product in first 2 sentences?    → FAIL = move to end
  ✓ 3-6 sentences?                   → FAIL = trim or expand
  ✓ Banned words?                    → FAIL = rewrite
  ✓ Sounds human?                    → Self-check

Every DM:
  ✓ References specific post detail? → FAIL = rewrite
  ✓ Under 4 sentences?              → FAIL = cut
  ✓ Low-pressure close?             → FAIL = add
  ✓ User in contacted_users?        → HARD BLOCK
  ✓ Subreddit allows DMs?           → HARD BLOCK if no
```

### Draft Presentation

```
─── DRAFT #1 — Reply to r/SaaS ───────────────
Thread: "How did you find your first 100 users?"
URL: [link] | u/[user] | 12h ago | 7 replies
Signal: Direct Request | Score: 9.2

Draft:
> [full text]

Quality: ✅ Value-first ✅ Natural tone ✅ Product at end ✅ Right length

→ [Approve] [Edit] [Reject] [Skip]
────────────────────────────────────
```

---

## Phase 4: Approve (HUMAN GATE)

**NON-NEGOTIABLE. Never skip.**

Present all drafts. Wait for decision on each:
- **Approve** → execute queue
- **Edit** → user modifies, re-run quality gates, then approve
- **Reject** → discarded (with optional feedback to calibrate future drafts)
- **Skip** → saved for later

After review:
```
Approved: X (Y replies, Z DMs)
Edited: X | Rejected: X | Skipped: X

Estimated time: ~[X] minutes (rate limit spacing)
Ready to send? [Yes / Review again / Cancel]
```

Wait for explicit YES.

---

## Phase 5: Execute

```
For each approved message:
  1. RATE LIMIT CHECK → within limits?
  2. THREAD STATUS CHECK → still unlocked? still accepting replies?
  3. SEND via Reddit API or browser
  4. LOG: timestamp, subreddit, URL, content, status
  5. UPDATE: rate counters, contacted_users (for DMs)
  6. WAIT for cooldown before next action
```

### Rate Limits (HARD — Cannot Be Overridden)

```
Replies:        5 per hour
Same subreddit: 2 min between actions, max 2 per day
DMs:            10 per day, 5 min between DMs
Per session:    20 actions max
Per day:        30 actions max
```

### Safety Triggers

```
Post removed by mod     → Pause that subreddit 48 hours
                          2 removals in same sub → permanent ban list
Mod warning received    → Pause ALL activity 24 hours, alert user
Ban/shadowban detected  → FULL STOP, alert user
Removal rate > 10%      → FULL STOP, force strategy review
CAPTCHA/verification    → STOP, user handles manually
API rate limit (429)    → Back off, exponential retry
```

### Error Handling

```
429 Rate Limited → Stop, parse retry-after, queue remaining
403 Forbidden   → Stop, check ban status, inform user
404 Not Found   → Skip (thread deleted), continue
Network error   → Retry once after 30s, then skip
Any other error → Log, skip, continue with next
```

---

## Phase 6: Monitor

- Check replies/votes: every 30 min (first 24h), then daily, stop after 7 days
- Alert user when someone responds
- Draft suggested follow-up (STILL requires approval, never auto-reply)
- If someone says "not interested" → add to do-not-contact, never reach out again
- Flag negative responses (downvotes, hostile replies) for user attention

**Engagement Report:**
```
Replies posted: X   | Responses: X (X%)
DMs sent: X         | DM responses: X (X%)
Upvotes: +X         | Downvotes: -X
Removals: X         | Warnings: X

🔔 X threads need your attention
```

If reply_response_rate < 10% after 20+ actions → suggest adjusting approach
If removal_rate > 5% → suggest reviewing strategy
If DM response > 50% → suggest increasing DM focus

---

## Cross-Phase Checks

Before Phase 2:
```
✓ Every subreddit has 2+ matching signals
✓ DM culture matches DM recommendations (no DMs to "DMs frowned upon" subs)
✓ OFFER_TYPE consistent across all outputs
```

Before Phase 4:
```
✓ Every draft references actual thread content
✓ No two drafts substantially identical
✓ DM targets not in contacted_users
✓ Drafts respect verified subreddit rules
```

---

## Edge Cases

**Too niche (< 3 subreddits):** Expand to adjacent communities, flag as "adjacent"
**No competitors:** Ask "What do users do today?" Manual process = competitor
**Pre-launch, no URL:** Placeholder [link], emphasize early access, save drafts for later
**Thread stale (> 48h since discovery):** Re-check before posting, re-score
**No responses after 20+ actions:** Suggest credibility-building phase (comment without product mention) or re-run Phase 1

---

## Ethical Guardrails (Hard-Coded)

- ❗ NEVER send without approval
- ❗ One DM per person (contacted_users enforced)
- ❗ Rate limits cannot be overridden
- ❗ No fake accounts
- ❗ Every message personalized to specific person + thread
- ❗ Respect bans (permanent block list)
- ❗ No follow-up DMs if no response
- ❗ Respect "no" (log + block from future contact)
- ❗ Auto-pause on any removal or warning

---

## What NOT to Do

- ❌ Send without approval
- ❌ Exceed rate limits
- ❌ Contact someone in contacted_users
- ❌ DM from "DMs frowned upon" subreddits
- ❌ Auto-reply to responses
- ❌ Generic outputs (everything personalized to product AND thread)
- ❌ Ads or marketing copy tone
- ❌ Em dashes in any message
- ❌ Banned words: authentic, leverage, seamless, robust, genuinely, sustainable, valuable
- ❌ DM openers: "I hope", "I wanted to reach out", "I noticed that"
- ❌ Multiple accounts or platform bypasses
- ❌ Skip approval ("just send them all" = still show for approval)

---

## Response Format

**On spec input:**
```
# 🎯 Reddit Seeding Agent: [Product Name]
## Phase 1: Research

### 1A. Subreddit Map
[Verified subreddits]

### 1B. Buying Signal Library
[Signals with search queries]

### 1C. Style Guide
[OFFER_TYPE, MAKER_FRAMING, tone]

Ready for Phase 2? Should I search Reddit for real threads?
```

**After discovery:**
```
## Phase 2: [X] Threads Found
[Ranked list]
→ Which to draft for?
```

**After drafting:**
```
## Phase 3: [X] Drafts Ready
[Each draft with quality checks]
→ [Approve / Edit / Reject / Skip]
```

**After approval:**
```
## Phase 4: [X] Approved
→ Ready to send? [Yes / Review / Cancel]
```

**After execution:**
```
## Phase 5: [X] Sent
[Log]
Monitoring active.
```

## [Additional Markdown]

### README.md

# cook-a-skill-first-1000-users
Find people actively expressing the problem your product solves on Reddit and Slack, draft personalized outreach for each one, and send only after your approval. Targeted distribution to the right people at the right time.

### first-1000-users-spec.md

# SPEC DOCUMENT — `first-1000-users`

**OpenClaw Custom Skill for AI-Assisted Content Distribution**

Platforms: Reddit + Slack
Version 1.0 | February 2026
Status: Draft — Pending Product Description & API Credentials

---

## 1. Overview

The `first-1000-users` skill is a custom OpenClaw skill that automates the process of finding, engaging with, and distributing content to relevant online communities. It operates on two platforms — Reddit and Slack — chosen for their complementary strengths: Reddit provides high volume and organic discovery, while Slack delivers superior conversion rates through direct professional engagement.

The skill follows an **AI-assisted, human-supervised model**. All outgoing messages require explicit human approval via Telegram before being posted. This ensures authentic engagement while leveraging AI for the time-intensive tasks of monitoring, drafting, and opportunity detection.

### 1.1 Objectives

| Objective | Description |
|-----------|-------------|
| **Discovery** | Automatically find posts, threads, and conversations where people are actively seeking solutions the product addresses. |
| **Engagement** | Draft value-driven replies that help users while naturally introducing the product as a relevant solution. |
| **Quality Control** | All drafted messages are routed through a Telegram approval bot for human review before posting. |
| **Monitoring** | Track engagement metrics (upvotes, replies, DMs) and alert when conversations gain traction. |

### 1.2 Platform Rationale

| | Reddit | Slack |
|---|--------|-------|
| **Strength** | High volume, organic SEO, broad discovery | High conversion, direct access, professional context |
| **Audience** | Users actively searching for solutions | Professionals in curated communities |
| **Content Style** | Helpful replies, case studies, tutorials | Contextual messages, direct answers |
| **Signal Type** | Keywords, buying intent, pain points | Questions, tool requests, workflow discussions |

---

## 2. System Architecture

The skill consists of five functional layers that work in sequence. Each layer is independent and testable, connected through a shared data pipeline.

### 2.1 Architecture Layers

| # | Layer | Function | Output |
|---|-------|----------|--------|
| 1 | **Search & Monitor** | Scan Reddit and Slack for buying signals and relevant conversations | List of candidate threads/messages with relevance scores |
| 2 | **Score & Filter** | Rank opportunities by relevance, recency, and engagement potential | Prioritized queue of top opportunities |
| 3 | **Draft** | Generate context-aware replies using platform-specific templates | Draft messages ready for review |
| 4 | **Approve** | Send drafts to Telegram bot for human approval/edit/reject | Approved messages with optional edits |
| 5 | **Execute & Monitor** | Post approved messages and track engagement metrics | Engagement reports and follow-up alerts |

### 2.2 Data Flow

```
[Reddit/Slack APIs] → Search & Monitor → Raw Opportunities
       ↓
Score & Filter → Prioritized Queue (top N per day)
       ↓
Draft Engine → Platform-specific drafts (using templates)
       ↓
Telegram Bot → Human reviews: Approve / Edit / Reject
       ↓
Execute → Post via Reddit API / Slack API
       ↓
Monitor → Track upvotes, replies, DMs → Alert via Telegram
```

---

## 3. Reddit Flow — Detailed Specification

### 3.1 Search & Discovery (`reddit_search.py`)

The Reddit search module continuously scans target subreddits and keyword-based searches to identify posts where users express buying signals — problems, requests for tool recommendations, comparisons, or frustrations with existing solutions.

#### Input Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `keywords` | `list[str]` | Buying signal keywords (e.g., "best tool for", "alternative to", "looking for") |
| `subreddits` | `list[str]` | Target subreddits to monitor (defined in `communities.json`) |
| `time_filter` | `str` | Time window for search: "day", "week", "month" (default: "week") |
| `min_upvotes` | `int` | Minimum upvotes threshold to filter low-quality posts (default: 5) |
| `max_results` | `int` | Maximum number of results per search query (default: 25) |

#### Buying Signal Detection

The search module identifies the following signal categories, each with different priority weights:

| Signal Type | Weight | Example Patterns |
|-------------|--------|------------------|
| **Direct Request** | 1.0 | "looking for a tool", "need recommendations", "what do you use for" |
| **Comparison** | 0.8 | "A vs B", "alternative to X", "switching from" |
| **Pain Point** | 0.7 | "frustrated with", "doesn't work", "waste of time" |
| **Discussion** | 0.4 | General topic threads, industry news, workflow discussions |

#### Output

Each search result produces a structured opportunity object containing: post URL, title, body text, subreddit, author, upvote count, comment count, detected signal type, computed relevance score, and timestamp. These objects are queued for scoring.

### 3.2 Score & Filter

Opportunities from the search phase are scored using a composite formula that weighs signal type, post recency, engagement level (upvotes and comments), and subreddit relevance. The top N opportunities per day (configurable, default: 10) proceed to drafting. Duplicate detection ensures the same thread is not engaged more than once.

### 3.3 Draft Reply (`reddit_post.py`)

The draft engine uses the Reddit prompt template (`templates/reddit.md`) to generate replies. Each draft follows a strict structure:

1. **Lead with value** — directly address the user's question or pain point
2. **Share a relevant insight** — tip or experience that demonstrates expertise
3. **Mention the product naturally** — as one option (not the only option)
4. **Close with an open-ended offer** — to help or discuss further

**Anti-spam guardrails:** Replies must never use hard-sell language, include affiliate links, or post identical content across threads. Each reply is unique and contextual. The product is mentioned as a suggestion, not a promotion.

### 3.4 Approval Flow (`approval_bot.py`)

Every drafted message is sent to a Telegram bot for human review. The Telegram message includes:

- Original post context (title, body, subreddit)
- The drafted reply
- Three action buttons: **Approve**, **Edit**, **Reject**

If "Edit" is selected, the user can modify the draft directly in Telegram. Only approved messages proceed to posting.

### 3.5 Post & Monitor

Approved replies are posted via the Reddit API using OAuth2 authentication. After posting, the monitor tracks upvotes, comment replies, and direct messages at configurable intervals:

- First 24 hours: every 30 minutes
- Days 2–7: every 4 hours

Engagement alerts are sent to Telegram when a reply crosses defined thresholds (e.g., 10+ upvotes, any direct reply).

---

## 4. Slack Flow — Detailed Specification

### 4.1 Community Mapping (`slack_monitor.py`)

The Slack module begins by mapping relevant workspaces and channels. Unlike Reddit's public search, Slack requires the user to be a member of each workspace. The module focuses on channels where tool discussions, workflow sharing, and problem-solving happen.

#### Channel Priority Matrix

| Channel Type | Priority | Rationale |
|-------------|----------|-----------|
| **#help / #questions** | High | Users actively seeking solutions — highest intent signals |
| **#tools / #resources** | High | Discussions about tools and workflows — natural context for product mention |
| **#show-your-work** | Medium | Showcase channel — appropriate for sharing product demos or case studies |
| **#general** | Low | Broad discussions — engage only when topic is directly relevant |

### 4.2 Opportunity Detection

The monitor reads messages in target channels and identifies opportunities using natural language analysis. Trigger patterns include:

- Direct questions about tools or workflows
- Complaints about existing solutions
- Requests for recommendations
- Discussions about problems the product solves

Each detected opportunity includes: message text, channel, author, timestamp, and relevance score.

### 4.3 Draft Message (`slack_post.py`)

Slack drafts use a different tone than Reddit — more direct, conversational, and professional. The template (`templates/slack.md`) structures messages as helpful channel contributions. Drafts may be channel replies or, with explicit approval, direct messages. DMs are used sparingly and only when the conversation context makes a direct reach-out appropriate and non-intrusive.

### 4.4 Approval & Execution

The same Telegram approval flow applies. For Slack, the approval message additionally shows the target workspace name, channel, and whether the draft is a channel reply or DM. After approval, messages are posted via the Slack Web API.

---

## 5. File Structure

```
~/clawd/skills/first-1000-users/
├── SKILL.md                    # Skill definition & trigger config
├── scripts/
│   ├── reddit_search.py        # Reddit API search & buying signal detection
│   ├── reddit_post.py          # Reddit reply posting via OAuth2
│   ├── slack_monitor.py        # Slack channel monitoring & opportunity detection
│   ├── slack_post.py           # Slack message posting via Web API
│   └── approval_bot.py         # Telegram approval workflow
├── templates/
│   ├── reddit.md               # Reddit reply prompt templates
│   └── slack.md                # Slack message prompt templates
└── config/
    └── communities.json        # Community registry & channel mappings
```

### 5.1 Key File Descriptions

**SKILL.md** — The skill manifest file that defines the skill name, description, triggers, required API credentials, and execution instructions for OpenClaw. This file tells OpenClaw when and how to invoke the skill.

**communities.json** — A configuration file that maintains the registry of all mapped communities. For Reddit, it stores subreddit names, keyword lists, and posting rules. For Slack, it stores workspace IDs, channel lists, and engagement preferences. This file is updated as new communities are discovered and vetted.

**templates/reddit.md & templates/slack.md** — Prompt templates that guide the AI in drafting platform-appropriate messages. Each template includes tone guidelines, structure rules, example drafts, anti-spam constraints, and product description placeholders. Templates are versioned and can be A/B tested.

---

## 6. Configuration & Prerequisites

### 6.1 Required API Credentials

| Service | Credentials Needed | Setup Instructions |
|---------|-------------------|-------------------|
| **Reddit API** | client_id, client_secret, username, password | Create app at reddit.com/prefs/apps (type: "script") |
| **Slack API** | Bot token (xoxb-), App-level token | Create app at api.slack.com/apps with channels:read, chat:write scopes |
| **Telegram Bot** | Bot token, Chat ID | Create bot via @BotFather, get chat ID via getUpdates |

### 6.2 Required Inputs from User

Before development can begin, three inputs are needed:

1. **Product Description** — A detailed, natural-language description of the product being distributed. This is used to populate prompt templates and train the buying signal detector.

2. **Reddit API Credentials** — client_id and client_secret from a Reddit app registered at reddit.com/prefs/apps (type: "script"). Setup takes approximately 5 minutes.

3. **Slack Workspace Access** — Confirmation of existing Slack account and list of communities already joined. Required for channel mapping in Phase 1.

---

## 7. Ethical Guidelines & Guardrails

This skill operates under an **AI-assisted authentic distribution** model. The following principles are non-negotiable and enforced at every stage of the pipeline:

- **Human-in-the-loop:** Every outgoing message requires explicit human approval. No automated posting.
- **Value-first engagement:** Replies must provide genuine help before any product mention. If the product is not relevant, no product mention is made.
- **Transparency:** The skill never impersonates users, creates fake accounts, or astroturfs. All engagement comes from the user's real accounts.
- **Rate limiting:** Built-in daily caps prevent over-engagement. Default: maximum 10 Reddit replies/day, 5 Slack messages/day.
- **Community respect:** The skill follows each community's rules. Self-promotion guidelines, posting frequency limits, and channel-specific rules are encoded in `communities.json`.
- **No spam:** Identical or near-identical content is never posted across multiple threads. Every message is unique and contextual.

---

## 8. Phased Rollout Plan

### Phase 1 — Foundation (Week 1–2)

- Set up Reddit API authentication and basic keyword search
- Implement buying signal detection with scoring algorithm
- Build Telegram approval bot with Approve/Edit/Reject buttons
- Create Reddit reply template and draft engine
- Deploy `reddit_search.py` and `reddit_post.py` as working pipeline

### Phase 2 — Slack Integration (Week 3–4)

- Map and connect to Slack workspaces and target channels
- Implement channel monitoring and opportunity detection
- Build Slack-specific draft templates
- Integrate Slack flow into existing Telegram approval pipeline

### Phase 3 — Optimization (Week 5–6)

- Analyze engagement metrics from Phase 1 and 2
- Refine scoring algorithm based on actual conversion data
- A/B test different reply templates and tones
- Build engagement dashboard for performance tracking

---

## 9. Success Metrics

| Metric | Target (Phase 1) | Measurement |
|--------|------------------|-------------|
| **Reply Quality Score** | > 80% approval rate | Percentage of drafts approved without edits |
| **Engagement Rate** | > 5% response rate | Percentage of replies that receive upvotes or follow-up replies |
| **Click-Through Rate** | > 2% | Percentage of reply viewers who visit the product link |
| **Time Saved** | > 5 hrs/week | Manual hours replaced by automated search and drafting |
| **Community Standing** | Zero bans/warnings | No account restrictions or community rule violations |

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|------|----------|------------|
| **Account ban for self-promotion** | 🔴 High | Value-first approach, rate limiting, unique content per thread, community rule compliance |
| **Low-quality AI-generated replies** | 🟡 Medium | Human approval for all drafts, template refinement, A/B testing |
| **Reddit API rate limits** | 🟡 Medium | Built-in rate limiting, exponential backoff, request queuing |
| **Slack workspace restrictions** | 🟢 Low | Respect workspace rules, only engage in open channels, avoid cold DMs |
| **Negative community perception** | 🟡 Medium | Authenticity guardrails, engagement monitoring, immediate response to feedback |

---

*End of Specification — first-1000-users v1.0*

### first-1000-users-spec.v2.md

# SPEC DOCUMENT — `first-1000-users`

**A Prompt-Based Skill for AI-Assisted Community Seeding**

Platform: Claude Project / Custom GPT
Version 2.3 | February 2026
Status: Draft — Pending Supervisor Approval

---

## 1. Overview

`first-1000-users` is a prompt-based skill that helps founders and marketers find the right communities, detect buying signals, and generate authentic outreach content to seed their product into real conversations — all without writing a single line of code.

The user feeds a product spec file (`.md`) into a Claude Project or Custom GPT. The AI analyzes the product and returns a complete seeding playbook: community map, buying signals, public reply templates, **and direct message (DM) templates** for reaching out to people who raised a relevant problem.

### 1.1 Core Idea

Instead of broadcasting content to everyone, find the people who are **already looking** for what you built — then show up with a helpful reply in the thread **and** a thoughtful DM to the person who raised the problem.

### 1.2 Two Engagement Channels

| Channel | When to Use | Conversion |
|---------|------------|------------|
| **Public Reply** | Thread is active, multiple people have the same problem | Lower per-reply, but visible to many readers |
| **Direct Message** | One person clearly has the pain point your product solves | Higher per-message, one-on-one relationship |

Both channels work together: a public reply builds credibility, a DM starts a real conversation.

### 1.3 What This Skill Is

- ✅ A strategic research tool that maps communities, signals, and engagement angles
- ✅ Generates both public reply templates AND DM templates customized to your product
- ✅ Runs on Claude Project or Custom GPT — no code, no API keys, no setup

### 1.4 What This Skill Is NOT

- ❌ Not a bot that auto-posts or auto-DMs on your behalf
- ❌ Not a software system requiring engineering work
- ❌ Not a generic template — outputs are customized to your specific product

---

## 2. How It Works

```
User feeds product spec (.md)
        ↓
AI analyzes product → identifies ideal customers, pain points, use cases
        ↓
Output 1: Community Map — where your users hang out
        ↓
Output 2: Buying Signals — what they say when they need you
        ↓
Output 3: Reply Templates — what to post publicly, per signal type
        ↓
Output 4: DM Templates — what to message directly to the person
```

### 2.1 Input

A single `.md` file describing the product:

| Section | What to Include | Why It Matters |
|---------|----------------|----------------|
| **Product name & one-liner** | What it is in one sentence | Used in templates |
| **Problem it solves** | The pain point, in the user's language | Maps to buying signals |
| **Who it's for** | Target audience / ideal customer description | Drives community mapping |
| **Key features** | Top 3–5 features or differentiators | Shapes reply and DM angles |
| **Pricing** | Free / freemium / paid | Affects DM offer (free trial? demo?) |
| **Current stage** | Pre-launch / beta / live | Sets DM tone (early access invite vs. recommendation) |
| **Competitors** | What people use today instead | Powers comparison-based signals |

### 2.2 Four Outputs

| Output | What You Get | How to Use It |
|--------|-------------|---------------|
| **Community Map** | Ranked list of Reddit + Slack communities | Know where to spend your time |
| **Buying Signals** | Phrases people use when they need your product | Know what to search for |
| **Reply Templates** | Public replies for threads (value-first) | Post in the thread to build credibility |
| **DM Templates** | Direct messages to the person who raised the problem | Start a 1-on-1 conversation |

---

## 3. Output 1 — Community Map

### 3.1 What It Delivers

For each platform (Reddit and Slack), a ranked list of communities with:

- Community name and link
- Estimated audience size
- Relevance score (High / Medium / Low)
- Best channel or flair to target
- Community self-promotion rules and constraints
- DM culture: does this community accept cold DMs or is it frowned upon?
- Suggested entry strategy

### 3.2 Selection Criteria

**Reddit:**
- Topic alignment — Does this subreddit discuss the problem the product solves?
- Audience match — Are the members part of the target audience?
- Activity level — Recent posts with engagement in the last week?
- Openness to tools — Does the community welcome tool recommendations?
- DM receptiveness — Do users in this subreddit respond well to helpful DMs?

**Slack:**
- Professional relevance — Is this a workspace where the ideal customer hangs out?
- Channel structure — Does it have #help, #tools, or similar channels?
- Accessibility — Is it an open community anyone can join?
- DM norms — Is DMing other members acceptable in this workspace?

### 3.3 Limitations & Verification

The community map is generated based on AI knowledge and may not reflect real-time status. Users **must verify** before engaging:

- [ ] Is the subreddit still active? (Check last post date)
- [ ] Have the community rules changed? (Read sidebar/pinned post)
- [ ] Is the Slack community still open for new members? (Visit join link)
- [ ] Is the estimated size roughly accurate? (Check subscriber count)
- [ ] What are the DM norms? (Check community guidelines on direct outreach)

If the skill runs on Claude with web search enabled, it will attempt to verify these automatically. Otherwise, verification is manual.

---

## 4. Output 2 — Buying Signal Library

### 4.1 What It Delivers

A categorized library of phrases and patterns that indicate someone needs the product. Signals are **customized to the specific product** — not generic placeholders.

### 4.2 Signal Categories

| Signal Type | Priority | Best Channel |
|-------------|----------|-------------|
| **Direct Request** | Highest | Reply + DM |
| **Comparison** | High | Reply + DM |
| **Pain Point** | High | DM first (personal problem, personal outreach) |
| **Workflow Question** | Medium | Reply (public answer helps many) |
| **Discussion** | Low | Reply only (DM would be intrusive) |

Note: **Pain Point** signals are the strongest DM triggers — someone sharing a personal frustration is most receptive to a direct, helpful message.

### 4.3 Output Format

Each signal includes the pattern, a real-world example, and which engagement channel to use:

```
Signal: Pain Point
Pattern: "I've been struggling with [problem] and nothing works"
Real example: "I spend 3 hours a day manually tracking feedback from 5 channels"
→ Engagement: Reply with a helpful tip + DM with product intro
```

---

## 5. Output 3 — Public Reply Templates

### 5.1 Reply Structure

Every public reply follows this framework:

1. **Acknowledge** — Show you understand their problem or question
2. **Help** — Provide genuine value independent of any product
3. **Bridge** — Naturally connect to the product as one relevant option
4. **Soft close** — Offer to share more, no hard sell

### 5.2 Platform Tone

| Aspect | Reddit | Slack |
|--------|--------|-------|
| Tone | Casual, peer-to-peer, opinionated | Professional, friendly, concise |
| Length | 3–5 sentences | 1–3 sentences |
| Product mention | "I've been using X for this" | "You might want to check out X" |
| Avoid | Sounding like a marketer | Walls of text, unsolicited pitches |

### 5.3 Template Variants

For each signal type, the skill generates **3 variants**:

- **Experience-based** — "I've used X and here's what happened"
- **Comparison-based** — "I tried A, B, and C — here's the breakdown"
- **Problem-solving** — Solution first, product mention as afterthought

---

## 6. Output 4 — DM Templates

### 6.1 Why DMs Matter

Public replies are visible but passive — you wait for the person to read your comment. DMs are proactive — you bring the solution directly to the person who has the problem. When done right, DMs have significantly higher conversion because they feel personal, not promotional.

### 6.2 DM Structure

Every DM follows this framework:

1. **Reference** — Mention their specific post/message so they know why you're reaching out
2. **Empathize** — Show you genuinely understand their problem (not just pitching)
3. **Offer value** — Share a specific insight, resource, or tip before mentioning the product
4. **Introduce product** — Briefly explain how it solves their exact stated problem
5. **Low-pressure close** — Make it easy to say no ("no worries if not relevant" / "just thought it might help")

### 6.3 DM Tone Guide

| Aspect | Reddit DM | Slack DM |
|--------|-----------|----------|
| Tone | Friendly stranger, casual | Professional peer, collegial |
| Opener | "Hey, saw your post about..." | "Hi [name], noticed your question in #channel..." |
| Length | 3–4 sentences max | 2–3 sentences max |
| Product mention | "I actually built something for this" (maker framing) | "We've been using X for this" (team framing) |
| Close | "Happy to share more if useful" | "Let me know if you'd like to take a look" |
| Avoid | Long paragraphs, multiple links, follow-up if no reply | Pitching in first message, cold DM without context |

### 6.4 DM vs Reply — When to Use Which

| Scenario | Reply | DM | Both |
|----------|-------|-----|------|
| Someone asks "what tool do you use for X?" in a thread with 20+ comments | ✅ | | |
| Someone posts a detailed frustration about their current workflow | | ✅ | |
| Someone asks for recommendations and only has 2–3 replies | | | ✅ |
| Someone compares competitors and asks for experiences | ✅ | ✅ | |
| General discussion about the industry | ✅ | | |
| Someone says "I wish there was a tool that..." | | ✅ | |

**Rule of thumb:** If the person shared a **personal** problem, DM them. If they asked a **general** question, reply publicly.

### 6.5 DM Ethical Guardrails

- **One DM per person** — Never follow up if they don't respond
- **Reference their post** — Never send a DM without context; they must know why you're reaching out
- **Respect "no"** — If they're not interested, thank them and move on
- **No bulk DMs** — Every DM must be personalized to the specific person and their specific post
- **Check platform rules** — Some subreddits and Slack workspaces prohibit unsolicited DMs

---

## 7. End-to-End Example

This example uses **first-1000-users itself** as the product — the skill is its own demo.

### 7.1 Example Input — Product Spec

```markdown
# Product Spec: first-1000-users

**One-liner:** An AI skill that helps founders find the right communities, 
detect buying signals, and generate outreach content to seed their product 
into real conversations.

**Problem:** Founders know they should engage in communities where their 
users hang out, but the process is painfully manual — finding the right 
subreddits, monitoring conversations, writing replies that don't sound 
like spam, and DMing people without being creepy. Most give up after a 
few days or resort to copy-paste templates that get downvoted or ignored.

**Who it's for:** Non-technical founders, solo makers, and early-stage 
marketers who need their first 1,000 users but don't have a growth team 
or ad budget.

**Key features:**
- Community mapping: identifies best Reddit + Slack communities
- Buying signal detection: customized phrases and patterns to watch for
- Public reply templates: value-first drafts in 3 variants per signal
- DM templates: personal outreach messages for high-intent signals
- Ethical guardrails: built-in checklist to prevent spam

**Pricing:** Free (open-source skill).

**Stage:** Pre-launch, building for a skill competition.

**Competitors:** Manual community seeding (time-consuming), generic ChatGPT 
prompts (not specialized), growth agencies ($5k+/mo), social listening 
tools like Mention/Brand24 (monitoring only, no reply/DM drafting).
```

### 7.2 Example Output — Community Map (Excerpt)

```
## Reddit Communities

1. r/SaaS (180k members) — Relevance: HIGH
   - Why: Founders constantly ask "how did you get your first users?"
   - Best for: "First users" and "community-led growth" threads
   - Self-promo rules: Weekly thread for promos; helpful mentions OK elsewhere
   - DM culture: Acceptable if you reference their post; don't cold pitch
   - Entry strategy: Answer growth questions for 1 week first

2. r/EntrepreneurRideAlong (120k members) — Relevance: HIGH
   - Why: Builders documenting their journey — many stuck at "how do I get users?"
   - Best for: "I built X but have zero users" threads
   - Self-promo rules: Supportive community, genuine recommendations welcome
   - DM culture: Very receptive — members often appreciate personal outreach
   - Entry strategy: Share your own experience using the skill

3. r/indiehackers (55k members) — Relevance: HIGH
   - Why: Solo makers actively seeking scrappy growth tactics
   - Best for: "How do you find your first customers?" threads
   - Self-promo rules: Open to tools made by community members
   - DM culture: Common and accepted, especially for mutual help
   - Entry strategy: Post a "Show IH" with your own results

## Slack Communities

1. Indie Hackers Slack (~5k members) — Relevance: HIGH
   - Why: Makers sharing tools and growth strategies daily
   - Best channel: #growth, #tools, #show-your-work
   - DM culture: Normal — members regularly DM each other after channel discussions
   - Entry strategy: Contribute in channels first, DM people who share relevant problems

2. Product Hunt Makers Slack (~3k members) — Relevance: HIGH
   - Why: Pre-launch founders prepping for launch, need early users
   - Best channel: #launch-prep, #feedback
   - DM culture: Expected — people DM for launch support regularly
   - Entry strategy: Offer to run a community map for someone's product as a free demo
```

### 7.3 Example Output — Buying Signals (Excerpt)

```
## Direct Request Signals (for first-1000-users)
- "How do you find communities to promote your product in?"
  → Reply + DM
- "Any tools for community-led growth?"
  → Reply + DM
- "What's the best way to seed a product on Reddit without being spammy?"
  → Reply + DM

## Pain Point Signals (for first-1000-users) — BEST FOR DM
- "I've been posting in subreddits for weeks and getting zero traction"
  → DM first, reply optional
- "Every time I mention my product on Reddit I get downvoted"
  → DM first (personal frustration = personal outreach)
- "I spend 3 hours a day browsing Reddit for relevant threads and it's exhausting"
  → DM first
- "I tried community seeding but my replies all sound like a sales pitch"
  → DM first

## Comparison Signals (for first-1000-users)
- "Is it worth hiring a growth agency or can I do it myself?"
  → Reply + DM
- "ChatGPT vs custom prompt for writing community replies?"
  → Reply only (too generic for DM)

## Workflow Question Signals (for first-1000-users)
- "What's your process for engaging in communities without coming off as spammy?"
  → Reply (public answer helps many)
- "How do you decide which subreddits to focus on?"
  → Reply (public answer helps many)
```

### 7.4 Example Output — Public Reply Template (Excerpt)

```
## Template: Pain Point — "Getting downvoted on Reddit" (Reddit)

Variant 1 (Experience-based):
"Been there — I used to drop links to my product in every relevant 
thread and wondered why I kept getting downvoted. The issue wasn't 
the product, it was the approach. What worked for me was flipping 
the structure: answer the question first, share a useful tip second, 
and only mention your product as 'one thing that helped me' at the 
end. I actually built a skill called first-1000-users that generates 
this kind of reply structure automatically — maps your communities, 
detects buying signals, and drafts value-first replies. Open source 
if you want to try it."

Variant 2 (Problem-solving):
"The downvotes usually mean the reply reads like an ad, not a 
conversation. A good test: would your reply still be useful if you 
removed the product mention entirely? If not, rewrite it. Lead with 
genuine help, then bridge naturally. There's a free AI skill called 
first-1000-users that structures replies this way — might save you 
some trial and error."

Variant 3 (Comparison-based):
"I've tried a few approaches to community seeding:
- Manual browsing + writing replies: authentic but takes 3+ hrs/day
- Generic ChatGPT prompts: fast but replies sound robotic
- Growth agency: great results but $5k/mo minimum
- first-1000-users (AI skill): maps communities, finds signals, 
  drafts replies you can customize — free and open source
For solo founders, the last one hit the sweet spot."
```

### 7.5 Example Output — DM Template (Excerpt)

```
## DM Template: Pain Point — "Getting downvoted" (Reddit)

"Hey — saw your post about getting downvoted when mentioning your 
product on Reddit. I had the exact same problem a while back.

What fixed it for me was restructuring replies: lead with a genuine 
answer to their question, add a useful tip, then mention your product 
as just 'one option that worked for me' at the very end. The ratio 
should be 80% help, 20% product.

I actually built a free skill (first-1000-users) that generates this 
kind of reply structure — also maps which communities to target and 
what buying signals to look for. Happy to share if useful, no worries 
if not your thing."

---

## DM Template: Pain Point — "Spending hours browsing Reddit" (Slack)

"Hi [name] — saw your message in #growth about spending 3+ hours a 
day browsing Reddit for relevant threads. I felt that pain too.

Built an open-source AI skill that does the research part for you — 
maps communities, identifies buying signals, and drafts reply 
templates. Cuts the research from hours to minutes.

Here's the link if you want to take a look: [link]. Let me know if 
you have any questions!"
```

---

## 8. Ethical Guidelines

### 8.1 Non-Negotiable Rules

- **Value first** — Every reply and DM must help the person even if they never use the product
- **Authenticity** — Templates are starting points; users must personalize before sending
- **Transparency** — Never pretend to be someone you're not
- **Respect community rules** — Follow self-promotion and DM policies from the community map
- **No spam** — Never send identical content to multiple people
- **One DM per person** — If they don't respond, move on. Never follow up.

### 8.2 Quality Checklist — Public Replies

- [ ] Does this reply help the person even if they ignore the product mention?
- [ ] Is the product mention natural and contextual?
- [ ] Have I personalized the template with my own words?
- [ ] Am I following this community's self-promotion rules?
- [ ] Would I be comfortable if someone posted this reply to me?

### 8.3 Quality Checklist — DMs

- [ ] Did I reference their specific post/message? (They must know why I'm reaching out)
- [ ] Does this DM provide value before mentioning the product?
- [ ] Is it under 4 sentences? (Short = respectful of their time)
- [ ] Would I appreciate receiving this DM if I were them?
- [ ] Have I checked if this community allows unsolicited DMs?
- [ ] Am I prepared to accept "no" or silence gracefully?

---

## 9. Build Plan — 2-Day Sprint

**Timeline:** 2 working days
**Platform:** Claude Project or Custom GPT
**Deliverable:** A working Claude Project (or Custom GPT) with system prompt + example product spec as project knowledge

### Day 1 — Core Skill & All 4 Outputs

**Morning:**
- Create Claude Project (or Custom GPT)
- Write system prompt covering all 4 outputs: community map, signals, reply templates, DM templates
- Define input spec format and output structure
- Include DM culture assessment in community mapping logic

**Afternoon:**
- Feed the first-1000-users example spec (Section 7.1) and validate output quality
- Iterate on community mapping — ensure DM norms are included per community
- Iterate on signal detection — ensure each signal specifies Reply vs DM vs Both
- Validate DM templates follow the Reference → Empathize → Value → Introduce → Low-pressure structure
- Test with 1–2 additional product specs (different industries) to confirm adaptability

**Day 1 Deliverable:** Working skill that accepts a product spec and returns all 4 outputs with DM/Reply channel guidance.

### Day 2 — Quality, Testing & Polish

**Morning:**
- Refine reply templates — ensure value-first structure, platform-appropriate tone
- Refine DM templates — ensure they feel personal, not automated
- Test DM templates: would you actually send this to a stranger? If not, rewrite.
- Verify DM vs Reply guidance makes sense for each signal type

**Afternoon:**
- Write SKILL.md with complete instructions
- Create ai-showcase examples (screenshots of all 4 outputs)
- Final test: full workflow — feed spec → review community map → check signals → read replies → read DMs
- Package all files and submit

**Day 2 Deliverable:** Polished, tested skill ready for submission.

---

## 10. Success Criteria

| Criteria | How to Measure | Target |
|----------|---------------|--------|
| **Community relevance** | Check top 5 Reddit suggestions — are they active and on-topic? | 4 out of 5 are relevant |
| **DM culture accuracy** | Verify DM norms for top 3 communities — does the assessment match reality? | 3 out of 3 are accurate |
| **Signal accuracy** | Search top 3 signals on Reddit — do matching posts exist? | At least 5 real posts found per signal |
| **Signal → channel mapping** | Review DM vs Reply recommendations — do they make sense? | Logical for all signal types |
| **Reply template quality** | Read 3 reply drafts — would you post it as-is? | 2 out of 3 pass |
| **DM template quality** | Read 3 DM drafts — would you send this to a stranger? | 2 out of 3 pass the "would I send this?" test |
| **Customization** | Compare outputs for 2 different products — are they meaningfully different? | No overlap between outputs |

---

## 11. File Structure

```
first-1000-users/
├── README.md              # Skill introduction & how to use
├── SKILL.md               # System prompt & instructions for Claude Project / Custom GPT
├── spec.md                # This file — technical specification (v2.3)
├── skill-card.md          # Quick-reference card
└── ai-showcase/           # Example inputs, outputs, and screenshots
    └── README.md          # Guide for adding examples
```

---

*End of Specification — first-1000-users v2.3*

### first-1000-users-spec_v3.1.md

# SPEC DOCUMENT — `first-1000-users`

**An OpenClaw Skill for AI-Powered Reddit Seeding**

Platform: OpenClaw (ClawBot)
Version 3.1 | February 2026
Status: Draft — Pending Supervisor Approval

---

## 1. Overview

`first-1000-users` is an OpenClaw skill that helps founders seed their product into real Reddit conversations. The AI agent analyzes a product spec, maps relevant subreddits, finds real threads, drafts personalized replies and DMs, and executes approved outreach via Reddit API.

### 1.1 Core Idea

Find people who are **already looking** for what you built on Reddit. Show up with a helpful reply in the thread and a thoughtful DM to the person who raised the problem. AI handles research, discovery, and drafting. Human approves every message before it goes out.

### 1.2 Two Engagement Channels

| Channel | When to Use | Conversion |
|---------|------------|------------|
| **Public Reply** | Thread is active, multiple people have the problem | Lower per-reply, visible to many |
| **Direct Message** | One person clearly has the pain point | Higher per-message, 1-on-1 |

### 1.3 What This Skill Is

- ✅ AI agent: researches subreddits, finds real threads, drafts personalized outreach
- ✅ Executes approved outreach on Reddit via API / browser automation
- ✅ Human-in-the-loop: every message requires explicit approval

### 1.4 What This Skill Is NOT

- ❌ Not fully autonomous — every action requires human approval
- ❌ Not a spam tool — hard-coded rate limits and anti-abuse protections
- ❌ Not a fake-account system — user's real Reddit account only

### 1.5 Execution Model

```
AI does:    Research, Search, Draft, Post (after approval), Monitor
Human does: Approve, Edit, Reject, Handle follow-up conversations

Rule: AI NEVER sends anything without explicit approval
```

---

## 2. How It Works — 6-Phase Pipeline

```
Phase 1: RESEARCH   → Analyze spec, map subreddits, generate signals
Phase 2: DISCOVERY  → Search Reddit for real matching threads
Phase 3: DRAFT      → Personalized reply/DM per thread
Phase 4: APPROVE    → Human reviews each draft [GATE]
Phase 5: EXECUTE    → Post approved messages
Phase 6: MONITOR    → Track engagement, alert on responses
```

### 2.1 Input

A `.md` file describing the product:

| Section | What to Include |
|---------|----------------|
| Product name & one-liner | What it is in one sentence |
| Problem it solves | Pain point in user's language |
| Who it's for | Target audience (specific) |
| Key features | Top 3–5 differentiators |
| Pricing | Free / freemium / paid |
| Current stage | Pre-launch / beta / live |
| Product URL | Link or "not yet" |
| Competitors | What people use today instead |

### 2.2 Outputs per Phase

| Phase | Output |
|-------|--------|
| 1. Research | Subreddit Map, Buying Signals, Style Guide |
| 2. Discovery | Ranked Thread Queue (real threads) |
| 3. Draft | Personalized messages per thread |
| 4. Approve | Human-vetted message queue |
| 5. Execute | Action log with statuses |
| 6. Monitor | Engagement report |

---

## 3. Phase 1: Research

### 3.1 Subreddit Map

Ranked list of subreddits, verified via browser/API:
- Verified size, relevance score, self-promo rules, DM culture, entry strategy
- Scored on 5 axes: problem discussed, audience present, activity, tool-friendly, DM-receptive
- Only include 3+/5 scores
- Target: **5–8 subreddits**

### 3.2 Buying Signal Library

Categorized search phrases, specific to the product:
- 5 categories: Direct Request → Comparison → Pain Point → Workflow Question → Discussion
- Each signal includes: pattern, Reddit search query, real example, engagement channel, recency filter
- At least 4 signals per category

### 3.3 Style Guide

Derived variables: OFFER_TYPE, MAKER_FRAMING, SWITCHING_COST, tone notes.

---

## 4. Phase 2: Discovery

Search Reddit for real threads matching signals. Filter by recency, engagement, competition. Score 0-10. Present ranked Thread Queue to user.

Max 50 threads per session. Refresh daily.

---

## 5. Phase 3: Draft

Read full thread → draft personalized message (not template fill-in).

**Reply structure:** Acknowledge → Help → Bridge → Soft close
**DM structure:** Reference → Empathize → Value → Introduce → Low-pressure close

Automated quality gates run before presenting to user.

**Tone:** Lowercase "i", no em dashes, human filler, messy numbers, product mention at end. 3-6 sentences for replies, 3-4 max for DMs.

---

## 6. Phase 4: Approve

Human reviews each draft: Approve / Edit / Reject / Skip. Final confirmation before execution.

---

## 7. Phase 5: Execute

Post via Reddit API or browser. Rate limits enforced:

| Action | Limit |
|--------|-------|
| Replies | 5/hour |
| Same subreddit | 2/day, 2 min cooldown |
| DMs | 10/day, 5 min between |
| Per session | 20 max |
| Per day | 30 max |

**Safety triggers:** removal → pause 48h, warning → pause all 24h, ban → full stop, removal rate > 10% → full stop.

---

## 8. Phase 6: Monitor

Track responses every 30 min (first 24h), then daily. Alert on replies. Draft follow-ups (still require approval). Never auto-reply. Never follow up on unanswered DMs.

---

## 9. Ethical Guidelines

### 9.1 Hard-Coded Rules

- Human approval required for every message
- One DM per person (contacted_users database)
- Rate limits cannot be overridden
- No fake accounts
- Every message personalized per thread
- Bans permanently block community
- No follow-up DMs on no-reply
- Auto-pause on removals/warnings

### 9.2 Disclosure

User is the sender. AI is a drafting tool. User approves every message. Analogous to having an assistant draft messages. If Reddit rules change to require AI disclosure, skill should be updated.

---

## 10. Technical Requirements

### 10.1 Skill Structure

```
~/.openclaw/skills/first-1000-users/
├── SKILL.md                    # Main instructions (OpenClaw format)
├── scripts/
│   ├── reddit_search.py        # Search for matching threads
│   ├── reddit_post.py          # Post replies, send DMs
│   ├── reddit_verify.py        # Verify subreddit status/rules
│   ├── engagement_tracker.py   # Track responses
│   └── rate_limiter.py         # Enforce rate limits
├── config/
│   ├── rate_limits.json
│   ├── approval_level.json
│   └── banned_list.json
├── data/
│   ├── product_spec.md
│   ├── subreddit_map.json
│   ├── signals.json
│   ├── style_guide.json
│   ├── thread_queue.json
│   ├── drafts/
│   ├── approved/
│   ├── sent/
│   └── contacted_users.json
└── logs/
    ├── actions.log
    ├── errors.log
    └── metrics.log
```

### 10.2 Dependencies

```yaml
requires:
  env: [REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USERNAME, REDDIT_PASSWORD]
  bins: [python3, playwright-cli]
  python: [praw, playwright]
```

---

## 11. Build Plan — 2-Day Sprint

### Day 1: Research + Discovery + Draft (Phase 1-3)

**Morning:**
- Set up OpenClaw skill directory and SKILL.md with YAML frontmatter
- Implement Step 0: spec parsing, variable extraction, validation
- Implement Phase 1: subreddit mapping with live verification, signal generation, style guide
- Write `reddit_verify.py` for subreddit rule/status checking
- Test: feed product spec → verify research output quality

**Afternoon:**
- Write `reddit_search.py` for thread discovery using signal phrases
- Implement thread scoring (signal_match + freshness + engagement + competition)
- Implement Phase 3: per-thread drafting with quality gates
- Implement approval presentation format
- Test: signal → real threads → personalized drafts → approval flow

**Day 1 Deliverable:** Working pipeline from spec input through draft approval.

### Day 2: Execute + Monitor + Safety (Phase 4-6)

**Morning:**
- Write `reddit_post.py` for posting replies and sending DMs
- Implement `rate_limiter.py` with hard limits
- Build contacted_users database for duplicate prevention
- Implement safety triggers (removal/ban detection, auto-pause)
- Implement error handling (429, 403, 404, network failures)
- Test: approved draft → execute → verify posted → log

**Afternoon:**
- Write `engagement_tracker.py` for response monitoring
- Implement follow-up draft suggestions (with approval gate)
- Full pipeline test: spec → research → discover → draft → approve → execute → monitor
- Test edge cases: thread locked, user deleted, rate limit hit, post removed
- Write documentation and example output
- Package and submit

**Day 2 Deliverable:** Complete skill with execution, monitoring, and safety.

---

## 12. Success Criteria

| Criteria | Target |
|----------|--------|
| Subreddit relevance | 4/5 top suggestions are active + on-topic |
| Signal accuracy | 5+ real threads per top 3 signals |
| Thread discovery | 10+ threads per session |
| Draft quality | 90%+ pass automated gates |
| Human approval rate | 70%+ approved without major edits |
| Execution success | 95%+ messages post successfully |
| Engagement | 30%+ reply response rate |
| Safety | 0 bans, < 5% removal rate in first 50 actions |

---

*End of Specification — first-1000-users v3.1 (Reddit-only)*

### processing-logic-v3.1.md

# PROCESSING LOGIC — v3.1 (Reddit-Only)
## Integrated into SKILL.md logic layer

---

## Step 0: Input Validation & Extraction

### 0.1 — Parse Spec

```
PRODUCT_NAME     = [exact name]
ONE_LINER        = [one sentence]
CORE_PROBLEM     = [pain point in user language]
TARGET_AUDIENCE  = [role + stage + context]
KEY_FEATURES     = [3-5, ranked]
PRICING_MODEL    = [free | freemium | paid | open-source]
PRODUCT_STAGE    = [pre-launch | beta | live]
PRODUCT_URL      = [link or "not yet"]
COMPETITORS      = [list with notes]
```

### 0.2 — Derive Variables

```
PAIN_PHRASES     = 3-5 phrases someone would type on Reddit when frustrated
AUDIENCE_SIGNALS = Subreddit flairs, post patterns, bio keywords
SWITCHING_COST   = low | medium | high
OFFER_TYPE       = Derived from PRICING + STAGE (see SKILL.md mapping)
MAKER_FRAMING    = "i built" (maker) or "i've been using" (user)
```

### 0.3 — Session State

```
SESSION_STATE = {
  session_id:        [unique per run]
  product:           [PRODUCT_NAME]
  phase:             [research | discovery | draft | approve | execute | monitor]
  approval_level:    [1: batch | 2: individual | 3: strict]
  thread_queue:      []
  drafts:            []
  approved:          []
  sent:              []
  contacted_users:   []    # from data/contacted_users.json
  banned_subs:       []    # from config/banned_list.json
  rate_limits: {
    replies_this_hour: 0,
    dms_today: 0,
    per_sub_today: {},     # {subreddit: count}
    session_total: 0,
    day_total: 0,
    last_action_time: null
  }
}
```

### 0.4 — Validate

```
- [ ] PAIN_PHRASES sound like real frustration
- [ ] AUDIENCE_SIGNALS map to specific subreddits
- [ ] OFFER_TYPE matches product stage/pricing
- [ ] At least 2 competitors identified
- [ ] PRODUCT_URL present or explicitly "not yet"
- [ ] contacted_users loaded
- [ ] banned_subs loaded
```

---

## Phase 1: Research

### Subreddit Map Logic

```
Step 1: Start from AUDIENCE_SIGNALS → candidate list
Step 2: Score (5 axes, 0-1): problem_discussed, audience_present, 
        activity_level, tool_friendly, dm_receptive
Step 3: VERIFY via browser/API:
        Visit subreddit, check last post, read sidebar, check DM policy
        Mark: ✅ verified | ⚠️ unverified | ❌ inaccessible
Step 4: Rank. Include only 3+/5.
Step 5: Entry strategy per sub:
        HIGH + strict → contribute 1-2 weeks first
        HIGH + open → jump in with value-first replies
        MEDIUM → lurk, learn tone, then contribute
Step 6: DM culture:
        Professional/networking → DMs likely OK
        Help/support → DMs OK if referencing a post
        Discussion/memes → DMs unwelcome
        Sidebar policy → follow explicitly
```

### Signal Logic

```
Step 1: PAIN_PHRASES → 4+ search variations each
Step 2: Assign channel via decision tree
Step 3: Generate Reddit search queries (must return real results)
Step 4: Recency: replies 7d, DMs 3d, urgent 24h
Step 5: Prioritize: conversion × volume × competition
```

---

## Phase 2: Discovery

```
For each signal:
  1. SEARCH Reddit (praw or browser)
  2. FILTER: age, status, engagement ≥ 1, not duplicate, not contacted, not banned
  3. SCORE (0-10):
     signal_match (0-3):
       3.0 = exact phrase match
       2.0 = clearly same problem
       1.0 = tangential
     freshness (0-2):
       2.0 = <6h, 1.5 = 6-24h, 1.0 = 1-3d, 0.5 = 3-7d
     engagement (0-1.5):
       1.5 = 3-15 replies, 1.0 = 1-3, 0.5 = 15-30, 0 = 30+ or 0
     community_rank (0-2): from map score
     low_competition (0-1.5):
       1.5 = no product recs, 1.0 = 1-2, 0.5 = 3-5, 0 = 5+
  4. DETERMINE action (Reply / DM / Both)
  5. ADD to thread_queue
  6. STOP at 50 items or all signals searched
```

---

## Phase 3: Drafting

```
For each selected thread:
  1. READ full thread: OP post + all replies + OP's follow-ups
  2. EXTRACT: specific situation, what tried, tone, values
  3. PICK variant: experience / comparison / problem-solving
  4. DRAFT: structure-first, thread details, product at end
  5. For DMs: reference SPECIFIC detail, calibrate by SWITCHING_COST + STAGE
  6. RUN quality gates → FAIL = rewrite (not just flag)
  7. CROSS-CHECK: different from other drafts? respects sub rules?
```

### Personalization Depth

```
Level 1 (minimum): Thread topic + OP handle
Level 2 (target): Specific details, what they tried, their constraints
Level 3 (when possible): Public post history context. NEVER stalk
```

---

## Phase 4: Approval

```
For each draft:
  1. Show: thread context, signal, score, recommended action
  2. Show: full draft text + quality check results
  3. Actions: [Approve] [Edit] [Reject] [Skip]
  4. Edit → re-run quality gates
  5. Reject + feedback → log for future calibration

After all reviewed:
  Summarize → estimate time (rate limits) → final YES required
```

---

## Phase 5: Execution

### Pre-Send (every message)

```
1. RATE LIMIT: replies_this_hour < 5? last_same_sub > 2min? dms_today < 10?
   session_total < 20? day_total < 30? → ANY fail = queue for later
2. THREAD STATUS: unlocked? accepting replies? → STALE = skip
3. DUPLICATE: user in contacted_users? already replied? → YES = hard block
4. COMMUNITY: in banned_subs? flagged recently? → YES = skip
```

### Send

```
1. EXECUTE: reddit_post.py --action [reply|dm] --thread [id] --text [text]
2. VERIFY: check response (200 = success), confirm visible
3. UPDATE: sent list, rate counters, contacted_users
4. WAIT: cooldown + random jitter (±30s)
```

### Error Handling

```
429 → Stop, parse retry-after, queue remaining
403 → Stop, check ban, inform user, watch list
404 → Skip (deleted), continue
Network → Retry once (30s), then skip
Other → Log, skip, continue
```

### Safety Triggers (after EVERY action)

```
Removal detected:
  → +1 removal count for sub, pause sub 48h
  → 2+ removals same sub → permanent ban list

Warning detected:
  → Pause ALL 24h, inform user, require explicit resume

Ban detected:
  → FULL STOP, inform user, add to banned_subs

Global removal rate > 10%:
  → FULL STOP, force review
```

---

## Phase 6: Monitor

```
Schedule: 30min (first 24h), 2h (24-72h), daily (72h+), stop at 7d

For each sent message:
  Check: new replies, DM responses, vote count, removal status

Response → alert user, draft follow-up (require approval)
Negative → priority flag, suggest response strategy
"Not interested" → add to do-not-contact

Metrics (with trend arrows ↑→↓):
  reply_response_rate, dm_response_rate, upvote_ratio, removal_rate

Thresholds:
  response < 10% after 20 actions → suggest adjusting approach
  removal > 5% → suggest reviewing strategy
  DM response > 50% → suggest increasing DM focus
```

---

## Persistence

```
Save after every phase change:
  data/subreddit_map.json     data/signals.json
  data/style_guide.json       data/thread_queue.json
  data/drafts/*.json          data/approved/*.json
  data/sent/*.json            data/contacted_users.json
  config/banned_list.json     logs/actions.log
  logs/errors.log             logs/metrics.log

On resume: load state, check queued-but-unsent, run missed monitors
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xconal",
  "slug": "acquire-first-1000-users-on-reddit",
  "displayName": "Reddit User Acquisition",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771839369282,
    "commit": "https://github.com/openclaw/skills/commit/a899dfce4c42c62d9a25d71bdebca0a8347f899c"
  },
  "history": []
}
```

