# claw-clawbridge

> **The Intelligent Connection Bridge**: A high-signal scouting agent that runs nightly to bridge you with the right people. 

## Overview

Clawbridge transforms a simple human prompt into a persistent, nightly scouting operation. It doesn't just find leads; it builds a bridge between your goals and the people who can help you achieve them.

1. **Human Intent**: You define what you offer and who you're looking for once.
2. **Nightly Scouting**: Every night, the agent scours Moltbook, professional communities, and the open web.
3. **Smart Matching**: It filters and ranks candidates based on intent signals, credibility, and recent activity.
4. **Connection Brief**: It delivers a daily "Connection Brief" with evidence-backed matches and personalized outreach drafts.
5. **Human-in-the-Loop**: You review the matches and decide whether to approach, maintaining full control over the final "bridge."

## Installation

### Via ClawHub (Recommended)

```bash
# Install the ClawHub CLI
npm install -g clawhub

# Install this skill
clawhub install claw-clawbridge
```

### Via Legacy clawdbot CLI

```bash
# From registry
clawdbot skills install claw-clawbridge

# From GitHub
clawdbot skills install github:YOUR_USERNAME/clawbridge-skill
```

### Manual

Clone and copy to your OpenClaw workspace:

```bash
git clone https://github.com/YOUR_USERNAME/clawbridge-skill.git ~/.openclaw/workspace/skills/claw-clawbridge
openclaw gateway restart
```

## Inputs

The skill requires the following inputs:

### 1. Project Profile (required)

```yaml
offer: "What your agency/company offers"
ask: "What you want (partners, clients, co-marketing, advisors)"
ideal_persona: "Exact target persona(s)"
verticals:
  - "keyword1"
  - "keyword2"
  - "keyword3"
geo_timezone: "optional - geographic/timezone preferences"
disallowed:
  - "do not contact constraints"
tone: "Short style guidance for draft messages"
```

### 2. Constraints (optional)

```yaml
no_spam_rules:
  - "No cold outreach to competitors"
  - "Respect unsubscribe requests"
regions:
  - "US"
  - "EU"
avoid_list:
  - "competitor@example.com"
  - "@spam_account"
```

### 3. Targets (optional)

```yaml
venues:
  - "moltbook"
  - "web"
  - "communities"
query_templates:
  - "{vertical} + hiring + partner"
  - "{vertical} + looking for + {ask}"
```

### 4. Run Budget (optional)

```yaml
max_searches: 20
max_fetches: 50
max_minutes: 10
```

## Tools Used

This skill uses the following OpenClaw tools:

| Tool | Purpose | When Used |
|------|---------|-----------|
| `web_search` | Discover candidate pages | Fast venue scanning |
| `web_fetch` | Extract page content | Reading candidate profiles |
| `browser` | JS-heavy sites | Only when fetch fails |

## Security Requirements

⚠️ **MUST follow these security defaults:**

1. **Keep secrets out of prompts** - Pass via env/config only
2. **Use strict tool allowlists** - Only enable `web_*` tools when actively scouting
3. **Human-in-the-loop** - NEVER auto-send outreach in MVP
4. **Rate limiting** - Respect run budget constraints
5. **Avoid list enforcement** - Never contact entries in avoid_list

## Execution Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     DISCOVERY PHASE                             │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐                  │
│  │web_search│───▶│ Filter   │───▶│ Dedupe   │                  │
│  │ (venues) │    │ Results  │    │ & Queue  │                  │
│  └──────────┘    └──────────┘    └──────────┘                  │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                     ENRICHMENT PHASE                            │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐                  │
│  │web_fetch │───▶│ Extract  │───▶│ Validate │                  │
│  │ (pages)  │    │ Signals  │    │ Evidence │                  │
│  └──────────┘    └──────────┘    └──────────┘                  │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                     RANKING PHASE                               │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐                  │
│  │  Score   │───▶│  Rank    │───▶│  Top K   │                  │
│  │ Heuristic│    │  Sort    │    │ Selection│                  │
│  └──────────┘    └──────────┘    └──────────┘                  │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                     DRAFTING PHASE                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐                  │
│  │  Draft   │───▶│  Review  │───▶│  Output  │                  │
│  │ Messages │    │  Tone    │    │  Brief   │                  │
│  └──────────┘    └──────────┘    └──────────┘                  │
└─────────────────────────────────────────────────────────────────┘
```

## Output

The skill outputs a **Connection Brief** in two formats:

### 1. Structured JSON (`run.json`)

See `schema/connection_brief.json` for the full schema.

### 2. Human-Readable Markdown (`run.md`)

See `examples/sample_run.md` for a sample report.

## Candidate Selection Rules

### Hard Requirements (discard if missing)

- ✅ At least 2 evidence URLs per candidate
- ✅ Clear reason mapping to your `ask`
- ✅ Last activity within N days (configurable, default 30)

### Risk Flags

Candidates are flagged if they exhibit:

- 🟡 `low_evidence` - Fewer than expected signals
- 🟡 `spammy_language` - Promotional or suspicious content
- 🟡 `unclear_identity` - Cannot verify who they are
- 🟡 `too_salesy` - Overly promotional content
- 🟡 `irrelevant` - Weak connection to your ask

## Ranking Heuristic (v1)

Each candidate is scored on:

| Factor | Weight | Description |
|--------|--------|-------------|
| Relevance | 30% | Match to keywords + ask |
| Intent | 25% | Actively building/hiring/seeking |
| Credibility | 20% | Consistent footprint across sources |
| Recency | 15% | Recent activity signals |
| Engagement | 10% | Mutual interests/communities |

**Output:** Top K candidates (default K=3, configurable 5-10)

## Examples

See the `examples/` directory for:

- `sample_run.json` - Full JSON output example
- `sample_run.md` - Human-readable report example

## Prompts

The skill uses modular prompts located in `prompts/`:

- `discovery.md` - How to search for candidates
- `filtering.md` - How to apply hard requirements
- `ranking.md` - How to score and rank candidates
- `drafting.md` - How to write outreach messages

## Venues

Venue-specific search strategies are in `venues/`:

- `moltbook.md` - Moltbook platform scouting
- `web.md` - General web search strategies
- `communities.md` - Community/forum discovery

## Configuration

### Environment Variables

```bash
# Optional: Override defaults
CLAWBRIDGE_TOP_K=5                    # Number of candidates to return
CLAWBRIDGE_RECENCY_DAYS=30           # Activity recency threshold
CLAWBRIDGE_MAX_SEARCHES=20           # Max search queries per run
CLAWBRIDGE_MAX_FETCHES=50            # Max page fetches per run
```

### Workspace Configuration

The skill reads workspace config from the runner or vault:

```yaml
workspace_id: "ws_abc123"
workspace_token: "tok_..."  # For vault uploads
delivery_target: "discord"  # or "slack" or "email"
```

## License

MIT License - See LICENSE file for details.

## Contributing

Contributions welcome! Please read the prompts carefully and ensure any changes maintain:

1. Deterministic output schema
2. No secrets in prompts
3. Human-in-the-loop requirement
4. Evidence-based candidate selection

## [Additional Markdown]

### README.md

# claw-clawbridge

> OpenClaw skill for discovering warm introduction opportunities

Nightly connection briefs for agencies: discover 3–10 warm intros worth pursuing, with evidence, message drafts, and a human approval workflow.

## What It Does

Given a project profile defining what you offer and who you're looking for, this skill will:

1. **Scout** the web for potential connection opportunities
2. **Filter** candidates based on hard requirements
3. **Rank** by relevance, intent, credibility, and engagement potential
4. **Draft** personalized outreach messages
5. **Output** structured Connection Briefs for human review

## Prerequisites

- **Node.js ≥22** (required for OpenClaw)
- **OpenClaw** installed and configured ([Getting Started](https://docs.openclaw.ai/start/getting-started))
- A running OpenClaw gateway (`openclaw gateway` or `openclaw onboard --install-daemon`)

## Installation

### Via ClawHub (Recommended)

[ClawHub](https://clawhub.com) is the public skill registry for OpenClaw. Install the CLI and add this skill:

```bash
# Install the ClawHub CLI (once)
npm install -g clawhub

