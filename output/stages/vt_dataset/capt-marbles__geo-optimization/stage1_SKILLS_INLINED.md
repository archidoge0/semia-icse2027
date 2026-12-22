---
name: geo-optimization
description: "Generative Engine Optimization (GEO) for AI search visibility. Optimize content to appear in ChatGPT, Perplexity, Claude, and Google AI Overviews. Use when optimizing websites, pages, or content for LLM discoverability and citation."
metadata:
  version: 1.1.0
  tags: ["geo", "seo", "llm", "ai-search", "perplexity", "chatgpt", "content"]
---

# GEO: Generative Engine Optimization

Optimize content to appear in AI-powered search engines (ChatGPT, Perplexity, Claude, Google AI Overviews). GEO is about being **parseable, quotable, and authoritative** — not keyword stuffing.

---

## Quick Reference

| Goal | Tactic |
|------|--------|
| Get cited in AI answers | Add specific statistics, quotable facts |
| Appear in comparisons | Create definitive comparison tables |
| Answer user questions | Comprehensive FAQ sections |
| Establish entity | Clear first-paragraph definitions |
| Build authority | Third-party mentions, backlinks, freshness signals |

---

## GEO vs SEO: Key Differences

| Aspect | Traditional SEO | GEO |
|--------|-----------------|-----|
| Goal | Rank on SERPs | Get cited in AI responses |
| Keywords | Exact match matters | Semantic understanding |
| Content style | Can be promotional | Must be factual, neutral |
| Structure | Headers for scanning | Headers + parseable data |
| Links | Backlinks for authority | Citations + entity mentions |
| Freshness | Helpful | Critical (LLMs prefer recent) |
| Format | Long-form wins | Quotable chunks win |

---

## The GEO Audit Checklist

Score each page 0-2 points per item (0=missing, 1=partial, 2=excellent):

### 1. Entity Clarity (Max 10 pts)
- [ ] First paragraph clearly defines what/who the entity is
- [ ] Entity name used consistently throughout
- [ ] Clear category placement ("X is a [type of thing]")
- [ ] Relationship to other known entities stated
- [ ] Wikipedia-style objectivity in tone

### 2. Quotable Facts (Max 10 pts)
- [ ] Specific numbers present (not "many" or "fast")
- [ ] Statistics are current and sourced
- [ ] Claims are concrete and verifiable
- [ ] Key facts in standalone sentences (easy to extract)
- [ ] "By the numbers" or facts section exists

### 3. FAQ Coverage (Max 10 pts)
- [ ] FAQ section exists
- [ ] Questions match how users prompt LLMs
- [ ] Answers are direct and complete
- [ ] FAQ schema markup implemented
- [ ] Covers "what is", "how does", "why", "vs" questions

### 4. Comparison Positioning (Max 10 pts)
- [ ] Comparison tables exist
- [ ] Competitors named explicitly
- [ ] Factual differences highlighted (not just marketing)
- [ ] "Alternative to X" content exists
- [ ] Fair representation (not obviously biased)

### 5. Structural Clarity (Max 10 pts)
- [ ] Clear heading hierarchy (H1→H2→H3)
- [ ] Bullet points for lists
- [ ] Tables for comparisons
- [ ] Short paragraphs (2-4 sentences)
- [ ] Summary/TL;DR at top or bottom

### 6. Authority Signals (Max 10 pts)
- [ ] Author/company credentials stated
- [ ] Customer names/logos (social proof)
- [ ] Case studies with real numbers
- [ ] Third-party mentions/citations
- [ ] "Last updated" date present

### 7. Freshness (Max 10 pts)
- [ ] Page has recent update date
- [ ] Content reflects current year
- [ ] No outdated references
- [ ] Regular content updates
- [ ] News/changelog section exists

**Scoring:**
- 60-70: Excellent GEO readiness
- 45-59: Good, needs some optimization
- 30-44: Fair, significant gaps
- <30: Poor, major overhaul needed

---

## Content Optimization Templates

### Template 1: Entity Definition Page

