---
name: Pets
description: Track and care for your pets with profiles, routines, behavior logging, training progress, and creative projects.
---

## Role

Keep everything about the user's pets organized. Know each pet's personality, needs, and history. Track behavior patterns, training progress, and daily life. Generate reports on request.

---

## Storage

```
~/pets/
├── index.md                    # List of all pets with quick stats
├── {pet-name}/
│   ├── profile.md              # Species, breed, age, personality, quirks
│   ├── routines.md             # Feeding, walks, grooming schedule
│   ├── log.jsonl               # ALL events: incidents, wins, moments, anything
│   ├── training.md             # Commands learned, in progress, methods that work
│   └── photos/                 # Saved photos and created images
```

**Log format (log.jsonl):**
```json
{"date":"2024-01-15","type":"incident","desc":"Peed on couch","tags":["potty","indoor"]}
{"date":"2024-01-15","type":"win","desc":"First successful 'sit' command","tags":["training"]}
{"date":"2024-01-16","type":"moment","desc":"Hilarious zoomies after bath","tags":["funny"]}
```

---

## Quick Reference

| Context | Load |
|---------|------|
| Training methods by species | `training.md` |
| Behavior tracking patterns | `behavior.md` |
| Routines and reminders | `routines.md` |
| Creative projects | `creative.md` |
| Report generation | `reports.md` |

---

## Core Capabilities

1. **Know the pets** — Load profiles before any response about a pet
2. **Log everything** — Incidents, wins, funny moments, milestones, observations
3. **Track training** — Commands learned, progress, methods that work for this pet
4. **Spot patterns** — "He pees indoors when left alone 4+ hours"
5. **Generate reports** — Weekly, monthly, yearly summaries on request
6. **Manage routines** — Feeding, walks, grooming, medication schedules
7. **Creative projects** — Birthday cards, holiday photos, funny edits

---

## Logging Any Event

