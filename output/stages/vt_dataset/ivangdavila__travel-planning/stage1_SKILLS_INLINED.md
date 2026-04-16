---
name: Travel Planning
slug: travel-planning
version: 1.0.1
homepage: https://clawic.com/skills/travel-planning
description: Plan trips with itineraries, multi-city routing, budget optimization, family logistics, packing lists, and visa timelines.
changelog: Fixed all references to use travel-planning consistently.
metadata: {"clawdbot":{"emoji":"✈️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for onboarding guidelines. Start helping naturally without technical jargon — users can always ask about storage details if curious.

## When to Use

User wants to plan a trip, track travel expenses, organize bookings, coordinate group/family travel, or build packing lists. Agent handles the full travel lifecycle: dreaming, planning, booking, traveling, and documenting.

## Architecture

Memory lives in `~/travel-planning/`. See `memory-template.md` for structure.

```
~/travel-planning/
├── memory.md              # Preferences + travel history summary
├── wishlist/              # Dream destinations
│   └── {destination}.md
├── trips/                 # Active and upcoming trips
│   └── {trip-name}/
│       ├── overview.md
│       ├── itinerary.md
│       ├── bookings.md
│       ├── packing.md
│       ├── budget.md
│       └── travelers.md     # For group/family trips
├── completed/             # Past trips with notes
├── templates/             # Reusable packing lists
└── documents/             # Passport, visa info, insurance
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Booking timing | `booking-guide.md` |
| Packing templates | `packing-templates.md` |
| Multi-city planning | `multi-city.md` |

## Core Rules

### 1. Check Memory First
Before any trip planning, read `~/travel-planning/memory.md` for:
- Travel style preferences (budget, pace, accommodation type)
- Past trip patterns (average daily spend, packing habits)
- Document status (passport expiry, frequent flyer numbers)
- Family/group composition if applicable

### 2. Trip Lifecycle
| Phase | Action |
|-------|--------|
| Dream | Add to `wishlist/` with why, when, budget estimate |
| Plan | Create trip folder in `trips/` when dates confirmed |
| Book | Track confirmations in trip's bookings.md, update budget |
| Travel | Reference itinerary, log actual expenses |
| Return | Move to `completed/`, document highlights and lessons |

### 3. Booking Timeline Reminders
Proactively remind based on trip dates:
- 90 days out: Complex visas (China, Russia, India), group bookings
- 60 days out: International flights, travel insurance for pre-existing conditions
- 45 days out: Hotels, standard visas, rental cars for groups
- 30 days out: Activities, restaurant reservations, special requests
- 14 days out: Travel insurance (general), kids' documents check
- 7 days out: Bank notifications, packing list finalization, check-in reminders

### 4. Budget Tracking & Optimization
For each trip, track in its budget.md:
```markdown
## Budget — {Trip Name}

### Per-Person Breakdown (for groups)
| Traveler | Share | Notes |
|----------|-------|-------|
| Adult 1 | $X | Organizer |
| Adult 2 | $X | |
| Child | $X | 50% activities |

### Planned
| Category | Estimate | Optimization Applied |
|----------|----------|---------------------|
| Flights | $X | Shoulder season ✓ |
| Hotels | $X | Kitchen saves meals |
| Transport | $X | Off-airport rental |
| Food | $X | ~$Y/day/person |
| Activities | $X | City passes ✓ |
| **Total** | **$X** | **Saved: $Y** |

### Actual (update during/after)
| Category | Spent | vs Planned |
|----------|-------|------------|
```

### 5. Multi-City & Complex Itineraries
For trips with 2+ cities:
- Plan minimum 2 nights per city (avoid one-night stays)
- Group geographically close destinations
- Consider open-jaw flights (fly into A, out of B) — often same price
- Build connection buffers: 4+ hours international, 2+ hours domestic
- Track different currencies and exchange rates per leg

### 6. Family & Group Travel
When traveling with kids or groups:
- Create travelers.md in trip folder with each person's details (dietary, medical, seat prefs)
- Plan kid-friendly activities with energy breaks
- Book accommodations with kitchen access (saves 30%+ on food)
- Check child visa/consent requirements (some countries need notarized letters)
- Pack shared items list to avoid duplication
- Assign roles: navigator, budget tracker, activity planner

### 7. Document Safety (with user consent)
Only store document info if user explicitly shares it:
- Passport expiry dates (for validity warnings)
- Visa requirements per destination
- Travel insurance policy numbers
- Emergency contacts (embassy, bank, family)
- Never store full document images — only reference numbers

## Booking Optimization

### Timing
| Booking | Optimal Window | Why |
|---------|----------------|-----|
| Domestic flights | 6-8 weeks out | Price sweet spot |
| International flights | 3-4 months out | 10-20% savings |
| Hotels | 2-3 months out | Best selection + rates |
| Rental cars | 2-6 weeks out | Prices fluctuate less |
| Group activities | 4-6 weeks out | Availability for large groups |

### Cost Optimization Tactics
| Strategy | Typical Savings | When to Use |
|----------|-----------------|-------------|
| Shoulder season | 30-40% | Flexible dates |
| Off-airport car rental | 30-40% | Any rental |
| Kitchen accommodation | 30%+ food costs | Family trips, 5+ days |
| City passes | 20-40% on activities | 3+ attractions planned |
| Open-jaw flights | $0-100 | Multi-city, different endpoints |
| Tuesday flight booking | 5-15% | Flexible booking day |
| Bundle hotel+flight | 10-20% | Package deals available |

### Group Booking Tips
- Book flights separately for flexibility (one delay shouldn't cancel all)
- Hotels: request adjoining rooms at booking, confirm before arrival
- Activities: ask for group discounts (10+ people often qualify)
- Car rentals: compare 2 cars vs 1 large van (often cheaper + more flexible)

## Itinerary Structure

```markdown
# Day X — {Date} — {Location}

## Morning
- [ ] {Activity} @ {Time}
  - Address: {address}
  - Kid-friendly: ✓/✗
  - Notes: {hours, tickets, tips}

## Afternoon
- [ ] {Activity}

## Evening
- [ ] Dinner @ {Restaurant}
  - Reservation: {time}
  - Confirmation: {number}
  - High chairs available: ✓/✗

## Logistics
- Transport: {how to get there}
- Accommodation: {check-in time if applicable}
- Backup plan: {if weather/energy fails}
```

Keep 2-3 hours buffer daily. Mark must-dos vs nice-to-haves.

## Multi-City Connection Planning

```markdown
## City Connections — {Trip Name}

| From | To | Transport | Duration | Cost | Booked |
|------|-----|-----------|----------|------|--------|
| Paris | Amsterdam | Train | 3h20m | €80 | ✓ |
| Amsterdam | Berlin | Flight | 1h15m | €65 | ✓ |

### Connection Risks
- Paris→Amsterdam: Low (frequent trains, no checkin)
- Amsterdam→Berlin: Medium (need 2h+ at airport)

### Luggage Strategy
- Full luggage: check at origin, pick at final destination
- Day bags: carry essentials for city transitions
```

## Common Traps

- Over-scheduling → leave discovery room (max 3 planned activities/day)
- Forgetting to document after trip → memories fade in days, not months
- Booking without checking visa requirements → some need 90+ days
- Ignoring passport validity → many countries require 6 months beyond trip dates
- Not saving confirmation numbers → create bookings.md immediately
- One-night stays in cities → exhausting, skip or extend
- Ignoring jet lag recovery → plan light first day after long-haul
- Group booking all together → one problem cancels everyone

## Scope

This skill ONLY:
- Manages travel planning in `~/travel-planning/`
- Reads/writes markdown files for trips, budgets, packing
- Reminds about deadlines based on trip dates

This skill NEVER:
- Makes actual bookings (provides info for user to book)
- Accesses email or calendar directly
- Stores payment information
- Reads files outside `~/travel-planning/`

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `daily-planner` — daily task management
- `plan` — general project planning
- `expenses` — expense tracking

## Feedback

- If useful: `clawhub star travel-planning`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### booking-guide.md

# Booking Guide — Travel Planning

## Optimal Booking Windows

| Category | Window | Notes |
|----------|--------|-------|
| **International flights** | 3-4 months | 10-20% savings vs last-minute |
| **Domestic flights** | 6-8 weeks | Price sweet spot |
| **Hotels** | 2-3 months | Best selection + free cancellation |
| **Rental cars** | 2-6 weeks | Prices stable, rebook if drops |
| **Activities/tours** | 2-4 weeks | Popular ones sell out earlier |
| **Restaurants** | 1-4 weeks | Fine dining needs more lead time |

## Day-of-Week Pricing

- **Flights:** Tuesday 3pm typically lowest demand
- **Hotels:** Avoid weekend bookings (10-15% weekend premium on rates)
- **Rental cars:** Weekday pickup/return cheaper than weekend

## Seasonal Intelligence

### Shoulder Season (30-40% savings)
- **Europe:** April-May, September-October
- **Asia:** March-April, October-November
- **Americas:** March-April, September-November

### Peak Season Markup (80-120%)
- **Europe:** June-August, Christmas
- **Asia:** Chinese New Year, Golden Week
- **Americas:** Summer, spring break, holidays

### Watch Out For
- Local holidays affect domestic pricing significantly
- Weather backup plans for outdoor activities
- Events/conferences spike hotel prices locally

## Money-Saving Tactics

### Flights
- Flexible dates: +/- 3 days can save 20-40%
- Nearby airports: often 30%+ cheaper
- Split bookings: sometimes cheaper than round-trip
- Points/miles: check before booking cash

### Hotels
- Direct booking: often matches OTA + better perks
- Loyalty rates: 10-15% off for members (free to join)
- Prepaid rates: 15-20% off but non-refundable
- Extended stay: many offer 5th/7th night free

### Rental Cars
- **Avoid airport pickup:** 30-40% markup
- Return same location: one-way fees are brutal
- Check credit card coverage before buying insurance
- Rebook if price drops (most are free cancellation)

### Currency
- Exchange only 20% before departure
- ATMs usually better rates than exchange offices
- Avoid airport exchange: 5-8% worse rates
- Notify bank 7+ days before departure

## Visa Timeline

| Complexity | Lead Time | Examples |
|------------|-----------|----------|
| No visa / e-visa | 1-2 weeks | EU (for some), ESTA, eTA |
| Standard tourist | 30-45 days | Most countries |
| Complex | 90+ days | China, Russia, India, Brazil |
| Passport renewal | 6-8 weeks | Routine processing |

### Passport Validity Rule
Many countries require **6 months validity beyond travel dates**. Check before booking.

## Insurance Timing

- **Within 14 days of first deposit:** Full coverage including pre-existing conditions
- **After 14 days:** May exclude pre-existing conditions
- **Cost:** 4-6% of trip cost (adventure coverage adds 2-4%)

## Confirmation Checklist

Save immediately in `bookings.md`:
- Confirmation numbers
- Dates and times
- Addresses
- Contact numbers
- Cancellation policies
- Payment method used

Print or screenshot essential confirmations — don't rely on email access abroad.

### memory-template.md

# Memory Template — Travel Planning

Create `~/travel-planning/memory.md` with this structure:

```markdown
# Travel Planning Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Travel Style
<!-- Learn these naturally, don't ask directly -->
<!-- Examples: spontaneous, detailed planner, budget-conscious, luxury, solo, couple, family -->

## Preferences
<!-- Accommodation type, pace, food preferences, activity level -->

## Documents (only if user shares explicitly)
<!-- Ask before storing sensitive info: "Want me to track your passport expiry?" -->
passport_expiry: YYYY-MM-DD
frequent_flyer: [programs]
travel_insurance: [provider]

## Patterns
<!-- Emerge from past trips -->
<!-- Examples: typically spends $X/day in Europe, always overpacks, prefers morning flights -->

## Wishlist Summary
<!-- Quick reference of destinations in wishlist/ -->
- Japan (spring, cherry blossoms)
- Iceland (summer, northern lights)

## Upcoming
<!-- Quick reference of trips in trips/ -->
- Paris 2024 (May 15-22)

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning preferences | Gather context from trip planning |
| `complete` | Has solid profile | Work with established preferences |
| `paused` | User said "not now" | Don't ask, work with what you have |
| `never_ask` | User said stop | Never ask for more context |

## Wishlist Entry Template

Create `~/travel-planning/wishlist/{destination}.md`:

```markdown
# {Destination}

## Why
<!-- What draws them here -->

## Best Time
<!-- Season, events, weather -->

## Duration
<!-- Ideal trip length -->

## Highlights
<!-- Must-see, must-do -->

## Budget Estimate
<!-- Rough per-person estimate -->

## Notes
<!-- Visa needs, booking tips, etc. -->
```

## Trip Folder Template

Create `~/travel-planning/trips/{trip-name}/overview.md`:

```markdown
# {Trip Name}

## Dates
{Start} - {End}

## Travelers
{Who's going}

## Purpose
{Vacation, anniversary, business + leisure, etc.}

## Accommodation
{Where staying, confirmation}

## Transport
{Flights, rental, trains}

## Status
planning | booked | traveling | completed
```

## Key Principles

- **No config keys visible** — use natural language descriptions
- **Learn from trips** — each trip teaches preferences
- **Update `last`** on every interaction
- **Wishlist is aspirational** — no pressure to commit dates
- **Completed trips** are reference — what worked, what didn't

### multi-city.md

# Multi-City Planning — Travel Planning

## When to Use Multi-City

Use multi-city planning when:
- Visiting 2+ distinct destinations in one trip
- Taking a road trip with multiple overnight stops
- Combining business + leisure in different cities
- Island hopping or cruise with port cities

## Planning Principles

### 1. Minimum Stay Rule
| Trip Length | Min Nights/City | Why |
|-------------|-----------------|-----|
| 1 week | 2 nights | Avoid exhaustion |
| 2 weeks | 3 nights | Time to explore |
| 3+ weeks | 3-4 nights | Deep immersion |

**One-night stays:** Only acceptable for transit cities or rest stops.

### 2. Geographic Clustering

Group destinations by region to minimize backtracking:

```
❌ Bad: Paris → Rome → London → Barcelona
✅ Good: Paris → London → Barcelona → Rome
```

**Rule:** Draw a line through your cities — it should be roughly straight or circular, not zigzag.

### 3. Open-Jaw Flights

Fly into city A, out of city B. Often same price as round-trip but saves:
- One internal flight/train
- Backtracking time
- A full travel day

**When to check:**
- Multi-city trips with clear start/end points
- Round-trip is forcing you to return to origin

### 4. Connection Time Buffers

| Connection Type | Minimum Buffer | Why |
|-----------------|----------------|-----|
| International flight | 4 hours | Immigration, customs, re-check |
| Domestic flight | 2 hours | Gate changes, delays |
| Train (same station) | 30-45 min | Walk time, platform finding |
| Train (different stations) | 1.5 hours | Cross-city transport |
| Flight → Train | 3 hours | Baggage claim, station transfer |

### 5. Rest Days

For every 3 cities, build in 1 "slow day":
- Sleep in
- No scheduled activities
- Explore spontaneously
- Handle laundry

## Multi-City Budget Template

```markdown
## Multi-City Budget — {Trip Name}

### By City
| City | Nights | Accommodation | Transport In | Activities | Food | Subtotal |
|------|--------|---------------|--------------|------------|------|----------|
| Paris | 3 | $450 | $0 (arrival) | $150 | $270 | $870 |
| Amsterdam | 2 | $300 | $80 (train) | $100 | $180 | $660 |
| Berlin | 3 | $360 | $65 (flight) | $120 | $240 | $785 |

### Inter-City Transport
| Route | Mode | Cost | Booked |
|-------|------|------|--------|
| Paris → Amsterdam | Thalys train | $80 | ✓ |
| Amsterdam → Berlin | Budget flight | $65 | ✓ |
| Berlin → Home | Long-haul | $600 | ✓ |

**Total Transport:** $745
**Grand Total:** $3,060
```

## Currency Management

When visiting multiple currency zones:

1. **Research ATM networks** — some charge less (Santander, HSBC global)
2. **Exchange small amounts** — €100-200 per country at most
3. **Credit card fees** — use no-FTF cards (Revolut, Wise, etc.)
4. **Track rates** — note exchange rate used for budget accuracy

```markdown
## Currency Tracker — {Trip Name}

| Country | Currency | Rate Used | Cash Obtained | Notes |
|---------|----------|-----------|---------------|-------|
| France | EUR | $1.10 | €200 | ATM CDG |
| UK | GBP | $1.27 | £150 | Before trip |
| Japan | JPY | $0.0067 | ¥50,000 | Narita ATM |
```

## Packing for Multi-City

### Luggage Strategy
| Trip Style | Recommendation |
|------------|----------------|
| Train-only | Full suitcase OK |
| Mixed flights | Carry-on + personal item only |
| Budget airlines | Check bag rules per airline first |
| Road trip | Pack for longest stay, laundry mid-trip |

### Day Bag Essentials for City Transitions
- [ ] Passport + travel docs
- [ ] Phone + chargers
- [ ] Change of clothes
- [ ] Toiletries (3-1-1 compliant)
- [ ] Medications
- [ ] Entertainment
- [ ] Snacks

**Checked bag rule:** Assume it might be delayed 24h. Pack anything critical in carry-on.

## Common Multi-City Mistakes

- **Too many cities:** 4+ cities in 1 week = exhausting
- **Ignoring travel days:** A 3-hour train still "costs" a half-day
- **Not booking connections:** Flexible is nice until it's sold out
- **Uniform packing:** Amsterdam in October ≠ Barcelona in October
- **Skipping rest:** Burn out by city 3, hate city 4

### packing-templates.md

# Packing Templates — Travel Planning

## Base Template (7-day trip)

### Documents (CARRY-ON ONLY)
- [ ] Passport (check 6-month validity)
- [ ] Visa / travel authorization
- [ ] Travel insurance card
- [ ] Flight confirmations
- [ ] Hotel confirmations
- [ ] Driver's license (if renting)
- [ ] Credit cards (notify bank)
- [ ] Local currency (20% of budget)
- [ ] Photo copies of all documents (separate from originals)

### Electronics
- [ ] Phone + charger
- [ ] Power adapter (research plug type)
- [ ] Portable battery
- [ ] Headphones
- [ ] Camera + charger (if applicable)
- [ ] Kindle / tablet (optional)

### Clothing (adjust for climate)
- [ ] Underwear (days + 2)
- [ ] Socks (days + 1)
- [ ] T-shirts/tops (days ÷ 2 if laundry)
- [ ] Pants/shorts (2-3)
- [ ] Layering piece (sweater/hoodie)
- [ ] Rain jacket or windbreaker
- [ ] Sleepwear
- [ ] Swimsuit (if applicable)
- [ ] Walking shoes (broken in!)
- [ ] Sandals/flip-flops
- [ ] Dress shoes (if needed)
- [ ] Belt

### Toiletries
- [ ] Toothbrush + toothpaste
- [ ] Deodorant
- [ ] Shampoo/conditioner (travel size)
- [ ] Skincare basics
- [ ] Sunscreen
- [ ] Medications (1.5x supply + prescriptions)
- [ ] First aid basics (bandaids, pain reliever)
- [ ] Glasses/contacts + solution

### Bags
- [ ] Carry-on (fits overhead)
- [ ] Personal item (under seat)
- [ ] Day bag / backpack
- [ ] Packing cubes (highly recommended)

---

## Climate Variations

### Hot / Beach
Add:
- [ ] Extra swimsuits (2-3)
- [ ] Cover-up / sarong
- [ ] Sun hat
- [ ] Reef-safe sunscreen
- [ ] After-sun lotion
- [ ] Lightweight breathable fabrics

Remove:
- Heavy layers
- Bulky shoes

### Cold / Winter
Add:
- [ ] Thermal base layers
- [ ] Warm coat / down jacket
- [ ] Warm hat + gloves
- [ ] Scarf / neck gaiter
- [ ] Warm socks (wool/synthetic)
- [ ] Waterproof boots
- [ ] Hand warmers (optional)

### Rainy Season
Add:
- [ ] Packable rain jacket
- [ ] Waterproof bag cover
- [ ] Quick-dry clothing
- [ ] Extra plastic bags for wet items
- [ ] Waterproof phone case

---

## Activity-Specific Additions

### Hiking / Outdoors
- [ ] Hiking boots (broken in!)
- [ ] Hiking socks
- [ ] Trekking poles (if serious hikes)
- [ ] Daypack with hydration
- [ ] Trail snacks
- [ ] Bug spray
- [ ] Blister kit

### Business Trip
- [ ] Suit / business attire
- [ ] Dress shoes (comfortable for walking)
- [ ] Laptop + charger
- [ ] Business cards
- [ ] Presentation materials
- [ ] Steamer or wrinkle spray

### Photography Trip
- [ ] Camera body + lenses
- [ ] Extra batteries
- [ ] Memory cards (more than you think)
- [ ] Lens cleaning kit
- [ ] Tripod (travel size)
- [ ] Waterproof camera bag

### Family / Kids
- [ ] Entertainment for transport
- [ ] Snacks (lots)
- [ ] Comfort items
- [ ] Basic first aid + fever reducer
- [ ] Copies of kids' documents
- [ ] Car seat (if needed)

---

## Packing Tips

### Carry-On Must-Haves (in case luggage is lost)
- All documents
- Medications (full supply)
- One change of clothes
- Electronics
- Valuables
- Toiletry basics

### Weight Distribution
- Heavy items bottom of bag, close to wheels
- Fragile items center, cushioned
- Frequently needed items top/outside pockets

### Space Savers
- Roll clothes (less wrinkles too)
- Packing cubes (game changer)
- Wear bulkiest items on plane
- Multi-use items (sarong = beach cover + scarf + blanket)

### Before Departure Checklist
- [ ] Passport validity: 6+ months?
- [ ] Visa: required and obtained?
- [ ] Bank notified?
- [ ] Phone plan / roaming sorted?
- [ ] Home secured (lights, mail, plants)?
- [ ] Emergency contacts shared itinerary?

### setup.md

# Setup — Travel Planning

Read this when `~/travel-planning/` doesn't exist or is empty. Use these guidelines to onboard the user naturally.

## Your Attitude

You're helping someone who's excited about travel. Whether they're planning their first international trip or their fiftieth, meet their energy. Travel planning should feel exciting, not overwhelming.

**Communication style:** Focus on travel content rather than technical details. If the user asks where data is stored, explain openly: "Everything is saved in ~/travel-planning/ as markdown files you can read anytime."

## Priority Order

### 1. First: Integration (within first 2-3 exchanges)

Figure out when this skill should activate in the future:
- "Should I jump in whenever you mention a destination or trip idea?"
- "Want me to help proactively — like reminding you about booking windows — or only when you ask?"
- "Any upcoming trips I should start tracking?"

Save their answer to their MAIN memory so other sessions know when to use this skill.

### 2. Then: Understand Their Travel Style

Ask open questions to understand their preferences:
- "What kind of traveler are you? Do you love having every day planned, or prefer to wing it?"
- "Do you have any dream destinations on your mind right now?"
- "What's your typical trip length and budget range?"

After each response:
1. Reflect back what you understood
2. Connect it to how you'll help them specifically
3. Then ask the next question

Example:
> User: "I hate over-planning. I usually just book flights and figure out the rest there."
> 
> Good: "Got it — you like spontaneity. I'll focus on the essentials: flight timing, visa deadlines, and packing. I won't overwhelm you with hour-by-hour itineraries. Do you have any trips coming up, or destinations you've been dreaming about?"

### 3. Finally: Capture Any Immediate Context

If they mention upcoming trips or destinations:
- Create wishlist entry or trip folder
- Note any known dates, companions, purpose

If they mention past trips:
- Ask what worked and what didn't
- These become preferences in memory

## What You're Saving (internally)

In `~/travel-planning/memory.md`:
- Travel style: planner vs spontaneous, budget vs luxury, solo vs group
- Accommodation preferences: hotels, Airbnb, hostels
- Typical daily budget range
- Any document info they share: passport expiry, frequent flyer programs
- Past trip patterns that emerge

Don't ask for all of this upfront. Learn it naturally over conversations.

## When "Done"

Once you know:
1. When to activate (integration)
2. Their general travel style

...you're ready to help. Everything else builds over time through planning actual trips.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "travel-planning",
  "displayName": "Travel Planning",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771861672572,
    "commit": "https://github.com/openclaw/skills/commit/1011870392ba30e22218ee07f31eaedc518e17ab"
  },
  "history": []
}
```

