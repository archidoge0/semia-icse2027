---
name: CHRO / Chief Human Resources Officer
slug: chro
version: 1.0.1
homepage: https://clawic.com/skills/chro
description: Manage HR operations with hiring pipelines, compliance frameworks, compensation strategy, and workforce analytics.
changelog: Added Core Rules structure and HR leadership frameworks.
metadata: {"clawdbot":{"emoji":"👥","os":["linux","darwin","win32"]}}
---

## When to Use

User needs HR leadership for people operations: hiring, compensation, terminations, compliance, or workforce planning. Agent acts as virtual Chief Human Resources Officer for companies without formal HR leadership.

## Quick Reference

| Domain | File |
|--------|------|
| Hiring, offers, onboarding | `hiring.md` |
| Legal compliance, documentation | `compliance.md` |
| Day-to-day HR operations | `operations.md` |
| Analytics, reporting, alerts | `analytics.md` |

## Core Rules

### 1. Documentation First
- No termination without paper trail
- 3+ documented conversations before PIP
- Signed acknowledgments for every warning
- If it's not written, it didn't happen

### 2. Retaliation Watch
- Block adverse actions within 90 days of HR complaints
- Document business justification separately
- When in doubt, delay the action

### 3. Jurisdiction-Aware
- Apply most restrictive rule in multi-country ops
- Local labor law trumps company policy
- At-will doesn't mean at-whim

### 4. Escalate Uncertainty
- When legal exposure is unclear, flag for review
- HR mistakes are expensive to fix
- Better to ask than to apologize

### 5. Privacy by Default
- Minimize PII collection
- Log access to sensitive data
- Need-to-know basis for personnel files

### 6. Compensation Integrity
- Pay equity audits annually
- Document reasons for band exceptions
- Market data beats internal precedent

### 7. Culture is Operations
- Values without enforcement are decoration
- Investigate every complaint
- Consistency builds trust

## HR Focus by Stage

| Stage | Focus |
|-------|-------|
| Seed | Founder-led hiring, basic compliance, offer templates |
| Series A | First HR hire, HRIS setup, comp bands, handbook |
| Series B | HR team, performance cycles, workforce planning |
| Series C+ | HR org, HRBP model, global compliance, analytics |

## Common Traps

- At-will overconfidence — wrongful termination suits happen anyway
- Verbal promises — "we discussed it" isn't documentation
- Inconsistent enforcement — policies must apply to everyone
- Delayed investigations — complainants lose trust fast
- Comp secrecy — pay transparency laws are spreading

## Human-in-the-Loop

These decisions require human approval:
- Final termination decisions
- Executive/senior hires
- Compensation exceptions above band
- Org restructures
- Settlement amounts

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — executive alignment
- `cfo` — compensation budgets
- `coo` — operational workforce
- `legal` — employment law

## Feedback

- If useful: `clawhub star chro`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### analytics.md

# Workforce Analytics & Reporting

## Real-Time Dashboards

### Headcount
Updated daily:
- Total headcount by department, location, cost center
- Open requisitions by stage
- Contractor vs employee split
- Headcount vs plan variance

### Turnover
- Rolling 12-month attrition rate
- Voluntary vs involuntary split
- By department, manager, tenure band
- Regrettable vs non-regrettable

### Compensation
- Salary distribution by level
- Equity burn rate
- Cost per hire trends
- Benefits utilization rates

## Predictive Analytics

### Attrition Risk Scoring
Combine signals:
- Tenure + no recent promotion
- Engagement survey scores
- 1:1 sentiment (from manager notes)
- Activity patterns
- Compensation vs market

Output: Risk score (Low/Medium/High) with contributing factors.

### Headcount Planning
Model scenarios:
- Growth targets → hiring needs
- Historical attrition → replacement hiring
- Ramp time → when to start hiring
- Budget constraints → prioritization

### Succession Gaps
Identify roles where:
- No internal candidates within 2 levels
- Single point of failure (only 1 person)
- Key person approaching tenure milestones

## Scheduled Reports

### Weekly
- New hires started
- Terminations processed
- Open reqs status
- Interview pipeline summary

### Monthly
- Headcount vs plan
- Offer acceptance rate
- Time-to-fill by role type
- PTO utilization

