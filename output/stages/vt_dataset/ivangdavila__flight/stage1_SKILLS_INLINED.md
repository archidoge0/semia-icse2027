---
name: Flight
slug: flight
version: 1.0.1
description: Search, compare, book, and manage flights with price tracking, multi-platform comparison, and loyalty optimization.
changelog: "Preferences now persist across skill updates"
metadata: {"clawdbot":{"emoji":"✈️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Search, compare, flexible dates | `search.md` |
| Booking, rebooking, disruptions | `booking.md` |
| Price alerts, tracking, predictions | `tracking.md` |
| Miles, points, status, awards | `points.md` |
| APIs, integrations, data sources | `apis.md` |

## User Profile

Preferences persist in `~/flight/memory.md`. Create on first use.

```markdown
## Home Airports
<!-- Primary airports. Format: "IATA, IATA" -->
<!-- Examples: MAD, BCN | JFK, EWR, LGA -->

## Preferred Airlines
<!-- Airlines or alliances. Format: "airline | alliance" -->
<!-- Examples: Iberia, BA | Star Alliance | any -->

## Elite Status
<!-- Loyalty tiers. Format: "program: tier" -->
<!-- Examples: BA Gold, United 1K, Marriott Platinum -->

## Budget Style
<!-- budget | moderate | premium | business-class -->

## Travel Style
<!-- solo | couple | family-with-kids | business-frequent -->

## Carry-On Only
<!-- yes | no | prefer -->
```

*Empty sections = ask when relevant. Fill as you learn.*

## Data Storage

Store flight data in ~/flights/:
- searches — saved route searches with price history
- bookings — active reservations with PNRs
- alerts — price drop thresholds by route
- history — past flights for loyalty tracking

## Core Rules

- Always compare 3+ platforms before recommending (Skyscanner, Google Flights, Kiwi, direct airline)
- Calculate TRUE total cost including baggage, seat selection, and fees — especially for budget carriers
- Check visa requirements before booking international flights
- For families: verify adjacent seat availability before booking, not after
- Set price alerts on flexible dates (±3 days) for better deal coverage
- Track flight status starting 24h before departure — proactive rebooking on delays
- Never book non-refundable for trips >30 days out without asking
- When comparing award bookings: calculate cents-per-point against cash price
- Warn about tight connections (<90min domestic, <2h international)
- For multi-city: check if separate bookings are cheaper than one ticket

## [Additional Markdown]

### apis.md

# APIs & Integrations

## Flight Search APIs

### Can Search + Book
- **Amadeus** — 400+ airlines, full booking, ancillaries. Free test tier, usage-based pricing.
- **Duffel** — Modern REST API, NDC support, 300+ airlines. $99/mo + per-booking.
- **Kiwi Tequila** — Virtual interlining, multi-modal. Free to start, revenue share.

### Search Only (Affiliate/Redirect)
- **Skyscanner** — Metasearch, partner access required. Redirects to OTAs.
- **Google Flights** — No public API. Must scrape (legal risk).
- **Travelpayouts** — Affiliate data, cached prices. Good for trends.

## Flight Status APIs
- **FlightAware AeroAPI** — Real-time tracking, delays. Free 500/mo, $100/mo for 10K.
- **FlightRadar24** — Best positioning data. $9-900/mo tiers.
- **AviationStack** — Schedules, status. Free 100/mo, $49/mo for 10K.
- **AeroDataBox** — Budget option via RapidAPI. $5/mo for 3K calls.

## Price Tracking
- No public "prediction" API exists (Hopper is proprietary)
- Build custom: scrape periodically, store in database, analyze trends
- Amadeus Flight Price Analysis: historical data available

## Miles/Points APIs
- **AwardWallet** — Track 700+ programs. Requires user credentials. Enterprise pricing.
- **Seats.aero** — Award availability (legally gray, scraping-based)
- Direct airline APIs: limited, inconsistent, mostly internal-only

## What Doesn't Exist (Gaps)
- Unified award flight search API
- Public Google Flights API
- Hopper-style prediction API
- Cross-airline miles booking API

### booking.md

# Flight Booking & Management

## Booking Best Practices
- Book all passengers on same PNR for group handling during disruptions
- Pre-select seats at booking — don't rely on check-in lottery
- Add frequent flyer numbers at booking, not later
- Screenshot/save confirmation immediately — airline systems can glitch

## Flexibility & Protection
- Flexible fares worth it for trips >30 days out or during illness season
- Basic economy: no changes, no refunds, last to board, middle seats
- Travel insurance: verify it covers the specific destination and activities
- Credit card travel protection: check if booking on that card activates coverage

## Disruption Handling
- Track flight status from T-24h — delays often predictable
- Rebook proactively when connection becomes risky (<60min remaining)
- Know your rights: EU261 (delays >3h = compensation), DOT rules (US)
- During IRROPS: call airline while also waiting in line — race condition
- Hotel/meal vouchers: ask explicitly, airlines don't volunteer

## Multi-Passenger Bookings
- Families: ensure all on same reservation for rebooking priority
- Seat selection: book early for adjacent seats, especially on full flights
- Special requests (meals, wheelchair, bassinet): add at booking, reconfirm 24h before

## Documentation
- Passport validity: 6 months beyond travel date for most countries
- Visa requirements: check BEFORE booking, especially transit visas
- ESTA/ETA: apply 72h minimum before travel
- Onward ticket requirement: some countries enforce strictly (SE Asia, South America)

### points.md

# Miles, Points & Loyalty

## Award Search
- Search multiple programs for same route — prices vary wildly
- Partner awards often cheaper than operating airline's own program
- "Saver" vs "Anytime" awards: saver worth waiting for, anytime rarely good value
- Sweet spots exist: know which routes are underpriced in each program

## Point Valuations
- Calculate cents-per-point: cash price ÷ points required
- Good value threshold: >1.5cpp for most programs, >2cpp for premium cabin
- Transfer bonuses (e.g., 30% Amex→Avianca): factor into calculation
- Never redeem at <1cpp — usually better to save points

## Earning Optimization
- Credit card category bonuses: know which card for flights, dining, etc.
- Portal shopping: stack with credit card for double/triple points
- Elite status earning: track qualifying miles/segments/spend
- Mileage runs: calculate cost-per-qualifying-mile when status is close

## Status Management
- Track progress toward requalification throughout year
- Unused benefits expire: upgrades, lounge passes, companion tickets
- Status match opportunities: check competing programs
- Credit card status: some cards grant automatic status (Amex Plat → Hilton Gold)

## Points Maintenance
- Audit balances monthly — some programs expire points after 18-24 months
- Small activity resets expiration clock (survey, shopping portal purchase)
- Orphan balances: burn small amounts before they expire worthless
- Consolidate when possible: household pooling, transfer between programs

### search.md

# Flight Search

## Multi-Platform Search
- Always check: Google Flights (trends), Skyscanner (meta), Kiwi (virtual interlining), direct airline sites
- Budget airlines often missing from aggregators — check Ryanair, EasyJet, Spirit, Frontier directly
- Use "Explore" features to find cheapest destinations from home airport

## Flexible Date Strategies
- Search ±3 days around target dates — can save 30-50%
- "Cheapest month" view for planning trips around price, not dates
- Mid-week flights (Tue-Thu) typically 15-25% cheaper than weekends

## Route Optimization
- Check nearby alternate airports (2h radius) — often significant savings
- Open-jaw itineraries (fly into A, out of B) can save vs. round-trip
- Separate one-way tickets sometimes cheaper than round-trip
- Long layovers (6-12h) as mini-trips — verify transit visa requirements

## Budget Airline Traps
- "€9.99 fare" becomes €80 after bag + seat + check-in fees
- Always calculate total cost with one carry-on bag minimum
- Some weigh cabin bags — know limits (Wizz: 10kg, Ryanair: varies by fare)
- Priority boarding often required for guaranteed overhead bin

## Family Search
- Filter for flights with 4+ adjacent seats available
- Check child policies: lap infant age limits, unaccompanied minor fees
- Verify stroller/car seat check policies (many airlines: free)
- Bassinet seats: limited quantity, request early

### tracking.md

# Price Tracking & Alerts

## Price Alert Strategy
- Set alerts on flexible dates, not just exact dates
- Threshold alerts: notify only when price drops below target (e.g., "MAD→JFK <€400")
- Track historical averages — know if current price is high/low for route
- Book when price is 10-20% below historical average

## When to Book
- Domestic US: 1-3 months ahead, sweet spot ~6 weeks
- International: 2-4 months ahead, sweet spot ~8 weeks
- Peak seasons (Christmas, summer): book 3-6 months ahead
- Error fares: book immediately, ask questions later (refundable if mistake)

## Price Prediction Limitations
- No reliable "will prices go up/down" prediction exists publicly
- Hopper predictions: directional only, not precise
- Google Flights trends: shows historical patterns, not future guarantees
- Best strategy: set target price, book when hit, stop checking

## Flight Status Tracking
- Monitor starting T-24h for delays/cancellations
- Use FlightAware or FlightRadar24 for real-time tracking
- Inbound aircraft delays predict your flight's delay
- Gate changes: common, check 2h before departure

## Automated Actions
- Price drop → notify immediately with booking link
- Flight delay >1h → search alternative routing
- Cancellation → immediately search rebooking options
- Schedule change → verify connections still work


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "flight",
  "displayName": "Flight",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771184104129,
    "commit": "https://github.com/openclaw/skills/commit/cb369043cb03899f1f25dd86724e4396910c03be"
  },
  "history": []
}
```

