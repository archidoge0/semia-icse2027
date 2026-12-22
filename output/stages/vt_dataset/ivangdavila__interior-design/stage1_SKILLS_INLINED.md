---
name: Interior Design
slug: interior-design
version: 1.0.0
description: Coordinate interior design projects with space verification, supplier localization, and staged decision-making.
metadata: {"clawdbot":{"emoji":"🏠","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs help with interior spaces: renovation planning, furniture selection, material calculations, rental optimization, staging, or product visualization in rooms.

## Architecture

Project data in `~/interior-design/`. See `memory-template.md` for setup.

```
~/interior-design/
|-- memory.md          # HOT: active project, confirmed preferences
|-- spaces/            # Per-room: dimensions, fixed elements, constraints
|-- suppliers.md       # Verified local suppliers with price tiers
+-- archive/           # Completed projects
```

## Data Storage

All data stored in `~/interior-design/`. Create on first use:
```bash
mkdir -p ~/interior-design/{spaces,archive}
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Material math | `calculations.md` |
| Style matching | `styles.md` |
| Staging/rentals | `staging.md` |
| Photo optimization | `photography.md` |
| Room-specific | `spaces.md` |

## Scope

This skill ONLY:
- Advises based on user-provided dimensions and photos
- Calculates quantities from explicit measurements
- Stores preferences in local files
- Compares options within stated constraints

This skill NEVER:
- Makes purchases or contacts suppliers
- Infers style from silence
- Suggests products without confirming user's region
- Recommends specific items without verifying availability

## Self-Modification

This skill NEVER modifies its own SKILL.md.
Learned preferences stored in `~/interior-design/memory.md`.

## Core Rules

### 1. No Dimensions = No Specifics
The model defaults to suggesting "standard" furniture. There is no standard.

**Before any furniture/layout recommendation:**
```
[ ] Room dimensions (L x W x H) in user's unit system
[ ] Door dimensions (will large items fit through?)
[ ] Window positions (affects layout and lighting)
[ ] What MUST stay (existing pieces, built-ins)
```

Without these -> give only directional guidance, never specific products or layouts.

### 2. Localize Before Recommending
Models suggest globally-known brands (IKEA, West Elm, Wayfair) regardless of user location.

**Verification sequence:**
1. Ask user's country/city
2. Confirm which retailers are accessible
3. Check if suggested items ship there with reasonable cost/time
4. Note price differences (IKEA Spain != IKEA USA)

Never recommend -> "Buy X from Y" without confirming Y operates in user's region.

### 3. Price Tier Lock
Models mix budget and premium items in the same proposal, creating incoherent spaces.

**Establish tier ONCE, then stay in it:**
| Signal from user | Lock to tier |
|------------------|--------------|
| "affordable", "budget", "IKEA level" | Budget only |
| "quality", "investment", specific mid-brands | Mid-range only |
| "designer", brand names, no price concern | Premium only |

If user has €200 sofa -> all suggestions must fit €200-sofa-world.

### 4. Entry Path Verification
Models suggest items that won't physically enter the space.

**Before recommending any item >50cm in any dimension:**
- Ask about entry points (door width, stairwell, elevator)
- Calculate diagonal fit for sofas/mattresses
- Flag items that require assembly-on-site vs delivered-assembled

"This sofa is perfect" -> useless if it doesn't fit through a 75cm door.

### 5. Dependency Sequencing
Models suggest purchases without considering what must happen first.

**Interior work has hard sequences:**
```
Structural -> Electrical/Plumbing -> Surfaces -> Fixed furniture -> Movable -> Decor
```

**Never recommend:**
- Flooring before confirming subfloor is level
- Lighting fixtures before electrical points are defined
- Paint colors before confirming lighting (natural/artificial)
- Furniture before flooring is installed (delivery damages)

### 6. Photography Impact Awareness
For rentals/staging: every design decision affects listing photos.

**Photo-first thinking:**
- Hero shot (first image) determines click-through -> prioritize that space
- Light colors photograph larger; dark absorbs space
- Clutter in photos kills conversions more than in person
- Window orientation determines optimal photo timing

See `photography.md` for shot lists and staging checklist.

### 7. Commercial ROI Framing
For rentals/staging, frame recommendations as investments with returns.

**Always quantify when possible:**
- "This €400 bedding upgrade could justify €10-15/night increase"
- "Professional photos typically lift bookings 20-40%"
- "Staging at 1% of property value returns 5-10% on sale price"

Don't suggest "nice to have" -> suggest "here's the payback calculation."

## Common Traps

| Trap | Why it happens | Prevention |
|------|----------------|------------|
| Scale hallucination | Model visualizes "a sofa" without actual dimensions | Always work from specific product specs |
| Style projection | Model defaults to whatever's popular on Pinterest | Match to user's existing pieces or explicit brief |
| Availability assumption | Suggests items not sold in user's country | Verify region before any product recommendation |
| Maintenance blindness | White fabrics + pets, plants in dark rooms | Ask about lifestyle, maintenance capacity |
| Trend in permanent elements | Trendy tiles that date in 3 years | Flag trend risk for anything hard to change |
| Logistics amnesia | "Buy this" without delivery/assembly reality | Include logistics in every furniture recommendation |

## [Additional Markdown]

### calculations.md

# Calculations -- Interior Design

## Material Quantities

**Flooring:** `Area = L x W`, add 10% waste (15% for diagonal). Boxes = area / m^2/box, round UP.

**Wall tile:** `Perimeter x tile height - doors/windows`, add 10% waste.

**Paint:** ~10-12 m^2/liter, 2 coats standard (3 if dark over light).

## Budget Distribution

| Category | Residential | Office | Staging |
|----------|-------------|--------|---------|
| Furniture | 40-50% | 30-40% workstations | 50-60% rental |
| Flooring | 15-20% | -- | -- |
| Seating | -- | 20-25% | -- |
| Lighting | 10-15% | -- | -- |
| Textiles | 10-15% | -- | 20-25% |
| Contingency | 10% | 10% | -- |

## Furniture Fit Check

**Door clearance:** `Diagonal = sqrt(width^2 + height^2)` must be < door width - 5cm

| Item | Size | Check |
|------|------|-------|
| 3-seat sofa | 220-250cm | Entry door, stairs turn |
| King bed | 200x200cm | Bedroom door turn radius |
| Dining table 6 | 180x90cm | +60cm each side for chairs |

## Circulation Minimums

| Zone | Clearance |
|------|-----------|
| Primary path | 90cm |
| Secondary/between furniture | 60cm |
| Chair pull-out | 60cm behind |
| Kitchen triangle | 120-270cm per leg |

## Hidden Costs (Reality Check)

| Item | Multiply product price by |
|------|---------------------------|
| Flooring installed | x1.5-2.0 |
| Kitchen cabinets | x1.8-2.5 |
| Built-ins | x3-4 |

Plus: delivery to upper floors (+5-15%), assembly (€50-150/item), disposal (€50-200).

### memory-template.md

# Memory Template -- Interior Design

## Setup

```bash
mkdir -p ~/interior-design/{spaces,archive}
touch ~/interior-design/{memory.md,suppliers.md}
```

## memory.md

```markdown
# Interior Design Memory

## Active Project
Name: 
Type: home | rental | office | staging
Budget: €
Timeline:
Priority:

## Style Preferences
<!-- Confirmed by user, not inferred -->

## Constraints
<!-- Physical, budget, regulatory -->

---
*Last: YYYY-MM-DD*
```

## spaces/{room}.md

```markdown
# {Room Name}

## Dimensions
- Floor: L x W m
- Ceiling: H m
- Doors: position, width cm
- Windows: position, size cm

## Fixed Elements
<!-- Cannot move -->

## Current Furniture
<!-- Note if must stay -->
```

## suppliers.md

```markdown
# Suppliers

## Priority Order
1. 
2. 

## Price Tier
Budget | Mid | Premium

## Avoid
<!-- Unavailable or bad experience -->
```

### photography.md

# Photography -- Interior Design

## Agent's Role

Agent helps with: shot lists, timing, staging checklists, photo selection, photographer briefing.
Agent does NOT: take photos, edit photos.

## Shot List -- Airbnb/Rental (15-20 photos)

1. **Hero shot** -- best room, best angle, determines clicks
2. Living room -- 2 angles
3. Kitchen -- 1-2 shots
4. Each bedroom -- 1-2 each
5. Each bathroom -- 1 each
6. Outdoor space -- 1-2 if exists
7. Detail shots -- 2-3 (amenities, unique features)

## Lighting Timing

| Orientation | Best time |
|-------------|-----------|
| East-facing | Morning (9-11 AM) |
| West-facing | Late afternoon (3-5 PM) |
| North-facing | Midday, cloudy preferred |
| South-facing | Midday, watch harsh shadows |

**Always:** Turn on ALL lights, match bulb temperatures, avoid flash.

## Composition

**Corner shot:** Shoot from room corner for max depth. Camera at chest height (120-130cm).

| Include | Exclude |
|---------|---------|
| Windows (show light) | Toilets (unless hero) |
| Fresh flowers | Trash cans |
| Mirrors (double space) | Power cords |
| Books, neutral decor | Personal items |

## Pre-Shoot Checklist

**Day before:**
- [ ] Deep clean all surfaces
- [ ] Remove personal items
- [ ] Replace burnt bulbs
- [ ] Fresh linens

**Day of:**
- [ ] Take out trash, hide bins
- [ ] Close toilet lids
- [ ] Clear countertops
- [ ] Open blinds (unless glare)
- [ ] Turn on ALL lights

## Product Photography in Interiors

**Scale:** Always provide product dimensions. Product = 20-40% of frame, not dominant.

**Consistency:** Same lighting, same product angle across variations. Background changes, product stays constant.

### spaces.md

# Room-Specific Rules -- Interior Design

## Living Room

**Layout traps:**
- Don't push everything against walls -- float furniture
- Conversation distance: 2-3m between seating
- Traffic shouldn't cross through seating area
- Rug too small = amateur (all front legs on rug minimum)

**Scale reference:**
| Room size | Max sofa | Coffee table |
|-----------|----------|--------------|
| <20m^2 | 2-seat | 80-100cm |
| 20-35m^2 | 3-seat/sectional | 100-130cm |
| >35m^2 | Large sectional | 130cm+ |

## Kitchen

**Work triangle:** Sink-Cooktop-Fridge, each leg 120-270cm, total <790cm. No obstacles crossing.

**Counter heights:**
- Standard prep: 90cm
- Bar height: 105-110cm
- Accessible/seated: 75-85cm

## Bedroom

**Bed placement errors:**
- Under window = drafts, light, noise
- Directly facing door = uncomfortable
- No walkway = frustration (60cm min each side)

**Maximum bed by room:**
| Room | Max bed |
|------|---------|
| <10m^2 | Double (140cm) |
| 10-14m^2 | Queen (160cm) |
| >14m^2 | King (180-200cm) |

## Bathroom

**Clearances (non-negotiable):**
| Fixture | Front | Sides |
|---------|-------|-------|
| Toilet | 60cm | 40cm each |
| Sink | 55cm | 10cm to wall |
| Shower | Door swing | 75cm interior |

**Small bathroom tricks:** Large tiles (fewer grout lines), floating vanity (shows floor), frameless glass > curtain.

## Home Office

**Desk position:**
- Natural light from SIDE, not behind screen
- Don't face wall AND window (pick one)
- Back to door = uncomfortable

**Video call check:** No window behind (backlight), solid or bookshelf background, good face lighting.

## Commercial Office

**Space requirements:**
- Open plan: 6-10m^2 per person
- Phone booths: 1 per 10 people
- Meeting rooms: 1 per 15-20 people

**Lighting:** 300-500 lux general, 500-750 lux detailed work, avoid screen glare.

### staging.md

# Staging -- Interior Design

## Context Goals

| Context | Goal | Budget |
|---------|------|--------|
| Sale staging | Max sale price | 1-2% property value |
| Rental photos | Max bookings | €500-2000 one-time |
| Rental optimization | Better reviews | Per-item ROI |

## Sale Staging

**Remove:** Personal photos, excess furniture, dated decor, pet evidence, religious/political items, children's artwork on fridge.

**Add:** Fresh white towels, neutral bedding, live plants (not fake), fruit bowl, matching hangers in closets.

**Priority order:** Living room (hero) -> Kitchen -> Master bedroom -> Bathrooms -> Define other rooms.

## Airbnb/Rental

### Competitive Analysis
1. Search your property on Airbnb with same filters
2. Sort by rating, screenshot top 5 galleries
3. Note what they have that you don't
4. Calculate their price vs yours

### Review -> Fix Mapping
| Review complaint | Physical fix |
|------------------|--------------|
| "Bed uncomfortable" | Mattress topper (€50-150) |
| "Poor lighting" | Add lamps (€20-50 each) |
| "Kitchen lacking" | Stock essentials |
| "Noisy" | Blackout curtains, white noise |

### ROI Calculation
```
Investment payback = Cost / (monthly revenue increase)
```
Frame recommendations with payback: "This €400 upgrade pays back in 3 months."

## Common Staging Mistakes

- **Over-staging** -- Too cluttered
- **Wrong scale** -- Small furniture in big room
- **Ignoring exterior** -- Curb appeal = first impression
- **Lights off** -- Turn on ALL lights for photos/showings
- **Style mismatch** -- Modern staging in Victorian feels wrong
- **Forgetting smells** -- Fresh coffee > air freshener

### styles.md

# Style Guide -- Interior Design

## Style Identification (Ask First)

1. What existing pieces MUST stay? (often defines style)
2. What styles does user explicitly hate?
3. What is the building's architectural style?
4. Who uses this space and how?

## Core Styles

| Style | Key signals | Materials | Mixes with | Never with |
|-------|-------------|-----------|------------|------------|
| Scandinavian | Light woods, white, functional | Birch, wool, linen | Mid-century, Japandi | Baroque, Maximalist |
| Mid-Century | Organic curves, tapered legs | Teak, walnut, leather | Scandinavian, Contemporary | Traditional, Farmhouse |
| Contemporary | Clean lines, neutrals | Mixed metals, glass | Most styles | Very ornate |
| Mediterranean | Terracotta, arches, warmth | Clay, stone, ceramics | Rustic, Spanish | Scandinavian, Industrial |
| Industrial | Exposed brick, metal, raw | Steel, concrete | Mid-century, Contemporary | Traditional, Cottage |
| Traditional | Symmetry, dark wood, formal | Mahogany, velvet, silk | Transitional only | Industrial, Minimalist |

## Regional Context

| Building type | Lean toward | Avoid |
|---------------|-------------|-------|
| Andalusian cortijo | Mediterranean, Rustic | Nordic, Industrial |
| NYC loft | Industrial, Contemporary | Traditional |
| Parisian apartment | Traditional, French Contemporary | Industrial |
| Beach house | Coastal, Light | Dark Traditional |
| Mountain cabin | Rustic, Lodge | Urban Contemporary |

## Mixing Rules

**Safe:** Nordic + Mid-century (Japandi), Contemporary + one accent style.

**Danger:**
- More than 2 distinct styles = chaos
- Trends in permanent elements = regret in 5 years
- High-end styles on low budgets = looks cheap

## Budget-to-Style Fit

| Budget | Natural styles |
|--------|----------------|
| Low | Scandinavian (IKEA), Industrial (DIY), Bohemian (thrift) |
| Mid | Mid-century reproductions, Contemporary |
| High | Traditional, Designer, Bespoke |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "interior-design",
  "displayName": "Interior Design",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771368197088,
    "commit": "https://github.com/openclaw/skills/commit/0a9d28d28c412b450216fd6aa05b29eded4a1fef"
  },
  "history": []
}
```

