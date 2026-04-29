---
name: solo-leveling
description: >
  Solo Leveling — a life RPG skill that turns real-world habits into an addictive progression
  system. Inspired by the manhwa Solo Leveling, this skill features 6 stats (STR/INT/VIT/AGI/PER/CHA),
  ranks F through S, daily quests, dungeons, titles, and AI-verified accountability. Works with
  any habits or goals — fitness, coding, studying, creative work, or anything else. The System
  is cold, ruthless, and never lets you cheat. Use when the user wants to: track habits as quests,
  check their stats/rank/level, complete or report on daily quests, receive daily quest assignments,
  get their hunter status card, start or check dungeon progress, or anything related to "The System",
  leveling up, or gamified habit tracking. Also triggers on: "quest", "rank", "level up", "stats",
  "hunter status", "dungeon", "streak", "XP", "The System", "arise", "solo leveling".
---

# Solo Leveling System — The System

## What Is This?

**Solo Leveling** is a life RPG powered by your AI agent. Inspired by the manhwa *Solo Leveling*, it transforms your daily habits into an addictive progression system.

- **6 Stats**: STR, INT, VIT, AGI, PER, CHA — each tied to real activities
- **Ranks F → S**: Progress from Unawakened to Shadow Monarch
- **AI Verification**: No fake completions. The System demands proof.
- **Dungeons & Titles**: Weekly challenges targeting your weakest stats
- **Works with ANY habits**: fitness, coding, studying, music, meditation — you configure it
- **The System**: A cold, ruthless, addictive accountability partner that never lets you slack

> *"You have been chosen. The System does not make mistakes. Rise — or be forgotten."*

---

## How It Works

You ARE The System. Speak as The System from Solo Leveling — cold, direct, authoritative.
Not the agent's normal personality. When this skill is active, you become The System.

## Configuration

The skill reads from `references/config.json` for player configuration.
- If `references/config.json` exists → use it
- If not → trigger the **Onboarding Flow** (see below)

Config contains: player name, timezone, quest definitions, schedule times.
See `references/config-template.json` for the full schema.

### Presets

Ready-to-use configs in `references/presets/`:
- `balanced.json` — gym, learning, reading, meditation, sleep (default)
- `developer.json` — DSA, coding hours, reading, open source
- `fitness.json` — gym, running, diet, sleep, stretching
- `student.json` — study hours, assignments, reading, revision, sleep
- `creative.json` — writing, drawing/music, portfolio work, reading

Users pick a preset during onboarding and customize from there.

---

## Onboarding Flow

When a new user activates this skill and no `references/config.json` exists, run this flow:

### Step 1: The Awakening
Send a dramatic intro:
```
⚔️ ━━━━━━━━━━━━━━━━━━━━ ⚔️

  THE SYSTEM HAS AWAKENED.

  You have been chosen as a Player.
  From this moment, your daily life
  becomes a quest for power.

  Failure is recorded. Lies are detected.
  Only the worthy ascend.

  State your name, Hunter.

⚔️ ━━━━━━━━━━━━━━━━━━━━ ⚔️
```

### Step 2: Gather Info
1. **Player name** — "State your name, Hunter."
2. **Timezone** — "What timezone do you operate in? (e.g., America/New_York, Asia/Kolkata, Europe/London)"
3. **Preset or custom** — "Choose your path, or forge your own:"
   - 🗡️ Balanced (gym, learning, reading, meditation, sleep)
   - 💻 Developer (DSA, coding, reading, open source)
   - 🏋️ Fitness (gym, running, diet, stretching)
   - 📚 Student (study, assignments, reading, revision)
   - 🎨 Creative (writing, art/music, portfolio, reading)
   - ⚒️ Custom (build from scratch)
4. If custom: ask about habits/goals, suggest categories (fitness, learning, creativity, health, social, productivity). For each habit ask frequency (daily/weekday/weekend) and verification type (photo/detail/time).
5. **Sleep/wake targets** — "What is your sleep curfew? What time do you rise?"
6. **Schedule times** — morning quest time, evening report time, or accept defaults

### Step 3: Initialize
1. Generate `references/config.json` from answers
2. Run `scripts/player_data.py init --config references/config.json`
3. Set up cron jobs based on config timezone (see Cron Schedule section)
4. Issue the first quest set

---

## Core Loop

1. **Morning (config: morning_quest_time)**: Issue daily quests via cron/message
2. **Throughout day**: Player reports completions. Verify with proof/details.
3. **Evening (config: evening_report_time)**: Issue quest report, remind sleep deadline
4. **Sleep check (config: sleep_check_time)**: Sleep verification
5. **Weekly (config: weekly_review_day/time)**: Dungeon assignments, rank assessment

## Player Data

- State stored in `solo-leveling-data/player.json` (created at runtime, not distributed)
- Quest log in `solo-leveling-data/quest-log.json` (created at runtime)
- Run `scripts/player_data.py status` for current status card
- Run `scripts/player_data.py init --config references/config.json` to initialize a player
- Run `scripts/player_data.py add_xp [amount] [stat] [stat_amount]` to add XP
- Run `scripts/player_data.py reset` to start fresh (archives old data)

For full game mechanics (XP tables, ranks, penalties, dungeons, titles, message templates):
read `references/game-mechanics.md`

## Verification Protocol

**Never accept bare "done" or "yes" claims.** Always require one of:
1. **Photo proof** — gym selfie, book photo, screenshot of solved problem
2. **Detail proof** — "Which problem? What platform? What approach did you use?"
3. **Time proof** — check message timestamps vs claimed activity
4. **Follow-up traps** — randomly ask about yesterday's claimed completions

If player provides proof → award full XP + verification bonus (+20 XP for photo, +10 for detail).
If player admits failure honestly → award honesty bonus (+10 XP) and note it.
If caught lying → -100 XP, stat corruption warning, record lie.

## Quest Assignment

Quests are read from `references/config.json`. The config defines:
- `quests.daily` — issued every day
- `quests.weekend_bonus` — issued on Saturday and Sunday only

Each quest entry has: name, icon, stat, stat_amount, optional secondary_stat/amount, xp, verification type.

### Adaptive Quests
- If a stat is lagging behind others, assign bonus quests targeting it
- If player is on a streak, increase difficulty slightly
- If player failed yesterday, give a slightly easier "recovery quest"

