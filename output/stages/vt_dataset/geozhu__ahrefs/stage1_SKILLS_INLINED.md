---
name: ahrefs
description: Complete Ahrefs API integration for SEO analysis. Covers Site Explorer (domains, backlinks, rankings), Keywords Explorer (search volume, difficulty, SERP analysis), Rank Tracker (position monitoring), Site Audit (technical SEO), SERP Overview, Batch Analysis, and Brand Radar. Use for any SEO-related queries including keyword research, backlink analysis, competitor intelligence, technical audits, and rank tracking.
version: 1.2.0
---

# Ahrefs SEO Analysis

Query and analyze SEO data using the Ahrefs API for backlinks, keywords, rankings, and competitive intelligence.

## Prerequisites

### API Access
You need an Ahrefs subscription with API access:
- **Lite**: Basic metrics, limited filtering
- **Standard**: More endpoints, some filtering
- **Advanced**: Advanced filtering, more data
- **Enterprise**: Full API access, advanced filtering, high rate limits

### Setup

1. **Get your API token** from [Ahrefs Account Settings](https://ahrefs.com/api)

2. **Configure in OpenClaw**:
   Add to `~/.openclaw/workspace/.env`:
   ```bash
   AHREFS_API_TOKEN=your_api_token_here
   AHREFS_API_PLAN=enterprise  # Options: lite, standard, advanced, enterprise
   ```

3. **Verify setup**:
   ```bash
   grep AHREFS ~/.openclaw/workspace/.env
   ```

## Plan-Specific Features

### All Plans
- Domain Rating & Ahrefs Rank
- Basic backlinks stats (total counts)
- Organic keywords count
- Organic traffic estimates
- Top pages by traffic

### Standard & Above
- Organic keywords with positions (all positions)
- Keywords in positions 1-3 (via `org_keywords_1_3` metric)
- Referring domains list (basic)

### Advanced & Enterprise
- **Advanced filtering**: Filter keywords by position (1-10 for first page)
- **Geographic filtering**: Filter backlinks by country/TLD (e.g., `.au` domains)
- **Detailed keyword data**: Access to `best_position`, `sum_traffic`, `volume`
- **Detailed backlink data**: Full backlinks list with filtering
- **Higher rate limits**: Fetch larger datasets (5000+ records)

## Core Capabilities

### Site Explorer (Domain Analysis)
Get comprehensive SEO metrics for any domain:
- Domain Rating (DR) & URL Rating (UR)
- Organic traffic estimates
- Referring domains & backlinks
- Organic keywords & rankings
- Top pages by traffic
- Historical data & trends
- **[Advanced/Enterprise]** Filter by country/TLD
- **[Advanced/Enterprise]** Position-based filtering (first page only)

### Keywords Explorer (Keyword Research)
Discover and analyze keywords:
- Search volume (global & country-specific)
- Keyword difficulty (KD) score
- Cost per click (CPC) estimates
- SERP analysis & features
- Related keywords & questions
- Keyword ideas & suggestions
- Parent topic analysis
- Traffic potential estimates

### Rank Tracker (Position Monitoring)
Track keyword rankings over time:
- Position tracking & visibility
- Competitor rankings comparison
- SERP feature tracking
- Historical position data
- Share of voice metrics
- **Note:** Requires pre-configured projects in Ahrefs

### Site Audit (Technical SEO)
Identify technical SEO issues:
- Crawl data & site health scores
- On-page issues by severity
- Internal link analysis
- Page performance metrics
- Mobile usability issues
- **Note:** Requires pre-configured projects in Ahrefs

### SERP Overview (Search Results)
Analyze search engine results:
- Top 100 organic results for any keyword
- SERP features present
- Domain metrics for ranking pages
- Keyword difficulty breakdown
- Click-through rate estimates

### Batch Analysis (Bulk Processing)
Process multiple targets efficiently:
- Analyze up to 100 domains/URLs per request
- Bulk keyword metrics
- Batch backlink data
- Cost-effective for large datasets

### Brand Radar (Brand Monitoring)
Track brand performance:
- Brand mention metrics
- Share of voice
- Competitor brand comparison
- Sentiment analysis preparation

### Competitor Analysis
Compare domains and identify opportunities:
- Side-by-side domain comparison
- Content gap analysis
- Keyword overlaps & differences
- Backlink gap analysis
- Traffic comparison
- **[Advanced/Enterprise]** Filtered comparisons (first page keywords, local backlinks)

## API Structure

Ahrefs API base URL: `https://api.ahrefs.com/v3/site-explorer/`

### Authentication
All requests require the API token in the header:
```
Authorization: Bearer {AHREFS_API_TOKEN}
```

**Important:** Use `AHREFS_API_TOKEN`, NOT `AHREFS_MCP_TOKEN`.

### Required Parameters
All API calls require:
- `date`: Current date in format `YYYY-MM-DD`
- `target`: Domain (e.g., `example.com`)

### Common Endpoints

For detailed endpoint documentation and parameters, see [references/api-endpoints.md](references/api-endpoints.md).

## API Unit Management

### Understanding API Units
- Each API request consumes units from your monthly allowance
- Cost depends on rows returned (minimum 50 units per request)
- Enterprise plans include units; additional units can be purchased
- Track usage at: https://app.ahrefs.com/account/limits-and-usage/web

### Cost Optimization Tips
1. **Limit rows returned**: Use `limit` parameter to reduce cost
2. **Select specific columns**: Use `select` parameter for only needed fields
3. **Batch requests**: Process multiple targets in one call (up to 100)
4. **Cache results**: Store frequently accessed data locally
5. **Use date ranges**: Limit historical data when not needed

### Rate Limits
- **60 requests per minute** (default)
- HTTP 429 returned if limit exceeded
- Implement exponential backoff for retries

## Usage Examples

### Site Explorer - Get Backlinks & Referring Domains
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "metrics": {
    "live": 4545,
    "all_time": 25318,
    "live_refdomains": 718,
    "all_time_refdomains": 3272
  }
}
```

### Get Organic Keywords & Traffic
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/metrics?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "metrics": {
    "org_keywords": 6925,
    "org_traffic": 38702,
    "org_keywords_1_3": 1560,
    "org_cost": 2372016
  }
}
```

### Get Domain Rating
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "domain_rating": {
    "domain_rating": 43.0,
    "ahrefs_rank": 1189155
  }
}
```

### Get Top Pages
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/top-pages?date=$DATE&target=example.com&limit=10&select=url,sum_traffic" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Keywords Explorer - Keyword Research
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "keyword": "seo tools",
  "volume": 14000,
  "keyword_difficulty": 75,
  "cpc": 25.50,
  "serp_features": ["featured_snippet", "people_also_ask"],
  "traffic_potential": 18500
}
```

### Keywords Explorer - Related Keywords
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/related-keywords?keyword=seo+tools&country=us&limit=50" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### SERP Overview - Analyze Search Results
```bash
curl -X GET "https://api.ahrefs.com/v3/serp-overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns top 100 organic results with domain metrics.

### Rank Tracker - Get Project Rankings
**Note:** Requires pre-configured project in Ahrefs web interface.

```bash
curl -X GET "https://api.ahrefs.com/v3/rank-tracker/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Site Audit - Get Project Issues
**Note:** Requires pre-configured project in Ahrefs web interface.

```bash
curl -X GET "https://api.ahrefs.com/v3/site-audit/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Batch Analysis - Multiple Domains
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/metrics" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["example.com", "competitor1.com", "competitor2.com"],
    "date": "2026-02-18"
  }'
```

Returns metrics for all domains in one request.

## Common Workflows

### Keyword Research Workflow
1. Get keyword overview (volume, difficulty, CPC)
2. Fetch related keywords and questions
3. Analyze SERP for top-ranking content
4. Identify keyword difficulty and traffic potential
5. Export prioritized keyword list

### Competitive Analysis Workflow
1. Compare domain metrics (DR, traffic, keywords)
2. Analyze competitor backlink profiles
3. Identify content gaps
4. Find keywords competitors rank for but you don't
5. Discover backlink opportunities

### Technical SEO Audit Workflow
**Requires Site Audit project**
1. Fetch site health overview
2. Identify critical issues by severity
3. Analyze internal linking structure
4. Review page performance metrics
5. Generate prioritized fix list

### Content Strategy Workflow
1. Research target keywords (Keywords Explorer)
2. Analyze top-ranking content (SERP Overview)
3. Identify content gaps vs competitors
4. Plan content based on traffic potential
5. Track rankings over time (Rank Tracker)

### Batch Domain Analysis Workflow
1. Compile list of target domains
2. Make batch API request (up to 100 domains)
3. Compare metrics across all domains
4. Identify patterns and opportunities
5. Export comparative analysis

## Best Practices

1. **Rate Limits**: Respect API rate limits (60 req/min default)
2. **API Units**: Monitor usage and optimize queries (limit rows, select columns)
3. **Caching**: Cache responses for frequently accessed data
4. **Pagination**: Use `limit` and `offset` parameters for large datasets
5. **Batch Requests**: Use batch endpoints when analyzing multiple targets
6. **Error Handling**: Check for 401 (auth), 429 (rate limit), 404 (not found)
7. **Project Requirements**: Rank Tracker and Site Audit require pre-configured projects

## Environment Variables

Load the token from the workspace `.env` file:
```powershell
# PowerShell
$env:AHREFS_API_TOKEN = (Get-Content ~/.openclaw/workspace/.env -Raw | Select-String "AHREFS_API_TOKEN=([^\r\n]+)" | ForEach-Object { $_.Matches.Groups[1].Value })
```