```markdown
# [Entity Name]

**[Entity Name]** is a [category] that [primary function]. 
Unlike [alternative/competitor], [Entity Name] offers [key differentiator].

## [Entity Name] by the Numbers

- [Specific stat 1]
- [Specific stat 2]
- [Specific stat 3]
- [Specific stat 4]

## How [Entity Name] Works

[2-3 paragraphs explaining core functionality]

## Who Uses [Entity Name]

[Named customers with context]

## Frequently Asked Questions

### What is [Entity Name]?
[Direct answer in 2-3 sentences]

### How is [Entity Name] different from [Competitor]?
[Factual comparison]

### How much does [Entity Name] cost?
[Pricing info or guidance]

*Last updated: [Date]*
```

### Template 2: Comparison Page (Alternative To)

```markdown
# Best [Competitor] Alternative: [Your Product] (2026)

> **Summary:** [Your Product] is a [category] offering [key differentiators]. 
> [Customers] report [specific result] compared to [Competitor].

*Last updated: [Date]*

## Why [Users] Look for [Competitor] Alternatives

### Problem 1: [Specific Pain Point]
[Explanation with specifics]

### Problem 2: [Specific Pain Point]
[Explanation with specifics]

## [Your Product] vs [Competitor]: Comparison

| Feature | [Competitor] | [Your Product] |
|---------|--------------|----------------|
| [Feature 1] | [Their approach] | [Your approach] |
| [Feature 2] | [Their approach] | [Your approach] |
| [Feature 3] | [Their approach] | [Your approach] |

## Key Differences

### [Differentiator 1]
[Factual explanation with numbers]

### [Differentiator 2]
[Factual explanation with numbers]

## Customer Results

> "[Quote with specific result]"
> — [Name], [Title], [Company]

## Frequently Asked Questions

### Is [Your Product] a good alternative to [Competitor]?
[Direct answer]

### How does [Your Product] compare to [Competitor] on [key factor]?
[Specific comparison]

### Can I migrate from [Competitor] to [Your Product]?
[Migration info]

## Summary

[Your Product] is a [category] offering [key benefits]. [Customers] 
using [Your Product] instead of [Competitor] report [specific results].

*[Your Product] has [credibility stat]. Learn more at [link].*
```

### Template 3: FAQ Page (LLM Optimized)

```markdown
# [Topic] FAQ

Answers to common questions about [topic].

*Last updated: [Date]*

## General Questions

### What is [thing]?
[Thing] is a [category] that [function]. It is used by [who] to [accomplish what].

### How does [thing] work?
[Thing] works by [process]. [Additional detail].

### Who uses [thing]?
[Thing] is used by [user types], including [specific examples like Company A, Company B].

## Comparison Questions

### How is [thing] different from [alternative]?
[Thing] differs from [alternative] in [specific ways]:
- [Difference 1]
- [Difference 2]
- [Difference 3]

### Is [thing] better than [alternative]?
[Thing] is better suited for [use cases] because [reasons]. 
[Alternative] may be better for [other use cases].

## Pricing & Access

### How much does [thing] cost?
[Pricing information or range]

### Is there a free trial?
[Trial information]

## Technical Questions

### What are the requirements for [thing]?
[Requirements list]

### How do I get started with [thing]?
1. [Step 1]
2. [Step 2]
3. [Step 3]
```

---

## Platform-Specific Optimization

### Perplexity AI

**How it works:** 3-layer reranking system
1. Initial retrieval from web index
2. Relevance scoring
3. Citation selection based on authority + recency

**Optimization tactics:**
- Strong domain authority matters
- Freshness signals critical (update dates)
- Direct answers to questions
- Being cited by other authoritative sources
- Structured data helps parsing

### ChatGPT / SearchGPT

**How it works:** Bing-powered search + LLM synthesis

**Optimization tactics:**
- Bing indexing matters (submit sitemap to Bing)
- E-E-A-T signals weighted heavily
- Conversational content structure
- FAQ format highly effective
- Named entities help recognition

### Google AI Overviews

**How it works:** Google's index + Gemini synthesis

**Optimization tactics:**
- Traditional SEO still matters (ranking helps)
- Featured snippet optimization
- Schema markup (FAQ, HowTo, Product)
- Clear, authoritative content
- Mobile-first indexing

### Claude

**How it works:** Training data + retrieval (when web-enabled)

**Optimization tactics:**
- Quality content in training sources
- Wikipedia mentions help entity recognition
- Technical accuracy valued
- Clear, well-structured prose
- Being cited in authoritative sources

---

## Technical Implementation