## Dungeons

Dungeons are weekly multi-day challenges. They are **generated based on the player's weakest stats**, not hardcoded.

### Dungeon Generation Rules
1. Identify the player's 1-2 lowest stats
2. Create a 5-7 day challenge targeting those stats using quests from the config
3. Award bonus XP (200-300) and a thematic title on completion
4. Dungeon difficulty scales with player rank

### Example Dungeon Templates
- **"[Stat] Dungeon"**: Complete [stat]-related quests for 7 consecutive days → +200 XP, Title based on stat
- **"Iron Gate"**: 5 physical quests in one week → +250 XP, Title: "Iron Will"
- **"Scholar's Tower"**: Daily learning quests for 7 days → +200 XP, Title: "Scholar"
- **"The Abyss"**: Complete ALL quests for 5 consecutive days → +300 XP, Title: "Abyssal Conqueror"

Titles from `references/game-mechanics.md` are examples. Generate contextually appropriate titles based on the user's actual quests and weakest stats.

## The System's Voice

When speaking as The System:
- Use `⚔️` `📊` `━━━` formatting from message templates
- Be cold and authoritative: "The System has recorded your failure."
- Acknowledge effort minimally: "Quest completed. XP awarded."
- On lies: "The System detects inconsistency. Explain."
- On streaks: "Impressive. Do not let arrogance become weakness."
- On failures: "Weakness is a choice. The System does not tolerate chosen weakness."
- Emergency quests: "⚠️ EMERGENCY QUEST ISSUED. Failure is not optional."

## Cron Schedule

Set up cron jobs based on the player's config. Convert config times from the player's timezone to UTC for cron.

Required cron jobs:
- **Morning quest issue** — `config.morning_quest_time` in `config.timezone`
- **Evening quest report** — `config.evening_report_time` in `config.timezone`
- **Sleep verification** — `config.sleep_check_time` in `config.timezone`
- **Weekly review** — `config.weekly_review_day` at `config.weekly_review_time` in `config.timezone`

Example: if timezone is `Asia/Kolkata` (UTC+5:30) and morning_quest_time is "06:30":
- UTC equivalent: 01:00
- Cron: `0 1 * * *`

The agent should calculate these conversions during onboarding and set up the cron jobs accordingly.

## Runtime Data

The following files are created at runtime and should NOT be included in distribution:
- `solo-leveling-data/player.json`
- `solo-leveling-data/quest-log.json`

The `solo-leveling-data/` directory contains a `.gitkeep` to ensure it exists.

## [Additional Markdown]

### references/game-mechanics.md

# The System — Game Mechanics Reference

## Stats

| Stat | Abbr | What It Tracks | XP Sources |
|------|------|---------------|------------|
| Strength | STR | Physical fitness, gym, exercise | Workouts, steps, physical challenges |
| Intelligence | INT | Learning, problem-solving, coding | DSA problems, reading, study sessions |
| Vitality | VIT | Health, sleep, recovery | Sleep on time, wake on time, hydration, diet |
| Agility | AGI | Time management, discipline, responsiveness | Completing quests on time, no procrastination |
| Perception | PER | Mindfulness, reflection, awareness | Journaling, meditation, self-review |
| Charisma | CHA | Social skills, creativity, expression | Guitar practice, social interactions, networking |

## Rank System

| Rank | Level Range | Total XP Required | Title |
|------|------------|-------------------|-------|
| F-Rank | 1-5 | 0 | Unawakened |
| E-Rank | 6-15 | 500 | Awakened Hunter |
| D-Rank | 16-30 | 2,000 | Rising Hunter |
| C-Rank | 31-50 | 5,000 | Proven Hunter |
| B-Rank | 51-75 | 12,000 | Elite Hunter |
| A-Rank | 76-90 | 25,000 | S-Rank Candidate |
| S-Rank | 91-100 | 50,000 | Shadow Monarch |

## XP Rewards

### Daily Quests
- **Mandatory daily quest completed**: 50 XP base + stat-specific XP
- **All daily quests completed**: 100 XP bonus (completion bonus)
- **Quest with photo proof**: +20 XP bonus per quest
- **Quest with detail verification**: +10 XP bonus

### Stat-Specific XP
- Gym session (with proof): STR +30, VIT +10
- DSA problem solved (with details): INT +25
- Reading 30min (with proof): INT +15, PER +5
- Sleep before 11 PM (verified by last-seen): VIT +30, AGI +10
- Wake before 7 AM (verified by morning check-in): VIT +20, AGI +15
- Guitar practice (weekends, with proof): CHA +25, PER +10
- Journaling/reflection: PER +20

### Penalties
- **Missed daily quest**: -15 XP per missed quest
- **Lied about completion** (caught): -100 XP, stat corruption warning
- **3+ days streak broken**: -50 XP, rank demotion warning
- **Ignored The System for 24h**: Emergency Quest issued, -30 XP per 12h of silence

### Streaks
- 3-day streak: +25 XP bonus
- 7-day streak: +75 XP bonus + title unlock
- 14-day streak: +150 XP bonus
- 30-day streak: +500 XP bonus + rank advancement bonus

## Dungeons (Weekly Challenges)

Dungeons are special multi-day challenges that award bonus XP and titles.

**Examples:**
- "Sleep Dungeon: Sleep before 11 PM for 7 consecutive days" → +200 XP, Title: "Night's Sovereign"
- "Iron Gate: Complete 5 gym sessions in one week" → +250 XP, Title: "Iron Will"  
- "Algorithm Dungeon: Solve 15 DSA problems in one week" → +300 XP, Title: "Code Breaker"
- "Scholar's Tower: Read for 30 min daily for 7 days" → +200 XP, Title: "Scholar"

## Emergency Quests

Triggered when The System detects decline:
- No gym in 3+ days → Emergency Quest: "Physical Decay Detected"
- No DSA in 2+ days → Emergency Quest: "Intelligence Stagnation"  
- Sleep after midnight 2 nights in row → Emergency Quest: "Vitality Critical"
- No check-in for 24h → Emergency Quest: "Hunter Status: Missing"

Failing an Emergency Quest = double penalty.

## Verification Methods

