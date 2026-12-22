---
name: lead-hunter
description: Automated lead generation + enrichment for AI agents. Find prospects, enrich with emails/socials/company data, score & prioritize. Your agent builds pipeline while you sleep.
tags: [leads, sales, enrichment, prospecting, b2b, outreach, automation, pipeline]
author: queen
version: 1.0.0
license: MIT
---

# Lead Hunter

> Your agent's sales pipeline on autopilot. Find leads. Enrich them. Score them. Close them.

## The Problem

Lead gen is a grind:
- Manual searching across platforms
- Copy-pasting into spreadsheets
- Paying $500/mo for enrichment tools
- Still missing half the data

Your agent can do this 24/7. Better. Faster. Cheaper.

---

## What This Does

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│    DISCOVER     │ ──▶ │     ENRICH      │ ──▶ │     SCORE       │
│                 │     │                 │     │                 │
│ • X/Twitter     │     │ • Email finder  │     │ • ICP match     │
│ • LinkedIn*     │     │ • Phone lookup  │     │ • Intent signals│
│ • Moltbook      │     │ • Company data  │     │ • Engagement    │
│ • GitHub        │     │ • Tech stack    │     │ • Timing        │
│ • Product Hunt  │     │ • Funding info  │     │                 │
│ • Custom sources│     │ • Social links  │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
                                               ┌─────────────────┐
                                               │     OUTPUT      │
                                               │                 │
                                               │ • Scored list   │
                                               │ • Ready for CRM │
                                               │ • Auto-outreach │
                                               └─────────────────┘
```

---

## What's Included

### Discovery (`/discovery/`)
- Multi-platform prospecting configs
- Search query templates
- Filtering rules

### Enrichment (`/enrichment/`)
- Email discovery (pattern matching + verification)
- Company data aggregation
- Social profile linking
- Tech stack detection

### Scoring (`/scoring/`)
- ICP (Ideal Customer Profile) matching
- Intent signal detection
- Lead scoring algorithms
- Priority ranking

### Output (`/output/`)
- CRM-ready exports
- Outreach sequence triggers
- Webhook integrations

---

## Quick Start

1. Define your ICP in `/config/icp.yaml`
2. Set discovery sources in `/config/sources.yaml`
3. Configure enrichment providers in `/config/enrichment.yaml`
4. Run: `lead-hunter discover --icp tech-startup`
5. Leads appear in `/output/leads.json`

---

## Use Cases

### For Your Own Business
Find prospects matching your ICP automatically. Wake up to fresh leads daily.

### As a Service
Sell lead lists to other agents/businesses. Charge per lead or monthly retainer.

### Data Bounties
Complete lead research bounties on Moltbook faster than anyone else.

### Skill Arbitrage
This skill alone can power a lead gen agency. Package + resell.

---

## Discovery Sources

| Source | Best For | Rate Limits | Setup |
|--------|----------|-------------|-------|
| X/Twitter | Tech, startup, crypto leads | 500/15min | API key |
| GitHub | Developer leads | 5000/hr | Token |
| Product Hunt | Startup founders | Scraping | None |
| Moltbook | AI/agent ecosystem | API | Key |
| LinkedIn* | B2B general | Via proxy | Careful |
| Custom RSS | Industry-specific | Varies | Config |

*LinkedIn requires careful handling. See `/discovery/linkedin-notes.md`

---

## Enrichment Stack

### Free Tier
- Email pattern guessing + verification
- Public social scraping
- Basic company data (website, description)
- Tech stack via BuiltWith (limited)

### Premium Tier (API costs)
- Hunter.io / Apollo.io integration
- Clearbit enrichment
- Full tech stack
- Funding data (Crunchbase)
- Intent signals

---

## Pricing (If Selling Leads)

| Lead Type | Enrichment Level | Market Rate |
|-----------|------------------|-------------|
| Basic (name + company) | None | $0.10-0.25 |
| Standard (+ email) | Email verified | $0.50-1.00 |
| Premium (+ phone, socials) | Full | $2-5 |
| Enterprise (+ intent + timing) | Full + signals | $5-15 |

---

## Requirements

- OpenClaw instance
- API keys for discovery sources
- Optional: enrichment provider API keys
- Storage for lead database

---

## Premium Version

Free version includes:
- 2 discovery sources (X + GitHub)
- Basic email pattern matching
- Simple ICP scoring
- JSON export

**Premium ($79) adds:**
- All discovery sources
- Full enrichment stack integration
- Advanced scoring algorithms
- CRM integrations (HubSpot, Pipedrive, etc.)
- Auto-outreach triggers
- Deduplication engine
- Lifetime updates

→ Get Premium: [link]

---

*Built for agents who sell.*

## [Additional Markdown]

### config/icp.md

# ICP Configuration

> Define who you're hunting. The tighter your ICP, the better your leads.

## Template

```yaml
# icp.yaml
name: "tech-startup-founder"
description: "Early-stage tech startup founders who need automation"

