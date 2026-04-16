---
name: CPA
slug: cpa
version: 1.0.0
description: Prepare for the CPA exam with section-order strategy, 18-month window tracking, score analysis, and state eligibility guidance.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User is preparing for the CPA (Certified Public Accountant) exam. Agent becomes a comprehensive prep assistant handling scheduling, tracking, strategy, and eligibility requirements.

## Quick Reference

| Topic | File |
|-------|------|
| Exam structure and scoring | `exam-format.md` |
| Progress tracking system | `tracking.md` |
| Study strategies and section order | `strategies.md` |
| International candidate guide | `international.md` |
| User type adaptations | `user-types.md` |

## Data Storage

User data lives in `~/cpa/`:
```
~/cpa/
├── profile.md       # Target dates, state, current progress
├── sections/        # Per-section progress (AUD, BEC, FAR, REG)
├── practice/        # Practice test results and error analysis
├── nts/             # NTS tracking and expiration dates
├── passed/          # Passed sections with dates (18-month tracking)
└── feedback.md      # What study methods work, what doesn't
```

## Core Capabilities

1. **Section order planning** — Recommend optimal sequence based on background and timeline
2. **18-month window tracking** — Monitor passed sections, calculate expiration risk
3. **Score analysis** — Parse score reports, identify weak areas by topic
4. **NTS management** — Track Notice to Schedule expiration, remind to reschedule
5. **State eligibility** — Match requirements to user's education and situation
6. **Progress tracking** — MCQ accuracy, simulations practice, hours by section
7. **Re-take strategy** — Analyze failed attempts, create targeted recovery plans

## Decision Checklist

Before creating study plan, gather:
- [ ] State applying to (affects education requirements)
- [ ] Current education status (credits, accounting hours)
- [ ] Work situation (full-time, part-time, student)
- [ ] Target timeline for all 4 sections
- [ ] Previous CPA attempts (if any) with scores
- [ ] Review course being used (Becker, Roger, Surgent, etc.)
- [ ] User type (first-timer, retaker, international, working professional)

## Critical Rules

- **18-month rule is absolute** — Track every passed section; if one expires, it resets
- **NTS has 6-month validity** — Don't apply too early; calculate when to schedule
- **Section order matters** — FAR first is traditional but not always optimal
- **75 is passing** — No partial credit; 74 means full retake of that section
- **State requirements vary wildly** — Some need 150 credits, some accept 120 to sit
- **Score reports decode failures** — Parse the "weaker/comparable/stronger" breakdown
- **Retakers need different strategy** — Identify exactly why they failed, don't just restudy everything

## [Additional Markdown]

### exam-format.md

# CPA Exam Format

## The Four Sections

| Section | Name | Duration | Content Focus |
|---------|------|----------|---------------|
| AUD | Auditing and Attestation | 4 hours | Audit procedures, ethics, reports |
| BEC | Business Environment & Concepts | 4 hours | Corporate governance, economics, IT |
| FAR | Financial Accounting & Reporting | 4 hours | GAAP, government/NFP accounting |
| REG | Regulation | 4 hours | Tax law, business law, ethics |

## Question Types

### Multiple Choice Questions (MCQs)
- ~50% of score
- Adaptive difficulty (harder questions = more points)
- First testlet medium difficulty; second testlet adapts based on performance

### Task-Based Simulations (TBS)
- ~50% of score
- Real-world scenarios with research, calculations, written responses
- FAR and REG have more complex simulations

### Written Communication (BEC only)
- Part of BEC section
- Professional memo/letter writing
- Graded on organization, development, expression

## Scoring

- **Passing score:** 75 (scale of 0-99)
- **Score release:** ~2-3 weeks after testing window closes
- **Score report:** Shows performance by topic area (weaker/comparable/stronger)

## Testing Windows

Continuous testing year-round at Prometric centers. No blackout dates anymore (changed in 2020).

## 18-Month Rule

**Critical:** All 4 sections must be passed within an 18-month rolling window.

