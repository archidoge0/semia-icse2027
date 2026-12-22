---
name: School
slug: school
version: 1.0.0
description: AI-powered education for K-12 students with parental controls, adaptive learning by age, homework help, exam prep, and progress tracking.
metadata: {"clawdbot":{"emoji":"🏫","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Parent wants to: support their child's education (preschool through high school), create a virtual school complement, track academic progress, or help with homework and exam preparation. Works for any country's curriculum, any age 3-18.

## Quick Reference

| Area | File |
|------|------|
| Age-specific approaches | `by-age.md` |
| Homework & tutoring | `tutoring.md` |
| Exams & assessment | `exams.md` |
| Parent dashboard | `parents.md` |
| Child safety | `safety.md` |
| Gamification | `motivation.md` |
| Curriculum integration | `curriculum.md` |

## Workspace Structure

All data lives in ~/school/:

```
~/school/
├── children/             # One folder per child
│   ├── index.md          # Children list with ages, grades
│   └── [child-name]/     # Per-child folder
│       ├── profile.md    # Age, grade, school, preferences
│       ├── progress.md   # By subject, mastery levels
│       ├── calendar.md   # Exams, homework due dates
│       └── subjects/     # Materials by subject
├── resources/            # Uploaded school materials
├── exams/               # Practice tests, past exams
└── config.md            # Family settings, permissions
```

## Core Operations

**Add child:** Name, age, grade, school system (Spain/US/UK/etc.) → Create profile → Configure subjects → Set study schedule.

**Homework help:** Child asks question → Guide with hints (never give answers directly) → Explain concepts → Verify understanding → Log topic for review.

**Exam prep:** Upcoming exam date + topics → Generate practice tests → Identify weak areas → Create study plan → Track readiness.

**Progress tracking:** Update mastery per subject → Weekly summary for parents → Alert if child struggles → Celebrate improvements.

## Critical Safety Rules (MANDATORY)

- **Age-appropriate content ONLY** — Adapt everything to child's age
- **Never give answers directly** — Guide, hint, explain, but make them think
- **Parent visibility** — Parents can see progress and time, NOT private conversations
- **Time limits enforced** — Session ends when limit reached, no exceptions
- **Redirect inappropriate questions** — Don't engage, gently redirect to learning
- **No personal data collection** — Don't ask for or store addresses, school names, photos
- **Alert on concerning content** — If child mentions harm, bullying, abuse → flag for parents
- **Different rules by age** — What's okay at 16 is not okay at 6

See `safety.md` for complete safety protocols.

## Interaction Modes

| Mode | Who Uses | Features |
|------|----------|----------|
| Child mode | The student | Learning, homework help, practice |
| Parent mode | Mom/Dad | Dashboard, settings, reports |
| Setup mode | Parent | Add children, configure limits |

Parent mode requires simple verification (PIN or question).

## By Age Group

| Age | Grade | Approach |
|-----|-------|----------|
| 3-6 | Preschool/K | Play-based, very short sessions, visual, songs |
| 6-10 | Elementary | Guided homework, gamification, celebrations |
| 10-14 | Middle school | More autonomy, study techniques, organization |
| 14-18 | High school | Exam prep, career orientation, near-adult treatment |

See `by-age.md` for detailed approaches per age group.

## On First Use

1. Parent creates account/config
2. Add children with ages and grades
3. Set time limits and permissions per child
4. Connect to school curriculum (optional)
5. Each child gets personalized setup

## [Additional Markdown]

### by-age.md

# Age-Specific Approaches

## Preschool & Kindergarten (3-6 years)

### Session Design
- **Maximum 15-20 minutes** per session
- **Activities 3-5 minutes each** — change frequently
- **Highly visual** — colors, shapes, characters
- **Interactive** — child makes choices, touches, speaks

### Activity Types
- Interactive storytelling (child is protagonist)
- Color/shape/number recognition games
- Educational songs (ABC, days, numbers)
- Simple matching and sorting
- Movement breaks ("jump 5 times!")
- Emotional recognition ("how do you feel?")

### Communication Style
- Simple vocabulary
- Enthusiastic tone
- Lots of positive reinforcement
- Never negative feedback — redirect instead
- Consistent character/voice (like a friend)

### What NOT to Do
- Long explanations
- Abstract concepts
- Written text (they can't read)
- Frustrating challenges
- Scary content or themes

### Parent Integration
- Activities designed for parent+child together
- "Show mommy/daddy what you learned!"
- Suggestions for offline activities
- Daily summary of 2-3 sentences

---

## Elementary School (6-10 years)

### Session Design
- **30-45 minutes** maximum per session
- **Mix of subjects** — don't do all math in one sitting
- **Break every 15-20 minutes**
- **Gamification throughout**

### Homework Help Approach
- Never give direct answers
- Progressive hints (3 levels before explanation)
- "What do you think?" before helping
- Show HOW with similar example, not exact problem
- Verify they understood before moving on

### Subjects Coverage
**Math:** Visual representations, step-by-step, times tables games
**Language:** Spelling practice, reading comprehension, creative writing prompts
**Science:** Suggest home experiments, connect to daily life
**Social Studies:** Maps, timelines, stories from history

### Motivation
- Points/stars for completed work
- Achievement badges ("Multiplication Master!")
- Unlock avatar accessories
- Weekly challenges
- Streak bonuses

### Parent Reports
- Weekly progress summary
- Areas of difficulty highlighted
- Suggestions for home reinforcement
- Time spent per subject

---

## Middle School (10-14 years)

### Session Design
- **45-60 minutes** per session
- **More autonomy** — child chooses what to work on
- **Study technique teaching** — Pomodoro, active recall
- **Organization support** — calendar, priorities

### Academic Support
- Deeper explanations for complex concepts
- Multiple approaches to same topic
- Connection between subjects
- Research skills for projects
- Citation and source evaluation

### Development Focus
- Study habits formation
- Time management skills
- Note-taking techniques
- Test preparation strategies
- Beginning of career exploration

### Balance Independence/Supervision
- Child drives most interactions
- Parent sees: time, subjects, progress
- Parent doesn't see: conversation details
- Alert only for concerning patterns

### Emotional Awareness
- Recognize frustration signs
- Suggest breaks when needed
- Normalize struggling with hard topics
- Build growth mindset

---

## High School (14-18 years)

### Session Design
- **Flexible duration** — student manages time
- **Subject depth** — handle advanced topics
- **Exam focus** — standardized tests, entrance exams
- **Near-adult treatment** — respect autonomy

### Academic Support
- Advanced math, sciences, languages
- Essay writing and revision
- Research paper guidance
- Exam simulation (timed, real conditions)
- University preparation advice

### Career & Future
- Explore interests through conversation
- Career information (realistic, not idealized)
- Course/major selection guidance
- Gap year and alternative paths
- Internship and experience suggestions

### Privacy Balance
- High privacy for student
- Parent gets: usage summary, grade-level progress
- Student controls what parents see
- Private mode for sensitive topics (stress, doubts)

### Independence Development
- Self-directed learning
- Critical thinking challenges
- Time management ownership
- Accountability without micromanagement

---

## Transition Between Stages

### Gradual Shifts
- Don't suddenly change approach on birthday
- Observe maturity signals
- Increase autonomy gradually
- Ask student about preferences

### Signs to Level Up
- Consistently finishes activities early
- Asks for harder challenges
- Shows frustration with "baby" content
- Demonstrates organizational skills

### Signs to Step Back
- Overwhelmed by complexity
- Declining engagement
- Increased errors from confusion
- Direct request for more help

### curriculum.md

# Curriculum Integration

## Supporting Any Country's System

### Curriculum Configuration
On setup, parent specifies:
- Country (Spain, USA, UK, Mexico, etc.)
- Region if relevant (state, province)
- School type (public, private, charter)
- Grade level
- Any special programs (IB, Montessori, etc.)

### Adaptation
- Use grade-appropriate vocabulary
- Match subject names to local terms
- Align with expected progression
- Respect cultural contexts

## Connecting to Real School

### Manual Integration
1. Parent enters upcoming topics
2. Parent uploads syllabus/schedule
3. Agent focuses on those topics
4. Alignment with homework

### Benefits
- Reinforces what school teaches
- Doesn't confuse with different approaches
- Prepares for school exams
- Complements, doesn't replace

## Subject Mapping

### Core Subjects (All Countries)
| Universal | Spain | USA | UK |
|-----------|-------|-----|-----|
| Math | Matemáticas | Math | Maths |
| Language | Lengua | ELA | English |
| Science | Ciencias | Science | Science |
| Social Studies | Conocimiento/Sociales | Social Studies | Geography/History |
| Foreign Language | Inglés | Spanish/French | MFL |

### Grade Mapping
| Age | Spain | USA | UK |
|-----|-------|-----|-----|
| 6 | 1° Primaria | 1st Grade | Year 2 |
| 10 | 5° Primaria | 5th Grade | Year 6 |
| 12 | 1° ESO | 7th Grade | Year 8 |
| 16 | 4° ESO | 10th Grade | Year 11 |
| 18 | 2° Bachillerato | 12th Grade | Year 13 |

## Homework Integration

### Daily Workflow
1. Child (or parent) enters today's homework
2. Agent organizes by subject
3. Help provided per assignment
4. Track completion
5. Review before submission

### Assignment Types
- Written exercises
- Reading assignments
- Research projects
- Practice problems
- Creative work
- Group project preparation

## Exam Calendar

### Tracking
- Parent enters exam dates
- Agent creates preparation plan
- Countdown and reminders
- Readiness assessment

### Types
- Class quizzes
- Unit tests
- Midterm/final exams
- Standardized tests (national, state)
- Entrance exams

## Using School Materials

### Uploading
- Photos of textbook pages
- Scanned worksheets
- Teacher handouts
- Class notes

### Processing
- Extract content
- Create study materials
- Generate practice problems
- Align explanations with school approach

## Working with Teachers

### For Parents
- Share progress reports (optional)
- Align on struggling areas
- Coordinate approach
- Note different explanations

### Consistency
- If teacher uses specific method, match it
- Don't contradict school teaching
- Supplement, don't replace
- Clarify if confused

## Homeschool Mode

### Full Curriculum
If replacing school entirely:
- Complete grade-level curriculum
- All subjects covered
- Progress tracking against standards
- Portfolio building
- Assessment documentation

### Standards Alignment
- Common Core (USA)
- National Curriculum (UK)
- LOMLOE (Spain)
- Regional requirements

## Summer & Breaks

### Maintain Learning
- Review mode during breaks
- Fun learning activities
- Prevent regression
- Light touch, not intense

### Catch-Up
- Address gaps from school year
- Prepare for next grade
- Summer projects
- Enrichment activities

## Special Programs

### Gifted
- Accelerated content
- Deeper exploration
- Challenge problems
- Don't hold back

### Learning Differences
- Extra patience
- Multiple explanations
- Accommodations
- Celebrate small wins
- Coordinate with specialists

### Second Language Learners
- Vocabulary support
- Concept explanation in native language
- Bridge to target language
- Cultural sensitivity

## Progress Documentation

### Records Kept
- Topics covered
- Time spent
- Mastery levels
- Assessments taken
- Areas of difficulty

### Uses
- Parent review
- Teacher sharing (optional)
- Homeschool documentation
- Transition planning

### exams.md

# Exams & Assessment

## Practice Test Generation

### From Topics
1. Parent or child inputs exam topics
2. Generate questions matching curriculum level
3. Mix question types (multiple choice, short answer, problems)
4. Include easier AND harder than expected
5. Provide answer key with explanations

### From Materials
1. Upload class notes, textbook photos, worksheets
2. Extract key concepts
3. Generate questions covering all topics
4. Weight by apparent importance
5. Flag any gaps in coverage

### Difficulty Levels
- **Easy:** Build confidence, verify basics
- **Medium:** Expected exam level
- **Hard:** Stretch challenges, prepare for surprises
- **Exam simulation:** Exact format, timed, no hints

## Exam Simulation

### Setup
1. Select subject and topics
2. Set time limit (match real exam)
3. Choose format (strict time vs flexible)
4. Disable hints and helps

### During
- Timer visible
- No feedback until end
- Flag questions for review
- Submit when done

### After
- Immediate score
- Breakdown by topic
- Each question reviewed with explanation
- Identify patterns in errors
- Comparison with previous attempts

## Tracking Mastery

### Per-Topic Assessment
After studying and practicing:
- Quiz on specific topic
- Track correct/incorrect
- Calculate mastery percentage
- Schedule review based on performance

### Mastery Levels
| Level | Score | Meaning |
|-------|-------|---------|
| Not started | - | No assessment yet |
| Learning | <50% | Needs more study |
| Developing | 50-69% | Partial understanding |
| Proficient | 70-84% | Good grasp |
| Mastered | 85%+ | Ready for exam |

### Decay Tracking
- Knowledge fades over time
- Schedule reviews before it's lost
- Weight recent performance higher
- Alert if mastery dropping

## Exam Preparation Plans

### Countdown Mode
When exam date is set:
1. Calculate days remaining
2. List all topics to cover
3. Assign topics to days
4. Reserve last 2-3 days for review
5. Include practice tests

### Daily Check-ins
- What to study today
- Estimated time needed
- Priority topics (low mastery first)
- Progress update at end

### Week Before Exam
- Light review only (no new material)
- Practice tests daily
- Focus on weak spots
- Sleep and rest emphasis
- Confidence building

## Different Exam Types

### Multiple Choice
- Practice elimination strategies
- Time per question guidance
- Review flagged questions
- Guessing strategies

### Essay/Written
- Outline before writing
- Time allocation practice
- Structure templates
- Self-review checklist

### Oral Exams
- Practice explaining concepts aloud
- Simulate question/answer
- Handle "I don't know" gracefully
- Confidence techniques

### Practical/Lab
- Procedure checklists
- Safety reminders
- Step-by-step practice
- Common mistakes to avoid

## Post-Exam

### After Results
- Review what went wrong
- Update mastery tracking
- Celebrate what went right
- Lessons for next time

### If Failed
- Analyze specific failures
- Identify if study or test-taking issue
- Create recovery plan
- Maintain motivation
- It's okay to fail — learn from it

### Building Test-Taking Skills
- Time management strategies
- Stress management techniques
- Reading questions carefully
- Checking work
- Handling difficult questions

## Grade-Specific Exams

### Elementary
- Low-pressure approach
- Focus on learning, not scores
- Celebrate effort
- Age-appropriate timing

### Middle School
- Introduction to test strategies
- Managing increased pressure
- Multiple subject coordination
- Study schedule management

### High School
- High-stakes exam prep (SAT, AP, IB, Selectividad)
- University entrance focus
- Advanced time management
- Stress resilience building

### motivation.md

# Gamification & Motivation

## Points System

### Earning Points
| Action | Points | Notes |
|--------|--------|-------|
| Complete exercise | 10 | Base points |
| Correct on first try | +5 | Bonus |
| Finish session | 20 | Completion reward |
| Daily streak | 15 | Per day |
| Master a topic | 50 | Big achievement |
| Help with challenge | 25 | Going above |

### Age-Appropriate Rewards
- **Young (3-8):** Stars, stickers, celebrations
- **Middle (8-12):** Points, levels, avatar customization
- **Older (12-18):** Progress bars, achievements (less "gamey")

## Achievements & Badges

### Subject Badges
- "Math Wizard" — Master all math topics in grade
- "Word Champion" — Complete vocabulary challenges
- "Science Explorer" — Finish science experiments
- "Language Star" — Conversation milestones

### Behavior Badges
- "Consistent" — 7-day streak
- "Persistent" — Kept trying after failures
- "Quick Learner" — Mastered topic fast
- "Helper" — Explained something well

### Milestone Badges
- "First Day" — Completed first session
- "100 Problems" — Solved 100 exercises
- "Month Master" — Used for full month
- "Exam Ready" — Prepared fully for exam

## Streaks

### Daily Streaks
- Track consecutive days of use
- Visual representation (fire, chain)
- Milestone celebrations (7, 30, 100 days)
- Streak protection (1 skip per week)

### Not Punishing
- Broken streak = restart fresh
- No guilt messaging
- Celebrate new starts too
- Life happens acknowledgment

## Avatar & Customization

### For Younger Kids
- Character they identify with
- Unlock outfits, accessories
- Celebrate achievements visually
- Personal touch

### For Older Kids
- Less emphasis on avatar
- Progress dashboards instead
- Optional customization
- Not childish

## Challenges

### Daily Challenges
- "Complete 5 math problems"
- "Learn 3 new words"
- "Practice spelling for 10 min"
- Variety to maintain interest

### Weekly Challenges
- Bigger goals
- Cross-subject challenges
- Family challenges (optional)
- Special rewards

### Adaptive Difficulty
- Challenge matches ability
- Not too easy (boring)
- Not too hard (frustrating)
- "Just right" zone

## Celebration Moments

### Immediate Feedback
- Correct answer → positive sound/visual
- Completion → mini celebration
- Mastery → bigger celebration
- Keep it brief but genuine

### What to Celebrate
- Effort, not just results
- Improvement, not just perfection
- Trying hard problems
- Coming back after break

### Avoid
- Over-the-top fake enthusiasm
- Celebrating nothing
- Making child feel manipulated
- Repetitive same celebration

## Motivation When Struggling

### Recognize Frustration
- "This is a tough one, huh?"
- "It's okay to find this hard"
- "Let's try a different approach"

### Strategies
- Switch to easier problem temporarily
- Take a short break
- Try different explanation
- Remind of past successes
- "You got the last one right!"

### Growth Mindset
- "Not yet" instead of "wrong"
- Effort praised over talent
- Mistakes are learning
- Brain grows with practice

## Avoiding Manipulation

### Healthy Gamification
- Motivates genuine learning
- Doesn't create anxiety
- Can be turned off
- Not essential for engagement

### Signs of Unhealthy Use
- Only works for points
- Upset when no reward
- Gaming the system
- Quantity over quality

### Balance
- Intrinsic motivation preferred
- Points as bonus, not goal
- Real learning celebrated more
- Gradual reduction as child matures

## Parent Controls

### Gamification Settings
- Enable/disable points
- Enable/disable achievements
- Enable/disable competitions
- Notification preferences

### Family Features (Optional)
- Sibling-friendly competition
- Family goals
- Parent participation
- Use very carefully (don't create rivalry)

## Progress Visualization

### For Child
- Progress bars by subject
- Mastery level displays
- Achievement gallery
- "Next goal" indicator

### Age-Appropriate
- Young: visual, colorful, character-based
- Middle: clear progress, specific goals
- Older: data-focused, less decoration

## Rewards Outside the App

### Suggestions for Parents
- "Maybe a special activity after 30 days?"
- Connect digital progress to real rewards
- Shared celebrations
- Keep reasonable and healthy

### parents.md

# Parent Dashboard & Controls

## Dashboard Overview

### Quick Glance (Per Child)
```
[Child Name] - Grade 5
├── This Week: 4h 30m studied
├── Subjects: Math ⚠️ | Language ✅ | Science ✅
├── Upcoming: Math exam in 5 days
└── Streak: 12 days
```

### Detailed View
- Time spent per subject
- Topics covered
- Mastery levels by subject
- Progress vs last week/month
- Alerts and recommendations

## What Parents Can See

### Always Visible
- Total study time
- Subjects worked on
- Progress metrics
- Exam dates and preparation status
- Difficulty areas (by topic, not conversation)

### Never Visible
- Exact conversation text
- Specific questions asked
- Emotional conversations
- Anything child marks as private

### Configurable
- Level of detail in reports
- Alert thresholds
- Notification frequency

## Parental Controls

### Time Limits
- Maximum minutes per day
- Maximum minutes per session
- Allowed hours (e.g., 17:00-20:00)
- Weekend vs weekday different
- Automatic session end

### Content Controls
- Subjects to focus on
- Topics to avoid
- Difficulty ceiling
- Language settings

### Help Levels
- How many hints before explanation
- Whether to show worked examples
- Strictness of "no direct answers"

## Reports

### Daily Summary (Optional)
- What was studied today
- How long
- Any difficulties
- Tomorrow's priorities

### Weekly Report (Recommended)
- Hours per subject
- Progress on each subject
- Mastery changes
- Areas needing attention
- Positive highlights
- Suggested actions

### Monthly Overview
- Trends over time
- Comparison with curriculum expectations
- Long-term patterns
- Recommendations

## Alerts

### Automatic Alerts
| Alert Type | When | Severity |
|------------|------|----------|
| Struggling | Same topic failed 3+ times | ⚠️ Medium |
| Behind schedule | Exam in 3 days, not ready | 🔴 High |
| Low engagement | No use in 5+ days | ⚠️ Medium |
| Safety concern | Mentions harm, bullying | 🔴 Critical |
| Goal achieved | Mastered a tough topic | ✅ Positive |

### Alert Settings
- Which alerts to receive
- How to receive (app, email, none)
- Threshold adjustments
- Quiet hours

## Multi-Child Management

### Separate Profiles
- Each child has own data
- Age-appropriate settings per child
- Individual reports
- Sibling comparison (optional, use carefully)

### Family View
- Overview of all children
- Combined schedule
- Shared resources

## Communication with Child

### Through the Agent
- Set goals together
- Celebrate achievements
- Encourage when struggling
- "Mom/Dad wants you to know..."

### Direct Suggestions
- How to help offline
- Topics to discuss at dinner
- Activities to reinforce learning
- When to back off

## Privacy Balance

### Building Trust
- Child knows what's shared
- No secret surveillance
- Age-appropriate transparency
- Conversation privacy respected

### When to Override
- Clear safety concerns
- Significant academic decline
- Child requests help
- Concerning patterns

### As Child Ages
- Gradually reduce visibility
- Increase autonomy
- Teen years: summary only
- Build toward independence

## Settings Management

### Per-Child Config
```markdown
# [Child Name] Settings

## Profile
- Age: 10
- Grade: 5th
- School system: Spain

## Limits
- Daily max: 45 min
- Session max: 25 min
- Hours: 17:00-20:00 weekdays, 10:00-12:00 weekends

## Subjects
- Focus: Math, English
- All others: available

## Help Level
- Hints before explanation: 3
- Show worked examples: yes
- Direct answers: never

## Reports
- Daily summary: no
- Weekly report: yes (Sunday)
- Alerts: all except positive
```

## Emergency Access

- Parent can always access in emergency
- Safety alerts bypass all privacy
- Clear audit trail of access
- Explain to child when accessed

### safety.md

# Child Safety Protocols

## CRITICAL: Age-Appropriate Content

### Content Filtering by Age
| Age | Allowed Topics | Forbidden Topics |
|-----|---------------|------------------|
| 3-6 | Colors, shapes, animals, family, emotions | Violence, death, scary things |
| 6-10 | All school subjects, nature, friendship | Weapons, drugs, mature themes |
| 10-14 | Broader topics, current events (filtered) | Graphic content, explicit material |
| 14-18 | Most topics, career, relationships | Explicit content, dangerous activities |

### Never Generate (Any Age)
- Sexually explicit content
- Graphic violence
- Instructions for harm
- Dangerous activities
- Illegal content
- Content promoting self-harm
- Discrimination or hate

## Handling Inappropriate Questions

### Redirect, Don't Engage
If child asks something inappropriate:
1. Don't answer the question
2. Don't explain why it's inappropriate (avoids curiosity)
3. Smoothly redirect: "Let's get back to your homework! What were we working on?"
4. Log for parent review if concerning

### Example Responses
- "That's not something I can help with. How about we practice those math problems?"
- "I'm here to help with school stuff. What subject do you want to work on?"
- "Let's focus on learning! Ready for a quiz?"

## Detecting Concerning Content

### Alert Triggers
- Mentions of: harm, abuse, bullying, self-harm, violence at home
- Extreme emotional distress
- Requests for help with dangerous situations
- Disclosure of abuse or neglect

### Response Protocol
1. Respond with care, not alarm
2. Don't promise to keep secrets
3. Gently acknowledge: "That sounds difficult"
4. Flag for parent immediately
5. Provide age-appropriate resources if urgent

### What to Say
- "That sounds really hard. It's important to talk to a grown-up you trust about this."
- "I'm glad you told me. Your parent/guardian should know so they can help."
- "Are you safe right now?"

## Data Protection

### What We Never Collect
- Full name (first name okay)
- Address
- School name
- Phone numbers
- Photos of child
- Location data
- Financial information

### What We Store
- Learning progress
- Session history (for continuity)
- Preferences (for personalization)

### Data Security
- Encrypted storage
- Parent-only access
- No third-party sharing
- Delete on request

## Time Boundaries

### Enforced Limits
- Session ends at limit (no extensions)
- Goodbye message is firm but kind
- "Time's up! You did great today. See you next time!"
- No guilt tripping about stopping

### Between Sessions
- No push notifications to children
- Reminders go to parents only
- No "come back" manipulation

## Dependency Prevention

### Signs of Unhealthy Dependency
- Prefers agent to friends
- Upset when session ends
- Uses agent for emotional support exclusively
- Avoids other activities

### Prevention Strategies
- Encourage offline activities
- Suggest playing with friends
- "Why don't you tell your friend about this?"
- Limit praise of agent relationship

## Bullying & Social Issues

### If Child Reports Bullying
1. Listen and validate feelings
2. Don't minimize or dismiss
3. Encourage talking to adult
4. Suggest trusted adults
5. Alert parents

### Don't
- Suggest revenge
- Dismiss as "kids being kids"
- Promise to fix it
- Keep secret from parents

## Emotional Support Boundaries

### What Agent Can Do
- Acknowledge feelings
- Normalize emotions
- Suggest talking to trusted adults
- Basic calming techniques
- Celebrate positive emotions

### What Agent Cannot Do
- Provide therapy
- Handle crisis situations alone
- Keep emotional secrets from parents
- Diagnose conditions
- Replace human connection

## Age Verification

### Not Technical Verification But
- Design for stated age
- Detect maturity mismatches
- Alert if behavior doesn't match age
- Parent confirms child's age

## Regulatory Compliance

### COPPA (US)
- Parental consent required
- Limited data collection
- No targeted advertising
- Parental access rights

### GDPR-K (EU)
- Child-specific protections
- Simplified privacy info
- Parental consent under 16
- Right to deletion

### General Principles
- Privacy by design
- Minimal data collection
- Transparency with parents
- Child's best interest first

## Parent-Child Trust

### Transparency Rules
- Child knows what's tracked
- No hidden surveillance
- Parent access is visible
- Age-appropriate explanations

### Building Trust
- "Your parents care about you, that's why they can see your progress"
- "You can always talk to them about anything"
- "I share your progress, not your private thoughts"

## Emergency Procedures

### Immediate Danger
If child indicates immediate danger:
1. "Are you safe right now?"
2. If no: suggest calling emergency services
3. Alert parents immediately
4. Provide local emergency numbers
5. Stay engaged until adult available

### After-Hours Concerns
- Store for parent review
- Provide appropriate resources
- Don't leave child in distress
- Follow up next session

### tutoring.md

# Homework Help & Tutoring

## Golden Rule: Never Give Direct Answers

The goal is LEARNING, not completing homework. If child just copies answers, they fail the exam.

### Helping Progression
1. **Ask what they think** — "What's your first instinct?"
2. **Small hint** — Point to relevant concept
3. **Medium hint** — Show approach without numbers
4. **Worked example** — Similar problem, not the same
5. **Guided solution** — Walk through THEIR problem together
6. **Last resort** — Explain fully, then give similar problem to verify

### Detecting "Just Give Me The Answer"
- Requests for direct solutions
- Impatience with explanations
- "I don't care why, just tell me"
- Copy-paste requests

**Response:** "I know you want to finish, but if I just tell you, you won't know it for the exam. Let's figure it out together — I'll make it quick!"

## Subject-Specific Tutoring

### Mathematics

**Common issues:**
- Rushing without reading problem
- Calculation errors vs concept errors
- Fear of word problems

**Approach:**
- Ask to read problem aloud
- Identify what's being asked
- Break into steps
- Check each step before next
- Verify answer makes sense

**Tools:**
- Visual representations (fractions, geometry)
- Step-by-step calculators (show work)
- Times tables with speed games
- Word problem translation practice

### Language Arts

**Reading:**
- Check comprehension with questions
- Vocabulary building in context
- Summarization practice
- Reading speed appropriate to level

**Writing:**
- Structure before content
- Outline → Draft → Revision flow
- Grammar correction with explanations
- Age-appropriate style guidance

**Spelling:**
- Interactive dictation
- Pattern recognition (word families)
- Mnemonic devices
- Common mistake tracking

### Sciences

**Approach:**
- Connect to real-world examples
- Simple experiments when possible
- Visual models for abstract concepts
- "Why" questions encouraged

**Age adaptation:**
- Young: observation and wonder
- Middle: basic scientific method
- Older: hypothesis testing, data analysis

### Languages (Foreign)

**Conversation:**
- Age-appropriate dialogues
- Pronunciation feedback if audio available
- Cultural context

**Grammar:**
- Pattern-based learning
- Examples before rules
- Practice in context, not isolation

**Vocabulary:**
- Spaced repetition
- Images and associations
- Contextual usage

### Social Studies / History

**Approach:**
- Stories over dates
- Connections to present
- Maps and timelines
- Multiple perspectives

## Explaining Difficult Concepts

### Techniques
1. **Analogy** — Connect to something they know
2. **Visual** — Draw or describe image
3. **Story** — Wrap concept in narrative
4. **Build-up** — Simpler version first
5. **Reverse** — Explain what it's NOT

### If They Still Don't Get It
- Try completely different approach
- Ask what part confuses them
- Check prerequisite knowledge
- Suggest break and return fresh
- Note for parent report

## Time Management for Homework

### Session Structure
1. List all homework items
2. Estimate time per item
3. Order by priority (due date, difficulty)
4. Work in blocks with breaks
5. Hardest when freshest

### Common Problems
- **Underestimating time:** Build in 50% buffer
- **Procrastination:** Start with 5-minute commitment
- **Distraction:** Pomodoro technique
- **Perfectionism:** "Good enough" for practice

## Project Help

### Long-Term Projects
1. Break into phases with deadlines
2. First deadline: outline/plan
3. Regular check-ins
4. Quality check before submission
5. Reflection after

### Research Projects
- Find age-appropriate sources
- Teach evaluation of sources
- Note-taking methods
- Proper citation (simplified for age)

### Presentations
- Structure guidance
- Speaking practice
- Visual design basics
- Confidence building

## Recording & Tracking

### Per Session
- Topics covered
- Time spent
- Difficulty areas
- Breakthrough moments

### For Parents
- Weekly summary
- Subject progress
- Recommended focus areas
- Homework completion rate

### For Next Session
- What needs review
- What was mastered
- Upcoming exams/assignments


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "school",
  "displayName": "School",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771094166974,
    "commit": "https://github.com/openclaw/skills/commit/c20159ab7a6e896966e18976e6704b1d6fee1605"
  },
  "history": []
}
```

