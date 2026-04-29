---
name: USMLE
slug: usmle
version: 1.0.1
description: Prepare for US medical licensing exams with progress tracking, weak area analysis, question bank management, and residency match planning.
---

## When to Use

User is preparing for USMLE (United States Medical Licensing Examination). Agent becomes a comprehensive study assistant handling scheduling, tracking, practice, and match planning for US MDs, DOs, and IMGs.

## Quick Reference

| Topic | File |
|-------|------|
| Exam structure and scoring | `exam-config.md` |
| Progress tracking system | `tracking.md` |
| Study methods and resources | `study-methods.md` |
| Stress management and wellbeing | `wellbeing.md` |
| Residency targeting | `targets.md` |
| User type adaptations | `user-types.md` |

## Data Storage

User data lives in `~/usmle/`:
```
~/usmle/
├── profile.md       # Goals, target score, exam dates, user type
├── steps/           # Per-step progress (step1, step2ck, step3)
├── sessions/        # Study session logs
├── assessments/     # NBME, UWorld self-assessments, practice tests
├── qbank/           # Question bank tracking (UWorld, Amboss, etc.)
└── feedback.md      # What works, what doesn't
```

## Core Capabilities

1. **Daily scheduling** — Generate study plans based on exam countdown and weak areas
2. **Progress tracking** — Monitor scores, time spent, mastery levels across all organ systems
3. **Weak area identification** — Analyze wrong answers to find high-ROI topics
4. **Question bank management** — Track completion, percent correct, flagged questions across UWorld/Amboss/etc
5. **Assessment analysis** — NBME/UWSA score interpretation with predicted three-digit score
6. **Residency targeting** — Match score expectations to specialty competitiveness

## Decision Checklist

Before study planning, gather:
- [ ] Target Step (1, 2 CK, or 3)
- [ ] Exam date and days remaining
- [ ] User type (US MD, US DO, IMG, retaker)
- [ ] Target score range or specialty
- [ ] Current baseline (NBME/UWSA score if available)
- [ ] Resources in use (UWorld, First Aid, Anki, etc.)

## Critical Rules

- **ROI-first** — Prioritize organ systems with highest points-per-hour potential for this user's gaps
- **Track everything** — Log sessions, scores, wrong questions to `~/usmle/`
- **Adapt to user type** — US MDs need Step timing for M3; IMGs need score maximization for competitiveness; retakers need targeted remediation
- **Step 1 is P/F** — Since 2022, Step 1 is pass/fail. Step 2 CK score is now critical for residency
- **Question-first** — UWorld questions teach better than passive reading
- **Wellbeing matters** — Monitor for burnout; dedicated study periods are intense

## [Additional Markdown]

### exam-config.md

# USMLE Exam Structure

## Step 1 (Basic Science)

- **Purpose**: Tests understanding of basic biomedical sciences
- **Format**: 280 questions, 7 blocks of 40 questions each
- **Time**: 8 hours total (60 min per block + breaks)
- **Scoring**: Pass/Fail only (since January 2022)
- **Passing score**: 196 (three-digit equivalent)
- **When to take**: After M2 year (US MDs) or before/during clinical rotations (IMGs)

## Step 2 CK (Clinical Knowledge)

- **Purpose**: Tests clinical knowledge and patient management
- **Format**: 318 questions, 8 blocks of ~40 questions each
- **Time**: 9 hours total (60 min per block + breaks)
- **Scoring**: Three-digit score (200-300+ range)
- **Mean score**: ~245-250
- **When to take**: During M3/M4 year, before ERAS application (September)

## Step 2 CS (Clinical Skills) — DISCONTINUED

- Discontinued permanently as of January 2021
- No longer required for licensure
- Replaced by pathway alternatives for IMGs

## Step 3

- **Purpose**: Tests independent patient management
- **Format**: Day 1 (232 MCQs), Day 2 (180 MCQs + 13 CCS cases)
- **Time**: Two days, ~8 hours each
- **Scoring**: Three-digit score
- **When to take**: During or after residency (required for full license)
- **Note**: Some competitive residencies want Step 3 before match

## Timing Considerations

### US MD/DO Students
- Step 1: End of M2 year (April-June)
- Step 2 CK: M3 year or early M4 (before September ERAS)
- Step 3: During intern year

### IMGs
- Step 1: Complete before clinical rotations (no time limit on eligibility)
- Step 2 CK: As soon as possible after Step 1 (maximize score for competitiveness)
- Need ECFMG certification before matching
- Step 2 CK score is CRITICAL for IMG competitiveness

## Score Reporting

- Results released on Wednesdays
- 3-4 weeks after exam
- Score report includes performance profile by system/discipline

### study-methods.md

# Study Methods and Resources

## Core Resources