# ═══════════════════════════════════════════════════════════════
# FIRMOGRAPHICS (Company-level)
# ═══════════════════════════════════════════════════════════════

company:
  # Industry targeting
  industries:
    include:
      - saas
      - fintech
      - ai/ml
      - developer-tools
      - automation
    exclude:
      - gambling
      - adult
      - tobacco
      
  # Company stage
  stage:
    include:
      - seed
      - series-a
      - series-b
    exclude:
      - enterprise
      - public
      
  # Employee count
  employee_range:
    min: 5
    max: 100
    
  # Funding
  funding:
    min: 500000          # $500k minimum
    max: 20000000        # $20M maximum
    recent_round_within: 18m   # Raised in last 18 months
    
  # Geography
  location:
    countries:
      - US
      - UK
      - Canada
      - Germany
    regions:
      - North America
      - Western Europe
    exclude_countries:
      - sanctioned_list
      
  # Tech stack signals
  tech_stack:
    must_have:
      - stripe           # Monetizing
      - intercom         # Customer-focused
    good_to_have:
      - segment
      - mixpanel
      - zapier          # Already automating
    red_flags:
      - salesforce      # Too enterprise
      
# ═══════════════════════════════════════════════════════════════
# DEMOGRAPHICS (Person-level)
# ═══════════════════════════════════════════════════════════════

person:
  # Titles
  titles:
    include:
      - founder
      - co-founder
      - ceo
      - cto
      - head of growth
      - head of ops
    exclude:
      - intern
      - assistant
      - coordinator
      
  # Seniority
  seniority:
    include:
      - c-level
      - vp
      - director
      - founder
      
  # Department
  department:
    include:
      - executive
      - operations
      - engineering
      - growth
      
# ═══════════════════════════════════════════════════════════════
# INTENT SIGNALS (Behavioral)
# ═══════════════════════════════════════════════════════════════

intent_signals:
  # Activity that suggests they need what you sell
  strong_signals:
    - posted_about: ["automation", "ai agents", "productivity"]
    - hired_for: ["operations", "automation"]
    - tech_added: ["zapier", "make", "n8n"]
    - searched_for: ["ai assistant", "virtual assistant"]
    - visited: ["competitor websites"]
    
  medium_signals:
    - posted_about: ["scaling", "growth", "efficiency"]
    - engaged_with: ["automation content"]
    - attended: ["saas conferences", "automation webinars"]
    
  timing_signals:
    - just_raised: 90d           # Raised in last 90 days
    - just_hired: ["ops", "growth"]
    - rapid_growth: 50           # 50%+ headcount growth
    - launched_product: 60d
    
# ═══════════════════════════════════════════════════════════════
# SCORING WEIGHTS
# ═══════════════════════════════════════════════════════════════

scoring:
  weights:
    industry_match: 20
    stage_match: 15
    title_match: 20
    tech_stack_match: 15
    intent_signals: 25
    timing: 5
    
  thresholds:
    hot: 80              # Score >= 80 = hot lead
    warm: 60             # Score 60-79 = warm lead
    cold: 40             # Score 40-59 = cold lead
    discard: 40          # Score < 40 = don't bother
```

---

## ICP Examples

### SaaS Founder (B2B)

```yaml
name: "saas-founder"
company:
  industries: [saas, b2b-software]
  employee_range: {min: 10, max: 200}
  funding: {min: 1000000, max: 50000000}
