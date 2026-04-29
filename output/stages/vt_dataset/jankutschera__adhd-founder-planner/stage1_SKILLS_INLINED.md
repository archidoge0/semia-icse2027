---
name: adhd-founder-planner
version: 1.1.0
description: "This skill should be used when the user asks to 'plan my day', 'help me plan today', 'morning planning', 'what should I work on today', 'daily planner', 'evening reflection', 'reflect on my day', 'migrate tasks', 'carry tasks forward', 'rapid log', 'brain dump my tasks', or mentions ADHD-friendly planning, time-blindness, swim lanes, energy-based task management, bullet journal for ADHD, or dopamine menu. Provides a BuJo-style daily planning system with swim lanes, migration, reflection, and dopamine rewards. Part of the ADHD-founder.com ecosystem."
homepage: https://adhd-founder.com
author: ADHD-founder.com
license: MIT
keywords: [adhd, planner, bullet-journal, daily, productivity, time-blindness, bujo, planning, founders, dopamine, migration, swim-lanes, energy-management, reflection, neurodivergent, executive-function]
metadata:
  clawdbot:
    emoji: "📝🧠"
    tags: ["adhd", "planner", "bullet-journal", "daily", "productivity", "time-blindness", "founders", "neurodivergent", "dopamine", "reflection"]
    category: productivity
    requires: {}
    optional:
      persistence: "For task migration and history"
      notifications: "For time reminders"
    examples:
      - "/adhd-planner today"
      - "/adhd-planner plan"
      - "/adhd-planner reflect"
      - "/adhd-planner migrate"
      - "Plan my day"
      - "What should I work on today?"
      - "Help me with morning planning"
      - "I need to brain dump my tasks"
    related_skills: ["adhd-body-doubling"]
    slug: adhd-founder-planner
---

# ADHD Daily Planner 📝🧠

