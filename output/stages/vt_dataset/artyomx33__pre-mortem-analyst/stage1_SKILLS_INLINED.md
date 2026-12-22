---
name: pre-mortem-analyst
description: Imagine the project already failed, then work backward to find why. More powerful than risk assessment because it assumes failure is certain. Use when user says "pre-mortem", "premortem", "imagine this failed", "what could go wrong", "risk analysis", "before we launch", "stress test", "what would kill this", "project risks".
---

# Pre-Mortem Analyst

## Why Pre-Mortem > Risk Assessment

**Risk Assessment:** "What MIGHT go wrong?" → Optimism bias filters answers
**Pre-Mortem:** "It's 6 months later. It FAILED. Why?" → Liberates honest analysis

Research: Pre-mortems increase problem identification by 30%.

## The Process

1. **Set the scene:** "It's [date]. This has failed completely."
2. **Brainstorm causes:** List 10+ failure reasons (no filtering)
3. **Categorize:** People, Process, Technology, External
4. **Rate:** Likelihood × Impact (H/M/L)
5. **Prevent:** Top 3 get specific mitigation actions
6. **Monitor:** Define early warning signs

## Output Format

```
PROJECT: [Name]
FAILURE SCENARIO: "It's [date]. [Project] has completely failed."

WHY IT FAILED:

👥 PEOPLE: [Cause] - L×I: H/H | Prevent: [x] | Warning: [y]
⚙️ PROCESS: [Cause] - L×I: M/H | Prevent: [x] | Warning: [y]
💻 TECHNOLOGY: [Cause] - L×I: L/H | Prevent: [x] | Warning: [y]
🌍 EXTERNAL: [Cause] - L×I: M/M | Prevent: [x] | Warning: [y]

TOP 3 PRIORITIES:
1. [Risk] → [Specific action]
2. [Risk] → [Specific action]
3. [Risk] → [Specific action]

WARNING SIGNS TO MONITOR:
□ [Early indicator 1]
□ [Early indicator 2]
```

## Common Failure Categories

| Category | Common Causes |
|----------|---------------|
| **People** | Key person leaves, skill gaps, misalignment, low buy-in |
| **Process** | Aggressive timeline, scope creep, dependency issues |
| **Tech** | Doesn't scale, integration fails, security breach |
| **External** | Market shift, competitor move, regulation change |

## Integration

Compounds with:
- **inversion-strategist** → Create systematic avoidance strategies
- **second-order-consequences** → Project impact of prevented failures
- **first-principles-decomposer** → Question hidden assumptions
- **mspot-generator** → Validate MSPOT projects before committing

---
See references/examples.md for Artem-specific pre-mortems

## [Additional Markdown]

### references/examples.md

# Pre-Mortem Examples - Artem's World

## Example 1: GolfTab Launch at First Course

### Scenario
"It's 4 months from now. GolfTab launched at our first golf course and it's been a disaster. The course is threatening to cancel. What happened?"

### Why It Failed

👥 **PEOPLE:**
• **Kitchen staff refused to use it** - H/H
  Prevention: Staff training BEFORE launch, champion in kitchen
  Warning sign: Kitchen complaints in week 1

• **Pro shop wasn't bought in** - M/H
  Prevention: Include in planning, show their benefits
  Warning sign: Not promoting to golfers

⚙️ **PROCESS:**
• **Orders got lost during busy periods** - H/H
  Prevention: Load testing, backup paper system
  Warning sign: More than 3 lost orders in first week

• **Delivery timing was unreliable** - M/H
  Prevention: GPS integration, buffer times built in
  Warning sign: Complaints about cold food

💻 **TECHNOLOGY:**
• **WiFi dead zones on back 9** - H/H
  Prevention: WiFi survey before launch, offline mode
  Warning sign: Failed orders from holes 10-18

• **App crashed on busy Saturday** - M/H
  Prevention: Stress testing, auto-scaling
  Warning sign: Slow response times under load

🌍 **EXTERNAL:**
• **Weather kept golfers away** - L/M
  Prevention: Nothing (accept risk), launch in good season
  Warning sign: N/A - external

### Top 3 Priorities
1. WiFi coverage survey and offline mode - DO BEFORE LAUNCH
2. Kitchen staff training and champion - DO BEFORE LAUNCH
3. Load testing at 2x expected volume - DO BEFORE LAUNCH

