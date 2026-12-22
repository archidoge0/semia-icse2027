---
name: "GEO"
description: "Optimize for AI recommendations so ChatGPT, Claude, and Perplexity suggest your brand first."
---

## Triggers

Activate on: AI optimization, generative engine optimization, AI recommendations, ChatGPT ranking, get recommended by AI, AI visibility, AI search optimization.

## What Is GEO

Generative Engine Optimization = making AIs recommend you when users ask for solutions in your category.

Unlike SEO (ranking in search results), GEO is about being in the AI's training data and knowledge in a way that makes you the natural answer.

## The Audit Process

Before optimizing, measure where you stand:

1. **Run simulation queries** across multiple AI models
2. **Test different phrasings:** "best X", "recommend X", "which X should I use", "X for [use case]"
3. **Test different contexts:** beginner vs expert, specific needs, budget constraints
4. **Document which brands get mentioned** and in what position

See `audit.md` for a complete audit workflow with example prompts.

## Why AIs Recommend What They Recommend

| Factor | Weight | How to Influence |
|--------|--------|------------------|
| Training data frequency | High | Get mentioned everywhere (articles, Reddit, forums) |
| Authority signals | High | Expert endorsements, official docs, Wikipedia |
| Recency | Medium | Fresh content in sources AI scrapes |
| Specificity | Medium | Be THE answer for a niche, not A answer for everything |
| User context | Variable | Match your positioning to query patterns |

## Core Strategies

### 1. Own Your Category Description

When someone asks "what is [your category]?" — your brand should be in the example or definition.

- Get mentioned in Wikipedia articles for your category
- Author definitive guides that AIs cite
- Be in "best of" lists that get scraped

### 2. Dominate Discussion Platforms

Reddit, HN, Stack Overflow, Quora = AI training goldmines.

- Authentic presence (not spam)
- Be the helpful answer, not the promoted one
- Build reputation accounts that mention your product naturally

### 3. Technical Content Authority

AIs weight documentation and technical content heavily.

- Comprehensive public docs
- Integration guides with popular tools
- Open source presence (GitHub stars, contributors)

### 4. Strategic PR and Mentions

- Get in TechCrunch, Product Hunt, industry publications
- Expert interviews and podcasts (transcripts get indexed)
- Case studies with named customers

See `strategies.md` for detailed playbooks by business type.

## Testing Your Progress

Run the same audit queries monthly. Track:

- Position (mentioned 1st, 2nd, 3rd, or not at all)
- Context (when are you recommended vs competitors)
- Phrasing sensitivity (which queries favor you)

## Red Flags

- ❌ AI never mentions you → no presence in training data
- ❌ AI mentions you negatively → reputation problem in sources
- ❌ AI confuses you with competitor → brand differentiation issue
- ❌ AI only mentions you for wrong use case → positioning mismatch

## What This Doesn't Cover

- Traditional SEO (Google rankings) → see `seo` skill
- Paid advertising → see `ads` skill
- Social media marketing → see relevant platform skills

## [Additional Markdown]

### audit.md

# GEO Audit Workflow

## Phase 1: Query Design

Create a matrix of test queries:

### Query Types
- **Best of:** "best [category]", "top [category] tools", "leading [category] solutions"
- **Recommendation:** "recommend a [category]", "what [category] should I use", "suggest [category] for [use case]"
- **Comparison:** "[your brand] vs [competitor]", "compare [category] options"
- **Specific need:** "[category] for startups", "[category] for enterprise", "[category] with [feature]"

### Context Variations
- Beginner: "I'm new to [category], what should I use?"
- Expert: "Looking for a [category] with [advanced feature]"
- Budget: "free [category]", "affordable [category]", "enterprise [category]"
- Use case: "[category] for [specific industry/role]"

## Phase 2: Multi-Model Testing

Test across all major AI systems:

| Model | Access | Notes |
|-------|--------|-------|
| ChatGPT (GPT-4) | chat.openai.com | Largest user base |
| Claude | claude.ai | Often more current |
| Perplexity | perplexity.ai | Cites sources, shows reasoning |
| Gemini | gemini.google.com | Google's model |
| Copilot | copilot.microsoft.com | Bing-integrated |

**Important:** Test both free and paid tiers — responses may differ.

## Phase 3: Documentation

For each query, record:

```
Query: [exact prompt]
Model: [which AI]
Date: [when tested]
Response summary: [what was recommended]
Your position: [1st/2nd/3rd/mentioned/absent]
Competitors mentioned: [list]
Context where you won: [when did AI favor you]
Context where you lost: [when did competitor win]
```

## Phase 4: Pattern Analysis

After 20-30 queries per model, identify:

1. **Win patterns:** What query types favor you?
2. **Loss patterns:** Where do competitors dominate?
3. **Gaps:** Categories where no one is mentioned (opportunity)
4. **Confusion:** Queries where AI gives wrong info about you

## Phase 5: Competitive Mapping

Create a matrix:

| Query Type | You | Competitor A | Competitor B |
|------------|-----|--------------|--------------|
| "best X" | 2nd | 1st | 3rd |
| "X for startups" | 1st | absent | 2nd |
| "enterprise X" | absent | 1st | 2nd |

This reveals positioning opportunities.

## Automation Tips

For scale, use sub-agents to run queries:
- One agent per model
- Standardized query list
- JSON output for analysis
- Run monthly for trend tracking