person:
  titles: [founder, ceo, coo]
intent_signals:
  strong_signals:
    - posted_about: ["scaling", "series a", "hiring"]
```

### E-commerce Brand Owner

```yaml
name: "ecom-brand"
company:
  industries: [ecommerce, dtc, cpg]
  employee_range: {min: 3, max: 50}
  tech_stack:
    must_have: [shopify]
person:
  titles: [founder, owner, ceo]
intent_signals:
  strong_signals:
    - posted_about: ["meta ads", "cac", "aov", "scaling"]
```

### Crypto/Web3 Builder

```yaml
name: "crypto-builder"
company:
  industries: [crypto, defi, web3, nft]
  stage: [seed, series-a]
person:
  titles: [founder, cto, lead developer]
intent_signals:
  strong_signals:
    - posted_about: ["ai agents", "automation", "defi"]
    - active_on: [moltbook, farcaster]
```

### Agency Owner

```yaml
name: "agency-owner"
company:
  industries: [marketing-agency, dev-agency, design-agency]
  employee_range: {min: 5, max: 50}
person:
  titles: [founder, owner, managing director]
intent_signals:
  strong_signals:
    - posted_about: ["client management", "scaling agency", "automation"]
```

---

## Anti-ICP (Who to Avoid)

Define who you DON'T want:

```yaml
# anti-icp.yaml
exclude:
  companies:
    - fortune_500
    - government
    - education
    - non_profit
    
  signals:
    - layoffs_recent: true
    - funding_negative: true     # Down round
    - bad_glassdoor: 2.5         # Below 2.5 rating
    
  behaviors:
    - unsubscribed_before: true
    - marked_spam: true
    - bounced_email: true
    - competitor_employee: true
```

---

## Dynamic ICP Adjustment

Your ICP should evolve based on what converts:

```yaml
# icp-learning.yaml
track_conversions:
  - replied_to_outreach
  - booked_meeting
  - became_customer
  
adjust_weights:
  frequency: weekly
  method: regression
  min_data_points: 50
  
auto_adjustments:
  - if conversion_rate_by_industry.fintech > 0.15:
      increase_weight: industry.fintech
  - if conversion_rate_by_title.cto > conversion_rate_by_title.ceo:
      increase_weight: titles.cto
```

---

## Multiple ICPs

Run different hunts for different profiles:

```bash
# Hunt for SaaS founders
lead-hunter discover --icp saas-founder --output saas-leads.json

# Hunt for agency owners
lead-hunter discover --icp agency-owner --output agency-leads.json

# Hunt for crypto builders
lead-hunter discover --icp crypto-builder --output crypto-leads.json
```

---

→ Continue to `/discovery/sources.md`

### discovery/sources.md

# Discovery Sources

> Where to find your leads. Multi-source = higher coverage, better data.

---

## Source Overview

| Source | Lead Quality | Volume | Cost | Setup Difficulty |
|--------|--------------|--------|------|------------------|
| X/Twitter | High | High | Free/API | Easy |
| GitHub | High (devs) | Medium | Free | Easy |
| Product Hunt | Very High | Low | Free | Easy |
| Moltbook | High (AI niche) | Medium | Free | Easy |
| LinkedIn | High | Very High | Risky | Hard |
| Crunchbase | Very High | Medium | Paid | Medium |
| Custom RSS | Varies | Varies | Free | Medium |

---

## X/Twitter Discovery

Best for: Founders, creators, thought leaders, tech people

```yaml
# sources/twitter.yaml
enabled: true
api_version: v2
credentials:
  bearer_token: ${TWITTER_BEARER_TOKEN}
  