```bash
# Bash
export AHREFS_API_TOKEN=$(grep AHREFS_API_TOKEN ~/.openclaw/workspace/.env | cut -d'=' -f2)
```

## Response Format

API responses vary by endpoint but typically return JSON:

**Stats endpoints** (backlinks-stats, metrics, domain-rating):
```json
{
  "metrics": { /* metric fields */ },
  "domain_rating": { /* rating fields */ }
}
```

**List endpoints** (top-pages, backlinks, etc.):
```json
{
  "pages": [ /* array of results */ ],
  "backlinks": [ /* array of results */ ]
}
```

## Troubleshooting

### Authentication Errors
- Verify token is correctly set in `.env`
- Check token hasn't expired
- Ensure Bearer token format in header

### Rate Limiting
- Implement exponential backoff
- Cache responses where appropriate
- Use batch endpoints when available

### Data Not Found
- Verify domain/URL format
- Check if domain exists in Ahrefs index
- Try alternative target formats (with/without www)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Ahrefs skill will be documented in this file.

## [1.2.0] - 2026-02-18

### Added
- **Keywords Explorer**: Complete keyword research capabilities
  - Search volume, keyword difficulty, CPC data
  - Related keywords and keyword ideas
  - SERP analysis and features
  - Batch keyword metrics
- **Rank Tracker**: Position monitoring and tracking
  - Project-based rank tracking
  - Historical position data
  - Competitor rankings comparison
  - Share of voice metrics
  - SERP feature tracking
- **Site Audit**: Technical SEO analysis
  - Site health scoring
  - Issue detection by severity
  - Internal link analysis
  - Page performance metrics
  - Duplicate content detection
- **SERP Overview**: Search results analysis
  - Top 100 organic results
  - Domain metrics for ranking pages
  - SERP feature identification
- **Batch Analysis**: Bulk processing capabilities
  - Process up to 100 domains/URLs per request
  - Batch keyword metrics
  - Cost-efficient bulk operations
- **Brand Radar**: Brand monitoring and mentions
  - Brand mention tracking
  - Unlinked mention identification
  - Share of voice comparison
  - Sentiment analysis
  - Top mentioning domains
- **API Unit Management**: Cost optimization guidance
  - Unit consumption tracking
  - Cost optimization tips
  - Rate limit handling
- **Common Workflows**: Practical workflow patterns
  - Keyword research workflow
  - Competitive analysis workflow
  - Technical SEO audit workflow
  - Content strategy workflow
  - Batch domain analysis workflow

### Enhanced
- Expanded core capabilities documentation
- Added detailed endpoint references for all new features
- Improved usage examples with real-world scenarios
- Enhanced error handling guidance

### Documentation
- `references/keywords-explorer.md` - Complete Keywords Explorer API reference
- `references/rank-tracker.md` - Rank Tracker API reference
- `references/site-audit.md` - Site Audit API reference
- `references/batch-analysis.md` - Batch processing guide
- `references/brand-radar.md` - Brand monitoring reference

### Notes
- Rank Tracker and Site Audit require pre-configured projects
- Brand Radar availability varies by plan
- Batch processing reduces API unit costs by 90-95%

## [1.1.0] - 2026-02-18

### Added
- **Plan configuration**: Users can now specify their Ahrefs API plan (lite/standard/advanced/enterprise) in `.env` file
- **Advanced filtering support**: Added examples for filtering keywords by position (first page rankings)
- **Geographic filtering**: Added examples for filtering backlinks by country/TLD (e.g., Australian `.au` domains)
- **Plan-specific documentation**: Clear breakdown of features available at each plan tier
- **Enterprise API examples**: Added working examples with correct field names (`best_position`, `sum_traffic`, `links_to_target`)
- **Detailed setup instructions**: Step-by-step guide for configuring API token and plan

### Changed
- Updated SKILL.md with plan-aware capabilities
- Enhanced Prerequisites section with plan information
- Improved documentation structure for better clarity

### Fixed
- Corrected field names for organic keywords endpoint (`best_position` instead of `position`)
- Corrected field names for refdomains endpoint (`links_to_target` instead of `backlinks`)
- Fixed URL encoding issues in PowerShell examples
- Updated examples to work with enterprise API tier

### Notes
- Basic plans can access summary metrics (metrics, backlinks-stats, domain-rating)
- Advanced/Enterprise plans required for detailed filtering and large dataset queries
- Rate limits vary by plan tier

## [1.0.0] - 2026-02-01

### Initial Release
- Basic Ahrefs API integration
- Domain overview queries
- Backlinks stats
- Organic keywords and traffic metrics
- Domain rating
- Top pages analysis
- PowerShell and Bash examples

### INSTALL.md

# Installation Guide

## Quick Start

### 1. Get Your Ahrefs API Token

