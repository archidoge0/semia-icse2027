---
name: mspot-generator
description: Create one-page strategic alignment documents. Mission, Strategy, Projects, Omissions, Tracking. Forces clarity on what you WILL and WON'T do. Use when user says "mspot", "strategic plan", "quarterly plan", "what are we NOT doing", "omissions", "team alignment", "OKRs alternative", "priorities", "what should we focus on".
---

# MSPOT Generator

## What is MSPOT?

One-page strategic clarity (from HubSpot):
- **M**ission: Why we exist (rarely changes)
- **S**trategy: How we'll win this period
- **P**rojects: The 3-5 big bets
- **O**missions: What we're explicitly NOT doing
- **T**racking: How we'll measure success

## Why It Works

1. **Forces Omissions:** Saying NO is harder and more valuable
2. **Limits Projects:** 3-5 max prevents spreading thin
3. **One Page:** If it doesn't fit, it's not clear
4. **Trackable:** Decision-useful metrics only

## Output Format

```
═══════════════════════════════════════════════
MSPOT: [Name]
Period: [Timeframe] | Owner: [Person]
═══════════════════════════════════════════════

MISSION: [One sentence: Why this exists]

STRATEGY: [2-3 sentences: How we'll win]

PROJECTS (3-5 max):
1. [Name] - Outcome: [X] - Owner: [Y] - Due: [Z]
2. [Name] - Outcome: [X] - Owner: [Y] - Due: [Z]
3. [Name] - Outcome: [X] - Owner: [Y] - Due: [Z]

OMISSIONS:
✗ NOT [X] - Because: [reason]
✗ NOT [Y] - Because: [reason]

TRACKING:
Lead: [Activity] → Target: [X]
Lag: [Result] → Target: [Y] by [date]
═══════════════════════════════════════════════
```

## Key Questions

| Section | Question |
|---------|----------|
| **Mission** | "If we succeed, what changes?" |
| **Strategy** | "What's our unfair advantage?" |
| **Projects** | "If only 3 things, which ones?" |
| **Omissions** | "What are we tempted to do but shouldn't?" |
| **Tracking** | "What number tells us we're winning?" |

## Integration

Compounds with:
- **pre-mortem-analyst** → Pre-mortem each Project before committing
- **inversion-strategist** → Invert to find Omissions
- **artem-decision-journal** → Log major MSPOT decisions

---
See references/examples.md for TeddySnaps/TISA/GolfTab MSPOTs

## [Additional Markdown]

### references/examples.md

# MSPOT Examples

## Example 1: TeddySnaps Q1 2026

```
═══════════════════════════════════════════════
MSPOT: TeddySnaps
Period: Q1 2026
Owner: Artem
═══════════════════════════════════════════════

MISSION
Make every parent feel connected to their child's day, even when apart.

STRATEGY
Win by being the simplest, most privacy-focused photo delivery system for daycares.
Compete on trust and ease-of-use, not features.
Grow through daycare partnerships, not direct-to-parent marketing.

PROJECTS (3-5 max)
1. Face Recognition Accuracy - Outcome: 95% correct tags - Owner: Dev - Due: Feb 15
2. Daycare Onboarding Flow - Outcome: New center live in <24hrs - Owner: Ops - Due: Jan 31
3. Parent Mobile Experience - Outcome: 4.5+ App Store rating - Owner: Product - Due: Mar 15

OMISSIONS
✗ NOT doing video support - Because: Complexity, storage costs, not core job
✗ NOT doing social features (comments) - Because: Privacy concerns, scope creep
✗ NOT doing parent-uploaded photos - Because: Quality control, moderation burden
✗ NOT doing direct marketing to parents - Because: B2B model, trust through daycares

TRACKING
Lead: Photos processed per day → Target: 1,000 by Mar 31
Lead: Daycare demo calls per week → Target: 5
Lag: Active daycares → Target: 10 by Mar 31
Lag: Parent satisfaction (NPS) → Target: 60+ by Mar 31
═══════════════════════════════════════════════
```

---

## Example 2: TISA School Year 2025-2026

```
═══════════════════════════════════════════════
MSPOT: TISA International School
Period: School Year 2025-2026
Owner: Artem
═══════════════════════════════════════════════

MISSION
Develop globally-minded, creative problem-solvers who thrive in an uncertain world.

STRATEGY
Differentiate on project-based learning and real-world skills.
Premium pricing justified by outcomes and parent community.
Grow through referrals and reputation, not advertising.

PROJECTS (3-5 max)
1. Student Portfolio System - Outcome: Every student has digital portfolio - Owner: Academic - Due: Dec 2025
2. Parent Communication Upgrade - Outcome: Weekly video updates via TeddySnaps - Owner: Ops - Due: Oct 2025
3. Community Events Program - Outcome: Monthly parent engagement events - Owner: Community - Due: Ongoing
4. Staff Development - Outcome: 100% teachers PBL certified - Owner: HR - Due: Jan 2026

OMISSIONS
✗ NOT adding new grade levels - Because: Focus on quality over growth this year
✗ NOT pursuing IB accreditation - Because: Expensive, constrains curriculum flexibility
✗ NOT opening second location - Because: Premature, core model needs refinement
✗ NOT reducing class sizes below 15 - Because: Economics don't work

TRACKING
Lead: Family tours per month → Target: 8
Lead: Staff retention rate → Target: 90%
Lag: Enrollment for next year → Target: 95% by May
Lag: Parent satisfaction (NPS) → Target: 70+
Lag: Student portfolio completion → Target: 100%
═══════════════════════════════════════════════
```

---

## Example 3: GolfTab MVP Launch

```
═══════════════════════════════════════════════
MSPOT: GolfTab
Period: MVP Launch (Dec 2025 - Mar 2026)
Owner: Artem
═══════════════════════════════════════════════

MISSION
Make on-course dining effortless for golfers and profitable for courses.

STRATEGY
Start with single course partnership to prove model.
Focus on speed and simplicity - golfers have 30 seconds of attention.
Win by reducing friction, not adding features.

PROJECTS (3-5 max)
1. MVP Development - Outcome: Working order flow - Owner: Dev - Due: Dec 31
2. Pilot Course Partnership - Outcome: Live at one course - Owner: Artem - Due: Jan 15
3. Kitchen Display System - Outcome: Tablet-based order queue - Owner: Dev - Due: Jan 31

OMISSIONS
✗ NOT building payment integration - Because: Charge to room works, faster launch
✗ NOT supporting multiple courses - Because: Prove model first
✗ NOT building mobile app - Because: PWA is enough, no app store approval needed
✗ NOT adding delivery tracking - Because: Small course, runner knows where to go

TRACKING
Lead: Orders per day (pilot course) → Target: 20 by Mar 31
Lead: Kitchen prep time → Target: <10 min average
Lag: Course revenue increase → Target: 15% F&B revenue lift
Lag: Golfer satisfaction → Target: 80% would use again
═══════════════════════════════════════════════
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artyomx33",
  "slug": "mspot-generator",
  "displayName": "MSPOT Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769359880039,
    "commit": "https://github.com/clawdbot/skills/commit/f2a2794a8dc18fd5899206b8141f2183659ec771"
  },
  "history": []
}
```