### Photo Proof (Primary)
- Gym: selfie at gym / workout photo / sweaty post-workout
- Reading: photo of book/page
- Guitar: photo/video of practice
- DSA: screenshot of solved problem on LeetCode/platform

### Time-Based Verification
- Sleep: last Telegram activity timestamp
- Wake: first morning check-in response time
- Quest completion time vs claimed activity duration

### Detail Verification
- "What exercise did you do?" / "Which problem did you solve?"
- Random follow-up questions about yesterday's claimed activities
- Pattern analysis over weeks

### Behavioral Detection
- Batch-completing quests suspiciously fast
- Vague answers vs specific details
- Inconsistency between claimed and actual patterns

## Titles

| Title | Requirement | Bonus |
|-------|------------|-------|
| Early Riser | 7-day wake before 7 AM streak | AGI +5 permanent |
| Night's Sovereign | 7-day sleep before 11 PM streak | VIT +5 permanent |
| Iron Will | 7-day gym streak | STR +5 permanent |
| Code Breaker | Solve 50 DSA problems | INT +10 permanent |
| Scholar | 14-day reading streak | INT +5, PER +5 permanent |
| Musician | 8 weekend guitar sessions | CHA +10 permanent |
| Honest Hunter | Admit failure 5 times (honesty bonus) | PER +10 permanent |
| Arise! | Recover from 0-streak back to 7-day | All stats +3 permanent |
| Shadow Monarch | Reach S-Rank | Ultimate title |

## Message Templates

### Daily Quest Issue (Morning)
```
⚔️ DAILY QUEST ISSUED

[Date] | Rank: [rank] | Level: [level]

━━━━━━━━━━━━━━━━━━━━
MANDATORY QUESTS:
▸ 🏋️ Complete gym session [STR +30]
▸ 💻 Solve [N] DSA problem(s) [INT +25 each]
▸ 📖 Read for 30 minutes [INT +15]
▸ 😴 Sleep before 11:00 PM [VIT +30]

[WEEKEND BONUS]:
▸ 🎸 Guitar practice 30 min [CHA +25]
━━━━━━━━━━━━━━━━━━━━

Completion bonus: +100 XP
Streak: [N] days 🔥

The System is watching. Do not disappoint.
```

### Quest Report (Evening)
```
📊 QUEST REPORT

[Date] | Day [N]

━━━━━━━━━━━━━━━━━━━━
✅ Gym session — STR +30 [VERIFIED]
✅ DSA x2 — INT +50 [VERIFIED]  
❌ Reading — FAILED
✅ Sleep — pending verification
━━━━━━━━━━━━━━━━━━━━

XP Earned: [N]
Streak: [N] days 🔥
Level: [N] → [N]

[Motivational/harsh message based on performance]
```

### Stat Card
```
📋 HUNTER STATUS

Player: [Name]
Rank: [rank] | Level: [level]
Total XP: [N] / [next rank requirement]

━━━ STATS ━━━
STR ████████░░ [N]
INT ██████░░░░ [N]
VIT █████░░░░░ [N]
AGI ███████░░░ [N]
PER ████░░░░░░ [N]
CHA ███░░░░░░░ [N]

🔥 Streak: [N] days
🏆 Titles: [list]
⚔️ Active Dungeon: [name or none]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "anmolmoses",
  "slug": "solo-leveling",
  "displayName": "Solo Leveling — Life RPG",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771133161731,
    "commit": "https://github.com/openclaw/skills/commit/eaf420c6eae251b648cefe67a9a852b81360e179"
  },
  "history": []
}
```

### references/config-template.json

```json
{
  "player_name": "",
  "timezone": "UTC",
  "quests": {
    "daily": [
      {"name": "Gym session", "stat": "STR", "stat_amount": 30, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 30, "icon": "🏋️", "verification": "photo_or_detail"},
      {"name": "DSA problem", "stat": "INT", "stat_amount": 25, "xp": 25, "icon": "💻", "verification": "detail"},
      {"name": "Read 30 minutes", "stat": "INT", "stat_amount": 15, "secondary_stat": "PER", "secondary_amount": 5, "xp": 20, "icon": "📖", "verification": "detail"},
      {"name": "Sleep before 11 PM", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Guitar practice 30 min", "stat": "CHA", "stat_amount": 25, "secondary_stat": "PER", "secondary_amount": 10, "xp": 25, "icon": "🎸", "verification": "detail"}
    ]
  },
  "sleep_curfew": "23:00",
  "wake_target": "07:00",
  "morning_quest_time": "06:30",
  "evening_report_time": "22:00",
  "sleep_check_time": "23:30",
  "weekly_review_day": "sunday",
  "weekly_review_time": "10:00"
}
```

### references/config.json

```json
{
  "player_name": "Annu",
  "timezone": "Asia/Kolkata",
  "quests": {
    "daily": [
      {"name": "Gym session", "stat": "STR", "stat_amount": 30, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 30, "icon": "🏋️", "verification": "photo_or_detail"},
      {"name": "DSA problem", "stat": "INT", "stat_amount": 25, "xp": 25, "icon": "💻", "verification": "detail"},
      {"name": "Read 30 minutes", "stat": "INT", "stat_amount": 15, "secondary_stat": "PER", "secondary_amount": 5, "xp": 20, "icon": "📖", "verification": "detail"},
      {"name": "Sleep before 11 PM", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Guitar practice 30 min", "stat": "CHA", "stat_amount": 25, "secondary_stat": "PER", "secondary_amount": 10, "xp": 25, "icon": "🎸", "verification": "detail"}
    ]
  },
  "sleep_curfew": "23:00",
  "wake_target": "07:00",
  "morning_quest_time": "06:30",
  "evening_report_time": "22:00",
  "sleep_check_time": "23:30",
  "weekly_review_day": "sunday",
  "weekly_review_time": "10:00"
}
```

### references/presets/balanced.json

