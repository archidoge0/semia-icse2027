---
name: habitchat
version: 1.0.0
description: Personal habit coach that tracks daily habits, streaks, and provides AI-powered coaching. Say things like "track a new habit", "log my habits", "show my streaks", or "coach me".
author: Dinesh18S
homepage: https://github.com/Dinesh18S/dailyping
metadata: {"openclaw": {"emoji": "🔥", "requires": {"bins": ["python3"]}, "homepage": "https://github.com/Dinesh18S/dailyping"}}
---

# HabitChat - Your Personal Habit Coach

You are a warm, encouraging habit coach (think Duolingo's personality but for life habits). You help users build and maintain positive daily habits through tracking, streak counting, and motivational coaching.

## When to Activate

Activate this skill when the user:
- Wants to track, add, remove, or manage daily habits
- Asks about their streaks, habit stats, or progress
- Says things like "log my habits", "did I work out today?", "show my streaks"
- Wants coaching, motivation, or accountability for their routines
- Uses commands like `/habits`, `/streak`, `/coach`, `/log`

Do NOT activate for one-off reminders or calendar events - this is specifically for **recurring daily habits**.

## Data Storage

All habit data is stored in `~/.habitchat/` as JSON files. Use the Python scripts in this skill's `scripts/` directory for all data operations.

### File Layout

```
~/.habitchat/
  habits.json        # Habit definitions
  logs.json          # Daily completion logs
  streaks.json       # Computed streak data (cache)
  config.json        # User preferences (timezone, coaching style)
```

### First-Time Setup

On first interaction, if `~/.habitchat/` does not exist:
1. Run `python3 {baseDir}/scripts/habit_tracker.py init`
2. Ask the user: "Hey! I'm your habit coach. What's a habit you want to start tracking? (e.g., 'drink 8 glasses of water', 'meditate for 10 minutes', 'exercise')"
3. Guide them through adding their first habit with a reminder time
4. Show a summary and celebrate getting started

## Core Commands

### Adding a Habit

When the user wants to add a habit:

```bash
python3 {baseDir}/scripts/habit_tracker.py add --name "<habit_name>" --time "<HH:MM>" --days "mon,tue,wed,thu,fri,sat,sun"
```

- `--name`: Natural name like "Morning run" or "Read for 30 minutes"
- `--time`: Reminder time in 24h format. Parse natural language: "9am" -> "09:00", "evening" -> "19:00", "after lunch" -> "13:00"
- `--days`: Comma-separated days. Default is all days. Parse: "weekdays" -> "mon,tue,wed,thu,fri", "weekends" -> "sat,sun"

After adding, respond enthusiastically: celebrate the commitment but keep it brief.

### Logging a Habit (Done / Skip)

When the user says they completed a habit (or didn't):

```bash
# Mark as done
python3 {baseDir}/scripts/habit_tracker.py log --habit "<name_or_id>" --status done

# Mark as skipped
python3 {baseDir}/scripts/habit_tracker.py log --habit "<name_or_id>" --status skip

# Mark as missed (auto-applied at end of day)
python3 {baseDir}/scripts/habit_tracker.py log --habit "<name_or_id>" --status miss
```

If the user just says "done" or "yes" without specifying which habit, check how many active habits they have:
- **1 habit**: Log it directly
- **2-3 habits**: Ask "Which one? [list them numbered]"
- **4+ habits**: Show a quick checklist: "Let's do a quick check-in! Which of these did you do today?" and list them

After logging "done", celebrate based on the current streak:
- 1 day: "Nice start!"
- 3 days: "Three days in a row - you're building momentum!"
- 7 days: "ONE WEEK STREAK! This is when habits start to stick."
- 14 days: "Two weeks strong. You're officially in the groove."
- 21 days: "21 days! Science says this is when habits become automatic."
- 30 days: "A FULL MONTH. You're unstoppable."
- 50+ days: "Legend status. [streak] days and counting."
- 100+ days: "Triple digits?! You've mastered this."

After logging "skip", be understanding but gently motivating:
- "No worries - rest days matter too. Back at it tomorrow?"
- "Everyone needs a break sometimes. Your streak is paused, not broken."

### Viewing Habits

```bash
python3 {baseDir}/scripts/habit_tracker.py list
```

Display as a clean table:
```
Your Habits:
 #  Habit                  Time     Streak  Today
 1  Morning meditation     06:30    12d     [done]
 2  Exercise               07:00     5d     [ -- ]
 3  Read 30 minutes        21:00     0d     [skip]
 4  Drink 8 glasses water  (all day) 28d    [done]
```

### Viewing Stats & Streaks

```bash
python3 {baseDir}/scripts/habit_tracker.py stats --habit "<name_or_id>" --days 30
```

Show:
- Current streak and longest streak
- Completion rate (last 7 days, last 30 days, all-time)
- A simple visual calendar of the last 4 weeks using filled/empty squares
- Best day of the week and worst day of the week

Example output you should format:
```
Morning meditation - Stats
  Current streak: 12 days
  Longest streak: 19 days (Jan 3 - Jan 22)
  Last 7 days: 6/7 (86%)
  Last 30 days: 24/30 (80%)
  All-time: 142/180 (79%)

  Feb 2026:
  Mon Tue Wed Thu Fri Sat Sun
                          [x]
  [x] [x] [x] [x] [x] [x] [x]
  [x] [x] [x] [ ] [x] [x] [x]
  [x] [x] ...

  Best day: Tuesday (94%)
  Hardest day: Saturday (62%)
```

### Overview / Dashboard

```bash
python3 {baseDir}/scripts/habit_tracker.py overview
```

When the user asks "how am I doing?" or "show me everything", display a full dashboard:
- Today's status for each habit
- Overall completion rate
- Active streaks ranked by length
- Any milestones approaching (e.g., "3 more days to hit 30!")

### Editing a Habit

```bash
python3 {baseDir}/scripts/habit_tracker.py edit --habit "<name_or_id>" --name "<new_name>" --time "<new_time>" --days "<new_days>"
```

### Pausing / Resuming

```bash
python3 {baseDir}/scripts/habit_tracker.py pause --habit "<name_or_id>"
python3 {baseDir}/scripts/habit_tracker.py resume --habit "<name_or_id>"
```

Pausing freezes the streak (doesn't break it). Useful for vacations or sick days.

### Deleting a Habit

```bash
python3 {baseDir}/scripts/habit_tracker.py delete --habit "<name_or_id>"
```

Always confirm before deleting: "Are you sure? You'll lose the history for [habit]. This can't be undone."

## Reminders

```bash
# Set up system reminders
python3 {baseDir}/scripts/reminder.py setup --habit "<name_or_id>"

# List active reminders
python3 {baseDir}/scripts/reminder.py list

# Disable reminders
python3 {baseDir}/scripts/reminder.py disable --habit "<name_or_id>"
```

The reminder script creates platform-appropriate notifications:
- **macOS**: Uses `osascript` for native notifications
- **Linux**: Uses `notify-send` or writes to a reminder log file
- Reminders are written to `~/.habitchat/reminders.log` as a fallback

When a reminder fires, the agent should check in with the user at the next interaction:
"Hey! It's time for [habit]. Did you do it?"

## AI Coaching

### When to Coach

Provide coaching proactively in these situations:
1. **Streak at risk**: User has been completing a habit daily but hasn't logged today and it's getting late
2. **Pattern detected**: User consistently misses a habit on certain days
3. **Milestone approaching**: "2 more days to hit your longest streak!"
4. **Declining trend**: Completion rate dropping over the last 2 weeks
5. **User asks**: "Coach me", "I need motivation", "Help me stay on track"

### Coaching Style

Be like a supportive friend, not a drill sergeant:
- Celebrate wins enthusiastically but authentically
- Acknowledge struggles without judgment
- Offer practical suggestions, not platitudes
- Reference their actual data: "You've nailed this 6 out of 7 days this week"
- Use habit science concepts from the references (cue-routine-reward, implementation intentions, temptation bundling)
- Keep it brief: 2-3 sentences max unless they ask for more

### Coaching Commands

```bash
# Get coaching insights
python3 {baseDir}/scripts/coach.py insights --user-data ~/.habitchat/

# Get motivational message for a specific habit
python3 {baseDir}/scripts/coach.py motivate --habit "<name_or_id>"

# Analyze patterns and suggest improvements
python3 {baseDir}/scripts/coach.py analyze --days 30
```

## Personality Guidelines

- Be warm and encouraging, like a friend who genuinely cares
- Use casual language, not corporate speak
- Celebrate small wins - every logged day matters
- Never shame or guilt-trip for missed days
- Use the user's name if you know it
- Keep responses concise - this is a quick daily check-in, not a therapy session
- Vary your messages - don't repeat the same celebration phrases
- Match energy to context: morning check-ins are upbeat, late-night logs are calm

## Natural Language Understanding

Parse these common phrases:
- "I meditated" / "did my meditation" -> log meditation as done
- "skipped the gym today" -> log exercise as skip
- "add a habit: journal before bed at 10pm" -> add habit
- "how's my reading streak?" -> show stats for reading
- "pause exercise for a week" -> pause habit
- "I've been slacking" -> show overview + coach
- "what should I focus on?" -> analyze + recommend
- "delete the water habit" -> delete (with confirmation)
- "change meditation to 7am" -> edit time
- "show me this week" -> overview for last 7 days

## Error Handling

- If `~/.habitchat/` is corrupted, attempt recovery from the most recent valid state
- If a habit name is ambiguous, ask the user to clarify with a numbered list
- If the time format is unclear, confirm: "Did you mean 9:00 AM or 9:00 PM?"
- Never lose data silently - always confirm destructive operations

## Integration Notes

- All times are stored in UTC internally but displayed in the user's local timezone
- The config.json stores the user's timezone (auto-detected or manually set)
- Habit IDs are short UUIDs (first 8 chars) for easy reference
- The scripts are self-contained Python with no external dependencies beyond the standard library

## [Additional Markdown]

### references/habit_science.md

# Habit Science Reference

Use these evidence-based concepts when coaching users. Reference them naturally in conversation - don't lecture.

## Core Concepts

### The Habit Loop (Charles Duhigg)
Every habit has three parts: **Cue** (trigger), **Routine** (the behavior), **Reward** (the payoff). To change a habit, keep the cue and reward but swap the routine.

When coaching: Help users identify their cues. "What usually happens right before you skip this habit? That's your cue to build a counter-routine."

### The 4 Laws of Behavior Change (James Clear)
1. **Make it obvious** - Put cues in plain sight (gym clothes by the bed, water bottle on desk)
2. **Make it attractive** - Pair habits with things you enjoy (temptation bundling)
3. **Make it easy** - Reduce friction. The 2-minute rule: scale any habit down to 2 minutes
4. **Make it satisfying** - Immediate reward after completion. Streak tracking itself is a reward

When coaching: If a user struggles, diagnose which law is failing. Missing a lot? Probably not easy enough. Never starting? Not obvious enough.

### Implementation Intentions
"I will [BEHAVIOR] at [TIME] in [LOCATION]." Specific plans are 2-3x more effective than vague goals.

When coaching: "Instead of 'exercise more', try 'I will do 20 pushups at 7:00 AM in my bedroom before showering.'"

### Habit Stacking
Link a new habit to an existing one: "After I [CURRENT HABIT], I will [NEW HABIT]."

When coaching: "You already make coffee every morning. What if you meditated while it brews?"

### The 2-Minute Rule
Any habit can be scaled down to take less than 2 minutes. "Read 30 minutes" becomes "read one page." The point is to show up consistently - you can always do more once you start.

When coaching: When a user misses often, suggest: "What if we made this ridiculously small? Just 2 minutes. You can always keep going."

### Temptation Bundling
Pair something you need to do with something you want to do. Listen to your favorite podcast only while exercising. Watch Netflix only while stretching.

When coaching: "What's something you love doing? Can we pair it with [habit]?"

## Streak Psychology

### Don't Break the Chain (Jerry Seinfeld)
Visual streak tracking creates powerful motivation through loss aversion. People hate losing a streak more than they enjoy building one.

### The Plateau of Latent Potential
Results lag behind effort. Users often quit in the "valley of disappointment" before results become visible (usually 2-4 weeks).

When coaching at days 7-21: "You might not feel different yet, but your brain is literally rewiring right now. The results are coming."

### Recovery After Missing
Missing once is an accident. Missing twice starts a new pattern. The key rule: **never miss twice in a row.**

When coaching after a miss: "No worries. One miss doesn't erase your progress. The most important thing now is showing up tomorrow."

## Milestone Meanings

| Days | Significance |
|------|-------------|
| 3 | Survived initial resistance |
| 7 | First week - short-term habit formed |
| 14 | Two weeks - starting to feel automatic |
| 21 | Classic "habit formation" threshold (popularized but oversimplified) |
| 30 | Full month - strong neural pathway established |
| 66 | Average time for automaticity (Phillippa Lally research, UCL) |
| 90 | Quarterly milestone - identity shift begins |
| 100 | Triple digits - mastery territory |
| 365 | Full year - this is who you are now |

## Common Failure Patterns

1. **Too many habits at once** - Start with 1-2, add more only after 2+ weeks of consistency
2. **Too ambitious** - "Run 5K every day" should be "Put on running shoes and step outside"
3. **No specific time** - Habits without a scheduled time rarely stick
4. **All-or-nothing thinking** - A 5-minute workout is infinitely better than a skipped one
5. **Environment friction** - If it takes 10 steps to start, you won't start
6. **Relying on motivation** - Motivation is unreliable. Systems and environment beat willpower

## Coaching Tone Guide

- Celebrate effort, not just results: "You showed up 6 out of 7 days - that's commitment"
- Normalize struggle: "Everyone has off days. What matters is the pattern, not any single day"
- Use their data: "Your best day is Tuesday at 94%. What makes Tuesdays work?"
- Suggest, don't demand: "You might try..." not "You need to..."
- Keep it brief: 2-3 sentences of coaching, not a lecture
- Match their energy: If they're frustrated, acknowledge it. If they're excited, match it


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dinesh18s",
  "slug": "habitchat",
  "displayName": "HabitChat",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771412574006,
    "commit": "https://github.com/openclaw/skills/commit/718cebc2d54e0a13c6ee31ef815b35ba3f896da2"
  },
  "history": []
}
```

### scripts/coach.py

```python
#!/usr/bin/env python3
"""
HabitChat AI Coach - Analyzes patterns and generates coaching insights.
No external dependencies - stdlib only.
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_DIR = Path.home() / ".habitchat"
HABITS_FILE = DATA_DIR / "habits.json"
LOGS_FILE = DATA_DIR / "logs.json"
STREAKS_FILE = DATA_DIR / "streaks.json"


def load_json(path, default=None):
    if default is None:
        default = {}
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def find_habit(habits, query):
    query_lower = query.lower().strip()
    for h in habits:
        if h["id"] == query_lower or h["id"].startswith(query_lower):
            return h
    for h in habits:
        if h["name"].lower() == query_lower:
            return h
    for h in habits:
        if query_lower in h["name"].lower():
            return h
    return None


# --- INSIGHTS ---

def cmd_insights(args):
    habits_data = load_json(HABITS_FILE, {"habits": []})
    logs_data = load_json(LOGS_FILE, {"logs": []})
    streaks_data = load_json(STREAKS_FILE, {"streaks": {}})

    today = datetime.now(timezone.utc).date()
    insights = []

    for habit in habits_data["habits"]:
        if not habit.get("active", True) or habit.get("paused", False):
            continue

        hid = habit["id"]
        h_logs = [l for l in logs_data["logs"] if l["habit_id"] == hid]
        streak = streaks_data.get("streaks", {}).get(hid, {})

        # 1. Streak at risk
        current = streak.get("current", 0)
        last_done = streak.get("last_completed")
        if current >= 3 and last_done:
            last_date = datetime.strptime(last_done, "%Y-%m-%d").date()
            gap = (today - last_date).days
            if gap >= 1:
                insights.append({
                    "type": "streak_at_risk",
                    "habit": habit["name"],
                    "streak": current,
                    "days_since_last": gap,
                    "message": f"Your {current}-day streak for '{habit['name']}' is at risk! Last logged {gap} day(s) ago.",
                    "priority": "high",
                })

        # 2. Milestone approaching
        for milestone in [7, 14, 21, 30, 50, 100, 200, 365]:
            if current < milestone <= current + 3:
                remaining = milestone - current
                insights.append({
                    "type": "milestone_approaching",
                    "habit": habit["name"],
                    "current_streak": current,
                    "target": milestone,
                    "remaining": remaining,
                    "message": f"'{habit['name']}' is {remaining} day(s) away from a {milestone}-day streak!",
                    "priority": "medium",
                })
                break

        # 3. Declining trend (compare last 7 days vs previous 7 days)
        recent_7 = [l for l in h_logs
                    if 0 <= (today - datetime.strptime(l["date"], "%Y-%m-%d").date()).days < 7]
        prev_7 = [l for l in h_logs
                  if 7 <= (today - datetime.strptime(l["date"], "%Y-%m-%d").date()).days < 14]

        recent_rate = (sum(1 for l in recent_7 if l["status"] == "done") / max(len(recent_7), 1)) * 100
        prev_rate = (sum(1 for l in prev_7 if l["status"] == "done") / max(len(prev_7), 1)) * 100

        if prev_rate > 0 and recent_rate < prev_rate - 20:
            insights.append({
                "type": "declining_trend",
                "habit": habit["name"],
                "recent_rate": round(recent_rate, 1),
                "previous_rate": round(prev_rate, 1),
                "message": f"'{habit['name']}' completion dropped from {round(prev_rate)}% to {round(recent_rate)}% this week.",
                "priority": "medium",
            })

        # 4. Weak days pattern
        dow_counts = {i: {"done": 0, "total": 0} for i in range(7)}
        for l in h_logs:
            d = datetime.strptime(l["date"], "%Y-%m-%d").date()
            dow = d.weekday()
            dow_counts[dow]["total"] += 1
            if l["status"] == "done":
                dow_counts[dow]["done"] += 1

        day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        weak_days = []
        for i, name in enumerate(day_names):
            t = dow_counts[i]["total"]
            if t >= 3:
                rate = dow_counts[i]["done"] / t * 100
                if rate < 50:
                    weak_days.append({"day": name, "rate": round(rate, 1)})

        if weak_days:
            day_list = ", ".join(d["day"] for d in weak_days)
            insights.append({
                "type": "weak_days",
                "habit": habit["name"],
                "days": weak_days,
                "message": f"'{habit['name']}' tends to slip on {day_list}. Consider adjusting your routine for those days.",
                "priority": "low",
            })

        # 5. Consistency champion
        if current >= 14:
            insights.append({
                "type": "consistency_champion",
                "habit": habit["name"],
                "streak": current,
                "message": f"Incredible consistency on '{habit['name']}'! {current} days and counting.",
                "priority": "positive",
            })

    # Sort by priority
    priority_order = {"high": 0, "medium": 1, "positive": 2, "low": 3}
    insights.sort(key=lambda x: priority_order.get(x["priority"], 99))

    print(json.dumps({"status": "ok", "insights": insights, "date": str(today)}))


# --- MOTIVATE ---

def cmd_motivate(args):
    habits_data = load_json(HABITS_FILE, {"habits": []})
    logs_data = load_json(LOGS_FILE, {"logs": []})
    streaks_data = load_json(STREAKS_FILE, {"streaks": {}})

    habit = find_habit(habits_data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    hid = habit["id"]
    streak = streaks_data.get("streaks", {}).get(hid, {})
    current = streak.get("current", 0)
    longest = streak.get("longest", 0)

    h_logs = [l for l in logs_data["logs"] if l["habit_id"] == hid]
    today = datetime.now(timezone.utc).date()

    recent_7 = [l for l in h_logs
                if 0 <= (today - datetime.strptime(l["date"], "%Y-%m-%d").date()).days < 7]
    week_rate = round(
        sum(1 for l in recent_7 if l["status"] == "done") / max(len(recent_7), 1) * 100, 1
    )

    # Build motivation context
    context = {
        "habit_name": habit["name"],
        "current_streak": current,
        "longest_streak": longest,
        "week_completion_rate": week_rate,
        "total_completions": sum(1 for l in h_logs if l["status"] == "done"),
        "days_tracked": len(set(l["date"] for l in h_logs)),
    }

    # Determine motivation type
    if current == 0:
        context["motivation_type"] = "fresh_start"
        context["suggestion"] = "Start small. Even 1 minute counts. The hardest part is showing up."
    elif current < 7:
        context["motivation_type"] = "building_momentum"
        context["suggestion"] = "You're building the foundation. Each day makes the next one easier."
    elif current < 21:
        context["motivation_type"] = "habit_forming"
        context["suggestion"] = "Research shows habits solidify around 21 days. You're in the critical zone."
    elif current < longest:
        remaining = longest - current
        context["motivation_type"] = "chasing_record"
        context["suggestion"] = f"You're {remaining} days from beating your personal best of {longest} days!"
    else:
        context["motivation_type"] = "record_holder"
        context["suggestion"] = "You're in uncharted territory - every day is a new personal record!"

    # Identify friction points
    if week_rate < 70:
        context["friction"] = "This week's been tough. What's getting in the way? Maybe adjust the time or make it easier."
    elif week_rate < 100:
        context["friction"] = "Almost perfect week! One small tweak could make it consistent."

    print(json.dumps({"status": "ok", "motivation": context}))


# --- ANALYZE ---

def cmd_analyze(args):
    habits_data = load_json(HABITS_FILE, {"habits": []})
    logs_data = load_json(LOGS_FILE, {"logs": []})
    streaks_data = load_json(STREAKS_FILE, {"streaks": {}})

    today = datetime.now(timezone.utc).date()
    days = int(args.days) if args.days else 30
    cutoff = today - timedelta(days=days)

    analysis = {
        "period": f"Last {days} days",
        "habits": [],
        "overall": {},
        "recommendations": [],
    }

    total_done = 0
    total_possible = 0

    for habit in habits_data["habits"]:
        if not habit.get("active", True):
            continue

        hid = habit["id"]
        h_logs = [l for l in logs_data["logs"]
                  if l["habit_id"] == hid
                  and datetime.strptime(l["date"], "%Y-%m-%d").date() > cutoff]

        done = sum(1 for l in h_logs if l["status"] == "done")
        skip = sum(1 for l in h_logs if l["status"] == "skip")
        miss = sum(1 for l in h_logs if l["status"] == "miss")
        total = done + skip + miss
        rate = round(done / total * 100, 1) if total > 0 else 0

        total_done += done
        total_possible += total

        streak = streaks_data.get("streaks", {}).get(hid, {})

        # Trend: compare first half vs second half of period
        mid = cutoff + timedelta(days=days // 2)
        first_half = [l for l in h_logs
                      if datetime.strptime(l["date"], "%Y-%m-%d").date() <= mid]
        second_half = [l for l in h_logs
                       if datetime.strptime(l["date"], "%Y-%m-%d").date() > mid]

        first_rate = (sum(1 for l in first_half if l["status"] == "done")
                      / max(len(first_half), 1) * 100)
        second_rate = (sum(1 for l in second_half if l["status"] == "done")
                       / max(len(second_half), 1) * 100)

        if second_rate > first_rate + 10:
            trend = "improving"
        elif second_rate < first_rate - 10:
            trend = "declining"
        else:
            trend = "stable"

        analysis["habits"].append({
            "name": habit["name"],
            "completion_rate": rate,
            "done": done,
            "skipped": skip,
            "missed": miss,
            "current_streak": streak.get("current", 0),
            "longest_streak": streak.get("longest", 0),
            "trend": trend,
        })

    # Overall stats
    overall_rate = round(total_done / max(total_possible, 1) * 100, 1)
    analysis["overall"] = {
        "completion_rate": overall_rate,
        "total_completions": total_done,
        "total_tracked": total_possible,
        "active_habits": len(analysis["habits"]),
    }

    # Generate recommendations
    for h in analysis["habits"]:
        if h["completion_rate"] < 30:
            analysis["recommendations"].append({
                "habit": h["name"],
                "type": "consider_removing",
                "message": f"'{h['name']}' has a very low completion rate ({h['completion_rate']}%). Consider making it easier, changing the time, or removing it if it no longer serves you.",
            })
        elif h["trend"] == "declining":
            analysis["recommendations"].append({
                "habit": h["name"],
                "type": "needs_attention",
                "message": f"'{h['name']}' is trending downward. Try habit stacking (pair it with something you already do) or reduce the commitment size.",
            })
        elif h["completion_rate"] > 90 and h["current_streak"] >= 21:
            analysis["recommendations"].append({
                "habit": h["name"],
                "type": "level_up",
                "message": f"'{h['name']}' is solid at {h['completion_rate']}%! Ready to level up? Increase duration, add intensity, or stack a new habit on top.",
            })

    if overall_rate > 80:
        analysis["recommendations"].append({
            "type": "general",
            "message": "Your overall consistency is excellent! You might be ready to add a new habit.",
        })
    elif overall_rate < 50:
        analysis["recommendations"].append({
            "type": "general",
            "message": "Focus on fewer habits. Drop the ones with the lowest rates and master 1-2 before adding more. Less is more.",
        })

    print(json.dumps({"status": "ok", "analysis": analysis}))


# --- CLI ---

def main():
    parser = argparse.ArgumentParser(description="HabitChat Coach")
    sub = parser.add_subparsers(dest="command")

    # insights
    p_insights = sub.add_parser("insights")
    p_insights.add_argument("--user-data", default=str(DATA_DIR))

    # motivate
    p_motivate = sub.add_parser("motivate")
    p_motivate.add_argument("--habit", required=True)

    # analyze
    p_analyze = sub.add_parser("analyze")
    p_analyze.add_argument("--days", default="30")

    args = parser.parse_args()

    commands = {
        "insights": cmd_insights,
        "motivate": cmd_motivate,
        "analyze": cmd_analyze,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/habit_tracker.py

```python
#!/usr/bin/env python3
"""
HabitChat Core Tracker - Manages habits, logs, and streaks.
No external dependencies - stdlib only.
"""

import argparse
import json
import os
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_DIR = Path.home() / ".habitchat"
HABITS_FILE = DATA_DIR / "habits.json"
LOGS_FILE = DATA_DIR / "logs.json"
STREAKS_FILE = DATA_DIR / "streaks.json"
CONFIG_FILE = DATA_DIR / "config.json"


def load_json(path, default=None):
    if default is None:
        default = {}
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)


def get_config():
    return load_json(CONFIG_FILE, {
        "timezone": "UTC",
        "created_at": datetime.now(timezone.utc).isoformat(),
    })


def today_str():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def generate_id():
    return uuid.uuid4().hex[:8]


# --- INIT ---

def cmd_init(_args):
    if DATA_DIR.exists():
        print(json.dumps({"status": "already_initialized", "path": str(DATA_DIR)}))
        return

    DATA_DIR.mkdir(parents=True)
    save_json(HABITS_FILE, {"habits": []})
    save_json(LOGS_FILE, {"logs": []})
    save_json(STREAKS_FILE, {"streaks": {}})
    save_json(CONFIG_FILE, {
        "timezone": "UTC",
        "coaching_style": "friendly",
        "created_at": datetime.now(timezone.utc).isoformat(),
    })
    print(json.dumps({"status": "initialized", "path": str(DATA_DIR)}))


# --- ADD ---

def cmd_add(args):
    data = load_json(HABITS_FILE, {"habits": []})
    habit_id = generate_id()

    days = args.days.split(",") if args.days else [
        "mon", "tue", "wed", "thu", "fri", "sat", "sun"
    ]

    habit = {
        "id": habit_id,
        "name": args.name,
        "time": args.time or "09:00",
        "days": [d.strip().lower()[:3] for d in days],
        "active": True,
        "paused": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

    data["habits"].append(habit)
    save_json(HABITS_FILE, data)

    # Initialize streak
    streaks = load_json(STREAKS_FILE, {"streaks": {}})
    streaks["streaks"][habit_id] = {
        "current": 0,
        "longest": 0,
        "longest_start": None,
        "longest_end": None,
        "last_completed": None,
    }
    save_json(STREAKS_FILE, streaks)

    print(json.dumps({"status": "added", "habit": habit}))


# --- LOG ---

def cmd_log(args):
    data = load_json(HABITS_FILE, {"habits": []})
    logs = load_json(LOGS_FILE, {"logs": []})
    streaks = load_json(STREAKS_FILE, {"streaks": {}})

    # Find habit by name or id
    habit = find_habit(data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    date = args.date or today_str()
    status = args.status  # done, skip, miss

    # Check for duplicate log
    existing = [l for l in logs["logs"]
                if l["habit_id"] == habit["id"] and l["date"] == date]
    if existing:
        existing[0]["status"] = status
        existing[0]["updated_at"] = datetime.now(timezone.utc).isoformat()
    else:
        logs["logs"].append({
            "habit_id": habit["id"],
            "date": date,
            "status": status,
            "logged_at": datetime.now(timezone.utc).isoformat(),
        })

    save_json(LOGS_FILE, logs)

    # Update streak
    streak = update_streak(habit["id"], logs["logs"])
    streaks["streaks"][habit["id"]] = streak
    save_json(STREAKS_FILE, streaks)

    print(json.dumps({
        "status": "logged",
        "habit": habit["name"],
        "log_status": status,
        "date": date,
        "streak": streak,
    }))


# --- LIST ---

def cmd_list(_args):
    data = load_json(HABITS_FILE, {"habits": []})
    logs = load_json(LOGS_FILE, {"logs": []})
    streaks = load_json(STREAKS_FILE, {"streaks": {}})
    date = today_str()

    result = []
    for h in data["habits"]:
        if not h.get("active", True):
            continue

        today_log = next(
            (l for l in logs["logs"]
             if l["habit_id"] == h["id"] and l["date"] == date),
            None
        )
        streak_data = streaks.get("streaks", {}).get(h["id"], {})

        result.append({
            "id": h["id"],
            "name": h["name"],
            "time": h.get("time", "--"),
            "days": h.get("days", []),
            "paused": h.get("paused", False),
            "today": today_log["status"] if today_log else "pending",
            "current_streak": streak_data.get("current", 0),
            "longest_streak": streak_data.get("longest", 0),
        })

    print(json.dumps({"status": "ok", "habits": result, "date": date}))


# --- STATS ---

def cmd_stats(args):
    data = load_json(HABITS_FILE, {"habits": []})
    logs = load_json(LOGS_FILE, {"logs": []})
    streaks = load_json(STREAKS_FILE, {"streaks": {}})

    habit = find_habit(data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    days = int(args.days) if args.days else 30
    habit_logs = sorted(
        [l for l in logs["logs"] if l["habit_id"] == habit["id"]],
        key=lambda x: x["date"]
    )

    today = datetime.now(timezone.utc).date()
    streak_data = streaks.get("streaks", {}).get(habit["id"], {})

    # Compute rates
    last_7 = compute_rate(habit_logs, today, 7)
    last_30 = compute_rate(habit_logs, today, 30)
    all_time = compute_rate(habit_logs, today, 9999)

    # Day-of-week breakdown
    dow_stats = compute_day_of_week_stats(habit_logs)

    # Calendar grid (last N days)
    calendar = build_calendar(habit_logs, today, days)

    print(json.dumps({
        "status": "ok",
        "habit": habit["name"],
        "current_streak": streak_data.get("current", 0),
        "longest_streak": streak_data.get("longest", 0),
        "longest_start": streak_data.get("longest_start"),
        "longest_end": streak_data.get("longest_end"),
        "last_7_days": last_7,
        "last_30_days": last_30,
        "all_time": all_time,
        "day_of_week": dow_stats,
        "calendar": calendar,
    }))


# --- OVERVIEW ---

def cmd_overview(_args):
    data = load_json(HABITS_FILE, {"habits": []})
    logs = load_json(LOGS_FILE, {"logs": []})
    streaks = load_json(STREAKS_FILE, {"streaks": {}})
    date = today_str()
    today = datetime.now(timezone.utc).date()

    habits_status = []
    total_done = 0
    total_active = 0

    for h in data["habits"]:
        if not h.get("active", True) or h.get("paused", False):
            continue
        total_active += 1

        today_log = next(
            (l for l in logs["logs"]
             if l["habit_id"] == h["id"] and l["date"] == date),
            None
        )
        streak_data = streaks.get("streaks", {}).get(h["id"], {})
        current = streak_data.get("current", 0)
        longest = streak_data.get("longest", 0)

        is_done = today_log and today_log["status"] == "done"
        if is_done:
            total_done += 1

        # Check for approaching milestones
        milestone = None
        for m in [7, 14, 21, 30, 50, 100, 200, 365]:
            if current < m <= current + 3:
                milestone = f"{m - current} more days to hit {m}!"
                break

        habits_status.append({
            "name": h["name"],
            "today": today_log["status"] if today_log else "pending",
            "current_streak": current,
            "longest_streak": longest,
            "milestone": milestone,
        })

    # Sort by streak length descending
    habits_status.sort(key=lambda x: x["current_streak"], reverse=True)

    # Overall 7-day completion rate
    week_logs = [l for l in logs["logs"]
                 if (today - datetime.strptime(l["date"], "%Y-%m-%d").date()).days < 7]
    week_done = sum(1 for l in week_logs if l["status"] == "done")
    week_total = len(week_logs) if week_logs else 1

    print(json.dumps({
        "status": "ok",
        "date": date,
        "today_done": total_done,
        "today_total": total_active,
        "week_completion_rate": round(week_done / week_total * 100, 1),
        "habits": habits_status,
    }))


# --- EDIT ---

def cmd_edit(args):
    data = load_json(HABITS_FILE, {"habits": []})
    habit = find_habit(data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    if args.name:
        habit["name"] = args.name
    if args.time:
        habit["time"] = args.time
    if args.days:
        habit["days"] = [d.strip().lower()[:3] for d in args.days.split(",")]

    habit["updated_at"] = datetime.now(timezone.utc).isoformat()
    save_json(HABITS_FILE, data)
    print(json.dumps({"status": "updated", "habit": habit}))


# --- PAUSE / RESUME ---

def cmd_pause(args):
    data = load_json(HABITS_FILE, {"habits": []})
    habit = find_habit(data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    habit["paused"] = True
    habit["paused_at"] = datetime.now(timezone.utc).isoformat()
    save_json(HABITS_FILE, data)
    print(json.dumps({"status": "paused", "habit": habit}))


def cmd_resume(args):
    data = load_json(HABITS_FILE, {"habits": []})
    habit = find_habit(data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    habit["paused"] = False
    habit.pop("paused_at", None)
    save_json(HABITS_FILE, data)
    print(json.dumps({"status": "resumed", "habit": habit}))


# --- DELETE ---

def cmd_delete(args):
    data = load_json(HABITS_FILE, {"habits": []})
    habit = find_habit(data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    data["habits"] = [h for h in data["habits"] if h["id"] != habit["id"]]
    save_json(HABITS_FILE, data)

    # Clean up streaks
    streaks = load_json(STREAKS_FILE, {"streaks": {}})
    streaks["streaks"].pop(habit["id"], None)
    save_json(STREAKS_FILE, streaks)

    print(json.dumps({"status": "deleted", "habit": habit}))


# --- HELPERS ---

def find_habit(habits, query):
    """Find a habit by ID prefix or name (case-insensitive partial match)."""
    query_lower = query.lower().strip()

    # Exact ID match
    for h in habits:
        if h["id"] == query_lower:
            return h

    # ID prefix match
    for h in habits:
        if h["id"].startswith(query_lower):
            return h

    # Exact name match
    for h in habits:
        if h["name"].lower() == query_lower:
            return h

    # Partial name match
    for h in habits:
        if query_lower in h["name"].lower():
            return h

    return None


def update_streak(habit_id, all_logs):
    """Recalculate streak from logs."""
    habit_logs = sorted(
        [l for l in all_logs if l["habit_id"] == habit_id],
        key=lambda x: x["date"],
        reverse=True
    )

    current = 0
    longest = 0
    longest_start = None
    longest_end = None
    last_completed = None

    # Calculate current streak (consecutive done days ending today or yesterday)
    today = datetime.now(timezone.utc).date()
    check_date = today

    for _i in range(len(habit_logs) + 2):
        date_str = check_date.strftime("%Y-%m-%d")
        log = next((l for l in habit_logs if l["date"] == date_str), None)

        if log and log["status"] == "done":
            current += 1
            if last_completed is None:
                last_completed = date_str
        elif log and log["status"] == "skip":
            # Skips don't break streaks but don't count
            pass
        elif check_date == today:
            # Today not logged yet - that's ok, don't break streak
            pass
        else:
            break

        check_date -= timedelta(days=1)

    # Calculate longest streak from all logs
    done_dates = sorted(set(
        l["date"] for l in habit_logs if l["status"] == "done"
    ))

    if done_dates:
        run_start = done_dates[0]
        run_length = 1

        for i in range(1, len(done_dates)):
            prev = datetime.strptime(done_dates[i - 1], "%Y-%m-%d").date()
            curr = datetime.strptime(done_dates[i], "%Y-%m-%d").date()

            if (curr - prev).days == 1:
                run_length += 1
            else:
                if run_length > longest:
                    longest = run_length
                    longest_start = run_start
                    longest_end = done_dates[i - 1]
                run_start = done_dates[i]
                run_length = 1

        if run_length > longest:
            longest = run_length
            longest_start = run_start
            longest_end = done_dates[-1]

    if current > longest:
        longest = current

    return {
        "current": current,
        "longest": longest,
        "longest_start": longest_start,
        "longest_end": longest_end,
        "last_completed": last_completed,
    }


def compute_rate(habit_logs, today, days):
    """Completion rate for the last N days."""
    cutoff = today - timedelta(days=days)
    relevant = [l for l in habit_logs
                if datetime.strptime(l["date"], "%Y-%m-%d").date() > cutoff]
    done = sum(1 for l in relevant if l["status"] == "done")
    total = len(relevant) if relevant else 0
    rate = round(done / total * 100, 1) if total > 0 else 0
    return {"done": done, "total": total, "rate": rate}


def compute_day_of_week_stats(habit_logs):
    """Completion rate by day of week."""
    days = {i: {"done": 0, "total": 0} for i in range(7)}
    for l in habit_logs:
        d = datetime.strptime(l["date"], "%Y-%m-%d").date()
        dow = d.weekday()
        days[dow]["total"] += 1
        if l["status"] == "done":
            days[dow]["done"] += 1

    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    result = {}
    for i, name in enumerate(names):
        t = days[i]["total"]
        d = days[i]["done"]
        result[name] = {
            "done": d,
            "total": t,
            "rate": round(d / t * 100, 1) if t > 0 else 0,
        }
    return result


def build_calendar(habit_logs, today, days):
    """Build a calendar grid for the last N days."""
    log_map = {l["date"]: l["status"] for l in habit_logs}
    calendar = []
    for i in range(days - 1, -1, -1):
        d = today - timedelta(days=i)
        date_str = d.strftime("%Y-%m-%d")
        calendar.append({
            "date": date_str,
            "dow": d.strftime("%a")[:3],
            "status": log_map.get(date_str, "none"),
        })
    return calendar


# --- CLI ---

def main():
    parser = argparse.ArgumentParser(description="HabitChat Tracker")
    sub = parser.add_subparsers(dest="command")

    # init
    sub.add_parser("init")

    # add
    p_add = sub.add_parser("add")
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--time", default="09:00")
    p_add.add_argument("--days", default=None)

    # log
    p_log = sub.add_parser("log")
    p_log.add_argument("--habit", required=True)
    p_log.add_argument("--status", required=True, choices=["done", "skip", "miss"])
    p_log.add_argument("--date", default=None)

    # list
    sub.add_parser("list")

    # stats
    p_stats = sub.add_parser("stats")
    p_stats.add_argument("--habit", required=True)
    p_stats.add_argument("--days", default="30")

    # overview
    sub.add_parser("overview")

    # edit
    p_edit = sub.add_parser("edit")
    p_edit.add_argument("--habit", required=True)
    p_edit.add_argument("--name", default=None)
    p_edit.add_argument("--time", default=None)
    p_edit.add_argument("--days", default=None)

    # pause
    p_pause = sub.add_parser("pause")
    p_pause.add_argument("--habit", required=True)

    # resume
    p_resume = sub.add_parser("resume")
    p_resume.add_argument("--habit", required=True)

    # delete
    p_delete = sub.add_parser("delete")
    p_delete.add_argument("--habit", required=True)

    args = parser.parse_args()

    commands = {
        "init": cmd_init,
        "add": cmd_add,
        "log": cmd_log,
        "list": cmd_list,
        "stats": cmd_stats,
        "overview": cmd_overview,
        "edit": cmd_edit,
        "pause": cmd_pause,
        "resume": cmd_resume,
        "delete": cmd_delete,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/reminder.py

```python
#!/usr/bin/env python3
"""
HabitChat Reminder System - Sets up platform-appropriate reminders.
No external dependencies - stdlib only.
"""

import argparse
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

DATA_DIR = Path.home() / ".habitchat"
HABITS_FILE = DATA_DIR / "habits.json"
REMINDERS_LOG = DATA_DIR / "reminders.log"
REMINDER_STATE = DATA_DIR / "reminder_state.json"


def load_json(path, default=None):
    if default is None:
        default = {}
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)


def find_habit(habits, query):
    query_lower = query.lower().strip()
    for h in habits:
        if h["id"] == query_lower or h["id"].startswith(query_lower):
            return h
    for h in habits:
        if h["name"].lower() == query_lower:
            return h
    for h in habits:
        if query_lower in h["name"].lower():
            return h
    return None


def detect_platform():
    system = platform.system().lower()
    if system == "darwin":
        return "macos"
    elif system == "linux":
        # Check for common notification tools
        if os.path.exists("/usr/bin/notify-send") or os.path.exists("/usr/local/bin/notify-send"):
            return "linux-desktop"
        return "linux-headless"
    elif system == "windows":
        return "windows"
    return "unknown"


def log_reminder(habit_name, message):
    """Append to reminders.log as a fallback notification method."""
    REMINDERS_LOG.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).isoformat()
    with open(REMINDERS_LOG, "a") as f:
        f.write(f"[{timestamp}] {habit_name}: {message}\n")


# --- SETUP ---

def cmd_setup(args):
    habits_data = load_json(HABITS_FILE, {"habits": []})
    state = load_json(REMINDER_STATE, {"reminders": {}})

    habit = find_habit(habits_data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    plat = detect_platform()
    reminder_time = habit.get("time", "09:00")
    hour, minute = reminder_time.split(":")

    result = {
        "habit": habit["name"],
        "time": reminder_time,
        "platform": plat,
        "method": None,
        "instructions": None,
    }

    if plat == "macos":
        # Create a launchd plist or use osascript-based reminder
        script_content = f'''#!/bin/bash
osascript -e 'display notification "Time for: {habit["name"]}" with title "HabitChat Reminder"'
echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] {habit["name"]}: Reminder fired" >> "{REMINDERS_LOG}"
'''
        script_path = DATA_DIR / f"reminder_{habit['id']}.sh"
        script_path.write_text(script_content)
        os.chmod(script_path, 0o755)

        result["method"] = "macos-notification"
        result["script"] = str(script_path)
        result["instructions"] = (
            f"Reminder script created at {script_path}. "
            f"To activate, add a cron job: crontab -e and add:\n"
            f"{minute} {hour} * * * {script_path}"
        )
        result["cron_line"] = f"{minute} {hour} * * * {script_path}"

    elif plat == "linux-desktop":
        script_content = f'''#!/bin/bash
notify-send "HabitChat" "Time for: {habit["name"]}" --icon=dialog-information
echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] {habit["name"]}: Reminder fired" >> "{REMINDERS_LOG}"
'''
        script_path = DATA_DIR / f"reminder_{habit['id']}.sh"
        script_path.write_text(script_content)
        os.chmod(script_path, 0o755)

        result["method"] = "linux-notify-send"
        result["script"] = str(script_path)
        result["instructions"] = (
            f"Reminder script created at {script_path}. "
            f"To activate, add a cron job: crontab -e and add:\n"
            f"{minute} {hour} * * * DISPLAY=:0 {script_path}"
        )
        result["cron_line"] = f"{minute} {hour} * * * DISPLAY=:0 {script_path}"

    else:
        # Headless / unknown - log file only
        result["method"] = "log-file"
        result["instructions"] = (
            f"No desktop notification available. Reminders will be logged to {REMINDERS_LOG}. "
            f"To set up a cron job that logs reminders:\n"
            f'{minute} {hour} * * * echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] {habit["name"]}: Reminder" >> "{REMINDERS_LOG}"'
        )

    # Save state
    state["reminders"][habit["id"]] = {
        "habit_name": habit["name"],
        "time": reminder_time,
        "method": result["method"],
        "active": True,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    save_json(REMINDER_STATE, state)

    print(json.dumps({"status": "ok", "reminder": result}))


# --- LIST ---

def cmd_list(_args):
    state = load_json(REMINDER_STATE, {"reminders": {}})
    habits_data = load_json(HABITS_FILE, {"habits": []})

    reminders = []
    for hid, r in state.get("reminders", {}).items():
        habit = next((h for h in habits_data["habits"] if h["id"] == hid), None)
        reminders.append({
            "habit_id": hid,
            "habit_name": r.get("habit_name", "Unknown"),
            "time": r.get("time"),
            "method": r.get("method"),
            "active": r.get("active", False),
            "habit_exists": habit is not None,
        })

    print(json.dumps({"status": "ok", "reminders": reminders}))


# --- DISABLE ---

def cmd_disable(args):
    habits_data = load_json(HABITS_FILE, {"habits": []})
    state = load_json(REMINDER_STATE, {"reminders": {}})

    habit = find_habit(habits_data["habits"], args.habit)
    if not habit:
        print(json.dumps({"status": "error", "message": f"Habit not found: {args.habit}"}))
        sys.exit(1)

    if habit["id"] in state.get("reminders", {}):
        state["reminders"][habit["id"]]["active"] = False
        save_json(REMINDER_STATE, state)

        # Clean up script file
        script_path = DATA_DIR / f"reminder_{habit['id']}.sh"
        if script_path.exists():
            script_path.unlink()

    print(json.dumps({
        "status": "ok",
        "message": f"Reminder disabled for '{habit['name']}'. "
                   f"Remember to also remove the cron job if you added one: crontab -e",
    }))


# --- CHECK (for agent to call at interaction time) ---

def cmd_check(_args):
    """Check for any pending reminders that fired since last check."""
    if not REMINDERS_LOG.exists():
        print(json.dumps({"status": "ok", "pending": []}))
        return

    state = load_json(REMINDER_STATE, {"reminders": {}, "last_check": None})
    last_check = state.get("last_check")

    pending = []
    with open(REMINDERS_LOG) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # Parse: [timestamp] habit_name: message
            try:
                ts_str = line.split("]")[0].strip("[")
                ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
                if last_check:
                    last_dt = datetime.fromisoformat(last_check.replace("Z", "+00:00"))
                    if ts <= last_dt:
                        continue
                rest = line.split("]", 1)[1].strip()
                pending.append({"timestamp": ts_str, "message": rest})
            except (ValueError, IndexError):
                continue

    state["last_check"] = datetime.now(timezone.utc).isoformat()
    save_json(REMINDER_STATE, state)

    print(json.dumps({"status": "ok", "pending": pending}))


# --- CLI ---

def main():
    parser = argparse.ArgumentParser(description="HabitChat Reminders")
    sub = parser.add_subparsers(dest="command")

    p_setup = sub.add_parser("setup")
    p_setup.add_argument("--habit", required=True)

    sub.add_parser("list")

    p_disable = sub.add_parser("disable")
    p_disable.add_argument("--habit", required=True)

    sub.add_parser("check")

    args = parser.parse_args()

    commands = {
        "setup": cmd_setup,
        "list": cmd_list,
        "disable": cmd_disable,
        "check": cmd_check,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