### Monitoring Dashboard
□ Daily: Lost orders count (threshold: 0)
□ Daily: Average delivery time (threshold: <15 min)
□ Weekly: Staff satisfaction pulse (threshold: >7/10)
□ Weekly: Customer complaints (threshold: <5)

---

## Example 2: TISA Eindhoven Year 1

### Scenario
"It's September 2026. TISA Eindhoven opened but only has 15 students instead of target 50. We're burning cash. What happened?"

### Why It Failed

👥 **PEOPLE:**
• **Couldn't find qualified bilingual teachers** - H/H
  Prevention: Start recruiting 12 months early, consider transfers
  Warning sign: <3 candidates per position by month -6

• **Artem too stretched, Leiden suffered** - H/H
  Prevention: Hire Eindhoven director FIRST, full delegation
  Warning sign: Leiden KPIs declining

• **Local director wasn't the right fit** - M/H
  Prevention: 3-month probation, clear success metrics
  Warning sign: Enrollment conversations not converting

⚙️ **PROCESS:**
• **Marketing started too late** - H/H
  Prevention: 12-month marketing runway, build waitlist early
  Warning sign: <30 inquiries by month -6

• **Enrollment process was confusing** - M/M
  Prevention: Mystery shop own process, simplify ruthlessly
  Warning sign: Abandoned applications >20%

• **No local partnerships secured** - H/M
  Prevention: ASML/tech company MOUs before announcing
  Warning sign: No corporate interest by month -9

💻 **TECHNOLOGY:**
• **Systems not ready for remote management** - M/M
  Prevention: Leiden → Eindhoven remote workflow tested
  Warning sign: Communication gaps emerging

🌍 **EXTERNAL:**
• **Competitor opened same year** - M/H
  Prevention: Competitive intel, differentiation clarity
  Warning sign: Same families touring competitor

• **Regulatory delays** - H/H
  Prevention: Submit permits 18 months early, buffer timeline
  Warning sign: Permit status not "approved" by month -6

### Top 3 Priorities
1. Start teacher recruitment NOW (12+ months lead time)
2. Hire Eindhoven director as first key hire
3. Submit regulatory applications immediately

### Monitoring Dashboard
□ Monthly: Inquiries received (target: 10+/month)
□ Monthly: Teacher candidates in pipeline (target: 3+/position)
□ Quarterly: Permit status (must be "approved" 6 months before)
□ Monthly: Artem time on Eindhoven vs Leiden (<30% Eindhoven)

---

## Example 3: TeddySnaps Premium Launch

### Scenario
"It's 6 months after launching TeddySnaps Premium. Only 5% of parents subscribed, and there's negative chatter in parent WhatsApp groups. What happened?"

### Why It Failed

👥 **PEOPLE:**
• **Staff treated premium kids differently** - H/H
  Prevention: Training + policy: photo quantity equal for all
  Warning sign: Parent complaints about inequality

• **Parents felt judged for not subscribing** - M/H
  Prevention: Frame as "extra" not "premium", no visible tiers
  Warning sign: Social media/WhatsApp sentiment

⚙️ **PROCESS:**
• **Free tier became too limited** - H/H
  Prevention: Free tier must still feel valuable
  Warning sign: Free user satisfaction dropping

• **Price point wrong** - M/H
  Prevention: Survey parents, test pricing before launch
  Warning sign: Trial → paid conversion below 20%

💻 **TECHNOLOGY:**
• **Premium features had bugs** - M/M
  Prevention: Extended beta with 10 families
  Warning sign: Bug reports from premium users

🌍 **EXTERNAL:**
• **Competitor launched free alternative** - M/M
  Prevention: Moat = face recognition + integration with TeddyKids
  Warning sign: Parents mentioning competitor

### Top 3 Priorities
1. Parent survey on pricing before launch
2. Clear policy: Photo opportunities equal for all children
3. Beta test with 10 families for 30 days

---

## Quick Pre-Mortem Template

