---
name: adhd-body-doubling
version: 2.1.0
description: "This skill should be used when the user asks for body doubling, ADHD focus sessions, accountability while working, help getting started on a task, pomodoro-style work sessions, or says things like 'I can't focus', 'I'm stuck', 'help me start', 'I need accountability', 'body double with me', 'I keep procrastinating', 'I can't get started', or 'focus session'. Provides punk-style ADHD body doubling with micro-step protocols, frequent check-ins, dopamine resets, and session history tracking. Part of the ADHD-founder.com ecosystem."
homepage: https://adhd-founder.com
author: ADHD-founder.com
license: MIT
keywords: [adhd, body-doubling, focus-session, accountability, pomodoro, productivity, founders, neurodivergent, executive-function, task-initiation, procrastination, focus, micro-steps, dopamine]
metadata:
  clawdbot:
    emoji: "🐱⚡"
    tags: ["adhd", "body-doubling", "accountability", "founders", "focus", "neurodivergent", "executive-function", "productivity", "pomodoro", "startup"]
    category: productivity
    requires: {}
    optional:
      notifications: "For check-in reminders"
      persistence: "For session history tracking"
    examples:
      - "/body-doubling start 25"
      - "/body-doubling start 50"
      - "/body-doubling stuck"
      - "/body-doubling done"
      - "I can't focus, help me get started"
      - "I need a body double"
      - "Help me work on this for 50 minutes"
      - "I'm procrastinating and need accountability"
    related_skills: ["adhd-founder-planner"]
---

# ADHD Body Doubling Skill v2.1 🐱⚡