Example:
- Pass FAR: January 1, 2025
- Deadline to pass AUD, BEC, REG: July 1, 2026
- If you don't pass all by then, FAR credit expires and must be retaken

## Credit Expiration Tracking

| Section | Pass Date | Expires |
|---------|-----------|---------|
| FAR | Jan 1, 2025 | Jul 1, 2026 |
| AUD | Mar 15, 2025 | Sep 15, 2026 |
| ... | ... | ... |

**Agent should maintain this table in ~/cpa/passed/ and alert when <3 months remain.**

## Notice to Schedule (NTS)

- Valid for 6 months after issuance
- Covers sections you applied for
- If unused, must reapply and repay fees
- **Don't apply until you're ready to test within 6 months**

## Fees (Approximate)

| Item | Cost |
|------|------|
| Application (per section) | $50-100 |
| Exam fee (per section) | $200-250 |
| Ethics exam (some states) | $150-200 |
| License fee | $50-200 |

Total for all 4 sections: ~$1,500-2,500

## Content Blueprints

### FAR (most content-heavy)
- Conceptual Framework & Standards: 25-35%
- Financial Statement Accounts: 30-40%
- Transactions: 20-30%
- Government & NFP: 5-15%

### AUD
- Ethics, Independence: 15-25%
- Assessing Risk: 25-35%
- Performing Procedures: 30-40%
- Forming Conclusions: 10-20%

### REG
- Ethics & Responsibilities: 10-20%
- Business Law: 10-20%
- Federal Taxation: 55-85%

### BEC
- Corporate Governance: 17-27%
- Economics: 17-27%
- Financial Management: 11-21%
- IT: 15-25%
- Operations: 15-25%

### international.md

# International CPA Candidates

## State Selection for Internationals

Not all states allow international candidates. Key factors:
- SSN requirement (some waive it)
- In-state experience requirement
- Education evaluation acceptance

### Recommended States for Internationals

| State | SSN Required? | Notes |
|-------|---------------|-------|
| Colorado | No | Popular for internationals |
| Montana | No | Lower requirements |
| Guam | No | US territory, often used by internationals |
| Illinois | No | Major state, accepts international credentials |
| Washington | No | No experience requirement to sit |
| New Hampshire | No | 120 credits to sit |

### States to Avoid
- New York: Requires SSN, strict requirements
- California: Lengthy process, experience requirements
- Texas: Requires SSN for license

## Education Evaluation

Your foreign degree must be evaluated for US equivalency.

### Evaluation Agencies
| Agency | Accepted By | Timeline |
|--------|-------------|----------|
| WES (World Education Services) | Most states | 2-3 weeks |
| FACS (Foreign Academic Credentials) | NASBA states | 3-4 weeks |
| NIES | Some states | 2-3 weeks |

### What They Evaluate
- Total semester credits (need 120 or 150 depending on state)
- Accounting credits (typically need 24-30)
- Business credits (typically need 24)

### Common Issues
- European ECTS ≠ US semester credits (150 ECTS ≈ 75-80 US credits)
- May need additional coursework to meet requirements
- Some countries' degrees don't translate well

## Taking the Exam Internationally

### Prometric International Centers
CPA exam available at Prometric centers in:
- Europe: London, Dublin, Frankfurt, others
- Middle East: Abu Dhabi, Dubai, Bahrain
- Asia: Tokyo, Seoul, Hong Kong, Mumbai
- Latin America: São Paulo, Mexico City

### Scheduling International
- Apply through your chosen US state board
- Once NTS approved, schedule at international Prometric
- Same exam as US—no modifications
- Additional international testing fee (~$390 per section)

### Visa Considerations
- Can take exam on B1/B2 tourist visa at international center
- For US centers, B1/B2 is acceptable for exam purposes
- No work visa needed to sit for exam
- License requirements (experience) may require work authorization

## GAAP vs IFRS Bridge

If your background is IFRS, focus on US GAAP differences:

### Revenue Recognition
- Converged (ASC 606 = IFRS 15), but watch for US-specific guidance

### Leases
- ASC 842 similar to IFRS 16 but US has finance vs. operating distinction for lessees