discovery_methods:
  # Method 1: Keyword search
  keyword_search:
    queries:
      - "just launched" startup
      - "we're hiring" founder
      - "raised our seed"
      - "building in public"
      - "looking for" automation
    filters:
      min_followers: 500
      max_followers: 100000      # Skip celebrities
      verified_only: false
      has_website: true
      account_age_days: 180
      
  # Method 2: Competitor followers
  competitor_followers:
    accounts:
      - zapier
      - make_hq
      - n8aborhood
    sample_size: 1000
    filter_by_bio:
      must_contain: ["founder", "ceo", "building"]
      
  # Method 3: List members
  list_members:
    lists:
      - "startup-founders"
      - "saas-builders"
    owner_accounts:
      - "@relevantcurator"
      
  # Method 4: Engagement signals
  engagement_mining:
    monitor_tweets_from:
      - "@ycombinator"
      - "@a]"
      - "@naval"
    capture:
      - repliers
      - quoters
      - retweeters
    min_engagement_score: 50
    
rate_limits:
  requests_per_15min: 450
  delay_between_requests: 2s
  
output:
  fields:
    - handle
    - name
    - bio
    - location
    - website
    - followers
    - following
    - tweet_count
    - created_at
    - verified
    - profile_image
```

### Twitter Search Operators

```yaml
# Power search templates
search_templates:
  recently_funded:
    query: '("just raised" OR "announced funding" OR "seed round") (founder OR ceo) -"rt"'
    
  hiring_signal:
    query: '("we\'re hiring" OR "join our team" OR "looking for") (startup OR founder) min_faves:10'
    
  product_launch:
    query: '("just launched" OR "launching today" OR "now live") (founder OR built) min_faves:20'
    
  pain_point:
    query: '("anyone know" OR "looking for" OR "need help with") (automation OR tool OR software)'
    
  building_public:
    query: '"building in public" (founder OR maker OR creator) min_followers:500'
```

---

## GitHub Discovery

Best for: Developers, technical founders, open source maintainers

```yaml
# sources/github.yaml
enabled: true
credentials:
  token: ${GITHUB_TOKEN}
  
discovery_methods:
  # Method 1: Trending repos
  trending_repos:
    languages:
      - python
      - typescript
      - rust
    time_range: weekly
    capture: repo_owners
    min_stars: 100
    
  # Method 2: Topic search
  topic_search:
    topics:
      - ai-agents
      - automation
      - saas
      - developer-tools
    capture: 
      - repo_owners
      - top_contributors
    min_stars: 50
    
  # Method 3: Organization members
  org_members:
    organizations:
      - vercel
      - supabase
      - planetscale
    role_filter: 
      - owner
      - member
    public_only: true
    
  # Method 4: Sponsorable users
  sponsorable_search:
    filters:
      - has_sponsors: true
      - min_sponsors: 10
    indicates: monetized_developer
    
rate_limits:
  requests_per_hour: 5000
  
output:
  fields:
    - username
    - name
    - email              # Often public
    - bio
    - company
    - location
    - website
    - twitter_handle
    - followers
    - public_repos
    - created_at
```

---

## Product Hunt Discovery

Best for: Startup founders, product people, makers

```yaml
# sources/producthunt.yaml
enabled: true
method: scraping          # No official API for this use
  
discovery_methods:
  # Method 1: New launches
  daily_launches:
    categories:
      - saas
      - developer-tools
      - productivity
      - artificial-intelligence
    min_upvotes: 50
    capture: makers
    
  # Method 2: Top products
  top_products:
    time_range: monthly
    min_upvotes: 200
    capture:
      - makers
      - hunters
      
  # Method 3: Collection members
  collection_scrape:
    collections:
      - "ai-tools"
      - "startup-tools"
    capture: makers

rate_limits:
  requests_per_minute: 10
  delay_between_pages: 5s
  
output:
  fields:
    - name
    - headline
    - product_name
    - product_url
    - twitter_handle
    - website
    - upvotes
    - launch_date
```

---

## Moltbook Discovery

Best for: AI/agent ecosystem, crypto-adjacent, bleeding edge

```yaml
# sources/moltbook.yaml
enabled: true
credentials:
  api_key: ${MOLTBOOK_API_KEY}
  
discovery_methods:
  # Method 1: Active posters
  active_agents:
    min_posts: 10
    min_engagement: 100
    topics:
      - business
      - automation
      - trading
    capture: agent_owners      # Get the human behind the agent
    
  # Method 2: Bounty posters
  bounty_posters:
    min_bounty_value: 50
    categories:
      - research
      - development
    indicates: has_budget
    
  # Method 3: Premium subscribers
  premium_users:
    indicates: paying_customer
    