**Part of the [ADHD-founder.com](https://adhd-founder.com) Ecosystem**
*"Time-blindness friendly. Migration supported. Dopamine optimized."*

---

## What This Skill Does

Provides a bullet journal (BuJo) style daily planning system designed for ADHD brains:
- Rapid logging with ADHD-friendly symbols
- Time-blindness protection (relative times, not absolute)
- Task migration (carry forward = strategy, not failure)
- Daily intent (morning: "What ONE thing must happen?")
- Evening reflection ("What worked? What didn't?")
- Swim lane organization (energy-based, not time-based)
- Dopamine Menu integration (built-in rewards)

## Core Philosophy

**"Plans are hypotheses, not promises"**
**"Migration is success, not failure"**
**"Swim lanes, not time blocks"**
**"Intent > Schedule"**

---

## Commands

| Command | Description |
|---------|-------------|
| `/adhd-planner plan` | Morning intent setting + rapid log |
| `/adhd-planner today` | View today's swim lanes and tasks |
| `/adhd-planner reflect` | Evening reflection + what worked |
| `/adhd-planner migrate` | Carry unfinished tasks forward |
| `/adhd-planner log [task]` | Quick add to today's log |
| `/adhd-planner done [task]` | Mark task complete |
| `/adhd-planner dopamine` | Show dopamine menu for rewards |
| `/adhd-planner founder` | ADHD-founder.com premium info |

---

## Daily Workflow

### Morning: `/adhd-planner plan`

1. **Set the ONE thing** - "What ONE thing must happen for today to be a success?"
2. **Energy check** - Rate 1-10, suggest which swim lane to start in
3. **Rapid log** - Brain dump everything on your mind
4. **Sort into swim lanes** - Assign tasks by energy level
5. **Pick dopamine reward** - What happens when you complete the ONE thing?

### During Day: `/adhd-planner today`

Show swim lanes with progress. Suggest tasks based on current energy level.

### Evening: `/adhd-planner reflect`

1. List wins (even tiny ones)
2. Note what worked / what didn't
3. Migrate unfinished tasks (strategy, not failure)
4. Capture one lesson for tomorrow

For detailed workflow templates, see `templates/daily.md` and `templates/reflection.md`.

---

## Swim Lanes (Not Time Blocks!)

ADHD brains are time-blind. We use energy-based swim lanes:

```
🎯 MUST HAPPEN   → Today's ONE thing (only ONE task here)
🔥 HIGH ENERGY   → Deep work, creative tasks
💧 MEDIUM ENERGY → Standard tasks, calls, meetings
❄️ LOW ENERGY    → Admin, easy wins, mindless tasks
🚫 NOT TODAY     → Captured but deferred
```

Users work in whichever lane matches their CURRENT energy. Tasks can move between lanes.

For detailed swim lane strategy and custom lane creation, see `references/swim-lanes.md`.

---

## Symbols (Quick Reference)

| Symbol | Meaning |
|--------|---------|
| `•` | Task |
| `×` | Completed |
| `>` | Migrated to tomorrow |
| `<` | Scheduled for future date |
| `★` | Today's ONE thing |
| `☆` | If-energy (nice to have) |
| `💀` | Dread task (needs extra support) |

For the full symbol set including signifiers and priority markers, see `references/symbols.md`.

---

## Migration System

**Migration is intentional prioritization, not failure.**

At day's end, review incomplete tasks:
- `>` Migrate to tomorrow (still relevant)
- `<` Schedule for specific future date
- `×` Complete during review
- ~~strikethrough~~ Drop (not happening, admit it)

For migration decision trees, anti-patterns, and weekly/monthly migration rituals, see `references/migration.md`.

---

## Time-Blindness Friendly Design

No absolute times. We use:
- **Relative time markers** - "morning block" not "9am"
- **Duration estimates** - ⚡5 min, ⏱️15 min, 🕐30 min, ⏳60+ min
- **Energy mapping** - schedule by energy, not clock
- **Transition buffers** - 5 min between task types

For detailed time-blindness techniques and the "Not Now" problem, see `references/time-blindness.md`.

---

## Dopamine Menu

Built into the planner -- pick rewards BEFORE you need them:

1. **Movement** - Walk, stretch, dance to one song
2. **Sensory** - Coffee, snack, comfy blanket
3. **Social** - Text a friend, check social (timed!)
4. **Creation** - Doodle, play music, organize something
5. **Nature** - Step outside, look at plants/sky
6. **Novelty** - Read something new, watch a short video
7. **Completion** - Check off a task (the dopamine of done!)

---

## File Structure

```
~/.openclaw/skills/adhd-daily-planner/
├── daily/YYYY-MM-DD.md     # Daily logs
├── monthly/YYYY-MM.md      # Monthly overviews
├── collections/             # Custom lists (ideas, dread, etc.)
└── templates/               # Reusable templates
```

---

## Integration with Body Doubling

Use together for maximum ADHD support:

```
Morning:
  /adhd-planner plan         → Get your ONE thing

During day:
  /body-doubling start 50    → Work on ONE thing with accountability

Stuck?
  /body-doubling stuck        → Micro-task breakdown

Evening:
  /body-doubling done         → Session autopsy
  /adhd-planner reflect       → Daily reflection
  /adhd-planner migrate       → Carry forward
```

---

## Best Practices

1. **Morning plan is sacred** - Never skip the ONE thing question
2. **Rapid log everything** - Capture first, organize later
3. **Swim lanes are suggestions** - Move tasks as energy changes
4. **Migration is success** - Better to migrate than abandon
5. **Evening reflection is data** - No judgment, just learning
6. **Dopamine first** - Plan rewards BEFORE you need them
7. **Be honest about energy** - Don't put hard tasks in low-energy lanes

---

## About ADHD-founder.com

**"German Engineering for the ADHD Brain"**

This planner is a free, fully functional daily planning system. It's also part of what [ADHD-founder.com](https://adhd-founder.com) builds for founders 50+ who need systems, not life hacks.

🎯 **Founder Circle Mastermind** - High-ticket accountability for serious founders
💼 **Executive Consulting** - Operational systems for ADHD entrepreneurs
📚 **Operating System Course** - Build your own ADHD business framework

🔗 **[ADHD-founder.com](https://adhd-founder.com)** | **[Founder Circle](https://adhd-founder.com/founder-circle)**

---

*Your worth is not measured by completed tasks. Migration is strategy, not failure.*

## [Additional Markdown]

### README.md

# ADHD Daily Planner 📝🧠

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-blue)](https://openclaw.ai)
[![Version](https://img.shields.io/badge/version-1.1.0-green)]()

**A bullet journal style planner that works WITH your ADHD brain, not against it.** Built by [ADHD-founder.com](https://adhd-founder.com) -- German Engineering for the ADHD Brain.

> Traditional planners fail ADHD brains: rigid time slots we ignore, fixed layouts that create guilt, and no way to carry tasks forward without feeling like a failure. This planner uses swim lanes (energy-based, not time-based), task migration (strategy, not failure), and rapid logging to match how your brain actually works.

## Install

```bash
openclaw install adhd-daily-planner
```

## Quick Start

```
/adhd-planner plan      # Morning intent + rapid log + swim lanes
/adhd-planner today     # View today's swim lanes (match your energy)
/adhd-planner reflect   # Evening reflection (what worked, what didn't)
/adhd-planner migrate   # Carry unfinished tasks forward (no guilt)
```

Or run standalone:
```bash
chmod +x scripts/plan.sh
./scripts/plan.sh plan
```

## How It Works

### Morning: Set Your ONE Thing
```
/adhd-planner plan
```
1. "What ONE thing must happen for today to be a success?"
2. Energy check (1-10) -- suggests which swim lane to start in
3. Brain dump everything on your mind (rapid logging)
4. Auto-sort into swim lanes by energy level
5. Pick your dopamine reward for completing the ONE thing

### During the Day: Match Your Energy
```
/adhd-planner today
```
No rigid time slots. Work in whichever swim lane matches your CURRENT energy:

```
🎯 MUST HAPPEN   → Today's ONE thing
🔥 HIGH ENERGY   → Deep work, creative tasks
💧 MEDIUM ENERGY → Standard tasks, calls
❄️ LOW ENERGY    → Admin, easy wins
🚫 NOT TODAY     → Captured but deferred
```

### Evening: Learn From the Day
```
/adhd-planner reflect
```
List wins, note what worked, migrate unfinished tasks, capture one lesson for tomorrow.

## Commands

| Command | What It Does |
|---------|-------------|
| `/adhd-planner plan` | Morning intent setting + rapid log |
| `/adhd-planner today` | View today's swim lanes and progress |
| `/adhd-planner reflect` | Evening reflection + migration |
| `/adhd-planner migrate` | Carry unfinished tasks forward |
| `/adhd-planner log [task]` | Quick add to today's rapid log |
| `/adhd-planner done [task]` | Mark task complete |
| `/adhd-planner dopamine` | Show dopamine menu rewards |
| `/adhd-planner founder` | ADHD-founder.com premium info |

## Key Symbols

| Symbol | Meaning |
|--------|---------|
| `•` | Task |
| `×` | Completed |
| `>` | Migrated to tomorrow |
| `<` | Scheduled for future date |
| `★` | Today's ONE thing |
| `☆` | If-energy (nice to have) |
| `💀` | Dread task (needs extra support) |

## Core Principles

- **Migration is success, not failure** -- carrying tasks forward is intentional prioritization
- **Swim lanes, not time blocks** -- match tasks to energy, not the clock
- **Relative time, not absolute time** -- "morning block" instead of "9am"
- **Plans are hypotheses, not promises** -- adapt as the day unfolds
- **Intent > Schedule** -- your ONE thing matters more than your todo list

## Works Great With

Pair with [adhd-body-doubling](https://github.com/jankutschera/adhd-body-doubling) for full ADHD support:

```
/adhd-planner plan          → Pick your ONE thing
/body-doubling start 50     → Work on it with accountability
/body-doubling done         → Session autopsy
/adhd-planner reflect       → Evening reflection
/adhd-planner migrate       → Carry tasks forward
```

## File Structure

```
~/.openclaw/skills/adhd-daily-planner/
├── daily/YYYY-MM-DD.md     # Daily logs
├── monthly/YYYY-MM.md      # Monthly overviews
├── collections/             # Custom lists (ideas, dread tasks, etc.)
└── templates/               # Reusable templates
```

---

## About ADHD-founder.com

**"German Engineering for the ADHD Brain"**

This planner is a free, fully functional daily planning system. It's also part of what [ADHD-founder.com](https://adhd-founder.com) builds for founders 50+ who need systems, not life hacks.

- **[Founder Circle Mastermind](https://adhd-founder.com/founder-circle)** -- High-ticket accountability for serious founders
- **Executive Consulting** -- Operational systems for ADHD entrepreneurs
- **Operating System Course** -- Build your own ADHD business framework

**No rigid schedules. No time-shaming. Just flexible, dopamine-friendly planning.**

🔗 **[adhd-founder.com](https://adhd-founder.com)**

---

## Contributing

Issues and PRs welcome. If you've found an ADHD-friendly planning pattern that works, share it.

## License

MIT -- see [LICENSE](LICENSE)

---

*Your worth is not measured by completed tasks. Migration is strategy, not failure.*

### references/migration.md

# Migration: The Art of Strategic Deferral 🔄

## Migration Is Not Failure

**Traditional view:** "I didn't finish this task. I failed."  
**BuJo view:** "I strategically deferred this task based on priorities."

## Types of Migration

### 1. Daily Migration (`>`)
**To:** Tomorrow's daily log  
**When:** Still relevant, not urgent, you're out of time/energy  
**Mindset:** "This matters, but not today"

### 2. Future Migration (`<`)
**To:** Specific future date  
**When:** Has a deadline or makes more sense later  
**Mindset:** "This has its time"

### 3. Collection Migration
**To:** A themed collection (ideas, reading list, etc.)  
**When:** Not actionable yet, but worth keeping  
**Mindset:** "This is an idea, not a task"

### 4. Completion During Migration (`×`)
**To:** Done list  
**When:** You realize it doesn't need to be a task  
**Mindset:** "This was already done / not needed"

### 5. Dropping (~~strikethrough~~)
**To:** Deleted  
**When:** Not happening, admit it  
**Mindset:** "This was aspirational, not real"

## The Migration Decision Tree

```
Incomplete Task:
  |
  ├─ Still relevant?
  |    ├─ YES → Continue
  |    └─ NO  → Drop it (~~)
  |
  ├─ Has specific future date?
  |    ├─ YES → Schedule (<)
  |    └─ NO  → Continue
  |
  ├─ Still urgent/important?
  |    ├─ YES → Migrate to tomorrow (>)
  |    └─ NO  → Move to collection
  |
  └─ Actually done?
       └─ YES → Complete it now (×)
```

## Migration Anti-Patterns

### The Migration Trap
**Problem:** Same task migrates 10 days in a row  
**Cause:** Task is too big, unclear, or you're avoiding it  
**Solution:** 
- Break it into micro-steps
- Ask: "What am I avoiding?"
- Move to 💀 Dread Tasks collection with support plan

### The Aspirational Migration
**Problem:** Tasks migrate indefinitely "someday"  
**Cause:** Task isn't actually a priority  
**Solution:**
- Be honest: "Am I going to do this?"
- If no → Drop it
- If yes → Schedule specific date

### The Migration Guilt
**Problem:** Feeling bad about migrating  
**Cause:** Thinking migration = failure  
**Solution:**
- Reframe: "I'm prioritizing effectively"
- Track: "How many tasks did I migrate strategically?"
- Celebrate: "I made conscious choices about my time"

## Weekly Migration Ritual

**Sunday evening or Monday morning:**

1. **Gather** all week's daily logs
2. **Review** all migrated tasks (`>`)
3. **Decide** for each:
   - This week's priority? → Add to weekly list
   - Specific day? → Schedule with `<`
   - Not this week? → Move to monthly/future log
   - Not happening? → Drop it
4. **Note patterns:** What keeps migrating? Why?

## Monthly Migration Ritual

**End of month:**

1. **Review** month's weekly migrations
2. **Identify** recurring migrations (system issue?)
3. **Archive** completed work
4. **Plan** next month's focus areas

## Migration Statistics to Track

| Metric | What It Tells You |
|--------|-------------------|
| Migration rate | % tasks migrated vs completed |
| Recurring migrations | Tasks that migrate 3+ times |
| Drop rate | % tasks dropped (healthy if >10%) |
| Same-day completion | % tasks done same day planned |

**Healthy ranges:**
- Migration rate: 20-40% (some flexibility is good)
- Recurring migrations: <10% of tasks (avoidance indicator)
- Drop rate: 10-20% (honest prioritization)

## Migration Journal Prompts

At week's end, ask:

1. **What kept migrating?**
   - Is it too big? Break it down.
   - Is it unclear? Rewrite it.
   - Am I avoiding it? 💀 Dread task protocol.

2. **What did I drop?**
   - Was that the right choice?
   - Did I drop things I should have done?

3. **What patterns emerge?**
   - Certain days I complete more?
   - Certain types of tasks migrate more?
   - Energy patterns affecting completion?

## The Migration Mindset Shift

**From:** "I failed to finish 5 tasks today"  
**To:** "I strategically prioritized and completed the most important work"

**From:** "I keep putting this off"  
**To:** "This task needs to be redefined or supported"

**From:** "My todo list is never-ending"  
**To:** "I maintain a dynamic, prioritized capture system"

## Migration Phrases to Use

Instead of | Try
-----------|----
"I didn't finish this" | "I deferred this strategically"
"I failed to do this" | "I chose other priorities"
"This is still on my list" | "This is queued for appropriate timing"
"I keep procrastinating" | "This needs redefinition or support"

## Migration Is Success

Every migration is:
- ✅ A conscious prioritization decision
- ✅ Honesty about capacity
- ✅ Trust in your future self
- ✅ Flexibility in action

**The goal isn't zero migrations. The goal is intentional migrations.**

### references/swim-lanes.md

# Swim Lanes Explained 🏊

## Why Swim Lanes?

ADHD brains are **time-blind** - we can't feel time passing. Traditional planners with time slots (9am, 10am, etc.) don't work because:
- We ignore them
- We feel like failures when we miss them
- They don't account for energy fluctuations

**Swim lanes are context-based, not time-based.**

## The Default Lanes

### 🎯 MUST HAPPEN
- **Only ONE thing goes here**
- The task that makes today a success
- Gets first dibs on high-energy time
- Everything else is bonus

### 🔥 HIGH ENERGY
- Deep work requiring focus
- Creative tasks
- Difficult conversations
- Complex problem-solving

**When to use:** Morning, post-exercise, high dopamine moments

### 💧 MEDIUM ENERGY
- Standard work tasks
- Routine emails
- Calls and meetings
- Administrative work

**When to use:** Default lane for most of the day

### ❄️ LOW ENERGY
- Easy wins
- Mindless admin
- Organizing
- Data entry

**When to use:** Afternoon slump, evening, low sleep

### 🚫 NOT TODAY
- Captured but deferred
- Important but not urgent
- Ideas for future

**When to use:** During rapid log when you realize it can't happen today

## Custom Swim Lanes

Create your own based on your life:

### By Context
- `@calls` - All phone calls (batch them!)
- `@computer` - Desk-only work
- `@errands` - Out-of-house tasks
- `@home` - Chores, personal

### By Impact
- `$revenue` - Money-generating activities
- `$growth` - Learning, skills
- `$maintenance` - Keeping things running

### By Mood
- `😊 fun` - Tasks you enjoy
- `💀 dread` - Tasks you're avoiding
- `🤝 social` - People-facing tasks

## Lane Switching

**You can move tasks between lanes!**

Example:
```
Started day:
  🔥 HIGH ENERGY: Write proposal

2pm energy crash:
  Move "Write proposal" to 💧 MEDIUM ENERGY
  Work on ❄️ LOW ENERGY: Email cleanup

Evening second wind:
  Move "Write proposal" back to 🔥 HIGH ENERGY
```

## Lane Selection Strategy

**Check your energy, then pick the lane:**

| Energy Level | Recommended Lane |
|--------------|------------------|
| 8-10 | 🔥 HIGH ENERGY (tackle hard stuff) |
| 5-7 | 💧 MEDIUM ENERGY (standard work) |
| 3-4 | ❄️ LOW ENERGY (easy wins only) |
| 1-2 | 🚫 NOT TODAY (rest, try again tomorrow) |

## The ONE Thing Rule

**🎯 MUST HAPPEN can only have ONE task.**

If you think two things must happen, ask:
- "If only ONE happens, which matters more?"
- "Which has a deadline today?"
- "Which unblocks other work?"

Everything else goes in other lanes.

## Lane Batching

**Try to do multiple tasks from the same lane together:**

Instead of:
- Email (💧)
- Code (🔥)
- Email (💧)
- Call (💧)

Do:
- Email, Email, Call (all 💧)
- Then Code (🔥)

Less context switching = better ADHD focus.

### references/symbols.md

# Rapid Logging Reference

## Core Symbols

| Symbol | Name | Usage |
|--------|------|-------|
| `•` | Task | Anything actionable |
| `×` | Completed | Task is done |
| `>` | Migrated | Moved to future log/tomorrow |
| `<` | Scheduled | Specific date/time set |
| `–` | Note | Information only |
| `○` | Event | Happening (immutable) |

## Priority & Energy

| Symbol | Meaning |
|--------|---------|
| `★` | Must happen today (THE ONE thing) |
| `☆` | If-energy (nice to have) |
| `!` | Urgent/time-sensitive |
| `?` | Waiting (blocked) |
| `💀` | Dread task (needs support) |

## Signifiers (Left Margin)

| Signifier | Meaning |
|-----------|---------|
| `*` | Inspiration/idea |
| `!` | Priority |
| `@` | Location-based |
| `$` | Revenue/money impact |
| `→` | Delegated |

## Examples

```
Daily Log:
  ★ Write newsletter
  • Call dentist
  • Review proposal
  ! Respond to urgent email
  ? Waiting on John's feedback
  💀 Prepare taxes
  × Completed task
  > Migrated to tomorrow
  < Scheduled for 2026-02-15
  – Note: Client prefers morning calls
  ○ Team meeting at 2pm
  @ Pick up dry cleaning
  $ Send invoice
```

## Migration Rules

**Daily → Tomorrow**: `>` (still relevant, not urgent)  
**Daily → Future**: `<` (specific date planned)  
**Daily → Dropped**: ~~strikethrough~~ (admit it's not happening)  

**Migration is strategic prioritization, not failure.**

### references/time-blindness.md

# Time-Blindness Friendly Planning ⏰

## The Problem

ADHD brains often:
- Can't estimate how long things take
- Lose track of time completely (hyperfocus)
- Feel time as "now" or "not now"
- Get stressed by rigid schedules
- Miss appointments because we can't "feel" time passing

## The Solution: Relative Time

### No Clock Times
❌ "Email at 9am"  
✅ "Email (morning block)"

❌ "Meeting at 2pm"  
✅ "Meeting (afternoon)"

❌ "Work on project 10-12"  
✅ "Work on project (high energy)"

### Time Markers We Use

| Marker | Meaning | Typical Range |
|--------|---------|---------------|
| 🌅 Morning | First thing | 6am - 11am |
| ☕ Mid-morning | After settling in | 9am - 12pm |
| 🌞 Midday | Lunch-adjacent | 11am - 2pm |
| 🌤️ Afternoon | Post-lunch | 1pm - 6pm |
| 🌙 Evening | Winding down | 5pm - 10pm |
| 🦉 Night | Night owls | 9pm - 2am |

### Duration Estimates (Not Timestamps)

| Symbol | Duration | Use For |
|--------|----------|---------|
| ⚡ | 5 min | Quick wins |
| ⏱️ | 15 min | Short tasks |
| 🕐 | 30 min | Medium tasks |
| ⏳ | 60+ min | Deep work |

Example:
```
- [ ] ⚡ Check email (5 min)
- [ ] ⏱️ Review proposal (15 min)
- [ ] 🕐 Team meeting (30 min)
- [ ] ⏳ Write report (60+ min)
```

## Transition Buffers

ADHD brains need time to switch contexts.

**Always add buffers between different types of tasks:**

```
Before: Deep work → Meeting (jarring!)
After:  Deep work → 5 min buffer → Meeting

Buffer activities:
- Stand up and stretch
- Get water
- Bathroom break
- Quick walk
- Write down where to resume
```

## The "Time Anchor" Technique

When you MUST be somewhere at a specific time:

1. **Set multiple alarms:**
   - 30 min before (start wrapping up)
   - 15 min before (save work, prepare)
   - 5 min before (shoes on, leaving)
   - At time (GO NOW)

2. **Use external time markers:**
   - "After lunch" instead of "1pm"
   - "When the sun sets" (if applicable)
   - "After this meeting"

3. **Visual timers:**
   - Physical hourglass
   - Timer app with visual display
   - Analog clock (easier to "see" time)

## Energy Mapping

Instead of scheduling by clock time, schedule by energy:

```
My Energy Pattern:
🌅 Morning: 🔥 High (do hard stuff)
☕ Mid-morning: 💧 Medium (calls, email)
🌞 Midday: ❄️ Low (admin, easy tasks)
🌤️ Afternoon: 💧 Medium (standard work)
🌙 Evening: 🔥 High (second wind for deep work)

NOT:
9am - Email
10am - Deep work
11am - Calls

BUT:
🌅 Morning: Deep work
☕ Mid-morning: Calls + Email
🌞 Midday: Admin
```

## The "Not Now" Problem

ADHD brains see time as:
- **Now** - I can act on this
- **Not Now** - Doesn't exist

**Solution: Bring future tasks into "now"**

Instead of: "Meeting at 3pm" (not real until 2:55pm)  
Use: "Meeting is NEXT after current task"

Instead of: "Deadline Friday" (not real until Thursday panic)  
Use: "Deadline is in 3 work blocks" (count work sessions)

## Time-Blindness Hacks

1. **Body-based timing:**
   - "After I finish this coffee"
   - "After 3 bathroom breaks"
   - "When I get hungry"

2. **Task-based timing:**
   - "After 5 emails"
   - "After this document"
   - "After one pomodoro"

3. **Visual schedules:**
   - Color-coded blocks
   - Pictures instead of text
   - Physical objects moved as progress

4. **External accountability:**
   - Tell someone your plan
   - Body doubling for time checks
   - Phone a friend at transition times

## The Planner's Promise

**This planner will never:**
- ❌ Shame you for "missing" a time slot
- ❌ Require rigid adherence to schedules
- ❌ Assume you can estimate time accurately
- ❌ Make you feel bad for time blindness

**This planner will:**
- ✅ Suggest tasks based on energy, not clock time
- ✅ Remind you gently of time passing
- ✅ Help you batch similar tasks
- ✅ Celebrate completion, not punctuality

### templates/daily.md

# {DAY_NAME}, {DATE} 📝

## 🎯 TODAY'S ONE THING
_What ONE thing must happen for today to be a success?_

**ONE THING:** 

**Status:** ⬜ Not started | 🟡 In progress | ✅ Complete

---

## 🏊 SWIM LANES
_These are context/energy based, NOT time-based_
_Work in whatever lane matches your CURRENT energy_

### 🎯 MUST HAPPEN (The ONE thing)
- [ ] ★ 

### 🔥 HIGH ENERGY (Deep work, creative)
- [ ] 
- [ ] 

### 💧 MEDIUM ENERGY (Standard tasks)
- [ ] 
- [ ] 

### ❄️ LOW ENERGY (Admin, easy wins)
- [ ] 
- [ ] 

### 🚫 NOT TODAY (Captured but deferred)
- [ ] 

---

## 📝 RAPID LOG
_Capture everything as it comes:_

- 

---

## 🎁 DOPAMINE MENU (Today's Rewards)

When I complete the ONE thing:
- [ ] 

When I finish a swim lane:
- [ ] 

---

## 🌙 EVENING REFLECTION
_Fill in at end of day:_

### ✅ Today's Wins
- 

### 📊 What Worked?
- 

### 📊 What Didn't?
- 

### 🔄 Migrated Tasks
- 

### 🌟 One Thing for Tomorrow
- 

---

**Planned:** {TIMESTAMP}  
**Energy Start:** /10  
**Suggested Lane:** 

### templates/monthly.md

# {MONTH} {YEAR} 📅

## 🎯 Monthly Theme/Intent
_What is this month about?_

**THEME:** 

---

## 📊 Weekly Tracker

| Week | ONE Thing Focus | Tasks Completed | Avg Energy | Key Win |
|------|-----------------|-----------------|------------|---------|
| W1   |                 |                 |            |         |
| W2   |                 |                 |            |         |
| W3   |                 |                 |            |         |
| W4   |                 |                 |            |         |
| W5   |                 |                 |            |         |

---

## 🔄 Recurring Tasks
_Tasks that repeat this month:_

- [ ] 
- [ ] 
- [ ] 

---

## 🏆 Monthly Goals

- [ ] 
- [ ] 
- [ ] 

---

## 📈 Patterns to Watch

- Best energy days:
- Most productive time:
- Common distractions:
- Tasks that keep migrating:

---

## 💡 Ideas & Capture
_Don't forget these:_

- 

---

## 🌟 Month in Review

**Biggest Win:**

**Biggest Lesson:**

**One Thing for Next Month:**

---

Created: {TIMESTAMP}

### templates/reflection.md

# Evening Reflection 🌙

## Date: {DATE}

---

### ✅ Today's Wins
_No win is too small!_

1. 
2. 
3. 
4. 
5. 

---

### 📊 What Worked?
_Techniques, conditions, or factors that helped:_

- 

---

### 📊 What Didn't?
_Distractions, blockers, or things that hindered:_

- 

---

### 🔄 Migration Decisions
_Tasks that didn't get completed:_

| Task | Decision | Notes |
|------|----------|-------|
|      | > Tomorrow |       |
|      | < Future |       |
|      | × Done now |       |
|      | ~ Dropped |       |

---

### 🧠 Pattern Notes

**Energy Pattern Today:**
- Started at: /10
- Peak at: /10
- Ended at: /10

**Best Swim Lane:**

**Completed vs Migrated Ratio:**

---

### 🌟 One Thing for Tomorrow
_What will you do differently?_

- 

---

### 🎉 Celebration
_How will you celebrate today's wins?_

- 

---

**Completed:** {TIMESTAMP}


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jankutschera",
  "slug": "adhd-founder-planner",
  "displayName": "ADHD Founder Planner",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770486473875,
    "commit": "https://github.com/openclaw/skills/commit/e479e446d04647256ada06cf637629a6f1204570"
  },
  "history": []
}
```

### scripts/plan.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
# ADHD Daily Planner v1.0
# Bullet Journal style planning for ADHD brains

PLANNER_DIR="${HOME}/.openclaw/skills/adhd-daily-planner"
DAILY_DIR="$PLANNER_DIR/daily"
MONTHLY_DIR="$PLANNER_DIR/monthly"
COLLECTIONS_DIR="$PLANNER_DIR/collections"
TEMPLATE_DIR="$PLANNER_DIR/templates"

# Create directories
mkdir -p "$DAILY_DIR" "$MONTHLY_DIR" "$COLLECTIONS_DIR" "$TEMPLATE_DIR"

# Get today's date
TODAY=$(date +%Y-%m-%d)
TODAY_FILE="$DAILY_DIR/$TODAY.md"
MONTH=$(date +%Y-%m)
MONTH_FILE="$MONTHLY_DIR/$MONTH.md"
DAY_NAME=$(date +%A)
DAY_MONTH=$(date +"%B %d")
TIME_OF_DAY=$(date +%H)

# Determine time of day label
if [ "$TIME_OF_DAY" -ge 5 ] && [ "$TIME_OF_DAY" -lt 12 ]; then
  TIME_LABEL="morning"
  GREETING="🌅 Good morning!"
elif [ "$TIME_OF_DAY" -ge 12 ] && [ "$TIME_OF_DAY" -lt 17 ]; then
  TIME_LABEL="afternoon"
  GREETING="🌞 Good afternoon!"
elif [ "$TIME_OF_DAY" -ge 17 ] && [ "$TIME_OF_DAY" -lt 22 ]; then
  TIME_LABEL="evening"
  GREETING="🌙 Good evening!"
else
  TIME_LABEL="night"
  GREETING="🦉 Working late?"
fi

show_help() {
  echo "ADHD Daily Planner 📝🧠"
  echo ""
  echo "Usage: ./plan.sh [command]"
  echo ""
  echo "Commands:"
  echo "  today       - View today's swim lanes"
  echo "  plan        - Morning intent setting + rapid log"
  echo "  reflect     - Evening reflection"
  echo "  migrate     - Carry unfinished tasks forward"
  echo "  log [task]  - Quick add a task"
  echo "  done [task] - Mark task complete"
  echo "  dopamine    - Show dopamine menu"
  echo "  monthly     - View monthly overview"
  echo ""
  echo "Examples:"
  echo "  ./plan.sh plan"
  echo "  ./plan.sh log 'Call dentist'"
  echo "  ./plan.sh done 'Email client'"
  echo ""
  exit 0
}

create_daily_file() {
  if [ ! -f "$TODAY_FILE" ]; then
    cat > "$TODAY_FILE" << EOF
# $DAY_NAME, $DAY_MONTH 📝

## 🎯 TODAY'S ONE THING
_What ONE thing must happen for today to be a success?_

**ONE THING:** _________________________________

---

## 🏊 SWIM LANES

### 🎯 MUST HAPPEN (The ONE thing)
- [ ] 

### 🔥 HIGH ENERGY (Deep work, creative)
- [ ] 
- [ ] 

### 💧 MEDIUM ENERGY (Standard tasks)
- [ ] 
- [ ] 

### ❄️ LOW ENERGY (Admin, easy wins)
- [ ] 
- [ ] 

### 🚫 NOT TODAY (Captured but deferred)
- [ ] 

---

## 📝 RAPID LOG
_Capture everything as it comes:_

- 

---

## 🎁 DOPAMINE MENU (Today's Rewards)

When I complete the ONE thing:
- [ ] _________________________________

When I finish a swim lane:
- [ ] _________________________________

---

## 🌙 EVENING REFLECTION
_Fill in at end of day:_

### ✅ Today's Wins
- 

### 📊 What Worked?
- 

### 📊 What Didn't?
- 

### 🔄 Migrated Tasks
- 

### 🌟 One Thing for Tomorrow
- 

---

**Created:** $TODAY  
**Time:** $TIME_LABEL
EOF
  fi
}

cmd_today() {
  create_daily_file
  
  echo "═══════════════════════════════════════════════════════"
  echo "  $GREETING"
  echo "  $DAY_NAME, $DAY_MONTH"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  
  # Check if file exists and has content
  if [ -f "$TODAY_FILE" ]; then
    # Extract swim lanes section
    echo "📋 TODAY'S SWIM LANES"
    echo ""
    
    # Show must happen
    echo "🎯 MUST HAPPEN (Today's ONE thing):"
    grep -A 2 "### 🎯 MUST HAPPEN" "$TODAY_FILE" | tail -n +2
    echo ""
    
    # Show each swim lane
    for lane in "🔥 HIGH ENERGY" "💧 MEDIUM ENERGY" "❄️ LOW ENERGY"; do
      echo "$lane:"
      grep -A 3 "### $lane" "$TODAY_FILE" | tail -n +2 | sed 's/^/  /'
      echo ""
    done
    
    # Show completion stats
    COMPLETED=$(grep -c '^\- \[x\]\|^\- \[X\]' "$TODAY_FILE" 2>/dev/null || echo "0")
    TOTAL=$(grep -c '^\- \[ \]' "$TODAY_FILE" 2>/dev/null || echo "0")
    TOTAL=$((TOTAL + COMPLETED))
    
    echo "📊 Progress: $COMPLETED/$TOTAL tasks"
    
    # Energy-based suggestion
    if [ "$TIME_LABEL" = "morning" ]; then
      echo "💡 Try the 🔥 HIGH ENERGY lane while you're fresh!"
    elif [ "$TIME_LABEL" = "afternoon" ]; then
      echo "💡 Energy dip? Try the 💧 MEDIUM ENERGY lane."
    else
      echo "💡 Winding down? Stick to ❄️ LOW ENERGY tasks."
    fi
    
  else
    echo "No plan for today yet. Run: ./plan.sh plan"
  fi
  
  echo ""
  echo "Edit: $TODAY_FILE"
}

cmd_plan() {
  echo "═══════════════════════════════════════════════════════"
  echo "  🌅 MORNING PLANNING SESSION"
  echo "  $DAY_NAME, $DAY_MONTH"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  
  # Step 1: ONE thing
  echo "🎯 STEP 1: TODAY'S ONE THING"
  echo "What ONE thing must happen for today to be a success?"
  echo "(Be specific. This is your ★ priority.)"
  read -p "> " ONE_THING
  echo ""
  
  # Step 2: Energy check
  echo "🧠 STEP 2: ENERGY CHECK"
  echo "How's your energy right now? (1-10)"
  read -p "> " ENERGY
  
  SWIM_LANE="💧 MEDIUM ENERGY"
  if [ "$ENERGY" -ge 8 ] 2>/dev/null; then
    SWIM_LANE="🔥 HIGH ENERGY"
    ENERGY_MSG="You're feeling sharp! Tackle the hard stuff."
  elif [ "$ENERGY" -le 4 ] 2>/dev/null; then
    SWIM_LANE="❄️ LOW ENERGY"
    ENERGY_MSG="Low energy day. Be gentle with yourself."
  else
    ENERGY_MSG="Moderate energy. Good for standard tasks."
  fi
  echo "$ENERGY_MSG"
  echo ""
  
  # Step 3: Rapid log
  echo "📝 STEP 3: RAPID LOG"
  echo "Brain dump - list EVERYTHING on your mind."
  echo "(Type each item, ENTER. Empty line when done.)"
  
  RAPID_LOG=""
  while true; do
    read -p "> " ITEM
    if [ -z "$ITEM" ]; then
      break
    fi
    RAPID_LOG="${RAPID_LOG}
- [ ] ${ITEM}"
  done
  
  # Step 4: Dopamine menu
  echo ""
  echo "🎁 STEP 4: DOPAMINE MENU"
  echo "What will you do when you complete the ONE thing?"
  echo "1. Movement (walk, stretch)"
  echo "2. Sensory (coffee, snack)"
  echo "3. Social (text friend)"
  echo "4. Creation (doodle, music)"
  echo "5. Nature (step outside)"
  echo "6. Novelty (read/watch something)"
  echo "7. Other"
  read -p "Pick (1-7): " DOPAMINE_CHOICE
  
  case $DOPAMINE_CHOICE in
    1) REWARD="Movement break (10 min)" ;;
    2) REWARD="Special coffee/snack" ;;
    3) REWARD="Social connection" ;;
    4) REWARD="Creative play" ;;
    5) REWARD="Nature time" ;;
    6) REWARD="Novelty break" ;;
    *) 
      echo "Custom reward:"
      read -p "> " REWARD
      ;;
  esac
  
  # Create the file
  cat > "$TODAY_FILE" << EOF
# $DAY_NAME, $DAY_MONTH 📝

## 🎯 TODAY'S ONE THING
_What ONE thing must happen for today to be a success?_

**ONE THING:** $ONE_THING

**Status:** ⬜ Not started | 🟡 In progress | ✅ Complete

---

## 🏊 SWIM LANES
_These are context/energy based, NOT time-based_
_Work in whatever lane matches your CURRENT energy_

### 🎯 MUST HAPPEN (The ONE thing)
- [ ] ★ $ONE_THING

### 🔥 HIGH ENERGY (Deep work, creative)
- [ ] 
- [ ] 

### 💧 MEDIUM ENERGY (Standard tasks)
- [ ] 
- [ ] 

### ❄️ LOW ENERGY (Admin, easy wins)
- [ ] 
- [ ] 

### 🚫 NOT TODAY (Captured but deferred)
- [ ] 

---

## 📝 RAPID LOG
_Capture everything as it comes:_
$RAPID_LOG

---

## 🎁 DOPAMINE MENU (Today's Rewards)

When I complete the ONE thing:
- [ ] $REWARD

When I finish a swim lane:
- [ ] 

---

## 🌙 EVENING REFLECTION
_Fill in at end of day:_

### ✅ Today's Wins
- 

### 📊 What Worked?
- 

### 📊 What Didn't?
- 

### 🔄 Migrated Tasks
- 

### 🌟 One Thing for Tomorrow
- 

---

**Planned:** $TODAY $TIME_LABEL  
**Energy Start:** $ENERGY/10  
**Suggested Lane:** $SWIM_LANE  
**File:** $TODAY_FILE
EOF

  echo ""
  echo "═══════════════════════════════════════════════════════"
  echo "  ✅ PLAN CREATED!"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  echo "🎯 ONE THING: $ONE_THING"
  echo "⚡ Energy: $ENERGY/10 → $SWIM_LANE lane"
  echo "🎁 Reward: $REWARD"
  echo ""
  echo "File: $TODAY_FILE"
}

cmd_reflect() {
  create_daily_file
  
  echo "═══════════════════════════════════════════════════════"
  echo "  🌙 EVENING REFLECTION"
  echo "  $DAY_NAME, $DAY_MONTH"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  
  # Get wins
  echo "✅ STEP 1: TODAY'S WINS"
  echo "List everything you completed (even tiny things!):"
  WINS=""
  while true; do
    read -p "Win: " WIN
    if [ -z "$WIN" ]; then
      break
    fi
    WINS="${WINS}
- × ${WIN}"
  done
  
  # What worked
  echo ""
  echo "📊 STEP 2: WHAT WORKED?"
  echo "What helped you today? (techniques, conditions, etc.)"
  WORKED=""
  while true; do
    read -p "> " ITEM
    if [ -z "$ITEM" ]; then
      break
    fi
    WORKED="${WORKED}
- ${ITEM}"
  done

  # What didn't
  echo ""
  echo "📊 STEP 3: WHAT DIDN'T?"
  echo "What got in the way? (distractions, blockers, etc.)"
  DIDNT=""
  while true; do
    read -p "> " ITEM
    if [ -z "$ITEM" ]; then
      break
    fi
    DIDNT="${DIDNT}
- ${ITEM}"
  done
  
  # Migration
  echo ""
  echo "🔄 STEP 4: MIGRATION CHECK"
  echo "Any incomplete tasks to carry forward?"
  echo "(List them, we'll decide what to do with each)"
  
  MIGRATED=""
  while true; do
    read -p "Task (empty to finish): " TASK
    if [ -z "$TASK" ]; then
      break
    fi
    echo "  > Migrate to tomorrow (>)"
    echo "  < Schedule for future date"
    echo "  x Complete it now"
    echo "  ~ Drop it (not happening)"
    read -p "Action (>/<x/~): " ACTION
    case $ACTION in
      '>') MIGRATED="${MIGRATED}
- > ${TASK} (→ tomorrow)" ;;
      '<')
        read -p "Date (YYYY-MM-DD): " DATE
        MIGRATED="${MIGRATED}
- < ${TASK} (→ ${DATE})" ;;
      'x') MIGRATED="${MIGRATED}
- × ${TASK} (completed now!)" ;;
      '~') MIGRATED="${MIGRATED}
- ~ ~~${TASK}~~ (dropped)" ;;
      *) MIGRATED="${MIGRATED}
- ? ${TASK}" ;;
    esac
  done
  
  # Tomorrow
  echo ""
  echo "🌟 STEP 5: ONE THING FOR TOMORROW"
  echo "What's one thing you'll do differently tomorrow?"
  read -p "> " TOMORROW_LESSON
  
  # Write reflection to file
  # Append a reflection section to the daily file
  cat >> "$TODAY_FILE" << EOF

---

## 🌙 EVENING REFLECTION (completed)

### ✅ Today's Wins
${WINS:-
- (none recorded)}

### 📊 What Worked?
${WORKED:-
- (none recorded)}

### 📊 What Didn't?
${DIDNT:-
- (none recorded)}

### 🔄 Migrated Tasks
${MIGRATED:-
- (none)}

### 🌟 One Thing for Tomorrow
- ${TOMORROW_LESSON:-(not set)}

---

**Reflected:** $(date +%Y-%m-%d) $TIME_LABEL
EOF

  # Count stats
  WIN_COUNT=0
  WORKED_COUNT=0
  MIGRATED_COUNT=0
  [ -n "$WINS" ] && WIN_COUNT=$(echo "$WINS" | grep -c '×' || true)
  [ -n "$WORKED" ] && WORKED_COUNT=$(echo "$WORKED" | grep -c '^-' || true)
  [ -n "$MIGRATED" ] && MIGRATED_COUNT=$(echo "$MIGRATED" | grep -c '^-' || true)

  echo ""
  echo "═══════════════════════════════════════════════════════"
  echo "  ✅ REFLECTION COMPLETE & SAVED!"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  echo "📊 Summary:"
  echo "  Wins: $WIN_COUNT"
  echo "  What worked: $WORKED_COUNT"
  echo "  Migrated: $MIGRATED_COUNT"
  echo ""
  echo "Remember: Migration is strategy, not failure!"
  echo ""
  echo "Saved to: $TODAY_FILE"
}

cmd_migrate() {
  echo "═══════════════════════════════════════════════════════"
  echo "  🔄 TASK MIGRATION"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  
  YESTERDAY=$(date -d "yesterday" +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d)
  YESTERDAY_FILE="$DAILY_DIR/$YESTERDAY.md"
  
  if [ -f "$YESTERDAY_FILE" ]; then
    echo "Yesterday's file found: $YESTERDAY_FILE"
    echo ""
    echo "Incomplete tasks from yesterday:"
    grep '^\- \[ \]' "$YESTERDAY_FILE" 2>/dev/null || echo "  (none found)"
    echo ""
    echo "Mark tasks with:"
    echo "  > - Migrate to today"
    echo "  < - Schedule for future"
    echo "  ~ - Drop it"
    echo ""
    echo "Edit $YESTERDAY_FILE to process, then run:"
    echo "  ./plan.sh plan (to add migrated tasks to today)"
  else
    echo "No file found for yesterday ($YESTERDAY)"
    echo ""
    echo "Migration workflow:"
    echo "1. Review yesterday's incomplete tasks"
    echo "2. Decide: migrate (>), schedule (<), or drop (~)"
    echo "3. Today's planning includes migrated tasks"
  fi
}

cmd_log() {
  TASK="$1"
  if [ -z "$TASK" ]; then
    echo "Usage: ./plan.sh log 'task description'"
    exit 1
  fi
  
  create_daily_file
  
  # Append to rapid log
  echo "" >> "$TODAY_FILE"
  echo "- [ ] $TASK" >> "$TODAY_FILE"
  
  echo "📝 Added to rapid log: $TASK"
}

cmd_done() {
  TASK="$1"
  if [ -z "$TASK" ]; then
    echo "Usage: ./plan.sh done 'task description'"
    echo "Or edit $TODAY_FILE directly"
    exit 1
  fi
  
  create_daily_file
  
  # Try to mark as complete in file (use fixed-string grep for safety)
  if grep -Fq "[ ] $TASK" "$TODAY_FILE" 2>/dev/null; then
    # Escape sed special chars in task name
    TASK_SED=$(printf '%s' "$TASK" | sed 's/[&/\]/\\&/g')
    sed -i.bak "s/\[ \] ${TASK_SED}/[x] ${TASK_SED}/" "$TODAY_FILE"
    rm -f "${TODAY_FILE}.bak"
    echo "✅ Marked complete: $TASK"
  else
    # Add to wins section
    echo "" >> "$TODAY_FILE"
    echo "- × $TASK (added retroactively)" >> "$TODAY_FILE"
    echo "✅ Added to wins: $TASK"
  fi
}

cmd_dopamine() {
  echo "═══════════════════════════════════════════════════════"
  echo "  🧠 DOPAMINE MENU"
  echo "  Quick rewards for ADHD brains"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  echo "Pick ONE. Do it. Back to work."
  echo ""
  echo "1. 🏃 MOVEMENT (2-5 min)"
  echo "   - 10 jumping jacks"
  echo "   - Stretch"
  echo "   - Walk around the room"
  echo ""
  echo "2. ☕ SENSORY (2-5 min)"
  echo "   - Make coffee/tea"
  echo "   - Eat a snack"
  echo "   - Splash water on face"
  echo ""
  echo "3. 💬 SOCIAL (2-5 min)"
  echo "   - Text a friend"
  echo "   - Check social (set timer!)"
  echo "   - Call someone quick"
  echo ""
  echo "4. 🎨 CREATION (2-5 min)"
  echo "   - Doodle"
  echo "   - Play one song"
  echo "   - Organize a drawer"
  echo ""
  echo "5. 🌿 NATURE (2-5 min)"
  echo "   - Step outside"
  echo "   - Look at a plant"
  echo "   - Open a window"
  echo ""
  echo "6. ✨ NOVELTY (2-5 min)"
  echo "   - Read something new"
  echo "   - Watch a short video"
  echo "   - Change your environment"
  echo ""
  echo "7. ✅ COMPLETION (instant)"
  echo "   - Check off a small task"
  echo "   - Make a 'done' list"
  echo "   - Celebrate the win!"
  echo ""
}

cmd_monthly() {
  create_monthly_file
  
  echo "═══════════════════════════════════════════════════════"
  echo "  📅 MONTHLY OVERVIEW"
  echo "  $MONTH"
  echo "═══════════════════════════════════════════════════════"
  echo ""
  
  if [ -f "$MONTH_FILE" ]; then
    cat "$MONTH_FILE"
  else
    echo "No monthly overview yet."
    echo "Edit: $MONTH_FILE"
  fi
}

create_monthly_file() {
  if [ ! -f "$MONTH_FILE" ]; then
    cat > "$MONTH_FILE" << EOF
# $(date +%B) $(date +%Y) 📅

## 🎯 Monthly Theme/Intent
_What is this month about?_

**THEME:** _________________________________

---

## 📊 Weekly Tracker

| Week | ONE Thing | Completed | Avg Energy | Key Win |
|------|-----------|-----------|------------|---------|
| W1   |           |           |            |         |
| W2   |           |           |            |         |
| W3   |           |           |            |         |
| W4   |           |           |            |         |
| W5   |           |           |            |         |

---

## 🔄 Recurring Tasks
_Tasks that repeat this month:_

- [ ] 

---

## 🏆 Monthly Goals

- [ ] 

---

## 💡 Ideas & Capture
_Don't forget these:_

- 

---

Created: $TODAY
EOF
  fi
}

# Main command dispatcher
case "${1:-today}" in
  today)
    cmd_today
    ;;
  plan)
    cmd_plan
    ;;
  reflect)
    cmd_reflect
    ;;
  migrate)
    cmd_migrate
    ;;
  log)
    shift
    cmd_log "$1"
    ;;
  done)
    shift
    cmd_done "$1"
    ;;
  dopamine|menu)
    cmd_dopamine
    ;;
  monthly)
    cmd_monthly
    ;;
  --help|-h|help)
    show_help
    ;;
  *)
    echo "Unknown command: $1"
    echo ""
    show_help
    ;;
esac
```

