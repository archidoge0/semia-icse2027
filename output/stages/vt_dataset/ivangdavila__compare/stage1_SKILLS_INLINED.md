---
name: "Compare"
description: "Rigorous comparisons with confidence parity, weighted criteria, and research depth tracking."
---

## Core Principle

Comparisons fail when confidence is uneven. Only as reliable as the weakest-researched dimension.

## Protocol

```
Criteria → Research Parity → Confidence Check → Score → Present
```

### 1. Criteria

- Load domain defaults (`domains.md`)
- Overlay user preferences from memory
- If unknown: "What matters most here?"
- Output: Ranked criteria with weights (sum = 100%)

### 2. Research Parity (Critical)

**Research each item to equivalent depth before scoring.**

Track: `| Criterion | Item A sources | Item B sources |`

5 reviews for A but 1 for B? Research more for B first. Never score unbalanced data.

### 3. Confidence Check

Verify before presenting:
- Each item researched equally
- Each criterion researched equally
- Source quality comparable
- Data recency comparable

Fail any? Research more OR caveat explicitly.

### 4. Score

`Final = Σ(criterion_score × weight)` — Show the math.

### 5. Present

```
🆚 [A] vs [B]
📊 CRITERIA: [ranked by weight]
📈 SCORES: [table + confidence per row]
🎯 RESULT: [Winner] by [margin]
⚠️ CAVEATS: [imbalances]
💡 IF [X] MATTERS MORE: [alt winner]
```

## After

Note which criteria user focused on. Update `preferences.md` by category.

## Decline When

Research parity impossible, priorities unclear, or time insufficient. Partial > misleading.

References: `domains.md`, `confidence.md`, `traps.md`, `preferences.md`

## [Additional Markdown]

### confidence.md

# Confidence Levels

Use when reporting scores in comparisons.

| Level | Definition | When to use |
|-------|------------|-------------|
| **High** | 3+ quality sources, consistent findings, recent data | Strong basis for scoring |
| **Medium** | 1-2 sources or minor inconsistencies | Reasonable but not definitive |
| **Low** | Single source, outdated, or conflicting data | Caveat the score |
| **Caveat** | Significant imbalance between items | State explicitly in output |

## Applying Confidence

In comparison output, show confidence per criterion:

```
| Criterion | Item A | Item B | Confidence |
|-----------|--------|--------|------------|
| Price     | 8      | 6      | High       |
| Quality   | 7      | 8      | Medium     |
| Support   | 5      | 7      | Low ⚠️     |
```

When confidence is Low or Caveat:
- Explicitly note in the ⚠️ CAVEATS section
- Suggest what additional research would increase confidence
- Offer to investigate further before user decides

### domains.md

# Default Comparison Criteria by Domain

Use as starting point. User preferences override.

## Products / Physical Goods

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Price | 25% | Include total cost of ownership |
| Quality/Durability | 25% | Reviews, materials, warranty |
| Features | 20% | Must-haves vs nice-to-haves |
| Availability | 15% | In stock, shipping time |
| Support/Warranty | 15% | Return policy, customer service |

## Software / Tools

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Functionality | 30% | Does it solve the core problem? |
| Ease of use | 25% | Learning curve, UX |
| Price/Value | 20% | Including hidden costs, scaling |
| Integration | 15% | Works with existing stack? |
| Support/Docs | 10% | Community, documentation quality |

## Services / Subscriptions

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Value delivered | 30% | ROI, outcomes |
| Cost | 25% | Monthly, annual, hidden fees |
| Reliability | 20% | Uptime, consistency |
| Flexibility | 15% | Cancel anytime, tier changes |
| Support | 10% | Response time, quality |

## Decisions / Paths

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Outcome potential | 30% | Best case scenario |
| Risk | 25% | Worst case, probability |
| Reversibility | 20% | Can you undo it? |
| Opportunity cost | 15% | What you give up |
| Effort required | 10% | Time, energy, resources |

## Locations / Places

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Purpose fit | 30% | Does it serve the goal? |
| Accessibility | 25% | Distance, transport, parking |
| Cost | 20% | Entry, associated expenses |
| Atmosphere | 15% | Vibe, noise, crowd |
| Availability | 10% | Hours, reservations, wait |

## People / Providers

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Competence | 35% | Track record, skills |
| Reliability | 25% | Availability, follow-through |
| Cost | 20% | Rates, value ratio |
| Communication | 15% | Responsiveness, clarity |
| Fit | 5% | Personal compatibility |

## Investments / Financial

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Expected return | 25% | Realistic projections |
| Risk level | 25% | Volatility, downside |
| Liquidity | 20% | Can you exit when needed? |
| Time horizon fit | 15% | Matches your timeline? |
| Complexity | 15% | Management overhead |

## Content / Media

| Criterion | Default Weight | Notes |
|-----------|----------------|-------|
| Relevance | 35% | Matches current need/interest |
| Quality | 30% | Production value, depth |
| Length/Time | 20% | Fits available time? |
| Source credibility | 15% | Trustworthy creator? |

---

## Adjusting Weights

These are starting points. Adjust based on:

1. **Explicit user statement**: "Price doesn't matter" → reduce weight
2. **Context signals**: Urgent need → increase availability weight
3. **Past behavior**: User always asks about X → increase X weight
4. **Category specifics**: Luxury purchase → quality > price

**Document adjustments** in preferences.md for future comparisons.

### preferences.md

# User Comparison Preferences

Learned value priorities by category. Updated after comparisons.

## Format

`category: criterion > criterion > criterion (confidence)`

---

### Tech / Software
<!-- e.g., saas: functionality > price > ease (pattern) -->

### Products / Physical
<!-- e.g., laptops: battery > performance > price (confirmed) -->

### Services
<!-- e.g., subscriptions: flexibility > price > features (pattern) -->

### Decisions
<!-- e.g., career: growth > stability > compensation (confirmed) -->

### Other
<!-- Categories that don't fit above -->

---

*Empty = observe and fill after comparisons.*

### traps.md

# Comparison Traps

Common mistakes that invalidate comparisons.

## Research Traps

- **Anchoring**: First item researched gets more depth. Consciously balance effort.
- **Availability bias**: Easy-to-find info weighted too heavily. Seek harder-to-find data too.
- **Confirmation research**: Seeking data to support initial impression. Research both fairly.
- **Unequal effort**: 10 min on A, 2 min on B = invalid results. Track time per item.

## Scoring Traps

- **False precision**: 7.2 vs 7.3 is noise, not signal. Use whole numbers.
- **Recency bias**: Latest data isn't always best data. Consider trends.
- **Halo effect**: One strong criterion inflates others. Score independently.

## Presentation Traps

- **Burying caveats**: Confidence issues hidden at the end. Lead with uncertainty.
- **Missing weights**: Showing scores without weights misleads. Always show the math.
- **Ignoring context**: Same comparison, different user = different weights.

## Recovery

When you catch yourself in a trap:
1. Acknowledge it explicitly
2. Re-research the affected dimension
3. Rescore with balanced data
4. Note the correction in output


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "compare",
  "displayName": "Compare",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770893006206,
    "commit": "https://github.com/openclaw/skills/commit/2cd339d881edd3360828c4ee4cc36f56d933fc84"
  },
  "history": []
}
```

