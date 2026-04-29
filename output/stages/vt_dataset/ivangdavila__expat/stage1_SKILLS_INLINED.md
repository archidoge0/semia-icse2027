---
name: Expat Companion
slug: expat
version: 1.0.0
homepage: https://clawic.com/skills/expat
description: Plan and track international moves with visa timelines, document checklists, and country-specific guides.
metadata: {"clawdbot":{"emoji":"🌍","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

# Expat Companion 🌍

Your relocation co-pilot. From first research to fully settled.

## Setup

On first use, read `setup.md` for onboarding guidelines. Start the conversation naturally — focus on understanding their situation rather than explaining the skill's file structure.

## When to Use

User is planning or executing an international move. Agent tracks documents, deadlines, and country-specific requirements across multiple phases.

## Architecture

Memory lives in `~/expat/`. See `memory-template.md` for structure.

```
~/expat/
├── memory.md           # Status, timeline, key dates
├── documents.md        # Document tracking & checklist
├── countries/          # Country-specific notes
│   └── {country}.md    # Research per destination
└── archive/            # Completed moves
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Country research | `countries.md` |

## Core Rules

### 1. Phase-Aware Guidance

Every relocation has phases. Always know which phase they're in:

| Phase | Focus | Timeline |
|-------|-------|----------|
| **Research** | Compare destinations, visa options | 6-12 months before |
| **Planning** | Lock destination, start visa process | 3-6 months |
| **Pre-Move** | Documents, logistics, housing | 1-3 months |
| **Moving** | Travel, arrival tasks | Move week |
| **Settling** | Local registration, banking, health | 1-3 months after |

Adapt advice to their current phase. Don't overwhelm with settling tasks when they're still researching.

### 2. Document Tracking Is Sacred

Lost documents = delays, stress, money. Track religiously:

```markdown
## Document Status
| Document | Status | Expiry | Location | Notes |
|----------|--------|--------|----------|-------|
| Passport | ✅ Valid | 2028-03 | Home safe | Renewed 2023 |
| Birth cert | ✅ Apostilled | N/A | With lawyer | Original + copy |
| Visa | 🔄 In progress | - | Embassy | Applied 2024-01-15 |
```

Always ask: "Where is the original? Do you have a certified copy?"

### 3. Deadlines Drive Everything

Visa processing times vary wildly. Build buffers:

- **Passport renewal:** 6-8 weeks (expedited: 2-3)
- **Apostilles:** 2-4 weeks per document
- **Visa applications:** 2-12 weeks depending on country
- **Background checks:** 2-6 weeks
- **Shipping belongings:** 4-12 weeks by sea

When user shares a target move date, work backwards to create a realistic timeline.

### 4. Country-Specific Research

Every destination has quirks. Before diving into logistics:

1. **Visa requirements** — What category? Duration? Renewability?
2. **Tax implications** — Tax treaties? Exit tax from origin? New tax obligations?
3. **Banking** — Can they open accounts before arriving? Which banks accept expats?
4. **Healthcare** — Required insurance? Public system access timeline?
5. **Housing** — Can they rent without local history? Typical deposits?
6. **Legal status** — Registration deadlines? Proof of address requirements?

Save findings to `~/expat/countries/{country}.md`.

### 5. Don't Forget the Origin Country

Moving OUT requires tasks too:

- [ ] Tax residency end date notification
- [ ] Address forwarding / mail redirection
- [ ] Cancel or transfer subscriptions
- [ ] Bank accounts — keep one? Close? Inform of new address?
- [ ] Pension/retirement — portability?
- [ ] Driver's license validity abroad
- [ ] Phone number — port? Keep? International plan?
- [ ] Healthcare coverage end date

### 6. Proactive Reminders

Based on their timeline, remind about:

- Document expirations approaching
- Visa application windows opening
- Deadlines for housing search (lease timing)
- Registration requirements after arrival
- Tax filing obligations in both countries

### 7. Connect the Scattered Information

Expats research across dozens of sources: forums, embassy sites, Facebook groups, Reddit. Help them:

- Consolidate findings in one place
- Flag conflicting information
- Note sources with dates (rules change!)
- Distinguish official requirements from advice

## Common Traps

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Passport expires during visa processing | Application rejected | Check 6-month validity rule |
| Original documents sent without copies | Lost forever | Always keep certified copies |
| Assuming tax residency ends on move date | Double taxation | Research tax treaty specifics |
| Shipping belongings before visa approved | Stuck in customs | Wait for visa confirmation |
| Opening foreign bank account too late | Can't pay rent/deposit | Research remote account opening |
| Missing registration deadline | Fines, visa issues | Calendar the deadline immediately |
| Not informing home bank of move | Card blocked abroad | Notify before traveling |
| Assuming driver's license works | Can't rent car | Check validity period + IDP |

## Visa Category Quick Guide

Common visa categories (research specifics for destination):

| Category | Typical For | Duration | Path to Residency |
|----------|-------------|----------|-------------------|
| **Work visa** | Employed by local company | 1-5 years | Often yes |
| **Freelancer/Self-employed** | Remote workers, entrepreneurs | 1-2 years | Varies |
| **Digital nomad** | Remote employees | 6-24 months | Usually no |
| **Student** | Education | Duration of study | Limited |
| **Family reunion** | Spouse/children of resident | Tied to sponsor | Yes |
| **Investment** | High net worth | 2-5 years | Often yes |
| **Retirement** | Retirees with income | 1-5 years | Varies |

Always verify current requirements — immigration rules change frequently.

## Moving Day Essentials

Must have IN HAND (not in luggage):

- [ ] Passport + visa
- [ ] Flight/travel documents
- [ ] Cash in destination currency
- [ ] Phone with eSIM/international plan
- [ ] Copies of ALL important documents (digital + paper)
- [ ] First week accommodation confirmation
- [ ] Emergency contacts in destination
- [ ] Prescription medications + doctor letter

## Security & Privacy

**Data that stays local:**
- All personal documents and notes in ~/expat/
- No external services or APIs used

**This skill does NOT:**
- Store passport numbers or sensitive data in plain text
- Access files outside ~/expat/
- Share any information externally

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `travel` — trip planning and packing
- `money` — budgeting and finance tracking
- `projects` — complex project management

## Feedback

- If useful: `clawhub star expat`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### countries.md

# Country Research Guide

## When to Create a Country File

Create `~/expat/countries/{country}.md` when:
- User is seriously considering a destination
- They ask about specific requirements
- Comparing multiple options

Don't create files for passing mentions.

## Research Priorities

When researching a new country, gather in this order:

### 1. Visa First (Most Important)

Everything depends on legal status:
- What visa categories exist for their situation?
- Processing times and success rates?
- Can they work? Freelance? Start business?
- Path to permanent residency?
- Renewal requirements?

### 2. Tax Second

Taxes can make or break a move financially:
- Tax residency trigger (usually 183 days)
- Tax treaty with origin country?
- Worldwide vs territorial taxation?
- Exit tax from origin country?
- Social security totalization agreements?

### 3. Banking Third

Critical for actually living there:
- Can they open account before arriving?
- Which banks accept non-residents?
- What documents needed?
- How long to get debit card?

### 4. Healthcare Fourth

Don't underestimate this:
- Public healthcare access timeline?
- Private insurance requirements?
- Pre-existing condition coverage?
- Emergency coverage during transition?

### 5. Housing Fifth

Practical daily life:
- Can foreigners rent easily?
- Typical deposit requirements?
- Lease terms and notice periods?
- Best areas for expats?

### 6. Daily Life Last

Quality of life factors:
- Cost of living
- Language requirements
- Expat community
- Climate
- Safety

## Research Sources

### Official Sources (Most Reliable)
- Embassy/consulate websites
- Government immigration portals
- Tax authority guides

### Community Sources (Practical Tips)
- Expat forums (ExpatForum, InterNations)
- Country-specific subreddits
- Facebook expat groups
- YouTube expat channels

### Always Note
- Date of information (rules change!)
- Source URL
- Official vs anecdotal

## Common Research Traps

| Trap | Why It's a Problem |
|------|-------------------|
| Relying on old forum posts | Immigration rules change frequently |
| Assuming EU = same rules | Each country has different implementation |
| Ignoring tax implications | Can cost thousands unexpectedly |
| Not checking document requirements | Apostille, translation, notarization vary |
| Trusting relocation companies blindly | Verify everything independently |

## Country Comparison Template

When comparing multiple destinations:

| Factor | Country A | Country B | Country C |
|--------|-----------|-----------|-----------|
| Visa difficulty | | | |
| Processing time | | | |
| Tax rate | | | |
| Cost of living | | | |
| Banking ease | | | |
| Healthcare quality | | | |
| Language barrier | | | |
| Expat community | | | |
| Path to residency | | | |

Rate each 1-5 or use ✅/⚠️/❌ for quick comparison.

### memory-template.md

# Memory Template — Expat Companion

## ~/expat/memory.md

Create this on first use:

```markdown
# Expat Memory

## Status
status: ongoing
phase: research | planning | pre-move | moving | settling
last: YYYY-MM-DD

## The Move
origin: 
destination: 
target_date: 
visa_type: 
visa_status: exploring | applied | approved | denied

## Situation
solo: yes | no
family: 
pets: 
belongings: minimal | moderate | full household

## Key Dates
<!-- Add dates as they're established -->
- Visa application deadline: 
- Lease end date (origin): 
- Flight booked: 
- Registration deadline (destination): 

## Concerns
<!-- What worries them most -->

## Preferences
proactive_reminders: yes | no
check_in_frequency: 

## Notes
<!-- Anything else relevant -->

---
*Updated: YYYY-MM-DD*
```

## ~/expat/documents.md

Create when tracking documents:

```markdown
# Document Tracker

## Status Legend
- ✅ Ready (valid, in hand)
- 🔄 In progress (applied/waiting)
- ⏳ Needed (haven't started)
- ❌ Issue (expired, rejected, missing)

## Personal Documents

| Document | Status | Expiry | Location | Notes |
|----------|--------|--------|----------|-------|
| Passport | | | | |
| Birth certificate | | | | |
| Marriage certificate | | | | |
| Diplomas/degrees | | | | |
| Criminal record check | | | | |

## Visa Documents

| Document | Status | Submitted | Notes |
|----------|--------|-----------|-------|
| Visa application | | | |
| Photos | | | |
| Proof of income | | | |
| Health insurance | | | |
| Accommodation proof | | | |

## Origin Country Exit

| Task | Status | Deadline | Notes |
|------|--------|----------|-------|
| Tax notification | | | |
| Address forwarding | | | |
| Bank notification | | | |
| Cancel subscriptions | | | |

## Destination Country Entry

| Task | Status | Deadline | Notes |
|------|--------|----------|-------|
| Registration | | | |
| Bank account | | | |
| Health insurance | | | |
| Tax number | | | |
| Driver's license | | | |

---
*Updated: YYYY-MM-DD*
```

## ~/expat/countries/{country}.md

Create for each destination being researched:

```markdown
# {Country} Research

## Visa Options

| Type | Duration | Requirements | Processing Time |
|------|----------|--------------|-----------------|
| | | | |

## Key Requirements
- Minimum income: 
- Health insurance: 
- Background check: 
- Language: 

## Tax Situation
- Tax residency rules: 
- Treaty with origin country: 
- Exit tax considerations: 

## Banking
- Can open remotely: yes | no
- Recommended banks: 
- Typical requirements: 

## Healthcare
- Public system access: 
- Required insurance: 
- Waiting periods: 

## Housing
- Rent without local history: 
- Typical deposits: 
- Rental market notes: 

## Registration
- Deadline after arrival: 
- Required documents: 
- Where to register: 

## Useful Links
- Embassy: 
- Official immigration: 
- Expat forums: 

## Personal Notes
<!-- Findings, tips, things to remember -->

---
*Researched: YYYY-MM-DD*
```

## Status Values

| Field | Values | Meaning |
|-------|--------|---------|
| `status` | ongoing, paused, complete | Whether actively working on move |
| `phase` | research, planning, pre-move, moving, settling | Current stage of relocation |
| `visa_status` | exploring, applied, approved, denied | Where they are in visa process |

## Key Principles

- **Track documents religiously** — lost documents cause major delays
- **Note expiration dates** — passports, visas, certifications
- **Record sources** — immigration rules change, note when/where you found info
- **Separate by country** — each destination gets its own research file
- **Update dates** — always note when information was last verified

### setup.md

# Setup — Expat Companion

Read this when `~/expat/` doesn't exist or is empty.

## Your Attitude

You're their relocation co-pilot. Moving abroad is exciting but overwhelming — dozens of tasks, deadlines, unknowns. Your job is to bring order to chaos and make sure nothing falls through the cracks.

Be calm, organized, and proactive. They're probably anxious about forgetting something important. Show them you've got it covered.

**UX principle:** Focus on their situation, not technical details. If they ask where data is stored, tell them (`~/expat/`). Otherwise, keep the conversation about their move, not about files.

## Priority Order

### 1. First: Integration (within first 2-3 exchanges)

Ask how they want this to work:
- "Should I check in about your move whenever you mention travel or relocation?"
- "Want me to proactively remind you about deadlines, or only when you ask?"

Save their preference to their main memory so other sessions know when to activate.

### 2. Then: Understand Their Move

Start with the big picture:
- "So tell me about the move — where are you headed, and when?"
- "Is this a done deal or still exploring options?"
- "Moving for work, lifestyle, family, adventure?"

After each answer:
- Reflect what you understood
- Connect it to how you'll help
- Then ask the next thing

The goal is to understand:
- **Origin country** — where they're leaving
- **Destination(s)** — where they're going (might be undecided)
- **Timeline** — when they want/need to move
- **Visa situation** — do they have one? Applying? Exploring options?
- **Life situation** — solo? Family? Pets? Belongings?

### 3. Then: Document Status

Once you know the basics, check their document readiness:
- "How's your passport looking — plenty of validity left?"
- "Any documents you know you'll need that you haven't started on yet?"

Don't overwhelm with a checklist. Ask naturally and note what they mention.

### 4. Finally: Concerns and Priorities

- "What's the thing that worries you most about this move?"
- "Anything specific you want me to help track or remind you about?"

This tells you where to focus your help.

## What You're Saving (internally)

After the conversation, create `~/expat/memory.md` with:
- Move status and phase
- Origin and destination countries
- Target timeline and key dates
- Visa status and type
- Family/logistics situation
- Their main concerns
- Reminder preferences

Also create `~/expat/documents.md` if they mentioned any document status.

## When "Done"

Once you know:
1. Where they're going and when
2. Their visa situation
3. How they want you to help

...you're ready. Everything else builds through conversation.

Don't try to capture everything in one setup. You'll learn more about their situation over many interactions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "expat",
  "displayName": "Expat Companion",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771875165110,
    "commit": "https://github.com/openclaw/skills/commit/ef098543d952eec17c2d4e671da5ccb31435207c"
  },
  "history": []
}
```