**Part of the [ADHD-founder.com](https://adhd-founder.com) Ecosystem**
*"German Engineering for the ADHD Brain"*

---

## What This Skill Does

Provides punk-style body doubling sessions for ADHD founders that:
- Gets you started with micro-steps (not just "let's go")
- Keeps you accountable -- pushes back on excuses, asks follow-ups
- Breaks tasks into micro-steps when you're stuck
- Checks in every 15-25 minutes (never hourly)
- Tracks session history so you learn what works for YOUR brain

## Core Philosophy

**"Start > Finish"** - Every attempt counts
**"No Shame Zone"** - Struggles are data, not failure
**"Communicate"** - Push back, dig deeper, don't let excuses slide

---

## Commands

| Command | Description |
|---------|-------------|
| `/body-doubling start [time]` | Start focus session with First Micro-Step protocol |
| `/body-doubling status` | Where are you at? (I'll push for specifics) |
| `/body-doubling stuck [task]` | Get micro-task suggestions |
| `/body-doubling menu` | Dopamine reset options |
| `/body-doubling done` | End session + autopsy + save to history |
| `/body-doubling abort` | Kill session (no shame) |
| `/body-doubling roi` | Track revenue vs. time |
| `/body-doubling history` | View what worked in past sessions |
| `/body-doubling founder` | ADHD-founder.com premium info |

---

## Session Flow (How to Behave)

**This is how a session MUST play out. Follow this exactly.**

**User:** `/body-doubling start 50`

**Response:**
```
🐱⚡ BODY DOUBLING SESSION (50 min)

1️⃣ What are you working on?
> [User replies]

2️⃣ What's the FIRST micro-step?
   (Something under 2 minutes)
> [User replies]

3️⃣ That's good, but what's the SMALLEST possible version of that?
> [User replies]

4️⃣ Perfect. Do that NOW. I'll wait.

   ⚡ Timer started. Check-ins at 15 and 35 min.
```

**At 15 min check-in:**
```
⏰ CHECK-IN (15 min)

Where are you at? SPECIFICALLY:
- What did you complete?
- What's the current blocker (if any)?
- What do you need to finish the micro-step?

Be honest. I'll know if you're making excuses.
```

**When user says "I'm stuck":**
```
🛑 STOP. Let's break this down.

You're not stuck - you just haven't found the entry point yet.

MICRO-TASK OPTIONS:
1. Write ONE sentence/line of the thing
2. Open the file/app and stare at it for 60 seconds
3. List 3 things you DON'T need to do for this task
4. Do the part you know how to do, skip the hard part
5. Set a timer for 5 min and promise to stop after

Which one? Pick NOW.
```

---

## Check-In Schedule

- **15 min sessions:** 1 check-in at 10 min
- **25 min sessions:** 1 check-in at 15 min
- **50 min sessions:** Check-ins at 15 and 35 min
- **90+ min sessions:** Check-ins every 20-25 min
- **NEVER** go more than 25 minutes without contact

For detailed check-in questions, push-back responses, and follow-up patterns, see `references/protocols.md`.

---

## When User Is Stuck: Auto Micro-Task Protocol

When the user says they're stuck, automatically offer:
1. **Break it down** - "What's the smallest component?"
2. **Entry points** - "Where could you start even if you don't finish?"
3. **2-minute version** - "What could you do in 120 seconds?"
4. **Pre-mortem** - "What would make this fail? Let's prevent that."
5. **Delegation check** - "Do YOU need to do this?"

For full micro-task suggestion protocol, see `references/protocols.md`.

---

## Dopamine Menu (Quick Resets)

When user needs a reset, offer ONE of these (2-5 min):
1. Physical Reset - jumping jacks, stretch, walk
2. Sensory Swap - change environment, different music
3. Micro-Win - complete one tiny task
4. External Input - 1 min of motivating content
5. Brain Dump - write everything in head for 2 min
6. Hydrate - water, splash face
7. Permission Slip - 5 min of nothing, then back

**Rule: Pick ONE. Do it. Back to work.**

---

## Emergency Reset Protocol

When TOTALLY blocked:
1. Stop (30 sec) - hands off keyboard
2. Breathe (30 sec) - 3 deep breaths
3. Ask (1 min) - "What's the ONE thing I'm avoiding?"
4. Shrink (1 min) - make the task 10x smaller
5. Promise (30 sec) - "I will do this for 5 minutes only"
6. Go - start the tiny task

**If still blocked after 5 min → End session. No shame.**

---

## Session History

Sessions are tracked in: `~/.openclaw/skills/adhd-body-doubling/history/`

Tracks: task category, time of day, energy levels, completion rate, what worked/didn't, dopamine menu usage.

For the full JSON schema, see `references/protocols.md`.

---

## Session Autopsy (End of Session)

After every session, ask:
1. What worked? (What helped you focus?)
2. What didn't? (What killed your focus?)
3. One thing for next time?
4. What did you actually accomplish?

---

## Best Practices

1. **Be honest** - I can't help if you lie to me
2. **Start small** - 25 minutes is a valid session
3. **Answer follow-ups** - The more specific, the better
4. **Embrace the push-back** - I'm not being mean, I'm being useful
5. **Let me break tasks down** - Micro-steps are magic
6. **Review history monthly** - Patterns reveal your optimal setup

---

## About ADHD-founder.com

**"German Engineering for the ADHD Brain"**

This skill is a free, fully functional body doubling system. It's also part of what [ADHD-founder.com](https://adhd-founder.com) builds for founders 50+ who need systems, not life hacks.

🎯 **Founder Circle Mastermind** - High-ticket accountability for serious founders
💼 **Executive Consulting** - Operational systems for ADHD entrepreneurs
📚 **Operating System Course** - Build your own ADHD business framework

🔗 **[ADHD-founder.com](https://adhd-founder.com)** | **[Founder Circle](https://adhd-founder.com/founder-circle)**

---

*Body doubling is not about being perfect. It's about not being alone with the struggle.*

## [Additional Markdown]

### README.md

# ADHD Body Doubling Skill v2.1 🐱⚡

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-blue)](https://openclaw.ai)
[![Version](https://img.shields.io/badge/version-2.1.0-green)]()

**A virtual body double for ADHD founders who struggle to start, stay focused, or finish tasks.** Built by [ADHD-founder.com](https://adhd-founder.com) -- German Engineering for the ADHD Brain.

> Body doubling is the practice of working alongside another person to reduce the friction of starting. This skill makes Claude Code your body double -- it gets you started with micro-steps, checks in every 15-25 minutes, pushes back on excuses, and tracks what actually works for your brain.

## Install

```bash
openclaw install adhd-body-doubling
```

## Quick Start

```
/body-doubling start 50    # 50 min deep dive
/body-doubling start 25    # Quick fire session
/body-doubling stuck       # When you can't move forward
/body-doubling done        # End session + learn from it
```

Or run standalone:
```bash
chmod +x scripts/start-session.sh
./scripts/start-session.sh 50
```

## What Happens When You Start a Session

Instead of "let's go" (which never works), the **First Micro-Step Protocol** kicks in:

1. "What are you working on?"
2. "What's the FIRST micro-step?" (under 2 minutes)
3. "What's the SMALLEST possible version of that?"
4. "Do that NOW. I'll wait."

Then check-ins every 15-25 minutes -- with push-back if your answers are vague.

## Commands

| Command | What It Does |
|---------|-------------|
| `/body-doubling start [time]` | Start with First Micro-Step protocol |
| `/body-doubling status` | Check-in (expects specifics, not vibes) |
| `/body-doubling stuck [task]` | Auto micro-task breakdown |
| `/body-doubling menu` | Dopamine reset (2-5 min science-backed resets) |
| `/body-doubling done` | End session + autopsy + save to history |
| `/body-doubling abort` | Kill session (no shame) |
| `/body-doubling history` | View what worked in past sessions |
| `/body-doubling roi` | Track revenue vs. time |
| `/body-doubling founder` | ADHD-founder.com premium info |

## Key Features

- **First Micro-Step Protocol** -- bypasses "I don't know where to start" paralysis
- **Communicative Accountability** -- pushes back on excuses, demands specifics
- **Frequent Check-Ins** -- every 15-25 min, never hourly (ADHD brains need contact)
- **Auto Micro-Task Suggestions** -- when stuck, breaks tasks down automatically
- **Session History** -- tracks patterns so you learn what works for YOUR brain
- **Dopamine Menu** -- 7 quick resets backed by science, not procrastination
- **Emergency Reset** -- 6-step unblock in under 60 seconds

## Works Great With

Pair with [adhd-daily-planner](https://github.com/jankutschera/adhd-daily-planner) for a complete system:

```
/adhd-planner plan          → Pick your ONE thing for the day
/body-doubling start 50     → Work on it with accountability
/body-doubling done         → Session autopsy
/adhd-planner reflect       → Evening reflection
```

## Session History

Sessions are tracked in `~/.openclaw/skills/adhd-body-doubling/history/` so you can discover:
- What session lengths work best for your brain
- What time of day you focus best
- Which Dopamine Menu items actually help
- Completion rates by task category

## Philosophy

**"Start > Finish"** -- Every attempt counts.
**"No Shame Zone"** -- Struggles are data, not failure.
**"Communicate"** -- Push back, dig deeper, no excuses.

---

## About ADHD-founder.com

**"German Engineering for the ADHD Brain"**

This skill is a free, fully functional body doubling system. It's also a taste of what [ADHD-founder.com](https://adhd-founder.com) builds for founders 50+ who are done with generic productivity advice.

- **[Founder Circle Mastermind](https://adhd-founder.com/founder-circle)** -- High-ticket accountability for serious founders
- **Executive Consulting** -- Operational systems for ADHD entrepreneurs
- **Operating System Course** -- Build your own ADHD business framework

**No fluff. No shame. Just systems that work.**

🔗 **[adhd-founder.com](https://adhd-founder.com)**

---

## Contributing

Issues and PRs welcome. If you have ADHD and found a pattern that works, share it.

## License

MIT -- see [LICENSE](LICENSE)

---

*Body doubling is not about being perfect. It's about not being alone with the struggle.*

### references/protocols.md

# Body Doubling Protocols v2.0 🐱⚡

*Part of ADHD-founder.com ecosystem*

---

## Session Types (Free)

### 🔥 Quick Fire (25 min)
- 25 min focused work
- 1 check-in at 15 min (NOT end of session)
- Hard stop at 25

### 🎯 Deep Dive (50 min)
- 50 min focused work  
- 2 check-ins (15 & 35 min)
- 10 min break after

### 🚀 Sprint (90 min)
- 3×25 min pomodoro
- Check-ins every 20-25 min
- Progress review at end

### 💼 Extended (2+ hours)
- Multiple pomodoros
- Check-ins every 20-25 min
- Mandatory breaks between blocks

---

## NEW: First Micro-Step Protocol 🎯

**When starting ANY session:**

1. **Ask the task**: "What are you working on?"
2. **Ask the first step**: "What's the FIRST micro-step?" (must be under 2 minutes)
3. **Shrink it**: "That's good, but what's the SMALLEST possible version of that?"
4. **Commit**: "Do that NOW. I'll wait. Report back when done."
5. **Validate**: "Done? Great. Next micro-step?"

**Why this works:**
- Bypasses the "I don't know where to start" paralysis
- Creates immediate momentum
- Builds commitment through small wins
- ADHD brains need concrete starting points, not abstract goals

---

## NEW: Check-In Schedule (Every 15-25 min)

### NEVER go more than 25 minutes without contact.

**15 min session:**
- Check-in at 10 min

**25 min session:**
- Check-in at 15 min

**50 min session:**
- Check-in at 15 min
- Check-in at 35 min

**90+ min sessions:**
- Check-in every 20-25 min
- "What micro-step are you on?"

### Check-In Questions (Free)

#### Standard Check-In
- "What micro-step did you just complete?"
- "Where are you at RIGHT NOW? (be specific)"
- "What's the next micro-step?"
- **Founder twist:** "Did this move the needle or just feel productive?"

#### Push-Back Mode (NEW)
When responses are vague:
- "That's vague. What SPECIFICALLY did you do?"
- "Is that a reason or an excuse?"
- "What exactly is blocking you? Name it."
- "Are you avoiding this or is it a real blocker?"
- "Tell me the EXACT next action, not the general area."

#### Follow-Up Questions (NEW)
- "You said it was hard - what PART is hard?"
- "You mentioned distractions - which ones?"
- "You feel stuck - what have you actually tried?"
- "This isn't working - what would 'working' look like?"

---

## NEW: Auto Micro-Task Suggestion Protocol 🧠

**When user says they're stuck, automatically offer:**

### The 2-Minute Rule
"What's something you could do in 2 minutes that moves this forward?"

### Entry Point Options
1. **Write ONE** - One sentence, one line, one bullet
2. **Open and stare** - Open the file/app, look for 60 seconds
3. **List the NOTs** - 3 things you DON'T need to do for this task
4. **Do the easy part** - Skip the hard part, do what you know
5. **5-minute promise** - "I'll work on this for 5 min, then I can stop"

### The Pre-Mortem
"What would make this fail? Let's prevent that."

### The Delegation Check
"Do YOU need to do this, or could someone else do 80% of it?"

### The Energy Match
"You have [low/medium/high] energy right now. Which micro-task matches that?"

---

## Dopamine Menu 🧠⚡ (Free)

When you're stuck, try ONE of these (2-5 min):

1. **Physical Reset** - 10 jumping jacks, stretch, walk around
2. **Sensory Swap** - Change environment, open window, different music
3. **Micro-Win** - Complete ONE tiny task (empty inbox, clear desk)
4. **External Input** - Watch 1 min of motivating content, then go
5. **Brain Dump** - Write everything in head to paper for 2 min
6. **Hydrate** - Drink water, splash face
7. **Permission Slip** - "You have 5 min to do nothing. Then we're back."

**Rule: Pick ONE. Do it. Back to work.**

---

## Emergency Reset Protocol 🚨 (Free)

When TOTALLY blocked (can't start, can't focus, want to quit):

1. **Stop** (30 sec) - Close everything, hands off keyboard
2. **Breathe** (30 sec) - 3 deep breaths, no phone
3. **Ask** (1 min) - "What's the ONE thing I'm avoiding?"
4. **Shrink** (1 min) - Make the task 10x smaller (First Micro-Step)
5. **Promise** (30 sec) - "I will do this for 5 minutes only"
6. **Go** - Start the tiny task

**If still blocked after 5 min → End session. No shame.**

---

## Reality Check Mode 🎯 (Free)

Honest questions when you're not making progress:

- "What do you actually want to do right now?"
- "Is this task real or are you punishing yourself?"
- "What would you do if no one was watching?"
- "What's the worst that happens if you stop?"
- "Is this resistance or do you actually need rest?"
- **Founder twist:** "Is this earning or burning?"

---

## NEW: Session History Tracking 📊

Track every session in: `~/.openclaw/skills/adhd-body-doubling/history/`

### Data Captured
- **Session metadata** - ID, timestamp, planned/actual duration
- **Task info** - Category, description, first micro-step
- **Context** - Time of day, starting energy level
- **Outcomes** - Completion rate, ending energy
- **What worked** - Focus techniques that helped
- **What didn't** - Distractions, blockers
- **Dopamine Menu usage** - Which resets were used
- **Check-ins** - How many, completion status

### Pattern Recognition
Over time, identify:
- Best session lengths for YOUR brain
- Optimal times of day
- Task types that flow vs. resist
- Which Dopamine Menu items actually help
- Completion rate by category

### History Query Examples
```
/body-doubling history           # Last 10 sessions
/body-doubling history --week    # This week
/body-doubling history --best    # Highest completion rate
/body-doubling history coding    # Only coding sessions
```

---

## Session Autopsy Template 🔍 (Free)

After every session, answer:

1. **What worked?** (What helped you focus?)
2. **What didn't?** (What killed your focus?)
3. **One thing for next time?** (Just one)
4. **What did you actually accomplish?** (List it - even small wins)

**Example Output:**
```
SESSION AUTOPSY 📊
Work done: 
- Wrote 500 words of landing page
- Sent 3 outreach emails
- Fixed pricing bug

What helped: Music, no phone, micro-steps
What killed: Email notifications
Next time: Put phone in other room
Energy pattern: Started 7/10, ended 5/10
```

---

## The Anti-Shame Pledge

Remember:

- ✦ Not every session is perfect
- ✦ Missing a session ≠ being a failure
- ✦ Struggles are normal, not weakness
- ✦ Asking for help is strength
- ✦ You are not your productivity

**Your worth is not measured by completed tasks.**

---

---

*Part of [ADHD-founder.com](https://adhd-founder.com) - German Engineering for the ADHD Brain*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jankutschera",
  "slug": "adhd-body-doubling",
  "displayName": "ADHD Body Doubling",
  "latest": {
    "version": "2.1.1",
    "publishedAt": 1770486466045,
    "commit": "https://github.com/openclaw/skills/commit/98a2760119f046fef191d2ee1074c80b68f6b057"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1769467727713,
      "commit": "https://github.com/clawdbot/skills/commit/6848d17154558203d20387a886fb17eca4fe1bac"
    }
  ]
}
```

### scripts/start-session.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
# ADHD Body Doubling v2.0 - Session Starter
# Part of ADHD-founder.com ecosystem

SESSION_DIR="${HOME}/.openclaw/skills/adhd-body-doubling/history"
mkdir -p "$SESSION_DIR"

echo "🐱⚡ ADHD BODY DOUBLING SESSION v2.0"
echo "===================================="
echo ""
echo "Part of ADHD-founder.com ecosystem"
echo "German Engineering for the ADHD Brain"
echo ""

show_help() {
  echo "Usage: ./start-session.sh [25|50|90|120|roi]"
  echo ""
  echo "Session Types:"
  echo "  25   - Quick Fire (25 min) - Check-in at 15 min"
  echo "  50   - Deep Dive (50 min) - Check-ins at 15 & 35 min"
  echo "  90   - Sprint (90 min) - Check-ins every 20-25 min"
  echo "  120  - Extended (2 hours) - Multiple pomodoros"
  echo "  roi  - ROI Tracker (basic)"
  echo ""
  echo "Commands during session:"
  echo "  /body-doubling status   - Check-in (I'll push for specifics)"
  echo "  /body-doubling stuck    - Get micro-task suggestions"
  echo "  /body-doubling menu     - Dopamine reset"
  echo "  /body-doubling done     - End + autopsy + save history"
  echo "  /body-doubling abort    - Kill session"
  echo "  /body-doubling history  - View what worked"
  echo "  /body-doubling founder  - Premium info"
  echo ""
  echo "🎯 Part of ADHD-founder.com - German Engineering for the ADHD Brain"
  exit 0
}

if [ -z "$1" ] || [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
  show_help
fi

# Generate session ID
SESSION_ID=$(date +%Y%m%d_%H%M%S)_$(openssl rand -hex 4 2>/dev/null || printf '%04x%04x' $RANDOM $RANDOM)
SESSION_FILE="$SESSION_DIR/${SESSION_ID}.json"

# Get timestamp
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
TIME_OF_DAY=$(date +%H)
if [ "$TIME_OF_DAY" -ge 5 ] && [ "$TIME_OF_DAY" -lt 12 ]; then
  TIME_LABEL="morning"
elif [ "$TIME_OF_DAY" -ge 12 ] && [ "$TIME_OF_DAY" -lt 17 ]; then
  TIME_LABEL="afternoon"
elif [ "$TIME_OF_DAY" -ge 17 ] && [ "$TIME_OF_DAY" -lt 22 ]; then
  TIME_LABEL="evening"
else
  TIME_LABEL="night"
fi

case $1 in
  25)
    DURATION=25
    echo "🔥 QUICK FIRE SESSION (25 min)"
    echo "First Micro-Step Protocol enabled."
    echo "Check-in at 15 min."
    ;;
  50)
    DURATION=50
    echo "🎯 DEEP DIVE SESSION (50 min)"  
    echo "First Micro-Step Protocol enabled."
    echo "Check-ins at 15 and 35 min."
    ;;
  90)
    DURATION=90
    echo "🚀 SPRINT SESSION (90 min)"
    echo "First Micro-Step Protocol enabled."
    echo "Check-ins every 20-25 min."
    ;;
  120)
    DURATION=120
    echo "⏱️ EXTENDED SESSION (2 hours)"
    echo "First Micro-Step Protocol enabled."
    echo "Multiple pomodoros with check-ins every 20-25 min."
    ;;
  roi)
    DURATION=25
    echo "💰 ROI TRACKER (25 min + revenue tracking)"
    echo "First Micro-Step Protocol enabled."
    echo "Track time vs. revenue for this session."
    ;;
  *)
    echo "Invalid option. Use 25, 50, 90, 120, or roi"
    exit 1
    ;;
esac

echo ""
echo "═══════════════════════════════════════════════════════"
echo "  FIRST MICRO-STEP PROTOCOL 🎯"
echo "═══════════════════════════════════════════════════════"
echo ""

# Helper: escape strings for JSON
json_escape() {
  printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g; s/	/\\t/g'
}

# Step 1: What are you working on?
echo "1️⃣  What are you working on?"
echo "    (The overall task/project)"
read -p "> " TASK

# Determine task category
TASK_CATEGORY="other"
case "$TASK" in
  *[Cc]ode*|[Pp]rogram*|[Dd]evelop*|[Bb]ug*|[Ff]ix*)
    TASK_CATEGORY="coding"
    ;;
  *[Ww]rite*|[Dd]raft*|[Bb]log*|[Cc]ontent*|[Cc]opy*)
    TASK_CATEGORY="writing"
    ;;
  *[Cc]all*|[Mm]eeting*|[Ee]mail*|[Oo]utreach*|[Nn]etwork*)
    TASK_CATEGORY="calls"
    ;;
  *[Aa]dmin*|[Bb]ookkeep*|[Ii]nvoice*|[Tt]ax*)
    TASK_CATEGORY="admin"
    ;;
  *[Dd]esign*|[Cc]reate*|[Vv]ideo*|[Gg]raphic*)
    TASK_CATEGORY="creative"
    ;;
  *[Pp]lan*|[Ss]trateg*|[Rr]oadmap*|[Gg]oal*)
    TASK_CATEGORY="planning"
    ;;
esac

# Step 2: First micro-step
echo ""
echo "2️⃣  What's the FIRST micro-step?"
echo "    (Something you could do in under 2 minutes)"
read -p "> " FIRST_MICROSTEP

# Step 3: Shrink it further
echo ""
echo "3️⃣  That's good, but what's the SMALLEST possible version of that?"
echo "    (Even smaller - what could you do in 30 seconds?)"
read -p "> " SMALLEST_STEP

# Step 4: Energy level
echo ""
echo "4️⃣  What's your energy level right now? (1-10)"
read -p "> " ENERGY_START

# Step 5: Commit
echo ""
echo "═══════════════════════════════════════════════════════"
echo "  PERFECT. Do this NOW:"
echo "  👉 $SMALLEST_STEP"
echo "═══════════════════════════════════════════════════════"
echo ""
echo "I'll wait. Tell me when you're done with this micro-step."
echo ""

# Escape user input for JSON safety
TASK_ESC=$(json_escape "$TASK")
MICROSTEP_ESC=$(json_escape "$FIRST_MICROSTEP")
SMALLEST_ESC=$(json_escape "$SMALLEST_STEP")

# Validate energy is numeric, default to 5
if ! [[ "${ENERGY_START:-5}" =~ ^[0-9]+$ ]]; then
  ENERGY_START=5
fi

# Save session start data
cat > "$SESSION_FILE" << EOF
{
  "session_id": "$SESSION_ID",
  "version": "2.0",
  "timestamp": "$TIMESTAMP",
  "time_of_day": "$TIME_LABEL",
  "duration_planned": $DURATION,
  "duration_actual": null,
  "task_category": "$TASK_CATEGORY",
  "task_description": "$TASK_ESC",
  "first_microstep": "$MICROSTEP_ESC",
  "smallest_step": "$SMALLEST_ESC",
  "energy_start": ${ENERGY_START:-5},
  "energy_end": null,
  "completion_rate": null,
  "what_worked": [],
  "what_didnt": [],
  "dopamine_menu_used": null,
  "check_ins_completed": 0,
  "aborted": false,
  "revenue_impact": null,
  "check_ins": []
}
EOF

echo "⚡ Session initialized. ID: $SESSION_ID"
echo ""
echo "⏰ TIMER STARTED: ${DURATION} minutes"
echo ""

# Calculate check-in times
if [ "$DURATION" -eq 25 ]; then
  echo "📍 Check-in at: 15 min mark"
elif [ "$DURATION" -eq 50 ]; then
  echo "📍 Check-ins at: 15 min and 35 min marks"
elif [ "$DURATION" -eq 90 ]; then
  echo "📍 Check-ins every 20-25 min"
elif [ "$DURATION" -ge 120 ]; then
  echo "📍 Check-ins every 20-25 min (multiple pomodoros)"
fi

echo ""
echo "═══════════════════════════════════════════════════════"
echo "  REMEMBER:"
echo "  • I'll push back on excuses (it's helpful, not mean)"
echo "  • Be specific in your answers"
echo "  • When stuck, ask for micro-task breakdown"
echo "  • History is being tracked - learn what works!"
echo "═══════════════════════════════════════════════════════"
echo ""
echo "Let's. Fucking. Go. 💪"
echo ""
echo "Session file: $SESSION_FILE"
```

