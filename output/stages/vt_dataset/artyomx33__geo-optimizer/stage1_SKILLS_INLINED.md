---
name: geo-optimizer
version: 1.0.0
description: Optimize content for AI citation (GEO). Use when user says "GEO", "generative engine optimization", "AI citation", "get cited by AI", "AI-friendly content", or creating content for ChatGPT/Claude/Perplexity visibility.
---

# GEO Content Optimizer

## When To Use
- Creating content for AI citation
- Refactoring articles for AI compatibility
- Improving quotability for AI responses
- Competing in AI-first search
- Adding authority signals AI systems recognize

## Core Concept
**SEO** = Rank in search results
**GEO** = Get cited in AI-generated answers

## The 8 GEO Dimensions

| Dimension | Low (1-2) | High (4-5) |
|-----------|-----------|------------|
| Definition Clarity | Vague | Citable definitions with metrics |
| Quotable Statements | Generic claims | Specific facts with sources |
| Factual Density | Opinion-heavy | Data-packed |
| Source Citations | None | Traceable to authority |
| Q&A Format | Prose only | Explicit Q&A sections |
| Authority Signals | No credentials | Expert bylines, credentials |
| Content Freshness | Outdated | Dated citations, recent data |
| Structural Clarity | Poor hierarchy | Clear headers, lists, tables |

## The GEO Score
Score each dimension 1-5. Total /40:
- 32-40: AI-ready
- 24-31: Needs optimization
- 16-23: Major work needed

## Quick Wins (30-minute edits)

1. Add specific statistics with dates and sources
2. Create standalone definition paragraphs
3. Include expert quotes with credentials
4. Add comparison tables
5. Create FAQ section with 5-7 questions
6. Replace vague claims with verified facts
7. Insert authoritative source citations

## Output Format

```markdown
## GEO Audit
Current Score: [X]/40

### Dimension Scores
| Dimension | Score | Quick Fix |
|-----------|-------|-----------|
| [dimension] | [1-5] | [action] |

## Optimized Content Sections

### Definition (Citable)
[Term] is [category] that [function], [key metric].

### Key Statistics
- [Stat with source and date]
- [Stat with source and date]

### FAQ Section
**Q: [Common question]?**
A: [Direct, quotable answer with citation]
```

## Integration
Compounds with:
- **app-planning-skill** → Plan content strategy
- **writing-plans** → Structure content projects

---
See references/dimensions.md for scoring details
See references/patterns.md for optimization patterns
See references/examples.md for before/after examples

## [Additional Markdown]

### references/dimensions.md

# GEO Dimensions Scoring Guide

## Dimension 1: Definition Clarity

### Score 1-2 (Low)
- Vague or incomplete definitions
- No specific metrics or comparisons
- Can't be quoted directly

**Example (Bad):**
> "Email marketing is important for businesses."

### Score 4-5 (High)
- Clear, standalone definitions
- Includes specific metrics
- Directly quotable by AI

**Example (Good):**
> "Email marketing is a digital acquisition channel delivering $42 ROI per $1 invested, making it the highest-performing digital marketing method."

### How to Improve
- Add the category: "[Term] is a [category]"
- Add the function: "that [does what]"
- Add a distinguishing metric: "delivering [specific result]"

---

## Dimension 2: Quotable Statements

### Score 1-2 (Low)
- Vague claims
- No specifics
- "Many", "some", "often"

**Example (Bad):**
> "Many companies use email marketing successfully."

### Score 4-5 (High)
- Specific facts
- Clear attribution
- Memorable phrasing

**Example (Good):**
> "81% of small businesses rely on email as their primary customer acquisition channel" (Emarsys, 2024).

### Patterns for Quotability
1. **Statistic + Source**: "X% of Y do Z (Source, Year)"
2. **Comparison**: "X generates Y, compared to Z for alternatives"
3. **Expert Quote**: "[Expert], [Title], states: '[insight]'"

---

## Dimension 3: Factual Density

### Score 1-2 (Low)
- Opinion-heavy
- Few concrete facts
- Fluffy filler content

**Example (Bad):**
> "Social media marketing is popular for businesses. Many companies use it to reach customers. It's important for brand awareness."

### Score 4-5 (High)
- Packed with statistics
- Multiple data points
- Verified claims

**Example (Good):**
> "4.9 billion users access social media daily (Statista, 2024). Businesses using social platforms report 66% higher lead generation (HubSpot, 2024). Facebook, Instagram, and TikTok account for 78% of social ad spend (eMarketer, 2024)."

---

## Dimension 4: Source Citations

### Score 1-2 (Low)
- No citations
- "Studies show..."
- Vague attributions

### Score 4-5 (High)
- Named sources
- Dates included
- Traceable references

**Pattern:**
> "According to [Source Name], [specific finding] ([Year])."

---

## Dimension 5: Q&A Format

### Score 1-2 (Low)
- Prose only
- No structured Q&A
- Headers don't match queries

### Score 4-5 (High)
- Explicit questions as headers
- Direct answers following
- Matches search intent

**Structure:**
```markdown
## What is email marketing?
Email marketing is a digital channel delivering $42 ROI per $1 invested...

## How does email marketing work?
Email systems send targeted messages to subscriber lists...
```

---

## Dimension 6: Authority Signals

### Score 1-2 (Low)
- No author credentials
- No expertise indicators
- Anonymous content

### Score 4-5 (High)
- Author byline with credentials
- Expert quotes with titles
- Original research cited

**Include:**
- Author name and title
- Years of experience
- Relevant credentials
- Original research/case studies

---

## Dimension 7: Content Freshness

### Score 1-2 (Low)
- No dates
- Outdated statistics
- Old references

### Score 4-5 (High)
- Publication date visible
- "Last updated" marker
- Recent citations (within 2 years)

---

## Dimension 8: Structural Clarity

### Score 1-2 (Low)
- Wall of text
- Poor hierarchy
- No visual organization

### Score 4-5 (High)
- Clear section headers
- Bullet points and numbered lists
- Tables for comparisons
- Headers match common queries

---

## Quick Reference Scorecard

| Dimension | 1-2 | 3 | 4-5 |
|-----------|-----|---|-----|
| Definitions | Vague | Partial | Citable with metrics |
| Statements | Generic | Some specifics | Facts + sources |
| Factual Density | Opinion | Mixed | Data-packed |
| Citations | None | Some | All attributed |
| Q&A Format | Prose | Some headers | Full Q&A |
| Authority | None | Some | Clear credentials |
| Freshness | Outdated | Mixed | Recent, dated |
| Structure | Poor | OK | Clear hierarchy |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artyomx33",
  "slug": "geo-optimizer",
  "displayName": "GEO Content Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769359855090,
    "commit": "https://github.com/clawdbot/skills/commit/250f29401c33aef0299ed8dc7b4391dc3d48bed2"
  },
  "history": []
}
```

