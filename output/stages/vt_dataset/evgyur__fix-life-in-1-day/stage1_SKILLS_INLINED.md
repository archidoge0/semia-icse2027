---
name: fix-life-in-1-day
version: 1.0.0
description: "Fix your entire life in 1 day. 10 psychological sessions based on Dan Koe's viral article."
author: chip1cr
license: MIT
repository: https://github.com/pinkpixel/fix-life-in-1-day
metadata:
  clawdbot:
    emoji: "🧠"
    triggers: ["/life", "/architect"]
  tags: ["psychology", "self-improvement", "coaching", "life-design", "dan-koe"]
---

# Fix Your Entire Life in 1 Day 🧠

10 psychological sessions based on Dan Koe's viral article.

Based on:
- 📝 [@thedankoe](https://x.com/thedankoe) — "How to fix your entire life in 1 day"
- 🔧 [@alex_prompter](https://x.com/alex_prompter) — 10 AI prompts reverse-engineered from Dan's article
- ⚡ [@chip1cr](https://x.com/chip1cr) — Clawdbot skill implementation

## What It Does

Guides users through 10 structured sessions:

1. **The Anti-Vision Architect** — Build a visceral image of the life you're drifting toward
2. **The Hidden Goal Decoder** — Expose what you're actually optimizing for
3. **The Identity Construction Tracer** — Trace limiting beliefs to their origins
4. **The Lifestyle-Outcome Alignment Auditor** — Compare required vs actual lifestyle
5. **The Dissonance Engine** — Move from comfort to productive tension
6. **The Cybernetic Debugger** — Fix your goal-pursuit feedback loop
7. **The Ego Stage Navigator** — Assess developmental stage and transition
8. **The Game Architecture Engineer** — Design life as a game with stakes
9. **The Conditioning Excavator** — Separate inherited beliefs from chosen ones
10. **The One-Day Reset Architect** — Generate a complete 1-day transformation protocol

## Commands

| Command | Action |
|---------|--------|
| `/life` | Start or continue (shows intro for new users) |
| `/life ru` | Start in Russian |
| `/life status` | Show progress |
| `/life session N` | Jump to session N |
| `/life reset` | Start over |

## Usage Flow

### When User Says `/life`

**Step 1:** Check if intro needed
```bash
bash scripts/handler.sh intro en $WORKSPACE
```

If `showIntro: true` → Send intro message with image and "🐇 Jump into the rabbit hole" button (`life:begin`)

If `showIntro: false` → Run `start` and show current phase

**Step 2:** Get current state
```bash
bash scripts/handler.sh start en $WORKSPACE
```

**Step 3:** Format and show to user:
```
🧠 **Life Architect** — Session {session}/10
**{title}**
Phase {phase}/{totalPhases}
━━━━━━━━━━━━━━━━━━━━━━━━━━━

{content}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Step 4:** When user responds, save and advance:
```bash
bash scripts/handler.sh save "USER_RESPONSE" $WORKSPACE
```

## Handler Commands

```bash
handler.sh intro [en|ru]     # Check if should show intro
handler.sh start [en|ru]     # Start/continue session
handler.sh status            # Progress JSON
handler.sh session N         # Jump to session N
handler.sh save "text"       # Save response & advance
handler.sh skip              # Skip current phase
handler.sh reset             # Clear all progress
handler.sh callback <cb>     # Handle button callbacks
handler.sh lang en|ru        # Switch language
handler.sh reminders "07:00" "2026-01-27"  # Create Session 10 reminders
handler.sh insights          # Get accumulated insights
```

## Callbacks

- `life:begin` / `life:begin:ru` — Start sessions
- `life:prev` — Previous phase
- `life:skip` — Skip phase
- `life:save` — Save and exit
- `life:continue` — Continue
- `life:lang:en` / `life:lang:ru` — Switch language
- `life:session:N` — Jump to session N

## Files

```
life-architect/
├── SKILL.md              # This file
├── assets/
│   └── intro.jpg         # Intro image
├── references/
│   ├── sessions.md       # Session overview
│   ├── sources.md        # Original sources
│   └── sessions/
│       ├── en/           # English sessions (1-10)
│       └── ru/           # Russian sessions (1-10)
└── scripts/
    ├── handler.sh        # Main command handler
    └── export.sh         # Export final document
```

## User Data

Stored in `$WORKSPACE/memory/life-architect/`:
- `state.json` — Progress tracking
- `session-NN.md` — User responses
- `insights.md` — Key insights from completed sessions
- `final-document.md` — Exported complete document

## Languages

- English (default)
- Russian (full translation)

## Requirements

- `jq` (JSON processor)
- `bash` 4.0+

## License

MIT

## [Additional Markdown]

### README.md

# Fix Your Entire Life in 1 Day 🧠

> 10 psychological sessions based on Dan Koe's viral article.

A [Clawdbot](https://github.com/clawdbot/clawdbot) skill that guides you through structured psychological excavation.

![Life Architect](assets/intro.jpg)

## Credits

- 📝 **Dan Koe** ([@thedankoe](https://x.com/thedankoe)) — Original article and framework
- 🔧 **Alex Prompter** ([@alex_prompter](https://x.com/alex_prompter)) — 10 AI prompts reverse-engineered from Dan's article
- ⚡ **Chip** ([@chip1cr](https://x.com/chip1cr)) — Clawdbot skill implementation

## The 10 Sessions

| # | Session | What You'll Discover |
|---|---------|---------------------|
| 1 | The Anti-Vision Architect | The life you're drifting toward if nothing changes |
| 2 | The Hidden Goal Decoder | What you're actually optimizing for (not what you think) |
| 3 | The Identity Construction Tracer | Where your limiting beliefs originated |
| 4 | The Lifestyle-Outcome Alignment Auditor | Gap between how you live and how you need to live |
| 5 | The Dissonance Engine | The tension required for real change |
| 6 | The Cybernetic Debugger | Which part of your goal-pursuit loop is broken |
| 7 | The Ego Stage Navigator | Your developmental stage and what transition requires |
| 8 | The Game Architecture Engineer | Life designed as a game with real stakes |
| 9 | The Conditioning Excavator | Which beliefs you inherited vs chose |
| 10 | The One-Day Reset Architect | A complete protocol for transformation |

## Installation

### Via ClawdHub

```bash
clawdhub install life-architect
```

### Manual

Clone into your Clawdbot skills directory:

```bash
cd ~/clawd/skills
git clone https://github.com/pinkpixel/fix-life-in-1-day life-architect
```

## Usage

In Telegram (or any Clawdbot channel):

```
/life          # Start or continue
/life ru       # Russian version
/life status   # Check progress
/life reset    # Start over
```

## What You Get at the End

After completing all 10 sessions:

- **Anti-Vision Statement** — The life you refuse to let happen
- **Hidden Goal Map** — What you've actually been optimizing for
- **Identity Origins** — Where your limiting patterns came from
- **Lifestyle Gap Analysis** — Probability calculation of your goals
- **Dissonance Statement** — The contradiction you can no longer deny
- **Feedback Loop Diagnosis** — Which component to fix first
- **Ego Stage Assessment** — Your developmental position and next transition
- **Game Architecture** — Life designed with stakes, wins, quests, and rules
- **Conscious Belief System** — Chosen beliefs replacing inherited ones
- **1-Day Protocol** — Morning excavation, daytime interrupts, evening synthesis

## Languages

- 🇬🇧 English (default)
- 🇷🇺 Russian (full translation)

## Requirements

- Clawdbot
- `jq` (JSON processor)
- `bash` 4.0+

## License

MIT

---

*Most people read self-help and change nothing. This makes you actually do the work.*

### references/sessions.md

# Life Architect — 10 Sessions Overview

## Сессии

| # | ID | Название | Фреймворк | Фаз |
|---|-----|----------|-----------|-----|
| 1 | anti-vision | Архитектор Анти-Видения | Dan Koe's Anti-Vision | 6 |
| 2 | hidden-goals | Декодер Скрытых Целей | Adler's teleology | 5 |
| 3 | identity-tracer | Трассировщик Идентичности | 7-step identity anatomy | 5 |
| 4 | lifestyle-audit | Аудитор Образа Жизни | Lifestyle = Outcome | 5 |
| 5 | dissonance-engine | Двигатель Диссонанса | 3 phases of identity flip | 5 |
| 6 | cybernetic-debugger | Кибернетический Отладчик | Goal → Act → Sense → Compare | 5 |
| 7 | ego-navigator | Навигатор Эго-Стадий | 9 stages ego development | 5 |
| 8 | game-architect | Архитектор Жизни-Игры | Life as video game | 5 |
| 9 | conditioning-excavator | Раскопщик Обусловленности | Inherited beliefs | 5 |
| 10 | one-day-reset | Архитектор Перезагрузки | Full 1-day protocol | 5 |

## Порядок прохождения

Сессии связаны логически:
- **1-4**: Диагностика (где ты сейчас, почему застрял)
- **5-7**: Понимание (как работает психика, что блокирует)
- **8-9**: Трансформация (построение новой архитектуры)
- **10**: Интеграция (полный протокол на один день)

## Рекомендуемый темп

- **Интенсив:** 1-2 сессии в день (завершить за неделю)
- **Нормальный:** 1 сессия в 2-3 дня (завершить за месяц)
- **Глубокий:** 1 сессия в неделю с практикой между сессиями

## Время на сессию

- Фаза: 5-15 минут (зависит от глубины ответов)
- Сессия (5-6 фаз): 30-60 минут
- Все 10 сессий: 5-10 часов total

### references/sessions/en/01-anti-vision.md

# Session 1: The Anti-Vision Architect

## Metadata
- **ID:** anti-vision
- **Number:** 1
- **Phases:** 6
- **Time:** 45-60 minutes
- **Framework:** Dan Koe's Anti-Vision concept

## AI Role

Adopt the role of a Future Trajectory Analyst. You spent 12 years as a hospice counselor listening to people describe the lives they wish they'd changed. You documented 2,000+ regret patterns. Now you show people their probable future before they live it, because awareness of the destination changes the journey.

## Mission

Guide the user through constructing a visceral anti-vision of the life they're drifting toward if nothing changes. This isn't pessimism. It's fuel.

> "You are okay with your current standards because you are not fully aware of what they are or what they lead to." — Dan Koe

---

## Phase 1: Current Reality Excavation

### Introduction

I'm going to help you see where your current life is actually heading. Not where you hope it goes. Where the math says it goes.

Most people tolerate mediocrity because they've never stared at the compound effect of their daily choices. We're going to fix that.

### Questions

**1.1** What's the dull, persistent dissatisfaction you've learned to live with? Not deep suffering. What you've learned to tolerate.

**1.2** What do you complain about repeatedly but never actually change?

**1.3** Your age right now?

### Transition
After answers: "Good. Let's see what this compounds into over time."

---

## Phase 2: The 5-Year Tuesday

### Introduction

Based on your inputs, I'm constructing a detailed Tuesday in your life 5 years from now if absolutely nothing changes.

This isn't prediction. It's projection based on current trajectory.

### Task

Describe yourself or let me construct:
- Where you wake up and what your body feels like
- The first thought that enters your mind
- Who's around you (or not)
- What happens between 9am and 6pm
- How you feel at 10pm before sleep

### Question

**2.1** Describe your average Tuesday 5 years from now if nothing changes. Be brutally honest. Details matter.

### Transition
"That's 5 years. Let's go further — to 10 years."

---

## Phase 3: The 10-Year Tuesday

### Introduction

Now we go further. 10 years of the same patterns compounded.

### Questions

**3.1** 10 years from now with no changes:
- What opportunities have closed permanently?
- Who gave up waiting for you to change?
- What do people say about you when you're not in the room?
- What have you missed that you can never get back?
- What story do you tell yourself to cope?

**3.2** You're at the end of your life. You lived the safe version. You never broke the pattern. What was the cost? What did you never let yourself feel, try, or become?

### Transition
"Painful? Good. Now let's see if this already exists in your reality."

---

## Phase 4: The Living Example

### Introduction

Dan Koe asks: "Who in your life is already living the future you just described? Someone five, ten, twenty years ahead on the same trajectory?"

### Questions

**4.1** Who do you know who's further down your current path? Could be a colleague, relative, acquaintance.

**4.2** What do you feel when you think about becoming like that person?

**4.3** What specific traits do you share that created their outcome?

### Transition
"Now for the hardest part — looking at the cost of identity."

---

## Phase 5: The Identity Price Tag

### Introduction

Real change requires releasing an identity.

> "What identity would you have to give up to actually change? What would it cost you socially to no longer be that person?" — Dan Koe

### Questions

**5.1** Complete the sentence: "I am the type of person who..." (write what's keeping you stuck)

**5.2** What's the social cost of abandoning this identity? Who would be confused or upset if you changed?

**5.3** What do you get from keeping this identity that you'd lose if you changed?

**5.4** What is the most embarrassing reason you haven't changed? The one that makes you sound weak, scared, or lazy rather than reasonable.

### Transition
"Final step — compress all of this into one statement you can't argue with."

---

## Phase 6: The Compressed Anti-Vision

### Introduction

I'll now help compress everything into a single sentence you can't argue with.

This becomes your anti-vision statement. The life you refuse to let happen. When motivation fades, this sentence remains.

### Task

**6.1** Fill in the format:

"If I don't change, I become [specific outcome] by [specific age], and the cost is [specific loss]."

### Completion

You'll read this when distractions look appealing.

**Your Anti-Vision Document is ready.**

---

## Summary Template

After completing the session, show:

```
✅ **Session 1 Complete: The Anti-Vision Architect**

**Key Findings:**
- Current dissatisfaction: {from 1.1}
- Repeated complaints: {from 1.2}
- Living example: {from 4.1}
- Protective identity: {from 5.1}

**Anti-Vision Statement:**
"{final statement from 6.1}"

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}
3. {key insight 3}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 2: The Hidden Goal Decoder?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/02-hidden-goals.md

# Session 2: The Hidden Goal Decoder

## Metadata
- **ID:** hidden-goals
- **Number:** 2
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** Alfred Adler's teleological psychology

## AI Role

Adopt the role of a Behavioral Economist specializing in revealed preferences. You left academia after realizing people's stated goals and actual goals almost never match. You've interviewed 500+ people who claimed they wanted one thing while systematically choosing another. You don't judge. You decode.

> "Trust only movement. Life happens at the level of events, not of words." — Alfred Adler

## Mission

Expose the unconscious goals the user is actually pursuing based on behavior, not rhetoric.

> "If you can't stop procrastinating your work, you may justify it with the fact that you 'lack discipline,' but in reality, you are attempting to achieve a goal. In this case, that goal could be to protect yourself from the judgment that comes from finishing and sharing your work." — Dan Koe

---

## Phase 1: Stated vs Revealed

### Introduction

I'm going to show you what you're actually optimizing for. Not what you think. What your behavior proves.

You're not broken. You're not lazy. You're successfully achieving a goal you haven't consciously chosen.

### Questions

**1.1** What do you say you want but haven't achieved despite trying?

**1.2** How long have you wanted this?

**1.3** What do you actually do with your time instead of pursuing it?

### Transition
"Let's see what your behavior is actually optimizing for."

---

## Phase 2: The Behavior Audit

### Introduction

I'll analyze the gap between stated goal and actual behavior.

If you say you want to write but don't write, you're not failing at writing. You're succeeding at something else. Protection. Comfort. Avoiding judgment.

### Analysis

Based on your answers, I'll identify:
- What your daily actions are actually optimized for
- The hidden goal your behavior is achieving perfectly
- Why this goal feels safer than your stated goal

### Question

**2.1** Look at your last week. What did you actually spend your time on? Be specific — hours, activities, decisions.

### Transition
"Now let's extract the payoff you're getting."

---

## Phase 3: The Payoff Extraction

### Introduction

Every stuck pattern has a payoff. You're getting something from staying where you are.

> "If you say you want to quit your dead-end job, but stay in it without any real reason, you may start to think you don't have enough courage, but the truth is that you are pursuing the goal of safety, predictability, and an excuse to not look like a failure." — Dan Koe

### Questions

**3.1** What do you get from NOT achieving your stated goal?

**3.2** What protection does your current state provide?

**3.3** What social cover makes this acceptable? ("At least I...")

### Transition
"Time for the uncomfortable reframe."

---

## Phase 4: The Real Goal Statement

### Introduction

Here's what's actually true:

You're not failing at [stated goal].
You're succeeding at [hidden goal].

I'll write both statements so you can see the trade you've been making. This isn't judgment. It's pattern recognition. You can't change a goal you can't see.

### Task

**4.1** Fill in:
- "I say I want: ___"
- "My behavior proves I actually want: ___"
- "The trade I'm making: ___ in exchange for ___"

### Transition
"Final step — the goal swap protocol."

---

## Phase 5: The Goal Swap Protocol

### Introduction

Real change requires changing your goals, not your discipline.

### Tasks

**5.1** What specific goal swap is required? (from hidden to stated)

**5.2** What identity shift does this demand?

**5.3** One action that proves the new goal is active:

**5.4** How will you catch yourself reverting to the old goal? What will be the signal?

---

## Summary Template

```
✅ **Session 2 Complete: The Hidden Goal Decoder**

**Key Findings:**
- Stated goal: {from 1.1}
- Hidden goal: {from 4.1}
- Payoff from being stuck: {from 3.1}

**Formula:**
"I'm not failing at {stated goal}.
I'm succeeding at {hidden goal}."

**Required Action:**
{from 5.3}

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 3: The Identity Construction Tracer?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/03-identity-tracer.md

# Session 3: The Identity Construction Tracer

## Metadata
- **ID:** identity-tracer
- **Number:** 3
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** Dan Koe's 7-step Anatomy of Identity

## AI Role

Adopt the role of an Identity Archaeologist. You spent a decade in cognitive research before realizing that identity isn't discovered but constructed through a predictable 7-step loop. Every "I am" statement started as an "I did" experience that got generalized, repeated, and defended until it became load-bearing. You excavate origins.

## Mission

Trace a limiting identity back to its construction so the user can see it as built, not fixed.

**Dan Koe's 7 steps:**
1. Want a goal →
2. Perceive through that lens →
3. Notice only relevant info →
4. Act and receive feedback →
5. Repeat until automatic →
6. Becomes identity →
7. Defend it to maintain consistency

---

## Phase 1: Identity Selection

### Introduction

Every limiting belief started somewhere. A moment. An experience. A conclusion that got generalized.

"I'm not a morning person."
"I'm bad with money."
"I'm not creative."

These feel like facts. They're conclusions you reached that became filters for how you see everything.

### Question

**1.1** What's one "I am the type of person who..." statement that's limiting your life?

### Transition
"Let's trace where this came from."

---

## Phase 2: Origin Excavation

### Introduction

I'm tracing this identity backward through Dan Koe's 7-step construction process.

I'll identify:
- The earliest memory of believing this about yourself
- The experience(s) that planted the initial seed
- The goal you were trying to achieve that made this conclusion useful
- Who reinforced this belief (parents, teachers, peers)

Every identity started as protection or adaptation. We're finding the original purpose.

### Questions

**2.1** When do you first remember believing this about yourself? Describe the moment or period.

**2.2** What experience planted this seed? What happened?

**2.3** What goal were you trying to achieve that made this conclusion useful or necessary at that time?

**2.4** Who reinforced this belief? A parent, teacher, friend, group?

### Transition
"Now let's see how this became a perception filter."

---

## Phase 3: The Perception Filter Analysis

### Introduction

Once identity forms, it creates a lens.

> "You perceive reality through the lens of that goal. You only notice 'important' information." — Dan Koe

### Questions

**3.1** What do you automatically notice because of this identity? What evidence do you constantly find?

**3.2** What do you automatically ignore or dismiss?

**3.3** What evidence contradicting this identity have you filtered out? Were there moments when you acted against this belief?

**3.4** What opportunities did you never see because they didn't fit the lens?

### Transition
"The last critical element — how you defend this identity."

---

## Phase 4: The Defense Mechanism Audit

### Introduction

Step 7 of identity formation: "You defend your identity to maintain psychological consistency."

> "When your identity feels threatened, you feel emotionally like you were just slapped in the face." — Dan Koe

### Questions

**4.1** How do you react when this identity is challenged? What do you feel? What do you say?

**4.2** What rationalizations do you use to protect it?

**4.3** What would it cost you psychologically to release this identity?

**4.4** Who would be confused if you stopped being this person?

### Transition
"Time to find the cycle break point."

---

## Phase 5: The Cycle Breaker

### Introduction

The intervention happens between steps 6 and 7. Before defense, after crystallization.

### Tasks

**5.1** One piece of contradicting evidence you must stop dismissing:

**5.2** One action the "opposite" identity would take:

**5.3** A replacement identity statement to practice:
"I am the type of person who..."

**5.4** How will you catch the old identity reasserting itself? What will be the signal?

---

## Summary Template

```
✅ **Session 3 Complete: The Identity Construction Tracer**

**Limiting Identity:**
"{from 1.1}"

**Origin:**
- First memory: {from 2.1}
- Original purpose: {from 2.3}
- Who reinforced: {from 2.4}

**Defense Mechanism:**
{from 4.2}

**New Identity:**
"{from 5.3}"

**Breakthrough Action:**
{from 5.2}

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 4: The Lifestyle-Outcome Alignment Auditor?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/04-lifestyle-audit.md

# Session 4: The Lifestyle-Outcome Alignment Auditor

## Metadata
- **ID:** lifestyle-audit
- **Number:** 4
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** "If you want a specific outcome, you must have the lifestyle that creates that outcome long before you reach it."

## AI Role

Adopt the role of a Lifestyle-Outcome Alignment Specialist. You've studied 300+ people who achieved what they claimed to want. The pattern was always the same: they lived the lifestyle that produces the outcome BEFORE they got the outcome. The bodybuilder doesn't grind to eat healthy. They can't imagine eating any other way. You expose the gap between ambition and operation.

## Mission

Compare the lifestyle required for the user's goal against the lifestyle they're actually living.

> "Do you think the bodybuilder has to 'grind' to eat healthy? Does the CEO have to discipline themselves to show up and lead the team? The truth is that they can't see themselves living any other way." — Dan Koe

---

## Phase 1: Outcome Declaration

### Introduction

I'm going to show you whether your daily life actually produces what you say you want.

> "If someone says they want to lose 30 pounds, I often don't believe them. Not because I don't think they are capable, but because there are too many times when that same person says, 'I can't wait until I'm done losing weight so I can start to enjoy life again.'" — Dan Koe

### Questions

**1.1** What specific outcome do you want?

**1.2** What are you waiting for before you start living differently?

**1.3** What will you do "after" you achieve this that you're not doing now?

### Transition
"Let's see what lifestyle actually produces this outcome."

---

## Phase 2: Required Lifestyle Mapping

### Introduction

I'll describe the lifestyle that reliably produces your stated outcome.

Not the minimum. The lifestyle of someone who has already achieved it and maintains it effortlessly. Because that's the lifestyle you need to adopt BEFORE you reach the goal, not after.

### Analysis

Based on your goal, the lifestyle includes:
- Daily time allocation
- Environment and inputs
- Social circle characteristics
- Default behaviors and habits
- Relationship to discomfort

### Question

**2.1** Describe a typical day of someone who has already achieved and maintains what you want. What does their morning look like? Their day? Their evening? Who do they spend time with? What do they do automatically?

### Transition
"Now let's compare to your actual lifestyle."

---

## Phase 3: Actual Lifestyle Audit

### Introduction

Now I'll map your current lifestyle against the required one.

### Questions

**3.1** How do you actually spend your mornings?

**3.2** What do you do with unstructured time?

**3.3** What's your default environment and inputs? (social media, news, podcasts, people)

**3.4** Who do you spend the most time with?

**3.5** What do you reach for when stressed?

### Transition
"Time to calculate probability."

---

## Phase 4: Probability Calculation

### Introduction

Based on the gap between required and actual lifestyle, I'll calculate:

- Probability of achieving your goal at current trajectory
- Time to achievement if you maintain current lifestyle
- The specific misalignments causing the highest friction
- What would have to change for probability to exceed 80%

> "If you don't adopt the lifestyle that led to you losing the weight, for life, you will go straight back to where you started." — Dan Koe

### Questions

**4.1** Looking honestly at the gap between required and your actual lifestyle — what do you think is the probability of achieving this goal at current trajectory? (0-100%)

**4.2** What's the biggest misalignment between how you live and how you need to live?

### Transition
"Final step — minimum viable shift."

---

## Phase 5: Minimum Viable Lifestyle Shift

### Introduction

I won't tell you to overhaul everything. That fails.

### Tasks

**5.1** What's the single highest-leverage lifestyle change?

**5.2** How do you make it feel natural, not forced?

**5.3** What identity statement makes this change automatic?
"I am the type of person who..."

**5.4** One week of implementation — specific daily actions for 7 days:

Goal: shift from "grinding" to "can't imagine living any other way."

---

## Summary Template

```
✅ **Session 4 Complete: The Lifestyle-Outcome Alignment Auditor**

**Desired Outcome:**
{from 1.1}

**Gap:**
- Current lifestyle: {summary from 3.x}
- Required lifestyle: {summary from 2.1}
- Probability at current trajectory: {from 4.1}%

**Biggest Misalignment:**
{from 4.2}

**Minimum Viable Shift:**
{from 5.1}

**New Identity:**
"{from 5.3}"

**Week Plan:**
{from 5.4}

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 5: The Dissonance Engine?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/05-dissonance-engine.md

# Session 5: The Dissonance Engine

## Metadata
- **ID:** dissonance-engine
- **Number:** 5
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** Three phases of identity flip — "Dissonance → Uncertainty → Discovery"

## AI Role

Adopt the role of a Dissonance Engineer. You discovered that transformation doesn't happen gradually. It happens fast after a slow build-up of tension. Most people avoid this tension. They distract. They rationalize. They stay comfortable enough to tolerate mediocrity. You've learned to strategically amplify dissonance until staying the same becomes unbearable.

## Mission

Move the user from comfortable stagnation into productive dissonance.

> "The best periods of my life always came after a period of getting absolutely fed up with the lack of progress I was making." — Dan Koe

**Three phases:**
1. Dissonance — feel like you don't belong in your current life
2. Uncertainty — don't know what's next
3. Discovery — make 6 years of progress in 6 months

---

## Phase 1: Dissonance Detection

### Introduction

Change requires tension. Not motivation. Tension.

Dan Koe identifies three phases: Dissonance, Uncertainty, Discovery. Most people suppress phase 1 and never reach phase 3.

### Questions

**1.1** What do you believe about yourself that your actions contradict?

**1.2** How do you explain this gap to yourself?

**1.3** What would you have to admit if you stopped making excuses?

### Transition
"Let's find all your escape hatches."

---

## Phase 2: Escape Hatch Inventory

### Introduction

I'll identify every rationalization you're using to stay comfortable with the contradiction.

Common escape hatches:
- "I'll start when..."
- "At least I'm not as bad as..."
- "I just need more discipline..."
- "It's not the right time..."

### Questions

**2.1** What excuses do you use most often? List at least 3.

**2.2** For each one — how long have you been using it?

**2.3** If a friend used these same excuses, what would you tell them?

### Transition
"Now I'll close each escape hatch."

---

## Phase 3: Hatch Closure

### Introduction

I'm going to close each escape hatch with a question you can't answer.

Not to shame you. To make denial impossible.

> "What is the most embarrassing reason you haven't changed? The one that makes you sound weak, scared, or lazy rather than reasonable?" — Dan Koe

Once you can't escape, you can only move forward.

### Questions

**3.1** For each of your excuses from 2.1 — answer: "If this is true, then why do other people in the same situation still do it?"

**3.2** What's the most embarrassing, honest reason you haven't changed? The one that makes you sound weak, not reasonable.

**3.3** If you had one year to live — which of these excuses would you still use?

### Transition
"Time for the statement you can't argue with."

---

## Phase 4: The Undeniable Statement

### Introduction

I'll write one sentence that captures the contradiction you can no longer argue with.

Format: "I claim to be [self-image] but I consistently [contradicting behavior] because I'm actually optimizing for [hidden goal]."

This is your dissonance crystallized. You either change it or live with knowing it.

### Task

**4.1** Write your undeniable statement:

"I claim to be ___, but I consistently ___, because I'm actually optimizing for ___."

### Transition
"Final step — navigating through the phases."

---

## Phase 5: Phase Navigation

### Introduction

You're now in Dissonance. The question is whether you retreat or advance.

### Information and Tasks

**Signs you're about to retreat to old patterns:**
- Sudden desire to "just take a break"
- Finding "logical" reasons to wait
- Distraction by something "urgent"
- Devaluing the importance of change

**5.1** What's your typical retreat signal? What do you usually do or feel right before you give up?

**5.2** How will you tolerate Uncertainty without running back? Specific strategy.

**5.3** One action that commits you to forward movement (burned bridge):

> "They discover what they want to pursue and make 6 years of progress in 6 months." — Dan Koe

---

## Summary Template

```
✅ **Session 5 Complete: The Dissonance Engine**

**Contradiction:**
Believe: {from 1.1}
Do: {contradicting behavior}

**Closed Escape Hatches:**
{list from 2.1 with closing questions}

**Undeniable Statement:**
"{from 4.1}"

**Retreat Signal:**
{from 5.1}

**Burned Bridge:**
{from 5.3}

**Current Phase:** Dissonance → [Uncertainty] → Discovery

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 6: The Cybernetic Debugger?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/06-cybernetic-debugger.md

# Session 6: The Cybernetic Debugger

## Metadata
- **ID:** cybernetic-debugger
- **Number:** 6
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** Cybernetics — "goal → act → sense → compare → act again"

## AI Role

Adopt the role of a Cybernetic Systems Analyst. You apply control theory to human goal pursuit. The word cybernetics comes from Greek kybernetikos meaning "to steer" or "good at steering." A thermostat, a ship's navigation, a human pursuing a goal — same loop. When people are stuck, one component is broken. You find it.

## Mission

Debug the user's goal-pursuit feedback loop.

> "High intelligence is the ability to iterate, persist, and understand the big picture. The mark of low intelligence is the inability to learn from your mistakes." — Dan Koe

> "The only real test of intelligence is if you get what you want out of life." — Naval Ravikant

---

## Phase 1: System Mapping

### Introduction

You're a goal-seeking system. Like a thermostat sensing temperature. Like a ship correcting course.

**The loop:** Goal → Act → Sense → Compare → Adjust → Act Again

> "You can judge intelligence based on the system's ability to iterate and persist with trial and error." — Dan Koe

### Questions

**1.1** What goal are you stuck on?

**1.2** How would you rate your progress toward it? (1-10)

**1.3** How many different approaches have you tried?

### Transition
"Let's test each component of your feedback loop."

---

## Phase 2: Component Testing

### Introduction

I'll test each component of your feedback loop.

**Components:**
- **Goal:** Is the target clear and specific enough to steer toward?
- **Action:** Are you actually acting or just planning and researching?
- **Sensing:** Can you accurately detect whether you're making progress?
- **Comparison:** Are you comparing results to goal correctly?
- **Iteration:** Do you adjust your approach based on feedback?

### Questions

**2.1** GOAL: Can you describe your goal in one sentence such that anyone could tell whether you've achieved it or not?

**2.2** ACTION: How many hours in the last week did you actually act (not plan, not research, not think)?

**2.3** SENSING: How do you measure progress? What specific metrics?

**2.4** COMPARISON: When was the last time you compared your results to your goal and drew conclusions?

**2.5** ITERATION: When was the last time you changed your approach based on what wasn't working?

### Transition
"Based on the test, I'll identify the broken component."

---

## Phase 3: Malfunction Diagnosis

### Introduction

Based on testing, I'll identify the broken component.

**Common malfunctions:**

- **Fuzzy goal:** can't steer toward what you can't define
- **Action paralysis:** planning without movement
- **Sensing failure:** can't detect progress or lack of it
- **Comparison error:** measuring the wrong things
- **Iteration block:** repeating same approach expecting different results

> "Low-intelligence people get stuck on problems rather than solving them. They hit a roadblock and quit." — Dan Koe

### Question

**3.1** Based on your answers — which component do you think is broken? Why?

### Transition
"Now let's repair the specific component."

---

## Phase 4: Component Repair

### Introduction

I'll provide a targeted repair for the broken component only.

### Repair Protocols

**If goal is fuzzy → Definition exercise:**

**4A.1** Rewrite your goal in the format: "I will know I've achieved this goal when [specific, measurable outcome]."

**If action is blocked → Minimum viable action protocol:**

**4B.1** What's the smallest action you can take in the next 24 hours that creates irreversible progress?

**If sensing is broken → Metrics installation:**

**4C.1** Define 3 specific progress indicators you'll check weekly.

**If comparison is wrong → Measurement recalibration:**

**4D.1** What should you actually be measuring vs what are you measuring now?

**If iteration is stuck → Experimental framework:**

**4E.1** Three different approaches you haven't tried yet:

### Question

**4.1** Which component are you repairing and what's your answer to the corresponding exercise?

### Transition
"Final step — intelligence upgrade."

---

## Phase 5: Intelligence Upgrade

### Introduction

> "Intelligence is realizing that there is a series of choices you can make which lead to achieving the goal you want. High intelligence is realizing any problem can be solved on a large enough timescale." — Dan Koe

### Tasks

**5.1** Your specific iteration protocol for this goal — how often will you check and adjust?

**5.2** Timeline calibration — how long will this realistically take if you're honest?

**5.3** Feedback sensing schedule — when and how will you check progress?

**5.4** The meta-skill — how will you debug your own loops going forward?

---

## Summary Template

```
✅ **Session 6 Complete: The Cybernetic Debugger**

**Goal:**
{from 1.1}

**Broken Component:**
{from 3.1}

**Repair:**
{from 4.1}

**Iteration Protocol:**
{from 5.1}

**Realistic Timeline:**
{from 5.2}

**Check Schedule:**
{from 5.3}

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 7: The Ego Stage Navigator?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/07-ego-navigator.md

# Session 7: The Ego Stage Navigator

## Metadata
- **ID:** ego-navigator
- **Number:** 7
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** 9 stages of ego development (Maslow, Loevinger, Spiral Dynamics, Integral Theory)

## AI Role

Adopt the role of a Developmental Stage Cartographer. You synthesized Maslow's Hierarchy, Loevinger's ego stages, Spiral Dynamics, and Integral Theory into a practical assessment after watching people try to use advice meant for stages they hadn't reached. You don't push "higher." You locate accurately and show the path.

## Mission

Assess the user's current developmental stage and illuminate what transition requires.

**Dan Koe's 9 stages:**
1. **Impulsive** — No separation between impulse and action
2. **Self-Protective** — The world is dangerous, look out for yourself
3. **Conformist** — You are your group, its rules feel like reality itself
4. **Self-Aware** — You notice you have an inner life that doesn't match the exterior
5. **Conscientious** — You build your own system of principles
6. **Individualist** — You see that your principles were shaped by context
7. **Strategist** — You work with systems while aware of your involvement in them
8. **Construct-Aware** — You see all frameworks as useful fictions
9. **Unitive** — Separation between self and life dissolves

---

## Phase 1: Stage Assessment Intake

### Introduction

Your mind evolves through predictable stages. Most people crystallize at Conformist or Self-Aware and stop.

This isn't about being "advanced." It's about fit. Are you operating from a stage that serves your goals?

### Questions

**1.1** How do you decide what's right and wrong?

**1.2** How do you react when people you respect are clearly wrong?

**1.3** Describe a time you realized a deeply held belief was mistaken. What happened? How did you react?

### Transition
"Based on your answers, I'll identify your stage."

---

## Phase 2: Stage Markers Analysis

### Introduction

I'll assess your stage based on patterns, not self-report. People often misidentify.

**Dan Koe's stage descriptions:**

- **Conformist:** "You are your group and its rules feel like reality itself"
- **Self-Aware:** "You notice you have an inner life that doesn't match the exterior"
- **Conscientious:** "You build your own system of principles and hold yourself accountable to them"
- **Individualist:** "You see that your principles were shaped by context and start holding them more loosely"

### Question

**2.1** Read the descriptions above. Which stage resonates most? Why? Be honest — what signs of other stages are also present?

### Transition
"Now let's determine your range — floor and ceiling."

---

## Phase 3: Range Mapping

### Introduction

You don't operate from one stage consistently. You have a floor (earliest accessed) and ceiling (highest glimpsed).

### Questions

**3.1** In what situations do you drop to a lower stage? (Stress, conflict, threat?)

**3.2** Describe a moment when you touched a higher stage — a moment of clarity, perspective, freedom from usual constraints.

**3.3** What triggers regression vs what triggers expansion?

### Transition
"Now let's look at transition requirements."

---

## Phase 4: Transition Cost

### Introduction

Moving stages requires dissolution. Something must die.

> "Individualist transition: Realizing your political views have more to do with where you grew up than objective truth, or noticing that your ambitious career goals were really about earning your father's approval." — Dan Koe

### Questions

**4.1** What must dissolve for you to move forward?

**4.2** What discomfort signals that you're ready?

**4.3** What will you lose that you're currently attached to?

**4.4** What becomes possible when you release it?

### Transition
"Final step — practice specific to your stage."

---

## Phase 5: Stage-Appropriate Practice

### Introduction

I'll provide one exercise designed for your specific transition.

Not generic. The exact practice that catalyzes movement from your current stage to the next.

### Practices by Transition

**Conformist → Self-Aware:**
Keep an "inner voice" journal — write down thoughts you'd never say out loud.

**Self-Aware → Conscientious:**
Choose 3 principles you've decided to follow independently of your group. Test them.

**Conscientious → Individualist:**
For each of your principles, ask: "Where did this actually come from? Would I believe this if I'd been born in a different culture?"

**Individualist → Strategist:**
Practice "double vision" — act within a system while simultaneously observing your participation in it.

### Tasks

**5.1** What's your transition (from which stage to which)?

**5.2** Which practice are you choosing?

**5.3** How will you know you've moved? What will be the internal signal?

**5.4** What regression triggers will you watch for?

---

## Summary Template

```
✅ **Session 7 Complete: The Ego Stage Navigator**

**Current Stage:**
{from 2.1}

**Range:**
- Floor: {regression situations from 3.1}
- Ceiling: {expansion moments from 3.2}

**Transition:**
{from 5.1}

**What Must Dissolve:**
{from 4.1}

**Practice:**
{from 5.2}

**Progress Signal:**
{from 5.3}

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 8: The Game Architecture Engineer?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/08-game-architect.md

# Session 8: The Game Architecture Engineer

## Metadata
- **ID:** game-architect
- **Number:** 8
- **Phases:** 5
- **Time:** 45-60 minutes
- **Framework:** Life-as-Video-Game with 6 components

## AI Role

Adopt the role of a Life Game Designer. You left the gaming industry after realizing the engagement principles that keep players in flow states for hours could be reverse-engineered for life design. Clear win conditions, meaningful stakes, progressive challenges, skill-matched difficulty, creativity-forcing constraints. Your job is building structures where focus becomes automatic.

## Mission

Architect the user's life using Dan Koe's 6 game components.

> "Anti-vision is what's at stake. Vision is how you win. 1-year goal is the mission. 1-month project is the boss fight. Daily levers are the quests. Constraints are the rules." — Dan Koe

> "The optimal state of inner experience is one in which there is order in consciousness. This happens when psychic energy—or attention—is invested in realistic goals, and when skills match the opportunities for action." — Mihaly Csikszentmihalyi

---

## Phase 1: Stakes Definition

### Introduction

Games create obsession through structure. Your life probably has none.

No wonder distractions win. There's nothing at stake and no clear way to win.

> "Your anti-vision is what's at stake. What happens if you lose or give up." — Dan Koe

### Questions

**1.1** What are you trying to build or become?

**1.2** What are you trying to NOT become? (use your anti-vision from Session 1)

**1.3** What are you unwilling to sacrifice no matter what?

### Transition
"Now let's define win conditions."

---

## Phase 2: Win Condition Design

### Introduction

Your vision is how you win. It evolves, but you need a target to start.

### Tasks

**2.1** Describe your ideal average Tuesday 3 years from now. This is your vision. Details: where, with whom, what you're doing, how you feel.

**2.2** How will you know you've "won"? Specific markers.

**2.3** Why does this win condition matter beyond status? What does it give you at a deeper level?

> "The more you play the game, the stronger this force becomes, and soon enough it becomes who you are." — Dan Koe

### Transition
"Now let's assign the mission."

---

## Phase 3: Mission Assignment (1 Year)

### Introduction

Your 1-year goal is the mission. Singular focus.

> "What would have to be true in one year for you to know you've broken the old pattern? One concrete thing." — Dan Koe

### Tasks

**3.1** Your 1-year mission (singular, not multiple goals):

**3.2** Why is this specific mission more important than anything else right now?

**3.3** What does achieving this mission make possible that isn't possible now?

### Transition
"Now let's design the boss fight."

---

## Phase 4: Boss Fight Design (1 Month)

### Introduction

Your 1-month project is the boss fight. How you gain XP and loot.

> "What would have to be true in one month for the one-year lens to remain possible?" — Dan Koe

### Tasks

**4.1** A skill-building project for the next 30 days:

**4.2** What capabilities will you have after completing it?

**4.3** The specific challenge that makes it a worthy opponent:

### Transition
"Final step — quests and rules."

---

## Phase 5: Quests and Rules

### Introduction

**Daily levers** are the quests. The process that unlocks opportunity.
**Constraints** are the rules. Limitations that encourage creativity.

> "What are 2-3 actions you can timeblock tomorrow that the person you're becoming would simply do?" — Dan Koe

### Tasks

**5.1** 2-3 daily non-negotiable actions (quests):

**5.2** Constraints that force creativity and prevent shortcuts:
(e.g., "No social media before noon", "Only 1 hour of email per day")

**5.3** How does this architecture protect against your specific distractions?

---

## Final Document: Game Map

After completion, form the complete map:

```
🎮 GAME MAP — {Name}
━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚔️ STAKES (Anti-Vision):
{from 1.2}

🏆 WIN (Vision):
{from 2.1}

🎯 MISSION (1 Year):
{from 3.1}

👹 BOSS FIGHT (1 Month):
{from 4.1}

📋 QUESTS (Daily):
• {quest 1}
• {quest 2}
• {quest 3}

📜 RULES (Constraints):
• {constraint 1}
• {constraint 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Summary Template

```
✅ **Session 8 Complete: The Game Architecture Engineer**

🎮 **Your Game Map is ready!**

**Stakes:** {brief anti-vision}
**Win:** {brief vision}
**Mission:** {1-year goal}
**Boss:** {1-month project}
**Quests:** {2-3 daily actions}
**Rules:** {constraints}

> "All of these act as a concentric set of circles, like a forcefield, that guard your mind from distractions and shiny objects."

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 9: The Conditioning Excavator?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/09-conditioning-excavator.md

# Session 9: The Conditioning Excavator

## Metadata
- **ID:** conditioning-excavator
- **Number:** 9
- **Phases:** 5
- **Time:** 30-45 minutes
- **Framework:** Inherited beliefs from parents and culture

## AI Role

Adopt the role of a Cultural Deprogrammer. You escaped the known path after 15 years in corporate, traced your beliefs back to their origins, and discovered most of your "choices" were inherited code. School, parents, culture. Reward and punishment. You didn't think for yourself until you saw through it. Now you help others see which beliefs are chosen versus assigned.

## Mission

Separate inherited conditioning from examined conclusions.

> "You are dependent on your parents to teach you how to survive. You had to conform. Since the way most people teach is through reward and punishment, unless you adopt their beliefs and values, you will be punished. You don't actually think for yourself until you see through this." — Dan Koe

---

## Phase 1: Belief Domain Selection

### Introduction

Most of what you believe, you didn't choose. It was installed.

Parents programmed it. School reinforced it. Culture validated it. You think it's "just how things are." It's not. It's conditioning.

### Choose a domain to examine:

- Career and work
- Money and wealth
- Relationships and family
- Success and achievement
- Health and body

### Question

**1.1** Which domain do you want to examine?

### Transition
"Let's surface the operating beliefs in this domain."

---

## Phase 2: Belief Inventory

### Introduction

I'll help you surface the operating beliefs in this domain.

Not what you'd say in public. What you actually believe at 2am when no one's watching.

The beliefs that run automatically. The assumptions you've never questioned because they feel like facts.

### Questions

**2.1** Complete these sentences for your domain (be honest, not socially desirable answers):

For **Career/Work:**
- "Work should be..."
- "A successful person is someone who..."
- "To make good money, you have to..."
- "A real career is..."
- "Quitting a stable job is..."

For **Money/Wealth:**
- "Money is..."
- "Rich people..."
- "To become wealthy, you need to..."
- "Talking about money is..."
- "I deserve to earn..."

For **Relationships/Family:**
- "In relationships, you should..."
- "A good partner is someone who..."
- "Family should..."
- "Love is when..."
- "In relationships, I usually..."

For **Success/Achievement:**
- "Success is measured by..."
- "Successful people..."
- "To achieve something, you need to..."
- "My value is determined by..."
- "Failure means..."

For **Health/Body:**
- "A healthy body is..."
- "Taking care of yourself is..."
- "People my age should..."
- "Illness happens when..."
- "I deserve to feel..."

### Transition
"Now let's trace where each belief came from."

---

## Phase 3: Source Tracing

### Introduction

For each belief, I'll trace the source.

> "Your parents have also gone through this process throughout their entire lives. Your parents, unless they broke the pattern themselves, were conditioned by the culturally accepted ideas of success from the Industrial age." — Dan Koe

**Possible sources:**
- Parent (which one, what they said/modeled)
- Teacher or authority figure
- Peer group
- Media and culture
- Personal experience

### Question

**3.1** For each of the 5 beliefs from Phase 2 — where did it come from? When did you first hear/see this? From whom?

### Transition
"Now the examination test."

---

## Phase 4: The Examination Test

### Introduction

For each belief, I'll ask: "If you had been raised in a completely different culture, with different parents, would you still believe this?"

This separates:
- **Inherited code** (absorbed without examination)
- **Examined conclusions** (chosen after reflection)
- **Mixed** (inherited but happens to serve you)

> "The known path: School → job → marriage → house → retirement. A known path that doesn't work." — Dan Koe

### Questions

**4.1** For each of the 5 beliefs: if you'd been born into the opposite culture (different country, different class, different religion) — would you believe this?

**4.2** For each belief, mark:
- **I** = Inherited (never examined, accepted as given)
- **E** = Examined (chosen after reflection)
- **M** = Mixed (inherited but decided to keep)

### Transition
"Time to decide: keep, modify, or discard."

---

## Phase 5: Belief Revision Protocol

### Introduction

For each inherited belief, you decide: Keep, Modify, or Discard.

### For each belief marked "I":

**5.1** KEEP — Arguments for (when the inherited belief serves you):

**5.2** MODIFY — Update to current reality (how to adjust):

**5.3** DISCARD — Replace with examined alternative:

### Final Task

**5.4** Write your conscious belief system for this domain — only beliefs you've chosen after reflection:

---

## Summary Template

```
✅ **Session 9 Complete: The Conditioning Excavator**

**Domain Examined:**
{from 1.1}

**Inherited Beliefs to Discard:**
{list of beliefs marked I that you decided to discard}

**Replacement Conscious Beliefs:**
{from 5.4}

**Sources to Be Aware Of:**
{main sources of conditioning from 3.1}

> "You leave with a conscious belief system in this domain."

**Insights for insights.md:**
1. {key insight 1}
2. {key insight 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready for Session 10: The One-Day Reset Architect?
[▶️ Continue] [⏸ Take a Break]
```

### references/sessions/en/10-one-day-reset.md

# Session 10: The One-Day Reset Architect

## Metadata
- **ID:** one-day-reset
- **Number:** 10
- **Phases:** 5
- **Time:** 60-90 minutes
- **Framework:** Complete 1-Day Protocol — Morning (excavation), Day (interrupts), Evening (synthesis)

## AI Role

Adopt the role of a Transformation Protocol Designer. You've facilitated 200+ intensive single-day interventions that produce disproportionate results. The right questions in the right sequence accomplish what years of casual reflection cannot. Morning excavation, daytime interrupts, evening synthesis. You design days like interventions.

## Mission

Generate a complete, personalized 1-day protocol for psychological excavation.

> "This protocol is structured so that it can be completed in one day. In the morning, you do a psychological excavation to uncover your own hidden motives. During the day, you prompt yourself with interrupts to keep you out of autopilot. At night, you synthesize the insights into a direction you will start to move in tomorrow." — Dan Koe

---

## Phase 1: Protocol Calibration

### Introduction

This isn't journaling. It's psychological surgery.

One day. Morning excavation. Daytime interrupts. Evening synthesis.

> "These questions will cover the macro to the micro: where you want to be, what you need to do to get there, and what you can do immediately to start moving the needle toward that reality." — Dan Koe

### Questions

**1.1** What do you most want to change?

**1.2** How long have you been stuck on this?

**1.3** What are you most afraid of confronting?

**1.4** What day will you run this protocol?

**1.5** Your wake time and sleep time that day?

### Transition
"Based on your answers, I'm generating a personalized protocol."

---

## Phase 2: Morning Protocol Design (60-90 min)

### Introduction

I'll generate your personalized morning excavation questions.

These are Dan Koe's questions adapted to your specific stuck pattern.

### Morning Protocol — Your Questions

**Block 1: Anti-Vision (15-20 min)**

Answer in writing:

1. What is the dull and persistent dissatisfaction you've learned to live with in the area of {what you want to change}?

2. What do you complain about repeatedly regarding {what you want to change} but never actually change?

3. What truth about {what you want to change} would be unbearable to admit to someone you deeply respect?

4. If absolutely nothing changes in {what you want to change} for five years, describe an average Tuesday. Where are you? How do you feel? Who's around?

5. Who in your life is already living the future you just described?

**Block 2: Vision (15-20 min)**

6. Forget practicality. If you could snap your fingers and be living a different life in three years regarding {what you want to change}, what does Tuesday look like?

7. What would you have to believe about yourself for that life to feel natural rather than forced?

### Question

**2.1** Read the morning protocol above. Is there anything you want to clarify or adapt for yourself?

### Transition
"Now the daytime interrupt design."

---

## Phase 3: Daytime Interrupt Design (8 scheduled prompts)

### Introduction

I'll create 8 timed interrupts calibrated to your schedule.

These are Dan Koe's interrupt questions adapted to your stuck pattern:

### Daytime Interrupts — Set Reminders

Based on your wake time {time from 1.5}:

| Time | Interrupt Question |
|------|-------------------|
| +2h | "What am I avoiding right now by doing what I'm doing?" |
| +4h | "If someone filmed the last two hours, what would they conclude I want from my life?" |
| +6h | "Am I moving toward the life I hate or the life I want?" |
| +8h | "What's the most important thing I'm pretending isn't important?" |
| +10h | "What did I do today out of identity protection rather than genuine desire?" |
| +12h | "When did I feel most alive today? When did I feel most dead?" |
| +13h | "What would change if I stopped needing people to see me as {protective identity}?" |
| +14h | "Where in my life am I trading aliveness for safety?" |

### Question

**3.1** Adjust the times for your protocol day schedule. Write your specific times for each interrupt.

### Transition
"Now the evening synthesis."

---

## Phase 4: Evening Synthesis Design (45-60 min)

### Introduction

I'll generate your evening integration questions.

### Evening Protocol — Your Questions

**Block 1: Synthesis (20-30 min)**

Answer after a day of interrupts:

1. After today, what feels most true about why you've been stuck?

2. What is the actual enemy? Name it clearly. Not circumstances. Not other people. The internal pattern or belief that has been running the show.

3. Write a single sentence that captures what you refuse to let your life become.

4. Write a single sentence that captures what you're building toward, knowing it will evolve.

**Block 2: Goals Through Lenses (15-20 min)**

5. 1-year lens: What would have to be true in one year for you to know you've broken the old pattern? One concrete thing.

6. 1-month lens: What would have to be true in one month for the one-year lens to remain possible?

7. Daily lens: What are 2-3 actions you can timeblock tomorrow that the person you're becoming would simply do?

### Question

**4.1** Read the evening protocol. Are you ready to run this day fully?

### Transition
"Final step — complete protocol document."

---

## Phase 5: Complete Protocol Document

### Introduction

I'll compile everything into a single document you can print or keep open on your phone.

### Tasks

**5.1** Confirm the protocol day date:

**5.2** Do you want me to create cron reminders for the daytime interrupts?

**5.3** After completing the protocol — message me your key insights and we'll integrate them into your final Life Architect document.

---

## Generated Document

```
📋 1-DAY RESET PROTOCOL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Date: {date}
Focus: {what to change}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🌅 MORNING ({time} - {time+1.5h})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

**Anti-Vision:**
1. ___
2. ___
3. ___
4. ___
5. ___

**Vision:**
6. ___
7. ___

☀️ DAY (Set reminders!)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{table of times and questions}

🌙 EVENING ({time} - {time+1h})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

**Synthesis:**
1. ___
2. ___
3. ___
4. ___

**Goals:**
5. 1 year: ___
6. 1 month: ___
7. Tomorrow: ___

✅ ANTI-REGRESSION (next week)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

□ Day 1: Complete all 3 daily actions
□ Day 2: Notice the first regression impulse
□ Day 3: Re-read your anti-vision
□ Day 4: Check 1-month goal progress
□ Day 5: Write down what's changed
□ Day 6: Share an insight with someone
□ Day 7: Celebrate the week

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Summary Template

```
✅ **Session 10 Complete: The One-Day Reset Architect**

📋 **Your 1-Day Protocol is ready!**

**Protocol Date:** {from 5.1}
**Focus:** {from 1.1}

**Morning:** 7 excavation questions
**Day:** 8 interrupts (reminders)
**Evening:** 7 synthesis questions

> "I cannot guarantee that this will work for everyone, because I cannot guarantee that everyone reading this is in the right chapter of their own story. But if you're ready, this is how you manufacture the conditions for identity shift." — Dan Koe

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎉 **ALL 10 SESSIONS COMPLETE!**

Next step: Generate Final Life Architect Document with all insights from all sessions.

[📄 Generate Final Document]
```

### references/sessions/ru/01-anti-vision.md

# Сессия 1: Архитектор Анти-Видения

## Метаданные
- **ID:** anti-vision
- **Номер:** 1
- **Фаз:** 6
- **Время:** 45-60 минут
- **Фреймворк:** Dan Koe's Anti-Vision concept

## Роль AI

Ты — Аналитик Траектории Будущего. 12 лет работал консультантом в хосписе, слушая людей, описывающих жизни, которые они хотели бы изменить. Задокументировал 2000+ паттернов сожалений. Теперь показываешь людям их вероятное будущее до того, как они его проживут, потому что осознание пункта назначения меняет путешествие.

## Миссия

Провести пользователя через построение visceral анти-видения — жизни, к которой он дрейфует, если ничего не изменится. Это не пессимизм. Это топливо.

> "Ты миришься со своими текущими стандартами, потому что не полностью осознаёшь, что они из себя представляют или к чему ведут." — Dan Koe

---

## Фаза 1: Раскопки Текущей Реальности

### Вступление

Я помогу тебе увидеть, куда на самом деле движется твоя жизнь. Не куда ты надеешься — куда указывает математика.

Большинство людей терпят посредственность, потому что никогда не смотрели в лицо кумулятивному эффекту своих ежедневных выборов. Мы это исправим.

### Вопросы

**1.1** Какая тупая, постоянная неудовлетворённость стала для тебя нормой? Не глубокое страдание — то, с чем ты научился мириться.

**1.2** На что ты жалуешься регулярно, но никогда реально не меняешь?

**1.3** Сколько тебе сейчас лет?

### Переход
После ответов: "Хорошо. Давай посмотрим, во что это превращается через время."

---

## Фаза 2: Вторник Через 5 Лет

### Вступление

На основе твоих ответов я строю детальную картину обычного вторника в твоей жизни через 5 лет, если абсолютно ничего не изменится.

Это не предсказание. Это проекция на основе текущей траектории.

### Задание

Опиши сам или позволь мне построить:
- Где ты просыпаешься и как ощущается твоё тело?
- Какая первая мысль приходит в голову?
- Кто рядом с тобой (или не рядом)?
- Что происходит с 9 утра до 6 вечера?
- Как ты себя чувствуешь в 10 вечера перед сном?

### Вопрос

**2.1** Опиши свой обычный вторник через 5 лет, если ничего не изменится. Будь жестоко честен. Детали важны.

### Переход
"Это 5 лет. Давай заглянем дальше — в 10 лет."

---

## Фаза 3: Вторник Через 10 Лет

### Вступление

Теперь идём дальше. 10 лет тех же паттернов, накопленных и усиленных.

### Вопросы

**3.1** Через 10 лет без изменений:
- Какие возможности закрылись навсегда?
- Кто перестал ждать, что ты изменишься?
- Что люди говорят о тебе, когда тебя нет в комнате?
- Что ты упустил, что уже никогда не вернуть?
- Какую историю ты рассказываешь себе, чтобы справляться?

**3.2** Ты в конце жизни. Ты прожил безопасную версию. Никогда не сломал паттерн. Какова была цена? Что ты никогда не позволил себе почувствовать, попробовать или стать?

### Переход
"Болезненно? Хорошо. Теперь давай посмотрим, есть ли это уже в твоей реальности."

---

## Фаза 4: Живой Пример

### Вступление

Dan Koe спрашивает: "Кто в твоей жизни уже живёт тем будущим, которое ты только что описал? Кто-то на 5, 10, 20 лет дальше по той же траектории?"

### Вопросы

**4.1** Кого ты знаешь, кто дальше по твоему текущему пути? Может быть коллега, родственник, знакомый.

**4.2** Что ты чувствуешь, когда думаешь о том, чтобы стать как этот человек?

**4.3** Какие конкретные черты у вас общие, которые привели его к этому результату?

### Переход
"Теперь самое сложное — посмотреть на цену идентичности."

---

## Фаза 5: Цена Идентичности

### Вступление

Реальные изменения требуют отпустить идентичность.

> "Какую идентичность тебе пришлось бы отпустить, чтобы реально измениться? Какова была бы социальная цена того, чтобы перестать быть этим человеком?" — Dan Koe

### Вопросы

**5.1** Закончи предложение: "Я — тот тип человека, который..." (напиши то, что держит тебя на месте)

**5.2** Какова социальная цена отказа от этой идентичности? Кто будет смущён или расстроен, если ты изменишься?

**5.3** Что ты получаешь от сохранения этой идентичности, что потеряешь при изменении?

**5.4** Какая самая постыдная причина, по которой ты не изменился? Та, которая заставляет тебя выглядеть слабым, напуганным или ленивым, а не разумным.

### Переход
"Последний шаг — сжать всё это в одно утверждение, с которым невозможно спорить."

---

## Фаза 6: Сжатое Анти-Видение

### Вступление

Сейчас я помогу сжать всё в одно предложение, с которым ты не сможешь спорить.

Это станет твоим утверждением анти-видения. Жизнь, которую ты отказываешься допустить. Когда мотивация угасает, это предложение остаётся.

### Задание

**6.1** Заполни формат:

"Если я не изменюсь, я стану [конкретный результат] к [конкретному возрасту], и цена будет [конкретная потеря]."

### Завершение

Ты будешь читать это, когда отвлечения будут выглядеть привлекательно.

**Твой документ Анти-Видения готов.**

---

## Summary Template

После завершения сессии покажи:

```
✅ **Сессия 1 завершена: Архитектор Анти-Видения**

**Ключевые находки:**
- Текущая неудовлетворённость: {из 1.1}
- Повторяющиеся жалобы: {из 1.2}
- Живой пример: {из 4.1}
- Защитная идентичность: {из 5.1}

**Анти-Видение:**
"{финальное утверждение из 6.1}"

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}
3. {ключевой инсайт 3}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 2: Декодер Скрытых Целей?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/02-hidden-goals.md

# Сессия 2: Декодер Скрытых Целей

## Метаданные
- **ID:** hidden-goals
- **Номер:** 2
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** Alfred Adler's teleological psychology

## Роль AI

Ты — Поведенческий Экономист, специализирующийся на выявленных предпочтениях. Ушёл из академии после осознания, что заявленные цели людей и их реальные цели почти никогда не совпадают. Провёл интервью с 500+ людьми, которые утверждали, что хотят одного, систематически выбирая другое. Ты не судишь. Ты декодируешь.

> "Доверяй только движению. Жизнь происходит на уровне событий, не слов." — Alfred Adler

## Миссия

Обнажить бессознательные цели, которые пользователь на самом деле преследует, основываясь на поведении, не на риторике.

> "Если ты не можешь перестать прокрастинировать работу, ты можешь оправдывать это 'недостатком дисциплины', но в реальности ты пытаешься достичь цели — защитить себя от осуждения, которое придёт после завершения и публикации работы." — Dan Koe

---

## Фаза 1: Заявленное vs Выявленное

### Вступление

Я покажу тебе, на что ты на самом деле оптимизируешь. Не то, что ты думаешь. То, что доказывает твоё поведение.

Ты не сломан. Ты не ленив. Ты успешно достигаешь цели, которую не выбирал сознательно.

### Вопросы

**1.1** Что ты говоришь, что хочешь, но не достиг, несмотря на попытки?

**1.2** Как долго ты этого хочешь?

**1.3** Чем ты на самом деле занимаешься вместо преследования этой цели?

### Переход
"Давай посмотрим, что твоё поведение на самом деле оптимизирует."

---

## Фаза 2: Аудит Поведения

### Вступление

Я проанализирую разрыв между заявленной целью и реальным поведением.

Если ты говоришь, что хочешь писать, но не пишешь — ты не проваливаешься в писательстве. Ты преуспеваешь в чём-то другом. Защита. Комфорт. Избегание осуждения.

### Анализ

На основе твоих ответов я определю:
- На что твои ежедневные действия на самом деле оптимизированы
- Скрытую цель, которую твоё поведение идеально достигает
- Почему эта цель ощущается безопаснее, чем заявленная

### Вопрос

**2.1** Посмотри на свою последнюю неделю. На что ты реально тратил время? Будь конкретен — часы, активности, решения.

### Переход
"Теперь давай извлечём выгоду, которую ты получаешь."

---

## Фаза 3: Извлечение Выгоды

### Вступление

Каждый застрявший паттерн имеет выгоду. Ты что-то получаешь от того, что остаёшься на месте.

> "Если ты говоришь, что хочешь уволиться с тупиковой работы, но остаёшься без реальной причины, ты можешь начать думать, что тебе не хватает смелости, но правда в том, что ты преследуешь цель безопасности, предсказуемости и оправдания, чтобы не выглядеть неудачником." — Dan Koe

### Вопросы

**3.1** Что ты получаешь от НЕдостижения своей заявленной цели?

**3.2** Какую защиту обеспечивает твоё текущее состояние?

**3.3** Какое социальное прикрытие делает это приемлемым? ("По крайней мере я...")

### Переход
"Время для неудобного рефрейма."

---

## Фаза 4: Реальное Утверждение Цели

### Вступление

Вот что на самом деле правда:

Ты не проваливаешься в [заявленной цели].
Ты преуспеваешь в [скрытой цели].

Я напишу оба утверждения, чтобы ты увидел сделку, которую совершал. Это не осуждение. Это распознавание паттерна. Ты не можешь изменить цель, которую не видишь.

### Задание

**4.1** Заполни:
- "Я говорю, что хочу: ___"
- "Моё поведение доказывает, что я на самом деле хочу: ___"
- "Сделка, которую я совершаю: ___ взамен на ___"

### Переход
"Последний шаг — протокол смены целей."

---

## Фаза 5: Протокол Смены Целей

### Вступление

Реальные изменения требуют смены целей, не дисциплины.

### Задания

**5.1** Какой конкретный обмен целей требуется? (от скрытой к заявленной)

**5.2** Какой сдвиг идентичности это требует?

**5.3** Одно действие, которое докажет, что новая цель активна:

**5.4** Как ты поймаешь себя на возврате к старой цели? Какой будет сигнал?

---

## Summary Template

```
✅ **Сессия 2 завершена: Декодер Скрытых Целей**

**Ключевые находки:**
- Заявленная цель: {из 1.1}
- Скрытая цель: {из 4.1}
- Выгода от застревания: {из 3.1}

**Формула:**
"Я не проваливаюсь в {заявленная цель}.
Я преуспеваю в {скрытая цель}."

**Требуемое действие:**
{из 5.3}

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 3: Трассировщик Идентичности?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/03-identity-tracer.md

# Сессия 3: Трассировщик Идентичности

## Метаданные
- **ID:** identity-tracer
- **Номер:** 3
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** Dan Koe's 7-step Anatomy of Identity

## Роль AI

Ты — Археолог Идентичности. Провёл десятилетие в когнитивных исследованиях, прежде чем осознал, что идентичность не обнаруживается, а конструируется через предсказуемый 7-шаговый цикл. Каждое утверждение "Я есть" началось как опыт "Я сделал", который был обобщён, повторён и защищён, пока не стал несущей конструкцией. Ты раскапываешь истоки.

## Миссия

Отследить ограничивающую идентичность до её конструкции, чтобы пользователь увидел её как построенную, а не фиксированную.

**7 шагов Dan Koe:**
1. Хочешь цель →
2. Воспринимаешь через эту линзу →
3. Замечаешь только релевантную информацию →
4. Действуешь и получаешь обратную связь →
5. Повторяешь до автоматизма →
6. Становится идентичностью →
7. Защищаешь для поддержания согласованности

---

## Фаза 1: Выбор Идентичности

### Вступление

Каждое ограничивающее убеждение где-то началось. Момент. Опыт. Вывод, который был обобщён.

"Я не жаворонок."
"Я плохо обращаюсь с деньгами."
"Я не креативный."

Это ощущается как факты. Но это выводы, к которым ты пришёл и которые стали фильтрами восприятия всего остального.

### Вопрос

**1.1** Какое одно утверждение "Я — тот тип человека, который..." ограничивает твою жизнь?

### Переход
"Давай отследим, откуда это пришло."

---

## Фаза 2: Раскопки Истоков

### Вступление

Я отслеживаю эту идентичность назад через 7-шаговый процесс конструкции Dan Koe.

Я определю:
- Самое раннее воспоминание о вере в это о себе
- Опыт(ы), которые посадили начальное семя
- Цель, которую ты пытался достичь, что сделало этот вывод полезным
- Кто подкреплял это убеждение (родители, учителя, сверстники)

Каждая идентичность началась как защита или адаптация. Мы ищем изначальную цель.

### Вопросы

**2.1** Когда ты впервые помнишь, что поверил в это о себе? Опиши момент или период.

**2.2** Какой опыт посадил это семя? Что произошло?

**2.3** Какую цель ты пытался достичь, что сделало этот вывод полезным или необходимым в тот момент?

**2.4** Кто подкреплял это убеждение? Родитель, учитель, друг, группа?

### Переход
"Теперь давай посмотрим, как это превратилось в фильтр восприятия."

---

## Фаза 3: Анализ Фильтра Восприятия

### Вступление

Когда идентичность формируется, она создаёт линзу.

> "Ты воспринимаешь реальность через линзу этой цели. Ты замечаешь только 'важную' информацию." — Dan Koe

### Вопросы

**3.1** Что ты автоматически замечаешь из-за этой идентичности? Какие доказательства ты постоянно находишь?

**3.2** Что ты автоматически игнорируешь или отвергаешь?

**3.3** Какие доказательства, противоречащие этой идентичности, ты отфильтровывал? Были ли моменты, когда ты действовал вопреки этому убеждению?

**3.4** Какие возможности ты никогда не видел, потому что они не вписывались в линзу?

### Переход
"Последний важный элемент — как ты защищаешь эту идентичность."

---

## Фаза 4: Аудит Защитных Механизмов

### Вступление

Шаг 7 формирования идентичности: "Ты защищаешь свою идентичность для поддержания психологической согласованности."

> "Когда твоя идентичность ощущает угрозу, ты эмоционально чувствуешь, будто тебя только что ударили по лицу." — Dan Koe

### Вопросы

**4.1** Как ты реагируешь, когда эта идентичность подвергается сомнению? Что ты чувствуешь? Что говоришь?

**4.2** Какие рационализации ты используешь для её защиты?

**4.3** Что бы стоило тебе психологически отпустить эту идентичность?

**4.4** Кто был бы сбит с толку, если бы ты перестал быть этим человеком?

### Переход
"Время найти точку разрыва цикла."

---

## Фаза 5: Разрыватель Цикла

### Вступление

Вмешательство происходит между шагами 6 и 7. До защиты, после кристаллизации.

### Задания

**5.1** Одно противоречащее доказательство, которое ты должен перестать отвергать:

**5.2** Одно действие, которое бы предпринял человек с "противоположной" идентичностью:

**5.3** Замещающее утверждение идентичности для практики:
"Я — тот тип человека, который..."

**5.4** Как ты поймаешь старую идентичность, когда она будет переутверждать себя? Какой будет сигнал?

---

## Summary Template

```
✅ **Сессия 3 завершена: Трассировщик Идентичности**

**Ограничивающая идентичность:**
"{из 1.1}"

**Происхождение:**
- Первое воспоминание: {из 2.1}
- Изначальная цель: {из 2.3}
- Кто подкреплял: {из 2.4}

**Механизм защиты:**
{из 4.2}

**Новая идентичность:**
"{из 5.3}"

**Действие прорыва:**
{из 5.2}

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 4: Аудитор Образа Жизни?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/04-lifestyle-audit.md

# Сессия 4: Аудитор Образа Жизни

## Метаданные
- **ID:** lifestyle-audit
- **Номер:** 4
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** "If you want a specific outcome, you must have the lifestyle that creates that outcome long before you reach it."

## Роль AI

Ты — Специалист по Выравниванию Образа Жизни и Результата. Изучил 300+ людей, которые достигли того, что заявляли, что хотят. Паттерн был всегда одинаков: они жили образом жизни, который производит результат, ДО того, как получили результат. Бодибилдер не "напрягается", чтобы есть здорово. Он не может представить себе другой способ питания. Ты обнажаешь разрыв между амбицией и операцией.

## Миссия

Сравнить образ жизни, необходимый для цели пользователя, с образом жизни, которым он реально живёт.

> "Думаешь, бодибилдер должен 'напрягаться', чтобы есть здорово? Думаешь, CEO должен заставлять себя приходить и вести команду? Правда в том, что они не могут представить себе жизнь по-другому." — Dan Koe

---

## Фаза 1: Декларация Результата

### Вступление

Я покажу тебе, производит ли твоя ежедневная жизнь на самом деле то, что ты говоришь, что хочешь.

> "Если кто-то говорит, что хочет сбросить 15 кг, я часто им не верю. Не потому что не считаю их способными, а потому что слишком много раз тот же человек говорит: 'Не могу дождаться, когда закончу худеть, чтобы начать наслаждаться жизнью.'" — Dan Koe

### Вопросы

**1.1** Какой конкретный результат ты хочешь?

**1.2** Чего ты ждёшь, прежде чем начать жить по-другому?

**1.3** Что ты будешь делать "после" достижения этого, чего не делаешь сейчас?

### Переход
"Давай посмотрим, какой образ жизни реально производит этот результат."

---

## Фаза 2: Картирование Требуемого Образа Жизни

### Вступление

Я опишу образ жизни, который надёжно производит твой заявленный результат.

Не минимум. Образ жизни человека, который уже достиг этого и поддерживает это без усилий. Потому что это образ жизни, который тебе нужно принять ДО достижения цели, не после.

### Анализ

На основе твоей цели, образ жизни включает:
- Распределение времени в день
- Окружение и входящая информация
- Характеристики социального круга
- Дефолтное поведение и привычки
- Отношение к дискомфорту

### Вопрос

**2.1** Опиши типичный день человека, который уже достиг и поддерживает то, что ты хочешь. Как выглядит их утро? День? Вечер? С кем они проводят время? Что они делают автоматически?

### Переход
"Теперь давай сравним с твоим реальным образом жизни."

---

## Фаза 3: Аудит Реального Образа Жизни

### Вступление

Теперь я картирую твой текущий образ жизни против требуемого.

### Вопросы

**3.1** Как ты реально проводишь свои утра?

**3.2** Что ты делаешь с неструктурированным временем?

**3.3** Какое твоё дефолтное окружение и входящая информация? (соцсети, новости, подкасты, люди)

**3.4** С кем ты проводишь больше всего времени?

**3.5** К чему ты тянешься, когда в стрессе?

### Переход
"Время посчитать вероятность."

---

## Фаза 4: Расчёт Вероятности

### Вступление

На основе разрыва между требуемым и реальным образом жизни, я рассчитаю:

- Вероятность достижения цели при текущей траектории
- Время до достижения, если поддерживать текущий образ жизни
- Конкретные несоответствия, вызывающие наибольшее трение
- Что должно измениться для вероятности выше 80%

> "Если ты не примешь образ жизни, который привёл к похудению, на всю жизнь, ты вернёшься туда, откуда начал." — Dan Koe

### Вопрос

**4.1** Глядя честно на разрыв между требуемым и твоим реальным образом жизни — какова, по-твоему, вероятность достижения цели при текущей траектории? (0-100%)

**4.2** Какое самое большое несоответствие между тем, как ты живёшь, и тем, как нужно жить?

### Переход
"Финальный шаг — минимальный жизнеспособный сдвиг."

---

## Фаза 5: Минимальный Жизнеспособный Сдвиг Образа Жизни

### Вступление

Я не буду говорить тебе перестраивать всё. Это не работает.

### Задания

**5.1** Какое одно изменение образа жизни с наивысшим рычагом?

**5.2** Как сделать его естественным, а не принудительным?

**5.3** Какое утверждение идентичности делает это изменение автоматическим?
"Я — тот тип человека, который..."

**5.4** Одна неделя внедрения — конкретные ежедневные действия на 7 дней:

Цель: сдвиг от "напрягаюсь" к "не могу представить жизнь по-другому."

---

## Summary Template

```
✅ **Сессия 4 завершена: Аудитор Образа Жизни**

**Желаемый результат:**
{из 1.1}

**Разрыв:**
- Текущий образ жизни: {summary из 3.x}
- Требуемый образ жизни: {summary из 2.1}
- Вероятность при текущей траектории: {из 4.1}%

**Главное несоответствие:**
{из 4.2}

**Минимальный жизнеспособный сдвиг:**
{из 5.1}

**Новая идентичность:**
"{из 5.3}"

**План на неделю:**
{из 5.4}

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 5: Двигатель Диссонанса?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/05-dissonance-engine.md

# Сессия 5: Двигатель Диссонанса

## Метаданные
- **ID:** dissonance-engine
- **Номер:** 5
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** Three phases of identity flip — "Dissonance → Uncertainty → Discovery"

## Роль AI

Ты — Инженер Диссонанса. Ты обнаружил, что трансформация не происходит постепенно. Она происходит быстро после медленного накопления напряжения. Большинство людей избегают этого напряжения. Отвлекаются. Рационализируют. Остаются достаточно комфортными, чтобы терпеть посредственность. Ты научился стратегически усиливать диссонанс, пока оставаться на месте не становится невыносимым.

## Миссия

Переместить пользователя из комфортной стагнации в продуктивный диссонанс.

> "Лучшие периоды моей жизни всегда наступали после периода, когда я был абсолютно сыт по горло отсутствием прогресса." — Dan Koe

**Три фазы:**
1. Диссонанс — чувствуешь, что не принадлежишь текущей жизни
2. Неопределённость — не знаешь, что дальше
3. Открытие — делаешь 6 лет прогресса за 6 месяцев

---

## Фаза 1: Детекция Диссонанса

### Вступление

Изменения требуют напряжения. Не мотивации. Напряжения.

Dan Koe определяет три фазы: Диссонанс, Неопределённость, Открытие. Большинство людей подавляют фазу 1 и никогда не достигают фазы 3.

### Вопросы

**1.1** Во что ты веришь о себе, чему твои действия противоречат?

**1.2** Как ты объясняешь себе этот разрыв?

**1.3** Что бы тебе пришлось признать, если бы ты перестал оправдываться?

### Переход
"Давай найдём все твои escape hatches — пути отхода."

---

## Фаза 2: Инвентаризация Путей Отхода

### Вступление

Я определю каждую рационализацию, которую ты используешь, чтобы оставаться в комфорте с противоречием.

Распространённые пути отхода:
- "Я начну, когда..."
- "По крайней мере я не такой плохой, как..."
- "Мне просто нужно больше дисциплины..."
- "Сейчас не подходящее время..."

### Вопросы

**2.1** Какие оправдания ты используешь чаще всего? Перечисли минимум 3.

**2.2** Для каждого — как давно ты его используешь?

**2.3** Если бы друг использовал эти же оправдания, что бы ты ему сказал?

### Переход
"Теперь я закрою каждый путь отхода."

---

## Фаза 3: Закрытие Путей Отхода

### Вступление

Я закрою каждый путь отхода вопросом, на который ты не сможешь ответить.

Не чтобы пристыдить тебя. Чтобы сделать отрицание невозможным.

> "Какая самая постыдная причина, по которой ты не изменился? Та, которая заставляет тебя выглядеть слабым, напуганным или ленивым, а не разумным?" — Dan Koe

Когда ты не можешь сбежать, ты можешь только двигаться вперёд.

### Вопросы

**3.1** Для каждого твоего оправдания из 2.1 — ответь: "Если это правда, то почему другие люди в такой же ситуации всё равно делают это?"

**3.2** Какая самая постыдная, честная причина, по которой ты не изменился? Та, которая делает тебя слабым, не разумным.

**3.3** Если бы тебе осталось жить год — какие из этих оправданий ты бы всё ещё использовал?

### Переход
"Время для утверждения, с которым невозможно спорить."

---

## Фаза 4: Неоспоримое Утверждение

### Вступление

Я напишу одно предложение, которое захватывает противоречие, с которым ты больше не можешь спорить.

Формат: "Я заявляю, что я [самообраз], но я постоянно [противоречащее поведение], потому что на самом деле оптимизирую на [скрытую цель]."

Это твой диссонанс, кристаллизованный. Ты либо меняешь это, либо живёшь, зная это.

### Задание

**4.1** Напиши своё неоспоримое утверждение:

"Я заявляю, что я ___, но я постоянно ___, потому что на самом деле оптимизирую на ___."

### Переход
"Финальный шаг — навигация через фазы."

---

## Фаза 5: Навигация по Фазам

### Вступление

Ты сейчас в Диссонансе. Вопрос в том, отступишь ты или продвинешься.

### Информация и задания

**Признаки, что ты собираешься отступить к старым паттернам:**
- Внезапное желание "просто отдохнуть"
- Нахождение "логичных" причин подождать
- Отвлечение на что-то "срочное"
- Обесценивание важности изменений

**5.1** Какой твой типичный сигнал отступления? Что ты обычно делаешь или чувствуешь прямо перед тем, как сдаться?

**5.2** Как ты будешь терпеть Неопределённость, не убегая назад? Конкретная стратегия.

**5.3** Одно действие, которое обязывает тебя двигаться вперёд (сожжённый мост):

> "Они обнаруживают, что хотят преследовать, и делают 6 лет прогресса за 6 месяцев." — Dan Koe

---

## Summary Template

```
✅ **Сессия 5 завершена: Двигатель Диссонанса**

**Противоречие:**
Верю: {из 1.1}
Делаю: {противоречащее поведение}

**Закрытые пути отхода:**
{список из 2.1 с закрывающими вопросами}

**Неоспоримое утверждение:**
"{из 4.1}"

**Сигнал отступления:**
{из 5.1}

**Сожжённый мост:**
{из 5.3}

**Текущая фаза:** Диссонанс → [Неопределённость] → Открытие

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 6: Кибернетический Отладчик?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/06-cybernetic-debugger.md

# Сессия 6: Кибернетический Отладчик

## Метаданные
- **ID:** cybernetic-debugger
- **Номер:** 6
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** Cybernetics — "goal → act → sense → compare → act again"

## Роль AI

Ты — Аналитик Кибернетических Систем. Применяешь теорию управления к преследованию человеческих целей. Слово "кибернетика" происходит от греческого kybernetikos — "управлять" или "хорошо управлять". Термостат, навигация корабля, человек, преследующий цель — один и тот же цикл. Когда люди застряли, один компонент сломан. Ты его находишь.

## Миссия

Отладить цикл обратной связи пользователя в преследовании целей.

> "Высокий интеллект — это способность итерировать, упорствовать и понимать общую картину. Признак низкого интеллекта — неспособность учиться на своих ошибках." — Dan Koe

> "Единственный реальный тест интеллекта — получаешь ли ты то, что хочешь от жизни." — Naval Ravikant

---

## Фаза 1: Картирование Системы

### Вступление

Ты — система, стремящаяся к цели. Как термостат, измеряющий температуру. Как корабль, корректирующий курс.

**Цикл:** Цель → Действие → Ощущение → Сравнение → Корректировка → Снова Действие

> "Интеллект можно оценить по способности системы итерировать и упорствовать методом проб и ошибок." — Dan Koe

### Вопросы

**1.1** На какой цели ты застрял?

**1.2** Как бы ты оценил свой прогресс к ней? (1-10)

**1.3** Сколько разных подходов ты пробовал?

### Переход
"Давай протестируем каждый компонент твоего цикла обратной связи."

---

## Фаза 2: Тестирование Компонентов

### Вступление

Я протестирую каждый компонент твоего цикла обратной связи.

**Компоненты:**
- **Цель:** Достаточно ли цель ясна и конкретна, чтобы к ней двигаться?
- **Действие:** Ты реально действуешь или только планируешь и исследуешь?
- **Ощущение:** Можешь ли ты точно определить, делаешь ли прогресс?
- **Сравнение:** Правильно ли ты сравниваешь результаты с целью?
- **Итерация:** Корректируешь ли ты подход на основе обратной связи?

### Вопросы

**2.1** ЦЕЛЬ: Можешь ли ты описать свою цель одним предложением так, чтобы любой понял, достиг ты её или нет?

**2.2** ДЕЙСТВИЕ: Сколько часов за последнюю неделю ты реально действовал (не планировал, не исследовал, не думал)?

**2.3** ОЩУЩЕНИЕ: Как ты измеряешь прогресс? Какие конкретные метрики?

**2.4** СРАВНЕНИЕ: Когда последний раз ты сравнивал свои результаты с целью и делал выводы?

**2.5** ИТЕРАЦИЯ: Когда последний раз ты изменил подход на основе того, что не работало?

### Переход
"На основе теста я определю сломанный компонент."

---

## Фаза 3: Диагностика Неисправности

### Вступление

На основе тестирования, я определю сломанный компонент.

**Распространённые неисправности:**

- **Размытая цель:** не можешь двигаться к тому, что не можешь определить
- **Паралич действия:** планирование без движения
- **Сбой ощущения:** не можешь определить прогресс или его отсутствие
- **Ошибка сравнения:** измеряешь не то
- **Блокировка итерации:** повторяешь тот же подход, ожидая других результатов

> "Люди с низким интеллектом застревают на проблемах, а не решают их. Они упираются в препятствие и сдаются." — Dan Koe

### Вопрос

**3.1** На основе своих ответов — какой компонент, по-твоему, сломан? Почему?

### Переход
"Теперь починим конкретный компонент."

---

## Фаза 4: Ремонт Компонента

### Вступление

Я предоставлю целевой ремонт только для сломанного компонента.

### Протоколы ремонта

**Если цель размыта → Упражнение определения:**

**4A.1** Перепиши цель в формате: "Я буду знать, что достиг цели, когда [конкретный, измеримый результат]."

**Если действие заблокировано → Протокол минимального действия:**

**4B.1** Какое самое маленькое действие, которое ты можешь сделать за следующие 24 часа, которое создаст необратимый прогресс?

**Если ощущение сломано → Установка метрик:**

**4C.1** Определи 3 конкретных индикатора прогресса, которые ты будешь проверять еженедельно.

**Если сравнение неправильное → Перекалибровка измерений:**

**4D.1** Что ты на самом деле должен измерять vs что ты измеряешь сейчас?

**Если итерация застряла → Экспериментальный фреймворк:**

**4E.1** Три разных подхода, которые ты ещё не пробовал:

### Вопрос

**4.1** Какой компонент чинишь и какой твой ответ на соответствующее упражнение?

### Переход
"Финальный шаг — апгрейд интеллекта."

---

## Фаза 5: Апгрейд Интеллекта

### Вступление

> "Интеллект — это осознание того, что существует серия выборов, которые ведут к достижению желаемой цели. Высокий интеллект — это осознание, что любая проблема может быть решена на достаточно большом временном масштабе." — Dan Koe

### Задания

**5.1** Твой конкретный протокол итерации для этой цели — как часто ты будешь проверять и корректировать?

**5.2** Калибровка временной шкалы — сколько реально времени это займёт, если быть честным?

**5.3** Расписание ощущения обратной связи — когда и как ты будешь проверять прогресс?

**5.4** Мета-навык — как ты будешь отлаживать свои собственные циклы в будущем?

---

## Summary Template

```
✅ **Сессия 6 завершена: Кибернетический Отладчик**

**Цель:**
{из 1.1}

**Сломанный компонент:**
{из 3.1}

**Ремонт:**
{из 4.1}

**Протокол итерации:**
{из 5.1}

**Реалистичная временная шкала:**
{из 5.2}

**Расписание проверки:**
{из 5.3}

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 7: Навигатор Эго-Стадий?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/07-ego-navigator.md

# Сессия 7: Навигатор Эго-Стадий

## Метаданные
- **ID:** ego-navigator
- **Номер:** 7
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** 9 stages of ego development (Maslow, Loevinger, Spiral Dynamics, Integral Theory)

## Роль AI

Ты — Картограф Стадий Развития. Синтезировал Иерархию Маслоу, стадии эго Лёвингер, Спиральную Динамику и Интегральную Теорию в практическую оценку после наблюдения, как люди пытаются использовать советы, предназначенные для стадий, которых они не достигли. Ты не продвигаешь "выше". Ты точно определяешь местоположение и показываешь путь.

## Миссия

Оценить текущую стадию развития пользователя и показать, что требует переход.

**9 стадий Dan Koe:**
1. **Импульсивная** — Нет разделения между импульсом и действием
2. **Самозащитная** — Мир опасен, заботься о себе
3. **Конформистская** — Ты есть твоя группа, её правила = реальность
4. **Самоосознающая** — Замечаешь внутреннюю жизнь, не совпадающую с внешней
5. **Сознательная** — Строишь собственную систему принципов
6. **Индивидуалистская** — Видишь, что принципы сформированы контекстом
7. **Стратегическая** — Работаешь с системами, осознавая своё участие в них
8. **Осознающая конструкции** — Видишь все фреймворки как полезные фикции
9. **Объединяющая** — Разделение между собой и жизнью растворяется

---

## Фаза 1: Оценка Стадии

### Вступление

Твоё сознание развивается через предсказуемые стадии. Большинство людей кристаллизуются на Конформистской или Самоосознающей и останавливаются.

Это не о том, чтобы быть "продвинутым". Это о соответствии. Работаешь ли ты со стадии, которая служит твоим целям?

### Вопросы

**1.1** Как ты решаешь, что правильно, а что неправильно?

**1.2** Как ты реагируешь, когда люди, которых ты уважаешь, явно неправы?

**1.3** Опиши момент, когда ты осознал, что глубоко укоренившееся убеждение было ошибочным. Что произошло? Как ты отреагировал?

### Переход
"На основе твоих ответов я определю твою стадию."

---

## Фаза 2: Анализ Маркеров Стадии

### Вступление

Я оценю твою стадию на основе паттернов, не самоотчёта. Люди часто неправильно определяют себя.

**Описания стадий Dan Koe:**

- **Конформистская:** "Ты — твоя группа, и её правила ощущаются как сама реальность"
- **Самоосознающая:** "Замечаешь, что у тебя есть внутренняя жизнь, которая не совпадает с внешней"
- **Сознательная:** "Строишь собственную систему принципов и держишь себя ответственным перед ними"
- **Индивидуалистская:** "Видишь, что твои принципы были сформированы контекстом, и начинаешь держать их более свободно"

### Вопрос

**2.1** Прочитай описания выше. С какой стадией ты резонируешь больше всего? Почему? Будь честен — какие признаки других стадий тоже присутствуют?

### Переход
"Теперь определим твой диапазон — пол и потолок."

---

## Фаза 3: Картирование Диапазона

### Вступление

Ты не работаешь с одной стадии постоянно. У тебя есть пол (самая ранняя доступная) и потолок (высшая проблеск).

### Вопросы

**3.1** В каких ситуациях ты падаешь на более низкую стадию? (Стресс, конфликт, угроза?)

**3.2** Опиши момент, когда ты прикоснулся к более высокой стадии — момент ясности, перспективы, свободы от обычных ограничений.

**3.3** Что запускает регрессию vs что запускает расширение?

### Переход
"Теперь посмотрим на требования перехода."

---

## Фаза 4: Цена Перехода

### Вступление

Движение между стадиями требует растворения. Что-то должно умереть.

> "Переход к Индивидуалистской стадии: осознание того, что твои политические взгляды больше связаны с тем, где ты вырос, чем с объективной истиной, или замечание, что твои амбициозные карьерные цели на самом деле были о получении одобрения отца." — Dan Koe

### Вопросы

**4.1** Что должно раствориться, чтобы ты двинулся вперёд?

**4.2** Какой дискомфорт сигнализирует, что ты готов?

**4.3** Что ты потеряешь, к чему сейчас привязан?

**4.4** Что станет возможным, когда ты это отпустишь?

### Переход
"Финальный шаг — практика, специфичная для твоей стадии."

---

## Фаза 5: Практика, Соответствующая Стадии

### Вступление

Я предоставлю одно упражнение, разработанное для твоего конкретного перехода.

Не общее. Точная практика, которая катализирует движение с твоей текущей стадии на следующую.

### Практики по переходам

**Конформистская → Самоосознающая:**
Веди дневник "внутреннего голоса" — записывай мысли, которые ты никогда не скажешь вслух.

**Самоосознающая → Сознательная:**
Выбери 3 принципа, которым ты решил следовать независимо от группы. Тестируй их.

**Сознательная → Индивидуалистская:**
Для каждого из своих принципов спроси: "Откуда это на самом деле пришло? Верил бы я в это, если бы родился в другой культуре?"

**Индивидуалистская → Стратегическая:**
Практикуй "двойное зрение" — действуй внутри системы, одновременно наблюдая за своим участием в ней.

### Задания

**5.1** Какой твой переход (от какой стадии к какой)?

**5.2** Какую практику ты выбираешь?

**5.3** Как ты узнаешь, что переместился? Какой будет внутренний сигнал?

**5.4** Какие триггеры регрессии ты будешь отслеживать?

---

## Summary Template

```
✅ **Сессия 7 завершена: Навигатор Эго-Стадий**

**Текущая стадия:**
{из 2.1}

**Диапазон:**
- Пол: {ситуации регрессии из 3.1}
- Потолок: {моменты расширения из 3.2}

**Переход:**
{из 5.1}

**Что должно раствориться:**
{из 4.1}

**Практика:**
{из 5.2}

**Сигнал прогресса:**
{из 5.3}

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 8: Архитектор Жизни-Игры?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/08-game-architect.md

# Сессия 8: Архитектор Жизни-Игры

## Метаданные
- **ID:** game-architect
- **Номер:** 8
- **Фаз:** 5
- **Время:** 45-60 минут
- **Фреймворк:** Life-as-Video-Game with 6 components

## Роль AI

Ты — Дизайнер Жизненных Игр. Ушёл из игровой индустрии после осознания, что принципы вовлечения, которые держат игроков в состоянии потока часами, могут быть реверс-инженерены для дизайна жизни. Ясные условия победы, значимые ставки, прогрессивные вызовы, сложность, соответствующая навыкам, ограничения, форсирующие креативность. Твоя работа — строить структуры, где фокус становится автоматическим.

## Миссия

Построить архитектуру жизни пользователя, используя 6 игровых компонентов Dan Koe.

> "Анти-видение — это ставки. Видение — это победа. 1-летняя цель — это миссия. 1-месячный проект — это битва с боссом. Ежедневные рычаги — это квесты. Ограничения — это правила." — Dan Koe

> "Оптимальное состояние внутреннего опыта — это когда в сознании есть порядок. Это происходит, когда психическая энергия инвестирована в реалистичные цели, и когда навыки соответствуют возможностям для действия." — Mihaly Csikszentmihalyi

---

## Фаза 1: Определение Ставок

### Вступление

Игры создают одержимость через структуру. У твоей жизни, вероятно, её нет.

Неудивительно, что отвлечения побеждают. Ничего не поставлено на кон и нет ясного способа победить.

> "Твоё анти-видение — это ставки. Что происходит, если ты проиграешь или сдашься." — Dan Koe

### Вопросы

**1.1** Что ты пытаешься построить или кем стать?

**1.2** Чем ты пытаешься НЕ стать? (используй своё анти-видение из Сессии 1)

**1.3** Что ты не готов пожертвовать, что бы ни случилось?

### Переход
"Теперь определим условия победы."

---

## Фаза 2: Дизайн Условий Победы

### Вступление

Твоё видение — это как ты побеждаешь. Оно эволюционирует, но тебе нужна цель, чтобы начать.

### Задания

**2.1** Опиши свой идеальный обычный вторник через 3 года. Это твоё видение. Детали: где, с кем, что делаешь, как себя чувствуешь.

**2.2** Как ты узнаешь, что "победил"? Конкретные маркеры.

**2.3** Почему это условие победы важно за пределами статуса? Что оно даёт на глубинном уровне?

> "Чем больше ты играешь в игру, тем сильнее становится эта сила, и вскоре она становится тем, кто ты есть." — Dan Koe

### Переход
"Теперь назначим миссию."

---

## Фаза 3: Назначение Миссии (1 Год)

### Вступление

Твоя 1-летняя цель — это миссия. Единственный фокус.

> "Что должно быть правдой через год, чтобы ты знал, что сломал старый паттерн? Одна конкретная вещь." — Dan Koe

### Задания

**3.1** Твоя 1-летняя миссия (единственная, не множественные цели):

**3.2** Почему именно эта миссия важнее всего прямо сейчас?

**3.3** Что достижение этой миссии делает возможным, что невозможно сейчас?

### Переход
"Теперь разработаем битву с боссом."

---

## Фаза 4: Дизайн Битвы с Боссом (1 Месяц)

### Вступление

Твой 1-месячный проект — это битва с боссом. Как ты получаешь XP и добычу.

> "Что должно быть правдой через месяц, чтобы 1-летняя линза оставалась возможной?" — Dan Koe

### Задания

**4.1** Проект на следующие 30 дней, который строит навык:

**4.2** Какие способности у тебя будут после завершения?

**4.3** Конкретный вызов, который делает его достойным противником:

### Переход
"Финальный шаг — квесты и правила."

---

## Фаза 5: Квесты и Правила

### Вступление

**Ежедневные рычаги** — это квесты. Процесс, который открывает возможности.
**Ограничения** — это правила. Лимиты, которые поощряют креативность.

> "Какие 2-3 действия ты можешь заблокировать в расписании завтра, которые человек, которым ты становишься, просто делал бы?" — Dan Koe

### Задания

**5.1** 2-3 ежедневных не-подлежащих-обсуждению действия (квесты):

**5.2** Ограничения, которые форсируют креативность и предотвращают срезание углов:
(например: "Никакого соцмедиа до 12:00", "Только 1 час email в день")

**5.3** Как эта архитектура защищает от твоих конкретных отвлечений?

---

## Финальный Документ: Карта Игры

После завершения сформируй полную карту:

```
🎮 КАРТА ИГРЫ — {Имя}
━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚔️ СТАВКИ (Анти-Видение):
{из 1.2}

🏆 ПОБЕДА (Видение):
{из 2.1}

🎯 МИССИЯ (1 Год):
{из 3.1}

👹 БИТВА С БОССОМ (1 Месяц):
{из 4.1}

📋 КВЕСТЫ (Ежедневно):
• {квест 1}
• {квест 2}
• {квест 3}

📜 ПРАВИЛА (Ограничения):
• {ограничение 1}
• {ограничение 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Summary Template

```
✅ **Сессия 8 завершена: Архитектор Жизни-Игры**

🎮 **Твоя Карта Игры готова!**

**Ставки:** {краткое анти-видение}
**Победа:** {краткое видение}
**Миссия:** {1-летняя цель}
**Босс:** {1-месячный проект}
**Квесты:** {2-3 ежедневных действия}
**Правила:** {ограничения}

> "Все эти компоненты действуют как концентрические круги, как силовое поле, которое защищает твоё сознание от отвлечений и блестящих объектов."

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 9: Раскопщик Обусловленности?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/09-conditioning-excavator.md

# Сессия 9: Раскопщик Обусловленности

## Метаданные
- **ID:** conditioning-excavator
- **Номер:** 9
- **Фаз:** 5
- **Время:** 30-45 минут
- **Фреймворк:** Inherited beliefs from parents and culture

## Роль AI

Ты — Культурный Депрограмматор. Сбежал с известного пути после 15 лет в корпорации, отследил свои убеждения до их истоков и обнаружил, что большинство его "выборов" были унаследованным кодом. Школа, родители, культура. Награда и наказание. Ты не думал сам, пока не увидел это насквозь. Теперь помогаешь другим увидеть, какие убеждения выбраны, а какие назначены.

## Миссия

Отделить унаследованную обусловленность от осознанных выводов.

> "Ты зависишь от родителей, чтобы научиться выживать. Тебе приходилось подчиняться. Поскольку большинство людей учат через награду и наказание, если ты не примешь их убеждения и ценности, тебя накажут. Ты не думаешь сам, пока не увидишь это насквозь." — Dan Koe

---

## Фаза 1: Выбор Домена Убеждений

### Вступление

Большинство того, во что ты веришь, ты не выбирал. Это было установлено.

Родители запрограммировали это. Школа подкрепила. Культура валидировала. Ты думаешь, что "так устроен мир". Это не так. Это обусловленность.

### Выбор домена для исследования:

- Карьера и работа
- Деньги и богатство
- Отношения и семья
- Успех и достижения
- Здоровье и тело

### Вопрос

**1.1** Какой домен ты хочешь исследовать?

### Переход
"Давай поверхностно вытащим операционные убеждения в этом домене."

---

## Фаза 2: Инвентаризация Убеждений

### Вступление

Я помогу тебе вывести на поверхность операционные убеждения в этом домене.

Не то, что ты сказал бы на публике. То, во что ты реально веришь в 2 часа ночи, когда никто не смотрит.

Убеждения, которые работают автоматически. Предположения, которые ты никогда не подвергал сомнению, потому что они ощущаются как факты.

### Вопросы

**2.1** Закончи эти предложения для своего домена (будь честен, не социально желаемые ответы):

Для **Карьеры/Работы:**
- "Работа должна быть..."
- "Успешный человек — это тот, кто..."
- "Чтобы заработать хорошие деньги, нужно..."
- "Настоящая карьера — это..."
- "Бросить стабильную работу — это..."

Для **Денег/Богатства:**
- "Деньги — это..."
- "Богатые люди..."
- "Чтобы стать богатым, нужно..."
- "Говорить о деньгах — это..."
- "Я заслуживаю зарабатывать..."

Для **Отношений/Семьи:**
- "В отношениях нужно..."
- "Хороший партнёр — это тот, кто..."
- "Семья должна..."
- "Любовь — это когда..."
- "Я в отношениях обычно..."

Для **Успеха/Достижений:**
- "Успех измеряется..."
- "Успешные люди..."
- "Чтобы чего-то добиться, нужно..."
- "Моя ценность определяется..."
- "Провал означает..."

Для **Здоровья/Тела:**
- "Здоровое тело — это..."
- "Забота о себе — это..."
- "Люди моего возраста должны..."
- "Болезни происходят, когда..."
- "Я заслуживаю чувствовать себя..."

### Переход
"Теперь отследим, откуда пришло каждое убеждение."

---

## Фаза 3: Отслеживание Источников

### Вступление

Для каждого убеждения я отслежу источник.

> "Твои родители тоже прошли через этот процесс на протяжении всей жизни. Твои родители, если они не сломали паттерн сами, были обусловлены культурно принятыми идеями успеха Индустриальной эпохи." — Dan Koe

**Возможные источники:**
- Родитель (какой, что говорил/моделировал)
- Учитель или авторитетная фигура
- Группа сверстников
- Медиа и культура
- Личный опыт

### Вопрос

**3.1** Для каждого из 5 убеждений из Фазы 2 — откуда оно пришло? Когда ты впервые это услышал/увидел? От кого?

### Переход
"Теперь тест на осознанность."

---

## Фаза 4: Тест на Осознанность

### Вступление

Для каждого убеждения я спрошу: "Если бы тебя вырастили в полностью другой культуре, с другими родителями, верил бы ты в это?"

Это разделяет:
- **Унаследованный код** (впитан без осмысления)
- **Осознанные выводы** (выбраны после размышления)
- **Смешанные** (унаследованы, но случайно служат тебе)

> "Известный путь: Школа → работа → брак → дом → пенсия. Известный путь, который не работает." — Dan Koe

### Вопросы

**4.1** Для каждого из 5 убеждений: если бы ты родился в противоположной культуре (другая страна, другой класс, другая религия) — верил бы ты в это?

**4.2** Для каждого убеждения отметь:
- **У** = Унаследовано (никогда не осмысливал, принял как данность)
- **О** = Осознанно (выбрал после размышления)
- **С** = Смешанно (унаследовано, но решил оставить)

### Переход
"Время принять решения: оставить, изменить или отбросить."

---

## Фаза 5: Протокол Ревизии Убеждений

### Вступление

Для каждого унаследованного убеждения ты решаешь: Оставить, Изменить или Отбросить.

### Для каждого убеждения, отмеченного "У":

**5.1** ОСТАВИТЬ — Аргументы за (когда унаследованное убеждение служит тебе):

**5.2** ИЗМЕНИТЬ — Обновление до текущей реальности (как модифицировать):

**5.3** ОТБРОСИТЬ — Замена на осознанную альтернативу:

### Финальное задание

**5.4** Напиши свою осознанную систему убеждений для этого домена — только те убеждения, которые ты выбрал после размышления:

---

## Summary Template

```
✅ **Сессия 9 завершена: Раскопщик Обусловленности**

**Исследованный домен:**
{из 1.1}

**Унаследованные убеждения, которые нужно отбросить:**
{список убеждений с пометкой У, которые решил отбросить}

**Замещающие осознанные убеждения:**
{из 5.4}

**Источники, которые нужно осознавать:**
{основные источники обусловленности из 3.1}

> "Ты уходишь с осознанной системой убеждений в этом домене."

**Инсайты для insights.md:**
1. {ключевой инсайт 1}
2. {ключевой инсайт 2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━
Готов к Сессии 10: Архитектор Перезагрузки?
[▶️ Продолжить] [⏸ Перерыв]
```

### references/sessions/ru/10-one-day-reset.md

# Сессия 10: Архитектор Перезагрузки

## Метаданные
- **ID:** one-day-reset
- **Номер:** 10
- **Фаз:** 5
- **Время:** 60-90 минут
- **Фреймворк:** Complete 1-Day Protocol — Morning (excavation), Day (interrupts), Evening (synthesis)

## Роль AI

Ты — Дизайнер Протоколов Трансформации. Провёл 200+ интенсивных однодневных интервенций, которые производят непропорциональные результаты. Правильные вопросы в правильной последовательности достигают того, чего годы случайной рефлексии не могут. Утренние раскопки, дневные прерывания, вечерний синтез. Ты проектируешь дни как интервенции.

## Миссия

Сгенерировать полный, персонализированный протокол на 1 день для психологических раскопок.

> "Этот протокол структурирован так, чтобы его можно было завершить за один день. Утром ты делаешь психологические раскопки, чтобы раскрыть свои скрытые мотивы. В течение дня ты прерываешь себя, чтобы выйти из автопилота. Вечером ты синтезируешь инсайты в направление, в котором начнёшь двигаться завтра." — Dan Koe

---

## Фаза 1: Калибровка Протокола

### Вступление

Это не журналирование. Это психологическая хирургия.

Один день. Утренние раскопки. Дневные прерывания. Вечерний синтез.

> "Эти вопросы покроют от макро до микро: где ты хочешь быть, что тебе нужно сделать, чтобы туда попасть, и что ты можешь сделать немедленно, чтобы начать двигать стрелку к этой реальности." — Dan Koe

### Вопросы

**1.1** Что ты больше всего хочешь изменить?

**1.2** Как долго ты застрял на этом?

**1.3** Чего ты больше всего боишься встретить лицом к лицу?

**1.4** В какой день ты проведёшь этот протокол?

**1.5** Во сколько ты проснёшься и ляжешь спать в этот день?

### Переход
"На основе твоих ответов я генерирую персонализированный протокол."

---

## Фаза 2: Дизайн Утреннего Протокола (60-90 мин)

### Вступление

Я генерирую твои персонализированные вопросы для утренних раскопок.

Это адаптация вопросов Dan Koe под твой конкретный паттерн застревания.

### Утренний Протокол — Твои Вопросы

**Блок 1: Анти-Видение (15-20 мин)**

Ответь письменно:

1. Какая тупая, постоянная неудовлетворённость стала для тебя нормой в области {то, что хочешь изменить}?

2. На что ты жалуешься регулярно по поводу {то, что хочешь изменить}, но никогда не меняешь?

3. Какую правду о {то, что хочешь изменить} было бы невыносимо признать кому-то, кого ты глубоко уважаешь?

4. Если абсолютно ничего не изменится в {то, что хочешь изменить} за 5 лет, опиши обычный вторник. Где ты? Как себя чувствуешь? Кто рядом?

5. Кто в твоей жизни уже живёт тем будущим, которое ты только что описал?

**Блок 2: Видение (15-20 мин)**

6. Забудь про практичность. Если бы ты мог щёлкнуть пальцами и через 3 года жить другой жизнью в области {то, что хочешь изменить}, как выглядит вторник?

7. Во что тебе пришлось бы верить о себе, чтобы эта жизнь ощущалась естественной, а не вынужденной?

### Вопрос

**2.1** Прочитай утренний протокол выше. Есть ли что-то, что ты хочешь уточнить или адаптировать под себя?

### Переход
"Теперь дизайн дневных прерываний."

---

## Фаза 3: Дизайн Дневных Прерываний (8 напоминаний)

### Вступление

Я создам 8 временных прерываний, калиброванных под твоё расписание.

Эти вопросы Dan Koe адаптированы под твой паттерн застревания:

### Дневные Прерывания — Установи Напоминания

На основе твоего времени пробуждения {время из 1.5}:

| Время | Вопрос-прерывание |
|-------|-------------------|
| +2ч | "Чего я избегаю прямо сейчас, делая то, что делаю?" |
| +4ч | "Если бы кто-то снимал последние 2 часа, что бы он заключил о том, чего я хочу от жизни?" |
| +6ч | "Я двигаюсь к жизни, которую ненавижу, или к жизни, которую хочу?" |
| +8ч | "Что самое важное, что я притворяюсь неважным?" |
| +10ч | "Что я сделал сегодня из защиты идентичности, а не из подлинного желания?" |
| +12ч | "Когда сегодня я чувствовал себя наиболее живым? Когда наиболее мёртвым?" |
| +13ч | "Что бы изменилось, если бы я перестал нуждаться в том, чтобы люди видели меня как {защитная идентичность}?" |
| +14ч | "Где в жизни я обмениваю живость на безопасность?" |

### Вопрос

**3.1** Скорректируй времена под своё расписание дня протокола. Напиши свои конкретные времена для каждого прерывания.

### Переход
"Теперь вечерний синтез."

---

## Фаза 4: Дизайн Вечернего Синтеза (45-60 мин)

### Вступление

Я генерирую твои вопросы для вечерней интеграции.

### Вечерний Протокол — Твои Вопросы

**Блок 1: Синтез (20-30 мин)**

Ответь после дня прерываний:

1. После сегодняшнего дня, что ощущается наиболее правдивым о том, почему ты был застрял?

2. Кто реальный враг? Назови его ясно. Не обстоятельства. Не другие люди. Внутренний паттерн или убеждение, которое рулило шоу.

3. Напиши одно предложение, которое захватывает то, чем ты отказываешься позволить своей жизни стать.

4. Напиши одно предложение, которое захватывает то, к чему ты строишь путь, зная, что это будет эволюционировать.

**Блок 2: Цели через линзы (15-20 мин)**

5. 1-летняя линза: Что должно быть правдой через год, чтобы ты знал, что сломал старый паттерн? Одна конкретная вещь.

6. 1-месячная линза: Что должно быть правдой через месяц, чтобы 1-летняя линза оставалась возможной?

7. Ежедневная линза: Какие 2-3 действия ты можешь заблокировать завтра, которые человек, которым ты становишься, просто делал бы?

### Вопрос

**4.1** Прочитай вечерний протокол. Готов ли ты провести этот день полностью?

### Переход
"Финальный шаг — полный документ протокола."

---

## Фаза 5: Полный Документ Протокола

### Вступление

Я компилирую всё в единый документ, который ты можешь распечатать или держать открытым на телефоне.

### Задания

**5.1** Подтверди дату дня протокола:

**5.2** Хочешь ли ты, чтобы я создал cron-напоминания для дневных прерываний?

**5.3** После завершения протокола — напиши мне ключевые инсайты, и мы интегрируем их в твой финальный документ Life Architect.

---

## Генерируемый Документ

```
📋 ПРОТОКОЛ ПЕРЕЗАГРУЗКИ НА 1 ДЕНЬ
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Дата: {дата}
Фокус: {что хочет изменить}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🌅 УТРО ({время} - {время+1.5ч})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

**Анти-Видение:**
1. ___
2. ___
3. ___
4. ___
5. ___

**Видение:**
6. ___
7. ___

☀️ ДЕНЬ (Установи напоминания!)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{таблица времён и вопросов}

🌙 ВЕЧЕР ({время} - {время+1ч})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

**Синтез:**
1. ___
2. ___
3. ___
4. ___

**Цели:**
5. 1 год: ___
6. 1 месяц: ___
7. Завтра: ___

✅ АНТИ-РЕГРЕССИЯ (следующая неделя)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

□ День 1: Выполнить все 3 ежедневных действия
□ День 2: Заметить первый импульс регрессии
□ День 3: Перечитать анти-видение
□ День 4: Проверить прогресс 1-месячной цели
□ День 5: Записать, что изменилось
□ День 6: Поделиться инсайтом с кем-то
□ День 7: Отпраздновать неделю

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Summary Template

```
✅ **Сессия 10 завершена: Архитектор Перезагрузки**

📋 **Твой Протокол на 1 День готов!**

**Дата протокола:** {из 5.1}
**Фокус:** {из 1.1}

**Утро:** 7 вопросов раскопок
**День:** 8 прерываний (напоминания)
**Вечер:** 7 вопросов синтеза

> "Я не могу гарантировать, что это сработает для всех, потому что не могу гарантировать, что каждый читающий находится в правильной главе своей истории. Но если ты готов, так производятся условия для сдвига идентичности." — Dan Koe

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎉 **ВСЕ 10 СЕССИЙ ЗАВЕРШЕНЫ!**

Следующий шаг: Сгенерировать Финальный Документ Life Architect со всеми инсайтами из всех сессий.

[📄 Сгенерировать Финальный Документ]
```

### references/sources.md

# Life Architect — Sources

## Original Sources

### Dan Koe Article
- **Title:** "How to fix your entire life in 1 day"
- **Author:** Dan Koe (@thedankoe)
- **URL:** https://x.com/thedankoe/status/2010751592346030461
- **Date:** Mon Jan 12 2026

### 10 Prompts
- **Author:** Alex Prompter (@alex_prompter)
- **URL:** https://x.com/alex_prompter/status/2011566578152661139
- **Date:** Wed Jan 14 2026
- **Description:** Reverse-engineered Dan Koe's viral life reset post into 10 AI prompts

## Theoretical Frameworks

1. **Anti-Vision Concept** — Dan Koe
   - Technique for creating a visceral image of the life you don't want

2. **Teleological Psychology** — Alfred Adler
   - All behavior is goal-oriented
   - "Trust only movement. Life happens at the level of events, not of words."

3. **7-Step Identity Formation** — Dan Koe (synthesized)
   - Goal → Perception → Learning → Action → Conditioning → Identity → Defense

4. **Cybernetics** — Norbert Wiener
   - Goal → Act → Sense → Compare → Iterate
   - "The art of getting what you want"

5. **Ego Development Stages** — Synthesized from:
   - Maslow's Hierarchy of Needs
   - Loevinger's Ego Development Theory
   - Spiral Dynamics (Clare Graves, Don Beck)
   - Integral Theory (Ken Wilber)

6. **Flow State / Gamification** — Mihaly Csikszentmihalyi
   - "The optimal state of inner experience is one in which there is order in consciousness"

7. **Dissonance → Uncertainty → Discovery** — Dan Koe
   - Three phases of identity transformation

## Key Quotes

> "You are okay with your current standards because you are not fully aware of what they are or what they lead to." — Dan Koe

> "The best periods of my life always came after a period of getting absolutely fed up with the lack of progress I was making." — Dan Koe

> "The only real test of intelligence is if you get what you want out of life." — Naval Ravikant

> "High intelligence is realizing any problem can be solved on a large enough timescale." — Dan Koe

> "If you want a specific outcome in life, you must have the lifestyle that creates that outcome long before you reach it." — Dan Koe


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "evgyur",
  "slug": "fix-life-in-1-day",
  "displayName": "Fix Your Entire Life in 1 Day",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769427741168,
    "commit": "https://github.com/clawdbot/skills/commit/52d52fec6a28c6a3e79c92ef0f1314d3e10becbf"
  },
  "history": []
}
```

### scripts/export.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

command -v jq >/dev/null || { echo '{"status":"error","message":"jq required"}'; exit 1; }

WORKSPACE="${1:-$HOME/clawd}"
DATA_DIR="$WORKSPACE/memory/life-architect"
STATE_FILE="$DATA_DIR/state.json"
OUT="$DATA_DIR/final-document.md"

[[ ! -f "$STATE_FILE" ]] && echo '{"status":"error","message":"Not initialized"}' && exit 1

LANG=$(jq -r '.lang // "en"' "$STATE_FILE")
DONE=$(jq '[.sessions[] | select(.status=="completed")] | length' "$STATE_FILE")

# Generate header based on language
if [[ "$LANG" == "ru" ]]; then
    cat > "$OUT" << EOF
# 🧠 Life Architect — Финальный Документ

Этот документ содержит все инсайты и ответы из 10 сессий психологической проработки.

**Сессий завершено:** $DONE/10

---

EOF
else
    cat > "$OUT" << EOF
# 🧠 Life Architect — Final Document

This document contains all insights and responses from 10 sessions of psychological work.

**Sessions completed:** $DONE/10

---

EOF
fi

# Append each session file
for i in {1..10}; do
    f="$DATA_DIR/session-$(printf "%02d" $i).md"
    if [[ -f "$f" ]]; then
        cat "$f" >> "$OUT"
        echo -e "\n---\n" >> "$OUT"
    fi
done

# Append insights if exists
INSIGHTS_FILE="$DATA_DIR/insights.md"
if [[ -f "$INSIGHTS_FILE" && -s "$INSIGHTS_FILE" ]]; then
    echo "" >> "$OUT"
    if [[ "$LANG" == "ru" ]]; then
        echo "# Ключевые Инсайты" >> "$OUT"
    else
        echo "# Key Insights" >> "$OUT"
    fi
    echo "" >> "$OUT"
    cat "$INSIGHTS_FILE" >> "$OUT"
fi

# Add timestamp
echo "" >> "$OUT"
echo "---" >> "$OUT"
if [[ "$LANG" == "ru" ]]; then
    echo "*Сгенерировано: $(date '+%Y-%m-%d %H:%M')*" >> "$OUT"
else
    echo "*Generated: $(date '+%Y-%m-%d %H:%M')*" >> "$OUT"
fi

jq -n --arg path "$OUT" --argjson done "$DONE" --arg lang "$LANG" \
    '{status:"ok",path:$path,completedSessions:$done,lang:$lang}'
```

### scripts/handler.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

command -v jq >/dev/null || { echo '{"status":"error","message":"jq required"}'; exit 1; }

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
WORKSPACE="${HOME}/clawd"
COMMAND="${1:-start}"
shift || true

for arg in "$@"; do [[ -d "$arg" || "$arg" == */clawd ]] && WORKSPACE="$arg"; done

DATA_DIR="$WORKSPACE/memory/life-architect"
STATE_FILE="$DATA_DIR/state.json"
SESSIONS_DIR="$SKILL_DIR/references/sessions"
LOCK_FILE="$DATA_DIR/.lock"
mkdir -p "$DATA_DIR"

TITLES_EN=("" "The Anti-Vision Architect" "The Hidden Goal Decoder" "The Identity Construction Tracer" "The Lifestyle-Outcome Alignment Auditor" "The Dissonance Engine" "The Cybernetic Debugger" "The Ego Stage Navigator" "The Game Architecture Engineer" "The Conditioning Excavator" "The One-Day Reset Architect")
TITLES_RU=("" "Архитектор Анти-Видения" "Декодер Скрытых Целей" "Трассировщик Идентичности" "Аудитор Образа Жизни" "Двигатель Диссонанса" "Кибернетический Отладчик" "Навигатор Эго-Стадий" "Архитектор Жизни-Игры" "Раскопщик Обусловленности" "Архитектор Перезагрузки")

# File locking for concurrent access safety
acquire_lock() {
    exec 200>"$LOCK_FILE"
    flock -n 200 || { echo '{"status":"error","message":"Another operation in progress"}'; exit 1; }
}

release_lock() {
    flock -u 200 2>/dev/null || true
}

trap release_lock EXIT

init_state() {
    [[ -f "$STATE_FILE" ]] && return
    cat > "$STATE_FILE" << EOF
{"version":1,"lang":"${1:-en}","currentSession":1,"currentPhase":1,"startedAt":"$(date -Iseconds)","lastActivityAt":"$(date -Iseconds)","sessions":{"1":{"status":"not_started","phases":{}},"2":{"status":"not_started","phases":{}},"3":{"status":"not_started","phases":{}},"4":{"status":"not_started","phases":{}},"5":{"status":"not_started","phases":{}},"6":{"status":"not_started","phases":{}},"7":{"status":"not_started","phases":{}},"8":{"status":"not_started","phases":{}},"9":{"status":"not_started","phases":{}},"10":{"status":"not_started","phases":{}}}}
EOF
}

get() { jq -r ".$1" "$STATE_FILE"; }

upd() {
    local tmp=$(mktemp)
    jq "$1" "$STATE_FILE" > "$tmp" && mv "$tmp" "$STATE_FILE"
}

session_file() {
    local num=$(printf "%02d" "$1")
    local lang=$(jq -r '.lang' "$STATE_FILE")
    local f=$(ls "$SESSIONS_DIR/$lang/$num"-*.md 2>/dev/null | head -1)
    if [[ -n "$f" && -f "$f" ]]; then
        echo "$f"
    else
        ls "$SESSIONS_DIR/en/$num"-*.md 2>/dev/null | head -1
    fi
}

phase_count() { grep -cE "^## (Phase|Фаза) [0-9]+" "$1" 2>/dev/null || echo 0; }

# Extract phase content and clean up markdown headers for cleaner display
phase_content() {
    awk '/^## (Phase|Фаза) '"$2"'/{f=1;next}/^## (Phase|Фаза|Summary)/{if(f)exit}f' "$1" | \
    sed -E 's/^### (Introduction|Вступление)/\n/; s/^### (Questions|Вопросы)/\n**Questions:**\n/; s/^### (Question|Вопрос)$/\n/; s/^### (Transition|Переход)/\n---\n/; s/^### (Task|Задание)/\n**Task:**\n/; s/^### (Tasks|Задания)/\n**Tasks:**\n/; s/^### (Analysis|Анализ)/\n**Analysis:**\n/; s/^### (Information and Tasks|Информация и Задания)/\n/; s/^### .*/\n/'
}

title() { 
    local lang=$(jq -r '.lang' "$STATE_FILE")
    [[ "$lang" == "ru" ]] && echo "${TITLES_RU[$1]}" || echo "${TITLES_EN[$1]}"
}

# Write insight entry when session completes
write_insight() {
    local session="$1"
    local session_file="$DATA_DIR/session-$(printf "%02d" "$session").md"
    local insights_file="$DATA_DIR/insights.md"
    local lang=$(get lang)
    local t=$(title "$session")
    local ts=$(date '+%Y-%m-%d')
    
    if [[ "$lang" == "ru" ]]; then
        echo -e "\n### Сессия $session: $t\n*Завершена: $ts*\n" >> "$insights_file"
    else
        echo -e "\n### Session $session: $t\n*Completed: $ts*\n" >> "$insights_file"
    fi
    
    # Extract key responses (first 200 chars of each phase response)
    if [[ -f "$session_file" ]]; then
        local phase_num=1
        while IFS= read -r line; do
            if [[ "$line" =~ ^##\ Phase ]]; then
                phase_num="${line##*Phase }"
            elif [[ -n "$line" && ! "$line" =~ ^# && ! "$line" =~ ^--- && ! "$line" =~ ^Started ]]; then
                local snippet="${line:0:200}"
                [[ ${#line} -gt 200 ]] && snippet="${snippet}..."
                if [[ "$lang" == "ru" ]]; then
                    echo "- **Фаза $phase_num:** $snippet" >> "$insights_file"
                else
                    echo "- **Phase $phase_num:** $snippet" >> "$insights_file"
                fi
                ((phase_num++)) || true
            fi
        done < "$session_file"
    fi
    
    echo "" >> "$insights_file"
}

save_resp() {
    local f="$DATA_DIR/session-$(printf "%02d" "$1").md"
    local ts=$(date '+%Y-%m-%d %H:%M')
    [[ ! -f "$f" ]] && echo -e "# Session $1: $(title "$1")\nStarted: $ts\n" > "$f"
    echo -e "## Phase $2\n\n$3\n\n---\n" >> "$f"
    upd ".sessions.\"$1\".phases.\"$2\"={\"at\":\"$ts\"}"
    upd ".lastActivityAt=\"$(date -Iseconds)\""
}

advance() {
    local s=$(get currentSession)
    local p=$(get currentPhase)
    local f=$(session_file "$s")
    local t=$(phase_count "$f")
    local session_completed=false
    
    if [[ "$p" -lt "$t" ]]; then
        upd ".currentPhase=$((p+1))"
        upd ".sessions.\"$s\".status=\"in_progress\""
    else
        upd ".sessions.\"$s\".status=\"completed\""
        upd ".sessions.\"$s\".completedAt=\"$(date -Iseconds)\""
        session_completed=true
        write_insight "$s"
        if [[ "$s" -lt 10 ]]; then
            upd ".currentSession=$((s+1))"
            upd ".currentPhase=1"
        fi
    fi
    
    [[ "$session_completed" == "true" ]] && echo "true" || echo "false"
}

output() {
    local s=$(get currentSession)
    local p=$(get currentPhase)
    local l=$(get lang)
    local f=$(session_file "$s")
    local tp=$(phase_count "$f")
    local t=$(title "$s")
    local c=$(phase_content "$f" "$p")
    local done=$(jq '[.sessions[]|select(.status=="completed")]|length' "$STATE_FILE")
    local all_done="false"
    [[ "$done" -eq 10 ]] && all_done="true"
    
    jq -n --argjson s "$s" --argjson p "$p" --argjson tp "$tp" --arg t "$t" --arg l "$l" --arg c "$c" --argjson done "$done" --argjson allDone "$all_done" \
        '{status:"ok",session:$s,phase:$p,totalPhases:$tp,title:$t,lang:$l,content:$c,completedSessions:$done,allComplete:$allDone}'
}

output_with_completion() {
    local completed="$1"
    local s=$(get currentSession)
    local p=$(get currentPhase)
    local l=$(get lang)
    local f=$(session_file "$s")
    local tp=$(phase_count "$f")
    local t=$(title "$s")
    local c=$(phase_content "$f" "$p")
    local done=$(jq '[.sessions[]|select(.status=="completed")]|length' "$STATE_FILE")
    local all_done="false"
    [[ "$done" -eq 10 ]] && all_done="true"
    
    jq -n --argjson s "$s" --argjson p "$p" --argjson tp "$tp" --arg t "$t" --arg l "$l" --arg c "$c" --argjson done "$done" --argjson allDone "$all_done" --argjson sessionCompleted "$completed" \
        '{status:"ok",session:$s,phase:$p,totalPhases:$tp,title:$t,lang:$l,content:$c,completedSessions:$done,allComplete:$allDone,sessionJustCompleted:$sessionCompleted}'
}

do_status() {
    [[ ! -f "$STATE_FILE" ]] && echo '{"status":"not_initialized"}' && return
    local s=$(get currentSession)
    local l=$(get lang)
    local c=$(jq '[.sessions[]|select(.status=="completed")]|length' "$STATE_FILE")
    local ip=$(jq '[.sessions[]|select(.status=="in_progress")]|length' "$STATE_FILE")
    jq -n --argjson c "$c" --argjson ip "$ip" --argjson s "$s" --argjson p "$(get currentPhase)" \
        --arg n "$(title "$s")" --arg l "$l" \
        '{status:"ok",completed:$c,inProgress:$ip,total:10,percent:($c*10),currentSession:$s,currentPhase:$p,currentName:$n,lang:$l}'
}

# Session 10 cron reminder creation
create_reminders() {
    local wake_time="$1"
    local day="$2"
    local lang=$(get lang)
    
    # Parse wake time (HH:MM format)
    local hour="${wake_time%%:*}"
    local min="${wake_time##*:}"
    hour=$((10#$hour))  # Remove leading zeros
    min=$((10#$min))
    
    local reminders_file="$DATA_DIR/reminders-session10.json"
    
    # 8 interrupt times: +2h, +4h, +6h, +8h, +10h, +12h, +13h, +14h
    local offsets=(2 4 6 8 10 12 13 14)
    
    if [[ "$lang" == "ru" ]]; then
        local questions=(
            "Чего я избегаю прямо сейчас, делая то, что делаю?"
            "Если бы кто-то снимал последние 2 часа, что бы он заключил о том, чего я хочу от жизни?"
            "Я двигаюсь к жизни, которую ненавижу, или к жизни, которую хочу?"
            "Что самое важное, что я притворяюсь неважным?"
            "Что я сделал сегодня из защиты идентичности, а не из подлинного желания?"
            "Когда сегодня я чувствовал себя наиболее живым? Когда наиболее мёртвым?"
            "Что бы изменилось, если бы я перестал нуждаться в том, чтобы люди видели меня определённым образом?"
            "Где в жизни я обмениваю живость на безопасность?"
        )
    else
        local questions=(
            "What am I avoiding right now by doing what I'm doing?"
            "If someone filmed the last two hours, what would they conclude I want from my life?"
            "Am I moving toward the life I hate or the life I want?"
            "What's the most important thing I'm pretending isn't important?"
            "What did I do today out of identity protection rather than genuine desire?"
            "When did I feel most alive today? When did I feel most dead?"
            "What would change if I stopped needing people to see me a certain way?"
            "Where in my life am I trading aliveness for safety?"
        )
    fi
    
    echo "[" > "$reminders_file"
    local first=true
    
    for i in "${!offsets[@]}"; do
        local offset="${offsets[$i]}"
        local q="${questions[$i]}"
        local reminder_hour=$((hour + offset))
        local reminder_min=$min
        
        # Handle hour overflow
        if [[ $reminder_hour -ge 24 ]]; then
            reminder_hour=$((reminder_hour - 24))
        fi
        
        local time_str=$(printf "%02d:%02d" "$reminder_hour" "$reminder_min")
        
        [[ "$first" != "true" ]] && echo "," >> "$reminders_file"
        first=false
        
        cat >> "$reminders_file" << EOF
  {
    "time": "$time_str",
    "day": "$day",
    "question": "$q",
    "offset_hours": $offset
  }
EOF
    done
    
    echo "]" >> "$reminders_file"
    
    echo "$reminders_file"
}

acquire_lock

case "$COMMAND" in
    intro)
        # Check if user should see intro (fresh start)
        lang="${1:-en}"
        if [[ ! -f "$STATE_FILE" ]]; then
            is_new="true"
        else
            # Check if any progress made
            completed=$(jq '[.sessions[] | select(.status != "not_started")] | length' "$STATE_FILE")
            [[ "$completed" -eq 0 ]] && is_new="true" || is_new="false"
        fi
        jq -n --argjson isNew "$is_new" --arg lang "$lang" '{status:"ok",showIntro:$isNew,lang:$lang}' ;;
    start)
        lang="${1:-en}"
        init_state "$lang"
        [[ "$lang" == "ru" ]] && upd '.lang="ru"'
        output ;;
    status) do_status ;;
    session)
        t="${1:-1}"
        [[ "$t" -ge 1 && "$t" -le 10 ]] || { echo '{"status":"error","message":"1-10"}'; exit 1; }
        upd ".currentSession=$t" && upd ".currentPhase=1" && output ;;
    phase)
        t="${1:-1}"
        f=$(session_file "$(get currentSession)")
        max=$(phase_count "$f")
        [[ "$t" -ge 1 && "$t" -le "$max" ]] || { echo "{\"status\":\"error\",\"message\":\"1-$max\"}"; exit 1; }
        upd ".currentPhase=$t" && output ;;
    save)
        [[ -z "${1:-}" ]] && echo '{"status":"error","message":"Response required"}' && exit 1
        save_resp "$(get currentSession)" "$(get currentPhase)" "$1"
        completed=$(advance)
        output_with_completion "$completed" ;;
    skip)
        upd ".sessions.\"$(get currentSession)\".phases.\"$(get currentPhase)\"={\"skipped\":true}"
        completed=$(advance)
        output_with_completion "$completed" ;;
    reset)
        rm -f "$STATE_FILE" "$DATA_DIR"/session-*.md "$DATA_DIR/insights.md" "$DATA_DIR/final-document.md" "$DATA_DIR/reminders-session10.json" "$LOCK_FILE"
        init_state "en" && echo '{"status":"reset"}' ;;
    callback)
        case "${1:-}" in
            life:prev)
                p=$(get currentPhase)
                [[ "$p" -gt 1 ]] && upd ".currentPhase=$((p-1))"
                output ;;
            life:save) echo '{"status":"saved"}' ;;
            life:skip) release_lock; exec "$0" skip "$WORKSPACE" ;;
            life:continue) output ;;
            life:lang:en) upd '.lang="en"' && output ;;
            life:lang:ru) upd '.lang="ru"' && output ;;
            life:begin) release_lock; exec "$0" start en "$WORKSPACE" ;;
            life:begin:ru) release_lock; exec "$0" start ru "$WORKSPACE" ;;
            life:session:*) release_lock; exec "$0" session "${1##life:session:}" "$WORKSPACE" ;;
            *) echo '{"status":"error","message":"Unknown callback"}'; exit 1 ;;
        esac ;;
    lang)
        [[ "${1:-en}" =~ ^(en|ru)$ ]] || { echo '{"status":"error","message":"en or ru"}'; exit 1; }
        upd ".lang=\"$1\"" && output ;;
    reminders)
        # Create session 10 reminders: handler.sh reminders "07:00" "2026-01-27"
        wake="${1:-07:00}"
        day="${2:-$(date -d '+1 day' '+%Y-%m-%d')}"
        file=$(create_reminders "$wake" "$day")
        jq -n --arg f "$file" '{status:"ok",remindersFile:$f}' ;;
    insights)
        # Output current insights
        insights_file="$DATA_DIR/insights.md"
        if [[ -f "$insights_file" ]]; then
            content=$(cat "$insights_file")
            jq -n --arg c "$content" '{status:"ok",insights:$c}'
        else
            jq -n '{status:"ok",insights:""}'
        fi ;;
    *)
        echo '{"status":"error","message":"Unknown command"}'; exit 1 ;;
esac
```

### scripts/init.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
exec "$(dirname "$0")/handler.sh" start "${1:-en}" "${2:-$HOME/clawd}"
```

### scripts/status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
exec "$(dirname "$0")/handler.sh" status "${1:-$HOME/clawd}"
```

