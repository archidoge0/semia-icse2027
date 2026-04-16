---
name: ahrefs-mcp
description: >
  Access Ahrefs SEO data through Model Context Protocol (MCP) for comprehensive SEO analysis, keyword research, backlink analysis, site audits, and competitive intelligence. Use when users mention: (1) SEO-related queries about websites, domains, or URLs, (2) Keyword research, rankings, or search volume data, (3) Backlink analysis or link profiles, (4) Domain metrics (DR, UR, traffic), (5) Competitor analysis or site comparison, (6) Rank tracking or SERP analysis, (7) Content gap analysis, (8) Site Explorer data requests. When uncertain if a query is SEO-related, ask if Ahrefs should be used.
---

# Ahrefs MCP

Access real-time Ahrefs SEO data directly through Model Context Protocol to analyze websites, research keywords, track rankings, and make data-driven SEO decisions.

## First-Time Setup

If this is your first time using Ahrefs MCP, read [references/setup.md](references/setup.md) for complete connection instructions. You'll need:
- An Ahrefs account (Lite plan or higher)
- To connect via the remote MCP server URL: `https://api.ahrefs.com/mcp/mcp`

After setup, return here for usage guidance.

## Core Capabilities

Ahrefs MCP provides access to:

1. **Site Explorer** - Domain metrics, backlinks, organic traffic, referring domains
2. **Keywords Explorer** - Search volume, keyword difficulty, SERP analysis, related keywords
3. **Rank Tracker** - Position tracking, visibility metrics, competitor rankings
4. **Site Audit** - Technical SEO issues, crawl data, site health
5. **Content Explorer** - Top performing content, content gaps

For detailed capability reference, see [references/capabilities.md](references/capabilities.md).

## Usage Workflow

### 1. Understand the Request

Identify what SEO data is needed:
- **Domain/URL analysis** → Site Explorer
- **Keyword data** → Keywords Explorer
- **Position tracking** → Rank Tracker
- **Technical SEO** → Site Audit
- **Content ideas** → Content Explorer

### 2. Query Ahrefs

Use natural language to request data. Examples:

```
"Get backlink profile for example.com"
"What's the search volume for 'best running shoes'?"
"Show me keyword difficulty scores for this list: [keywords]"
"Analyze competitor domains for example.com"
"Get current rankings from rank tracker project 'My Website'"
```

### 3. Analyze and Present

- Present data in clear, actionable formats
- Highlight key insights and opportunities
- Suggest next steps based on findings
- Cross-reference multiple data points when relevant

## Common Workflows

### Keyword Research + Cross-Reference

1. User provides keyword list
2. Query Ahrefs for each keyword's metrics (volume, difficulty, CPC)
3. Present consolidated analysis
4. Help prioritize based on criteria (difficulty vs. volume, intent, etc.)

See [references/workflows.md](references/workflows.md) for detailed workflow patterns.

### Competitive Analysis

1. Identify target domain and competitors
2. Compare domain metrics (DR, organic traffic, referring domains)
3. Analyze top organic keywords
4. Identify content gaps
5. Recommend opportunities

### Site Audit Review

1. Access site audit data for domain
2. Identify critical issues by severity
3. Prioritize fixes by impact
4. Provide technical recommendations

## When Ahrefs Connection is Missing

If the MCP connection is not configured:
1. Provide setup instructions from [references/setup.md](references/setup.md)
2. Share the connection URL: `https://api.ahrefs.com/mcp/mcp`
3. Guide through the authorization process
4. Test connection before proceeding

## API Limits Awareness

- Each plan has row limits per request and monthly API unit caps
- Track usage in Account settings → Limits and usage
- Enterprise users can purchase additional units
- Design efficient queries to conserve units

## Best Practices

- **Be specific**: Include target domain, date ranges, or specific metrics needed
- **Batch requests**: When analyzing multiple keywords/domains, request data efficiently
- **Context matters**: Cross-reference data points for deeper insights
- **Actionable output**: Always provide recommendations, not just raw data
- **Verify before expensive queries**: Confirm the scope before running large dataset requests

## [Additional Markdown]

### references/capabilities.md

# Ahrefs MCP Capabilities Reference

