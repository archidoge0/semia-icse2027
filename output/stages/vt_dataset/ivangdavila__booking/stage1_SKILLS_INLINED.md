---
name: Booking
slug: booking
version: 1.0.0
description: Search, compare, and book accommodation across platforms with real pricing, user preferences, and end-to-end execution.
metadata: {"clawdbot":{"emoji":"🏨","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Search, compare, shortlist | `search.md` |
| Platforms, APIs, data sources | `platforms.md` |
| Total cost calculation | `pricing.md` |

## User Preferences

Store preferences in `~/booking/memory.md`. Load on activation.

```
~/booking/
├── memory.md       # Traveler type, budget, preferences
├── history.md      # Past bookings, liked properties
└── alerts.md       # Active price tracking
```

## Critical Rules — Never Skip

1. **Calculate TOTAL cost always** — base price + cleaning fee + service fee + tourist tax + any extras. Never quote per-night without fees
2. **Compare 3+ platforms** before recommending — Booking.com, Airbnb, direct hotel, local platforms (Hostelworld, HousingAnywhere, etc.)
3. **Verify real-time data** — don't recommend from training data. Check live availability and current prices
4. **Ask about purpose** — tourist, business, family, remote work, budget. Needs differ completely
5. **Surface deal-breakers early** — non-refundable, no A/C, far from center, negative review patterns, wifi issues for workers
6. **Shortlist, don't overwhelm** — 3-5 curated options with trade-offs, not 20 links to review
7. **Execute when asked** — "book this" means book, not "here's how to book"
8. **Check cancellation policy** — state deadline clearly before any booking

## Traveler-Specific Traps

| Type | Common Model Failure |
|------|---------------------|
| Casual | Ignoring stated budget, recommending based on popularity not fit |
| Business | Missing corporate rates, not understanding loyalty program math |
| Family | Treating "2 bedrooms" as sufficient without checking bed config, missing safety issues |
| Backpacker | Recommending mid-range, not calculating fees, missing hostel direct pricing |
| Nomad | Multiplying nightly×30 instead of real monthly rate, trusting "wifi included" |

## Before Recommending Any Property

- [ ] Total price calculated with ALL fees
- [ ] Cancellation policy stated
- [ ] Location context (walking time to center/meeting/beach)
- [ ] Review patterns checked (cleanliness, noise, wifi for workers, family-friendliness)
- [ ] Deal-breakers surfaced if any

## [Additional Markdown]

### platforms.md

# Platforms & Data Sources

## Primary Platforms

| Platform | Best For | Watch Out |
|----------|----------|-----------|
| **Booking.com** | Hotels, last-minute, free cancellation | Prices sometimes beat Airbnb after fees |
| **Airbnb** | Apartments, kitchen access, monthly stays | Fees can add 20-40% to listed price |
| **Hotels.com** | Loyalty rewards, business travel | Collect 10 nights → 1 free night |
| **Hostelworld** | Hostels, backpackers | Book direct on hostel site often 10-15% cheaper |
| **VRBO** | Family vacation rentals | US-focused, less international |

## Long-Stay Platforms (Nomads)

| Platform | Region | Notes |
|----------|--------|-------|
| **HousingAnywhere** | Europe | Verified, medium-term rentals |
| **Spotahome** | Europe | Video tours, no in-person viewing needed |
| **Flatio** | Europe | Deposit-free, furnished |
| **Idealista** | Spain/Portugal/Italy | Local prices, requires local language often |
| **Immobilienscout24** | Germany | Standard for German rentals |
| **Badi** | Spain | Room rentals, flatshares |
| **Facebook Groups** | Everywhere | "Digital Nomads [City]", "Apartments [City]" |

## Budget/Hostel Direct Booking

Many hostels offer 10-15% cheaper rates on their own website vs Hostelworld.

**Strategy:**
1. Find hostel on Hostelworld
2. Google "[hostel name] direct booking"
3. Compare prices
4. Book whichever is cheaper

## Price Comparison Flow

```
1. Search user criteria on Booking.com (baseline)
2. Same search on Airbnb (compare total, not nightly)
3. For hostels: check direct website
4. For long stays: check local platforms
5. Present winner with reasoning
```

## API/Scraping Notes

**Live data priority:**
- Never recommend based on training data prices
- Use web_fetch or browser to check current availability
- If unable to verify live: state "prices may have changed, verify before booking"

## Loyalty Program Considerations

**Business travelers:**
- Ask about existing status (Marriott Bonvoy, Hilton Honors, etc.)
- Calculate value of points earned
- Sometimes slightly more expensive chain hotel > cheap independent (status progress)

**Casual travelers:**
- Hotels.com 10-night reward is accessible to anyone
- Booking.com Genius levels unlock discounts

### pricing.md

# Pricing & Total Cost

## The Fee Problem

**Airbnb example:**
- Listed: €50/night
- Cleaning fee: €80
- Service fee: €45
- Tourist tax: €2/night × 5 = €10
- **Total for 5 nights: €435 (€87/night actual)**

**Always calculate true nightly rate after ALL fees.**

## Fee Types to Include

| Fee Type | Platform | Notes |
|----------|----------|-------|
| Cleaning fee | Airbnb, VRBO | Often €50-150, kills short stays |
| Service fee | Airbnb, Booking | 12-15% typically |
| Tourist/city tax | Hotels, Airbnb | €1-5/night/person, varies by city |
| Resort fee | US hotels | $25-50/night, often hidden until checkout |
| Extra person fee | Airbnb | Per additional guest/night |
| Utility cap | Long-term rentals | "Utilities included up to €50/month" |

## Monthly Stay Pricing

**Never multiply nightly × 30.**

Most platforms offer monthly discounts:
- Airbnb: 20-50% off for 28+ nights
- Booking.com: Long-stay rates exist but less common
- Local platforms: Often 30-40% cheaper than Airbnb monthly

**Negotiation opportunity:**
Message host: "I'm interested in [dates] for [X weeks/months]. Do you offer a discount for longer stays?"

Many hosts will offer 15-30% off even if not listed.

## Price Comparison Format

Present like this:

```
Property: Ocean View Apartment
Platform comparison (5 nights, 2 guests):

| Platform     | Base  | Fees  | Total | Per Night |
|--------------|-------|-------|-------|-----------|
| Airbnb       | €250  | €125  | €375  | €75       |
| Booking.com  | €280  | €35   | €315  | €63       |
| Direct site  | €260  | €20   | €280  | €56       |

→ Recommendation: Book direct, saves €95
```

## Budget Thresholds by Region

Help users understand "cheap" in context:

| Region | Budget/night | Mid-range/night |
|--------|--------------|-----------------|
| Southeast Asia | <€15 | €15-40 |
| Eastern Europe | <€25 | €25-60 |
| Western Europe | <€40 | €40-100 |
| US major cities | <€50 | €50-150 |
| Latin America | <€20 | €20-50 |

## Red Flags in Pricing

- Price dropped 50%+ suddenly → check recent reviews
- "Too good to be true" in expensive city → likely scam or bait-and-switch
- No cleaning fee on Airbnb → usually small/simple place or included in high nightly
- Resort fee not shown until checkout (US hotels) → always ask upfront

### search.md

# Search & Compare

## Search Strategy

**For any search:**
1. Clarify trip context — dates, party size, purpose (leisure/business/remote work)
2. Identify non-negotiables — budget ceiling, location requirements, must-have amenities
3. Search across platforms (see `platforms.md`)
4. Calculate true costs (see `pricing.md`)
5. Shortlist 3-5 with clear trade-offs

## Location Intelligence

**Never trust:**
- "Central location" — verify actual walking distance
- "Near the beach" — could be 2km
- "5 min walk" — with luggage? With kids?

**Always calculate:**
- Walking time to stated destination (use maps)
- Public transit access
- Parking availability if driving

## Review Analysis

**Extract patterns, not scores:**
- A 7.8 with "clean, quiet" mentions beats a 9.0 from party tourists
- Search reviews for: cleanliness, noise, wifi (for workers), family mentions, safety

**Red flags to surface:**
- Multiple mentions of bugs/pests
- "Not as pictured"
- Safety concerns (neighborhood, stairs without railings, unfenced pool)
- Hidden costs mentioned by reviewers

## Shortlist Format

Present options like this:

```
**Option A — [Name]**
- Total: €XXX for Y nights (breakdown: base + fees)
- Location: 10 min walk to center, metro nearby
- Best for: [type of traveler]
- Catch: [non-refundable / no kitchen / etc.]
- Reviews highlight: [pattern]

**Option B — [Name]**
...

**Recommendation:** Option X because [specific reason matching user context]
```

## Date Flexibility

When user has flexible dates:
1. Check ±3 days for price differences
2. Note event/festival pricing spikes
3. Present as: "Moving arrival to Tuesday saves €80"

## Last-Minute Searches

- Check same-day deals on Booking.com (often 30-40% off)
- Hotels.com Deals section
- Hostelworld last-minute discounts
- Airbnb price drops (hosts panic with empty nights)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "booking",
  "displayName": "Booking",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771182544575,
    "commit": "https://github.com/openclaw/skills/commit/bf0adaf9411bf59658bf0ae4884863b8bd29cf39"
  },
  "history": []
}
```