1. Log in to your [Ahrefs account](https://ahrefs.com)
2. Navigate to [Account Settings → API](https://ahrefs.com/api)
3. Copy your API token

### 2. Install the Skill

**Option A: Via OpenClaw CLI**
```bash
openclaw skills install ahrefs
```

**Option B: Via ClawHub**
```bash
openclaw skills install https://clawhub.com/skills/ahrefs
```

**Option C: Manual Installation**
```bash
# Clone to your workspace
cd ~/.openclaw/workspace/skills
git clone <repo-url> ahrefs
```

### 3. Configure Credentials

Add your API credentials to `~/.openclaw/workspace/.env`:

```bash
# Linux/Mac
echo "AHREFS_API_TOKEN=your_token_here" >> ~/.openclaw/workspace/.env
echo "AHREFS_API_PLAN=enterprise" >> ~/.openclaw/workspace/.env

# Windows (PowerShell)
Add-Content -Path "$env:USERPROFILE\.openclaw\workspace\.env" -Value "AHREFS_API_TOKEN=your_token_here"
Add-Content -Path "$env:USERPROFILE\.openclaw\workspace\.env" -Value "AHREFS_API_PLAN=enterprise"
```

**Replace `your_token_here` with your actual API token**

**Set your plan tier:**
- `lite` - Basic plan
- `standard` - Standard plan
- `advanced` - Advanced plan
- `enterprise` - Enterprise plan

### 4. Verify Installation

```bash
# Check config
grep AHREFS ~/.openclaw/workspace/.env

# Test the skill
openclaw agent --message "Get domain rating for ahrefs.com"
```

## Plan Configuration

### Why Specify Your Plan?

Different Ahrefs API plans have different capabilities:

| Feature | Lite | Standard | Advanced | Enterprise |
|---------|------|----------|----------|------------|
| Basic metrics | ✓ | ✓ | ✓ | ✓ |
| Keyword lists | Limited | ✓ | ✓ | ✓ |
| Position filtering | ✗ | ✗ | ✓ | ✓ |
| Geographic filtering | ✗ | ✗ | ✓ | ✓ |
| Large datasets (5000+) | ✗ | Limited | ✓ | ✓ |
| Rate limits | Low | Medium | High | Very High |

Specifying your plan helps OpenClaw:
- Use the correct API endpoints
- Provide appropriate error messages
- Optimize queries for your tier
- Avoid unsupported features

### How to Check Your Plan

1. Visit [Ahrefs Pricing](https://ahrefs.com/pricing)
2. Check your current subscription in your account settings
3. Verify API access is included (some plans require API add-on)

## Troubleshooting

### Token Not Working

```bash
# Verify token is set correctly
grep AHREFS_API_TOKEN ~/.openclaw/workspace/.env

# Test manually
curl -H "Authorization: Bearer YOUR_TOKEN" \
  "https://api.ahrefs.com/v3/site-explorer/metrics?date=$(date +%Y-%m-%d)&target=ahrefs.com"
```

### Plan Features Not Working

If advanced features fail:
1. Verify your plan tier in `.env` matches your actual subscription
2. Check if your plan includes API access (some require add-on)
3. Review available features in README.md

### Permission Errors

Ensure `.env` file is readable:
```bash
chmod 600 ~/.openclaw/workspace/.env
```

## Upgrading

To update to a newer version:

```bash
# If installed via CLI/ClawHub
openclaw skills update ahrefs

# If cloned manually
cd ~/.openclaw/workspace/skills/ahrefs
git pull origin main
```

## Uninstallation

```bash
# Remove the skill
openclaw skills remove ahrefs

# Remove credentials (optional)
# Edit ~/.openclaw/workspace/.env and remove AHREFS_* lines
```

## Next Steps

- Read [SKILL.md](SKILL.md) for usage examples
- Check [references/api-endpoints.md](references/api-endpoints.md) for API details
- Review [CHANGELOG.md](CHANGELOG.md) for version history
- Try the example scripts in `scripts/`

## Support

- OpenClaw Docs: https://docs.openclaw.ai
- OpenClaw Discord: https://discord.gg/clawd
- Ahrefs API Docs: https://ahrefs.com/api/documentation

### README.md

# Ahrefs SEO Analysis Skill

> **Complete Ahrefs API integration for OpenClaw - The most comprehensive SEO analysis skill**

[![Version](https://img.shields.io/badge/version-1.2.0-blue.svg)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Full-featured Ahrefs API integration covering Site Explorer, Keywords Explorer, Rank Tracker, Site Audit, SERP Overview, Batch Analysis, and Brand Radar.

## Features

### Site Explorer
- 📊 Domain metrics (DR, UR, traffic, keywords)
- 🔗 Backlinks analysis with geographic filtering
- 📈 Organic keyword research with position filtering
- 🏆 Competitor analysis and comparisons
- 🌏 Country-specific filtering (Advanced/Enterprise)

### Keywords Explorer
- 🔍 Search volume & keyword difficulty
- 💰 CPC estimates & traffic potential
- 🎯 Related keywords & questions
- 📋 SERP analysis & features
- 🔄 Batch keyword processing (up to 100)

### Rank Tracker
- 📍 Position tracking & monitoring
- 📊 Historical ranking data
- 🥊 Competitor rankings comparison
- 📢 Share of voice metrics
- 🎯 SERP feature tracking

### Site Audit
- ✅ Site health scoring
- 🐛 Technical SEO issue detection
- 🔗 Internal link analysis
- ⚡ Page performance metrics
- 📋 Duplicate content detection

### Advanced Features
- 📦 Batch analysis (up to 100 targets)
- 📡 Brand mention monitoring
- 🎯 Unlinked mention discovery
- 💬 Share of voice comparison
- 💵 API unit cost optimization

## Prerequisites

### Ahrefs Subscription

You need an Ahrefs subscription with API access:

| Plan | Features | Best For |
|------|----------|----------|
| **Lite** | Basic metrics, limited filtering | Quick domain checks, basic stats |
| **Standard** | More endpoints, some filtering | Regular SEO audits, basic competitor analysis |
| **Advanced** | Advanced filtering, more data | Professional SEO work, detailed analysis |
| **Enterprise** | Full API access, advanced filtering, high limits | Agencies, large-scale SEO operations |

Get your API token from [Ahrefs Account Settings](https://ahrefs.com/api).

## Installation

### Via OpenClaw

```bash
# Install the skill
openclaw skills install ahrefs

# Or clone from ClawHub
openclaw skills install https://clawhub.com/skills/ahrefs
```

### Manual Installation

1. Clone or download this skill to `~/.openclaw/workspace/skills/ahrefs/`
2. Configure your API credentials (see Configuration below)

## Configuration

Add your Ahrefs API credentials to `~/.openclaw/workspace/.env`:

```bash
# Required
AHREFS_API_TOKEN=your_api_token_here

# Required - Specify your plan tier
AHREFS_API_PLAN=enterprise  # Options: lite, standard, advanced, enterprise
```

### Verify Setup

```bash
grep AHREFS ~/.openclaw/workspace/.env
```

## Usage Examples

### Basic Domain Analysis

```bash
# Get domain overview
openclaw agent --message "Analyze SEO metrics for example.com using Ahrefs"

# Compare two domains
openclaw agent --message "Compare example.com vs competitor.com in Ahrefs"
```

### Advanced Queries (Advanced/Enterprise Plans)

```bash
# First-page keywords only
openclaw agent --message "Show me all keywords ranking in positions 1-10 for example.com"

# Australian backlinks only
openclaw agent --message "Get all backlinks from .au domains pointing to example.com"

# Filtered comparison
openclaw agent --message "Compare example.com vs competitor.com using only first-page keywords and Australian backlinks"
```

## Plan-Specific Features

### All Plans ✓
- Domain Rating & Ahrefs Rank
- Backlinks count (total live/historical)
- Organic keywords count
- Organic traffic estimates
- Keywords in positions 1-3

### Standard & Above ✓
- Organic keywords list (all positions)
- Referring domains list
- Top pages by traffic

### Advanced & Enterprise Only ✓
- **Position filtering**: Filter keywords by position (1-10 for first page)
- **Geographic filtering**: Filter backlinks by country/TLD
- **Large datasets**: Query up to 5,000+ records
- **Detailed metrics**: Access advanced fields like `best_position`, `sum_traffic`

## API Endpoints Reference

See [references/api-endpoints.md](references/api-endpoints.md) for detailed endpoint documentation.

### Quick Reference

```bash
# Basic metrics (all plans)
GET /site-explorer/metrics
GET /site-explorer/backlinks-stats
GET /site-explorer/domain-rating

# List endpoints (standard+)
GET /site-explorer/organic-keywords
GET /site-explorer/refdomains
GET /site-explorer/top-pages

# Advanced filtering (advanced/enterprise)
GET /site-explorer/organic-keywords?where=best_position:lte:10
GET /site-explorer/refdomains (filter .au in client-side)
```

## Troubleshooting

### "Column not found" errors
- Your plan may not support the requested fields
- Check [references/api-endpoints.md](references/api-endpoints.md) for available fields per endpoint
- Enterprise plans have access to all fields

### Rate limiting (HTTP 429)
- Reduce request frequency
- Implement caching for frequently accessed data
- Consider upgrading your plan for higher limits

### Authentication errors (HTTP 401)
- Verify `AHREFS_API_TOKEN` is correctly set in `.env`
- Check your token hasn't expired
- Ensure you're using `AHREFS_API_TOKEN` (not `AHREFS_MCP_TOKEN`)

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and updates.

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Links

- [Ahrefs API Documentation](https://ahrefs.com/api/documentation)
- [ClawHub Skill Page](https://clawhub.com/skills/ahrefs)
- [OpenClaw Documentation](https://docs.openclaw.ai)

## Support

- Issues: [GitHub Issues](https://github.com/yourusername/ahrefs-skill/issues)
- OpenClaw Community: [Discord](https://discord.gg/clawd)

### UPDATE_SUMMARY.md

# Update Summary - Ahrefs Skill v1.1.0

## What Changed

### 🎯 Major Updates

1. **Plan Configuration Added**
   - Users now specify their Ahrefs plan tier in `.env` file
   - Options: `lite`, `standard`, `advanced`, `enterprise`
   - Plan-aware documentation and examples

2. **Advanced Filtering Support**
   - First-page keywords filtering (positions 1-10)
   - Geographic backlink filtering (e.g., `.au` domains)
   - Working examples with correct API field names

3. **Improved Documentation**
   - Clear breakdown of features per plan tier
   - Step-by-step installation guide
   - Troubleshooting section
   - API field reference with correct names

### 📝 New Files

- `README.md` - GitHub/ClawHub homepage with badges and quick start
- `INSTALL.md` - Detailed installation and configuration guide
- `CHANGELOG.md` - Version history and updates
- `skill.json` - Metadata for ClawHub integration
- `UPDATE_SUMMARY.md` - This file
- `scripts/ahrefs-compare-filtered.ps1` - Advanced comparison script

### 🔧 Updated Files

- `SKILL.md` - Added plan configuration, updated prerequisites
- `references/api-endpoints.md` - (ready to update with correct field names)

## Files Changed

```
ahrefs/
├── SKILL.md              ← Updated (plan config, capabilities)
├── README.md             ← New (GitHub/ClawHub homepage)
├── INSTALL.md            ← New (installation guide)
├── CHANGELOG.md          ← New (version history)
├── skill.json            ← New (ClawHub metadata)
├── UPDATE_SUMMARY.md     ← New (this file)
├── scripts/
│   ├── ahrefs-query.ps1  ← Existing
│   └── ahrefs-compare-filtered.ps1  ← New (advanced filtering)
└── references/
    ├── api-endpoints.md  ← Existing (ready for field updates)
    └── quick-reference.md ← Existing
```

## Breaking Changes

⚠️ **Users must now specify `AHREFS_API_PLAN` in `.env` file**

### Migration Guide for Existing Users

Add to `~/.openclaw/workspace/.env`:
```bash
AHREFS_API_PLAN=enterprise  # or lite, standard, advanced
```

No other changes required - existing `AHREFS_API_TOKEN` continues to work.

## Publishing to GitHub

### 1. Commit Changes

```bash
cd ~/.openclaw/workspace/skills/ahrefs

git add .
git commit -m "v1.1.0: Add plan configuration and advanced filtering support

- Add plan configuration (lite/standard/advanced/enterprise)
- Add advanced filtering examples (position, geographic)
- Improve documentation structure
- Fix API field names for enterprise endpoints
- Add installation guide and changelog"

git tag v1.1.0
git push origin main --tags
```

### 2. Create GitHub Release

1. Go to your GitHub repository
2. Click "Releases" → "Create a new release"
3. Tag: `v1.1.0`
4. Title: `Version 1.1.0 - Plan Configuration & Advanced Filtering`
5. Description: Copy from `CHANGELOG.md` [1.1.0] section
6. Attach files: None needed (everything in repo)
7. Click "Publish release"

## Publishing to ClawHub

### Option 1: Via ClawHub Web Interface

1. Log in to [ClawHub](https://clawhub.com)
2. Navigate to your skill or click "Submit Skill"
3. Upload/link your GitHub repository
4. Fill in metadata:
   - Name: `ahrefs`
   - Version: `1.1.0`
   - Description: (from skill.json)
   - Category: `marketing`
   - Tags: `seo, backlinks, keywords, analytics, ahrefs, marketing`
5. Add configuration requirements:
   - `AHREFS_API_TOKEN` (required, string)
   - `AHREFS_API_PLAN` (required, enum: lite/standard/advanced/enterprise)
6. Click "Publish" or "Update"

### Option 2: Via OpenClaw CLI (if supported)

```bash
# Navigate to skill directory
cd ~/.openclaw/workspace/skills/ahrefs

# Publish to ClawHub
openclaw skills publish --public

# Or update existing skill
openclaw skills update ahrefs --version 1.1.0
```

## Testing Checklist

Before publishing, verify:

- [ ] `AHREFS_API_TOKEN` and `AHREFS_API_PLAN` are documented in README
- [ ] Installation steps in INSTALL.md work for new users
- [ ] Basic queries work (domain-rating, metrics, backlinks-stats)
- [ ] Advanced queries work for enterprise plan (filtered keywords, AU backlinks)
- [ ] Error messages are clear when using wrong plan tier
- [ ] All links in documentation are valid
- [ ] skill.json metadata is accurate
- [ ] CHANGELOG.md is up to date
- [ ] Version numbers match across all files

## User Communication

### Announcement Template

```
🚀 Ahrefs Skill v1.1.0 Released!

New in this version:
• Plan configuration - specify your tier (lite/standard/advanced/enterprise)
• Advanced filtering - first-page keywords, geographic backlinks
• Improved docs - clear feature breakdown per plan
• Working examples for enterprise API endpoints

Breaking change: You must now specify AHREFS_API_PLAN in your .env file.

Upgrade: openclaw skills update ahrefs
Docs: [link to README]
Changelog: [link to CHANGELOG]
```

## Next Steps

1. ✅ Commit changes to Git
2. ⏳ Push to GitHub with tags
3. ⏳ Create GitHub release
4. ⏳ Update ClawHub listing
5. ⏳ Announce in OpenClaw Discord
6. ⏳ Update any external documentation

## Support

If users have issues:
- Direct them to INSTALL.md for setup
- Check their plan tier matches capabilities
- Verify API token is valid
- Review available fields in api-endpoints.md

---

**Version:** 1.1.0  
**Date:** 2026-02-18  
**Author:** OpenClaw Community

### references/api-endpoints.md

# Ahrefs API Endpoints Reference

Comprehensive reference for Ahrefs API v3 endpoints.

## Base URL
```
https://api.ahrefs.com/v3/site-explorer/
```

## Authentication
All requests require Bearer token authentication:
```
Authorization: Bearer {AHREFS_API_TOKEN}
```

**Important:** Do NOT use `AHREFS_MCP_TOKEN` - use `AHREFS_API_TOKEN`.

## Required Parameters
ALL endpoints require:
- `date`: Current date in `YYYY-MM-DD` format
- `target`: Domain (e.g., `example.com`)

---

## Site Explorer API

### Backlinks Stats
**Endpoint**: `GET /site-explorer/backlinks-stats`

Get backlinks and referring domains counts.

**Parameters**:
- `date` (required): Date in `YYYY-MM-DD` format
- `target` (required): Domain (e.g., `example.com`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=2026-02-18&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "metrics": {
    "live": 4545,
    "all_time": 25318,
    "live_refdomains": 718,
    "all_time_refdomains": 3272
  }
}
```

---

### Metrics (Organic Keywords & Traffic)
**Endpoint**: `GET /site-explorer/metrics`

Get organic search metrics including keywords and traffic.

**Parameters**:
- `date` (required): Date in `YYYY-MM-DD` format
- `target` (required): Domain (e.g., `example.com`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-explorer/metrics?date=2026-02-18&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "metrics": {
    "org_keywords": 6925,
    "paid_keywords": 907,
    "org_keywords_1_3": 1560,
    "org_traffic": 38702,
    "org_cost": 2372016,
    "paid_traffic": 3392,
    "paid_cost": 178172,
    "paid_pages": 493
  }
}
```

---

### Domain Rating
**Endpoint**: `GET /site-explorer/domain-rating`

Get domain rating and Ahrefs rank.

**Parameters**:
- `date` (required): Date in `YYYY-MM-DD` format
- `target` (required): Domain (e.g., `example.com`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=2026-02-18&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "domain_rating": {
    "domain_rating": 43.0,
    "ahrefs_rank": 1189155
  }
}
```

---

### Top Pages
**Endpoint**: `GET /site-explorer/top-pages`

Get top-performing pages by organic traffic.

**Parameters**:
- `date` (required): Date in `YYYY-MM-DD` format
- `target` (required): Domain (e.g., `example.com`)
- `limit` (optional): Number of results (default: 50)
- `select` (optional): Comma-separated fields to return
- `order_by` (optional): e.g., `sum_traffic:desc`

**Available select fields**:
- `url`: Page URL
- `sum_traffic`: Estimated traffic
- `top_keyword`: Primary ranking keyword
- `top_keyword_volume`: Search volume of primary keyword
- `top_keyword_best_position`: Best ranking position
- `ur`: URL Rating
- `referring_domains`: Number of referring domains
- `keywords`: Total ranking keywords

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-explorer/top-pages?date=2026-02-18&target=example.com&limit=10&select=url,sum_traffic,top_keyword&order_by=sum_traffic:desc" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "pages": [
    {
      "url": "https://example.com/page",
      "sum_traffic": 7337,
      "top_keyword": "example keyword"
    }
  ]
}
```

---

## Common Query Parameters

### Date (REQUIRED)
ALL endpoints require the `date` parameter in `YYYY-MM-DD` format.
```bash
DATE=$(date +%Y-%m-%d)  # Unix/Linux/Mac
$DATE = (Get-Date -Format "yyyy-MM-dd")  # PowerShell
```

### Target (REQUIRED)
The domain or URL to analyze. Format: `example.com` (without protocol)

### Select (Optional)
Comma-separated list of fields to return. Available fields vary by endpoint.

### Limit (Optional)
Number of results to return (varies by endpoint, typically 1-1000).

### Order By (Optional)
Sort results. Format: `field:asc` or `field:desc`

---

## Rate Limits

- API requests are rate-limited per subscription tier
- Check response headers:
  - `X-RateLimit-Limit`: Max requests per period
  - `X-RateLimit-Remaining`: Remaining requests
  - `X-RateLimit-Reset`: Reset timestamp

### Handling Rate Limits
```bash
# Check rate limit headers
curl -I https://api.ahrefs.com/v3/site-explorer/domain-overview?target=example.com \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

When rate limited (HTTP 429), implement exponential backoff.

---

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Bad Request - Invalid parameters |
| 401 | Unauthorized - Invalid token |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Domain not in index |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

---

## Best Practices

1. **Batch Requests**: Group related queries when possible
2. **Cache Aggressively**: SEO data doesn't change minute-to-minute
3. **Use Appropriate Mode**: Choose between `exact`, `domain`, `subdomains` wisely
4. **Pagination**: Always use `limit` and `offset` for large datasets
5. **Error Recovery**: Implement retry logic with exponential backoff

---

## Example Workflows

### Complete Domain Audit
```bash
DATE=$(date +%Y-%m-%d)
TOKEN="your-api-token"
DOMAIN="example.com"

# 1. Backlinks & Referring Domains
curl "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$DATE&target=$DOMAIN" \
  -H "Authorization: Bearer $TOKEN"

# 2. Domain Rating
curl "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$DATE&target=$DOMAIN" \
  -H "Authorization: Bearer $TOKEN"

# 3. Organic Keywords & Traffic
curl "https://api.ahrefs.com/v3/site-explorer/metrics?date=$DATE&target=$DOMAIN" \
  -H "Authorization: Bearer $TOKEN"

# 4. Top Pages by Traffic
curl "https://api.ahrefs.com/v3/site-explorer/top-pages?date=$DATE&target=$DOMAIN&limit=50&select=url,sum_traffic,keywords&order_by=sum_traffic:desc" \
  -H "Authorization: Bearer $TOKEN"
```

### PowerShell Domain Comparison
```powershell
$today = (Get-Date -Format "yyyy-MM-dd")
$token = $env:AHREFS_API_TOKEN
$headers = @{ "Authorization" = "Bearer $token" }

$domains = @("site1.com", "site2.com")

foreach ($domain in $domains) {
    Write-Output "`n=== $domain ==="
    
    # Get all metrics
    $backlinks = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$today&target=$domain" -Headers $headers
    $metrics = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/metrics?date=$today&target=$domain" -Headers $headers
    $rating = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$today&target=$domain" -Headers $headers
    
    Write-Output "Backlinks: $($backlinks.metrics.live)"
    Write-Output "Referring Domains: $($backlinks.metrics.live_refdomains)"
    Write-Output "Domain Rating: $($rating.domain_rating.domain_rating)"
    Write-Output "Organic Keywords: $($metrics.metrics.org_keywords)"
    Write-Output "Organic Traffic: $($metrics.metrics.org_traffic)"
}
```

### references/batch-analysis.md

# Batch Analysis API Reference

Process multiple domains, URLs, or keywords in a single API request for efficient bulk analysis.

## Base URL
```
https://api.ahrefs.com/v3/
```

## Benefits of Batch Processing

1. **Cost Efficient**: Process up to 100 targets for the cost of one request
2. **Time Saving**: Get all results in one call instead of 100 separate calls
3. **Rate Limit Friendly**: One request counts as one toward rate limits
4. **Simplified Logic**: Less code complexity for bulk operations

---

## Batch Domain Metrics

**Endpoint**: `POST /site-explorer/batch/metrics`

Get metrics for multiple domains at once.

**Parameters** (JSON body):
- `targets` (required): Array of domains (max 100)
- `date` (required): Date in YYYY-MM-DD format
- `select` (optional): Comma-separated fields to return

**Example**:
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/metrics" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["example.com", "competitor1.com", "competitor2.com"],
    "date": "2026-02-18",
    "select": "org_keywords,org_traffic,domain_rating"
  }'
```

**Response**:
```json
{
  "results": [
    {
      "target": "example.com",
      "metrics": {
        "org_keywords": 6926,
        "org_traffic": 38707,
        "domain_rating": 65
      }
    },
    {
      "target": "competitor1.com",
      "metrics": {
        "org_keywords": 14573,
        "org_traffic": 67088,
        "domain_rating": 72
      }
    }
  ]
}
```

---

## Batch Backlinks Stats

**Endpoint**: `POST /site-explorer/batch/backlinks-stats`

Get backlink statistics for multiple domains.

**Parameters** (JSON body):
- `targets` (required): Array of domains (max 100)
- `date` (required): Date in YYYY-MM-DD format

**Example**:
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/backlinks-stats" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["example.com", "competitor1.com", "competitor2.com"],
    "date": "2026-02-18"
  }'
```

**Response**:
```json
{
  "results": [
    {
      "target": "example.com",
      "backlinks_stats": {
        "live": 4545,
        "live_refdomains": 718
      }
    }
  ]
}
```

---

## Batch Domain Rating

**Endpoint**: `POST /site-explorer/batch/domain-rating`

Get Domain Rating for multiple domains.

**Parameters** (JSON body):
- `targets` (required): Array of domains (max 100)
- `date` (required): Date in YYYY-MM-DD format

**Example**:
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/domain-rating" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["example.com", "competitor1.com", "competitor2.com"],
    "date": "2026-02-18"
  }'
```

---

## Batch Keyword Metrics

**Endpoint**: `POST /keywords-explorer/batch/overview`

Get keyword metrics for multiple keywords.

**Parameters** (JSON body):
- `keywords` (required): Array of keywords (max 100)
- `country` (required): 2-letter country code

**Example**:
```bash
curl -X POST "https://api.ahrefs.com/v3/keywords-explorer/batch/overview" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": ["seo tools", "keyword research", "backlink analysis", "competitor analysis"],
    "country": "us"
  }'
```

**Response**:
```json
{
  "results": [
    {
      "keyword": "seo tools",
      "volume": 14000,
      "keyword_difficulty": 75,
      "cpc": 25.50,
      "traffic_potential": 18500
    },
    {
      "keyword": "keyword research",
      "volume": 8100,
      "keyword_difficulty": 68,
      "cpc": 18.20,
      "traffic_potential": 11200
    }
  ]
}
```

---

## Batch URL Metrics

**Endpoint**: `POST /site-explorer/batch/url-metrics`

Get metrics for specific URLs (not just domains).

**Parameters** (JSON body):
- `urls` (required): Array of full URLs (max 100)
- `date` (required): Date in YYYY-MM-DD format

**Example**:
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/url-metrics" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": [
      "https://example.com/page1",
      "https://example.com/page2",
      "https://competitor.com/article"
    ],
    "date": "2026-02-18"
  }'
```

**Response**:
```json
{
  "results": [
    {
      "url": "https://example.com/page1",
      "url_rating": 42,
      "backlinks": 125,
      "referring_domains": 45,
      "keywords": 87,
      "traffic": 1250
    }
  ]
}
```

---

## Best Practices

### Optimize Batch Requests

1. **Group by Type**: Process domains separately from URLs
2. **Consistent Dates**: Use same date for comparable results
3. **Limit Fields**: Use `select` to return only needed data
4. **Handle Errors**: Check individual results for errors
5. **Batch Size**: Use full 100-target limit when possible

### Error Handling

Individual targets can fail without failing the entire batch:

```json
{
  "results": [
    {
      "target": "example.com",
      "metrics": {...}
    },
    {
      "target": "invalid-domain",
      "error": "Domain not found in index"
    }
  ]
}
```

Always check for `error` field in each result.

---

## Cost Analysis

**Single Requests vs Batch**:
- 100 individual requests = 5000 API units (50 each)
- 1 batch request = 50-500 API units (depends on targets)

**Typical Savings**: 90-95% cost reduction

---

## Common Use Cases

### Competitor Analysis Dashboard
```javascript
// Analyze 50 competitors at once
const competitors = [
  'competitor1.com',
  'competitor2.com',
  // ... up to 100
];

fetch('/site-explorer/batch/metrics', {
  method: 'POST',
  headers: {
    'Authorization': 'Bearer ' + token,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    targets: competitors,
    date: '2026-02-18',
    select: 'org_keywords,org_traffic,domain_rating'
  })
});
```

### Keyword Portfolio Analysis
```javascript
// Analyze all target keywords
const keywords = readKeywordsFromFile(); // Up to 100

fetch('/keywords-explorer/batch/overview', {
  method: 'POST',
  headers: {
    'Authorization': 'Bearer ' + token,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    keywords: keywords,
    country: 'us'
  })
});
```

### Content Audit
```javascript
// Analyze all important pages
const urls = [
  'https://example.com/page1',
  'https://example.com/page2',
  // ... all key pages
];

fetch('/site-explorer/batch/url-metrics', {
  method: 'POST',
  headers: {
    'Authorization': 'Bearer ' + token,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    urls: urls,
    date: '2026-02-18'
  })
});
```

---

## PowerShell Example

```powershell
$token = $env:AHREFS_API_TOKEN
$date = Get-Date -Format "yyyy-MM-dd"

$body = @{
    targets = @('example.com', 'competitor1.com', 'competitor2.com')
    date = $date
    select = 'org_keywords,org_traffic,domain_rating'
} | ConvertTo-Json

$headers = @{
    'Authorization' = "Bearer $token"
    'Content-Type' = 'application/json'
}

$response = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/batch/metrics" `
    -Method Post `
    -Headers $headers `
    -Body $body

# Process results
$response.results | ForEach-Object {
    Write-Host "$($_.target): DR $($_.metrics.domain_rating), Keywords $($_.metrics.org_keywords)"
}
```

---

## Limitations

- Maximum 100 targets per batch request
- All targets in a batch must be same type (domains OR URLs OR keywords)
- Batch requests count as one toward rate limits
- Individual target failures don't fail entire batch
- Response time increases with batch size (typically 2-10 seconds for 100 targets)

### references/brand-radar.md

# Brand Radar API Reference

Monitor brand mentions and track brand performance across the web.

**Note**: Brand Radar availability depends on your Ahrefs plan tier. Check your plan at https://ahrefs.com/pricing

## Base URL
```
https://api.ahrefs.com/v3/brand-radar/
```

## What is Brand Radar?

Brand Radar helps you:
- Track brand mentions across the web
- Monitor brand sentiment
- Identify link-building opportunities
- Track competitor brand mentions
- Measure share of voice
- Find unlinked brand mentions

---

## Get Brand Mentions

**Endpoint**: `GET /brand-radar/mentions`

Get all mentions of your brand.

**Parameters**:
- `brand` (required): Brand name or domain
- `date_from` (optional): Start date (YYYY-MM-DD)
- `date_to` (optional): End date (YYYY-MM-DD)
- `limit` (optional): Max results (default: 100)
- `has_link` (optional): Filter by linked mentions (`true`/`false`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/mentions?brand=example&date_from=2026-01-01&date_to=2026-02-18&limit=50" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "mentions": [
    {
      "url": "https://somesite.com/article",
      "domain": "somesite.com",
      "domain_rating": 65,
      "anchor_text": "Example Company",
      "has_link": true,
      "link_url": "https://example.com",
      "context": "...using Example Company for their SEO needs...",
      "first_seen": "2026-02-15",
      "traffic": 2500
    }
  ],
  "total_mentions": 342,
  "linked_mentions": 156,
  "unlinked_mentions": 186
}
```

---

## Get Unlinked Mentions

**Endpoint**: `GET /brand-radar/unlinked-mentions`

Find brand mentions that don't link to your website (link-building opportunities).

**Parameters**:
- `brand` (required): Brand name
- `date_from` (optional): Start date
- `date_to` (optional): End date
- `min_domain_rating` (optional): Minimum DR filter
- `limit` (optional): Max results

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/unlinked-mentions?brand=example&min_domain_rating=40&limit=50" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "unlinked_mentions": [
    {
      "url": "https://blog.com/article",
      "domain": "blog.com",
      "domain_rating": 58,
      "anchor_text": "Example",
      "context": "...Example is a great tool for...",
      "traffic": 1200,
      "link_opportunity_score": 85
    }
  ]
}
```

---

## Get Brand Stats

**Endpoint**: `GET /brand-radar/stats`

Get overall brand mention statistics.

**Parameters**:
- `brand` (required): Brand name or domain
- `date_from` (optional): Start date
- `date_to` (optional): End date

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/stats?brand=example&date_from=2026-01-01" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "brand": "example",
  "total_mentions": 1245,
  "new_mentions": 87,
  "lost_mentions": 12,
  "linked_mentions": 645,
  "unlinked_mentions": 600,
  "avg_domain_rating": 52.3,
  "total_traffic_to_mentions": 125000,
  "share_of_voice": 18.5
}
```

---

## Compare Brands

**Endpoint**: `GET /brand-radar/compare`

Compare your brand mentions against competitors.

**Parameters**:
- `brands` (required): Comma-separated list of brands
- `date_from` (optional): Start date
- `date_to` (optional): End date

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/compare?brands=example,competitor1,competitor2&date_from=2026-01-01" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "comparison": [
    {
      "brand": "example",
      "mentions": 1245,
      "share_of_voice": 32.5,
      "linked_mentions": 645,
      "avg_domain_rating": 52.3
    },
    {
      "brand": "competitor1",
      "mentions": 1890,
      "share_of_voice": 49.3,
      "linked_mentions": 980,
      "avg_domain_rating": 61.2
    }
  ]
}
```

---

## Get Brand Sentiment

**Endpoint**: `GET /brand-radar/sentiment`

Analyze sentiment of brand mentions (when available).

**Parameters**:
- `brand` (required): Brand name
- `date_from` (optional): Start date
- `date_to` (optional): End date

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/sentiment?brand=example" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "sentiment_breakdown": {
    "positive": 750,
    "neutral": 420,
    "negative": 75
  },
  "sentiment_score": 0.78,
  "trending": "up"
}
```

---

## Get Top Mentioning Domains

**Endpoint**: `GET /brand-radar/top-domains`

Find domains that mention your brand most frequently.

**Parameters**:
- `brand` (required): Brand name
- `limit` (optional): Max results

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/top-domains?brand=example&limit=20" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "top_domains": [
    {
      "domain": "techblog.com",
      "domain_rating": 72,
      "mentions": 45,
      "linked_mentions": 38,
      "traffic": 125000
    }
  ]
}
```

---

## Get Mention Timeline

**Endpoint**: `GET /brand-radar/timeline`

Get brand mention trends over time.

**Parameters**:
- `brand` (required): Brand name
- `date_from` (required): Start date
- `date_to` (required): End date
- `interval` (optional): `daily`, `weekly`, `monthly` (default: `weekly`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/brand-radar/timeline?brand=example&date_from=2026-01-01&date_to=2026-02-18&interval=weekly" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "timeline": [
    {
      "date": "2026-01-01",
      "mentions": 87,
      "new_mentions": 12,
      "lost_mentions": 3
    },
    {
      "date": "2026-01-08",
      "mentions": 95,
      "new_mentions": 18,
      "lost_mentions": 5
    }
  ]
}
```

---

## Best Practices

### Link Building Opportunities

1. **Filter by DR**: Focus on high-DR unlinked mentions
2. **Check Context**: Ensure mention is relevant and positive
3. **Prioritize Traffic**: Target high-traffic pages
4. **Track Success**: Monitor conversion of unlinked to linked
5. **Build Relationships**: Reach out to site owners for link placement

### Brand Monitoring

1. **Set Alerts**: Use webhooks for new mention notifications
2. **Track Competitors**: Compare your share of voice
3. **Monitor Sentiment**: Address negative mentions quickly
4. **Weekly Reviews**: Check new mentions regularly
5. **Export Reports**: Generate monthly brand health reports

### Share of Voice Strategy

1. **Benchmark**: Establish baseline SOV vs competitors
2. **Set Goals**: Target percentage increase over time
3. **Content Strategy**: Create linkable content to earn more mentions
4. **PR Campaigns**: Boost SOV with strategic announcements
5. **Track Progress**: Monitor SOV trends monthly

---

## Cost Optimization

- Set `min_domain_rating` to filter low-quality mentions
- Use date ranges to limit historical data
- Cache mention data and check for new mentions only
- Use `limit` parameter for large brands
- Focus on unlinked mentions for actionable opportunities

---

## Common Use Cases

### Link Building Pipeline
```bash
# Get high-value unlinked mentions
curl "https://api.ahrefs.com/v3/brand-radar/unlinked-mentions?brand=example&min_domain_rating=50&limit=100" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"

# Export to CSV for outreach team
# Contact site owners to request link addition
```

### Competitor Brand Analysis
```bash
# Compare multiple brands
curl "https://api.ahrefs.com/v3/brand-radar/compare?brands=example,competitor1,competitor2" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"

# Analyze where competitors are mentioned
# Identify opportunities to get mentioned on same sites
```

### Monthly Brand Report
```bash
# Get stats for last 30 days
date_from=$(date -d "30 days ago" +%Y-%m-%d)
date_to=$(date +%Y-%m-%d)

curl "https://api.ahrefs.com/v3/brand-radar/stats?brand=example&date_from=$date_from&date_to=$date_to" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"

# Generate report with mention growth, SOV, and sentiment
```

---

## Limitations

- Brand Radar availability varies by plan
- Some sentiment analysis may require manual review
- Historical data availability depends on when tracking started
- New mentions appear with crawl frequency (typically within 24-48 hours)
- Unlinked mention detection has ~95% accuracy

### references/keywords-explorer.md

# Keywords Explorer API Reference

Complete reference for Ahrefs Keywords Explorer API endpoints.

## Base URL
```
https://api.ahrefs.com/v3/keywords-explorer/
```

## Authentication
```
Authorization: Bearer {AHREFS_API_TOKEN}
```

---

## Keyword Overview

**Endpoint**: `GET /keywords-explorer/overview`

Get comprehensive metrics for a single keyword.

**Parameters**:
- `keyword` (required): Target keyword
- `country` (required): 2-letter country code (e.g., `us`, `au`, `uk`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/keywords-explorer/overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response Fields**:
- `keyword`: The searched keyword
- `volume`: Monthly search volume
- `keyword_difficulty`: Difficulty score (0-100)
- `cpc`: Cost per click (USD)
- `parent_topic`: Broader topic keyword
- `traffic_potential`: Estimated monthly traffic for #1 ranking
- `serp_features`: Array of SERP features present
- `serp_updated`: Last SERP data update timestamp
- `clicks`: Estimated clicks from search results
- `clicks_per_search`: Average clicks per search

---

## Related Keywords

**Endpoint**: `GET /keywords-explorer/related-keywords`

Find keywords related to your target keyword.

**Parameters**:
- `keyword` (required): Target keyword
- `country` (required): 2-letter country code
- `limit` (optional): Max results (default: 100, max: 1000)
- `offset` (optional): Pagination offset
- `order_by` (optional): Sort field (e.g., `volume:desc`, `keyword_difficulty:asc`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/keywords-explorer/related-keywords?keyword=seo+tools&country=us&limit=50&order_by=volume:desc" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "keywords": [
    {
      "keyword": "best seo tools",
      "volume": 8100,
      "keyword_difficulty": 82,
      "cpc": 31.20,
      "traffic_potential": 12500
    }
  ]
}
```

---

## Keyword Ideas

**Endpoint**: `GET /keywords-explorer/keyword-ideas`

Get keyword suggestions based on your seed keyword.

**Parameters**:
- `keyword` (required): Seed keyword
- `country` (required): 2-letter country code
- `mode` (optional): `phrase`, `questions`, `related` (default: `phrase`)
- `limit` (optional): Max results
- `min_volume` (optional): Minimum search volume filter
- `max_keyword_difficulty` (optional): Maximum KD filter

**Example**:
```bash
curl "https://api.ahrefs.com/v3/keywords-explorer/keyword-ideas?keyword=seo&country=us&mode=questions&limit=100" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

---

## Keyword Difficulty

**Endpoint**: `GET /keywords-explorer/keyword-difficulty`

Get detailed keyword difficulty breakdown.

**Parameters**:
- `keyword` (required): Target keyword
- `country` (required): 2-letter country code

**Example**:
```bash
curl "https://api.ahrefs.com/v3/keywords-explorer/keyword-difficulty?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response Fields**:
- `keyword_difficulty`: Overall difficulty (0-100)
- `difficulty_breakdown`: Array of ranking pages and their metrics
- `estimated_visits`: Estimated monthly visits for #1 position
- `estimated_links_needed`: Approximate referring domains needed to rank

---

## SERP Overview (from Keywords Explorer)

**Endpoint**: `GET /keywords-explorer/serp-overview`

Get SERP analysis for a keyword.

**Parameters**:
- `keyword` (required): Target keyword
- `country` (required): 2-letter country code
- `limit` (optional): Number of SERP results to return (default: 10, max: 100)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/keywords-explorer/serp-overview?keyword=seo+tools&country=us&limit=10" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response Fields**:
- `serp_results`: Array of ranking pages
  - `position`: Ranking position
  - `url`: Page URL
  - `domain`: Root domain
  - `domain_rating`: DR of the domain
  - `url_rating`: UR of the page
  - `backlinks`: Number of backlinks to page
  - `referring_domains`: Number of referring domains
  - `traffic`: Estimated organic traffic to page
  - `keywords`: Number of organic keywords

---

## Keyword Metrics (Batch)

**Endpoint**: `POST /keywords-explorer/batch/overview`

Get metrics for multiple keywords in one request.

**Parameters** (JSON body):
- `keywords` (required): Array of keywords (max 100)
- `country` (required): 2-letter country code

**Example**:
```bash
curl -X POST "https://api.ahrefs.com/v3/keywords-explorer/batch/overview" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keywords": ["seo tools", "keyword research", "backlink analysis"],
    "country": "us"
  }'