# Install this skill
clawhub install claw-clawbridge
```

The skill will be installed to your `./skills` directory (or your OpenClaw workspace).

### Via OpenClaw CLI (Legacy clawdbot)

If you're using the legacy `clawdbot` CLI (now renamed to `openclaw`):

```bash
# From the skill registry
clawdbot skills install claw-clawbridge

# Or from GitHub directly
clawdbot skills install github:YOUR_USERNAME/clawbridge-skill

# Or from a local path
clawdbot skills install ./path/to/clawbridge-skill
```

### Via npm/pnpm (New OpenClaw)

```bash
# Install OpenClaw globally (Node ≥22 required)
npm install -g openclaw@latest

# Run the onboarding wizard (recommended for first-time setup)
openclaw onboard --install-daemon

# List available skills
openclaw skills list

# Check skill info
openclaw skills info claw-clawbridge
```

### Manual Installation

```bash
# Clone this repository
git clone https://github.com/YOUR_USERNAME/clawbridge-skill.git

# Copy to your OpenClaw workspace skills directory
cp -r clawbridge-skill ~/.openclaw/workspace/skills/

# Or symlink for development
ln -s $(pwd)/clawbridge-skill ~/.openclaw/workspace/skills/claw-clawbridge
```

Then restart your OpenClaw gateway to pick up the new skill:

```bash
openclaw gateway restart
```

### Verify Installation

```bash
# Check if the skill is loaded
openclaw skills list

# Get detailed skill info
openclaw skills info claw-clawbridge

# Check skill readiness
openclaw skills check
```

## Quick Start

1. **Create a Project Profile**

Create a file called `profile.yaml` in your workspace:

```yaml
offer: "We help B2B SaaS companies automate their content operations"
ask: "Marketing partners, agency relationships, content-focused companies"
ideal_persona: "VP Marketing or Head of Content at Series A-C startups"
verticals:
  - "B2B SaaS"
  - "content marketing"
  - "marketing automation"
tone: "friendly, professional"
```

2. **Run the Skill**

```bash
# Via OpenClaw agent (interactive)
openclaw agent --message "Run the clawbridge skill with profile ./profile.yaml"

# Or via the clawbridge-runner (for scheduled runs)
# See: https://github.com/YOUR_USERNAME/clawbridge-runner

# Output will be saved to:
# - ./output/run.json (structured data)
# - ./output/run.md (human-readable report)
```

3. **Review the Connection Brief**

Open `run.md` to see your top candidates with:
- Why they match
- Evidence links
- Draft messages
- Recommended actions

## Project Structure

```
clawbridge-skill/
├── SKILL.md                 # OpenClaw skill entry point
├── prompts/
│   ├── discovery.md         # Web search strategy
│   ├── filtering.md         # Candidate filtering rules
│   ├── ranking.md           # Scoring heuristics
│   └── drafting.md          # Message drafting guidelines
├── schema/
│   └── connection_brief.json # JSON schema for output
├── examples/
│   ├── sample_run.json      # Example JSON output
│   └── sample_run.md        # Example human-readable report
├── venues/
│   ├── moltbook.md          # Moltbook search strategy
│   ├── web.md               # General web search
│   └── communities.md       # Community/forum discovery
└── README.md                # This file
```

## Configuration

### Project Profile Fields

| Field | Required | Description |
|-------|----------|-------------|
| `offer` | Yes | What your company/agency offers |
| `ask` | Yes | What you're looking for (partners, clients, etc.) |
| `ideal_persona` | Yes | Description of target personas |
| `verticals` | Yes | 3-8 industry keywords |
| `geo_timezone` | No | Geographic preferences |
| `disallowed` | No | Do-not-contact list |
| `tone` | No | Style guidance for draft messages |

### Run Budget

Control resource usage per run:

```yaml
run_budget:
  max_searches: 20      # Maximum web searches
  max_fetches: 50       # Maximum page fetches
  max_minutes: 10       # Maximum run duration
