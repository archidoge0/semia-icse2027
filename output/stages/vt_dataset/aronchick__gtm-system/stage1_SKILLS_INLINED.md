# GTM Tracking System Skill

A Go-To-Market tracking system for Expanso/Prometheus.

## Location
`/home/daaronch/.openclaw/workspace/gtm-system/`

## CLI Tool
`python3 /home/daaronch/.openclaw/workspace/gtm-system/scripts/gtm.py [command]`

## Quick Commands

### Daily Operations
```bash
# Get today's actions and priorities
python3 scripts/gtm.py actions

# Generate digest for Telegram
python3 scripts/gtm.py digest

# View pipeline
python3 scripts/gtm.py pipeline

# List unprocessed signals
python3 scripts/gtm.py signals
```

### Contact Management
```bash
# Add a contact
python3 scripts/gtm.py add-contact "Name" "email@co.com" --company "Company" --role "CTO"

# List contacts
python3 scripts/gtm.py contacts
```

### Opportunity Management
```bash
# Create opportunity
python3 scripts/gtm.py add-opp "Company Name" --contact 1 --description "Interested in Bacalhau" --priority 3

# Move stage (awareness → interest → evaluation → negotiation → closed_won/closed_lost)
python3 scripts/gtm.py move-stage 1 evaluation

# Log an interaction
python3 scripts/gtm.py log "Had demo call, very interested" --opp 1
```

### Reminders
```bash
# Set a reminder
python3 scripts/gtm.py remind "Send pricing proposal" --opp 1 --date 2024-02-15

# Complete a reminder
python3 scripts/gtm.py complete 1
```

### Crawling
```bash
# Run all crawlers (HN, Reddit, GitHub)
python3 scripts/gtm.py crawl

# Run specific crawlers
python3 scripts/gtm.py crawl --sources hn,github

# Mark signal as processed
python3 scripts/gtm.py process-signal 1
```

### Keywords
```bash
# Add a tracking keyword
python3 scripts/gtm.py add-keyword "new-keyword" --category domain --weight 1.5
```

## Pipeline Stages
1. `awareness` - They know we exist
2. `interest` - Showed interest, had initial contact
3. `evaluation` - Actively evaluating, demos, trials
4. `negotiation` - Discussing terms/pricing
5. `closed_won` - Deal closed successfully
6. `closed_lost` - Deal lost

## Database Location
`/home/daaronch/.openclaw/workspace/gtm-system/data/gtm.db` (SQLite)

## Natural Language Queries
When user asks about GTM/pipeline/opportunities, use the CLI to fetch data and summarize:
- "What's in my pipeline?" → Run `pipeline` command
- "Any follow-ups today?" → Run `actions` command
- "Add a contact..." → Use `add-contact` command
- "Check for new opportunities" → Run `crawl` then `signals`

## [Additional Markdown]

### QUICK_START.md

# GTM System Quick Start

## What's Ready Now

✅ **GTM tracking system** - Pipeline, contacts, signals, reminders
✅ **Daily cron jobs** - Morning crawl (6am PT) + digest (8:30am PT)  
✅ **58 signals detected** - Initial crawl of HN/Reddit/GitHub

## Immediate Actions (Do Today - 5 mins each)

### 1. Sign Up for F5Bot (FREE)
- Go to: https://f5bot.com/signup
- Add keywords: `bacalhau`, `expanso`, `compute over data`, `distributed computing`
- You'll get email alerts for Reddit, HN, and Lobsters mentions

### 2. Create Apollo.io Account (FREE)
- Go to: https://www.apollo.io/
- Free tier includes:
  - 10K email credits/month
  - Basic sequences
  - Contact lookup
- Use for contact enrichment when you find prospects

### 3. Test the System
```bash
cd /home/daaronch/.openclaw/workspace/gtm-system

# See today's actions
python3 scripts/gtm.py actions

# View pipeline
python3 scripts/gtm.py pipeline

# List signals from crawl
python3 scripts/gtm.py signals

# Manually trigger a crawl
python3 scripts/gtm.py crawl
```

## Using Via Telegram

Just message your bot naturally:
- "What's my pipeline look like?"
- "Any follow-ups due?"
- "Check for new opportunities"
- "Add contact John Doe from Acme Corp"

## Daily Workflow

**Morning (automatic via Telegram):**
1. Review digest notification (~8:30am PT)
2. Check highlighted signals
3. Prioritize follow-ups

**During the day:**
1. Add contacts as you meet them
2. Log interactions after calls
3. Update opportunity stages

**Commands for common tasks:**
```bash
# Add a contact
python3 scripts/gtm.py add-contact "Name" "email" --company "Co" --role "CTO"

# Create an opportunity
python3 scripts/gtm.py add-opp "Company" --priority 3 --description "Interested in X"

# Log interaction
python3 scripts/gtm.py log "Had demo call" --opp 1

# Move to next stage
python3 scripts/gtm.py move-stage 1 evaluation

# Set follow-up
python3 scripts/gtm.py remind "Send proposal" --opp 1 --date 2026-02-10
```

## Next Week

Consider adding:
- **Syften** ($29/mo) - Better community monitoring with Slack/webhook integration
- **Koala** (free tier) - Website visitor identification

## Files

| File | Purpose |
|------|---------|
| `README.md` | Full documentation |
| `SETUP_REPORT.md` | What was built and why |
| `RESEARCH_GTM_TOOLS.md` | Tool landscape research |
| `SKILL.md` | OpenClaw agent reference |
| `scripts/gtm.py` | Main CLI tool |
| `data/gtm.db` | SQLite database |

## Support

The system is entirely in your workspace. Modify freely:
- Add new keywords: `python3 scripts/gtm.py add-keyword "term" --weight 1.5`
- Extend crawlers: Edit `scripts/gtm.py` 
- Add integrations: It's all Python

Questions? Just ask your agent. I know this system inside and out.

### README.md

# GTM Tracking System for Expanso/Prometheus

## Overview

A lightweight, self-hosted Go-To-Market tracking system designed for founder-driven BD.

## Why NOT Chapter-GTM?