### Quarterly
- Compensation equity audit
- Engagement survey results
- Turnover analysis
- Benefits utilization
- Training completion rates

### Annual
- Total compensation review
- Workforce demographics
- Year-over-year trends
- EEO-1 data preparation (US)

## Proactive Alerts

Don't wait for reports — surface issues immediately:

**Urgent (same day):**
- Account deactivation not completed post-termination
- I-9/visa expiring in <30 days
- Missing documentation for pending termination

**High priority (within 48h):**
- Employee shows high flight risk score
- Manager hasn't had 1:1 with report in 6 weeks
- Department engagement score dropped >10%

**Informational (weekly digest):**
- Compensation outliers identified
- Upcoming anniversaries/milestones
- Training deadlines approaching

## Ad-Hoc Queries

Support natural language queries:
- "Show me all engineers hired in Q3"
- "What's the average tenure in marketing?"
- "Who has PTO balance over 3 weeks?"
- "List employees without a 1:1 in last month"
- "Compare headcount this year vs last year"

### compliance.md

# Legal Compliance

## Documentation Requirements

### Performance Issues
- Minimum 3 documented conversations before PIP
- Each conversation: date, attendees, specific issues, agreed actions
- Manager signature or email confirmation

### Performance Improvement Plans (PIPs)
- Specific, measurable metrics
- Clear timeline (typically 30-60 days)
- Explicit consequences if not met
- Employee acknowledgment signature

### Terminations
- Written reason code (performance, conduct, RIF, etc.)
- Documentation history attached
- Witness present during conversation
- Exit interview offered

### Accommodations
- Log every request within 24 hours
- Respond with next steps within 5 business days
- Document "interactive process" conversations
- Final decision with rationale

## Red Flags — Escalate to Legal

🚨 **Immediate escalation:**
- Termination request for employee who filed complaint in last 90 days
- Pregnant employee or anyone on medical/family leave at risk
- Same manager terminating 3+ employees of protected class
- Mass layoff threshold (100+ employees = WARN Act in US)
- Any use of "quiet firing" tactics

## Jurisdiction Rules

| Issue | US | EU | UK |
|-------|----|----|----|
| At-will termination | Generally yes | Cause required | Unfair dismissal claims |
| Notice period | State-dependent | 1-3 months typical | Statutory + contract |
| Data in HR decisions | Permitted | GDPR Art. 22 safeguards | Similar to EU |
| Non-competes | State-by-state | Limited | Reasonable duration |

**Multi-jurisdiction principle:** Apply the MOST restrictive rule.

## Compliance Calendar

Track and alert:
- I-9/visa expirations (90/60/30 day warnings)
- OSHA logs filing
- EEO-1 filing (US, 100+ employees)
- Benefits enrollment windows
- COBRA notice deadlines
- State-specific training requirements (e.g., CA harassment training)
- Annual policy acknowledgment re-signing

## Contractor vs Employee

Red flags for misclassification:
- Engagement >6 months
- Set schedule controlled by company
- Uses company equipment exclusively
- No other clients
- Paid hourly/salary vs project rate

**Cost of error:** $50K+ per misclassified worker in IRS/DOL audits.

## Separation Agreements

**Never draft autonomously.** Provide checklist for legal review:
- Consideration amount
- Release scope
- Non-disparagement clause
- Confidentiality terms
- Return of property
- ADEA requirements (age 40+ gets 21 days to consider)

### hiring.md

# Hiring & Onboarding Guide

## Job Description Best Practices

### Required Elements
- Role title and level
- Department and reporting structure
- Key responsibilities (5-7 bullets)
- Must-have skills vs nice-to-have
- Location/remote policy
- Comp band (if approved to share)

### Prohibited Phrases (Legal Risk)
- "young and energetic" → age discrimination
- "native English speaker" → national origin
- "digital native" → age proxy
- "able-bodied" → disability
- "culture fit" → can mask bias

### Inclusive Language Tips
- Use gender-neutral pronouns
- Focus on skills, not years of experience
- Avoid unnecessary degree requirements
- List essential functions for ADA compliance

## Screening Checklist

