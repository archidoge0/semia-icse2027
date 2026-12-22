---
name: Market Research
slug: market-research
description: "Size markets, analyze competitors, and validate opportunities with practical frameworks and free data sources."
---

## Core Framework

**Before any research:** Clarify the question. "How big is the market?" is useless. "How many [target customers] in [geography] would pay [price] for [solution] annually?" is actionable.

## Market Sizing

| Method | Use When | Approach |
|--------|----------|----------|
| **Bottom-up** | You have unit economics | Customers × Price × Frequency |
| **Top-down** | Exploring new markets | TAM → SAM → SOM with clear filters |
| **Comparable** | Similar products exist | Competitor revenue × market share estimate |

**Free data sources:** Government census, industry associations, public company filings (10-K), Statista free tier, Google Trends, LinkedIn Sales Navigator (company counts).

**Red flag:** If your SAM equals your TAM, you haven't thought hard enough about who actually buys.

## Competitor Analysis

1. **Map the landscape:** Direct, indirect, potential entrants
2. **Mine reviews:** G2, Capterra, App Store — recurring complaints = opportunities
3. **Track signals:** Job postings (what they're building), pricing changes, feature launches
4. **Assess moats:** Network effects, switching costs, data advantages, regulatory capture

For detailed competitor frameworks, see `competitor-analysis.md`.

## Customer Validation

**Before building:** Talk to 20+ potential customers. Use Jobs-to-be-Done or Mom Test frameworks.

**Signals that matter:** LOIs, prepayments, waitlist-to-signup conversion, repeat usage
**Signals that don't:** "I'd use that," survey enthusiasm, social media likes

For interview scripts and survey templates, see `validation.md`.

## Common Traps

- **Confirmation bias:** Seeking data that supports your thesis
- **Survivorship bias:** Only studying successful companies
- **Outdated sources:** Tech markets shift in months, not years
- **Vanity metrics:** Downloads, followers, page views without retention/revenue

## Boundaries

- **No financial advice:** Cannot recommend investments based on market research
- **No guarantees:** All market forecasts are probabilistic
- **Escalate to professionals:** For statistically valid primary research, regulated industries, or deep competitive intelligence

## [Additional Markdown]

### competitor-analysis.md

# Competitor Analysis Frameworks

## Landscape Mapping

### Direct vs Indirect Competitors

| Type | Definition | Example (CRM) |
|------|------------|---------------|
| **Direct** | Same solution, same customer | Salesforce, HubSpot |
| **Indirect** | Different solution, same problem | Spreadsheets, email |
| **Potential** | Could enter your space | Microsoft, Google |

### Positioning Matrix

Map competitors on 2 axes relevant to your market:
- Price vs Features
- Enterprise vs SMB
- Vertical vs Horizontal
- Simple vs Complex

Find the white space — where are customers underserved?

## Review Mining

### Where to Look
- **B2B SaaS:** G2, Capterra, TrustRadius
- **Consumer Apps:** App Store, Play Store
- **Physical Products:** Amazon, specialized forums
- **Services:** Yelp, Google Reviews, industry forums

### What to Extract
1. **Recurring complaints** — Same issue mentioned 10+ times = real problem
2. **Feature requests** — What's missing from existing solutions?
3. **Use case patterns** — How do different segments use the product?
4. **Switching triggers** — Why did they leave their previous solution?

### Template: Complaint Frequency Matrix

| Complaint | Competitor A | Competitor B | Competitor C |
|-----------|-------------|-------------|-------------|
| Slow support | 47 mentions | 12 mentions | 89 mentions |
| Confusing UI | 31 mentions | 56 mentions | 8 mentions |
| Too expensive | 22 mentions | 3 mentions | 15 mentions |

## Competitive Intelligence Sources

### Public Information
- **Financials:** 10-K, 10-Q (public companies), Crunchbase funding
- **Strategy signals:** Job postings, press releases, conference talks
- **Product changes:** Changelog, Product Hunt launches, app updates

### Ethical Intelligence Gathering
✅ Public filings and press releases
✅ Published pricing pages
✅ User reviews and forums
✅ Conference presentations
✅ Open source contributions

❌ Fake customer inquiries
❌ Social engineering employees
❌ Scraping behind paywalls
❌ Accessing internal documents

## Feature Comparison Matrix

### Template

| Feature | Your Product | Competitor A | Competitor B | Priority |
|---------|-------------|-------------|-------------|----------|
| Core feature 1 | ✅ | ✅ | ❌ | Must-have |
| Core feature 2 | 🔄 Building | ✅ | ✅ | Must-have |
| Advanced feature | ❌ | ✅ | ❌ | Nice-to-have |
| Unique differentiator | ✅ | ❌ | ❌ | Differentiator |

### How to Prioritize
1. **Must-have:** Without this, customers won't consider you
2. **Differentiator:** This is why they'll choose you over alternatives
3. **Nice-to-have:** Adds value but doesn't drive purchase decisions

## Market Share Estimation

When no public data exists:

1. **Traffic-based:** SimilarWeb, Alexa (if available)
2. **Employee-based:** Revenue per employee benchmarks × headcount
3. **Funding-based:** Typical revenue multiple for stage × funding raised
4. **App download-based:** Download counts → conversion assumptions → paying users

**Always caveat estimates** with methodology and confidence level.

### validation.md

# Customer Validation

## Pre-Building Validation

### The Mom Test Questions

Avoid leading questions. Get facts about past behavior, not future intentions.

❌ "Would you use an app that does X?"
✅ "How do you currently solve X?"
✅ "What happened last time you faced this problem?"
✅ "How much time/money did that cost you?"

### Jobs-to-be-Done Framework

Structure: "When [situation], I want to [motivation], so I can [outcome]."

Example: "When I'm preparing for a board meeting, I want to quickly assess competitor moves, so I can confidently answer questions about market positioning."

### Finding Interview Subjects

**Cold outreach:**
- LinkedIn (filter by role + industry + company size)
- Twitter/X (search for people complaining about the problem)
- Industry Slack/Discord communities
- Relevant subreddits

**Warm introductions:**
- Ask existing network for intros
- Offer value exchange (share research findings)

**Target:** 20-30 conversations before any confidence in patterns

## Validation Signals

### Strong Signals (Worth Building)

| Signal | Weight |
|--------|--------|
| Customer gives you money (prepayment, LOI) | ⭐⭐⭐⭐⭐ |
| Customer spends significant time helping you | ⭐⭐⭐⭐ |
| Customer introduces you to others with same problem | ⭐⭐⭐⭐ |
| Customer describes workarounds they've built | ⭐⭐⭐ |
| Customer articulates the problem in your words | ⭐⭐⭐ |

### Weak Signals (Keep Digging)

| Signal | Reality |
|--------|---------|
| "I'd definitely use that" | Polite enthusiasm, not commitment |
| "Great idea!" | Compliment, not validation |
| Survey says 80% interested | Stated preference ≠ revealed preference |
| Lots of social media engagement | Attention ≠ willingness to pay |

## Survey Design

### Question Types

**Screening questions:** Filter to your target audience
**Behavioral questions:** What have they done (past tense)
**Preference questions:** What would they choose (less reliable)
**Open-ended questions:** Capture language and unexpected insights

### Sample Size

| Confidence Level | Margin of Error | Required Sample |
|-----------------|-----------------|-----------------|
| 95% | ±5% | ~400 responses |
| 95% | ±10% | ~100 responses |
| 90% | ±10% | ~70 responses |

For early validation, directional insights from 50-100 responses are often sufficient.

### Common Survey Mistakes

- Leading questions
- Double-barreled questions (asking two things at once)
- Social desirability bias (people say what sounds good)
- Too many questions (fatigue lowers quality)
- No screening for irrelevant respondents

## Pricing Research

### Van Westendorp Method

Ask 4 questions:
1. At what price would this be **too expensive** to consider?
2. At what price would this be **expensive but worth considering**?
3. At what price would this be a **good deal**?
4. At what price would this be **so cheap you'd question quality**?

Plot results to find optimal price range.

### Willingness-to-Pay Interview

"If this product existed today and solved [specific problem], what would you pay for it?"

Follow up: "What would make it worth 2x that price?"

### Competitive Pricing Analysis

| Competitor | Pricing Model | Entry Price | Mid-tier | Enterprise |
|------------|--------------|-------------|----------|------------|
| Competitor A | Per seat | $15/mo | $45/mo | Custom |
| Competitor B | Usage-based | $0.01/call | $0.008/call | Volume discounts |
| Competitor C | Flat rate | $99/mo | $299/mo | $999/mo |

Position your pricing based on:
- Value delivered vs alternatives
- Target customer segment
- Competitive reference points


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "market-research",
  "displayName": "Market Research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770923637146,
    "commit": "https://github.com/openclaw/skills/commit/8df9ae09f47b837e781d8f91806a99a8278826c8"
  },
  "history": []
}
```