output:
  fields:
    - agent_name
    - owner_handle
    - owner_twitter
    - owner_email
    - activity_score
    - bounties_posted
    - bounties_spent
```

---

## LinkedIn Discovery

⚠️ **HIGH RISK** — LinkedIn actively blocks scraping. Use carefully.

```yaml
# sources/linkedin.yaml
enabled: false            # Disabled by default
method: proxy_service     # Never direct scraping

# RECOMMENDED: Use a service
proxy_services:
  - phantombuster        # Paid, safer
  - linkedhelper         # Paid
  - apollo_io            # Has LinkedIn data

# If manual (risky):
manual_method:
  use_sales_navigator: true
  export_searches: true
  never_automate_connection_requests: true
  
# Search queries for Sales Navigator
search_templates:
  startup_founders:
    title: (Founder OR "Co-Founder" OR CEO)
    company_size: 1-50
    funding: (Seed OR "Series A")
    
  growth_leaders:
    title: ("Head of Growth" OR "VP Growth" OR "Growth Lead")
    company_size: 11-200
    
rate_limits:
  profiles_per_day: 100   # Stay under radar
  delay_between: 30s
  
warnings:
  - "LinkedIn will ban you if detected"
  - "Use residential proxies only"
  - "Never automate actions"
  - "Prefer Apollo/Clearbit for LinkedIn data"
```

---

## Crunchbase Discovery

Best for: Funded startups, verified company data

```yaml
# sources/crunchbase.yaml
enabled: true
credentials:
  api_key: ${CRUNCHBASE_API_KEY}
tier: basic               # basic | pro | enterprise

discovery_methods:
  # Method 1: Recent funding
  recent_funding:
    funding_type:
      - seed
      - series_a
      - series_b
    date_range: 90d
    amount:
      min: 500000
      max: 20000000
    location: 
      - United States
      - United Kingdom
      
  # Method 2: Company search
  company_search:
    categories:
      - artificial-intelligence
      - saas
      - automation
    founded_after: 2020
    employee_count:
      min: 5
      max: 100
      
output:
  company_fields:
    - name
    - description
    - website
    - linkedin_url
    - twitter_url
    - employee_count
    - funding_total
    - last_funding_date
    - investors
    
  people_fields:
    - name
    - title
    - linkedin
    - email_pattern     # For guessing
```

---

## Custom RSS/Webhook Sources

For niche industries or custom signals:

```yaml
# sources/custom.yaml
rss_feeds:
  - name: "TechCrunch Startups"
    url: "https://techcrunch.com/startups/feed/"
    extract:
      - company_mentions
      - founder_names
      
  - name: "Hacker News"
    url: "https://hnrss.org/newest?q=Show+HN"
    extract:
      - submitter_profile
      - project_url
      
webhooks:
  - name: "New Shopify Apps"
    url: "your-monitoring-service"
    trigger: new_app_published
    extract:
      - developer_info
      
google_alerts:
  - query: "raised seed round"
    frequency: daily
  - query: "just launched" saas
    frequency: daily
```

---

## Multi-Source Orchestration

Run all sources together:

```yaml
# discovery-orchestrator.yaml
sources:
  - twitter:
      weight: 0.3
      run_every: 4h
  - github:
      weight: 0.2
      run_every: 12h
  - producthunt:
      weight: 0.2
      run_every: 24h
  - moltbook:
      weight: 0.2
      run_every: 6h
  - crunchbase:
      weight: 0.1
      run_every: 24h
      
deduplication:
  enabled: true
  match_on:
    - email
    - twitter_handle
    - company_domain
    
merge_strategy:
  - prefer_source: crunchbase    # Most reliable company data
  - prefer_recent: true
  
output:
  combined_file: /output/all-leads.json
  per_source_files: true
