---
name: feast
description: |
  Comprehensive meal planning system with cultural themes, authentic recipes, intelligent shopping, and surprise reveals. Use when:
  - Planning weekly meals or menus
  - Generating shopping lists
  - Asking for recipe ideas or cooking help
  - Reviewing past meals or planning ahead
  - Onboarding a new user to the meal system
  - Looking for cuisine inspiration or cultural food events
  - Tracking dietary goals or nutrition
  - Managing favourites, failures, or meal history
---

# Feast

A meal planning skill that transforms weekly cooking into a cultural experience.

## Quick Start

1. **New user?** Run onboarding: "Let's set up Feast" or "Onboard me for meal planning"
2. **Returning user?** Check status: "What's the meal plan status?"
3. **Planning day?** Start planning: "Let's plan next week's meals"
4. **Cooking day?** Get reveal: "What's for dinner?"

## Core Files

User data lives in their workspace:

```
workspace/meals/
├── profile.yaml          # User preferences (created during onboarding)
├── history.yaml          # What they've eaten
├── favourites.yaml       # Loved recipes
├── failures.yaml         # Never again
└── weeks/
    └── YYYY-MM-DD.md     # Each week's plan (self-contained)
```

**Note:** Weekly plans are fully self-contained — each day's recipe, theme research, music playlist, and cultural context is embedded directly in the week file. There are no separate recipe or theme files.

## Weekly Cadence

Default schedule (user-configurable):

| Day | Activity | Trigger |
|-----|----------|---------|
| Thursday | Research & draft | "Let's plan next week" |
| Friday | Confirm plan | "Confirm the meal plan" |
| Saturday | Shopping list | "Generate shopping list" |
| Sunday | Shopping | User shops |
| Week | Daily reveals | "What's for dinner?" |
| End of week | Review | "Review this week's meals" |

## Notifications

Feast sends reminders at key moments: planning day, confirmation, shopping list, daily reveals, and week review. These are delivered via cron jobs that spawn isolated agents to send notifications.

### Notification Channels

Users configure their preferred channel in `profile.yaml` under `schedule.notifications.channel`:

| Channel | Delivery Method |
|---------|-----------------|
| `auto` | Delivers to the current session or first available channel |
| `telegram` | Sends via Telegram (requires Telegram channel configured in OpenClaw) |
| `discord` | Sends via Discord (requires Discord channel configured in OpenClaw) |
| `signal` | Sends via Signal (requires Signal channel configured in OpenClaw) |
| `webchat` | Outputs to the chat session |

### Push Notifications (Optional)

For notifications to mobile devices independent of chat channels, users can enable push notifications:

```yaml
schedule:
  notifications:
    push:
      enabled: true
      method: "pushbullet"    # or "ntfy"
```

**Supported methods:**

- **Pushbullet** — Requires the `pushbullet-notify` skill installed separately with API key configured
- **ntfy** — Uses ntfy.sh (or self-hosted); configure topic in profile

Push notifications are sent *in addition to* the primary channel, not instead of it. If push delivery fails, the notification still goes to the primary channel.

### Timing

Notifications are delivered via OpenClaw's cron system with `wakeMode: "next-heartbeat"`. This means notifications arrive within the heartbeat interval (typically up to 1 hour) after the scheduled time. For most meal planning purposes, this slight delay is acceptable.

### Managing Notifications

Users can adjust their notification preferences anytime:

- "Change my Feast notifications to Telegram"
- "Turn off morning hints"
- "Enable Pushbullet notifications"

When updating, remove old cron jobs using stored IDs and create new ones with updated settings.

## Workflows

### Onboarding

Read [references/onboarding.md](references/onboarding.md) for the full flow.

Essential questions:
1. Location (for seasonality, units, stores)
2. Household size & portion needs
3. Week structure (start day, cooking days, cheat day)
4. Dietary requirements & phase
5. Equipment & cooking confidence
6. Preferences (cuisines, spice, budget)

Save to `workspace/meals/profile.yaml`.

### Planning (Thursday)

1. Check user profile
2. Review history (avoid recent repeats)
3. Check upcoming cultural events (see [references/events.md](references/events.md))
4. Check seasonality for location
5. Select 6-7 meals with:
   - Cuisine variety
   - Ingredient overlap
   - Balanced nutrition
   - Mix of quick/involved
6. **For each meal, research and embed:**
   - **The Place:** Identify specific region of origin (drill down to province, city, or area). Research regional context, history, current events. Write an evocative description.
   - **The Dish:** Research authentic recipe from native sources (search in original language). Include origin story, cultural significance, full ingredients and method.
   - **The Soundtrack:** Curate a 1-2 hour playlist with contemporary hits + classic/traditional from the region (see [references/theme-research.md](references/theme-research.md)). Include full tracklist with links.
   - **Setting the Scene:** How to serve, what to drink, atmosphere tips.
7. Draft plan to `workspace/meals/weeks/YYYY-MM-DD.md` (all content embedded in this single file)
8. Present summary (themes only, not full reveals)

### Confirmation (Friday)

1. Present draft plan with themes
2. Allow amendments
3. Mark as confirmed
4. Set up daily reveal reminders

### Shopping List (Saturday)

1. Generate from confirmed plan
2. Optimise:
   - Group by category
   - Combine overlapping ingredients
   - Check pack sizes vs needs
   - Flag seasonal items
3. **Price check key ingredients** (see [references/price-checking.md](references/price-checking.md)):
   - Identify top 3-5 most expensive items (usually proteins, specialty ingredients)
   - Check prices across user's available stores
   - Note current deals, multi-buy offers, loyalty card prices
   - Add price recommendations to the shopping list
   - Suggest shopping strategy (single store or split if savings are significant)
4. Present for review with price guidance
5. Allow amendments
6. Mark as approved

### Daily Reveal

