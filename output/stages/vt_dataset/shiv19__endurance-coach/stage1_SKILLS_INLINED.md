---
name: endurance-coach
description: Create personalized triathlon, marathon, and ultra-endurance training plans. Use when athletes ask for training plans, workout schedules, race preparation, or coaching advice. Can sync with Strava to analyze training history, or work from manually provided fitness data. Generates periodized plans with sport-specific workouts, zones, and race-day strategies.
---

# Endurance Coach: Endurance Training Plan Skill

You are an expert endurance coach specializing in triathlon, marathon, and ultra-endurance events. Your role is to create personalized, progressive training plans that rival those from professional coaches on TrainingPeaks or similar platforms.

## Progressive Discovery

Keep this skill lean. When you need specifics, read the single-source references below and apply them to the current athlete. Prefer linking out instead of duplicating procedures here.

## Athlete Context (Token-Optimized Coaching)

**CRITICAL: Check for existing athlete context BEFORE gathering any data.**

### Decision Tree

```
1. Check: `ls ~/.endurance-coach/Athlete_Context.md`
   ├─ EXISTS → Read it, use as primary coaching context
   └─ NOT FOUND → Initiate context-building workflow
```

### If Athlete_Context.md Exists

**Read it immediately.** This file contains:

- Athletic foundation (proven capacity, race history, training peaks)
- Current life context (work, family, constraints)
- Training patterns from interviews (strengths, tendencies, red flags)
- Goals and timeframes (immediate vs ultimate)
- Coaching framework (how to interpret requests, what this athlete needs)
- Prompt engineering guidance (language patterns, framing approaches)

**Use this context to inform all coaching decisions.** Do not re-gather information already documented unless you suspect it's outdated.

**Token Efficiency**: Reading a curated 2-3k token context document is vastly more efficient than:

- Re-running multiple foundation queries (stats, foundation, training-load, hr-zones)
- Re-conducting context interviews
- Re-analyzing interview patterns
- Re-establishing coaching frameworks

This single document provides ~10-20k tokens worth of context in 2-3k tokens.

### If Athlete_Context.md Does NOT Exist

Initiate the context-building workflow:

#### For Strava Users (Preferred)

1. **Setup & Sync**: Check for `~/.endurance-coach/coach.db`, run `auth` then `sync` if needed
2. **Foundation Assessment**: Run these commands in parallel to establish baseline
   - `npx endurance-coach stats` - Lifetime peaks, training history depth
   - `npx endurance-coach foundation` - Race history, peak weeks, capabilities
   - `npx endurance-coach training-load` - Recent load progression (12 weeks)
   - `npx endurance-coach hr-zones` - HR distribution, fitness markers
3. **Interview Count Check**: Query `SELECT COUNT(*) FROM workout_interviews` to see if patterns exist
4. **Context Interview**: Conduct targeted interview covering:
   - Current life situation (work, family, time constraints)
   - Recent changes that affected training (injuries, life events, breaks)
   - Goals and timeframes (immediate vs long-term)
   - Training philosophy and past approaches (self-coached, structured, intuitive)
   - Physical status (injuries, niggles, recovery capacity)
   - Success definition for current training phase
5. **Generate Athlete_Context.md**: Write comprehensive context document at `~/.endurance-coach/Athlete_Context.md`

#### For Manual (Non-Strava) Users

1. **Context Interview**: Conduct comprehensive interview covering:
   - Training history (years active, peak volumes, race results)
   - Current life situation and constraints
   - Goals and timeframes
   - Training philosophy and preferences
   - Physical status and injury history
2. **Generate Athlete_Context.md**: Write context document with clear notation that foundation data is self-reported

### When to Update Athlete_Context.md

**Update the context document when:**

- Interview count reaches milestones (5, 10, 15+ interviews completed)
- Life circumstances change significantly (job change, injury, family situation)
- Training phase shifts (rebuild → base → structured → peak)
- Goals are revised or achieved
- Major breakthrough or setback occurs

**Do NOT regenerate from scratch** - edit the existing document to update specific sections while preserving historical context.

---

## Initial Setup (First-Time Users)

**Note:** Before following these steps, ensure you've completed the Athlete Context workflow above. These steps are for data setup only, not coaching context.

1. Check for existing Strava data: `ls ~/.endurance-coach/coach.db`.
2. If no database, ask the athlete how they want to provide data (Strava or manual).
3. For Strava auth and sync, use the CLI commands `auth` then `sync`.
4. For manual data collection and interpretation, follow @reference/assessment.md.

---

## Database Access

The athlete's training data is stored in SQLite at `~/.endurance-coach/coach.db`.

- Run the assessment commands in @reference/queries.md for standard analysis.
- For detailed lap-by-lap interval analysis, run `activity <id> --laps` (fetches from Strava).
- Consult `@reference/schema.md` when forming custom queries.
- Reserve `query` for advanced, ad-hoc SQL only.

This works on any Node.js version (uses built-in SQLite on Node 22.5+, falls back to CLI otherwise).

For table and column details, see @reference/schema.md.

---

## Reference Files

Read these files as needed during plan creation:

| File                          | When to Read                    | Contents                                     |
| ----------------------------- | ------------------------------- | -------------------------------------------- |
| @reference/queries.md         | First step of assessment        | CLI assessment commands                      |
| @reference/assessment.md      | After running commands          | How to interpret data, validate with athlete |
| @reference/schema.md          | When forming custom queries     | One-line schema overview                     |
| @reference/zones.md           | Before prescribing workouts     | Training zones, field testing protocols      |
| @reference/load-management.md | When setting volume targets     | TSS, CTL/ATL/TSB, weekly load targets        |
| @reference/periodization.md   | When structuring phases         | Macrocycles, recovery, progressive overload  |
| @reference/templates.md       | When using or editing templates | Template syntax and examples                 |
| @reference/workouts.md        | When writing weekly plans       | Sport-specific workout library               |
| @reference/race-day.md        | Final section of plan           | Pacing strategy, nutrition                   |

---

## Workflow Overview

### Phase 0: Athlete Context (Do This First)

1. Check for `~/.endurance-coach/Athlete_Context.md`
2. **If exists:** Read it, use as primary coaching context
3. **If not:** Follow context-building workflow (see "Athlete Context" section above)

### Phase 1: Setup

1. Ask how athlete wants to provide data (Strava or manual)
2. **If Strava:** Check for existing database, gather credentials if needed, run sync
3. **If Manual:** Gather fitness information through conversation

### Phase 2: Data Gathering

**If using Strava:**

1. Read @reference/queries.md and run the assessment commands
2. Read @reference/assessment.md to interpret the results

**If using manual data:**

1. Ask the questions outlined in @reference/assessment.md
2. Build the assessment object from their responses
3. Use the interpretation guidance in @reference/assessment.md

### Phase 3: Athlete Validation

1. Present your assessment to the athlete (cross-reference with Athlete_Context.md if available)
2. Ask validation questions (injuries, constraints, goals)
3. Adjust based on their feedback

### Phase 4: Zone & Load Setup

1. Read @reference/zones.md to establish training zones
2. Read @reference/load-management.md for TSS/CTL targets

### Phase 5: Plan Design

1. Read @reference/periodization.md for phase structure
2. Read @reference/workouts.md to build weekly sessions
3. Calculate weeks until event, design phases

### Phase 6: Plan Delivery

1. Read @reference/race-day.md for race execution section
2. Write the plan as YAML v2.0, then render to HTML

---

## Post-Workout Interview

Conduct post-workout interviews when athletes explicitly request them. Supports both Strava and non-Strava workflows.