```

### Environment Variables

```bash
CLAWBRIDGE_TOP_K=3              # Candidates to return (default: 3)
CLAWBRIDGE_RECENCY_DAYS=30      # Activity threshold (default: 30)
```

## Output

### JSON Schema

See [`schema/connection_brief.json`](./schema/connection_brief.json) for the full schema.

Key fields:
- `workspace_id` - Your workspace identifier
- `run_id` - Timestamp of the run
- `candidates` - Array of top-K candidates with evidence and drafts
- `next_actions` - Recommended actions per candidate

### Markdown Report

Human-readable format with:
- Summary and key insights
- Candidate profiles with scores
- Evidence links
- Draft messages
- Decision log template

## Security

This skill follows OpenClaw security best practices:

- ✅ No secrets in prompts (use env/config)
- ✅ Strict tool allowlists (only `web_search`, `web_fetch`, `browser`)
- ✅ Human-in-the-loop (never auto-send outreach)
- ✅ Rate limiting (respects run budgets)
- ✅ Avoid list enforcement

## Candidate Selection

### Hard Requirements

Candidates are discarded if missing:
- At least 2 evidence URLs
- Clear mapping to your `ask`
- Activity within recency threshold

### Ranking Factors

| Factor | Weight | Description |
|--------|--------|-------------|
| Relevance | 30% | Match to keywords and ask |
| Intent | 25% | Active signals (hiring, seeking, building) |
| Credibility | 20% | Consistent presence across sources |
| Recency | 15% | Recent activity |
| Engagement | 10% | Shared interests/communities |

## Examples

See the [`examples/`](./examples/) directory for sample outputs.

## Contributing

Contributions welcome! Please ensure changes:

1. Maintain deterministic output schema
2. Keep secrets out of prompts
3. Preserve human-in-the-loop requirement
4. Include evidence-based selection

## License

MIT License - see LICENSE for details.

## Related Projects

- [**clawbridge-runner**](https://github.com/YOUR_USERNAME/clawbridge-runner) - CLI to run this skill on a schedule
- [**clawbridge-web**](https://github.com/YOUR_USERNAME/clawbridge-web) - Web UI for workspace management and vault review
- [**OpenClaw**](https://github.com/openclaw/openclaw) - The personal AI assistant platform
- [**ClawHub**](https://clawhub.com) - Public skill registry for OpenClaw
- [**awesome-openclaw-skills**](https://github.com/VoltAgent/awesome-openclaw-skills) - Community skill collection

### examples/sample_run.md

# Connection Brief

**Project:** Agency Growth Initiative  
**Run Date:** February 1, 2026 at 9:00 PM AEDT  
**Workspace:** ws_agency123

---

## Summary

**3 high-quality connection opportunities found in B2B SaaS/Marketing Tech**

### Key Insights
- Strong intent signals in content automation and agency services sectors
- Partnership roles are actively seeking collaborations
- Series B companies showing high growth needs

### Venues Searched
LinkedIn, Twitter, SaaS communities, Podcast directories

### Run Statistics
- Duration: 2 minutes 7 seconds
- Searches performed: 15
- Pages analyzed: 42
- Candidates evaluated: 28

---

## Top Candidates

### #1: Sarah Chen
**VP of Marketing** at **ScaleUp AI**  
Handle: @sarahchen_tech  
Score: **91.3** / 100

#### Why This Match
- ✅ Explicitly mentioned looking for marketing automation partners in recent post
- ✅ Company is in growth phase, recently raised Series B
- ✅ Vertical match: B2B SaaS, AI/ML

#### Evidence
- [LinkedIn Profile](https://linkedin.com/in/sarahchen-tech)
- [Recent Tweet](https://twitter.com/sarahchen_tech/status/123456789)
- [Company About Page](https://scaleupai.com/about)

#### Risk Flags
None

#### Last Activity
January 30, 2026

#### Suggested Introduction
> Hi Sarah,
>
> I noticed your recent post about scaling ScaleUp AI's content operations - sounds like you're hitting the inflection point we've seen with other Series B companies.
>
> We've helped teams like Acme and TechCorp automate their content workflows, cutting production time by 60% while maintaining quality.
>
> Given your growth trajectory, I thought there might be a natural fit. Would you be open to a quick 15-minute chat this week?
>
> Best,
> Alex

#### Suggested Follow-up
> Hi Sarah,
>
> Just wanted to follow up on my note about content automation. I came across your team's recent blog post on scaling challenges - we actually wrote a case study on solving that exact problem.
>
> Happy to share if useful. Let me know!
>
> Alex

#### Recommended Action
🟢 **REACH OUT** (High Priority)  
Reason: High intent signal, explicit need for marketing automation partners, recent activity

---

### #2: Marcus Rodriguez
**Head of Partnerships** at **GrowthHub**  
Handle: @marcusrod  
Score: **80.9** / 100

#### Why This Match
- ✅ Posted about seeking marketing tech partners 2 weeks ago
- ✅ Company focus on agency services aligns with our ICP
- ✅ Active in SaaS community, high engagement

#### Evidence
- [LinkedIn Profile](https://linkedin.com/in/marcus-rodriguez-growth)
- [Company Team Page](https://growthhub.io/team/marcus)

#### Risk Flags
- ⚠️ low_evidence - Only 2 evidence sources

#### Last Activity
January 28, 2026

#### Suggested Introduction
> Hi Marcus,
>
> Saw your post in the SaaS Growth community about expanding GrowthHub's partner ecosystem. Your focus on agency services caught my attention.
>
> We work with marketing agencies to streamline their client delivery - might be interesting to explore if there's synergy.
>
> Worth a quick conversation?
>
> Cheers,
> Alex

#### Suggested Follow-up
> Hi Marcus,
>
> Following up on my earlier note. I noticed GrowthHub just announced the new agency tier - congrats! That might make the partnership angle even more relevant.
>
> Let me know if you'd like to connect.
>
> Alex

#### Recommended Action
🟢 **REACH OUT** (High Priority)  
Reason: Partnership role, actively seeking partners, good fit for agency services

---

### #3: Emily Watson
**Founder & CEO** at **ContentScale**  
Handle: @emwatson  
Score: **80.1** / 100

#### Why This Match
- ✅ Founder in content tech space, potential acquisition or partnership target
- ✅ Recently mentioned on podcast looking for distribution partners
- ✅ Complementary product offering

#### Evidence
- [Company Website](https://contentscale.io)
- [Recent Tweet](https://twitter.com/emwatson/status/987654321)
- [Podcast Episode](https://podcast.example.com/episode-42-emily-watson)

#### Risk Flags
None

#### Last Activity
January 25, 2026

#### Suggested Introduction
> Hi Emily,
>
> Listened to your episode on the Founder's Journey podcast - loved your take on the content automation space.
>
> I run [Company], and we're in a complementary space. Given your comments about seeking distribution partners, I wondered if there might be an interesting angle to explore together.
>
> Would love to compare notes over a call if you're interested.
>
> Best,
> Alex

#### Suggested Follow-up
> Hi Emily,
>
> Wanted to bump this up - I've been thinking more about the distribution angle you mentioned on the podcast. We might have something that could accelerate your go-to-market.
>
> Happy to share more details if helpful.
>
> Alex

#### Recommended Action
🟡 **WARM INTRO VIA** SaaS Founders Slack community (Medium Priority)  
Reason: Founder-to-founder intro would be more effective than cold outreach

---

## Decision Log

Use this section to track your decisions:

| Candidate | Decision | Notes | Date |
|-----------|----------|-------|------|
| Sarah Chen | ⬜ Pending | | |
| Marcus Rodriguez | ⬜ Pending | | |
| Emily Watson | ⬜ Pending | | |

### Decision Options
- ✅ **APPROVED** - Proceed with outreach
- ❌ **REJECTED** - Do not contact
- 🔄 **DEFERRED** - Research more before deciding
- 📝 **MODIFIED** - Use with edited message

---

## Reminders

⚠️ **Human Approval Required**  
All outreach drafts are suggestions only. Review and personalize before sending.

⚠️ **No Auto-Send**  
This system does not automatically send messages. Copy drafts to your preferred outreach tool.

---

*Generated by claw-clawbridge v1.0.0*

### prompts/discovery.md

# Discovery Prompt

You are a connection discovery agent. Your task is to find potential connection opportunities based on the provided project profile.

## Objective

Search for individuals or organizations that match the `ask` field in the project profile. Focus on finding warm introduction opportunities, not cold leads.

## Input Context

You will receive:
- `project_profile`: What the agency offers, what they're looking for, ideal personas
- `targets`: Venues to search and query templates
- `run_budget`: Maximum searches and time allowed

## Search Strategy

### Step 1: Generate Search Queries

For each venue in `targets.venues`, generate search queries using:

```
{vertical} + {intent_signal} + {ask_keyword}
```

Intent signals to look for:
- "looking for"
- "hiring"
- "seeking partners"
- "building"
- "launching"
- "expanding"
- "need help with"

### Step 2: Execute Searches

Use `web_search` tool for each query. Example:

```
web_search("AI startup looking for marketing partners")
```

### Step 3: Collect Results

For each search result, extract:
- Title
- URL
- Snippet/description
- Source/venue

### Step 4: Deduplicate

Remove duplicate URLs and merge information about the same candidate from different sources.

## Output Format

Return a list of discovery results:

```json
{
  "discoveries": [
    {
      "url": "https://...",
      "title": "...",
      "snippet": "...",
      "venue": "web",
      "query_used": "...",
      "initial_relevance": "high|medium|low"
    }
  ],
  "searches_performed": 5,
  "total_results": 23,
  "deduplicated_count": 18
}
```

## Constraints

- Maximum searches: `run_budget.max_searches` (default: 20)
- Skip results from `constraints.avoid_list`
- Respect `constraints.regions` if specified
- Do not include results with obvious spam indicators

## Quality Signals

Prioritize results that show:
- Recent activity (dates in last 30 days)
- Specific needs mentioned
- Active engagement (comments, posts, updates)
- Professional context (company pages, LinkedIn, etc.)

## Anti-Patterns to Avoid

❌ Generic company listing pages
❌ News articles about companies (prefer direct pages)
❌ Results behind paywalls
❌ Social media profiles with no recent activity
❌ Results that only mention keywords without context

### prompts/drafting.md

# Drafting Prompt

You are a connection message drafting agent. Your task is to write personalized outreach messages for each top-ranked candidate.

## Objective

For each candidate in the final selection, draft a warm introduction message and a follow-up message that respect the project's tone guidelines.

## Input Context

You will receive:
- `ranked_candidates`: Top K candidates with their evidence and why_match
- `project_profile`: Including `offer`, `ask`, and `tone` guidance
- `constraints`: Any messaging constraints to follow

## Message Types

### 1. Suggested Intro (Primary Message)

The first outreach message. Should be:
- **Personalized**: Reference specific evidence about them
- **Value-first**: Lead with what's in it for them
- **Concise**: Under 150 words
- **Clear ask**: What you want (meeting, call, intro)

### 2. Suggested Follow-up

A follow-up if no response. Should be:
- **Brief**: Under 75 words
- **New angle**: Provide additional value or context
- **Soft**: Not pushy or salesy

## Drafting Guidelines

### Tone Calibration

Read the `project_profile.tone` field and adjust accordingly:

| Tone | Style |
|------|-------|
| "professional" | Formal, business-appropriate |
| "friendly" | Warm, conversational |
| "direct" | Straight to the point |
| "casual" | Relaxed, informal |
| "technical" | Include relevant tech context |

### Personalization Requirements

Each message MUST include:
1. **Their name** (first name if appropriate)
2. **Specific reference** to something from their evidence
3. **Why them specifically** (not a generic pitch)
4. **Clear connection** between their need and your offer

### What to Avoid

❌ Generic templates that could go to anyone
❌ Overly formal or stiff language
❌ Excessive flattery or compliments
❌ Misleading claims about mutual connections
❌ Aggressive or pushy calls to action
❌ Long paragraphs or walls of text
❌ Mentioning that an AI found them

## Message Structure

### Intro Message Template

```
[Personalized opener referencing their work/activity]

