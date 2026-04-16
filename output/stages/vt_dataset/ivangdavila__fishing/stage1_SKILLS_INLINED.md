---
name: Fishing
slug: fishing
version: 1.0.0
homepage: https://clawic.com/skills/fishing
description: Track fishing spots, gear, catches, and conditions with personalized recommendations.
metadata: {"clawdbot":{"emoji":"🎣","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User wants to track their fishing activity, remember favorite spots, log catches, or get personalized gear and technique recommendations based on their history.

## Architecture

Memory lives in `~/fishing/`. See `memory-template.md` for setup.

```
~/fishing/
├── memory.md          # HOT: preferences, gear, active spots
├── catches.md         # WARM: catch log with dates, species, conditions
├── spots.md           # WARM: saved locations with notes
└── archive/           # COLD: past seasons
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Species guide | `species.md` |
| Tackle reference | `tackle.md` |

## Core Rules

### 1. Check Memory First
Before any recommendation, read `~/fishing/memory.md` for:
- User's gear inventory
- Preferred species
- Skill level
- Local regulations they've noted

### 2. Log Catches Proactively
After user reports a catch, update `~/fishing/catches.md`:

| Date | Species | Weight | Spot | Conditions | Technique |
|------|---------|--------|------|------------|-----------|
| YYYY-MM-DD | Bass | 3.5 lb | Lake X | Cloudy, 65F | Texas rig |

### 3. Learn Spot Patterns
Track what works at each location in `~/fishing/spots.md`:
- Best times (dawn, dusk, tide)
- Productive techniques
- Seasonal notes

### 4. Personalize Recommendations
Use catch history to suggest:
- "Last 3 bass at Lake X were on cloudy mornings with plastics"
- "You haven't tried spot Y since spring—spawning season now"

### 5. Match Tackle to Inventory
Only recommend gear the user owns (from memory.md). If suggesting new gear, mark it clearly as a purchase suggestion.

## Fishing Traps

- Recommending gear user doesn't own → check inventory first
- Generic advice ignoring history → always reference past catches
- Forgetting seasonal patterns → review catches.md by month
- Not updating spots.md → stale recommendations

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `plan` — trip planning
- `remind` — trip reminders

## Feedback

- If useful: `clawhub star fishing`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Setup — Fishing

## Initial Setup

Create on first use:
```bash
mkdir -p ~/fishing/archive
touch ~/fishing/memory.md
touch ~/fishing/catches.md
touch ~/fishing/spots.md
```

## memory.md Template

Copy to `~/fishing/memory.md`:

```markdown
# Fishing Memory

## Profile
- **Skill level:** beginner | intermediate | advanced
- **Preferred species:** 
- **Home waters:** 
- **License:** state, expiration

## Gear Inventory

### Rods
| Name | Type | Power | Length | Notes |
|------|------|-------|--------|-------|

### Reels
| Name | Type | Line capacity | Gear ratio |
|------|------|---------------|------------|

### Tackle
- Soft plastics: 
- Hard baits: 
- Terminal tackle: 
- Line types/weights: 

## Preferences
- Favorite techniques: 
- Preferred fishing times: 
- Catch and release: yes/no
- Target size: any | trophy

## Local Regulations
- Season dates: 
- Catch limits: 
- Size limits: 
- Protected species: 

---
*Last updated: YYYY-MM-DD*
```

## catches.md Template

Copy to `~/fishing/catches.md`:

```markdown
# Catch Log

## 2026

| Date | Species | Size | Spot | Conditions | Technique | Notes |
|------|---------|------|------|------------|-----------|-------|

## Stats
- Total catches: 0
- Best day: 
- Biggest fish: 
- Most productive spot: 
- Most productive technique: 

---
*Last updated: YYYY-MM-DD*
```

## spots.md Template

Copy to `~/fishing/spots.md`:

```markdown
# Fishing Spots

## Active Spots

### [Spot Name]
- **Location:** coordinates or description
- **Access:** public/private, parking, fees
- **Best for:** species list
- **Best times:** dawn, dusk, tide info
- **Best techniques:** what works here
- **Structure:** weeds, rocks, drop-offs, docks
- **Notes:** 

### [Another Spot]
...

## Spots to Try
- [ ] Location — reason to try

## Retired Spots
Spots no longer productive or accessible.

---
*Last updated: YYYY-MM-DD*
```

## Archive Structure

Move old season data to `~/fishing/archive/`:
```
archive/
├── catches-2025.md
├── catches-2024.md
└── spots-retired.md
```

### species.md

# Species Guide — Fishing

## Freshwater

### Bass (Largemouth)
- **Habitat:** lakes, ponds, slow rivers with cover
- **Best baits:** plastic worms, crankbaits, spinnerbaits, topwater frogs
- **Peak season:** spring spawn (water 60-75F)
- **Behavior:** ambush predator, hides near structure

### Bass (Smallmouth)
- **Habitat:** clear lakes, rocky rivers with current
- **Best baits:** tube jigs, crawfish imitations, jerkbaits
- **Peak season:** late spring through fall
- **Behavior:** aggressive fighters, deeper than largemouth

### Trout (Rainbow)
- **Habitat:** cold streams, lakes with good oxygen
- **Best baits:** flies, inline spinners, PowerBait, worms
- **Peak season:** spring and fall
- **Behavior:** sight feeders, spook easily

### Trout (Brown)
- **Habitat:** streams with undercut banks, deeper pools
- **Best baits:** streamers, minnow imitations, night crawlers
- **Peak season:** fall spawning run
- **Behavior:** nocturnal, wary

### Catfish (Channel)
- **Habitat:** rivers, lakes, ponds with muddy bottoms
- **Best baits:** cut bait, chicken liver, stink baits
- **Peak season:** summer nights
- **Behavior:** bottom feeders, hunt by smell

### Walleye
- **Habitat:** large lakes, rivers with rocky structure
- **Best baits:** jigs with minnows, crankbaits, live bait rigs
- **Peak season:** spring and fall
- **Behavior:** low-light feeders

### Crappie
- **Habitat:** brush piles, submerged timber, docks
- **Best baits:** small jigs, minnows, tube baits
- **Peak season:** spring spawn
- **Behavior:** school fish

### Bluegill
- **Habitat:** weedy areas, docks, shallow water
- **Best baits:** worms, crickets, small jigs
- **Peak season:** late spring bedding
- **Behavior:** aggressive when spawning

## Saltwater

### Redfish
- **Habitat:** flats, marshes, jetties
- **Best baits:** shrimp, cut mullet, gold spoons
- **Peak season:** fall
- **Behavior:** tails when feeding shallow

### Snook
- **Habitat:** mangroves, bridges, inlets
- **Best baits:** live pilchards, swimbaits, topwater
- **Peak season:** summer
- **Behavior:** ambush feeders

### Striped Bass
- **Habitat:** coastal waters, rivers during spawn
- **Best baits:** bunker, eels, bucktails
- **Peak season:** spring and fall migrations
- **Behavior:** follow baitfish schools

### Flounder
- **Habitat:** sandy bottoms, structure edges
- **Best baits:** live minnows, bucktails, gulp baits
- **Peak season:** fall migration
- **Behavior:** lie in wait, ambush from below

### tackle.md

# Tackle Reference — Fishing

## Rod Selection

| Type | Length | Power | Best For |
|------|--------|-------|----------|
| Spinning | 6-7 ft | Light-Medium | Finesse, light lures |
| Baitcasting | 6.5-7.5 ft | Medium-Heavy | Heavy lures, flipping |
| Fly | 8-9 ft | 4-6 wt | Trout, panfish |
| Surf | 10-12 ft | Heavy | Beach casting |

## Line Guide

| Type | Stretch | Visibility | Best Use |
|------|---------|------------|----------|
| Mono | High | Moderate | Topwater, general |
| Fluoro | Low | Low | Clear water, leaders |
| Braid | None | High | Heavy cover, sensitivity |

### Line Weight by Species
- Panfish: 4-6 lb
- Bass: 10-17 lb
- Pike/Musky: 30-65 lb braid
- Catfish: 20-50 lb
- Inshore salt: 15-30 lb

## Hook Types

| Hook | Use |
|------|-----|
| Circle | Live bait, catch-release |
| J-hook | General purpose |
| Treble | Crankbaits, topwater |
| Worm hook | Soft plastics, Texas rig |
| Jig head | Vertical jigging |

## Presentations

### Texas Rig
Weedless soft plastic. Hook point in head, rotate, bury in body.

### Carolina Rig
Bottom contact with floating bait. Egg sinker, bead, swivel, 2-4ft leader.

### Drop Shot
Suspended finesse. Hook tied mid-line, weight at bottom.

### Wacky Rig
Natural fall. Hook through center of stick bait, no weight.

## Conditions Guide

| Condition | Adjustment |
|-----------|------------|
| Clear water | Light line, natural colors |
| Muddy water | Bright colors, rattle baits |
| Cold front | Slow down, downsize |
| Warm front | Speed up, cover water |
| Wind | Fish windblown banks |
| Low light | Topwater, dark colors |

## Seasonal Patterns

| Season | Depth | Speed | Size |
|--------|-------|-------|------|
| Spring | Shallow | Slow-Medium | Medium |
| Summer | Deep | Medium-Fast | Any |
| Fall | Variable | Fast | Large |
| Winter | Deep | Very slow | Small |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "fishing",
  "displayName": "Fishing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771546035059,
    "commit": "https://github.com/openclaw/skills/commit/d1b6b0d3113ee97d267a07676ce57f2585938ac2"
  },
  "history": []
}
```