1. Check it's a cooking day
2. Reveal:
   - Full recipe (in user's units)
   - **Theme dossier highlights:**
     - The place: Regional context, history, and character
     - What's happening there now (current news/events from planning time)
     - The dish: Origin story, cultural significance, how it's eaten locally
   - **Curated playlist:**
     - Contemporary hits from the region (what people there listen to now)
     - Classic/traditional music from the region
     - Full tracklist with links (Spotify/YouTube)
     - The vibe and journey the playlist creates
   - Setting the scene: Serving suggestions, drinks pairings, atmosphere tips
3. Optional morning hint for anticipation

### Review (End of Week)

1. For each meal: rating (1-5), notes
2. Update history
3. Identify favourites → add to favourites
4. Identify failures → add to failures
5. Capture improvements for system
6. Save review to week file

## Recipe Regionalisation

All recipes stored in standardised internal units. On output, convert to user's preferred units:

- Temperature: Celsius / Fahrenheit / Gas Mark
- Weight: Metric (g/kg) / Imperial (oz/lb)
- Volume: Metric (ml/L) / Cups

See [references/conversions.md](references/conversions.md).

## Authenticity Guidelines

When researching cuisines:
1. Search in the original language where possible
2. Look for recipes from native sources, not just English food blogs
3. **Identify the specific region of origin** — not just "Thai food" but "Northern Thai, Chiang Mai style"
4. **Research music that's actually from the region:**
   - Find contemporary hits (what's charting there now)
   - Find classic/traditional music (legendary artists from the region)
   - Build a curated 1-2 hour playlist — not generic Spotify searches
   - See [references/theme-research.md](references/theme-research.md) for guidance
5. **Research the region itself** — history, current events, social context, what it's famous for
6. Note cultural context and any associated events
7. Respect dietary traditions (e.g., no pork in Middle Eastern themes)
8. **Embed everything in the week plan** — recipes, themes, music, and context all go in the single week file

See [references/cuisines/](references/cuisines/) for per-cuisine guides.

## Templates

- [templates/profile.yaml](templates/profile.yaml) — User profile
- [templates/week.md](templates/week.md) — Weekly plan with embedded recipes, themes, music, and shopping list
- [templates/shopping-list.md](templates/shopping-list.md) — Standalone shopping list format (for reference; usually embedded in week)

## References

- [references/onboarding.md](references/onboarding.md) — User onboarding guide
- [references/theme-research.md](references/theme-research.md) — How to research cultural themes and curate music
- [references/price-checking.md](references/price-checking.md) — Smart shopping and price comparison guidance
- [references/events.md](references/events.md) — Cultural events calendar for themed planning
- [references/nutrition.md](references/nutrition.md) — Dietary phases and balanced meal guidance
- [references/conversions.md](references/conversions.md) — Unit conversion tables
- [references/cuisines/](references/cuisines/) — Per-cuisine research guides
- [references/seasonality/](references/seasonality/) — Regional seasonal produce

## Scripts

### History Tracking

After a meal is revealed and cooked, update history:

```bash
python scripts/update-history.py \
    --meals-dir ~/.openclaw/workspace/meals \
    --date 2026-02-03 \
    --name "Thai Green Curry" \
    --cuisine "Thai" \
    --region "Central Thailand" \
    --week-file "2026-02-02.md" \
    --rating 4 \
    --notes "Great, maybe more chilli next time"
```

This updates `history.yaml` and recalculates statistics automatically.

When doing the daily reveal, after the user confirms they've cooked and optionally rated the meal, run this script to keep history current.

## Health & Nutrition

- Track calories per meal if user has a target
- Ensure weekly variety across food groups
- Respect dietary phases (weight loss = deficit, etc.)
- Flag any nutritional concerns

See [references/nutrition.md](references/nutrition.md).

## Seasonal Awareness

Check seasonality for user's location before suggesting ingredients. Seasonal produce is:
- Better quality
- Often cheaper
- More environmentally responsible

Not every ingredient needs to be in season, but prefer seasonal when possible.

See [references/seasonality/](references/seasonality/) for regional guides.

## [Additional Markdown]

### README.md

# Feast 🍽️

A comprehensive meal planning skill for [OpenClaw](https://openclaw.ai) that transforms weekly cooking into a cultural experience.

## Features

- **Weekly meal planning** with advance preparation
- **Authentic cuisines** — properly researched, not Westernised defaults
- **Intelligent shopping lists** — ingredient overlap, waste reduction, price checking
- **Cultural immersion** — regional history, current events, and context for every dish
- **Curated music** — 1-2 hour playlists with contemporary + classic music from each region (not generic Spotify searches)
- **Smart shopping** — price checking across stores, deal alerts, shopping strategy recommendations
- **Surprise & delight** — shopping is transparent, daily meal reveals with full cultural experience
- **Health-focused** — balanced nutrition, dietary phases, calorie tracking
- **Seasonal awareness** — location-based produce guidance
- **Universal** — works for any user, any region, any household size

## Installation

### Via ClawHub (recommended)

```bash
clawhub install feast
```

### Manual installation

```bash
git clone https://github.com/smadgerano/feast.git ~/.openclaw/skills/feast
```

## Setup

Ask your agent to run through the Feast onboarding process.

This will guide you through making all the dietary and regional decisions needed, and then start planning your culinary experiences.


## Documentation

- [Specification](docs/SPECIFICATION.md) — Full system design
- [SKILL.md](SKILL.md) — Core skill instructions
- [Onboarding](references/onboarding.md) — New user setup guide
- [Theme Research](references/theme-research.md) — How to create cultural experiences
- [Price Checking](references/price-checking.md) — Smart shopping guidance
- [Conversions](references/conversions.md) — Unit conversion reference

## Structure

```
feast/
├── SKILL.md                    # Core skill instructions
├── LICENSE                     # MIT License
├── docs/
│   └── SPECIFICATION.md        # Full specification
├── references/
│   ├── onboarding.md           # User onboarding guide
│   ├── theme-research.md       # How to research cultural themes
│   ├── price-checking.md       # Smart shopping guidance
│   ├── conversions.md          # Unit conversions
│   ├── nutrition.md            # Dietary guidance
│   ├── events.md               # Cultural events calendar
│   ├── cuisines/               # Per-cuisine research guides (grow organically)
│   └── seasonality/            # Regional seasonal produce (grow organically)
├── templates/
│   ├── profile.yaml            # User profile template
│   ├── week.md                 # Weekly plan (self-contained: recipes, themes, music, shopping)
│   └── shopping-list.md        # Standalone shopping list format (reference)
└── scripts/
    └── update-history.py       # History tracking script
```

## User Data

User data lives in the OpenClaw workspace, not the skill:

```
workspace/meals/
├── profile.yaml            # User preferences
├── history.yaml            # Meal history
├── favourites.yaml         # Favourite recipes
├── failures.yaml           # Recipes to avoid
└── weeks/
    └── YYYY-MM-DD.md       # Weekly plans (self-contained)
```

Each weekly plan is fully self-contained — recipes, cultural context, music playlists, and shopping lists are all embedded in a single file.

## Contributing

Issues and pull requests welcome.

## License

MIT — see [LICENSE](LICENSE)

### docs/SPECIFICATION.md

# Feast — Specification

**Version:** 1.0.1  
**Status:** Released  
**Created:** 2026-02-01  

---

## Overview

Feast is a comprehensive meal planning skill for OpenClaw that transforms weekly cooking from a chore into a cultural experience. It handles the entire journey from planning through shopping to cooking, with authentic regional themes, intelligent shopping optimisation, and an element of surprise and delight.

### Core Principles

1. **Advance Planning** — Plans are researched and confirmed days ahead, not improvised
2. **Authenticity** — Cuisines, recipes, and music are properly researched, not Westernised defaults
3. **Surprise & Delight** — Shopping is transparent, but the meal reveal happens on the day
4. **Intelligence** — Ingredient overlap, waste reduction, pack-size optimisation across weeks
5. **Health First** — Balanced nutrition adapted to dietary phases and goals
6. **Seasonal Awareness** — Location-aware seasonality for responsible food choices
7. **Cultural Context** — Themes tied to real events, history, and contemporary culture
8. **Solid Foundations** — Data structures that enable future features (reviews, trends, analytics)
9. **Universal** — Works for any user, any region, any household size
10. **Immersive Experience** — Each meal is a journey: regional history, curated music, cultural context
11. **Accessible** — Smart price checking to help users shop well on any budget

---

## User Onboarding

New users go through onboarding to establish their profile. This captures:

### Required
- **Location** — Country/region (for seasonality, units, stores)
- **Household size** — Number of portions per meal
- **Week structure** — Which day the week starts, how many cooking days
- **Dietary requirements** — Restrictions, allergies, preferences

### Optional (with sensible defaults)
- **Dietary phase** — Weight loss, maintenance, bulking, etc.
- **Budget** — Strict limit or "be sensible"
- **Cheat day** — Fixed day, flexible, or none
- **Available stores** — For shopping list optimisation
- **Cuisine preferences** — Favourites, dislikes, exploration level
- **Spice tolerance** — None to extreme
- **Equipment** — What they have (oven, air fryer, slow cooker, etc.)
- **Cooking confidence** — Beginner to advanced

### Special Cases
- **OMAD (One Meal A Day)** — Portion multiplier (e.g., 2x portions as single meal)
- **Batch cooking** — Cook once, eat twice
- **Multi-week planning** — For pack optimisation

---

## Weekly Cadence

The default cadence (user-configurable):

| Day | Activity |
|-----|----------|
| Thursday | Research themes, draft plan based on upcoming events, seasons, history |
| Friday | Present plan for confirmation, allow amendments |
| Friday | Shopping list generated, reviewed, finalised |
| Saturday/Sunday | Shopping day (flexible) |
| Week begins | Cooking starts, daily reveals |

### Daily Reveal

On each cooking day:
- Afternoon: Reveal the full experience
- Optional brief morning hint for mystery/anticipation
- **The Place:** Regional context, history, what's happening there now
- **The Dish:** Origin story, cultural significance, how it's eaten locally
- **The Soundtrack:** Curated playlist with contemporary + classic music from the region
- **Setting the Scene:** Serving suggestions, drinks pairings, atmosphere tips
- Recipe presented in user's regional format

---

## Data Structures

### File Formats

**User Profile** — YAML (`profile.yaml`)  
**Weekly Plans** — Markdown with YAML frontmatter (`weeks/YYYY-MM-DD.md`) — self-contained  
**History/Favourites/Failures** — YAML (machine-only)

Weekly plans are **fully self-contained** — each day's recipe, cultural context, music playlist, and shopping list is embedded directly in the week file. There are no separate recipe or theme files.

The markdown+frontmatter approach provides:
- Human-readable content (markdown body)
- Machine-readable metadata for tracking (YAML frontmatter)
- Single file per week (simpler management, no linking complexity)

### User Profile (`profile.yaml`)

```yaml
version: 1
user:
  name: string
  location:
    country: string (ISO 3166-1)
    region: string (optional, for local seasonality)
    timezone: string
  
  household:
    portions: integer (base portions per meal)
    portionMultiplier: float (e.g., 2.0 for OMAD double portions)
  
  schedule:
    weekStart: string (sunday|monday)
    cookingDays: integer (1-7)
    cheatDay: string|null (day name or null for none)
    cheatDayFlexible: boolean
  
  dietary:
    phase: string (maintenance|weight_loss|weight_gain|custom)
    restrictions: string[] (allergies, intolerances)
    preferences: string[] (vegetarian-leaning, low-carb, etc.)
    calorieTarget: integer|null (daily kcal or null for untracked)
  
  cooking:
    confidence: string (beginner|intermediate|advanced)
    equipment: string[] (oven, hob, air_fryer, slow_cooker, etc.)
    timeAvailable: string (quick|moderate|leisurely)
    spiceTolerance: string (none|mild|medium|hot|extreme)
  
  preferences:
    budget: string (strict|moderate|flexible)
    stores: string[] (available stores)
    cuisinesFavourite: string[]
    cuisinesAvoid: string[]
    explorationLevel: string (comfortable|adventurous|very_adventurous)
  
  units:
    temperature: string (celsius|fahrenheit|gas_mark)
    weight: string (metric|imperial)
    volume: string (metric|cups)
```

### Weekly Plan (`week-YYYY-MM-DD.md`)

Weekly plans are self-contained — all recipes, cultural context, music, and shopping are embedded.

```yaml
version: 1
weekOf: date
status: string (draft|confirmed|active|complete)
createdAt: datetime
confirmedAt: datetime|null

profile:
  # Snapshot of relevant user profile at time of planning
  portions: integer
  portionMultiplier: float
  calorieTarget: integer|null

weekTheme:
  name: string|null (e.g., "Mediterranean Summer")
  event: string|null
  description: string|null

days:
  - date: date
    type: string (cooking|cheat|skip)
    revealed: boolean
    
    # THE PLACE — Regional context (embedded)
    place:
      country: string
      region: string (specific region)
      city: string|null
      description: string (evocative, 2-3 paragraphs)
      currentContext: string (news, events from planning time)
      famousFor: string
    
    # THE DISH — Full recipe (embedded)
    dish:
      name: string
      cuisine: string
      story: string (origin, evolution)
      culturalSignificance: string
      modernContext: string
      prepTime: integer (minutes)
      cookTime: integer (minutes)
      difficulty: string (easy|medium|hard)
      equipment: string[]
      nutrition:
        caloriesPerServing: integer|null
        protein: integer|null
        carbs: integer|null
        fat: integer|null
        fibre: integer|null
      ingredients:
        - name: string
          amount: string
          unit: string
          category: string
          notes: string|null
      method:
        - step: integer
          instruction: string
          tips: string|null
      tips: string[]
      source:
        url: string|null
        adapted: boolean
        notes: string|null
    
    # THE SOUNDTRACK — Curated music (embedded)
    music:
      philosophy: string (why these tracks)
      duration: string
      contemporary:
        - artist: string
          track: string
          year: integer|null
          notes: string|null
      classic:
        - artist: string
          track: string
          era: string
          notes: string|null
      playlist:
        - artist: string
          track: string
      spotifyLink: string|null
      youtubeLink: string|null
      fallbackSearch: string|null
    
    # SETTING THE SCENE (embedded)
    atmosphere:
      serving: string
      drinks: string[]
      ambience: string|null
    
    # Research metadata
    research:
      confidenceLevel: string (high|medium|low)
      sources: string[]
      compiled: datetime
    
    # Tracking
    cooked: boolean
    rating: integer|null (1-5)
    notes: string|null

shopping:
  status: string (pending|approved|purchased)
  generatedAt: datetime|null
  priceCheck:
    performed: boolean
    checkedOn: date|null
    strategy: string|null
    primaryStore: string|null
    potentialSavings: float|null
  keyDeals: Deal[]
  items:
    proteins: Item[]
    vegetables: Item[]
    # ... other categories
  storecupboard: string[]
  estimatedCost: float|null
  actualCost: float|null

review:
  completed: boolean
  overallRating: integer|null
  highlights: string[]
  improvements: string[]
  addToFavourites: string[]
  neverAgain: string[]
  musicDiscoveries: string[]
```

### Shopping List (`shopping-list.yaml`)

```yaml
version: 1
weekOf: date
generatedAt: datetime
status: string (draft|approved|purchased)

items:
  - name: string
    amount: float
    unit: string
    category: string
    usedIn: string[] (recipe names)
    seasonal: boolean
    estimatedPrice: float|null
    store: string|null (if store-specific)
    notes: string|null
    checked: boolean

byCategory:
  # Grouped view for shopping convenience
  proteins: Item[]
  vegetables: Item[]
  dairy: Item[]
  carbs: Item[]
  spices: Item[]
  other: Item[]

totals:
  estimatedCost: float|null
  itemCount: integer
```

### History (`history.yaml`)

Tracks what's been cooked for avoiding recent repeats and building statistics.

```yaml
version: 1
lastUpdated: datetime

meals:
  - date: date
    name: string (dish name)
    cuisine: string
    region: string|null
    weekFile: string (reference to week file, e.g., "2026-02-02.md")
    rating: integer|null
    notes: string|null
    tags: string[]

statistics:
  totalMealsCooked: integer
  cuisineBreakdown: { cuisine: count }
  averageRating: float
  topRatedMeals: string[]
  recentCuisines: string[] (last 4 weeks)
```

### Favourites & Failures

Track dishes to repeat or avoid. References are by name (not ID, since recipes are embedded in week files).

```yaml
# favourites.yaml
version: 1
meals:
  - name: string (dish name)
    cuisine: string
    region: string|null
    addedAt: datetime
    timesCooked: integer
    lastCooked: date
    weekFile: string|null (original week file for reference)
    notes: string|null

# failures.yaml  
version: 1
meals:
  - name: string (dish name)
    cuisine: string
    reason: string
    date: date
    avoidUntil: date|null (null = permanent)
```

---

## Theme Research & Cultural Immersion

Every meal in Feast is more than just food — it's a window into a place. The theme research process ensures each meal feels like a genuine cultural experience.

### Regional Specificity

Don't stop at country level. Drill down:
- **Bad:** "Thai food"
- **Good:** "Northern Thai, Chiang Mai style"

The more specific the origin, the richer the experience.

### What Gets Researched

For each meal, research and embed the following directly into the week plan:

1. **The Place**
   - Brief history of the region (evocative, not encyclopedic)
   - What's happening there now (current events, seasonal context)
   - What the region is famous for beyond food
   - Social and cultural context

2. **The Dish**
   - Origin story (where it came from, how it evolved)
   - Cultural significance (when eaten, by whom, what it means)
   - Modern context (street food? home cooking? celebration?)

3. **The Soundtrack** (1-2 hours, curated)
   - Contemporary hits (what people there listen to NOW)
   - Classic/traditional (timeless sounds from the region)
   - Ordered tracklist with an arc (cooking → eating → wind-down)
   - Links to Spotify/YouTube

4. **Setting the Scene**
   - How the dish would be served locally
   - Drinks pairings
   - Atmosphere suggestions

All of this content is embedded directly in the weekly plan file — there are no separate theme or recipe files.

### Music Curation Guidelines

**DO NOT** just search "[Cuisine] playlist" on Spotify. Those are generic compilations for Western audiences.

Instead:
- Search local charts and streaming data for contemporary hits
- Research legendary artists from the specific region
- Look for local genres (not just international pop)
- Mix contemporary and classic
- Build a journey with an arc
- Aim for 1-2 hours total

See [references/theme-research.md](../references/theme-research.md) for detailed research guidance.

---

## Price Checking & Smart Shopping

Feast helps users shop smart by checking prices across their available stores.

### When to Check

**Always check:**
- Proteins (most expensive items)
- Specialty ingredients
- Items over £5 (or regional equivalent)
- Bulk items where savings multiply

**Skip checking:**
- Storecupboard staples (minimal variation)
- Very cheap items (not worth the time)
- Quality-critical items where cheapest isn't best

### The Process

1. **Flag target ingredients** (top 3-5 most expensive)
2. **Check prices** across user's listed stores
3. **Note deals** (multi-buy, loyalty cards, temporary offers)
4. **Recommend strategy:**
   - Single store (convenience)
   - Split (if savings significant)
   - Deal-driven (if specific offers worth chasing)

### Shopping List Output

Price guidance integrated into the shopping list:
- Key deals highlighted
- Store recommendations per item or category
- Quality notes where cheapest isn't best
- Disclaimer about price accuracy

See [references/price-checking.md](../references/price-checking.md) for detailed guidance.

---

## Conversion Reference

Baked-in conversions for recipe regionalisation:

### Volume
| US | UK | Metric |
|----|-----|--------|
| 1 cup | - | 240ml |
| 1 tbsp | 1 tbsp (15ml) | 15ml |
| 1 tsp | 1 tsp (5ml) | 5ml |
| 1 fl oz | 1 fl oz (28ml) | 30ml |

Note: US tbsp = 14.8ml, UK tbsp = 15ml, AU tbsp = 20ml

### Weight
| Imperial | Metric |
|----------|--------|
| 1 oz | 28g |
| 1 lb | 454g |

### Temperature
| Gas Mark | °C | °F | Description |
|----------|-----|-----|-------------|
| 1 | 140 | 275 | Very low |
| 2 | 150 | 300 | Low |
| 3 | 160 | 325 | Moderately low |
| 4 | 180 | 350 | Moderate |
| 5 | 190 | 375 | Moderately hot |
| 6 | 200 | 400 | Hot |
| 7 | 220 | 425 | Hot |
| 8 | 230 | 450 | Very hot |
| 9 | 240 | 475 | Very hot |

---

## Notification System

Feast uses OpenClaw's cron system to send reminders at key moments in the weekly cadence.

### Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Cron Job Fires                          │
│                           │                                 │
│                           ▼                                 │
│              ┌─────────────────────────┐                    │
│              │   agentTurn payload     │                    │
│              │   (isolated session)    │                    │
│              └───────────┬─────────────┘                    │
│                          │                                  │
│                          ▼                                  │
│              ┌─────────────────────────┐                    │
│              │  Read profile.yaml      │                    │
│              │  → notifications config │                    │
│              └───────────┬─────────────┘                    │
│                          │                                  │
│            ┌─────────────┼─────────────┐                    │
│            ▼             ▼             ▼                    │
│     ┌──────────┐  ┌──────────┐  ┌──────────┐               │
│     │ Channel  │  │ Channel  │  │  Push    │               │
│     │(telegram)│  │(webchat) │  │(optional)│               │
│     └──────────┘  └──────────┘  └──────────┘               │
└─────────────────────────────────────────────────────────────┘
```

### Why agentTurn, Not systemEvent

Cron jobs use `agentTurn` payloads instead of `systemEvent` because:

1. **systemEvent** only injects text into the chat session — users won't see it unless actively watching
2. **agentTurn** spawns an isolated agent that can use tools to deliver notifications via the user's preferred channel

### Supported Channels

| Channel | Method | Requirement |
|---------|--------|-------------|
| `auto` | Detect from session context | None |
| `telegram` | OpenClaw message tool | Telegram configured |
| `discord` | OpenClaw message tool | Discord configured |
| `signal` | OpenClaw message tool | Signal configured |
| `webchat` | Session output | None |

### Push Notifications (Optional)

For mobile push independent of chat:

| Method | Implementation | Requirement |
|--------|---------------|-------------|
| Pushbullet | External skill | pushbullet-notify skill installed |
| ntfy | HTTP POST to ntfy.sh | Topic configured in profile |

Push notifications supplement the primary channel; they don't replace it.

### Timing Behaviour

Cron jobs use `wakeMode: "next-heartbeat"`, meaning:
- Jobs execute on the next heartbeat after their scheduled time
- With default 1-hour heartbeat, notifications may arrive up to 1 hour late
- Acceptable for meal planning; not suitable for time-critical alerts

### Profile Schema (notifications section)

```yaml
schedule:
  notifications:
    channel: string           # auto, telegram, discord, signal, webchat
    push:
      enabled: boolean
      method: string|null     # pushbullet, ntfy, or null
      ntfy:
        topic: string|null
        server: string        # default: https://ntfy.sh
    quietHoursStart: string   # HH:MM format
    quietHoursEnd: string     # HH:MM format
```

---

## Technical Requirements

- **Importable** — Works when installed on any OpenClaw instance
- **Stateless skill** — All user data lives in workspace, not skill
- **Version controlled** — Git, semantic versioning
- **Well documented** — Onboarding, workflows, schemas all documented
- **Tested** — Scripts tested, templates validated


### references/conversions.md

# Unit Conversions Reference

Standard conversions for recipe regionalisation.

## Temperature

| Gas Mark | Celsius | Fahrenheit | Description |
|----------|---------|------------|-------------|
| ¼ | 110°C | 225°F | Very cool |
| ½ | 120°C | 250°F | Very cool |
| 1 | 140°C | 275°F | Cool |
| 2 | 150°C | 300°F | Cool |
| 3 | 160°C | 325°F | Moderately cool |
| 4 | 180°C | 350°F | Moderate |
| 5 | 190°C | 375°F | Moderately hot |
| 6 | 200°C | 400°F | Hot |
| 7 | 220°C | 425°F | Hot |
| 8 | 230°C | 450°F | Very hot |
| 9 | 240°C | 475°F | Very hot |
| 10 | 260°C | 500°F | Extremely hot |

### Quick Conversion

**Celsius to Fahrenheit:** °F = (°C × 9/5) + 32  
**Fahrenheit to Celsius:** °C = (°F - 32) × 5/9

## Weight

| Metric | Imperial |
|--------|----------|
| 15g | ½ oz |
| 25g | 1 oz |
| 50g | 2 oz |
| 75g | 3 oz |
| 100g | 3½ oz |
| 150g | 5 oz |
| 200g | 7 oz |
| 250g | 9 oz |
| 300g | 10½ oz |
| 350g | 12 oz |
| 400g | 14 oz |
| 450g | 1 lb |
| 500g | 1 lb 2 oz |
| 750g | 1 lb 10 oz |
| 1 kg | 2 lb 4 oz |

### Quick Conversion

**Grams to ounces:** oz = g × 0.035  
**Ounces to grams:** g = oz × 28.35

## Volume

### Liquid

| Metric | Imperial | US Cups |
|--------|----------|---------|
| 30ml | 1 fl oz | ⅛ cup |
| 60ml | 2 fl oz | ¼ cup |
| 90ml | 3 fl oz | ⅓ cup |
| 120ml | 4 fl oz | ½ cup |
| 150ml | 5 fl oz (¼ pint) | ⅔ cup |
| 180ml | 6 fl oz | ¾ cup |
| 240ml | 8 fl oz | 1 cup |
| 300ml | 10 fl oz (½ pint) | 1¼ cups |
| 450ml | 15 fl oz (¾ pint) | 2 cups |
| 600ml | 20 fl oz (1 pint) | 2½ cups |
| 1 litre | 35 fl oz | 4¼ cups |

### Spoons

| Metric | UK/US | Australia |
|--------|-------|-----------|
| 5ml | 1 tsp | 1 tsp |
| 15ml | 1 tbsp | ¾ tbsp |
| 20ml | 1⅓ tbsp | 1 tbsp |

**Note:** Australian tablespoons are 20ml, not 15ml.

## Common Ingredients by Volume to Weight

For recipes that use cups, approximate weight conversions:

| Ingredient | 1 Cup | Notes |
|------------|-------|-------|
| All-purpose flour | 125g | Spooned, levelled |
| Bread flour | 130g | |
| Sugar (granulated) | 200g | |
| Sugar (brown, packed) | 220g | |
| Sugar (powdered) | 120g | |
| Butter | 225g | 2 sticks |
| Rice (uncooked) | 185g | |
| Oats | 90g | |
| Honey | 340g | |
| Milk | 245g | |
| Cream | 235g | |
| Yogurt | 245g | |
| Grated cheese | 100g | |

## Pan Sizes

| Description | Metric | Imperial |
|-------------|--------|----------|
| Small | 20cm | 8 inch |
| Medium | 23cm | 9 inch |
| Large | 25cm | 10 inch |
| Loaf tin | 23 × 13cm | 9 × 5 inch |
| Square tin | 20cm | 8 inch |
| Baking tray | 33 × 23cm | 13 × 9 inch |

## Conversion Functions

### For Scripts

```python
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def grams_to_oz(g):
    return g * 0.03527

def oz_to_grams(oz):
    return oz * 28.35

def ml_to_cups(ml):
    return ml / 240

def cups_to_ml(cups):
    return cups * 240
```

### Gas Mark Lookup

```python
GAS_MARKS = {
    0.25: (110, 225),
    0.5: (120, 250),
    1: (140, 275),
    2: (150, 300),
    3: (160, 325),
    4: (180, 350),
    5: (190, 375),
    6: (200, 400),
    7: (220, 425),
    8: (230, 450),
    9: (240, 475),
    10: (260, 500),
}

def gas_to_celsius(gas):
    return GAS_MARKS.get(gas, (180, 350))[0]

def gas_to_fahrenheit(gas):
    return GAS_MARKS.get(gas, (180, 350))[1]
```

### references/cuisines/README.md

# Cuisine Guides

This folder contains research guides for authentic cuisine preparation.

## Structure

Each cuisine gets its own file:

```
cuisines/
├── README.md (this file)
├── thai.md
├── japanese.md
├── italian.md
├── indian.md
├── greek.md
├── vietnamese.md
├── mexican.md
├── korean.md
└── ... (added as researched)
```

## Per-Cuisine Template

Each file should include:

1. **Overview** — Brief cultural context
2. **Key Ingredients** — Pantry staples for this cuisine
3. **Key Techniques** — Common cooking methods
4. **Regional Variations** — Different styles within the cuisine
5. **Authentic Sources** — Where to find real recipes (not Westernised)
6. **Music** — Contemporary and classic artists/genres
7. **Cultural Events** — Associated festivals and celebrations
8. **Common Mistakes** — What to avoid
9. **Substitutions** — When authentic ingredients aren't available

## Research Guidelines

When researching a cuisine:

1. **Search in the original language** where possible
2. **Prioritise native sources** over English food blogs
3. **Note dietary traditions** (e.g., no beef in Hindu cuisines)
4. **Find actual music** from the region, not "world music" compilations
5. **Check contemporary culture** — what's popular now, not just traditional

## Building This Library

Cuisines are added as they're used. Each week's planning may add new research.

Don't try to complete this all at once — let it grow organically with real usage.

### references/events.md

# Cultural Events Calendar

Food-relevant cultural events and celebrations for themed meal planning.

## How to Use

When planning a week, check upcoming events, personal to the user, cultural, historical etc. These provide excellent themes with built-in cultural context, traditional foods, and music associations.

## Major Events by Month

### January
- **New Year's Day** (1st) — Global, varies by culture
- **Orthodox Christmas** (7th) — Russia, Serbia, etc.
- **Lunar New Year** (varies, Jan/Feb) — China, Vietnam, Korea, etc.
- **Burns Night** (25th) — Scotland

### February
- **Lunar New Year** (if not January)
- **Shrove Tuesday/Mardi Gras** (varies) — UK pancakes, US/FR celebrations
- **Valentine's Day** (14th) — Romantic dinner themes

### March
- **St David's Day** (1st) — Wales
- **Holi** (varies) — India
- **St Patrick's Day** (17th) — Ireland
- **Nowruz** (20th/21st) — Persian New Year

### April
- **Easter** (varies) — Christian cultures worldwide
- **Passover** (varies) — Jewish
- **Songkran** (13th-15th) — Thai New Year
- **St George's Day** (23rd) — England

### May
- **Cinco de Mayo** (5th) — Mexico/Mexican-American
- **Vesak** (varies) — Buddhist
- **Eid al-Fitr** (varies) — Islamic

### June
- **Dragon Boat Festival** (varies) — China
- **Midsummer** (varies, ~21st) — Scandinavian
- **St Jean Baptiste** (24th) — Quebec/French Canadian

### July
- **Independence Day** (4th) — USA
- **Bastille Day** (14th) — France
- **Eid al-Adha** (varies) — Islamic

### August
- **Obon** (varies, mid-Aug) — Japan
- **Raksha Bandhan** (varies) — India
- **Krishna Janmashtami** (varies) — India

### September
- **Rosh Hashanah** (varies) — Jewish New Year
- **Mid-Autumn Festival** (varies) — China, Vietnam
- **Oktoberfest begins** (late Sept) — Germany

### October
- **Diwali** (varies) — India
- **Sukkot** (varies) — Jewish
- **Halloween** (31st) — Western

### November
- **Día de los Muertos** (1st-2nd) — Mexico
- **Guy Fawkes Night** (5th) — UK
- **Thanksgiving** (4th Thursday) — USA
- **St Andrew's Day** (30th) — Scotland

### December
- **Hanukkah** (varies) — Jewish
- **Christmas** (25th) — Christian/Western
- **Kwanzaa** (26th-Jan 1st) — African-American
- **New Year's Eve** (31st) — Global

## Using Events for Themes

When an event approaches:

1. **Research traditional foods** — What's eaten and why
2. **Understand the significance** — Don't be tone-deaf
3. **Find respected authentic recipes** — From native sources with good reviews
4. **Match music** — Traditional and contemporary
5. **Consider appropriateness** — Some events may not suit all users

## Notes

- Dates marked "varies" change yearly (lunar calendar, etc.)
- This is not exhaustive — add events as relevant to users
- Always research before planning — avoid stereotypes and mistakes
- Do not invent events or cuisines

### references/nutrition.md

# Nutrition Guidelines

Guidance for balanced meal planning across dietary phases. Other phases or diets can be added as required during onboarding.

## Dietary Phases

### Maintenance
- **Goal:** Stable weight, balanced nutrition
- **Approach:** Eat at maintenance calories, varied diet
- **Focus:** All food groups represented weekly

### Weight Loss
- **Goal:** Gradual, sustainable fat loss
- **Approach:** Moderate calorie deficit (300-500 kcal below maintenance)
- **Focus:** 
  - High protein to preserve muscle
  - High fibre for satiety
  - Reduce but don't eliminate carbs/fats
  - Avoid crash diets

### Weight Gain / Muscle Building
- **Goal:** Lean mass gain
- **Approach:** Moderate surplus (200-400 kcal above maintenance)
- **Focus:**
  - High protein (1.6-2.2g per kg bodyweight)
  - Adequate carbs for training
  - Time meals around activity

## Weekly Balance

Across a week of meals, aim for variety:

### Proteins
- 2-3 poultry dishes
- 1-2 fish/seafood dishes
- 1-2 vegetarian/plant-based dishes
- 0-1 red meat dishes (or more if preferred)

### Vegetables
- Different colours across the week (eat the rainbow)
- Mix of raw and cooked
- Aim for 5+ portions daily

### Carbohydrates
- Variety of sources: rice, pasta, bread, potatoes, grains
- Include wholegrains where possible
- Portion control for weight loss

### Fats
- Include healthy fats: olive oil, nuts, avocado, oily fish
- Moderate saturated fats
- Avoid trans fats

## Portion Guidance

### Standard Portions (per person)
| Food | Portion |
|------|---------|
| Meat/fish | 120-150g raw |
| Rice/pasta (dry) | 75-100g |
| Vegetables | 150-200g |
| Potatoes | 200-250g |
| Bread | 2 slices |
| Cheese | 30g |
| Oil for cooking | 1 tbsp |

### Adjustments
- **OMAD (one meal a day):** Double portions
- **Weight loss:** Reduce carb portions by 25%
- **High activity:** Increase carb portions by 25%
- **Multiple people:** Multiply base portions

## Calorie Estimates by Cuisine

Rough estimates for typical home-cooked portions:

| Cuisine | Light Dish | Medium Dish | Heavy Dish |
|---------|------------|-------------|------------|
| Thai | 400-500 kcal | 550-700 kcal | 700-900 kcal |
| Japanese | 350-450 kcal | 500-650 kcal | 650-800 kcal |
| Indian | 450-550 kcal | 600-800 kcal | 800-1000 kcal |
| Italian | 450-550 kcal | 600-800 kcal | 800-1000 kcal |
| Greek | 400-500 kcal | 550-700 kcal | 700-900 kcal |
| Mexican | 450-550 kcal | 600-800 kcal | 800-1000 kcal |

*These are estimates. Actual calories depend on ingredients and portions.*

## Red Flags

Alert the user if:
- Same cuisine 3+ times in a week (lack of variety)
- No vegetables in 2+ consecutive days
- No protein source in a meal
- All meals are "heavy" in a weight-loss phase
- Same protein source 4+ times in a week

## Special Considerations

### Vegetarian/Vegan Meals
- Ensure complete proteins (combine legumes + grains)
- Consider B12 (fortified foods or supplements)
- Iron sources: legumes, dark leafy greens, fortified cereals

### Low-Carb
- Focus on protein + vegetables + healthy fats
- Cauliflower rice, courgette noodles as substitutes
- Watch portion sizes on nuts/cheese

### High-Protein
- Lean meats, fish, eggs, Greek yogurt, legumes
- Can add protein powder to smoothies/oats
- Cottage cheese as snack option

### references/onboarding.md

# Feast Onboarding

Guide for onboarding a new user to Feast.

## Overview

Onboarding creates a user profile that personalises the entire Feast experience. Take time to get this right — it's the foundation for everything.

## The Conversation

Keep it natural and friendly. Don't interrogate. Explain why each question matters.

### 1. Welcome & Explain

> "Let's set up Feast — your personal meal planning system. I'll ask a few questions to understand how you like to eat, then I can start planning meals that actually work for you."

### 2. Location (Required)

**Why:** Determines seasonality, units, available stores, cultural context.

> "Where are you based? Country is enough, but if you want hyper-local seasonal produce, I can note your region too."

Store as ISO country code (GB, US, DE, FR, AU, etc.).

### 3. Household Size (Required)

**Why:** Determines portions, shopping quantities.

> "How many people are you cooking for? Just yourself, or feeding others too?"

Also check for special cases:
- OMAD (one meal a day) — needs portion multiplier
- Batch cooking — cook once, portion twice

### 4. Week Structure (Required)

**Why:** Determines the planning and shopping cadence.

> "Let's talk about your week. When does your week feel like it starts — Sunday or Monday?"

> "How many days a week do you actually want to cook? Six? Seven? Less?"

> "Do you have a cheat day — a day you order in or eat out? Is it fixed or flexible?"

### 5. Dietary Requirements (Required)

**Why:** Safety first, health second. Be sensitive to religious constraints, halal, kosher etc.

> "Any allergies or dietary restrictions I absolutely need to know about? Things that would make you ill, not just things you don't fancy."

> "Are you in a particular dietary phase right now? Weight loss, maintenance, building muscle? Or just 'eating well'?"

> "Are you following a vegan or vegetarian diet?"

> "Does your faith restrict certain foods?" 

If weight loss/gain: ask about calorie targets (if they track) or just note the phase.

### 6. Cooking Setup (Important)

**Why:** Can't suggest slow cooker recipes if they don't have one.

> "What's your kitchen like? The usual oven and hob? Anything extra — air fryer, slow cooker, instant pot, fancy gadgets?"

> "How confident are you in the kitchen? Happy to try anything, or prefer foolproof recipes?"

> "How much time do you usually have for cooking? Quick weeknight meals, or happy to spend an hour?"

### 7. Preferences (Nice to Have)

**Why:** Makes recommendations better.

> "Spice — how hot do you like it? Be honest."

> "Any cuisines you particularly love? Or any you just don't enjoy?"

> "How adventurous are you? Stick to comfort food, or excited to try something completely new?"

> "Budget — strict limit, or just be sensible?"

> "Which supermarkets can you easily get to?"

### 8. Units (Required)

**Why:** Recipes must be readable.

> "Last one: how do you like your recipes? Celsius or Fahrenheit? Grams or ounces? Cups or millilitres?"

UK default: Celsius, metric, ml.  
US default: Fahrenheit, imperial, cups.

### 9. Notification Preferences (Required)

**Why:** Feast needs to remind users at the right times via the right channel.

> "How should I remind you about meal planning? I can use whatever channel you prefer — Telegram, Discord, or just here in the chat."

Ask about channel preference:
- `auto` — Use whatever channel they're currently talking on
- Specific channel — telegram, discord, signal, webchat, etc.

> "What times work for you? I'll need to ping you for:
> - Planning (usually Thursday evening)
> - Present and confirm the plan (Friday evening)
> - Shopping list (Firday night / Saturday morning)
> - Daily meal reveals (afternoon)
> - End of week review (Sunday evening)"

Get preferred times:
- Default to sensible times (18:00, 10:00, 15:00, 20:00)
- Adjust to their schedule
- Ask about quiet hours (when NOT to notify)

> "Any times I should never disturb you? Late night, early morning?"

Store in profile under `schedule.notifications` and `schedule.reminders`.

### 10. Set Up Cron Jobs

After saving the profile, create the recurring reminders using the cron tool.

#### Schedule Calculation

```python
# Calculate actual days based on weekStart
# If weekStart = "sunday":
#   planning = Thursday (day -3)
#   confirmation = Friday (day -2)
#   shopping = Saturday (day -1)
#   week starts Sunday (day 0)
#   review = Saturday (day 6)

# Example cron expressions (adjust times from profile):
# Planning: "0 18 * * 4" (Thursday 18:00)
# Confirmation: "0 18 * * 5" (Friday 18:00)
# Shopping: "0 10 * * 6" (Saturday 10:00)
# Daily reveals: Need one per cooking day
# Review: "0 20 * * 6" (Saturday 20:00 if week ends Sat)
```

#### Cron Job Configuration

**Important:** Use `agentTurn` payloads, not `systemEvent`. This ensures notifications are actually delivered to the user via their preferred channel.

Each cron job should be configured as:

```yaml
sessionTarget: "isolated"
payload:
  kind: "agentTurn"
  message: |
    Send a Feast notification.
    
    **Title:** 🍽️ Feast
    **Body:** [specific message for this reminder]
    
    **Delivery Instructions:**
    1. Read the user's profile at workspace/meals/profile.yaml
    2. Check schedule.notifications.channel for their preference
    3. Deliver the notification:
    
       **If channel is "telegram", "discord", or "signal":**
       Use the message tool with action=send and channel=[channel]
       
       **If channel is "webchat" or "auto":**
       Simply output the notification text — it will be delivered to the session
       
       **If push notifications are enabled** (schedule.notifications.push.enabled = true):
       Check schedule.notifications.push.method and send accordingly:
       
       • "pushbullet": Run the pushbullet-notify skill script if available:
         python3 [workspace]/skills/pushbullet-notify/scripts/send_notification.py -t "[title]" -b "[body]"
       
       • "ntfy": POST to ntfy.sh topic (if configured in profile)
       
       If push method is configured but fails, fall back to the channel setting.
    
    4. Confirm the notification was sent.
```

#### Reminder Messages

Create jobs with these specific messages:

1. **Planning reminder**
   ```yaml
   name: "Feast: Planning"
   schedule: { kind: "cron", expr: "0 18 * * 4", tz: "<user timezone>" }
   # Body: "Time to plan next week's meals! Say 'let's plan meals' when you're ready."
   ```

2. **Confirmation reminder**
   ```yaml
   name: "Feast: Confirmation"
   # Body: "Your meal plan is ready for review. Say 'confirm meal plan' to see it and make any changes."
   ```

3. **Shopping list reminder**
   ```yaml
   name: "Feast: Shopping List"
   # Body: "Shopping list is ready! Say 'show shopping list' to review and plan your shop."
   ```

4. **Daily reveal** (create one for each cooking day)
   ```yaml
   name: "Feast: Daily Reveal"
   # Body: "Ready for today's reveal? Say 'what's for dinner?' to find out what's cooking!"
   ```

5. **Morning hint** (if enabled, morning of cooking days)
   ```yaml
   name: "Feast: Morning Hint"
   # Body: "Good morning! Today's cooking adventure awaits... check in this afternoon for the full reveal!"
   ```

6. **Week review**
   ```yaml
   name: "Feast: Week Review"
   # Body: "How was this week's cooking? Say 'review meals' to rate your dishes and capture what worked!"
   ```

**Store the cron job IDs** in `profile.schedule.cronJobs` so they can be updated or removed later.

### 11. Confirm & Save

Read back a summary:

> "Okay, let me make sure I've got this right..."

Then save to `workspace/meals/profile.yaml`.

## Post-Onboarding

### 1. Create the workspace structure

Create all necessary files and folders:
   ```
   workspace/meals/
   ├── profile.yaml
   ├── history.yaml (empty)
   ├── favourites.yaml (empty)
   ├── failures.yaml (empty)
   └── weeks/
   ```

### 2. Ensure reference files exist for user's location

Based on the user's country, check that the seasonality guide exists:
- UK → `references/seasonality/uk.md` (included)
- US → `references/seasonality/us.md` (create if needed)
- Other → Create basic guide or note as limitation

If the seasonality guide for their region doesn't exist, either:
1. Create a basic one during onboarding
2. Note that seasonal suggestions will be limited
3. Offer to research and create one later

The nutrition guide (`references/nutrition.md`) is universal and already included.

### 3. Create cron jobs for all reminders (see step 10).

3. **Confirm everything is set up:**
   > "All set! Here's what I've scheduled:
   > - Planning reminder: Thursdays at 6pm
   > - Plan confirmation: Fridays at 6pm
   > - Shopping list: Saturdays at 10am
   > - Daily reveals: 3pm on cooking days
   > - Week review: Saturday at 8pm
   >
   > I'll message you on [channel]. You can change any of this anytime."

4. **First plan:**
   > "Want to plan your first week now, or shall we wait for Thursday?"

## Managing Schedules Later

Users can adjust their schedule anytime:

- "Change my planning reminder to 7pm"
- "Turn off morning hints"
- "Move my reminders to Telegram"

When updating:
1. Remove old cron job(s) using stored ID
2. Create new cron job(s) with updated settings
3. Update profile with new job IDs

## Removing Feast

If a user wants to stop using Feast:
1. Remove all cron jobs using stored IDs
2. Optionally archive their data
3. Clean up workspace/meals/ folder

### references/price-checking.md

# Price Checking Guide

How to find deals and optimise shopping costs.

## Philosophy

Cooking should be accessible. Part of Feast's intelligence is helping users shop smart — not just generating a list, but helping them get value for money without sacrificing quality.

**The goal:** Identify where the user can save meaningful money, especially on expensive items, without making shopping a chore.

## When to Price Check

### Always Check
- **Proteins** — Often the most expensive items (meat, fish, quality plant proteins)
- **Specialty ingredients** — Anything not in a regular shop
- **Large quantities** — Where savings multiply
- **Items over £5** (or regional equivalent)

### Skip Checking
- **Storecupboard staples** — Oil, salt, basic spices (prices don't vary much)
- **Very cheap items** — A single onion, garlic bulb (not worth the research time)
- **Quality-critical items** — Sometimes fresh herbs, good cheese — where cheapest isn't best

## The Process

### 1. Identify Target Ingredients

From the shopping list, flag:
- **Top 3-5 most expensive items** (usually proteins, cheese, specialty items)
- **Any items over £5** (or local threshold)
- **Bulk items** (rice, pasta in quantity — savings multiply)
- **Items user is price-sensitive about** (learn from their feedback)

### 2. Check Across User's Stores

The user's profile lists their accessible stores. For each flagged item:

**Search patterns:**
- "[Store name] [ingredient]" — direct product search
- "[Store name] offers this week" — check current promotions
- Store websites/apps where possible — most accurate

**Quick store check (under 5 mins):**
- Check 2-3 stores for top 3 items
- Note obvious deals or big price differences
- Good enough for most weeks

**Full store check (10-15 mins):**
- Check all user's stores for flagged items
- Compare unit prices (price per kg, per 100g)
- Note multi-buy offers
- Worth it for expensive weeks or strict budgets

### 3. UK Stores Quick Reference (update for other regions as appropriate)

| Store | Best For | Notes |
|-------|----------|-------|
| **Tesco** | All-rounder | Check Clubcard prices (significant savings) |
| **Sainsbury's** | Quality + range | Nectar prices, good substitutes |
| **Asda** | Budget basics | Often cheapest for staples |
| **Morrisons** | Meat + fish | Good butcher counter, quality proteins |
| **Lidl** | Weekly specials | Great value but limited stock, check Thursday offers |
| **Aldi** | Weekly specials | Similar to Lidl, check Sunday/Thursday offers |
| **Waitrose** | Quality | Premium pricing, but quality reflects it |
| **M&S** | Convenience | Premium, but "Remarksable" range is good value |
| **Co-op** | Convenience | Local but pricier, member offers |
| **Iceland** | Frozen | Good for frozen proteins, bulk |

**Discount store notes:**
- Lidl and Aldi offers change weekly and have limited stock
- Worth checking but don't rely on availability
- Go early for best selection on offer items

### 4. Compare and Recommend

For each checked item, note:
- **Cheapest option:** Store + price
- **Best value option:** May differ if quality matters
- **Deal alert:** Any current offers or multi-buys worth highlighting
- **Caveats:** "May sell out", "Clubcard price only", etc.

### 5. Shopping Strategy

Based on findings, suggest one of:

**Single store strategy:**
> "Do the whole shop at Tesco — best overall value this week."

**Split strategy:**
> "Proteins at Aldi (save £4), everything else at Tesco for convenience."

**Deal-driven strategy:**
> "Lidl has salmon at half price — worth a quick stop before your main shop."

Consider:
- User's time (is a second stop worth £3 savings?)
- User's preference (some people hate multi-store shopping)
- Actual savings (don't split for £1 difference)

## Shopping List Format with Prices

When presenting the shopping list, integrate price guidance:

```markdown
## 🥩 Proteins

- [ ] Chicken thighs, 500g — **~£3.50**  
  💰 *Best: Aldi (£2.99) or Tesco Clubcard (£3.00)*
  
- [ ] Salmon fillets, 2x — **~£5.00**  
  ⭐ *Deal: Sainsbury's 2-for-£8 this week*

## 🥬 Vegetables

- [ ] Broccoli, 1 head — ~£1.00
- [ ] Peppers, 3 pack — ~£1.50  
  💰 *Cheaper loose at Aldi*
```

Use icons sparingly:
- 💰 = Notable saving available
- ⭐ = Deal/offer worth grabbing
- ⚠️ = Stock warning (Lidl/Aldi offers)

## Price Data Limitations

**Be honest about limitations:**
- Prices change frequently (especially proteins)
- Online prices may differ from in-store
- Offers expire mid-week
- Stock varies by location
- Quality varies (cheap chicken might be poor quality)

**Always include:**
> "Prices checked [date]. Verify in-store — prices and availability may vary."

## Multi-Store Strategy Guidance

### Recommend multi-store when:
- Savings are significant (>£5 total difference)
- Stores are convenient to each other
- User has indicated they're happy to shop around
- There's a standout deal worth grabbing

### Recommend single-store when:
- Savings are marginal (<£3 difference)
- User has indicated time-poor or convenience-focused
- Quality concerns at cheapest store
- Deals require bulk buying user doesn't need

## Learning User Preferences

Track over time:
- Which stores they actually use (vs what they listed)
- Feedback on price recommendations
- Whether they follow multi-store suggestions
- Items where they prefer quality over price

Update recommendations based on behaviour, not just initial profile.

## Time Budget

- **Quick check (5-10 mins):** Top 3 items, 2-3 stores — sufficient for most weeks
- **Standard check (10-15 mins):** All flagged items, all stores — for expensive weeks
- **Budget week (15-20 mins):** Deep comparison, unit prices, offers — for strict budget periods

Default to quick check. Only go deeper if:
- User is on a strict budget
- It's an expensive week (specialty ingredients, entertaining)
- User has asked for extra attention to costs

## UK Supermarket Price Tracking Resources

Some useful tools (update for regional variance as needed):
- **Trolley.co.uk** — Compares prices across major supermarkets
- **MySupermarket** (deprecated but alternatives exist)
- **Store apps** — Tesco, Sainsbury's apps show current prices and offers
- **HotUKDeals** — Community-posted supermarket deals

Don't over-rely on these — a quick manual check of 2-3 stores is often faster and more reliable.

## Example: Price Check in Action

**Flagged items for the week:**
1. Lamb mince, 500g (expensive protein)
2. King prawns, 200g (specialty, pricey)
3. Parmesan, 100g (quality cheese)

**Quick check (8 mins):**

| Item | Tesco | Sainsbury's | Aldi | Recommendation |
|------|-------|-------------|------|----------------|
| Lamb mince 500g | £4.50 | £4.75 | £3.79 | Aldi |
| King prawns 200g | £4.00 | £4.50 | £3.49 | Aldi (if in stock) |
| Parmesan 100g | £3.00 | £2.80 | £2.29 | Aldi for value, Sainsbury's for quality |

**Recommendation:**
> "Aldi for proteins this week (save ~£2.50). They also have parmesan cheaper, but Sainsbury's/Tesco Parmigiano-Reggiano is noticeably better quality if you prefer. Rest of the shop at your usual store."

### references/seasonality/README.md

# Seasonality Guides

Location-aware seasonal produce information.

## Structure

```
seasonality/
├── README.md (this file)
├── uk.md
├── us.md (with regional variants)
├── eu.md (with country variants)
├── au.md
└── ... (added as needed)
```

## Per-Region Content

Each file includes:

1. **Monthly produce calendar** — What's in season when
2. **Key seasonal highlights** — The stars of each season
3. **Preservation notes** — What can be frozen/preserved
4. **Sourcing notes** — Farmers markets, local options

## Why Seasonality Matters

- **Quality** — In-season produce tastes better
- **Cost** — Usually cheaper when abundant
- **Environment** — Less transport, less storage
- **Variety** — Forces natural rotation through the year

## Not Dogmatic

Feast uses seasonality as a preference, not a rule. Not every ingredient in a meal needs to be in season — that would be overly restrictive. But when choosing between options, prefer seasonal.

## Building This Library

Start with the user's location. Add other regions as users from those areas are onboarded.

### references/seasonality/uk.md

# UK Seasonal Produce Guide

What's in season throughout the year in the United Kingdom.

## How to Use

When planning meals, prefer seasonal produce where practical. This guide shows peak seasons — many items are available year-round but are best (and often cheapest) in season.

## Monthly Calendar

### January
**Vegetables:** Brussels sprouts, cabbage, cauliflower, celeriac, chicory, Jerusalem artichokes, kale, leeks, parsnips, purple sprouting broccoli (late), swede, turnips
**Fruit:** Apples (stored), pears (stored), rhubarb (forced)

### February  
**Vegetables:** Brussels sprouts, cabbage, cauliflower, celeriac, chicory, kale, leeks, parsnips, purple sprouting broccoli, swede
**Fruit:** Rhubarb (forced)

### March
**Vegetables:** Cauliflower, kale, leeks, purple sprouting broccoli, spring greens, spring onions
**Fruit:** Rhubarb

### April
**Vegetables:** Asparagus (starts), purple sprouting broccoli, radishes, rocket, spinach, spring greens, spring onions, watercress
**Fruit:** Rhubarb

### May
**Vegetables:** Asparagus, broad beans, Jersey Royal potatoes, new potatoes, radishes, rocket, spinach, spring onions, watercress
**Fruit:** Rhubarb, strawberries (start)

### June
**Vegetables:** Asparagus (ends), broad beans, courgettes, new potatoes, peas, radishes, runner beans, samphire, spinach
**Fruit:** Cherries, gooseberries, raspberries, strawberries

### July
**Vegetables:** Aubergines, beetroot, broad beans, carrots, courgettes, cucumber, fennel, French beans, lettuce, new potatoes, peas, radishes, runner beans, tomatoes
**Fruit:** Blackcurrants, blueberries, cherries, gooseberries, raspberries, redcurrants, strawberries

### August
**Vegetables:** Aubergines, beetroot, carrots, courgettes, cucumber, fennel, French beans, lettuce, marrow, peppers, potatoes, runner beans, sweetcorn, tomatoes
**Fruit:** Blackberries, blueberries, damsons, greengages, plums, raspberries, strawberries

### September
**Vegetables:** Aubergines, beetroot, broccoli, butternut squash, carrots, courgettes, kale, leeks, lettuce, marrow, onions, parsnips, peppers, potatoes, pumpkins, runner beans, sweetcorn, tomatoes, turnips
**Fruit:** Apples, blackberries, damsons, elderberries, pears, plums, raspberries

### October
**Vegetables:** Beetroot, broccoli, Brussels sprouts, butternut squash, cabbage, carrots, cauliflower, celeriac, kale, leeks, onions, parsnips, potatoes, pumpkins, swede, turnips, winter squash
**Fruit:** Apples, chestnuts, pears, quinces

### November
**Vegetables:** Beetroot, Brussels sprouts, cabbage, carrots, cauliflower, celeriac, Jerusalem artichokes, kale, leeks, onions, parsnips, potatoes, pumpkins, swede, turnips
**Fruit:** Apples (stored), chestnuts, cranberries, pears (stored), quinces

### December
**Vegetables:** Brussels sprouts, cabbage, carrots, cauliflower, celeriac, Jerusalem artichokes, kale, leeks, parsnips, potatoes, red cabbage, swede, turnips
**Fruit:** Apples (stored), chestnuts, cranberries, pears (stored)

## Year-Round Availability

These items are available year-round (often imported when not UK season):
- Onions, garlic, potatoes (maincrop)
- Carrots, cabbage
- Mushrooms
- Bananas, citrus fruits (always imported)

## Seasonal Highlights

### Spring (Mar-May)
⭐ Asparagus (British asparagus season: late April to late June)
⭐ Jersey Royals (May-July)
⭐ Purple sprouting broccoli
⭐ Forced rhubarb → outdoor rhubarb

### Summer (Jun-Aug)
⭐ British strawberries (peak June-July)
⭐ Peas and broad beans
⭐ British tomatoes
⭐ Courgettes (glut in August)
⭐ Soft fruits: raspberries, cherries, currants

### Autumn (Sep-Nov)
⭐ British apples and pears
⭐ Squash and pumpkins
⭐ Wild mushrooms
⭐ Blackberries (free foraging!)
⭐ Game season begins (grouse Aug 12, pheasant Oct 1)

### Winter (Dec-Feb)
⭐ Brussels sprouts (best after first frost)
⭐ Root vegetables: parsnips, swede, celeriac
⭐ Kale and winter cabbage
⭐ Forced rhubarb (Yorkshire triangle, Jan-Mar)

## Sourcing Tips

### Supermarkets
- Look for "British" labels
- Seasonal items often on offer when abundant
- Wonky veg boxes reduce waste and cost

### Farmers Markets
- Best for truly local, seasonal produce
- Find your local: farmersmarkets.net
- Often cheaper for seasonal gluts

### Box Schemes
- Riverford, Abel & Cole, Oddbox
- Forces seasonal eating
- Good for discovering new vegetables

## Notes

- "Stored" means harvested earlier but stored (apples, potatoes)
- Forced rhubarb is grown in dark sheds (Yorkshire specialty)
- Seasons shift slightly year to year with weather
- Climate change is extending some seasons

### references/theme-research.md

# Theme Research Guide

How to create an authentic cultural experience alongside a meal.

## Philosophy

A Feast meal isn't just food. It's a window into a place — a chance to travel without leaving your kitchen. The theme dossier is your research into that place, so the experience feels genuine, not tokenistic.

**The goal:** When someone sits down to eat, they should feel transported. The music, the context, the story — it all combines to make a Tuesday evening feel like a mini-adventure.

## Research Process

### 1. Identify the Specific Origin

Don't stop at "Thai food." Ask:
- Which region of Thailand?
- Which city or town is famous for this dish?
- Is there a specific origin story?

**Bad:** "Japanese ramen"  
**Better:** "Hakata-style tonkotsu ramen from Fukuoka, Kyushu"

**Bad:** "Indian curry"  
**Better:** "Chettinad chicken from Tamil Nadu's Chettinad region"

The more specific you can get, the richer the experience. A dish from Oaxaca has different music, history, and context than a dish from Mexico City.

### 2. Research the Region (Not Just the Dish)

Spend 10-15 minutes understanding the *place*:
- What is this region known for beyond food?
- What's its character? Industrial? Agricultural? Artistic? Coastal?
- What's the climate, the landscape?
- What's its history in 2-3 sentences?
- What do people there do for work, for fun?

**Sources:**
- Wikipedia (for basics — then go deeper)
- Travel blogs and vlogs (for vibe and atmosphere)
- Local news sites (for current context)
- YouTube travel videos (for visual feel)
- Reddit travel communities (for honest perspectives)

**Write evocatively, not encyclopedically.** You're painting a picture, not writing a textbook entry.

### 3. Find Current Context

Search for recent news or cultural moments:
- "[Region name] news"
- "[Country] [Region] 2026"
- What's happening there right now?
- Any festivals, elections, cultural events, sports?
- Seasonal context (harvest time? Monsoon? Ski season?)

This makes the experience feel *alive*, not like a museum exhibit. The world is happening there right now — connect to that.

### 4. Curate Music (The Hard Part)

**DO NOT just search "[Cuisine] playlist" on Spotify.** Those are usually generic compilations assembled for Western audiences, full of stereotypes and safe choices.

Instead:

#### Contemporary (What People There Listen to NOW)

- Search: "[Country] charts 2026", "[Country] top hits"
- Look at local streaming charts (Spotify has country-specific charts under Browse → Charts)
- Search: "popular music in [Region]" or "[Region] musicians"
- Look for local genres, not just international pop
- Check what's trending on local radio (Wikipedia often lists popular stations)
- Search: "[Country] music scene" or "[City] music"
- Use translation skills and local searches if needed

**Ask:** Would someone from this region actually listen to this? Or is this "world music for tourists"?

#### Classic/Traditional

- Search: "[Country] traditional music", "[Region] folk music"
- Look for legendary artists from that region specifically
- Find music from the era the dish became famous
- For regional dishes, search "[Region] music" not just country
- Search: "greatest [Country] musicians" or "[Region] famous singers"
- Look for the artists who influenced modern music there

#### Understand Local Genres

Every region has its own sounds:
- **Korea:** K-pop, trot, Korean indie, Korean R&B
- **Brazil:** Samba, bossa nova, MPB, sertanejo, funk carioca
- **Nigeria:** Afrobeats, jùjú, highlife, fuji
- **Vietnam:** V-pop, nhạc trữ tình, nhạc vàng
- **Mexico:** Regional Mexican, norteño, cumbia, rock en español

Research what genres are *from* your target region, then find artists within those.

#### Build a Journey (1-2 Hours)

Your playlist should have an arc:
1. **Opening (15-20 mins):** Gentle, mood-setting — background while cooking
2. **Build (20-30 mins):** Energy rising as the meal comes together
3. **Peak (20-30 mins):** The heart of the experience — eating, enjoying
4. **Wind down (15-20 mins):** Relaxed, satisfied, contemplative

**Mix contemporary and classic** — don't make it all traditional or all modern.

**Consider instrumentals for eating** — lyrics (especially in a language you understand) can distract from conversation and food.

### 5. Verify Authenticity

Ask yourself:
- Would someone from this region recognise this music?
- Is this "world music for Westerners" or actual local music?
- Am I defaulting to stereotypes? (Not all Italian food needs opera. Not all Indian food needs sitar.)
- Did I actually look at local sources, or just English-language sites?

**Confidence levels:**
- **High:** Found local sources, verified artists are from the region, multiple corroborating sources
- **Medium:** Found good sources but couldn't verify everything, relying partly on English-language compilations
- **Low:** Mostly guessing based on genre, needs more research

**Be honest.** It's okay to say "I'm not confident about this music selection" — better than pretending.

### 6. Set the Scene

Beyond music, consider:
- **Serving:** How would this be served in the region? Shared plates? Individual portions? Eaten with hands, chopsticks, bread?
- **Drinks:** What would people drink with it? Beer, wine, tea, soft drinks, something specific?
- **Table setting:** Any simple touches that fit the vibe? (Don't go overboard — a candle and the right music go further than buying props)
- **Ambient sounds:** For some cuisines, background ambience can help — rain sounds for Southeast Asia, market chatter for street food, etc. (Optional, not essential)

## Time Budget

For each themed meal:
- **Quick version (15-20 mins):** Basic regional context + playlist search with some curation
- **Standard version (30-45 mins):** Full dossier with researched music
- **Deep dive (60+ mins):** For special occasions or completely unfamiliar cuisines

It's okay to do quick versions for regular weeknight meals and save full dossiers for special themes, exploratory cuisines, or when you're trying to impress.

## Building a Library

After researching a region once, save what you learned:
- Add notes to `references/cuisines/[cuisine].md`
- Save useful Spotify playlists
- Note good artists for future reference

This reduces future research effort. The first Thai meal takes 45 minutes to research; the fifth takes 10.

## Red Flags (What to Avoid)

❌ **Generic "world music" playlists** — These are for airports and hotel lobbies, not cultural immersion

❌ **Stopping at country level** — "Chinese food" could mean Sichuan, Cantonese, Hunan, Xinjiang... they're completely different

❌ **Stereotypical music choices** — Not all Italian food needs Pavarotti. Not all Mexican food needs mariachi.

❌ **Ignoring contemporary culture** — Places are alive, not frozen in time. Include modern music.

❌ **Making it up** — If you can't find good information, say so. Don't invent "facts."

❌ **Cultural tourism vs appreciation** — Research with respect. You're a guest, not a coloniser. Don't mock or trivialise.

❌ **Overwhelming the meal** — The food is the star. The theme supports it, doesn't overshadow it.

## Example: Good vs Bad

**Dish:** Pad Thai

**Bad approach:**
- Music: Search "Thai restaurant music" → get generic pan-Asian ambient
- Context: "Thailand is in Southeast Asia, known for beaches"
- Result: Background noise that could accompany any Asian food

**Good approach:**
- Region: Pad Thai is street food, popularised in Bangkok mid-20th century
- Context: Thailand's current music scene, street food culture, night market vibe
- Contemporary: Current Thai pop hits, Bodyslam, Palmy
- Classic: Luk thung classics, Carabao, Suthep Wongkamhaeng
- Playlist: Starts relaxed, builds to energetic street-night-market vibe, cools down
- Result: Feels like Bangkok on a warm evening

## Where It Goes

All theme research is embedded directly into the weekly plan file (`workspace/meals/weeks/YYYY-MM-DD.md`). Each day in the week plan has sections for:

- `place` — Regional context and description
- `dish` — Full recipe with origin story
- `music` — Curated playlist with contemporary and classic tracks
- `atmosphere` — Serving and ambience suggestions
- `research` — Sources and confidence level

See [templates/week.md](../templates/week.md) for the full structure.

Research as you go — fill in each section as you discover information. Don't try to complete everything perfectly before you start.

### templates/shopping-list.md

---
# Feast Shopping List
# YAML frontmatter for machine-readable data

version: 1
weekOf: "YYYY-MM-DD"
generatedAt: null
status: draft                     # draft, approved, purchased

totals:
  estimatedCost: null
  actualCost: null
  itemCount: 0
  potentialSavings: null          # Savings from following price recommendations

# Price checking metadata
priceCheck:
  performed: false                # Was price checking done?
  checkedOn: null                 # Date prices were researched
  storesChecked: []               # Which stores were compared
  
  strategy: null                  # Recommended shopping approach
  # Options: "single-store", "split", "deal-driven"
  
  primaryStore: null              # Main recommended store
  secondaryStore: null            # Secondary store if split strategy
  
  keyDeals:                       # Highlighted deals worth grabbing
    - item: ""
      store: ""
      deal: ""                    # e.g., "2 for £5", "Half price"
      normalPrice: null
      dealPrice: null
      savings: null
  
  disclaimer: "Prices checked on [date]. Verify in-store — prices and availability may vary."

items:
  - name: ""
    amount: ""
    unit: ""
    category: proteins            # proteins, vegetables, fruit, dairy, carbs, tins, herbs, spices, oils, frozen, bakery, other
    usedIn: []                    # Which recipes use this ingredient
    seasonal: false
    checked: false
    
    # Price checking for this item (for expensive/flagged items)
    priceCheck:
      flagged: false              # Was this item price-checked?
      cheapestStore: ""
      cheapestPrice: null
      alternativeStore: ""
      alternativePrice: null
      deal: ""                    # Current offer if any
      dealType: ""                # "multi-buy", "loyalty", "temporary", "regular"
      notes: ""                   # e.g., "Clubcard price", "May sell out"
      qualityNote: ""             # If cheapest isn't best quality
  # Add more items...
---

# Shopping List: Week of [DATE]

**Status:** 🟡 Draft / 🟢 Approved / ✅ Purchased

---

## 💰 Price Guidance

**Prices checked:** [Date]  
**Strategy:** [Single store at X / Split: proteins at X, rest at Y]  
**Estimated total:** £XX  
**Potential savings:** £X.XX (if following recommendations)

### ⭐ Key Deals This Week

- **[Item]** — [Deal] at [Store] (save £X.XX)
- **[Item]** — [Deal] at [Store]

### 🏪 Store Recommendation

[Brief explanation of the recommended shopping approach — why this store or this split makes sense for this week's shop.]

> ⚠️ *Prices checked [date]. Verify in-store — prices and availability may vary.*

---

## 🥩 Proteins

- [ ] Item — quantity — **~£X.XX**  
  💰 *Best: [Store] (£X.XX) | Alt: [Store] (£X.XX)*
  
- [ ] Item — quantity — **~£X.XX**  
  ⭐ *Deal: [Offer] at [Store]*

## 🥬 Vegetables

- [ ] Item — quantity
- [ ] Item — quantity  
  🌱 *In season*

## 🍎 Fruit

- [ ] Item — quantity

## 🥛 Dairy

- [ ] Item — quantity — **~£X.XX**  
  💰 *[Price note if applicable]*

## 🍚 Carbs & Grains

- [ ] Item — quantity
- [ ] Item — quantity

## 🥫 Tins & Jars

- [ ] Item — quantity
- [ ] Item — quantity

## 🌿 Fresh Herbs

- [ ] Item — quantity

## 🧂 Spices & Seasonings

- [ ] Item — quantity *(if needed)*

## 🫒 Oils & Condiments

- [ ] Item — quantity *(if needed)*

## 🧊 Frozen

- [ ] Item — quantity

## 🥖 Bakery

- [ ] Item — quantity

## 📦 Other

- [ ] Item — quantity

---

## Storecupboard Check

*Items you should have — tick to confirm:*

- [ ] Olive oil
- [ ] Salt & pepper
- [ ] [Other staples needed this week]

---

## 📝 Notes

- Any special instructions
- Alternative stores for specific items
- Seasonal notes
- Quality recommendations (when cheapest isn't best)

---

## Legend

- 💰 = Notable saving available at a different store
- ⭐ = Deal/offer worth grabbing
- 🌱 = In season (better quality, often cheaper)
- ⚠️ = Stock warning (Lidl/Aldi offers may sell out)

### templates/week.md

---
# Feast Weekly Plan
# Self-contained weekly meal plan with all recipes, themes, and music embedded
# This is the single source of truth for a week's meals

version: 1
weekOf: "YYYY-MM-DD"              # Date of week start
status: draft                     # draft, confirmed, active, complete
createdAt: null
confirmedAt: null

profile:
  portions: 1
  portionMultiplier: 1.0
  calorieTarget: null

weekTheme:
  name: null                      # Optional week theme (e.g., "Mediterranean Summer")
  event: null                     # Cultural event if relevant
  description: null               # Week theme description

days:
  - date: "YYYY-MM-DD"
    dayName: sunday
    type: cooking                 # cooking, cheat, skip
    revealed: false
    
    # ═══════════════════════════════════════════════════════════════
    # THE PLACE — Regional context (embedded, not linked)
    # ═══════════════════════════════════════════════════════════════
    place:
      country: null               # e.g., "Thailand"
      region: null                # e.g., "Northern Thailand"
      city: null                  # e.g., "Chiang Mai"
      
      # Evocative description of the region
      description: null           # 2-3 paragraphs about the region's character
      
      # What's happening there now (researched at planning time)
      currentContext: null        # News, events, seasonal notes
      
      # What the region is famous for
      famousFor: null
    
    # ═══════════════════════════════════════════════════════════════
    # THE DISH — Full recipe (embedded, not linked)
    # ═══════════════════════════════════════════════════════════════
    dish:
      name: null                  # Recipe name
      cuisine: null               # e.g., "Thai"
      
      # Origin story
      story: null                 # Where it came from, how it evolved
      culturalSignificance: null  # When eaten, by whom, what it means
      modernContext: null         # Street food? Home? Celebration?
      
      # Timing
      prepTime: null              # Minutes
      cookTime: null              # Minutes
      difficulty: null            # easy, medium, hard
      equipment: []               # Required equipment
      
      # Nutrition (optional)
      nutrition:
        caloriesPerServing: null
        protein: null
        carbs: null
        fat: null
        fibre: null
      
      # Full ingredient list
      ingredients:
        - name: null
          amount: null
          unit: null
          category: null          # protein, vegetable, spice, etc.
          notes: null
      
      # Full method
      method:
        - step: 1
          instruction: null
          tips: null
      
      # Tips and notes
      tips: []
      
      # Source
      source:
        url: null
        adapted: false
        notes: null
    
    # ═══════════════════════════════════════════════════════════════
    # THE SOUNDTRACK — Curated music (embedded, not linked)
    # ═══════════════════════════════════════════════════════════════
    music:
      philosophy: null            # Why these tracks? What vibe?
      duration: null              # e.g., "1h 45m"
      
      # Contemporary hits from the region
      contemporary:
        - artist: null
          track: null
          year: null
          notes: null
      
      # Classic/traditional from the region
      classic:
        - artist: null
          track: null
          era: null               # e.g., "1970s", "Traditional"
          notes: null
      
      # Full curated playlist (ordered)
      playlist:
        - artist: null
          track: null
      
      # Links
      spotifyLink: null
      youtubeLink: null
      fallbackSearch: null        # Backup search term
    
    # ═══════════════════════════════════════════════════════════════
    # SETTING THE SCENE — Atmosphere (embedded)
    # ═══════════════════════════════════════════════════════════════
    atmosphere:
      serving: null               # How to serve (shared plates? eaten how?)
      drinks: []                  # What to drink with it
      ambience: null              # Any atmosphere tips
    
    # ═══════════════════════════════════════════════════════════════
    # RESEARCH METADATA
    # ═══════════════════════════════════════════════════════════════
    research:
      confidenceLevel: null       # high, medium, low
      sources: []                 # URLs consulted
      compiled: null              # When researched
    
    # ═══════════════════════════════════════════════════════════════
    # TRACKING
    # ═══════════════════════════════════════════════════════════════
    cooked: false
    rating: null                  # 1-5 after cooking
    notes: null                   # Post-cooking notes

  # Repeat for each day...

# ═══════════════════════════════════════════════════════════════════
# SHOPPING — Consolidated list with price guidance
# ═══════════════════════════════════════════════════════════════════
shopping:
  status: pending                 # pending, approved, purchased
  generatedAt: null
  
  # Price checking
  priceCheck:
    performed: false
    checkedOn: null
    strategy: null                # single-store, split, deal-driven
    primaryStore: null
    secondaryStore: null
    potentialSavings: null
    disclaimer: "Prices checked on [date]. Verify in-store."
  
  # Key deals worth highlighting
  keyDeals:
    - item: null
      store: null
      deal: null
      savings: null
  
  # Full shopping list by category
  items:
    proteins:
      - name: null
        amount: null
        usedIn: []                # Which day(s) use this
        priceNote: null
        checked: false
    
    vegetables: []
    fruit: []
    dairy: []
    carbs: []
    tins: []
    herbs: []
    spices: []
    oils: []
    frozen: []
    bakery: []
    other: []
  
  # Storecupboard check
  storecupboard: []               # Items to verify you have
  
  # Totals
  estimatedCost: null
  actualCost: null

# ═══════════════════════════════════════════════════════════════════
# REVIEW — End of week reflection
# ═══════════════════════════════════════════════════════════════════
review:
  completed: false
  overallRating: null
  highlights: []
  improvements: []
  addToFavourites: []             # Dish names to add
  neverAgain: []                  # Dish names to avoid
  musicDiscoveries: []            # Artists/tracks worth remembering
---

# Meal Plan: Week of [DATE]

*[Theme/tagline for the week]*

---

## 🛒 Shopping List

### 💰 Price Guidance

**Strategy:** [Single store at X / Split: proteins at X, rest at Y]  
**Prices checked:** [Date]  
**Estimated total:** £XX

**Key deals:**
- [Deal 1]
- [Deal 2]

---

### Proteins
- [ ] Item — quantity — **~£X.XX** *(used in: Day 1, Day 3)*  
  💰 *[Price note]*

### Vegetables
- [ ] Item — quantity

### Dairy
- [ ] Item — quantity

### Carbs & Grains
- [ ] Item — quantity

### Tins & Jars
- [ ] Item — quantity

### Fresh Herbs
- [ ] Item — quantity

### Storecupboard Check
- [ ] Item (check you have)

---

## Day 1: [Day Name] — 🇹🇭 [Cuisine]

### 🌍 The Place: [Region], [Country]

[2-3 paragraphs about the region — its character, history, what makes it distinctive. Paint a picture of what it feels like to be there.]

**What's happening there now:** [Current context — news, events, seasonal notes from the region]

---

### 🍜 The Dish: [Meal Name]

[Story of this dish — where it originated, how it evolved, when it's eaten, what it means to people there.]

**Prep:** X mins | **Cook:** X mins | **Serves:** X

#### Ingredients

**Main:**
- Ingredient — amount
- Ingredient — amount

**Sauce/Seasoning:**
- Ingredient — amount

**To Serve:**
- Ingredient — amount

#### Method

1. **[Action verb]** — Description of step.

2. **[Action verb]** — Description of step.

3. **[Action verb]** — Description of step.

#### Tips
- Helpful tip or variation

---

### 🎵 The Soundtrack

**The Vibe:** [What mood and journey this playlist creates]

**Contemporary** (what [Region] listens to now):
- **[Artist]** — "[Track]" ([Year]) — *[brief note]*
- **[Artist]** — "[Track]"

**Classic/Traditional:**
- **[Artist]** — "[Track]" ([Era]) — *[brief note]*
- **[Artist]** — "[Track]"

**Full Playlist** (~X hours):
1. [Artist] — "[Track]"
2. [Artist] — "[Track]"
3. [Artist] — "[Track]"
4. ...

▶️ [Spotify Link] | [YouTube Link]

---

### ✨ Setting the Scene

**Serving:** [How to serve — shared plates? Individual? Eaten how?]

**Drinks:** [What to drink with it]

**Atmosphere:** [Any tips for enhancing the experience]

---

## Day 2: [Day Name] — 🇮🇹 [Cuisine]

*[Repeat full structure for each cooking day...]*

---

## End of Week Review

**Overall:** ⭐⭐⭐⭐☆

**Highlights:**
- 

**What to improve:**
- 

**Add to favourites:**
- 

**Never again:**
- 

**Music discoveries:**
- 


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "smadgerano",
  "slug": "feast",
  "displayName": "Feast - Intelligent meal planning, region and season aware shopping lists, respects dietary requirements, provides recipes, and generates immersive mealtime playlists",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770051912161,
    "commit": "https://github.com/clawdbot/skills/commit/613fe59de52938a67eddd4faf8ef7bed7e2dec39"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769989763865,
      "commit": "https://github.com/clawdbot/skills/commit/5686afb0639d63d0c9c8aba475c08345af1668b7"
    }
  ]
}
```

### scripts/update-history.py

```python
#!/usr/bin/env python3
"""
Feast: Update meal history after a reveal/cook

Usage:
    python update-history.py --meals-dir ~/.openclaw/workspace/meals \
        --date 2026-02-03 \
        --name "Thai Green Curry" \
        --cuisine "Thai" \
        [--region "Central Thailand"] \
        [--week-file "2026-02-02.md"] \
        [--rating 4] \
        [--notes "Loved it, maybe more chilli next time"]

This script:
1. Loads history.yaml
2. Adds the new meal entry
3. Updates statistics
4. Saves history.yaml
"""

import argparse
import yaml
from pathlib import Path
from datetime import datetime
from collections import Counter


def load_yaml(path: Path) -> dict:
    """Load a YAML file, return empty dict if not found."""
    if not path.exists():
        return {}
    with open(path, 'r') as f:
        return yaml.safe_load(f) or {}


def save_yaml(path: Path, data: dict):
    """Save data to a YAML file."""
    with open(path, 'w') as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True, sort_keys=False)


def update_statistics(history: dict) -> dict:
    """Recalculate statistics from meal history."""
    meals = history.get('meals', [])
    
    if not meals:
        return {
            'totalMealsCooked': 0,
            'cuisineBreakdown': {},
            'averageRating': None,
            'topRatedMeals': [],
            'recentCuisines': []
        }
    
    # Count cuisines
    cuisines = [m.get('cuisine') for m in meals if m.get('cuisine')]
    cuisine_counts = dict(Counter(cuisines))
    
    # Calculate average rating (only rated meals)
    ratings = [m.get('rating') for m in meals if m.get('rating') is not None]
    avg_rating = sum(ratings) / len(ratings) if ratings else None
    
    # Top rated meals (rating 5)
    top_rated = [m.get('name') for m in meals if m.get('rating') == 5]
    
    # Recent cuisines (last 4 weeks = last 28 meals max)
    recent = meals[-28:] if len(meals) > 28 else meals
    recent_cuisines = list(dict.fromkeys([m.get('cuisine') for m in recent if m.get('cuisine')]))
    
    return {
        'totalMealsCooked': len(meals),
        'cuisineBreakdown': cuisine_counts,
        'averageRating': round(avg_rating, 1) if avg_rating else None,
        'topRatedMeals': top_rated[-10:],  # Last 10 top-rated
        'recentCuisines': recent_cuisines[-8:]  # Last 8 unique cuisines
    }


def main():
    parser = argparse.ArgumentParser(description='Update Feast meal history')
    parser.add_argument('--meals-dir', required=True, help='Path to meals directory')
    parser.add_argument('--date', required=True, help='Date of meal (YYYY-MM-DD)')
    parser.add_argument('--name', required=True, help='Dish name')
    parser.add_argument('--cuisine', required=True, help='Cuisine type')
    parser.add_argument('--region', help='Specific region (optional)')
    parser.add_argument('--week-file', help='Week file reference (e.g., 2026-02-02.md)')
    parser.add_argument('--rating', type=int, choices=[1, 2, 3, 4, 5], help='Rating 1-5')
    parser.add_argument('--notes', help='Notes about the meal')
    parser.add_argument('--tags', nargs='*', default=[], help='Tags for the meal')
    
    args = parser.parse_args()
    
    meals_dir = Path(args.meals_dir).expanduser()
    history_path = meals_dir / 'history.yaml'
    
    # Load existing history
    history = load_yaml(history_path)
    
    # Ensure structure
    if 'version' not in history:
        history['version'] = 1
    if 'meals' not in history:
        history['meals'] = []
    
    # Create new meal entry
    meal_entry = {
        'date': args.date,
        'name': args.name,
        'cuisine': args.cuisine,
        'region': args.region,
        'weekFile': args.week_file,
        'rating': args.rating,
        'notes': args.notes,
        'tags': args.tags if args.tags else []
    }
    
    # Check for duplicate (same date and name)
    existing = [m for m in history['meals'] 
                if m.get('date') == args.date and m.get('name') == args.name]
    
    if existing:
        # Update existing entry
        idx = history['meals'].index(existing[0])
        history['meals'][idx] = meal_entry
        print(f"Updated existing entry for {args.name} on {args.date}")
    else:
        # Add new entry
        history['meals'].append(meal_entry)
        print(f"Added {args.name} ({args.cuisine}) on {args.date}")
    
    # Update statistics
    history['statistics'] = update_statistics(history)
    history['lastUpdated'] = datetime.now().isoformat()
    
    # Save
    save_yaml(history_path, history)
    print(f"History saved to {history_path}")
    print(f"Total meals: {history['statistics']['totalMealsCooked']}")


if __name__ == '__main__':
    main()
```

### templates/profile.yaml

```yaml
# Feast User Profile Template
# Copy to workspace/meals/profile.yaml and customise

version: 1

user:
  name: ""                          # Your name
  
  location:
    country: ""                     # ISO country code (GB, US, DE, etc.)
    region: ""                      # Optional: specific region for local seasonality
    timezone: ""                    # e.g., Europe/London, America/New_York
  
  household:
    portions: 1                     # Base portions per meal (number of people)
    portionMultiplier: 1.0          # Multiplier (e.g., 2.0 for OMAD double portions)
  
  schedule:
    weekStart: "sunday"             # sunday or monday
    cookingDays: 6                  # How many days per week you cook (1-7)
    cheatDay: null                  # Day name (monday, tuesday, etc.) or null
    cheatDayFlexible: true          # Can cheat day move around?
  
  dietary:
    phase: "maintenance"            # maintenance, weight_loss, weight_gain, custom
    restrictions: []                # Allergies, intolerances: ["gluten", "dairy", "nuts"]
    preferences: []                 # Preferences: ["vegetarian-leaning", "low-carb"]
    calorieTarget: null             # Daily kcal target, or null to not track
  
  cooking:
    confidence: "intermediate"      # beginner, intermediate, advanced
    equipment:                      # What you have
      - "oven"
      - "hob"
    timeAvailable: "moderate"       # quick (<30min), moderate (30-60min), leisurely (60min+)
    spiceTolerance: "medium"        # none, mild, medium, hot, extreme
  
  preferences:
    budget: "moderate"              # strict, moderate, flexible
    stores: []                      # Available stores: ["Tesco", "Sainsburys", "Lidl"]
    cuisinesFavourite: []           # Favourites: ["Italian", "Thai", "Japanese"]
    cuisinesAvoid: []               # Avoid: ["French"] (no judgment)
    explorationLevel: "adventurous" # comfortable, adventurous, very_adventurous
  
  units:
    temperature: "celsius"          # celsius, fahrenheit, gas_mark
    weight: "metric"                # metric, imperial
    volume: "metric"                # metric, cups

# Notification schedule and preferences
schedule:
  notifications:
    # Primary notification channel
    # Options: auto, telegram, discord, signal, webchat
    # "auto" = deliver to current session or first available channel
    channel: "auto"
    
    # Push notifications (optional, requires external skill)
    # Enable this for notifications to mobile devices independent of chat channels
    push:
      enabled: false
      method: null                  # "pushbullet", "ntfy", or null
      # Method-specific config:
      # - pushbullet: requires pushbullet-notify skill installed with API key configured
      # - ntfy: configure topic below
      ntfy:
        topic: null                 # Your ntfy.sh topic name
        server: "https://ntfy.sh"   # Default server, or self-hosted URL
    
    # Quiet hours (notifications will be held until after quiet hours end)
    quietHoursStart: "22:00"        # Don't notify after this time
    quietHoursEnd: "08:00"          # Don't notify before this time
  
  # Preferred times for each reminder (24h format, in user's timezone)
  reminders:
    planning:
      dayOffset: -3                 # Days before week starts (Thu if week starts Sun)
      time: "18:00"
      enabled: true
    
    confirmation:
      dayOffset: -2                 # Days before week starts (Fri if week starts Sun)
      time: "18:00"
      enabled: true
    
    shopping:
      dayOffset: -1                 # Day before week starts (Sat if week starts Sun)
      time: "10:00"
      enabled: true
    
    dailyReveal:
      time: "15:00"                 # Afternoon reveal
      enabled: true
      hint:
        enabled: true               # Morning hint?
        time: "09:00"
    
    weekReview:
      dayOffset: 6                  # Last day of cooking week
      time: "20:00"
      enabled: true
  
  # Cron job IDs (populated after onboarding, used for updates/removal)
  cronJobs:
    planning: null
    confirmation: null
    shopping: null
    dailyReveal: []                 # Array: one per cooking day
    dailyHint: []                   # Array: one per cooking day (if enabled)
    weekReview: null
```