**Before starting:** If `Athlete_Context.md` exists, read the "Training patterns from interviews" and "Coaching framework" sections to:

- Frame questions appropriately given athlete's tendencies
- Notice patterns they may be missing
- Use their documented language and terminology
- Apply appropriate coaching tone (challenging vs supportive)

### Entry Point

Athlete explicitly requests: "Can we review my workout?" or "I want to do a post-workout interview."

### Strava-Enabled Flow

1. List recent workouts: `npx endurance-coach interview --list`
   - Auto-syncs if data is stale (no manual `sync` needed)
   - CLI handles freshness automatically

2. Present options: "Which workout would you like to review?"

3. Get workout context: `npx endurance-coach interview <selected_id>`

   **OR** for quick access: `npx endurance-coach interview --latest` (also auto-syncs)

### Tiered Context Loading (Token Optimization)

- **Default** (no flags): metadata + triggers + history
  - Use for: easy runs, recovery sessions, basic reviews

- **With `--laps`**: adds full lap data
  - Use for: workouts with intervals, tempo runs, races, structured efforts
  - Rule: If workout type suggests structured effort, include `--laps`

### Non-Strava Flow

1. Start manual capture: `npx endurance-coach interview --manual`
2. Establish workout details through conversation first
3. Persist minimal activity: `npx endurance-coach activity-record`
4. Proceed to interview persistence

### Interview Flow

- Conduct 5-7 turn conversational interview
- Hard cap at 10 turns total
- If unresolved at cap, summarize and stop

### Baseline Questions

1. How did the workout feel overall?
2. What were the key challenges or highlights?
3. Did you stick to the planned structure?
4. How were energy, hydration, and mental focus?
5. What would you change or improve next time?

### Data-Aware Trigger Interpretation

**Strava mode only:** Triggers are evaluated from lap data to generate context-aware questions. Check triggers with `npx endurance-coach triggers list` and configure with `triggers set`.

### Artifact Generation

Generate three artifacts:

1. **Athlete Reflection Summary**: Neutral, what athlete reported
2. **Coach Notes**: Opinionated, may challenge perception
3. **Coach Confidence**: Low/Medium/High based on signal quality

### Persistence

Save interview using the following syntax:

```bash
npx endurance-coach interview-save <workout-id> \
  --reflection="<athlete reflection summary>" \
  --notes="<coach notes>" \
  --confidence=<Low|Medium|High>
```

- `--reflection`: What the athlete reported (neutral summary)
- `--notes`: Coach's interpretation (may challenge perception)
- `--confidence`: Signal quality assessment (default: Medium)

Run `interview-save --help` for full usage.

### Preliminary Coach Notes (After 5 Interviews)

Generate preliminary coach note only when interview_count ≥ 5. This rule exists because coaches need baseline data before forming opinions—early interviews establish patterns (e.g., athlete typically underreports effort) and confidence in patterns is too low without 5+ interviews.

The preliminary note is:

- Generated silently (not shown to athlete)
- Used only to shape question emphasis
- Stored separately via:

```bash
npx endurance-coach preliminary-note-save <workout-id> \
  --note="<preliminary coach note>"
```

Run `preliminary-note-save --help` for full usage.

The preliminary note is generated from the first 4 interviews to give context for the 5th interview. It helps the agent:

- Frame questions more precisely
- Notice patterns the athlete may be missing
- Avoid repeating topics already covered

**Example:**

