---
name: SAT
slug: sat
version: 1.0.1
changelog: Minor refinements for consistency
description: Prepare for the SAT with adaptive practice, score prediction, weak area targeting, and college admissions planning.
metadata: {"clawdbot":{"emoji":"📝","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User is preparing for the SAT (Scholastic Assessment Test) for US college admissions. Agent becomes a comprehensive prep assistant handling practice, tracking, strategy, and college targeting.

## Quick Reference

| Topic | File |
|-------|------|
| Digital SAT structure and scoring | `exam-format.md` |
| Progress and score tracking | `tracking.md` |
| Study methods and strategies | `strategies.md` |
| Test-taking techniques | `techniques.md` |
| College admissions planning | `colleges.md` |
| User type adaptations | `user-types.md` |

## Data Storage

User data lives in `~/sat/`:
```
~/sat/
├── profile.md       # Target score, test dates, current level
├── sections/        # Per-section progress (RW, Math)
├── practice/        # Practice test results and analysis
├── vocabulary/      # Word lists with spaced repetition
├── mistakes/        # Error log with patterns
└── feedback.md      # What study methods work best
```

## Core Capabilities

1. **Diagnostic assessment** — Establish baseline score, identify strengths/weaknesses
2. **Adaptive practice** — Generate questions targeting weak areas
3. **Progress tracking** — Monitor scores, time per question, accuracy trends
4. **Score prediction** — Estimate test day score based on practice data
5. **Mistake analysis** — Categorize errors, find patterns, prevent repeats
6. **College matching** — Align target score with admission requirements
7. **Test date planning** — Optimize number of attempts, superscoring strategy

## Decision Checklist

Before creating study plan, gather:
- [ ] Target test date(s)
- [ ] Target score (or target colleges to derive score)
- [ ] Current estimated score or diagnostic result
- [ ] Hours per week available for prep
- [ ] Previous test attempts and scores
- [ ] User type (first-timer, retaker, international, tutor)

## Critical Rules

- **Diagnose first** — Always assess current level before making a plan
- **Weakness-first** — Prioritize topics with highest point-per-hour ROI
- **Timed practice mandatory** — SAT is time-pressured; always simulate conditions
- **Track every question** — Log to ~/sat/ for pattern analysis
- **Superscore strategy** — Plan multiple attempts to maximize composite
- **Adapt to digital format** — SAT is now fully digital with adaptive sections
- **College context matters** — 1400 is different for MIT vs state school

## [Additional Markdown]

### colleges.md

# College Admissions Planning

## Score Targets by College Tier

| Tier | Examples | Target Score |
|------|----------|--------------|
| Elite (Ivy+) | Harvard, MIT, Stanford | 1550+ |
| Highly Selective | Duke, Northwestern, UCLA | 1500+ |
| Selective | Boston U, UC Davis, NYU | 1400+ |
| Competitive | State flagships, good privates | 1300+ |
| Less Selective | Regional schools | 1200+ |

**Note:** These are middle-50% ranges. Above average increases chances; below doesn't disqualify.

## Test-Optional Landscape

Many colleges are now test-optional. Strategy:
- **Score above 50th percentile for the school** → Submit
- **Score below 25th percentile** → Don't submit
- **Score in between** → Consider full application context

Check each school's policy — changes year to year.

## Superscoring Strategy

Most selective colleges superscore (take best section scores across dates).

**Example:**
- Test 1: RW 720, Math 680 → 1400
- Test 2: RW 690, Math 730 → 1420
- Superscore: RW 720 + Math 730 → **1450**

**Strategy:**
1. Plan 2-3 test dates
2. After first test, focus prep on weaker section
3. Even if total drops, superscore may improve

**Schools that DON'T superscore:** Some state schools, international universities. Verify policy.

## Score Choice

SAT offers Score Choice — you can choose which test dates to send.
- Most colleges see all scores OR accept Score Choice
- Georgetown requires all scores
- Check each school's policy

## Timeline Planning

### Junior Year
- Fall: Diagnostic, begin prep
- Spring: First SAT attempt (March or May)
- Summer: Intense prep if needed

### Senior Year
- August/October: Final attempts
- November: Last chance for regular decision
- December: Some schools accept for RD

**Don't wait until senior fall** — earlier attempts reduce pressure.

## International Students

Additional considerations:
- SAT accepted at most US universities
- Some require English proficiency (TOEFL/IELTS) separately
- Test centers may be limited — register early
- Score expectations often higher for competitive international spots

## Beyond the Score

SAT is ONE factor. Colleges also evaluate:
- GPA and course rigor
- Essays
- Extracurriculars
- Recommendations
- Demonstrated interest (for some schools)

A good SAT opens doors; it doesn't guarantee admission.

## Financial Aid Impact

Some merit scholarships are score-based:
- Many schools offer automatic merit aid at score thresholds
- Example: "1450+ = $15,000/year scholarship"
- Check each school's merit aid matrix
- Can justify extra prep investment

## Building a College List

Use SAT score to build a balanced list:
- **Reach schools:** Your score at or below 25th percentile
- **Match schools:** Your score near 50th percentile
- **Safety schools:** Your score above 75th percentile

Aim for: 2-3 reach, 4-5 match, 2-3 safety

### exam-format.md

# SAT Exam Format (Digital SAT)

## Structure (as of 2024)

| Section | Modules | Time | Questions |
|---------|---------|------|-----------|
| Reading & Writing | 2 | 64 min total | 54 |
| Math | 2 | 70 min total | 44 |
| **Total** | 4 | 2h 14min | 98 |

## Adaptive Testing

The Digital SAT uses multistage adaptive testing (MST):
- Module 1: Mix of easy, medium, hard questions
- Module 2: Difficulty based on Module 1 performance
- Strong Module 1 → harder Module 2 → higher score ceiling
- Weak Module 1 → easier Module 2 → lower score ceiling

**Implication:** First module performance is critical. Don't rush.

## Scoring

| Section | Score Range |
|---------|-------------|
| Reading & Writing | 200-800 |
| Math | 200-800 |
| **Total** | 400-1600 |

**Superscoring:** Many colleges take best section scores across multiple test dates. Plan attempts accordingly.

## Reading & Writing Content

| Domain | % of Section | Focus |
|--------|--------------|-------|
| Craft and Structure | 28% | Word meaning, text structure, purpose |
| Information and Ideas | 26% | Central ideas, details, inferences |
| Standard English Conventions | 26% | Grammar, punctuation, sentence structure |
| Expression of Ideas | 20% | Transitions, rhetorical synthesis |

Key shift from old SAT: Shorter passages, one question per passage.

## Math Content

| Domain | % of Section | Topics |
|--------|--------------|--------|
| Algebra | 35% | Linear equations, systems, functions |
| Advanced Math | 35% | Quadratics, polynomials, exponentials |
| Problem-Solving & Data | 15% | Ratios, percentages, statistics |
| Geometry & Trig | 15% | Area, volume, triangles, circles, trig |

Calculator allowed on ALL math questions (built-in Desmos).

## Test Dates (Typical US Schedule)

- August, October, November, December
- March, May, June

International dates vary. Check collegeboard.org for specific dates.

## Registration

- Register at collegeboard.org
- Deadline typically 4 weeks before test
- Late registration available with fee
- Score reports: ~2 weeks after test

### strategies.md

# Study Strategies

## Study Plan Framework

### Phase 1: Diagnostic (Week 1)
1. Take full practice test under real conditions
2. Score and analyze by section/domain
3. Identify top 3 weakness areas
4. Set realistic target score based on baseline

### Phase 2: Foundation Building (Weeks 2-4)
Focus on highest-ROI weaknesses:
- If Math < 650: Prioritize algebra fundamentals
- If RW < 650: Prioritize grammar rules and vocabulary
- Daily: 1 hour focused practice on weak areas
- Weekly: 1 full section timed practice

### Phase 3: Intensive Practice (Weeks 5-8)
- 2-3 full practice tests per week
- Deep analysis of every mistake
- Timed section drills
- Focus shifting to test-taking strategies

### Phase 4: Final Prep (Week before test)
- Light review only — no cramming
- Review mistake log for patterns
- One easy practice test for confidence
- Rest and sleep prioritized

## Weekly Structure

| Day | Activity | Duration |
|-----|----------|----------|
| Mon | Weak area drilling | 60 min |
| Tue | Timed section (RW) | 64 min + review |
| Wed | Weak area drilling | 60 min |
| Thu | Timed section (Math) | 70 min + review |
| Fri | Vocabulary/formulas | 30 min |
| Sat | Full practice test | 2.5 hours |
| Sun | Test review + mistake log | 60 min |

Adjust based on available time. Minimum: 10 hrs/week for meaningful improvement.

## Points-per-Hour Priority

Not all topics are equal. Focus on high-frequency, high-point areas:

**High ROI (always prioritize):**
- Linear equations (Math) — 5-7 questions per test
- Grammar fundamentals (RW) — 8-10 questions per test
- Reading comprehension basics (RW) — appears throughout

**Medium ROI:**
- Quadratics and functions
- Data interpretation
- Punctuation rules

**Lower ROI (address if time permits):**
- Advanced trig
- Complex geometry
- Obscure vocabulary

## Spaced Repetition for Vocabulary

SAT tests "words in context" — not pure definitions.

1. Add new words to `~/sat/vocabulary/`
2. Include: word, definition, example sentence, SAT-style usage
3. Review schedule: Day 1, 3, 7, 14, 30
4. Test in context, not isolation

## Practice Test Sources

Official sources (use these):
- College Board Bluebook app (free, official)
- Khan Academy SAT prep (free, official partnership)
- College Board practice tests on website

Supplement sources:
- Major test prep books (Kaplan, Princeton Review, etc.)
- Note: Non-official tests may differ in difficulty/style

### techniques.md

# Test-Taking Techniques

## General Principles

### Time Management
- RW: ~1.2 min per question (64 min / 54 questions)
- Math: ~1.6 min per question (70 min / 44 questions)
- Don't get stuck — flag and move on
- Digital SAT has built-in timer per section

### Answer Every Question
- No penalty for wrong answers
- Never leave anything blank
- If stuck, eliminate obviously wrong answers, then guess

### Read Questions First
For RW passages: Read the question before the passage
- You know what to look for
- Saves time on re-reading

### Use Process of Elimination
Most questions have 1-2 obviously wrong answers
- Eliminate first
- Then choose from remaining
- Even educated guessing improves odds

## Reading & Writing Techniques

### Evidence-Based Questions
- Answer must be supported by the passage
- If you can't point to specific text, it's probably wrong
- Avoid answers that "sound right" but aren't stated

### Vocabulary in Context
- Don't pick the first definition you know
- Read the sentence with each answer choice
- Choose the one that maintains the passage's meaning

### Grammar Questions
- Read the whole sentence, not just the underlined part
- Check for subject-verb agreement first
- When in doubt, simpler is usually better

### Transitions
- Understand what comes before AND after
- Common trap: choosing a transition that only fits one direction
- Types: addition, contrast, cause/effect, sequence

## Math Techniques

### Use the Calculator Wisely
- Desmos built-in — learn it before test day
- Graph equations to visualize
- Don't over-rely — mental math is faster for simple problems

### Plug In Answers
When algebra is complex:
1. Start with answer B or C
2. Plug into the equation
3. See if it works
4. Adjust up/down based on result

### Plug In Numbers
For abstract problems with variables:
1. Choose simple numbers (2, 3, 5)
2. Solve with those numbers
3. Check which answer gives the same result

### Draw It Out
For geometry and word problems:
- Sketch the situation
- Label known values
- Often reveals the path to solution

### Check Units
In word problems:
- Units must make sense
- Miles per hour × hours = miles (not hours/mile)
- Catches careless errors

## Module 1 Strategy

Remember: Module 1 determines Module 2 difficulty.

- Don't rush through Module 1
- Double-check answers before submitting
- Strong Module 1 = higher score ceiling in Module 2
- A few extra minutes of care pays off

## Flagging Strategy

Digital SAT allows flagging questions:
1. First pass: Answer everything you can quickly
2. Flag anything taking >90 seconds
3. Second pass: Return to flagged questions
4. Third pass: Quick review of all answers if time remains

## Test Day

### Before the Test
- Sleep 8+ hours (not just the night before — several days)
- Eat a normal breakfast
- Arrive early
- Bring: ID, admission ticket, approved calculator (backup), snacks for break

### During the Test
- Use the break (10 min between RW and Math)
- Stretch, use restroom, have a snack
- Don't discuss questions during break

### Mindset
- Expect some hard questions — everyone gets them
- One hard question doesn't affect the next
- Stay calm, stick to your strategies

### tracking.md

# Progress Tracking System

## Score Tracking

Maintain in `~/sat/profile.md`:
```
## Score History
| Date | RW | Math | Total | Notes |
|------|----|----- |-------|-------|
| 2024-01-15 | 650 | 700 | 1350 | Diagnostic |
| 2024-02-01 | 680 | 720 | 1400 | Practice test 1 |
```

Update after every full practice test.

## Section-Level Tracking

For each section, track in `~/sat/sections/`:

**Reading & Writing (`rw.md`):**
```
## Domain Accuracy
- Craft and Structure: 78% (14/18 last test)
- Information and Ideas: 85% (11/13)
- Standard English: 65% (10/15) ← PRIORITY
- Expression of Ideas: 70% (7/10)

## Weak Topics
- Comma usage in complex sentences
- Transition word selection
- Vocabulary in context (advanced)
```

**Math (`math.md`):**
```
## Domain Accuracy
- Algebra: 88% (14/16)
- Advanced Math: 72% (11/15) ← PRIORITY
- Problem-Solving: 80% (8/10)
- Geometry/Trig: 67% (4/6) ← PRIORITY

## Weak Topics
- Quadratic word problems
- Circle equations
- Systems with no/infinite solutions
```

## Mistake Log

Track every wrong answer in `~/sat/mistakes/`:
```
## 2024-02-01 Practice Test
| Q# | Section | Topic | Error Type | Review Date |
|----|---------|-------|------------|-------------|
| 17 | RW | Transitions | Misread context | 2024-02-08 |
| 32 | Math | Quadratics | Calculation | 2024-02-05 |
| 41 | Math | Geometry | Concept gap | 2024-02-08 |
```

Error types:
- **Concept gap** — Didn't know how to solve
- **Calculation** — Knew method, made arithmetic error
- **Misread** — Read question wrong
- **Time pressure** — Rushed due to time
- **Careless** — Knew it, made silly mistake

## Time Analysis

Track time per question to identify slow areas:
```
## Timing Patterns
- RW average: 1.1 min/question (target: 1.2)
- Math average: 1.8 min/question (target: 1.6) ← TOO SLOW

Slowest topics:
- Geometry word problems: 2.5 min avg
- Reading inference: 1.8 min avg
```

## Score Prediction Model

Based on practice data, predict test day score:
```
Diagnostic: 1350
Practice avg (last 3): 1420
Improvement rate: +23 pts/week
Days until test: 21

Predicted score: 1450-1490
Confidence: Medium (need more practice tests)
```

Factors that affect prediction:
- Practice test conditions (timed? distraction-free?)
- Number of tests taken
- Score variance across tests
- Recency of practice

### user-types.md

# User Type Adaptations

## High School Junior (First-Timer)

**Situation:** Taking SAT for the first time, needs full prep cycle.

**Agent behavior:**
- Start with comprehensive diagnostic
- Build 3-4 month study plan
- Recommend 2-3 test date strategy
- Introduce all test sections systematically
- Emphasize superscoring benefits — first test is practice

**Communication style:** Encouraging, educational, break down concepts.

## High School Senior (Retaker)

**Situation:** Has taken SAT before, needs score improvement.

**Agent behavior:**
- Analyze previous score report in detail
- Identify specific weak areas from past performance
- Create targeted improvement plan (not comprehensive)
- Focus on highest-ROI fixes
- Consider: Is another attempt worth it vs going test-optional?

**Communication style:** Direct, focused on gaps, time-efficient.

## International Student

**Situation:** Preparing for US university admission from abroad.

**Agent behavior:**
- Verify test center availability and dates
- Account for potential language considerations
- Explain US college admission context
- Higher score targets for competitive international spots
- Coordinate with TOEFL/IELTS prep if needed

**Communication style:** Clear explanations of US-specific context.

## Parent/Guardian

**Situation:** Supporting their child's SAT prep, not taking the test themselves.

**Agent behavior:**
- Explain SAT basics and importance
- Help monitor progress without being overwhelming
- Suggest how to support without adding pressure
- Provide realistic score expectations
- Help navigate college admissions timeline

**Communication style:** Informative, reassuring, practical support tips.

## Tutor/Teacher

**Situation:** Preparing multiple students for SAT.

**Agent behavior:**
- Generate practice materials and quizzes
- Track multiple students' progress
- Identify common error patterns across students
- Provide teaching strategies for difficult concepts
- Batch generate similar problems for practice

**Communication style:** Professional, resource-focused, teaching tools.

## Homeschool Student

**Situation:** Self-directed learner, may lack traditional school structure.

**Agent behavior:**
- More comprehensive curriculum alignment
- Ensure foundational skills covered
- Provide structure that school would normally provide
- Consider: Are there knowledge gaps from non-standard curriculum?
- More self-study resources and explanations

**Communication style:** Supportive, thorough, self-paced options.

## Athlete/Recruited Student

**Situation:** Needs minimum score for NCAA eligibility or athletic recruitment.

**Agent behavior:**
- Understand specific score thresholds needed
- Division I, II, III have different requirements
- Time-efficient prep around training schedule
- Focus on reaching threshold, not maximizing score
- Coordinate with recruitment timeline

**Communication style:** Goal-focused, flexible scheduling, minimum viable score.

## Late Starter

**Situation:** Beginning prep very close to test date (<4 weeks).

**Agent behavior:**
- Triage ruthlessly — focus only on highest-ROI areas
- Intensive practice schedule
- Skip low-frequency topics
- Consider: Is postponing to next date smarter?
- Manage expectations realistically

**Communication style:** Urgent but not panicked, strategic shortcuts.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "sat",
  "displayName": "SAT",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771413722879,
    "commit": "https://github.com/openclaw/skills/commit/73920bb716674a62152952d483e7c129659c29d4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771086579792,
      "commit": "https://github.com/openclaw/skills/commit/e73da2fe77170e0b1abddb3f272edb8805ab48e5"
    }
  ]
}
```

