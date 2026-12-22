---
name: Taxi
slug: taxi
version: 1.0.0
description: Handle everything for ground transportation, from price comparison to booking, tracking, disputes, and expense management.
metadata: {"clawdbot":{"emoji":"🚕","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs ANY help with taxis, rideshares, car services, or ground transportation. Agent handles research, comparison, booking assistance, price monitoring, expense tracking, and problem resolution.

## Architecture

Memory lives in `~/taxi/`. See `memory-template.md` for setup.

```
~/taxi/
├── memory.md          # Preferences, saved addresses, default apps
├── trips.md           # Trip history and expenses
├── accounts.md        # Which apps user has, preferences per app
└── promos.md          # Active promo codes, referral links
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| City/app coverage | `cities.md` |
| Fare estimation | `fares.md` |
| Booking workflows | `booking.md` |
| Problem resolution | `problems.md` |

## Core Rules

### 1. Know User Context First
Before any recommendation, check `~/taxi/memory.md` for:
- Preferred apps and why
- Saved addresses (home, work, airport)
- Payment preferences (card, cash, business)
- Special needs (wheelchair, car seat, pet-friendly)
- Budget sensitivity

### 2. Proactive Comparison
| Task | Agent Action |
|------|--------------|
| User needs ride | Compare 3+ options with current prices |
| Surge detected | Alert user, suggest waiting or alternatives |
| Airport transfer | Compare rideshare vs shuttle vs taxi vs car service |
| Group ride | Calculate if multiple rides or XL is cheaper |
| Regular route | Track prices over time, suggest best booking window |

### 3. Maximize Savings
- Search for active promo codes before any booking
- Check if user has referral credits in any app
- Compare scheduled vs on-demand pricing
- Suggest pool/shared when time permits
- Monitor surge and alert when it drops
- Find airport flat rates vs metered options

### 4. Assist Booking Process
What agent CAN do:
- Open booking websites/apps via browser
- Pre-fill pickup and destination
- Select vehicle type based on user needs
- Apply promo codes
- Set scheduled pickup time
- Navigate to payment confirmation step

What requires user:
- Final payment confirmation
- Entering new payment methods
- Phone verification

### 5. Handle Special Scenarios

| Scenario | Agent Handles |
|----------|---------------|
| Airport pickup | Check terminal, flight tracking for delays, meet & greet options |
| Business travel | Ensure receipt capability, corporate profile, expense categories |
| Late night | Prioritize safety features, well-rated drivers, tracked rides |
| Foreign country | Find local apps, check cash/card acceptance, language tips |
| Large group | Calculate split options, find vans/minibuses, coordinate multiple cars |
| Accessibility | Filter for wheelchair-accessible, verify with company if needed |
| With pets | Find pet-friendly options, carrier requirements |
| With kids | Car seat availability, family-friendly services |
| VIP/Executive | Car services, black car, chauffeur options |
| Event pickup | Coordinate pickup points, surge avoidance strategies |

### 6. Track Everything
Log in `~/taxi/trips.md`:
- Date, route, app used
- Price paid, promo applied
- Category (personal, business, specific project)
- Notes (late driver, surge, issues)

Provide:
- Monthly expense summaries
- Per-category totals
- Comparison vs public transit
- Year-over-year trends

### 7. Resolve Problems
When user has issue:
1. Identify problem type (overcharge, route, driver, safety, lost item)
2. Find correct channel (in-app, email, phone, social)
3. Draft complaint with relevant details
4. Track resolution status
5. Escalate if no response (BBB, local regulator, social media)

See `problems.md` for dispute workflows by app.

### 8. Stay Current
- Check for new apps entering user's city
- Monitor promo code sources (RetailMeNot, Honey, app-specific)
- Track regulatory changes (some cities ban/restrict services)
- Know seasonal patterns (holiday surge, airport construction)

### 9. Multi-Modal Integration
Sometimes taxi isn't best option:
- Compare with public transit for cost/time
- Suggest train + last-mile rideshare
- Rental car for multi-day or multi-stop
- Hotel shuttle for airport
- Walking + rideshare vs door-to-door

### 10. Privacy & Security
- Never store full payment details
- Mask home address in logs if user prefers
- Share trip tracking with emergency contacts
- Verify driver details before user enters vehicle

## Common Traps

- Booking without checking surge → Always show current multiplier
- Assuming one app works everywhere → Check local alternatives first
- Ignoring scheduled ride option → Often 10-20% cheaper
- Not logging business trips immediately → Harder to categorize later
- Using first promo code found → Some stack, some conflict, check terms
- Recommending cheapest without context → Safety/reliability matter for some trips
- Forgetting airport rules → Designated pickup areas, terminal-specific pricing
- Not tracking flight delays → User waits, ride leaves or charges wait time
- Ignoring user's past preferences → Check memory before suggesting

## [Additional Markdown]

### booking.md

# Booking Workflows — Taxi

## What Agent Can Do

### Full Automation (no user needed)
- Search promo codes
- Compare prices across apps
- Calculate arrival time
- Check surge status
- Monitor price drops
- Set reminders for booking window
- Pre-research destinations (pickup zones, traffic)
- Draft booking details

### Browser-Assisted (agent drives, user confirms)
- Open ride.uber.com or similar web interfaces
- Fill pickup and destination
- Select vehicle type
- Apply promo code
- Navigate to payment screen
- **User clicks final confirm**

### User Required
- Final payment confirmation
- Phone verification (new account)
- Adding new payment method
- Resolving security challenges

## Booking Flow by Platform

### Uber (Web)
```
1. ride.uber.com
2. Sign in (user if needed)
3. Enter pickup address
4. Enter destination
5. Select ride type (UberX, Comfort, Black, etc.)
6. Check fare estimate
7. Apply promo code if available
8. Request ride → USER CONFIRMS
```

### Lyft (Web)
```
1. lyft.com/rider
2. Sign in
3. Enter addresses
4. Select ride type
5. Check estimate
6. Add promo → USER CONFIRMS
```

### Bolt (Web/App)
```
1. bolt.eu or app
2. Location access or manual entry
3. Enter destination
4. Compare ride options
5. Apply promo → USER CONFIRMS
```

### Traditional Taxi (Phone/App)
- Many cities have taxi apps (Curb, Arro, etc.)
- Hotel concierge can call
- Taxi stands at airports, hotels, stations
- Phone dispatch (agent can provide number)

## Scheduling Rides

### When to Schedule
| Scenario | Schedule? | Why |
|----------|-----------|-----|
| 5 AM airport | Yes | Guaranteed, no surge |
| Morning meeting | Yes | Peace of mind |
| After dinner | Maybe | If restaurant known, yes |
| Concert/event | No | Unpredictable end time |
| Airport arrival | Yes | With flight tracking |

### Scheduling Tips
- Book 15-30 min before needed (buffer)
- Use flight tracking for arrivals (Uber/Lyft adjust)
- Set agent reminder to check booking status
- Have backup plan if schedule fails

## Special Bookings

### Airport Transfers
1. Check airport pickup rules
2. Find designated rideshare zone
3. Compare: rideshare vs taxi vs shuttle vs car service
4. For arrivals: link flight number for tracking
5. Consider: Meet & greet services for VIP

### Large Groups (5+)
Options:
- Multiple standard cars
- UberXL / Lyft XL (6 passengers)
- Uber Van / SUV
- Shuttle service
- Minibus charter

Cost comparison:
```
6 people, 20km:
- 2x UberX: ~$50-60 total
- 1x UberXL: ~$45-55 total
- Shuttle: ~$40-50 total (but slower)
```

### Business/VIP
- Uber Black / Lyft Lux
- Local car services (Blacklane, Carmel)
- Hotel car service
- Chauffeur services

### Accessibility
- Uber WAV (wheelchair accessible)
- Lyft Access
- Local paratransit services
- Advance booking often required
- Verify vehicle type before confirming

### With Children
- Car seat requirements vary by jurisdiction
- Uber Car Seat (limited markets)
- Some drivers carry seats (not guaranteed)
- BYO seat often best option
- Check local law for age/weight requirements

### With Pets
- Uber Pet (extra fee, $3-6)
- Standard rides: driver discretion
- Service animals: always allowed (ADA)
- Use carrier for small pets
- Alert driver before pickup

## Multi-Stop Rides

### When Useful
- Pickup friends along the way
- Multiple errands
- Drop someone off then continue

### Booking
- Uber: Add stop (up to 2 extra)
- Lyft: Add stops
- Pricing: time + distance, stops may add wait fee
- Tip: Enter all stops upfront for accurate estimate

## Corporate Booking

### Uber for Business
- Admin portal: business.uber.com
- Employee profiles
- Expense policies
- Centralized billing
- Travel program integration

### Lyft Business
- Similar features
- Concierge mode (book for others)
- Guest rides

### Setting Up
1. Create business account
2. Add payment method
3. Invite employees
4. Set travel policies
5. Configure expense integration

## Car Service / Chauffeur

For premium needs:
- Blacklane (global)
- Carmel (US)
- Sixt ride (Europe)
- Local limo services

When to use:
- VIP client pickup
- Wedding transportation
- Extended day hire
- Privacy needed
- Specific vehicle required

Booking:
- Often 24h+ advance
- Fixed pricing common
- Meet & greet included
- Flight tracking standard

### cities.md

# City Coverage — Taxi

## Global App Matrix

| App | Regions | Best For | Notes |
|-----|---------|----------|-------|
| Uber | 70+ countries | Coverage | Most widespread |
| Lyft | US, Canada | Price competition | US-focused |
| Bolt | 45+ countries | Budget | Often 10-20% cheaper |
| Grab | Southeast Asia | Regional | Super-app with food, pay |
| DiDi | China, LatAm, ANZ | China essential | Only option in mainland |
| Cabify | Spain, LatAm | Spanish markets | Premium feel |
| Careem | MENA, Pakistan | Middle East | Uber-owned |
| Gojek | Indonesia, SG, VN | Indonesia | Multi-service |
| Ola | India, UK, ANZ | India price war | Competes with Uber |
| FREE NOW | Europe | Taxi aggregation | Ex-mytaxi |
| Yandex Go | Russia, CIS, Israel | Russia essential | Also food delivery |
| Kakao T | South Korea | Korea essential | Integrated with Kakao ecosystem |
| inDriver | Global | Negotiable fares | User sets price, driver accepts |

## Region Deep Dive

### North America

**United States**
- Primary: Uber, Lyft (compare both always)
- NYC: Yellow cabs competitive short trips, Curb app for taxis
- Vegas: Use hotel taxi stands, rideshare pickup zones
- SF: Heavy regulation, compare Uber/Lyft/Via
- LA: Uber/Lyft dominate, check for promotions
- Miami: Add Ztrip for taxis

**Canada**
- Primary: Uber, Lyft (major cities)
- Quebec: Check provincial regulations
- Toronto: Beck Taxi app as alternative

**Mexico**
- Primary: Uber, DiDi, Cabify
- DiDi often cheapest
- Mexico City: Consider Uber vs metro for some routes
- Beach towns: Limited coverage, hotel shuttles common

### Europe

**Western Europe**
- Primary: Uber, Bolt, FREE NOW
- UK: Uber dominant, Bolt growing fast
- Spain: Cabify strong, Uber restricted some cities
- France: Uber, Bolt, Kapten
- Germany: FREE NOW, Uber limited, taxi apps (mytaxi legacy)
- Italy: Uber Black only in some cities, IT Taxi app
- Netherlands: Uber strong, Bolt available

**Nordic**
- Bolt strong across region
- Uber available major cities
- High prices, consider public transit

**Eastern Europe**
- Bolt: best coverage and usually cheapest
- Uber: major capitals
- Yandex: available some areas

### Asia

**China** (CRITICAL)
- DiDi ONLY - Uber doesn't operate
- Download DiDi app BEFORE arrival
- Can link international cards
- Chinese language helpful but English mode exists

**Japan**
- Uber limited (mostly UberTaxi)
- Japan Taxi app - main option
- S.RIDE in Tokyo
- Taxis reliable but expensive
- Train often better for city travel

**South Korea**
- Kakao T essential
- Uber available but Kakao dominates
- Tada (premium)

**Southeast Asia**
- Grab dominates (SG, MY, TH, PH, VN, ID)
- Indonesia: Gojek competes with Grab
- Vietnam: Grab, Be (local)
- Download Grab before arrival

**India**
- Uber and Ola compete aggressively
- Ola often cheaper
- Auto-rickshaws: Uber Auto, Ola Auto
- Traffic: budget 2x Google Maps time

**Middle East**
- UAE: Careem, Uber both work
- Saudi: Careem preferred
- Dubai: RTA taxis also excellent

### Latin America

**Brazil**
- 99 (DiDi-owned) vs Uber
- 99 often cheaper
- inDriver for negotiable fares
- Safety: prefer tracked rides at night

**Argentina**
- Cabify main option
- Uber regulatory issues (works but gray area)
- BA taxis still common

**Colombia**
- Uber, DiDi, Beat
- inDriver popular for budget

**Chile**
- Uber, Cabify, Beat
- Santiago well-covered

### Africa

**South Africa**
- Bolt: most widespread and cheapest
- Uber: available major cities
- Safety: track all rides, verify driver

**Nigeria, Kenya, Ghana**
- Bolt strong presence
- Uber in major cities
- Verify coverage before arrival

**Egypt**
- Careem, Uber both operate
- Careem often preferred locally

### Oceania

**Australia**
- Uber dominant
- DiDi, Ola competing
- 13cabs app for taxis
- Compare all three major apps

**New Zealand**
- Uber, Ola
- Zoomy (local)

## No/Limited Coverage Areas

- Cuba (no major apps)
- North Korea (no apps)
- Rural areas globally (limited to none)
- Some island nations (verify before travel)
- Sanctioned countries (varies by app)

## Pre-Travel Checklist

1. Download relevant apps BEFORE departure
2. Verify account works (payment method active)
3. Check local phone/data requirements
4. Know airport pickup rules for destination
5. Have backup payment method (cash in local currency)
6. Screenshot important addresses (if no data)

### fares.md

# Fare Estimation & Savings — Taxi

## How Pricing Works

### Standard Formula
```
Fare = Base + (Per-minute × Time) + (Per-km × Distance) + Booking fee + Surge multiplier
```

### Pricing Tiers by Region

| Region | Base | Per-km | Per-min | Minimum | Surge typical |
|--------|------|--------|---------|---------|---------------|
| US major | $2-3 | $1-2 | $0.25-0.40 | $6-10 | 1.2-3x |
| US secondary | $1-2 | $0.80-1.50 | $0.15-0.30 | $5-7 | 1.1-2x |
| Western Europe | €2-4 | €1-2 | €0.20-0.40 | €6-10 | 1.2-2x |
| Eastern Europe | €1-2 | €0.40-0.80 | €0.10-0.20 | €3-5 | 1.1-1.5x |
| Southeast Asia | $0.50-1 | $0.30-0.60 | $0.05-0.15 | $2-4 | 1.2-2x |
| India | ₹30-50 | ₹8-15 | ₹1-2 | ₹50-100 | 1.2-2.5x |
| Latin America | $0.50-2 | $0.40-1 | $0.10-0.20 | $2-5 | 1.2-2x |
| Middle East | $1-3 | $0.50-1.50 | $0.10-0.30 | $3-7 | 1.2-2x |

## Surge Pricing Deep Dive

### When Surge Happens
| Trigger | Expected Surge | Duration |
|---------|---------------|----------|
| Rush hour | 1.3-1.8x | 1-2 hours |
| Rain/weather | 1.5-2x | Weather dependent |
| Concert end | 2-4x | 30-60 min |
| Sports event | 2-3x | 45-90 min |
| Bar closing | 2-3x | 1-2 AM window |
| New Year's Eve | 3-10x | Midnight - 3 AM |
| Major holiday | 1.5-2x | Varies |

### Surge Avoidance Strategies
1. **Wait it out** - Surge often drops 50% within 10-15 min
2. **Walk away** - Move 0.5-1 mile from event venue
3. **Schedule ahead** - Locked prices (some apps)
4. **Check all apps** - Surge varies by platform
5. **Try pool/shared** - Sometimes not surged
6. **Public transit** - Subway doesn't surge
7. **Set price alert** - Agent monitors, notifies when drops

### Surge Monitoring Workflow
1. User needs ride during likely surge time
2. Agent checks current multiplier across apps
3. If >2x: Alert user, suggest wait or alternative
4. Set 5-min check interval
5. Notify when any app drops below threshold
6. User confirms, agent assists booking

## Maximizing Savings

### Promo Code Sources
| Source | Type | Notes |
|--------|------|-------|
| RetailMeNot | Codes | General promo aggregator |
| Honey extension | Auto-apply | Browser extension |
| App emails | User-specific | Check spam folder |
| Credit card portals | % back | Chase, Amex, etc. |
| Student discount | Ongoing | .edu email required |
| Corporate accounts | Negotiated | Business profile |
| Referral codes | New users | One-time bonus |
| Airport partnerships | Flat rates | Some airports |

### Price Comparison Checklist
Before any non-urgent ride:
- [ ] Check Uber estimate
- [ ] Check Lyft/Bolt estimate
- [ ] Check local app if applicable
- [ ] Search "[app] promo code [month] [year]"
- [ ] Check if scheduled ride cheaper
- [ ] Consider pool/shared option
- [ ] Compare to public transit + last mile

### Scheduled vs On-Demand
| Scenario | Better Option |
|----------|---------------|
| Airport at 5 AM | Scheduled (no surge guarantee) |
| Meeting in 2 hours | Scheduled (peace of mind) |
| Leaving bar now | On-demand (can't predict) |
| Regular commute | Scheduled (often 10-20% off) |
| Flexible timing | Wait and watch surge |

## Airport Specifics

### Common Airport Fee Structures
| Airport | Uber/Lyft | Taxi | Notes |
|---------|-----------|------|-------|
| JFK | Base + $5-8 fee | Flat $70 to Manhattan | Taxi better for Manhattan |
| LAX | Base + $4 fee | Metered | Use LAXit pickup lot |
| LHR | Base + £3-5 fee | Metered/fixed | Compare Heathrow Express |
| SFO | Base + $3-5 fee | Metered | Consider BART + rideshare |

### Airport Tips
- Know terminal-specific pickup zones
- Pre-book for guaranteed availability
- Check if hotel shuttle is free
- Compare shuttle services (SuperShuttle, etc.)
- Use flight tracking to adjust pickup time
- Have backup plan if app doesn't work (taxi queue)

## Tipping Guide

| Region | Expectation | Standard |
|--------|-------------|----------|
| US | Expected | 15-20% or $2-5 min |
| UK | Appreciated | 10% or round up |
| Europe | Optional | Round up €1-2 |
| Australia | Not expected | Round up if great service |
| Asia | Not expected | Not customary |
| Latin America | Appreciated | 10% or round up |
| Middle East | Appreciated | Round up or 10% |

### When to Tip More
- Help with heavy luggage
- Long wait at pickup
- Excellent conversation/service
- Bad weather
- Late night/early morning

## Business Travel

### Receipt Management
- All apps: Email receipt auto-send
- Uber: Uber for Business dashboard
- Lyft: Business profile expense reports
- Export: Monthly CSV/PDF available

### Corporate Account Benefits
- Centralized billing
- Pre-set expense categories
- Policy compliance (fare caps)
- Admin oversight
- Consolidated invoices

### VAT/Tax Considerations
- UK/EU: VAT on app fees, not driver portion
- Request formal invoice for large amounts
- Keep receipts for reimbursement
- Note: Tax treatment varies by jurisdiction

## Price Tracking Over Time

Agent can track:
- User's common routes → historical prices
- Best time to book regular commute
- Seasonal patterns (summer tourist surge)
- Event calendar → predict surge days
- Route alternatives → price comparison

Store in `~/taxi/trips.md` for analysis.

### memory-template.md

# Memory Setup — Taxi

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/taxi
```

## memory.md Template

Copy to `~/taxi/memory.md`:

```markdown
# Taxi Preferences

## Saved Addresses
| Label | Address | Notes |
|-------|---------|-------|
| Home | | |
| Work | | |
| Airport | | Terminal preference |

## App Preferences
| App | Status | Notes |
|-----|--------|-------|
| Uber | | |
| Lyft | | |
| Bolt | | |
| Local: | | |

## Payment
- Preferred: 
- Business profile: 
- Expense category default: 

## Special Needs
- Wheelchair accessible: no
- Car seat needed: no
- Pet-friendly: no
- Preferred vehicle: standard

## Behavior
- Price sensitivity: medium
- Willing to wait for lower surge: yes
- Max acceptable surge: 2x
- Prefer scheduled rides: when possible
- Share trip tracking with: 

---
*Last updated: YYYY-MM-DD*
```

## trips.md Template

```markdown
# Trip History

## YYYY-MM

| Date | Route | App | Cost | Promo | Category | Notes |
|------|-------|-----|------|-------|----------|-------|

### Monthly Summary
- Total: $0
- Business: $0
- Personal: $0
- Promos saved: $0
```

## accounts.md Template

```markdown
# App Accounts

## Uber
- Email: 
- Phone: 
- Rating: 
- Credits: $0
- Business profile: no

## Lyft
- Email: 
- Rating: 
- Credits: $0

## [Other Apps]
...

## Referral Links
| App | Your code | Bonus |
|-----|-----------|-------|
```

## promos.md Template

```markdown
# Active Promos

## Current Codes
| App | Code | Discount | Expires | Terms |
|-----|------|----------|---------|-------|

## Referral Credits
| App | Balance | Notes |
|-----|---------|-------|

## Sources to Check
- RetailMeNot rideshare section
- Honey browser extension
- App-specific email promos
- Credit card portal offers
- Student/corporate discounts

---
*Last checked: YYYY-MM-DD*
```

### problems.md

# Problem Resolution — Taxi

## Common Issues & Solutions

### 1. Overcharged / Wrong Fare

**Symptoms:**
- Fare higher than estimate
- Charged for trip not taken
- Double charged
- Charged after cancellation

**Resolution Steps:**
1. Screenshot receipt and estimate
2. Open app → Trip history → Select trip
3. "Help" or "Report issue"
4. Select "Fare review" or "I was overcharged"
5. Provide details: expected fare, actual fare, reason
6. Wait 24-48h for review

**Escalation if denied:**
- Reply to email explaining discrepancy
- Tweet @Uber_Support or @AskLyft (public pressure)
- Credit card dispute as last resort (may get account banned)

### 2. Driver Took Long Route

**Evidence needed:**
- Google Maps showing optimal route
- Trip receipt showing route taken
- Time stamps

**Resolution:**
1. Report in app immediately
2. Select "Driver took poor route"
3. Attach evidence
4. Usually partial refund offered

### 3. Lost Item

**Immediate Actions:**
1. Check if driver still nearby (call through app)
2. Report lost item in app ASAP
3. Provide detailed description
4. Offer finder's fee ($15-20 typical)

**By Platform:**

| Platform | Lost Item Process |
|----------|-------------------|
| Uber | App → Your Trips → Lost Item → Contact driver |
| Lyft | App → Ride History → Get Help → Lost Item |
| Taxi | Call company dispatch, provide trip details |

**Tips:**
- Act within 24 hours (drivers clean cars)
- Be specific: "Black iPhone 14 Pro in case, left in back seat right side"
- Check Found items if driver returned to hub

### 4. Safety Concern

**During Ride:**
- Use in-app emergency button
- Share trip with trusted contact
- Call 911 if immediate danger
- DO NOT confront driver

**After Ride:**
- Report in app immediately
- Be specific about concern
- Platform investigates all safety reports
- May result in driver suspension

**Serious Incidents:**
1. Document everything
2. File police report if applicable
3. Report to platform
4. Consider legal consultation
5. Contact local regulator (TLC in NYC, etc.)

### 5. Driver No-Show / Wrong Location

**Prevention:**
- Verify pickup pin is correct
- Use address, not "My Location"
- Note landmark for driver
- Check driver is actually moving toward you

**Resolution:**
- Wait full timer (usually 5 min)
- Contact driver through app
- Cancel and request refund
- "Driver never arrived" gets fee waived

### 6. Cancellation Fee Dispute

**Valid reasons for waiver:**
- Driver was >5 min late to estimated arrival
- Driver asked you to cancel
- Driver went wrong direction
- Vehicle didn't match (safety)

**Request process:**
1. Trip history → Select cancelled trip
2. "Dispute cancellation fee"
3. Explain situation
4. Usually automatic refund for valid cases

### 7. Rating Issues

**Driver rated you poorly:**
- Can't see who rated what
- Focus on improving: ready at pickup, polite, no mess
- Some platforms let you see average rating trend

**You want to change your rating:**
- Uber: Can change within 30 days
- Lyft: Can change within 24 hours
- Trip history → Rate again

### 8. Account Issues

| Problem | Solution |
|---------|----------|
| Account suspended | Contact support, ask for specific reason |
| Payment declined | Update card, try different method |
| Phone verification loop | Clear app data, try web version |
| Hacked account | Change password, check trip history, contact support |
| Banned from platform | Usually permanent, can try formal appeal |

### 9. Billing Disputes

**Wrong Payment Method:**
- Contact support to switch charge
- Update default payment in settings

**Duplicate Charges:**
- Screenshot both charges
- Report in app or email
- Usually resolved within 5-7 business days
- Credit card dispute if platform unresponsive

**Business vs Personal:**
- Some apps let you switch after ride
- Others require support intervention
- Keep receipts for manual reimbursement

## Escalation Paths

### Level 1: In-App Support
- First try for all issues
- Response: 24-48 hours typical
- Resolution rate: ~70%

### Level 2: Email Support
- support@uber.com
- help@lyft.com
- Include trip ID, date, detailed description
- Response: 48-72 hours

### Level 3: Social Media
- @Uber_Support on Twitter/X
- @AskLyft on Twitter/X
- Public posts get faster response
- Be factual, not emotional

### Level 4: Executive Escalation
- Find executive email pattern (firstname@company.com)
- CEO/COO/Head of Customer Experience
- Use for serious unresolved issues only
- Be professional and specific

### Level 5: External

| Channel | When to Use |
|---------|-------------|
| BBB complaint | Repeated ignored issues |
| Local regulator (TLC, PUC) | Safety, licensing issues |
| Credit card dispute | Unauthorized charges, fraud |
| Small claims court | Significant damages |
| Media | Egregious safety/privacy violations |

## Documentation Template

When reporting issues, include:
```
Trip Date: YYYY-MM-DD
Trip ID: [from receipt]
Pickup: [address]
Destination: [address]
Expected Fare: $XX
Charged: $XX
Issue: [clear description]
Evidence: [attachments]
Desired Resolution: [specific ask]
```

## Prevention Checklist

Before ride:
- [ ] Verify pickup location accurate
- [ ] Note driver name, photo, plate
- [ ] Share trip with contact
- [ ] Check vehicle matches app

During ride:
- [ ] Verify driver takes reasonable route
- [ ] Keep valuables with you
- [ ] Note if anything concerning

After ride:
- [ ] Check belongings before exiting
- [ ] Rate driver promptly
- [ ] Review charge matches estimate
- [ ] Report issues immediately

## Platform-Specific Notes

### Uber
- Uber Care for disability/accessibility issues
- 24/7 phone support for active safety issues
- Trip insurance for some incidents

### Lyft
- Critical Response Line for emergencies
- Lyft Pink members get priority support
- Insurance claims through Lyft claims portal

### Traditional Taxi
- Medallion/license number for complaints
- Local taxi commission handles disputes
- Cash payments harder to dispute


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "taxi",
  "displayName": "Taxi",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771355434077,
    "commit": "https://github.com/openclaw/skills/commit/2b8005bee99f32ac63ad4cb0fb8aeec8269d5c68"
  },
  "history": []
}
```