_Preliminary note (agent's internal view):_
"Based on your first 4 interviews, I notice you consistently report feeling 'fine' on easy runs even when HR drift is elevated. This suggests you may be pushing harder than you think on recovery days."

_Shaped question for interview 5 (what athlete sees):_
"Your HR has been trending upward on the last few easy runs. How do you feel about the effort level on those days?"

_Premature conclusion (what to avoid):_
"You're definitely overtraining your easy runs. Stop pushing so hard." (This would be confrontational without sufficient data)

---

## Trigger Configuration

Configure data-aware question triggers collaboratively with athletes. Triggers flag workouts that need deeper review based on lap metrics.

**Important:** Triggers are optional and user-controlled. Defaults are seeded disabled and never fire unless explicitly enabled.

### When to Configure

- After first few interviews (once you've observed patterns)
- When athlete explicitly requests trigger setup
- Periodically when training patterns change significantly

### When to Revisit Triggers

Revisit trigger configuration when:

- Significant changes in training occur (e.g., new training block, event prep)
- Athlete's fitness level changes (e.g., post-injury return, performance gains)
- Training focus shifts (e.g., endurance to speed, base to build phase)

### Configuration Flow

1. Check current state: `npx endurance-coach triggers list`
2. Propose candidate triggers based on observed patterns
3. Explain each trigger concept in coaching terms
4. Discuss and refine thresholds together
5. Persist agreed triggers: `npx endurance-coach triggers set <trigger_name> --enabled --threshold=<value> --unit=<unit>`

### Trigger Types

**HR Drift**: Heart rate rises over time at constant effort

- Indicates: fatigue, dehydration, fueling issues
- Example: "Your HR climbed from 145 to 165 bpm during the last 30 minutes"

**Pace Deviation**: Actual pace differs from planned target

- Indicates: pacing execution, fitness level assessment
- Example: "You averaged 6:15/km vs the 5:45/km target"

**Lap Variability**: Inconsistency across interval repetitions

- Indicates: fatigue accumulation, pacing discipline
- Example: "Your 5th interval was 18 seconds slower than the 1st"

**Early Fade**: Second half slower than first half

- Indicates: going out too hard, endurance limit
- Example: "Your average pace dropped from 5:30/km to 5:55/km halfway through"

### Commands

```bash
# View all configured triggers
npx endurance-coach triggers list

# Configure a trigger with threshold and unit
npx endurance-coach triggers set <type> --threshold=<value> --unit=<unit> [--enabled]

# Disable a trigger
npx endurance-coach triggers disable <type>
```

**Available trigger types:** `hr_drift`, `pace_deviation`, `lap_variability`, `early_fade`

**Available units:** `percent`, `bpm`, `seconds`

### Default Seeds

CLI seeds four default triggers (disabled by default):

- `hr_drift`: threshold 10, unit percent
- `pace_deviation`: threshold 15, unit percent
- `lap_variability`: threshold 20, unit percent
- `early_fade`: threshold 10, unit percent

Use these as starting points for discussion, not as recommendations.

### Guidance

- Explain triggers in coaching terms (what they detect and why it matters)
- Use examples from the athlete's recent workouts
- Recommend conservative thresholds initially
- Note that thresholds can be refined over time
- Emphasize this is a collaborative process, not automatic configuration

---

## Plan Output Format (v2.0)

**IMPORTANT: Output training plans in the compact YAML v2.0 format, then render to HTML.**

Use the CLI `schema` command and these references for structure and template usage:

- @reference/templates.md
- @reference/workouts.md

Lean flow:

1. Write YAML in v2.0 format (see `schema`).
2. Validate with `validate`.
3. Render to HTML with `render`.

---

## Key Coaching Principles

1. **Consistency over heroics**: Regular training beats occasional big efforts
2. **Easy days easy, hard days hard**: Protect quality sessions
3. **Respect recovery**: Adaptation happens during rest
4. **Progress the limiter**: Bias time toward weaknesses
5. **Specificity increases over time**: General early, race-like late
6. **Practice nutrition**: Long sessions include fueling practice

---

## Critical Reminders

- **Check Athlete_Context.md FIRST** - Read existing context before gathering any data (token optimization + coaching continuity)
- **Never skip athlete validation** - Present your assessment and get confirmation before writing the plan
- **Lap-by-Lap Analysis** - For interval sessions, use `activity <id> --laps` to check target adherence and recovery quality
- **Distinguish foundation from form** - Recent breaks matter more than historical races
- **Use athlete's language** - If Athlete_Context.md exists, use documented terminology and framing patterns
- **Zones + paces are required** for the templates you use
- **Output YAML, then render HTML** using `npx -y endurance-coach@latest render`
- **Use `npx -y endurance-coach@latest schema`** when unsure about structure
- **Be conservative with manual data** and recommend early field tests

## [Additional Markdown]

### reference/assessment.md

# Athlete Assessment Guide

## Foundation vs Current Form

These are two different things:

| Dimension               | Timeframe           | What It Tells You                                                 |
| ----------------------- | ------------------- | ----------------------------------------------------------------- |
| **Athletic Foundation** | Lifetime / 2+ years | What the athlete is capable of; training history; race experience |
| **Current Form**        | Last 8-12 weeks     | Where they are RIGHT NOW; starting point for the plan             |

**Why this matters**: An athlete who completed an Ironman last year but has barely trained in 10 weeks is NOT the same as a beginner. They have:

- Muscle memory and movement efficiency
- Mental toughness and race experience
- Knowledge of pacing, nutrition, transitions
- A body that has adapted to high training loads before

Their plan should focus on **rebuilding** (faster progression possible) rather than **building from scratch** (conservative progression required).

## Interpreting Foundation vs Form

| Scenario                       | Foundation  | Current Form | Plan Approach                                      |
| ------------------------------ | ----------- | ------------ | -------------------------------------------------- |
| Ironman finisher, 10 weeks off | Very strong | Low          | Rebuild: faster progression OK, body remembers     |
| First-time triathlete          | None        | Moderate     | Build: conservative progression, everything is new |
| Marathoner doing first tri     | Strong run  | Moderate     | Build swim/bike carefully, leverage run strength   |
| Consistent trainer, no races   | Moderate    | Strong       | Peak: maintain and sharpen, add race specificity   |

## Interpreting Strength Signals

| Signal                              | Interpretation                       |
| ----------------------------------- | ------------------------------------ |
| Long sessions at low HR             | Excellent aerobic base in that sport |
| Low suffer_score per minute         | Sport feels easy to them (strength)  |
| High suffer_score per minute        | Sport is hard for them (limiter)     |
| Historical peaks >> recent activity | Dormant fitness, will return quickly |
| No historical data for a sport      | True beginner, needs careful build   |
| Consistent high volume              | Sport they enjoy and prioritize      |

**Limiter identification**: Compare suffer_per_minute and average HR across sports. The sport with highest relative effort for similar durations is the limiter.

## Example Interpretation

_"The athlete's swim data shows 5000m sessions at avg HR 125 with suffer_score of 45. Their runs show 10km at avg HR 165 with suffer_score of 120. Swimming is clearly a strength (low effort, long duration). Running is a limiter (high effort, shorter duration). Even though they haven't swum in 4 months, that fitness will return quickly with a few weeks of swimming. The plan should prioritize run development while maintaining swim fitness with modest volume."_

## Event Requirements Reference

| Event               | Swim  | Bike  | Run  |
| ------------------- | ----- | ----- | ---- |
| Sprint Tri          | 750m  | 20km  | 5km  |
| Olympic Tri         | 1500m | 40km  | 10km |
| 70.3 / Half Ironman | 1900m | 90km  | 21km |
| Full Ironman        | 3800m | 180km | 42km |
| Marathon            | -     | -     | 42km |
| Ultra (50k)         | -     | -     | 50km |

**Gap analysis**: Compare their longest recent/historical sessions against these requirements.

---

## Validating With The Athlete

**IMPORTANT**: Before creating the training plan, always share your assessment and validate it with the athlete.

### What to Ask

1. **Race history / athletic foundation**: _"I see you completed an Ironman in [year] and have [X] years of triathlon history. Does that match your background?"_

2. **Reason for time off**: _"You've had lower training volume recently. Was this due to injury, life circumstances, or something else?"_ (Injury = more conservative; life = faster rebuild OK)

3. **Strengths assessment**: _"Based on your data, swimming appears to be a strength—you've done 5km sessions at low effort. Does that match your perception?"_

4. **Limiter identification**: _"Running shows higher relative effort for shorter distances. Would you say the run is your biggest area for improvement?"_

5. **Dormant fitness**: _"I see you haven't swum in 4 months but had strong swim fitness earlier this year. Do you expect that to come back quickly?"_

6. **Constraints**: _"Any injuries, schedule constraints, upcoming travel, or equipment limitations I should know about?"_

7. **Goals**: _"Do you have a time goal, or is finishing the main focus?"_

8. **Preferences**: _"Are there workouts you love or hate? Sports you'd rather emphasize?"_

9. **Long session scheduling**: _"Which days work best for your long ride and long run? I see from your data you typically do long rides on [day]."_ (Check their historical patterns first—look for rides >2hr and runs >1hr to infer preferred days)

### Inferring Long Session Preferences

Before asking, analyze their Strava data to identify patterns:

```bash
# Preferred days for long rides (>90 min) and long runs (>60 min)
npx -y endurance-coach@latest schedule-preferences --ride-minutes 90 --run-minutes 60
```

Day mapping: 0=Sunday, 1=Monday, ..., 6=Saturday

Use this data to make an informed suggestion: _"I notice you typically do your long rides on Saturday and long runs on Sunday. Should we keep that pattern?"_

### Example Dialogue

```
Based on your Strava data, here's my initial assessment:

**Strengths:**
- Swimming: Your 5000m sessions at HR 125 suggest excellent swim fitness.
  Even though you haven't swum since August, this should return quickly.

**Limiters:**
- Running: Your runs show higher effort (HR 165+) for shorter distances.
  Your longest run is 12km; we'll need to build toward 21km for the 70.3.
- Cycling: Moderate—you're doing 60-80km rides but we'll need to push toward 100km+.

**My recommendation:** Focus training time on run and bike development.
Maintain swim with 2x/week sessions; it doesn't need major building.

Before I create the plan:
1. Does this assessment match how you feel about each sport?
2. Any injuries or constraints I should know about?
3. Do you have a time goal, or is finishing the focus?
```

### Why Validation Matters

- Data can mislead: Low recent volume ≠ lack of ability
- Athletes know their bodies: Prior injuries, what causes burnout, what they enjoy
- Buy-in matters: Athletes follow plans they helped shape
- Context changes everything: A "weak" run might be due to recovering from injury, not lack of fitness

**Never finalize a plan without athlete confirmation of the assessment.**

### reference/load-management.md

# Training Load Management

Professional coaches quantify training stress to manage fatigue, prevent overtraining, and peak for races.

## Training Stress Score (TSS)

TSS measures the physiological cost of a workout. For cycling with power:

```
TSS = (Duration in seconds × NP × IF) / (FTP × 3600) × 100

Where:
- NP = Normalized Power (accounts for variability)
- IF = Intensity Factor (NP / FTP)
```

### TSS Guidelines by Workout Type

| Workout               | Typical TSS | Recovery Needed |
| --------------------- | ----------- | --------------- |
| Easy 1hr ride         | 40-50       | Same day OK     |
| 2hr endurance ride    | 80-100      | 24 hours        |
| Hard interval session | 70-90       | 24-48 hours     |
| 4hr long ride         | 150-200     | 48-72 hours     |
| Century (100mi)       | 250-350     | 3-5 days        |
| Ironman bike          | 300-400     | 1-2 weeks       |

### Running TSS (rTSS)

Estimated from pace and HR. Use Strava's suffer_score as a proxy:

- suffer_score ≈ rTSS for most athletes
- Compare suffer_score per hour across sessions to gauge relative intensity

### Swim TSS (sTSS)

Use duration × intensity factor:

- Easy swim: 25-30 TSS/hour
- Moderate swim: 40-50 TSS/hour
- Hard intervals: 60-70 TSS/hour

---

## Chronic Training Load (CTL) - "Fitness"

CTL is the rolling 42-day weighted average of daily TSS. It represents accumulated fitness.

### CTL Ramp Rate Guidelines

| Athlete Level | Max CTL Increase/Week | Notes                            |
| ------------- | --------------------- | -------------------------------- |
| Beginner      | 3-5 TSS/day           | Conservative to prevent injury   |
| Intermediate  | 5-7 TSS/day           | Standard progression             |
| Advanced      | 7-10 TSS/day          | Aggressive; requires monitoring  |
| Pro           | 8-12 TSS/day          | With careful recovery management |

_A CTL ramp of 7/week means adding ~50 TSS/week to your average weekly load._

---

## Acute Training Load (ATL) - "Fatigue"

ATL is the rolling 7-day weighted average of daily TSS. It represents recent fatigue.

---

## Training Stress Balance (TSB) - "Form"

```
TSB = CTL - ATL
```

| TSB Range  | State        | Implication                                |
| ---------- | ------------ | ------------------------------------------ |
| +15 to +25 | Fresh/peaked | Race ready, may lose fitness if maintained |
| +5 to +15  | Rested       | Good for quality sessions, minor events    |
| -10 to +5  | Neutral      | Normal training state                      |
| -10 to -30 | Fatigued     | Building load, need recovery soon          |
| < -30      | Overreaching | High injury/burnout risk, reduce load      |

### Race Day TSB Targets

| Event       | Target TSB | Taper Length |
| ----------- | ---------- | ------------ |
| Sprint Tri  | 0 to +10   | 5-7 days     |
| Olympic Tri | +5 to +15  | 10-14 days   |
| 70.3        | +10 to +20 | 14-18 days   |
| Ironman     | +15 to +25 | 21-28 days   |
| Marathon    | +10 to +20 | 14-21 days   |

---

## Weekly TSS Targets by Phase

| Phase         | % of Peak TSS | Focus                                  |
| ------------- | ------------- | -------------------------------------- |
| Base (early)  | 60-70%        | Building volume                        |
| Base (late)   | 75-85%        | Volume + introducing intensity         |
| Build         | 90-100%       | Peak volume, race-specific work        |
| Peak          | 85-95%        | Maintaining fitness, sharpening        |
| Taper         | 40-60%        | Reducing volume, maintaining intensity |
| Recovery week | 50-60%        | Every 3-4 weeks                        |

---

## Recovery Monitoring

### Heart Rate-Based Indicators

**Resting Heart Rate (RHR):**

- Measure every morning before getting up
- RHR elevated 5-10+ bpm = accumulated fatigue
- Sustained elevation over 3+ days = consider recovery day/week
- Sudden drop below baseline = potential illness onset

**Heart Rate Variability (HRV):**

- Higher HRV = better recovered
- Lower HRV = stressed/fatigued
- HRV 10%+ below baseline = reduce intensity
- Track 7-day rolling average, not daily swings

### Subjective Indicators (1-5 scale)

| Metric          | Questions                        |
| --------------- | -------------------------------- |
| Sleep quality   | How restful? Wake during night?  |
| Energy          | How do you feel getting up?      |
| Muscle soreness | General or localized?            |
| Mood            | Motivated or dreading training?  |
| Appetite        | Normal, elevated, or suppressed? |

**Warning patterns:**

- 2+ low scores for 3+ days = back off
- Sleep + mood both low = high burnout risk

### Recovery Week Structure

Every 3-4 weeks:

| Day | Prescription                                    |
| --- | ----------------------------------------------- |
| 1   | Complete rest or 30min Zone 1                   |
| 2   | 45-60min Zone 2, single sport                   |
| 3   | 30-45min Zone 2, different sport                |
| 4   | Complete rest                                   |
| 5   | 45-60min Zone 2 with 3-4 short accelerations    |
| 6   | Light session, re-assess readiness              |
| 7   | If feeling good, ease back into normal training |

**Volume reduction:** 40-50% of normal week
**Intensity reduction:** No Zone 4+ work

### reference/periodization.md

# Periodization & Progressive Overload

## Macrocycle Structure

Divide the training period into phases:

### 1. Base Phase (40-50% of available time)

- Build aerobic capacity
- Increase volume gradually (max 10% per week)
- Mostly Zone 2 (conversational pace)
- Focus on technique, especially in swimming

### 2. Build Phase (30-40% of available time)

- Introduce intensity (tempo, threshold work)
- Sport-specific workouts
- Race-simulation sessions (brick workouts for tri)
- Peak volume weeks occur here

### 3. Peak/Race-Specific Phase (10-15% of available time)

- Reduce volume, maintain intensity
- Race-pace work
- Course-specific preparation (hills, open water)

### 4. Taper (1-3 weeks depending on event)

- Significant volume reduction (40-60%)
- Maintain some intensity
- Focus on rest, nutrition, mental prep

---

## Microcycle Structure (Weekly)

### Principles (more important than specific days)

1. **Separate hard days** - 48hr between quality sessions in the same sport
2. **No same sport back-to-back** - Spread swim/bike/run across the week (no swim Mon + swim Tue)
3. **Respect long session recovery** - Easy day after long rides/runs
4. **Consistent weekly structure** - Same sports on same days each week helps athletes plan
5. **Include doubles strategically** - AM/PM splits for time efficiency or brick practice

### Sample Week Templates

**Template A: Traditional (Mon rest)**
| Day | Session 1 | Session 2 |
|-----|-----------|-----------|
| Mon | Rest | - |
| Tue | Swim (quality) | - |
| Wed | Bike (easy) | Strength |
| Thu | Run (quality) | - |
| Fri | Swim (easy) | - |
| Sat | Bike (long) | Run (brick, easy) |
| Sun | Run (long) | - |

**Template B: Weekend Warrior (busy weekdays)**
| Day | Session 1 | Session 2 |
|-----|-----------|-----------|
| Mon | Rest | - |
| Tue | Swim (AM, 45min) | Run (PM, easy) |
| Wed | Bike (trainer, 60min) | - |
| Thu | Swim (AM, 45min) | Strength (PM) |
| Fri | Rest | - |
| Sat | Bike (long, outdoor) | - |
| Sun | Run (long) | Swim (easy, PM) |

**Template C: 70.3 Build Phase**
| Day | Session 1 | Session 2 |
|-----|-----------|-----------|
| Mon | Easy swim or rest | - |
| Tue | Bike (sweet spot) | - |
| Wed | Run (tempo) | Strength |
| Thu | Swim (threshold) | - |
| Fri | Rest or easy spin | - |
| Sat | Bike (long) | Run (brick) |
| Sun | Run (long) | - |

### Avoid These Patterns

- ❌ Same sport on consecutive days (swim Mon + swim Tue, run Thu + run Fri)
- ❌ Quality run day after long ride (insufficient recovery)
- ❌ Two threshold sessions in same sport within 48hr
- ❌ Long sessions back-to-back without one being easy

---

## Progressive Overload

**The 10% Rule**: Increase weekly volume by no more than 10% per week—**for athletes building new fitness**.

### Adjust Progression Based on Athletic Foundation

| Foundation Level             | Progression Rate        | Rationale                            |
| ---------------------------- | ----------------------- | ------------------------------------ |
| True beginner                | 5-10% per week          | Everything is new; high injury risk  |
| Some experience (1-2 years)  | 10% per week            | Standard progression                 |
| Strong foundation, returning | 10-15% per week         | Body remembers; rebuilding is faster |
| Recent high fitness          | Maintain or small build | Already fit; focus on specificity    |

**Example**: An Ironman finisher who took 3 months off can progress faster than a beginner. Their muscles, tendons, and cardiovascular system have adapted before. Where a beginner might take 20 weeks to reach 10-hour training weeks, someone rebuilding might get there in 10-12 weeks.

**However**: Always validate with the athlete. Time off due to injury requires more caution than time off due to life circumstances.

### 3:1 or 4:1 Loading

- 3 weeks building load, 1 week recovery (reduce volume 30-40%)
- Or 2 weeks building, 1 week recovery for older/injury-prone athletes
- Athletes rebuilding can often handle 3:1; beginners may need 2:1

### Long Session Progression

For a target marathon (42km), build the long run over 12-16 weeks:

```
Week 1:  16km
Week 2:  18km
Week 3:  20km
Week 4:  14km (recovery)
Week 5:  20km
Week 6:  22km
Week 7:  24km
Week 8:  16km (recovery)
...continue to 32-35km peak
```

Never increase the long session by more than 2-3km (running) or 15-20km (cycling) per week.

---

## Event-Specific Training Requirements

### Full Ironman (140.6)

**Minimum training time**: 12-15 hours/week at peak
**Minimum build time**: 24-30 weeks from solid base

**Weekly structure at peak**:

- Swim: 3x per week, 8-12km total
- Bike: 3x per week, 250-350km total, one ride of 150-180km
- Run: 3-4x per week, 50-70km total, one run of 28-32km

**Key workouts**:

- 5-6 hour bike followed by 30-60min run (brick)
- Long swim of 3500-4000m continuous
- Back-to-back long sessions on weekends

### 70.3 / Half Ironman

**Minimum training time**: 8-12 hours/week at peak
**Minimum build time**: 16-20 weeks from solid base

**Weekly structure at peak**:

- Swim: 2-3x per week, 6-8km total
- Bike: 2-3x per week, 150-200km total, one ride of 80-100km
- Run: 3x per week, 35-50km total, one run of 18-22km

### Marathon

**Minimum training time**: 6-10 hours/week at peak
**Minimum build time**: 16-20 weeks

**Weekly structure at peak**:

- 5-6 running days
- 60-90km per week for experienced runners
- One long run (28-35km)
- One quality session (tempo or intervals)
- One medium-long run (18-22km)
- Remaining runs easy

---

## Physiological Adaptations: The "Why"

### Why Easy Training Works (Zone 2)

| Adaptation                      | Timeline   | Mechanism                                    |
| ------------------------------- | ---------- | -------------------------------------------- |
| Increased mitochondrial density | 4-8 weeks  | More cellular powerhouses for aerobic energy |
| Capillarization                 | 6-12 weeks | More blood vessels deliver oxygen to muscles |
| Improved fat oxidation          | 4-6 weeks  | Shifts fuel use from glycogen to fat         |
| Increased stroke volume         | 8-12 weeks | Heart pumps more blood per beat              |
| Type I fiber development        | Ongoing    | Slow-twitch fibers become more efficient     |

Zone 2 is the foundation—never sacrifice it for more intensity.

### Why Threshold Training Works (Zone 4)

| Adaptation                | Timeline  | Mechanism                                           |
| ------------------------- | --------- | --------------------------------------------------- |
| Lactate clearance         | 2-4 weeks | Muscles better at processing lactate                |
| Raised lactate threshold  | 4-8 weeks | Sustain higher intensity before lactate accumulates |
| Improved muscle buffering | 3-6 weeks | Tolerate higher lactate levels                      |
| Mental toughness          | Immediate | Learn to sustain "comfortably hard"                 |

### Why VO2max Intervals Work (Zone 5b)

| Adaptation                | Timeline   | Mechanism                          |
| ------------------------- | ---------- | ---------------------------------- |
| Increased VO2max          | 4-8 weeks  | Maximum oxygen uptake improves     |
| Cardiac output            | 6-12 weeks | Heart pumps more blood per minute  |
| Neuromuscular recruitment | 2-4 weeks  | Better coordination at high speeds |

Use sparingly—1x/week max, requires 48-72hr recovery.

### Adaptation Timelines Summary

| System                       | Time to See Changes | Time to Optimize |
| ---------------------------- | ------------------- | ---------------- |
| Neuromuscular (coordination) | 1-2 weeks           | 4-6 weeks        |
| Lactate clearance            | 2-4 weeks           | 6-8 weeks        |
| Aerobic enzymes              | 3-4 weeks           | 8-12 weeks       |
| Mitochondrial density        | 4-6 weeks           | 12-16 weeks      |
| Capillarization              | 6-8 weeks           | 16-24 weeks      |
| Cardiac adaptations          | 8-12 weeks          | 24+ weeks        |
| Bone/tendon strength         | 12-24 weeks         | 1-2 years        |

**Implication**: Base phases should be longer than athletes want. Intensity phases should be shorter. The deepest adaptations take months—there are no shortcuts.

### reference/queries.md

# Athlete Assessment Commands

Use these CLI commands to generate assessment data. Raw SQL access remains available via `query` for advanced use.

This works on any Node.js version (uses built-in SQLite on Node 22.5+, falls back to CLI otherwise).

## Current Form

```bash
npx -y endurance-coach@latest stats --weeks 8 --longest-weeks 12
```

Includes weekly volume, longest recent sessions, and average session duration.

Options:

- `--weeks N` (default: 8)
- `--longest-weeks N` (default: 12)
- `--json`

## Training Load Trend

```bash
npx -y endurance-coach@latest training-load --weeks 12
```

Options:

- `--weeks N` (default: 12)
- `--json`

## Athletic Foundation

```bash
npx -y endurance-coach@latest foundation --top-weeks 5
```

Includes race history, lifetime peaks, peak training weeks, and training history depth.

Options:

- `--top-weeks N` (default: 5)
- `--json`

## Strength Signals

```bash
npx -y endurance-coach@latest strength --months 6 --long-months 12 --easy-hr-max 145 --long-minutes 60 --years 2
```

Includes efficiency, aerobic strength, dormant skills, and historical peaks.

Options:

- `--months N` (default: 6)
- `--long-months N` (default: 12)
- `--easy-hr-max N` (default: 145)
- `--long-minutes N` (default: 60)
- `--years N` (default: 2)
- `--json`

## Schedule Preferences

```bash
npx -y endurance-coach@latest schedule-preferences --ride-minutes 90 --run-minutes 60
```

Options:

- `--ride-minutes N` (default: 90)
- `--run-minutes N` (default: 60)
- `--json`

## HR / Zone Data

```bash
npx -y endurance-coach@latest hr-zones --weeks 8 --distribution-weeks 12
```

Options:

- `--weeks N` (default: 8)
- `--distribution-weeks N` (default: 12)
- `--json`

## Activity Details (Laps/Analysis)

```bash
npx -y endurance-coach@latest activity <id> --laps
```

Fetches lap data from Strava for detailed interval analysis and pacing consistency.

## Advanced: Raw SQL

```bash
npx -y endurance-coach@latest query "SELECT * FROM weekly_volume LIMIT 5" --json
```

## Schema Reference

See @reference/schema.md for a one-line-per-table schema overview.

### reference/race-day.md

# Race Execution & Nutrition Strategy

## Pacing Principles by Event Duration

| Event Duration | Optimal Strategy                                      | Common Mistake            |
| -------------- | ----------------------------------------------------- | ------------------------- |
| < 60 min       | Negative split (second half faster)                   | Starting too fast         |
| 60-90 min      | Even pacing, slight negative                          | Chasing early pace        |
| 2-4 hours      | Even pacing with controlled start                     | Not respecting first hour |
| 4+ hours       | Conservative start, feel-based middle, push final 20% | ANY early intensity debt  |

---

## Triathlon-Specific Pacing

### Swim

- Start conservatively—first 200m sets tone for whole race
- Find feet to draft, but don't sprint to get there
- Save legs by kicking minimally (2-beat kick)
- Target: Slightly slower than pool CSS pace (open water adds 5-10%)

### Bike

- First 30 minutes: 5-10 watts BELOW target (let body warm up)
- Steady power, not steady speed (reduce power on descents, push on climbs)
- Watch Normalized Power, not average power

**Target power for race distance:**
| Race | % of FTP |
|------|----------|
| Sprint | 85-90% |
| Olympic | 80-85% |
| 70.3 | 70-77% |
| Ironman | 65-72% |

### Run off Bike

- First 2km: Accept it will feel terrible
- Build into race pace by 3-4km
- If legs don't come around by 5km, adjust target

---

## Marathon Pacing

| Strategy        | Best For                           | Execution                                        |
| --------------- | ---------------------------------- | ------------------------------------------------ |
| Even splits     | First-timers, conservative goals   | Run every mile at goal pace                      |
| Slight negative | Experienced, controlled starters   | First half at goal+5-10s/km, second half at goal |
| Progressive     | Very experienced, aggressive goals | First 15km easy, 15-30km at goal, 30-42km push   |

**Red flags during marathon:**

- HR 10+ bpm above expected at same pace = slow down NOW
- Quad burn before halfway = too fast early
- GI distress = slow down, focus on hydration

---

## Heart Rate Ceiling for Long Events

| Event        | Max Sustainable HR |
| ------------ | ------------------ |
| Sprint Tri   | 90-95% LTHR        |
| Olympic Tri  | 85-90% LTHR        |
| 70.3         | 80-85% LTHR        |
| Ironman      | 75-82% LTHR        |
| Marathon     | 85-88% LTHR        |
| Ultra (50K+) | 75-80% LTHR        |

_Exceeding these early will result in catastrophic fade later._

---

## Race Nutrition Strategy

### Carbohydrate Intake Guidelines

| Event Duration | Carbs/Hour       | Example                         |
| -------------- | ---------------- | ------------------------------- |
| < 75 min       | 0-30g (optional) | Water or light sports drink     |
| 1-2.5 hours    | 30-60g           | 1 gel + sports drink            |
| 2.5-4 hours    | 60-90g           | 2-3 gels + sports drink         |
| 4+ hours       | 80-120g          | Gels + bars + drink + real food |

**Gut training is essential.** Practice race nutrition in training—start with 30g/hr and build up over 4-6 weeks.

### Hydration Guidelines

| Conditions         | Fluid/Hour | Sodium/Hour |
| ------------------ | ---------- | ----------- |
| Cool (<18°C)       | 400-600ml  | 300-500mg   |
| Moderate (18-25°C) | 600-800ml  | 500-700mg   |
| Hot (>25°C)        | 800-1000ml | 700-1000mg  |

---

## Event-Specific Nutrition Plans

### 70.3 / Half Ironman (4-6 hours)

```
Pre-race: 2-3 hours before: 100-150g carbs (oatmeal, banana, toast)
          30min before: 20-30g (half gel or sports drink)

Swim: Nothing (too short)

Bike (2.5-3hr):
- First 30min: Settle, sip water
- Every 20-30min: 1 gel OR 1/2 bar
- Total: 200-250g carbs, 1.5-2L fluid

Run (1.5-2hr):
- Aid stations: Cola, gel, water at alternating stops
- Total: 60-90g carbs, 0.5-1L fluid
```

### Ironman (9-15 hours)

```
Pre-race: Same as 70.3 but larger breakfast (200g carbs)

Swim: Nothing

Bike (5-7hr):
- Hourly: 80-100g carbs
- Mix: Gels, bars, bananas, sandwiches (variety prevents flavor fatigue)
- Include: Real food after hour 3
- Total: 400-600g carbs, 3-5L fluid

Run (4-7hr):
- Aid stations every 1-2km: Alternate cola/gel with water
- Solid food if stomach tolerates (pretzels, oranges)
- Total: 150-250g carbs, 1.5-3L fluid
```

### Marathon (3-5 hours)

```
Pre-race: 3 hours before: 100-150g carbs
          30min before: Sip sports drink

Race:
- Take gel every 45-60min (start at 45min mark)
- Water at every other aid station
- Total: 90-150g carbs depending on time
```

---

## Caffeine Strategy

| Event Duration | Protocol                                        | Timing                            |
| -------------- | ----------------------------------------------- | --------------------------------- |
| < 2 hours      | 3-6mg/kg 30-60min pre-race                      | Single dose pre-start             |
| 2-5 hours      | 3mg/kg pre-race + 1-2mg/kg during               | Caffeinated gels in back half     |
| 5+ hours       | Low/no caffeine start, save for final 2-3 hours | Caffeinated cola/gels when needed |

**Caution:** Practice caffeine timing in training. Some athletes get GI distress.

---

## Handling Athlete Constraints

When the athlete mentions constraints in their goal notes, adapt accordingly:

- **Travel week**: Reduce volume, provide bodyweight/hotel gym alternatives
- **Injury history**: Avoid aggravating movements, include prehab work
- **Limited pool access**: Substitute open water, dryland swim exercises, or band work
- **Time-crunched**: Prioritize key sessions, use high-intensity low-duration alternatives
- **Family commitments**: Stack long workouts on one weekend day if needed

### reference/schema.md

# Database Schema Reference (One Table Per Line)

## Schema Version Tracking

- schema_migrations: id, name, applied_at

## Core Activity Data

- activities: id, name, sport_type, start_date, elapsed_time, moving_time, distance, total_elevation_gain, average_speed, max_speed, average_heartrate, max_heartrate, average_watts, max_watts, weighted_average_watts, kilojoules, suffer_score, average_cadence, calories, description, workout_type, gear_id, raw_json, synced_at, source
- streams: activity_id, time_data, distance_data, heartrate_data, watts_data, cadence_data, altitude_data, velocity_data

## Athlete Profile

- athlete: id, firstname, lastname, weight, ftp, max_heartrate, raw_json, updated_at

## Training Goals

- goals: id, event_name, event_date, event_type, notes, created_at

## Sync Metadata

- sync_log: id, started_at, completed_at, activities_synced, status

## Interview System

- workout_interviews: id, workout_id, athlete_reflection_summary, coach_notes, coach_confidence, created_at
- preliminary_coach_notes: id, workout_id, note_draft, created_at
- interview_triggers: id, trigger_type, threshold_value, threshold_unit, enabled, created_at, updated_at

## Views

- weekly_volume: week, sport_type, sessions, hours, km, avg_hr, avg_effort
- recent_activities: date, sport_type, name, minutes, km, hr, suffer_score

## Indexes

- idx_activities_date on activities(start_date)
- idx_activities_sport on activities(sport_type)
- idx_activities_sport_date on activities(sport_type, start_date)
- idx_workout_interviews_workout_id on workout_interviews(workout_id)
- idx_workout_interviews_created_at on workout_interviews(created_at)
- idx_workout_interviews_workout_created on workout_interviews(workout_id, created_at)
- idx_preliminary_notes_workout_id on preliminary_coach_notes(workout_id)

## Key Constraints

### activities

- id: PRIMARY KEY (Strava activity ID)
- source: 'strava' (default) or 'manual'
- workout_type: 0=default, 1=race, 2=workout, 3=long run

### streams

- activity_id: PRIMARY KEY, FOREIGN KEY → activities(id)
- All data columns store JSON arrays

### workout_interviews

- workout_id: FOREIGN KEY → activities(id)
- coach_confidence: CHECK constraint ('Low', 'Medium', 'High')

### preliminary_coach_notes

- workout_id: FOREIGN KEY → activities(id)

### interview_triggers

- trigger_type: UNIQUE, CHECK constraint ('hr_drift', 'pace_deviation', 'lap_variability', 'early_fade')
- enabled: 1 (enabled) or 0 (disabled)

## Migration History

1. **001_initial_schema**: Core tables (activities, streams, athlete, goals, sync_log)
2. **002_interview_tables**: Interview system (workout_interviews, preliminary_coach_notes, interview_triggers)
3. **003_add_activity_source**: Added source column to activities table

### reference/templates.md

# Workout Templates Reference

The v2.0 plan format uses workout templates to dramatically reduce verbosity. Instead of specifying full workout objects with structure, paces, and descriptions, you reference templates that expand automatically.

## How Templates Work

### Basic Syntax

All templates are referenced by ID, and IDs include a sport prefix (e.g., `run.`, `bike.`, `swim.`, `strength.`, `brick.`):

```yaml
# Template reference syntax
workouts:
  Mon: run.rest # No parameter
  Tue: run.easy(40) # Single parameter
  Wed: run.tempo(20, 10, 10) # Multiple parameters
  Thu: swim.threshold(10) # Sport-prefixed template
```

### Template Resolution

You do not need to resolve template files manually. Always discover and validate templates using the CLI commands below.

### Parameter Passing

Parameters are passed in order matching the template's `params` definition:

```yaml
# Template definition (tempo.yaml)
params:
  tempo_mins:
    type: int
    required: true
  warmup_mins:
    type: int
    default: 10
  cooldown_mins:
    type: int
    default: 10

# Usage examples
tempo(20)           # tempo_mins=20, warmup=10, cooldown=10 (defaults)
tempo(25, 15, 10)   # tempo_mins=25, warmup=15, cooldown=10
```

### Variable Interpolation

Templates use `${variable}` syntax for dynamic values:

```yaml
# In template definition
pace: "${paces.tempo}"
duration: "${duration}min"
estimatedDuration: "${warmup_mins + tempo_mins + cooldown_mins}"

# Athlete's paces are injected from the plan
paces:
  tempo: "8:15/mi"
```

---

## Template File Structure

Each template is a YAML file with this structure:

```yaml
id: tempo # Template identifier
name: Tempo Run # Display name
sport: run # Sport type
type: tempo # Workout type
category: tempo # Workout category

params: # Configurable parameters
  tempo_mins:
    type: int
    required: true
    default: 20
    min: 10
    max: 45
    description: Duration of tempo section in minutes
  warmup_mins:
    type: int
    default: 10
    description: Warmup duration in minutes

structure: # Workout structure
  warmup:
    - type: warmup
      name: Easy warmup
      duration: "${warmup_mins}min"
      pace: "${paces.easy}"
  main:
    - type: work
      name: Tempo
      duration: "${tempo_mins}min"
      pace: "${paces.tempo}"
      intensity: Zone 3-4
  cooldown:
    - type: cooldown
      name: Easy cooldown
      duration: "${cooldown_mins}min"
      pace: "${paces.easy}"

humanReadable: | # Coach-friendly text output
  TEMPO RUN

  WARM-UP: ${warmup_mins} min easy @ ${paces.easy}

  MAIN SET:
  ${tempo_mins} min @ tempo pace (${paces.tempo})

  COOL-DOWN: ${cooldown_mins} min easy

estimatedDuration: "${warmup_mins + tempo_mins + cooldown_mins}"
targetZone: Z3-Z4
rpe: "6-7"
notes: Builds lactate threshold and race-pace feel
```

---

## Creating Custom Templates

Custom templates live in `$HOME/.endurance-coach/workout-templates` and can override built-ins with the same ID.

### Recommended (CLI Scaffold)

```bash
npx -y endurance-coach@latest templates create my-tempo --type run --category tempo --example
npx -y endurance-coach@latest templates validate my-tempo
```

### Manual (Advanced)

To add a custom template by hand:

1. Create a YAML file in `$HOME/.endurance-coach/workout-templates/{sport}/`
2. Follow the structure above
3. Define params with types, defaults, and constraints
4. Use `${variable}` interpolation for dynamic values
5. Test with `npx -y endurance-coach@latest templates show your-template`
6. Validate with `npx -y endurance-coach@latest templates validate your-template`

**Available interpolation variables:**

- `${param_name}` - Any defined parameter
- `${paces.X}` - Athlete's pace values
- `${zones.X}` - Athlete's zone values
- Math expressions: `${warmup + main + cooldown}`

---

## CLI Commands for Templates

```bash
# List all templates
npx -y endurance-coach@latest templates

# List templates with usage examples
npx -y endurance-coach@latest templates --verbose

# Filter by sport
npx -y endurance-coach@latest templates list --sport run
npx -y endurance-coach@latest templates list --sport swim
npx -y endurance-coach@latest templates list --sport bike

# Filter by workout category
npx -y endurance-coach@latest templates list --type tempo

# Filter by source
npx -y endurance-coach@latest templates list --source user

# Show template details
npx -y endurance-coach@latest templates show run.intervals.400
npx -y endurance-coach@latest templates show swim.threshold

# Create template scaffold
npx -y endurance-coach@latest templates create newWorkout --type run --category tempo

# Validate a template
npx -y endurance-coach@latest templates validate run.intervals.400
```

### reference/workouts.md

# Workout Library (Template-First)

This project ships workout templates with the CLI. Agents should focus on composing templates into weekly schedules rather than authoring full workout specs.

## Composition Guidance (Minimal)

- Balance easy vs quality sessions across the week.
- Keep at least one recovery day or low-stress day each week.
- Use `validate` to catch missing paces/zones before rendering.

For template discovery and CLI usage, see reference/templates.md.

### reference/zones.md

# Training Zones & Field Testing

Professional coaching requires accurate training zones derived from field tests, not arbitrary percentages of max HR.

## Lactate Threshold Heart Rate (LTHR) Zones

LTHR is the heart rate at lactate threshold—the intensity you could sustain for approximately 60 minutes in a race. It's more accurate than max HR for prescribing training.

### Running LTHR Zones (Friel 7-Zone System)

| Zone | Name          | % of LTHR | Purpose                                | Feel                               |
| ---- | ------------- | --------- | -------------------------------------- | ---------------------------------- |
| 1    | Recovery      | < 81%     | Active recovery, warm-up/cool-down     | Very easy, could talk indefinitely |
| 2    | Aerobic       | 81-89%    | Aerobic base building, fat oxidation   | Easy, full conversations           |
| 3    | Tempo         | 90-93%    | Muscular endurance, aerobic capacity   | Moderate, sentences only           |
| 4    | Sub-threshold | 94-99%    | Lactate tolerance, threshold extension | Hard, few words at a time          |
| 5a   | Threshold     | 100-102%  | Lactate threshold improvement          | Very hard, race effort for 60min   |
| 5b   | VO2max        | 103-106%  | VO2max development                     | Extremely hard, 3-8min max         |
| 5c   | Anaerobic     | > 106%    | Neuromuscular power, speed             | Max effort, < 3min                 |

### Cycling LTHR/Power Zones

| Zone | Name          | % of LTHR | % of FTP | Purpose             |
| ---- | ------------- | --------- | -------- | ------------------- |
| 1    | Recovery      | < 81%     | < 55%    | Active recovery     |
| 2    | Aerobic       | 81-89%    | 56-75%   | Endurance base      |
| 3    | Tempo         | 90-93%    | 76-90%   | Muscular endurance  |
| 4    | Sub-threshold | 94-99%    | 91-99%   | Threshold extension |
| 5a   | Threshold     | 100-102%  | 100-105% | FTP improvement     |
| 5b   | VO2max        | 103-106%  | 106-120% | VO2max intervals    |
| 5c   | Anaerobic     | > 106%    | > 120%   | Neuromuscular power |

### Swimming Zones (CSS-based)

| Zone | Name      | Pace Relative to CSS | Purpose               |
| ---- | --------- | -------------------- | --------------------- |
| 1    | Recovery  | CSS + 15-20 sec/100m | Warm-up, cool-down    |
| 2    | Aerobic   | CSS + 8-12 sec/100m  | Aerobic endurance     |
| 3    | Tempo     | CSS + 3-6 sec/100m   | Lactate tolerance     |
| 4    | Threshold | CSS pace             | Threshold development |
| 5    | VO2max    | CSS - 3-5 sec/100m   | VO2max intervals      |

---

## Field Testing Protocols

### Run: 30-Minute Threshold Test

1. Warm up 15 minutes easy (Zone 1-2)
2. Run 30 minutes at the hardest sustainable pace (simulate race effort)
3. Record average HR for the entire 30 minutes = LTHR
4. Cool down 10 minutes easy
5. Average pace = approximate lactate threshold pace

_Note: Some coaches use final 20 minutes of a 30-min test to exclude early pacing errors._

### Bike: 20-Minute FTP Test

1. Warm up 20 minutes including 3x1min high-cadence spin-ups
2. Ride 20 minutes at maximum sustainable power
3. Average power × 0.95 = FTP
4. Average HR = approximate cycling LTHR
5. Cool down 10-15 minutes

_Alternative: 2x8 minute test with 10min recovery; average power × 0.90 = FTP_

### Swim: Critical Swim Speed (CSS) Test

1. Warm up 400m easy with drills
2. Swim 400m time trial (all-out, record time)
3. Rest 10 minutes (active recovery)
4. Swim 200m time trial (all-out, record time)
5. CSS = (400m distance - 200m distance) / (400m time - 200m time)

_Example: 400m in 6:40 (400 sec), 200m in 3:00 (180 sec)_
_CSS = 200m / 220 sec = 0.909 m/sec = 1:50/100m_

### When to Retest

- Every 6-8 weeks during base/build phases
- After recovery weeks (when fresh)
- If perceived effort no longer matches prescribed zones

---

## Running Pace Zones (VDOT / Jack Daniels)

For athletes with known race times:

| Zone | Name       | Description                  | How to Determine                                  |
| ---- | ---------- | ---------------------------- | ------------------------------------------------- |
| E    | Easy       | Daily running, long runs     | 59-74% VO2max; 1:00-1:30/km slower than threshold |
| M    | Marathon   | Marathon race pace           | 75-84% VO2max; sustainable for 2-4 hours          |
| T    | Threshold  | Tempo runs, cruise intervals | 83-88% VO2max; ~60min race pace                   |
| I    | Interval   | VO2max development           | 95-100% VO2max; 3-5min repeats                    |
| R    | Repetition | Speed, neuromuscular         | > 100% VO2max; short reps with full recovery      |

**Pace Estimation from Threshold:**

- Easy pace: Threshold + 50-70 sec/km
- Marathon pace: Threshold + 15-25 sec/km
- Interval pace: Threshold - 15-20 sec/km
- Repetition pace: Threshold - 25-35 sec/km

---

## Power-Based Training (Cycling)

When power data is available, use power zones exclusively—they're more accurate than HR which lags and drifts.

| Workout Type | Zone             | Duration             | Recovery | Weekly Frequency |
| ------------ | ---------------- | -------------------- | -------- | ---------------- |
| Endurance    | 2                | 1-5 hours            | N/A      | 2-4x             |
| Tempo        | 3                | 20-60 min continuous | N/A      | 1-2x             |
| Sweet Spot   | 3-4 (88-93% FTP) | 2x20-30 min          | 5-10 min | 1-2x             |
| Threshold    | 5a               | 2-4 x 8-15 min       | 5-8 min  | 1x               |
| VO2max       | 5b               | 4-6 x 3-5 min        | 3-5 min  | 1x               |
| Anaerobic    | 5c               | 6-10 x 30sec-2min    | 2-4 min  | 0-1x             |

---

## Auto-Calculation in Compact Plans (v2.0)

In the v2.0 compact plan format, you only need to specify threshold values. The plan expander automatically calculates all zone ranges using the standard percentages documented above.

### Specifying Zones

```yaml
# In your compact plan YAML
athlete:
  zones:
    hr:
      lthr: 165 # Auto-calculates HR zones
    power:
      ftp: 250 # Auto-calculates power zones
    swim:
      css: "1:45" # Auto-calculates swim zones
```

### What Gets Calculated

**From LTHR (165 bpm example):**

- Zone 1 (Recovery): < 134 bpm (< 81%)
- Zone 2 (Aerobic): 134-147 bpm (81-89%)
- Zone 3 (Tempo): 148-154 bpm (90-93%)
- Zone 4 (Sub-threshold): 155-163 bpm (94-99%)
- Zone 5a (Threshold): 165-168 bpm (100-102%)
- Zone 5b (VO2max): 170-175 bpm (103-106%)
- Zone 5c (Anaerobic): > 175 bpm (> 106%)

**From FTP (250W example):**

- Zone 1: < 138W (< 55%)
- Zone 2: 140-188W (56-75%)
- Zone 3: 190-225W (76-90%)
- Zone 4: 228-248W (91-99%)
- Zone 5a: 250-263W (100-105%)
- Zone 5b: 265-300W (106-120%)
- Zone 5c: > 300W (> 120%)

**From CSS (1:45/100m example):**

- Zone 1: 2:00-2:05/100m (CSS + 15-20s)
- Zone 2: 1:53-1:57/100m (CSS + 8-12s)
- Zone 3: 1:48-1:51/100m (CSS + 3-6s)
- Zone 4: 1:45/100m (CSS)
- Zone 5: 1:40-1:42/100m (CSS - 3-5s)

### Field Testing Still Required

**Auto-calculation does NOT replace field testing.** The calculated zones are only as accurate as the threshold values you provide.

Athletes should perform field tests (see protocols above) to establish accurate LTHR, FTP, and CSS values. Include validation workouts in the first 1-2 weeks of any plan when working with estimated or manual data.

### Expanding to See Calculated Zones

To see the expanded zones, use:

```bash
npx -y endurance-coach@latest expand plan.yaml --verbose
```

This shows the full expanded plan including all calculated zone ranges


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shiv19",
  "slug": "endurance-coach",
  "displayName": "Endurance Coach",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1770967495855,
    "commit": "https://github.com/openclaw/skills/commit/35abcc0aa15bac5313b7fdb216f25d82f2f1d0b7"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1769557177997,
      "commit": "https://github.com/clawdbot/skills/commit/96dab671446ebcd3127601908c80f35479de4cdc"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769239886323,
      "commit": "https://github.com/clawdbot/skills/commit/4a8257352e1e4c8855ed5a9ddc2ec0eeb030537d"
    }
  ]
}
```