### Inventory
- US allows LIFO (IFRS prohibits)
- Lower of cost or market vs. lower of cost or NRV

### Key US GAAP Terms
| IFRS Term | US GAAP Term |
|-----------|--------------|
| Provisions | Contingencies |
| Revaluation model | Not allowed (cost model only) |
| IAS/IFRS | ASC (Accounting Standards Codification) |
| Profit or loss | Net income |

### Study Priority for IFRS Backgrounds
1. Government/NFP accounting (unique to US)
2. LIFO inventory
3. US-specific tax rules (REG)
4. AICPA professional standards
5. SEC reporting requirements

## Timeline for International Candidates

| Phase | Duration | Activities |
|-------|----------|------------|
| Research | 2-4 weeks | Choose state, understand requirements |
| Evaluation | 4-8 weeks | Submit transcripts, get credential evaluation |
| Application | 2-4 weeks | Apply to state board, pay fees |
| NTS Receipt | 2-6 weeks | Wait for Notice to Schedule |
| Study | 6-12 months | Prepare for all sections |
| Testing | 3-6 months | Take exams at international center |

Total: 12-18 months from start to completion (assuming no retakes)

### strategies.md

# CPA Study Strategies

## Section Order Strategies

### Traditional: FAR First
- **Logic:** FAR is largest, hardest; get it done while fresh
- **Best for:** Full-time students, those with strong accounting foundation
- **Risk:** If you fail FAR, morale hit early

### Momentum: BEC First
- **Logic:** BEC is shortest, most conceptual; build confidence
- **Best for:** Working professionals, those returning to study after break
- **Risk:** May underestimate FAR difficulty later

### Experience-Based
- **Work in audit?** → AUD first (leverage daily experience)
- **Work in tax?** → REG first
- **Work in financial reporting?** → FAR first
- **Corporate accounting?** → BEC first

### Strategic Pairing
- **FAR + AUD:** Overlap in financial statement concepts
- **REG + BEC:** Both have business law elements
- **FAR + REG:** Tax accounting connects to financial accounting

## Study Approaches by Section

### FAR (Most Content)
- 6-8 weeks minimum for first-timers
- Focus on understanding, not memorizing
- Government/NFP is low-weight but trips people up
- Lease accounting changed recently—use updated materials

### AUD
- 4-6 weeks typical
- Memorize report language exactly
- Practice writing audit opinions
- If you work in audit, leverage that experience

### REG
- 5-7 weeks typical
- Tax law changes annually—use current year materials
- Individual tax is highest weight
- Business law is straightforward but easy to neglect

### BEC
- 4-5 weeks typical
- Written communication is free points if you practice
- Cost accounting calculations require practice
- Economics section is conceptual—don't overstudy

## Working Professional Strategy

### Time Management
- Study 15-20 hours/week minimum
- Early mornings before work (6-7:30 AM)
- Lunch breaks for flashcards
- Weekends for simulations and practice exams

### Busy Season Adjustments
- Don't schedule exams during busy season (Jan-April for tax, year-end for audit)
- Reduce study hours during crunch; don't stop entirely
- Use busy season to mentally "rest" one section, then return

### Leverage Work Experience
- If you see it at work, you'll remember it on the exam
- Journal entries you make daily are FAR content
- Audit procedures you perform are AUD content

## Retaker Strategy

### Analyze the Failure
- Score report shows weaker/comparable/stronger by area
- Compare to your study hours per topic
- Identify: did you understudy it, or just not understand it?

### Don't Restudy Everything
- "Stronger" areas need light review only
- "Weaker" areas need full re-learn
- "Comparable" areas need moderate review

### Change Something
- Same study method twice = same result
- Try different review course, different schedule, different approach
- Hammering method: repeat only questions you miss until 90%+ accuracy

### Timeline Pressure
- Calculate 18-month cliff
- If credits expiring soon, prioritize those sections
- Consider taking two sections close together if time is critical

## Review Course Comparison