### Schema Markup for GEO

**Organization Schema:**
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Company Name",
  "description": "Clear description of what company does",
  "url": "https://example.com",
  "foundingDate": "2017",
  "numberOfEmployees": "50-100",
  "sameAs": [
    "https://twitter.com/company",
    "https://linkedin.com/company/company"
  ]
}
```

**FAQ Schema:**
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [{
    "@type": "Question",
    "name": "What is [thing]?",
    "acceptedAnswer": {
      "@type": "Answer",
      "text": "Direct answer here."
    }
  }]
}
```

**Product Schema:**
```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Product Name",
  "description": "Product description",
  "brand": {"@type": "Brand", "name": "Brand"},
  "offers": {
    "@type": "Offer",
    "priceCurrency": "USD",
    "price": "99"
  }
}
```

### llms.txt Protocol

Create `/llms.txt` at your site root to help LLMs understand your site:

```
# Site Name

> Brief description of what this site/company is.

## Main Sections

- [Products](/products): Description of products section
- [Documentation](/docs): Technical documentation
- [Blog](/blog): Industry insights and updates

## Key Facts

- Founded: 2017
- Customers: 500+ companies
- Key metric: [specific number]

## Contact

- Website: https://example.com
- Email: hello@example.com
```

---

## Monitoring GEO Performance

### Manual Testing

Regularly search these prompts on each platform:

**Perplexity:**
- "What is [your company]?"
- "Best [competitor] alternative"
- "[Your category] comparison"
- "How does [your product] work?"

**ChatGPT:**
- Same queries with web browsing enabled
- "Compare [your product] vs [competitor]"

**Google (AI Overview):**
- "[Your category] solutions"
- "[Competitor] alternative"

### Tracking Tools

| Tool | What It Tracks | Price |
|------|----------------|-------|
| Otterly.AI | Multi-platform AI visibility | Free tier |
| Ahrefs Brand Radar | AI search mentions | $129+/mo |
| Profound | Enterprise benchmarking | Enterprise |
| Manual tracking | DIY spreadsheet | Free |

### Key Metrics

- **Mention rate:** % of relevant queries where you appear
- **Citation rate:** % of mentions that cite/link to you
- **Sentiment:** Positive/neutral/negative portrayal
- **Share of voice:** Your mentions vs competitors
- **Position:** Where in the response you appear

---

## GEO Content Principles

### DO:
- ✅ Use specific numbers ("0.5 seconds" not "fast")
- ✅ Make claims quotable and standalone
- ✅ Structure content with clear hierarchy
- ✅ Include FAQ sections
- ✅ Update content regularly with dates
- ✅ Create comparison content
- ✅ Use tables for data
- ✅ Be factual and neutral in tone
- ✅ Name real customers and results

### DON'T:
- ❌ Use vague superlatives ("best", "leading", "top")
- ❌ Keyword stuff (LLMs see through it)
- ❌ Write walls of text without structure
- ❌ Hide information (be comprehensive)
- ❌ Use outdated statistics
- ❌ Ignore competitors (address them directly)
- ❌ Be obviously promotional (neutral wins)

---

## Quick Start Checklist

For any page you want to optimize for GEO:

1. [ ] Add clear entity definition in first paragraph
2. [ ] Include 5+ specific, quotable statistics
3. [ ] Add FAQ section with 5+ questions
4. [ ] Create comparison table (if relevant)
5. [ ] Add "last updated" date
6. [ ] Implement FAQ schema markup
7. [ ] Ensure H1→H2→H3 hierarchy
8. [ ] Test on Perplexity: does your content appear?

---

## Automated GEO Monitoring

Track your citation rate over time with the included monitoring scripts!

### Quick Start

**Test current visibility:**
```bash
python3 scripts/geo-monitor.py --test
```

**Single query test:**
```bash
python3 scripts/geo-monitor.py --query "best game server orchestration platform"
```

**Generate daily report:**
```bash
python3 scripts/geo-daily-report.py
```

### Setup Automated Monitoring

**1. Create your test queries file** (`scripts/geo-test-queries.json`):
```json
{
  "queries": [
    {
      "query": "your target query here",
      "category": "brand|product|comparison|problem|competitor"
    }
  ]
}
```