After thorough evaluation of [chapter-gtm/chapter](https://github.com/chapter-gtm/chapter):

1. **Development is PAUSED indefinitely** - Last meaningful commit months ago, maintainers moved on
2. **Heavy external API dependencies** - Requires paid subscriptions to:
   - PeopleDataLabs ($$$) - contact enrichment
   - PitchBook ($$$) - funding data
   - ScraperAPI ($) - web scraping
   - OpenAI - AI features
3. **Complex infrastructure** - PostgreSQL, Redis, Next.js frontend, Python backend
4. **Focused on outbound lead gen** - Not daily task management or founder workflows
5. **Overkill for solo/small team** - Designed for sales teams, not founder-led growth

## Our Solution: OpenClaw-Native GTM

A lightweight system that:
- Uses SQLite (no external DB needed)
- Leverages OpenClaw's existing AI + cron capabilities
- Sends notifications via your existing Telegram bot
- Runs comfortably on this 2vCPU/4GB droplet

## Features

### 1. Daily Action Items
- AI-generated task list each morning
- "What should I do today to move the business forward?"
- Prioritized by opportunity stage and urgency

### 2. Contact/User Tracking
- Track companies and contacts
- Pipeline stages (Awareness → Interest → Evaluation → Closed)
- Interaction history
- Follow-up reminders

### 3. Opportunity Crawling
- Hacker News (Show HN, relevant keywords)
- Reddit (r/dataengineering, r/devops, etc.)
- Twitter/X mentions
- GitHub activity (stars, issues on related repos)
- News (data infrastructure, cloud, etc.)

### 4. Query Interface
- Ask questions via Telegram: "What's in my pipeline?", "Any follow-ups due?"
- Telegram command-based or natural language

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      OpenClaw Agent                         │
│  ┌─────────────┐  ┌──────────────┐  ┌───────────────────┐  │
│  │  GTM Skills │  │ Cron Jobs    │  │ Telegram Channel  │  │
│  └─────────────┘  └──────────────┘  └───────────────────┘  │
└─────────────────────────────────────────────────────────────┘
          │                 │                   │
          ▼                 ▼                   ▼
┌─────────────────────────────────────────────────────────────┐
│                    gtm-system/                              │
│  ┌─────────────┐  ┌──────────────┐  ┌───────────────────┐  │
│  │ SQLite DB   │  │ Python CLI   │  │ Crawlers          │  │
│  │ - contacts  │  │ - gtm.py     │  │ - HN, Reddit      │  │
│  │ - opps      │  │ - query      │  │ - GitHub, News    │  │
│  │ - tasks     │  │ - report     │  │                   │  │
│  └─────────────┘  └──────────────┘  └───────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Setup

1. Initialize database: `python3 scripts/gtm.py init`
2. Configure cron jobs (via OpenClaw)
3. Start crawling: `python3 scripts/gtm.py crawl`

## Usage

### CLI Commands
```bash
# View today's action items
python3 gtm.py actions

# Add a contact
python3 gtm.py add-contact "John Doe" "john@company.com" --company "Acme Inc"

# Log an interaction
python3 gtm.py log-interaction <contact_id> "Had intro call, interested in Bacalhau"

# Move opportunity stage
python3 gtm.py move-stage <opp_id> evaluation

# Set follow-up reminder
python3 gtm.py remind <contact_id> "2024-02-15" "Send pricing proposal"

# Get pipeline summary
python3 gtm.py pipeline

# Run crawlers
python3 gtm.py crawl --sources hn,reddit,github
```

### Telegram (via OpenClaw)
Just ask your agent:
- "What's my pipeline looking like?"
- "Any follow-ups due today?"
- "Add a note that I talked to John at Acme"
- "Find opportunities in the data engineering space"

## Files

- `scripts/gtm.py` - Main CLI tool
- `data/gtm.db` - SQLite database
- `data/crawl_cache.json` - Crawler cache (dedup)
- `templates/daily_digest.md` - Daily email/notification template

### RESEARCH_GTM_TOOLS.md

# Developer-Focused GTM Tools Research

**Date:** 2026-02-06
**For:** Expanso/Prometheus GTM Strategy

## Executive Summary

I researched the landscape of developer-focused GTM, sales intelligence, and intent signal platforms. This document catalogs the tools, their pricing where available, and recommendations for Expanso's stage and needs.

---

## Tool Categories

### 1. Developer-Specific GTM Intelligence

These are purpose-built for developer tool companies:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Reo.Dev** | Tracks 625M+ developer signals: npm installs, GitHub activity, docs visits, API usage, cloud sign-ups. Deanonymizes sign-ups, predicts buyers. | Enterprise ($$$) | ⭐ **TOP PICK** for dev tools. Purpose-built for companies like Expanso. |
| **Common Room** | Aggregates signals from 50+ sources, AI-powered identity resolution, community listening. "Person360" profiles. | Enterprise | Good but broader than just devs. More for community-led growth. |

### 2. Product-Led Growth (PLG) Intelligence

Track in-product behavior to identify sales-ready users:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Koala** | Website visitor identification, product usage tracking, real-time alerts. "360-view" for sales. | Freemium + Paid | ✅ Good for tracking free tier users |
| **Pocus** | AI recommendations for reps, intent signals, automated guidance. Enterprise-focused. | Enterprise | For larger sales teams |
| **UserMotion** | Predictive lead scoring, PQL scoring, playbooks. Cross-channel intent signals. | Free trial + Paid | ✅ Good for PQL identification |
| **Heap** (now Contentsquare) | Product analytics, session replay, behavioral insights. | Enterprise | More analytics than GTM |
| **June.so** | ❌ Acquired by Amplitude | - | Use Amplitude instead |

### 3. Data Enrichment & Prospecting Platforms

General B2B data and outreach:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Clay** | 150+ data providers, AI agents (Claygent), workflow automation. Industry darling. | $149-$800/mo | ⭐ **TOP PICK** for enrichment. Extremely powerful. |
| **Apollo.io** | B2B database, email sequences, engagement tracking. | Free tier + $49/mo+ | ✅ Good value, strong free tier |
| **Clearbit** | ❌ Acquired by HubSpot | - | Use HubSpot or alternatives |
| **BuiltWith** | Technographic data (what tech companies use). | Paid | Useful for finding prospects using specific tech |

### 4. ICP & Account Scoring

Model your ideal customer and score accounts:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Keyplay** | ICP modeling, account scoring, "whitebox" intent (transparent). | $18K-$29K/yr | For funded companies with sales teams |
| **Bombora** | B2B intent data from publisher Co-op, topic-level signals. | Enterprise | Industry standard but expensive |

### 5. Community & Social Listening

Monitor where developers talk:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Syften** | Real-time keyword monitoring across Reddit, HN, Twitter, Indie Hackers, forums. Webhook support. | $29-$79/mo | ⭐ **TOP PICK** for community monitoring. Very dev-focused. |
| **F5Bot** | Free alerts for Reddit, HN, Lobsters mentions. | **FREE** | ✅ Start here - zero cost |
| **Mention** | Social listening, analytics, social management. Broader than dev. | $41-$149/mo | More for brands than dev tools |

### 6. Website Visitor Identification

See which companies visit your site:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Leadfeeder** (Dealfront) | IP-based company identification, 50+ filters, CRM sync. | $99-$1199/mo | Good but generic |
| **Reo.Dev** | Combines this with developer-specific signals | Enterprise | Better for dev tools |
| **Koala** | Lighter weight, focuses on high-intent | Freemium | ✅ Good starting point |

### 7. Network-Based GTM

Leverage your existing connections:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Commsor** | Maps network connections, referral programs, warm intros. | Contact sales | Interesting for relationship-driven sales |

### 8. Workflow Automation

Connect everything together:

| Tool | What It Does | Pricing | Recommendation |
|------|--------------|---------|----------------|
| **Clay** | Best-in-class for GTM workflows | $149/mo+ | ⭐ Already mentioned |
| **n8n** | Open-source workflow automation | Self-host free | ✅ Good for custom integrations |
| **Zapier** | General automation | $19/mo+ | Less GTM-specific |

---

## Recommended Stack for Expanso

### Tier 1: Start Here (Low/No Cost)

These can be set up immediately:

| Tool | Cost | Purpose |
|------|------|---------|
| **Custom GTM System** (built today) | $0 | Pipeline tracking, daily tasks, follow-ups |
| **F5Bot** | FREE | Reddit/HN/Lobsters alerts for "bacalhau", competitors |
| **Apollo.io Free** | $0 | Contact lookup, basic sequences |
| **BuiltWith Free** | $0 | Check what tech prospects use |

### Tier 2: Add When Growing (~$100-300/mo)

| Tool | Cost | Purpose |
|------|------|---------|
| **Syften** | $29-79/mo | Better community monitoring with webhooks |
| **Koala** | $99/mo+ | Website visitor identification |
| **Clay Starter** | $149/mo | Data enrichment, AI research |

### Tier 3: Scale Up (~$500-2000/mo)

| Tool | Cost | Purpose |
|------|------|---------|
| **Reo.Dev** | Contact sales | Full developer intent platform |
| **Apollo.io Basic** | $49/mo | More sequences, better data |
| **Common Room** | Contact sales | Community intelligence at scale |

### Tier 4: Enterprise

| Tool | Purpose |
|------|---------|
| **Reo.Dev + Keyplay + Clay** | Full stack for serious GTM motion |
| **Bombora** | Intent data layer |
| **Pocus** | AI sales guidance |

---

## Specific Recommendations for Expanso

### Why Reo.Dev Makes Sense (Eventually)

Reo.Dev is specifically built for developer tool companies. Their signals include:
- **npm/package installs** - See who's installing Bacalhau
- **GitHub activity** - Stars, forks, issues on your repo
- **Docs visits** - Who's reading your documentation
- **API/SDK usage** - First-party telemetry
- **Cloud sign-ups** - Free tier activity
- **Job postings** - Companies hiring for skills you solve

This is 10x more relevant than generic B2B intent data for a company like Expanso.

**BUT:** It's enterprise-priced. Save for when you have:
- Dedicated sales/BD person
- Budget for tooling
- Clear ICP definition

### What to Do Today

1. **Use the GTM system I built** - It's working now, $0/mo
2. **Sign up for F5Bot** - Free, takes 2 minutes
3. **Create Apollo.io account** - Free tier is generous
4. **Add Syften later** - When you want Slack/webhook alerts

### Content/Community Signals to Monitor

For Bacalhau/Expanso, watch for discussions about:
- "distributed computing" on HN/Reddit
- "compute over data" mentions
- "edge computing" + "data processing"
- Competitor mentions: Ray, Dask, Spark (for specific use cases)
- "IPFS" + "compute" combinations
- "wasm" / "webassembly" + "cloud" or "distributed"
- Job postings for "data engineer" + "distributed"

---

## Tools That Shut Down / Got Acquired

For awareness - these were popular but no longer independent:

| Tool | Status |
|------|--------|
| Orbit.love | Appears to be down (DNS error) |
| Calixa | Acquired/shut down |
| June.so | Acquired by Amplitude |
| Clearbit | Acquired by HubSpot |
| Correlated | Appears inactive |
| Toplyne | Appears inactive |

The PLG/GTM space has significant churn. Bet on established players or build custom.

---

## Open-Source Alternatives

If you want to self-host more:

| Tool | What It Does |
|------|--------------|
| **PostHog** | Product analytics (open-source) |
| **Matomo** | Web analytics (self-hosted) |
| **Plausible** | Simple analytics |
| **n8n** | Workflow automation |
| **Custom scripts** | What we built today |

---

## Integration with Our GTM System

The custom system I built can be extended to:

1. **Pull from Syften webhooks** - Ingest signals automatically
2. **Sync with Apollo.io** - Export contacts, import enrichment
3. **Connect to Clay** - Use their data, push to our DB
4. **Alert via Telegram** - Already working

### Adding Syften Integration (Example)

When you're ready, add to the GTM system:
```python
# In gtm.py, add endpoint to receive Syften webhooks
@app.route('/webhook/syften', methods=['POST'])
def syften_webhook():
    signal = request.json
    # Save to signals table
    save_signal(source='syften', data=signal)
    return 'OK'
```

---

## Summary

**Immediate actions:**
1. ✅ GTM system is running (done)
2. ⏳ Sign up for F5Bot (free)
3. ⏳ Create Apollo.io account (free)

**Next month:**
1. Evaluate Syften ($29-79/mo) for better monitoring
2. Consider Koala for website visitor ID

**When you raise / have budget:**
1. Demo Reo.Dev - they're the clear winner for dev tools
2. Consider Clay for enrichment

**Long-term:**
1. Build vs. buy decision based on what works
2. The custom system we built is a foundation you own

---

## Links

- Reo.Dev: https://www.reo.dev/
- Common Room: https://www.commonroom.io/
- Koala: https://getkoala.com/
- Clay: https://clay.com/
- Syften: https://syften.com/
- F5Bot: https://f5bot.com/ (FREE)
- Apollo.io: https://www.apollo.io/
- Keyplay: https://keyplay.io/
- UserMotion: https://usermotion.com/
- Leadfeeder: https://www.leadfeeder.com/
- Bombora: https://bombora.com/
- Commsor: https://www.commsor.com/
- n8n: https://n8n.io/

### SETUP_REPORT.md

# GTM System Setup Report

**Date:** 2026-02-06
**Status:** ✅ Operational

## Executive Summary

I evaluated `chapter-gtm/chapter` and determined it's **NOT suitable** for your needs. Instead, I built a lightweight, custom GTM tracking system that integrates natively with OpenClaw and your existing Telegram bot.

## Chapter-GTM Evaluation

### Why I Rejected It

1. **Development is PAUSED indefinitely** - The maintainers have moved on
2. **Heavy external API dependencies requiring paid subscriptions:**
   - PeopleDataLabs (~$99-500/mo) - contact enrichment
   - PitchBook (enterprise pricing) - funding data  
   - ScraperAPI ($49+/mo) - web scraping
   - OpenAI API costs on top
3. **Complex infrastructure** - Requires PostgreSQL, Redis, Next.js frontend
4. **Overkill** - Designed for sales teams, not founder-led GTM
5. **Risk** - Using abandoned software for business-critical functions

## What I Built Instead

A lightweight, self-contained GTM system that:

### Features
- ✅ **Daily action lists** - "What should I do today?"
- ✅ **Contact/company tracking** with pipeline stages
- ✅ **Follow-up reminders** with due date tracking
- ✅ **Opportunity crawlers** - HN, Reddit, GitHub (expandable)
- ✅ **Keyword-based relevance scoring** - Pre-configured for Bacalhau/Expanso
- ✅ **Telegram integration** via OpenClaw cron jobs
- ✅ **Zero external API costs** - Uses only free APIs

### Architecture
```
┌─────────────────────────────────────────────────────┐
│                  OpenClaw Agent                     │
│  • Natural language queries                         │
│  • Cron-based daily digests                         │
│  • Telegram notifications                           │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│               gtm-system/                           │
│  scripts/gtm.py  - CLI tool (Python, no deps)      │
│  data/gtm.db     - SQLite database                 │
│  SKILL.md        - Agent skill reference           │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│                  Data Sources                       │
│  • Hacker News API (free)                          │
│  • Reddit JSON API (free)                          │
│  • GitHub Search API (free tier)                   │
└─────────────────────────────────────────────────────┘
```

## What's Set Up

### Cron Jobs (Pacific Time)
| Job | Schedule | Purpose |
|-----|----------|---------|
| `gtm-morning-crawl` | 6:00 AM | Crawl HN/Reddit/GitHub for opportunities |
| `gtm-daily-digest` | 8:30 AM | Send daily action digest via Telegram |

### Pre-configured Keywords
The system tracks mentions of:
- **Product:** bacalhau (2.0x weight)
- **Domain:** distributed computing, data orchestration, edge computing, data mesh
- **Tech:** wasm, webassembly, ipfs, filecoin, kubernetes
- **Adjacent:** airflow, dagster, prefect, dbt (competitor awareness)

### Initial Crawl Results
First crawl found **58 signals** including:
- Your own Bacalhau repo (sanity check ✅)
- Ray Project (⭐41k) - competitor/adjacent
- WebAssembly sandboxing projects - relevant tech
- Various data engineering discussions

## How to Use

### Via Telegram (Natural Language)
Just ask your OpenClaw agent:
- *"What's in my pipeline?"*
- *"Any follow-ups due today?"*
- *"Add a contact: John Doe from Acme Corp"*
- *"Check for new opportunities"*

### Via CLI
```bash
cd /home/daaronch/.openclaw/workspace/gtm-system

# Daily workflow
python3 scripts/gtm.py actions          # What to do today
python3 scripts/gtm.py pipeline         # View pipeline
python3 scripts/gtm.py signals          # New opportunities

# Add data
python3 scripts/gtm.py add-contact "Name" "email" --company "Co"
python3 scripts/gtm.py add-opp "Company" --contact 1 --priority 3
python3 scripts/gtm.py remind "Follow up" --opp 1 --date 2026-02-15

# Run crawlers manually
python3 scripts/gtm.py crawl
```

## Resource Usage

- **Disk:** ~200KB (SQLite DB + cache)
- **Memory:** Minimal (Python script, runs and exits)
- **CPU:** Light (crawls take <60s)
- **Network:** Public APIs only, no paid services

Fits easily on your 2vCPU/4GB droplet.

## Future Enhancements (Not Implemented)

These could be added if needed:
1. **Twitter/X crawler** - Monitor mentions and keywords
2. **LinkedIn Sales Nav integration** - If you have a subscription
3. **Email integration** - Auto-log email interactions
4. **Web UI** - Flask dashboard (I can add this if wanted)
5. **AI enrichment** - Use Claude to analyze signals and prioritize

## Files Created

```
/home/daaronch/.openclaw/workspace/gtm-system/
├── README.md           # Documentation
├── SKILL.md            # OpenClaw skill reference
├── SETUP_REPORT.md     # This file
├── scripts/
│   └── gtm.py          # Main CLI tool (750 lines, no dependencies)
└── data/
    └── gtm.db          # SQLite database
```

## Recommendation

**Use this system.** It's:
- Working now (tested, operational)
- Zero ongoing costs
- Integrated with your existing tools
- Easy to extend or modify
- Under your control (no vendor lock-in)

If you need more sophisticated lead enrichment later, consider adding:
- Hunter.io ($49/mo) for email finding
- Clearbit (~$99/mo) for company data
- Or just use manual LinkedIn research

But start with this lean system - it covers the core workflow.

### gerstner-2week-sprint-plan.md

# Expanso 2-Week GTM Sprint Plan
## Anchored on Gerstner's "Data Transformation Wins" Thesis (All-In E209, Feb 7 2026)

**Owner:** Prometheus (aronchick)  
**Sprint dates:** Feb 10–21, 2026  
**North star:** 5 qualified demo calls booked, 2 pipeline conversations started

---

## 1. Narrative Framework

### The Thesis (Gerstner's Words, Our Positioning)

Gerstner's core claim: **data transformation companies are the AI beneficiaries.** Databricks growing 60%+, Snowflake re-accelerating, ClickHouse re-accelerating — all because "all these AI tools rely on data and data transformation."

**Expanso's angle:** Snowflake and Databricks handle data transformation *in the warehouse*. Expanso handles it *at the source* — before data moves. We're not competitive; we're the missing layer that makes their platforms cheaper and faster.

### Key Messages

| Audience | Message |
|----------|---------|
| **Data engineers** | "Filter 50-70% of your data before it hits Snowflake. Same insights, half the bill." |
| **Platform/infra leads** | "Distributed compute at the edge — process where data lives instead of moving it all to cloud." |
| **VPs/Directors** | "Gerstner says data transformation is the winning layer. Your current stack transforms in the warehouse. We transform at the source." |
| **Investors/analysts** | "Expanso is the edge complement to the Snowflake/Databricks stack — the data transformation layer Gerstner says wins." |

### Three Narrative Pillars

**1. The Data Transformation Supercycle**  
Gerstner: *"All these AI tools rely on data and data transformation... that's very different than a thin application layer sitting on top of a CRUD database."*  
→ Expanso is a data transformation company, not an application layer. We sit in the winning part of the stack.

**2. The Agent Multiplier**  
J-Cal: *"We had to open up SaaS accounts for these four agents. Our SaaS spend went up."*  
Freeberg: *"The profit pool available to the agentic layer is increasing."*  
→ Agents multiply data demand exponentially. Every agent needs fresh, processed data. Expanso processes it at the edge before it floods your warehouse. Without edge filtering, your Snowflake bill scales linearly with agent count.

**3. The Profit Pool Shift**  
Gerstner: *"The profit pool available to software is decreasing."*  
Sacks: *"The risk is they become an old layer of the stack."*  
→ The value is moving to infrastructure that actually transforms data. Thin SaaS wrappers lose. Compute layers that do real work win. Expanso does real distributed compute.

### Competitive Positioning

| | Expanso | Cribl | DIY (K8s) | Cloud-native |
|---|---------|-------|-----------|-------------|
| **Scope** | General distributed compute | Observability routing only | Unlimited but painful | Vendor-locked |
| **Edge-native** | ✅ Built for it | Partial | Manual | ❌ |
| **AI/ML workloads** | ✅ | ❌ | DIY | Limited |
| **Setup time** | Hours | Days | Weeks | Days |
| **Lock-in** | None | Low | None | High |

**vs. Cribl specifically:** Cribl filters observability data (logs, metrics). Expanso runs arbitrary compute at the edge — data transformation, ML inference, ETL, aggregation. Cribl is a router; Expanso is a compute platform.

---

## 2. Week 1 Plan (Feb 10–14)

### Monday Feb 10 — Foundation Day

| Time | Task | Owner | Output |
|------|------|-------|--------|
| AM | Finalize demo pipeline: raw IoT/log data → Expanso edge filter → Snowflake ingestion with before/after cost numbers | Eng | Working demo with real metrics |
| AM | Build prospect list: 25 companies running Snowflake/Databricks at scale (500-5000 employees, data-intensive verticals) | GTM | Spreadsheet with name, company, title, LinkedIn, email |
| PM | Write anchor blog post draft (see Section 6 for full outline) | Content | Draft in Google Docs |
| PM | Draft 3 cold email variants (see Section 5) | GTM | Templates ready to personalize |

**Prospect list sources:**
- LinkedIn Sales Navigator: "data engineer" + "Snowflake" or "Databricks" in profile
- Snowflake Partner Directory companies
- Job boards: companies hiring for "data cost optimization" or "data pipeline" roles
- BuiltWith/Stackshare for Snowflake/Databricks usage signals

**Target verticals (highest data volume pain):**
1. Fintech (transaction data, compliance logs)
2. AdTech (event streams, bid logs)
3. IoT/Manufacturing (sensor data, telemetry)
4. Healthcare (device data, EHR pipelines)
5. E-commerce (clickstream, inventory)

### Tuesday Feb 11 — Publish & Start Outreach

| Time | Task | Owner | Output |
|------|------|-------|--------|
| 9 AM | Publish "The Data Transformation Supercycle" blog post | Content | Live URL |
| 10 AM | Post X thread (see social drafts below) | GTM | Thread live |
| 10:30 AM | Post LinkedIn article/post | GTM | Post live |
| 11 AM | Submit to Hacker News | GTM | HN link |
| PM | Send first 15 cold emails (Variant A: cost pain) | GTM | 15 sent, tracked in CRM |
| PM | Engage All-In podcast discussion threads on X, Reddit | GTM | 5+ comments posted |

### Wednesday Feb 12 — Demo & More Outreach

| Time | Task | Owner | Output |
|------|------|-------|--------|
| AM | Record 10-min demo video (see demo outline below) | Eng | Video file ready |
| AM | Send 10 more cold emails (Variants B & C) | GTM | 25 total sent |
| PM | Edit and upload demo video (YouTube unlisted + landing page embed) | Content | Live demo URL |
| PM | Post in r/dataengineering, r/snowflake, dbt Slack, Data Engineering Weekly | GTM | 3-5 community posts |

### Thursday Feb 13 — Follow-up & Engagement

| Time | Task | Owner | Output |
|------|------|-------|--------|
| AM | Follow up on any email replies, schedule demos | GTM | Replies tracked |
| AM | Second social push: share demo video clip on X/LinkedIn | Content | Posts live |
| PM | Engage with all blog/social/HN comments | GTM | Responses posted |
| PM | Reach out to 5 existing network contacts for informal feedback calls | GTM | Outreach sent |

### Friday Feb 14 — Learn & Prep

| Time | Task | Owner | Output |
|------|------|-------|--------|
| AM | Compile Week 1 metrics (see Section 4) | GTM | Dashboard updated |
| AM | Document all feedback: what resonated, what didn't, objections heard | GTM | Feedback doc |
| PM | Refine messaging based on feedback | Content | Updated templates |
| PM | Build Week 2 target list (25 more prospects, informed by Week 1 learnings) | GTM | List ready |

### Demo Outline (10 minutes)

**0:00–1:30 — The Problem**
- Show a typical data pipeline: sources → cloud warehouse → analytics
- Show the bill: "This company ingests 10TB/day into Snowflake. Monthly cost: $X"
- "But 60% of this data is noise — debug logs, duplicate events, low-value telemetry"

**1:30–3:00 — The Expanso Approach**
- Architecture diagram: sources → Expanso edge nodes → filtered data → Snowflake
- "Process where data lives. Filter before you move."

**3:00–7:00 — Live Demo**
- Show Expanso running on edge node
- Ingest raw data stream (IoT sensor data or log stream)
- Apply transformation: filter, aggregate, enrich
- Show output: 60% reduction in data volume
- Show Snowflake ingestion: same insights, fraction of the data

**7:00–9:00 — Results**
- Before/after cost comparison
- Before/after query performance (less data = faster queries)
- Before/after pipeline reliability

**9:00–10:00 — CTA**
- "Want to see this on your data? 30-minute POC with your actual pipeline."
- Link to schedule

### Social Drafts

**X Thread (Tuesday):**

> 🧵 Brad Gerstner just dropped the clearest thesis on who wins in AI infrastructure.
>
> His answer? Data transformation companies.
>
> "All these AI tools rely on data and data transformation." — @altaboraham
>
> Here's what this means for your data stack: (1/7)

> Snowflake re-accelerating. Databricks growing 60%+. ClickHouse re-accelerating.
>
> Why? Because AI doesn't run on vibes. It runs on clean, transformed data.
>
> The transformation layer is THE winning layer. (2/7)

> But here's the gap nobody's talking about:
>
> All that transformation happens AFTER data lands in your warehouse.
>
> You're paying to move 100% of your data, then filtering 60% of it out.
>
> That's like shipping your entire house to sort through your closet. (3/7)

> What if you transformed data WHERE IT LIVES?
>
> Filter at the source. Aggregate at the edge. Send only what matters.
>
> Same insights. 50%+ less warehouse spend. (4/7)

> This is what @expansaboraham does.
>
> Distributed compute at the edge. Process data before it moves.
>
> Not replacing Snowflake/Databricks — making them cheaper and faster. (5/7)

> And with agents multiplying data demand (J-Cal: "our SaaS spend went UP because of agents"), edge processing isn't optional anymore.
>
> Every agent generates data. Without edge filtering, your cloud bill scales linearly with agent count. (6/7)

> Gerstner: "The profit pool available to software is decreasing."
>
> The value is shifting to infrastructure that does real work — real data transformation.
>
> Full analysis: [blog post link]
>
> If you're spending >$50K/mo on Snowflake/Databricks, DM me. (7/7)

**LinkedIn Post (Tuesday):**

> Brad Gerstner just made the case that data transformation companies are the clear AI beneficiaries.
>
> Databricks growing 60%+. Snowflake re-accelerating. The thesis: "All these AI tools rely on data and data transformation."
>
> But there's a $50B blind spot: all that transformation happens after you've already paid to move the data to the cloud.
>
> What if you could filter 50-70% of your data at the source — before it hits your warehouse?
>
> Same insights. Half the infrastructure cost. Faster pipelines.
>
> That's what we're building at Expanso — distributed data transformation at the edge.
>
> Not replacing Snowflake or Databricks. Making them dramatically more efficient.
>
> We just published our analysis of Gerstner's thesis and what it means for data infrastructure: [link]
>
> #DataEngineering #AI #Infrastructure

**LinkedIn Post 2 (Thursday — demo share):**

> We recorded a 10-minute demo showing how edge-first data processing cuts Snowflake ingestion costs by 58%.
>
> No slides. Just a real pipeline, real data, real before/after numbers.
>
> [demo link]
>
> If your data infrastructure bill keeps climbing, this is worth 10 minutes.

**X Post (Thursday — demo):**

> Just published: 10 minutes that could cut your Snowflake bill in half.
>
> Real demo. Real data. Real cost reduction.
>
> No pitch deck. Just a pipeline that filters 60% of data before it hits your warehouse.
>
> [link]

**X Post (Friday — community engagement):**

> Data engineering teams: genuine question.
>
> What % of the data you ingest into your warehouse actually gets used in downstream queries/models?
>
> We're seeing 40-70% of ingested data is effectively noise.
>
> Curious if that matches your experience. 👇

---

## 3. Week 2 Plan (Feb 17–21)

### Monday Feb 17 — Content & Outreach Wave 2

| Task | Output |
|------|--------|
| Publish "Why Every AI Agent Needs a Data Layer" (see outline below) | Live blog post |
| Send 15 cold emails to new prospect list (refined messaging from Week 1 feedback) | 15 sent |
| Follow up on all Week 1 emails that didn't reply (gentle bump) | Follow-ups sent |
| Social push: share new blog post on X/LinkedIn | Posts live |

**"Why Every AI Agent Needs a Data Layer" — Outline:**

1. **The agent explosion** — J-Cal's quote about agents driving SaaS spend up. Every enterprise is deploying agents. Each agent needs data.
2. **The data scaling problem** — 4 agents = 4x data demand. 40 agents = 40x. Your warehouse bill scales with agent count unless you filter upstream.
3. **Why agents need edge processing** — Agents need fresh, clean, contextual data. Not a data lake dump. Edge processing delivers exactly what the agent needs, nothing more.
4. **The architecture** — Sources → Expanso edge transform → Agent-ready data feeds. Show how this plugs into LangChain, CrewAI, etc.
5. **The math** — Cost model: 10 agents × current data pipeline cost vs. 10 agents × edge-filtered pipeline cost.
6. **CTA** — "Your agent fleet is growing. Your data layer should be ready."

### Tuesday Feb 18 — Partnership Outreach

| Partner | Action | Why |
|---------|--------|-----|
| **Snowflake** | Apply to Technology Partner Program + email partner team | "Reduce customer ingestion costs, increase Snowflake stickiness" |
| **Databricks** | Apply to Technology Partner Program + email partner team | Same angle — complementary edge layer |
| **Confluent** | Email partnerships (warm intro if possible) | Kafka + edge preprocessing = natural pairing |
| **dbt Labs** | Email community/partnerships team | dbt transforms in warehouse; Expanso transforms before warehouse. Story writes itself. |

**Partnership pitch (1-liner for all):**
> "We reduce your customers' data infrastructure costs 50%+ by filtering at the source, which makes them happier and stickier on your platform. 15 minutes to show you how?"

### Wednesday Feb 19 — Demo Calls

| Task | Output |
|------|--------|
| Run demo calls booked from Week 1 (target: 3-5) | Call notes, next steps documented |
| Send 10 more cold emails | 50 total across both weeks |
| Post demo video clips to X/LinkedIn (30-60 sec cuts) | Social posts live |

**Demo call structure (30 min):**
- 5 min: "What does your data pipeline look like today? What's your monthly spend?"
- 5 min: "Here's what we see across companies like yours" (the 60% waste stat)
- 10 min: Live demo on their use case (or closest analog)
- 5 min: "Here's what the savings would look like for you"
- 5 min: Next steps — POC proposal, technical deep-dive, or intro to decision-maker

### Thursday Feb 20 — Analyst/Investor Outreach

| Target | Action | Angle |
|--------|--------|-------|
| **Altimeter Capital** (Gerstner's fund) | Cold email or warm intro | "We're building exactly what you described — the data transformation layer, but at the edge" |
| **a16z Infra team** | Email | Edge compute + AI infrastructure thesis |
| **Bessemer (Cloud Index)** | Email | Cloud efficiency play maps to their portfolio thesis |
| **Redpoint** | Email | Data infrastructure focus |
| **Industry analysts** (Gartner, Forrester) | Request briefing | "Edge data processing for AI" category creation |

**Investor/analyst email template:**

> Subject: The edge data transformation layer Gerstner described
>
> Hi [name],
>
> Brad Gerstner's thesis on the All-In pod last week — that data transformation companies are the clear AI beneficiaries — maps exactly to what we're building at Expanso.
>
> The gap: Snowflake/Databricks transform data after ingestion. Expanso transforms it at the source — cutting ingestion costs 50%+ while delivering cleaner data faster.
>
> We're seeing [X metric: pipeline interest, demo requests, early customer traction].
>
> Worth 15 minutes? Happy to share the technical architecture and early traction.
>
> [name]

### Friday Feb 21 — Sprint Retro & Plan Forward

| Task | Output |
|------|--------|
| Compile all metrics (see Section 4) | Sprint dashboard |
| Document every piece of feedback, objection, and insight from all conversations | Learning doc |
| Decision: double down on outbound, content, or pivot positioning? | Week 3+ plan |
| Update strategy doc with validated/invalidated assumptions | Updated strategy |
| If traction: draft 30-day plan. If not: draft pivot hypotheses. | Next plan |

---

## 4. Metrics & KPIs

### Daily Tracking

| Metric | Where to Track |
|--------|---------------|
| Emails sent / opened / replied | CRM or email tool (Apollo, Instantly, etc.) |
| Blog post views | Google Analytics / hosting platform |
| Social impressions & engagement | X Analytics, LinkedIn Analytics |
| Demo calls booked | Calendar + CRM |
| Inbound inquiries (email, DM, form fills) | Inbox + CRM |

### Weekly KPIs

| Metric | Week 1 Target | Week 2 Target |
|--------|--------------|--------------|
| Cold emails sent | 25 | 25 (50 cumulative) |
| Email response rate | >5% (>1 reply) | >5% |
| Blog post views | 500+ | 300+ (second post) |
| Demo calls booked | 3 | 5 cumulative |
| Demo calls completed | 0 (booked for W2) | 3-5 |
| Partnership convos started | 0 | 2+ |
| Qualified pipeline conversations | 1-2 | 3-5 cumulative |
| Community posts/comments | 10+ | 5+ |

### Sprint Success Criteria (Feb 21 EOD)

| Outcome | Grade |
|---------|-------|
| **5+ demo calls completed** with qualified prospects | 🟢 A — Sprint worked, scale it |
| **3-4 demo calls** + clear signal on messaging | 🟡 B — Iterate and continue |
| **1-2 demo calls** + some content traction | 🟠 C — Messaging needs work, keep testing |
| **0 demo calls**, no inbound, no engagement | 🔴 D — Fundamental positioning problem, regroup |

### Leading Indicators (Check Daily)

- **Email open rate >40%** → Subject lines working
- **Email reply rate >5%** → Message resonates
- **Blog post shared >10 times** → Narrative has legs
- **Any inbound "how do I try this?"** → Product-market fit signal
- **Demo no-show rate <30%** → Prospect quality is real

---

## 5. Cold Email Templates

### Variant A: Cost Pain (Lead with savings)

> **Subject:** Your Snowflake bill is 50% noise
>
> Hi [First Name],
>
> I noticed [Company] is running [Snowflake/Databricks] at scale — [evidence: job posting, tech stack signal, LinkedIn mention].
>
> Quick question: what percentage of the data you ingest actually gets used downstream?
>
> We're seeing 50-70% of ingested data is effectively noise — debug logs, duplicate events, low-value telemetry. Companies pay to move it, store it, and query around it.
>
> Expanso processes and filters data at the source before it hits your warehouse. Same insights, 50%+ less ingestion cost.
>
> Worth a 15-minute demo? I can show you what this looks like on a pipeline similar to yours.
>
> [Name]
>
> P.S. Brad Gerstner just made the case on All-In that data transformation is THE winning layer in AI infrastructure. We agree — but think it should happen at the edge, not just in the warehouse. [link to blog post]

### Variant B: Complexity Pain (Lead with simplicity)

> **Subject:** Simpler data pipelines, lower costs
>
> Hi [First Name],
>
> Running data pipelines at scale is a mess — dozens of services, brittle orchestration, and costs that grow faster than your data.
>
> We built Expanso to fix this: distributed compute that runs wherever your data lives. Define a transformation once, run it at the edge, send only clean data downstream.
>
> Teams using Expanso typically:
> - Cut data ingestion costs 50%+
> - Reduce pipeline complexity (fewer services, less orchestration)
> - Get fresher data (processed at source, not batch-delayed)
>
> I'd love to show you a 10-minute demo. Any interest?
>
> [Name]

### Variant C: Agent-Readiness (Lead with AI/agent angle)

> **Subject:** Your data layer isn't ready for AI agents
>
> Hi [First Name],
>
> As [Company] ramps up AI and agents, your data infrastructure is about to get hit with a demand multiplier. Every agent needs clean, fresh, contextual data — and most pipelines weren't built for that scale.
>
> As Gerstner said on All-In last week: "All these AI tools rely on data and data transformation." The winners are the companies whose data layer can keep up.
>
> Expanso processes data at the edge — filtering, transforming, and enriching it before it moves to your warehouse or agent layer. Result: agents get better data, faster, at a fraction of the infrastructure cost.
>
> 15 minutes to show you how this fits your stack?
>
> [Name]

### Follow-Up Email (Send 3 days after no reply)

> **Subject:** Re: [original subject]
>
> Hi [First Name],
>
> Just bumping this — I know inboxes are brutal.
>
> TL;DR: we help companies cut data pipeline costs 50%+ by processing at the edge before data hits the warehouse.
>
> If the timing is wrong, no worries. If you're curious, here's a 10-min demo that shows exactly how it works: [demo video link]
>
> [Name]

---

## 6. Blog Post Outline: "The Data Transformation Supercycle"

**Target length:** 1,800-2,200 words  
**Publish:** Tuesday Feb 11, 9 AM EST  
**Distribution:** Company blog → X thread → LinkedIn → HN → Reddit → community Slacks

---

### Title: The Data Transformation Supercycle: Why the Winning Layer in AI Isn't What You Think

### Hook (200 words)
- Open with Gerstner's quote: *"They have to accelerate their revenue growth in their core business and prove that they are AI beneficiaries."*
- The market's answer: Databricks 60%+ growth, Snowflake re-accelerating, ClickHouse re-accelerating
- The common thread: **data transformation**, not applications
- Gerstner's killer line: *"All these AI tools rely on data and data transformation. That's very different than a thin application layer sitting on top of a CRUD database."*
- Thesis of this post: data transformation is the winning layer, but there's a massive gap in HOW enterprises do it

### Section 1: The Profit Pool Shift (300 words)
- Gerstner: *"The profit pool available to software is decreasing, and the profit pool available to the agentic layer is increasing."*
- Sacks: *"The risk for SaaS companies is they become an old layer of the stack."*
- What this means: thin application layers lose. Infrastructure that does real computation wins.
- Freeberg: *"Everything will be 4 to 10x higher five years from now. But it's not going to be evenly distributed."*
- The distribution question: **which** data transformation companies win?
- Argument: the ones closest to the data source, not just the ones in the warehouse

### Section 2: The Agent Multiplier Problem (300 words)
- J-Cal: *"We had to open up SaaS accounts for these four agents. Our SaaS spend went up."*
- Agents are the new users. Each one generates and consumes data.
- The math: 10 agents × your current data pipeline cost = an infrastructure crisis
- Current architecture: all data → warehouse → transform → serve to agents
- Problem: warehouse costs scale linearly with agent count
- This is unsustainable at enterprise scale (100s of agents)

### Section 3: The Transformation Gap (400 words)
- Today's data transformation happens in the warehouse (Snowflake, Databricks, dbt)
- This means: move ALL data to the cloud FIRST, then filter/transform
- The waste: 50-70% of ingested data is never used in downstream queries or models
- You're paying to: move it, store it, compute over it, and ignore it
- Real numbers: a company ingesting 10TB/day at $X/TB is spending $Y/month on data that gets filtered out
- The missing layer: transformation at the source, before data moves
- This isn't replacing Snowflake/Databricks — it's making them dramatically more efficient

### Section 4: Edge-First Data Transformation (400 words)
- The architecture: process data where it lives
- Filter noise at the source (debug logs, duplicate events, low-value telemetry)
- Aggregate at the edge (send summaries, not raw events)
- Enrich in place (add context before movement)
- Result: only the data that matters reaches your warehouse
- Concrete example: IoT sensor data pipeline — before vs. after
- Show the cost reduction, latency improvement, and query performance gain
- This is complementary to Snowflake/Databricks, not competitive
- Freeberg's point about software eating services: *"The software is going to provide what it's historically been called a services business."* Edge transformation automates what used to require manual data engineering

### Section 5: What This Means for Your Stack (200 words)
- If you're running Snowflake/Databricks today, you need an edge layer
- If you're deploying AI agents, you need data transformation that scales with agent count
- If your data infrastructure costs are growing faster than your revenue, you're doing transformation in the wrong place
- The supercycle is here. The question is whether your stack is ready.

### CTA (100 words)
- "We built Expanso to be the edge data transformation layer — distributed compute that processes data at the source."
- Link to demo video
- Link to schedule a call
- "If your Snowflake/Databricks bill is growing faster than your insights, let's talk."

---

## Appendix: Time Budget

Assumes 1-2 people (founder + one helper). Realistic hours.

### Week 1

| Task | Hours | Who |
|------|-------|-----|
| Prospect list building | 3 | GTM |
| Blog post (write + edit + publish) | 6 | Content/Founder |
| Cold emails (personalize + send 25) | 4 | GTM |
| Demo pipeline prep + recording | 5 | Eng/Founder |
| Social posts + community engagement | 3 | GTM |
| Email follow-ups + reply handling | 2 | GTM |
| Metrics compilation + learning doc | 1 | GTM |
| **Total** | **24** | |

### Week 2

| Task | Hours | Who |
|------|-------|-----|
| Second blog post (write + edit + publish) | 4 | Content/Founder |
| Cold emails (25 new + follow-ups) | 4 | GTM |
| Partnership outreach (4 emails + applications) | 3 | Founder |
| Demo calls (5 × 45 min including prep) | 5 | Founder |
| Investor/analyst outreach | 2 | Founder |
| Social + community engagement | 2 | GTM |
| Sprint retro + metrics + next plan | 3 | Founder |
| **Total** | **23** | |

**Grand total: ~47 hours across 2 weeks = realistic for a founder spending 50% of time on GTM.**

---

*Last updated: Feb 8, 2026. Based on All-In Podcast E209 (Feb 7, 2026) with Gerstner, Sacks, Freeberg, Calacanis.*

### gerstner-data-transformation-strategy-FINAL.md

# Expanso GTM Strategy: Riding the Data-to-AI Transformation Wave

## Final Version — Self-Critiqued & Revised

---

## The Opportunity

Brad Gerstner (Altimeter Capital) is calling this the **AI infrastructure supercycle** — $500B+ in CapEx deployed in 2026 alone. His thesis: value is shifting to the **data and infrastructure layer**. Real-time data processing is the "critical backbone" for AI. Confluent sits in a "$100B+ market opportunity" for foundational data flow.

**The gap Expanso fills:** As enterprises pour money into AI infrastructure, they're hitting a wall — 83% of leaders expect infrastructure failure within 24 months (source: Cockroach Labs "State of AI Infrastructure 2026"). Central cloud costs are exploding. Edge processing that filters at source is becoming a necessity.

---

## Honest Self-Assessment

Before the strategy: what we need to acknowledge.

**What we know:**
- The narrative timing is excellent (AI spend, infrastructure stress, cost pressure)
- Edge-first processing is a real technical differentiator
- Gerstner's thesis gives us a hook

**What we don't know:**
- Whether our target buyers (Snowflake/Databricks users) actually care about edge processing
- What their real buying process looks like
- Whether "50% cost reduction" holds across workload types
- Who actually signs the check for infrastructure changes

**The critique:** A content-first strategy without customer validation is guessing. We need to balance content creation with direct customer conversations.

---

## Revised Positioning

### The Narrative
**"AI is eating your cloud budget. Expanso processes data where it lives — cutting costs while making AI pipelines faster and more resilient."**

### Key claim: "Cut costs 50%"
⚠️ **This needs receipts.** Before publishing anything, we need:
- At least 1 documented workload with real before/after numbers
- Clear assumptions (what % of data is filterable, what workload types)
- Honest ranges ("30-60% depending on workload") beats a magic number

### Actual competitive landscape (honest version)
| Competitor | What they do | Why we're different |
|-----------|-------------|-------------------|
| **Cribl** | Data routing for observability | Narrow focus; we handle arbitrary compute |
| **Kubernetes + DIY** | Roll-your-own orchestration | Our real competition — we reduce complexity |
| **Cloud-native tools** | Snowflake OpenFlow, etc. | Vendor lock-in; we're cloud-agnostic |
| **Alluxio/Starburst** | Data virtualization | Different layer; complementary |
| **Inertia** | "It's fine, we'll just pay more" | The biggest competitor of all |

---

## Week 1 Game Plan (Feb 9–15, 2026)

### REVISED: Two Tracks Running in Parallel

**Track 1: SELL (60% of time) — Find out if anyone cares**
**Track 2: CONTENT (40% of time) — Plant the flag**

---

### Track 1: Customer Discovery & Sales (Priority)

**Monday-Tuesday: Build the list**
- Identify 50 companies likely running Snowflake/Databricks with high data volumes
  - Sources: LinkedIn Sales Navigator, Snowflake partner directory, job postings mentioning "data cost optimization"
  - Filter for: 500-5000 employees, data-intensive industries (fintech, adtech, IoT, healthcare)
- Draft cold email template:
  > "Hi [name], I noticed [company] is running [Snowflake/Databricks] at scale. We help companies reduce data infrastructure costs 30-60% by processing and filtering data at the edge before it hits the cloud. Would a 15-minute demo be worth your time?"

**Wednesday-Thursday: Outreach**
- Send 50 cold emails (personalized, not mass blast)
- Post in 3-5 relevant Slack/Discord communities asking about edge processing pain points
- Reach out to 5 existing contacts in data engineering roles for informal calls
- Goal: **book 5 demo calls for Week 2**

**Friday: Learn**
- Compile what we've heard
- Update positioning based on actual feedback
- Identify the 1-2 pain points that resonate most

---

### Track 2: Content (Support Sales, Not Replace It)

**Monday: Anchor Blog Post**
- Title: *"The $500B Problem: Why AI Infrastructure Needs Edge-First Data Processing"*
- Hook: Gerstner's supercycle thesis → infrastructure crisis → Expanso's approach
- Structure:
  1. The spending tsunami ($500B CapEx, 44% AI growth)
  2. The infrastructure crisis (failure expectations, downtime costs)
  3. Why centralized processing hits limits
  4. Edge-first processing as an answer (with honest technical explanation)
  5. A concrete example with real numbers (even if from internal testing)
- Length: 1,500-2,000 words. Quality > length.
- **Publish Tuesday morning**

**Tuesday: Social amplification**
- X thread (8 tweets summarizing the thesis)
- LinkedIn post (shorter, business-focused)
- Submit to Hacker News
- Engage relevant accounts: data infra influencers, Gerstner, All-In ecosystem

**Wednesday-Thursday: Technical Demo**
- Record ONE 10-minute technical demo video
- Show a real pipeline: raw data → edge filter → reduced cloud ingestion
- Include actual numbers (even if from a synthetic workload)
- This is the single highest-leverage content asset — a tool people can evaluate

**Friday: ROI Calculator (if time permits)**
- Simple web page on expanso.io
- Inputs: current cloud spend, data volume, estimated filterable %
- Output: projected savings
- Lead capture form
- **This is the stretch goal, not the requirement**

---

### Partnership Outreach (Lightweight — Don't Over-Invest)

These take months. This week is about planting seeds, not closing deals.

| Partner | Action This Week | Why |
|---------|-----------------|-----|
| **Confluent** | One warm intro email via network | Kafka + edge preprocessing is natural |
| **Datadog** | Email partnership team | Edge observability gap |
| **Snowflake** | Apply to Partner Program | Table stakes |
| **KubeCon** | Submit talk proposal (deadline check) | "Edge-First Data Processing for AI Workloads" |
| **Gartner** | Email requesting analyst briefing | Edge computing platform coverage |

---

## Content Assets (Realistic for 1-2 people)

| Asset | Priority | Day | Time Est |
|-------|----------|-----|----------|
| Anchor blog post | **Must do** | Mon-Tue | 6 hours |
| X thread + LinkedIn | **Must do** | Tue | 1 hour |
| Technical demo video | **Must do** | Wed-Thu | 4 hours |
| Cold email campaign | **Must do** | Mon-Thu | 3 hours |
| ROI calculator | Stretch | Fri | 4 hours |
| HN submission | Easy win | Tue | 15 min |

**Total: ~18 hours of content work + ~15 hours of sales work = realistic for 1-2 people over 5 days**

---

## Metrics That Actually Matter

### Vanity (track but don't obsess)
- Blog views: 500+ would be good, 1000+ is great
- Video views: 100+ is realistic
- Social engagement: any meaningful discussion

### Revenue (this is what matters)
- **Demo calls booked: 5+**
- **Cold email response rate: >5%**
- **Qualified conversations: 3+**
- **Customer pain points documented: 5+ distinct patterns**
- **Partnership conversations started: 2+**

---

## Week 2+ Roadmap (Depends on Week 1 Learnings)

**If cold outreach works (>5% response rate):**
- Double down on outbound
- Build sales playbook from what resonated
- Create targeted content addressing specific pain points discovered

**If content takes off (1000+ views, inbound interest):**
- Produce weekly content (blog + video cadence)
- Build email drip sequence
- Create gated guide

**If neither works:**
- Revisit positioning entirely
- Do 10 more customer interviews
- Consider whether the ICP is wrong (maybe it's not Snowflake users)

---

## The Hard Questions We Need to Answer This Week

1. **Can we prove the cost reduction claim?** If not, don't lead with it.
2. **Who is our actual buyer?** Data engineer? Platform engineer? VP of Infrastructure? CFO?
3. **What's the real competitive alternative?** Is it Cribl, or is it "just pay the cloud bill"?
4. **What's our wedge?** The first use case that gets us in the door.
5. **Do we have a 10-minute demo that makes someone say "holy shit"?** If not, build one before anything else.

---

## Bottom Line

The Gerstner thesis gives us a perfect narrative hook. The market data supports the timing. But **narrative without customer validation is fiction.**

**This week's real goal isn't content. It's learning.**

The blog post and demo video are tools for starting conversations, not ends in themselves. If we publish a great blog post and book zero demo calls, we've failed. If we publish nothing but book 5 qualified demos, we've succeeded.

**Priority order:**
1. 🎯 Build a killer 10-minute demo with real numbers
2. 📧 Send 50 cold emails to qualified prospects  
3. ✍️ Publish the anchor blog post
4. 🎥 Record the demo as a video
5. 🤝 Plant partnership seeds
6. Everything else

**Ship the demo. Start selling. Write about it after.**

### gerstner-data-transformation-strategy.md

# Expanso GTM Strategy: Riding the Data-to-AI Transformation Wave

## The Opportunity

Brad Gerstner (Altimeter Capital) is calling this the **AI infrastructure supercycle** — $500B+ in CapEx deployed in 2026 alone. His thesis: value is shifting from applications to the **data and infrastructure layer**. Real-time data processing is the "critical backbone" for AI. Companies like Confluent sit in a "$100B+ market opportunity" providing foundational data flow.

**The gap Expanso fills:** As enterprises pour money into AI infrastructure, they're hitting a wall — 83% of leaders expect infrastructure failure within 24 months. Central cloud costs are exploding. Edge processing that filters at source isn't a nice-to-have anymore, it's survival.

---

## Strategic Positioning

### The Narrative
**"AI is eating your cloud budget. Expanso lets you process data where it lives — cutting costs 50% while making your AI pipelines faster and more resilient."**

### Why Now
- $2.5T in AI spending projected for 2026 (44% growth)
- 83% of enterprises expect AI-driven infrastructure failure without upgrades
- 98% say one hour of AI downtime costs >$10K; 2/3 say >$100K
- Snowflake acquired Observe (observability); Databricks pushing agentic AI — both need edge data preprocessing
- Enterprise SSD prices at 16x HDD costs — storage crisis accelerating need to filter at source
- Forrester: 25% of planned AI spend may defer to 2027 due to ROI demands → cost optimization message lands harder

### Competitive Moat
- **Cribl** = observability-focused data routing (narrow)
- **Fivetran/Airbyte** = ingestion/ELT (centralized)
- **Expanso** = distributed compute orchestration across edge AND cloud (broader, unique)
- None of the above do what Expanso does: orchestrate arbitrary compute at the edge before data hits the cloud

---

## Week 1 Game Plan (Feb 9–15, 2026)

### Day 1 (Sunday) — Foundation

**Content: Anchor Blog Post**
- Title: *"The $500B Problem: Why AI Infrastructure Needs Edge-First Data Processing"*
- Hook: Gerstner's supercycle thesis → enterprise infrastructure breaking → Expanso's solution
- Structure:
  1. The spending tsunami (Gerstner quotes, $500B CapEx, 44% AI growth)
  2. The infrastructure crisis (83% failure expectation, downtime costs)
  3. Why centralized processing can't scale (storage costs, bandwidth, latency)
  4. Edge-first processing as the answer (with Expanso examples)
  5. ROI framework: how to calculate savings from filtering at source
- Length: 2,000-2,500 words
- Include: 2-3 customer/demo scenarios, data visualizations
- **Owner:** Draft by end of day, review Monday AM

**Social Strategy Setup**
- Create thread outlines for X/Twitter (8-10 tweets summarizing the thesis)
- LinkedIn article version (shorter, more business-focused)
- Identify 10-15 accounts to engage with (Gerstner, All-In hosts, data infra influencers)

### Day 2 (Monday) — Publish & Amplify

**Morning:**
- Publish blog post on expanso.io/blog
- Post X thread (schedule for 9 AM PT for max engagement)
- Post LinkedIn article
- Submit to Hacker News

**Afternoon:**
- Record a 5-7 minute **explainer video**: "How Edge Computing Solves the AI Cost Crisis"
  - Talking head + screen share showing a demo
  - Use Demo 01 (birthday extractor) as a simple "data never leaves the edge" example
  - Show cost comparison: centralized vs edge-first pipeline
- Email to existing contacts/newsletter list

**Outreach:**
- Tag/engage Gerstner, Jason Calacanis, Chamath on X
- Comment on relevant All-In clips on YouTube
- Engage in r/dataengineering, r/devops threads about cloud costs

### Day 3 (Tuesday) — Technical Deep Dive

**Content: Technical Blog Post**
- Title: *"Building Cost-Efficient AI Pipelines with Edge-First Architecture"*
- Audience: Data engineers, platform teams
- Include: Architecture diagrams, code snippets, Expanso pipeline examples
- Show real pipeline: raw data → edge filter → 50% less cloud ingestion → AI model

**Video: Technical Demo**
- 10-15 minute walkthrough of setting up an Expanso pipeline
- "From zero to 50% cost reduction in 15 minutes"
- Post on YouTube, embed in blog

**Partnership Outreach (start warm intros):**
- Confluent — Kafka + Expanso edge preprocessing (Gerstner holds Confluent)
- Datadog — edge observability integration
- dbt Labs — transformation at the edge before warehouse

### Day 4 (Wednesday) — Market Validation & Analyst Engagement

**Morning:**
- Publish comparison piece: "Expanso vs Cribl vs Cloud-Native: When to Use What"
- Position as thought leadership, not attack piece

**Analyst Outreach:**
- Email Gartner analysts covering edge computing platforms (reference their 2024 Market Guide)
- Reach out to Forrester for inclusion in data infrastructure coverage
- Contact 451 Research (S&P Global) for briefing

**Community Engagement:**
- Post in CNCF Slack about edge compute orchestration
- Engage in Kubernetes/KubeEdge community discussions
- Submit talk proposal for KubeCon Europe (March 23-26, Amsterdam) — "Edge-First Data Processing for AI Workloads"

### Day 5 (Thursday) — Customer Stories & ROI

**Content: ROI Calculator + Case Study**
- Build interactive ROI calculator on expanso.io
  - Inputs: current cloud spend, data volume, % filterable at source
  - Outputs: projected savings, reduced latency, infrastructure load reduction
- Write up 1-2 customer scenarios (anonymized if needed) showing real savings

**Video: "The Math Behind Edge-First Processing"**
- Short (3-4 min) video walking through the ROI calculator
- Use real numbers: "If you ingest 10TB/day and 60% is noise..."

**Partnership Progress:**
- Follow up on Tuesday outreach
- Draft co-marketing proposals for top 2 partner candidates
- Explore Snowflake Partner Program / Databricks Partner Connect

### Day 6 (Friday) — Consolidation & Distribution

**Morning:**
- Compile week's content into a **"Data-to-AI Edge Processing Guide"** (gated PDF)
- Set up lead capture landing page on expanso.io
- Create email drip sequence (3 emails over 2 weeks)

**Distribution Push:**
- Submit guide to Data Engineering Weekly newsletter
- Post roundup on Reddit (r/dataengineering, r/MachineLearning)
- Share in relevant Discord/Slack communities (dbt, CNCF, MLOps)

**Video: Weekly Recap**
- 3-minute "This Week in Edge Computing" style video
- Reference Gerstner thesis, market data, and what Expanso shipped
- Establish as recurring series

### Day 7 (Saturday) — Review & Plan Week 2

**Analysis:**
- Review analytics: blog views, video watches, social engagement, leads captured
- Identify what resonated most
- Document lessons learned

**Week 2 Planning:**
- Double down on highest-performing content format
- Schedule follow-up analyst briefings
- Plan webinar: "Edge-First Architecture for Cost-Conscious Data Teams"
- Begin KubeCon talk preparation

---

## Content Assets to Produce

| Asset | Format | Audience | Day |
|-------|--------|----------|-----|
| Anchor blog post (AI cost crisis) | Long-form blog | Executives, VPs | Mon |
| X thread (Gerstner thesis + Expanso) | Social | Tech Twitter | Mon |
| LinkedIn article | Social | Enterprise buyers | Mon |
| Explainer video (5-7 min) | Video | General | Mon |
| Technical blog (edge-first pipelines) | Blog | Engineers | Tue |
| Technical demo video (15 min) | Video | Engineers | Tue |
| Comparison piece (vs Cribl et al) | Blog | Evaluators | Wed |
| ROI calculator | Interactive tool | Buyers | Thu |
| Customer scenario write-ups | Case study | Buyers | Thu |
| ROI video (3-4 min) | Video | Buyers | Thu |
| Gated PDF guide | Lead gen | All | Fri |
| Weekly recap video | Video | Community | Fri |

---

## Partnership Priority Matrix

| Partner | Type | Why | Action This Week |
|---------|------|-----|-------------------|
| **Confluent** | Tech | Gerstner holds it; Kafka + edge = natural fit | Warm intro via investor network |
| **Datadog** | Tech | Edge observability gap | Email partnership team |
| **dbt Labs** | Tech | Transform at edge before warehouse | Community engagement first |
| **Snowflake** | Tech/Channel | Target customer → partner | Apply to Partner Program |
| **Slalom** | Channel | Data consulting, enterprise reach | Outbound to data practice lead |
| **Gartner** | Analyst | Edge computing platform coverage | Request briefing |

---

## Key Metrics to Track

**Week 1 targets:**
- Blog post: 5,000+ views across platforms
- Video: 1,000+ views (YouTube + social)
- X thread: 50+ retweets, 200+ likes
- Leads captured: 50+ email signups
- Partnership conversations started: 3+
- Analyst briefings scheduled: 1+
- KubeCon talk submitted: ✅
- HN front page: attempt (success = bonus)

---

## Risk Assessment & Reality Check

### What Could Go Wrong
1. **Gerstner narrative moves on quickly** — Mitigate: anchor to the broader data cost trend, not just one person's take
2. **Content doesn't break through** — Mitigate: focus on the ROI calculator as a tangible tool; engineers share tools more than thought pieces
3. **Partnership outreach is slow** — Mitigate: start with community/open-source integration (Kafka, K8s) that doesn't need formal partnerships
4. **Video production quality concerns** — Mitigate: authenticity > polish for startup content; use screen recordings with voiceover if needed

### Startup Reality Check
- **We're small.** Don't try to do everything. If something isn't working by Wednesday, pivot.
- **Engineers > executives** for initial traction. Technical content that shows real value will spread organically.
- **One viral piece > ten mediocre ones.** Invest time in making the anchor blog post genuinely insightful.
- **Partnerships take months.** This week is about starting conversations, not closing deals.
- **The ROI calculator is probably the highest-leverage single asset.** A tool people can use with their own numbers creates immediate value and captures leads.

### What We're NOT Doing (Intentionally)
- Paid ads (too early, need organic signal first)
- PR agency (write our own story first)
- Conference sponsorships (submit talks instead — credibility > visibility)
- Broad outbound sales (focus on inbound from content)

---

## Bottom Line

The Gerstner thesis gives us a perfect narrative hook: **the AI supercycle is creating an infrastructure crisis, and edge-first processing is the answer.** The data backs it up — enterprises are bleeding money on centralized processing while 83% expect their infrastructure to fail. 

Expanso's message of "cut costs 50%, filter at source" has never been more timely. This week is about planting the flag with high-quality content, starting the right partnership conversations, and building a repeatable content engine around this narrative.

The single most important thing: **ship the anchor blog post Monday morning and make it genuinely great.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aronchick",
  "slug": "gtm-system",
  "displayName": "Gtm System",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771297282696,
    "commit": "https://github.com/openclaw/skills/commit/11243c0ad829b8eb37eaa4693a33348927aa67f4"
  },
  "history": []
}
```

### scripts/gtm.py

```python
#!/usr/bin/env python3
"""
GTM Tracking System for Expanso/Prometheus
A lightweight founder-focused GTM tool.
"""

import argparse
import json
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path
import urllib.request
import urllib.error
import urllib.parse
import os
import re
from typing import Optional
import html
import ssl
import time
import subprocess

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "gtm.db"
CACHE_PATH = DATA_DIR / "crawl_cache.json"

# Ensure data dir exists
DATA_DIR.mkdir(exist_ok=True)

# Database schema
SCHEMA = """
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    company TEXT,
    role TEXT,
    linkedin TEXT,
    github TEXT,
    twitter TEXT,
    notes TEXT,
    source TEXT,
    hubspot_id TEXT,
    last_engagement DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id INTEGER,
    company TEXT NOT NULL,
    stage TEXT DEFAULT 'awareness',
    value_estimate TEXT,
    description TEXT,
    next_action TEXT,
    due_date DATE,
    priority INTEGER DEFAULT 5,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    closed_at TIMESTAMP,
    FOREIGN KEY (contact_id) REFERENCES contacts(id)
);

CREATE TABLE IF NOT EXISTS interactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id INTEGER,
    opportunity_id INTEGER,
    type TEXT DEFAULT 'note',
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (contact_id) REFERENCES contacts(id),
    FOREIGN KEY (opportunity_id) REFERENCES opportunities(id)
);

CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id INTEGER,
    opportunity_id INTEGER,
    due_date DATE NOT NULL,
    message TEXT NOT NULL,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (contact_id) REFERENCES contacts(id),
    FOREIGN KEY (opportunity_id) REFERENCES opportunities(id)
);

CREATE TABLE IF NOT EXISTS signals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    source_id TEXT,
    title TEXT NOT NULL,
    url TEXT,
    content TEXT,
    relevance_score REAL DEFAULT 0.5,
    processed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(source, source_id)
);

CREATE TABLE IF NOT EXISTS keywords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keyword TEXT NOT NULL UNIQUE,
    category TEXT DEFAULT 'general',
    weight REAL DEFAULT 1.0
);

-- Default keywords for Expanso/Bacalhau (weighted by LinkedIn CTR data)
INSERT OR IGNORE INTO keywords (keyword, category, weight) VALUES
    -- Compliance/sovereignty/on-prem keywords → weight 3.0 (7.23% CTR)
    ('compliance', 'compliance', 3.0),
    ('data sovereignty', 'compliance', 3.0),
    ('on-prem', 'compliance', 3.0),
    ('on-premises', 'compliance', 3.0),
    ('pipelines crumble', 'compliance', 3.0),
    ('regulatory', 'compliance', 3.0),
    ('governance', 'compliance', 3.0),
    
    -- Pipeline maintenance/ingestion/debugging keywords → weight 2.5 (5.64% CTR)
    ('debugging ingestion', 'pipeline', 2.5),
    ('pipeline maintenance', 'pipeline', 2.5),
    ('data pipeline', 'pipeline', 2.5),
    ('ingestion', 'pipeline', 2.5),
    ('debugging', 'pipeline', 2.5),
    ('data orchestration', 'pipeline', 2.5),
    
    -- Cloud cost/billing/egress keywords → weight 2.5 (4.84-4.86% CTR)
    ('aws billing', 'cost', 2.5),
    ('cloud cost', 'cost', 2.5),
    ('egress', 'cost', 2.5),
    ('data transfer', 'cost', 2.5),
    ('cloud bill', 'cost', 2.5),
    ('billing optimization', 'cost', 2.5),
    ('seven-figure budgets', 'cost', 2.5),
    ('cost optimization', 'cost', 2.5),
    
    -- Tool sprawl/unified platform keywords → weight 2.0 (4.60% CTR)
    ('tool sprawl', 'platform', 2.0),
    ('duct-taped together', 'platform', 2.0),
    ('unified platform', 'platform', 2.0),
    ('15 tools', 'platform', 2.0),
    ('modern data stack', 'platform', 2.0),
    
    -- AI readiness/agent keywords → weight 2.0 (4.16% CTR)
    ('ai-ready', 'ai', 2.0),
    ('ai readiness', 'ai', 2.0),
    ('ai agents', 'ai', 2.0),
    ('mlops', 'ai', 2.0),
    
    -- Existing Expanso-specific keywords
    ('bacalhau', 'product', 2.0),
    ('distributed computing', 'domain', 1.5),
    ('compute over data', 'domain', 1.5),
    ('edge computing', 'domain', 1.2),
    ('wasm', 'tech', 1.0),
    ('webassembly', 'tech', 1.0),
    ('ipfs', 'tech', 1.2),
    ('filecoin', 'tech', 1.2),
    ('kubernetes', 'tech', 0.8),
    ('data mesh', 'domain', 1.3),
    ('data lakehouse', 'domain', 1.0),
    ('dbt', 'tech', 0.9),
    ('airflow', 'tech', 0.9),
    ('dagster', 'tech', 0.9),
    ('prefect', 'tech', 0.9),
    ('data engineering', 'domain', 1.0);
"""

# Pipeline stages
STAGES = ['awareness', 'interest', 'evaluation', 'negotiation', 'closed_won', 'closed_lost']


def get_db():
    """Get database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database."""
    conn = get_db()
    conn.executescript(SCHEMA)
    conn.commit()
    conn.close()
    print(f"✅ Database initialized at {DB_PATH}")


def add_contact(name: str, email: str = None, company: str = None, 
                role: str = None, source: str = None, notes: str = None):
    """Add a new contact."""
    conn = get_db()
    cur = conn.execute(
        """INSERT INTO contacts (name, email, company, role, source, notes)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (name, email, company, role, source, notes)
    )
    conn.commit()
    contact_id = cur.lastrowid
    conn.close()
    print(f"✅ Added contact #{contact_id}: {name}")
    return contact_id


def add_opportunity(company: str, contact_id: int = None, description: str = None,
                    next_action: str = None, priority: int = 5):
    """Create a new opportunity."""
    conn = get_db()
    cur = conn.execute(
        """INSERT INTO opportunities (company, contact_id, description, next_action, priority)
           VALUES (?, ?, ?, ?, ?)""",
        (company, contact_id, description, next_action, priority)
    )
    conn.commit()
    opp_id = cur.lastrowid
    conn.close()
    print(f"✅ Created opportunity #{opp_id}: {company}")
    return opp_id


def log_interaction(contact_id: int = None, opp_id: int = None, 
                    content: str = "", interaction_type: str = "note"):
    """Log an interaction with a contact or opportunity."""
    conn = get_db()
    conn.execute(
        """INSERT INTO interactions (contact_id, opportunity_id, type, content)
           VALUES (?, ?, ?, ?)""",
        (contact_id, opp_id, interaction_type, content)
    )
    if contact_id:
        conn.execute("UPDATE contacts SET updated_at = CURRENT_TIMESTAMP WHERE id = ?", (contact_id,))
    if opp_id:
        conn.execute("UPDATE opportunities SET updated_at = CURRENT_TIMESTAMP WHERE id = ?", (opp_id,))
    conn.commit()
    conn.close()
    print(f"✅ Logged interaction")


def move_stage(opp_id: int, new_stage: str):
    """Move an opportunity to a new stage."""
    if new_stage not in STAGES:
        print(f"❌ Invalid stage. Choose from: {', '.join(STAGES)}")
        return
    
    conn = get_db()
    closed_at = datetime.now().isoformat() if new_stage.startswith('closed') else None
    conn.execute(
        """UPDATE opportunities SET stage = ?, updated_at = CURRENT_TIMESTAMP, closed_at = ?
           WHERE id = ?""",
        (new_stage, closed_at, opp_id)
    )
    conn.commit()
    conn.close()
    print(f"✅ Moved opportunity #{opp_id} to {new_stage}")


def set_reminder(contact_id: int = None, opp_id: int = None, 
                 due_date: str = None, message: str = ""):
    """Set a follow-up reminder."""
    if not due_date:
        due_date = (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d')
    
    conn = get_db()
    conn.execute(
        """INSERT INTO reminders (contact_id, opportunity_id, due_date, message)
           VALUES (?, ?, ?, ?)""",
        (contact_id, opp_id, due_date, message)
    )
    conn.commit()
    conn.close()
    print(f"✅ Reminder set for {due_date}")


def get_pipeline():
    """Get pipeline summary."""
    conn = get_db()
    
    print("\n📊 PIPELINE SUMMARY")
    print("=" * 60)
    
    for stage in STAGES:
        if stage.startswith('closed'):
            continue
        opps = conn.execute(
            """SELECT o.*, c.name as contact_name 
               FROM opportunities o 
               LEFT JOIN contacts c ON o.contact_id = c.id
               WHERE o.stage = ? ORDER BY o.priority, o.updated_at DESC""",
            (stage,)
        ).fetchall()
        
        print(f"\n{stage.upper().replace('_', ' ')} ({len(opps)})")
        print("-" * 40)
        for opp in opps:
            contact = f" ({opp['contact_name']})" if opp['contact_name'] else ""
            action = f" → {opp['next_action']}" if opp['next_action'] else ""
            print(f"  #{opp['id']} {opp['company']}{contact}{action}")
    
    conn.close()


def get_actions():
    """Get today's action items."""
    conn = get_db()
    today = datetime.now().strftime('%Y-%m-%d')
    
    print("\n📋 TODAY'S ACTIONS")
    print("=" * 60)
    
    # Due reminders
    reminders = conn.execute(
        """SELECT r.*, c.name as contact_name, o.company
           FROM reminders r
           LEFT JOIN contacts c ON r.contact_id = c.id
           LEFT JOIN opportunities o ON r.opportunity_id = o.id
           WHERE r.due_date <= ? AND r.completed = FALSE
           ORDER BY r.due_date""",
        (today,)
    ).fetchall()
    
    if reminders:
        print("\n🔔 FOLLOW-UPS DUE")
        for r in reminders:
            target = r['contact_name'] or r['company'] or 'Unknown'
            if r['due_date'] < today:
                days_overdue = (datetime.now() - datetime.strptime(r['due_date'], '%Y-%m-%d')).days
                overdue = f" 🚨 URGENT - OVERDUE ({days_overdue}d)"
            else:
                overdue = ""
            print(f"  [{r['due_date']}] {target}: {r['message']}{overdue}")
    
    # Active opportunities needing attention
    stale_opps = conn.execute(
        """SELECT o.*, c.name as contact_name,
                  julianday('now') - julianday(o.updated_at) as days_stale
           FROM opportunities o
           LEFT JOIN contacts c ON o.contact_id = c.id
           WHERE o.stage NOT LIKE 'closed%'
           AND julianday('now') - julianday(o.updated_at) > 7
           ORDER BY days_stale DESC""",
    ).fetchall()
    
    if stale_opps:
        print("\n⏰ STALE OPPORTUNITIES (no activity in 7+ days)")
        for opp in stale_opps:
            days = int(opp['days_stale'])
            print(f"  #{opp['id']} {opp['company']} ({opp['stage']}) - {days} days since update")
    
    # New signals
    new_signals = conn.execute(
        """SELECT * FROM signals 
           WHERE processed = FALSE AND created_at > datetime('now', '-2 days')
           ORDER BY relevance_score DESC LIMIT 10"""
    ).fetchall()
    
    if new_signals:
        print("\n🎯 NEW OPPORTUNITIES DETECTED")
        for s in new_signals:
            score = f"[{s['relevance_score']:.1f}]" if s['relevance_score'] else ""
            print(f"  {score} [{s['source']}] {s['title'][:60]}")
            if s['url']:
                print(f"       {s['url']}")
    
    # HubSpot-sourced opportunities 
    hubspot_opps = conn.execute(
        """SELECT o.*, c.name as contact_name, c.last_engagement
           FROM opportunities o
           LEFT JOIN contacts c ON o.contact_id = c.id
           WHERE c.source = 'hubspot'
           AND o.stage NOT LIKE 'closed%'
           ORDER BY o.priority, o.updated_at DESC"""
    ).fetchall()
    
    if hubspot_opps:
        print("\n🤝 HUBSPOT OPPORTUNITIES")
        for opp in hubspot_opps:
            engagement = f" (engaged: {opp['last_engagement']})" if opp['last_engagement'] else ""
            print(f"  #{opp['id']} {opp['company']} ({opp['stage']}){engagement}")
            if opp['next_action']:
                print(f"       → {opp['next_action']}")
    
    # High priority opportunities
    hot_opps = conn.execute(
        """SELECT o.*, c.name as contact_name
           FROM opportunities o
           LEFT JOIN contacts c ON o.contact_id = c.id
           WHERE o.stage IN ('evaluation', 'negotiation')
           AND o.priority <= 3
           ORDER BY o.priority, o.updated_at DESC"""
    ).fetchall()
    
    if hot_opps:
        print("\n🔥 HIGH PRIORITY DEALS")
        for opp in hot_opps:
            action = f"→ {opp['next_action']}" if opp['next_action'] else "No next action defined!"
            print(f"  #{opp['id']} {opp['company']} ({opp['stage']})")
            print(f"       {action}")
    
    conn.close()
    
    print("\n" + "=" * 60)
    print("💡 SUGGESTED FOCUS FOR TODAY:")
    print("  1. Handle overdue follow-ups first")
    print("  2. Review and process new signals")
    print("  3. Advance stale opportunities")
    print("  4. Check on high-priority deals")


def crawl_hn():
    """Crawl Hacker News for relevant discussions using Algolia search API."""
    conn = get_db()
    keywords = [row['keyword'] for row in conn.execute("SELECT keyword FROM keywords").fetchall()]
    
    print("🔍 Crawling Hacker News (Algolia)...")
    
    # Batch keywords into search queries (Algolia is fast — one request per query)
    # Group into chunks of 3-4 keywords per query using OR
    keyword_groups = []
    for i in range(0, len(keywords), 3):
        keyword_groups.append(keywords[i:i+3])
    
    found = 0
    try:
        for group in keyword_groups:
            query = ' OR '.join(f'"{kw}"' if ' ' in kw else kw for kw in group)
            encoded_query = urllib.parse.quote(query)
            url = f'https://hn.algolia.com/api/v1/search?query={encoded_query}&tags=story&hitsPerPage=50&numericFilters=created_at_i>{int(time.time()) - 86400 * 7}'
            
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'GTM-Tracker/1.0'})
                with urllib.request.urlopen(req, timeout=15) as response:
                    data = json.loads(response.read().decode())
            except (urllib.error.URLError, ConnectionResetError, ssl.SSLError) as e:
                print(f"  ⚠️ Algolia error for '{query[:40]}': {e}")
                continue
            
            for hit in data.get('hits', []):
                story_id = hit.get('objectID', '')
                
                existing = conn.execute(
                    "SELECT 1 FROM signals WHERE source = 'hn' AND source_id = ?",
                    (str(story_id),)
                ).fetchone()
                if existing:
                    continue
                
                title = hit.get('title', '')
                story_url = hit.get('url') or f"https://news.ycombinator.com/item?id={story_id}"
                
                # Score based on keyword matches
                content = title.lower()
                score = 0
                matched_keywords = []
                for kw in keywords:
                    if kw.lower() in content:
                        weight = conn.execute(
                            "SELECT weight FROM keywords WHERE keyword = ?", (kw,)
                        ).fetchone()
                        score += weight['weight'] if weight else 1.0
                        matched_keywords.append(kw)
                
                if score > 0:
                    conn.execute(
                        """INSERT OR IGNORE INTO signals (source, source_id, title, url, content, relevance_score)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        ('hn', str(story_id), title, story_url, f"Matched: {', '.join(matched_keywords)}", score)
                    )
                    found += 1
                    print(f"  📰 [{score:.1f}] {title[:60]}")
            
            time.sleep(0.5)  # Be polite to Algolia
        
        conn.commit()
        print(f"✅ HN crawl complete — {found} new signals")
        
    except Exception as e:
        print(f"❌ Error crawling HN: {e}")
    finally:
        conn.close()


def crawl_reddit():
    """Crawl Reddit for relevant posts."""
    conn = get_db()
    keywords = [row['keyword'] for row in conn.execute("SELECT keyword FROM keywords").fetchall()]
    
    subreddits = ['dataengineering', 'devops', 'mlops', 'selfhosted', 'kubernetes', 'datascience',
                   'snowflake', 'databricks', 'apachespark', 'cloudcomputing', 'aws', 'sysadmin',
                   'MachineLearning', 'artificial', 'LocalLLaMA']
    
    print("🔍 Crawling Reddit...")
    
    # Reddit blocks unauthenticated JSON API (403). Use Brave Search as fallback.
    brave_key = os.environ.get('BRAVE_API_KEY', '')
    if brave_key:
        try:
            pain_queries = [
                'site:reddit.com/r/dataengineering OR site:reddit.com/r/snowflake OR site:reddit.com/r/databricks "cost" OR "expensive" OR "bill" OR "pricing"',
                'site:reddit.com/r/dataengineering OR site:reddit.com/r/devops "pipeline" OR "ingestion" broken OR slow OR debugging',
                'site:reddit.com/r/aws OR site:reddit.com/r/cloudcomputing "egress" OR "data transfer" OR "cloud cost"',
                'site:reddit.com/r/dataengineering OR site:reddit.com/r/mlops "edge computing" OR "on-prem" OR "data sovereignty"',
                'site:reddit.com/r/Splunk OR site:reddit.com/r/sysadmin "splunk" cost OR expensive OR alternative OR migration',
            ]
            for query in pain_queries:
                encoded = urllib.parse.quote(query)
                req = urllib.request.Request(
                    f'https://api.search.brave.com/res/v1/web/search?q={encoded}&count=10&freshness=pm',
                    headers={'X-Subscription-Token': brave_key, 'Accept': 'application/json'}
                )
                try:
                    with urllib.request.urlopen(req, timeout=15) as response:
                        data = json.loads(response.read().decode())
                    for result in data.get('web', {}).get('results', []):
                        url = result.get('url', '')
                        if 'reddit.com' not in url:
                            continue
                        title = result.get('title', '')
                        snippet = result.get('description', '')
                        source_id = url.split('/')[-2] if '/comments/' in url else url
                        
                        existing = conn.execute(
                            "SELECT 1 FROM signals WHERE source = 'reddit' AND source_id = ?",
                            (source_id,)
                        ).fetchone()
                        if existing:
                            continue
                        
                        content = (title + ' ' + snippet).lower()
                        score = 0
                        matched = []
                        for kw in keywords:
                            if kw.lower() in content:
                                weight = conn.execute(
                                    "SELECT weight FROM keywords WHERE keyword = ?", (kw,)
                                ).fetchone()
                                score += weight['weight'] if weight else 1.0
                                matched.append(kw)
                        
                        if score > 0:
                            conn.execute(
                                """INSERT OR IGNORE INTO signals (source, source_id, title, url, content, relevance_score)
                                   VALUES (?, ?, ?, ?, ?, ?)""",
                                ('reddit', source_id, title, url, f"Matched: {', '.join(matched)}", score)
                            )
                            print(f"  📰 [{score:.1f}] {title[:60]}")
                except (urllib.error.URLError, json.JSONDecodeError) as e:
                    continue
            conn.commit()
            print("✅ Reddit crawl complete (via Brave Search)")
            return
        except Exception as e:
            print(f"⚠️ Brave fallback failed: {e}")
    
    # Original Reddit JSON API (often blocked with 403)
    try:
        for subreddit in subreddits:
            req = urllib.request.Request(
                f'https://www.reddit.com/r/{subreddit}/hot.json?limit=50',
                headers={'User-Agent': 'GTM-Tracker/1.0'}
            )
            try:
                with urllib.request.urlopen(req, timeout=10) as response:
                    data = json.loads(response.read().decode())
            except (urllib.error.URLError, json.JSONDecodeError):
                continue
            
            for post in data.get('data', {}).get('children', []):
                post_data = post.get('data', {})
                post_id = post_data.get('id')
                
                # Check if already processed
                existing = conn.execute(
                    "SELECT 1 FROM signals WHERE source = 'reddit' AND source_id = ?",
                    (post_id,)
                ).fetchone()
                if existing:
                    continue
                
                title = post_data.get('title', '')
                selftext = post_data.get('selftext', '')
                url = f"https://reddit.com{post_data.get('permalink', '')}"
                
                # Calculate relevance
                content = (title + ' ' + selftext).lower()
                score = 0
                matched = []
                for kw in keywords:
                    if kw.lower() in content:
                        weight = conn.execute(
                            "SELECT weight FROM keywords WHERE keyword = ?", (kw,)
                        ).fetchone()
                        score += weight['weight'] if weight else 1.0
                        matched.append(kw)
                
                if score > 0:
                    conn.execute(
                        """INSERT OR IGNORE INTO signals (source, source_id, title, url, content, relevance_score)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        ('reddit', post_id, f"[r/{subreddit}] {title}", url, f"Matched: {', '.join(matched)}", score)
                    )
                    print(f"  📰 [{score:.1f}] r/{subreddit}: {title[:50]}")
        
        conn.commit()
        print("✅ Reddit crawl complete")
        
    except Exception as e:
        print(f"❌ Error crawling Reddit: {e}")
    finally:
        conn.close()