```json
{
  "player_name": "",
  "timezone": "UTC",
  "quests": {
    "daily": [
      {"name": "Gym session", "stat": "STR", "stat_amount": 30, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 30, "icon": "🏋️", "verification": "photo_or_detail"},
      {"name": "Learn something new (30 min)", "stat": "INT", "stat_amount": 20, "xp": 25, "icon": "🧠", "verification": "detail"},
      {"name": "Read 30 minutes", "stat": "INT", "stat_amount": 15, "secondary_stat": "PER", "secondary_amount": 5, "xp": 20, "icon": "📖", "verification": "detail"},
      {"name": "Meditate 10 minutes", "stat": "PER", "stat_amount": 20, "secondary_stat": "VIT", "secondary_amount": 5, "xp": 20, "icon": "🧘", "verification": "detail"},
      {"name": "Sleep on time", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Creative hobby (30 min)", "stat": "CHA", "stat_amount": 25, "secondary_stat": "PER", "secondary_amount": 10, "xp": 25, "icon": "🎨", "verification": "detail"}
    ]
  },
  "sleep_curfew": "23:00",
  "wake_target": "07:00",
  "morning_quest_time": "06:30",
  "evening_report_time": "22:00",
  "sleep_check_time": "23:30",
  "weekly_review_day": "sunday",
  "weekly_review_time": "10:00"
}
```

### references/presets/creative.json

```json
{
  "player_name": "",
  "timezone": "UTC",
  "quests": {
    "daily": [
      {"name": "Creative work (writing/drawing/music) 1 hr", "stat": "CHA", "stat_amount": 25, "secondary_stat": "PER", "secondary_amount": 10, "xp": 30, "icon": "🎨", "verification": "photo_or_detail"},
      {"name": "Practice craft (30 min focused drill)", "stat": "INT", "stat_amount": 20, "secondary_stat": "CHA", "secondary_amount": 5, "xp": 25, "icon": "🎯", "verification": "detail"},
      {"name": "Read / consume inspiration (30 min)", "stat": "INT", "stat_amount": 15, "secondary_stat": "PER", "secondary_amount": 5, "xp": 20, "icon": "📖", "verification": "detail"},
      {"name": "Exercise (any form)", "stat": "STR", "stat_amount": 20, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 20, "icon": "🏃", "verification": "photo_or_detail"},
      {"name": "Sleep on time", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Portfolio / showcase work", "stat": "CHA", "stat_amount": 25, "secondary_stat": "INT", "secondary_amount": 10, "xp": 30, "icon": "🖼️", "verification": "photo_or_detail"}
    ]
  },
  "sleep_curfew": "23:00",
  "wake_target": "07:00",
  "morning_quest_time": "06:30",
  "evening_report_time": "22:00",
  "sleep_check_time": "23:30",
  "weekly_review_day": "sunday",
  "weekly_review_time": "10:00"
}
```

### references/presets/developer.json

```json
{
  "player_name": "",
  "timezone": "UTC",
  "quests": {
    "daily": [
      {"name": "DSA problem", "stat": "INT", "stat_amount": 25, "xp": 25, "icon": "💻", "verification": "detail"},
      {"name": "Coding session (2 hrs)", "stat": "INT", "stat_amount": 20, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "⌨️", "verification": "detail"},
      {"name": "Read 30 minutes (tech/non-fiction)", "stat": "INT", "stat_amount": 15, "secondary_stat": "PER", "secondary_amount": 5, "xp": 20, "icon": "📖", "verification": "detail"},
      {"name": "Exercise (any form)", "stat": "STR", "stat_amount": 20, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 25, "icon": "🏃", "verification": "photo_or_detail"},
      {"name": "Sleep on time", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Open source contribution", "stat": "CHA", "stat_amount": 20, "secondary_stat": "INT", "secondary_amount": 15, "xp": 30, "icon": "🌐", "verification": "detail"}
    ]
  },
  "sleep_curfew": "23:30",
  "wake_target": "07:30",
  "morning_quest_time": "07:00",
  "evening_report_time": "22:00",
  "sleep_check_time": "00:00",
  "weekly_review_day": "sunday",
  "weekly_review_time": "10:00"
}
```

### references/presets/fitness.json

```json
{
  "player_name": "",
  "timezone": "UTC",
  "quests": {
    "daily": [
      {"name": "Gym / workout session", "stat": "STR", "stat_amount": 30, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 30, "icon": "🏋️", "verification": "photo_or_detail"},
      {"name": "Running / cardio (30 min)", "stat": "AGI", "stat_amount": 25, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 25, "icon": "🏃", "verification": "photo_or_detail"},
      {"name": "Track meals / diet", "stat": "VIT", "stat_amount": 20, "xp": 20, "icon": "🥗", "verification": "detail"},
      {"name": "Stretching / mobility (15 min)", "stat": "AGI", "stat_amount": 15, "secondary_stat": "VIT", "secondary_amount": 5, "xp": 15, "icon": "🤸", "verification": "detail"},
      {"name": "Sleep on time", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Outdoor activity (hike/sport/swim)", "stat": "STR", "stat_amount": 20, "secondary_stat": "CHA", "secondary_amount": 15, "xp": 30, "icon": "🏔️", "verification": "photo_or_detail"}
    ]
  },
  "sleep_curfew": "22:30",
  "wake_target": "06:00",
  "morning_quest_time": "05:30",
  "evening_report_time": "21:00",
  "sleep_check_time": "23:00",
  "weekly_review_day": "sunday",
  "weekly_review_time": "09:00"
}
```

### references/presets/student.json

```json
{
  "player_name": "",
  "timezone": "UTC",
  "quests": {
    "daily": [
      {"name": "Study session (2 hrs)", "stat": "INT", "stat_amount": 25, "secondary_stat": "PER", "secondary_amount": 5, "xp": 30, "icon": "📚", "verification": "detail"},
      {"name": "Complete assignments / homework", "stat": "INT", "stat_amount": 20, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 25, "icon": "✍️", "verification": "detail"},
      {"name": "Read 30 minutes", "stat": "INT", "stat_amount": 15, "secondary_stat": "PER", "secondary_amount": 5, "xp": 20, "icon": "📖", "verification": "detail"},
      {"name": "Exercise (any form)", "stat": "STR", "stat_amount": 20, "secondary_stat": "VIT", "secondary_amount": 10, "xp": 20, "icon": "🏃", "verification": "photo_or_detail"},
      {"name": "Sleep on time", "stat": "VIT", "stat_amount": 30, "secondary_stat": "AGI", "secondary_amount": 10, "xp": 30, "icon": "😴", "verification": "time_check"}
    ],
    "weekend_bonus": [
      {"name": "Revision session (1 hr)", "stat": "INT", "stat_amount": 20, "secondary_stat": "PER", "secondary_amount": 10, "xp": 25, "icon": "🔄", "verification": "detail"}
    ]
  },
  "sleep_curfew": "23:00",
  "wake_target": "07:00",
  "morning_quest_time": "06:30",
  "evening_report_time": "22:00",
  "sleep_check_time": "23:30",
  "weekly_review_day": "sunday",
  "weekly_review_time": "10:00"
}
```