```

**Response**:
```json
{
  "results": [
    {
      "keyword": "seo tools",
      "volume": 14000,
      "keyword_difficulty": 75,
      "cpc": 25.50
    }
  ]
}
```

---

## Available Countries

Common country codes:
- `us` - United States
- `uk` - United Kingdom
- `au` - Australia
- `ca` - Canada
- `de` - Germany
- `fr` - France
- `es` - Spain
- `it` - Italy
- `nl` - Netherlands
- `br` - Brazil
- `in` - India
- `jp` - Japan

For full list, see Ahrefs API documentation.

---

## Cost Optimization

Keywords Explorer requests cost API units based on:
- Number of keywords analyzed
- Number of rows returned
- Complexity of data requested

**Tips**:
1. Use batch endpoints for multiple keywords
2. Limit results with `limit` parameter
3. Filter by volume/difficulty to reduce results
4. Cache frequently accessed keyword data

---

## Error Handling

Common errors:
- `400` - Invalid country code or keyword format
- `401` - Invalid API token
- `403` - Plan limits exceeded or feature not available
- `429` - Rate limit exceeded

Always check response status and handle errors appropriately.

### references/quick-reference.md

# Ahrefs API Quick Reference

## Authentication
```bash
export AHREFS_API_TOKEN="your-token-here"
```

⚠️ **Important:** Use `AHREFS_API_TOKEN`, NOT `AHREFS_MCP_TOKEN`

## Base URL
```
https://api.ahrefs.com/v3/site-explorer/
```

## Required Parameters (ALL Endpoints)
- `date`: Current date in `YYYY-MM-DD` format
- `target`: Domain (e.g., `example.com`)

---

## Working Endpoints

### 1. Backlinks Stats
**Get:** Total backlinks and referring domains

```bash
curl "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=2026-02-18&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Returns:**
- `live`: Current live backlinks
- `all_time`: Historical backlinks
- `live_refdomains`: Current referring domains
- `all_time_refdomains`: Historical referring domains

