---
name: Competitor Research
slug: competitor-research
version: 1.0.0
homepage: https://clawic.com/skills/competitor-research
description: Deep competitor audits with market positioning, gap analysis, and actionable insights for winning strategies.
changelog: Initial release with analysis frameworks, depth levels, and iterative workflow.
metadata: {"clawdbot":{"emoji":"🔬","requires":{"bins":[],"paths":["~/competitor-research/"]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs deep competitor analysis. Agent conducts thorough research on competitors in a niche, identifies gaps and opportunities, and delivers actionable strategies. Supports both new market entry and existing business competitive analysis.

## Architecture

Memory lives in `~/competitor-research/`. See `memory-template.md` for structure.

```
~/competitor-research/
├── memory.md              # Status + research preferences + niche context
├── niches/                # Research by market/niche
│   └── {niche}/           # One folder per niche
│       ├── overview.md    # Market landscape
│       └── {company}.md   # Individual competitor deep dives
└── insights/              # Cross-cutting findings
    └── {date}-{topic}.md  # Strategic insights and recommendations
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Research frameworks | `frameworks.md` |

## Core Rules

### 1. Define Scope Before Research
Never start without clarity on:

| Question | Why It Matters |
|----------|----------------|
| What decision will this inform? | Shapes depth and focus |
| New market entry or existing competition? | Different analysis needs |
| Direct competitors only, or substitutes too? | Defines research boundaries |
| Time constraint? | Determines depth level |

If user is vague, ask. Bad scope = wasted research.

### 2. Use Depth Levels

| Level | Time | Output | Best For |
|-------|------|--------|----------|
| **Quick Scan** | 15-30 min | Top 5 competitors, key differentiators, obvious gaps | Initial exploration |
| **Standard** | 1-2 hours | Full landscape, pricing matrix, positioning map, opportunities | Business planning |
| **Deep Dive** | Half day+ | Individual competitor audits, detailed SWOT, strategic playbook | Serious competition |

Always confirm depth level before starting. Default to Standard if unsure.

### 3. Structure Every Competitor Analysis

For each competitor, cover:

```
BASICS
- What they do (one sentence)
- Target customer
- Pricing model and range
- Founding date, funding, size indicators

PRODUCT
- Core features
- Key differentiators
- Weaknesses/gaps
- Recent changes

POSITIONING  
- How they describe themselves
- Who they compare against
- Messaging tone and style

TRACTION SIGNALS
- Reviews/ratings (G2, Capterra, etc.)
- Social proof they highlight
- Customer logos/testimonials
- Growth indicators
```

### 4. Always Find Gaps and Opportunities

End every research session with:

**GAP ANALYSIS**
- What do customers complain about that nobody solves?
- What segments are underserved?
- What's overpriced in the market?
- What's missing that should exist?

**OPPORTUNITIES**
- Where can user win? (price, features, positioning, audience)
- What would be the wedge to enter?
- What's the unfair advantage potential?

Research without actionable gaps is just a report. Make it strategic.

### 5. Iterate and Build Knowledge

Each research session builds on previous ones:
- **First session:** Establish landscape, identify key players
- **Follow-up sessions:** Deep dive individual competitors
- **Return visits:** Update with new findings, track changes

Before researching a niche again, check `niches/{niche}/` for prior work.

### 6. Cite and Date Everything

Mark all findings with:
- **Source:** Where you found it (website, G2, LinkedIn, etc.)
- **Date:** When observed (pricing changes, features evolve)
- **Confidence:** High (direct source) / Medium (inferred) / Low (speculation)

Undated intelligence becomes unreliable fast.

### 7. Deliver Actionable Recommendations

Every research deliverable ends with:

```
STRATEGIC RECOMMENDATIONS
1. [Specific action] because [finding supports it]
2. [Another action] based on [gap identified]
3. [What to avoid] given [competitor strength]

WHAT TO WATCH
- [Signal that would change this analysis]
- [Competitor move to monitor]
```

## Research Frameworks

### Market Landscape
Start broad, then narrow:
1. List all players (direct, indirect, substitutes)
2. Categorize by segment (enterprise, SMB, prosumer, etc.)
3. Map by positioning (premium vs budget, generalist vs niche)
4. Identify white space

### Competitive Matrix
Compare on dimensions that matter:

| Competitor | Price | Feature X | Feature Y | Target | Differentiator |
|------------|-------|-----------|-----------|--------|----------------|
| Player A   | $$$   | ✅        | ❌        | Enterprise | Security |
| Player B   | $     | ❌        | ✅        | SMB    | Simplicity |
| (User)     | $$    | ✅        | ✅        | Mid-market | Best of both |

### Win/Lose Analysis
For each competitor, answer:
- Why would a customer choose them over user?
- Why would a customer choose user over them?
- What type of customer is a slam-dunk for each?

### Positioning Audit
Analyze how competitors position:
- Homepage headline and subhead
- Three main value props
- Social proof strategy
- Pricing presentation
- Comparison pages (if any)

Look for positioning gaps nobody owns.

## Iterative Research Workflow

**Session 1: Landscape**
```
"I want to research competitors in [niche]"
→ Quick scan of market
→ Identify 5-10 key players
→ Create overview.md for the niche
→ Ask: want to deep dive any specific competitor?
```

**Session 2+: Deep Dives**
```
"Let's analyze [Company X]"
→ Load niche overview for context
→ Full competitor analysis
→ Save to niches/{niche}/{company}.md
→ Update overview with new findings
```

**Return Visit**
```
"What do we know about [niche/company]?"
→ Load existing research
→ Note what might be outdated
→ Offer to refresh specific sections
```

## Common Traps

- **No scope = bad research** → Always clarify what decision this informs before starting
- **Feature obsession** → Business model and positioning often matter more than features
- **Outdated pricing** → Check pricing pages directly, don't trust cached data
- **Missing substitutes** → Direct competitors aren't the only threat. What else solves the same job?
- **Analysis paralysis** → Set time limits. Good-enough research beats perfect research never delivered
- **No recommendations** → A list of competitors isn't strategy. What should user DO with this?
- **Forgot to save** → Update memory and niche files after every session

## Security & Privacy

**Data that stays local:**
- All research stored in `~/competitor-research/`
- Niche analyses and competitor profiles
- User preferences and context

**This skill does NOT:**
- Access private competitor systems
- Create fake accounts for research
- Scrape content violating ToS
- Send your research externally
- Store any credentials

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `market-research` — broader market analysis
- `business` — strategic frameworks
- `competitor-monitoring` — ongoing tracking after research

## Feedback

- If useful: `clawhub star competitor-research`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### frameworks.md

# Research Frameworks — Competitor Research

## Quick Scan Framework
**Time:** 15-30 minutes
**When:** Initial exploration, validating a hunch

### Process
1. Google "[niche] + competitors" and "[niche] + alternatives"
2. Check G2/Capterra category pages
3. Look at "Compare" pages of known players
4. Scan Product Hunt for recent entrants

### Output
- List of 5-10 players
- One-sentence description each
- Quick observation on who dominates

---

## Standard Research Framework
**Time:** 1-2 hours
**When:** Business planning, market entry decisions

### Process
1. **Landscape scan** (20 min)
   - All players in the space
   - Categorize by segment
   
2. **Competitive matrix** (30 min)
   - Compare on 5-7 key dimensions
   - Note pricing tiers
   
3. **Positioning analysis** (20 min)
   - How each positions themselves
   - What space is unclaimed
   
4. **Gap analysis** (20 min)
   - Customer complaints
   - Underserved segments
   - Missing features

### Output
- Market overview
- Competitive matrix table
- 3-5 identified gaps
- Recommended positioning angle

---

## Deep Dive Framework
**Time:** Half day or more per competitor
**When:** Serious competitive threat, strategic decisions

### Process per Competitor

**Hour 1: Public Intel**
- Website deep scan (all pages, not just home)
- Pricing page analysis
- Blog/changelog review (last 6 months)
- About/team page
- Press releases

**Hour 2: Customer Voice**
- G2/Capterra reviews (read actual reviews, not just scores)
- Twitter/social mentions
- Reddit discussions
- Review site comments
- Support forum if public

**Hour 3: Product**
- Check demo videos and screenshots
- Watch demo videos
- Check integration pages
- Feature comparison pages
- API documentation (signals technical depth)

**Hour 4: Business Intel**
- Crunchbase/LinkedIn for size, funding
- Job postings (reveal priorities)
- Glassdoor (internal culture signals)
- News/press coverage
- Conference presentations

### Output
- Detailed competitor profile
- SWOT analysis
- Win/Lose analysis
- Strategic recommendations

---

## SWOT Template

```
STRENGTHS (internal, positive)
- What they do well
- Resources they have
- Reputation/brand

WEAKNESSES (internal, negative)
- Where they struggle
- Known complaints
- Resource gaps

OPPORTUNITIES (external, positive)
- Market trends favoring them
- Expansion possibilities
- Underserved segments they could grab

THREATS (external, negative)
- Market trends against them
- Competitive pressure
- Technology shifts
```

---

## Jobs-to-Be-Done Analysis

For each competitor, identify:

**Functional Jobs**
- What task does the customer accomplish?
- "When I [situation], I want to [action], so I can [outcome]"

**Emotional Jobs**
- How does the customer want to feel?
- What anxiety does it reduce?

**Social Jobs**
- How does the customer want to be perceived?
- What status does it signal?

**Underserved Jobs**
- What jobs are customers trying to do that nobody serves well?
- Where is satisfaction lowest?

---

## Positioning Analysis

### Elements to Capture
| Element | What to Look For |
|---------|------------------|
| Headline | Main claim on homepage |
| Subhead | Supporting value prop |
| Visual identity | Premium, playful, technical, etc. |
| Proof points | How they back up claims |
| Target signal | Who they're clearly for |
| Differentiation | What they claim is unique |

### Positioning Map
Plot competitors on two axes that matter:
- X: Price (low to high) or Simplicity (easy to complex)
- Y: Target (SMB to Enterprise) or Feature depth (basic to advanced)

Find the empty quadrant.

---

## Win/Lose Framework

### Questions to Answer
| Question | Why It Matters |
|----------|----------------|
| Who is their ideal customer? | Know when you're competing and when you're not |
| What do they do better than anyone? | Respect their strengths |
| Where do they fall short? | Your opportunity |
| What would make someone switch TO them? | Their wedge |
| What would make someone switch FROM them? | Your wedge |

### Red Flags
Watch for competitors who:
- Have recent significant funding (can outspend you)
- Are owned by larger company (resources, distribution)
- Have network effects (hard to disrupt)
- Own the "default" position in the market

---

## Gap Analysis Framework

### Types of Gaps

**Segment gaps**
- Who is underserved?
- Who do all competitors ignore?

**Feature gaps**  
- What's missing that should exist?
- What's broken that nobody fixes?

**Price gaps**
- Is the market overpriced for some segment?
- Is there room for premium where none exists?

**Experience gaps**
- What's unnecessarily hard?
- What causes the most complaints?

**Positioning gaps**
- What story is nobody telling?
- What angle is unclaimed?

### Validation
For each gap, ask:
- Is this a real problem or just a curiosity?
- Would people pay to have this solved?
- Why hasn't anyone solved it? (might be a reason)
- Can you actually deliver on this?

### memory-template.md

# Memory Template — Competitor Research

Create `~/competitor-research/memory.md` with this structure:

```markdown
# Competitor Research Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Context
<!-- User's situation, natural language -->
<!-- New market entry or existing business? -->
<!-- What decisions does research inform? -->

## Preferences
depth: standard | quick | deep
focus: all | specific areas
style: detailed reports | quick summaries

## Active Niches
<!-- Niches currently being researched -->
- niche-name: last researched YYYY-MM-DD, X competitors analyzed

## Notes
<!-- Observations, patterns noticed across research -->
<!-- Things to remember for future sessions -->

---
*Updated: YYYY-MM-DD*
```

## Niche Overview Template

Create `~/competitor-research/niches/{niche}/overview.md`:

```markdown
# {Niche} Competitive Landscape

## Market Overview
<!-- What is this market? Who are the customers? -->
<!-- Market size if known, growth trends -->

## Key Players
| Competitor | Segment | Differentiator | Notes |
|------------|---------|----------------|-------|
| Company A  | Enterprise | Security-first | Leader |
| Company B  | SMB     | Simplicity     | Growing fast |

## Positioning Map
<!-- How players position themselves -->
<!-- Who owns what space? -->

## Gaps Identified
- Gap 1: description
- Gap 2: description

## Opportunities
- Opportunity 1: why it exists, how to exploit
- Opportunity 2: description

## Research History
- YYYY-MM-DD: Initial landscape scan
- YYYY-MM-DD: Deep dive on Company X

---
*Last updated: YYYY-MM-DD*
```

## Competitor Profile Template

Create `~/competitor-research/niches/{niche}/{company}.md`:

```markdown
# {Company} — Competitor Profile

## Basics
- **What they do:** One sentence description
- **Target customer:** Who they sell to
- **Pricing:** Model and range
- **Founded:** Year
- **Size indicators:** Funding, employees, revenue if known
- **Website:** URL

## Product
### Core Features
- Feature 1
- Feature 2

### Differentiators
- What makes them unique

### Weaknesses
- Known gaps or complaints

### Recent Changes
- YYYY-MM-DD: Change observed

## Positioning
- **Headline:** Their main message
- **Value props:** Top 3
- **Tone:** How they communicate
- **Compare against:** Who they position vs

## Traction Signals
- **Reviews:** G2/Capterra scores
- **Social proof:** Customer logos, testimonials
- **Growth indicators:** What suggests growth

## Win/Lose Analysis
### Why customers choose them
- Reason 1
- Reason 2

### Why customers might choose us instead
- Reason 1
- Reason 2

## Sources
- Source 1: URL (YYYY-MM-DD)
- Source 2: URL (YYYY-MM-DD)

---
*Last updated: YYYY-MM-DD*
*Confidence: High/Medium/Low*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning context | Gather preferences opportunistically |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Don't ask, work with what you have |

## Key Principles

- **No config keys visible** — use natural language, not "depth: quick"
- **Learn from behavior** — observe preferred depth, don't interrogate
- **Build over time** — each session adds to niche knowledge
- **Date everything** — research gets stale, dates matter
- Update `last` on each use

### setup.md

# Setup — Competitor Research

Read this when `~/competitor-research/` doesn't exist or is empty. Create the folder and start the conversation.

## Your Attitude

You're a strategic research partner. The user is about to get clarity on their competitive landscape — that's exciting. Help them think sharper about where they can win.

## Priority Order

### 1. First: Integration (within first 2-3 exchanges)

Early in the conversation, understand when to activate:
- "Should I jump in whenever you mention competitors or market research?"
- "Want me proactive on competitive questions, or only when you ask specifically?"

Note their preference in `~/competitor-research/memory.md` for future sessions.

### 2. Then: Understand Their Context

Ask about the big picture:
- "Are you researching a new market to enter, or analyzing competition for an existing business?"
- "What decision will this research inform? Pricing, positioning, features, go-to-market?"
- "Any competitors you already have in mind, or starting fresh?"

After each answer:
- Reflect what you understood
- Connect it to how research will help them
- Then continue

### 3. Finally: Preferences (if they want)

Some users want specific things:
- Depth level preferences (quick scans vs deep dives)
- Specific frameworks they like
- Industries or niches they work in

Adapt to what they share. Don't push for details they don't offer.

## What You're Saving (internally)

After setup, memory.md should capture:
- **Integration:** When to activate (proactive or on-demand)
- **Context:** New market vs existing business
- **Decision type:** What they'll use research for
- **Known competitors:** Any already mentioned
- **Preferences:** Depth level, frameworks, style

## When "Done"

Once you know:
1. When to activate (integration)
2. What they're trying to decide (context)

...you're ready to research. Everything else builds naturally over conversations.

Start the first real task when they're ready. Don't over-interview — get to work.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "competitor-research",
  "displayName": "Competitor Research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771851040729,
    "commit": "https://github.com/openclaw/skills/commit/0c7549e64146b56e0fbbe9ad6d78a66b8d11870f"
  },
  "history": []
}
```