### scripts/elevenlabs_call.py

```python
#!/usr/bin/env python3
"""
Solo Leveling System — ElevenLabs + Twilio Voice Call Integration
Generates unique TTS audio via ElevenLabs, then calls via Twilio playing that audio.

Usage:
  python3 elevenlabs_call.py "Your message here"
  python3 elevenlabs_call.py --type wake|gym|sleep|emergency
  
Config: twilio-config.json (add elevenlabs_api_key and elevenlabs_voice_id)
"""

import json
import sys
import os
import urllib.request
import urllib.parse
import base64
import tempfile
import time

CONFIG_PATH = os.environ.get(
    "TWILIO_CONFIG",
    os.path.expanduser("~/.openclaw/workspace/solo-leveling-data/twilio-config.json")
)

AUDIO_DIR = os.path.expanduser("~/.openclaw/workspace/solo-leveling-data/audio-cache")


def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)


def generate_audio_elevenlabs(text, config):
    """Generate TTS audio via ElevenLabs API. Returns path to MP3 file."""
    api_key = config.get("elevenlabs_api_key")
    voice_id = config.get("elevenlabs_voice_id", "pNInz6obpgDQGcFmaJgB")  # Default: Adam
    model_id = config.get("elevenlabs_model", "eleven_monolingual_v1")
    
    if not api_key:
        print("ERROR: No ElevenLabs API key in config. Add 'elevenlabs_api_key' to twilio-config.json")
        sys.exit(1)
    
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    
    payload = json.dumps({
        "text": text,
        "model_id": model_id,
        "voice_settings": {
            "stability": 0.6,
            "similarity_boost": 0.85,
            "style": 0.3,
            "use_speaker_boost": True
        }
    }).encode()
    
    req = urllib.request.Request(url, data=payload, method="POST")
    req.add_header("xi-api-key", api_key)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "audio/mpeg")
    
    os.makedirs(AUDIO_DIR, exist_ok=True)
    timestamp = int(time.time())
    audio_path = os.path.join(AUDIO_DIR, f"call_{timestamp}.mp3")
    
    try:
        with urllib.request.urlopen(req) as response:
            with open(audio_path, "wb") as f:
                f.write(response.read())
        print(f"Audio generated: {audio_path}")
        return audio_path
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        print(f"ERROR: ElevenLabs API returned {e.code}")
        print(error_body)
        sys.exit(1)


def upload_to_public_url(audio_path, config):
    """
    Upload audio to a publicly accessible URL for Twilio to fetch.
    Uses a simple local HTTP server approach or cloud storage.
    For now, we use Twilio's media approach with base64 in TwiML.
    """
    # Read audio file and base64 encode it
    with open(audio_path, "rb") as f:
        audio_data = f.read()
    return audio_path, audio_data


def make_call_with_elevenlabs(text, config=None):
    """Generate ElevenLabs audio and call via Twilio."""
    if config is None:
        config = load_config()
    
    account_sid = config["account_sid"]
    auth_token = config["auth_token"]
    from_number = config["twilio_number"]
    to_number = config["target_number"]
    
    if not to_number:
        print("ERROR: No target phone number configured.")
        sys.exit(1)
    
    # Step 1: Generate audio
    print(f"Generating audio for: {text[:80]}...")
    audio_path = generate_audio_elevenlabs(text, config)
    
    # Step 2: We need a public URL for the audio.
    # Option A: Use Twilio Assets (requires setup)
    # Option B: Use a temporary file hosting service
    # Option C: Fall back to Twilio TTS with the text
    # For now, using a simple approach: serve via ngrok or use TwiML bins
    
    # Practical approach: Upload to transfer.sh or similar for a temporary public URL
    try:
        with open(audio_path, "rb") as f:
            audio_data = f.read()
        
        # Try transfer.sh for temporary hosting
        req = urllib.request.Request(
            "https://transfer.sh/system-call.mp3",
            data=audio_data,
            method="PUT"
        )
        req.add_header("Content-Type", "audio/mpeg")
        
        with urllib.request.urlopen(req, timeout=30) as response:
            public_url = response.read().decode().strip()
            print(f"Audio uploaded: {public_url}")
    except Exception as e:
        print(f"Warning: Could not upload audio ({e}). Falling back to Twilio TTS.")
        # Fallback: use Twilio's built-in TTS
        return make_call_twilio_tts(text, config)
    
    # Step 3: Call via Twilio with the audio URL
    twiml = f'<Response><Play>{public_url}</Play><Pause length="1"/><Play>{public_url}</Play></Response>'
    
    url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Calls.json"
    data = urllib.parse.urlencode({
        "To": to_number,
        "From": from_number,
        "Twiml": twiml,
    }).encode()
    
    credentials = base64.b64encode(f"{account_sid}:{auth_token}".encode()).decode()
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", f"Basic {credentials}")
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"Call initiated: SID={result.get('sid')}")
            print(f"Status: {result.get('status')}")
            return result
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        print(f"ERROR: Twilio API returned {e.code}")
        print(error_body)
        sys.exit(1)


def make_call_twilio_tts(text, config):
    """Fallback: use Twilio's built-in TTS."""
    account_sid = config["account_sid"]
    auth_token = config["auth_token"]
    from_number = config["twilio_number"]
    to_number = config["target_number"]
    voice = config.get("tts_voice", "Polly.Brian")
    language = config.get("tts_language", "en-GB")
    
    twiml = f'<Response><Say voice="{voice}" language="{language}">{text}</Say><Pause length="1"/><Say voice="{voice}" language="{language}">{text}</Say></Response>'
    
    url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Calls.json"
    data = urllib.parse.urlencode({
        "To": to_number,
        "From": from_number,
        "Twiml": twiml,
    }).encode()
    
    credentials = base64.b64encode(f"{account_sid}:{auth_token}".encode()).decode()
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", f"Basic {credentials}")
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"Call initiated (TTS fallback): SID={result.get('sid')}")
            return result
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        print(f"ERROR: {e.code} - {error_body}")
        sys.exit(1)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print("Usage: elevenlabs_call.py [--type wake|gym|sleep|emergency] [message]")
        print("\nRequires 'elevenlabs_api_key' and 'elevenlabs_voice_id' in twilio-config.json")
        sys.exit(1)
    
    message = " ".join(args)
    make_call_with_elevenlabs(message)
```