---

### 2. Metrics
**Get:** Organic keywords, traffic, and cost estimates

```bash
curl "https://api.ahrefs.com/v3/site-explorer/metrics?date=2026-02-18&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Returns:**
- `org_keywords`: Total organic keywords
- `org_traffic`: Estimated monthly organic traffic
- `org_cost`: Estimated traffic value
- `paid_keywords`, `paid_traffic`, `paid_cost`: Paid search metrics

---

### 3. Domain Rating
**Get:** Domain authority score and Ahrefs rank

```bash
curl "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=2026-02-18&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Returns:**
- `domain_rating`: Score 0-100
- `ahrefs_rank`: Global rank position

---

### 4. Top Pages
**Get:** Best-performing pages by traffic

```bash
curl "https://api.ahrefs.com/v3/site-explorer/top-pages?date=2026-02-18&target=example.com&limit=10&select=url,sum_traffic,keywords&order_by=sum_traffic:desc" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Common select fields:**
- `url`: Page URL
- `sum_traffic`: Estimated traffic
- `top_keyword`: Primary keyword
- `keywords`: Total ranking keywords
- `referring_domains`: Backlink sources
- `ur`: URL Rating

---

## PowerShell Example

```powershell
$today = (Get-Date -Format "yyyy-MM-dd")
$token = $env:AHREFS_API_TOKEN
$headers = @{ "Authorization" = "Bearer $token" }
$domain = "example.com"