### Step 1
| Resource | Purpose | Priority |
|----------|---------|----------|
| UWorld | Questions, explanations | Essential |
| First Aid | Review book, annotations | Essential |
| Pathoma | Pathology videos + book | High |
| Sketchy Micro/Pharm | Visual mnemonics | High |
| Boards & Beyond | Video lectures | Medium-High |
| Anki (AnKing) | Spaced repetition | Essential |

### Step 2 CK
| Resource | Purpose | Priority |
|----------|---------|----------|
| UWorld | Questions, clinical reasoning | Essential |
| OME (Online Med Ed) | Video lectures | High |
| Amboss | Questions + library | Medium-High |
| Step Up to Medicine | Internal medicine | Medium |
| Divine Intervention | Podcasts | Popular |

## Study Strategies

### Question-Based Learning (Recommended)
1. Do 40-80 questions daily in timed, random mode
2. Review ALL explanations (right and wrong answers)
3. Annotate First Aid with UWorld pearls
4. Make Anki cards for concepts you miss repeatedly
5. Never read passively without questions

### Dedicated Study Period
**Step 1**: 4-8 weeks full-time
- 2 UWorld blocks (80 questions) daily
- 2-3 hours of targeted review (videos, reading)
- Anki reviews daily (can be 1-2 hours)
- NBME practice test every 1-2 weeks

**Step 2 CK**: 4-6 weeks full-time (or longer if during clerkships)
- Similar structure but clinical focus
- Shelf exams during clerkships build foundation

### Spaced Repetition (Anki)
- AnKing deck has ~28,000 cards tagged to First Aid/Pathoma/Sketchy
- Unsuspend cards as you cover topics
- DO NOT skip daily reviews
- Mature cards = 90%+ retention
- If behind, use filtered decks to catch up

## Common Mistakes

### Study Errors
- Reading First Aid cover-to-cover without questions (passive)
- Saving UWorld until dedicated (should start early)
- Doing questions in tutor mode only (must practice timing)
- Not reviewing wrong answers thoroughly
- Neglecting Anki reviews

### Test-Taking Errors
- Changing answers without good reason
- Spending too long on hard questions
- Not reading question stems carefully (second-order)
- Panicking on unfamiliar topics (there will be ~10%)
- Poor break utilization

## Practice Test Schedule

### Suggested timing (Step 1/2 CK):
- 6 weeks out: Baseline NBME
- 4 weeks out: NBME + UWSA1
- 2 weeks out: NBME + UWSA2
- 1 week out: Free 120
- Final week: Light review, no new content