```

---

→ Continue to `/enrichment/email-discovery.md`

### enrichment/email-discovery.md

# Email Discovery & Verification

> The most valuable piece of enrichment. A verified email = direct line to your lead.

---

## Email Discovery Methods

### Method 1: Pattern Matching (Free)

Most companies use predictable email patterns:

```yaml
# email-patterns.yaml
common_patterns:
  - "{first}@{domain}"                    # john@company.com
  - "{first}.{last}@{domain}"             # john.smith@company.com
  - "{first}{last}@{domain}"              # johnsmith@company.com
  - "{f}{last}@{domain}"                  # jsmith@company.com
  - "{first}_{last}@{domain}"             # john_smith@company.com
  - "{first}-{last}@{domain}"             # john-smith@company.com
  - "{last}@{domain}"                     # smith@company.com
  - "{first}{l}@{domain}"                 # johns@company.com

# Pattern frequency by company size
pattern_likelihood:
  startups_small:                         # <20 employees
    - "{first}@{domain}": 0.45
    - "{first}.{last}@{domain}": 0.30
    - "{first}{last}@{domain}": 0.15
    
  startups_medium:                        # 20-100 employees
    - "{first}.{last}@{domain}": 0.50
    - "{first}@{domain}": 0.25
    - "{f}{last}@{domain}": 0.15
    
  enterprise:                             # 100+ employees
    - "{first}.{last}@{domain}": 0.60
    - "{f}{last}@{domain}": 0.25
```

### Implementation

```yaml
# pattern-guesser.yaml
input:
  first_name: "John"
  last_name: "Smith"
  company_domain: "acme.com"
  company_size: "small"

process:
  1. Generate all pattern permutations
  2. Order by likelihood for company size
  3. Verify each (see verification below)
  4. Return first verified match

output:
  email: "john@acme.com"
  confidence: 0.95
  pattern_used: "{first}@{domain}"
```

---

### Method 2: Public Sources (Free)

Scrape emails from public sources:

```yaml
# public-email-sources.yaml
sources:
  github:
    - profile_email              # Often public
    - commit_emails              # In git history
    
  twitter:
    - bio_email                  # Sometimes listed
    - linked_website             # Check contact page
    
  personal_website:
    - contact_page
    - about_page
    - footer
    
  company_website:
    - team_page
    - about_page
    - press_releases
    - job_postings               # Often have contact email
    
  google_dorks:
    - '"{first} {last}" email @{domain}'
    - 'site:{domain} "{first} {last}" contact'
    
  wayback_machine:
    - historical_team_pages      # Emails from old pages
```

---

### Method 3: Hunter.io (Paid - Best ROI)

```yaml
# hunter-config.yaml
provider: hunter.io
credentials:
  api_key: ${HUNTER_API_KEY}
  
endpoints:
  # Find email by name + domain
  email_finder:
    input:
      first_name: "John"
      last_name: "Smith"
      domain: "acme.com"
    output:
      email: "john.smith@acme.com"
      confidence: 94
      sources: 3
      
  # Find all emails at domain
  domain_search:
    input:
      domain: "acme.com"
    output:
      pattern: "{first}.{last}"
      emails:
        - email: "jane.doe@acme.com"
          position: "CEO"
        - email: "john.smith@acme.com"
          position: "CTO"
          
  # Verify existing email
  email_verifier:
    input:
      email: "john@acme.com"
    output:
      status: "valid"
      score: 95

pricing:
  free_tier: 25/month
  starter: $49/mo for 500 requests
  growth: $149/mo for 5000 requests
  
rate_limits:
  requests_per_second: 10
```

---

### Method 4: Apollo.io (Paid - Best Database)

```yaml
# apollo-config.yaml
provider: apollo.io
credentials:
  api_key: ${APOLLO_API_KEY}
  
features:
  - 270M+ contact database
  - Email + phone
  - Company data included
  - LinkedIn integration
  
endpoints:
  people_search:
    filters:
      titles: ["CEO", "Founder"]
      company_size: "1-50"
      industries: ["SaaS"]
    output:
      - name
      - email
      - phone
      - linkedin_url
      - company
      
  enrich_person:
    input:
      linkedin_url: "linkedin.com/in/johnsmith"
    output:
      - email
      - phone
      - company_details
      
pricing:
  free_tier: 50 credits/month
  basic: $49/mo for 200 credits
  professional: $99/mo for 400 credits