# Get all key metrics
$backlinks = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$today&target=$domain" -Headers $headers
$metrics = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/metrics?date=$today&target=$domain" -Headers $headers
$rating = Invoke-RestMethod -Uri "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$today&target=$domain" -Headers $headers

Write-Output "Backlinks: $($backlinks.metrics.live)"
Write-Output "Referring Domains: $($backlinks.metrics.live_refdomains)"
Write-Output "Domain Rating: $($rating.domain_rating.domain_rating)"
Write-Output "Organic Keywords: $($metrics.metrics.org_keywords)"
Write-Output "Organic Traffic: $($metrics.metrics.org_traffic)"
```

---

## Common Issues

### 404 Errors
- Endpoint path is wrong (missing `date` parameter?)
- Domain format incorrect (use `example.com` not `https://example.com`)

### 400 Bad Request
- Missing required `date` parameter
- Invalid `target` format
- Invalid `select` field names

### 401 Unauthorized
- Wrong API token
- Using `AHREFS_MCP_TOKEN` instead of `AHREFS_API_TOKEN`

### 429 Rate Limited
- Too many requests
- Implement exponential backoff
- Cache responses where appropriate

---

## Testing Script

Save as `test-ahrefs.sh`:
```bash
#!/bin/bash
DATE=$(date +%Y-%m-%d)
TOKEN="$AHREFS_API_TOKEN"
DOMAIN="$1"

if [ -z "$DOMAIN" ]; then
  echo "Usage: $0 example.com"
  exit 1
fi

echo "Testing Ahrefs API for $DOMAIN..."

echo -e "\n1. Backlinks Stats:"
curl -s "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$DATE&target=$DOMAIN" \
  -H "Authorization: Bearer $TOKEN" | jq '.metrics'

echo -e "\n2. Domain Rating:"
curl -s "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$DATE&target=$DOMAIN" \
  -H "Authorization: Bearer $TOKEN" | jq '.domain_rating'

echo -e "\n3. Organic Metrics:"
curl -s "https://api.ahrefs.com/v3/site-explorer/metrics?date=$DATE&target=$DOMAIN" \
  -H "Authorization: Bearer $TOKEN" | jq '.metrics | {org_keywords, org_traffic}'
```