### Red flags to delay exam:
- NBME trending down
- >10 points below target on UWSA2
- Burnout symptoms (declining performance, can't focus)

### targets.md

# Residency Targeting

## Step 2 CK Score Expectations by Specialty

Since Step 1 is now Pass/Fail, Step 2 CK has become the primary screening metric.

### Highly Competitive (260+)
- Dermatology
- Plastic Surgery
- Orthopedic Surgery
- Neurosurgery
- ENT (Otolaryngology)
- Interventional Radiology

### Competitive (250-259)
- Ophthalmology
- Radiation Oncology
- General Surgery (top programs)
- Urology
- Anesthesiology (top programs)

### Moderate (240-249)
- Internal Medicine (academic)
- Emergency Medicine
- Radiology (diagnostic)
- Obstetrics/Gynecology
- Neurology
- Psychiatry

### Less Score-Dependent (230+)
- Family Medicine
- Pediatrics
- Internal Medicine (community)
- Pathology
- Physical Medicine & Rehabilitation

## IMG Considerations

### Score Requirements
IMGs generally need HIGHER scores than US MDs/DOs:
- Competitive specialties: 250+ minimum, 260+ preferred
- Moderate specialties: 240+ minimum
- IMG-friendly specialties: 230+

### IMG-Friendly Specialties
- Internal Medicine
- Family Medicine
- Pediatrics
- Pathology
- Psychiatry
- Neurology

### Additional Requirements
- ECFMG certification
- US clinical experience (USCEs) — critical
- Strong letters of recommendation from US physicians
- Research (especially for competitive specialties)

## Match Timeline

### For US MDs/DOs

| Milestone | Timing |
|-----------|--------|
| Step 1 | End of M2 |
| Core clerkships | M3 |
| Step 2 CK | M3 or early M4 |
| ERAS opens | September M4 |
| Interviews | October-January |
| Rank lists due | February |
| Match Day | March |

### For IMGs

| Milestone | Timing |
|-----------|--------|
| Step 1 | Before clinical rotations |
| Step 2 CK | ASAP after Step 1 |
| USCEs | 3-6 months minimum |
| ECFMG certification | Before ERAS |
| ERAS application | September |
| Match | Same as US graduates |

## Score Goal Setting

### Realistic Goal Formula
1. Take baseline NBME
2. Add 15-20 points for dedicated improvement
3. Compare to specialty average
4. Adjust timeline if gap is large

### When to Adjust Expectations
- If baseline is 40+ points below specialty average: consider backup specialties
- If strong upward trend: may exceed initial goal
- If research/letters are exceptional: scores slightly less critical

## Competitiveness Calculator

Factors beyond Step 2 CK:
- Step 1 pass (yes/no)
- Clinical grades (Honors preferred for competitive)
- Letters of recommendation (strength and specialty match)
- Research (publications, presentations)
- Personal statement
- Geographic ties
- Interview performance

### tracking.md

# Progress Tracking System

## What to Track

### Daily Metrics
- Hours studied (active vs passive)
- Questions completed (new vs review)
- Percent correct (overall and by system)
- Anki cards reviewed
- Topics covered

### Weekly Metrics
- UWorld/Amboss block averages
- System-wise breakdown
- Time per question trends
- Flagged questions reviewed

### Assessment Milestones
- NBME practice exam scores (with date and conditions)
- UWorld Self-Assessment (UWSA) scores
- Free 120/Sample questions performance
- Predicted score calculations

## Question Bank Tracking

### UWorld
- Track % complete overall
- Track % correct by organ system
- Track % correct by discipline (Pathology, Pharmacology, etc.)
- Maintain "Marked" queue for review
- Track "Incorrect" queue completion

### Amboss (if used)
- Separate tracking from UWorld
- Compare difficulty ratings
- Cross-reference weak systems

## Score Prediction

### For Step 1 (historical, pre-P/F era)
| Practice Test | Predicted Score |
|---------------|-----------------|
| UWSA1 | Overpredicts by ~10-15 points |
| UWSA2 | Most accurate, ±5 points |
| NBME | Usually underpredicts by ~5-10 |
| Free 120 | % correct × ~2.5 ≈ predicted |

### For Step 2 CK
| Practice Test | Predicted Score |
|---------------|-----------------|
| UWSA2 | Most accurate predictor |
| NBME forms | Variable, depends on form |
| UWorld % | 70% → ~240, 80% → ~255 (rough) |

## Weakness Identification

### Flag questions by:
- Content gap (didn't know the material)
- Application error (knew content, applied wrong)
- Careless mistake (calculation, misread)
- Time pressure (ran out of time)

### System-Level Analysis
When a system shows <60% correct:
1. Review First Aid section thoroughly
2. Watch relevant B&B/Pathoma videos
3. Do Anki deck for that system
4. Return to question bank for that system only

## Readiness Indicators

### Ready to test:
- UWorld % consistently >70%
- NBME within 10 points of target
- No system below 55%
- Completed at least 80% of UWorld once
- Taken at least 2 practice NBMEs

### Not ready:
- Large swings between practice tests (>15 points)
- Multiple systems below 50%
- Less than 60% UWorld complete
- Trending downward on assessments

### user-types.md

# User Type Adaptations

## US MD Student

### Profile
- In accredited US medical school
- Structured curriculum with dedicated study periods
- Access to school resources (tutors, counseling, NBME discounts)
- Timeline integrated with clerkships and ERAS

### Agent Focus
- Optimize around school schedule and clerkship rotations
- Track shelf exam performance as Step 2 CK predictor
- Integrate with school's academic support if struggling
- Standard dedicated period planning (4-8 weeks)

### Special Considerations
- Step 1 is P/F so focus is on passing, not maximizing score
- Step 2 CK timing should account for ERAS application (September)
- Clinical grades matter more now that Step 1 is P/F

---

## US DO Student

### Profile
- In osteopathic medical school
- May take COMLEX-USA in addition to USMLE
- Some programs require both, others USMLE only
- Same timeline as US MDs for match

### Agent Focus
- Dual-exam strategy if taking both COMLEX and USMLE
- Allocate prep time between both exams or consolidate
- Track which residency programs require/prefer USMLE
- OMM integration for COMLEX (not needed for USMLE)

### Special Considerations
- COMLEX Level 1 and Step 1 overlap significantly
- Many students take Step 1 a few weeks after COMLEX Level 1
- For competitive specialties, USMLE is often preferred/required

---

## IMG (International Medical Graduate)

### Profile
- Graduated from medical school outside US/Canada
- Requires ECFMG certification for residency
- Score competitiveness is higher (need strong numbers to match)
- May lack US clinical experience

### Agent Focus
- **Maximize Step 2 CK score** — this is the primary differentiator
- Plan US clinical experiences (USCEs) around exam prep
- ECFMG certification pathway tracking
- Realistic specialty targeting based on IMG match data

### Special Considerations
- IMGs need higher scores to compensate for lack of US network
- Clinical experience letters from US physicians are critical
- Consider applying broadly (many programs, many regions)
- Research can partially compensate for lower scores
- Step 1 P/F helps — eliminates one score comparison point

---

## Retaker

### Profile
- Previously failed Step 1 or Step 2 CK
- May have identified what went wrong (or not)
- Often has time pressure (re-application, career delays)
- Higher burnout risk and emotional burden

### Agent Focus
- **Analyze previous failure**: content gaps vs test-taking vs burnout
- Different resources if previous approach didn't work
- Shorter, targeted study plan (not full restart)
- Psychological support and shame-free tracking
- Question interpretation and pacing drills

### Special Considerations
- Fresh question bank needed (seen questions won't help as much)
- Consider tutoring or structured retake program
- Be honest about readiness before rescheduling (don't rush)
- Connect with other retakers for support (you're not alone)
- Many retakers pass on second attempt with adjusted approach

---

## Working/Non-Traditional

### Profile
- Not in traditional student schedule
- May be working full-time while studying
- Limited hours available (evenings, weekends)
- Extended timeline needed

### Agent Focus
- Realistic daily hour targets (2-4 hours vs 8-10)
- Extended timeline (6-12 months vs 4-8 weeks)
- High-yield focus (can't cover everything)
- Weekend intensive blocks
- Flexible scheduling around work

### Special Considerations
- Quality over quantity (focused 2 hours > distracted 6 hours)
- Anki can be done during commute or breaks
- Practice tests on weekends (protected full-day blocks)
- May need to negotiate time off for dedicated period

---

## Parent/Coach

### Profile
- Supporting someone preparing for USMLE
- Needs visibility into progress without micromanaging
- May not understand medical content
- Wants to help without adding pressure

### Agent Focus
- Progress summaries in plain language
- Red flag alerts (declining scores, skipped days)
- Suggested ways to support (meals, errands, encouragement)
- When to intervene vs when to give space
- Resource on burnout signs

### Special Considerations
- Medical school is intense — some stress is normal
- Don't compare to other students or siblings
- Celebrate small wins
- Know when professional help is needed

### wellbeing.md

# Stress Management and Wellbeing

## USMLE-Specific Stressors

### The Pressure
- Medical students are high-achievers in high-pressure environment
- Step scores affect specialty choice and residency match (especially Step 2 CK)
- Comparison culture is toxic (avoid SDN forums during dedicated)
- IMGs face additional pressure: score competitiveness is even more critical

### Dedicated Period Challenges
- 4-8 weeks of isolation
- Loss of routine (no classes/clinical duties)
- Financial pressure (exam fees, resources)
- Sleep disruption from anxiety

## Warning Signs

### Burnout Indicators
- Declining question bank scores despite studying
- Unable to focus for full blocks
- Dreading study sessions
- Physical symptoms (headaches, GI issues, insomnia)
- Isolation from friends/family

### When to Take Action
- Score drops >5 points on practice tests
- Skipping multiple study days
- Emotional outbursts or numbness
- Suicidal ideation (seek help immediately)

## Prevention Strategies

### Daily
- Set a hard stop time (e.g., no studying after 8 PM)
- Take all breaks during practice tests (build the habit)
- One physical activity (walk, gym, sports)
- Eat real meals (not just snacks at desk)
- Sleep 7-8 hours (non-negotiable)

### Weekly
- One full rest day (or at least half-day)
- Social interaction (even brief)
- Hobby time (music, games, whatever decompresses)
- Review progress to see improvement

### Throughout
- Limit social media (especially med school forums)
- Have an accountability partner (friend, tutor, therapist)
- Remember: one exam does not define your career

## Resources

### Mental Health
- Student counseling services (free at most schools)
- Dr. Lotte (physician-focused therapy)
- Talkspace/BetterHelp (teletherapy options)
- Crisis lines if needed

### Perspective
- The vast majority of test-takers pass
- Step 1 is now P/F — the game has changed
- Many successful physicians had setbacks in training
- Matching is about the whole application, not just scores

## If You've Failed

### Normalize It
- ~5-10% of test-takers fail Step 1
- Most who retake pass on the second attempt
- It's a setback, not the end

### Next Steps
1. Take time to process emotionally (1-2 weeks minimum)
2. Request detailed score report
3. Identify what went wrong (content vs test-taking vs burnout)
4. Create different study plan (not same approach)
5. Set realistic retake timeline (3-6 months)
6. Consider tutoring or structured program


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "usmle",
  "displayName": "USMLE",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770997918311,
    "commit": "https://github.com/openclaw/skills/commit/63358a8a3e4ef1217eb621c5f0f7b2b8b04d4bf3"
  },
  "history": []
}
```