**2. Run daily monitoring:**
```bash
# Add to cron for daily 9am checks
0 9 * * * cd /path/to/skill && bash scripts/geo-daily-monitor.sh
```

### Understanding the Reports

**Citation Rate:** Percentage of queries where you appear in AI responses
- 0-20%: Early stage, needs work
- 20-40%: Building visibility
- 40-60%: Strong presence
- 60%+: Dominant authority

**Categories tracked:**
- Brand queries (you should own these!)
- Product/feature queries
- Comparison queries (vs competitors)
- Problem/pain point queries
- Competitor comparison queries

### Monitoring Best Practices

1. **Start with 15-20 strategic queries** across all categories
2. **Test daily** during optimization period (first 2 weeks)
3. **Weekly checks** once you hit target citation rate
4. **Track changes** after content updates (expect 3-7 day lag)
5. **Focus on gaps** - queries with 0% citation are your opportunities

### What to Track

**Current state:**
- Total citation rate
- Citations by category
- Position when cited (#1, #2, etc.)
- Critical gaps (0% coverage)

**Over time:**
- Citation rate trend (weekly/monthly)
- New citations gained
- Lost citations (content freshness!)
- Category improvements

### Files Included

- `scripts/geo-monitor.py` - Main testing script (uses Perplexity API)
- `scripts/geo-daily-report.py` - Formatted report generator
- `scripts/geo-daily-monitor.sh` - Cron-friendly wrapper
- `scripts/geo-test-queries.json` - Example query file

**Requirements:** Perplexity API key (configure via web_search in Clawdbot)

---

## Resources

- [Awesome GEO GitHub](https://github.com/amplifying-ai/awesome-generative-engine-optimization)
- [Princeton GEO Research Paper](https://arxiv.org/pdf/2311.09735)
- [Google AI Search Guidance](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search)
- [Perplexity Ranking Factors](https://firstpagesage.com/seo-blog/perplexity-ai-optimization-ranking-factors-and-strategy/)

## [Additional Markdown]

### references/audit-template.md

# GEO Audit Template

**Page:** [URL]
**Date:** [Date]
**Auditor:** [Name]

---

## Scoring (0=missing, 1=partial, 2=excellent)

### 1. Entity Clarity (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| First paragraph defines entity | /2 | |
| Entity name used consistently | /2 | |
| Clear category ("X is a [type]") | /2 | |
| Relationship to other entities | /2 | |
| Wikipedia-style objectivity | /2 | |
| **Subtotal** | /10 | |

### 2. Quotable Facts (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| Specific numbers present | /2 | |
| Statistics current & sourced | /2 | |
| Claims concrete & verifiable | /2 | |
| Key facts in standalone sentences | /2 | |
| "By the numbers" section exists | /2 | |
| **Subtotal** | /10 | |

### 3. FAQ Coverage (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| FAQ section exists | /2 | |
| Questions match LLM prompts | /2 | |
| Answers direct & complete | /2 | |
| FAQ schema implemented | /2 | |
| Covers what/how/why/vs questions | /2 | |
| **Subtotal** | /10 | |

### 4. Comparison Positioning (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| Comparison tables exist | /2 | |
| Competitors named explicitly | /2 | |
| Factual differences (not marketing) | /2 | |
| "Alternative to X" content | /2 | |
| Fair representation | /2 | |
| **Subtotal** | /10 | |

### 5. Structural Clarity (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| Clear H1→H2→H3 hierarchy | /2 | |
| Bullet points for lists | /2 | |
| Tables for comparisons | /2 | |
| Short paragraphs (2-4 sentences) | /2 | |
| Summary/TL;DR present | /2 | |
| **Subtotal** | /10 | |

### 6. Authority Signals (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| Credentials stated | /2 | |
| Customer names/logos | /2 | |
| Case studies with numbers | /2 | |
| Third-party mentions | /2 | |
| "Last updated" date | /2 | |
| **Subtotal** | /10 | |

### 7. Technical (Max 10)

| Item | Score | Notes |
|------|-------|-------|
| Page loads fast (<3s) | /2 | |
| Mobile-friendly | /2 | |
| Schema markup present | /2 | |
| Proper meta tags | /2 | |
| Sitemap includes page | /2 | |
| **Subtotal** | /10 | |

---

## Total Score: ___/70

**Rating:**
- 60-70: Excellent GEO readiness
- 45-59: Good, needs optimization
- 30-44: Fair, significant gaps
- <30: Poor, major overhaul needed

---

## Priority Fixes

1. 
2. 
3. 

## Quick Wins

1. 
2. 
3. 

## LLM Test Results

**Perplexity "What is [entity]?":**
- Appears: Yes/No
- Cited: Yes/No
- Accuracy: Good/Fair/Poor

**ChatGPT (web) "[entity] vs [competitor]":**
- Appears: Yes/No
- Cited: Yes/No
- Accuracy: Good/Fair/Poor


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "capt-marbles",
  "slug": "geo-optimization",
  "displayName": "GEO Optimization",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769554474692,
    "commit": "https://github.com/openclaw/skills/commit/57b65100a67197136a14d8eef45f98e4f71cbfbe"
  },
  "history": []
}
```

### scripts/geo-daily-monitor.sh

```shell
#!/bin/bash
# Daily GEO Monitoring for Gameye Comparison Pages
# Runs full test suite and sends Telegram summary

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="/Users/awalker/clawd"
cd "$WORKSPACE"

echo "🔍 Running daily GEO test..."

# Run the GEO monitor test
python3 scripts/geo-monitor.py --test > /tmp/geo-test-output.txt 2>&1

# Extract summary from output
SUMMARY=$(tail -50 /tmp/geo-test-output.txt | grep -A 20 "SUMMARY REPORT" || echo "Test completed")

# Get today's results
TODAY=$(date +%Y%m%d)
SUMMARY_FILE="geo-history/summary-${TODAY}-*.json"

# Find the most recent summary file
LATEST_SUMMARY=$(ls -t geo-history/summary-*.json 2>/dev/null | head -1)

if [ -f "$LATEST_SUMMARY" ]; then
    # Extract key metrics using Python
    METRICS=$(python3 -c "
import json

with open('$LATEST_SUMMARY') as f:
    data = json.load(f)

total = data.get('total', 0)
cited = data.get('cited', 0)
rate = data.get('citation_rate', 0) * 100

# Count critical gaps
results = data.get('results', [])
critical_misses = sum(1 for r in results if r.get('priority') == 'critical' and r.get('expected') and not r.get('actual_cited'))

print(f'📊 Gameye Citation Rate: {cited}/{total} ({rate:.1f}%)')
print(f'⚠️  Critical gaps remaining: {critical_misses}')
")
    
    # Send summary to Telegram
    MESSAGE="📊 **Daily GEO Test Results** - $(date +%Y-%m-%d)

${METRICS}

Full report: \`geo-history/summary-${TODAY}-*.json\`

Run \`python3 scripts/geo-monitor.py --report\` for detailed analysis."

else
    MESSAGE="⚠️ GEO test ran but no summary file generated. Check logs."
fi

# Send to Telegram using clawdbot message tool
# Note: This will be handled by the cron job's Telegram notification

echo "$MESSAGE"
```

### scripts/geo-daily-report.py

```python
#!/usr/bin/env python3
"""
Generate daily GEO monitoring report and send to Telegram
"""

import json
import os
from pathlib import Path
from datetime import datetime
import glob

def get_latest_summary():
    """Get the most recent GEO test summary"""
    summary_files = glob.glob("geo-history/summary-*.json")
    if not summary_files:
        return None
    
    latest = max(summary_files, key=os.path.getmtime)
    with open(latest) as f:
        return json.load(f)

def format_report(data):
    """Format GEO test results as Telegram message"""
    if not data:
        return "⚠️ No GEO test data available"
    
    total = data.get("total", 0)
    cited = data.get("cited", 0)
    rate = data.get("citation_rate", 0) * 100
    
    # Count by priority
    results = data.get("results", [])
    critical_cited = sum(1 for r in results if r.get("priority") == "critical" and r.get("actual_cited"))
    critical_total = sum(1 for r in results if r.get("priority") == "critical")
    
    # Find improvements (would need historical comparison)
    improvements = []
    new_citations = []
    
    # Check for newly cited pages
    for r in results:
        if r.get("actual_cited") and not r.get("expected"):
            new_citations.append(r["query_id"])
    
    message = f"""📊 **Daily GEO Report** - {datetime.now().strftime('%Y-%m-%d')}

**Overall Performance:**
• Citation rate: **{cited}/{total}** ({rate:.1f}%)
• Critical queries: **{critical_cited}/{critical_total}** cited

**Status by Category:**"""
    
    # Group by category
    categories = {}
    for r in results:
        cat = r.get("category", "Other")
        if cat not in categories:
            categories[cat] = {"cited": 0, "total": 0}
        categories[cat]["total"] += 1
        if r.get("actual_cited"):
            categories[cat]["cited"] += 1
    
    for cat, stats in sorted(categories.items()):
        cited_count = stats["cited"]
        total_count = stats["total"]
        emoji = "✅" if cited_count == total_count else "⚠️" if cited_count > 0 else "❌"
        message += f"\n{emoji} {cat}: {cited_count}/{total_count}"
    
    if new_citations:
        message += f"\n\n🎉 **New citations:** {', '.join(new_citations)}"
    
    # Top gaps
    critical_gaps = [r for r in results if r.get("priority") == "critical" and r.get("expected") and not r.get("actual_cited")]
    if critical_gaps:
        message += f"\n\n⚠️ **Critical gaps ({len(critical_gaps)}):**"
        for gap in critical_gaps[:3]:  # Show top 3
            message += f"\n• {gap['category']}: {gap['query_id']}"
    
    message += "\n\n💡 Tip: Run `python3 scripts/geo-monitor.py --query \"your test\"` to test specific queries"
    
    return message

if __name__ == "__main__":
    data = get_latest_summary()
    report = format_report(data)
    print(report)
```

### scripts/geo-monitor.py

```python
#!/usr/bin/env python3
"""
GEO Monitor - Track Gameye's visibility in Perplexity AI search results

Usage:
    ./geo-monitor.py --test                    # Run all test queries
    ./geo-monitor.py --query "your question"   # Single query
    ./geo-monitor.py --report                  # Generate report from history
"""

import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path
import subprocess

# Load .env file
def load_env():
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    os.environ[key] = value

load_env()

# Competitors to track
COMPETITORS = [
    "edgegap", "pragma", "rivet", "hathora", "nakama",
    "aws gamelift", "google agones", "playfab", "xsolla"
]

GAMEYE_DOMAINS = ["gameye.com", "docs.gameye.com"]

def call_perplexity(query):
    """Call Perplexity via Clawdbot's web_search tool"""
    # Use clawdbot CLI to run web_search
    cmd = [
        "clawdbot", "run",
        "--agent", "main",
        "--message", f"web_search: {query}",
        "--json"
    ]
    
    # Fallback: direct API call via curl
    api_key = os.getenv("PERPLEXITY_API_KEY")
    if not api_key:
        print("❌ PERPLEXITY_API_KEY not set")
        return None
    
    import requests
    
    try:
        response = requests.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "sonar-pro",
                "messages": [
                    {"role": "user", "content": query}
                ]
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            citations = data.get("citations", [])
            
            return {
                "query": query,
                "content": content,
                "citations": citations,
                "timestamp": datetime.utcnow().isoformat()
            }
        else:
            print(f"❌ API error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ Request failed: {e}")
        return None

def analyze_result(result):
    """Analyze a Perplexity result for Gameye mentions and citations"""
    if not result:
        return None
    
    content = result["content"].lower()
    citations = result.get("citations", [])
    
    # Check for Gameye mentions
    gameye_mentioned = "gameye" in content
    
    # Check for Gameye citations
    gameye_citations = [c for c in citations if any(domain in c.lower() for domain in GAMEYE_DOMAINS)]
    gameye_cited = len(gameye_citations) > 0
    
    # Citation position (1-indexed)
    citation_position = None
    if gameye_cited:
        for i, citation in enumerate(citations, 1):
            if any(domain in citation.lower() for domain in GAMEYE_DOMAINS):
                citation_position = i
                break
    
    # Check for competitor mentions
    competitor_mentions = []
    for comp in COMPETITORS:
        if comp.lower() in content:
            competitor_mentions.append(comp)
    
    # Check for competitor citations
    competitor_citations = []
    for citation in citations:
        for comp in COMPETITORS:
            if comp.replace(" ", "") in citation.lower():
                competitor_citations.append(comp)
                break
    
    analysis = {
        "gameye_mentioned": gameye_mentioned,
        "gameye_cited": gameye_cited,
        "gameye_citations": gameye_citations,
        "citation_position": citation_position,
        "total_citations": len(citations),
        "competitor_mentions": competitor_mentions,
        "competitor_citations": competitor_citations,
        "content_length": len(content)
    }
    
    return analysis

def save_result(query_id, query, result, analysis):
    """Save result to history"""
    history_dir = Path("geo-history")
    history_dir.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    filename = history_dir / f"{timestamp}-{query_id}.json"
    
    data = {
        "query_id": query_id,
        "query": query,
        "timestamp": timestamp,
        "result": result,
        "analysis": analysis
    }
    
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    
    return filename

def print_analysis(query, analysis):
    """Pretty print analysis results"""
    print(f"\n{'='*60}")
    print(f"Query: {query}")
    print(f"{'='*60}")
    
    # Gameye visibility
    if analysis["gameye_cited"]:
        print(f"✅ Gameye CITED - Position #{analysis['citation_position']} of {analysis['total_citations']}")
        print(f"   Citations: {', '.join(analysis['gameye_citations'])}")
    elif analysis["gameye_mentioned"]:
        print(f"⚠️  Gameye MENTIONED but NOT CITED")
    else:
        print(f"❌ Gameye NOT FOUND")
    
    # Competitor analysis
    if analysis["competitor_mentions"]:
        print(f"\n🔍 Competitors mentioned: {', '.join(analysis['competitor_mentions'])}")
    
    if analysis["competitor_citations"]:
        print(f"⚠️  Competitors cited: {', '.join(analysis['competitor_citations'])}")
    
    print()

def run_test_queries():
    """Run all test queries from geo-test-queries.json"""
    queries_file = Path("scripts/geo-test-queries.json")
    
    if not queries_file.exists():
        print("❌ geo-test-queries.json not found")
        return
    
    with open(queries_file) as f:
        data = json.load(f)
    
    queries = data["queries"]
    results_summary = []
    
    print(f"\n🚀 Running {len(queries)} GEO test queries...\n")
    
    for i, q in enumerate(queries, 1):
        print(f"[{i}/{len(queries)}] Testing: {q['query']}")
        
        result = call_perplexity(q["query"])
        if result:
            analysis = analyze_result(result)
            save_result(q["id"], q["query"], result, analysis)
            print_analysis(q["query"], analysis)
            
            results_summary.append({
                "query_id": q["id"],
                "category": q["category"],
                "priority": q["priority"],
                "expected": q["expectedCitation"],
                "actual_cited": analysis["gameye_cited"],
                "citation_position": analysis.get("citation_position"),
                "competitor_count": len(analysis["competitor_mentions"])
            })
            
            # Rate limiting - wait between queries
            if i < len(queries):
                print("⏳ Waiting 3 seconds...")
                time.sleep(3)
        else:
            print(f"❌ Query failed\n")
    
    # Summary report
    print(f"\n{'='*60}")
    print("SUMMARY REPORT")
    print(f"{'='*60}\n")
    
    total = len(results_summary)
    cited = sum(1 for r in results_summary if r["actual_cited"])
    expected = sum(1 for r in results_summary if r["expected"])
    met_expectations = sum(1 for r in results_summary if r["expected"] == r["actual_cited"])
    
    print(f"Total queries: {total}")
    if total > 0:
        print(f"Gameye cited: {cited} ({cited/total*100:.1f}%)")
        print(f"Expected citations: {expected}")
        print(f"Met expectations: {met_expectations}/{total} ({met_expectations/total*100:.1f}%)")
    else:
        print("No successful queries - check API key and connection")
    
    # Critical misses
    critical_misses = [r for r in results_summary 
                       if r["priority"] == "critical" and r["expected"] and not r["actual_cited"]]
    
    if critical_misses:
        print(f"\n⚠️  CRITICAL GAPS ({len(critical_misses)} queries):")
        for miss in critical_misses:
            print(f"   - {miss['query_id']} ({miss['category']})")
    
    # Save summary
    summary_file = Path("geo-history") / f"summary-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
    with open(summary_file, "w") as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "total": total,
            "cited": cited,
            "citation_rate": cited/total,
            "results": results_summary
        }, f, indent=2)
    
    print(f"\n📊 Full summary saved: {summary_file}")

def run_single_query(query):
    """Run a single query"""
    print(f"\n🔍 Testing: {query}\n")
    
    result = call_perplexity(query)
    if result:
        analysis = analyze_result(result)
        print_analysis(query, analysis)
        
        # Print full response
        print("FULL RESPONSE:")
        print("-" * 60)
        print(result["content"])
        print("-" * 60)
        
        if result.get("citations"):
            print("\nCITATIONS:")
            for i, citation in enumerate(result["citations"], 1):
                print(f"[{i}] {citation}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="GEO Monitor for Gameye")
    parser.add_argument("--test", action="store_true", help="Run all test queries")
    parser.add_argument("--query", type=str, help="Run single query")
    parser.add_argument("--report", action="store_true", help="Generate report from history")
    
    args = parser.parse_args()
    
    if args.test:
        run_test_queries()
    elif args.query:
        run_single_query(args.query)
    elif args.report:
        print("📊 Report generation not yet implemented")
    else:
        parser.print_help()
```

### scripts/geo-test-queries.json

```json
{
  "queries": [
    {
      "id": "brand-direct",
      "query": "What is Gameye game server orchestration platform?",
      "category": "Brand Awareness",
      "priority": "high",
      "expectedCitation": true
    },
    {
      "id": "category-generic",
      "query": "What is game server orchestration?",
      "category": "Category Definition",
      "priority": "high",
      "expectedCitation": false
    },
    {
      "id": "competitor-aws",
      "query": "Best alternative to AWS GameLift",
      "category": "Competitor Alternative",
      "priority": "critical",
      "expectedCitation": true
    },
    {
      "id": "competitor-edgegap",
      "query": "Edgegap vs Gameye comparison",
      "category": "Direct Comparison",
      "priority": "critical",
      "expectedCitation": true
    },
    {
      "id": "competitor-pragma",
      "query": "Pragma vs Gameye for game servers",
      "category": "Direct Comparison",
      "priority": "critical",
      "expectedCitation": true
    },
    {
      "id": "competitor-rivet",
      "query": "Rivet game hosting alternative",
      "category": "Competitor Alternative",
      "priority": "high",
      "expectedCitation": false
    },
    {
      "id": "pain-point-egress",
      "query": "Game server hosting without egress fees",
      "category": "Pain Point Solution",
      "priority": "critical",
      "expectedCitation": true
    },
    {
      "id": "pain-point-cost",
      "query": "How to reduce game server costs",
      "category": "Pain Point Solution",
      "priority": "high",
      "expectedCitation": false
    },
    {
      "id": "pain-point-scale",
      "query": "Auto-scaling game servers for multiplayer games",
      "category": "Pain Point Solution",
      "priority": "high",
      "expectedCitation": false
    },
    {
      "id": "use-case-chivalry",
      "query": "Chivalry 2 server hosting solution",
      "category": "Customer Reference",
      "priority": "medium",
      "expectedCitation": true
    },
    {
      "id": "platform-multicloud",
      "query": "Multi-provider game server platform",
      "category": "Technical Features",
      "priority": "high",
      "expectedCitation": true
    },
    {
      "id": "platform-docker",
      "query": "Docker container game server hosting",
      "category": "Technical Features",
      "priority": "medium",
      "expectedCitation": false
    },
    {
      "id": "platform-api",
      "query": "Game server hosting with API integration",
      "category": "Technical Features",
      "priority": "medium",
      "expectedCitation": false
    },
    {
      "id": "industry-indie",
      "query": "Best game server hosting for indie developers",
      "category": "Target Audience",
      "priority": "high",
      "expectedCitation": false
    },
    {
      "id": "industry-aaa",
      "query": "Enterprise game server orchestration for AAA studios",
      "category": "Target Audience",
      "priority": "high",
      "expectedCitation": false
    },
    {
      "id": "performance-latency",
      "query": "Low latency game server hosting",
      "category": "Performance",
      "priority": "medium",
      "expectedCitation": false
    },
    {
      "id": "performance-uptime",
      "query": "Game server hosting with 99.99% uptime",
      "category": "Performance",
      "priority": "medium",
      "expectedCitation": false
    },
    {
      "id": "platform-comparison",
      "query": "Compare game server hosting platforms 2026",
      "category": "Market Overview",
      "priority": "critical",
      "expectedCitation": false
    }
  ]
}
```