Make executable: `chmod +x test-ahrefs.sh`
Run: `./test-ahrefs.sh example.com`

### references/rank-tracker.md

# Rank Tracker API Reference

Track keyword rankings and monitor SERP positions over time.

**⚠️ Important**: Rank Tracker requires pre-configured projects in the Ahrefs web interface. You must set up tracking projects before using these API endpoints.

## Base URL
```
https://api.ahrefs.com/v3/rank-tracker/
```

## Setup Requirements

1. Log in to https://app.ahrefs.com
2. Navigate to Rank Tracker
3. Create a project and add keywords to track
4. Note your `project_id` (visible in URL or project settings)
5. Wait for initial crawl to complete

---

## Get Project Overview

**Endpoint**: `GET /rank-tracker/project`

Get overview metrics for a tracking project.

**Parameters**:
- `project_id` (required): Your Rank Tracker project ID

**Example**:
```bash
curl "https://api.ahrefs.com/v3/rank-tracker/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response Fields**:
- `project_id`: Project identifier
- `project_name`: Project display name
- `domain`: Target domain being tracked
- `keywords_count`: Total keywords tracked
- `avg_position`: Average ranking position
- `visibility`: Visibility score
- `traffic_estimate`: Estimated organic traffic
- `last_updated`: Last crawl timestamp

---

## Get Project Keywords

**Endpoint**: `GET /rank-tracker/keywords`

List all tracked keywords with current positions.

**Parameters**:
- `project_id` (required): Project ID
- `limit` (optional): Max results (default: 100)
- `offset` (optional): Pagination offset
- `order_by` (optional): Sort field (e.g., `position:asc`, `volume:desc`)
- `filter` (optional): Filter keywords (e.g., `position_changed:up`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/rank-tracker/keywords?project_id=12345&limit=50&order_by=position:asc" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "keywords": [
    {
      "keyword": "seo tools",
      "position": 5,
      "previous_position": 7,
      "position_change": -2,
      "volume": 14000,
      "url": "https://example.com/seo-tools",
      "serp_features": ["featured_snippet"],
      "traffic_estimate": 850
    }
  ]
}
```

---

## Get Position History

**Endpoint**: `GET /rank-tracker/position-history`

Get historical ranking data for a specific keyword.

**Parameters**:
- `project_id` (required): Project ID
- `keyword` (required): Target keyword
- `date_from` (optional): Start date (YYYY-MM-DD)
- `date_to` (optional): End date (YYYY-MM-DD)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/rank-tracker/position-history?project_id=12345&keyword=seo+tools&date_from=2026-01-01&date_to=2026-02-18" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "keyword": "seo tools",
  "history": [
    {
      "date": "2026-02-18",
      "position": 5,
      "url": "https://example.com/seo-tools"
    },
    {
      "date": "2026-02-11",
      "position": 7,
      "url": "https://example.com/seo-tools"
    }
  ]
}
```

---

## Get Competitor Rankings

**Endpoint**: `GET /rank-tracker/competitors`

Compare your rankings with competitors for tracked keywords.

**Parameters**:
- `project_id` (required): Project ID
- `competitor_domains` (optional): Comma-separated competitor domains
- `limit` (optional): Max keywords to return

**Example**:
```bash
curl "https://api.ahrefs.com/v3/rank-tracker/competitors?project_id=12345&competitor_domains=competitor1.com,competitor2.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "competitors": [
    {
      "domain": "competitor1.com",
      "shared_keywords": 87,
      "avg_position": 8.5,
      "visibility": 42.3
    }
  ],
  "keyword_comparison": [
    {
      "keyword": "seo tools",
      "your_position": 5,
      "competitor1_position": 3,
      "competitor2_position": 12
    }
  ]
}
```

---

## Get SERP Features

**Endpoint**: `GET /rank-tracker/serp-features`

Track SERP features for your tracked keywords.

**Parameters**:
- `project_id` (required): Project ID
- `feature` (optional): Filter by specific SERP feature

**Example**:
```bash
curl "https://api.ahrefs.com/v3/rank-tracker/serp-features?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Available SERP Features**:
- `featured_snippet`
- `people_also_ask`
- `local_pack`
- `knowledge_graph`
- `image_pack`
- `video_carousel`
- `site_links`
- `reviews`

---

## Share of Voice

**Endpoint**: `GET /rank-tracker/share-of-voice`

Calculate share of voice vs competitors.

**Parameters**:
- `project_id` (required): Project ID

**Example**:
```bash
curl "https://api.ahrefs.com/v3/rank-tracker/share-of-voice?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "your_domain": {
    "domain": "example.com",
    "share_of_voice": 32.5,
    "estimated_traffic": 12500
  },
  "competitors": [
    {
      "domain": "competitor1.com",
      "share_of_voice": 45.2,
      "estimated_traffic": 18900
    }
  ]
}
```

---

## Best Practices

1. **Project Setup**: Create projects in Ahrefs web interface first
2. **Keyword Selection**: Track high-value keywords relevant to your business
3. **Regular Monitoring**: Check rankings weekly or bi-weekly
4. **Historical Data**: Use date ranges to analyze trends
5. **Competitor Tracking**: Add 3-5 main competitors for comparison
6. **SERP Features**: Monitor opportunities for featured snippets and other SERP features

---

## Cost Notes

- Rank Tracker API requests consume API units
- Frequency of checks affects unit consumption
- Consider caching position data if checking frequently
- Use date ranges to limit historical data fetched

---

## Limitations

- Projects must be pre-configured in Ahrefs web interface
- Initial crawl required before API data is available
- Position updates depend on project crawl frequency
- Maximum keywords per project varies by plan tier