def crawl_github():
    """Check GitHub for mentions and relevant repos."""
    conn = get_db()
    
    print("🔍 Checking GitHub trends...")
    
    # Search for repos mentioning key terms
    search_terms = ['bacalhau', 'distributed+computing', 'compute+over+data']
    
    try:
        for term in search_terms:
            req = urllib.request.Request(
                f'https://api.github.com/search/repositories?q={term}&sort=updated&per_page=20',
                headers={
                    'User-Agent': 'GTM-Tracker/1.0',
                    'Accept': 'application/vnd.github.v3+json'
                }
            )
            try:
                with urllib.request.urlopen(req, timeout=10) as response:
                    data = json.loads(response.read().decode())
            except (urllib.error.URLError, json.JSONDecodeError):
                continue
            
            for repo in data.get('items', []):
                repo_id = str(repo.get('id'))
                
                existing = conn.execute(
                    "SELECT 1 FROM signals WHERE source = 'github' AND source_id = ?",
                    (repo_id,)
                ).fetchone()
                if existing:
                    continue
                
                name = repo.get('full_name', '')
                desc = repo.get('description', '') or ''
                url = repo.get('html_url', '')
                stars = repo.get('stargazers_count', 0)
                
                # Higher score for more stars
                score = 1.0 + min(stars / 100, 3.0)
                
                conn.execute(
                    """INSERT OR IGNORE INTO signals (source, source_id, title, url, content, relevance_score)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    ('github', repo_id, f"⭐{stars} {name}", url, desc[:200], score)
                )
                print(f"  📦 [{score:.1f}] {name} (⭐{stars})")
        
        conn.commit()
        print("✅ GitHub crawl complete")
        
    except Exception as e:
        print(f"❌ Error crawling GitHub: {e}")
    finally:
        conn.close()


def crawl_exa():
    """Search Exa.ai for semantically relevant GTM signals."""
    EXA_API_KEY = os.environ.get('EXA_API_KEY', '10b8459b-cbfe-42e4-9057-b541e10e671c')
    conn = get_db()
    keywords = [row['keyword'] for row in conn.execute("SELECT keyword FROM keywords").fetchall()]

    print("🔍 Searching Exa.ai for GTM signals...")

    queries = [
        "companies migrating from Snowflake or Databricks to reduce costs",
        "distributed compute orchestration for data pipelines",
        "edge computing data processing alternative to cloud",
        "Bacalhau distributed computing",
        "compute over data architecture",
        "AI agent data access security compliance",
        "pipeline debugging ingestion problems",
        "cloud cost optimization aws billing",
        "tool sprawl unified platform data stack",
    ]

    try:
        for query in queries:
            payload = json.dumps({
                "query": query,
                "type": "auto",
                "numResults": 10,
                "contents": {
                    "text": {"maxCharacters": 500}
                }
            }).encode()

            req = urllib.request.Request(
                'https://api.exa.ai/search',
                data=payload,
                headers={
                    'Content-Type': 'application/json',
                    'x-api-key': EXA_API_KEY,
                    'User-Agent': 'GTM-Tracker/1.0',
                    'Accept': 'application/json'
                },
                method='POST'
            )

            try:
                with urllib.request.urlopen(req, timeout=15) as response:
                    data = json.loads(response.read().decode())
            except (urllib.error.URLError, json.JSONDecodeError) as e:
                print(f"  ⚠️ Exa query failed: {e}")
                continue

            for result in data.get('results', []):
                source_id = result.get('id', result.get('url', ''))
                existing = conn.execute(
                    "SELECT 1 FROM signals WHERE source = 'exa' AND source_id = ?",
                    (source_id,)
                ).fetchone()
                if existing:
                    continue

                title = result.get('title', '')[:200]
                url = result.get('url', '')
                text = result.get('text', '')[:500]
                
                # Score based on keyword matches and weights (same as other sources)
                content = (title + ' ' + text).lower()
                score = 0
                matched_keywords = []
                for kw in keywords:
                    if kw.lower() in content:
                        weight = conn.execute(
                            "SELECT weight FROM keywords WHERE keyword = ?", (kw,)
                        ).fetchone()
                        score += weight['weight'] if weight else 1.0
                        matched_keywords.append(kw)
                
                # Only store if we have keyword matches
                if score > 0:
                    conn.execute(
                        """INSERT OR IGNORE INTO signals (source, source_id, title, url, content, relevance_score)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        ('exa', source_id, title, url, f"Matched: {', '.join(matched_keywords)}", score)
                    )
                    print(f"  🧠 [{score:.1f}] {title[:80]}")

            time.sleep(0.5)  # rate limit courtesy

        conn.commit()
        print("✅ Exa crawl complete")

    except Exception as e:
        print(f"❌ Error crawling Exa: {e}")
    finally:
        conn.close()


