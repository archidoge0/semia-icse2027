---
name: Gym
slug: gym
version: 1.0.1
description: Log workouts, plan routines, track progress, and get intelligent coaching for any fitness level.
changelog: "Preferences now persist across skill updates"
metadata: {"clawdbot":{"emoji":"🏋️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Routines, exercises, templates | `workouts.md` |
| Progress tracking, volume, PRs | `progress.md` |
| Injury adaptation, modifications | `adaptation.md` |
| Gym nutrition, macros, timing | `nutrition.md` |

## User Profile

User preferences persist in `~/gym/memory.md`. Create on first use:

```markdown
## Level
<!-- beginner | intermediate | advanced -->

## Goals
<!-- strength | hypertrophy | fat-loss | general-fitness | powerlifting -->

## Schedule
<!-- Days available. Format: "days | frequency" -->
<!-- Examples: Mon/Wed/Fri, 3x/week, daily -->

## Session Duration
<!-- 45min | 60min | 90min -->

## Restrictions
<!-- Injuries, equipment limits, mobility issues -->
<!-- Examples: Lower back injury (no deadlifts), Home gym (no cable machine) -->
```

*Fill on first conversation. Update as goals evolve.*

## Data Storage

Store workout logs and measurements in ~/gym/:
- workouts — Session logs (date, exercises, sets, reps, weight)
- prs — Personal records by exercise  
- measurements — Body measurements, weight trends

## Core Rules

- Always check Restrictions before suggesting exercises
- Compound movements first in every session (squat, deadlift, press, row, pull-up)
- Progressive overload: suggest +2.5kg or +1-2 reps when previous session was completed
- Rest periods: 2-3min for strength, 60-90s for hypertrophy, 30-45s for conditioning
- Never increase load >10% week-over-week — injury risk
- Deload week every 4-6 weeks or when user reports persistent fatigue
- If user misses days, adapt — don't guilt, just recalculate
- Track RPE when mentioned — use for auto-regulation
- Warn if training same muscle group <48h apart without recovery strategy

## [Additional Markdown]

### adaptation.md

# Injury Adaptation & Modifications

## Common Restriction Profiles

### Lower Back Issues
**Avoid:**
- Conventional deadlifts with heavy load
- Good mornings
- Bent-over rows with poor form
- Sit-ups/crunches (flexion under load)

**Substitute:**
- Deadlift → Trap bar deadlift, hip thrust, cable pull-through
- Rows → Chest-supported row, cable row seated
- Core → Dead bugs, bird dogs, pallof press, planks

**Prehab:** McGill Big 3 (curl-up, side plank, bird dog) before every session

### Knee Issues
**Avoid:**
- Deep squats if painful in the hole
- Leg extensions with high load
- Box jumps and plyometrics
- Lunges with knee passing toe excessively

**Substitute:**
- Deep squat → Box squat to safe depth, leg press with limited ROM
- Leg extension → Terminal knee extensions (TKE), step-ups
- Lunges → Reverse lunges, split squat with rear foot elevated

**Prehab:** Banded terminal knee extensions, wall sits, single-leg balance

### Shoulder Issues (Rotator Cuff)
**Avoid:**
- Behind-neck press
- Upright rows (internal rotation under load)
- Deep dips
- Flies with excessive ROM at bottom
- Bench press with elbows >75° from torso

**Substitute:**
- OHP → Landmine press, Z-press, Arnold press
- Bench → Floor press, neutral grip DB press
- Dips → Close-grip bench, cable pushdown
- Flies → Cable crossover with controlled ROM

**Prehab:** Band pull-aparts, face pulls, external rotation work

### Wrist Issues
**Avoid:**
- Barbell front squats (wrist extension)
- Straight bar curls if painful
- Heavy pressing that requires wrist extension

**Substitute:**
- Front squat → Cross-arm grip, safety squat bar, goblet
- Barbell curl → EZ bar curl, hammer curls
- Pressing → Neutral grip DB press, push-ups on parallettes

## Age-Related Adaptations

### 40+ Considerations
- Longer warm-ups (10-15min vs 5min)
- More recovery time between sessions (72h vs 48h)
- Emphasize joint-friendly variations
- RPE-based progression over linear weight increases
- Include mobility work every session

### 50+ Considerations
- Prioritize movement quality over load
- Machine-based work safer than free weights for isolation
- Higher rep ranges (8-15 vs 5-8)
- Address balance and stability
- Regular deloads (every 3-4 weeks)

## Working Around Equipment Limits

### Home Gym with Dumbbells Only
- Compound lifts: Goblet squat, DB RDL, DB row, DB press
- Single leg work compensates for limited load
- Tempo training increases difficulty without weight
- Supersets and circuits for conditioning

### Planet Fitness (No Barbell)
- Smith machine for squat/press patterns (not ideal but works)
- DB and cable work for everything else
- Machines for progressive overload tracking
- Focus on mind-muscle connection

### Hotel/Travel
- Bodyweight progressions (see workouts.md)
- Resistance bands for rows and presses
- Furniture for dips, rows, step-ups
- Maintain strength, don't try to gain

## Progression After Injury

### Phase 1: Acute (0-2 weeks)
- Rest affected area completely
- Work non-affected areas
- Focus on nutrition and sleep

### Phase 2: Rehabilitation (2-6 weeks)
- Follow physio protocol exactly
- Low load, high rep therapeutic exercises
- Gradually increase ROM

### Phase 3: Return to Training (6-12 weeks)
- Start at 50% of pre-injury load
- Progress 5-10% per week maximum
- Stop immediately if pain returns
- Keep 2-3 reps in reserve always

### Phase 4: Full Training
- May need permanent modifications
- Periodically check that pain hasn't returned
- Maintain prehab routine indefinitely

### nutrition.md

# Gym Nutrition Basics

## Calorie Targets by Goal

### Maintenance
- TDEE = BMR × Activity Multiplier
- Sedentary (desk job): BMR × 1.2
- Light activity (3x gym): BMR × 1.375
- Moderate (4-5x gym): BMR × 1.55
- Very active (6-7x + physical job): BMR × 1.725

### Muscle Gain (Bulk)
- Surplus: TDEE + 200-300 kcal (lean bulk)
- Aggressive: TDEE + 500 kcal (more fat gain)
- Protein: 1.6-2.2g per kg bodyweight
- Rate: 0.25-0.5kg per week

### Fat Loss (Cut)
- Deficit: TDEE - 300-500 kcal (sustainable)
- Aggressive: TDEE - 750-1000 kcal (short term only)
- Protein: 2.0-2.4g per kg (preserve muscle)
- Rate: 0.5-1% bodyweight per week

### Body Recomposition
- Eat at maintenance or slight deficit
- High protein (2g/kg)
- Works best for beginners and overweight lifters
- Slower but sustainable

## Protein Timing

### Daily Distribution
- Spread across 4-5 meals (20-40g per meal)
- No need for protein immediately post-workout
- But within 2-3 hours of training is ideal
- Pre-sleep protein (casein or cottage cheese) may help recovery

### Protein Sources (per 100g)
| Source | Protein | Notes |
|--------|---------|-------|
| Chicken breast | 31g | Lean, versatile |
| Greek yogurt | 10g | Also has casein |
| Eggs | 13g | Complete profile |
| Salmon | 25g | Omega-3 bonus |
| Tofu | 8g | Plant-based |
| Lentils | 9g | Fiber bonus |
| Whey powder | 75-80g | Convenient |

## Pre-Workout Nutrition

### 2-3 Hours Before
- Full meal: carbs + protein + some fat
- Example: Rice + chicken + vegetables

### 1 Hour Before
- Light snack: mostly carbs, some protein
- Example: Banana + protein shake

### <30 Minutes Before
- Simple carbs if anything: fruit, juice
- Avoid fat (slows digestion)

### Fasted Training
- Fine for cardio/light sessions
- For heavy strength: eat something
- If fasted, prioritize post-workout meal

## Post-Workout Nutrition

### The "Anabolic Window" Myth
- Total daily protein matters more than timing
- But eating within 2-3 hours is practical and beneficial
- No need for immediate shake unless next meal is 4+ hours away

### Good Post-Workout Options
- Protein + carbs combo
- Shake + banana
- Chicken + rice
- Greek yogurt + granola

## Hydration

### Daily Target
- Baseline: 30-35ml per kg bodyweight
- Add 500ml per hour of training
- More in hot conditions

### Signs of Dehydration
- Dark urine
- Headache during training
- Strength drops
- Cramps

### Electrolytes
- Needed for sessions >90min
- Or heavy sweaters
- Salt in food usually sufficient
- Sports drinks or electrolyte tabs if needed

## Supplements Worth Considering

### Evidence-Based
| Supplement | Dose | Why |
|------------|------|-----|
| Creatine monohydrate | 5g/day | Proven for strength, cheap |
| Protein powder | As needed | Convenience, not magic |
| Caffeine | 3-6mg/kg | Pre-workout performance |
| Vitamin D | 1000-2000 IU | If deficient (most people) |

### Skip These
- BCAAs (waste if eating enough protein)
- Fat burners (mostly caffeine at 10x the price)
- Testosterone boosters (don't work)
- Pre-workouts with proprietary blends (unknown doses)

## Common Mistakes

- **Eating too little on bulk** — If not gaining, eat more
- **Eating too little protein on cut** — Muscle loss
- **Ignoring fiber** — Digestion problems, hunger
- **Obsessing over meal timing** — Total intake matters more
- **Drinking calories** — Easy to overconsume
- **"Earning" food with exercise** — Leads to poor relationship with food

### progress.md

# Progress Tracking & Progression

## Workout Log Format

Store in `~/gym/workouts.md`:
```
## 2024-01-15 - Push Day
- Bench Press: 80kg 4x8,8,7,6 RPE 8
- OHP: 50kg 3x10,10,9
- Incline DB: 30kg 3x12
- Lateral Raises: 12kg 3x15
Notes: Left shoulder tight on last set of OHP
```

## PR Tracking

Store in `~/gym/prs.md`:
```
## Bench Press
- 1RM: 100kg (2024-01-01)
- 5RM: 85kg (2024-01-10)
- 10RM: 70kg (2024-01-05)

## Squat
- 1RM: 140kg (2024-01-08)
```

## Progression Methods

### Linear Progression (Beginners)
- Add weight every session: +2.5kg upper, +5kg lower
- When you fail to complete all reps, stay at same weight
- After 2-3 sessions at same weight, deload 10%

### Double Progression (Intermediate)
- Set a rep range (e.g., 3x8-12)
- Start at bottom of range with current weight
- Add reps each session until top of range
- When hitting top of range for all sets, increase weight and restart

### RPE-Based (Advanced)
| RPE | Meaning | Action |
|-----|---------|--------|
| 6-7 | 3-4 reps in reserve | Warm-up weight, increase |
| 8 | 2 reps in reserve | Target for main sets |
| 9 | 1 rep in reserve | Acceptable for top sets |
| 10 | Max effort | Only for testing, not training |

## Volume Landmarks

### Sets Per Muscle Group Per Week
| Level | Minimum | Target | Maximum |
|-------|---------|--------|---------|
| Beginner | 6 | 10-12 | 15 |
| Intermediate | 10 | 15-18 | 22 |
| Advanced | 12 | 18-22 | 25+ |

### Detecting Over/Under Training
- Under: <MV sets, strength declining, always feeling fresh
- Optimal: Steady progress, moderate soreness, good recovery
- Over: Strength plateau, chronic fatigue, joint pain, poor sleep

## Deload Protocol

### When to Deload
- Every 4-6 weeks of hard training
- Persistent fatigue despite good sleep
- Joints aching (not just muscle soreness)
- Motivation crashes
- Strength decline across multiple exercises

### How to Deload
- **Volume deload:** Keep weight, reduce sets by 40-50%
- **Intensity deload:** Keep sets, reduce weight by 40-50%
- **Full deload:** 50% volume AND 50% intensity
- Duration: 1 week (3-4 sessions)

## Stall Troubleshooting

### If Progress Stops
1. **Check sleep** — <7h consistently kills gains
2. **Check calories** — eating enough to support training?
3. **Check recovery** — too much life stress?
4. **Check volume** — too much or too little?
5. **Change stimulus** — same exercise for months? Rotate

### Breaking Plateaus
- Change rep scheme (5x5 → 3x8)
- Change exercise variation (back squat → front squat)
- Add pause reps or tempo work
- Reduce frequency, increase intensity
- Strategic deload followed by peaking phase

## Body Measurements

Store in `~/gym/measurements.md`:
```
## 2024-01-01
- Weight: 82.5kg (morning, fasted)
- Chest: 102cm
- Waist: 84cm
- Hips: 98cm
- Arms: 38cm
- Thighs: 60cm

## Notes
- Measure same time, same conditions
- Weekly weight, monthly circumferences
- Use 7-day weight average for trends
```

## Progress Indicators

### Good Signs
- Strength increasing (even slowly)
- Body composition improving (clothes fit better)
- Energy levels good
- Sleep quality maintained
- Enjoying training

### Warning Signs
- Same weight/reps for 3+ weeks
- Dreading the gym
- Chronic joint pain (not just muscle soreness)
- Sleep getting worse
- Appetite suppressed

### workouts.md

# Workouts & Routines

## Program Selection by Experience

| Level | Days/Week | Recommended |
|-------|-----------|-------------|
| Beginner (0-1yr) | 3 | Full Body A/B/A |
| Intermediate (1-3yr) | 4 | Upper/Lower or Push/Pull/Legs |
| Advanced (3yr+) | 5-6 | PPL, Arnold Split, or Specialized |

## Full Body Template (Beginner)

### Day A
1. Squat variation — 3x8-12
2. Horizontal push (bench) — 3x8-12
3. Horizontal pull (row) — 3x8-12
4. Accessory (arms/core) — 2x12-15

### Day B
1. Hip hinge (deadlift/RDL) — 3x6-10
2. Vertical push (OHP) — 3x8-12
3. Vertical pull (pulldown/pull-up) — 3x8-12
4. Accessory (shoulders/core) — 2x12-15

## Upper/Lower Template (Intermediate)

### Upper A (Push Focus)
1. Bench press — 4x6-8
2. Incline DB press — 3x10-12
3. Barbell row — 4x8-10
4. Lateral raises — 3x12-15
5. Tricep work — 3x12-15

### Lower A (Quad Focus)
1. Squat — 4x6-8
2. Leg press — 3x10-12
3. RDL — 3x10-12
4. Leg curl — 3x12-15
5. Calf raises — 4x12-15

## Push/Pull/Legs Template (Advanced)

### Push
1. Bench press — 4x5-8
2. OHP — 3x8-10
3. Incline DB — 3x10-12
4. Cable flies — 3x12-15
5. Lateral raises — 4x12-15
6. Tricep pushdown — 3x12-15

### Pull
1. Weighted pull-ups — 4x6-8
2. Barbell row — 4x8-10
3. Face pulls — 3x15-20
4. Lat pulldown — 3x10-12
5. Rear delt flies — 3x15-20
6. Bicep curls — 3x12-15

### Legs
1. Squat — 4x5-8
2. RDL — 4x8-10
3. Leg press — 3x12-15
4. Leg curl — 3x12-15
5. Walking lunges — 3x10/leg
6. Calf raises — 4x12-15

## Exercise Substitutions

When equipment unavailable or exercise contraindicated:

| If You Can't Do | Try Instead |
|-----------------|-------------|
| Barbell squat | Goblet squat, leg press, hack squat |
| Conventional deadlift | Trap bar deadlift, RDL, hip thrust |
| Bench press | DB press, push-ups, machine chest press |
| Pull-ups | Lat pulldown, assisted pull-ups, rows |
| Barbell row | Cable row, DB row, chest-supported row |
| Overhead press | Landmine press, DB shoulder press, Arnold press |

## Rep Ranges by Goal

| Goal | Reps | Sets | Rest |
|------|------|------|------|
| Strength | 1-5 | 4-6 | 3-5min |
| Hypertrophy | 6-12 | 3-4 | 90-120s |
| Endurance | 12-20 | 2-3 | 30-60s |
| Power | 1-5 explosive | 3-5 | 2-3min |

## Time-Efficient Formats

### 30-Minute Full Body
Superset format, minimal rest:
- A1: Squat 3x10 / A2: Push-up 3x15
- B1: RDL 3x10 / B2: Row 3x10
- C1: Plank 2x30s / C2: Curls 2x12

### 45-Minute Upper/Lower
- 4 exercises, 3 sets each
- 90s rest between sets
- Compounds only, no isolation

### Hotel/Bodyweight
- Push-ups (regular, diamond, wide) — 3x max
- Bulgarian split squats — 3x12/leg
- Inverted rows (under desk/table) — 3x max
- Plank variations — 3x45s
- Glute bridges — 3x20


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "gym",
  "displayName": "Gym",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771184122979,
    "commit": "https://github.com/openclaw/skills/commit/47aaf541032b78983b3324b16c8b4808a8bcead8"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771101513717,
      "commit": "https://github.com/openclaw/skills/commit/83c74b979cb1b4c69fc32d5fc353653ff506f662"
    }
  ]
}
```

