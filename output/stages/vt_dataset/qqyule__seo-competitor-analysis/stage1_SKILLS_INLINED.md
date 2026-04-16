---
name: seo-competitor-analysis
description: Perform deep SEO competitor analysis, including keyword research, backlink checking, and content strategy mapping. Use when the user wants to analyze a website's competitors or improve their own SEO ranking by studying the competition.
---

# SEO Competitor Analysis Skill

This skill automates the process of identifying and analyzing SEO competitors to inform content and ranking strategies.

## Workflow

1. **Identify Competitors**: If not provided, search for the target domain and identify top-ranking sites for similar keywords.
2. **Analyze Keywords**: Use `web_search` to find ranking keywords and search volume (if available via snippets).
3. **Content Gap Analysis**: Compare the user's content with competitors to identify missing topics.
4. **Report Generation**: Summarize findings into a structured report.

## Tools to Use

- `web_search`: To find competitors and their ranking content.
- `web_fetch`: To extract content from competitor pages for deep analysis.
- `browser`: For complex pages that require JavaScript or manual navigation patterns.

## Scripts

- `scripts/competitor_finder.py`: (Optional) Logic to automate the discovery of competitors using search APIs.

## References

- `references/seo_metrics_guide.md`: Definition of SEO terms and how to interpret them.
- `references/report_template.md`: A standard structure for the final SEO analysis report.

## [Additional Markdown]

### references/report_template.md

# SEO Competitor Analysis Report

## 1. Executive Summary
[High-level overview of findings]

## 2. Competitor Landscape
- **Main Competitors**: [List]
- **Market Positioning**: [Description]

## 3. SEO Metrics Comparison
| Competitor | Est. Traffic | Top Keywords | Domain Authority (Est) |
|------------|--------------|--------------|-------------------------|
| ...        | ...          | ...          | ...                     |

## 4. Content Gap Analysis
- **Missing Topics**: [List]
- **Opportunities**: [Actionable insights]

## 5. Recommended Actions
- [Task 1]
- [Task 2]


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qqyule",
  "slug": "seo-competitor-analysis",
  "displayName": "SEO Intelligence & Competitor Analysis Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770188636744,
    "commit": "https://github.com/clawdbot/skills/commit/d7bc9732f0c92af152019341a25de748cab1b73c"
  },
  "history": []
}
```