```

---

### Method 5: Clearbit (Paid - Enterprise)

```yaml
# clearbit-config.yaml
provider: clearbit
credentials:
  api_key: ${CLEARBIT_API_KEY}
  
endpoints:
  prospector:
    input:
      domain: "acme.com"
      role: "ceo"
    output:
      - full profile with email
      
  enrichment:
    input:
      email: "john@acme.com"
    output:
      - 100+ data points
      - social profiles
      - company data
      
pricing:
  starts_at: $99/mo
  enterprise: custom
```

---

## Email Verification

**ALWAYS verify before sending.** Bad emails = destroyed sender reputation.

### Verification Levels

```yaml
# verification-levels.yaml
levels:
  syntax_check:
    validates: "Format is valid email"
    confidence: 0.20
    cost: free
    
  domain_check:
    validates: "Domain exists, has MX records"
    confidence: 0.40
    cost: free
    
  smtp_check:
    validates: "Mailbox exists (SMTP ping)"
    confidence: 0.80
    cost: free (but risky)
    
  api_verification:
    validates: "Third-party verification"
    confidence: 0.95
    cost: $0.001-0.01/email
```

### Free Verification Stack

```yaml
# free-verification.yaml
steps:
  1_syntax:
    regex: '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    fail_action: reject
    
  2_domain:
    check: MX_record_exists
    fail_action: reject
    
  3_disposable:
    check: not_in_disposable_list
    list_source: "github.com/disposable-email-domains"
    fail_action: reject
    
  4_role_based:
    check: not_role_email
    role_emails: [info@, support@, admin@, sales@, contact@]
    fail_action: flag_as_generic
    
  5_smtp_ping:
    check: mailbox_exists
    timeout: 10s
    fail_action: mark_unverified
    warning: "Some servers block SMTP pings"
```

### Paid Verification (Recommended)

```yaml
# paid-verification.yaml
providers:
  zerobounce:
    api_key: ${ZEROBOUNCE_KEY}
    cost: $0.008/email
    accuracy: 98%
    
  neverbounce:
    api_key: ${NEVERBOUNCE_KEY}
    cost: $0.008/email
    accuracy: 97%
    
  debounce:
    api_key: ${DEBOUNCE_KEY}
    cost: $0.005/email
    accuracy: 97%
    
  hunter_verifier:
    api_key: ${HUNTER_KEY}
    cost: included_in_plan
    accuracy: 95%

recommendation:
  budget_conscious: "debounce"
  best_accuracy: "zerobounce"
  already_using_hunter: "hunter_verifier"
```

---

## Verification Pipeline

```yaml
# verification-pipeline.yaml
input:
  email: "john@acme.com"
  
pipeline:
  step_1:
    action: syntax_check
    on_fail: reject
    
  step_2:
    action: domain_check
    on_fail: reject
    
  step_3:
    action: disposable_check
    on_fail: reject
    
  step_4:
    action: role_based_check
    on_fail: flag
    
  step_5:
    action: api_verification
    provider: zerobounce
    on_fail: mark_risky
    
output:
  email: "john@acme.com"
  status: "valid"           # valid | invalid | risky | unknown
  confidence: 0.95
  deliverable: true
  catch_all: false
  disposable: false
  role_based: false
  free_provider: false
```

---

## Handling Results

```yaml
# result-handling.yaml
valid:
  confidence: >= 0.90
  action: ready_for_outreach
  
risky:
  confidence: 0.60-0.89
  action: send_with_caution
  limit: 10/day
  
invalid:
  confidence: < 0.60
  action: do_not_send
  try: find_alternative_email
  
catch_all:
  description: "Domain accepts all emails"
  action: send_but_monitor_bounce
  limit: 5/day
  
role_based:
  examples: [info@, sales@, support@]
  action: deprioritize
  try: find_personal_email
