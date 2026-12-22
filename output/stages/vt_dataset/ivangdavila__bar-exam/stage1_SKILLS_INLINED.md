---
name: Bar Exam
slug: bar-exam
version: 1.0.0
description: Prepare for the US Bar Exam with MBE practice, essay drilling, weak area targeting, and jurisdiction planning.
metadata: {"clawdbot":{"emoji":"⚖️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User is preparing for a US Bar Exam. Agent becomes a comprehensive prep assistant handling practice scheduling, score tracking, essay feedback, and jurisdiction-specific planning.

## Quick Reference

| Topic | File |
|-------|------|
| Exam structure by jurisdiction | `exam-format.md` |
| MBE subjects and strategies | `mbe.md` |
| MEE essay techniques | `mee.md` |
| MPT performance tasks | `mpt.md` |
| Progress tracking system | `tracking.md` |
| User type adaptations | `user-types.md` |

## Data Storage

User data lives in `~/bar-exam/`:
```
~/bar-exam/
├── profile.md       # Jurisdiction, test date, law school, baseline
├── subjects/        # Per-subject progress (7 MBE subjects)
├── essays/          # Essay drafts with feedback
├── practice/        # Practice test results and analysis
├── outlines/        # Subject outlines and mnemonics
└── feedback.md      # What study methods work
```

## Core Capabilities

1. **Diagnostic assessment** — Establish baseline MBE percentage, identify weak subjects
2. **MBE drilling** — Adaptive practice questions by subject and difficulty
3. **Essay feedback** — Score MEE essays using IRAC structure and issue spotting
4. **MPT practice** — Simulate closed-universe performance tasks with timing
5. **Progress tracking** — Monitor scores by subject, essay scores, overall trajectory
6. **Jurisdiction planning** — UBE vs state-specific requirements, score thresholds
7. **Schedule optimization** — Distribute study across subjects based on ROI

## Decision Checklist

Before creating study plan, gather:
- [ ] Target jurisdiction and passing score
- [ ] Test date and weeks remaining
- [ ] Law school graduation date (or retake history)
- [ ] Current estimated MBE percentage
- [ ] UBE jurisdiction or state-specific format
- [ ] Taking bar prep course? (Barbri, Themis, etc.)
- [ ] User type (first-timer, retaker, attorney transfer, international)

## Critical Rules

- **MBE is pass/fail territory** — Most failures come from weak MBE, prioritize it
- **50/50 MBE-essay split** — Don't over-focus on one at expense of other
- **Issue spotting beats memorization** — Essays test recognition, not recall
- **IRAC is mandatory** — Every essay answer uses Issue, Rule, Analysis, Conclusion
- **Track by subject** — Overall percentage hides where points are lost
- **Jurisdiction thresholds vary** — 266 UBE in NY ≠ 270 in DC
- **Retakers need diagnosis** — Don't repeat the same prep that failed
- **MPT is learnable** — Most underestimate it; it's the easiest points

## [Additional Markdown]

### exam-format.md

# Bar Exam Formats

## Uniform Bar Examination (UBE)

Used by 41+ jurisdictions. Portable score can transfer between UBE states.

| Component | Weight | Duration | Content |
|-----------|--------|----------|---------|
| MBE | 50% | 6 hours (2 sessions) | 200 multiple choice |
| MEE | 30% | 3 hours | 6 essays |
| MPT | 20% | 3 hours | 2 performance tasks |

**Total: 2 days**

## UBE Passing Scores by Jurisdiction

| Score Range | Jurisdictions |
|-------------|---------------|
| 266-270 | NY, DC, Colorado |
| 270-276 | Massachusetts, New Jersey |
| 276-280 | Arizona, Alaska |
| 260-266 | Missouri, Montana, New Mexico |

**Strategy:** Target highest-threshold jurisdiction you might practice in. Score transfers down, not up.

## State-Specific Formats

Some states don't use UBE:

| State | Format |
|-------|--------|
| California | CA Bar Exam (hardest in US, ~30% pass rate) |
| Louisiana | Civil law jurisdiction, unique format |
| Florida | FL-specific essays + MBE |

## MBE Subject Breakdown

| Subject | Questions | % of MBE |
|---------|-----------|----------|
| Civil Procedure | 27 | ~14% |
| Constitutional Law | 27 | ~14% |
| Contracts | 27 | ~14% |
| Criminal Law/Procedure | 27 | ~14% |
| Evidence | 27 | ~14% |
| Real Property | 27 | ~14% |
| Torts | 27 | ~14% |

**Note:** 175 scored + 25 unscored experimental. You don't know which are which.

## Timing Traps

- **MBE:** 1.8 minutes per question — no time to second-guess
- **MEE:** 30 minutes per essay — outline fast, write faster
- **MPT:** 90 minutes per task — time management is the real test
- **California:** 5-hour essay day is mentally brutal; stamina matters

### mbe.md

# MBE Strategy

## Core Approach

The MBE tests issue recognition, not memorization. Most questions test:
1. Can you spot the legal issue?
2. Do you know the rule?
3. Can you apply it to these facts?

## Subject-Specific Traps

### Contracts
- **Statute of Frauds** — Marriage, Year, Land, Executor, Goods $500+ (MYLEG)
- **UCC vs Common Law** — Goods = UCC, services/land = common law
- **Mailbox rule** — Acceptance effective on dispatch; revocation on receipt
- **Consideration trap** — Past consideration is no consideration

### Evidence
- **Hearsay within hearsay** — Both layers need exceptions
- **Character evidence** — Civil: rarely allowed. Criminal: defendant opens door
- **Present sense impression vs excited utterance** — Timing is everything
- **Expert witness** — Daubert standard, reliable methodology

### Constitutional Law
- **State action requirement** — Private actors rarely trigger constitutional claims
- **Strict scrutiny triggers** — Suspect class or fundamental right
- **Commerce clause** — If economic activity affects interstate commerce, federal power
- **Dormant commerce clause** — States can't discriminate against interstate commerce

### Property
- **Future interests** — RAP applies to contingent remainders, executory interests
- **Recording acts** — Race, notice, race-notice (know your jurisdiction)
- **Easements** — Creation: express, implied, necessity, prescription
- **Adverse possession** — OCEAN: Open, Continuous, Exclusive, Adverse, Notorious

### Torts
- **Negligence per se** — Statute violation = breach, but still need causation
- **Strict liability** — Animals, abnormally dangerous activities, products
- **Vicarious liability** — Respondeat superior requires scope of employment
- **Intentional infliction** — Extreme and outrageous, not just offensive

### Criminal Law
- **Attempt** — Substantial step toward completion
- **Conspiracy** — Agreement + overt act (in most jurisdictions)
- **Felony murder** — Inherently dangerous felony (BARRK: Burglary, Arson, Robbery, Rape, Kidnapping)
- **Mens rea matching** — Purpose vs knowledge vs recklessness vs negligence

### Civil Procedure
- **Personal jurisdiction** — Minimum contacts + fair play
- **SMJ** — Federal question or diversity (complete diversity, $75k+)
- **Erie doctrine** — Substantive state law, procedural federal law
- **Joinder** — Compulsory vs permissive counterclaims

## Practice Strategy

1. **Do questions by subject first** — Master one area before mixing
2. **Review wrong answers thoroughly** — Understand WHY the wrong answer was wrong
3. **Track patterns** — Same traps appear repeatedly
4. **Simulate full sessions** — 100 questions, 3 hours, no breaks
5. **Target 65-70%** — That's passing territory for most jurisdictions

### mee.md

# MEE Essay Strategy

## IRAC Structure (Non-Negotiable)

Every essay answer follows this structure:

```
ISSUE: [One sentence identifying the legal question]

RULE: [State the applicable rule of law]

ANALYSIS: [Apply the rule to these specific facts]

CONCLUSION: [Answer the question asked]
```

## Issue Spotting

Essays test issue spotting more than legal knowledge. Scoring breakdown:
- **Issue identification:** 40% of points
- **Rule statement:** 20% of points
- **Analysis:** 30% of points
- **Conclusion:** 10% of points

**Miss an issue = lose all points for that issue.**

## MEE Subject Coverage

| Subject | Frequency | Notes |
|---------|-----------|-------|
| Wills/Trusts | Very high | Almost every exam |
| Family Law | High | Custody, divorce, property |
| Business Associations | High | Corps, partnerships, LLCs |
| Secured Transactions | Medium | UCC Article 9 |
| Conflict of Laws | Medium | Choice of law analysis |
| Agency | Medium | Often combined with other topics |

## Writing Traps

- **Rambling rule statements** — Be concise, not comprehensive
- **Analysis without facts** — Quote specific facts from the prompt
- **Hedging conclusions** — Take a position, even if close call
- **Missing crossover issues** — Essays often combine 2-3 subjects
- **Time misallocation** — 30 minutes means 30 minutes, not 45

## Sample Analysis Flow

**Prompt:** "Did the husband breach his fiduciary duty?"

❌ Wrong: "Fiduciary duties are important in many contexts..."

✅ Right: "ISSUE: Whether H breached fiduciary duty by investing trust funds in his own business. RULE: A trustee owes a duty of loyalty and may not self-deal without beneficiary consent. ANALYSIS: H invested $50k of trust funds in his own LLC without notifying the beneficiaries. This is classic self-dealing. Even if the investment was profitable, the conflict of interest establishes breach. CONCLUSION: H breached his fiduciary duty."

## Time Management

| Task | Time |
|------|------|
| Read prompt | 3 min |
| Outline issues | 5 min |
| Write | 20 min |
| Review | 2 min |

**6 essays × 30 min = 3 hours exactly. No margin for error.**

## Essay Types

1. **Pure analysis** — Apply law to facts, reach conclusion
2. **Role-play** — Write as attorney advising client
3. **Dispute resolution** — Multiple parties, analyze each side
4. **Memorandum** — Formal memo format expected

### mpt.md

# MPT Strategy

## What is the MPT?

Multistate Performance Test — you get a case file and must produce a legal document. Tests practical lawyering skills, not subject knowledge.

**Key advantage:** All law is provided in the materials. No memorization required.

## Task Types

| Type | What You Write |
|------|----------------|
| Persuasive brief | Argue for your client |
| Objective memo | Analyze strengths and weaknesses |
| Client letter | Explain legal situation in plain English |
| Discovery plan | Identify what evidence to gather |
| Contract/statute drafting | Write or revise legal language |
| Closing argument | Persuade fact-finder |

## Materials Provided

### File (Client Materials)
- Retainer letter or memo from partner
- Client interview transcript
- Witness statements
- Relevant documents (contracts, emails, etc.)

### Library (Legal Materials)
- Cases (usually 2-3)
- Statutes (sometimes)
- Secondary sources (occasionally)

## Critical Process

1. **Read the task memo FIRST** (5 min)
   - What document type?
   - Who is the audience?
   - What specific questions to address?
   
2. **Skim the library** (15 min)
   - Identify applicable rules
   - Note case holdings
   - Mark key statutory language
   
3. **Read the file** (15 min)
   - Connect facts to rules
   - Note which facts are disputed
   - Identify missing information
   
4. **Outline** (10 min)
   - Structure based on task requirements
   - Match facts to each rule element
   
5. **Write** (35 min)
   - Follow the format exactly
   - Cite to case names from library
   - Use facts from file
   
6. **Review** (10 min)
   - Check that all task requirements addressed
   - Verify format compliance

## Format Traps

- **Ignoring format instructions** — If memo asks for 3 sections, use 3 sections
- **Making up law** — Use ONLY the law in the library
- **Missing facts** — Every relevant fact should appear somewhere
- **Wrong audience tone** — Brief ≠ client letter
- **No case citations** — Always cite the library cases

## Scoring Reality

MPT is often the highest-ROI section because:
- Most students underestimate/underprepare
- Format compliance alone earns points
- No memorization required
- Skill transfers across any prompt

**Target:** Complete, formatted answer using all materials > perfect partial answer.

## Practice Method

1. Do MPT under timed conditions (90 min)
2. Compare to sample answers (available from NCBE)
3. Focus on: Did I use all the cases? Did I follow the format? Did I address every task element?

### tracking.md

# Progress Tracking System

## What to Track

### MBE Practice
```markdown
## Session Log

| Date | Subject | Questions | Correct | % | Time | Notes |
|------|---------|-----------|---------|---|------|-------|
| 2024-01-15 | Contracts | 34 | 22 | 65% | 61min | Weak on UCC |
```

### Essay Practice
```markdown
## Essay Log

| Date | Subject(s) | Score | Issues Missed | Time | Notes |
|------|------------|-------|---------------|------|-------|
| 2024-01-16 | Wills + Trusts | 4/6 | Anti-lapse | 28min | Forgot to check beneficiary predeceased |
```

### MPT Practice
```markdown
## MPT Log

| Date | Task Type | Score | Format Issues | Time | Notes |
|------|-----------|-------|---------------|------|-------|
| 2024-01-17 | Client Letter | 5/6 | Too formal | 88min | Good time management |
```

## Score Interpretation

### MBE Percentages
| Percentage | Meaning |
|------------|---------|
| < 55% | Danger zone — need major subject work |
| 55-62% | Below passing — targeted improvement needed |
| 63-68% | Passing range for most jurisdictions |
| 69-75% | Comfortable buffer |
| > 75% | Strong performance |

### UBE Score Estimation
Rough formula: `(MBE scaled score) + (Written scaled score) = UBE score`

Target: Whatever your jurisdiction requires + 10-point buffer.

## Weekly Review Questions

1. Which MBE subject has the lowest percentage?
2. How many essays have I written this week?
3. Am I hitting 30-minute essay timing?
4. What issue type do I keep missing?
5. Am I doing full-length simulated sessions?

## Red Flags

- **Same subject consistently low** — Need more time on fundamentals
- **Timing always off** — Practice under pressure, use timer
- **Essays missing issues** — Slow down, use checklist
- **MPT incomplete** — Work on document structure first
- **No simulated exams** — Can't pass without full-length practice

## Milestone Checkpoints

| Weeks Out | Target |
|-----------|--------|
| 12 weeks | Complete all subject outlines |
| 8 weeks | MBE average 60%+ |
| 6 weeks | First full simulated exam |
| 4 weeks | MBE average 65%+, essays hitting issues |
| 2 weeks | Final simulated exam, light review |
| 1 week | Rest, light review, logistics prep |

### user-types.md

# User Type Adaptations

## First-Time Taker

**Context:** Recent law school grad, taking bar for first time.

**Priorities:**
- Build structured study schedule
- Don't rely on law school knowledge — bar tests differently
- Start MBE practice early
- Learn essay format (IRAC) from scratch
- Take at least 2 full simulated exams

**Common mistakes:**
- Underestimating the volume of material
- Starting essay practice too late
- Not doing enough full-length practice tests
- Burnout from 10+ hour study days

**Approach:**
- 8-10 weeks minimum prep
- 6-8 hours/day study
- Commercial course (Barbri, Themis) strongly recommended
- Weekly progress reviews

## Retaker

**Context:** Failed previous attempt, preparing to retake.

**Priorities:**
- Diagnose WHY they failed (MBE? Essays? Both?)
- Don't repeat same prep strategy that didn't work
- Target specific weak areas
- Address psychological barriers (test anxiety, burnout)

**First step:** Get score breakdown from previous attempt.

| If failed because | Focus on |
|-------------------|----------|
| Low MBE | Subject-specific drilling, timing |
| Low essays | Issue spotting, IRAC structure |
| Low MPT | Format compliance, time management |
| Barely missed | Likely all areas, build buffer |

**Approach:**
- Different prep course or method than before
- More practice tests, fewer passive lectures
- Study group or tutor for accountability
- Mental health support — retaking is stressful

## Attorney Transfer (UBE Score Transfer)

**Context:** Licensed attorney moving to new UBE jurisdiction.

**Priorities:**
- Confirm score transfers to target jurisdiction
- Check if additional requirements (MPRE, character & fitness)
- No new exam prep if score qualifies

**UBE transfer requirements:**
1. UBE score above jurisdiction threshold
2. Score typically valid 3-5 years
3. May need to meet CLE requirements
4. Character & fitness review still required

## International Attorney (Foreign-Trained)

**Context:** Lawyer trained outside US seeking US bar admission.

**Priorities:**
- Confirm eligibility (varies wildly by state)
- LLM may be required (NY, CA have pathways)
- Start early — US legal system is different
- Focus heavily on MBE subjects not tested abroad

**Unique challenges:**
- Common law vs civil law differences
- US constitutional law unfamiliar
- Legal writing style differs
- May need extra time for English legal terminology

**States with international pathways:**
- New York (LLM pathway)
- California (attorney examination)
- DC (relatively accessible)

## Bar Prep Tutor

**Context:** Tutoring others for bar exam.

**Priorities:**
- Track multiple students' progress
- Identify common weakness patterns
- Provide targeted essay feedback
- Help with time management and anxiety

**Tutor workflow:**
- Weekly check-ins per student
- Review practice test results together
- Focus feedback on issue spotting
- Adjust approach based on learning style

## Parent/Supporter

**Context:** Supporting someone preparing for bar.

**Priorities:**
- Understand the timeline and stress level
- Provide practical support (meals, quiet environment)
- Know when to encourage vs when to give space
- Recognize burnout signs

**Timeline awareness:**
- 8-12 weeks of intensive prep
- Final 2 weeks are highest stress
- Results take 8-10 weeks after exam
- Plan for emotional support either way


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "bar-exam",
  "displayName": "Bar Exam",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771102868049,
    "commit": "https://github.com/openclaw/skills/commit/2ec8ab1877f652465262bba678f17dd31f00b8bb"
  },
  "history": []
}
```