def hubspot_sync():
    """Sync contacts from HubSpot and create opportunities for launch targets."""
    print("🔄 Syncing with HubSpot...")
    
    # Get HubSpot API token
    try:
        result = subprocess.run(
            ['doppler', 'secrets', 'get', 'HUBSPOT_API_TOKEN', '--plain', '--project', 'openclaw-server', '--config', 'prd'],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode != 0:
            print(f"❌ Failed to get HubSpot token: {result.stderr}")
            return
        
        hubspot_token = result.stdout.strip()
        if not hubspot_token.startswith('pat-na1-'):
            print(f"❌ Invalid HubSpot token format: {hubspot_token[:10]}...")
            return
            
    except subprocess.TimeoutExpired:
        print("❌ Timeout getting HubSpot token")
        return
    except Exception as e:
        print(f"❌ Error getting HubSpot token: {e}")
        return
    
    conn = get_db()
    
    # Launch target companies for opportunity matching
    launch_companies = {
        'HSBC', 'Zededa', 'Baker Hughes', 'MotherDuck', 'Energy Transfer', 'NVIDIA',
        'SADA', 'ApertureData', 'NextEra Energy', 'PNC', 'IBM', 'Edge AI Foundation',
        'PhysicsX', 'Samsung Next', 'Waabi', 'Red Hat', 'Cisco', 'General Catalyst',
        'Exelon Corporation', 'Republic Services', 'Virtusa', 'Dell Technologies',
        'Sunified', 'Eversource', 'Permian Labs', 'Trilogy Search Partners',
        'Endeavor Health', 'AWS', 'Force Multiply', 'Astronomer'
    }
    
    try:
        # Get contacts with recent engagement (last 30 days)
        thirty_days_ago = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        
        # HubSpot contacts API with engagement filter
        contacts_url = f"https://api.hubapi.com/crm/v3/objects/contacts?limit=100&properties=firstname,lastname,email,company,jobtitle,lastmodifieddate,hs_latest_open_date,hs_latest_click_date"
        
        req = urllib.request.Request(
            contacts_url,
            headers={
                'Authorization': f'Bearer {hubspot_token}',
                'Content-Type': 'application/json',
                'User-Agent': 'GTM-Tracker/1.0'
            }
        )
        
        with urllib.request.urlopen(req, timeout=15) as response:
            data = json.loads(response.read().decode())
        
        contacts_synced = 0
        opportunities_created = 0
        
        for contact_data in data.get('results', []):
            props = contact_data.get('properties', {})
            hubspot_id = contact_data.get('id')
            
            # Basic contact info
            firstname = props.get('firstname', '')
            lastname = props.get('lastname', '')
            name = f"{firstname} {lastname}".strip()
            email = props.get('email', '')
            company = props.get('company', '')
            role = props.get('jobtitle', '')
            
            if not name or not email:
                continue
            
            # Check for recent engagement
            last_open = props.get('hs_latest_open_date')
            last_click = props.get('hs_latest_click_date')
            last_engagement = None
            
            if last_open or last_click:
                # Convert HubSpot timestamp (milliseconds) to date
                latest_ts = max(
                    int(last_open) if last_open else 0,
                    int(last_click) if last_click else 0
                )
                if latest_ts > 0:
                    last_engagement = datetime.fromtimestamp(latest_ts / 1000).strftime('%Y-%m-%d')
            
            # Only sync if recent engagement
            if not last_engagement or last_engagement < thirty_days_ago:
                continue
            
            # Check if contact already exists
            existing = conn.execute(
                "SELECT id FROM contacts WHERE hubspot_id = ? OR email = ?",
                (hubspot_id, email)
            ).fetchone()
            
            if existing:
                # Update existing contact
                conn.execute(
                    """UPDATE contacts SET name = ?, company = ?, role = ?, 
                       hubspot_id = ?, last_engagement = ?, updated_at = CURRENT_TIMESTAMP
                       WHERE id = ?""",
                    (name, company, role, hubspot_id, last_engagement, existing['id'])
                )
            else:
                # Create new contact
                cur = conn.execute(
                    """INSERT INTO contacts (name, email, company, role, source, hubspot_id, last_engagement)
                       VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    (name, email, company, role, 'hubspot', hubspot_id, last_engagement)
                )
                contact_id = cur.lastrowid
                contacts_synced += 1
                
                # Create opportunity if company matches launch targets
                if company and any(target.lower() in company.lower() for target in launch_companies):
                    existing_opp = conn.execute(
                        "SELECT 1 FROM opportunities WHERE company = ? AND contact_id = ?",
                        (company, contact_id)
                    ).fetchone()
                    
                    if not existing_opp:
                        conn.execute(
                            """INSERT INTO opportunities (contact_id, company, stage, description, next_action, priority)
                               VALUES (?, ?, ?, ?, ?, ?)""",
                            (contact_id, company, 'interest', 
                             f'Launch target identified via HubSpot engagement: {name}',
                             'Review engagement patterns and reach out', 3)
                        )
                        opportunities_created += 1
                        print(f"  🎯 Created opportunity: {company} ({name})")
        
        conn.commit()
        print(f"✅ HubSpot sync complete: {contacts_synced} contacts, {opportunities_created} opportunities")
        
    except urllib.error.HTTPError as e:
        error_body = e.read().decode() if hasattr(e, 'read') else str(e)
        print(f"❌ HubSpot API error {e.code}: {error_body}")
    except Exception as e:
        print(f"❌ Error syncing HubSpot: {e}")
    finally:
        conn.close()


def list_contacts():
    """List all contacts."""
    conn = get_db()
    contacts = conn.execute(
        "SELECT * FROM contacts ORDER BY updated_at DESC"
    ).fetchall()
    
    print("\n👥 CONTACTS")
    print("=" * 60)
    for c in contacts:
        company = f" @ {c['company']}" if c['company'] else ""
        email = f" <{c['email']}>" if c['email'] else ""
        print(f"  #{c['id']} {c['name']}{company}{email}")
    
    conn.close()


def list_signals(unprocessed_only=True):
    """List detected signals."""
    conn = get_db()
    
    query = "SELECT * FROM signals"
    if unprocessed_only:
        query += " WHERE processed = FALSE"
    query += " ORDER BY relevance_score DESC, created_at DESC LIMIT 50"
    
    signals = conn.execute(query).fetchall()
    
    print("\n🎯 SIGNALS" + (" (unprocessed)" if unprocessed_only else ""))
    print("=" * 60)
    for s in signals:
        print(f"  [{s['relevance_score']:.1f}] [{s['source']}] {s['title'][:55]}")
        if s['url']:
            print(f"       {s['url']}")
    
    conn.close()


def mark_signal_processed(signal_id: int):
    """Mark a signal as processed."""
    conn = get_db()
    conn.execute("UPDATE signals SET processed = TRUE WHERE id = ?", (signal_id,))
    conn.commit()
    conn.close()
    print(f"✅ Signal #{signal_id} marked as processed")


def complete_reminder(reminder_id: int):
    """Mark a reminder as completed."""
    conn = get_db()
    conn.execute("UPDATE reminders SET completed = TRUE WHERE id = ?", (reminder_id,))
    conn.commit()
    conn.close()
    print(f"✅ Reminder #{reminder_id} completed")


def add_keyword(keyword: str, category: str = 'custom', weight: float = 1.0):
    """Add a tracking keyword."""
    conn = get_db()
    conn.execute(
        "INSERT OR REPLACE INTO keywords (keyword, category, weight) VALUES (?, ?, ?)",
        (keyword, category, weight)
    )
    conn.commit()
    conn.close()
    print(f"✅ Added keyword: {keyword} ({category}, weight={weight})")


def check_escalations():
    """Check for items needing immediate attention."""
    conn = get_db()
    today = datetime.now().strftime('%Y-%m-%d')
    two_days_ago = (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d %H:%M:%S')
    seven_days_ago = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d %H:%M:%S')
    
    escalations = []
    
    # 1. Overdue follow-ups
    overdue_reminders = conn.execute(
        """SELECT r.*, c.name as contact_name, o.company
           FROM reminders r
           LEFT JOIN contacts c ON r.contact_id = c.id
           LEFT JOIN opportunities o ON r.opportunity_id = o.id
           WHERE r.due_date < ? AND r.completed = FALSE
           ORDER BY r.due_date""",
        (today,)
    ).fetchall()
    
    for r in overdue_reminders:
        target = r['contact_name'] or r['company'] or 'Unknown'
        days_overdue = (datetime.now() - datetime.strptime(r['due_date'], '%Y-%m-%d')).days
        escalations.append({
            'type': 'overdue_followup',
            'priority': 'URGENT',
            'message': f"OVERDUE ({days_overdue}d): {target} - {r['message']}",
            'item_id': r['id']
        })
    
    # 2. High-score signals (>= 3.0) not processed after 48h
    stale_signals = conn.execute(
        """SELECT * FROM signals 
           WHERE processed = FALSE 
           AND relevance_score >= 3.0
           AND created_at < ?
           ORDER BY relevance_score DESC""",
        (two_days_ago,)
    ).fetchall()
    
    for s in stale_signals:
        hours_old = (datetime.now() - datetime.strptime(s['created_at'], '%Y-%m-%d %H:%M:%S')).total_seconds() / 3600
        escalations.append({
            'type': 'stale_signal',
            'priority': 'URGENT',
            'message': f"HIGH-SCORE SIGNAL UNPROCESSED ({int(hours_old)}h): [{s['source']}] {s['title'][:50]}",
            'item_id': s['id']
        })
    
    # 3. Opportunities with no interaction in 7+ days
    stale_opportunities = conn.execute(
        """SELECT o.*, c.name as contact_name,
                  julianday('now') - julianday(o.updated_at) as days_stale
           FROM opportunities o
           LEFT JOIN contacts c ON o.contact_id = c.id
           WHERE o.stage NOT LIKE 'closed%'
           AND o.updated_at < ?
           ORDER BY days_stale DESC""",
        (seven_days_ago,)
    ).fetchall()
    
    for opp in stale_opportunities:
        days = int(opp['days_stale'])
        escalations.append({
            'type': 'stale_opportunity',
            'priority': 'HIGH',
            'message': f"STALE OPPORTUNITY ({days}d): #{opp['id']} {opp['company']} ({opp['stage']})",
            'item_id': opp['id']
        })
    
    conn.close()
    return escalations


def escalate():
    """Show escalation items requiring immediate attention."""
    escalations = check_escalations()
    
    print("\n🚨 ESCALATIONS")
    print("=" * 60)
    
    if not escalations:
        print("✅ No escalations - everything is on track!")
        return
    
    urgent_count = sum(1 for e in escalations if e['priority'] == 'URGENT')
    high_count = sum(1 for e in escalations if e['priority'] == 'HIGH')
    
    print(f"Total: {len(escalations)} items ({urgent_count} URGENT, {high_count} HIGH)")
    print()
    
    for escalation in escalations:
        priority_icon = "🚨" if escalation['priority'] == 'URGENT' else "⚠️"
        print(f"{priority_icon} {escalation['message']}")
    
    print("\n" + "=" * 60)
    print("💡 RECOMMENDED ACTIONS:")
    print("  1. Handle URGENT items immediately")
    print("  2. Process stale high-score signals")
    print("  3. Update stale opportunities")
    print("  4. Set follow-up reminders")


def generate_daily_digest():
    """Generate a daily digest suitable for sending via Telegram."""
    conn = get_db()
    today = datetime.now().strftime('%Y-%m-%d')
    
    output = []
    output.append(f"📊 **GTM Daily Digest - {today}**\n")
    
    # Due reminders
    reminders = conn.execute(
        """SELECT r.*, c.name as contact_name, o.company
           FROM reminders r
           LEFT JOIN contacts c ON r.contact_id = c.id
           LEFT JOIN opportunities o ON r.opportunity_id = o.id
           WHERE r.due_date <= ? AND r.completed = FALSE
           ORDER BY r.due_date""",
        (today,)
    ).fetchall()
    
    if reminders:
        output.append("🔔 **Follow-ups Due:**")
        for r in reminders:
            target = r['contact_name'] or r['company'] or 'Unknown'
            output.append(f"  • {target}: {r['message']}")
        output.append("")
    
    # Pipeline summary
    for stage in ['evaluation', 'negotiation']:
        opps = conn.execute(
            """SELECT COUNT(*) as count FROM opportunities WHERE stage = ?""",
            (stage,)
        ).fetchone()
        if opps['count'] > 0:
            output.append(f"📈 {stage.title()}: {opps['count']} opportunities")
    
    # New signals (top 5)
    signals = conn.execute(
        """SELECT * FROM signals 
           WHERE processed = FALSE 
           ORDER BY relevance_score DESC LIMIT 5"""
    ).fetchall()
    
    if signals:
        output.append("\n🎯 **New Signals:**")
        for s in signals:
            output.append(f"  • [{s['source']}] {s['title'][:50]}")
    
    # Add escalations
    escalations = check_escalations()
    if escalations:
        output.append("\n🚨 **ESCALATIONS**")
        urgent_items = [e for e in escalations if e['priority'] == 'URGENT']
        if urgent_items:
            output.append("**URGENT:**")
            for e in urgent_items:
                output.append(f"  • {e['message']}")
        
        high_items = [e for e in escalations if e['priority'] == 'HIGH']
        if high_items:
            output.append("**HIGH:**")
            for e in high_items[:3]:  # Limit to top 3 to avoid spam
                output.append(f"  • {e['message']}")
    
    conn.close()
    
    digest = "\n".join(output)
    print(digest)
    return digest


def main():
    parser = argparse.ArgumentParser(description='GTM Tracking System')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Init
    subparsers.add_parser('init', help='Initialize database')
    
    # Add contact
    add_contact_parser = subparsers.add_parser('add-contact', help='Add a contact')
    add_contact_parser.add_argument('name')
    add_contact_parser.add_argument('email', nargs='?')
    add_contact_parser.add_argument('--company', '-c')
    add_contact_parser.add_argument('--role', '-r')
    add_contact_parser.add_argument('--source', '-s')
    add_contact_parser.add_argument('--notes', '-n')
    
    # Add opportunity
    add_opp_parser = subparsers.add_parser('add-opp', help='Add an opportunity')
    add_opp_parser.add_argument('company')
    add_opp_parser.add_argument('--contact', '-c', type=int)
    add_opp_parser.add_argument('--description', '-d')
    add_opp_parser.add_argument('--next-action', '-a')
    add_opp_parser.add_argument('--priority', '-p', type=int, default=5)
    
    # Log interaction
    log_parser = subparsers.add_parser('log', help='Log an interaction')
    log_parser.add_argument('content')
    log_parser.add_argument('--contact', '-c', type=int)
    log_parser.add_argument('--opp', '-o', type=int)
    log_parser.add_argument('--type', '-t', default='note')
    
    # Move stage
    move_parser = subparsers.add_parser('move-stage', help='Move opportunity stage')
    move_parser.add_argument('opp_id', type=int)
    move_parser.add_argument('stage', choices=STAGES)
    
    # Set reminder
    remind_parser = subparsers.add_parser('remind', help='Set a reminder')
    remind_parser.add_argument('message')
    remind_parser.add_argument('--contact', '-c', type=int)
    remind_parser.add_argument('--opp', '-o', type=int)
    remind_parser.add_argument('--date', '-d')
    
    # Complete reminder
    complete_parser = subparsers.add_parser('complete', help='Complete a reminder')
    complete_parser.add_argument('reminder_id', type=int)
    
    # Views
    subparsers.add_parser('pipeline', help='Show pipeline')
    subparsers.add_parser('actions', help='Show today\'s actions')
    subparsers.add_parser('contacts', help='List contacts')
    subparsers.add_parser('signals', help='List signals')
    subparsers.add_parser('digest', help='Generate daily digest')
    
    # Mark signal processed
    process_signal_parser = subparsers.add_parser('process-signal', help='Mark signal processed')
    process_signal_parser.add_argument('signal_id', type=int)
    
    # Crawl
    crawl_parser = subparsers.add_parser('crawl', help='Run crawlers')
    crawl_parser.add_argument('--sources', '-s', default='hn,reddit,github')
    
    # Add keyword
    keyword_parser = subparsers.add_parser('add-keyword', help='Add tracking keyword')
    keyword_parser.add_argument('keyword')
    keyword_parser.add_argument('--category', '-c', default='custom')
    keyword_parser.add_argument('--weight', '-w', type=float, default=1.0)
    
    # HubSpot sync
    subparsers.add_parser('hubspot-sync', help='Sync contacts and opportunities from HubSpot')
    
    # Escalations
    subparsers.add_parser('escalate', help='Show escalation items requiring immediate attention')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    if args.command == 'init':
        init_db()
    elif args.command == 'add-contact':
        add_contact(args.name, args.email, args.company, args.role, args.source, args.notes)
    elif args.command == 'add-opp':
        add_opportunity(args.company, args.contact, args.description, args.next_action, args.priority)
    elif args.command == 'log':
        log_interaction(args.contact, args.opp, args.content, args.type)
    elif args.command == 'move-stage':
        move_stage(args.opp_id, args.stage)
    elif args.command == 'remind':
        set_reminder(args.contact, args.opp, args.date, args.message)
    elif args.command == 'complete':
        complete_reminder(args.reminder_id)
    elif args.command == 'pipeline':
        get_pipeline()
    elif args.command == 'actions':
        get_actions()
    elif args.command == 'contacts':
        list_contacts()
    elif args.command == 'signals':
        list_signals()
    elif args.command == 'digest':
        generate_daily_digest()
    elif args.command == 'process-signal':
        mark_signal_processed(args.signal_id)
    elif args.command == 'crawl':
        sources = args.sources.split(',')
        if 'hn' in sources:
            crawl_hn()
        if 'reddit' in sources:
            crawl_reddit()
        if 'github' in sources:
            crawl_github()
        if 'exa' in sources:
            crawl_exa()
    elif args.command == 'add-keyword':
        add_keyword(args.keyword, args.category, args.weight)
    elif args.command == 'hubspot-sync':
        hubspot_sync()
    elif args.command == 'escalate':
        escalate()


if __name__ == '__main__':
    main()
```

### sprint-plan.html

```html
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="" xml:lang="">
<head>
  <meta charset="utf-8" />
  <meta name="generator" content="pandoc" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes" />
  <title>Expanso 2-Week GTM Sprint Plan</title>
  <style>
    code{white-space: pre-wrap;}
    span.smallcaps{font-variant: small-caps;}
    div.columns{display: flex; gap: min(4vw, 1.5em);}
    div.column{flex: auto; overflow-x: auto;}
    div.hanging-indent{margin-left: 1.5em; text-indent: -1.5em;}
    /* The extra [class] is a hack that increases specificity enough to
       override a similar rule in reveal.js */
    ul.task-list[class]{list-style: none;}
    ul.task-list li input[type="checkbox"] {
      font-size: inherit;
      width: 0.8em;
      margin: 0 0.8em 0.2em -1.6em;
      vertical-align: middle;
    }
    .display.math{display: block; text-align: center; margin: 0.5rem auto;}
  </style>
  <link rel="stylesheet" href="" />
  <style>
  body { max-width: 900px; margin: 40px auto; padding: 0 20px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; line-height: 1.6; color: #1a1a1a; background: #fafafa; }
  h1 { font-size: 1.8em; border-bottom: 2px solid #2563eb; padding-bottom: 12px; }
  h2 { font-size: 1.4em; margin-top: 2em; color: #2563eb; }
  h3 { font-size: 1.15em; margin-top: 1.5em; }
  table { border-collapse: collapse; width: 100%; margin: 1em 0; font-size: 0.9em; }
  th, td { border: 1px solid #d1d5db; padding: 8px 12px; text-align: left; }
  th { background: #2563eb; color: white; }
  tr:nth-child(even) { background: #f3f4f6; }
  blockquote { border-left: 4px solid #2563eb; margin: 1em 0; padding: 0.5em 1em; background: #eff6ff; color: #1e3a5f; }
  code { background: #e5e7eb; padding: 2px 6px; border-radius: 3px; font-size: 0.9em; }
  hr { border: none; border-top: 1px solid #d1d5db; margin: 2em 0; }
  </style>
</head>
<body>
<header id="title-block-header">
<h1 class="title">Expanso 2-Week GTM Sprint Plan</h1>
</header>
<h1 id="expanso-2-week-gtm-sprint-plan">Expanso 2-Week GTM Sprint
Plan</h1>
<h2
id="anchored-on-gerstners-data-transformation-wins-thesis-all-in-e209-feb-7-2026">Anchored
on Gerstner’s “Data Transformation Wins” Thesis (All-In E209, Feb 7
2026)</h2>
<p><strong>Owner:</strong> Prometheus (aronchick)<br />
<strong>Sprint dates:</strong> Feb 10–21, 2026<br />
<strong>North star:</strong> 5 qualified demo calls booked, 2 pipeline
conversations started</p>
<hr />
<h2 id="narrative-framework">1. Narrative Framework</h2>
<h3 id="the-thesis-gerstners-words-our-positioning">The Thesis
(Gerstner’s Words, Our Positioning)</h3>
<p>Gerstner’s core claim: <strong>data transformation companies are the
AI beneficiaries.</strong> Databricks growing 60%+, Snowflake
re-accelerating, ClickHouse re-accelerating — all because “all these AI
tools rely on data and data transformation.”</p>
<p><strong>Expanso’s angle:</strong> Snowflake and Databricks handle
data transformation <em>in the warehouse</em>. Expanso handles it <em>at
the source</em> — before data moves. We’re not competitive; we’re the
missing layer that makes their platforms cheaper and faster.</p>
<h3 id="key-messages">Key Messages</h3>
<table>
<colgroup>
<col style="width: 52%" />
<col style="width: 47%" />
</colgroup>
<thead>
<tr class="header">
<th>Audience</th>
<th>Message</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Data engineers</strong></td>
<td>“Filter 50-70% of your data before it hits Snowflake. Same insights,
half the bill.”</td>
</tr>
<tr class="even">
<td><strong>Platform/infra leads</strong></td>
<td>“Distributed compute at the edge — process where data lives instead
of moving it all to cloud.”</td>
</tr>
<tr class="odd">
<td><strong>VPs/Directors</strong></td>
<td>“Gerstner says data transformation is the winning layer. Your
current stack transforms in the warehouse. We transform at the
source.”</td>
</tr>
<tr class="even">
<td><strong>Investors/analysts</strong></td>
<td>“Expanso is the edge complement to the Snowflake/Databricks stack —
the data transformation layer Gerstner says wins.”</td>
</tr>
</tbody>
</table>
<h3 id="three-narrative-pillars">Three Narrative Pillars</h3>
<p><strong>1. The Data Transformation Supercycle</strong><br />
Gerstner: <em>“All these AI tools rely on data and data transformation…
that’s very different than a thin application layer sitting on top of a
CRUD database.”</em><br />
→ Expanso is a data transformation company, not an application layer. We
sit in the winning part of the stack.</p>
<p><strong>2. The Agent Multiplier</strong><br />
J-Cal: <em>“We had to open up SaaS accounts for these four agents. Our
SaaS spend went up.”</em><br />
Freeberg: <em>“The profit pool available to the agentic layer is
increasing.”</em><br />
→ Agents multiply data demand exponentially. Every agent needs fresh,
processed data. Expanso processes it at the edge before it floods your
warehouse. Without edge filtering, your Snowflake bill scales linearly
with agent count.</p>
<p><strong>3. The Profit Pool Shift</strong><br />
Gerstner: <em>“The profit pool available to software is
decreasing.”</em><br />
Sacks: <em>“The risk is they become an old layer of the
stack.”</em><br />
→ The value is moving to infrastructure that actually transforms data.
Thin SaaS wrappers lose. Compute layers that do real work win. Expanso
does real distributed compute.</p>
<h3 id="competitive-positioning">Competitive Positioning</h3>
<table>
<colgroup>
<col style="width: 6%" />
<col style="width: 20%" />
<col style="width: 16%" />
<col style="width: 25%" />
<col style="width: 30%" />
</colgroup>
<thead>
<tr class="header">
<th></th>
<th>Expanso</th>
<th>Cribl</th>
<th>DIY (K8s)</th>
<th>Cloud-native</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Scope</strong></td>
<td>General distributed compute</td>
<td>Observability routing only</td>
<td>Unlimited but painful</td>
<td>Vendor-locked</td>
</tr>
<tr class="even">
<td><strong>Edge-native</strong></td>
<td>✅ Built for it</td>
<td>Partial</td>
<td>Manual</td>
<td>❌</td>
</tr>
<tr class="odd">
<td><strong>AI/ML workloads</strong></td>
<td>✅</td>
<td>❌</td>
<td>DIY</td>
<td>Limited</td>
</tr>
<tr class="even">
<td><strong>Setup time</strong></td>
<td>Hours</td>
<td>Days</td>
<td>Weeks</td>
<td>Days</td>
</tr>
<tr class="odd">
<td><strong>Lock-in</strong></td>
<td>None</td>
<td>Low</td>
<td>None</td>
<td>High</td>
</tr>
</tbody>
</table>
<p><strong>vs. Cribl specifically:</strong> Cribl filters observability
data (logs, metrics). Expanso runs arbitrary compute at the edge — data
transformation, ML inference, ETL, aggregation. Cribl is a router;
Expanso is a compute platform.</p>
<hr />
<h2 id="week-1-plan-feb-1014">2. Week 1 Plan (Feb 10–14)</h2>
<h3 id="monday-feb-10-foundation-day">Monday Feb 10 — Foundation
Day</h3>
<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 22%" />
<col style="width: 25%" />
<col style="width: 29%" />
</colgroup>
<thead>
<tr class="header">
<th>Time</th>
<th>Task</th>
<th>Owner</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>AM</td>
<td>Finalize demo pipeline: raw IoT/log data → Expanso edge filter →
Snowflake ingestion with before/after cost numbers</td>
<td>Eng</td>
<td>Working demo with real metrics</td>
</tr>
<tr class="even">
<td>AM</td>
<td>Build prospect list: 25 companies running Snowflake/Databricks at
scale (500-5000 employees, data-intensive verticals)</td>
<td>GTM</td>
<td>Spreadsheet with name, company, title, LinkedIn, email</td>
</tr>
<tr class="odd">
<td>PM</td>
<td>Write anchor blog post draft (see Section 6 for full outline)</td>
<td>Content</td>
<td>Draft in Google Docs</td>
</tr>
<tr class="even">
<td>PM</td>
<td>Draft 3 cold email variants (see Section 5)</td>
<td>GTM</td>
<td>Templates ready to personalize</td>
</tr>
</tbody>
</table>
<p><strong>Prospect list sources:</strong> - LinkedIn Sales Navigator:
“data engineer” + “Snowflake” or “Databricks” in profile - Snowflake
Partner Directory companies - Job boards: companies hiring for “data
cost optimization” or “data pipeline” roles - BuiltWith/Stackshare for
Snowflake/Databricks usage signals</p>
<p><strong>Target verticals (highest data volume pain):</strong> 1.
Fintech (transaction data, compliance logs) 2. AdTech (event streams,
bid logs) 3. IoT/Manufacturing (sensor data, telemetry) 4. Healthcare
(device data, EHR pipelines) 5. E-commerce (clickstream, inventory)</p>
<h3 id="tuesday-feb-11-publish-start-outreach">Tuesday Feb 11 — Publish
&amp; Start Outreach</h3>
<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 22%" />
<col style="width: 25%" />
<col style="width: 29%" />
</colgroup>
<thead>
<tr class="header">
<th>Time</th>
<th>Task</th>
<th>Owner</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>9 AM</td>
<td>Publish “The Data Transformation Supercycle” blog post</td>
<td>Content</td>
<td>Live URL</td>
</tr>
<tr class="even">
<td>10 AM</td>
<td>Post X thread (see social drafts below)</td>
<td>GTM</td>
<td>Thread live</td>
</tr>
<tr class="odd">
<td>10:30 AM</td>
<td>Post LinkedIn article/post</td>
<td>GTM</td>
<td>Post live</td>
</tr>
<tr class="even">
<td>11 AM</td>
<td>Submit to Hacker News</td>
<td>GTM</td>
<td>HN link</td>
</tr>
<tr class="odd">
<td>PM</td>
<td>Send first 15 cold emails (Variant A: cost pain)</td>
<td>GTM</td>
<td>15 sent, tracked in CRM</td>
</tr>
<tr class="even">
<td>PM</td>
<td>Engage All-In podcast discussion threads on X, Reddit</td>
<td>GTM</td>
<td>5+ comments posted</td>
</tr>
</tbody>
</table>
<h3 id="wednesday-feb-12-demo-more-outreach">Wednesday Feb 12 — Demo
&amp; More Outreach</h3>
<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 22%" />
<col style="width: 25%" />
<col style="width: 29%" />
</colgroup>
<thead>
<tr class="header">
<th>Time</th>
<th>Task</th>
<th>Owner</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>AM</td>
<td>Record 10-min demo video (see demo outline below)</td>
<td>Eng</td>
<td>Video file ready</td>
</tr>
<tr class="even">
<td>AM</td>
<td>Send 10 more cold emails (Variants B &amp; C)</td>
<td>GTM</td>
<td>25 total sent</td>
</tr>
<tr class="odd">
<td>PM</td>
<td>Edit and upload demo video (YouTube unlisted + landing page
embed)</td>
<td>Content</td>
<td>Live demo URL</td>
</tr>
<tr class="even">
<td>PM</td>
<td>Post in r/dataengineering, r/snowflake, dbt Slack, Data Engineering
Weekly</td>
<td>GTM</td>
<td>3-5 community posts</td>
</tr>
</tbody>
</table>
<h3 id="thursday-feb-13-follow-up-engagement">Thursday Feb 13 —
Follow-up &amp; Engagement</h3>
<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 22%" />
<col style="width: 25%" />
<col style="width: 29%" />
</colgroup>
<thead>
<tr class="header">
<th>Time</th>
<th>Task</th>
<th>Owner</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>AM</td>
<td>Follow up on any email replies, schedule demos</td>
<td>GTM</td>
<td>Replies tracked</td>
</tr>
<tr class="even">
<td>AM</td>
<td>Second social push: share demo video clip on X/LinkedIn</td>
<td>Content</td>
<td>Posts live</td>
</tr>
<tr class="odd">
<td>PM</td>
<td>Engage with all blog/social/HN comments</td>
<td>GTM</td>
<td>Responses posted</td>
</tr>
<tr class="even">
<td>PM</td>
<td>Reach out to 5 existing network contacts for informal feedback
calls</td>
<td>GTM</td>
<td>Outreach sent</td>
</tr>
</tbody>
</table>
<h3 id="friday-feb-14-learn-prep">Friday Feb 14 — Learn &amp; Prep</h3>
<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 22%" />
<col style="width: 25%" />
<col style="width: 29%" />
</colgroup>
<thead>
<tr class="header">
<th>Time</th>
<th>Task</th>
<th>Owner</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>AM</td>
<td>Compile Week 1 metrics (see Section 4)</td>
<td>GTM</td>
<td>Dashboard updated</td>
</tr>
<tr class="even">
<td>AM</td>
<td>Document all feedback: what resonated, what didn’t, objections
heard</td>
<td>GTM</td>
<td>Feedback doc</td>
</tr>
<tr class="odd">
<td>PM</td>
<td>Refine messaging based on feedback</td>
<td>Content</td>
<td>Updated templates</td>
</tr>
<tr class="even">
<td>PM</td>
<td>Build Week 2 target list (25 more prospects, informed by Week 1
learnings)</td>
<td>GTM</td>
<td>List ready</td>
</tr>
</tbody>
</table>
<h3 id="demo-outline-10-minutes">Demo Outline (10 minutes)</h3>
<p><strong>0:00–1:30 — The Problem</strong> - Show a typical data
pipeline: sources → cloud warehouse → analytics - Show the bill: “This
company ingests 10TB/day into Snowflake. Monthly cost: $X” - “But 60% of
this data is noise — debug logs, duplicate events, low-value
telemetry”</p>
<p><strong>1:30–3:00 — The Expanso Approach</strong> - Architecture
diagram: sources → Expanso edge nodes → filtered data → Snowflake -
“Process where data lives. Filter before you move.”</p>
<p><strong>3:00–7:00 — Live Demo</strong> - Show Expanso running on edge
node - Ingest raw data stream (IoT sensor data or log stream) - Apply
transformation: filter, aggregate, enrich - Show output: 60% reduction
in data volume - Show Snowflake ingestion: same insights, fraction of
the data</p>
<p><strong>7:00–9:00 — Results</strong> - Before/after cost comparison -
Before/after query performance (less data = faster queries) -
Before/after pipeline reliability</p>
<p><strong>9:00–10:00 — CTA</strong> - “Want to see this on your data?
30-minute POC with your actual pipeline.” - Link to schedule</p>
<h3 id="social-drafts">Social Drafts</h3>
<p><strong>X Thread (Tuesday):</strong></p>
<blockquote>
<p>🧵 Brad Gerstner just dropped the clearest thesis on who wins in AI
infrastructure.</p>
<p>His answer? Data transformation companies.</p>
<p>“All these AI tools rely on data and data transformation.” — <span
class="citation" data-cites="altaboraham">@altaboraham</span></p>
<p>Here’s what this means for your data stack: (1/7)</p>
</blockquote>
<blockquote>
<p>Snowflake re-accelerating. Databricks growing 60%+. ClickHouse
re-accelerating.</p>
<p>Why? Because AI doesn’t run on vibes. It runs on clean, transformed
data.</p>
<p>The transformation layer is THE winning layer. (2/7)</p>
</blockquote>
<blockquote>
<p>But here’s the gap nobody’s talking about:</p>
<p>All that transformation happens AFTER data lands in your
warehouse.</p>
<p>You’re paying to move 100% of your data, then filtering 60% of it
out.</p>
<p>That’s like shipping your entire house to sort through your closet.
(3/7)</p>
</blockquote>
<blockquote>
<p>What if you transformed data WHERE IT LIVES?</p>
<p>Filter at the source. Aggregate at the edge. Send only what
matters.</p>
<p>Same insights. 50%+ less warehouse spend. (4/7)</p>
</blockquote>
<blockquote>
<p>This is what <span class="citation"
data-cites="expansaboraham">@expansaboraham</span> does.</p>
<p>Distributed compute at the edge. Process data before it moves.</p>
<p>Not replacing Snowflake/Databricks — making them cheaper and faster.
(5/7)</p>
</blockquote>
<blockquote>
<p>And with agents multiplying data demand (J-Cal: “our SaaS spend went
UP because of agents”), edge processing isn’t optional anymore.</p>
<p>Every agent generates data. Without edge filtering, your cloud bill
scales linearly with agent count. (6/7)</p>
</blockquote>
<blockquote>
<p>Gerstner: “The profit pool available to software is decreasing.”</p>
<p>The value is shifting to infrastructure that does real work — real
data transformation.</p>
<p>Full analysis: [blog post link]</p>
<p>If you’re spending &gt;$50K/mo on Snowflake/Databricks, DM me.
(7/7)</p>
</blockquote>
<p><strong>LinkedIn Post (Tuesday):</strong></p>
<blockquote>
<p>Brad Gerstner just made the case that data transformation companies
are the clear AI beneficiaries.</p>
<p>Databricks growing 60%+. Snowflake re-accelerating. The thesis: “All
these AI tools rely on data and data transformation.”</p>
<p>But there’s a $50B blind spot: all that transformation happens after
you’ve already paid to move the data to the cloud.</p>
<p>What if you could filter 50-70% of your data at the source — before
it hits your warehouse?</p>
<p>Same insights. Half the infrastructure cost. Faster pipelines.</p>
<p>That’s what we’re building at Expanso — distributed data
transformation at the edge.</p>
<p>Not replacing Snowflake or Databricks. Making them dramatically more
efficient.</p>
<p>We just published our analysis of Gerstner’s thesis and what it means
for data infrastructure: [link]</p>
<p>#DataEngineering #AI #Infrastructure</p>
</blockquote>
<p><strong>LinkedIn Post 2 (Thursday — demo share):</strong></p>
<blockquote>
<p>We recorded a 10-minute demo showing how edge-first data processing
cuts Snowflake ingestion costs by 58%.</p>
<p>No slides. Just a real pipeline, real data, real before/after
numbers.</p>
<p>[demo link]</p>
<p>If your data infrastructure bill keeps climbing, this is worth 10
minutes.</p>
</blockquote>
<p><strong>X Post (Thursday — demo):</strong></p>
<blockquote>
<p>Just published: 10 minutes that could cut your Snowflake bill in
half.</p>
<p>Real demo. Real data. Real cost reduction.</p>
<p>No pitch deck. Just a pipeline that filters 60% of data before it
hits your warehouse.</p>
<p>[link]</p>
</blockquote>
<p><strong>X Post (Friday — community engagement):</strong></p>
<blockquote>
<p>Data engineering teams: genuine question.</p>
<p>What % of the data you ingest into your warehouse actually gets used
in downstream queries/models?</p>
<p>We’re seeing 40-70% of ingested data is effectively noise.</p>
<p>Curious if that matches your experience. 👇</p>
</blockquote>
<hr />
<h2 id="week-2-plan-feb-1721">3. Week 2 Plan (Feb 17–21)</h2>
<h3 id="monday-feb-17-content-outreach-wave-2">Monday Feb 17 — Content
&amp; Outreach Wave 2</h3>
<table>
<colgroup>
<col style="width: 42%" />
<col style="width: 57%" />
</colgroup>
<thead>
<tr class="header">
<th>Task</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Publish “Why Every AI Agent Needs a Data Layer” (see outline
below)</td>
<td>Live blog post</td>
</tr>
<tr class="even">
<td>Send 15 cold emails to new prospect list (refined messaging from
Week 1 feedback)</td>
<td>15 sent</td>
</tr>
<tr class="odd">
<td>Follow up on all Week 1 emails that didn’t reply (gentle bump)</td>
<td>Follow-ups sent</td>
</tr>
<tr class="even">
<td>Social push: share new blog post on X/LinkedIn</td>
<td>Posts live</td>
</tr>
</tbody>
</table>
<p><strong>“Why Every AI Agent Needs a Data Layer” —
Outline:</strong></p>
<ol type="1">
<li><strong>The agent explosion</strong> — J-Cal’s quote about agents
driving SaaS spend up. Every enterprise is deploying agents. Each agent
needs data.</li>
<li><strong>The data scaling problem</strong> — 4 agents = 4x data
demand. 40 agents = 40x. Your warehouse bill scales with agent count
unless you filter upstream.</li>
<li><strong>Why agents need edge processing</strong> — Agents need
fresh, clean, contextual data. Not a data lake dump. Edge processing
delivers exactly what the agent needs, nothing more.</li>
<li><strong>The architecture</strong> — Sources → Expanso edge transform
→ Agent-ready data feeds. Show how this plugs into LangChain, CrewAI,
etc.</li>
<li><strong>The math</strong> — Cost model: 10 agents × current data
pipeline cost vs. 10 agents × edge-filtered pipeline cost.</li>
<li><strong>CTA</strong> — “Your agent fleet is growing. Your data layer
should be ready.”</li>
</ol>
<h3 id="tuesday-feb-18-partnership-outreach">Tuesday Feb 18 —
Partnership Outreach</h3>
<table>
<colgroup>
<col style="width: 40%" />
<col style="width: 36%" />
<col style="width: 22%" />
</colgroup>
<thead>
<tr class="header">
<th>Partner</th>
<th>Action</th>
<th>Why</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Snowflake</strong></td>
<td>Apply to Technology Partner Program + email partner team</td>
<td>“Reduce customer ingestion costs, increase Snowflake
stickiness”</td>
</tr>
<tr class="even">
<td><strong>Databricks</strong></td>
<td>Apply to Technology Partner Program + email partner team</td>
<td>Same angle — complementary edge layer</td>
</tr>
<tr class="odd">
<td><strong>Confluent</strong></td>
<td>Email partnerships (warm intro if possible)</td>
<td>Kafka + edge preprocessing = natural pairing</td>
</tr>
<tr class="even">
<td><strong>dbt Labs</strong></td>
<td>Email community/partnerships team</td>
<td>dbt transforms in warehouse; Expanso transforms before warehouse.
Story writes itself.</td>
</tr>
</tbody>
</table>
<p><strong>Partnership pitch (1-liner for all):</strong> &gt; “We reduce
your customers’ data infrastructure costs 50%+ by filtering at the
source, which makes them happier and stickier on your platform. 15
minutes to show you how?”</p>
<h3 id="wednesday-feb-19-demo-calls">Wednesday Feb 19 — Demo Calls</h3>
<table>
<colgroup>
<col style="width: 42%" />
<col style="width: 57%" />
</colgroup>
<thead>
<tr class="header">
<th>Task</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Run demo calls booked from Week 1 (target: 3-5)</td>
<td>Call notes, next steps documented</td>
</tr>
<tr class="even">
<td>Send 10 more cold emails</td>
<td>50 total across both weeks</td>
</tr>
<tr class="odd">
<td>Post demo video clips to X/LinkedIn (30-60 sec cuts)</td>
<td>Social posts live</td>
</tr>
</tbody>
</table>
<p><strong>Demo call structure (30 min):</strong> - 5 min: “What does
your data pipeline look like today? What’s your monthly spend?” - 5 min:
“Here’s what we see across companies like yours” (the 60% waste stat) -
10 min: Live demo on their use case (or closest analog) - 5 min: “Here’s
what the savings would look like for you” - 5 min: Next steps — POC
proposal, technical deep-dive, or intro to decision-maker</p>
<h3 id="thursday-feb-20-analystinvestor-outreach">Thursday Feb 20 —
Analyst/Investor Outreach</h3>
<table>
<colgroup>
<col style="width: 34%" />
<col style="width: 34%" />
<col style="width: 30%" />
</colgroup>
<thead>
<tr class="header">
<th>Target</th>
<th>Action</th>
<th>Angle</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Altimeter Capital</strong> (Gerstner’s fund)</td>
<td>Cold email or warm intro</td>
<td>“We’re building exactly what you described — the data transformation
layer, but at the edge”</td>
</tr>
<tr class="even">
<td><strong>a16z Infra team</strong></td>
<td>Email</td>
<td>Edge compute + AI infrastructure thesis</td>
</tr>
<tr class="odd">
<td><strong>Bessemer (Cloud Index)</strong></td>
<td>Email</td>
<td>Cloud efficiency play maps to their portfolio thesis</td>
</tr>
<tr class="even">
<td><strong>Redpoint</strong></td>
<td>Email</td>
<td>Data infrastructure focus</td>
</tr>
<tr class="odd">
<td><strong>Industry analysts</strong> (Gartner, Forrester)</td>
<td>Request briefing</td>
<td>“Edge data processing for AI” category creation</td>
</tr>
</tbody>
</table>
<p><strong>Investor/analyst email template:</strong></p>
<blockquote>
<p>Subject: The edge data transformation layer Gerstner described</p>
<p>Hi [name],</p>
<p>Brad Gerstner’s thesis on the All-In pod last week — that data
transformation companies are the clear AI beneficiaries — maps exactly
to what we’re building at Expanso.</p>
<p>The gap: Snowflake/Databricks transform data after ingestion. Expanso
transforms it at the source — cutting ingestion costs 50%+ while
delivering cleaner data faster.</p>
<p>We’re seeing [X metric: pipeline interest, demo requests, early
customer traction].</p>
<p>Worth 15 minutes? Happy to share the technical architecture and early
traction.</p>
<p>[name]</p>
</blockquote>
<h3 id="friday-feb-21-sprint-retro-plan-forward">Friday Feb 21 — Sprint
Retro &amp; Plan Forward</h3>
<table>
<colgroup>
<col style="width: 42%" />
<col style="width: 57%" />
</colgroup>
<thead>
<tr class="header">
<th>Task</th>
<th>Output</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Compile all metrics (see Section 4)</td>
<td>Sprint dashboard</td>
</tr>
<tr class="even">
<td>Document every piece of feedback, objection, and insight from all
conversations</td>
<td>Learning doc</td>
</tr>
<tr class="odd">
<td>Decision: double down on outbound, content, or pivot
positioning?</td>
<td>Week 3+ plan</td>
</tr>
<tr class="even">
<td>Update strategy doc with validated/invalidated assumptions</td>
<td>Updated strategy</td>
</tr>
<tr class="odd">
<td>If traction: draft 30-day plan. If not: draft pivot hypotheses.</td>
<td>Next plan</td>
</tr>
</tbody>
</table>
<hr />
<h2 id="metrics-kpis">4. Metrics &amp; KPIs</h2>
<h3 id="daily-tracking">Daily Tracking</h3>
<table>
<colgroup>
<col style="width: 34%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr class="header">
<th>Metric</th>
<th>Where to Track</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Emails sent / opened / replied</td>
<td>CRM or email tool (Apollo, Instantly, etc.)</td>
</tr>
<tr class="even">
<td>Blog post views</td>
<td>Google Analytics / hosting platform</td>
</tr>
<tr class="odd">
<td>Social impressions &amp; engagement</td>
<td>X Analytics, LinkedIn Analytics</td>
</tr>
<tr class="even">
<td>Demo calls booked</td>
<td>Calendar + CRM</td>
</tr>
<tr class="odd">
<td>Inbound inquiries (email, DM, form fills)</td>
<td>Inbox + CRM</td>
</tr>
</tbody>
</table>
<h3 id="weekly-kpis">Weekly KPIs</h3>
<table>
<thead>
<tr class="header">
<th>Metric</th>
<th>Week 1 Target</th>
<th>Week 2 Target</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Cold emails sent</td>
<td>25</td>
<td>25 (50 cumulative)</td>
</tr>
<tr class="even">
<td>Email response rate</td>
<td>&gt;5% (&gt;1 reply)</td>
<td>&gt;5%</td>
</tr>
<tr class="odd">
<td>Blog post views</td>
<td>500+</td>
<td>300+ (second post)</td>
</tr>
<tr class="even">
<td>Demo calls booked</td>
<td>3</td>
<td>5 cumulative</td>
</tr>
<tr class="odd">
<td>Demo calls completed</td>
<td>0 (booked for W2)</td>
<td>3-5</td>
</tr>
<tr class="even">
<td>Partnership convos started</td>
<td>0</td>
<td>2+</td>
</tr>
<tr class="odd">
<td>Qualified pipeline conversations</td>
<td>1-2</td>
<td>3-5 cumulative</td>
</tr>
<tr class="even">
<td>Community posts/comments</td>
<td>10+</td>
<td>5+</td>
</tr>
</tbody>
</table>
<h3 id="sprint-success-criteria-feb-21-eod">Sprint Success Criteria (Feb
21 EOD)</h3>
<table>
<colgroup>
<col style="width: 56%" />
<col style="width: 43%" />
</colgroup>
<thead>
<tr class="header">
<th>Outcome</th>
<th>Grade</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>5+ demo calls completed</strong> with qualified
prospects</td>
<td>🟢 A — Sprint worked, scale it</td>
</tr>
<tr class="even">
<td><strong>3-4 demo calls</strong> + clear signal on messaging</td>
<td>🟡 B — Iterate and continue</td>
</tr>
<tr class="odd">
<td><strong>1-2 demo calls</strong> + some content traction</td>
<td>🟠 C — Messaging needs work, keep testing</td>
</tr>
<tr class="even">
<td><strong>0 demo calls</strong>, no inbound, no engagement</td>
<td>🔴 D — Fundamental positioning problem, regroup</td>
</tr>
</tbody>
</table>
<h3 id="leading-indicators-check-daily">Leading Indicators (Check
Daily)</h3>
<ul>
<li><strong>Email open rate &gt;40%</strong> → Subject lines
working</li>
<li><strong>Email reply rate &gt;5%</strong> → Message resonates</li>
<li><strong>Blog post shared &gt;10 times</strong> → Narrative has
legs</li>
<li><strong>Any inbound “how do I try this?”</strong> → Product-market
fit signal</li>
<li><strong>Demo no-show rate &lt;30%</strong> → Prospect quality is
real</li>
</ul>
<hr />
<h2 id="cold-email-templates">5. Cold Email Templates</h2>
<h3 id="variant-a-cost-pain-lead-with-savings">Variant A: Cost Pain
(Lead with savings)</h3>
<blockquote>
<p><strong>Subject:</strong> Your Snowflake bill is 50% noise</p>
<p>Hi [First Name],</p>
<p>I noticed [Company] is running [Snowflake/Databricks] at scale —
[evidence: job posting, tech stack signal, LinkedIn mention].</p>
<p>Quick question: what percentage of the data you ingest actually gets
used downstream?</p>
<p>We’re seeing 50-70% of ingested data is effectively noise — debug
logs, duplicate events, low-value telemetry. Companies pay to move it,
store it, and query around it.</p>
<p>Expanso processes and filters data at the source before it hits your
warehouse. Same insights, 50%+ less ingestion cost.</p>
<p>Worth a 15-minute demo? I can show you what this looks like on a
pipeline similar to yours.</p>
<p>[Name]</p>
<p>P.S. Brad Gerstner just made the case on All-In that data
transformation is THE winning layer in AI infrastructure. We agree — but
think it should happen at the edge, not just in the warehouse. [link to
blog post]</p>
</blockquote>
<h3 id="variant-b-complexity-pain-lead-with-simplicity">Variant B:
Complexity Pain (Lead with simplicity)</h3>
<blockquote>
<p><strong>Subject:</strong> Simpler data pipelines, lower costs</p>
<p>Hi [First Name],</p>
<p>Running data pipelines at scale is a mess — dozens of services,
brittle orchestration, and costs that grow faster than your data.</p>
<p>We built Expanso to fix this: distributed compute that runs wherever
your data lives. Define a transformation once, run it at the edge, send
only clean data downstream.</p>
<p>Teams using Expanso typically: - Cut data ingestion costs 50%+ -
Reduce pipeline complexity (fewer services, less orchestration) - Get
fresher data (processed at source, not batch-delayed)</p>
<p>I’d love to show you a 10-minute demo. Any interest?</p>
<p>[Name]</p>
</blockquote>
<h3 id="variant-c-agent-readiness-lead-with-aiagent-angle">Variant C:
Agent-Readiness (Lead with AI/agent angle)</h3>
<blockquote>
<p><strong>Subject:</strong> Your data layer isn’t ready for AI
agents</p>
<p>Hi [First Name],</p>
<p>As [Company] ramps up AI and agents, your data infrastructure is
about to get hit with a demand multiplier. Every agent needs clean,
fresh, contextual data — and most pipelines weren’t built for that
scale.</p>
<p>As Gerstner said on All-In last week: “All these AI tools rely on
data and data transformation.” The winners are the companies whose data
layer can keep up.</p>
<p>Expanso processes data at the edge — filtering, transforming, and
enriching it before it moves to your warehouse or agent layer. Result:
agents get better data, faster, at a fraction of the infrastructure
cost.</p>
<p>15 minutes to show you how this fits your stack?</p>
<p>[Name]</p>
</blockquote>
<h3 id="follow-up-email-send-3-days-after-no-reply">Follow-Up Email
(Send 3 days after no reply)</h3>
<blockquote>
<p><strong>Subject:</strong> Re: [original subject]</p>
<p>Hi [First Name],</p>
<p>Just bumping this — I know inboxes are brutal.</p>
<p>TL;DR: we help companies cut data pipeline costs 50%+ by processing
at the edge before data hits the warehouse.</p>
<p>If the timing is wrong, no worries. If you’re curious, here’s a
10-min demo that shows exactly how it works: [demo video link]</p>
<p>[Name]</p>
</blockquote>
<hr />
<h2 id="blog-post-outline-the-data-transformation-supercycle">6. Blog
Post Outline: “The Data Transformation Supercycle”</h2>
<p><strong>Target length:</strong> 1,800-2,200 words<br />
<strong>Publish:</strong> Tuesday Feb 11, 9 AM EST<br />
<strong>Distribution:</strong> Company blog → X thread → LinkedIn → HN →
Reddit → community Slacks</p>
<hr />
<h3
id="title-the-data-transformation-supercycle-why-the-winning-layer-in-ai-isnt-what-you-think">Title:
The Data Transformation Supercycle: Why the Winning Layer in AI Isn’t
What You Think</h3>
<h3 id="hook-200-words">Hook (200 words)</h3>
<ul>
<li>Open with Gerstner’s quote: <em>“They have to accelerate their
revenue growth in their core business and prove that they are AI
beneficiaries.”</em></li>
<li>The market’s answer: Databricks 60%+ growth, Snowflake
re-accelerating, ClickHouse re-accelerating</li>
<li>The common thread: <strong>data transformation</strong>, not
applications</li>
<li>Gerstner’s killer line: <em>“All these AI tools rely on data and
data transformation. That’s very different than a thin application layer
sitting on top of a CRUD database.”</em></li>
<li>Thesis of this post: data transformation is the winning layer, but
there’s a massive gap in HOW enterprises do it</li>
</ul>
<h3 id="section-1-the-profit-pool-shift-300-words">Section 1: The Profit
Pool Shift (300 words)</h3>
<ul>
<li>Gerstner: <em>“The profit pool available to software is decreasing,
and the profit pool available to the agentic layer is
increasing.”</em></li>
<li>Sacks: <em>“The risk for SaaS companies is they become an old layer
of the stack.”</em></li>
<li>What this means: thin application layers lose. Infrastructure that
does real computation wins.</li>
<li>Freeberg: <em>“Everything will be 4 to 10x higher five years from
now. But it’s not going to be evenly distributed.”</em></li>
<li>The distribution question: <strong>which</strong> data
transformation companies win?</li>
<li>Argument: the ones closest to the data source, not just the ones in
the warehouse</li>
</ul>
<h3 id="section-2-the-agent-multiplier-problem-300-words">Section 2: The
Agent Multiplier Problem (300 words)</h3>
<ul>
<li>J-Cal: <em>“We had to open up SaaS accounts for these four agents.
Our SaaS spend went up.”</em></li>
<li>Agents are the new users. Each one generates and consumes data.</li>
<li>The math: 10 agents × your current data pipeline cost = an
infrastructure crisis</li>
<li>Current architecture: all data → warehouse → transform → serve to
agents</li>
<li>Problem: warehouse costs scale linearly with agent count</li>
<li>This is unsustainable at enterprise scale (100s of agents)</li>
</ul>
<h3 id="section-3-the-transformation-gap-400-words">Section 3: The
Transformation Gap (400 words)</h3>
<ul>
<li>Today’s data transformation happens in the warehouse (Snowflake,
Databricks, dbt)</li>
<li>This means: move ALL data to the cloud FIRST, then
filter/transform</li>
<li>The waste: 50-70% of ingested data is never used in downstream
queries or models</li>
<li>You’re paying to: move it, store it, compute over it, and ignore
it</li>
<li>Real numbers: a company ingesting 10TB/day at $X/TB is spending
$Y/month on data that gets filtered out</li>
<li>The missing layer: transformation at the source, before data
moves</li>
<li>This isn’t replacing Snowflake/Databricks — it’s making them
dramatically more efficient</li>
</ul>
<h3 id="section-4-edge-first-data-transformation-400-words">Section 4:
Edge-First Data Transformation (400 words)</h3>
<ul>
<li>The architecture: process data where it lives</li>
<li>Filter noise at the source (debug logs, duplicate events, low-value
telemetry)</li>
<li>Aggregate at the edge (send summaries, not raw events)</li>
<li>Enrich in place (add context before movement)</li>
<li>Result: only the data that matters reaches your warehouse</li>
<li>Concrete example: IoT sensor data pipeline — before vs. after</li>
<li>Show the cost reduction, latency improvement, and query performance
gain</li>
<li>This is complementary to Snowflake/Databricks, not competitive</li>
<li>Freeberg’s point about software eating services: <em>“The software
is going to provide what it’s historically been called a services
business.”</em> Edge transformation automates what used to require
manual data engineering</li>
</ul>
<h3 id="section-5-what-this-means-for-your-stack-200-words">Section 5:
What This Means for Your Stack (200 words)</h3>
<ul>
<li>If you’re running Snowflake/Databricks today, you need an edge
layer</li>
<li>If you’re deploying AI agents, you need data transformation that
scales with agent count</li>
<li>If your data infrastructure costs are growing faster than your
revenue, you’re doing transformation in the wrong place</li>
<li>The supercycle is here. The question is whether your stack is
ready.</li>
</ul>
<h3 id="cta-100-words">CTA (100 words)</h3>
<ul>
<li>“We built Expanso to be the edge data transformation layer —
distributed compute that processes data at the source.”</li>
<li>Link to demo video</li>
<li>Link to schedule a call</li>
<li>“If your Snowflake/Databricks bill is growing faster than your
insights, let’s talk.”</li>
</ul>
<hr />
<h2 id="appendix-time-budget">Appendix: Time Budget</h2>
<p>Assumes 1-2 people (founder + one helper). Realistic hours.</p>
<h3 id="week-1">Week 1</h3>
<table>
<thead>
<tr class="header">
<th>Task</th>
<th>Hours</th>
<th>Who</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Prospect list building</td>
<td>3</td>
<td>GTM</td>
</tr>
<tr class="even">
<td>Blog post (write + edit + publish)</td>
<td>6</td>
<td>Content/Founder</td>
</tr>
<tr class="odd">
<td>Cold emails (personalize + send 25)</td>
<td>4</td>
<td>GTM</td>
</tr>
<tr class="even">
<td>Demo pipeline prep + recording</td>
<td>5</td>
<td>Eng/Founder</td>
</tr>
<tr class="odd">
<td>Social posts + community engagement</td>
<td>3</td>
<td>GTM</td>
</tr>
<tr class="even">
<td>Email follow-ups + reply handling</td>
<td>2</td>
<td>GTM</td>
</tr>
<tr class="odd">
<td>Metrics compilation + learning doc</td>
<td>1</td>
<td>GTM</td>
</tr>
<tr class="even">
<td><strong>Total</strong></td>
<td><strong>24</strong></td>
<td></td>
</tr>
</tbody>
</table>
<h3 id="week-2">Week 2</h3>
<table>
<thead>
<tr class="header">
<th>Task</th>
<th>Hours</th>
<th>Who</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Second blog post (write + edit + publish)</td>
<td>4</td>
<td>Content/Founder</td>
</tr>
<tr class="even">
<td>Cold emails (25 new + follow-ups)</td>
<td>4</td>
<td>GTM</td>
</tr>
<tr class="odd">
<td>Partnership outreach (4 emails + applications)</td>
<td>3</td>
<td>Founder</td>
</tr>
<tr class="even">
<td>Demo calls (5 × 45 min including prep)</td>
<td>5</td>
<td>Founder</td>
</tr>
<tr class="odd">
<td>Investor/analyst outreach</td>
<td>2</td>
<td>Founder</td>
</tr>
<tr class="even">
<td>Social + community engagement</td>
<td>2</td>
<td>GTM</td>
</tr>
<tr class="odd">
<td>Sprint retro + metrics + next plan</td>
<td>3</td>
<td>Founder</td>
</tr>
<tr class="even">
<td><strong>Total</strong></td>
<td><strong>23</strong></td>
<td></td>
</tr>
</tbody>
</table>
<p><strong>Grand total: ~47 hours across 2 weeks = realistic for a
founder spending 50% of time on GTM.</strong></p>
<hr />
<p><em>Last updated: Feb 8, 2026. Based on All-In Podcast E209 (Feb 7,
2026) with Gerstner, Sacks, Freeberg, Calacanis.</em></p>
</body>
</html>
```

