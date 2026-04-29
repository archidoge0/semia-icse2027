---
name: rank-tracker
description: 'Use when the user asks to "track rankings", "check keyword positions", "ranking changes", "monitor SERP positions", "how am I ranking", "where do I rank for this keyword", "did my rankings change", or "keyword position tracking". Tracks and analyzes keyword ranking positions over time for both traditional search results and AI-generated responses. Monitors ranking changes, identifies trends, and alerts on significant movements. For automated alerting, see alert-manager. For comprehensive reports, see performance-reporter.'
license: Apache-2.0
metadata:
  author: aaron-he-zhu
  version: "2.0.0"
  geo-relevance: "medium"
  tags:
    - seo
    - geo
    - rank tracking
    - keyword positions
    - serp monitoring
    - ranking trends
    - position tracking
    - ai ranking
  triggers:
    - "track rankings"
    - "check keyword positions"
    - "ranking changes"
    - "monitor SERP positions"
    - "how am I ranking"
    - "keyword tracking"
    - "position monitoring"
    - "where do I rank for this keyword"
    - "did my rankings change"
    - "keyword position tracking"
---

# Rank Tracker


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · **rank-tracker** · [backlink-analyzer](../backlink-analyzer/) · [performance-reporter](../performance-reporter/) · [alert-manager](../alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

This skill helps you track, analyze, and report on keyword ranking positions over time. It monitors both traditional SERP rankings and AI/GEO visibility to provide comprehensive search performance insights.

## When to Use This Skill

- Setting up ranking tracking for new campaigns
- Monitoring keyword position changes
- Analyzing ranking trends over time
- Comparing rankings against competitors
- Tracking SERP feature appearances
- Monitoring AI Overview inclusions
- Creating ranking reports for stakeholders

## What This Skill Does

1. **Position Tracking**: Records and tracks keyword rankings
2. **Trend Analysis**: Identifies ranking patterns over time
3. **Movement Detection**: Flags significant position changes
4. **Competitor Comparison**: Benchmarks against competitors
5. **SERP Feature Tracking**: Monitors featured snippets, PAA
6. **GEO Visibility Tracking**: Tracks AI citation appearances
7. **Report Generation**: Creates ranking performance reports

## How to Use

### Set Up Tracking

```
Set up rank tracking for [domain] targeting these keywords: [keyword list]
```

### Analyze Rankings

```
Analyze ranking changes for [domain] over the past [time period]
```

### Compare to Competitors

```
Compare my rankings to [competitor] for [keywords]
```

### Generate Reports

```
Create a ranking report for [domain/campaign]
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~SEO tool + ~~search console + ~~analytics + ~~AI monitor connected:**
Automatically pull ranking positions from ~~SEO tool, search impressions/clicks from ~~search console, traffic data from ~~analytics, and AI Overview citation tracking from ~~AI monitor. Daily automated rank checks with historical trend data.

**With manual data only:**
Ask the user to provide:
1. Keyword ranking positions (current and historical if available)
2. Target keyword list with search volumes
3. Competitor domains and their ranking positions for key terms
4. SERP feature status (featured snippets, PAA appearances)
5. AI Overview citation data (if tracking GEO metrics)

Proceed with the full analysis using provided data. Note in the output which metrics are from automated collection vs. user-provided data.

## Instructions

When a user requests rank tracking or analysis:

1. **Set Up Keyword Tracking**

   ```markdown
   ## Rank Tracking Setup
   
   ### Tracking Configuration
   
   **Domain**: [domain]
   **Tracking Location**: [country/city]
   **Device**: [Mobile/Desktop/Both]
   **Language**: [language]
   **Update Frequency**: [Daily/Weekly/Monthly]
   
   ### Keywords to Track
   
   | Keyword | Volume | Current Rank | Type | Priority |
   |---------|--------|--------------|------|----------|
   | [keyword 1] | [vol] | [rank] | Primary | High |
   | [keyword 2] | [vol] | [rank] | Primary | High |
   | [keyword 3] | [vol] | [rank] | Secondary | Medium |
   | [keyword 4] | [vol] | [rank] | Long-tail | Medium |
   | [keyword 5] | [vol] | [rank] | Brand | High |
   
   ### Competitor Tracking
   
   Track these competitors for benchmark:
   1. [Competitor 1] - [domain]
   2. [Competitor 2] - [domain]
   3. [Competitor 3] - [domain]
   
   ### Tracking Categories
   
   | Category | Keywords | Description |
   |----------|----------|-------------|
   | Brand | [X] | Brand name variations |
   | Product | [X] | Product-related terms |
   | Informational | [X] | Educational queries |
   | Commercial | [X] | Buying intent terms |
   ```

2. **Record Current Rankings**

   ```markdown
   ## Current Ranking Snapshot
   
   **Date**: [date]
   **Domain**: [domain]
   
   ### Ranking Overview
   
   | Position Range | Keyword Count | % of Total |
   |----------------|---------------|------------|
   | #1 | [X] | [X]% |
   | #2-3 | [X] | [X]% |
   | #4-10 | [X] | [X]% |
   | #11-20 | [X] | [X]% |
   | #21-50 | [X] | [X]% |
   | #51-100 | [X] | [X]% |
   | Not ranking | [X] | [X]% |
   
   ### Position Distribution
   
   ```
   Position 1:     ████████ [X] keywords
   Position 2-3:   ██████ [X] keywords
   Position 4-10:  ████████████████ [X] keywords
   Position 11-20: ████████████ [X] keywords
   Position 21+:   ██████████ [X] keywords
   ```
   
   ### Detailed Rankings
   
   | Keyword | Position | URL | SERP Features | Change |
   |---------|----------|-----|---------------|--------|
   | [kw 1] | 3 | [url] | Featured Snippet | +2 ↑ |
   | [kw 2] | 7 | [url] | PAA | -1 ↓ |
   | [kw 3] | 12 | [url] | None | New |
   | [kw 4] | 1 | [url] | Featured Snippet | — |
   ```

3. **Analyze Ranking Changes**

   ```markdown
   ## Ranking Change Analysis
   
   **Period**: [start date] to [end date]
   
   ### Overall Movement
   
   | Metric | Start | End | Change |
   |--------|-------|-----|--------|
   | Avg Position | [X] | [Y] | [+/-Z] |
   | Keywords in Top 10 | [X] | [Y] | [+/-Z] |
   | Keywords in Top 3 | [X] | [Y] | [+/-Z] |
   | Keywords #1 | [X] | [Y] | [+/-Z] |
   
   ### Biggest Improvements 📈
   
   | Keyword | Old Rank | New Rank | Change | Est. Traffic Impact |
   |---------|----------|----------|--------|---------------------|
   | [kw 1] | 15 | 4 | +11 | +[X] visits/mo |
   | [kw 2] | 25 | 9 | +16 | +[X] visits/mo |
   | [kw 3] | 8 | 2 | +6 | +[X] visits/mo |
   
   **Possible causes**:
   - [kw 1]: [hypothesis - e.g., content refresh may have improved relevance]
   - [kw 2]: [hypothesis]

   ### Biggest Declines 📉

   | Keyword | Old Rank | New Rank | Change | Est. Traffic Impact |
   |---------|----------|----------|--------|---------------------|
   | [kw 1] | 3 | 12 | -9 | -[X] visits/mo |
   | [kw 2] | 7 | 18 | -11 | -[X] visits/mo |

   **Likely factors**:
   - [kw 1]: [hypothesis - e.g., competitor may have published updated guide]
   - [kw 2]: [hypothesis]

   > These are hypotheses based on available signals, not confirmed causes. Investigate each with the relevant skill (on-page-seo-auditor, content-quality-auditor, backlink-analyzer) to confirm.
   
   **Recommended actions**:
   - [kw 1]: [action to recover]
   - [kw 2]: [action to recover]
   
   ### Stable Keywords
   
   [X] keywords remained within ±3 positions (stable)
   
   ### New Rankings
   
   | Keyword | Position | URL | Notes |
   |---------|----------|-----|-------|
   | [kw 1] | [pos] | [url] | [notes] |
   
   ### Lost Rankings
   
   | Keyword | Last Position | URL | Action |
   |---------|---------------|-----|--------|
   | [kw 1] | [pos] | [url] | [investigate/refresh] |
   ```

4. **Track SERP Features**

   ```markdown
   ## SERP Feature Tracking
   
   ### Feature Ownership
   
   | Feature | Your Count | Competitor Avg | Opportunity |
   |---------|------------|----------------|-------------|
   | Featured Snippets | [X] | [Y] | [+/-Z] |
   | People Also Ask | [X] | [Y] | [+/-Z] |
   | Image Pack | [X] | [Y] | [+/-Z] |
   | Video Results | [X] | [Y] | [+/-Z] |
   | Local Pack | [X] | [Y] | [+/-Z] |
   
   ### Featured Snippet Status
   
   | Keyword | You Own? | Current Owner | Winnable? |
   |---------|----------|---------------|-----------|
   | [kw 1] | ✅ Yes | You | Maintain |
   | [kw 2] | ❌ No | [Competitor] | High |
   | [kw 3] | ❌ No | [Competitor] | Medium |
   
   ### PAA Appearances
   
   | Question | Your Answer? | Position | Action |
   |----------|--------------|----------|--------|
   | [Question 1] | ✅/❌ | [pos] | [action] |
   | [Question 2] | ✅/❌ | [pos] | [action] |
   ```

5. **Track GEO/AI Visibility**

   ```markdown
   ## AI/GEO Visibility Tracking
   
   ### AI Overview Presence
   
   | Keyword | AI Overview | You Cited? | Citation Position |
   |---------|-------------|------------|-------------------|
   | [kw 1] | Yes | ✅ | 1st source |
   | [kw 2] | Yes | ✅ | 3rd source |
   | [kw 3] | Yes | ❌ | Not cited |
   | [kw 4] | No | N/A | N/A |
   
   ### AI Citation Rate
   
   | Metric | Value |
   |--------|-------|
   | Keywords with AI Overview | [X]/[Total] ([Y]%) |
   | Your citations in AI Overview | [X]/[Y] ([Z]%) |
   | Avg citation position | [X] |
   
   ### GEO Performance Trend
   
   | Period | AI Overviews Tracked | Your Citations | Rate |
   |--------|---------------------|----------------|------|
   | Last week | [X] | [Y] | [Z]% |
   | 2 weeks ago | [X] | [Y] | [Z]% |
   | Month ago | [X] | [Y] | [Z]% |
   
   ### GEO Improvement Opportunities
   
   | Keyword | Has AI Overview | You Cited? | Content Gap |
   |---------|-----------------|------------|-------------|
   | [kw 1] | Yes | No | Need clearer definition |
   | [kw 2] | Yes | No | Missing quotable stats |
   ```

6. **Compare Against Competitors**

   ```markdown
   ## Competitor Ranking Comparison
   
   ### Share of Voice
   
   | Domain | Keywords Ranked | Avg Position | Visibility |
   |--------|-----------------|--------------|------------|
   | [Your site] | [X] | [Y] | [Z]% |
   | [Competitor 1] | [X] | [Y] | [Z]% |
   | [Competitor 2] | [X] | [Y] | [Z]% |
   | [Competitor 3] | [X] | [Y] | [Z]% |
   
   ### Head-to-Head Comparison
   
   **You vs [Competitor 1]**:
   
   | Keyword | Your Rank | Their Rank | Winner |
   |---------|-----------|------------|--------|
   | [kw 1] | 3 | 7 | You ✅ |
   | [kw 2] | 12 | 5 | Them ❌ |
   | [kw 3] | 1 | 4 | You ✅ |
   
   **Summary**: You win [X]/[Y] keywords vs [Competitor 1]
   
   ### Competitor Movement Alerts
   
   | Competitor | Keyword | Their Change | Threat Level |
   |------------|---------|--------------|--------------|
   | [Comp 1] | [kw] | +15 positions | 🔴 High |
   | [Comp 2] | [kw] | +8 positions | 🟡 Medium |
   ```

7. **Generate Ranking Report**

   ```markdown
   # Ranking Performance Report
   
   **Domain**: [domain]
   **Report Period**: [start] to [end]
   **Generated**: [date]
   
   ## Executive Summary
   
   **Overall Trend**: [Improving/Stable/Declining]
   
   | Metric | Value | vs Last Period | Status |
   |--------|-------|----------------|--------|
   | Total keywords tracked | [X] | [+/-Y] | [status] |
   | Keywords in top 10 | [X] | [+/-Y] | [status] |
   | Keywords in top 3 | [X] | [+/-Y] | [status] |
   | Average position | [X] | [+/-Y] | [status] |
   | Estimated traffic | [X] | [+/-Y]% | [status] |
   
   ## Position Distribution
   
   ```
   Position 1:     ████████████ [X]%
   Position 2-3:   ████████ [X]%
   Position 4-10:  ████████████████ [X]%
   Position 11-20: ██████████ [X]%
   Position 21+:   ████ [X]%
   ```
   
   ## Key Highlights
   
   ### Wins 🎉
   - [Achievement 1]
   - [Achievement 2]
   - [Achievement 3]
   
   ### Concerns ⚠️
   - [Issue 1]
   - [Issue 2]
   
   ### Opportunities 💡
   - [Opportunity 1]
   - [Opportunity 2]
   
   ## Detailed Analysis
   
   ### Top Performing Keywords
   
   | Keyword | Position | Change | Traffic | Notes |
   |---------|----------|--------|---------|-------|
   | [kw 1] | 1 | — | [X] | Stable leader |
   | [kw 2] | 2 | +3 | [X] | Growing |
   | [kw 3] | 3 | +5 | [X] | Big improvement |
   
   ### Keywords Needing Attention
   
   | Keyword | Position | Change | Issue | Recommended Action |
   |---------|----------|--------|-------|-------------------|
   | [kw 1] | 15 | -8 | Dropped | Refresh content |
   | [kw 2] | 22 | -5 | Competitor surge | Analyze competitor |
   
   ## SERP Feature Report
   
   | Feature | Count | Change | Competitor Avg |
   |---------|-------|--------|----------------|
   | Featured Snippets | [X] | [+/-Y] | [Z] |
   | PAA | [X] | [+/-Y] | [Z] |
   
   ## GEO/AI Visibility Report
   
   | Metric | This Period | Last Period | Trend |
   |--------|-------------|-------------|-------|
   | AI Overview appearances | [X] | [Y] | [↑/↓] |
   | Your citations | [X] | [Y] | [↑/↓] |
   | Citation rate | [X]% | [Y]% | [↑/↓] |
   
   ## Competitive Position
   
   **Share of Voice Ranking**: #[X] of [Y] competitors
   
   | Rank | Domain | Visibility |
   |------|--------|------------|
   | 1 | [domain] | [X]% |
   | 2 | [domain] | [X]% |
   | 3 | [domain] | [X]% |
   
   ## Recommendations
   
   ### Immediate Actions
   1. [Action] for [keyword] - [expected impact]
   2. [Action] for [keyword] - [expected impact]
   
   ### This Month
   1. [Action]
   2. [Action]
   
   ### Next Quarter
   1. [Strategic action]
   2. [Strategic action]
   
   ## Next Report

   Scheduled: [date]
   Focus areas: [areas to monitor]
   ```

## Validation Checkpoints

### Input Validation
- [ ] Keywords list is complete with search volumes
- [ ] Target domain and tracking location are specified
- [ ] Competitor domains identified for comparison
- [ ] Historical baseline data available or initial tracking period set

### Output Validation
- [ ] Every metric cites its data source and collection date
- [ ] Ranking changes include context (vs. previous period)
- [ ] Significant movements have explanations or investigation notes
- [ ] Source of each data point clearly stated (~~SEO tool data, ~~search console data, user-provided, or estimated)

## Example

**User**: "Analyze my ranking changes for the past month"

**Output**:

```markdown
# Ranking Analysis: [current month, year]

## Summary

Your average position improved from 15.3 to 12.8 (-2.5 positions = better)
Keywords in top 10 increased from 12 to 17 (+5)

## Biggest Wins

| Keyword | Old | New | Change | Possible Cause |
|---------|-----|-----|--------|----------------|
| email marketing tips | 18 | 5 | +13 | Likely driven by content refresh |
| best crm software | 24 | 11 | +13 | Correlates with new backlinks acquired |
| sales automation | 15 | 7 | +8 | Correlates with schema markup addition |

## Needs Attention

| Keyword | Old | New | Change | Action |
|---------|-----|-----|--------|--------|
| marketing automation | 4 | 12 | -8 | Likely displaced by new HubSpot guide |

**Recommended**: Update your marketing automation guide with [current year] statistics and examples.
```

## Tips for Success

1. **Track consistently** - Same time, same device, same location
2. **Include enough keywords** - 50-200 for meaningful data
3. **Segment by intent** - Track brand, commercial, informational separately
4. **Monitor competitors** - Context makes your data meaningful
5. **Track SERP features** - Position 1 without snippet may lose to position 4 with snippet
6. **Include GEO metrics** - AI visibility increasingly important

## Rank Change Analysis Framework

### Why Rankings Move — Root Cause Taxonomy

| Category | Causes | Detection Method |
|----------|--------|-----------------|
| **Algorithm Updates** | Google core update, helpful content update, spam update | Check Google Search Status Dashboard, SEO news |
| **Competitor Action** | New content published, content updated, new backlinks | Monitor competitor pages, SERP changes |
| **Your Changes** | Content edit, technical change, migration | Cross-reference with deploy/change log |
| **SERP Feature Changes** | New featured snippet, AI Overview added/removed | SERP monitoring tools |
| **Seasonal Patterns** | Predictable demand shifts | Year-over-year comparison |
| **Technical Issues** | Crawl errors, speed degradation, indexing problems | Search Console, crawl reports |
| **Link Profile Changes** | Lost backlinks, new backlinks, disavow | Backlink monitoring |

### Rank Change Response Protocol

| Change | Timeframe | Action |
|--------|-----------|--------|
| Drop 1-3 positions | Wait 1-2 weeks | Monitor — may be normal fluctuation |
| Drop 3-5 positions | Investigate within 1 week | Check for technical issues, competitor changes |
| Drop 5-10 positions | Investigate immediately | Full diagnostic: technical, content, links |
| Drop off page 1 | Emergency response | Comprehensive audit + recovery plan |
| Position gained | Document and learn | What worked? Can you replicate? |

## Position Distribution Benchmarks

### Click-Through Rate by Position

| Position | Desktop CTR | Mobile CTR | Notes |
|----------|------------|------------|-------|
| #1 | 31.7% | 24.0% | 10x more than position #10 |
| #2 | 14.7% | 13.1% | ~50% drop from #1 |
| #3 | 10.7% | 9.5% | Significant value |
| #4 | 6.7% | 6.1% | Still above fold usually |
| #5 | 5.1% | 4.6% | Often near fold |
| #6 | 4.1% | 3.5% | Below fold on most devices |
| #7 | 3.4% | 2.8% | Rapidly diminishing |
| #8 | 2.9% | 2.3% | |
| #9 | 2.5% | 1.9% | |
| #10 | 2.2% | 1.6% | Bottom of page 1 |
| #11-20 | <1.5% | <1.0% | Page 2 — minimal visibility |

_Note: CTR varies significantly by query type, SERP features, and industry. These are averages._

### CTR Impact of SERP Features

| SERP Feature Present | Effect on Organic CTR |
|---------------------|---------------------|
| Featured Snippet (you own) | +20-30% CTR for your result |
| Featured Snippet (competitor) | -15-25% CTR for position #1 |
| AI Overview | -10-30% CTR for all organic results |
| PAA boxes | -5-10% CTR for positions 3-6 |
| Shopping results | -10-20% CTR for commercial queries |
| Knowledge Panel | -5-15% CTR for navigational queries |

## SERP Volatility Context

### Algorithm Update Impact Assessment

| Update Type | Typical Impact | Recovery Time | Response Strategy |
|------------|---------------|---------------|-------------------|
| Core update | ±20-50% traffic shifts | 3-6 months (next core update) | Improve content quality broadly |
| Helpful Content | Content quality focused | 1-3 months | Remove/improve unhelpful content |
| Spam update | Penalizes manipulative tactics | Varies (may require disavow) | Clean up link profile, remove spam |
| Product Reviews | Review content specific | 1-2 months | Improve review depth and expertise |
| Link Spam | Targets artificial links | 2-4 months | Disavow toxic links, build quality links |

## Tracking Configuration Best Practices

| Setting | Recommendation | Why |
|---------|---------------|-----|
| Check frequency | Daily for top 20 keywords; weekly for others | Balance accuracy vs. API costs |
| Location settings | Match target market; track local separately | Rankings vary by location |
| Device tracking | Track mobile AND desktop separately | Mobile rankings differ significantly |
| Competitor tracking | Track 3-5 competitors for key terms | Context for your own movements |
| SERP features | Track which features appear | Explain CTR changes |
| Keyword grouping | Group by topic cluster, intent, funnel stage | Identify patterns, not just keywords |

## Reference Materials

- [Tracking Setup Guide](./references/tracking-setup-guide.md) — Configuration best practices, device/location settings, and SERP feature tracking setup

## Related Skills

- [keyword-research](../../research/keyword-research/) — Find keywords to track
- [serp-analysis](../../research/serp-analysis/) — Understand SERP composition
- [alert-manager](../alert-manager/) — Set up ranking alerts
- [performance-reporter](../performance-reporter/) — Comprehensive reporting
- [memory-management](../../cross-cutting/memory-management/) — Store ranking history in project memory


## [Additional Markdown]

### references/tracking-setup-guide.md

# Rank Tracking Setup Guide

Comprehensive reference for configuring rank tracking systems. Covers tool configuration, keyword selection, grouping strategies, alert thresholds, reporting cadences, and data interpretation.

---

## 1. Tracking Tool Configuration

### Initial Setup Checklist

| Step | Action | Notes |
|------|--------|-------|
| 1 | Select tracking tool | ~~SEO tool with rank tracking capability |
| 2 | Add target domain | Primary domain + any subdomains |
| 3 | Set tracking location | Country, state/region, or city level |
| 4 | Configure device settings | Mobile, desktop, or both (recommended: both) |
| 5 | Set search engine | Google (primary), Bing (optional), local engines |
| 6 | Set language | Match target audience language |
| 7 | Configure update frequency | Daily for priority keywords, weekly for long-tail |
| 8 | Add competitor domains | 3-5 direct competitors |
| 9 | Import keyword list | From keyword research or existing tracking |
| 10 | Verify initial data pull | Confirm positions match manual spot checks |

### Location Configuration

Rank tracking results vary dramatically by location. Configure tracking to match your actual target market.

| Scenario | Location Setting | Example |
|----------|-----------------|---------|
| National business | Country level | United States |
| Regional business | State/region level | California, US |
| Local business | City level | San Francisco, CA, US |
| Multi-location | Separate project per location | NYC + LA + Chicago |
| International | Separate project per country | US + UK + Canada |

**Common mistake**: Tracking from a single location when your audience is distributed. If you serve multiple cities, track key terms in each city separately.

### Device Configuration

| Device | When to Track | Why |
|--------|--------------|-----|
| Desktop | Always | Baseline reference, still significant traffic |
| Mobile | Always | 60%+ of searches are mobile; rankings differ from desktop |
| Both separately | Recommended | Identify device-specific ranking issues |
| Tablet | Optional | Usually mirrors desktop closely |

### Update Frequency Recommendations

| Keyword Tier | Frequency | Rationale |
|-------------|-----------|-----------|
| Top 20 revenue keywords | Daily | Catch drops immediately |
| Brand keywords | Daily | Protect brand presence |
| Page 1 keywords (21-50) | 2-3x per week | Monitor competitive positions |
| Page 2 keywords (51-100) | Weekly | Track progress without excessive API usage |
| Long-tail / monitoring (100+) | Weekly | Cost-efficient tracking |
| New/experimental keywords | Daily for first 30 days, then adjust | Establish baseline quickly |

---

## 2. Keyword Selection for Tracking

### How Many Keywords to Track

| Site Size | Recommended Keywords | Breakdown |
|-----------|---------------------|-----------|
| Small (< 50 pages) | 50-100 | 10 brand + 20 primary + 20 secondary + rest long-tail |
| Medium (50-500 pages) | 100-500 | 20 brand + 50 primary + 100 secondary + rest long-tail |
| Large (500+ pages) | 500-2000+ | Scale proportionally; focus on revenue pages |
| Enterprise | 2000-10000+ | Comprehensive coverage with automated management |

### Keyword Selection Criteria

Select keywords for tracking based on these factors:

| Factor | Weight | Selection Rule |
|--------|--------|---------------|
| Revenue impact | High | Always track keywords that drive conversions |
| Search volume | Medium | Track keywords with meaningful volume for your niche |
| Current ranking | Medium | Track keywords where you rank (pages 1-3) plus targets |
| Competitive value | Medium | Track keywords your competitors target |
| Strategic importance | High | Track keywords aligned with business goals |
| Content investment | Medium | Track keywords for pages you invested in creating |

### Keyword Types to Include

| Type | % of Tracked Keywords | Examples |
|------|----------------------|---------|
| Brand keywords | 5-10% | "[brand name]", "[brand] + product", "[brand] reviews" |
| Primary commercial | 15-25% | "[product category]", "best [product]", "buy [product]" |
| Secondary commercial | 15-25% | "[product] for [use case]", "[product] vs [competitor]" |
| Informational | 20-30% | "how to [topic]", "what is [concept]", "[topic] guide" |
| Long-tail | 15-25% | Specific queries with 3+ words, lower volume |
| Local (if applicable) | 5-10% | "[service] near me", "[service] in [city]" |

### Keywords You Should NOT Track

| Skip These | Why |
|-----------|-----|
| Zero-volume keywords (unless strategic) | No measurable impact |
| Keywords you have no content for | Track only when you create targeting content |
| Extremely broad single-word terms | Too volatile, hard to rank, misleading data |
| Misspellings (unless significant volume) | Clutters reporting |

---

## 3. Keyword Grouping Strategies

Effective grouping transforms raw keyword data into strategic insights.

### Grouping Dimensions

| Dimension | Examples | Insight Gained |
|-----------|---------|----------------|
| **Topic cluster** | "email marketing", "email automation", "email templates" | Content hub performance |
| **Search intent** | Informational, commercial, transactional, navigational | Funnel stage performance |
| **Funnel stage** | Awareness, consideration, decision, retention | Buyer journey alignment |
| **Product/service** | Product A, Product B, Service C | Product line performance |
| **Content type** | Blog, landing page, product page, guide | Format effectiveness |
| **Priority tier** | Tier 1 (revenue), Tier 2 (growth), Tier 3 (monitor) | Resource allocation |
| **Page** | URL-level grouping | Page-specific performance |
| **Competitor overlap** | Keywords where you compete with specific rivals | Competitive intelligence |

### Recommended Group Hierarchy

```
Level 1: Business Unit / Product Line
  └── Level 2: Topic Cluster / Category
       └── Level 3: Search Intent
            └── Level 4: Priority Tier
```

**Example:**

```
SaaS Product
  └── Project Management
       └── Commercial Intent
            └── Tier 1: "project management software", "best PM tools"
            └── Tier 2: "PM software for small teams", "agile PM tools"
       └── Informational Intent
            └── Tier 1: "what is project management", "PM methodologies"
  └── Collaboration
       └── Commercial Intent
            └── Tier 1: "team collaboration software", "best collab tools"
```

### Group Naming Conventions

Use consistent, descriptive names:

| Pattern | Example | Benefit |
|---------|---------|---------|
| `[Category] - [Intent]` | "Email Marketing - Commercial" | Clear context |
| `[Product] / [Feature]` | "CRM / Lead Scoring" | Product-line clarity |
| `T1: [Topic]` | "T1: Core Product Terms" | Priority at a glance |

---

## 4. Alert Threshold Configuration

### Setting Baseline Thresholds

Before setting alerts, establish a baseline by tracking for 2-4 weeks without alerts to understand normal fluctuation ranges.

| Metric | Baseline Period | Normal Fluctuation | Alert When |
|--------|----------------|-------------------|------------|
| Individual keyword position | 2-4 weeks | +/- 2-3 positions | Exceeds normal range |
| Average position (all keywords) | 4 weeks | +/- 1-2 positions | Exceeds normal range |
| Keywords in top 10 | 4 weeks | +/- 5% | Drops >10% |
| Keywords in top 3 | 4 weeks | +/- 3% | Drops >5% |

### Alert Configuration by Keyword Tier

| Keyword Tier | Drop Alert | Gain Alert | Competitor Alert |
|-------------|-----------|-----------|-----------------|
| Tier 1 (revenue) | Drop >= 3 positions | Gain >= 3 positions | Competitor enters top 5 |
| Tier 2 (growth) | Drop >= 5 positions | Enters top 10 | Competitor overtakes you |
| Tier 3 (monitor) | Drop >= 10 positions | Enters top 20 | None |
| Brand | Any drop from #1 | N/A | Competitor ranks for your brand |

### Alert Delivery Preferences

| Alert Type | Channel | Frequency |
|-----------|---------|-----------|
| Critical drops (Tier 1) | Email + Slack | Immediate |
| Significant changes | Email | Daily digest |
| Weekly summary | Email | Every Monday |
| Monthly report | Email + dashboard | 1st of month |

---

## 5. Reporting Cadences

### Recommended Report Schedule

| Report Type | Audience | Frequency | Key Metrics |
|------------|----------|-----------|-------------|
| Quick pulse | SEO team | Daily | Major movements, alerts fired |
| Weekly summary | Marketing team | Weekly | Position changes, trends, actions taken |
| Monthly report | Stakeholders | Monthly | Full performance analysis, MoM comparisons |
| Quarterly review | Leadership | Quarterly | Strategic trends, ROI, competitive position |
| Annual review | Executive | Annually | YoY growth, strategic recommendations |

### Report Content by Cadence

**Daily Pulse (1-2 minutes to review):**
- Keywords with biggest position changes
- Alerts triggered
- Competitor movements

**Weekly Summary (5-10 minutes to review):**
- Position distribution changes
- Top 5 improvements and declines
- SERP feature wins/losses
- AI citation changes
- Week-over-week trend

**Monthly Report (15-30 minutes to review):**
- Full position distribution analysis
- Month-over-month trends
- Competitor share of voice
- SERP feature ownership
- GEO visibility trends
- Content performance by keyword group
- Recommendations for next month

**Quarterly Review (30-60 minutes to review):**
- Quarter-over-quarter trends
- Progress against annual goals
- Competitive landscape shifts
- Strategic keyword opportunities
- Budget and resource recommendations

---

## 6. Data Interpretation Guidelines

### Understanding Rank Fluctuations

| Pattern | Meaning | Action |
|---------|---------|--------|
| Daily +/- 1-2 positions | Normal fluctuation | Ignore; track weekly trend |
| Sudden drop 5+ positions, recovers in 2-3 days | Google testing / data center variation | Monitor, no action needed |
| Steady decline over 2+ weeks | Real ranking loss | Investigate cause (see Root Cause Taxonomy) |
| Sudden drop affecting many keywords | Algorithm update or technical issue | Check Search Status Dashboard + technical health |
| One keyword drops, others stable | Page-specific or competitor-specific issue | Analyze that specific SERP |
| All keywords for one URL drop | Page-level issue (noindex, 404, slow) | Check page technical health |
| Gradual improvement over weeks | SEO efforts working | Document what worked, continue strategy |

### Position vs. Traffic Relationship

Position changes do not translate linearly to traffic changes.

| Position Change | Estimated Traffic Impact |
|----------------|------------------------|
| #1 to #2 | -50% to -60% click loss |
| #2 to #3 | -25% to -30% click loss |
| #3 to #5 | -30% to -40% click loss |
| #5 to #10 | -50% to -60% click loss |
| #10 to #11 | -60% to -80% click loss (page 2 cliff) |
| #11 to #20 | Minimal additional loss (already low) |

**Key insight**: Moving from position #10 to #11 (page 1 to page 2) has a far greater impact than moving from #20 to #30. Prioritize keeping keywords on page 1.

### Interpreting Visibility Score

Visibility score combines position and search volume into a single metric.

| Visibility Change | Interpretation |
|-------------------|---------------|
| Increasing visibility, stable positions | Seasonal search volume increase |
| Decreasing visibility, stable positions | Seasonal search volume decrease |
| Increasing visibility, improving positions | SEO strategy is working |
| Decreasing visibility, declining positions | Ranking loss causing traffic decline |
| Stable visibility, mixed position changes | Gains offsetting losses |

### Comparing Against Competitors

| Competitive Signal | Meaning | Response |
|-------------------|---------|----------|
| Competitor visibility rising, yours stable | They are gaining, you may lose ground | Analyze their strategy, accelerate efforts |
| Your visibility rising faster than competitors | You are winning share of voice | Continue strategy, identify what is working |
| All competitors dropping simultaneously | Algorithm update affecting the niche | Focus on quality, wait for dust to settle |
| One competitor surging | They made a significant change | Analyze what they did (content? links? technical?) |

### Data Quality Checks

Always verify your tracking data quality.

| Check | How | Frequency |
|-------|-----|-----------|
| Spot-check positions manually | Incognito search for 5-10 keywords | Weekly |
| Compare with Search Console | Match tracked positions with GSC average position | Monthly |
| Check for tracking errors | Look for keywords showing "not found" or position 0 | Weekly |
| Verify competitor data | Spot-check competitor rankings manually | Monthly |
| Confirm location accuracy | Search from target location (VPN if needed) | Quarterly |

---

## 7. Common Pitfalls and How to Avoid Them

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Tracking too many keywords | Dilutes focus, increases cost | Focus on keywords with business impact |
| Checking rankings too frequently | Obsessing over daily noise | Focus on weekly and monthly trends |
| Not segmenting data | Averages hide important patterns | Group by intent, topic, priority |
| Ignoring SERP features | Position alone does not tell the whole story | Track featured snippets, AI Overviews, PAA |
| Not tracking competitors | Your data lacks context | Always track 3-5 competitors |
| Single location tracking | Misses local variations | Track each target market separately |
| Forgetting mobile | Mobile and desktop rankings differ | Always track both devices |
| Not documenting changes | Cannot correlate changes to actions | Log all content updates, technical changes, link building |

---

## 8. Migration and Tool Switching

If you need to switch rank tracking tools, follow this process to preserve data continuity.

| Step | Action |
|------|--------|
| 1 | Export all historical data from current tool |
| 2 | Run both tools in parallel for 2-4 weeks |
| 3 | Compare data between tools to understand differences |
| 4 | Document any systematic position differences |
| 5 | Import historical data into new tool if supported |
| 6 | Reconfigure all alerts and reports in new tool |
| 7 | Decommission old tool after confidence in new data |

**Important**: Different tools may report slightly different positions due to data center sampling, timing, and methodology. A 1-2 position variance between tools is normal.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aaron-he-zhu",
  "slug": "rank-tracker",
  "displayName": "Rank Tracker",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771042821640,
    "commit": "https://github.com/openclaw/skills/commit/9587caffe466575df4e58e8f2cf94960f6826865"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770824252433,
      "commit": "https://github.com/openclaw/skills/commit/696613a16101db34a60aec4f611648288f1017f4"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770739533763,
      "commit": "https://github.com/openclaw/skills/commit/79f7eda53d76b25929ad40e777b42323923832e2"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770559576110,
      "commit": "https://github.com/openclaw/skills/commit/613c557759da936d7c67cd0c0cdb242be9d7dee7"
    }
  ]
}
```