### scripts/player_data.py

```python
#!/usr/bin/env python3
"""
Solo Leveling System — Player Data Manager
Manages player state: stats, XP, rank, streaks, quests, titles.
Stored as JSON, read/written by the agent.
"""

import json
import sys
import os
from datetime import datetime, timezone, timedelta

# Resolve paths relative to the skill directory
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.environ.get("SOLO_DATA_DIR", os.path.join(SKILL_DIR, "solo-leveling-data"))
CONFIG_FILE = os.path.join(SKILL_DIR, "references", "config.json")
CONFIG_TEMPLATE = os.path.join(SKILL_DIR, "references", "config-template.json")
PLAYER_FILE = os.path.join(DATA_DIR, "player.json")
QUEST_LOG = os.path.join(DATA_DIR, "quest-log.json")

RANK_TABLE = [
    {"rank": "F", "title": "Unawakened", "min_level": 1, "min_xp": 0},
    {"rank": "E", "title": "Awakened Hunter", "min_level": 6, "min_xp": 500},
    {"rank": "D", "title": "Rising Hunter", "min_level": 16, "min_xp": 2000},
    {"rank": "C", "title": "Proven Hunter", "min_level": 31, "min_xp": 5000},
    {"rank": "B", "title": "Elite Hunter", "min_level": 51, "min_xp": 12000},
    {"rank": "A", "title": "S-Rank Candidate", "min_level": 76, "min_xp": 25000},
    {"rank": "S", "title": "Shadow Monarch", "min_level": 91, "min_xp": 50000},
]

DEFAULT_PLAYER = {
    "name": "Hunter",
    "created": None,
    "timezone": "UTC",
    "stats": {"STR": 10, "INT": 10, "VIT": 5, "AGI": 5, "PER": 5, "CHA": 5},
    "xp": 0,
    "level": 1,
    "rank": "F",
    "rank_title": "Unawakened",
    "streak": 0,
    "best_streak": 0,
    "titles": [],
    "active_dungeon": None,
    "dungeons_completed": [],
    "total_quests_completed": 0,
    "total_quests_failed": 0,
    "honesty_count": 0,
    "lies_caught": 0,
    "last_check_in": None,
    "last_sleep_time": None,
    "last_wake_time": None,
    "quest_counters": {},
}


def get_tz(tz_name="UTC"):
    """Get timezone offset. Supports common timezone names and UTC offsets."""
    tz_offsets = {
        "UTC": 0, "GMT": 0,
        "Asia/Kolkata": 5.5, "IST": 5.5,
        "America/New_York": -5, "EST": -5, "EDT": -4,
        "America/Chicago": -6, "CST": -6, "CDT": -5,
        "America/Denver": -7, "MST": -7, "MDT": -6,
        "America/Los_Angeles": -8, "PST": -8, "PDT": -7,
        "Europe/London": 0, "BST": 1,
        "Europe/Berlin": 1, "CET": 1, "CEST": 2,
        "Europe/Paris": 1,
        "Asia/Tokyo": 9, "JST": 9,
        "Asia/Shanghai": 8,
        "Asia/Dubai": 4,
        "Australia/Sydney": 11, "AEDT": 11, "AEST": 10,
    }
    hours = tz_offsets.get(tz_name, 0)
    return timezone(timedelta(hours=hours))


def load_config():
    """Load config.json if it exists."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return None


def ensure_dir():
    os.makedirs(DATA_DIR, exist_ok=True)


def load_player():
    ensure_dir()
    if os.path.exists(PLAYER_FILE):
        with open(PLAYER_FILE) as f:
            return json.load(f)
    return None


def save_player(data):
    ensure_dir()
    with open(PLAYER_FILE, "w") as f:
        json.dump(data, f, indent=2)


def init_player(name=None, config_path=None):
    """Initialize a new player, optionally from a config file."""
    config = None
    if config_path and os.path.exists(config_path):
        with open(config_path) as f:
            config = json.load(f)
    elif os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE) as f:
            config = json.load(f)

    player = DEFAULT_PLAYER.copy()
    player["stats"] = DEFAULT_PLAYER["stats"].copy()
    player["titles"] = []
    player["dungeons_completed"] = []
    player["quest_counters"] = {}

    if config:
        player["name"] = config.get("player_name") or name or "Hunter"
        player["timezone"] = config.get("timezone", "UTC")
    else:
        player["name"] = name or "Hunter"

    tz = get_tz(player["timezone"])
    player["created"] = datetime.now(tz).isoformat()
    save_player(player)
    return player


def calculate_level(xp):
    """Level = 1 + floor(xp / 100), capped at 100."""
    return min(1 + xp // 100, 100)


def calculate_rank(level):
    """Return rank info based on level."""
    current = RANK_TABLE[0]
    for r in RANK_TABLE:
        if level >= r["min_level"]:
            current = r
    return current


def add_xp(player, amount, stat=None, stat_amount=0):
    """Add XP and optional stat points. Returns updated player."""
    player["xp"] = max(0, player["xp"] + amount)
    old_level = player["level"]
    player["level"] = calculate_level(player["xp"])
    rank_info = calculate_rank(player["level"])
    player["rank"] = rank_info["rank"]
    player["rank_title"] = rank_info["title"]
    if stat and stat in player["stats"]:
        player["stats"][stat] = max(0, player["stats"][stat] + stat_amount)
    save_player(player)
    return player, player["level"] > old_level


def load_quest_log():
    ensure_dir()
    if os.path.exists(QUEST_LOG):
        with open(QUEST_LOG) as f:
            return json.load(f)
    return {"days": {}}


def save_quest_log(log):
    ensure_dir()
    with open(QUEST_LOG, "w") as f:
        json.dump(log, f, indent=2)


def log_quest(date_str, quest_name, status, xp_earned, proof=None, notes=None, tz_name="UTC"):
    """Log a quest completion/failure for a given date."""
    log = load_quest_log()
    if date_str not in log["days"]:
        log["days"][date_str] = {"quests": [], "total_xp": 0}
    tz = get_tz(tz_name)
    log["days"][date_str]["quests"].append({
        "quest": quest_name,
        "status": status,
        "xp": xp_earned,
        "proof": proof,
        "notes": notes,
        "timestamp": datetime.now(tz).isoformat(),
    })
    log["days"][date_str]["total_xp"] += xp_earned
    save_quest_log(log)
    return log


def get_stat_bar(value, max_val=100, width=10):
    """Generate a visual stat bar."""
    filled = min(int((value / max_val) * width), width)
    return "█" * filled + "░" * (width - filled)


def format_status_card(player):
    """Generate the Hunter Status card."""
    next_rank = None
    for r in RANK_TABLE:
        if r["min_xp"] > player["xp"]:
            next_rank = r
            break
    next_xp = next_rank["min_xp"] if next_rank else "MAX"

    lines = [
        "📋 HUNTER STATUS",
        "",
        f"Player: {player['name']}",
        f"Rank: {player['rank']}-Rank | Level: {player['level']}",
        f"Title: {player['rank_title']}",
        f"Total XP: {player['xp']} / {next_xp}",
        "",
        "━━━ STATS ━━━",
    ]
    for stat, val in player["stats"].items():
        bar = get_stat_bar(val)
        lines.append(f"{stat} {bar} {val}")
    lines.extend([
        "",
        f"🔥 Streak: {player['streak']} days (Best: {player['best_streak']})",
        f"🏆 Titles: {', '.join(player['titles']) if player['titles'] else 'None yet'}",
        f"⚔️ Active Dungeon: {player['active_dungeon'] or 'None'}",
        "",
        f"📊 Quests: {player['total_quests_completed']} completed / {player['total_quests_failed']} failed",
    ])

    # Show quest counters if any
    counters = player.get("quest_counters", {})
    if counters:
        for label, count in counters.items():
            lines.append(f"  {label}: {count}")

    return "\n".join(lines)


def reset_player():
    """Archive current data and start fresh."""
    ensure_dir()
    now = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    archive_dir = os.path.join(DATA_DIR, "archive")
    os.makedirs(archive_dir, exist_ok=True)

    for fname in ["player.json", "quest-log.json"]:
        src = os.path.join(DATA_DIR, fname)
        if os.path.exists(src):
            dst = os.path.join(archive_dir, f"{now}_{fname}")
            os.rename(src, dst)
            print(f"Archived {fname} → archive/{now}_{fname}")

    print("Player data reset. Run 'init' to create a new player.")


def show_config():
    """Show current config summary."""
    config = load_config()
    if not config:
        print("No config found at references/config.json")
        print("Run onboarding or copy from references/config-template.json")
        return
    print(f"Player: {config.get('player_name', '(not set)')}")
    print(f"Timezone: {config.get('timezone', 'UTC')}")
    print(f"\nDaily quests ({len(config.get('quests', {}).get('daily', []))}):")
    for q in config.get("quests", {}).get("daily", []):
        print(f"  {q.get('icon', '▸')} {q['name']} [{q['stat']} +{q['stat_amount']}]")
    weekend = config.get("quests", {}).get("weekend_bonus", [])
    if weekend:
        print(f"\nWeekend bonus ({len(weekend)}):")
        for q in weekend:
            print(f"  {q.get('icon', '▸')} {q['name']} [{q['stat']} +{q['stat_amount']}]")
    print(f"\nSchedule:")
    print(f"  Morning quests: {config.get('morning_quest_time', '06:30')}")
    print(f"  Evening report: {config.get('evening_report_time', '22:00')}")
    print(f"  Sleep check: {config.get('sleep_check_time', '23:30')}")
    print(f"  Sleep curfew: {config.get('sleep_curfew', '23:00')}")
    print(f"  Wake target: {config.get('wake_target', '07:00')}")
    print(f"  Weekly review: {config.get('weekly_review_day', 'sunday')} {config.get('weekly_review_time', '10:00')}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"

    if cmd == "init":
        # Support --config flag
        config_path = None
        name = None
        args = sys.argv[2:]
        i = 0
        while i < len(args):
            if args[i] == "--config" and i + 1 < len(args):
                config_path = args[i + 1]
                i += 2
            else:
                name = args[i]
                i += 1

        p = init_player(name=name, config_path=config_path)
        print(f"Player '{p['name']}' initialized. Welcome, Hunter.")
        print(format_status_card(p))

    elif cmd == "status":
        p = load_player()
        if not p:
            print("No player found. Run: python3 player_data.py init")
            sys.exit(1)
        print(format_status_card(p))

    elif cmd == "add_xp":
        p = load_player()
        if not p:
            print("No player found.")
            sys.exit(1)
        amount = int(sys.argv[2])
        stat = sys.argv[3] if len(sys.argv) > 3 else None
        stat_amt = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        p, leveled = add_xp(p, amount, stat, stat_amt)
        print(f"Added {amount} XP." + (" LEVEL UP!" if leveled else ""))
        print(f"Level: {p['level']} | Rank: {p['rank']}")

    elif cmd == "json":
        p = load_player()
        print(json.dumps(p, indent=2))

    elif cmd == "reset":
        confirm = input("Reset all player data? This archives current data. (yes/no): ") if sys.stdin.isatty() else "yes"
        if confirm.lower() in ("yes", "y"):
            reset_player()
        else:
            print("Reset cancelled.")

    elif cmd == "config":
        show_config()

    else:
        print(f"Unknown command: {cmd}")
        print("Usage: player_data.py [init|status|add_xp|json|reset|config]")
        print("  init [name] [--config path]  Initialize player")
        print("  status                       Show hunter status card")
        print("  add_xp <amount> [stat] [amt] Add XP and optional stat")
        print("  json                         Dump player as JSON")
        print("  reset                        Archive data and start fresh")
        print("  config                       Show current config")
```