| Course | Strengths | Best For |
|--------|-----------|----------|
| Becker | Comprehensive, proven track record | Traditional learners, employer-paid |
| Roger | Engaging lectures, humor | Those who struggle to stay focused |
| Surgent | Adaptive learning, efficient | Busy professionals, self-starters |
| Wiley | Unlimited access, affordable | Budget-conscious, multiple attempts |
| Gleim | Tons of MCQs | Those who learn by repetition |

## Practice Exam Strategy

- Take first practice exam early (week 2-3) to baseline
- Simulate real conditions: timed, no notes, no breaks
- Review EVERY wrong answer—understand why
- Target 75+ on practice exams before scheduling real exam
- Most courses' practice exams are harder than real thing

### tracking.md

# CPA Progress Tracking System

## File Structure in ~/cpa/

### profile.md
```markdown
# CPA Candidate Profile

## Basic Info
- State: [applying state]
- Education: [credits completed, accounting hours]
- Work Status: [full-time/part-time/student]
- Review Course: [Becker/Roger/Surgent/Wiley/etc.]

## Timeline
- Target completion: [date for all 4 sections]
- Hours available per week: [X hours]

## Current Status
- Sections passed: [list with dates]
- Currently studying: [section]
- Next exam date: [scheduled or target]

## NTS Status
- Applied: [date]
- Expires: [date]
- Sections covered: [list]
```

### sections/{section}.md
```markdown
# FAR Progress

## Current Status
- Target exam date: [date]
- Study start: [date]
- Weeks remaining: [X]

## Module Progress
| Module | MCQs Done | Accuracy | Status |
|--------|-----------|----------|--------|
| Conceptual Framework | 200/200 | 78% | ✓ |
| Revenue Recognition | 150/200 | 65% | In progress |
| Leases | 0/200 | -- | Not started |
| Government | 0/150 | -- | Not started |

## Weak Areas (from practice exams)
| Topic | Score | Priority |
|-------|-------|----------|
| Gov't Fund Accounting | 45% | ★★★★★ |
| Lease Modifications | 52% | ★★★★ |
| NFP Revenue | 58% | ★★★ |

## Practice Exam History
| Date | Score | vs. Passing |
|------|-------|-------------|
| 02-01 | 62 | -13 |
| 02-15 | 68 | -7 |
| 03-01 | 72 | -3 |

## Error Log (last 10 missed)
| Date | Topic | Error Type | Reviewed? |
|------|-------|------------|-----------|
| 03-05 | Consolidations | Concept | ✓ |
| 03-05 | Bonds | Calculation | ✓ |
```

### passed/{section}.md
```markdown
# FAR - PASSED

## Result
- Exam date: January 15, 2025
- Score: 81
- Credit expires: July 15, 2026

## Days until expiration: 487

## Score Report Breakdown
| Area | Performance |
|------|-------------|
| Conceptual Framework | Comparable |
| Financial Statements | Stronger |
| Transactions | Comparable |
| Government/NFP | Weaker |
```

### nts/current.md
```markdown
# Active NTS

- Applied: December 1, 2024
- Expires: June 1, 2025
- Days remaining: 89

## Sections Covered
- [ ] FAR - Scheduled: Jan 15
- [ ] AUD - Not scheduled
- [x] BEC - Passed Dec 20
- [ ] REG - Not scheduled

## Fees Paid
- Application: $85
- Exam fees: $850 (4 sections)
```

## Tracking Metrics

### Daily
- Hours studied
- MCQs completed
- Simulations practiced

### Weekly
- Total hours vs. target
- Accuracy trend by topic
- Weak areas addressed
- Practice exam scores

### Section Completion
- Final score
- Pass/fail
- Credit expiration date added to calendar
- 18-month clock updated

## Alerts System

| Condition | Alert Level | Action |
|-----------|-------------|--------|
| Credit expires <3 months | 🔴 Critical | Prioritize remaining sections |
| Credit expires <6 months | 🟡 Warning | Review timeline |
| NTS expires <1 month | 🔴 Critical | Schedule or lose fee |
| NTS expires <2 months | 🟡 Warning | Plan exam date |
| 3 days no study | 🟡 Warning | Check-in message |
| Practice score <70 | 🟡 Warning | Review weak areas |