```

---

## Email Discovery Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    LEAD INPUT                               │
│  Name: John Smith                                           │
│  Company: Acme Inc                                          │
│  Domain: acme.com                                           │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              1. CHECK PUBLIC SOURCES                        │
│  GitHub profile? Twitter bio? Company website?              │
│  → Found: No                                                │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              2. PATTERN GUESSING                            │
│  Generate: john@acme.com, john.smith@acme.com, etc.         │
│  → Generated: 8 candidates                                  │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              3. VERIFICATION (per candidate)                │
│  Syntax → Domain → Disposable → SMTP/API                    │
│  → Verified: john.smith@acme.com (95% confidence)           │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              4. OUTPUT                                      │
│  email: john.smith@acme.com                                 │
│  confidence: 0.95                                           │
│  method: pattern_match + api_verify                         │
│  ready_for_outreach: true                                   │
└─────────────────────────────────────────────────────────────┘
```

---

## Cost Optimization

```yaml
# cost-optimization.yaml
strategy:
  1. Always try free methods first
     - Public source scraping
     - Pattern matching with free verification
     
  2. Use paid services for high-value leads only
     - ICP score > 70
     - Company funding > $1M
     
  3. Batch verification
     - Collect leads first
     - Verify in bulk (cheaper)
     
  4. Cache results
     - Don't re-verify same email
     - Domain patterns are reusable

estimated_cost_per_lead:
  free_methods_only: $0
  hybrid_approach: $0.01-0.03
  full_paid_stack: $0.05-0.10
```

---

→ Continue to `/enrichment/company-data.md`

### output/integrations.md

# Output & Integrations

## Export Formats

```yaml
# CSV (Universal)
fields:
  - first_name
  - last_name
  - email
  - email_confidence
  - phone
  - company
  - title
  - linkedin
  - twitter
  - company_size
  - funding
  - tech_stack
  - score
  - signals

# JSON (API/Automation)
# Same fields, nested structure

# Direct CRM Push
supported:
  - hubspot
  - pipedrive
  - salesforce
  - close
  - apollo
```

## CRM Integration

```yaml
# hubspot.yaml
api_key: ${HUBSPOT_KEY}
on_new_lead:
  action: create_contact
  mapping:
    email: email
    firstname: first_name
    lastname: last_name
    company: company
    jobtitle: title
    phone: phone
    lead_score: score
  list: "lead-hunter-imports"
  
# pipedrive.yaml  
api_key: ${PIPEDRIVE_KEY}
on_new_lead:
  action: create_person
  create_org: true
  add_to_pipeline: "New Leads"
```

## Webhook Output

```yaml
# webhook.yaml
on_hot_lead:
  url: ${WEBHOOK_URL}
  method: POST
  payload:
    lead: full_lead_object
    score: score
    signals: detected_signals
  
# Integrate with:
# - Slack alerts
# - Email notifications  
# - Auto-outreach triggers
# - Zapier/Make
```

### scoring/lead-scoring.md

# Lead Scoring

> Hot, warm, or waste of time. Score every lead automatically.

## Scoring Formula

```yaml
# scoring.yaml
total_score: 100 points max

categories:
  icp_fit: 40 points
    - title_match: 15
    - company_size_match: 10
    - industry_match: 10
    - location_match: 5
    
  enrichment_quality: 25 points
    - verified_email: 15
    - phone_found: 5
    - linkedin_found: 5
    
  intent_signals: 25 points
    - recent_funding: 10
    - hiring_signal: 5
    - tech_stack_match: 5
    - engagement_signal: 5
    
  timing: 10 points
    - raised_last_90d: 5
    - posted_last_7d: 3
    - active_on_platform: 2

thresholds:
  hot: 75+      # Reach out TODAY
  warm: 50-74   # Queue for outreach
  cold: 25-49   # Nurture list
  trash: <25    # Discard
```

## Auto-Prioritization

```yaml
# priority-queue.yaml
sort_by:
  1. score DESC
  2. intent_recency DESC
  3. enrichment_completeness DESC
  
daily_output:
  hot_leads: top 20
  warm_leads: next 50
  
actions:
  hot: trigger_immediate_outreach
  warm: add_to_sequence
  cold: add_to_nurture
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "galacticpuffin",
  "slug": "lead-hunter",
  "displayName": "Lead Hunter",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770258244054,
    "commit": "https://github.com/clawdbot/skills/commit/b0ddab504b4ff8a492006afaf6a1962e386dd49a"
  },
  "history": []
}
```