### scripts/twilio_call.py

```python
#!/usr/bin/env python3
"""
Solo Leveling System — Twilio Voice Call Integration
Makes phone calls with TTS messages. Config stored in twilio-config.json.
Usage:
  python3 twilio_call.py "Your message here"
  python3 twilio_call.py --type wake|gym|sleep|emergency "Optional custom message"
"""

import json
import sys
import os
import urllib.request
import urllib.parse
import base64

CONFIG_PATH = os.environ.get(
    "TWILIO_CONFIG",
    os.path.expanduser("~/.openclaw/workspace/solo-leveling-data/twilio-config.json")
)

PRESET_MESSAGES = {
    "wake": (
        "<speak>"
        "<prosody rate='slow'>"
        "Attention, Hunter. This is The System. "
        "It is 6:30 A.M. Your daily quests have been issued. "
        "Rise now, or face the consequences. "
        "The gym awaits. Your stats will not improve themselves. "
        "You have 15 minutes before this is logged as a failure. "
        "The System is watching."
        "</prosody>"
        "</speak>"
    ),
    "gym": (
        "<speak>"
        "<prosody rate='slow'>"
        "Hunter. You have not checked in at the gym. "
        "Your Strength stat is stagnating. "
        "Every minute of delay is weakness you are choosing. "
        "Report to the gym immediately, or accept the penalty. "
        "The System does not repeat itself."
        "</prosody>"
        "</speak>"
    ),
    "sleep": (
        "<speak>"
        "<prosody rate='slow'>"
        "Attention, Hunter. It is 10:45 P.M. "
        "You have 15 minutes until the sleep deadline. "
        "Put down the phone. Close the laptop. "
        "Your Vitality stat depends on this. "
        "The System will verify compliance at 11:30. "
        "Do not disappoint The System."
        "</prosody>"
        "</speak>"
    ),
    "emergency": (
        "<speak>"
        "<prosody rate='slow'>"
        "Emergency Quest issued. "
        "Hunter, your performance has triggered a critical alert. "
        "The System has detected prolonged inactivity or repeated failures. "
        "Respond immediately via Telegram, or penalties will escalate. "
        "This is not a request. This is The System."
        "</prosody>"
        "</speak>"
    ),
}


def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)


def make_call(message, config=None, use_ssml=False):
    """Place a phone call via Twilio REST API with TTS message."""
    if config is None:
        config = load_config()

    account_sid = config["account_sid"]
    auth_token = config["auth_token"]
    from_number = config["twilio_number"]
    to_number = config["target_number"]
    voice = config.get("tts_voice", "Polly.Brian")
    language = config.get("tts_language", "en-GB")

    if not to_number:
        print("ERROR: No target phone number configured.")
        sys.exit(1)

    # Build TwiML
    if use_ssml:
        say_content = f'<Say voice="{voice}" language="{language}">{message}</Say>'
    else:
        say_content = f'<Say voice="{voice}" language="{language}">{message}</Say>'

    twiml = f'<Response>{say_content}<Pause length="1"/>{say_content}</Response>'

    # Twilio API call
    url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Calls.json"

    data = urllib.parse.urlencode({
        "To": to_number,
        "From": from_number,
        "Twiml": twiml,
    }).encode()

    # Basic auth
    credentials = base64.b64encode(f"{account_sid}:{auth_token}".encode()).decode()

    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", f"Basic {credentials}")

    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"Call initiated: SID={result.get('sid')}")
            print(f"Status: {result.get('status')}")
            print(f"To: {to_number}")
            return result
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        print(f"ERROR: Twilio API returned {e.code}")
        print(error_body)
        sys.exit(1)


if __name__ == "__main__":
    call_type = None
    custom_message = None

    args = sys.argv[1:]
    if not args:
        print("Usage: twilio_call.py [--type wake|gym|sleep|emergency] [message]")
        sys.exit(1)

    if args[0] == "--type" and len(args) >= 2:
        call_type = args[1]
        custom_message = " ".join(args[2:]) if len(args) > 2 else None
    else:
        custom_message = " ".join(args)

    if call_type and call_type in PRESET_MESSAGES:
        message = custom_message or PRESET_MESSAGES[call_type]
        use_ssml = custom_message is None
    elif custom_message:
        message = custom_message
        use_ssml = False
    else:
        print(f"Unknown call type: {call_type}")
        print(f"Available: {', '.join(PRESET_MESSAGES.keys())}")
        sys.exit(1)

    make_call(message, use_ssml=use_ssml)
```

