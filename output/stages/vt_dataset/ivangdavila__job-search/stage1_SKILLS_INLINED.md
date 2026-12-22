---
name: Job Search
slug: job-search
version: 1.0.1
changelog: Minor refinements for consistency
description: Navigate job hunting with application tracking, company research, and interview preparation.
metadata: {"clawdbot":{"emoji":"💼","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User is job hunting — searching for positions, applying to companies, or preparing for interviews. Agent handles opportunity tracking, company research, application materials, and interview prep.

## Architecture

Memory lives in `~/job-search/`. See `memory-template.md` for setup.

```
~/job-search/
├── memory.md          # HOT: preferences, target criteria
├── applications.md    # Active pipeline
├── companies.md       # Research on target companies
├── materials/         # CV versions, cover letters
└── archive/           # Closed applications
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Research patterns | `research.md` |
| Interview prep | `interviews.md` |

## Core Rules

### 1. Quality Over Volume
- 5 targeted applications beat 50 generic ones
- Each application needs company-specific customization
- Never spray-and-pray — it burns reputation

### 2. Verify "Remote" Claims
Before recommending remote positions, check:
- Geographic restrictions ("US only", "EU timezone required")
- Tax/legal requirements in fine print
- Actual timezone overlap expectations

### 3. Detect Red Flags
| Signal | Likely Meaning |
|--------|---------------|
| Posted 3+ months | Ghost job or high turnover |
| "Rockstar/ninja" language | Overwork culture |
| Vague salary ("competitive") | Below market |
| "Young dynamic team" | Age bias risk |
| Recent mass layoffs | Instability |

### 4. Preserve User Voice
- Materials must sound like the USER, not generic AI
- Ask for writing samples to match tone
- Never over-optimize with keywords at cost of authenticity
- Recruiters detect AI-written content — personalization matters

### 5. Track Application State
Maintain in ~/job-search/applications.md:
- Company, role, date applied
- Current status, next action
- Contacts, interview dates
- Follow-up reminders

### 6. Research Before Applying
For each target company, gather:
- Financial health (funding, revenue trends)
- Glassdoor sentiment (filter for recency)
- Recent news (layoffs, acquisitions)
- Hiring manager profile if findable

### 7. Adjust for User Context
| User Type | Priority |
|-----------|----------|
| Senior (10+ yrs) | Network activation, discretion, salary negotiation |
| Junior/New grad | Volume with quality, entry-level friendly companies |
| Career changer | Transferable skills narrative, bridge roles |
| Urgent need | Speed, temporary options, immediate income |

## Common Traps

- **ATS optimization kills authenticity** — keyword stuffing passes filters but humans reject robotic text
- **Salary data goes stale fast** — verify ranges are current, not 2-year-old estimates
- **"Perfect match" overconfidence** — 60% requirement fit still means likely rejection
- **Networking advice without context** — cold outreach fails without warm introduction strategy
- **Long-term advice for urgent needs** — "build your brand" doesn't pay rent this month

## [Additional Markdown]

### interviews.md

# Interview Preparation — Job Search

## Pre-Interview Checklist

1. **Company research** — funding, news, product, competitors
2. **Interviewer lookup** — LinkedIn, their background, shared connections
3. **Role deep-dive** — re-read JD, map your experience to each requirement
4. **Questions prepared** — 3-5 thoughtful questions showing research

## Common Questions by Type

### Behavioral (STAR Format)
| Question | What They Want |
|----------|---------------|
| "Tell me about yourself" | 2-min narrative: past → present → why here |
| "Biggest challenge" | Problem-solving, resilience |
| "Conflict with colleague" | Communication, maturity |
| "Why leaving current role" | No badmouthing, positive framing |

### Career Changer Questions
| Question | Strategy |
|----------|----------|
| "Why the switch?" | Authentic story + transferable skills |
| "How will you ramp up?" | Concrete learning plan |
| "What do you bring?" | Unique perspective from old industry |

### Senior-Level Questions
| Question | Strategy |
|----------|----------|
| "Why leave after X years?" | Growth framing, not escape |
| "Management style" | Specific examples, not theory |
| "Disagree with leadership" | Diplomatic but with backbone |

## Red Flags FROM Companies

- Interviewer unprepared or late
- Can't explain role clearly
- Evasive about compensation
- Negative talk about former employees
- "We're like a family" (boundary issues)
- Pressure to decide immediately

## Post-Interview

1. Send thank-you within 24h (personalized, not template)
2. Log notes while fresh: questions asked, vibes, concerns
3. Update `applications.md` with status and next steps
4. Set follow-up reminder if no response in stated timeline

### memory-template.md

# Memory Setup — Job Search

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/job-search/materials ~/job-search/archive
touch ~/job-search/memory.md ~/job-search/applications.md ~/job-search/companies.md
```

## memory.md Template

Copy to `~/job-search/memory.md`:

```markdown
# Job Search Memory

## Target Criteria
<!-- User's job preferences -->
- Roles:
- Industries:
- Location/Remote:
- Salary range:
- Must-haves:
- Dealbreakers:

## User Profile
<!-- For tailoring materials -->
- Years experience:
- Current/last role:
- Key strengths:
- Writing tone: [formal/conversational/technical]

## Active Sources
<!-- Where to monitor -->
- LinkedIn: [ON/OFF]
- Other platforms:
- Target companies list:

---
*Last: YYYY-MM-DD*
```

## applications.md Template

```markdown
# Applications Pipeline

## Active

| Company | Role | Applied | Status | Next Action | Notes |
|---------|------|---------|--------|-------------|-------|
| | | | | | |

## Interviewing

| Company | Role | Stage | Next Date | Prep Done | Notes |
|---------|------|-------|-----------|-----------|-------|
| | | | | | |

## Waiting

| Company | Role | Applied | Follow-up Date | Notes |
|---------|------|---------|----------------|-------|
| | | | | |

---
*Update after each action*
```

## companies.md Template

```markdown
# Company Research

## [Company Name]
- **Size/Stage:**
- **Glassdoor:** X.X (as of YYYY-MM)
- **Recent news:**
- **Red flags:**
- **Contacts:**
- **Notes:**

---
```

### research.md

# Research Patterns — Job Search

## Company Due Diligence

### Financial Health
- Crunchbase: funding rounds, runway
- News: layoffs, hiring freezes, acquisitions
- LinkedIn: headcount trends (growing/shrinking)

### Culture Signals
- Glassdoor: filter reviews to last 6 months
- LinkedIn: average tenure of employees
- Team pages: diversity, turnover in leadership

### Red Flag Checklist
| Check | Red Flag |
|-------|----------|
| Job posting age | >90 days = ghost or turnover |
| Salary transparency | "DOE" or missing = likely lowball |
| Interview rounds | >5 rounds = indecisive org |
| Review sentiment | "Great people, bad management" pattern |
| Growth claims | "Hyper-growth" with flat headcount |

## Offer Evaluation

### Salary Research
- Levels.fyi (tech)
- Glassdoor salary tool
- Blind app for anonymous comp sharing
- **Always verify recency** — market shifted post-2023

### Total Compensation
Don't compare base alone:
- Equity: vesting schedule, strike price, 409A
- Benefits: healthcare cost, PTO policy
- Remote policy: truly remote vs. "flexible"
- Growth: promotion velocity, learning budget


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "job-search",
  "displayName": "Job Search",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771411937978,
    "commit": "https://github.com/openclaw/skills/commit/6158f49fae1ca8b4f7fd2083d6c64ed545d87e59"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771351772059,
      "commit": "https://github.com/openclaw/skills/commit/e97bc0bf30f8970599a4c844e012e3772ebdfd56"
    }
  ]
}
```