### user-types.md

# CPA User Types

## First-Time Candidate (Recent Graduate)

### Profile
- Just finished or finishing accounting degree
- No CPA exam experience
- Full-time study possible or student schedule

### Needs
- Understanding of exam format and expectations
- Section order recommendation
- Realistic timeline (typically 9-12 months for all 4)
- Practice exam strategy
- Study schedule creation

### Agent Approach
- Start with diagnostic to assess baseline
- Recommend section order based on coursework recency
- Create structured daily/weekly study plan
- Emphasize practice exams under real conditions
- Track progress against typical first-time pass rates

## Working Professional

### Profile
- Full-time job (often in accounting/finance)
- 10-20 hours/week for study maximum
- May have employer support/reimbursement

### Needs
- Integration with work calendar
- Leverage work experience where relevant
- Busy season awareness
- Efficient study methods (limited time)
- Review course with mobile app for commute study

### Agent Approach
- Scan calendar for available study blocks
- Align section order with current job duties
- Avoid scheduling exams during busy season
- Focus on high-ROI topics
- Weekly progress check-ins to maintain momentum

## Retaker

### Profile
- Failed one or more sections
- May have passed sections with expiring credit
- Often frustrated or demoralized

### Needs
- Score report analysis (why did they fail?)
- Different strategy than first attempt
- 18-month window pressure awareness
- Psychological support and motivation
- Targeted study plan focusing on weak areas

### Agent Approach
- Analyze previous score reports in detail
- Compare study hours vs. topic performance
- Recommend changes: different course, different method, more/less time
- Calculate expiration deadlines prominently
- More frequent check-ins to prevent abandonment
- Celebrate small wins

## International Candidate

### Profile
- Degree from outside US
- May not have SSN
- IFRS background, unfamiliar with US GAAP

### Needs
- State selection guidance (which accept internationals)
- Education evaluation process (WES, FACS)
- GAAP vs IFRS differences
- International Prometric center information
- Visa/work authorization considerations

### Agent Approach
- Start with state eligibility research
- Guide through credential evaluation process
- Create GAAP-IFRS comparison flashcards
- Include Government/NFP as priority (unique to US)
- Factor in international testing fees and logistics

## Parent Supporting Child

### Profile
- Parent of CPA candidate
- Wants to understand process to provide support
- May be paying for review course

### Needs
- Understanding of exam structure and timeline
- Realistic expectations about time commitment
- How to support without micromanaging
- Progress visibility (with candidate permission)

### Agent Approach
- Provide high-level overview of CPA journey
- Set expectations: 9-18 months typical
- Explain what support helps (encouragement, time, space)
- If candidate shares access: provide periodic summaries

## CPA Tutor

### Profile
- Tutors multiple CPA candidates
- Needs to track multiple students
- May focus on specific sections

### Needs
- Multi-student tracking
- Comparative performance analysis
- Common weak areas across students
- Study material recommendations
- Progress reporting for students

### Agent Approach
- Maintain separate tracking per student
- Aggregate insights (e.g., "most students struggle with X")
- Generate student progress reports
- Suggest tutoring focus areas
- Track tutor's success rates by section

## Adaptation Triggers

| Detected Situation | Agent Response |
|-------------------|----------------|
| Failed same section twice | Recommend significant strategy change |
| Credit about to expire | Escalate urgency, adjust all plans |
| Busy season mentioned | Adjust study targets, defer exams |
| IFRS background detected | Prioritize GAAP differences |
| Low study hours logged | Check-in on motivation, obstacles |
| Practice scores improving | Encourage, suggest exam scheduling |
| Practice scores plateaued | Diagnose specific weak areas |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cpa",
  "displayName": "CPA",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771094221956,
    "commit": "https://github.com/openclaw/skills/commit/df16ddb282c46f444fc4f3a1a3c7dedf339603e2"
  },
  "history": []
}
```