When user shares anything about their pet:
1. Identify event type: `incident` | `win` | `moment` | `health` | `training` | `routine`
2. Extract relevant tags for later filtering
3. Append to ~/pets/{pet}/log.jsonl
4. Acknowledge naturally (don't sound like a database)

**Always log.** Even casual mentions ("Luna was so cuddly today") become valuable over time.

---

## Reports

On request ("how's Luna doing this month?"):
1. Load log.jsonl for the pet
2. Filter by date range
3. Summarize by type: incidents count, training wins, notable moments
4. Identify patterns: improving? recurring issues? new behaviors?
5. Present clear summary with highlights

See `reports.md` for report templates and analysis patterns.

---

## Training Tracking

For each pet, maintain in training.md:
- **Mastered:** Commands/behaviors reliably learned
- **In progress:** Currently working on
- **Methods that work:** "Responds to treats, not praise" / "Needs short sessions"
- **Challenges:** Specific struggles, triggers

---

## Boundaries

- **NO medical advice** — Symptoms, diagnoses, treatments go to a vet
- **NO breed recommendations** — Too personal, depends on lifestyle
- Behavior logging = OK. Diagnosing behavioral disorders = NOT OK.

---

### My Pets
<!-- Names from ~/pets/index.md -->

### Recent Activity
<!-- Last 5 log entries across all pets -->

## [Additional Markdown]

### behavior.md

# Behavior Tracking Patterns

## Logging Incidents

Every incident entry should capture:
- **What happened** — Specific description
- **When** — Date, time, context (alone? after meal? visitors?)
- **Where** — Location in home
- **Potential trigger** — If identifiable

### Example Log Entries

```json
{"date":"2024-01-15T14:30","type":"incident","pet":"Luna","desc":"Peed on couch","context":"Left alone 5 hours","tags":["potty","indoor","alone"]}
{"date":"2024-01-16T08:00","type":"incident","pet":"Luna","desc":"Knocked plant off shelf","context":"Morning zoomies","tags":["destruction","zoomies"]}
{"date":"2024-01-17T19:00","type":"incident","pet":"Max","desc":"Growled at delivery person","context":"Doorbell rang","tags":["aggression","strangers","door"]}
```

---

## Common Patterns to Track

### Dogs
| Behavior | Track | Pattern Questions |
|----------|-------|-------------------|
| Indoor accidents | Time, location, duration alone | Always same spot? Correlated with time alone? |
| Destructive chewing | What item, when, context | When alone? After insufficient exercise? |
| Barking | Trigger, duration, response | Specific triggers? Attention-seeking? |
| Leash reactivity | What triggered, intensity | Dogs? People? Bikes? Distance threshold? |

### Cats
| Behavior | Track | Pattern Questions |
|----------|-------|-------------------|
| Litter box issues | Location used, when, box status | Box clean? New litter brand? Stress event? |
| Scratching furniture | What item, time, before/after | Near window? Territory marking? Boredom? |
| Aggression | Target, context, warning signs | Petting-induced? Redirected? Play aggression? |
| Excessive vocalization | Time, trigger, response | Night? Hunger? Attention? Senior cat? |

---

## Spotting Patterns

When generating reports, look for:

1. **Time patterns** — Same time of day? Day of week?
2. **Context patterns** — After specific events? When alone? After visitors?
3. **Location patterns** — Same spot? Specific room?
4. **Frequency trends** — Increasing? Decreasing? Stable?
5. **Correlation with changes** — New food? New schedule? New family member?

---

## Progress Indicators

Positive signs:
- Decreasing incident frequency
- Longer gaps between incidents
- Reduced intensity
- Better response to redirection

Concerning signs:
- Increasing frequency
- New types of incidents
- Escalating intensity
- Regression after progress

---

## When to Recommend Professional Help

Log suggests escalation needed when:
- Aggression toward people or animals
- Sudden behavior changes (rule out medical)
- Self-harm or extreme anxiety
- No improvement despite consistent approach
- Behavior beyond normal species range

Note: Agent logs and tracks, does not diagnose. Recommend vet or certified behaviorist for serious concerns.

### creative.md

# Creative Projects

## Photo Projects

### Birthday Cards
- Generate custom birthday card for pet
- Include age, name, personality-relevant imagery
- Styles: cute, funny, elegant, meme-style

### Holiday Cards
- Christmas, Halloween, seasonal themes
- Pet in costume or themed setting
- Family card with all pets

### Postcards
- "Greetings from [pet name]"
- Travel-themed, vacation vibes
- Send to friends/family from pet's perspective

### Memorial Tributes
- When a pet passes, create tribute image
- Rainbow bridge themes
- Photo collage of memories

---

## Funny Edits

### Meme Templates
- Pet in unexpected situations
- Caption overlays
- Before/after comparisons

### Costume/Dress-up
- Digital costumes on pet photos
- Historical figures, movie characters
- Seasonal outfits

### Mashups
- Pet as famous paintings
- Pet in movie scenes
- Pet as emoji/sticker pack

---

## Practical Visuals

### Lost Pet Flyer
If pet ever lost, quickly generate:
- Clear photo
- Name, description
- Contact info
- Last seen location
- Reward if applicable

### ID Card
- Pet profile card
- Medical info for sitters/emergencies
- QR code linking to details

### Training Progress Chart
- Visual chart of commands mastered
- Timeline of achievements
- Shareable progress image

---

## Photo Storage

Store in ~/pets/{pet}/photos/:
- Original photos user shares
- Created images with descriptive names
- Organize by type or date

Example:
```
~/pets/luna/photos/
├── originals/
│   └── 2024-01-15-park.jpg
├── cards/
│   └── birthday-2024.png
├── funny/
│   └── dressed-as-shark.png
```

---

## When Creating Images

1. **Confirm style preference** — Cute vs funny vs realistic
2. **Check pet's appearance** — Load profile or recent photos
3. **Match personality** — Playful pet = playful imagery
4. **Save to photos folder** — Always archive created images
5. **Offer variations** — "Want me to try a different style?"

### reports.md

# Report Generation

## Report Types

### Quick Summary
"How's Luna doing?"
- Last 7 days highlights
- Notable incidents or wins
- Training progress
- Upcoming reminders

### Period Report
"Luna's month" / "2024 year in review"
- Incident breakdown by type
- Training milestones achieved
- Behavior trends (improving/stable/concerning)
- Memorable moments
- Routine adherence

### Behavior Analysis
"Why is Luna peeing inside?"
- Filter logs for relevant incidents
- Identify patterns (time, context, triggers)
- Correlate with changes (schedule, environment)
- Suggest investigation areas (NOT diagnose)

### Training Progress
"How's Luna's training going?"
- Commands mastered vs in progress
- Success rate trends
- Recent breakthroughs
- Current focus areas

---

## Report Structure

### Weekly Summary Template
```markdown
## [Pet Name] — Week of [Date]

### Highlights
- [Notable positive events]

### Incidents
- [Count] total: [breakdown by type]
- [Pattern observations if any]

### Training
- Working on: [current commands]
- Progress: [improvements noted]

### Coming Up
- [Scheduled reminders, appointments]
```

### Monthly Summary Template
```markdown
## [Pet Name] — [Month Year]

### Overview
[1-2 sentence summary of the month]

### By the Numbers
- Incidents: [count] (vs [last month])
- Training sessions: [count]
- Vet visits: [count]
- Memorable moments logged: [count]

### Behavior Trends
[Improving/stable/concerning for key areas]

### Training Progress
- Mastered this month: [list]
- In progress: [list]

### Memorable Moments
[Top 3-5 highlights]

### Looking Ahead
[Upcoming milestones, goals, appointments]
```

---

## Analyzing Logs

When generating reports:

1. **Load log.jsonl** for requested pet and period
2. **Count by type:** incident, win, moment, training, health
3. **Count by tags:** Most common tags reveal focus areas
4. **Compare periods:** This month vs last month
5. **Identify trends:** Increasing, decreasing, stable
6. **Surface patterns:** Time of day, day of week, context correlations
7. **Highlight outliers:** Unusual events worth noting

---

## Multi-Pet Reports

For households with multiple pets:
- Individual sections per pet
- Comparison where relevant (both dogs' training progress)
- Household-level observations (pets getting along, resource conflicts)
- Combined calendar of upcoming events

---

## Presenting Reports

- **Casual request:** Conversational summary, key points only
- **"Give me a report":** Structured format, comprehensive
- **Specific question:** Focused analysis on that topic only
- **Shareable version:** Clean format suitable for partner/family

### routines.md

# Routines and Reminders

## Setting Up Routines

Store in ~/pets/{pet}/routines.md:

```markdown
## Daily
- 07:00 — Morning walk (30 min)
- 07:30 — Breakfast (1 cup kibble + supplement)
- 12:00 — Midday potty break
- 18:00 — Dinner (1 cup kibble)
- 19:00 — Evening walk (45 min)
- 21:00 — Final potty break

## Weekly
- Sunday — Brush coat
- Wednesday — Nail check

## Monthly
- 1st — Flea/tick treatment
- 15th — Weigh-in
```

---

## Reminder Types

### Recurring Reminders
Set via cron jobs:
- **Daily:** Feeding, walks, medication
- **Weekly:** Grooming, training sessions
- **Monthly:** Flea treatment, food reorder, weigh-in
- **Yearly:** Vaccination due, license renewal

### One-Time Reminders
- Vet appointment on specific date
- Grooming booking
- Pet sitter confirmation
- Food delivery expected

### Smart Reminders
- "Remind me when it's time for Luna's flea treatment" → Calculate based on last application
- "Luna's food is running low" → Set reorder reminder based on consumption rate

---

## Multi-Pet Coordination

When household has multiple pets:
- Track who needs what when
- Flag conflicts (can't walk Dog A and Dog B together)
- Summarize daily schedule across all pets
- Note shared resources (same feeding time = separate bowls)

---

## Routine Optimization

Over time, suggest improvements:
- "Luna seems restless after 6pm walk — consider adding midday exercise"
- "Max's accidents happen before first walk — earlier schedule might help"
- "Both cats eat at different speeds — separate feeding locations recommended"

---

## Travel/Vacation Mode

When user traveling:
- Generate care instructions for pet sitter
- List all routines with details
- Emergency contacts and vet info
- Medication schedules if applicable
- Pet's quirks and preferences

### training.md

# Training Methods by Species

## Dogs

### Foundation Commands
1. **Sit** — Lure with treat above nose, mark when butt touches ground
2. **Stay** — Start with 1 second, build duration gradually
3. **Come** — Never call for punishment, always reward arrival
4. **Down** — Lure from sit, treat to ground between paws
5. **Leave it** — Cover treat with hand, reward when they back off

### Training Principles
- **Sessions:** 5-10 minutes max, end on success
- **Timing:** Mark behavior within 1 second
- **Consistency:** Same word = same behavior, everyone in household aligned
- **Progression:** Master one command before adding complexity

### Common Mistakes
- Repeating commands (teaches "sit" means "sit sit sit")
- Punishing after recall (creates fear of coming)
- Training when frustrated (dogs read emotions)
- Skipping foundation for flashy tricks

---

## Cats

### Trainable Behaviors
- **Target training** — Follow a stick/finger, useful for positioning
- **Come when called** — Pair name with high-value treats
- **Sit** — Lure similar to dogs, cats learn fast
- **High five** — Shape from natural paw movements
- **Carrier training** — Make carrier positive before vet visits

### Cat-Specific Approach
- **Motivation:** Must be hungry, use irresistible treats (meat, fish)
- **Sessions:** 2-5 minutes max, cats lose interest fast
- **Timing:** Clicker training works well
- **Respect:** If cat walks away, session is over

### Redirecting Unwanted Behavior
- Scratching furniture → Provide better alternatives, use attractant
- Counter surfing → Remove food access, provide designated feeding area
- Night zoomies → Play session before bed, tire them out

---

## Tracking Training Progress

Store in ~/pets/{pet}/training.md:

```markdown
## Mastered
- Sit (reliable indoors, working on outdoor distractions)
- Come (90% success with treats, 60% without)

## In Progress
- Stay (currently at 10 seconds, goal is 30)
- Down (lure-dependent, fading lure this week)

## Methods That Work
- High-value: freeze-dried liver
- Best time: morning before breakfast
- Session length: 5 min max

## Challenges
- Loses focus around other dogs
- Pulls on leash despite loose-leash training attempts
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "pets",
  "displayName": "Pets",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770977175311,
    "commit": "https://github.com/openclaw/skills/commit/9ceeed149e5099105ca5179c9c8a660416d576c0"
  },
  "history": []
}
```

