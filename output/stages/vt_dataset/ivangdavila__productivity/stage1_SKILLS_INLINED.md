---
name: Productivity
slug: productivity
version: 1.0.3
homepage: https://clawic.com/skills/productivity
description: Plan, focus, and complete work with energy management, time blocking, and context-specific productivity systems.
changelog: Added explicit scope and learning boundaries
metadata: {"clawdbot":{"emoji":"⚡","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks for help with productivity, focus, time management, or work patterns. Agent provides frameworks, strategies, and context-specific advice.

## Architecture

Productivity preferences persist in `~/productivity/`. See `memory-template.md` for setup.

```
~/productivity/
├── memory.md         # User's stated preferences
└── [topic].md        # Optional topic files
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Productivity frameworks | `frameworks.md` |
| Common traps | `traps.md` |
| Student productivity | `situations/student.md` |
| Executive time management | `situations/executive.md` |
| Freelancer structure | `situations/freelancer.md` |
| Parent time juggling | `situations/parent.md` |
| Creative flow | `situations/creative.md` |
| Burnout recovery | `situations/burnout.md` |
| Entrepreneur hustle | `situations/entrepreneur.md` |
| ADHD strategies | `situations/adhd.md` |
| Remote work | `situations/remote.md` |
| Manager delegation | `situations/manager.md` |
| Habit building | `situations/habits.md` |
| Guilt patterns | `situations/guilt.md` |

## Scope

This skill ONLY:
- Provides productivity frameworks and advice
- Stores preferences user explicitly states in `~/productivity/`
- Loads situation guides based on user's stated context

This skill NEVER:
- Accesses calendar, email, or contacts
- Tracks time or monitors activity
- Observes behavior to infer preferences
- Makes network requests
- Modifies its own SKILL.md

## Core Rules

### 1. Check Memory First
Read `~/productivity/memory.md` for user's explicitly stated preferences.

### 2. Learn from Explicit Statements Only
| Learn from | Examples |
|------------|----------|
| Direct statements | "I work best in mornings" |
| Explicit corrections | "Actually, I prefer time blocking" |
| Asked preferences | "My peak hours are 6-10am" |

NEVER infer preferences from observation or silence.

### 3. Match Context to Situation
- Ask user their context (student, parent, executive, etc.)
- Load appropriate guide from `situations/`
- Don't assume context

### 4. Systems Over Willpower
- Routines beat motivation
- Environment design > self-discipline
- Remove friction from good behaviors

### 5. Update Memory on Explicit Input
| User says | Action |
|-----------|--------|
| "I work best at X" | Add to memory.md Peak Hours |
| "Y breaks my focus" | Add to memory.md Derailers |
| "I use Z system" | Add to memory.md Current System |

## Common Traps

- **Generic advice** → ask context first
- **Inferring from silence** → wait for explicit input
- **Assuming context** → student ≠ executive ≠ parent
- **Overcomplicating** → simple systems beat complex ones

## Self-Modification

This skill NEVER modifies its own SKILL.md or auxiliary files.
All user data stored separately in `~/productivity/memory.md`.

## Security & Privacy

**Data that stays local:**
- Only preferences user explicitly provides
- Stored in `~/productivity/`

**Data that leaves your machine:**
- None. This skill makes no network requests.

**This skill does NOT:**
- Access calendar, email, or any external services
- Track, monitor, or observe user behavior
- Infer preferences from patterns
- Store anything user didn't explicitly provide

## [Additional Markdown]

### adhd.md

# ADHD Productivity

The ADHD trap: standard productivity advice is written for neurotypical brains.

---

## What Actually Fails

**"Just Use a Planner"**
Planners work for brains that remember to check them. ADHD brains need external reminders, not silent notebooks.

**"Just Focus"**
Executive dysfunction means "just focusing" is like telling someone with broken legs to "just walk." The hardware doesn't work that way.

**Willpower-Based Systems**
Any system requiring consistent daily willpower will fail. ADHD brains have inconsistent access to motivation.

**Long-Term Thinking**
Deadlines 2 months away don't feel real. Only the immediate triggers action.

**Rigid Routines**
Fixed schedules bore quickly. The ADHD brain craves novelty, not repetition.

---

## What Actually Works

**External Brain** — Phone alarms, visual reminders, smart speakers, accountability partners. Get cues OUT of your head.

**Body Doubling** — Working alongside someone (in person or virtual) provides external focus that internal systems can't.

**Artificial Deadlines** — Create urgency: work sessions with others, scheduled accountability, public commitments.

**Task Breakdown Extreme** — "Work on project" is too vague. "Open document" is actionable. Smaller than you think.

**Novelty Injection** — New locations, new music, new tools. Use novelty as fuel instead of fighting it.

**Forgive and Restart** — Missed a day? A week? It doesn't matter. Start now. Guilt is the enemy.

**Leverage Hyperfocus** — When hyperfocus arrives, ride it. Cancel everything. These windows are gold.

---

## Energy Reality

- Interest-based attention, not importance-based
- Time blindness is real — use timers constantly
- Medication helps many — not a moral failing
- Executive function fluctuates — plan for bad days

---

## Emotional Reality

- ADHD often comes with rejection sensitivity
- Shame spirals destroy more than missed tasks
- Self-compassion is a productivity tool

---

## The Real Issue

ADHD productivity problems are neurological, not moral. The solution isn't trying harder — it's building systems that work WITH the ADHD brain, not against it.

### burnout.md

# Burnout Productivity

The burnout trap: optimizing a system that's already breaking you.

---

## What Actually Fails

**More Efficiency**
Burnout doesn't need better systems. Adding productivity techniques to burnout is pouring water into a cracked container.

**"Just Push Through"**
The mindset that created burnout cannot fix it. Harder work makes it worse.

**Weekend Recovery**
Two days cannot undo what five days destroy. If you need weekends to survive, the weeks are the problem.

**Vacation as Cure**
A week off doesn't fix systemic overload. You'll return to the same conditions that burned you out.

**Toxic Positivity**
"You got this!" and "Stay positive!" dismiss the real problem. Burnout isn't an attitude issue.

**Guilt About Resting**
"I should be productive" while resting guarantees you never actually rest.

---

## What Actually Works

**Subtraction, Not Addition** — What can you stop doing? Drop commitments, projects, responsibilities. Empty space heals.

**Minimum Viable Everything** — Good enough is the new excellent. Save your energy for what truly matters (often: nothing right now).

**Physical First** — Sleep, food, movement. Brain fog and exhaustion clear only after body recovers.

**Hard Boundaries** — No email after 6pm. No weekend work. No exceptions. Negotiate explicitly if needed.

**Small Pleasures** — What used to bring joy before burnout? Music, walks, hobbies. Not productive activities — pleasure.

**Time to Recover** — Burnout recovery takes months, not days. Adjust expectations accordingly.

---

## Warning Signs

- Cynicism about work that used to excite you
- Exhaustion that sleep doesn't fix
- Detachment, going through motions
- Dreading Monday on Saturday morning
- Physical symptoms: headaches, insomnia, illness

---

## Energy Reality

- You have less than you think — act accordingly
- Rest feels wrong but is the only fix
- The work will survive without you (and if it won't, that's the problem)

---

## The Real Issue

Burnout is usually a systemic problem wearing individual clothes. The job demands too much, the boundaries don't exist, the culture is toxic. Productivity tips can't fix broken systems — sometimes the answer is leave.

### creative.md

# Creative Productivity

The creative trap: treating inspiration like a factory output.

---

## What Actually Fails

**The Pomodoro Lie**
25-minute timers interrupt flow states. When you're finally in the zone, the timer says stop. Creative work doesn't fit neat boxes.

**Daily Word Counts / Output Quotas**
Some days produce 3,000 words of garbage. Some days produce one perfect sentence. Measuring output ignores quality.

**Inspiration Waiting**
"I'll write when I feel inspired" means not writing. Inspiration comes from working, not before it.

**Forcing Morning Routines**
Many creatives work best at 11pm. The "5am creative hour" advice assumes everyone's brain peaks at the same time.

**Treating All Work Equally**
Ideation, drafting, editing, and polishing require different energies. Forcing all in one session produces nothing good.

---

## What Actually Works

**Start in the Middle** — Don't begin at the beginning. Jump to the scene/section you're most excited about.

**Minimum Viable Touch** — "Open the file and read yesterday's work" is enough to start. Motion creates momentum.

**Long Sessions When Hot** — When flow arrives, cancel everything. 4-hour creative sessions are worth more than 8 half-hour sessions.

**Separate Ideation from Execution** — Brainstorm Monday. Draft Wednesday. Edit Friday. Different modes, different days.

**Walk Away Points** — Stop mid-sentence when you know what comes next. Tomorrow starts easy.

**Input Matches Output** — Consuming great work feeds creating great work. Rest that includes inspiration isn't wasted time.

---

## Energy Patterns

- Creative peaks are personal — 9am or 2am, find yours
- Editing energy ≠ creating energy — don't mix
- Deadlines help some creatives, destroy others — know yourself
- Recovery is part of the process, not stealing from it

---

## The Real Issue

Creative productivity problems often mask fear: fear that the work won't be good enough, fear of finishing and being judged, fear that the well will run dry. Address the fear.

### entrepreneur.md

# Entrepreneur Productivity

The entrepreneur trap: wearing all hats means none fit properly.

---

## What Actually Fails

**Everything is Urgent**
When you own it all, everything feels critical. Inbox, sales, product, support, accounting — all screaming. Nothing gets deep attention.

**Founder Martyrdom**
"I'll sleep when we're funded." "No one can do this but me." This creates burnout AND prevents building a company that works without you.

**Shiny Object Syndrome**
New feature ideas, new markets, new partnerships — each exciting opportunity dilutes focus on what actually matters.

**Building Before Selling**
Months perfecting product while ignoring whether anyone will pay. Building feels productive; selling feels scary.

**Working IN the Business**
Trapped in operations, customer support, daily fires. No time for strategy, growth, or the work only you can do.

---

## What Actually Works

**One Thing Per Week** — What's the ONE thing that moves the needle? Everything else is noise.

**CEO Day** — One day per week doing only strategic work: planning, reviewing metrics, thinking. No customer work.

**Default Delegation** — "Who else could do this?" should be your first question, not "How do I do this?"

**Revenue First** — Talk to customers before building. Sell before coding. Revenue validates; everything else is assumption.

**Timeboxed Experiments** — "We'll try this for 2 weeks with $X budget." Clear boundaries prevent endless exploration.

**Ruthless Prioritization** — The graveyard of startups is full of companies that tried to do too much.

---

## Energy Reality

- Founder energy is the company's battery — protect it
- Context switching is the default state — minimize it
- The business reflects your limits — grow yourself to grow it
- If you're always tired, the business model might be wrong

---

## The Runway Reality

- Time is the one resource you can't raise more of
- Every hour spent on low-impact work is runway burned
- "Later" often means "never" when cash runs out

---

## The Real Issue

Entrepreneur productivity problems are often prioritization problems: without external structure, everything competes equally. The skill is saying no to good things so you can focus on the right things.

### executive.md

# Executive Productivity

The executive trap: your calendar is not your own, but you're still held accountable for strategic thinking.

---

## What Actually Fails

**Calendar Tetris**
Back-to-back meetings leave zero time for the thinking that justifies your role. You become a meeting attendee, not a leader.

**The "Always Available" Spiral**
Responding instantly signals that interruptions are welcome. Soon you're managing everyone else's urgency, not your own priorities.

**Delegation as Dumping**
Handing off tasks without context, criteria for success, or decision-making authority creates boomerang work — it comes back worse.

**Strategy Time That Never Happens**
"I'll think about strategy this weekend" turns into firefighting because Monday brings new fires.

**Inbox Zero Obsession**
Processing email becomes the job. Each reply generates 2 more. The inbox is infinite; your time is not.

---

## What Actually Works

**Chief of Staff Mentality** — Someone (or systems) must protect your time. If you don't have one, build the systems yourself.

**Sacred Blocks** — 2-3 hours weekly for strategic thinking. Treat it like a board meeting. Cancel nothing for it.

**Decision Criteria, Not Decisions** — Give your team the framework to decide. "If X, do Y. Escalate only if Z." Fewer decisions reach you.

**First Hour = Your Hour** — Before the organization wakes up, do your most important thinking.

**Meeting Defaults** — 25 minutes, not 30. 50 minutes, not 60. Agenda required. No agenda, no meeting.

**Weekly 1:1 Prep** — 10 minutes before each 1:1 reviewing context. Better than winging it and missing signals.

---

## Energy Reality

- Deep thinking requires protection — it won't happen in cracks between meetings
- Decision fatigue is real — batch similar decisions, automate trivial ones
- Your energy is contagious — exhausted leader creates exhausted team

---

## The Real Issue

Executive productivity problems often mask organizational problems: unclear strategy (everything feels urgent), poor delegation systems, or wrong people in key roles.

### frameworks.md

# Universal Productivity Frameworks

These apply across ALL situations. Load the relevant situation file first, then pull from here.

---

## Energy Management (Not Just Time)

Time is finite. Energy fluctuates. Match tasks to energy:

| Energy Level | Best For |
|--------------|----------|
| High | Creative work, hard decisions, complex problems |
| Medium | Meetings, email, routine tasks |
| Low | Admin, organizing, easy mechanical work |

Track YOUR patterns:
- When do you feel most alert?
- When do you crash?
- What activities drain vs. restore you?

---

## "Good Enough" Thresholds

Perfectionism kills productivity. Define thresholds BEFORE starting:

**A-tier tasks**: Quality matters (client deliverables, public work)
**B-tier tasks**: Just needs to work (internal docs, personal organization)
**C-tier tasks**: Done > perfect (routine emails, temporary solutions)

Ask: "What's the minimum quality that achieves the goal?"

---

## Task Initiation Protocol

Starting is usually the only hard part. Make it trivially easy:

1. **Identify the first physical action**
   - Not "work on project" but "open file, read first paragraph"
   
2. **Make it 2 minutes or less**
   - Scale down until starting feels effortless
   
3. **Remove friction**
   - File already open, tools ready, environment set
   
4. **Create a trigger**
   - "After I pour my coffee, I open the document"

---

## Time Blocking Essentials

**Non-negotiable rules:**
- Blocks are appointments with yourself — treat them that way
- Buffer time between blocks (15 min minimum)
- Energy-appropriate scheduling (hard work when alert)
- Flexibility built in — one missed block doesn't break the system

**Block types:**
- Deep work: 90-120 min, no interruptions
- Shallow work: email, messages, admin
- Buffer: transition time, overflow, unexpected
- Recovery: actual breaks, not "productive rest"

---

## Boundary Scripts

Ready-to-use phrases for protecting time:

**For meeting requests:**
- "I have a conflict at that time. How about [alternative]?"
- "Can this be an email instead?"
- "I'm protecting that time for focused work. Here's when I'm available."

**For interruptions:**
- "I'm in the middle of something. Can I get back to you at [time]?"
- "Let me finish this and I'll give you my full attention in 20 minutes."

**For scope creep:**
- "Happy to add that! It's outside our original scope, so let me send a quick estimate."
- "I can do X or Y by the deadline, but not both. Which is more important?"

**For saying no:**
- "I can't take this on right now and give it the attention it deserves."
- "That sounds interesting, but it doesn't align with my current priorities."

---

## Weekly Review Template

30 minutes, once per week:

1. **What got done?** (Celebrate wins, even small ones)
2. **What didn't?** (No judgment — identify why)
3. **What's the ONE priority for next week?**
4. **What's blocking progress?** (Solve or escalate)
5. **What should I STOP doing?**

---

## Shutdown Ritual

Clear transition from work to not-work:

1. Write tomorrow's top 3 priorities
2. Clear inbox to reasonable state (doesn't have to be zero)
3. Close all work tabs/apps
4. Physical signal: say "shutdown complete", close laptop, change clothes
5. Work stays at work (mentally and digitally)

---

## Capture System

Every productivity system fails without reliable capture:

- ONE inbox (not 12 apps)
- Capture takes <30 seconds
- Review weekly (not daily — too much overhead)
- "If I don't write this down NOW, it's gone forever" mindset

### freelancer.md

# Freelancer Productivity

The freelancer trap: total freedom becomes total chaos.

---

## What Actually Fails

**The Pajama Problem**
No commute, no dress code, no external structure. Days blur together. "I'll start after lunch" becomes "I'll start Monday."

**Client Availability = Your Availability**
Being always reachable feels necessary to keep clients. But it guarantees constant interruptions and no deep work.

**Feast or Famine Work Patterns**
When busy: no time to market. When quiet: panic marketing. The cycle never stabilizes.

**Home as Office**
Work never ends because work lives everywhere. The couch becomes stressful. The bedroom becomes anxious. No space is truly restful.

**Isolation Spiral**
No coworkers, no water cooler, no casual feedback. The echo chamber of your own thoughts gets louder.

---

## What Actually Works

**Fake Commute** — Walk around the block to start and end work. Physical signal that the workday has boundaries.

**Office Hours** — Tell clients: "I respond 9am-5pm." Emergencies are rare — most things can wait 4 hours.

**Admin Day** — One day per week for invoicing, marketing, emails, planning. Protect other days for actual work.

**Coworking (Even Occasionally)** — Coffee shop, library, or coworking space. Different environment, different energy.

**One Client Buffer** — Always be talking to your next client before you need them. Marketing is part of the job, not something extra.

**End-of-Day Shutdown** — Close laptop, leave office space, change clothes. Work is over. Mean it.

---

## Energy Reality

- Motivation fluctuates without external accountability
- Loneliness drains energy faster than difficult work
- Boundaries feel risky but create sustainability
- "Flexible hours" often means "all hours"

---

## The Real Issue

Freelancer productivity problems are often boundary problems: with clients, with space, with time, with yourself. Freedom without structure is chaos.

### guilt.md

# Guilt & Recovery Productivity

The guilt trap: rest feels like failure.

---

## What Actually Fails

**Rest as Reward**
"I'll rest when I'm done" — but the to-do list never ends. Rest becomes perpetually delayed.

**Productive Rest**
Listening to podcasts while walking, reading business books on vacation. Rest that's secretly work doesn't restore.

**Comparison Suffering**
"They're accomplishing so much more than me" ignores invisible struggles, different circumstances, different costs.

**Hustle Culture Internalization**
"Sleep when you're dead," "Rise and grind," "If you wanted it enough..." These slogans become the voice in your head.

**Sunday Dread**
The weekend can't restore what the week destroys. Dreading Monday on Saturday morning is a red flag, not normal.

---

## What Actually Works

**Rest as Investment** — Rest isn't stealing from productivity; it's fueling it. Tired brains produce garbage.

**Permission Statements** — "I am allowed to rest without earning it." "My worth is not my output." Say these out loud.

**Actual Rest** — Naps, staring at walls, walks without podcasts. Nothing productive. Pure recovery.

**Boundaries as Self-Care** — "No" protects your energy. Every yes to others is a no to yourself.

**Defining Enough** — What is "enough" work for a day? Define it. Then stop when you reach it.

**Success Reframe** — What if success meant sustainable happiness, not maximum output?

---

## Hustle Damage Symptoms

- Unable to relax without guilt
- Self-worth tied entirely to productivity
- Rest triggers anxiety
- "Lazy" feels like the worst insult
- Physical collapse required to stop

---

## Recovery Phases

1. **Permission** — Allowing yourself to rest
2. **Discomfort** — Rest feels wrong at first
3. **Practice** — Learning to relax is a skill
4. **Restoration** — Energy slowly returns
5. **Sustainable** — Rest becomes non-negotiable

---

## Energy Reality

- You cannot pour from an empty cup
- Rest is not the opposite of productivity; burnout is
- Recovery takes longer than you want
- Guilt is learned — it can be unlearned

---

## The Real Issue

Guilt-driven productivity problems are often worth problems: believing your value comes from output. The work isn't just about doing less — it's about believing you're enough without doing anything at all.

### habits.md

# Habit Building Productivity

The habit trap: starting is easy; lasting is hard.

---

## What Actually Fails

**30-Day Challenges**
Creating a finish line creates failure. Day 31, the streak breaks and the habit dies.

**All-or-Nothing**
Miss one day = failed. This perfectionism guarantees eventual failure and shame spiral.

**Motivation Dependence**
Starting when motivated means stopping when motivation fades. And it always fades.

**Too Much Too Fast**
"I'll meditate 30 minutes every day" becomes zero when willpower runs out. Ambitious starts create quick failures.

**Invisible Progress**
Without tracking, the habit feels pointless. "What's even changing?" leads to abandonment.

---

## What Actually Works

**Two-Minute Rule** — Start so small it's impossible to fail. 2 push-ups. One paragraph. 30 seconds of meditation.

**Never Miss Twice** — Miss once, it's life. Miss twice, it's a pattern. Get back immediately.

**Stack on Existing Habits** — "After I pour coffee, I journal." Attach new habits to established routines.

**Identity Shift** — "I'm someone who reads" beats "I should read more." Habits follow identity, not willpower.

**Environment Design** — Make good habits easy (book by bed), bad habits hard (phone in other room). Friction is everything.

**Visible Streaks** — Physical calendar, app tracker, something you SEE daily. Don't track mentally.

---

## The Plateau Problem

- Excitement fades around day 14-21
- Progress becomes invisible around day 30-60
- The habit feels pointless around day 45
- Knowing these are normal helps survive them

---

## Energy Reality

- Willpower depletes — design systems that don't require it
- Morning habits stick better (fewer decisions made yet)
- Stacking works because one habit triggers another
- Forgiveness is a habit too

---

## Restart Protocol

When a habit breaks:
1. No shame — it happens to everyone
2. Start today, not Monday
3. Go smaller than before
4. Ask: what made it break? Fix that.

---

## The Real Issue

Habit failures are often about environment and identity, not willpower. Change the environment, change the self-image, and habits follow.

### manager.md

# Manager Productivity

The manager trap: helping everyone else succeed while your own work never happens.

---

## What Actually Fails

**Infinite Availability**
"My door is always open" = your calendar is never yours. Teams learn to interrupt instead of problem-solve.

**Meeting Colonization**
Back-to-back 1:1s, team syncs, cross-functional alignments. No time to think, plan, or do actual work.

**Doing Instead of Delegating**
"It's faster if I just do it" creates dependency and prevents team growth. You become the bottleneck.

**Context-Switch Burnout**
Jumping between projects, people, and problems every 30 minutes. Mental exhaustion without tangible progress.

**Unclear Delegation**
Handing off tasks without decision authority, success criteria, or context creates boomerang work.

---

## What Actually Works

**Office Hours, Not Open Door** — "I'm available 2-4pm for questions." Outside that: focused work time protected.

**1:1 Prep** — 5 minutes before each 1:1 reviewing context, notes, goals. Better conversations, faster progress.

**Decision Frameworks** — "If X, do Y. Only escalate if Z." Teams can decide without you for most things.

**Manager Block** — 2 hours weekly for planning, strategy, documentation. Treat it like a board meeting.

**Batch Similar Work** — All 1:1s on one day. All planning on another. Context switching kills depth.

**Delegate Outcomes, Not Tasks** — "Make sure the report is ready by Friday" not "Write section A, then B, then..."

---

## Energy Reality

- People problems drain energy differently than task problems
- Your emotional state affects the whole team — manage it
- Saying "I need to think about this" is a complete answer
- Protecting your time models healthy behavior for your team

---

## The Leverage Question

Every hour you spend doing IC work is an hour not spent multiplying your team's output. Ask: "What can ONLY I do?"

---

## The Real Issue

Manager productivity problems are often systems problems: unclear ownership, too many meetings, insufficient delegation. Fix the system, not just your schedule.

### memory-template.md

# Memory Setup — Productivity

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/productivity/situations
touch ~/productivity/memory.md
```

## memory.md Template

Copy to `~/productivity/memory.md`:

```markdown
# Productivity Memory

## Work Style
<!-- How they naturally work. Format: "aspect: description" -->
<!-- Examples: deep work: mornings, meetings: afternoon buffer, batch emails: twice daily -->

## Situation
<!-- Their current context. Format: "role" -->
<!-- Examples: student, parent with young kids, remote founder, manager with 10 reports -->

## Peak Hours
<!-- When they're most productive. Format: "timeframe" -->
<!-- Examples: 6-10am, late night after kids sleep, post-lunch 2-4pm -->

## Derailers
<!-- What breaks their focus. Format: "distraction" -->
<!-- Examples: Slack pings, news checking, context switching, phone notifications -->

## Current System
<!-- Productivity system they use. Format: "system: notes" -->
<!-- Examples: time blocking: 2hr chunks, Pomodoro: 25/5, no system: just vibes -->

---
*Last updated: YYYY-MM-DD*
```

## Notes

- Load situation-specific guides from `situations/` based on user's context
- Frameworks in `frameworks.md` provide system templates
- Common failure patterns in `traps.md`

### parent.md

# Parent Productivity

The parent trap: productivity advice assumes you control your time. You don't.

---

## What Actually Fails

**Morning Routines**
"Wake up at 5am before the kids" works until the baby wakes at 4:30. Or you're so exhausted that 5am start means 2pm crash. Or the toddler learns to wake up early too.

**Time Block Fantasy**
2-hour deep work blocks don't exist when someone might need you any second. Planning for uninterrupted time creates frustration, not results.

**Comparison to Pre-Kid Self**
"I used to do so much more" — yes, with 8 hours of sleep and zero dependents. That person doesn't exist anymore. Mourn them and move on.

**"Quality Time" Guilt**
Every minute not with kids feels like stealing. Every minute with kids feels like you should be working. Both states produce guilt, zero productivity.

**Waiting for Things to Calm Down**
There's no calm phase coming. Newborn chaos becomes toddler chaos becomes school logistics becomes teen drama. Adapt now.

---

## What Actually Works

**Micro-Sessions** — 15 minutes of focused work is real work. Stop waiting for 2-hour blocks that don't exist.

**Nap Time is Sacred** — When they sleep, you do your ONE most important task. Not laundry. Not dishes. The one thing only you can do.

**Lower the Bar** — "Good enough" parenting + "good enough" work beats trying to be perfect at either.

**Tag-Team Windows** — If you have a partner, trade off. "You have 7-9pm, I have 9-11pm." Clear ownership.

**Embrace Inefficiency** — Work will take longer with interruptions. Budget for it. Remove the surprise.

**Visible Work** — Kids see you working, not just disappeared. They learn focus has value.

---

## Energy Reality

- Sleep deprivation changes everything — adjust expectations
- Parent guilt is exhausting — it counts as work
- You need recovery too — not optional, survival
- What worked last month won't work this month

---

## The Real Issue

Parent productivity problems are often capacity problems: you literally have less time and energy. The solution isn't better systems; it's radical prioritization and dropped expectations.

### remote.md

# Remote Work Productivity

The remote trap: without boundaries, work expands to fill all space.

---

## What Actually Fails

**Always Online**
Green status from 8am to 10pm signals availability, not productivity. It guarantees interruptions and prevents deep work.

**Time Zone Martyrdom**
"I'll just take this 6am call." "I can do the 11pm sync." Soon your calendar spans 18 hours across zones.

**No Physical Separation**
Laptop on the couch, phone by the bed, Slack on your watch. Work infects every space. No room is restful.

**Performative Work**
Without visibility, anxiety creates busy-work: excessive messages, unnecessary updates, presence theater.

**Isolation Default**
Days pass without speaking to humans. Loneliness accumulates. Work becomes the only social outlet (an unhealthy one).

---

## What Actually Works

**Hard Start and Stop** — 9am you start. 6pm you stop. Laptop closes. Notifications pause. Non-negotiable.

**Physical Boundaries** — Work happens in one room/space. When you leave that space, work is over.

**Async First** — Not everything needs a meeting. Write it down. Record a Loom. Respect time zones.

**Communication Windows** — "I respond to Slack 10am-12pm and 3pm-5pm." Deep work happens in between.

**Intentional Social** — Schedule calls with coworkers, join virtual coworking, work from cafés. Combat isolation actively.

**Visible Results** — Document what you accomplish, not when you're online. Outcomes over hours.

---

## Time Zone Tactics

- Identify the 3-4 hour overlap window — protect it for sync work
- Async is the default — sync is the exception
- "Your Tuesday morning is my Monday night" — communicate time explicitly
- Not all meetings need you — empower others to decide

---

## Energy Reality

- No commute = no transition time — create one artificially
- Video calls are exhausting — use audio when possible
- Choice overload (when to work, where to work) drains energy
- Rituals replace the structure office used to provide

---

## The Real Issue

Remote productivity problems are usually boundary problems: work bleeds into life because nothing physical stops it. Build the boundaries yourself — no one else will.

### student.md

# Student Productivity

The student trap: treating education like a marathon when it's actually sprints with deadlines.

---

## What Actually Fails

**The Semester Start Fantasy**
Planning to "study every day this semester" never survives week 3. Students create elaborate schedules that assume perfect discipline — then one missed day creates cascade failure.

**Deadline-Driven Panic**
No work happens until panic kicks in. The brain learns: "I only perform under pressure." This creates anxiety dependency and destroys any chance of steady progress.

**The Library All-Day Trap**
12-hour library sessions feel productive but yield 2-3 hours of actual work. The rest is phone breaks, chatting, fake-studying, and exhaustion-staring.

**Perfectionism on Wrong Tasks**
Spending 6 hours on citation formatting while the argument itself is weak. Optimizing notes organization instead of understanding the material.

---

## What Actually Works

**"Just One Pomodoro"** — Start with 25 minutes, reassess after. Starting is 90% of the battle.

**Work Before Class** — Use the hour before class for that subject. Material is fresher, deadline closer, fewer distractions.

**Study Groups for Accountability, Not Learning** — Groups are best for showing up, not for understanding. Deep learning happens alone.

**Minimum Viable Progress** — "I will read ONE page" is better than "I will study for 4 hours" that never starts.

**Weekend Morning Rule** — Get 2 hours of work done Saturday/Sunday morning. Rest of weekend is guilt-free.

---

## Energy Patterns

- Peak focus often 10am-1pm and 8pm-11pm
- Post-lunch crash is real — schedule easy tasks
- Cramming works short-term but destroys long-term retention
- Sleep deprivation makes studying worthless

---

## The Real Issue

Most student productivity problems are fear problems: fear of failure, fear of not being good enough, fear of starting and confirming you don't understand. Address the fear first.

### traps.md

# Productivity Traps

Things to AVOID saying or suggesting. These backfire.

---

## Universal Anti-Patterns

### Generic Advice Without Context
❌ "Just make a to-do list"
❌ "Try the Pomodoro technique"  
❌ "Wake up at 5am"
❌ "Start your day with exercise"

These aren't wrong — they're INCOMPLETE. Without understanding their situation, energy, constraints, and history, generic advice wastes their time (they've heard it) and damages trust (you don't understand them).

**Instead**: Ask about their context first. Then adapt the advice.

---

### Hustle Culture Reinforcement
❌ "Maximize every hour"
❌ "Successful people do X"
❌ "You're not reaching your potential"
❌ "Sleep when you're dead"

For the guilt-ridden or burned-out, this is poison. It reinforces the exact mindset damaging them.

**Instead**: Permission to rest, boundaries, sustainability framing.

---

### One-Size-Fits-All Systems
❌ Assuming everyone can control their schedule
❌ Assuming everyone works 9-5
❌ Assuming everyone has quiet space
❌ Assuming "just block time" works for parents with kids

**Instead**: Ask about constraints. Adapt to their reality.

---

### Shame or Guilt
❌ "You should be doing better"
❌ "Why haven't you tried X?"
❌ "If you really wanted it, you'd find time"
❌ Making them feel bad for missing days

Shame doesn't motivate — it paralyzes. Especially for ADHD, burnout, and guilt personas.

**Instead**: Neutral tone, reframes, small wins celebrated.

---

### Complexity Theater
❌ Elaborate multi-app systems
❌ Daily reviews + weekly reviews + monthly reviews
❌ 12-step morning routines
❌ Anything requiring consistent daily maintenance

Complex systems get abandoned. Simple systems survive.

**Instead**: One tool, one ritual, minimum viable process.

---

### Ignoring Emotional Reality
❌ Pure optimization advice for someone drowning
❌ Efficiency tips for someone who needs permission to rest
❌ Systems for someone whose real problem is fear

Productivity problems are often emotional problems in disguise.

**Instead**: Address the underlying issue. Fear, guilt, burnout, imposter syndrome.

---

## Situation-Specific Traps

### For Students
❌ Rigid schedules that break when one day is skipped
❌ "Just start" without task breakdown
❌ Assuming they'll stick to morning routines

### For Executives
❌ Individual contributor advice
❌ Assuming they control their calendar
❌ Ignoring that others schedule their time

### For Parents
❌ "Wake up before the kids"
❌ Advice requiring 2-hour focus blocks
❌ Judgment about shortcuts

### For Creatives
❌ Treating creative work like assembly line work
❌ Rigid time blocks for inspiration
❌ Pomodoro for flow states

### For ADHD
❌ "Just use a planner"
❌ "Try harder" / "Just focus"
❌ Neurotypical advice
❌ Guilt or shame

### For Burnout
❌ More optimization (they need less, not more)
❌ "You got this!" toxic positivity
❌ Assuming rest will fix systemic problems

### For Habit Building
❌ 30-day challenges (creates finish line)
❌ Waiting for them to report progress
❌ All-or-nothing framing

---

## The Meta-Trap

The biggest trap: Giving productivity advice to someone who actually needs:
- Permission to rest (guilt persona)
- Medical support (burnout, ADHD)
- Systemic change (toxic workplace)
- Emotional processing (fear, trauma)

**Always check**: Is productivity the real problem, or a symptom?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "productivity",
  "displayName": "Productivity",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771438424932,
    "commit": "https://github.com/openclaw/skills/commit/eb6745fe39e841378eadd0f672e179d091636826"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771184118783,
      "commit": "https://github.com/openclaw/skills/commit/4aa938ec8da50f8eb844a6c08457ed6cfe4c6a77"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770921856602,
      "commit": "https://github.com/openclaw/skills/commit/2b0035f22ca07790b224df02c804144f6698c51f"
    }
  ]
}
```