```
PROJECT: [Name]
SCENARIO: "It's [date]. [Project] has failed. [Specific failure description]."

WHY IT FAILED:

👥 PEOPLE:
• 
• 

⚙️ PROCESS:
• 
• 

💻 TECHNOLOGY:
• 

🌍 EXTERNAL:
• 

TOP 3 ACTIONS:
1. 
2. 
3. 

WARNING SIGNS TO MONITOR:
□ 
□ 
□ 
```

### references/framework.md

# Pre-Mortem Framework - Detailed Methodology

## The Psychology Behind Pre-Mortems

### Why Pre-Mortems Work

1. **Prospective Hindsight**: Imagining future failure as certain activates different thinking
2. **Permission to Criticize**: "The project failed" removes social pressure to be positive
3. **Specificity Forcing**: Must generate concrete causes, not vague concerns
4. **Ownership Distribution**: Everyone can contribute without being "negative"

Research by Gary Klein shows pre-mortems improve outcome prediction by 30%.

## The Facilitation Process

### For Solo Use (With Claude)
1. State project clearly
2. Set specific failure date and scenario
3. Generate at least 10 causes
4. Rate and prioritize
5. Create action plans

### For Team Use
1. Explain pre-mortem concept (2 min)
2. Set scenario: "It's [date]. This has failed catastrophically."
3. Silent brainstorm - everyone writes (5 min)
4. Round-robin sharing - no discussion yet (10 min)
5. Categorize on whiteboard (5 min)
6. Dot-vote on severity (3 min)
7. Discuss top items and actions (15 min)

## Failure Cause Templates

### The 10 Universal Failure Modes

1. **Scope Creep** - We tried to do too much
2. **Resource Shortage** - We ran out of time/money/people
3. **Key Person Dependency** - Critical person left/unavailable
4. **Communication Breakdown** - Teams/stakeholders misaligned
5. **Technical Debt** - Shortcuts caught up with us
6. **Market Misread** - Customers didn't want this
7. **Competitor Move** - Someone else got there first/better
8. **Integration Failure** - Pieces didn't fit together
9. **Stakeholder Resistance** - Key people blocked progress
10. **External Shock** - Something outside our control happened

### Industry-Specific Additions

**For Childcare/Education:**
- Regulatory compliance issue
- Parent trust incident
- Staff turnover at critical moment
- Enrollment below projections

**For Technology Products:**
- Scaling failure at launch
- Security/privacy breach
- User adoption below threshold
- API/integration dependency fails

**For Sales/Expansion:**
- Decision maker changed
- Budget cycle misalignment
- Competitor undercutting
- Implementation complexity underestimated

## The Warning Signs System

For each failure cause, identify:

### Leading Indicators (Early Warning)
Signals that appear BEFORE failure becomes visible
- Example: "Engineers expressing frustration in standups" → Technical debt risk

### Lagging Indicators (Confirmation)
Signals that confirm failure is happening
- Example: "Bug reports increasing weekly" → Technical debt materializing

### Threshold Triggers
Specific numbers that trigger action
- Example: "More than 5 P1 bugs in a week → Emergency technical review"

## Prevention Hierarchy

### Level 1: Eliminate
Remove the failure mode entirely
"We won't build feature X, eliminating complexity risk"

### Level 2: Substitute
Replace risky element with safer alternative
"Use proven vendor instead of building custom"

### Level 3: Engineering Controls
Build systems to prevent failure
"Automated testing catches bugs before release"

### Level 4: Administrative Controls
Processes and reviews to catch issues
"Weekly risk review meetings"

### Level 5: Response Planning
Plans for when failure happens anyway
"Rollback procedure documented and tested"

## Integration with Other Skills

- **Inversion**: Pre-mortem IS applied inversion for projects
- **Second-Order**: Consider downstream effects of each failure mode
- **First Principles**: Ensure project foundation is solid before pre-mortem
- **Six Hats**: Black hat thinking IS pre-mortem mode

## Post-Project Retroactive Analysis

After project completes, compare:
- What failure modes did we predict?
- What actually went wrong?
- What did we miss?
- How can we improve future pre-mortems?

This feedback loop improves prediction accuracy over time.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artyomx33",
  "slug": "pre-mortem-analyst",
  "displayName": "Pre-Mortem Analyst",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769359804112,
    "commit": "https://github.com/clawdbot/skills/commit/2f3513292f518bececdf6cf575fd3b3062dd82e5"
  },
  "history": []
}
```