Comprehensive guide to data available through Ahrefs MCP.

## Table of Contents

1. [Site Explorer](#site-explorer)
2. [Keywords Explorer](#keywords-explorer)
3. [Rank Tracker](#rank-tracker)
4. [Site Audit](#site-audit)
5. [Content Explorer](#content-explorer)

---

## Site Explorer

Analyze any website or URL's backlink profile, organic traffic, and overall SEO health.

### Domain-Level Metrics

**Available data:**
- Domain Rating (DR) - Domain authority score (0-100)
- URL Rating (UR) - Individual page authority
- Ahrefs Rank - Global ranking position
- Referring domains - Total unique domains linking
- Backlinks - Total backlink count
- Dofollow backlinks - Links passing PageRank
- Organic traffic - Estimated monthly visitors from search
- Organic keywords - Number of ranking keywords
- Traffic value - Estimated value of organic traffic

**Example queries:**
```
"Get domain metrics for example.com"
"Compare DR and organic traffic for example.com and competitor.com"
"What's the Ahrefs Rank of mysite.com?"
```

### Backlink Analysis

**Available data:**
- Backlink list with source URLs
- Anchor text distribution
- Link types (dofollow, nofollow, ugc, sponsored)
- Referring pages
- Link attributes and context
- First seen / last checked dates
- Traffic and DR of linking domains

**Example queries:**
```
"Show me top backlinks for example.com"
"Get anchor text distribution for mysite.com"
"Find all nofollow links pointing to example.com"
```

### Organic Search Performance

**Available data:**
- Top organic keywords
- Keyword positions and URLs
- Search volume and traffic estimates
- Position history and changes
- SERP features won
- Organic competitors

**Example queries:**
```
"What are the top 50 organic keywords for example.com?"
"Show me keywords where mysite.com ranks in top 10"
"Which pages get the most organic traffic on example.com?"
```

### Referring Domains

**Available data:**
- List of all referring domains
- Domain Rating of each referrer
- Number of backlinks from each domain
- Dofollow vs nofollow status
- First/last seen dates
- Link types and contexts

**Example queries:**
```
"List all referring domains for example.com with DR > 50"
"How many unique domains link to mysite.com?"
"Show new referring domains in the last 30 days"
```

### Pages Analysis

**Available data:**
- Top pages by organic traffic
- Best by links
- URL Rating distribution
- Individual page backlink profiles
- Ranking keywords per page

**Example queries:**
```
"What are the top 20 pages by organic traffic on example.com?"
"Show me the most linked-to pages on mysite.com"
"Get backlinks for specific URL: example.com/blog/post"
```

---

## Keywords Explorer

Research keywords, analyze search volumes, and understand SERP landscapes.

### Keyword Metrics

**Available data:**
- Search volume (monthly)
- Keyword Difficulty (KD) - Ranking difficulty score (0-100)
- Cost Per Click (CPC) - Paid search value
- Traffic potential - Estimated traffic for #1 position
- Return rate - How often users search again
- Clicks - Average clicks per search
- Parent topic - Broader topic grouping
- SERP features present

**Example queries:**
```
"Get search volume and KD for 'best running shoes'"
"Show me metrics for these keywords: [list]"
"What's the traffic potential for 'seo tools'?"
```

### Keyword Ideas

**Available data:**
- Related keywords
- Questions containing keyword
- Also rank for (keywords top-ranking pages also rank for)
- Search suggestions
- Newly discovered keywords

**Example queries:**
```
"Give me 100 related keywords for 'digital marketing'"
"What questions do people ask about 'keto diet'?"
"Find keywords related to 'project management software'"
```

### SERP Analysis

**Available data:**
- Current top 100 ranking pages
- Domain Rating of ranking domains
- URL Rating of ranking pages
- Estimated traffic to each result
- Backlinks to ranking pages
- SERP features (featured snippets, PAA, etc.)

**Example queries:**
```
"Show me the SERP for 'best laptops 2024'"
"What's the average DR of pages ranking for 'seo agency'?"
"Which SERP features appear for 'how to lose weight'?"
```

### Keyword Difficulty Analysis

**Available data:**
- Detailed KD breakdown
- Referring domains needed to rank
- Backlink profile strength required
- Ranking page analysis

**Example queries:**
```
"Is 'best vpn' a competitive keyword?"
"How hard is it to rank for 'workout routines'?"
"Compare keyword difficulty across this list: [keywords]"
```

---

## Rank Tracker

Monitor keyword positions and track ranking changes over time.

### Position Tracking

**Available data (from existing rank tracker projects):**
- Current positions for tracked keywords
- Position changes (daily, weekly, monthly)
- Visibility score
- Average position
- Position distribution
- SERP feature tracking
- Competitor positions

**Example queries:**
```
"Show me current rankings for project 'Main Website'"
"What keywords moved in the last 7 days?"
"Get visibility score for my rank tracker project"
```

### Ranking Changes

**Available data:**
- Position gains and losses
- Keywords entering/leaving top 10, 20, 50, 100
- New ranking keywords
- Lost rankings
- Position volatility

**Example queries:**
```
"Which keywords gained positions this week?"
"Show me keywords that dropped out of top 10"
"What's my biggest ranking improvement this month?"
```

### Competitor Tracking

**Available data:**
- Competitor positions for same keywords
- Comparative visibility
- Position gaps
- Competitor movement

**Example queries:**
```
"Compare my rankings to competitor.com"
"Where do competitors rank better than me?"
"Show me visibility comparison across tracked competitors"
```

**Note:** Rank tracker data is based on projects you've already configured in your Ahrefs account. You cannot create new tracking projects via MCP—set those up in the Ahrefs web interface first.

---

## Site Audit

Technical SEO analysis and site health monitoring.

### Site Health Score

**Available data:**
- Overall health score
- Critical issues count
- Warnings and notices
- Crawl statistics
- Issue trends over time

**Example queries:**
```
"What's the site health score for mysite.com?"
"How many critical issues are on example.com?"
"Show me site audit summary for mysite.com"
```

### Issue Breakdown

**Available data:**
- Issues by category (crawl, performance, content, security, etc.)
- Severity classification (critical, warning, notice)
- Affected pages per issue
- Priority recommendations
- Issue descriptions and fix guidance

**Example queries:**
```
"List all critical issues from site audit"
"Show me duplicate content issues"
"What are the top 10 priority fixes for mysite.com?"
```

### Crawl Data

**Available data:**
- Total pages crawled
- Crawlable vs non-crawlable pages
- Redirect chains
- Broken links (404s, 5xx errors)
- Response codes distribution

**Example queries:**
```
"How many pages were crawled in last audit?"
"Show me all 404 errors on mysite.com"
"List redirect chains found in audit"
```

### Page Performance

**Available data:**
- Page load times
- Resource sizes
- Performance issues
- HTML/CSS/JS errors

**Example queries:**
```
"Which pages have slow load times?"
"Show me all pages over 5MB"
"Find JavaScript errors in site audit"
```

**Note:** Site audit data requires you to have an active audit project set up in Ahrefs. Create projects through the Ahrefs web interface.

---

## Content Explorer

Discover top-performing content and identify content opportunities.

### Content Search

**Available data:**
- Articles matching search query
- Social shares (Facebook, Twitter, Pinterest, Reddit)
- Referring domains to content
- Organic traffic estimates
- Domain Rating of publishing site
- Published dates
- Content length

**Example queries:**
```
"Find top content about 'artificial intelligence' with 50+ referring domains"
"Show me popular articles on 'productivity tips'"
"What content about 'web design' has the most shares?"
```

### Content Analysis

**Available data:**
- Top shared content in a niche
- Content published by domain
- Trending topics
- Content gaps (topics competitors cover but you don't)

**Example queries:**
```
"What content does competitor.com publish that ranks well?"
"Find content gaps between mysite.com and competitor.com"
"Show me trending topics in 'digital marketing' this month"
```

### Outreach Opportunities

**Available data:**
- Authors and publishers
- Contact information (when available)
- Domain authority of publishers
- Historical publication patterns

**Example queries:**
```
"Find websites that published about 'sustainability' recently"
"Who are the top publishers in the 'fitness' niche?"
```

---

## Data Freshness and Updates

- Most metrics update daily (backlinks, keywords, rankings)
- Some data updates weekly (site audits, crawl data)
- Rank tracker updates depend on project settings
- Real-time SERP data available on-demand

## API Efficiency Tips

- Request only needed columns/fields
- Use date ranges to limit historical data
- Batch similar queries together
- Cache results when appropriate
- Be mindful of row limits per plan tier

### references/setup.md

# Ahrefs MCP Setup Guide

Complete instructions for connecting Ahrefs to AI tools via Model Context Protocol.

## Prerequisites

- Ahrefs account with **Lite plan or higher** (required for remote MCP)
- OR Enterprise account with APIv3 access (for local MCP server)

## Connection URL

Use the **Streamable HTTP** endpoint (recommended):
```
https://api.ahrefs.com/mcp/mcp
```

Legacy SSE endpoint (deprecated in many tools):
```
https://api.ahrefs.com/mcp/mcpSse
```

## Platform-Specific Setup

### Claude Desktop / Web

1. Open Claude settings
2. Navigate to MCP integrations
3. Add new MCP server
4. Enter connection URL: `https://api.ahrefs.com/mcp/mcp`
5. Authorize when prompted
6. Grant permissions to your Ahrefs account

**Detailed guide:** https://docs.ahrefs.com/docs/mcp/reference/claude-desktop-web

### Claude Mobile

1. Open Claude mobile app
2. Go to Settings → Integrations
3. Add MCP server
4. Enter URL: `https://api.ahrefs.com/mcp/mcp`
5. Complete authorization flow

**Detailed guide:** https://docs.ahrefs.com/docs/mcp/reference/claude-mobile

### ChatGPT Web

1. Open ChatGPT settings
2. Navigate to Integrations or Plugins
3. Add custom MCP connection
4. Enter URL: `https://api.ahrefs.com/mcp/mcp`
5. Authenticate with Ahrefs

**Detailed guide:** https://docs.ahrefs.com/docs/mcp/reference/chatgpt-web

### Other MCP-Compatible Tools

Most MCP-compatible AI clients support the remote server connection. Steps typically:
1. Find MCP/integrations settings
2. Add remote server
3. Use URL: `https://api.ahrefs.com/mcp/mcp`
4. Complete OAuth authorization

## Authorization Process

When connecting, you'll see an authorization consent screen:
1. Review requested permissions
2. Approve the connection
3. An API key will be generated automatically (tagged with `MCP` scope)
4. Connection syncs across all your devices

## Verifying Connection

After setup:
1. Check Account settings → API keys in Ahrefs
2. Verify the MCP connection appears with active status
3. Test with a simple query: "Get domain rating for ahrefs.com"

## Managing Connections

### View Active Connections

Go to: https://app.ahrefs.com/account/api-keys

All MCP connections appear with `MCP` scope tag.

### Set Usage Limits

Workspace admins can set monthly API unit limits per key to prevent over-usage:
1. Navigate to API keys report
2. Select MCP connection
3. Set unit limit

### Revoke Connection

To disconnect:
1. Go to API keys report
2. Find the MCP connection
3. Revoke or delete the key

## API Limits and Usage

### Plan Limits

Each plan includes:
- Maximum rows per request
- Monthly API unit allowance

Higher tiers = more units and higher row limits.

### Tracking Usage

Monitor consumption at:
**Account settings → Limits and usage**
https://app.ahrefs.com/account/limits-and-usage/web

### Unit Consumption

API calls consume units from your monthly allowance based on:
- Request type
- Data volume
- Endpoint used

See full pricing guide: https://docs.ahrefs.com/docs/api/reference/limits-consumption

### Enterprise Add-ons

Enterprise customers can purchase additional API unit packages if needed.

## Local MCP Server (Enterprise Only)

If you have Enterprise account with APIv3 access:

1. Clone the repository:
   ```bash
   git clone https://github.com/ahrefs/ahrefs-mcp-server
   ```

2. Follow installation instructions in the repo

3. Configure with your APIv3 credentials

4. Run locally instead of using remote server

**GitHub repository:** https://github.com/ahrefs/ahrefs-mcp-server

## Troubleshooting

### Connection Fails

- Verify you have Lite plan or higher
- Check the URL is exactly: `https://api.ahrefs.com/mcp/mcp`
- Try the legacy SSE endpoint if Streamable HTTP fails
- Ensure your AI tool supports MCP protocol

### Authorization Issues

- Confirm you're logged into Ahrefs
- Check API keys report for active connection
- Revoke and reconnect if needed
- Verify workspace permissions (if using team account)

### API Limit Errors

- Check current usage in Limits and usage
- Wait for monthly reset
- Optimize queries to use fewer units
- Consider upgrading plan or purchasing add-ons (Enterprise)

### Can't Find MCP Settings

Not all AI tools support MCP yet. Verify your tool's documentation for MCP support.

## Terms of Use

- The external MCP server is for **AI client use only** (ChatGPT, Claude, etc.)
- Do NOT use via custom scripts, bridges, or standalone HTTP clients
- For programmatic API access, use the official Ahrefs API: https://docs.ahrefs.com/docs/api/reference/introduction

## Additional Resources

- Full MCP documentation: https://docs.ahrefs.com/docs/mcp/reference/introduction
- Use cases and prompts: https://ahrefs.com/blog/mcp-use-cases/
- API documentation: https://docs.ahrefs.com/docs/api/reference/introduction
- Ahrefs pricing: https://ahrefs.com/pricing

### references/workflows.md

# Ahrefs MCP Workflow Patterns

Common workflows and best practices for using Ahrefs data effectively.

## Table of Contents

1. [Keyword Research Workflows](#keyword-research-workflows)
2. [Competitive Analysis](#competitive-analysis)
3. [Content Strategy](#content-strategy)
4. [Link Building](#link-building)
5. [Technical SEO Audits](#technical-seo-audits)
6. [Rank Monitoring](#rank-monitoring)

---

## Keyword Research Workflows

### Basic Keyword Research

**Goal:** Find valuable keywords to target

**Steps:**
1. Get seed keyword metrics (volume, KD, traffic potential)
2. Expand with related keywords and questions
3. Filter by criteria (volume > X, KD < Y)
4. Analyze SERP to understand competition
5. Prioritize based on goals

**Example flow:**
```
User: "Research keywords for 'eco-friendly water bottles'"

1. Query: "Get metrics for 'eco-friendly water bottles'"
   → Volume: 5,400 | KD: 42 | CPC: $1.20

2. Query: "Give me 50 related keywords"
   → Returns: "sustainable water bottles", "reusable bottles", etc.

3. Query: "Get volume and KD for this list: [related keywords]"
   → Returns full metrics table

4. Analyze and present:
   - High volume, low-medium KD opportunities
   - Question keywords for blog content
   - Commercial keywords for product pages

5. Recommend: "Target 'reusable water bottles' (8,900 vol, KD 38) as primary..."
```

### Keyword List Cross-Reference

**Goal:** Analyze existing keyword list with Ahrefs data

**Steps:**
1. Receive keyword list from user
2. Batch query metrics for all keywords
3. Consolidate into table with key metrics
4. Sort by priority criteria
5. Segment by intent or topic clusters
6. Provide recommendations

**Example flow:**
```
User: "Here's my keyword list: [50 keywords]. Help me prioritize."

1. Query Ahrefs for all keywords (batched efficiently)
2. Build comparison table:
   Keyword | Volume | KD | Traffic Potential | CPC
   --------|--------|----|--------------------|----

3. Segment by priority:
   - Quick Wins: High volume, low KD (< 30)
   - Long-term: High potential, high KD (50+)
   - Quick Content: Questions and long-tail

4. Present analysis with specific recommendations
```

### Gap Analysis

**Goal:** Find keywords competitors rank for but you don't

**Steps:**
1. Identify competitor domains
2. Get their top organic keywords
3. Check which ones you don't rank for
4. Filter by relevance and difficulty
5. Prioritize opportunities

**Example flow:**
```
User: "Find keyword gaps between mysite.com and competitor.com"

1. Query: "Get top 500 organic keywords for competitor.com"
2. Query: "Get organic keywords for mysite.com"
3. Identify gaps (keywords in competitor list but not yours)
4. Filter by volume and KD
5. Present top opportunities with:
   - Why competitor ranks (page type, content angle)
   - Estimated traffic value
   - Difficulty assessment
```

---

## Competitive Analysis

### Domain Comparison

**Goal:** Understand competitive landscape

**Steps:**
1. Collect competitor domains
2. Compare key metrics (DR, organic traffic, keywords)
3. Analyze backlink profiles
4. Identify strengths and weaknesses
5. Find opportunities

**Example flow:**
```
User: "Compare mysite.com against 3 competitors"

1. Query domain metrics for all:
   - Domain Rating
   - Organic traffic
   - Organic keywords
   - Referring domains

2. Query top keywords for each:
   - Overlap analysis
   - Unique keyword opportunities

3. Query backlink profiles:
   - Total backlinks
   - Quality of referring domains
   - Common link sources

4. Present competitive positioning:
   - Where you lead
   - Where you lag
   - Specific gaps to address
```

### Competitor Content Analysis

**Goal:** Understand what content drives competitor success

**Steps:**
1. Get competitor's top pages by traffic
2. Analyze keywords each page ranks for
3. Identify content types and topics
4. Find content gaps
5. Recommend content strategy

**Example flow:**
```
User: "What content works for competitor.com?"

1. Query: "Top 50 pages by organic traffic for competitor.com"
2. For each top page, get ranking keywords
3. Categorize content:
   - Blog posts vs landing pages
   - Topic themes
   - Content depth
4. Cross-reference with your content
5. Recommend: "Competitor has 10 comprehensive guides on X topic. You have none. Opportunity to create..."
```

---

## Content Strategy

### Content Opportunity Finder

**Goal:** Identify topics with high potential

**Steps:**
1. Research topic with Keywords Explorer
2. Analyze top-ranking content
3. Check content gaps
4. Evaluate feasibility (KD, existing authority)
5. Create content brief

**Example flow:**
```
User: "Find content opportunities in 'home fitness' niche"

1. Query: "Related keywords for 'home fitness'"
2. Filter by traffic potential and reasonable KD
3. For promising keywords, analyze SERP:
   - Content format (listicle, guide, comparison)
   - Average content length
   - Backlink requirements
4. Use Content Explorer: "Popular content about 'home fitness'"
5. Present opportunities with:
   - Target keyword
   - Content angle based on SERP
   - Estimated traffic
   - Difficulty assessment
```

### Content Refresh Prioritization

**Goal:** Identify which existing content to update

**Steps:**
1. Get your top pages by traffic
2. Check for position changes (declining keywords)
3. Analyze SERP for those keywords
4. Identify outdated elements
5. Prioritize updates by impact

**Example flow:**
```
User: "Which content should I refresh first?"

1. Query: "Top 100 pages on mysite.com by organic traffic"
2. Query rank tracker: "Keywords with position declines"
3. Match declining keywords to pages
4. For each page, analyze current SERP:
   - Are competitors more up-to-date?
   - New SERP features?
   - Content expectations changed?
5. Prioritize by:
   - Traffic at risk (high volume keywords declining)
   - Easy wins (minor updates needed)
   - Strategic importance
```

---

## Link Building

### Link Opportunity Discovery

**Goal:** Find domains likely to link to you

**Steps:**
1. Analyze competitor backlinks
2. Filter for quality and relevance
3. Identify patterns (directories, resources, guest posts)
4. Check if they link to multiple competitors
5. Create outreach list

**Example flow:**
```
User: "Find link building opportunities for mysite.com"

1. Query: "Referring domains to competitor1.com, competitor2.com, competitor3.com"
2. Find domains linking to multiple competitors but not you
3. Filter by:
   - Domain Rating > threshold
   - Relevant niche
   - Link type (editorial vs directory)
4. Categorize opportunities:
   - Resource pages
   - Guest post opportunities
   - Broken link replacement
   - Unlinked mentions
5. Provide outreach list with context
```

### Broken Link Building

**Goal:** Find and replace broken backlinks

**Steps:**
1. Analyze competitor's broken backlinks
2. Identify relevant opportunities
3. Create superior replacement content
4. Prepare outreach strategy

**Example flow:**
```
User: "Find broken link opportunities in [niche]"

1. Query: "Get backlinks with 404 status to competitor.com"
2. Analyze linking pages:
   - Still active?
   - Contextually relevant?
   - Domain quality
3. Identify patterns of broken content
4. Recommend: "23 sites link to competitor's deleted guide on X. Create comprehensive guide and reach out to those sites."
```

---

## Technical SEO Audits

### Prioritized Issue Resolution

**Goal:** Fix technical issues by impact

**Steps:**
1. Run/access site audit data
2. Categorize issues by severity and impact
3. Estimate affected traffic
4. Create fix priority list
5. Provide implementation guidance

**Example flow:**
```
User: "Help me fix technical SEO issues on mysite.com"

1. Query: "Get site audit summary and critical issues"
2. For each critical issue:
   - Affected URLs
   - Potential traffic impact
   - Fix complexity
3. Prioritize:
   - High impact, easy fix (do first)
   - High impact, complex (plan carefully)
   - Low impact (backlog)
4. Create actionable fix list with:
   - Issue description
   - Why it matters
   - How to fix
   - Verification steps
```

### Crawl Issue Analysis

**Goal:** Understand and resolve crawl problems

**Steps:**
1. Review crawl statistics
2. Identify crawl bottlenecks
3. Analyze redirect chains and loops
4. Check for orphan pages
5. Optimize crawl budget

**Example flow:**
```
User: "Why isn't Google crawling all my pages?"

1. Query: "Crawl data for mysite.com"
2. Analyze:
   - Pages crawled vs total pages
   - Crawl errors by type
   - Redirect chains
   - Blocked resources
3. Identify bottlenecks:
   - Excessive redirects slowing crawl
   - Broken internal links
   - Robots.txt issues
4. Recommend fixes prioritized by impact
```

---

## Rank Monitoring

### Position Change Analysis

**Goal:** Understand ranking movements

**Steps:**
1. Query rank tracker for recent changes
2. Correlate changes with events (updates, changes, competitors)
3. Analyze SERP for changed keywords
4. Identify patterns
5. Recommend actions

**Example flow:**
```
User: "Why did my rankings drop last week?"

1. Query: "Keywords with position changes in last 7 days"
2. Identify patterns:
   - Specific pages affected?
   - Related keywords or isolated?
   - Algorithm update timeline correlation?
3. For dropped keywords, analyze current SERP:
   - What changed in top results?
   - New competitors?
   - SERP features now present?
4. Recommend:
   - Content updates
   - Technical fixes
   - Wait-and-see if temporary fluctuation
```

### Visibility Tracking

**Goal:** Monitor overall search presence

**Steps:**
1. Track visibility score over time
2. Segment by keyword groups (brand, category, long-tail)
3. Compare to competitors
4. Identify trends
5. Set alerts for significant changes

**Example flow:**
```
User: "Track our search visibility for product keywords"

1. Query: "Visibility score for rank tracker project 'Products'"
2. Query: "Position distribution (top 3, 4-10, 11-20, etc.)"
3. Compare to previous periods
4. Break down by:
   - Keyword groups
   - Landing pages
   - Search intent
5. Report trends and recommend focus areas
```

---

## Best Practices Across Workflows

### Efficient Data Usage

- Query only necessary data fields
- Use date ranges to limit results
- Batch similar requests
- Cache results when appropriate
- Consider API unit costs for large datasets

### Analysis Quality

- Cross-reference multiple data points
- Consider context (seasonality, industry trends)
- Verify surprising findings
- Provide confidence levels
- Note data limitations

### Actionable Output

- Always include recommendations, not just data
- Prioritize by impact and feasibility
- Provide next steps
- Set expectations on difficulty/timeline
- Offer alternatives when needed

### User Communication

- Confirm scope before expensive queries
- Explain what data you're retrieving and why
- Present findings clearly (tables, summaries, bullet points)
- Ask clarifying questions when needed
- Suggest follow-up analyses


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonathan-sokol",
  "slug": "ahrefs-mcp",
  "displayName": "Ahrefs MCP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771087296008,
    "commit": "https://github.com/openclaw/skills/commit/800457966ad811a2116eb49c8bdd2e9126c24ae2"
  },
  "history": []
}
```