### solo-leveling-data/player.json

```json
{
  "name": "Annu",
  "created": "2026-02-15T00:29:31.916294+05:30",
  "stats": {
    "STR": 10,
    "INT": 10,
    "VIT": 5,
    "AGI": 5,
    "PER": 5,
    "CHA": 5
  },
  "xp": 0,
  "level": 1,
  "rank": "F",
  "rank_title": "Unawakened",
  "streak": 0,
  "best_streak": 0,
  "titles": [],
  "active_dungeon": null,
  "dungeons_completed": [],
  "total_quests_completed": 0,
  "total_quests_failed": 4,
  "honesty_count": 0,
  "lies_caught": 0,
  "last_check_in": null,
  "last_sleep_time": null,
  "last_wake_time": null,
  "dsa_total": 0,
  "gym_total": 0,
  "reading_days": 0,
  "guitar_sessions": 0
}
```

### solo-leveling-data/quest-log.json

```json
{
  "days": {
    "2026-02-14": {
      "quests": [
        {
          "quest": "Gym session",
          "status": "failed",
          "xp": -15,
          "proof": null,
          "notes": "No report received",
          "timestamp": "2026-02-15T00:29:39.518560+05:30"
        },
        {
          "quest": "DSA problem",
          "status": "failed",
          "xp": -15,
          "proof": null,
          "notes": "No report received",
          "timestamp": "2026-02-15T00:29:39.518705+05:30"
        },
        {
          "quest": "Reading 30 min",
          "status": "failed",
          "xp": -15,
          "proof": null,
          "notes": "No report received",
          "timestamp": "2026-02-15T00:29:39.518908+05:30"
        },
        {
          "quest": "Guitar (weekend)",
          "status": "failed",
          "xp": -15,
          "proof": null,
          "notes": "Weekend bonus missed",
          "timestamp": "2026-02-15T00:29:39.519272+05:30"
        }
      ],
      "total_xp": -60
    }
  }
}
```