### references/site-audit.md

# Site Audit API Reference

Identify and monitor technical SEO issues on your website.

**⚠️ Important**: Site Audit requires pre-configured projects in the Ahrefs web interface. You must set up audit projects before using these API endpoints.

## Base URL
```
https://api.ahrefs.com/v3/site-audit/
```

## Setup Requirements

1. Log in to https://app.ahrefs.com
2. Navigate to Site Audit
3. Create a project and configure crawl settings
4. Run initial audit crawl
5. Note your `project_id`

---

## Get Project Overview

**Endpoint**: `GET /site-audit/project`

Get overall site health metrics.

**Parameters**:
- `project_id` (required): Your Site Audit project ID

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response Fields**:
- `project_id`: Project identifier
- `domain`: Audited domain
- `health_score`: Overall health (0-100)
- `total_pages`: Pages crawled
- `total_issues`: Total issues found
- `errors`: Critical issues count
- `warnings`: Warning issues count
- `notices`: Notice-level issues count
- `last_crawl`: Last crawl timestamp
- `crawl_duration`: Time taken for last crawl

---

## Get All Issues

**Endpoint**: `GET /site-audit/issues`

List all detected issues grouped by type.

**Parameters**:
- `project_id` (required): Project ID
- `severity` (optional): Filter by severity (`error`, `warning`, `notice`)
- `category` (optional): Filter by category (see categories below)
- `limit` (optional): Max results

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/issues?project_id=12345&severity=error&limit=50" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "issues": [
    {
      "issue_type": "broken_links",
      "severity": "error",
      "affected_pages": 15,
      "description": "Pages with broken internal links",
      "how_to_fix": "Update or remove broken links",
      "pages": [
        {
          "url": "https://example.com/page1",
          "status_code": 404
        }
      ]
    }
  ]
}
```

---

## Issue Categories

- **Content**: Duplicate content, thin content, missing meta tags
- **Links**: Broken links, redirect chains, orphaned pages
- **Performance**: Slow pages, large images, render-blocking resources
- **Mobile**: Mobile usability, viewport issues
- **Indexability**: Robots.txt issues, noindex pages, canonicalization
- **Security**: Mixed content, HTTPS issues
- **Structured Data**: Schema markup errors

---

## Get Internal Links

**Endpoint**: `GET /site-audit/internal-links`

Analyze internal link structure.

**Parameters**:
- `project_id` (required): Project ID
- `url` (optional): Specific page URL to analyze
- `limit` (optional): Max results

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/internal-links?project_id=12345&url=https://example.com/page1" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "url": "https://example.com/page1",
  "internal_links_in": 25,
  "internal_links_out": 42,
  "link_equity": 8.5,
  "links_from": [
    {
      "from_url": "https://example.com/homepage",
      "anchor_text": "Important Page",
      "link_type": "dofollow"
    }
  ]
}
```

---

## Get Page Performance

**Endpoint**: `GET /site-audit/page-performance`

Get page speed and performance metrics.

**Parameters**:
- `project_id` (required): Project ID
- `limit` (optional): Max results
- `order_by` (optional): Sort by field (e.g., `load_time:desc`)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/page-performance?project_id=12345&limit=20&order_by=load_time:desc" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "pages": [
    {
      "url": "https://example.com/slow-page",
      "load_time": 4.5,
      "page_size": 2.8,
      "requests": 87,
      "performance_score": 45,
      "largest_contentful_paint": 3.2,
      "first_input_delay": 0.3
    }
  ]
}
```

---

## Get Crawl Statistics

**Endpoint**: `GET /site-audit/crawl-stats`

Get detailed crawl statistics.

**Parameters**:
- `project_id` (required): Project ID

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/crawl-stats?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "crawl_stats": {
    "pages_crawled": 1250,
    "pages_with_issues": 342,
    "avg_response_time": 0.8,
    "status_codes": {
      "200": 1150,
      "301": 45,
      "302": 12,
      "404": 25,
      "500": 18
    },
    "content_types": {
      "text/html": 1200,
      "application/pdf": 30,
      "image/jpeg": 20
    }
  }
}
```

---

## Get Duplicate Content

**Endpoint**: `GET /site-audit/duplicate-content`

Find pages with duplicate or similar content.

**Parameters**:
- `project_id` (required): Project ID
- `similarity_threshold` (optional): Minimum similarity percentage (default: 85)

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/duplicate-content?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

**Response**:
```json
{
  "duplicate_groups": [
    {
      "similarity": 95,
      "pages": [
        "https://example.com/page1",
        "https://example.com/page2-copy"
      ]
    }
  ]
}
```

---

## Get Orphaned Pages

**Endpoint**: `GET /site-audit/orphaned-pages`

Find pages with no internal links pointing to them.

**Parameters**:
- `project_id` (required): Project ID

**Example**:
```bash
curl "https://api.ahrefs.com/v3/site-audit/orphaned-pages?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

---

## Best Practices

1. **Regular Audits**: Run monthly audits to catch new issues
2. **Prioritize Errors**: Fix critical errors before warnings
3. **Track Progress**: Monitor health score improvements over time
4. **Internal Links**: Ensure important pages have adequate internal links
5. **Performance**: Address slow pages affecting user experience
6. **Mobile**: Test and fix mobile-specific issues
7. **Content Quality**: Address thin and duplicate content issues

---

## Cost Optimization

- Site Audit API requests consume API units
- Limit results with `limit` parameter
- Cache audit data between crawls
- Focus queries on specific issue types
- Use severity filters to reduce data returned

---

## Common Issue Types

**Critical (Errors)**:
- Broken internal links (404s)
- Server errors (500s)
- Missing title tags
- Duplicate title tags
- Redirect chains
- Orphaned pages

**Warnings**:
- Slow page load times
- Large page sizes
- Missing meta descriptions
- Multiple h1 tags
- Shallow content

**Notices**:
- Missing alt text
- Underscores in URLs
- Long URLs
- HTTPS mixed content warnings

---

## Limitations

- Projects must be pre-configured in Ahrefs web interface
- Crawl frequency affects data freshness
- Maximum pages crawled varies by plan
- Some issues require manual verification


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "geozhu",
  "slug": "ahrefs",
  "displayName": "Ahrefs Complete SEO Suite",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771395049282,
    "commit": "https://github.com/openclaw/skills/commit/61e92533448762dfc6cbf2009b629114db84f2e4"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "ahrefs",
  "version": "1.2.0",
  "title": "Ahrefs Complete SEO Suite",
  "description": "Complete Ahrefs API integration: Site Explorer (domains, backlinks), Keywords Explorer (search volume, SERP analysis), Rank Tracker (position monitoring), Site Audit (technical SEO), Batch Analysis (bulk processing), and Brand Radar (mention tracking). Full-featured SEO analysis for all Ahrefs plans.",
  "author": "OpenClaw Community",
  "license": "MIT",
  "tags": ["seo", "backlinks", "keywords", "analytics", "ahrefs", "marketing", "rank-tracking", "technical-seo", "brand-monitoring", "serp-analysis"],
  "category": "marketing",
  "requirements": {
    "openclaw": ">=0.1.0",
    "ahrefs_subscription": "any",
    "api_access": true
  },
  "config": {
    "env": [
      {
        "key": "AHREFS_API_TOKEN",
        "required": true,
        "description": "Your Ahrefs API token from https://ahrefs.com/api",
        "type": "string"
      },
      {
        "key": "AHREFS_API_PLAN",
        "required": true,
        "description": "Your Ahrefs plan tier",
        "type": "string",
        "default": "lite",
        "options": ["lite", "standard", "advanced", "enterprise"]
      }
    ]
  },
  "capabilities": {
    "basic": [
      "Domain Rating & Ahrefs Rank",
      "Backlinks count (total live/historical)",
      "Organic keywords count",
      "Organic traffic estimates",
      "Keywords in positions 1-3"
    ],
    "standard": [
      "All basic features",
      "Organic keywords list (all positions)",
      "Referring domains list",
      "Top pages by traffic"
    ],
    "advanced": [
      "All standard features",
      "Position filtering (e.g., first-page keywords)",
      "Geographic filtering (e.g., .au backlinks)",
      "Large dataset queries (5000+ records)",
      "Detailed metrics access"
    ],
    "enterprise": [
      "All advanced features",
      "Highest rate limits",
      "Priority support",
      "Full API access"
    ]
  },
  "files": {
    "main": "SKILL.md",
    "readme": "README.md",
    "install": "INSTALL.md",
    "changelog": "CHANGELOG.md",
    "scripts": [
      "scripts/ahrefs-query.ps1",
      "scripts/ahrefs-compare-filtered.ps1"
    ],
    "references": [
      "references/api-endpoints.md",
      "references/quick-reference.md"
    ]
  },
  "links": {
    "homepage": "https://clawhub.com/skills/ahrefs",
    "documentation": "https://ahrefs.com/api/documentation",
    "support": "https://discord.gg/clawd"
  }
}
```

### version-1.1.0.json

```json
{
  "version": "1.1.0",
  "changelog": "v1.1.0 - Plan Configuration & Advanced Filtering\n\nAdded:\n- Plan configuration (lite/standard/advanced/enterprise) in .env\n- Advanced filtering support (position, geographic)\n- Detailed setup instructions\n- Enhanced documentation (README, INSTALL, CHANGELOG)\n- Comparison script with plan detection\n\nFixed:\n- Corrected API field names for enterprise endpoints\n- Updated examples with working field names\n\nChanged:\n- Plan-aware capabilities documentation\n- Improved Prerequisites section"
}
```