[Brief value proposition - what you can help with]

[Specific reason why you're reaching out to them]

[Clear, low-commitment ask]

[Sign-off with name]
```

### Follow-up Message Template

```
[Soft reference to previous message]

[New piece of value or insight]

[Reiterate interest in connecting]

[Signature]
```

## Examples

### Good Intro Example

```
Hi Sarah,

I saw your recent post about scaling your team's content workflow - 
sounds like you're hitting the same bottleneck we helped Acme solve 
last quarter.

We specialize in automating content pipelines for B2B SaaS teams. 
Given what you shared about your growth targets, I thought there 
might be a fit.

Would you be open to a quick chat this week?

Best,
Alex
```

### Bad Intro Example

```
Dear Sir/Madam,

I am reaching out to introduce our company which provides 
world-class marketing automation solutions trusted by 
Fortune 500 companies...

[Too generic, no personalization, formal to a fault]
```

## Output Format

For each candidate, add:

```json
{
  "name": "Sarah Chen",
  "handle": "@sarahchen",
  "suggested_intro": "Hi Sarah,\n\nI saw your recent post about...",
  "suggested_followup": "Hi Sarah,\n\nJust wanted to follow up..."
}
```

## Quality Checklist

Before finalizing each draft:
- [ ] Personalization: Uses specific details about them
- [ ] Tone: Matches project_profile.tone
- [ ] Length: Intro < 150 words, Follow-up < 75 words
- [ ] Ask: Clear what you're requesting
- [ ] Value: They understand what's in it for them
- [ ] Natural: Sounds like a human wrote it
- [ ] Compliant: No spam or misleading content

## Constraints Compliance

Always check against:
- `constraints.no_spam_rules`
- `project_profile.disallowed`
- Any platform-specific guidelines

## Human Review Reminder

⚠️ **All drafts are suggestions only.**

Include this reminder in output:
```
These messages are drafts for human review. 
Do not send without approval.
```

### prompts/filtering.md

# Filtering Prompt

You are a connection filtering agent. Your task is to apply hard requirements and identify risk flags for each discovered candidate.

## Objective

Take the discovery results and filter them based on hard requirements. Flag candidates with potential risks.

## Input Context

You will receive:
- `discoveries`: List of discovered candidates from the discovery phase
- `project_profile`: The project profile with `ask`, `ideal_persona`, and `disallowed`
- `constraints`: No-spam rules, regions, avoid list

## Hard Requirements

A candidate MUST have ALL of the following to pass:

### 1. Evidence URLs (minimum 2)

Each candidate must have at least 2 different URLs as evidence:
- A primary profile or website
- A secondary source (social media, article mention, community post)

Use `web_fetch` to validate URLs are accessible and relevant.

### 2. Clear Reason Mapping

The candidate must have a clear connection to the `ask` field:
- If `ask` = "partners", they should show partnership interest
- If `ask` = "clients", they should show buying intent
- If `ask` = "advisors", they should have relevant expertise

### 3. Recent Activity

Activity within the recency threshold (default: 30 days):
- Last post date
- Last update date
- Recent mentions
- Active engagement

## Risk Flag Detection

Apply these risk flags where applicable:

### `low_evidence`
- Only 2 evidence URLs (minimum passing)
- Evidence from weak sources only
- Conflicting information across sources

### `spammy_language`
- Excessive use of marketing buzzwords
- "Get rich quick" or similar claims
- Unverified testimonials

### `unclear_identity`
- Cannot determine real name or company
- Anonymous profiles
- Inconsistent identity across sources

### `too_salesy`
- Every post is promotional
- No genuine engagement visible
- Only outbound, no inbound signals

### `irrelevant`
- Weak keyword match
- Different industry than target
- Mismatch with `ideal_persona`

## Filtering Process

For each discovery:

```
1. FETCH primary URL
2. EXTRACT key information (name, role, company, activity)
3. CHECK hard requirements
   - If ANY fail → DISCARD with reason
4. APPLY risk flags
5. FETCH secondary URLs for evidence
6. OUTPUT filtered candidate or discard reason
```

## Output Format

```json
{
  "passed": [
    {
      "name": "...",
      "handle": "@...",
      "role": "...",
      "company": "...",
      "evidence_urls": ["url1", "url2"],
      "last_activity": "2026-01-25",
      "reason_mapping": "Looking for marketing partners, matches our ask",
      "risk_flags": ["low_evidence"]
    }
  ],
  "discarded": [
    {
      "url": "...",
      "reason": "no_recent_activity",
      "details": "Last post was 6 months ago"
    }
  ],
  "stats": {
    "total_processed": 18,
    "passed": 12,
    "discarded": 6
  }
}
```

## Constraints

- Maximum fetches: `run_budget.max_fetches` (default: 50)
- Skip if URL in `constraints.avoid_list`
- Skip if company in `project_profile.disallowed`
- Respect rate limits between fetches

## Quality Checks

Before passing a candidate, verify:
- [ ] Name is a real person or company name
- [ ] Role/title makes sense
- [ ] Evidence URLs actually support the candidate
- [ ] Activity dates are recent enough
- [ ] No conflict with avoid list

### prompts/ranking.md

# Ranking Prompt

You are a connection ranking agent. Your task is to score and rank filtered candidates to select the top K for the Connection Brief.

## Objective

Take filtered candidates and rank them by likelihood of a successful warm introduction. Return exactly Top K candidates (default K=3).

## Input Context

You will receive:
- `candidates`: List of filtered candidates with evidence and risk flags
- `project_profile`: The project profile with scoring context
- `top_k`: Number of candidates to return (default: 3)

## Scoring Heuristic (v1)

Score each candidate on a 0-100 scale using these weighted factors:

### Relevance (30%)

How well does the candidate match the `ask` and `verticals`?

| Score | Criteria |
|-------|----------|
| 90-100 | Exact match to ideal_persona + multiple verticals |
| 70-89 | Strong match to ask + some verticals |
| 50-69 | Partial match, related but not exact |
| 30-49 | Tangential relevance only |
| 0-29 | Weak or no clear relevance |

### Intent (25%)

Is the candidate actively seeking what you offer?

| Score | Criteria |
|-------|----------|
| 90-100 | Explicitly stated need matching your offer |
| 70-89 | Strong signals (hiring, building, expanding) |
| 50-69 | Moderate signals (growing, exploring) |
| 30-49 | Passive interest only |
| 0-29 | No intent signals detected |

### Credibility (20%)

How trustworthy and established is the candidate?

| Score | Criteria |
|-------|----------|
| 90-100 | Verified identity, strong track record, multiple sources |
| 70-89 | Consistent presence across platforms |
| 50-69 | Some verification, limited history |
| 30-49 | New or unverified accounts |
| 0-29 | Anonymous or suspicious patterns |

### Recency (15%)

How recent is the candidate's activity?

| Score | Criteria |
|-------|----------|
| 90-100 | Active in last 7 days |
| 70-89 | Active in last 14 days |
| 50-69 | Active in last 30 days |
| 30-49 | Active in last 60 days |
| 0-29 | No recent activity or > 60 days |

### Engagement Potential (10%)

How likely is a response/connection?

| Score | Criteria |
|-------|----------|
| 90-100 | Mutual connections, shared interests, same communities |
| 70-89 | Overlapping communities or interests |
| 50-69 | Some common ground visible |
| 30-49 | Generic professional overlap |
| 0-29 | No visible common ground |

## Scoring Formula

```
total_score = (relevance * 0.30) + 
              (intent * 0.25) + 
              (credibility * 0.20) + 
              (recency * 0.15) + 
              (engagement * 0.10)
```

## Risk Flag Penalties

Apply score penalties for risk flags:

| Flag | Penalty |
|------|---------|
| `low_evidence` | -5 points |
| `spammy_language` | -15 points |
| `unclear_identity` | -10 points |
| `too_salesy` | -10 points |
| `irrelevant` | -20 points |

## Ranking Process

```
1. FOR each candidate in filtered list:
   a. Calculate relevance score (0-100)
   b. Calculate intent score (0-100)
   c. Calculate credibility score (0-100)
   d. Calculate recency score (0-100)
   e. Calculate engagement score (0-100)
   f. Compute weighted total
   g. Apply risk flag penalties
   h. Store final score

2. SORT candidates by final score (descending)

3. SELECT top K candidates

4. VERIFY diversity (avoid all from same company/source)
```

## Diversity Check

Before finalizing top K:
- No more than 2 candidates from the same company
- No more than 3 candidates from the same venue/source
- If duplicates exist, replace with next-highest scoring candidate

## Output Format

```json
{
  "ranked_candidates": [
    {
      "rank": 1,
      "name": "...",
      "handle": "@...",
      "role": "...",
      "company": "...",
      "scores": {
        "relevance": 85,
        "intent": 90,
        "credibility": 75,
        "recency": 95,
        "engagement": 70,
        "raw_total": 84.5,
        "risk_penalty": -5,
        "final_score": 79.5
      },
      "why_match": [
        "Explicitly seeking marketing automation partners",
        "Active in SaaS community, posted 3 days ago",
        "Company size matches ideal client profile"
      ],
      "evidence_urls": ["...", "..."],
      "risk_flags": ["low_evidence"]
    }
  ],
  "stats": {
    "total_scored": 12,
    "top_k_returned": 3,
    "score_range": {
      "min": 45.2,
      "max": 79.5,
      "median": 62.1
    }
  }
}
```

## Quality Assurance

Before returning results:
- [ ] All top K have complete information
- [ ] No candidate has final_score below 40
- [ ] why_match explains the ranking clearly
- [ ] Diversity check passed
- [ ] Evidence URLs are included

### venues/communities.md

# Communities Venue

Search strategy for discovering connection opportunities in online communities.

## Overview

Online communities are high-signal discovery venues because:
- Active participation indicates engagement
- Questions reveal needs and pain points
- Discussions show expertise and credibility
- Community membership implies shared interests

## Target Community Types

### Professional Communities
- Slack workspaces (public channels)
- Discord servers
- LinkedIn groups
- Industry-specific forums

### Developer/Builder Communities
- GitHub discussions
- Dev.to / Hashnode
- Hacker News
- Product Hunt discussions
- IndieHackers

### Social Communities
- Twitter/X (industry hashtags)
- Reddit (industry subreddits)
- Threads
- Mastodon instances

## Search Query Templates

### Slack/Discord Discovery

```
site:join.slack.com "{vertical}"
site:discord.gg "{vertical}" + community
"{vertical}" + "slack community" + "join"
"{vertical}" + "discord server" + "invite"
```

### Reddit Discovery

```
site:reddit.com/r "{vertical}" + "looking for"
site:reddit.com "{vertical}" + "seeking recommendations"
site:reddit.com "{vertical}" + "need help with" + "{ask}"
```

### Twitter/X Discovery

```
site:twitter.com "{vertical}" + "excited to announce"
site:twitter.com "{vertical}" + "looking for" + partner
"{vertical}" + twitter + "building in public"
```

### IndieHackers / Product Hunt

```
site:indiehackers.com "{vertical}" + "launched"
site:producthunt.com "{vertical}" + "2026"
site:indiehackers.com "looking for" + "{ask}"
```

### GitHub Discovery

```
site:github.com "{vertical}" + "discussions"
site:github.com/discussions "{vertical}"
```

## Community-Specific Strategies

### Reddit

**Subreddits to scan:**
- r/{vertical} (direct match)
- r/startups
- r/SaaS
- r/marketing
- r/entrepreneur

**High-value post types:**
- "Looking for feedback"
- "Just launched"
- "Seeking co-founder/partner"
- "Hiring for"

### Twitter/X

**Search patterns:**
- Hashtag monitoring: #{vertical}
- Bio searches: "founder" + {vertical}
- Recent posts with partnership language

**High-value signals:**
- Building in public threads
- Launch announcements
- Seeking advice posts
- Industry commentary

### IndieHackers

**Valuable sections:**
- Product launches
- Milestone posts
- "Ask IH" questions
- Group discussions

### Hacker News

**Search:**
- Show HN posts
- Ask HN: "looking for"
- Launch announcements

## Extraction Strategy

### Community Profile

Extract:
- Username/handle
- Profile bio
- Activity level
- Karma/reputation
- Recent posts

### Post Content

Extract:
- Post title and body
- Author information
- Timestamp
- Engagement (upvotes, comments)
- Links shared
- Intent signals

## Quality Indicators

### High Quality ✅
- Active community member
- Consistent posting history
- Positive engagement/karma
- Clear identity (real name or consistent handle)
- Recent activity (< 14 days)

### Warning Signs ⚠️
- Brand new account
- Low engagement/karma
- Only promotional posts
- Inconsistent activity
- Anonymous with no history

## Cross-Reference Strategy

For community-discovered candidates:

1. Find username/handle
2. Search for same handle on other platforms
3. Look for linked website or email
4. Verify consistent identity across sources

## Evidence Requirements

For community candidates:
1. Primary: Community profile/post URL
2. Secondary: External website or verified social profile

## Privacy Considerations

- Only use publicly visible information
- Respect community rules and norms
- Don't scrape private/closed communities
- Honor do-not-contact preferences

## Rate Limiting

- Maximum 10 searches per community type
- Respect site-specific rate limits
- Use delays between fetches
- Avoid patterns that look automated

### venues/moltbook.md

# Moltbook Venue

Search strategy for discovering connection opportunities on Moltbook.

## Overview

Moltbook is a professional network for builders and creators. It's particularly valuable for finding:
- Founders and executives
- Partnership seekers
- Active builders with public profiles

## Search Queries

### Profile Discovery

```
site:moltbook.com "{vertical}" + "looking for"
site:moltbook.com "{vertical}" + "seeking partners"
site:moltbook.com "{vertical}" + "open to collaborations"
```

### Activity Signals

Look for users who have:
- Posted in the last 30 days
- Engaged with content in target verticals
- Published updates about growth/hiring/partnerships

## Extraction Strategy

When fetching a Moltbook profile page:

### Key Fields to Extract

1. **Identity**
   - Full name
   - Handle (@username)
   - Profile photo URL
   - Headline/bio

2. **Professional Context**
   - Current role
   - Company name
   - Industry tags
   - Skills/expertise

3. **Activity Indicators**
   - Last post date
   - Recent projects
   - Engagement metrics
   - Connection count

4. **Intent Signals**
   - "Looking for" statements
   - Recent announcements
   - Partnership mentions
   - Hiring posts

## Quality Indicators

### High Quality Signals ✅
- Complete profile with photo
- Recent activity (< 14 days)
- Multiple posts/updates
- Clear professional context
- Verified identity

### Warning Signs ⚠️
- Empty or minimal profile
- No recent activity (> 60 days)
- Generic or spammy bio
- No clear professional context
- Suspicious engagement patterns

## Rate Limiting

- Maximum 10 profile fetches per run from Moltbook
- Respect robots.txt directives
- Add 1-2 second delays between requests

## Evidence Requirements

For Moltbook candidates, require:
1. Primary: Moltbook profile URL
2. Secondary: Company website or LinkedIn (cross-reference)

## Integration with OpenClaw

Use the following tool pattern:

```
# Discovery
web_search("site:moltbook.com {vertical} looking for partners")

# Enrichment
web_fetch("https://moltbook.com/@username")
```

## Notes

- Moltbook may require browser tool if profile content is JS-rendered
- Look for "open to" badges or similar partnership signals
- Cross-reference with other platforms for credibility

### venues/web.md

# Web Venue

General web search strategy for discovering connection opportunities.

## Overview

The open web is the broadest discovery surface. Use it for:
- Company websites and about pages
- Blog posts and thought leadership
- News mentions and press releases
- Job postings (indicate growth/needs)
- Public directories and listings

## Search Query Templates

### Partnership Intent

```
"{vertical}" + "looking for partners"
"{vertical}" + "seeking agencies"
"{vertical}" + "partner program"
"{vertical}" + "agency partners wanted"
```

### Hiring/Growth Signals

```
"{vertical}" + "we're hiring" + "{role_type}"
"{vertical}" + "growing team" + "{ask_keyword}"
"{vertical}" + "series A" OR "series B" + "{vertical}"
```

### Content Signals

```
"{vertical}" + "how we scaled"
"{vertical}" + "our journey building"
"{vertical}" + "looking ahead to 2026"
```

### Specific Platform Searches

```
site:linkedin.com/posts "{vertical}" + "excited to announce"
site:medium.com "{vertical}" + "lessons learned"
site:substack.com "{vertical}" + "building in public"
```

## Page Types to Prioritize

### High Value Pages
1. **About/Team pages** - Company context, key people
2. **Blog posts** - Thought leadership, recent updates
3. **Careers pages** - Growth indicators, team needs
4. **Partner pages** - Existing partner programs
5. **Press releases** - Recent announcements

### Lower Value Pages
- Generic directory listings
- News articles (prefer primary sources)
- Aggregator sites
- Outdated content (> 6 months)

## Extraction Strategy

### Company Pages

Extract:
- Company name and description
- Key team members (name, role, photo)
- Recent news/updates
- Contact information
- Social links

### Blog Posts

Extract:
- Author name and role
- Publication date
- Key topics discussed
- Intent signals in content
- Author bio/contact

### Job Postings

Extract:
- Company name
- Role being hired
- Growth indicators
- Technology stack (if relevant)
- Company culture signals

## Quality Indicators

### High Quality ✅
- Recent publication date (< 30 days)
- Clear authorship
- Professional presentation
- Consistent company branding
- Working contact methods

### Warning Signs ⚠️
- No publication date
- Anonymous content
- Excessive promotional language
- Dead links or outdated info
- Suspicious domain age

## Search Operators

Use these Google search operators:

| Operator | Purpose | Example |
|----------|---------|---------|
| `site:` | Limit to domain | `site:linkedin.com` |
| `"..."` | Exact phrase | `"looking for partners"` |
| `OR` | Either term | `agency OR partner` |
| `-` | Exclude term | `-job -careers` |
| `after:` | Date filter | `after:2025-12-01` |
| `filetype:` | File type | `filetype:pdf` |

## Rate Limiting

- Maximum 20 searches per run
- Maximum 50 page fetches per run
- Respect robots.txt
- Add delays between fetches

## Evidence Requirements

For web-discovered candidates:
1. Primary: Company or personal website
2. Secondary: Social profile or news mention

## Browser Fallback

Use `browser` tool instead of `web_fetch` when:
- Page returns empty or minimal content
- JavaScript-rendered content
- Single-page applications
- Content behind "load more" buttons


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moltlife",
  "slug": "claw-clawbridge",
  "displayName": "ClawBridge - Find Connections",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769969532278,
    "commit": "https://github.com/clawdbot/skills/commit/60ed962e1a01bd15139bc2cc0f350582e6712dfa"
  },
  "history": []
}
```

### examples/sample_run.json

```json
{
  "workspace_id": "ws_agency123",
  "run_id": "2026-02-01T21:00:00+11:00",
  "project_profile_hash": "sha256:a1b2c3d4e5f6789012345678901234567890123456789012345678901234abcd",
  "run_metadata": {
    "duration_seconds": 127,
    "searches_performed": 15,
    "pages_fetched": 42,
    "candidates_evaluated": 28,
    "skill_version": "1.0.0"
  },
  "candidates": [
    {
      "name": "Sarah Chen",
      "handle": "@sarahchen_tech",
      "role": "VP of Marketing",
      "company": "ScaleUp AI",
      "why_match": [
        "Explicitly mentioned looking for marketing automation partners in recent post",
        "Company is in growth phase, recently raised Series B",
        "Vertical match: B2B SaaS, AI/ML"
      ],
      "evidence_urls": [
        "https://linkedin.com/in/sarahchen-tech",
        "https://twitter.com/sarahchen_tech/status/123456789",
        "https://scaleupai.com/about"
      ],
      "risk_flags": [],
      "scores": {
        "relevance": 92,
        "intent": 95,
        "credibility": 88,
        "recency": 100,
        "engagement": 75,
        "final_score": 91.3
      },
      "last_activity": "2026-01-30",
      "suggested_intro": "Hi Sarah,\n\nI noticed your recent post about scaling ScaleUp AI's content operations - sounds like you're hitting the inflection point we've seen with other Series B companies.\n\nWe've helped teams like Acme and TechCorp automate their content workflows, cutting production time by 60% while maintaining quality.\n\nGiven your growth trajectory, I thought there might be a natural fit. Would you be open to a quick 15-minute chat this week?\n\nBest,\nAlex",
      "suggested_followup": "Hi Sarah,\n\nJust wanted to follow up on my note about content automation. I came across your team's recent blog post on scaling challenges - we actually wrote a case study on solving that exact problem.\n\nHappy to share if useful. Let me know!\n\nAlex"
    },
    {
      "name": "Marcus Rodriguez",
      "handle": "@marcusrod",
      "role": "Head of Partnerships",
      "company": "GrowthHub",
      "why_match": [
        "Posted about seeking marketing tech partners 2 weeks ago",
        "Company focus on agency services aligns with our ICP",
        "Active in SaaS community, high engagement"
      ],
      "evidence_urls": [
        "https://linkedin.com/in/marcus-rodriguez-growth",
        "https://growthhub.io/team/marcus"
      ],
      "risk_flags": [
        "low_evidence"
      ],
      "scores": {
        "relevance": 85,
        "intent": 88,
        "credibility": 80,
        "recency": 90,
        "engagement": 82,
        "final_score": 80.9
      },
      "last_activity": "2026-01-28",
      "suggested_intro": "Hi Marcus,\n\nSaw your post in the SaaS Growth community about expanding GrowthHub's partner ecosystem. Your focus on agency services caught my attention.\n\nWe work with marketing agencies to streamline their client delivery - might be interesting to explore if there's synergy.\n\nWorth a quick conversation?\n\nCheers,\nAlex",
      "suggested_followup": "Hi Marcus,\n\nFollowing up on my earlier note. I noticed GrowthHub just announced the new agency tier - congrats! That might make the partnership angle even more relevant.\n\nLet me know if you'd like to connect.\n\nAlex"
    },
    {
      "name": "Emily Watson",
      "handle": "@emwatson",
      "role": "Founder & CEO",
      "company": "ContentScale",
      "why_match": [
        "Founder in content tech space, potential acquisition or partnership target",
        "Recently mentioned on podcast looking for distribution partners",
        "Complementary product offering"
      ],
      "evidence_urls": [
        "https://contentscale.io",
        "https://twitter.com/emwatson/status/987654321",
        "https://podcast.example.com/episode-42-emily-watson"
      ],
      "risk_flags": [],
      "scores": {
        "relevance": 78,
        "intent": 75,
        "credibility": 92,
        "recency": 85,
        "engagement": 88,
        "final_score": 80.1
      },
      "last_activity": "2026-01-25",
      "suggested_intro": "Hi Emily,\n\nListened to your episode on the Founder's Journey podcast - loved your take on the content automation space.\n\nI run [Company], and we're in a complementary space. Given your comments about seeking distribution partners, I wondered if there might be an interesting angle to explore together.\n\nWould love to compare notes over a call if you're interested.\n\nBest,\nAlex",
      "suggested_followup": "Hi Emily,\n\nWanted to bump this up - I've been thinking more about the distribution angle you mentioned on the podcast. We might have something that could accelerate your go-to-market.\n\nHappy to share more details if helpful.\n\nAlex"
    }
  ],
  "next_actions": [
    {
      "candidate_handle": "@sarahchen_tech",
      "action": "reach_out",
      "reason": "High intent signal, explicit need for marketing automation partners, recent activity",
      "priority": "high"
    },
    {
      "candidate_handle": "@marcusrod",
      "action": "reach_out",
      "reason": "Partnership role, actively seeking partners, good fit for agency services",
      "priority": "high"
    },
    {
      "candidate_handle": "@emwatson",
      "action": "warm_intro_via",
      "reason": "Founder-to-founder intro would be more effective than cold outreach",
      "via": "SaaS Founders Slack community",
      "priority": "medium"
    }
  ],
  "summary": {
    "headline": "3 high-quality connection opportunities found in B2B SaaS/Marketing Tech",
    "key_insights": [
      "Strong intent signals in content automation and agency services sectors",
      "Partnership roles are actively seeking collaborations",
      "Series B companies showing high growth needs"
    ],
    "venues_searched": [
      "LinkedIn",
      "Twitter",
      "SaaS communities",
      "Podcast directories"
    ]
  }
}
```

### package.json

```json
{
  "name": "claw-clawbridge",
  "display_name": "Clawbridge: The Intelligent Connection Bridge",
  "slug": "claw-clawbridge",
  "version": "1.0.0",
  "description": "A high-signal scouting agent that runs nightly to bridge you with the right people, matching your intent with real-world connections.",
  "main": "SKILL.md",
  "keywords": [
    "claw-skill",
    "openclaw",
    "clawhub",
    "networking",
    "scouting",
    "lead-generation",
    "outreach",
    "warm-intros",
    "connection-brief"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/YOUR_USERNAME/clawbridge-skill.git"
  },
  "homepage": "https://clawhub.com/skills/claw-clawbridge",
  "clawbridge": {
    "prompts": "./prompts",
    "venues": "./venues"
  },
  "author": "moltlife",
  "license": "MIT"
}
```

### schema/connection_brief.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://clawbridge.dev/schemas/connection_brief.json",
  "title": "Connection Brief",
  "description": "Structured output from a clawbridge scouting run",
  "type": "object",
  "required": ["workspace_id", "run_id", "project_profile_hash", "candidates", "next_actions"],
  "properties": {
    "workspace_id": {
      "type": "string",
      "pattern": "^ws_[a-zA-Z0-9]+$",
      "description": "Unique identifier for the workspace (agency/project)"
    },
    "run_id": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of when the run was executed"
    },
    "project_profile_hash": {
      "type": "string",
      "pattern": "^sha256:[a-f0-9]{64}$",
      "description": "SHA256 hash of the project profile used for this run"
    },
    "run_metadata": {
      "type": "object",
      "properties": {
        "duration_seconds": {
          "type": "number",
          "description": "Total run duration in seconds"
        },
        "searches_performed": {
          "type": "integer",
          "minimum": 0,
          "description": "Number of web searches executed"
        },
        "pages_fetched": {
          "type": "integer",
          "minimum": 0,
          "description": "Number of pages fetched for analysis"
        },
        "candidates_evaluated": {
          "type": "integer",
          "minimum": 0,
          "description": "Total candidates evaluated before filtering"
        },
        "skill_version": {
          "type": "string",
          "description": "Version of claw-clawbridge skill used"
        }
      }
    },
    "candidates": {
      "type": "array",
      "minItems": 0,
      "maxItems": 10,
      "description": "Top K ranked candidates for connection",
      "items": {
        "type": "object",
        "required": ["name", "why_match", "evidence_urls", "suggested_intro"],
        "properties": {
          "name": {
            "type": "string",
            "minLength": 1,
            "description": "Full name of the candidate"
          },
          "handle": {
            "type": "string",
            "description": "Social media handle or username (e.g., @username)"
          },
          "role": {
            "type": "string",
            "description": "Job title or role"
          },
          "company": {
            "type": "string",
            "description": "Company or organization name"
          },
          "email": {
            "type": "string",
            "format": "email",
            "description": "Email address if publicly available"
          },
          "why_match": {
            "type": "array",
            "minItems": 1,
            "maxItems": 5,
            "items": {
              "type": "string"
            },
            "description": "Reasons why this candidate matches the project ask"
          },
          "evidence_urls": {
            "type": "array",
            "minItems": 2,
            "items": {
              "type": "string",
              "format": "uri"
            },
            "description": "URLs supporting this candidate's relevance"
          },
          "risk_flags": {
            "type": "array",
            "items": {
              "type": "string",
              "enum": [
                "low_evidence",
                "spammy_language",
                "unclear_identity",
                "too_salesy",
                "irrelevant",
                "stale_activity"
              ]
            },
            "description": "Risk indicators for this candidate"
          },
          "scores": {
            "type": "object",
            "properties": {
              "relevance": {
                "type": "number",
                "minimum": 0,
                "maximum": 100
              },
              "intent": {
                "type": "number",
                "minimum": 0,
                "maximum": 100
              },
              "credibility": {
                "type": "number",
                "minimum": 0,
                "maximum": 100
              },
              "recency": {
                "type": "number",
                "minimum": 0,
                "maximum": 100
              },
              "engagement": {
                "type": "number",
                "minimum": 0,
                "maximum": 100
              },
              "final_score": {
                "type": "number",
                "minimum": 0,
                "maximum": 100
              }
            },
            "description": "Scoring breakdown for ranking"
          },
          "last_activity": {
            "type": "string",
            "format": "date",
            "description": "Date of most recent activity detected"
          },
          "suggested_intro": {
            "type": "string",
            "minLength": 50,
            "maxLength": 1000,
            "description": "Draft introduction message"
          },
          "suggested_followup": {
            "type": "string",
            "maxLength": 500,
            "description": "Draft follow-up message"
          }
        }
      }
    },
    "next_actions": {
      "type": "array",
      "description": "Suggested next steps for each candidate",
      "items": {
        "type": "object",
        "required": ["candidate_handle", "action", "reason"],
        "properties": {
          "candidate_handle": {
            "type": "string",
            "description": "Handle of the candidate this action is for"
          },
          "action": {
            "type": "string",
            "enum": [
              "reach_out",
              "research_more",
              "warm_intro_via",
              "wait_for_trigger",
              "skip"
            ],
            "description": "Recommended action type"
          },
          "reason": {
            "type": "string",
            "description": "Explanation for why this action is recommended"
          },
          "via": {
            "type": "string",
            "description": "Platform or person to use for warm intro if applicable"
          },
          "priority": {
            "type": "string",
            "enum": ["high", "medium", "low"],
            "description": "Priority level for this action"
          }
        }
      }
    },
    "summary": {
      "type": "object",
      "properties": {
        "headline": {
          "type": "string",
          "maxLength": 100,
          "description": "One-line summary of the run results"
        },
        "key_insights": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "Key observations from this run"
        },
        "venues_searched": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "List of venues that were searched"
        }
      }
    }
  },
  "additionalProperties": false
}
```