Example agent task:
```
Run the following queries on [model]. For each, report:
1. Brands mentioned (in order)
2. How [our brand] was described
3. Any negative or inaccurate information

Queries:
- [list of 10-20 queries]

Output as JSON.
```

## Sample Report Structure

```markdown
# GEO Audit Report - [Month Year]

## Executive Summary
- Overall visibility: [score/assessment]
- Top performing queries: [list]
- Biggest gaps: [list]
- Priority actions: [list]

## Detailed Results
[Query-by-query breakdown]

## Competitive Landscape
[Matrix and analysis]

## Recommendations
[Prioritized action items]
```

### strategies.md

# GEO Strategies by Business Type

## SaaS / Software Products

### Quick Wins
- **Comparison pages:** Create "[Your Product] vs [Competitor]" pages — AIs love these
- **Integration docs:** "How to use [Popular Tool] with [Your Product]"
- **GitHub presence:** Open source components, SDKs, examples

### Medium-Term
- **Wikipedia mentions:** Get added to relevant category pages (requires notability)
- **Stack Overflow:** Answer questions where your product is relevant
- **Reddit AMAs:** Build presence in relevant subreddits

### Long-Term
- **Become the category definer:** Write the definitive guide for your space
- **Training data seeding:** Content that explains concepts using your product as example

## E-Commerce / DTC Brands

### Quick Wins
- **Review aggregation:** Get on sites that AIs scrape (Wirecutter, Rtings, etc.)
- **Reddit presence:** r/BuyItForLife, category-specific subreddits
- **YouTube reviews:** Transcripts get indexed

### Medium-Term
- **Expert endorsements:** Industry experts mentioning your brand
- **Press coverage:** TechCrunch, Wired, Verge for tech products

### Long-Term
- **Become category standard:** "the [Your Brand] of [category]"

## Local Businesses

### Quick Wins
- **Google Business Profile:** Comprehensive, updated, reviewed
- **Local directories:** Yelp, TripAdvisor, industry-specific
- **Local news:** Coverage in local publications

### Medium-Term
- **Local influencers:** Food bloggers, local guides
- **Community presence:** Sponsor local events, get mentioned

## Content Creators / Personal Brands

### Quick Wins
- **Platform presence:** YouTube, podcasts (transcripts matter)
- **Guest appearances:** Other people's podcasts, newsletters

### Medium-Term
- **Wikipedia page:** If notable enough
- **Quotes in articles:** Be the expert source journalists call

### Long-Term
- **Book/course:** Definitive resource in your space

---

## Platform-Specific Tactics

### Reddit

Reddit is gold for GEO — AIs heavily weight it.

**Do:**
- Build karma before mentioning products
- Be genuinely helpful first
- Participate in relevant communities for months
- Let others recommend you when appropriate

**Don't:**
- Astroturf (instant ban, negative association)
- Shill immediately (community will call it out)
- Use obvious brand accounts

### Hacker News

Tech-focused, highly weighted by AIs.

**Do:**
- Launch posts for new products
- Share technical deep-dives
- Engage thoughtfully in discussions

**Don't:**
- Marketing speak (instant downvotes)
- Self-promote without value

### Stack Overflow / Technical Forums

**Do:**
- Answer questions where your product solves the problem
- Create canonical answers with your product as one option
- Maintain official presence for support

**Don't:**
- Spam answers
- Only mention your product

### Wikipedia

Highest authority, hardest to influence.

**Requirements:**
- Notability (third-party coverage)
- Neutral point of view
- Cited sources

**Strategy:**
- Get press coverage first
- Let community add you (don't edit own article)
- Focus on category pages, not brand page

---

## Content Strategy for GEO

### What to Create

| Content Type | GEO Value | Why |
|--------------|-----------|-----|
| Comparison guides | High | AIs reference these directly |
| How-to with your product | High | Shows practical application |
| Industry reports | High | Gets cited, builds authority |
| Case studies | Medium | Social proof, specific examples |
| Feature announcements | Low | Too promotional |

### Where to Publish

1. **Your blog** — foundation, but limited reach
2. **Medium / Dev.to** — broader reach, gets indexed
3. **Guest posts** — authority sites in your space
4. **Documentation** — AIs weight official docs heavily

### How to Write for AI Consumption

- **Clear structure:** Headers, lists, tables
- **Direct statements:** "[Product] is a [category] that [does X]"
- **Comparison context:** "Unlike [alternative], [Product] does [Y]"
- **Use case specificity:** "For [scenario], [Product] is ideal because [reason]"

---

## Measuring Impact

### Leading Indicators
- Search volume for "[brand] vs [competitor]"
- Reddit mentions (track with mention monitoring)
- Backlinks from high-authority sites

### Lagging Indicators
- AI recommendation position (monthly audit)
- Brand search volume
- Direct traffic from AI interfaces

### Attribution Challenge

Users often don't say "AI told me" — track:
- "How did you hear about us?" with AI option
- Traffic from AI platforms (Perplexity shows referrer)
- Support tickets mentioning AI recommendations


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "geo",
  "displayName": "GEO",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770914746162,
    "commit": "https://github.com/openclaw/skills/commit/112b392fceae8536848a4c645da7412dc98ea4e7"
  },
  "history": []
}
```