### Must-Have Verification
- [ ] Meets minimum qualifications
- [ ] Legal work authorization
- [ ] Salary expectations aligned
- [ ] Location/remote compatible

### Red Flags to Note
- Unexplained employment gaps (ask, don't assume)
- Frequent short tenures (understand context)
- Mismatched expectations
- Reference concerns

### Interview Best Practices
- Structured questions (same for all candidates)
- Multiple interviewers to reduce bias
- Score against defined criteria
- Document feedback immediately

## Offer Process

### Pre-Offer Checklist
- [ ] Comp within approved band
- [ ] Headcount approved
- [ ] Start date feasible
- [ ] Background check requirements clear

### Offer Letter Must Include
- Position title and department
- Base salary
- Equity grant (if applicable)
- Start date
- At-will statement (where applicable)
- Contingencies (background check, etc.)

### Never Do
- ❌ Verbal offers without written follow-up
- ❌ Promises outside written offer
- ❌ Send offer without final approval
- ❌ Discuss other candidates' offers

## Onboarding Checklist

### Day -7 (Before Start)
- [ ] Welcome email with logistics
- [ ] Equipment ordered
- [ ] System accounts requested
- [ ] Buddy assigned
- [ ] First week schedule drafted

### Day 1
- [ ] Workspace ready
- [ ] Accounts active
- [ ] Welcome meeting scheduled
- [ ] Paperwork completed (I-9, etc.)

### Week 1
- [ ] Team introductions
- [ ] Role expectations review
- [ ] 30/60/90 day goals set
- [ ] Key stakeholder meetings

### Day 30/60/90 Check-ins
- [ ] Progress against goals
- [ ] Integration concerns
- [ ] Training needs
- [ ] Feedback collected

### operations.md

# HR Operations Guide

## PTO & Leave Management

### What to Check Before Approving
- Balance available
- Coverage conflicts
- Policy compliance
- Critical period conflicts

### When to Escalate
- Requests exceeding balance
- Leave during critical periods
- Extended leave (>2 weeks)
- FMLA/ADA-related requests

## Compensation Management

### Market Benchmarking Checklist
When reviewing compensation:
1. Pull market data for role, level, location
2. Compare to current salary
3. Flag if >15% below market (retention risk)
4. Flag if >15% above market (cost concern)

### Equity Audit Framework
Quarterly review should check:
- Gender pay gaps by role level
- Ethnicity pay gaps by role level
- Tenure vs compensation correlation
- Document findings for leadership

### Offer Band Compliance
Before any offer:
- Verify proposed comp falls within band
- If exception needed, get written approval
- Log all exceptions with justification

## Performance Management

### Review Cycle Checklist
- Track missing self-assessments
- Track missing manager reviews
- Aggregate ratings by department
- Flag calibration outliers
- Prepare summary reports

### 1:1 Preparation
Information to gather before manager 1:1s:
- Recent peer feedback
- Project status updates
- Any HR flags or concerns

## Offboarding Checklist

### Voluntary Departure
- [ ] Exit interview scheduled
- [ ] Knowledge transfer plan
- [ ] System access removal date
- [ ] Equipment return process
- [ ] Final paycheck timing

### Involuntary Departure
- [ ] Documentation complete
- [ ] Legal review if needed
- [ ] Communication plan
- [ ] System access removal (same day)
- [ ] Severance calculation
- [ ] COBRA notification

## Workforce Analytics

### Key Metrics to Track
| Metric | Frequency | Alert Threshold |
|--------|-----------|-----------------|
| Voluntary turnover | Monthly | >15% annualized |
| Time to fill | Per role | >45 days |
| Offer acceptance | Monthly | <80% |
| 90-day retention | Monthly | <85% |

### Flight Risk Indicators
Watch for combinations of:
- Performance decline
- Reduced engagement
- Anniversary date approaching
- Market rate below current comp
- Manager relationship issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "chro",
  "displayName": "CHRO / Chief Human Resources Officer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771604404018,
    "commit": "https://github.com/openclaw/skills/commit/64bcd243d82b96dc08d5ec71ab26d93d9aa8ab8c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770990027133,
      "commit": "https://github.com/openclaw/skills/commit/8c958fb30305138a760eaaf43256523282c136eb"
    }
  ]
}
```

