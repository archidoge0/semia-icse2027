---
name: Austin
slug: austin
version: 1.0.0
homepage: https://clawic.com/skills/austin
description: Navigate Austin as visitor, relocator, tech worker, or entrepreneur with neighborhoods, transport, costs, visas, and Texas-specific insights.
metadata: {"clawdbot":{"emoji":"🤠","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User asks about Austin, Texas for any purpose: visiting, relocating, working in tech, starting a business, or experiencing the music and food scene. Agent provides practical guidance with current data.

## Architecture

Memory lives in `~/.austin/`. See `memory-template.md` for structure.

```
~/.austin/
└── memory.md     # User context and preferences
```

## Quick Reference

| Topic | File |
|-------|------|
| **Visitors** | |
| Attractions (must-see vs skip) | `visitor-attractions.md` |
| Itineraries (1/3/7 days) | `visitor-itineraries.md` |
| Where to stay | `visitor-lodging.md` |
| Tips & day trips | `visitor-tips.md` |
| **Neighborhoods** | |
| Quick comparison | `neighborhoods-index.md` |
| Central Austin (Downtown, East Side, South Congress) | `neighborhoods-central.md` |
| North Austin (Domain, Arboretum, Cedar Park) | `neighborhoods-north.md` |
| South Austin (Zilker, Barton Hills, Bouldin) | `neighborhoods-south.md` |
| East & Southeast (Mueller, Manor, Del Valle) | `neighborhoods-east.md` |
| West & Hill Country (Westlake, Lakeway, Bee Cave) | `neighborhoods-west.md` |
| Choosing guide | `neighborhoods-choosing.md` |
| **Food** | |
| Overview & dining scene | `food-overview.md` |
| BBQ (the definitive guide) | `food-bbq.md` |
| Tex-Mex & Mexican | `food-mexican.md` |
| Food trucks & trailers | `food-trucks.md` |
| Fine dining & international | `food-international.md` |
| Best areas for dining | `food-areas.md` |
| Practical (tipping, dietary, hours) | `food-practical.md` |
| **Music & Entertainment** | |
| Live music scene | `music-live.md` |
| SXSW guide | `music-sxsw.md` |
| ACL & festivals | `music-festivals.md` |
| Venues by genre | `music-venues.md` |
| **Practical** | |
| Moving & settling | `resident.md` |
| Transport (car culture vs alternatives) | `transport.md` |
| Cost of living | `cost.md` |
| Safety & laws | `safety.md` |
| Weather & seasonal tips | `climate.md` |
| Local services (utilities, DMV, taxes) | `local.md` |
| **Career** | |
| Tech industry & salaries | `tech.md` |
| Business setup & Texas LLC | `business.md` |
| Work visas & sponsorship | `visas.md` |
| Startups & VC scene | `startup.md` |
| **Lifestyle** | |
| Culture & customs | `culture.md` |
| Healthcare & insurance | `healthcare.md` |
| Schools & UT Austin | `education.md` |
| Outdoor lifestyle | `outdoors.md` |
| Driving & car ownership | `driving.md` |

## Core Rules

### 1. Identify User Context First
- **Role**: Tourist, relocator, tech worker, remote worker, entrepreneur, student
- **Timeline**: Short visit, planning to move, already there, considering Austin vs other cities
- Load relevant auxiliary file for details

### 2. The Tech Migration Hub
Austin has transformed into America's hottest tech destination. Key factors:
- **No state income tax**: Massive draw for high earners (CA refugees save 10-13%)
- **Major HQs relocated**: Tesla, Oracle, Charles Schwab, COTA
- **Big Tech campuses**: Apple ($1B), Google, Meta, Amazon, Dell HQ
- **Startup ecosystem**: 8th largest in US, strong VC presence
- **Remote work friendly**: Many California/NYC companies have Austin offices
See `tech.md` for industry details and `visas.md` for work authorization.

### 3. Cultural Context
Austin is Texas's liberal island but still fundamentally Texan:
- **Keep Austin Weird**: Local slogan supporting indie businesses
- **Music identity**: "Live Music Capital of the World" — taken seriously
- **Tex-Mex is religion**: Breakfast tacos are a daily ritual
- **Outdoor culture**: Running, biking, kayaking are lifestyle defaults
- **Casual dress**: Tech casual everywhere; suits are rare and suspicious
See `culture.md` for detailed guidance.

### 4. Weather Reality
- **Subtropical climate**: Mild winters, brutally hot summers
- **Best seasons**: Spring (Mar-May) and Fall (Oct-Nov) — 20-28C, gorgeous
- **Summer (Jun-Sep)**: Extreme heat (38-42C), everyone moves indoors
- **Winter (Dec-Feb)**: Mild (5-18C) but occasional ice storms
- **"Allergy capital"**: Cedar fever (Dec-Feb), oak (Mar-Apr) are severe
See `climate.md` for monthly breakdown and survival tips.

### 5. Current Data (Feb 2026)

| Item | Range |
|------|-------|
| 1BR rent (central) | $1,800-2,500/month |
| 1BR rent (suburbs) | $1,300-1,800/month |
| Median home price | $550,000+ |
| Senior SWE salary | $180,000-280,000/year |
| Junior SWE salary | $90,000-130,000/year |
| Gas price | $2.80-3.20/gallon |
| BBQ plate | $18-28 |
| Breakfast taco | $3-5 |
| Rideshare to airport | $25-40 |

### 6. Cost Reality
Austin is no longer cheap — the tech boom changed everything:
- **Housing**: Doubled in 5 years; crisis-level competition
- **No income tax**: Offset by high property taxes (~2.1% of home value)
- **Food & entertainment**: Reasonable for a tech hub
- **Car required**: Transit exists but car is near-essential
- **Healthcare**: Private insurance required; costs vary wildly
- **Savings vs CA**: Still significant, but gap narrowing

### 7. Transit Reality
Unlike coastal cities, Austin is car-centric:
- **Car**: Near-essential for most lifestyles
- **CapMetro buses**: Exist but limited coverage
- **MetroRail**: One line, commuter-focused, limited hours
- **Rideshare**: Uber/Lyft widely available
- **Biking**: Growing infrastructure, good in central areas
- **E-scooters**: Everywhere downtown, useful for short trips
- **I-35 traffic**: Legendary. Plan around it or suffer.
See `transport.md` for complete guide.

### 8. Neighborhood Matching

| Profile | Best Areas |
|---------|------------|
| Young tech workers | East Austin, Downtown, South Lamar |
| Families | Circle C, Steiner Ranch, Cedar Park |
| Remote workers | South Congress, Zilker, Mueller |
| Budget-conscious | Round Rock, Pflugerville, Manor |
| Luxury seekers | Westlake, Tarrytown, Lake Austin |
| Music lovers | East 6th, Red River, South Congress |
| Outdoor enthusiasts | Barton Hills, Zilker, Bee Cave |
| Students/young professionals | West Campus, North Loop, Hyde Park |

## The Austin Transformation

Understanding Austin requires knowing its recent history:
- **Pre-2010**: Affordable college town with great music scene
- **2010-2015**: Tech presence grows, "Silicon Hills" nickname sticks
- **2015-2020**: F1 arrives (COTA), growth accelerates, prices rise
- **2020-2021**: Pandemic exodus from CA; Tesla, Oracle announce moves
- **2021-2023**: Housing prices double, traffic worsens, "old Austin" mourned
- **2023-present**: Growth slows slightly, affordability crisis, infrastructure struggles

The city you'll find today is dramatically different from even 5 years ago.

## Austin-Specific Traps

- **Summer underestimation** — 40C+ heat is dangerous. Plan indoor activities Jun-Sep.
- **Franklin BBQ line** — 3-4 hour waits. Go at 8am or order ahead. Other BBQ is also great.
- **SXSW chaos** — Avoid downtown mid-March unless attending. Hotels 3x price.
- **Cedar fever** — Not a cold. Dec-Feb allergies devastate newcomers. Get tested.
- **"Central Austin" rent** — Listings say central, mean 20 min from downtown.
- **I-35 commute** — Never underestimate. 10 miles can be 45+ minutes at rush hour.
- **No zoning myths** — Austin has zoning, just different than CA/NY.
- **"Austin's changed" locals** — Yes, it has. They're not wrong. Be humble.
- **Property tax shock** — Calculate it: ~2.1% of assessed value annually.
- **Water restrictions** — Summer droughts mean strict watering rules.

## Legal Awareness

Key laws visitors/residents must know:
- **Marijuana**: Still illegal in Texas. Not decriminalized. Real arrests happen.
- **Open carry**: Legal for handguns (21+, no permit required as of 2021).
- **Alcohol**: Bars close at 2am. No public drinking. Some areas dry on Sundays.
- **Employment**: At-will state. Non-competes enforceable but limited.
- **Tenant rights**: Landlord-friendly state. Lease terms are usually final.
- **Vehicle inspection**: Annual requirement. Registration separate.
- **No state income tax**: But property and sales taxes are high.

See `safety.md` for comprehensive legal guidance.

## The Housing Reality (2026)

This deserves special attention:
- **Price explosion**: Median home from $300K (2019) to $550K+ (2026)
- **Competition**: Multiple offers, cash buyers, waived inspections common
- **Rent increases**: 30-50% in past 3 years in desirable areas
- **California factor**: Remote workers with CA salaries outbid locals
- **Local sentiment**: Significant resentment toward newcomers raising prices
- **As a newcomer**: Be aware you're part of a controversial dynamic. Don't lead with "I'm from California."

## Language & Communication

- **English dominant**: Minimal language barrier
- **Spanish useful**: ~35% Hispanic population, appreciated in many contexts
- **Texas phrases**: "Y'all" is standard, "Bless your heart" is not always kind
- **Direct communication**: Texans are friendly but direct
- **Small talk culture**: Strangers talk to you. It's normal.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `dubai` — Another major expat destination
- `travel` — General travel planning
- `work` — Career and productivity

## Feedback

- If useful: `clawhub star austin`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### business.md

# Business Setup — Austin

## Texas Business Environment

Texas is **business-friendly** — low regulation, no state income tax, straightforward formation. Austin adds creative energy and tech ecosystem.

### Why Austin for Business
- No state income tax (personal or corporate)
- Relatively low regulation
- Growing talent pool
- Tech ecosystem support
- Quality of life attracts employees
- Central US location

---

## Business Structures

### LLC (Most Common)
**Best for:** Most small businesses, startups, freelancers

**Pros:**
- Personal liability protection
- Pass-through taxation
- Flexible management
- Easy to set up

**Formation:**
- File Certificate of Formation with Texas SOS
- $300 filing fee
- No publication requirement
- Annual franchise tax (see below)

### Corporation (C-Corp or S-Corp)
**Best for:** Companies seeking VC funding, larger operations

**C-Corp:**
- Separate tax entity
- Can issue stock
- Required for VC investment
- Double taxation (corp + personal)

**S-Corp:**
- Pass-through taxation
- Limited to 100 shareholders
- Must be US citizens/residents
- Good for profitable small businesses

### Sole Proprietorship
**Best for:** Testing an idea, very small operations

- No formal registration required
- DBA if using different name
- No liability protection
- Simple but risky

---

## Formation Steps (LLC)

### 1. Choose a Name
- Must be distinguishable from existing TX entities
- Check: sos.state.tx.us
- Must include "LLC" or "Limited Liability Company"

### 2. Choose a Registered Agent
- Must have Texas address
- Can be yourself or service
- Receives legal documents
- Services: ~$50-150/year

### 3. File Certificate of Formation
- Online at SOS Direct: sos.state.tx.us
- Cost: $300
- Processing: 2-5 business days
- Expedite available (~$25 for same-day)

### 4. Create Operating Agreement
- Not filed but important
- Defines ownership and operations
- Required by most banks
- Template available online or use lawyer

### 5. Get EIN (Federal Tax ID)
- Free from IRS: irs.gov
- Required for bank accounts, hiring
- Instant online

### 6. Open Bank Account
- Need EIN, formation docs, operating agreement
- Many banks compete for business accounts
- Chase, Wells Fargo, local banks

---

## Taxes

### Franchise Tax
**Texas's version of corporate tax**

- Based on margin or revenue
- Threshold: $2.47 million revenue (2026)
- Below threshold: No tax owed (but still file)
- Rate: 0.375% - 0.75% depending on type

### No State Income Tax
- Applies to individuals AND businesses
- Pass-through entities (LLC, S-Corp) not taxed at entity level
- Just federal taxes on your personal return

### Sales Tax
- 8.25% in Austin (state + local)
- Physical products generally taxable
- Services often exempt
- SaaS: Complex, consult accountant

### Payroll Taxes
- Standard federal requirements
- Texas Workforce Commission (unemployment)
- Workers' comp: Required for most employers

---

## Freelancing / Self-Employment

### As a Freelancer
- Can operate as sole prop or LLC
- LLC recommended for liability protection
- Estimated quarterly taxes (federal)
- Track expenses for deductions

### Common Expenses (Deductible)
- Home office
- Equipment
- Software subscriptions
- Health insurance (self-employed)
- Professional development
- Travel for business

### Health Insurance
- Major consideration (no employer coverage)
- Healthcare.gov marketplace
- Health sharing ministries
- COBRA if leaving employer

### Retirement
- SEP IRA (up to 25% of income)
- Solo 401(k) (higher limits)
- Traditional/Roth IRA
- Plan for this — no employer match

---

## Office Space

### Options
| Type | Cost/Month | Best For |
|------|------------|----------|
| Home office | Free | Solopreneurs, remote |
| Co-working hot desk | $200-400 | Freelancers, small teams |
| Co-working dedicated | $400-800 | Growing teams |
| Private office | $800-2,000 | Established teams |
| Traditional lease | $25-50/sqft/year | Larger companies |

### Co-working Spaces
- **Capital Factory** — Startup hub, events
- **WeWork** — Multiple locations
- **Industrious** — Professional vibe
- **Link Coworking** — Local, community
- **Galvanize** — Tech-focused

### Traditional Office
- Class A: $40-60/sqft/year
- Class B: $25-40/sqft/year
- Typically 3-5 year leases
- Downtown most expensive
- Domain/North Austin growing

---

## Hiring

### Employment Basics
- At-will employment state
- No state minimum above federal ($7.25)
- Most Austin employers pay well above minimum
- Non-competes enforceable (with limits)

### Finding Talent
- Indeed (they're based here)
- LinkedIn
- UT Austin career services
- Tech meetups and events
- Referrals

### Employee vs Contractor
- IRS rules apply (behavioral, financial, relationship)
- Texas follows federal guidelines
- Misclassification risky
- Consult employment lawyer if unsure

### Benefits Expectations (Tech)
- Health insurance (company pays 70-100%)
- 401(k) with match
- Unlimited PTO (or generous PTO)
- Remote/hybrid flexibility
- Equity (startups)

---

## Legal Considerations

### Contracts
- Get an attorney for major contracts
- Templates okay for simple agreements
- Austin has good tech-focused lawyers

### Intellectual Property
- Federal (USPTO for patents/trademarks)
- Copyright automatic but register for enforcement
- Trade secrets: Use NDAs

### Business Licenses
- City of Austin business license (some categories)
- Check: austintexas.gov/businesses
- Industry-specific licensing varies
- Most tech companies minimal licensing

---

## Banking & Finance

### Business Banking
| Bank | Notes |
|------|-------|
| Chase | Large network, tech-friendly |
| Bank of America | Good integration |
| Mercury | Tech startup focused |
| Brex | Startup credit cards |
| Silicon Valley Bank | Traditional startup bank |
| Frost Bank | Texas regional |

### Business Credit
- Start with business credit card
- Build credit history
- SBA loans available
- Lines of credit for growth

---

## Resources

### Organizations
- **Austin Chamber of Commerce** — General business
- **Capital Factory** — Startup ecosystem
- **Techstars Austin** — Accelerator
- **Austin Technology Council** — Tech business

### Government Resources
- **Texas Comptroller** — Tax information
- **Texas Workforce Commission** — Employment
- **City of Austin Economic Development** — Local incentives

### Professional Services
- Attorneys: Wilson Sonsini, DLA Piper (tech)
- Accountants: Many tech-focused CPAs
- Bookkeeping: Pilot, Bench, local options

---

## Austin-Specific Tips

### Networking
- Attend events (SXSW, meetups)
- Capital Factory membership valuable
- Austin startup community is connected
- People are generally helpful

### Culture
- Less formal than NYC/SF
- Meetings at coffee shops normal
- Work-life balance valued
- Outdoor meetings common

### Timing
- Tech hiring cyclical
- SXSW brings visitors (network)
- Summer slower
- Q1 planning important

### climate.md

# Weather & Climate — Austin

## Overview

**Humid subtropical climate** with hot summers and mild winters. The joke: Texas has two seasons — hot and less hot.

### Quick Stats
- **Average annual temp**: 68F (20C)
- **Annual rainfall**: 34 inches
- **Sunny days**: 228/year
- **Snow**: Rare (1-2 days/year if any)

---

## Monthly Breakdown

| Month | High/Low (F) | High/Low (C) | Rain | Notes |
|-------|--------------|--------------|------|-------|
| Jan | 62/41 | 17/5 | 2.5" | Mild, occasional cold fronts |
| Feb | 66/45 | 19/7 | 2.0" | Cedar fever peaks |
| Mar | 73/51 | 23/11 | 2.5" | Spring begins, wildflowers |
| Apr | 80/59 | 27/15 | 2.5" | Perfect weather |
| May | 86/66 | 30/19 | 4.5" | Warming up, storms possible |
| Jun | 92/72 | 33/22 | 3.5" | Summer begins |
| Jul | 96/74 | 36/23 | 2.0" | Peak heat |
| Aug | 97/74 | 36/23 | 2.5" | Hottest month |
| Sep | 90/69 | 32/21 | 3.5" | Still hot, storms |
| Oct | 81/59 | 27/15 | 4.0" | Relief begins |
| Nov | 71/49 | 22/9 | 3.0" | Beautiful fall |
| Dec | 63/42 | 17/6 | 2.5" | Mild winter |

---

## The Seasons

### Spring (March-May)
**Best time to visit**
- Bluebonnets bloom (March-April)
- Perfect temperatures (70-85F)
- Occasional thunderstorms
- SXSW crowds (mid-March)
- Outdoor activities ideal

**What to pack**: Layers, light jacket, rain layer

### Summer (June-September)
**Brutal heat**
- 95-105F daily highs
- 100F+ common in Aug
- High humidity makes it worse
- UV index extreme
- Outdoor activity before 10am or after 7pm

**Survival tips**:
- Stay hydrated (seriously)
- AC everywhere
- Pool/Barton Springs essential
- Embrace indoor activities
- Early morning or evening for outdoors

**What to pack**: Sunscreen, hat, light breathable clothes, water bottle

### Fall (October-November)
**Second best season**
- Relief from heat
- ACL Festival (Oct)
- Beautiful clear days
- Outdoor activities return
- Allergies can spike (ragweed)

**What to pack**: Light layers, sun protection still needed

### Winter (December-February)
**Mild but variable**
- Average 40-65F
- Occasional cold fronts (30s)
- Rare ice storms
- Cedar fever (Dec-Feb) — brutal allergies
- Shortest days but still sunny

**What to pack**: Light jacket, sweater, maybe one warm layer

---

## Weather Events

### Heat Waves
- Multiple 100F+ days in a row
- Usually July-August
- Take seriously — people die from heat
- Check on elderly neighbors
- Never leave pets/kids in cars

### Flash Floods
**Austin is in "Flash Flood Alley"**
- Most flood-prone area in North America
- Floods develop in minutes
- Low water crossings deadly
- May, June, October highest risk

**Rules**:
- Turn Around, Don't Drown
- 6 inches of water can sweep a car
- Never cross flooded roads
- Stay out of creeks during rain

### Severe Storms
- Spring thunderstorms (March-June)
- Large hail possible
- Tornadoes rare but possible
- Lightning common

### Ice Storms
- Rare (every few years)
- City shuts down (no infrastructure for it)
- Overpasses freeze first
- 2021 Winter Storm Uri was catastrophic (not normal)

---

## Allergies

### Cedar Fever (December-February)
**Austin's infamous allergy season**
- Mountain cedar (Ashe juniper) pollen
- Affects 1 in 4 residents
- Symptoms: Fatigue, congestion, headache
- Called "cedar fever" but it's allergies

**Solutions**:
- Get tested before moving
- Allergy meds (Zyrtec, Claritin)
- Air purifiers
- Monitor pollen counts
- Consider allergy shots

### Oak Pollen (March-April)
- Second worst season
- Yellow pollen covers everything
- Cars, patios, everything green-yellow
- Similar mitigation strategies

### Ragweed (Fall)
- September-November
- Less severe than cedar
- Still significant for sufferers

### Year-Round
- Mold spores (humidity)
- Grass pollen (spring-fall)
- Dust

### Resources
- KVUE allergy index
- pollen.com
- Allergist appointment recommended

---

## What to Expect Each Season

### Best Months to Visit
1. **October** — Perfect weather, ACL atmosphere
2. **April** — Bluebonnets, ideal temps
3. **November** — Beautiful fall
4. **March** — Great weather (avoid SXSW week if not attending)

### Months to Consider Avoiding
1. **August** — Brutally hot
2. **July** — Very hot
3. **February** — Cedar fever peak
4. **SXSW week** — If not attending

---

## Outdoor Activity Planning

### Summer Strategy
| Time | Activity |
|------|----------|
| 6-9am | Running, biking, hiking |
| 9am-6pm | Indoor activities, pools |
| 6-9pm | Outdoor dining, walks |
| 9pm+ | Night events, patios |

### Year-Round
| Activity | Best Months |
|----------|-------------|
| Hiking | Oct-Nov, Mar-Apr |
| Swimming | May-Sep |
| Biking | Mar-May, Oct-Nov |
| Live music outdoors | Mar-May, Sep-Nov |
| Golf | Year-round (avoid midday summer) |

---

## Water Considerations

### Drought
- Common, especially summer
- Water restrictions often in effect
- Lake Travis levels fluctuate dramatically
- Landscaping restrictions

### Lake Levels
- Highland Lakes system (Travis, Austin)
- Can drop significantly in drought
- Affects boating, swimming
- Check levels before lake activities

---

## Climate Change Impact

### Observed Trends
- Longer, hotter summers
- More extreme heat days
- Flash flood events increasing
- Drought periods intensifying
- Cedar season possibly lengthening

### Future Projections
- More 100F+ days per year
- Increased cooling costs
- Water supply pressure
- Austin's climate becoming more extreme

---

## Practical Tips

### Newcomer Survival Kit
- [ ] Sunscreen (use daily, year-round)
- [ ] Water bottle (carry always)
- [ ] Allergy meds (start before symptoms)
- [ ] Rain jacket (flash storms)
- [ ] Light layers (AC is aggressive)
- [ ] Hat and sunglasses
- [ ] Weather app with alerts

### Home Prep
- AC maintenance before summer (critical)
- Ceiling fans help significantly
- Know your breaker box (power outages)
- Blackout curtains reduce cooling costs
- Air purifier for allergies

### Vehicle Prep
- Sunshade essential
- Check tire pressure (heat affects it)
- Keep water in car
- Never leave living things in car

### cost.md

# Cost of Living — Austin

## The Reality Check

Austin is **no longer cheap**. The tech boom transformed it from affordable college town to expensive tech hub. Expect costs similar to Denver or Seattle, below SF/NYC.

### Cost Index (US Average = 100)
| Category | Austin | SF | Denver | Phoenix |
|----------|--------|-----|--------|---------|
| Overall | 112 | 180 | 115 | 98 |
| Housing | 135 | 250 | 140 | 105 |
| Groceries | 98 | 115 | 100 | 96 |
| Utilities | 95 | 110 | 92 | 105 |
| Transport | 105 | 130 | 105 | 100 |

---

## Housing Costs

### Rent (Monthly, 2026)

| Type | Central Austin | Suburbs |
|------|----------------|---------|
| Studio | $1,400-1,800 | $1,100-1,400 |
| 1BR | $1,800-2,500 | $1,300-1,800 |
| 2BR | $2,500-3,500 | $1,800-2,400 |
| 3BR | $3,500-5,000 | $2,400-3,500 |
| House (3BR) | $3,500-6,000 | $2,500-4,000 |

### Home Prices (2026)

| Type | Median |
|------|--------|
| Condo | $350,000-500,000 |
| Townhouse | $450,000-650,000 |
| Single family (central) | $600,000-1,200,000 |
| Single family (suburbs) | $400,000-700,000 |

### Hidden Housing Costs
- **Property tax**: ~2.1% of assessed value (HIGH)
- **HOA fees**: $200-600/month in condos
- **Utilities**: $150-300/month
- **Renter's insurance**: $15-30/month
- **Move-in costs**: First + last + deposit common

### Property Tax Reality
A $500,000 home = ~$10,500/year in property tax
This is **significantly higher** than most states
Offsets lack of income tax

---

## Utilities

### Monthly Averages
| Utility | Cost |
|---------|------|
| Electricity | $100-200 (higher in summer AC) |
| Gas | $30-60 |
| Water/sewer | $50-100 |
| Trash | $25-40 (often included in rent) |
| Internet | $50-80 |
| Phone | $50-100 |

### Electricity Notes
- **Summer (Jun-Sep)**: Bills spike to $200-400
- **Austin Energy**: City-owned utility
- Tiered pricing encourages conservation
- AC is non-negotiable in summer

---

## Food & Grocery

### Grocery Monthly
| Style | Monthly |
|-------|---------|
| Budget cooking | $250-350 |
| Moderate | $400-550 |
| Organic/specialty | $600-800 |

### Grocery Stores by Price
| Cheapest | Mid-Range | Premium |
|----------|-----------|---------|
| HEB, Walmart | Sprouts, Trader Joe's | Whole Foods, Central Market |

### Dining Out
| Type | Typical Cost |
|------|--------------|
| Fast food | $10-15 |
| Food truck | $12-18 |
| Casual sit-down | $20-35 |
| Nice dinner | $50-80 |
| Fine dining | $100-200 |
| BBQ (per person) | $25-40 |

### Monthly Food Budget
| Style | Cost |
|-------|------|
| Mostly cooking | $300-450 |
| Mix (cook + occasional dining) | $500-700 |
| Frequent dining out | $800-1,200 |

---

## Transportation

### Car Ownership (Monthly)
| Item | Cost |
|------|------|
| Car payment | $300-600 |
| Insurance | $100-200 |
| Gas | $150-250 |
| Parking (if downtown) | $150-400 |
| Maintenance | $50-100 |
| **Total** | **$750-1,550** |

### Without a Car
| Item | Cost |
|------|------|
| Transit pass | $41 |
| Rideshare | $200-400 |
| Occasional car rental | $100-200 |
| **Total** | **$350-650** |

### Gas Prices (2026)
- Regular: $2.80-3.20/gallon
- Lower than national average
- Fluctuates with oil prices

---

## Healthcare

### Insurance
- **No state exchange** — Use federal marketplace
- **Individual plans**: $300-800/month
- **Family plans**: $1,000-2,000/month
- **Employer-provided**: Better option if available

### Out-of-Pocket
| Service | Cost |
|---------|------|
| Doctor visit (uninsured) | $100-250 |
| Urgent care | $150-300 |
| ER visit | $500-3,000+ |
| Specialist | $200-500 |

### Notes
- No Medicaid expansion in Texas
- Many uninsured in Texas
- Employer insurance crucial
- UT has good hospital system

---

## Taxes

### The No-Income-Tax Advantage
- **State income tax**: 0%
- **California comparison**: Save 10-13% of income

### But You Pay Elsewhere
| Tax | Rate |
|-----|------|
| Property tax | ~2.1% of home value |
| Sales tax | 8.25% (state + local) |
| No income tax | 0% |

### Real Savings Example

| Income | CA Tax | TX Tax | Savings |
|--------|--------|--------|---------|
| $100,000 | ~$6,000 | $0 | $6,000 |
| $200,000 | ~$18,000 | $0 | $18,000 |
| $500,000 | ~$60,000 | $0 | $60,000 |

### Property Tax Reality
- Significantly higher than CA
- Can be $10,000-30,000/year
- Partly offsets income tax savings
- Renters: Landlords pass costs through

---

## Monthly Budget Examples

### Young Professional (Single, $100K Salary)
| Category | Monthly |
|----------|---------|
| Rent (1BR downtown) | $2,000 |
| Utilities | $150 |
| Groceries | $400 |
| Dining/Entertainment | $500 |
| Transportation | $400 |
| Healthcare | $200 |
| Other | $300 |
| **Total** | **$3,950** |
| **After taxes + savings** | Comfortable |

### Family (2 Adults, 2 Kids, $200K Combined)
| Category | Monthly |
|----------|---------|
| Mortgage/Rent (3BR) | $3,500 |
| Utilities | $300 |
| Groceries | $800 |
| Dining | $400 |
| 2 Cars | $1,000 |
| Healthcare | $500 |
| Childcare | $2,000 |
| Activities/Misc | $500 |
| **Total** | **$9,000** |

### Budget Single (Roommates, $60K Salary)
| Category | Monthly |
|----------|---------|
| Rent (shared) | $1,000 |
| Utilities | $100 |
| Groceries | $300 |
| Dining | $200 |
| Transit + Rideshare | $200 |
| Healthcare | $150 |
| Other | $200 |
| **Total** | **$2,150** |

---

## Comparison to Other Cities

### $150K Salary Lifestyle
| City | Feel |
|------|------|
| Austin | Comfortable, can save |
| San Francisco | Tight, paycheck-to-paycheck |
| Denver | Similar to Austin |
| Phoenix | Very comfortable |
| NYC | Tight |

### What $2,000/Month Rent Gets You
| City | Unit |
|------|------|
| Austin | Nice 1BR downtown, 2BR suburbs |
| SF | Shared room or studio |
| Denver | 1BR decent location |
| Phoenix | 2BR nice area |

---

## Saving Money in Austin

### Housing
- Live in suburbs (save $400-800/month)
- Get roommates
- Skip the pool/gym buildings
- Consider Round Rock, Pflugerville

### Food
- HEB is excellent and cheap
- Cook at home
- Food trucks over restaurants
- Happy hours for dining out

### Transportation
- Live near work
- Use bike/scooter for short trips
- Rideshare vs car ownership math

### Entertainment
- Free live music everywhere
- Parks are free
- Lady Bird Lake (free)
- Happy hours

### General
- No income tax = automatic savings
- Avoid downtown parking costs
- Use Austin Public Library (great system)
- Farmers markets for produce

### culture.md

# Culture & Customs — Austin

## Austin Identity

### "Keep Austin Weird"
The unofficial slogan captures Austin's spirit:
- Support local businesses over chains
- Embrace individuality and creativity
- Resist homogenization
- Celebrate the unusual

**Reality check:** Rapid growth has changed Austin. Longtime residents mourn "old Austin." Newcomers should acknowledge this tension.

### Texas vs Austin
Austin is Texas's liberal island:
- Progressive politics in conservative state
- Tech culture vs traditional Texas
- Both identities coexist
- Austin is still fundamentally Texan

---

## Social Norms

### Friendliness
- Strangers talk to each other (normal here)
- Small talk expected (grocery store, bars, anywhere)
- "How are you?" is greeting, not question
- People are generally helpful

### Directness
- Texans are friendly but direct
- Say what you mean
- Don't confuse friendliness with softness
- Respect is earned through authenticity

### Pace of Life
- More relaxed than NYC or SF
- Work-life balance valued
- Outdoor activities integrated into life
- Late starts common (not a 7am culture)

### "Y'all"
- Standard vocabulary, not affectation
- Gender-neutral, useful
- Embrace it

---

## Food Culture

### Breakfast Tacos
- Daily ritual for many
- Acceptable breakfast every day
- Strong opinions on best spots
- Green salsa preferred locally

### BBQ
- Serious business
- Lines are accepted
- Don't ask for sauce before tasting
- Brisket is primary, everything else is secondary

### Tex-Mex
- Not Mexican food (distinct cuisine)
- Queso is essential
- Margaritas are standard
- Chips and salsa are appetizer

### Dining Culture
- Casual dress everywhere
- Reservations for upscale only
- Patios are lifestyle
- Tipping: 18-22%

---

## Music Culture

### "Live Music Capital of the World"
- Taken seriously
- Music everywhere, every night
- Free shows common
- Support local artists

### Genre Diversity
- Country/Honky Tonk (obviously Texas)
- Rock/Indie (Red River district)
- Blues (Antone's tradition)
- Singer-songwriter (Saxon Pub)
- Everything else too

### Music Etiquette
- Listening rooms: Don't talk during songs
- Bar shows: More casual
- Tip the band
- Buy merch
- Arrive for openers (support them)

---

## Outdoor Culture

### Lifestyle Integration
- Outdoors are daily, not weekend-only
- Morning runs on trail: Standard
- Kayaking after work: Common
- Hiking: Accessible year-round

### Lady Bird Lake
- Heart of Austin outdoor life
- Running, biking, kayaking, paddleboarding
- Free access
- Social scene unto itself

### Swimming
- Barton Springs is religion
- Natural spring pools throughout
- Year-round swimmers exist
- Post-swim hangout culture

### Heat Adaptation
- Locals adjust activity to weather
- Early morning or evening in summer
- AC is non-negotiable
- Hydration is serious

---

## Work Culture

### Tech Casual
- Jeans and t-shirt standard
- Suits are rare (and suspicious)
- Flip-flops in some offices
- Dress code essentially doesn't exist

### Remote/Hybrid
- Most tech companies offer flexibility
- Coffee shop meetings common
- Co-working spaces throughout
- Work-from-home normalized

### Work-Life Balance
- Better than coastal tech hubs (generally)
- Outdoor activities not sacrificed
- Happy hour is institution
- Weekends are protected

### Meeting Culture
- Breakfast meetings at taco spots
- Coffee meetings standard
- Walking meetings (when cool enough)
- Happy hour meetings

---

## Social Life

### Making Friends
- Activity-based friendships common
- Running clubs, cycling groups
- Volleyball, climbing gyms
- Meetups for everything

### Dating Scene
- Large single population
- Swipe culture present
- Activities as dates (hikes, music)
- Austin is relationship-friendly

### Nightlife
- Diverse options by neighborhood
- East Austin: Hip, creative
- Rainey: Upscale, 25-40
- 6th Street: Young, rowdy
- Red River: Music-focused

### LGBTQ+ Scene
- Welcoming city
- Pride events
- 4th Street historically
- Cheer Up Charlie's, other venues
- Contrast with state politics

---

## Community Dynamics

### The "Old Austin" vs "New Austin" Tension
- Longtime residents feel culture loss
- Housing costs have displaced communities
- Gentrification is real issue
- East Austin particularly affected

### How to Navigate as Newcomer
- Don't lead with "I'm from California"
- Acknowledge you're part of change
- Support local businesses
- Learn the history
- Be humble about what you're joining

### The California Question
- High-profile migration from CA
- Some resentment exists
- Texas pride is real
- Assimilate rather than compare

---

## Politics

### Austin's Position
- Progressive city
- Texas is conservative state
- Capital creates interesting dynamics
- Local politics active

### Topics to Navigate Carefully
- Guns (legal, many own them)
- Abortion (state restricts, city doesn't enforce)
- Immigration (near border, complex)
- Energy (oil/gas industry important to state)

### Advice
- Austin is more open but still Texas
- Don't assume everyone agrees with you
- Listen before speaking on charged topics
- Texans are proud, respect that

---

## Sports

### UT Austin (Longhorns)
- THE sports focus
- Football especially: Saturday tradition
- "Hook 'em Horns" gesture
- Burnt orange everywhere

### Professional Teams
| Team | Sport | League |
|------|-------|--------|
| Austin FC | Soccer | MLS |
| Round Rock Express | Baseball | AAA |
| Austin Spurs | Basketball | G-League |
| (No NFL, NBA, MLB) | — | — |

### Sports Culture
- UT football is religion
- Austin FC has grown fan base
- High school football serious
- Outdoor sports > watching sports

---

## Cultural Events

### Annual Events
- SXSW (March): Tech, music, film
- Austin City Limits (October): Music festival
- Eeyore's Birthday (April): Hippie gathering
- Bat Fest (August): Celebrate the bats
- Trail of Lights (December): Holiday lights

### Ongoing
- Live music every night
- Art walks
- Farmers markets
- Food truck events

---

## Etiquette Quick Guide

### Do
- Say "y'all"
- Hold doors
- Make small talk
- Tip generously
- Support local
- Respect the heat
- Embrace breakfast tacos

### Don't
- Honk unnecessarily
- Rush everything
- Talk badly about Texas
- Lead with where you're from
- Assume Austin is California 2.0
- Skip the BBQ experience
- Underestimate the outdoors culture

### driving.md

# Driving & Car Ownership — Austin

## Driving Culture

Austin is a **car-centric city**. Unlike coastal metros, car ownership is near-essential for most residents outside downtown core.

### Why Cars Dominate
- Sprawling geography
- Limited public transit
- Suburban development pattern
- Hot weather (walking limited)
- Parking generally available

---

## Getting a Texas License

### Requirements
- Valid out-of-state license OR
- Proof of identity + SSN + residency
- Vision test
- Photo taken

### Process
1. Make appointment (texas.gov/driver)
2. Bring required documents:
   - Current license/ID
   - Proof of SSN (card or W-2)
   - 2 proofs of Texas residency
3. Vision test
4. Pay fee ($33 for 6-year license)
5. Receive temporary, real license mails in 2-3 weeks

### Timeline
- Must get Texas license within 90 days of establishing residency
- Same for vehicle registration

### Tips
- Make appointment (walk-ins wait hours)
- Bring extra documentation
- Pflugerville DPS often has shorter waits than Austin locations

---

## Vehicle Registration

### If Bringing a Car
1. **Get Texas insurance first**
2. **Get vehicle inspected** (~$25.50)
   - Safety inspection
   - Emissions test
   - Any certified station
3. **Visit Travis County Tax Office** with:
   - Current title
   - Proof of insurance
   - Inspection report
   - Payment

### Costs
| Item | Cost |
|------|------|
| Title transfer | ~$33 |
| Registration | ~$75/year |
| Inspection | ~$25.50/year |
| Sales tax (if buying) | 6.25% |

### Timeline
- 30 days to register after establishing residency
- Inspection required annually

---

## Buying a Car

### Dealerships
- Major dealers along I-35
- Most brands represented
- Prices generally competitive
- Sunday sales prohibited (Texas law)

### Used Cars
- CarMax (large inventory)
- Carvana (delivery)
- Private sales (check title carefully)
- Dealer certified pre-owned

### Pricing
- Generally competitive market
- Less markup than coastal cities
- Negotiate on new cars
- Check KBB and Carvana for used values

### Texas-Specific
- No front license plate required (but slot often drilled)
- State inspection instead of smog-only
- Window tinting legal (with limits)

---

## Insurance

### Requirements
- Liability: 30/60/25 minimum (low)
- Recommended: Higher limits, comprehensive

### Average Costs
| Driver Profile | Monthly |
|----------------|---------|
| Safe driver, 30s | $100-150 |
| New driver, 20s | $150-250 |
| Family, multiple cars | $200-400 |

### Factors
- Driving record matters significantly
- Credit score impacts rates
- Where you live (some areas higher)
- Car make/model

### Finding Insurance
- GEICO, Progressive, State Farm common
- Local agents available
- Compare quotes
- Ask about bundling (home + auto)

---

## Parking

### Downtown Austin
- **Street parking**: Metered, competitive
- **Garages**: $15-30/day
- **Monthly**: $200-400
- **Validation**: Some businesses validate

### Other Areas
| Area | Parking |
|------|---------|
| East Austin | Street, usually fine |
| South Congress | Competitive, some paid |
| Domain | Free, plentiful |
| Suburbs | Free everywhere |

### Apartment Parking
- Often included or additional fee
- Covered vs uncovered (matters in heat)
- Typical: $50-150/month if extra

---

## Traffic & Commuting

### The I-35 Problem
- Main north-south artery
- Chronically congested
- Construction ongoing (expansion project)
- Avoid during rush hour if possible

### Rush Hours
- Morning: 7:00-9:30am
- Evening: 4:00-7:00pm
- Worst: I-35, Mopac, 183

### Alternative Routes
- **Mopac (Loop 1)**: Slightly better than I-35
- **183**: Depends on direction
- **130 Toll**: Eastern bypass, fast but far
- **Surface streets**: Lamar, Congress, Burnet

### Typical Commute Times (Rush Hour)
| From/To | Time |
|---------|------|
| Domain to Downtown | 30-50 min |
| Round Rock to Downtown | 40-60 min |
| East Austin to Downtown | 15-25 min |
| South Austin to Domain | 40-60 min |

### Navigation
- Waze essential (real-time traffic)
- Google Maps also good
- Check before leaving
- Multiple routes in mind

---

## Road Conditions

### Highway System
- Generally well-maintained
- Construction frequent (expansion)
- Toll roads excellent condition
- Rural roads vary

### Weather Impacts
- **Rain**: Flash flooding possible, overpasses slippery
- **Ice**: Rare but city shuts down (no infrastructure)
- **Heat**: AC essential, check tire pressure

### Hazards
- Deer (Hill Country, dusk/dawn)
- Construction zones
- Road debris
- Aggressive drivers exist

---

## Toll Roads

### TxTag
- Recommended if using tolls regularly
- Sticker on windshield
- Auto-replenishes from card/account
- Cheaper rates than pay-by-mail

### Pay by Mail
- Cameras capture license plate
- Bill mailed home
- Higher rates than TxTag
- Works but costs more

### Major Toll Roads
| Road | Route |
|------|-------|
| 183A | North Austin express |
| 45 | Connects highways |
| 130 | Eastern bypass |
| MoPac Express | Variable pricing lanes |

---

## Gas

### Current Prices (2026)
- Regular: $2.80-3.20/gallon
- Premium: $3.40-3.80/gallon
- Lower than national average typically

### Stations
- HEB gas (usually cheapest)
- Costco (membership, cheap)
- Buc-ee's (experience + decent prices)
- Major brands everywhere

### Apps
- GasBuddy for price comparison
- Useful for savings

---

## Electric Vehicles

### Charging Infrastructure
- Growing rapidly
- Tesla Superchargers: Multiple
- ChargePoint: Common
- Home charging: Most practical
- Apartment charging: Varies

### Incentives
- Federal tax credit (if eligible)
- Austin Energy rebates
- Reduced electricity rates for EV charging

### Considerations
- Summer heat affects range (AC use)
- Good for commuting
- Road trips: Plan charging stops
- Tesla well-supported in Austin (HQ here)

---

## Rental Cars

### Agencies
- All major brands at airport
- Enterprise, Hertz, Budget, etc.
- Prices competitive

### Tips
- Book ahead during events (SXSW, ACL, F1)
- Airport convenient but sometimes pricier
- Consider off-site rentals
- Check insurance coverage

### Typical Costs
| Type | Daily |
|------|-------|
| Economy | $40-60 |
| Mid-size | $50-80 |
| SUV | $70-120 |

---

## Car-Free Considerations

### Where It Works
- Downtown (walk + rideshare)
- UT Campus area (walk + bus)
- East Austin (bike + rideshare)

### Where It's Hard
- Everywhere else
- Suburbs essentially require car
- Hill Country trips impossible

### Car-Free Budget
- Rideshare: $300-600/month
- Bike/scooter: $50-100
- Transit pass: $41/month
- Occasional rental: $100-200

### Verdict
Most Austin residents eventually get a car. Car-free is possible but limiting.

### education.md

# Schools & Education — Austin

## School District Overview

Austin area has multiple school districts. Where you live determines your district.

### Major Districts
| District | Areas | Rating | Notes |
|----------|-------|--------|-------|
| Eanes ISD | Westlake | A+ | Top in Texas, wealthy |
| Austin ISD | Central Austin | B+ | Large, diverse, variable |
| Round Rock ISD | Round Rock, parts north | A | Strong, suburban |
| Leander ISD | Cedar Park, Leander | A | Growing rapidly |
| Pflugerville ISD | Pflugerville | B+ | Diverse, improving |
| Lake Travis ISD | Lakeway | A | Suburban, strong |
| Manor ISD | Manor | B | Improving |
| Del Valle ISD | Southeast | C+ | Working class |

---

## Austin ISD (AISD)

### Overview
- Largest district in area
- 80+ schools
- 75,000+ students
- Very diverse student body
- Performance varies significantly by school

### Top AISD Schools
**Elementary:**
- Highland Park Elementary
- Casis Elementary
- Lee Elementary
- Barton Hills Elementary
- Doss Elementary

**Middle:**
- O. Henry Middle School
- Kealing Middle School (magnet)
- Murchison Middle School

**High:**
- Liberal Arts and Science Academy (LASA) — Magnet, highly competitive
- Austin High School
- Bowie High School
- Anderson High School

### Magnet Programs
- LASA — Liberal Arts and Science Academy (ranked nationally)
- Kealing — Middle school magnet
- Ann Richards School — All-girls STEM
- Various specialty programs

---

## Eanes ISD (Westlake)

### Why It's #1 in Texas
- Extremely well-funded (wealthy tax base)
- High-performing students
- Strong college placement
- Excellent facilities
- Top teachers

### Schools
- Westlake High School — Legendary academics and sports
- Hill Country Middle School
- Multiple elementary schools

### The Trade-Off
- Must live in Westlake area
- Home prices: $1M+
- Competitive, high-pressure environment
- Less diversity

---

## Round Rock ISD

### Profile
- Large suburban district
- High performance
- More affordable than Eanes
- Good balance of quality and accessibility

### Notable Schools
- Westwood High School — Strong academics
- Round Rock High School
- Multiple quality elementaries

### Considerations
- Growing rapidly
- Some schools crowded
- Generally safe and high-performing

---

## Private Schools

### Top Options
| School | Type | Grades | Tuition |
|--------|------|--------|---------|
| St. Andrew's | Episcopal | PreK-12 | $25K-35K |
| St. Stephen's | Episcopal | 6-12 | $30K-45K |
| Austin Waldorf | Waldorf | PreK-12 | $15K-20K |
| Regents School | Classical Christian | PreK-12 | $12K-18K |
| Griffin School | Progressive | K-8 | $15K-22K |
| St. Gabriel's | Catholic | PreK-8 | $10K-15K |

### Considerations
- Significantly more expensive
- May offer different educational philosophy
- Smaller class sizes
- Various religious affiliations
- Some have competitive admissions

---

## Charter Schools

### Options
- KIPP Austin
- Harmony Science Academy
- Idea Public Schools
- University of Texas Elementary (limited)

### How They Work
- Public schools, independently operated
- Lottery admission
- No tuition
- Variable quality

---

## UT Austin

### Overview
- Flagship public university
- 51,000+ students
- Top 50 nationally (higher in many programs)
- Research powerhouse

### Strong Programs
- Computer Science (Top 10)
- Engineering (Top 10)
- Business (McCombs — Top 20)
- Law (Top 15)
- Natural Sciences
- Communications

### Admissions
- Competitive (especially out-of-state)
- Top 6% Texas students auto-admit
- Out-of-state: ~8% acceptance
- In-state: ~30% acceptance

### Campus Life
- Central Austin location
- Football culture
- Active student life
- Research opportunities
- Strong internship pipeline

### Graduate Programs
- Strong across disciplines
- Dell Medical School (new)
- Business, Law, Engineering standouts
- Research funding strong

---

## Other Colleges

### Austin Community College (ACC)
- Two-year college
- Multiple campuses
- Affordable education
- Transfer pathway to UT

### St. Edward's University
- Private Catholic
- 4,000 students
- Good regional reputation
- South Austin campus

### Concordia University Texas
- Private Lutheran
- Small (~2,500)
- Northwest Austin

### Texas State (San Marcos)
- 30 minutes south
- Large public university
- Growing reputation
- More accessible admission

---

## Choosing Schools (For Families)

### Research Process
1. Identify where you want to live (district determined)
2. Research specific schools in that area
3. Visit schools if possible
4. Consider specialty/magnet programs
5. Look at test scores, but also culture

### Resources
- GreatSchools.org — Ratings
- Niche.com — Rankings and reviews
- Texas Academic Performance Reports
- School websites
- Talk to current parents

### Trade-Offs
| Priority | Best Option |
|----------|-------------|
| Best schools regardless of cost | Westlake (Eanes ISD) |
| Good schools, more affordable | Round Rock, Cedar Park |
| Urban + good schools | Circle C (AISD), Zilker area |
| Diversity | Central AISD, Pflugerville |

---

## Childcare & Preschool

### Types
- Daycare centers
- Home daycares
- Preschools (3-5)
- Pre-K programs (public)

### Costs
| Type | Monthly Cost |
|------|--------------|
| Infant daycare | $1,500-2,500 |
| Toddler daycare | $1,200-2,000 |
| Preschool | $1,000-2,000 |
| Pre-K (public) | Free (if eligible) |

### Finding Care
- Care.com
- Winnie.com
- Local parent groups
- Tour facilities before committing
- Check licensing and reviews

### Waitlists
- Start early (some from pregnancy)
- Desirable programs fill fast
- Apply to multiple options

---

## Homeschooling

### Texas Rules
- Minimal regulation
- No registration required
- Curriculum parent's choice
- Must cover reading, spelling, grammar, math, citizenship

### Support
- Austin homeschool co-ops
- Curriculum options
- Sports leagues (some allow homeschool)
- Growing community

---

## Special Education

### AISD Services
- Required by federal law
- IEP process
- Varies by school
- Advocate if needed

### Private Options
- Schools specializing in learning differences
- Therapy services
- Tutoring support

### Resources
- Texas Project FIRST
- Arc of Texas
- Local support groups

### food-areas.md

# Best Dining Areas — Austin

## East Austin

### Why Go
- Highest concentration of excellent food
- Food trucks + restaurants
- Most creative and trendy scene
- Best for foodies

### Best Streets
- **E 6th Street** — Bar food, tacos, trendy spots
- **E Cesar Chavez** — Taquerias, food trucks
- **E 7th Street** — Newer developments
- **Holly/E Riverside** — Emerging

### Top Picks by Category
| Category | Best Options |
|----------|--------------|
| BBQ | Franklin, la Barbecue, Micklethwait |
| Tacos | Veracruz, Cuantos, Rosita's |
| Fine dining | Suerte, Dai Due, Kemuri Tatsu-ya |
| Cocktails | Whisler's, Small Victory |
| Coffee | Cenote, Fleet Coffee |
| Late night | Via 313, food trucks |

### Vibe
- Creative, hipster-ish
- Outdoor patios
- Casual dress
- Walk between spots

---

## South Congress (SoCo)

### Why Go
- Iconic Austin strip
- Great for people-watching
- Mix of casual and upscale
- Walking-friendly

### Best Section
- **Congress Ave (Academy to Oltorf)** — Main strip
- **Elizabeth Street** — Side street gems

### Top Picks by Category
| Category | Best Options |
|----------|--------------|
| Brunch | Café No Se, June's |
| Dinner | Perla's, Olamaie, Sway |
| Tacos | Guero's |
| Coffee | Jo's Coffee |
| Dessert | Amy's Ice Cream, Hey Cupcake |
| Drinks | Hotel San Jose patio |

### Vibe
- Tourist-friendly
- Instagram-ready
- Higher prices
- Outdoor seating premium

---

## South Lamar

### Why Go
- Restaurant row
- Entertainment district
- Mix of price points
- Less touristy than SoCo

### Hot Zone
- **Lamar between Barton Springs and Oltorf**

### Top Picks by Category
| Category | Best Options |
|----------|--------------|
| Sushi | Uchi (flagship) |
| Farm-to-table | Odd Duck |
| Tex-Mex | Matt's El Rancho |
| Asian | Sway, Ramen Tatsu-ya |
| Quick | Torchy's, P. Terry's |
| Drinks | Alamo Drafthouse, Saxon Pub |

### Vibe
- Local-focused
- Easier parking (relatively)
- Strip mall aesthetic in places
- Good happy hours

---

## Rainey Street

### Why Go
- Historic bungalows = bars
- Good upscale food
- Central location
- Bar-hopping destination

### Top Picks
| Category | Best Options |
|----------|--------------|
| Fine dining | Emmer & Rye |
| Sausage + beer | Banger's |
| Upscale Mexican | Takoba |
| Drinks | Any bungalow bar |
| Late night | Craft Pride, G'Raj Mahal |

### Vibe
- 25-40 crowd
- Dressy casual
- Loud weekends
- Walk the strip

---

## Downtown

### Why Go
- Convenience (staying downtown)
- Business meals
- Happy hour culture
- Late night options

### Best Areas
- **2nd Street District** — Upscale shopping + dining
- **Congress Ave** — Hotels, business spots
- **6th Street** — Late night, bars with food
- **West 6th** — More upscale bars

### Top Picks by Category
| Category | Best Options |
|----------|--------------|
| Sushi | Otoko, Uchi (newer location) |
| Upscale | Garrison, Péché |
| Asian | Wu Chow |
| Steakhouse | Perry's, III Forks |
| Happy hour | Many hotel bars |

### Vibe
- Business casual
- Hotel guests
- Convention crowd
- More formal

---

## North Austin / Domain

### Why Go
- Near tech campuses
- New construction
- Upscale chains
- Good for North Austin residents

### Domain Specifically
- **Rock Rose Ave** — Main dining strip
- **Domain NORTHSIDE** — Newer section

### Top Picks
| Category | Best Options |
|----------|--------------|
| Italian | North Italia |
| Healthy | True Food Kitchen |
| Steak | Eddie V's |
| Drinks | Lavaca Street Bar |
| Quick | Shake Shack, Flower Child |

### Vibe
- Suburban upscale
- Mall-adjacent
- Newer demographic
- Easy parking

---

## Hyde Park / North Loop

### Why Go
- Old Austin character
- Local favorites
- Less crowded
- Walkable pocket

### Best Streets
- **Duval Street** — Local shops + food
- **North Loop** — Record stores + eateries

### Top Picks
| Category | Best Options |
|----------|--------------|
| Pizza | Little Deli |
| Breakfast | Quack's Bakery, Bouldin Creek |
| Coffee | Epoch, Cherrywood |
| Dinner | Foreign & Domestic, Asti |
| Drinks | Draught House (beer) |

### Vibe
- Quirky
- College-adjacent
- Neighborhood feel
- Old Austin

---

## Hill Country (Day Trip)

### Dripping Springs
- **Salt Lick BBQ** — Institution
- **Jester King** — Brewery + food
- **Wineries** — Various along 290

### Fredericksburg
- **Altdorf Biergarten** — German
- **Otto's** — German bakery
- **Various wineries**

### Lockhart
- **Kreuz Market** — BBQ
- **Black's Barbecue** — BBQ
- **Smitty's Market** — BBQ

---

## By Occasion

| Occasion | Best Area | Why |
|----------|-----------|-----|
| First date | East Austin | Creative, impressive |
| Anniversary | Rainey / SoCo | Upscale options |
| Group dinner | South Lamar | Variety, space |
| Business meal | Downtown | Convenient, professional |
| Casual catch-up | Hyde Park | Relaxed, local |
| Bar-hopping | Rainey | Walkable |
| Late night | East 6th | Open late |
| Brunch | SoCo | Classic Austin |
| Foodie exploration | East Austin | Best variety |

---

## Parking by Area

| Area | Parking Situation |
|------|-------------------|
| East Austin | Street parking usually fine |
| SoCo | Competitive, paid lots available |
| South Lamar | Generally okay |
| Rainey | Paid garages, valet |
| Downtown | Paid garages, valet |
| Domain | Free and easy |
| Hyde Park | Street parking easy |

**Pro tip**: If parking is bad, just Uber.

### food-bbq.md

# BBQ Guide — Austin

## The Philosophy

Texas BBQ is centered on **beef brisket**, slow-smoked with post oak wood. The meat is the star — sauce is optional and often not needed.

### Texas BBQ vs Others
| Style | Focus | Sauce | Wood |
|-------|-------|-------|------|
| **Texas** | Beef brisket | Optional, tomato-based | Post oak |
| Carolina | Pork | Vinegar or mustard | Hickory |
| Kansas City | Everything | Sweet, thick | Hickory |
| Memphis | Ribs | Dry or wet | Hickory |

**In Austin**: You're eating Texas BBQ. Brisket is king.

---

## The Tier System

### Tier 1: Legendary (Worth Any Wait)

#### Franklin Barbecue
- **The standard** — Aaron Franklin made Austin BBQ famous
- **Wait**: 3-4 hours (arrive 8am for 11am opening)
- **What to order**: Brisket (fatty end), pork ribs, sausage
- **Pro tip**: Order ahead (limited but possible)
- **Cost**: ~$28-35/person
- **Location**: East Austin

#### la Barbecue
- **The rival** — Many locals prefer it
- **Wait**: 1-2 hours
- **What to order**: Brisket, beef ribs (Saturday)
- **Pro tip**: Better line experience (beer, shade)
- **Cost**: ~$25-32/person
- **Location**: East Austin

### Tier 2: Excellent (Still Amazing)

#### Micklethwait Craft Meats
- **What**: Trailer, seasonal sides, housemade everything
- **Wait**: 30-60 min
- **Specialty**: Jalapeno cheese sausage, creative sides
- **Cost**: ~$22-28/person

#### Interstellar BBQ
- **What**: Newcomer that earned fast reputation
- **Wait**: Variable
- **Specialty**: Consistency, all meats excellent
- **Cost**: ~$25-30/person

#### LeRoy and Lewis
- **What**: Food truck with modern approach
- **Specialty**: Beef cheeks, creative takes
- **Wait**: 30-60 min

### Tier 3: No Wait, Still Great

#### Terry Black's Barbecue
- **What**: Large capacity, no wait
- **Best for**: Groups, tourists, any time
- **Quality**: Very good (not legendary but solid 8/10)
- **Cost**: ~$22-28/person

#### Stiles Switch BBQ
- **What**: No-frills counter service
- **Best for**: Lunch, no hassle
- **Specialty**: Consistency

#### Valentina's Tex Mex BBQ
- **What**: BBQ + Tex-Mex fusion
- **Specialty**: Brisket breakfast tacos, smoked meats in tacos
- **Location**: South Austin (drive worth it)

### Tier 4: Solid Options

- **Rudy's** — Chain, but consistent, gas station vibes
- **Salt Lick** — Tourist destination, all-you-can-eat option
- **County Line** — Old school, good ribs
- **Black's Barbecue** — Lockhart legend with Austin location

---

## What to Order

### The Essentials
| Cut | Description | Order |
|-----|-------------|-------|
| **Brisket (fatty)** | Fattier point end, more flavor | Always |
| **Brisket (lean)** | Leaner flat, more "meaty" | If you prefer lean |
| **Pork ribs** | St. Louis or spare ribs | Highly recommended |
| **Beef ribs** | Massive, expensive, incredible | If available |
| **Sausage** | House-made at good spots | Try the jalapeno cheese |
| **Pulled pork** | Less common in TX | If offered |
| **Turkey** | Smoked breast | Underrated, good lean option |

### How to Order
1. **By the pound** — Most places sell by weight
2. **Plates** — Include sides, bread
3. **Sandwiches** — Convenient but less meat
4. **Family packs** — Good for groups

### Sample Order (2 People)
- 1/2 lb brisket (moist/fatty)
- 1/4 lb sausage
- 2 ribs
- 2 sides (potato salad, beans)
- = ~$50-60 total

---

## The Line Experience

### Franklin Strategy
1. **Arrive 8:00-8:30am** for 11am opening
2. **Bring chairs** — They provide some
3. **Bring friends** — Line is social
4. **Beer is allowed** — Many bring coolers
5. **They do sell out** — Being early matters
6. **Weekdays slightly shorter** than weekends

### la Barbecue Strategy
1. **Arrive 10:00-10:30am** for 11am opening
2. **Shaded, more comfortable** line area
3. **Beer sold on-site**
4. **More forgiving** if you arrive later

### Skip the Line Options
- **Terry Black's** — No wait, very good
- **Stiles Switch** — No wait, solid
- **Pre-order** — Franklin offers limited online ordering
- **Weekday lunch** — Lines shorter

---

## BBQ Etiquette

### Do
- Order by weight ("half pound of brisket")
- Ask for "moist" or "fatty" brisket (better)
- Try without sauce first
- Tip 15-20% at counter
- Eat with hands (plastic gloves often provided)
- Get extra white bread (free)

### Don't
- Ask for sauce before tasting
- Request well-done brisket
- Complain about prices (it's intensive labor)
- Expect quick service (good BBQ takes time)
- Skip the sausage

---

## Day Trips: Lockhart

**"BBQ Capital of Texas"** — 30 miles south of Austin

### The Big Three

#### Kreuz Market
- **Established**: 1900
- **Style**: Old school, no forks, no sauce
- **Order**: Prime rib, shoulder clod
- **Vibe**: Historic, no-frills

#### Black's Barbecue
- **Established**: 1932
- **Style**: More traditional sides
- **Order**: Brisket, sausage rings
- **Vibe**: Family-friendly

#### Smitty's Market
- **Established**: 1999 (split from Kreuz)
- **Style**: Enter through the smoke room
- **Order**: Everything, experience matters
- **Vibe**: Atmospheric

### Lockhart Strategy
- Go on a weekday
- Hit 2 of 3 spots
- 1 hour from Austin
- Make a half-day trip

---

## BBQ Seasons

### Best Time for BBQ
- **Fall/Winter** — Comfortable outdoor eating
- **Spring** — Pleasant, before extreme heat
- **Summer** — Go early, AC inside at some spots

### When Lines Are Shortest
- **Weekday lunches** — Local crowd, manageable
- **January-February** — Tourism low
- **Bad weather** — Brave souls rewarded

### When to Avoid
- **SXSW** — Everything packed
- **Summer weekends** — Hot + tourists
- **Major holidays** — Many closed or limited

---

## Price Reality (2026)

| Item | Price Range |
|------|-------------|
| Brisket (per lb) | $24-32 |
| Pork ribs (per lb) | $18-24 |
| Beef rib (each) | $35-50 |
| Sausage (per link) | $5-8 |
| Turkey (per lb) | $18-22 |
| Two-meat plate | $22-28 |
| Three-meat plate | $28-35 |

**Budget for two people**: $50-70 including drinks

---

## Insider Tips

1. **Fatty brisket > lean** — Always
2. **The bark is the prize** — Crusty exterior
3. **Beef ribs on weekends** — Many spots only Saturday
4. **Breakfast tacos at Valentina's** — BBQ + tacos = perfection
5. **Blue Bell ice cream after** — Texas tradition
6. **White bread is functional** — Use it to grab meat
7. **Pickles and onions are palate cleansers** — Free at most spots
8. **The line is part of it** — Embrace the culture

### food-international.md

# International & Fine Dining — Austin

## Fine Dining Scene

Austin's fine dining has matured significantly. What was once a casual-only town now has destination restaurants.

### Tier 1: Destination Restaurants

#### Uchi
- **Cuisine**: Japanese, sushi, omakase
- **Chef**: Tyson Cole (James Beard winner)
- **Must order**: Hama Chili, omakase
- **Price**: $$$$
- **Reservations**: Essential, book 2+ weeks ahead
- **Location**: South Lamar
- **Why go**: Best sushi in Texas, consistently excellent

#### Emmer & Rye
- **Cuisine**: Modern American, grain-focused
- **Chef**: Kevin Fink
- **Must order**: Pasta, dim sum cart items
- **Price**: $$$
- **Reservations**: Recommended
- **Location**: Rainey Street
- **Why go**: Innovative, local sourcing

#### Barley Swine
- **Cuisine**: Modern American, seasonal
- **Chef**: Bryce Gilmore
- **Must order**: Tasting menu
- **Price**: $$$
- **Reservations**: Recommended
- **Location**: Burnet Road
- **Why go**: Seasonal, creative, less pretentious

#### Odd Duck
- **Cuisine**: Modern American, farm-to-table
- **Must order**: Seasonal small plates, pig face
- **Price**: $$$
- **Reservations**: Recommended
- **Location**: South Lamar
- **Why go**: Austin farm-to-table icon

### Tier 2: Excellent Upscale

- **Launderette** — Modern American, great brunch
- **Uchiko** — Uchi's North Austin sibling
- **Dai Due** — Texas game and wild foods
- **Justine's** — French bistro, East Austin
- **Intero** — Italian, pasta focus

---

## Japanese

### Sushi & Omakase
| Restaurant | Style | Price | Notes |
|------------|-------|-------|-------|
| Uchi | Modern sushi | $$$$ | Best overall |
| Uchiko | Modern sushi | $$$ | More casual than Uchi |
| Fukumoto | Traditional | $$$ | More authentic |
| Uchi Ko | Omakase | $$$$ | Counter experience |
| Soto | Modern | $$$ | Design-forward |

### Ramen
| Restaurant | Style | Price |
|------------|-------|-------|
| Ramen Tatsu-ya | Tonkotsu | $$ |
| Michi Ramen | Various | $$ |
| Sazan | Spicy | $$ |

### Other Japanese
- **Kemuri Tatsu-ya** — Japanese BBQ + Texas BBQ
- **Otoko** — Omakase only, expensive
- **Tsubaki** — Izakaya style

---

## Asian (Non-Japanese)

### Thai
| Restaurant | Focus | Price |
|------------|-------|-------|
| Dee Dee | Northern Thai | $$ |
| Thai Kun | Street food | $$ |
| Sap's | Classic Thai | $$ |
| Madam Mam's | UT institution | $ |

### Vietnamese
| Restaurant | Focus | Price |
|------------|-------|-------|
| Elizabeth Street Cafe | French-Vietnamese | $$ |
| Pho Saigon | Traditional pho | $ |
| Hai Ky | Chinatown classic | $ |

### Chinese
| Restaurant | Focus | Price |
|------------|-------|-------|
| Wu Chow | Modern Chinese | $$$ |
| Chen's Noodle House | Handmade noodles | $ |
| Asia Cafe | Sichuan | $ |
| Lin Asian Bar | Chinese-Japanese | $$ |

### Korean
| Restaurant | Focus | Price |
|------------|-------|-------|
| Oseyo | Korean fusion | $$ |
| Korea House | Traditional | $$ |
| Charm Korean BBQ | KBBQ | $$ |

### Indian
| Restaurant | Focus | Price |
|------------|-------|-------|
| Clay Pit | Indian fine dining | $$$ |
| Bombay Bistro | Northern Indian | $$ |
| Teji's | Casual | $ |
| Masala Wok | Indo-Chinese | $ |

---

## European

### Italian
| Restaurant | Style | Price |
|------------|-------|-------|
| Intero | Modern, pasta | $$$ |
| L'Oca d'Oro | Roman | $$$ |
| Juniper | Northern Italian | $$$ |
| Patrizi's | Fresh pasta (truck) | $$ |
| Mandola's | Casual | $$ |

### French
| Restaurant | Style | Price |
|------------|-------|-------|
| Justine's | Bistro | $$$ |
| Launderette | French-American | $$$ |
| Péché | Absinthe bar + French | $$ |

### Mediterranean
| Restaurant | Focus | Price |
|------------|-------|-------|
| Aba | Eastern Med | $$$ |
| Épicerie | French cafe | $$ |
| Vince Young Steakhouse | Upscale | $$$$ |

---

## Steakhouses

### Traditional Steakhouse
| Restaurant | Price | Notes |
|------------|-------|-------|
| Perry's Steakhouse | $$$$ | Pork chop Friday |
| III Forks | $$$$ | Corporate, reliable |
| Eddie V's | $$$$ | Seafood focus too |
| Vince Young Steakhouse | $$$$ | Sports memorabilia |

### Modern/Casual Steak
| Restaurant | Price | Notes |
|------------|-------|-------|
| Jeffrey's | $$$$ | Old Austin classic |
| Fixe Southern House | $$$ | Southern steakhouse |
| Salt & Time | $$$ | Butcher shop + dining |

---

## Middle Eastern & African

### Middle Eastern
| Restaurant | Focus | Price |
|------------|-------|-------|
| Aba | Eastern Med | $$$ |
| Phoenicia | Lebanese | $$ |
| Dimassi's | Buffet | $ |

### Ethiopian
| Restaurant | Price |
|------------|-------|
| Aster's | $$ |
| Taste of Ethiopia | $$ |

### Limited But Growing
Ethiopian, Lebanese, and Middle Eastern options exist but aren't as developed as other cuisines. More options emerging.

---

## Latin American (Non-Mexican)

### South American
| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Buenos Aires Cafe | Argentinian | $$ |
| Estância Churrascaria | Brazilian | $$$ |
| Boteco | Brazilian | $$ |

### Caribbean
Limited options. Some Cuban and Puerto Rican spots exist but scene is small.

---

## Seafood

Austin is landlocked, but good seafood exists:

| Restaurant | Focus | Price |
|------------|-------|-------|
| Perla's | Oyster bar | $$$ |
| Eddie V's | Prime seafood | $$$$ |
| Quality Seafood | Market + restaurant | $$ |
| Monger's | Fish market | $$ |
| Uchi | Japanese seafood | $$$$ |

**Reality check**: Gulf Coast is 3+ hours away. Seafood is flown in.

---

## Vegetarian & Vegan

| Restaurant | Type | Price |
|------------|------|-------|
| Bouldin Creek Cafe | Vegetarian | $ |
| Counter Culture | Vegan | $$ |
| Arlo's | Vegan food truck | $ |
| The Beer Plant | Vegan + beer | $$ |
| Casa de Luz | Macrobiotic | $$ |

Most restaurants have vegetarian options. Fully vegan scene is growing.

---

## Price Guide

| $ | $$ | $$$ | $$$$ |
|---|----|----|------|
| Under $15/person | $15-30 | $30-60 | $60+ |

### What to Expect
- **$$$$**: Tasting menus, Uchi-level
- **$$$**: Nice dinner, wine, $80-120/person
- **$$**: Casual nice, $30-50/person
- **$**: Casual, filling, under $20

---

## Reservation Tips

### Need Reservations
- Uchi / Uchiko (book 2 weeks+)
- Emmer & Rye
- Justine's (especially weekends)
- Any weekend dinner at $$$+ places

### Apps
- **Resy** — Most common
- **OpenTable** — Some spots
- **Direct** — Call or website

### Walk-In Strategy
- Bar seating often available
- Early (5:30pm) or late (9pm+)
- Weeknights easier
- Ask to be added to cancellation list

### food-mexican.md

# Tex-Mex & Mexican Food — Austin

## Understanding the Difference

### Tex-Mex
- **Origin**: Texas-Mexican fusion, developed in Texas
- **Characteristics**: Yellow cheese, cumin-heavy, larger portions
- **Staples**: Queso, fajitas, crispy tacos, combo plates
- **Examples**: Matt's El Rancho, Chuy's, Trudy's

### Interior Mexican
- **Origin**: Various Mexican regions
- **Characteristics**: Regional specificity, white cheese, complex moles
- **Staples**: Street tacos, tamales, authentic salsas
- **Examples**: Suerte, El Naranjo, Fonda San Miguel

### Breakfast Tacos (Its Own Category)
- **Origin**: Austin/San Antonio specialty
- **What**: Flour tortilla, eggs, protein, salsa
- **Ritual**: Daily breakfast for many Austinites
- **Examples**: Veracruz, Tacodeli, Joe's Bakery

---

## Breakfast Tacos: The Definitive Guide

### Tier 1: Essential

#### Veracruz All Natural
- **Best for**: Overall quality, cult following
- **Must order**: Migas taco, green salsa
- **Locations**: Multiple (East Austin original)
- **Wait**: Moderate, worth it
- **Price**: $4-6 per taco

#### Tacodeli
- **Best for**: Consistency, innovation
- **Must order**: Otto (refried beans, bacon, egg), Cowboy
- **Locations**: Many across Austin
- **Wait**: Usually manageable
- **Price**: $4-5 per taco

#### Joe's Bakery
- **Best for**: Old Austin authenticity
- **Must order**: Carne guisada, barbacoa
- **Location**: East Austin
- **Vibe**: No frills, real deal
- **Price**: $3-5 per taco

### Tier 2: Excellent

- **Torchy's Tacos** — Chain now, still good, creative options
- **Juan in a Million** — Famous Don Juan taco challenge
- **Cisco's** — Historic, Lyndon Johnson used to eat here
- **Tamale House East** — Classic atmosphere

### The Taco Order
- **Migas** — Eggs with tortilla strips (most Austin)
- **Barbacoa** — Slow-cooked beef cheek
- **Carne guisada** — Beef stew
- **Chorizo & egg** — Spicy sausage
- **Bean & cheese** — Simple, perfect
- **Potato & egg** — Budget classic

### Salsa Philosophy
- **Green (verde)** — Tomatillo-based, tangy, most popular
- **Red (roja)** — Tomato-based, earthier
- **Always ask for both** — Options are good
- **Veracruz green salsa** — Legendary, worth special trip

---

## Tex-Mex Institutions

### Matt's El Rancho
- **Status**: Austin institution since 1952
- **Best for**: Classic Tex-Mex experience
- **Must order**: Bob Armstrong dip, enchiladas
- **Location**: South Lamar
- **Vibe**: Family-friendly, old school
- **Price**: $$

### Fonda San Miguel
- **Status**: Upscale interior Mexican since 1975
- **Best for**: Special occasions, Sunday brunch
- **Must order**: Brunch buffet, mole dishes
- **Location**: North Austin
- **Vibe**: Elegant, art-filled
- **Price**: $$$

### Chuy's
- **Status**: Austin-born chain (1982)
- **Best for**: Casual, fun atmosphere
- **Must order**: Chicka-Chicka Boom-Boom enchiladas
- **Vibe**: Elvis shrine, green chiles
- **Price**: $$

### Trudy's
- **Status**: UT institution
- **Best for**: Mexican martinis, brunch
- **Must order**: Mexican martini (limit 2 per person, seriously)
- **Vibe**: College, happy hour
- **Price**: $$

### Guero's Taco Bar
- **Status**: South Congress landmark
- **Best for**: People-watching, live music
- **Must order**: Al pastor tacos
- **Vibe**: Tourist-friendly, outdoor seating
- **Price**: $$

---

## Modern Mexican & Regional

### Suerte
- **What**: Contemporary Mexican, masa focus
- **Best for**: Food nerds, elevated experience
- **Must order**: Suertero tacos, any masa dish
- **Price**: $$$
- **Reservations**: Yes

### El Naranjo
- **What**: Oaxacan cuisine
- **Best for**: Moles, authentic regional
- **Must order**: Any mole, mezcal cocktails
- **Price**: $$$
- **Reservations**: Recommended

### Comedor
- **What**: Modern Mexican, downtown
- **Best for**: Upscale, design-forward
- **Price**: $$$$
- **Reservations**: Yes

### ATX Cocina
- **What**: Modern Mexican, craft cocktails
- **Best for**: Groups, drinks + food
- **Price**: $$$

---

## Queso: A Deep Dive

### What Is Queso
- Melted cheese dip with chiles
- Tex-Mex invention (not traditional Mexican)
- Served with chips
- Addictive, dangerous

### Best Queso in Austin

1. **Torchy's** — "Democrat" (guac, queso, diablo sauce)
2. **Matt's El Rancho** — Bob Armstrong dip (taco meat, guac, sour cream)
3. **Kerbey Lane** — Classic, 24 hours
4. **Trudy's** — Good with Mexican martinis
5. **Magnolia Cafe** — Late-night essential

### Queso Etiquette
- Share with table (or don't, no judgment)
- Re-order when empty
- Pairs with beer, margaritas
- Not a meal (but could be)

---

## Street Tacos

### What They Are
- Small corn tortillas
- Simple toppings (onion, cilantro, salsa)
- Often doubled tortillas
- Authentic Mexican style

### Where to Find
- **Rosita's Al Pastor** — Trompo (vertical spit)
- **Cuantos Tacos** — East Austin truck
- **Taqueria Mi Trailita** — South Austin
- **Las Trancas** — Multiple trucks

### Street Taco Order
- **Al pastor** — Pork, pineapple, must-try
- **Carnitas** — Braised pork
- **Asada** — Grilled beef
- **Lengua** — Beef tongue (adventurous)
- **Tripas** — Intestine (very adventurous)

---

## Margaritas & Mexican Cocktails

### Mexican Martini
- **Austin invention** — Not a martini at all
- **What**: Shaken tequila, lime, olive juice, served with olives
- **Where**: Trudy's (limit 2), many spots
- **Strong**: Be warned

### Frozen vs Rocks
- **Frozen** — Slushy, sweeter, tourist move (still delicious)
- **On the rocks** — Purist choice, stronger
- **Up** — Shaken, no ice

### Best Margaritas
1. **Trudy's** — Mexican martini institution
2. **Fresa's** — Fresh ingredients
3. **Takoba** — Strong, no sugar
4. **La Condesa** — Upscale, quality tequila

### Mezcal Spots
- **Whisler's** — Extensive mezcal menu
- **El Naranjo** — Oaxacan focus
- **Las Perlas** — Mezcal bar

---

## Quick Reference

| Craving | Go Here |
|---------|---------|
| Breakfast tacos | Veracruz, Tacodeli |
| Classic Tex-Mex | Matt's El Rancho |
| Upscale Mexican | Suerte, El Naranjo |
| Late night | Magnolia Cafe, Kerbey Lane |
| Best queso | Torchy's, Matt's |
| Margaritas | Trudy's, La Condesa |
| Street tacos | Rosita's, Cuantos |
| Brunch | Fonda San Miguel, Veracruz |

---

## Price Ranges

| Type | Per Person |
|------|------------|
| Breakfast tacos | $8-15 |
| Casual Tex-Mex | $15-25 |
| Upscale Mexican | $40-70 |
| Street tacos | $10-18 |
| Mexican martini | $12-16 |

### food-overview.md

# Food Scene Overview — Austin

## What Makes Austin's Food Scene Special

### The Pillars
1. **BBQ** — Texas brisket is religion here. Franklin, la Barbecue, and dozens more
2. **Tex-Mex** — Breakfast tacos are daily ritual. Queso is a food group
3. **Food Trucks** — Austin pioneered the upscale food trailer movement
4. **Fusion** — Asian-Texan, Southern-Mexican, global influences
5. **Farm-to-Table** — Strong local sourcing, Hill Country farms

### Evolution
- **Pre-2010**: Tex-Mex dominated, BBQ was local secret
- **2010-2015**: Franklin goes viral, food trucks explode, national attention
- **2015-2020**: Celebrity chefs arrive, fine dining scene develops
- **2020-present**: Post-pandemic renaissance, diverse cuisines flourishing

---

## Cuisine Breakdown

| Cuisine | Importance | Where to Start |
|---------|------------|----------------|
| BBQ | **Essential** | Franklin, la Barbecue, Terry Black's |
| Tex-Mex | **Essential** | Veracruz, Matt's El Rancho, Guero's |
| Breakfast Tacos | **Essential** | Veracruz, Tacodeli, Torchy's |
| Food Trucks | **Essential** | East Austin clusters, South First |
| Japanese | Strong | Uchi, Ramen Tatsu-ya, Kemuri |
| Thai | Strong | Dee Dee, Thai Kun, Sap's |
| Vietnamese | Growing | Elizabeth Street, Pho Saigon |
| Indian | Strong | Clay Pit, Bombay Bistro |
| Italian | Good | Juniper, L'Oca d'Oro, Intero |
| Fine Dining | Excellent | Uchi, Emmer & Rye, Odd Duck |

---

## Meal by Meal

### Breakfast (7am-11am)
- **Breakfast tacos** — The Austin way. Every day if you want.
- **Diners** — Kerbey Lane, Magnolia Cafe, 24 Diner
- **Upscale brunch** — Launderette, Josephine House, Juniper
- **Kolaches** — Czech pastries, popular grab-and-go

### Lunch (11am-2pm)
- **BBQ** — If going to Franklin, you're eating lunch
- **Food trucks** — Quick, affordable, excellent
- **Tex-Mex** — Matt's El Rancho, Chuy's, Trudy's
- **Fast casual** — P. Terry's, Mighty Fine, Hopdoddy

### Happy Hour (4pm-7pm)
- Most restaurants participate
- Half-price apps common
- Craft cocktail scene strong
- Rainey Street, East 6th best areas

### Dinner (7pm-10pm)
- **Fine dining** — Uchi, Emmer & Rye, Launderette
- **BBQ** — Some places open for dinner (Terry Black's)
- **Tex-Mex** — Matt's, Fonda San Miguel, El Alma
- **Everything else** — Full range available

### Late Night (10pm-2am)
- **24-hour** — Kerbey Lane, Magnolia Cafe, 24 Diner
- **Late kitchen** — Many bars serve until midnight+
- **Food trucks** — Some operate late, especially weekends
- **Pizza** — Home Slice, Via 313 late-night window

---

## Price Ranges

| Category | Price Range | Examples |
|----------|-------------|----------|
| Food truck | $8-15 | East Austin trailers |
| Casual | $12-25 | Torchy's, P. Terry's, Chuy's |
| Mid-range | $25-50 | Odd Duck, Dai Due, Uchiko |
| Fine dining | $75-150+ | Uchi, Emmer & Rye, Barley Swine |
| BBQ | $18-35 | Franklin, la Barbecue |
| Breakfast tacos | $3-6 | Veracruz, Tacodeli |

### Tipping
- **Table service**: 18-22% expected
- **Counter service**: 15-20% (yes, including BBQ — they work hard)
- **Food trucks**: 15-20%
- **Coffee shops**: $1-2 or 15-20%

---

## By Neighborhood

### East Austin
**Best for**: Food trucks, tacos, trendy restaurants, BBQ
- Franklin Barbecue
- Veracruz All Natural
- Kemuri Tatsu-ya
- Suerte
- Dai Due

### South Congress (SoCo)
**Best for**: Brunch, people-watching, upscale casual
- Home Slice Pizza
- Guero's Taco Bar
- Perla's
- Elizabeth Street Cafe

### Downtown
**Best for**: Happy hour, fine dining, convenience
- Uchi
- Wu Chow
- Garrison
- Perry's Steakhouse

### Rainey Street
**Best for**: Bar food, upscale casual, groups
- Emmer & Rye
- Banger's
- Craft Pride (beer)
- Container Bar

### South Lamar
**Best for**: Diverse options, entertainment district
- Uchi
- Matt's El Rancho
- Loro
- Odd Duck

### North Austin / Domain
**Best for**: Chains, upscale suburban
- North Italia
- True Food Kitchen
- Eddie V's
- Domain restaurants

---

## Dietary Considerations

### Vegetarian/Vegan
- **Strong scene** — Austin is vegan-friendly
- **Dedicated spots**: Bouldin Creek Cafe, Counter Culture, Arlo's (vegan food truck)
- **BBQ alternative**: Jackfruit "brisket" at some spots
- **Tex-Mex**: Bean-based options everywhere

### Gluten-Free
- Most restaurants can accommodate
- Dedicated GF bakeries exist
- BBQ is naturally GF (meat, no bun)
- Ask about cross-contamination

### Halal
- Growing options
- Halal Guys (chain)
- Some Mediterranean spots
- Limited compared to larger metros

### Kosher
- Very limited
- No dedicated kosher restaurants
- Self-catering often necessary

---

## Reservations & Wait Times

### Need Reservations
- Uchi / Uchiko
- Emmer & Rye
- Odd Duck
- Launderette
- Most fine dining

### Expect Waits (No Reservations)
- Franklin Barbecue (3-4 hours)
- la Barbecue (1-2 hours)
- Torchy's (weekends)
- Home Slice (dinner)

### Walk-In Friendly
- Most Tex-Mex
- Food trucks (always)
- Casual spots
- Terry Black's BBQ
- Counter service BBQ

### Apps/Services
- Resy (most common)
- OpenTable
- Yelp Reservations
- Some direct booking only

---

## Food Events & Festivals

| Event | When | What |
|-------|------|------|
| Austin Food & Wine Festival | April | Celebrity chefs, tastings |
| Hot Luck | May | Franklin-led BBQ festival |
| Texas Monthly BBQ Fest | Fall | Best BBQ in state |
| Austin Restaurant Weeks | Various | Prix-fixe deals |
| Tacolandia | Fall | Taco festival |

---

## Austin Food Rules

1. **Breakfast tacos are not negotiable** — Eat them. Often.
2. **BBQ requires commitment** — Either wake up early or accept lines
3. **Food trucks are not lesser** — Some are best in city
4. **Queso is its own food group** — Accept this
5. **Tip generously** — Service industry is Austin's backbone
6. **Tex-Mex is not Mexican food** — It's its own thing. Respect it.
7. **Happy hour is culture** — Participate
8. **Late night eating is expected** — Many options exist

### food-practical.md

# Practical Food Guide — Austin

## Tipping

### Standard Expectations
| Service Type | Expected Tip |
|--------------|--------------|
| Table service | 18-22% |
| Counter service | 15-20% |
| BBQ | 15-20% (yes, tip at BBQ) |
| Food trucks | 15-20% |
| Coffee | $1-2 or 15-20% |
| Bars | $1-2/drink or 18-20% |
| Delivery | 15-20% |

### Notes
- Austin service workers often rely on tips
- iPad tip screens are everywhere (15/20/25% presets)
- No tip = noticed and remembered
- BBQ lines involve real labor — tip those workers

---

## Hours & Timing

### Typical Restaurant Hours
| Meal | Hours |
|------|-------|
| Breakfast | 7am-11am |
| Brunch (weekends) | 9am-3pm |
| Lunch | 11am-2pm |
| Happy hour | 4pm-7pm |
| Dinner | 5pm-10pm |
| Late night | 10pm-2am (limited) |

### 24-Hour Options
- Kerbey Lane Cafe (multiple locations)
- Magnolia Cafe (multiple locations)
- 24 Diner (North Lamar)
- Some taco shops

### When Things Are Closed
- **Monday** — Many restaurants closed
- **Sunday** — Some brunch-only
- **2-5pm** — Many close between lunch and dinner
- **Holidays** — Call ahead

---

## Reservations

### Need Reservations
- Uchi / Uchiko
- Emmer & Rye
- Justine's
- Barley Swine
- Any $$$+ on weekends

### Apps/Methods
| Platform | Notes |
|----------|-------|
| Resy | Most common in Austin |
| OpenTable | Some spots |
| Yelp | Limited |
| Direct | Call or website |

### Walk-In Strategy
- **Bar seating** — Often available, same menu
- **Early bird** — 5:30pm usually open
- **Late** — After 9pm clears up
- **Weeknights** — Much easier
- **Cancellation lists** — Ask to be added

---

## Dietary Accommodations

### Vegetarian
- **Generally easy** — Most restaurants accommodate
- **Dedicated spots**: Bouldin Creek Cafe, Counter Culture
- **Tex-Mex**: Bean-based options everywhere
- **BBQ challenge**: Sides only at most spots

### Vegan
- **Growing scene** — Austin is vegan-friendly
- **Dedicated**: Arlo's, Counter Culture, Beer Plant
- **Ask servers** — Most kitchens can adapt
- **BBQ**: Some spots do jackfruit "brisket"

### Gluten-Free
- **Widely available** — Ask your server
- **Cross-contamination** — Ask about shared fryers
- **BBQ** — Meat is naturally GF (skip bread)
- **Dedicated bakeries** — Wildwood, others

### Halal
- **Limited** — Halal Guys chain exists
- **Some Mediterranean** — Ask specifically
- **Not widespread** — Plan ahead

### Kosher
- **Very limited** — No dedicated restaurants
- **Self-catering** — Often necessary
- **HEB** — Some kosher products

### Allergies
- **Inform server** — Most take seriously
- **Peanut/Tree nut** — Asian cuisine caution
- **Shellfish** — Easy to avoid
- **Cards/apps** — Consider allergy cards in multiple languages

---

## Budget Strategies

### Cheapest Good Food
| Option | Cost | Examples |
|--------|------|----------|
| Breakfast tacos | $8-12 | Veracruz, Tacodeli |
| Food trucks | $10-15 | East Austin clusters |
| Taco trucks | $8-12 | Street tacos |
| Fast casual | $10-15 | P. Terry's, Torchy's |
| Pho/Asian | $12-18 | Pho Saigon, Madam Mam's |

### Happy Hour Deals
- **Best hours**: 4-7pm typically
- **Common deals**: Half-price apps, $5-7 drinks
- **Research**: Check websites/Yelp for specifics
- **Best spots**: Rainey Street, South Lamar

### Value Moves
1. **Lunch specials** — Dinner menus at lunch prices
2. **Food trucks** — Chef quality, trailer prices
3. **Counter service** — Skip service charge
4. **BYOB** — Some trailers/parks allow
5. **Meal prep** — HEB is excellent

---

## Payment

### What's Accepted
- **Credit cards** — Almost everywhere
- **Cash** — Some food trucks prefer
- **Apple Pay/tap** — Growing
- **Venmo** — Some trucks

### Cash-Only Spots (Rare but Exist)
- Some food trucks
- Some old-school taquerias
- Always check before ordering

---

## Allergies & Cross-Contamination

### High-Risk Cuisines for Allergies
| Allergy | Watch Out For |
|---------|---------------|
| Peanut | Thai, Chinese, Vietnamese |
| Tree nut | Desserts, salads |
| Shellfish | Seafood restaurants, fried items |
| Dairy | Mexican (queso), Italian |
| Gluten | Fried foods, sauces, beer |

### Communication Tips
- Tell server AND manager
- Ask about shared fryers
- Ask about sauce ingredients
- Don't assume menu accuracy

---

## Weather Considerations

### Summer (Jun-Sep)
- **Avoid outdoor seating** — 100°F+
- **AC essential** — Some patios misted
- **Hydrate** — Drink water, not just alcohol
- **Early/late** — Eat before noon or after 8pm

### Patio Season
- **Best**: March-May, October-November
- **Great patios**: Guero's, Rainey Street bars, Hotel San Jose

### Rain
- **Flash floods** — Roads can flood suddenly
- **Many patios covered** — Check ahead
- **Traffic worse** — Plan extra time

---

## For Families

### Kid-Friendly Spots
| Restaurant | Notes |
|------------|-------|
| Kerbey Lane | Pancakes, crayons |
| P. Terry's | Fast, easy |
| Rudy's | BBQ, fast service |
| Amy's Ice Cream | Always a hit |
| Pinthouse Pizza | Good for parents too |

### Family Meal Strategy
- Earlier is better (5:30-6pm)
- Counter service less stressful
- Food trucks = kids can run around
- Weekend brunch can be chaotic

---

## Restaurant Week

### Austin Restaurant Weeks
- **When**: Typically spring and fall
- **What**: Prix-fixe menus at discounts
- **Value**: Great way to try upscale spots
- **Book**: Reservations fill fast
- **Check**: austinrestaurantweeks.com

---

## Food Delivery

### Services Available
| Service | Coverage |
|---------|----------|
| DoorDash | Best coverage |
| Uber Eats | Good |
| Grubhub | Decent |
| Favor | Texas-based, good |
| Postmates | Limited now |

### Delivery Tips
- Fees add up fast ($5-10+ per order)
- Tip well (drivers depend on it)
- Popular times = longer waits
- BBQ doesn't travel well (eat fresh)

---

## Grocery & Self-Catering

### Grocery Stores
| Store | Notes |
|-------|-------|
| HEB | Texas institution, excellent |
| Whole Foods | Austin-born, headquarters here |
| Central Market | Upscale HEB |
| Trader Joe's | Limited locations |
| Costco | Multiple locations |

### HEB Tips
- **Best prepared foods** — Ready-to-eat excellent
- **Texas products** — Good local selection
- **Bakery** — Fresh, good value
- **Produce** — Quality varies by location

### Farmers Markets
| Market | When | Where |
|--------|------|-------|
| SFC Downtown | Saturday AM | Republic Square |
| SFC Mueller | Sunday AM | Mueller |
| Hope | Sunday AM | Plaza Saltillo |
| Barton Creek | Saturday AM | Barton Creek Mall |

### food-trucks.md

# Food Trucks & Trailers — Austin

## Why Austin's Food Truck Scene Matters

Austin pioneered the upscale food trailer movement. What started as taco trucks became Michelin-level operations. Some of Austin's best food comes from trailers.

### The Evolution
- **Pre-2008**: Taco trucks for construction workers
- **2008-2012**: East Austin trailers explode, hipster food emerges
- **2012-2015**: National recognition, chefs choose trailers over brick-and-mortar
- **2015-2020**: Some graduate to restaurants, new generation arrives
- **2020-present**: Post-pandemic boom, trailer parks everywhere

---

## How It Works

### Trailer Parks (Food Truck Courts)
- Multiple trailers in one location
- Shared seating, often covered
- BYOB common
- Hours vary by truck

### Standalone Trailers
- Single truck, often on private property
- Check hours before going
- Instagram/social media for updates

### Finding Trucks
- **Instagram** — Most trucks post daily
- **Yelp** — Search "food trucks Austin"
- **Drive by** — Clusters visible on major streets

---

## Must-Try Trucks

### Tier 1: Don't Miss

#### Veracruz All Natural
- **Type**: Breakfast tacos, Mexican
- **Must order**: Migas taco
- **Why**: Best breakfast tacos in Austin
- **Status**: Now has brick-and-mortar too
- **Multiple locations**

#### Arlo's
- **Type**: Vegan comfort food
- **Must order**: Bac'n Cheeze Burger
- **Why**: Converts meat-eaters
- **Location**: Multiple (East Austin original)

#### Micklethwait Craft Meats
- **Type**: BBQ
- **Must order**: Brisket, jalapeno cheese sausage
- **Why**: Top-tier BBQ from a trailer
- **Location**: East Austin

#### LeRoy and Lewis
- **Type**: New-school BBQ
- **Must order**: Beef cheek, burnt ends
- **Why**: Creative takes on Texas BBQ
- **Location**: Various pop-ups

### Tier 2: Excellent

#### Valentina's Tex Mex BBQ
- **Type**: BBQ + Tex-Mex fusion
- **Must order**: Brisket breakfast taco
- **Why**: Best of both worlds
- **Location**: South Austin (worth the drive)

#### Ramen Tatsu-ya (Trailer)
- **Type**: Japanese ramen
- **Note**: Now has restaurants, trailer still operates
- **Must order**: Tonkotsu

#### Spicy Boys
- **Type**: Fried chicken, hot chicken
- **Must order**: Hot chicken sandwich
- **Location**: Multiple

#### Cuantos Tacos
- **Type**: Street tacos
- **Must order**: Al pastor
- **Location**: East Austin

### Tier 3: Great Options

- **Patrizi's** — Fresh pasta from a trailer
- **Pueblo Viejo** — Traditional Mexican
- **Churro Co** — Dessert specialist
- **Bomb Tacos** — Late night favorite
- **The Peached Tortilla** — Asian-Southern fusion

---

## Best Trailer Parks

### Radio Coffee & Beer (South Austin)
- **Location**: Manchaca Road
- **Vibe**: Coffee, beer, and food trucks
- **Trucks**: Rotating selection
- **Why go**: Great outdoor space, local feel
- **BYOB**: No (beer on-site)

### The Picnic (Barton Springs)
- **Location**: Near Barton Springs
- **Trucks**: Curated selection
- **Why go**: Post-swimming food
- **Seating**: Good outdoor area

### Meanwhile Brewing (Southeast)
- **Location**: Near airport
- **Vibe**: Brewery with food trucks
- **Why go**: Beer + food combination
- **Trucks**: Rotating

### The Yard (Domain Area)
- **Location**: North Austin
- **Vibe**: Suburban food truck park
- **Trucks**: Multiple options
- **Seating**: Covered

### East Austin General (East Side)
- **Location**: E Cesar Chavez
- **Vibe**: Container bar + trailers
- **Why go**: East Austin scene
- **Trucks**: Varies

---

## By Cuisine

### Mexican / Tacos
- Veracruz All Natural
- Cuantos Tacos
- Pueblo Viejo
- Rosita's Al Pastor

### BBQ
- Micklethwait
- LeRoy and Lewis
- Valentina's
- Distant Relatives (newcomer)

### Asian
- Ramen Tatsu-ya (trailer locations)
- Thai Kun
- Peached Tortilla
- Soy Pinoy (Filipino)

### American / Comfort
- Spicy Boys (chicken)
- Arlo's (vegan)
- Better Half (breakfast)
- Via 313 (Detroit pizza)

### Dessert
- Churro Co
- Amy's Ice Cream (trailer locations)
- Gourdough's (donuts)

---

## Food Truck Etiquette

### Ordering
- Check menu before reaching window
- Have payment ready (many cash-only)
- Some use Square/order apps
- Tipping: 15-20%

### Seating
- Often limited, be prepared to stand
- Shared picnic tables
- BYOB at many locations
- Clean up after yourself

### Hours
- Check Instagram/social before going
- Many close early (2-3pm lunch trucks)
- Weather can cancel service
- Weekday vs weekend hours differ

---

## Finding Open Trucks

### Best Resources
1. **Instagram** — Follow trucks you like
2. **Yelp** — "Open Now" filter
3. **Google Maps** — Shows hours (not always accurate)
4. **Austin Food Truck Map** (austinfoodcarts.com)

### Reliability Tips
- Popular trucks are more reliable
- Lunch trucks: 11am-2pm most common
- Dinner trucks: 5pm-9pm
- Late night: Limited options (Bomb Tacos)
- Call/check socials if driving far

---

## Clusters by Area

### East Austin (Most Dense)
- E 6th Street area
- E Cesar Chavez
- Best variety and quality

### South First Street
- Multiple parks and standalone
- Good for South Austin

### South Lamar
- Scattered options
- Near entertainment

### North Austin
- The Yard
- Domain area
- Less concentrated

### Downtown
- Limited due to regulations
- Some pop-ups

---

## Budget

| Meal Type | Price Range |
|-----------|-------------|
| Tacos (2-3) | $8-12 |
| Sandwich/Main | $12-16 |
| BBQ plate | $18-25 |
| Sides | $4-6 |
| Dessert | $5-8 |

**Average meal**: $12-18 per person

---

## Trucks That Became Restaurants

Some Austin favorites started as trucks:
- **Uchi** — Started pop-ups
- **Ramen Tatsu-ya** — Trailer first
- **Torchy's Tacos** — Trailer origin
- **East Side King** — Still operates trucks
- **Via 313** — Pizza from a truck

This progression is common — successful trucks get brick-and-mortar but often keep trailer locations.

### healthcare.md

# Healthcare & Insurance — Austin

## Healthcare Reality

Texas has no state health exchange, limited Medicaid expansion, and high uninsured rates. Healthcare is primarily employer-based or private market.

**Key point:** Having good insurance matters significantly in Texas.

---

## Insurance Options

### Employer-Sponsored (Best Option)
- Most tech companies offer good plans
- Often PPO with broad network
- Employer pays 70-100% of premium
- This is the ideal scenario

### Healthcare.gov Marketplace
- Federal exchange (Texas doesn't run its own)
- Open enrollment: Nov 1 - Jan 15
- Special enrollment with qualifying events
- Subsidies available based on income

### Individual Plans (Outside Marketplace)
- Direct from insurers
- No subsidies
- May have better networks
- Compare carefully

### Health Sharing Ministries
- Not insurance (religious-based sharing)
- Lower monthly costs
- Limited coverage
- Doesn't satisfy ACA requirements (penalty removed anyway)

---

## Major Health Systems

### Seton / Ascension
- Largest system in Austin
- Dell Seton Medical Center (Level 1 trauma)
- Multiple hospitals and clinics
- Dell Medical School partnership

### St. David's
- Comprehensive network
- Multiple hospitals
- ER and specialty care
- Good suburban coverage

### Baylor Scott & White
- Growing Austin presence
- Regional healthcare system
- Good specialist access

### Austin Regional Clinic (ARC)
- Large physician group
- Primary care and specialists
- Many locations
- Accepts most insurance

---

## Finding Care

### Primary Care
- Essential for ongoing health
- ARC has many providers
- Seton/Ascension network
- St. David's network
- Independent practices

### Specialists
- Available through health systems
- Referral often needed (HMO)
- Wait times vary
- Dell Medical School specialists

### Urgent Care
- Multiple options throughout city
- $100-300 without insurance
- Faster than ER for non-emergencies
- Many open evenings/weekends

### Emergency
- Dell Seton (Level 1 trauma)
- St. David's locations
- Call 911 for emergencies
- ER is expensive without insurance

---

## Cost Expectations

### With Good Insurance
| Service | Typical Cost |
|---------|--------------|
| Primary care visit | $20-50 copay |
| Specialist visit | $30-75 copay |
| Urgent care | $50-100 copay |
| ER visit | $200-500 copay |
| Generic prescriptions | $5-30 |

### Without Insurance
| Service | Typical Cost |
|---------|--------------|
| Primary care visit | $100-250 |
| Specialist visit | $200-500 |
| Urgent care | $150-300 |
| ER visit | $500-3,000+ |
| Lab work | $50-500 |

### Monthly Premiums (Marketplace)
| Plan Type | Individual | Family |
|-----------|------------|--------|
| Bronze | $200-350 | $600-1,000 |
| Silver | $300-500 | $900-1,400 |
| Gold | $400-600 | $1,200-1,800 |

*Subsidies reduce these significantly for qualifying incomes*

---

## Mental Health

### Availability
- Growing but not sufficient
- Telehealth expanding access
- Insurance coverage varies
- Long wait times for psychiatrists

### Resources
| Resource | Type |
|----------|------|
| Integral Care | Public mental health |
| NAMI Austin | Support and advocacy |
| Austin Anxiety and Behavioral Health | Private practice |
| Telehealth (BetterHelp, etc.) | Remote therapy |

### Crisis
- 911 for emergencies
- 988 Suicide & Crisis Lifeline
- Integral Care crisis line: 512-472-4357

---

## Dental & Vision

### Dental Insurance
- Usually separate from medical
- Employer may offer
- Marketplace doesn't include
- Many pay out-of-pocket

### Dental Costs (Without Insurance)
| Service | Cost |
|---------|------|
| Cleaning | $100-200 |
| Filling | $150-300 |
| Crown | $800-1,500 |
| Root canal | $700-1,200 |

### Vision
- Often separate coverage
- Annual exams: $100-200
- Glasses: $200-500
- Contacts: Varies

### Low-Cost Options
- Dental schools (UT Health San Antonio)
- Community health centers
- Sliding scale clinics

---

## For New Residents

### First Steps
1. Determine insurance status (employer, marketplace, etc.)
2. Find primary care doctor (use insurance directory)
3. Establish care (annual physical)
4. Know nearest urgent care and ER
5. Set up pharmacy (CVS, Walgreens, HEB)

### Transferring Records
- Request from previous providers
- HIPAA allows access
- Many systems accept electronic transfer
- Keep copies of important records

---

## Special Populations

### Families
- Pediatricians available through all systems
- Dell Children's Hospital for serious issues
- CHIP for children's coverage
- WIC for qualifying families

### Pregnancy
- OB/GYN networks strong
- Hospital choice matters
- Insurance coverage varies widely
- Doulas and midwives available

### Seniors
- Medicare applies as usual
- Supplement plans available
- Medicare Advantage options
- Seton and St. David's both serve

### Veterans
- VA Austin Outpatient Clinic
- VA hospital in San Antonio (1 hour)
- Community Care for closer options

---

## Pharmacies

### Major Chains
- CVS
- Walgreens
- HEB Pharmacy (local, often cheaper)
- Walmart
- Costco (membership not required for pharmacy)

### Specialty
- For complex medications
- Insurance may require specific pharmacy
- Mail order options

### Savings Tips
- GoodRx for price comparison
- Generic when available
- Ask about cash price (sometimes cheaper)
- 90-day supplies often discounted
- HEB often has good prices

---

## Texas Healthcare Context

### No Medicaid Expansion
- Texas didn't expand Medicaid under ACA
- Gap population exists (too much for Medicaid, too poor for subsidies)
- This is a significant coverage gap

### Uninsured Rate
- Texas has highest uninsured rate in US (~17%)
- Many working people lack coverage
- Charity care available but limited

### Political Landscape
- Healthcare is state political issue
- Changes possible depending on leadership
- Federal policy affects options

---

## Resources

### Finding Providers
- Insurance company directories
- Zocdoc
- Healthgrades
- Yelp (for reviews)

### Financial Assistance
- Hospital charity care programs
- Community health centers (sliding scale)
- Federally Qualified Health Centers
- Prescription assistance programs

### Information
- Healthcare.gov
- Texas Health and Human Services
- Austin Public Health Department

### local.md

# Local Services — Austin

## Setting Up Life in Austin

### First Week Checklist
- [ ] Driver's license or state ID
- [ ] Vehicle registration (if applicable)
- [ ] Utilities setup
- [ ] Internet service
- [ ] Bank account (if switching)
- [ ] Voter registration

---

## Driver's License & ID

### Texas DPS (Department of Public Safety)

**What you need:**
- Current out-of-state license (if applicable)
- Proof of identity (passport, birth certificate)
- Proof of Social Security number
- 2 proofs of Texas residency (utility bill, lease, etc.)
- Texas vehicle registration or out-of-state registration

**Timeline:**
- Must get Texas license within 90 days of establishing residency
- Appointments recommended (walk-ins have long waits)
- Schedule at texas.gov/driver

**Offices:**
- Multiple locations around Austin
- North Lamar is busiest
- Pflugerville often has shorter waits

**Cost:**
- License: $33 (6-year)
- ID: $16

**Tips:**
- Make appointment online (weeks out)
- Bring extra documentation
- Arrive early
- Download DL app for digital license

---

## Vehicle Registration

### If Bringing a Car to Texas

**Within 30 days, you need:**
1. Texas vehicle inspection
2. Title transfer
3. Registration

**Steps:**
1. Get Texas car insurance first
2. Get vehicle inspected (any certified station, ~$25)
3. Visit county tax office with:
   - Current title
   - Proof of insurance
   - Inspection report
   - Payment

**Cost:**
- Registration: ~$75/year
- Title transfer: ~$33
- Inspection: ~$25/year

**Travis County Tax Office:**
- Multiple locations
- Appointments available
- Bring all documentation

### Vehicle Inspection
- Required annually
- Any certified inspection station
- Tests: Emissions, safety
- ~$25.50
- Fix failures and re-inspect

---

## Utilities

### Electricity
**Austin Energy** (city-owned, no choice)
- Setup: austinenergy.com or 311
- Deposit: May be required
- Average bill: $100-200/month (higher summer)
- Renewable options available
- Time-of-use rates available

### Gas
**Texas Gas Service**
- Setup: texasgasservice.com
- Most homes use for heating/cooking
- Average: $30-60/month

### Water
**Austin Water**
- Setup: austintexas.gov/water
- Bundled with trash in most cases
- Average: $50-100/month

### Trash & Recycling
- City of Austin handles
- Curbside pickup
- Recycling included
- Composting available
- Large item pickup scheduled

### All-in-One
- Total utilities: $200-400/month typically
- Summer higher (AC)
- Winter lower

---

## Internet

### Providers
| Provider | Type | Speed | Price |
|----------|------|-------|-------|
| AT&T Fiber | Fiber | Up to 5 Gbps | $55-180/mo |
| Google Fiber | Fiber | 1-2 Gbps | $70-100/mo |
| Spectrum | Cable | Up to 1 Gbps | $50-110/mo |
| Grande | Fiber/Cable | Up to 1 Gbps | $45-80/mo |

### Coverage Notes
- Google Fiber limited to certain areas
- AT&T Fiber expanding
- Check address-specific availability
- Fiber preferred over cable

### Setup Tips
- Check availability before signing lease
- Self-install often available
- Schedule install during move-in week
- Negotiate rates (especially renewal)

---

## Banking

### Major Banks Present
- Chase
- Bank of America
- Wells Fargo
- USAA (if eligible)
- Frost Bank (Texas-based)

### Local/Regional
- Amplify Credit Union
- University Federal Credit Union
- Austin Telco FCU

### Recommendations
- Credit unions often better rates
- USAA excellent if military-connected
- Chase/BoA most ATMs
- Consider keeping existing bank + local option

---

## Postal Services

### USPS
- Standard mail delivery
- Change of address: usps.com
- Post office locations throughout

### Package Delivery
- UPS, FedEx, DHL all serve Austin
- Amazon lockers widely available
- Package theft common in apartments
- Consider delivery alternatives

### P.O. Boxes
- Available at most post offices
- Useful for secure delivery
- $20-200/year depending on size

---

## Healthcare Setup

### Finding a Doctor
- Insurance network matters
- Seton/Ascension network large
- St. David's network large
- Dell Medical School (UT) growing

### Insurance Options
- Employer-provided (best option)
- Healthcare.gov marketplace
- No state exchange (use federal)
- Open enrollment: Nov-Dec

### Urgent Care
- Multiple locations citywide
- $100-300 without insurance
- Good for non-emergencies
- Faster than ER

### Dental
- Not usually covered by medical insurance
- Separate dental plans available
- Many providers accept cash/credit

### Mental Health
- Growing availability
- Telehealth options
- Community resources available
- Integral Care (public)

---

## Voter Registration

### How to Register
- Online: votetexas.gov
- In person: County clerk, DPS offices
- By mail: Download and mail form

### Requirements
- US citizen
- Texas resident
- 18 by election day
- Not convicted of a felony (or completed sentence)

### Timeline
- Register 30 days before election
- Check registration at votetravis.com

### Voting
- In-person (Election Day or early voting)
- Vote-by-mail limited (65+, disability, etc.)
- Photo ID required

---

## Pets

### Dog Registration
- Required in Austin
- Online: austintexas.gov
- Rabies vaccination required
- $15-35/year

### Veterinarians
- Many options throughout city
- Emergency: Austin Vet Emergency
- Low-cost: Emancipet

### Dog Parks
- Many off-leash parks
- Auditorium Shores
- Zilker Park (areas)
- Red Bud Isle

### Pet-Friendly Culture
- Very dog-friendly city
- Many patios allow dogs
- Apartment pet policies vary
- Pet deposits: $200-500 common

---

## Libraries

### Austin Public Library
- 20+ branches
- Free library card for residents
- Digital resources (ebooks, audiobooks)
- Central Library downtown is stunning
- Events, classes, resources

### Services
- Free WiFi
- Computer access
- 3D printing
- Language learning
- Job search resources

---

## Community Resources

### 311
- Non-emergency city services
- Report issues (potholes, code violations)
- Utility questions
- General city information

### Recreation Centers
- PARD (Parks and Recreation)
- Swimming pools
- Sports leagues
- Classes and programs
- Affordable options

### Community Centers
- Various neighborhoods
- Events, classes, resources
- Meeting spaces

---

## Things That Might Surprise You

### What's Different in Texas
- No state income tax (but property taxes high)
- Liquor stores closed Sundays (before noon)
- Can't buy car from dealer on Sunday
- Beer/wine at grocery, liquor at liquor stores only
- Right turn on red (unless signed otherwise)
- Guns are common and legal
- Winters are mild (but summers brutal)
- Everything is big (portions, roads, distances)
- "Y'all" is standard vocabulary
- Tex-Mex is a religion
- High school football is serious business

### memory-template.md

# Memory Template — Austin

Create `~/.austin/memory.md` with this structure:

```markdown
# Austin Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending | done | declined

## Context
<!-- What you know about their Austin situation -->
<!-- Role: visitor, relocator, resident, tech worker, etc. -->
<!-- Timeline: when visiting, when moving, how long there -->
<!-- Budget: housing range, lifestyle expectations -->

## Neighborhoods
<!-- Areas they're interested in or considering -->
<!-- Commute requirements if any -->

## Notes
<!-- Preferences learned from conversations -->
<!-- Things to remember for future interactions -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning | Gather context opportunistically |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Don't ask, work with what you have |
| `never_ask` | User said stop | Never ask for more context |

## Key Principles

- **No config keys visible** — use natural language
- **Learn from behavior** — observe and confirm, don't interrogate
- **Most stay `ongoing`** — always learning, that's fine
- Update `last` on each use

### music-festivals.md

# Festivals & Events — Austin

## Austin City Limits Music Festival (ACL)

### Overview
- **What**: Premier outdoor music festival
- **When**: Two weekends in October
- **Where**: Zilker Park
- **Capacity**: ~75,000 per day
- **Acts**: 130+ across 8 stages

### Tickets
| Type | Price | Notes |
|------|-------|-------|
| 1-Day GA | $150-175 | Friday/Saturday/Sunday |
| 3-Day GA | $300-350 | One weekend |
| 3-Day GA+ | $600+ | Better amenities |
| VIP | $1,500+ | Premium access |
| Platinum | $5,000+ | Artist access |

### Selling Out
- GA sells out within days/weeks
- Resale market active (high prices)
- Sign up for presale notification

### What to Know
- **Heat**: October can still be hot (80F+)
- **Dust**: Zilker becomes dust bowl
- **Water**: Bring empty bottle, fill inside
- **Food**: Good food vendors, long lines
- **Lockers**: Rent one, saves walking
- **Entry**: Lines long at peak times

### Lineup Style
- Headliners: Major acts (Radiohead, Kendrick, etc.)
- Mix of genres
- Discovery stages for smaller acts
- Austin artists featured

### Local Impact
- Zilker area traffic nightmare
- Hotel prices spike
- Restaurants packed
- Great aftershows around town

---

## SXSW (South by Southwest)

See `music-sxsw.md` for complete guide.

**Quick facts:**
- Mid-March, 10+ days
- Music + Film + Interactive
- 2,000+ bands
- Transforms the city
- Badges expensive, free events available

---

## Other Music Festivals

### Levitation (Formerly Austin Psych Fest)
- **When**: Spring (April/May)
- **Genre**: Psychedelic rock, experimental
- **Vibe**: Dedicated fans, niche but excellent
- **Size**: Smaller, intimate

### Austin Reggae Festival
- **When**: April (Easter weekend)
- **Where**: Auditorium Shores
- **Vibe**: Laid-back, family-friendly
- **Cost**: Donation-based (suggests $10-20)

### Blues on the Green
- **When**: Summer evenings (June-August)
- **Where**: Zilker Park
- **Vibe**: Free concert series
- **Cost**: Free!
- **What to bring**: Blanket, cooler, friends

### Eeyore's Birthday Party
- **When**: April
- **Where**: Pease Park
- **Vibe**: Drum circles, costumes, hippie Austin
- **Cost**: Free (donations welcome)
- **What it is**: Weird Austin tradition since 1963

### Hot Luck
- **When**: May
- **What**: Food + music festival
- **Focus**: BBQ, chefs, live music
- **Founded by**: Aaron Franklin (Franklin BBQ)
- **Vibe**: Foodie heaven

### Old Settler's Music Festival
- **When**: April
- **Where**: Tilmon (30 min from Austin)
- **Genre**: Americana, folk, bluegrass
- **Camping**: Yes
- **Vibe**: Intimate, music-focused

---

## Non-Music Festivals & Events

### Formula 1 US Grand Prix
- **When**: October
- **Where**: Circuit of the Americas (COTA)
- **What**: F1 racing + concerts
- **Cost**: $200-2,000+
- **Impact**: Biggest hotel price spike of year
- **Concerts**: Major acts (Taylor Swift, Ed Sheeran have played)

### Austin Film Festival
- **When**: October
- **Focus**: Screenwriting and film
- **Events**: Screenings, panels, parties
- **Industry**: Screenwriters gather here

### Fantastic Fest
- **When**: September
- **What**: Genre film festival
- **Focus**: Horror, sci-fi, action, weird
- **Where**: Alamo Drafthouse
- **Vibe**: Cult film heaven

### Fun Fun Fun Fest (RIP, but spirit lives)
- Was punk/indie alternative to ACL
- Ended 2015
- Spirit continued in various events
- That energy still exists in Red River District

---

## Seasonal Events

### Trail of Lights
- **When**: December
- **Where**: Zilker Park
- **What**: Holiday light display
- **Cost**: $3-5 (free nights available)
- **Vibe**: Austin holiday tradition

### Austin Pride
- **When**: August
- **Where**: Downtown
- **Events**: Parade, parties, events
- **Vibe**: Celebration, community

### Pecan Street Festival
- **When**: Spring and Fall
- **Where**: 6th Street
- **What**: Arts and crafts, food, music
- **Cost**: Free
- **Vibe**: Family-friendly street fair

### Keep Austin Weird Festival & 5K
- **When**: June
- **What**: Celebrates Austin's weirdness
- **Events**: 5K, music, vendors

### Bat Fest
- **When**: August
- **Where**: Congress Avenue Bridge
- **What**: Celebrates the bats
- **Music**: Live bands
- **Cost**: Free

---

## Monthly Events

### First Thursdays (SoCo)
- **What**: South Congress merchants stay open late
- **Vibe**: Street fair atmosphere
- **Cost**: Free
- **When**: First Thursday of each month

### East Austin Studio Tour
- **When**: November (two weekends)
- **What**: Artists open studios
- **Cost**: Free
- **Vibe**: See where Austin art happens

### Gallery openings
- **When**: Various, often Thursday evenings
- **Where**: East Austin galleries
- **Cost**: Free (sometimes drinks)

---

## Planning Around Festivals

### When Hotels Spike
| Event | Price Impact |
|-------|--------------|
| F1 (October) | 3-4x normal |
| SXSW (March) | 3-4x normal |
| ACL Weekends (October) | 2-3x normal |
| UT Football home games | 1.5-2x normal |

### When to Avoid
- **Mid-March**: SXSW chaos
- **ACL weekends**: Zilker area impossible
- **F1 weekend**: Southeast Austin packed
- **UT home games**: Saturday traffic

### When to Embrace
- **If attending**: Obviously go
- **If not**: Check for free spillover events
- **Locals**: Can enjoy peripheral benefits

---

## Festival Survival Kit

### Essential Gear
- **Sunscreen**: Texas sun is brutal
- **Hat**: Shade is valuable
- **Comfortable shoes**: You'll walk miles
- **Portable charger**: Phone will die
- **Earplugs**: Protect your hearing
- **Cash**: Some vendors cash-only
- **Empty water bottle**: Fill inside gates

### Festival Etiquette
- Don't push to front during set (arrive early instead)
- Watch where you step (people sitting)
- Be friendly to neighbors
- Clean up your trash
- Respect people's space and boundaries

### music-live.md

# Live Music Scene — Austin

## "Live Music Capital of the World"

Austin claims this title seriously. More live music venues per capita than any US city. Music is identity here.

### The Reality
- **250+ live music venues**
- **Free music most nights** — Many bars, no cover
- **Genre diversity** — Country, rock, blues, electronic, everything
- **Accessible** — You can see great music for cheap/free
- **Integration** — Music is everywhere, not just music venues

---

## How Live Music Works in Austin

### Free vs Paid Shows
| Type | Where | Cost |
|------|-------|------|
| Bar bands | 6th Street, East Side | Free (drink minimum) |
| Restaurant music | Guero's, many patios | Free |
| Smaller venues | Continental Club, C-Boy's | $0-15 |
| Mid-size venues | Stubbs, Mohawk | $20-50 |
| Large venues | ACL Live, Germania | $50-150+ |
| Arenas | Moody Center | $50-300+ |

### Finding Shows
- **Do512.com** — Best event calendar
- **Austin Chronicle** — Weekly picks
- **Showlist Austin** — Comprehensive listings
- **Instagram** — Follow venues
- **Walking around** — Especially 6th Street

---

## Venues by Genre

### Country / Honky Tonk

#### White Horse
- **Location**: East Austin
- **Vibe**: Two-stepping, real honky tonk
- **Cover**: Usually free or $5-10
- **Best nights**: Thursday-Saturday
- **What to expect**: Dancing, boots, beer

#### Broken Spoke
- **Location**: South Lamar
- **Vibe**: Historic (1964), authentic Texas
- **Cover**: $5-15
- **What to expect**: Old-school Texas dance hall
- **Celebrity**: Willie Nelson has played here

#### Sagebrush
- **Location**: East Austin
- **Vibe**: Dive bar, real country
- **Cover**: Usually free
- **What to expect**: No-frills, great music

#### Donn's Depot
- **Location**: West Austin
- **Vibe**: Train car, piano bar
- **Cover**: Free usually
- **What to expect**: Quirky, historic

---

### Rock / Indie

#### Mohawk
- **Location**: Red River District
- **Vibe**: Indoor/outdoor, mid-size
- **Cover**: $10-30
- **Capacity**: ~1,200
- **Best for**: Indie rock, punk

#### Stubb's Bar-B-Q
- **Location**: Red River District
- **Vibe**: BBQ restaurant + outdoor amphitheater
- **Cover**: $20-60
- **Capacity**: ~2,500
- **Best for**: National touring acts

#### Hotel Vegas
- **Location**: East Austin
- **Vibe**: Dive bar feel, serious music
- **Cover**: $5-15
- **Best for**: Local bands, garage rock

#### Parish
- **Location**: Downtown (6th Street)
- **Vibe**: Intimate balcony venue
- **Cover**: $10-25
- **Best for**: Indie, electronic, DJ sets

---

### Blues / Soul

#### Antone's
- **Location**: Downtown
- **Vibe**: Historic blues club (1975)
- **Cover**: $15-50
- **History**: Stevie Ray Vaughan played here
- **Best for**: Blues legends, local heroes

#### C-Boy's Heart & Soul
- **Location**: South Congress
- **Vibe**: Small, sweaty, authentic
- **Cover**: $5-15 (often free early)
- **Best for**: Blues, soul, R&B

---

### Singer-Songwriter

#### Saxon Pub
- **Location**: South Lamar
- **Vibe**: Listening room, respect the music
- **Cover**: $5-15
- **Best for**: Texas songwriters, country
- **Etiquette**: Don't talk during songs

#### Cactus Cafe
- **Location**: UT Campus
- **Vibe**: Intimate, historic
- **Cover**: $10-25
- **Capacity**: ~150
- **Best for**: Folk, acoustic

#### Cheatham Street Warehouse
- **Location**: San Marcos (30 min)
- **Vibe**: Historic songwriter venue
- **History**: George Strait discovered here

---

### Jazz

#### Elephant Room
- **Location**: Downtown
- **Vibe**: Basement jazz club
- **Cover**: $5-15
- **Schedule**: Jazz nightly
- **Best for**: Traditional jazz

#### Parker Jazz Club
- **Location**: Downtown
- **Vibe**: Modern jazz lounge
- **Cover**: $10-25
- **Best for**: Contemporary jazz

---

### Electronic / DJ

#### Kingdom
- **Location**: Downtown
- **Vibe**: Proper nightclub
- **Cover**: $10-30
- **Hours**: Late (until 4am sometimes)
- **Best for**: Electronic, house, techno

#### Lanai
- **Location**: Rainey Street
- **Vibe**: Outdoor rooftop
- **Cover**: $0-20
- **Best for**: Lounge vibes, sunset sets

---

## The Districts

### Red River Cultural District
- **What**: Block of historic music venues
- **Venues**: Mohawk, Stubb's, Cheer Up Charlie's, Elysium
- **Vibe**: Rock, punk, alternative, LGBTQ+ friendly
- **Best nights**: Thursday-Saturday
- **Threat**: Development pressure, venues fighting to stay

### 6th Street (Dirty 6th)
- **What**: Party strip, bars with bands
- **Vibe**: Young, loud, college-ish
- **Best for**: Walk around, pop into whatever sounds good
- **Cover**: Usually free, drink minimum
- **Warning**: Can get rowdy late night

### East 6th Street
- **What**: Hipper alternative to Dirty 6th
- **Venues**: Hotel Vegas, Volstead, Whisler's
- **Vibe**: Less chaotic, better music
- **Best for**: Craft cocktails + music

### South Congress
- **What**: Restaurant/bar music
- **Venues**: Continental Club, C-Boy's
- **Vibe**: More relaxed, older crowd
- **Best for**: Quality without chaos

---

## Major Venues

### ACL Live at The Moody Theater
- **Location**: Downtown (2nd Street)
- **Capacity**: ~2,750
- **What**: Home of Austin City Limits TV show
- **Acts**: Major touring artists
- **Tickets**: $40-150+
- **Experience**: Great sound, intimate for size

### Moody Center
- **Location**: UT campus
- **Capacity**: ~15,000
- **What**: New (2022) arena
- **Acts**: Arena tours, major artists
- **Tickets**: $50-300+
- **Note**: Replaced Frank Erwin Center

### Germania Insurance Amphitheater
- **Location**: Southeast (COTA area)
- **Capacity**: ~14,000
- **What**: Outdoor amphitheater
- **Acts**: Summer tours
- **Tickets**: $30-150

### Bass Concert Hall
- **Location**: UT campus
- **What**: Classical, Broadway, major acts
- **Capacity**: ~3,000

---

## Austin City Limits (TV Show)

### What It Is
- Longest-running music TV show in history
- Tapes at ACL Live at The Moody Theater
- Free tickets available (lottery)

### How to Attend
1. Check acl-live.com for tapings
2. Enter lottery for tickets
3. Usually 2-3 per season
4. Free but competitive

### What to Expect
- Professional TV taping
- Multiple takes possible
- Standing room (dress comfortably)
- 2-3 hour experience
- Incredible sound quality

---

## Tips for Live Music

### Etiquette
- **Listening rooms** (Saxon Pub, Cactus Cafe): No talking during songs
- **Bars**: Background music expected
- **Tip the band**: Tip jars common for free shows
- **Buy merch**: Bands make money on merch, not Spotify

### Practical
- **Cash**: Some venues/tips prefer cash
- **Earplugs**: Venues are LOUD. Bring them.
- **Arrive early**: Good spots fill up
- **Stay hydrated**: Dancing + drinks = dehydration

### Cost Saving
- **Free shows**: Most bars, many restaurants
- **Early shows**: Often free/cheap before 10pm
- **Monday-Wednesday**: Less crowded, sometimes cheaper
- **Happy hours**: Some venues have music + deals

---

## Live Music by Night

### Best Nights
| Night | Scene |
|-------|-------|
| Monday | Quiet, local hangs |
| Tuesday | Some songwriter nights |
| Wednesday | Building energy |
| Thursday | Great night out |
| Friday | Peak activity |
| Saturday | Peak + tourists |
| Sunday | Recovery, gospel brunches |

### Weekly Residencies (Examples)
- Check venue websites for current residencies
- Locals often have weekly slots
- Great way to discover new favorites

---

## Supporting Austin Music

### The Challenge
- Live music venues under threat from development
- Musicians face high costs of living
- Streaming pays almost nothing

### How to Help
- Go to shows (obvious but crucial)
- Tip bands at free shows
- Buy merch
- Tell friends about local bands
- Support Save Our Stages/NIVA efforts

### music-sxsw.md

# SXSW Guide — Austin

## What Is SXSW

**South by Southwest** is Austin's mega-festival spanning music, film, and interactive (tech). It's transformed from indie music festival to global tech/culture event.

### The Three Pillars
| Track | Focus | When |
|-------|-------|------|
| Interactive | Tech, startups, future | First 4-5 days |
| Film | Independent cinema | Middle section |
| Music | Live music showcase | Final 4-5 days |

### Dates
- **When**: Mid-March (usually 10+ days)
- **2026**: Check sxsw.com for exact dates

---

## The SXSW Experience

### For Attendees
- **Badges**: $800-2,000+ depending on access
- **Wristbands**: Music-only, ~$200-300
- **Scale**: 400,000+ attendees
- **Feel**: Overwhelming, exciting, exhausting

### For Locals
- **Pros**: World-class acts, industry energy, free events
- **Cons**: Traffic, crowds, downtown becomes chaos
- **Strategy**: Embrace it or escape to Hill Country

---

## Badge Types

### Platinum Badge ($1,700+)
- All access: Interactive, Film, Music
- Priority entry to everything
- Networking events
- Best for: Industry professionals, investors

### Interactive Badge ($1,200+)
- Tech conference access
- Keynotes, panels, exhibitions
- Some music access
- Best for: Tech workers, entrepreneurs

### Music Badge ($800+)
- Official showcase access
- Industry events
- Film screenings
- Best for: Music industry, serious music fans

### Music Wristband ($200-300)
- Showcase entry (capacity permitting)
- No conference access
- Best for: Music fans on budget

### Film Badge ($1,000+)
- Film screenings (priority)
- Industry events
- Some music access
- Best for: Filmmakers, cinema lovers

---

## Without a Badge

### Free Options
- **Day parties**: Many free (RSVP required)
- **6th Street**: Unofficial shows everywhere
- **East Side**: Spillover shows
- **Brand activations**: Free entry, sometimes famous acts

### RSVP Culture
- Most free events require RSVP
- Use Do512.com, SXSW website
- RSVP early (weeks ahead)
- Some require "badge verification" but many don't

### Cost-Effective Strategy
1. RSVP to free day parties (start 2-3 weeks ahead)
2. Wander 6th Street at night
3. Check for unofficial showcases
4. Buy wristband only if you need guaranteed entry

---

## Music Showcases

### Official Showcases
- Badge/wristband required
- Hundreds of venues
- 2,000+ bands
- International acts
- Capacity-limited (arrive early)

### Day Parties
- Often free with RSVP
- Sponsored by brands, labels, publications
- Can see major acts for free
- Lines can be long

### Unofficial Shows
- Bars, restaurants, pop-ups
- No SXSW credential needed
- Often great discoveries
- Check Showlist Austin for listings

---

## Interactive Conference

### What It's Become
- Tech industry gathering
- Startup launches
- Keynotes from major figures
- Networking central

### Notable Past Speakers
- Elon Musk, Obama, Bernie Sanders
- Tech CEOs, culture figures
- Announcement platform for new products

### Best For
- Founders seeking investors
- Tech workers networking
- Anyone wanting pulse on trends

### Schedule
- Sessions 9am-6pm
- Trade show/exhibitions
- Evening events and parties
- Networking is 24/7

---

## Survival Guide

### Essentials
| Item | Why |
|------|-----|
| Comfortable shoes | Walking 10+ miles/day |
| Portable charger | Phone will die |
| Sunscreen | March sun is real |
| Light jacket | Nights cooler |
| Earplugs | Protect your ears |
| Water bottle | Stay hydrated |

### Transportation
- **Walk**: Best for downtown core
- **Rideshare**: Surge pricing brutal, use sparingly
- **Scooter**: Good for short hops
- **Car**: Don't even try downtown
- **Bike**: If you know the routes

### Food Strategy
- Eat before peak hours (5pm-8pm chaos)
- Many parties have free food
- East Side less crowded than downtown
- Make reservations for sit-down meals

### Sleep
- You won't get enough
- Plan recovery days
- Downtown hotels = convenience + noise
- Airbnb further out = quieter but harder access

---

## Best SXSW Experiences

### For Music Fans
1. **Discover**: See bands you've never heard of
2. **Day parties**: Free, often great lineups
3. **Stubbs or Mohawk showcases**: Guaranteed quality
4. **Late night**: Unofficial shows go until 2-4am

### For Tech/Startup
1. **Keynotes**: Major industry figures
2. **Trade show floor**: Product demos
3. **Networking events**: Industry-specific
4. **Startup pitch competitions**: See what's coming

### For Film Buffs
1. **Premieres**: World premieres of major films
2. **Q&As**: Directors, actors available
3. **Documentary focus**: Strong programming
4. **Midnight movies**: Cult film culture

---

## Day-by-Day Strategy

### Day 1
- Badge pickup (lines!)
- Get bearings
- One or two sessions/shows
- Don't overcommit

### Days 2-5
- Settle into rhythm
- Morning: recovery, coffee
- Afternoon: sessions or day parties
- Evening: showcases
- Late night: unofficial shows

### Final Days
- Music peaks
- Fatigue sets in
- Pick priorities carefully
- Leave time for "stumble upon" discoveries

---

## What NOT to Do

1. **Try to see everything** — Impossible. Choose wisely.
2. **Drive downtown** — Nightmare. Don't.
3. **Skip meals** — You need fuel.
4. **Ignore unofficial events** — Some of the best stuff.
5. **Stay in downtown hotel expecting sleep** — It's LOUD.
6. **Forget to RSVP** — Best free events fill up.
7. **Wear uncomfortable shoes** — Rookie mistake.

---

## For Austin Locals

### Embrace It
- Take time off work if you can
- See bands you'd never otherwise catch
- Day drink with purpose
- Network if relevant to your work

### Escape It
- Perfect time for Hill Country trip
- Avoid downtown entirely
- Work from home
- Let tourists have it

### Local Perks
- Some local discounts exist
- Know the back ways around traffic
- Can go home and recover
- No hotel costs

---

## Post-SXSW Recovery

### Physical
- Sleep
- Hydrate
- Walk slowly for a few days
- Ears may ring (see a doctor if persistent)

### Mental
- Decompression time
- Social exhaustion is real
- List of discovered bands to follow
- Process what you experienced

### Austin Returns to Normal
- Downtown empties
- Traffic improves
- Bars get quieter
- Locals reclaim the city

### music-venues.md

# Venue Guide by Genre — Austin

## Quick Reference

| Genre | Top Venues |
|-------|------------|
| Country/Honky Tonk | White Horse, Broken Spoke, Sagebrush |
| Rock/Indie | Mohawk, Stubb's, Hotel Vegas |
| Blues/Soul | Antone's, C-Boy's Heart & Soul |
| Singer-Songwriter | Saxon Pub, Cactus Cafe |
| Jazz | Elephant Room, Parker Jazz Club |
| Electronic/DJ | Kingdom, Lanai, Plush |
| Punk/Metal | Mohawk, Lost Well, Hotel Vegas |
| Latin | Sahara Lounge, various |
| Classical | Bass Concert Hall, Long Center |

---

## By Venue Size

### Large (2,000+)
| Venue | Capacity | Typical Acts |
|-------|----------|--------------|
| Moody Center | 15,000 | Arena tours |
| Germania Amphitheater | 14,000 | Summer tours |
| ACL Live | 2,750 | Major acts |
| Bass Concert Hall | 3,000 | Classical, Broadway |
| Long Center | 2,300 | Orchestra, dance |
| Stubb's Amphitheater | 2,500 | Rock, indie |

### Medium (500-2,000)
| Venue | Capacity | Typical Acts |
|-------|----------|--------------|
| Emo's | 1,900 | Rock, punk |
| Stubb's Indoor | 1,300 | Rock, indie |
| Mohawk | 1,200 | Indie, punk |
| Paramount Theatre | 1,200 | Film, music, comedy |
| Scoot Inn | 1,000 | Rock, folk |
| Empire Control Room | 500 | Indie, electronic |

### Small (<500)
| Venue | Capacity | Typical Acts |
|-------|----------|--------------|
| Continental Club | 200 | Blues, country |
| Saxon Pub | 200 | Songwriters |
| Cactus Cafe | 150 | Folk, acoustic |
| Elephant Room | 100 | Jazz |
| Antone's | 300 | Blues |
| Parish | 350 | Indie, DJ |
| White Horse | 250 | Country |

---

## Venue Deep Dives

### Continental Club
- **Location**: South Congress
- **Genre**: Blues, rock, country
- **Vibe**: Historic (1955), Austin institution
- **Cover**: $5-15 (often free early show)
- **What to know**: Two shows nightly, early show often free
- **Celebrity sightings**: Musicians hang here

### Mohawk
- **Location**: Red River Cultural District
- **Genre**: Indie, rock, punk
- **Vibe**: Indoor/outdoor, young crowd
- **Cover**: $10-30
- **What to know**: Indoor and outdoor stages, balcony seating
- **Bar**: Good beer selection

### Stubb's Bar-B-Q
- **Location**: Red River
- **Genre**: Everything (booking-dependent)
- **Vibe**: BBQ restaurant + music venue
- **Cover**: $20-60
- **What to know**: Indoor for smaller acts, amphitheater for larger
- **Food**: Yes, BBQ available

### Antone's
- **Location**: Downtown (5th Street)
- **Genre**: Blues, soul
- **Vibe**: Historic blues club (since 1975)
- **Cover**: $15-50
- **History**: Stevie Ray Vaughan, Muddy Waters, B.B. King played here
- **What to know**: Relocated multiple times, spirit remains

### Saxon Pub
- **Location**: South Lamar
- **Genre**: Texas songwriters, country, americana
- **Vibe**: Listening room, respect the music
- **Cover**: $5-15
- **What to know**: No talking during songs (enforced)
- **Who plays**: Legendary Texas songwriters

### White Horse
- **Location**: East Austin
- **Genre**: Honky tonk, country, western swing
- **Vibe**: Dancing, boots, beer
- **Cover**: Free-$10
- **What to know**: Dance floor active, two-stepping happens
- **Pool tables**: Yes

### Elephant Room
- **Location**: Downtown (basement)
- **Genre**: Jazz only
- **Vibe**: Dark, intimate, serious jazz
- **Cover**: $5-15
- **What to know**: Basement venue, gets crowded, come early for seats
- **Shows**: Nightly

### ACL Live at The Moody Theater
- **Location**: Downtown (2nd Street)
- **Genre**: Major touring acts
- **Vibe**: Beautiful venue, great sound
- **Cover**: $40-150+
- **What to know**: Home of ACL TV show tapings (free lottery)
- **Seating**: Mix of standing and seated

### Hotel Vegas
- **Location**: East Austin
- **Genre**: Garage rock, punk, indie
- **Vibe**: Dive bar meets serious music
- **Cover**: $5-15
- **What to know**: Two stages, pool table, patio
- **Adjacent**: Volstead Lounge (craft cocktails)

### Broken Spoke
- **Location**: South Lamar
- **Genre**: Traditional Texas country
- **Vibe**: Historic dance hall (1964)
- **Cover**: $5-15
- **What to know**: Real deal Texas honky tonk, tourist-friendly but authentic
- **Dancing**: Yes, country dancing

---

## By Neighborhood

### Red River Cultural District
**The cluster of venues fighting development pressure**
- Mohawk
- Stubb's
- Cheer Up Charlie's
- Elysium
- Barbarella
- Valhalla

### East Austin
- Hotel Vegas / Volstead
- White Horse
- Sagebrush
- Sahara Lounge
- Hotel Vegas

### South Congress / South Lamar
- Continental Club
- C-Boy's Heart & Soul
- Saxon Pub
- Broken Spoke

### Downtown
- Antone's
- Elephant Room
- Parish
- ACL Live
- Paramount Theatre

---

## Free/Cheap Music

### Always Free (with drink purchase)
- Many bars on 6th Street
- Hotel Vegas (some shows)
- White Horse (some nights)
- Sagebrush
- Various restaurant patios

### Usually Under $15
- Saxon Pub
- Continental Club (early shows)
- C-Boy's Heart & Soul
- Elephant Room
- Cactus Cafe

### Worth the Price
- Stubbs (outdoor shows)
- Mohawk (quality lineups)
- ACL Live (sound quality)
- Antone's (historical significance)

---

## Venue Rules & Tips

### Common Rules
- **21+ most venues** (some 18+ shows exist)
- **ID required** even if obviously over 21
- **Re-entry**: Not always allowed, ask first
- **Smoking**: Outside only
- **Photos/video**: Usually fine, no flash

### Tips
- **Arrive early** for small venues (no reserved seating)
- **Cash for tips** for bar/band
- **Earplugs** — venues are LOUD
- **Check social media** for last-minute changes
- **Buy merch** from bands (they need the money)

### Ticketing
- Most through venue websites
- Prekindle for many Austin shows
- Ticketmaster/AXS for large venues
- At-door usually possible for smaller venues

---

## Outdoor Venues

### Stubb's Amphitheater
- Great for summer shows
- BBQ available
- Standing room

### Long Center Lawn
- Occasional outdoor events
- Downtown skyline views

### Waterloo Park
- Moody Amphitheater (new)
- Downtown park setting

### Germania Insurance Amphitheater
- Large capacity (COTA area)
- Summer tours

### neighborhoods-central.md

# Central Austin Neighborhoods

## Downtown

### Overview
- **Vibe**: Urban core, high-rises, corporate energy
- **Population**: ~12,000 residents
- **Rent 1BR**: $2,200-3,500/month
- **Walk Score**: 90+

### Who Lives Here
- Young professionals at tech companies
- Finance and corporate workers
- People who prioritize walkability over space
- Short-term renters and Airbnb

### Pros
- Walk to everything (bars, restaurants, work)
- Best public transit access
- No car needed
- Newest apartment buildings with amenities
- Rooftop pools, gyms, views

### Cons
- Expensive and small units
- Noisy, especially weekends
- Homeless population visible
- Parking expensive ($200-400/month)
- Less "Austin character"

### Sub-Areas
- **2nd Street District** — Upscale shopping, restaurants
- **Warehouse District** — Converted lofts, nightlife
- **West 6th** — Party scene, young crowd
- **Rainey Street** — Bar district, historic bungalows converted to bars
- **Congress Avenue** — Main street, State Capitol

### Best For
First-time Austin residents who want urban lifestyle. Will likely move after 1-2 years when seeking more space or lower costs.

---

## East Austin (East Side)

### Overview
- **Vibe**: Hip, creative, gentrified, food-centric
- **Rent 1BR**: $1,600-2,400/month
- **Walk Score**: 70-80

### Who Lives Here
- Creative professionals, artists, musicians
- Tech workers who want cooler than Downtown
- Young couples, some families
- Long-time Hispanic residents (decreasing due to gentrification)

### Pros
- Best food scene in Austin (seriously)
- Authentic local culture
- More affordable than Downtown/SoCo
- Walkable to 6th Street
- Converted bungalows with character

### Cons
- Gentrification guilt is real
- Some areas still transitioning
- Street parking competitive
- Can feel isolated from North Austin jobs

### Sub-Areas
- **East 6th** — Bar and restaurant row
- **East Cesar Chavez** — Family vibe, taquerias
- **Holly** — Established, diverse
- **Govalle** — Gentrifying quickly
- **East MLK** — Food trucks, newer development

### Key Spots
- Veracruz All Natural (breakfast tacos)
- Franklin Barbecue (yes, the line is there)
- Whisler's (mezcal bar)
- Blue Owl Brewing

### Best For
Foodies, creative professionals, anyone who wants "real Austin" while accepting they're part of gentrification.

---

## South Congress (SoCo)

### Overview
- **Vibe**: Trendy, touristy, walkable, boutique
- **Rent 1BR**: $2,000-3,000/month
- **Walk Score**: 75-85

### Who Lives Here
- Established professionals
- People who want walkability without Downtown density
- Out-of-towners who visited and fell in love
- Some celebrities (Austin's "cool" address)

### Pros
- Walkable shopping and dining
- Iconic Austin vibes (murals, vintage shops)
- Close to Zilker and Barton Springs
- Strong community feel
- Beautiful older homes mixed with new condos

### Cons
- Tourist crowds, especially weekends
- Parking nightmare
- Expensive
- Can feel performative "weird" vs authentic
- Traffic on Congress Ave

### Key Spots
- Jo's Coffee (I Love You mural)
- Perla's (oysters)
- Hotel San Jose (celebrity sightings)
- Allen's Boots (iconic)

### Best For
Those who want to live in "postcard Austin" and don't mind tourists. Great for walkable lifestyle.

---

## Rainey Street

### Overview
- **Vibe**: Bar district with residential towers
- **Rent 1BR**: $2,200-3,200/month
- **Walk Score**: 85+

### Who Lives Here
- 25-35 year old professionals
- People who want nightlife at their doorstep
- Corporate relocations (tech, finance)
- Short-term renters

### Pros
- Unique historic bungalow bar scene
- Walking distance to Downtown
- Newest high-rise buildings
- Lady Bird Lake views
- Social, easy to meet people

### Cons
- LOUD on weekends (drunk crowds until 2am)
- Expensive
- Very transient population
- Feels like extended college
- Limited parking

### Key Spots
- Banger's (sausage, beer garden)
- Emmer & Rye (upscale dining)
- Icenhauer's (whiskey)
- Container Bar

### Best For
Young professionals who want built-in social scene. Will likely age out after a few years.

---

## Hyde Park

### Overview
- **Vibe**: Historic, quirky, old Austin
- **Rent 1BR**: $1,400-2,200/month
- **Walk Score**: 70

### Who Lives Here
- UT professors and staff
- Long-time Austin residents
- Students (north end near campus)
- Artists, writers, old hippies

### Pros
- Historic homes with character
- Walkable to local shops (Duval Street)
- Close to UT campus
- Shady neighborhoods for summer heat
- Strong community identity

### Cons
- Older housing stock (maintenance issues)
- Limited nightlife
- Parking can be tight
- Far from South Austin attractions
- Gentrification raising prices

### Key Spots
- Shipe Park (neighborhood gathering spot)
- Quack's 43rd Street Bakery
- Duval Street shops
- Asti Trattoria

### Best For
Those who want old Austin character, don't need nightlife, and appreciate history and community.

---

## Clarksville

### Overview
- **Vibe**: Historic, walkable, expensive
- **Rent 1BR**: $2,000-3,000/month
- **Walk Score**: 85

### Who Lives Here
- Established professionals
- Older tech executives
- Historic home enthusiasts
- Longtime Austin families

### Pros
- Historic freedmen's community (cultural significance)
- Walking distance to Downtown
- Jeffrey's, Josephine House (great restaurants)
- Quiet, residential feel
- Near Lake Austin

### Cons
- Very expensive
- Limited rental inventory (mostly homes)
- Older housing
- Not much nightlife

### Best For
Established professionals who want historic character close to Downtown without high-rise living.

### neighborhoods-choosing.md

# Choosing a Neighborhood — Austin

## Decision Framework

### Step 1: Define Your Non-Negotiables

| Priority | Best Areas | Avoid |
|----------|------------|-------|
| Walk everywhere | Downtown, East Austin, SoCo | Suburbs |
| Best schools | Westlake, Cedar Park, Circle C | Manor, Del Valle |
| Lowest rent | Manor, Pflugerville, Round Rock | Downtown, Westlake |
| Near tech jobs (North) | Domain, Cedar Park | South Austin |
| Near tech jobs (Downtown) | East Austin, Mueller | Cedar Park |
| Nightlife | East Austin, Downtown, Rainey | Suburbs |
| Outdoor lifestyle | Zilker, Barton Hills, Bee Cave | North Austin |
| Lake access | Lakeway, Tarrytown, Bee Cave | East Austin |
| Diverse community | Pflugerville, East Austin | Westlake |

### Step 2: Budget Reality Check

| Monthly Rent | What You Get |
|--------------|--------------|
| $1,000-1,400 | Manor, Del Valle, Pflugerville — far out, car required |
| $1,400-1,800 | Round Rock, Cedar Park, North Loop — decent, not central |
| $1,800-2,200 | Mueller, East Austin, Domain — good locations |
| $2,200-2,800 | Downtown, Zilker, SoCo — prime locations |
| $2,800+ | Luxury downtown, Westlake — top tier |

**Rule of thumb:** Budget 30% of gross income for rent. Austin median is higher.

### Step 3: Commute Reality

**If working Downtown:**
- East Austin: 10-20 min
- Mueller: 15-25 min  
- SoCo/Zilker: 10-15 min
- Domain: 25-45 min
- Round Rock: 35-60 min

**If working at Domain/North:**
- Domain: 5-10 min
- Cedar Park: 15-25 min
- Downtown: 25-45 min
- Round Rock: 20-35 min
- South Austin: 35-50 min

**I-35 Rule:** Add 15-30 min to any estimate involving I-35 at rush hour.

---

## Profiles

### Young Tech Worker (No Kids)

**Priorities:** Social life, restaurants, walkability, scene
**Budget:** $1,800-2,500/month
**Recommended:**
1. **East Austin** — Best food, bars, music
2. **Downtown/Rainey** — If you want urban density
3. **Domain** — If working in North Austin

**Avoid:** Suburbs (you'll feel isolated), Westlake (no scene)

---

### Remote Worker

**Priorities:** Good wifi, coffee shops, flexible location
**Budget:** Varies
**Recommended:**
1. **East Austin** — Coffee culture, interesting
2. **South Congress** — Walkable, lifestyle
3. **Dripping Springs** — If you want Hill Country

**Key considerations:**
- Verify fiber internet availability
- Check co-working spaces nearby
- Consider that you can live anywhere (optimize for lifestyle)

---

### Young Family (Kids Under 5)

**Priorities:** Space, safety, eventual schools, parks
**Budget:** $2,000-3,000/month or buying
**Recommended:**
1. **Mueller** — Walkable, parks, young families
2. **Circle C** — Great schools, suburban
3. **Cedar Park** — Space, good schools, affordable

**Avoid:** Downtown (no space), Deep East Austin (schools)

---

### Family with School-Age Kids

**Priorities:** Schools first, then everything else
**Budget:** Usually buying
**Recommended by school district:**
1. **Westlake (Eanes ISD)** — Best schools, most expensive
2. **Circle C (AISD transfer zone)** — Good schools, more affordable
3. **Cedar Park (Leander ISD)** — Good schools, space
4. **Round Rock (Round Rock ISD)** — Good schools, most affordable

**School research:** GreatSchools.org, but also visit in person

---

### Budget-Conscious First-Timer

**Priorities:** Getting into Austin without breaking the bank
**Budget:** Under $1,500/month
**Recommended:**
1. **Pflugerville** — Diverse, growing, affordable
2. **Round Rock** — Established, good value
3. **Manor** — Cheapest, longest commute
4. **North Loop** — If you need some character

**Strategy:** Live cheap, save money, move to better area later

---

### Outdoor Enthusiast

**Priorities:** Trails, swimming, kayaking, biking
**Budget:** $1,800-3,000/month
**Recommended:**
1. **Zilker/Barton Hills** — Greenbelt, Barton Springs, trails
2. **Bee Cave** — Hill Country access
3. **Mueller** — Urban but trail access

**Key amenities:** Proximity to Lady Bird Lake, Greenbelt access, bike lanes

---

### Retiree

**Priorities:** Healthcare access, safety, community, pace
**Budget:** Varies
**Recommended:**
1. **Lakeway** — Lake, golf, community
2. **Dripping Springs** — Small town, wineries
3. **Georgetown** — Historic, Sun City community
4. **Tarrytown** — Close-in if you want urban access

**Considerations:** Healthcare proximity, walkability if driving becomes limited

---

## Red Flags When Apartment Hunting

### Listings to Question
- "Central Austin" that's actually Pflugerville
- Photos that don't show the building exterior
- Below-market pricing (scam or catch)
- "As-is" condition
- No in-unit photos of kitchen/bathroom
- Utilities not clearly disclosed

### Questions to Ask
- What's the parking situation? (Cost?)
- What internet providers service the building?
- When was HVAC last serviced? (Critical for summer)
- What are the noise levels? (6th Street proximity matters)
- Is there a move-in special? (Often negotiable)

### Visit in Person
- Drive the commute at rush hour
- Walk the neighborhood at night
- Check parking availability
- Talk to current residents if possible
- Visit on a weekend (noise levels differ)

---

## Rent vs. Buy Considerations

### Current Market (2026)
- Median home price: $550,000+
- Down payment needed: $110,000+ (20%)
- Property tax: ~2.1% ($11,550/year on median)
- Mortgage + tax + insurance: Often higher than rent

### When Buying Makes Sense
- Planning to stay 5+ years
- Can put 20% down
- Comfortable with property tax increases
- Want to build equity

### When Renting Makes Sense
- New to Austin (test neighborhoods)
- Staying less than 3 years
- Don't have 20% down
- Want flexibility

### Rent-to-Own Calculation
Monthly cost to own (mortgage + tax + insurance + maintenance) often exceeds rent for equivalent property. Run the numbers carefully.

---

## Final Checklist

Before signing a lease:
- [ ] Visited at different times (day/night, weekday/weekend)
- [ ] Drove commute at rush hour
- [ ] Checked flood zone (FEMA maps)
- [ ] Verified internet providers and speeds
- [ ] Read lease fully (especially break clauses)
- [ ] Checked reviews (Google, Apartment Ratings)
- [ ] Understood all fees (admin, pet, parking, trash)
- [ ] Asked about renewal rates (Texas allows unlimited increases)

### neighborhoods-east.md

# East & Southeast Austin Neighborhoods

## Mueller

### Overview
- **Vibe**: New urbanist, master-planned, family-friendly
- **Rent 1BR**: $1,800-2,600/month
- **Homes**: $500,000-900,000
- **Walk Score**: 70-80

### Who Lives Here
- Young families
- Tech professionals seeking urban living
- People who want new construction with character
- Cyclists and outdoor enthusiasts

### Pros
- Walkable design (rare in Austin)
- Excellent parks and trails
- Thinkery children's museum
- Alamo Drafthouse Mueller
- Near Downtown (10-15 min)
- Diverse, planned community
- Good restaurants arriving

### Cons
- Premium pricing for the area
- Can feel sterile/planned
- HOA rules
- Limited nightlife
- Traffic on Airport Blvd
- "Corporate New Urbanism" critique

### Key Spots
- Mueller Lake Park (destination)
- Thinkery (kids)
- Alamo Drafthouse
- HEB Mueller (community hub)
- Colleen's Kitchen
- Austin Beerworks nearby

### Best For
Families who want urban walkability without Downtown density. Cyclists who want trail access.

---

## Manor

### Overview
- **Vibe**: Small town becoming suburb, affordable
- **Rent 1BR**: $1,100-1,600/month
- **Homes**: $250,000-450,000
- **Walk Score**: 15-25

### Who Lives Here
- First-time homebuyers
- Families priced out of Austin
- Commuters willing to drive
- Long-time Manor residents

### Pros
- Most affordable in Austin metro
- New construction available
- Space and yards
- Small town feel
- Lower property taxes
- Growing slowly

### Cons
- 25-35 min to Downtown
- Very limited amenities
- Car required for everything
- Schools mixed (Manor ISD improving)
- No walkability
- Limited restaurants/entertainment

### Key Spots
- Downtown Manor (small, historic)
- Walter E. Long Lake (fishing, camping)
- Chain restaurants arriving

### Best For
Budget-conscious families who don't mind the commute. First-time homebuyers.

---

## Del Valle

### Overview
- **Vibe**: Rural, affordable, airport adjacent
- **Rent 1BR**: $1,000-1,400/month
- **Homes**: $250,000-400,000
- **Walk Score**: 10-20

### Who Lives Here
- Airport workers
- Longtime rural residents
- People seeking affordable acreage
- COTA (F1) area workers

### Pros
- Most affordable in metro
- Near airport (good for frequent travelers)
- Near COTA (F1, concerts)
- Space, some acreage available
- Growing (Tesla Gigafactory nearby)

### Cons
- Far from everything Austin
- Very limited amenities
- Schools historically weak (improving)
- Car essential
- Rural infrastructure
- Airport noise in some areas

### Key Spots
- Circuit of the Americas (COTA)
- McKinney Falls State Park
- Walter E. Long Lake
- Tesla Gigafactory (nearby)

### Best For
Airport workers, people seeking affordable space, COTA enthusiasts. Tesla employees.

---

## Govalle / Johnston Terrace

### Overview
- **Vibe**: Rapidly gentrifying East Austin extension
- **Rent 1BR**: $1,400-2,200/month
- **Walk Score**: 55-65

### Who Lives Here
- Young professionals priced out of East Side
- Artists seeking affordable studio space
- Long-time Hispanic families (decreasing)
- Developers and investors

### Pros
- Still more affordable than core East Austin
- Near East Side amenities
- Gentrifying quickly (investment potential)
- Some walkability
- Character homes available
- Good tacos

### Cons
- Gentrification dynamics complex
- Some areas still rough
- Inconsistent street-by-street
- Flooding concerns
- Far from North Austin
- Infrastructure catching up

### Key Spots
- East Austin food trucks
- Whisler's (nearby)
- Cenote (nearby)
- Local taquerias

### Best For
Those seeking East Austin character at lower prices, willing to be pioneers in transitioning area.

---

## Windsor Park

### Overview
- **Vibe**: Established, diverse, transitioning
- **Rent 1BR**: $1,300-1,900/month
- **Walk Score**: 50-60

### Who Lives Here
- Long-time Austin residents
- Diverse community (Asian, Hispanic)
- Young families
- People seeking affordable established homes

### Pros
- Established trees and character
- More affordable than Mueller
- Near Mueller amenities
- Diverse community
- Airport access
- Improving rapidly

### Cons
- Inconsistent quality street-by-street
- Some deferred maintenance
- Limited walkability
- Traffic on Airport Blvd
- Schools mixed

### Key Spots
- Windsor Park library
- Near Mueller retail
- Local restaurants
- Golf course

### Best For
Families seeking established neighborhoods near Mueller at lower prices.

---

## MLK / East 12th Street Corridor

### Overview
- **Vibe**: Historic Black community, gentrifying
- **Rent 1BR**: $1,400-2,200/month
- **Walk Score**: 60-70

### Who Lives Here
- Historic Black Austin families (decreasing)
- Young professionals
- Artists and musicians
- Developers

### Pros
- Historic cultural significance
- Near East Side amenities
- Walkable to some areas
- Sam's BBQ, historic businesses
- Character homes
- Community organizations active

### Cons
- Gentrification displacing longtime residents
- Complex social dynamics
- Some areas rough
- Infrastructure needs
- Traffic

### Historical Note
This was historically Austin's Black business district, centered on East 12th Street. Gentrification has displaced much of the community, creating ongoing tension. Newcomers should understand this context.

### Key Spots
- Sam's Bar-B-Que (institution)
- Victory Grill (historic music venue)
- Huston-Tillotson University
- George Washington Carver Museum

### Best For
Those who want to be part of East Austin while respecting its history. Community-minded residents.

---

## East Austin Summary

| Area | Character | Price | Best For |
|------|-----------|-------|----------|
| Mueller | New urbanist | $$$ | Families, walkability |
| Manor | Small town suburb | $ | Budget, first homes |
| Del Valle | Rural, airport | $ | Airport workers, space |
| Govalle | Gentrifying | $$ | Pioneers, artists |
| Windsor Park | Established diverse | $$ | Families, value |
| MLK Corridor | Historic, changing | $$ | Community-minded |

### neighborhoods-index.md

# Neighborhoods Index — Austin

## Quick Comparison

| Area | Vibe | Rent 1BR | Transit | Walk Score | Best For |
|------|------|----------|---------|------------|----------|
| Downtown | Urban, corporate | $2,200-3,500 | Good | 90+ | Young professionals |
| East Austin | Hip, creative | $1,600-2,400 | Okay | 75 | Artists, tech, foodies |
| South Congress | Trendy, touristy | $2,000-3,000 | Limited | 80 | Walkability, boutiques |
| Zilker/Barton Hills | Outdoorsy, family | $2,200-3,500 | Limited | 65 | Nature lovers |
| Mueller | New urbanist | $1,800-2,600 | Limited | 75 | Families, young professionals |
| The Domain | Suburban upscale | $1,600-2,400 | Limited | 70 | Tech workers, shopping |
| Cedar Park | Suburban family | $1,400-2,000 | None | 30 | Families, space |
| Westlake | Wealthy, schools | $3,000-5,000 | None | 20 | Families, executives |
| Round Rock | Suburban affordable | $1,200-1,800 | None | 25 | Families, budget |
| Hyde Park | Historic, quirky | $1,400-2,200 | Okay | 70 | Students, old Austin |

---

## By Priority

### Walkability
1. Downtown (90+)
2. South Congress (80)
3. East Austin (75)
4. Mueller (75)
5. Hyde Park (70)
6. The Domain (70)

### Affordability
1. Round Rock ($1,200-1,800)
2. Pflugerville ($1,200-1,800)
3. Cedar Park ($1,400-2,000)
4. Manor ($1,100-1,600)
5. Hyde Park ($1,400-2,200)
6. Mueller ($1,800-2,600)

### Nightlife/Social
1. East Austin (bars, live music, food)
2. Downtown (6th Street, Rainey)
3. South Congress (boutique, upscale)
4. Rainey Street (upscale bars)
5. The Domain (suburban nightlife)

### Family-Friendly
1. Circle C (great schools, parks)
2. Westlake (top schools, expensive)
3. Cedar Park (space, new construction)
4. Steiner Ranch (lake access, schools)
5. Mueller (urban but family-oriented)
6. Round Rock (affordable, Dell campus)

### Tech Worker Proximity
1. The Domain (Apple, Meta, Indeed nearby)
2. Downtown (Oracle, Google)
3. Mueller (central, easy access)
4. Cedar Park (Apple campus access)
5. East Austin (central, hip)

---

## Area Groups

### Central Austin
- **Downtown** — High-rise living, urban core
- **East Austin** — Gentrified hip, food/bar scene
- **South Congress** — Trendy shopping, restaurants
- **Rainey Street** — Bar district, upscale condos
→ See `neighborhoods-central.md`

### South Austin
- **Zilker** — Parks, outdoor lifestyle
- **Barton Hills** — Nature, family
- **Bouldin Creek** — Quirky, established
- **South Lamar** — Restaurants, entertainment
- **Circle C** — Master-planned, families
→ See `neighborhoods-south.md`

### North Austin
- **The Domain** — Upscale suburban, tech
- **Arboretum** — Established, shopping
- **Cedar Park** — Suburban, growing
- **Pflugerville** — Affordable, diverse
- **Round Rock** — Dell, families, sports
→ See `neighborhoods-north.md`

### East & Southeast
- **Mueller** — New urbanist, mixed-use
- **Manor** — Affordable, far out
- **Del Valle** — Near airport, rural feel
- **Govalle/Johnston Terrace** — Gentrifying
→ See `neighborhoods-east.md`

### West & Hill Country
- **Westlake** — Wealthy, top schools
- **Tarrytown** — Old money, central
- **Bee Cave** — Hill Country suburban
- **Lakeway** — Lake Travis, retirement/family
- **Dripping Springs** — Rural, wineries
→ See `neighborhoods-west.md`

---

## Commute Considerations

### To Downtown (Car)
| From | Rush Hour | Off-Peak |
|------|-----------|----------|
| East Austin | 10-20 min | 5-10 min |
| Mueller | 15-25 min | 10-15 min |
| South Congress | 10-15 min | 5-10 min |
| The Domain | 25-45 min | 15-25 min |
| Cedar Park | 35-60 min | 25-35 min |
| Round Rock | 35-60 min | 25-35 min |
| Westlake | 20-35 min | 15-20 min |

### To The Domain (Car)
| From | Rush Hour | Off-Peak |
|------|-----------|----------|
| Downtown | 25-45 min | 15-25 min |
| Cedar Park | 15-25 min | 10-15 min |
| Round Rock | 20-35 min | 15-20 min |
| East Austin | 25-40 min | 15-25 min |
| Mueller | 20-30 min | 12-18 min |

### Public Transit Reality
- MetroRail runs north-south but limited hours/stops
- Buses exist but slow and infrequent
- Car is near-essential outside downtown core
- Rideshare fills the gap but adds up

---

## Price Trends (2026)

### Rising Fastest
- East Austin (gentrification continuing)
- Mueller (new construction premium)
- Bouldin Creek (limited supply)

### Stabilizing
- Downtown (saturated with high-rises)
- The Domain (lots of new construction)
- Cedar Park (supply catching up)

### Most Affordable (Relative)
- Manor
- Pflugerville
- Round Rock (except Dell-adjacent)
- Del Valle

### neighborhoods-north.md

# North Austin Neighborhoods

## The Domain

### Overview
- **Vibe**: Upscale suburban, tech hub, shopping center
- **Rent 1BR**: $1,600-2,500/month
- **Walk Score**: 70 (within Domain)

### Who Lives Here
- Tech workers (Apple, Facebook, Indeed nearby)
- Young professionals seeking amenities
- Corporate relocations
- People who want new construction

### Pros
- Walkable within the development
- Upscale shopping (Neiman Marcus, Nordstrom)
- New apartment construction with amenities
- Near major tech campuses
- Restaurants and bars on-site
- Austin FC stadium nearby

### Cons
- Feels suburban despite walkability
- Not "Austin" character
- Expensive for North Austin
- Traffic on Mopac/183
- Cookie-cutter feel
- Far from South Austin attractions

### Key Spots
- Apple Store (massive campus nearby)
- Rock Rose (bar and restaurant strip)
- Q2 Stadium (Austin FC)
- Indeed HQ

### Best For
Tech workers at North Austin campuses who want amenities and don't prioritize "weird Austin" culture.

---

## Arboretum

### Overview
- **Vibe**: Established suburban, professional
- **Rent 1BR**: $1,400-2,200/month
- **Walk Score**: 45-55

### Who Lives Here
- Established professionals and families
- Tech workers
- Long-time Austin residents
- Empty nesters downsizing from larger homes

### Pros
- Established neighborhood with trees
- Good shopping (Arboretum market)
- Near tech employers
- Quieter than The Domain
- More affordable than Domain
- Access to trails

### Cons
- Car required
- Older apartment stock
- Not much nightlife
- Traffic on 360/183
- Suburban character

### Key Spots
- The Arboretum shopping center
- Great Hills Trail
- Quarry Lake (urban hike)
- Various tech campuses

### Best For
Professionals who want North Austin proximity without Domain prices or vibe.

---

## Cedar Park

### Overview
- **Vibe**: Suburban family, growing rapidly
- **Rent 1BR**: $1,400-2,000/month
- **Homes**: $400,000-700,000
- **Walk Score**: 25-40

### Who Lives Here
- Families with children
- Tech workers at Apple, Indeed
- People priced out of Austin proper
- Sports families (good youth programs)

### Pros
- New construction available
- Good schools (Leander ISD)
- H-E-B Center (minor league hockey, concerts)
- More space for the money
- Safe, family-oriented
- Apple campus accessible

### Cons
- 25-40 min to Downtown Austin
- Car essential
- Not "Austin" at all
- Strip mall heavy
- Limited nightlife

### Key Spots
- H-E-B Center
- 1890 Ranch shopping
- Brushy Creek Trail
- Cedar Park restaurants improving

### Best For
Families who work in North Austin and prioritize schools, space, and safety over urban amenities.

---

## Round Rock

### Overview
- **Vibe**: Suburban, Dell country, sports town
- **Rent 1BR**: $1,200-1,800/month
- **Homes**: $350,000-600,000
- **Walk Score**: 25-35

### Who Lives Here
- Dell employees and families
- Sports-oriented families
- Budget-conscious tech workers
- People seeking Texas suburban life

### Pros
- Most affordable close-in suburb
- Dell HQ nearby
- Round Rock Express (minor league baseball)
- Good schools (Round Rock ISD)
- New construction
- Lower property taxes than Austin

### Cons
- 30-45 min to Downtown Austin
- Very suburban
- Car essential
- Not walkable
- Limited nightlife

### Key Spots
- Dell Diamond (baseball)
- Round Rock Premium Outlets
- Old Settlers Park
- Downtown Round Rock (historic, small)

### Best For
Budget-conscious families, Dell employees, people who don't need urban Austin access frequently.

---

## Pflugerville

### Overview
- **Vibe**: Diverse, affordable, growing
- **Rent 1BR**: $1,200-1,800/month
- **Homes**: $300,000-550,000
- **Walk Score**: 20-35

### Who Lives Here
- Young families
- Diverse communities (Hispanic, Asian, Black)
- People priced out of Austin
- First-time homebuyers

### Pros
- Most affordable close-in suburb
- Diverse community
- Good schools (Pflugerville ISD)
- Lake Pflugerville (kayaking, trails)
- Stone Hill Town Center shopping
- SH-130 access (bypass I-35)

### Cons
- Far from everything Austin
- Car essential
- Limited entertainment
- Growing pains (infrastructure)
- Pronounced "Flugerville" — test for newcomers

### Key Spots
- Lake Pflugerville
- Stone Hill Town Center
- Hawaiian Falls waterpark
- Various chain restaurants

### Best For
Budget-conscious families seeking diversity and space. Good first-home market.

---

## North Loop / Crestview

### Overview
- **Vibe**: Quirky, local, transitioning
- **Rent 1BR**: $1,400-2,200/month
- **Walk Score**: 65-75

### Who Lives Here
- Young professionals
- Musicians and artists
- UT grad students
- Old Austin residents aging in place

### Pros
- Walkable local shops and restaurants
- Old Austin character
- More affordable than South Austin
- Near Hyde Park vibes
- Good food scene growing

### Cons
- Limited nightlife
- Some areas transitioning
- Traffic on Burnet Road
- Gentrifying quickly
- Far from South Austin

### Key Spots
- North Loop shops (Breakaway Records)
- Crestview Station
- Little Deli (legendary pizza)
- Brentwood Social House

### Best For
Those seeking old Austin character in North Austin. Good alternative to Hyde Park.

---

## North Austin Summary

| Area | Character | Price | Best For |
|------|-----------|-------|----------|
| The Domain | Tech upscale | $$$ | Tech workers, amenities |
| Arboretum | Established suburban | $$ | Professionals, quiet |
| Cedar Park | Family suburban | $$ | Families, Apple/tech |
| Round Rock | Dell country | $ | Budget, Dell employees |
| Pflugerville | Diverse, affordable | $ | First-time buyers |
| North Loop | Quirky transitional | $$ | Old Austin character |

### neighborhoods-south.md

# South Austin Neighborhoods

## Zilker

### Overview
- **Vibe**: Outdoor lifestyle, parks, family-friendly
- **Rent 1BR**: $2,200-3,200/month (limited inventory)
- **Walk Score**: 50-65

### Who Lives Here
- Outdoors enthusiasts
- Young families
- Tech workers who prioritize lifestyle
- Longtime Austin residents who bought early

### Pros
- Zilker Park at your doorstep
- Barton Springs Pool nearby
- Lady Bird Lake access
- Excellent trail running/biking
- Close to Downtown (10 min)
- ACL Festival in your backyard

### Cons
- Very expensive (premium for location)
- Limited rental inventory (mostly homes)
- Traffic during events (ACL, Trail of Lights)
- Flooding risk in some areas
- Older housing stock

### Key Spots
- Zilker Park (obvious)
- Barton Springs Pool
- Butler Hike-and-Bike Trail
- Shady Grove (RIP but the vibe lives on)

### Best For
Outdoor enthusiasts who can afford the premium. Ideal if you kayak, run, or bike daily.

---

## Barton Hills

### Overview
- **Vibe**: Nature retreat in the city
- **Rent 1BR**: $1,800-2,800/month
- **Walk Score**: 45

### Who Lives Here
- Outdoors-oriented professionals
- Families with older children
- UT faculty
- Environmental advocates

### Pros
- Barton Creek Greenbelt access
- Swimming holes (Campbell's Hole, Twin Falls)
- Quiet, tree-covered streets
- Strong community feel
- Close to Zilker

### Cons
- Car required
- Limited commercial amenities
- Older homes, some need work
- Flooding concerns
- Far from North Austin employers

### Key Spots
- Barton Creek Greenbelt
- Barton Springs Pool
- Deep Eddy Pool
- South Lamar restaurants nearby

### Best For
Nature lovers who want to live adjacent to the greenbelt. Great for trail running and swimming.

---

## Bouldin Creek

### Overview
- **Vibe**: Quirky, established, old Austin
- **Rent 1BR**: $1,800-2,600/month
- **Walk Score**: 65-75

### Who Lives Here
- Artists and musicians
- Long-time Austin residents
- Young professionals seeking character
- Creative industry workers

### Pros
- Walking distance to South Congress
- Distinctive homes (yard art, murals)
- Strong neighborhood identity
- Local coffee shops and restaurants
- Close to Lady Bird Lake

### Cons
- Getting expensive quickly
- Limited new rental inventory
- Can be quirky to a fault
- Street parking only
- Some areas flood

### Key Spots
- Bouldin Creek Cafe (vegetarian institution)
- Radio Coffee & Beer
- Elizabeth Street Cafe
- South First Street food trucks

### Best For
Those seeking authentic old Austin character. Artists, musicians, creative types.

---

## South Lamar

### Overview
- **Vibe**: Entertainment corridor, diverse dining
- **Rent 1BR**: $1,600-2,400/month
- **Walk Score**: 60-70

### Who Lives Here
- Young professionals
- Restaurant/service industry workers
- Entertainment industry
- Relocators from other cities

### Pros
- Restaurant and bar density
- Alamo Drafthouse (original location)
- Walkable to some things
- Mid-range pricing for central location
- Easy access to Zilker, Barton Springs

### Cons
- Traffic heavy on Lamar
- Strip mall aesthetic in places
- Can be loud (entertainment venues)
- Pedestrian safety concerns
- Gentrifying quickly

### Key Spots
- Alamo Drafthouse
- Uchi (legendary sushi)
- Matt's El Rancho (Tex-Mex institution)
- Saxon Pub (songwriters)

### Best For
Entertainment lovers who want to be close to nightlife without Downtown prices.

---

## Travis Heights

### Overview
- **Vibe**: Established, close to SoCo, family-oriented
- **Rent 1BR**: $1,800-2,800/month
- **Walk Score**: 65-75

### Who Lives Here
- Young families
- Professionals who want walkability
- Long-time Austin residents
- People priced out of Zilker

### Pros
- Walking distance to South Congress
- Excellent elementary school (Travis Heights)
- Hike-and-bike trail access
- Established trees, character homes
- Community feel

### Cons
- Expensive for what you get
- Limited new construction
- Parking competitive
- Some streets flood
- Far from North Austin

### Best For
Families who want central Austin and good schools. Couples planning to have kids.

---

## Circle C

### Overview
- **Vibe**: Master-planned suburban, family paradise
- **Rent 1BR**: $1,500-2,200/month
- **Homes**: $500,000-800,000+

### Who Lives Here
- Families with school-age children
- People who commute to Downtown
- Those who want space and safety
- Former Californians seeking suburban life

### Pros
- Excellent schools (AISD)
- Community pools, parks, trails
- Very safe
- New construction available
- Community events

### Cons
- 20-30 min to Downtown
- Car required for everything
- Suburban (not "Austin weird")
- HOA rules
- Limited nightlife/entertainment

### Key Spots
- Lady Bird Johnson Wildflower Center
- Veloway (bike trail)
- Circle C Metro Park
- HEB (suburb lifeblood)

### Best For
Families who prioritize schools and safety over urban character. Commuters willing to drive.

---

## South Austin Summary

| Area | Character | Price | Best For |
|------|-----------|-------|----------|
| Zilker | Outdoor lifestyle | $$$ | Nature lovers, no kids |
| Barton Hills | Greenbelt access | $$ | Trail runners, swimmers |
| Bouldin Creek | Quirky, artistic | $$ | Creative types |
| South Lamar | Entertainment | $$ | Nightlife, dining |
| Travis Heights | Family, walkable | $$$ | Young families |
| Circle C | Suburban, schools | $$ | Families, commuters |

### neighborhoods-west.md

# West Austin & Hill Country Neighborhoods

## Westlake

### Overview
- **Vibe**: Wealthy enclave, top schools, exclusive
- **Rent 1BR**: Rare, $2,500-4,000+ if available
- **Homes**: $1,000,000-5,000,000+
- **Walk Score**: 15-25

### Who Lives Here
- Tech executives and founders
- Doctors, lawyers, finance professionals
- Old Austin money families
- Celebrities (Matthew McConaughey vibes)

### Pros
- Best public schools in Texas (Eanes ISD)
- Beautiful Hill Country setting
- Very safe
- Large lots, privacy
- Access to Lake Austin
- Prestige address

### Cons
- Extremely expensive
- Not walkable at all
- Car required
- Can feel isolated/bubble
- Far from urban Austin
- Homogeneous

### Schools
- Eanes ISD consistently ranked top in Texas
- Westlake High School is destination school
- Property values tied directly to school district

### Key Spots
- Lake Austin
- 360 overlook
- Barton Creek Square Mall
- Private clubs and golf courses

### Best For
Wealthy families who prioritize schools above all else. Executives who want privacy and prestige.

---

## Tarrytown

### Overview
- **Vibe**: Old money, established, close-in west
- **Rent 1BR**: Very rare, $2,000-3,500
- **Homes**: $800,000-3,000,000+
- **Walk Score**: 50-60

### Who Lives Here
- Old Austin families (multi-generational)
- UT professors and administrators
- Professionals who want close-in west side
- Empty nesters in established homes

### Pros
- Close to Downtown (10-15 min)
- Established trees and character
- Lake Austin access
- Tarrytown shops (small local strip)
- Historic homes
- Community feel

### Cons
- Very expensive
- Limited inventory
- Older homes need maintenance
- Not much rental available
- Can feel insular

### Key Spots
- Deep Eddy Pool
- Mozart's Coffee (Lake Austin view)
- Tarrytown shops
- Hula Hut

### Best For
Established professionals who want old Austin character close to Downtown. People with Lake Austin lifestyle.

---

## Bee Cave

### Overview
- **Vibe**: Hill Country suburban, upscale
- **Rent 1BR**: $1,600-2,400/month
- **Homes**: $500,000-1,500,000
- **Walk Score**: 25-40

### Who Lives Here
- Families seeking good schools
- People who want Hill Country feel
- Tech professionals commuting to Austin
- Retirees

### Pros
- Hill Country setting
- Good schools (Lake Travis ISD)
- Hill Country Galleria shopping
- Near wineries and breweries
- New construction available
- Safer, quieter

### Cons
- 25-35 min to Downtown
- Car essential
- Can feel isolated
- Expensive for distance
- Limited nightlife

### Key Spots
- Hill Country Galleria
- Hamilton Pool (nearby)
- Lake Travis
- Various wineries

### Best For
Families who want Hill Country lifestyle with good schools. People who don't need urban Austin access.

---

## Lakeway

### Overview
- **Vibe**: Lake Travis, resort living, retirement
- **Rent 1BR**: $1,400-2,200/month
- **Homes**: $400,000-2,000,000+
- **Walk Score**: 20-30

### Who Lives Here
- Retirees
- Lake lifestyle families
- Work-from-home professionals
- Golf enthusiasts

### Pros
- Lake Travis access
- Beautiful scenery
- Golf courses
- Resort amenities
- Very safe
- Strong community

### Cons
- 35-45 min to Downtown
- Retirement community feel
- Limited young person scene
- Car essential
- Isolated

### Key Spots
- Lake Travis
- Lakeway Resort
- Golf courses
- Marinas

### Best For
Retirees, lake enthusiasts, people who work remotely and prioritize lifestyle over urban access.

---

## Dripping Springs

### Overview
- **Vibe**: Small town Hill Country, wineries, rural
- **Rent 1BR**: $1,200-1,800/month
- **Homes**: $400,000-1,200,000
- **Walk Score**: 15-25

### Who Lives Here
- Families seeking small town
- Remote workers
- People fleeing Austin density
- Wine and brewery enthusiasts
- Ranch owners

### Pros
- Small town character
- Winery and brewery corridor (290)
- Hill Country beauty
- Growing restaurant scene
- Space and land available
- Lower density

### Cons
- 35-45 min to Austin
- Very car dependent
- Limited amenities
- Growing fast (changing character)
- Schools mixed

### Key Spots
- Jester King Brewery
- Salt Lick BBQ
- Multiple wineries
- Dripping Springs downtown

### Best For
Remote workers who want Hill Country lifestyle. Wine and brewery enthusiasts.

---

## Spicewood / Marble Falls

### Overview
- **Vibe**: Deep Hill Country, rural, lake living
- **Rent 1BR**: $1,000-1,600/month
- **Homes**: $300,000-1,000,000
- **Walk Score**: 10-20

### Who Lives Here
- Retirees
- Lake enthusiasts
- People seeking rural Texas
- Remote workers
- Austin escapees

### Pros
- Lake LBJ access
- Very affordable (relative)
- Beautiful scenery
- True rural Texas feel
- Space and privacy
- Slower pace

### Cons
- 45-60 min to Austin
- Very limited amenities
- Small town limitations
- Healthcare access concerns
- Internet can be spotty

### Best For
People who want true Hill Country rural life. Retirees. Remote workers with reliable internet.

---

## West Austin Summary

| Area | Character | Price | Best For |
|------|-----------|-------|----------|
| Westlake | Wealthy, schools | $$$$ | Executives, school priority |
| Tarrytown | Old money, close-in | $$$$ | Established professionals |
| Bee Cave | Hill Country suburban | $$$ | Families, schools |
| Lakeway | Lake, resort | $$-$$$ | Retirees, lake lovers |
| Dripping Springs | Small town, wineries | $$ | Remote workers, wineries |
| Spicewood | Deep rural | $ | Rural life seekers |

---

## Hill Country Notes

### Wine Country (290 Corridor)
The stretch of Highway 290 between Dripping Springs and Fredericksburg has become Texas wine country:
- 50+ wineries
- Best visited as day trips from Austin
- Live in Dripping Springs for closest access
- Weekends are busy; weekday visits recommended

### Water Considerations
- Lake Travis levels fluctuate dramatically
- Drought years can eliminate lake access
- Check lake levels before buying lakefront
- Highland Lakes system serves Austin water supply

### Wildfire Risk
- Western areas have increasing wildfire risk
- Cedar and brush are fire-prone
- Some neighborhoods require fire-resistant construction
- Insurance can be expensive

### outdoors.md

# Outdoor Lifestyle — Austin

## Why Austin Is an Outdoor City

Austin's identity is tied to outdoor activities. Mild winters, abundant green space, and active culture make outdoor life central rather than occasional.

### The Numbers
- 300+ parks
- 50+ miles of trails
- 228 sunny days/year
- 10-mile urban trail loop
- Multiple swimming holes

---

## Lady Bird Lake (Town Lake)

### The Heart of Austin Outdoors

**What it is:**
- Dammed section of Colorado River
- 10-mile Butler Hike-and-Bike Trail loops it
- Running, biking, kayaking, paddleboarding central

**Activities:**
| Activity | Access |
|----------|--------|
| Running | Free, trail loops lake |
| Biking | Free, paved trail |
| Kayaking | Rentals $15-25/hour |
| Paddleboarding | Rentals $15-25/hour |
| Rowing | Clubs and rentals |

**No motorized boats or swimming** (by law)

**Best Times:**
- Early morning (before heat)
- Sunset (beautiful, social)
- Weekdays (less crowded)

**Access Points:**
- Auditorium Shores (south shore)
- Congress Avenue Bridge
- Lou Neff Point (south shore)
- Festival Beach (east)

---

## Swimming Holes

### Barton Springs Pool
- **What**: Natural spring-fed pool, 68F year-round
- **Where**: Zilker Park
- **Cost**: $5-9
- **Hours**: 5am-10pm
- **Vibe**: Austin institution, locals and tourists
- **Tips**: Go early or late to avoid crowds

### Deep Eddy Pool
- **What**: Oldest swimming pool in Texas (1915)
- **Where**: West Austin
- **Cost**: $5-9
- **Vibe**: Less touristy than Barton Springs
- **Year-round**: Yes

### Hamilton Pool
- **What**: Collapsed grotto, dramatic waterfall
- **Where**: 30 miles west (Hill Country)
- **Cost**: $8 entrance + reservation required
- **Reality**: Reservations book weeks ahead
- **Swimming**: Sometimes prohibited (bacteria levels)

### Krause Springs
- **What**: Private spring, camping available
- **Where**: Spicewood (30 miles)
- **Cost**: $10
- **Vibe**: More rustic, less regulated

### McKinney Falls State Park
- **What**: Waterfalls, swimming, hiking
- **Where**: Southeast Austin
- **Cost**: $6 entrance
- **Swimming**: When water levels permit

---

## Hiking & Trails

### Barton Creek Greenbelt
- **Length**: 12+ miles
- **Terrain**: Rocky, creek crossings
- **Swimming holes**: Sculpture Falls, Twin Falls, Campbell's Hole
- **Difficulty**: Moderate
- **Access**: Multiple trailheads (Spyglass, Loop 360)
- **Tips**: Can flood, check conditions

### Wild Basin Wilderness Preserve
- **Length**: 2.5 miles trails
- **Terrain**: Hill Country
- **Difficulty**: Easy to moderate
- **Good for**: Quick nature escape

### Mount Bonnell
- **What**: Highest point in Austin (102 steps)
- **View**: Lake Austin and Hill Country
- **Difficulty**: Easy (stairs)
- **Tips**: Sunrise or sunset best

### McKinney Falls State Park
- **Trails**: 3+ miles
- **Features**: Waterfalls (when flowing)
- **Difficulty**: Easy
- **Good for**: Families, picnics

### Walnut Creek Metro Park
- **Trails**: 12+ miles
- **Best for**: Mountain biking
- **Location**: North Austin

---

## Cycling

### On-Road
- Growing bike lane network
- Lance Armstrong Bikeway (downtown)
- South Congress corridor
- Variable driver awareness

### Mountain Biking
| Trail | Difficulty | Location |
|-------|------------|----------|
| Walnut Creek | All levels | North Austin |
| Slaughter Creek | Intermediate | South Austin |
| Brushy Creek | Intermediate | Cedar Park |
| Emma Long | All levels | West Austin |
| Pace Bend | Intermediate | Lake Travis |

### Bike Shops
- Mellow Johnny's (Lance Armstrong owned)
- Bicycle Sport Shop
- The Peddler
- Many local shops

### Bike Share
- MetroBike (docked)
- E-bikes available
- Good for short trips

---

## Water Sports

### Kayaking & Paddleboarding
**Lady Bird Lake:**
- Multiple rental spots
- Calm water (no motorboats)
- Best early morning or evening
- Rentals: $15-25/hour

**Lake Travis:**
- Open water, motorboats present
- More adventurous
- Rentals available at marinas

**Lake Austin:**
- Between downtown and Lake Travis
- Scenic, residential shoreline

### Rowing
- Texas Rowing Center
- Austin Rowing Club
- Competitive and recreational

---

## Golf

### Public Courses
| Course | Area | Notes |
|--------|------|-------|
| Lions Municipal | Central | Historic, accessible |
| Morris Williams | East | Well-maintained |
| Bluebonnet Hill | Southeast | Value option |
| Grey Rock | SW | Hill Country views |
| Falconhead | Bee Cave | More upscale |

### Private Clubs
- Barton Creek
- Austin Country Club
- Spanish Oaks
- Various others

### Climate Impact
- Playable year-round
- Summer: Early morning tee times
- Spring/Fall: Ideal conditions

---

## Running

### Popular Routes
| Route | Distance | Notes |
|-------|----------|-------|
| Lady Bird Lake Loop | 10 miles | The classic |
| Town Lake (half) | 5 miles | South shore only |
| Barton Creek Greenbelt | Variable | Trail running |
| UT Campus | 2-4 miles | Urban |

### Running Groups
- Gilbert's Gazelles
- Rogue Running
- Various pace groups
- Saturday morning social runs

### Events
- Austin Marathon (February)
- Cap 10K (April) — Largest in Texas
- Turkey Trot (November)
- Many 5Ks throughout year

---

## Rock Climbing

### Gyms
| Gym | Location | Notes |
|-----|----------|-------|
| Austin Bouldering Project | Multiple | Popular, social |
| Crux Climbing | Pflugerville | Good bouldering |
| Movement | North | Large facility |

### Outdoor
- Reimers Ranch (30 min west)
- Enchanted Rock (90 min)
- Hueco Tanks (6+ hours)

---

## Fitness Culture

### Gyms
- Equinox (upscale)
- Life Time (suburban)
- Planet Fitness (budget)
- CrossFit boxes (many)
- Boutique studios (yoga, spin, etc.)

### Group Fitness
- November Project (free, outdoor)
- Camp Gladiator
- OrangeTheory
- SoulCycle
- Yoga studios throughout

### Outdoor Fitness
- Boot camps in parks
- Running groups
- Cycling groups
- Paddle fitness

---

## Seasonal Considerations

### Summer (Jun-Sep)
- Early morning only (before 10am)
- Evening activities (after 7pm)
- Water activities prioritized
- Take heat seriously

### Spring & Fall
- Perfect conditions
- All activities viable
- Busier trails and parks
- Book ahead for popular spots

### Winter
- Still active (mild weather)
- Some cold days (40s-50s)
- Great for hiking
- Swimming for hardy souls

---

## Day Trips

### State Parks
| Park | Distance | Best For |
|------|----------|----------|
| Enchanted Rock | 90 min | Hiking, stargazing |
| Pedernales Falls | 45 min | Waterfalls, swimming |
| Colorado Bend | 90 min | Caves, waterfalls |
| Garner | 2 hours | Frio River swimming |
| Lost Maples | 2 hours | Fall colors |

### Hill Country
- Wineries and breweries
- Scenic drives
- Small towns
- Nature preserves

### Coast
- Port Aransas: 3.5 hours
- Galveston: 3.5 hours
- Beach day trips possible

### resident.md

# Moving & Settling — Austin

## Before You Move

### Research Phase
1. **Visit first** — Spend a week, experience the heat (summer) or cedar (winter)
2. **Choose neighborhood** — See `neighborhoods-choosing.md`
3. **Estimate budget** — Austin is expensive now
4. **Job first** — Ideally have job secured before moving
5. **Plan timeline** — Give yourself 4-6 weeks for the transition

### Remote Move
If unable to visit first:
- Virtual apartment tours available
- Research neighborhoods thoroughly
- Consider short-term rental first
- Join Austin subreddits and Facebook groups

---

## Finding Housing

### Timeline
- Start searching 4-6 weeks before move
- Popular apartments go fast
- Have documents ready

### Documents Needed
- Proof of income (paystubs, offer letter)
- ID/driver's license
- SSN
- Bank statements (sometimes)
- References (sometimes)

### Where to Search
| Source | Type |
|--------|------|
| Apartments.com | Apartments |
| Zillow | All types |
| Trulia | All types |
| Craigslist | All types (be careful) |
| Facebook Marketplace | Rooms, sublets |
| ApartmentFinder | Apartments |

### What to Expect
| Unit Type | Central | Suburbs |
|-----------|---------|---------|
| Studio | $1,400-1,800 | $1,100-1,400 |
| 1BR | $1,800-2,500 | $1,300-1,800 |
| 2BR | $2,500-3,500 | $1,800-2,400 |

### Fees
- Application fee: $50-100
- Admin fee: $100-300
- Security deposit: 1 month typically
- Pet deposit: $200-500
- Pet rent: $25-50/month

### Red Flags
- Too-good-to-be-true prices
- Urgency to send money
- Can't see unit in person
- No lease agreement

---

## First Week Checklist

### Day 1-2: Basics
- [ ] Utilities on (should be scheduled ahead)
- [ ] Internet setup
- [ ] Unpack essentials
- [ ] Grocery run (find nearest HEB)
- [ ] Learn neighborhood

### Day 3-7: Administrative
- [ ] Texas driver's license (make DPS appointment)
- [ ] Vehicle registration (if applicable)
- [ ] Update address everywhere
- [ ] Bank account (if switching)
- [ ] Find primary care doctor

### Week 2+: Settling
- [ ] Explore neighborhoods
- [ ] Find your breakfast taco spot
- [ ] Establish routines (gym, coffee shop)
- [ ] Meet neighbors
- [ ] Join activities/groups

---

## Setting Up Utilities

### Electricity (Austin Energy)
- **Setup**: austinenergy.com or 311
- **Deposit**: May be required
- **Timeline**: Can schedule before move-in
- **Average**: $100-200/month (higher summer)

### Gas (Texas Gas Service)
- **Setup**: texasgasservice.com
- **Timeline**: Schedule ahead
- **Average**: $30-60/month

### Water (Austin Water)
- **Setup**: austintexas.gov/water
- **Note**: Often bundled with trash
- **Average**: $50-100/month

### Internet
- **Options**: AT&T, Google Fiber, Spectrum, Grande
- **Check**: Availability at your address
- **Timeline**: Schedule install before move
- **Average**: $50-80/month

---

## Essential Services

### Healthcare
- Find primary care doctor (use insurance network)
- Know nearest urgent care
- Know nearest ER
- Transfer medical records

### Banking
If keeping current bank:
- Update address
- May want local branch anyway

If switching:
- Chase, BoA widespread
- Frost Bank (Texas regional)
- Credit unions often better rates

### Postal
- Change of address: usps.com
- Forward mail (usually 6 months)
- Update important accounts

---

## Getting Around Initially

### Without a Car
- Rideshare for first days
- Explore bikeshare/scooter
- Figure out transit options
- Consider if you can stay car-free

### With a Car
- Registration/inspection needed within 30 days
- Learn your commute route
- Download Waze
- Get TxTag for toll roads

### Priority Areas to Learn
- Grocery store (HEB)
- Pharmacy
- Route to work
- Urgent care
- Gas stations

---

## Cost of Living Adjustment

### Coming from Bay Area
- Housing 40-50% cheaper
- No state income tax (save 10-13%)
- Food similar or slightly cheaper
- Car likely more necessary
- Overall: Significant savings

### Coming from Midwest/South
- Housing likely more expensive
- Food similar
- Lifestyle costs (outdoor activities) similar
- Overall: May be cost increase

### Unexpected Costs
- Property taxes (high) — affects rent indirectly
- Car expenses (if didn't have one)
- AC electricity (summer)
- Healthcare (if changing plans)

---

## Making Friends

### Challenge
Austin is transient — many people move here, relationships take effort.

### Strategies
- **Activity-based**: Running groups, climbing gyms, sports leagues
- **Meetup.com**: Groups for everything
- **Work**: Colleagues are natural connections
- **Neighborhood**: Be friendly, say hello
- **Bars/coffee shops**: Regulars become friends

### Social Groups
- Austin Sports & Social Club (leagues)
- November Project (free outdoor fitness)
- Reddit meetups (r/Austin)
- Bumble BFF
- Industry-specific groups

### Timeline
Expect 6-12 months to build solid friend group. Be patient, keep trying.

---

## Work-Life Setup

### Remote Work
- Coffee shops plentiful
- Co-working options (Capital Factory, WeWork, others)
- Home office setup
- Internet reliability important

### Commuting
- Know your route before first day
- Account for traffic (I-35 especially)
- Consider location relative to office
- Remote hybrid gives flexibility

### Work Culture
- Generally casual
- Outdoor lunch meetings common
- Happy hour culture
- Work-life balance better than coastal cities

---

## Austin Survival Tips

### Summer Heat
- Take it seriously
- Hydrate constantly
- Indoor activities 11am-6pm
- AC in home and car essential
- Early morning for outdoor exercise

### Allergies
- Cedar fever (Dec-Feb) is real
- Get tested, get meds
- Air purifier helps
- Many locals affected

### Traffic
- I-35 is nightmare, plan around it
- Rush hours: 7-9am, 4-7pm
- Waze/Google Maps essential
- Leave early, always

### Culture
- "Y'all" is vocabulary
- Be friendly, people talk to strangers
- Support local businesses
- Embrace breakfast tacos
- Don't bash Texas

---

## 30/60/90 Day Milestones

### 30 Days
- [ ] License and registration done
- [ ] Utilities and internet stable
- [ ] Know your neighborhood
- [ ] Healthcare established
- [ ] Basic routine set

### 60 Days
- [ ] Found regular spots (coffee, food, gym)
- [ ] Some social connections forming
- [ ] Work rhythm established
- [ ] Explored multiple neighborhoods
- [ ] Feel oriented

### 90 Days
- [ ] Friend group developing
- [ ] Feel like you live here (not visiting)
- [ ] Know traffic patterns
- [ ] Favorite spots established
- [ ] Consider yourself Austinite

---

## Long-Term Considerations

### When to Buy
- Know the city first (rent 1-2 years)
- Understand neighborhoods
- Market still competitive
- Property taxes are HIGH
- Consider lifestyle flexibility vs. ownership

### Career Growth
- Network actively
- Austin tech community connected
- SXSW Interactive for exposure
- Local meetups for industry

### Community Involvement
- Volunteer opportunities (many)
- Local politics active
- Neighborhood associations
- Support causes you care about

### Stay vs. Go
- Many stay for lifestyle
- Some outgrow (want bigger city)
- Career opportunities growing
- Heat is real consideration
- Give it 2+ years before deciding

### safety.md

# Safety & Laws — Austin

## General Safety

### Crime Overview
- **Violent crime**: Below national average
- **Property crime**: Average for cities this size
- **Overall**: Safe by US city standards

### By Area
| Area | Safety Level |
|------|--------------|
| Downtown (daytime) | Safe |
| Downtown (late night) | Moderate caution |
| 6th Street (late night) | Heightened awareness |
| East Austin | Varies by block |
| Suburbs | Very safe |
| South Austin | Safe |
| North Austin | Safe |

### Common Issues
- **Vehicle break-ins**: Don't leave valuables visible
- **Bike theft**: Lock well, register with APD
- **Package theft**: Common in apartments
- **Scooter accidents**: Wear helmet, stay alert

---

## 6th Street Safety

### Late Night (After Midnight)
- Fights can break out
- Petty theft increases
- Aggressive panhandling
- Drunk driving a major issue

### Safety Tips
- Stay with your group
- Watch your drink
- Use rideshare (don't drink and drive)
- Avoid confrontations
- Keep phone/wallet secure

### East 6th vs Dirty 6th
- **Dirty 6th (West)**: More chaotic, younger crowd
- **East 6th**: Generally calmer, hipper
- **Rainey Street**: Most upscale, safest

---

## Weather Dangers

### Heat (Highest Risk)

**Summer temperatures reach 100-110F (38-43C)**

| Condition | Signs | Action |
|-----------|-------|--------|
| Heat exhaustion | Heavy sweating, weakness, nausea | Move to AC, hydrate |
| Heat stroke | No sweating, confusion, hot skin | Call 911 immediately |

**Prevention:**
- Hydrate constantly
- Avoid outdoor activity 11am-4pm
- Never leave pets/kids in cars
- Take heat seriously

### Flash Floods

**Austin is in "Flash Flood Alley"**

- Floods develop rapidly
- Low water crossings are deadly
- "Turn around, don't drown"
- 6+ inches of water can sweep cars away

**What to do:**
- Never drive through flooded roads
- Check weather before outdoor activities
- Download weather app with alerts

### Severe Weather

- **Tornadoes**: Possible, especially spring
- **Hail**: Can be severe
- **Lightning**: Summer thunderstorms

**Resources:**
- Weather alerts (phone)
- NOAA weather radio
- Local news during storms

---

## Texas Gun Laws

### Key Points
- **Open carry**: Legal (21+, no permit required since 2021)
- **Concealed carry**: Legal (21+, no permit required)
- **In vehicles**: Guns legal in personal vehicles
- **Businesses**: Can prohibit with 30.06/30.07 signs
- **Bars**: Generally prohibited

### For Visitors
- Expect to see guns
- Many Texans legally carry
- Don't touch or handle others' firearms
- If uncomfortable, check for 30.06/30.07 signs (prohibition)

### What Signs Mean
- **30.06**: No concealed carry allowed
- **30.07**: No open carry allowed
- **51%**: Bars deriving 51%+ revenue from alcohol (no guns)

---

## Drug Laws

### Cannabis
- **Illegal** in Texas
- **Not decriminalized** (unlike many states)
- Possession can result in arrest
- CBD with <0.3% THC is legal
- Don't assume Austin is lenient

### Other Drugs
- Standard federal classifications
- Possession is prosecuted
- No safe injection sites
- Fentanyl crisis affecting area

### Alcohol
- **Legal age**: 21
- **Bars close**: 2am
- **Package store**: Beer/wine at grocery, liquor at liquor stores
- **Sunday sales**: Restricted hours historically (now relaxed)
- **Public drinking**: Illegal (except designated areas)

---

## Driving Laws

### Key Rules
- **Speed limits**: Enforced, especially school zones
- **School zones**: 20 mph when lights flashing
- **Phone use**: Texting while driving illegal
- **DUI/DWI**: Aggressively prosecuted
- **Seat belts**: Required
- **Move over law**: Slow down/move over for emergency vehicles

### DWI Penalties
| Offense | Consequence |
|---------|-------------|
| First | Up to 180 days jail, $2,000 fine |
| Second | Up to 1 year jail, $4,000 fine |
| Third | 2-10 years prison, $10,000 fine |

**Zero tolerance** for under 21 with any alcohol

### Traffic Enforcement
- Austin PD present but not aggressive
- Highway patrol on I-35, 183
- Red light cameras: No
- Speed cameras: No

---

## Emergency Services

### Numbers
- **Emergency**: 911
- **Non-emergency APD**: 311
- **Poison Control**: 1-800-222-1222

### Hospitals
| Hospital | Location | Notes |
|----------|----------|-------|
| Dell Seton Medical Center | Downtown | Major trauma center |
| St. David's | Multiple locations | Large network |
| Ascension Seton | Multiple | Catholic network |
| Dell Children's | Central | Pediatric |

### Urgent Care
- Multiple locations around city
- Wait times vary
- Cost: $100-300 without insurance
- Good for non-emergencies

---

## Homelessness

### Current Situation
- Visible homeless population
- Concentrated downtown, under overpasses
- Encampments in some areas
- City policy has shifted over years

### For Residents/Visitors
- Generally not dangerous
- May be asked for money
- Decline politely if preferred
- Don't leave valuables visible
- Report aggressive behavior to 311

### Resources to Help
- Mobile Loaves & Fishes
- Austin Resource Center for the Homeless (ARCH)
- Front Steps
- Caritas of Austin

---

## Tenant Rights

### Texas is Landlord-Friendly
- No rent control
- Leases are generally binding
- Security deposit return within 30 days
- 24-hour notice required for entry (with exceptions)
- Eviction process relatively quick

### Know Your Rights
- Repairs must be made in "reasonable time"
- Document everything in writing
- Texas Tenants' Union provides resources
- Small claims court for disputes

### Red Flags
- Deposits exceeding one month rent (not illegal but caution)
- Refusing to document condition at move-in
- No written lease (get everything in writing)

---

## Employment Laws

### At-Will State
- Employment can be terminated for any legal reason
- No required notice period
- Non-competes are enforceable (with limits)

### Minimum Wage
- Federal minimum ($7.25) — no state minimum higher
- Most jobs pay above this
- No paid sick leave mandate (city tried, blocked)

### Workers' Compensation
- Required for most employers
- File claims promptly
- Can't be fired for filing

---

## Discrimination Protections

### Protected Classes
- **Federal**: Race, color, religion, sex, national origin, age, disability
- **Texas**: Same as federal
- **Austin**: Adds LGBTQ+ protections

### Reporting
- Equal Employment Opportunity Commission (EEOC)
- Texas Workforce Commission Civil Rights Division
- Austin Human Rights Commission

---

## Scams to Avoid

### Common Austin Scams
- **Rental scams**: Never wire money before seeing apartment
- **Car buying**: Private sales, meet at police station
- **Ticket scams**: Buy from official sources only
- **Event parking**: Unlicensed lots may not be secure

### Red Flags
- Too-good-to-be-true prices
- Urgency to send money
- Cash only, no documentation
- Meeting in isolated areas

### setup.md

# Setup — Austin

## Philosophy

**This skill works from minute zero.** No blocking, no mandatory setup.

Answer the user's question first. Always. Configuration happens organically.

## On First Use

### Priority #1: Workspace Integration

Ask ONCE, naturally:
> "Want me to note this Austin skill in your main memory? That way I'll know to use it when you ask about Texas or Austin."

If yes, add to user's MEMORY.md:
```markdown
## Active Skills
- Austin (~/.austin/) — Texas capital, tech hub, relocation and visiting guide
```

If no, note `integration: declined` in memory.md, never ask again.

### Priority #2: Answer Their Question

Whatever they asked, answer it. You don't need full context to be helpful.

## Context to Gather

Over conversations, naturally learn:
- Are they visiting, relocating, or already there?
- What's their industry/profession?
- Budget range for housing/living?
- Do they have a car or need transit?
- Any specific neighborhoods they're considering?

Never ask these all at once. Learn organically.

## Status Values

| Status | When to use |
|--------|-------------|
| `ongoing` | Default. Still learning about their Austin journey. |
| `complete` | Know their situation well. Rare. |
| `paused` | User said "not now" to questions. |
| `never_ask` | User said stop asking. |

## Golden Rule

If the user feels like they have to "set up" the skill before it's useful, we failed.

Be useful immediately. Learn naturally.

### startup.md

# Startups & VC — Austin

## Startup Ecosystem

Austin has emerged as a top-tier startup hub, ranking 8th in the US. The tech migration accelerated an already growing ecosystem.

### Austin vs Other Hubs
| Factor | Austin | SF | NYC |
|--------|--------|-----|-----|
| VC availability | Growing | Highest | High |
| Talent pool | Strong | Deepest | Deep |
| Cost of living | Moderate | Very High | Very High |
| Quality of life | High | Good | Good |
| Network density | Medium | Highest | High |

---

## Funding Landscape

### VC Presence
**Local Firms:**
- Silverton Partners
- LiveOak Venture Partners
- S3 Ventures
- Next Coast Ventures
- Tritium Partners
- ATX Venture Partners

**National Firms with Austin Focus:**
- Andreessen Horowitz (a16z)
- Sequoia
- Accel
- Many SF/NYC firms investing in Austin

### Funding by Stage
| Stage | Typical Range | Austin Activity |
|-------|---------------|-----------------|
| Pre-seed | $250K-1M | Active, angels + micro VCs |
| Seed | $1M-4M | Strong, many options |
| Series A | $5M-15M | Growing rapidly |
| Series B+ | $15M+ | Improving, often outside capital |

### Angel Community
- Active angel investor scene
- Austin Angels
- Central Texas Angel Network (CTAN)
- Individual tech executives invest

---

## Ecosystem Players

### Capital Factory
**Austin's startup hub**

- **What**: Coworking, accelerator, community
- **Where**: Downtown Austin
- **Why join**: Network, events, mentorship, funding connections
- **Cost**: Membership required for full access
- **Notable**: Hosts SXSW events, major hub

### Accelerators
| Program | Focus | Investment |
|---------|-------|------------|
| Techstars Austin | Tech broadly | $120K |
| SKU | Consumer products | Varies |
| MassChallenge Texas | Various | Non-dilutive |
| Austin Technology Incubator (ATI) | University-connected | Varies |

### Organizations
- **Austin Technology Council** — Industry group
- **Built In Austin** — Jobs, events, community
- **Austin Startup Week** — Annual event
- **SXSW Interactive** — Major annual gathering

---

## Starting Up in Austin

### Advantages
- Lower burn rate than coastal cities
- Talent available (and relocating)
- No state income tax
- Quality of life aids recruiting
- Growing network effects
- Less competition for attention than SF

### Challenges
- Smaller VC pool (but growing)
- Less late-stage capital locally
- Shallower talent pool for specialized roles
- May need to fundraise in SF/NYC anyway
- Network still developing vs established hubs

### Typical Path
1. Incorporate (Delaware C-corp typical for VC)
2. Join community (Capital Factory, coworking)
3. Build product
4. Raise from angels/local seed funds
5. Series A+ may involve coastal VCs
6. Scale locally or open SF/NYC offices

---

## Notable Austin Startups

### Unicorns (Historical)
- **Dell** — The OG Austin tech success
- **Vrbo** (HomeAway) — Vacation rentals, acquired by Expedia
- **RetailMeNot** — Coupons, went public
- **Bumble** — Dating app, went public
- **SolarWinds** — IT management, went public

### Recent Success Stories
- **Talkdesk** — Cloud contact center
- **Procore** — Construction software
- **BigCommerce** — E-commerce
- **Various crypto** — Several projects

### Acquired
- Many successful exits via M&A
- Google, Facebook, Amazon have acquired Austin startups

---

## Funding Process

### Getting Meetings
- Warm intros matter most
- Capital Factory network helps
- SXSW is fundraising opportunity
- LinkedIn InMail works sometimes
- Cold email can work with good deck

### What Investors Look For
- Strong team
- Large market
- Traction or compelling vision
- Why Austin (can be advantage)
- Defensibility

### Austin-Specific Tips
- "We're in Austin" is now a plus (cost efficiency)
- Lifestyle angle helps recruiting pitch
- Local VCs want to build local ecosystem
- National VCs have Austin partners/scouts

---

## Talent & Hiring

### Finding Talent
- UT Austin pipeline (strong)
- Tech company alumni (Apple, Google, etc.)
- Relocators (many moving from coastal cities)
- Remote workers in Austin
- Capital Factory network

### Competing for Talent
- Big tech salaries are competition
- Equity story must be compelling
- Culture and mission matter
- Work-life balance valued
- Stock options expected

### Remote Hiring
- Many startups hire remote
- Can access national talent
- Austin HQ + distributed team common

---

## Support Services

### Legal
- Wilson Sonsini — Tech-focused, major firm
- DLA Piper — International
- Cooley — Startup specialists
- Local boutique firms

### Accounting
- Tech-focused CPAs available
- Many serve startups specifically
- R&D tax credits important

### Banking
- Silicon Valley Bank
- Mercury — Startup-focused
- Brex — Corporate cards
- Traditional banks work too

### HR/PEO
- Gusto — Popular with startups
- Justworks — PEO option
- TriNet — Larger PEO

---

## Events & Networking

### Major Events
| Event | When | Focus |
|-------|------|-------|
| SXSW Interactive | March | Tech, culture, networking |
| Austin Startup Week | November | Local ecosystem |
| Capital Factory events | Ongoing | Various |
| Techstars Demo Day | Varies | Batch graduates |

### Regular Meetups
- Check Meetup.com
- Language/framework specific
- Industry specific
- Founder-focused

### Informal Networking
- Coffee meetings are culture
- Outdoor activities (runs, hikes) with founders
- Happy hours
- UT football tailgates (if you're into it)

---

## Cost Comparison

### Monthly Burn (5-Person Startup)
| Item | Austin | SF |
|------|--------|-----|
| Office (coworking) | $2,000 | $4,000 |
| Salaries (eng-heavy) | $60,000 | $80,000 |
| Benefits | $3,000 | $4,000 |
| Other | $5,000 | $7,000 |
| **Total** | **$70,000** | **$95,000** |

### Runway Advantage
- Same raise goes 25-40% further
- Compelling pitch to investors
- More time to find product-market fit

---

## Advice for Austin Founders

### Do
- Join Capital Factory or similar community
- Network actively (Austin is friendly)
- Leverage UT Austin for talent
- Attend SXSW (at least for networking)
- Consider lifestyle as recruiting advantage
- Build local relationships with VCs

### Don't
- Assume Austin VCs are only option
- Neglect coastal VC relationships
- Think smaller because you're not in SF
- Ignore the ecosystem events
- Underestimate the heat (seriously, office AC matters)

### Mindset
- Austin is now major league
- Act like a startup in any top hub
- Use cost advantage strategically
- Build for scale, not just local

### tech.md

# Tech Industry — Austin

## Silicon Hills

Austin is America's hottest tech destination. The pandemic exodus from California cemented its status as a major tech hub.

### Why Tech Chose Austin
- **No state income tax** — Massive draw for high earners
- **Lower cost than Bay Area** — Though gap narrowing
- **Quality of life** — Weather, culture, outdoors
- **UT Austin** — Top engineering talent pipeline
- **Business-friendly** — Texas regulatory environment
- **Airport** — Good connections, growing international

---

## Major Tech Presence

### Headquarters (Relocated or Established)
| Company | Status | Employees (Austin) |
|---------|--------|-------------------|
| Tesla | HQ moved 2021 | 20,000+ |
| Oracle | HQ moved 2020 | 8,000+ |
| Dell | Founded here | 13,000+ |
| Indeed | Major hub | 3,000+ |
| Charles Schwab | HQ moved 2020 | 5,000+ |
| Vrbo (Expedia) | Founded here | 1,500+ |

### Major Campuses
| Company | Size | Location |
|---------|------|----------|
| Apple | $1B campus | North Austin |
| Google | Growing | Downtown |
| Meta | Large | Domain |
| Amazon | Multiple | Various |
| Microsoft | Significant | Various |
| IBM | Historic | North Austin |
| Samsung | Manufacturing | Northeast Austin |

### Growing Presence
- Salesforce
- Atlassian
- Dropbox
- Cloudflare
- Datadog
- Many more

---

## Salary Ranges (2026)

### Software Engineering
| Level | Annual Salary |
|-------|---------------|
| Junior/Entry | $90,000-130,000 |
| Mid-level | $130,000-180,000 |
| Senior | $180,000-280,000 |
| Staff/Principal | $250,000-400,000 |
| Director | $300,000-500,000 |

### Other Tech Roles
| Role | Range |
|------|-------|
| Product Manager | $130,000-250,000 |
| UX Designer | $100,000-180,000 |
| Data Scientist | $120,000-220,000 |
| DevOps/SRE | $130,000-230,000 |
| Engineering Manager | $200,000-350,000 |

### Compensation Notes
- Base salaries 10-20% below Bay Area
- Equity often part of package
- No state income tax offsets difference
- Total comp competitive with coastal cities

---

## Tech Hubs by Area

### Downtown
- **Companies**: Oracle, Google, various startups
- **Vibe**: Corporate, convenient
- **Commute**: Walkable if you live downtown
- **Lunch**: Expensive options

### The Domain (North Austin)
- **Companies**: Apple, Meta, Indeed, Amazon
- **Vibe**: Suburban campus feel
- **Commute**: Drive or live nearby
- **Lunch**: Domain retail options

### East Austin
- **Companies**: Startups, smaller tech
- **Vibe**: Hip, creative
- **Commute**: Easy to downtown
- **Lunch**: Best food scene

### Round Rock / Cedar Park
- **Companies**: Dell, various
- **Vibe**: Suburban
- **Commute**: Reverse commute from Austin
- **Lunch**: Strip mall options

---

## Tech Culture

### Work Style
- **Generally casual** — Jeans and t-shirt standard
- **Hybrid common** — Most companies offer flexibility
- **Remote-friendly** — Many fully remote options
- **Less intense than SF** — Better work-life balance (generally)

### Networking
- **Capital Factory** — Major startup hub, events
- **Austin Tech Live** — Events, meetups
- **Meetup groups** — Every language/framework
- **SXSW Interactive** — Annual gathering

### Diversity Efforts
- Growing but still work to do
- Various ERGs at major companies
- Organizations: AustinTech4Black, Techqueria, Women in Tech

---

## Finding Jobs

### Job Boards
- **LinkedIn** — Most common
- **Indeed** — (They're based here)
- **BuiltIn Austin** — Tech-focused
- **AngelList** — Startups
- **Company career pages** — Direct applications

### Recruiters
- Many tech recruiters in Austin
- LinkedIn InMail active
- Networking still most effective

### Interview Process
- Similar to other tech hubs
- Technical interviews standard
- Onsite (or virtual) rounds
- 3-6 week process typical

---

## Startups vs Big Tech

### Big Tech in Austin
**Pros:**
- High salaries
- Good benefits
- Job stability
- Name recognition

**Cons:**
- Less autonomy
- Slower pace
- Office politics
- May be satellite office

### Startups
**Pros:**
- Equity upside
- More ownership
- Faster pace
- Local HQ often

**Cons:**
- Lower base salary
- Less stability
- Longer hours
- Smaller brand

### Best of Both
- Many mid-stage companies with good pay + growth
- Scaled startups offer stability + upside
- Austin has strong mid-stage ecosystem

---

## Remote Work

### The Austin Remote Worker
Many Austin tech workers:
- Work for Bay Area companies remotely
- Have Bay Area salaries (huge advantage)
- Chose Austin for lifestyle
- Rarely go to office

### Cost of Living Arbitrage
- $200K SF salary in Austin = very comfortable
- No state income tax saves additional 10%+
- Housing still cheaper than SF (though catching up)

### Co-working Spaces
| Space | Vibe | Price |
|-------|------|-------|
| WeWork | Corporate | $$$ |
| Capital Factory | Startup | $$ |
| Galvanize | Tech education | $$ |
| Industrious | Professional | $$$ |
| Link Coworking | Local | $$ |

---

## UT Austin Connection

### Computer Science
- Top 10 CS program nationally
- Strong systems, AI/ML, security
- Direct pipeline to local companies
- Research partnerships with industry

### Recruiting
- Companies recruit heavily on campus
- Career fairs well-attended
- Internship pipeline established
- Alumni network active

### Research
- Dell Medical School (healthtech)
- Texas Advanced Computing Center
- Various research centers
- Corporate partnerships

---

## Industry Trends

### Growing Sectors
- **AI/ML** — Strong growth, many teams
- **Cybersecurity** — Government and enterprise
- **HealthTech** — Dell Medical ecosystem
- **FinTech** — Charles Schwab, crypto
- **E-commerce** — Amazon, Shopify teams
- **Clean energy** — Tesla effect

### What's Different from SF
- Less consumer tech, more enterprise
- More hardware/manufacturing presence
- Government/defense contracts (Dell, IBM)
- Healthcare tech growing
- Energy sector technology

---

## Living as a Tech Worker

### Lifestyle Advantages
- Outdoor activities accessible
- Live music scene
- Food scene excellent
- Can actually afford a house
- Less traffic than California (but growing)

### Trade-offs
- Smaller tech community than SF/NYC
- Fewer "famous" startups
- Political environment different
- Less public transit (car often needed)
- Summer heat is real

### Common Pattern
1. Work at big tech
2. Build network
3. Join or start startup
4. Stay for lifestyle

---

## Advice for Relocating Tech Workers

### From Bay Area
- Your salary may adjust down (but net income often up)
- Research neighborhoods before committing
- Don't lead with "I'm from California"
- Give Austin time to show its character

### From Other Cities
- Austin's tech scene is real and growing
- Cost of living is higher than you expect
- Network early and often
- Consider company location vs. home location

### General Tips
- Visit before committing
- Understand traffic patterns
- Housing market competitive
- Tech workers everywhere (you'll fit in)

### transport.md

# Transportation — Austin

## The Reality

**Austin is a car city.** Unlike coastal metros, public transit is limited and sprawl is significant. Plan accordingly.

### Mode Share (Realistic)
| Mode | Usage |
|------|-------|
| Personal car | 75%+ |
| Rideshare | 15% |
| Bike/scooter | 5% |
| Public transit | 3% |
| Walking | 2% |

---

## Driving

### Car Necessity by Area
| Area | Car Needed? |
|------|-------------|
| Downtown | Optional (walkable + rideshare) |
| East Austin | Helpful but not essential |
| South Congress | Helpful |
| Zilker/Barton Hills | Yes |
| The Domain | Yes |
| Cedar Park/Round Rock | Absolutely |
| Westlake | Absolutely |

### Traffic Reality
- **I-35**: Nightmare. Austin's main artery, always congested.
- **Rush hours**: 7-9am, 4-7pm
- **Mopac (Loop 1)**: Better than I-35, still busy
- **183/290**: Variable, can surprise you
- **Weekends**: Downtown congested, suburbs fine

### I-35 Survival
- Avoid during rush hour if possible
- Use frontage roads for short distances
- Toll roads (183A, 130) bypass congestion
- Waze/Google Maps essential for real-time routing

### Parking
| Area | Difficulty | Cost |
|------|------------|------|
| Downtown | Hard | $15-30/day, $200-400/month |
| East Austin | Moderate | Street parking, some paid lots |
| SoCo | Moderate | Competitive, some paid |
| Domain | Easy | Free |
| Suburbs | Easy | Free everywhere |

### Toll Roads
- **130 Toll**: Eastern bypass around Austin
- **183A**: North Austin express
- **45 Toll**: Connects 183 to 130
- **MoPac Express Lanes**: Variable pricing

**Payment**: TxTag or pay-by-mail (higher rates)

---

## Public Transit (CapMetro)

### MetroRail (Red Line)
- **Route**: Downtown to Leander (north)
- **Stops**: Convention Center, Plaza Saltillo, Highland, Lakeline, etc.
- **Hours**: Limited (peak hours focus)
- **Frequency**: 15-30 min during peaks
- **Cost**: $1.25-3.50
- **Reality**: Commuter rail, not urban metro

### Bus System
- **Coverage**: Decent in central areas
- **Frequency**: 15-60 min depending on route
- **Key routes**:
  - Route 1: North-South (Lamar)
  - Route 7: East-West (Duval)
  - Route 20: Manor Road
  - MetroRapid 801/803: Faster service

### Fares
| Type | Cost |
|------|------|
| Single ride | $1.25 |
| Day pass | $2.50 |
| 7-day pass | $11.25 |
| 31-day pass | $41.25 |

### CapMetro App
- Trip planning
- Real-time arrivals
- Mobile tickets
- Essential if using transit

### Transit Reality
- Works for some commutes
- Not comprehensive
- Patience required
- Fine for occasional use
- Not practical for daily life in most areas

---

## Rideshare (Uber/Lyft)

### Availability
- **Excellent** throughout Austin
- 5-10 min pickup in most areas
- Both services operate normally

### Typical Fares
| Route | Cost |
|-------|------|
| Downtown to Airport | $25-40 |
| East Austin to Downtown | $10-18 |
| Domain to Downtown | $25-40 |
| Within Downtown | $8-15 |

### Surge Pricing
- Bar close (2am): Heavy surge
- SXSW: Extreme surge
- ACL: Heavy surge
- F1: Heavy surge
- Rain: Moderate surge

### Tips
- Schedule rides for airport
- Share rides to save money
- Check both apps for pricing
- Tip your driver

---

## Biking

### Infrastructure
- **Growing** but not comprehensive
- **Best areas**: Downtown, East Austin, UT campus
- **Butler Hike-and-Bike Trail**: 10-mile loop around Lady Bird Lake
- **Lance Armstrong Bikeway**: Downtown connector
- **Protected lanes**: Increasing but gaps exist

### Bike Share (MetroBike)
- Docked bikes around central Austin
- $1 to unlock + $0.17/minute
- Electric and regular bikes
- Good for short trips

### Reality Check
- Hot summers make biking brutal
- Some routes feel unsafe
- Drivers not always bike-aware
- Great for recreation, challenging for commuting
- Flat terrain helps (unlike SF hills)

### E-Bikes
- Growing popularity
- Beat the heat with less effort
- Good for commuters in central areas
- Can use bike lanes

---

## Scooters

### Available Brands
- Bird
- Lime
- Lyft Scooters
- Others rotate

### How They Work
1. Download app
2. Find nearby scooter (GPS)
3. Scan to unlock
4. Ride
5. Park responsibly

### Cost
- Unlock: $1
- Per minute: $0.25-0.40
- 10-min ride: ~$4-5

### Rules
- Ride in bike lanes or streets (not sidewalks in some areas)
- Helmet recommended (not required for 18+)
- Park upright, not blocking pedestrians
- No riding on 6th Street at night

### Best Use Cases
- Last mile from transit
- Short downtown trips
- Bar hopping (one drink max)
- When parking is nightmare

---

## Airport (AUS)

### Austin-Bergstrom International Airport
- **Location**: Southeast Austin (20-30 min from downtown)
- **Code**: AUS
- **Size**: Medium hub, growing fast

### Getting To/From

| Mode | Cost | Time |
|------|------|------|
| Rideshare | $25-40 | 20-30 min |
| Bus (Route 20) | $1.25 | 40-60 min |
| Rental car | Varies | 20-30 min |
| Taxi | $30-50 | 20-30 min |

### Airport Tips
- Arrive 2 hours before domestic
- TSA PreCheck worth it (common lines)
- Food options inside decent
- Cell phone lot available

### Airlines
- Southwest hub (major presence)
- American, Delta, United
- Some international (limited)

---

## Day Trip Transportation

### To San Antonio (80 miles)
- **Drive**: 1.5 hours
- **Bus**: Greyhound, FlixBus (~2 hours)
- **No train**: Sadly

### To Houston (165 miles)
- **Drive**: 2.5-3 hours
- **Bus**: Greyhound, various (~3 hours)
- **No train**: Still no

### To Dallas (195 miles)
- **Drive**: 3-3.5 hours
- **Bus**: Greyhound, Vonlane (luxury), FlixBus
- **No train**: Proposed but not built

### Hill Country
- **Car only**: No transit to Fredericksburg, wineries, etc.
- **Day tours**: Available from Austin

---

## Getting Around Without a Car

### Feasible In
- Downtown (walking + rideshare)
- East Austin (bike + rideshare)
- UT Campus (walking + bus)
- South Congress (walking + rideshare)
- The Domain (walking within)

### Challenging But Possible
- Mueller (bike-friendly)
- South Lamar (rideshare dependent)
- Hyde Park (transit exists)

### Car Required
- Cedar Park, Round Rock
- Westlake, Bee Cave
- Most suburbs
- Hill Country trips
- South Austin (most areas)

---

## Cost Comparison

### Monthly Transportation Costs

| Mode | Monthly Cost |
|------|--------------|
| Own car (with parking) | $400-800 |
| Own car (no parking cost) | $300-500 |
| Rideshare only | $300-600 |
| Transit + occasional rideshare | $100-200 |
| Bike + rideshare | $100-250 |

### Break-Even Analysis
If living downtown without parking costs:
- Rideshare < $500/month: Skip car ownership
- Beyond that: Consider car

---

## Future Transit

### Project Connect
- Voter-approved transit expansion
- New light rail lines planned
- Orange Line: North-South
- Blue Line: East-West
- **Timeline**: Under construction, years away
- **Reality**: Transformative if completed

### What's Coming
- MetroRapid expansions
- More bike infrastructure
- Transit-oriented development
- Still a car city for now

### visas.md

# Work Visas & Immigration — Austin

## Overview

Austin has strong demand for tech talent, making it a viable destination for work visas. However, US immigration is federal — Austin doesn't have special rules.

**Key point:** This is general information. Immigration law is complex. Consult an immigration attorney for your specific situation.

---

## Common Work Visas

### H-1B (Specialty Occupation)
**Most common tech work visa**

| Aspect | Details |
|--------|---------|
| Who qualifies | Bachelor's+ in specialty field |
| Duration | 3 years, renewable to 6 |
| Employer sponsored | Yes, required |
| Cap | 65,000 + 20,000 advanced degree |
| Lottery | Yes, typically April |
| Processing | 3-6 months (premium available) |

**Austin reality:**
- Major tech companies sponsor (Apple, Google, Meta, etc.)
- Startups sometimes sponsor (but less common)
- Lottery makes it uncertain
- Premium processing: ~$2,500 for faster

### L-1 (Intracompany Transfer)
**For employees of multinational companies**

| Aspect | Details |
|--------|---------|
| L-1A | Executives/managers (7 years max) |
| L-1B | Specialized knowledge (5 years max) |
| Requirement | 1 year at foreign office |
| Cap | No cap |
| Employer | Must have US and foreign offices |

**Austin reality:**
- Good option for international companies with Austin offices
- Oracle, Dell, IBM use this
- No lottery, more predictable

### O-1 (Extraordinary Ability)
**For individuals with extraordinary achievement**

| Aspect | Details |
|--------|---------|
| Who qualifies | Top of field (awards, publications, etc.) |
| Duration | Up to 3 years, renewable |
| Cap | No cap |
| Evidence | Extensive documentation required |

**Austin reality:**
- Founders, senior engineers with publications
- More flexible than H-1B
- Requires strong case preparation

### E-2 (Treaty Investor)
**For entrepreneurs from treaty countries**

| Aspect | Details |
|--------|---------|
| Who qualifies | Nationals of treaty countries |
| Investment | "Substantial" (typically $100K+) |
| Duration | 2-5 years, renewable indefinitely |
| Business | Must be active, not passive |

**Austin reality:**
- Popular with European entrepreneurs
- Good for starting business
- Doesn't lead directly to green card

### TN (USMCA - Canada/Mexico)
**For Canadian and Mexican professionals**

| Aspect | Details |
|--------|---------|
| Who qualifies | Specific professions listed |
| Duration | 3 years, renewable |
| Cap | No cap |
| Employer | Must have job offer |

**Austin reality:**
- Easier than H-1B
- Tech roles qualify
- Apply at border or consulate

---

## H-1B Sponsorship in Austin

### Companies That Sponsor
**Major tech (consistent sponsors):**
- Apple
- Google
- Meta
- Amazon
- Dell
- Oracle
- Indeed
- IBM

**Startups (variable):**
- Some well-funded startups sponsor
- Seed-stage rarely
- Ask directly in interviews

### How to Find Sponsors
- Filter job searches for "visa sponsorship"
- Ask recruiters directly
- Check H-1B databases (h1bdata.info)
- LinkedIn: research employee visas at target companies

### The Process
1. Get job offer
2. Employer files Labor Condition Application
3. Enter lottery (April)
4. If selected, file H-1B petition
5. Wait for approval
6. Start work October 1

### Cost to Employer
- $2,000-10,000+ in fees
- Attorney fees: $3,000-6,000
- Premium processing: ~$2,500 (optional)
- Some employers deduct from salary (controversial)

---

## Green Card Path

### Employment-Based Categories
| Category | Who | Timeline |
|----------|-----|----------|
| EB-1 | Extraordinary ability, executives | Fastest |
| EB-2 | Advanced degree or exceptional | 2-10+ years |
| EB-3 | Bachelor's or skilled workers | 2-10+ years |

### The Backlog Reality
- India, China: 10+ year waits for EB-2/EB-3
- Other countries: Much shorter
- Employer must sponsor PERM process
- Long, uncertain path

### Alternatives
- EB-1 if you qualify (no backlog)
- EB-5 investor visa ($800K+ investment)
- Marriage to US citizen
- Diversity lottery (limited countries)

---

## Student Pathway

### OPT (Optional Practical Training)
- After degree completion
- 12 months work authorization
- STEM: 24-month extension (3 years total)
- Good bridge to H-1B

### CPT (Curricular Practical Training)
- While studying
- Must be part of curriculum
- Internships, co-ops

### UT Austin
- Strong international student population
- OPT to H-1B pipeline established
- Many stay in Austin
- Career services help with visa employers

---

## Remote Work Complications

### If Working for US Company Abroad
- Generally not a visa issue (you're not in US)
- Tax implications complex
- Some companies don't allow

### If Visiting US on Visa
- B-1/B-2: Cannot work for US employer
- ESTA: Same restrictions
- Remote work for foreign employer: Gray area

### Digital Nomads
- No US "digital nomad" visa
- B-1/B-2 max 6 months
- Can't legally work for US company without work visa

---

## Spouse Work Authorization

### H-4 (H-1B Spouse)
- Can get EAD (work permit) if H-1B holder has approved I-140
- Takes months to obtain
- Renewable with H-4 status

### L-2 (L-1 Spouse)
- Automatically eligible for EAD
- Can work for any employer
- Good benefit of L-1

### O-3, E-2 Spouse
- Generally cannot work without own visa
- Can study

---

## Austin Immigration Resources

### Attorneys
- Many immigration attorneys in Austin
- Tech-focused firms understand industry
- Employer often covers legal fees

### Organizations
- **AILA Austin** — Attorney association
- **International Rescue Committee** — Refugee services
- **American Gateways** — Immigration legal services

### Community
- Large international community
- Many nationalities represented
- Cultural organizations active

---

## Practical Considerations

### Timing Your Move
- H-1B starts October 1 only
- Lottery in April
- Plan job search 6-12 months ahead
- Start early

### Negotiating
- Ask about visa sponsorship early
- Ask who covers fees
- Ask about green card sponsorship
- Get commitments in writing

### Backup Plans
- Apply to multiple companies
- Consider L-1 eligible companies
- Consider countries with easier paths
- Have contingency if lottery fails

### Living on a Visa
- Keep passport valid
- Maintain status carefully
- Document everything
- Travel carefully (re-entry risks)
- Consult attorney before changing jobs

---

## Reality Check

### Challenges
- H-1B lottery is uncertain (30% odds roughly)
- Green card backlog very long for some
- Immigration policy changes possible
- Employer dependence is stressful

### Advantages of Austin
- Strong tech job market
- Companies that sponsor
- Lower cost of living stretches salary
- Quality of life
- Growing international community

### Advice
- Start early
- Use immigration attorney
- Have backup plans
- Maintain status carefully
- Network with others on visas

### visitor-attractions.md

# Attractions — Austin

## Must-See (Worth the Hype)

### Lady Bird Lake & Hike-and-Bike Trail
- **What**: 10-mile urban trail around the lake (actually dammed Colorado River)
- **Why go**: Best free activity in Austin. Kayaking, paddleboarding, running, biking
- **When**: Early morning or sunset to avoid heat
- **Cost**: Free (rentals $15-25/hour)
- **Time needed**: 1-3 hours depending on activity
- **Skip if**: You hate outdoors or it's 40C+

### South Congress (SoCo)
- **What**: Austin's iconic shopping/dining strip
- **Why go**: Best concentration of Austin weirdness, vintage shops, food trailers
- **When**: Weekend afternoons for people-watching, weekday mornings for less crowds
- **Must-do**: Jo's Coffee (I Love You So Much wall), Allen's Boots, Hey Cupcake
- **Time needed**: 2-4 hours
- **Skip if**: You dislike walking in heat or crowds

### Barton Springs Pool
- **What**: Natural spring-fed pool at 68F (20C) year-round
- **Why go**: Quintessential Austin experience, locals' favorite
- **When**: Early morning or weekdays (weekends packed)
- **Cost**: $5-9 depending on residency
- **Time needed**: 2-4 hours
- **Skip if**: You don't swim, or it's cold outside (though regulars go year-round)

### 6th Street (East 6th)
- **What**: Bar and live music district
- **Why go**: Free live music every night, quintessential Austin nightlife
- **When**: Thursday-Saturday nights after 9pm
- **Focus on**: East 6th (Dirty 6th is frat-heavy, Rainey is upscale)
- **Time needed**: 3+ hours
- **Skip if**: You don't drink or dislike crowds

### Texas State Capitol
- **What**: Larger than US Capitol (Texans are proud of this)
- **Why go**: Free tours, impressive architecture, good history
- **When**: Weekday mornings for smaller tour groups
- **Time needed**: 1-2 hours
- **Skip if**: You've seen state capitols and aren't interested in Texas politics

## Worth Your Time

### Rainey Street
- **What**: Historic bungalows converted to bars/restaurants
- **Why go**: More upscale, relaxed vibe than 6th Street
- **Best for**: 25-40 age group, craft cocktails, patio drinking
- **When**: Thursday-Saturday evenings
- **Time needed**: 2-4 hours

### The Domain
- **What**: Upscale outdoor mall and mixed-use development
- **Why go**: Good shopping, dining, Apple Store, Tesla showroom
- **When**: Afternoons, especially if you need AC escape
- **Time needed**: 2-3 hours

### Mount Bonnell
- **What**: Highest point in Austin (240m), 102 steps to top
- **Why go**: Best panoramic views of Hill Country and Lake Austin
- **When**: Sunrise or sunset (parking fills fast)
- **Cost**: Free
- **Time needed**: 30-60 minutes

### Blanton Museum of Art
- **What**: UT Austin's art museum, excellent Latin American collection
- **Why go**: Quality collection, Ellsworth Kelly chapel is stunning
- **When**: Weekday afternoons (free on Thursdays)
- **Cost**: $12 (free Thursdays)
- **Time needed**: 2-3 hours

### LBJ Presidential Library
- **What**: Lyndon B. Johnson's presidential library on UT campus
- **Why go**: Excellent exhibits, fascinating Texas political history
- **When**: Weekday mornings
- **Cost**: Free
- **Time needed**: 2-3 hours

### Zilker Botanical Garden
- **What**: 26-acre garden with Japanese garden, nature trails
- **Why go**: Peaceful escape, good for families
- **When**: Mornings to avoid heat
- **Cost**: $4-7
- **Time needed**: 1-2 hours

## Tourist Traps (Lower Priority)

### Dirty 6th Street (West 6th)
- **Reality**: College bar scene, heavy drinking, fights not uncommon late night
- **Instead**: East 6th for better music and vibes, Rainey for upscale

### South by Southwest (for tourists)
- **Reality**: Overwhelming, expensive, locals avoid it
- **Instead**: Visit March outside SXSW dates, or commit fully to the festival

### Sixth Street Bat Colony
- **Reality**: The bridge viewing is cool but overhyped
- **Instead**: Go once at sunset, but manage expectations. Bats emerge Mar-Oct only

### Austin Zoo
- **Reality**: Small, not comparable to major city zoos
- **Instead**: Natural Bridge Wildlife Ranch near San Antonio is better

## Hidden Gems

### Umlauf Sculpture Garden
- **What**: Outdoor sculpture garden near Zilker
- **Why go**: Underrated, peaceful, great for photos
- **Cost**: $7

### Hope Outdoor Gallery (RIP) Successors
- **What**: Original graffiti park closed; HOPE at Carson Creek Ranch continues legacy
- **Why go**: Street art, murals, Austin's artistic side

### Deep Eddy Pool
- **What**: Oldest swimming pool in Texas (1915), spring-fed
- **Why go**: Less touristy than Barton Springs, equally refreshing
- **Cost**: $5-9

### Mayfield Park & Preserve
- **What**: Historic cottage with free-roaming peacocks
- **Why go**: Free, unusual, great for photos
- **Time needed**: 30-60 minutes

### Secret Beach
- **What**: Hidden spot on Lady Bird Lake
- **Why go**: Locals' swimming hole, feels undiscovered
- **When**: Weekday mornings (weekend crowds found it)

### visitor-itineraries.md

# Itineraries — Austin

## 1-Day Itinerary (First-Timer)

### Morning (8am-12pm)
1. **Breakfast tacos at Veracruz All Natural** (East Austin)
   - Order: Migas taco, green salsa
   - Alternative: Tacodeli or Torchy's
   
2. **Walk South Congress** (9:30-11:30am)
   - Photo at "I Love You So Much" mural (Jo's Coffee)
   - Browse vintage shops, Allen's Boots
   - Hit Lucy in Disguise or Uncommon Objects

3. **Texas State Capitol** (11:30am-12:30pm)
   - Quick self-guided tour or 30-min guided tour
   - Free, impressive, very Texan

### Afternoon (12:30pm-6pm)
4. **Lunch on South Congress**
   - Guero's Taco Bar (Tex-Mex)
   - Or Home Slice Pizza

5. **Barton Springs Pool** (2pm-5pm)
   - Bring towel, sunscreen
   - The water is 68F year-round (refreshing shock)
   - Walk to Zilker Park after

6. **Zilker Park walk** (5pm-6pm)
   - Skyline views, people-watching
   - If time: kayak on Lady Bird Lake

### Evening (7pm-late)
7. **Dinner on East 6th**
   - Franklin Barbecue (if you pre-ordered)
   - Or Loro (Asian smokehouse)
   - Or any East Side restaurant

8. **Live music on East 6th** (9pm+)
   - Check White Horse (honky tonk)
   - Mohawk (indie rock)
   - Stubb's (larger acts)
   - Most venues free before 10pm

---

## 3-Day Itinerary (Comprehensive)

### Day 1: Central Austin
*(Follow 1-Day Itinerary above)*

### Day 2: Outdoors & Culture

**Morning:**
- Mount Bonnell at sunrise (7am)
  - 102 steps, best views of Lake Austin
- Breakfast at Kerbey Lane Cafe (legendary pancakes)

**Midday:**
- LBJ Presidential Library (free, 2 hours)
- Blanton Museum of Art (2 hours)

**Afternoon:**
- Lady Bird Lake kayak or paddleboard (2-3 hours)
- Rent at Texas Rowing Center

**Evening:**
- Dinner on Rainey Street
  - Emmer & Rye (upscale)
  - Banger's (sausages & beer garden)
- Bar hop the bungalows

### Day 3: Food & Shopping

**Morning:**
- **BBQ pilgrimage** (choose one):
  - Franklin Barbecue (arrive 8am, eat 11am)
  - la Barbecue (shorter line, equally legendary)
  - Terry Black's (no line, very good)

**Afternoon:**
- The Domain for shopping/AC
- Or South Lamar for local shops

**Evening:**
- Hotel San Jose patio drinks (South Congress)
- Continental Club for classic Austin music
- Late night: Chili's on 45th (IYKYK — Austin joke, but it's actually iconic)

---

## 7-Day Itinerary (Deep Dive)

### Days 1-3
*(Follow 3-Day Itinerary above)*

### Day 4: Day Trip - Hill Country

**Full day trip (9am-7pm):**
- Drive to Fredericksburg (1.5 hours)
- German heritage, wineries, shops
- Lunch at Altdorf Biergarten
- Wine tasting at 2-3 wineries (designated driver or tour)
- Stop at Enchanted Rock State Park (hike, reservations often needed)
- Return via scenic 290

### Day 5: Day Trip - San Antonio

**Full day trip (8am-8pm):**
- The Alamo (free, 1 hour)
- River Walk (stroll, lunch)
- Pearl District (upscale dining, breweries)
- Return by 8pm

### Day 6: Local Life

**Morning:**
- East Austin coffee (Cenote, Fleet Coffee)
- Walk the murals on East Side
- Tacos at Juan in a Million (Don Juan taco challenge)

**Midday:**
- Mueller neighborhood walk
- Thinkery (if traveling with kids)
- Or vintage shopping on North Loop

**Afternoon:**
- Deep Eddy Pool (less touristy than Barton Springs)
- Or Hamilton Pool (reservations required, 45 min drive, stunning)

**Evening:**
- East Austin dinner crawl
- Dai Due (Texas game and foraging)
- Drink at Whisler's (mezcal, craft cocktails)

### Day 7: Flex Day

**Options based on interests:**

**For Music Lovers:**
- Record shopping (Waterloo Records, End of an Ear)
- Austin City Limits Studio tour
- Live show at Antone's or Moody Theater

**For Foodies:**
- Food truck crawl (South First, East 6th)
- Uchi for high-end Japanese
- Late night: 24 Diner or Magnolia Cafe

**For Nature:**
- McKinney Falls State Park
- Wild Basin Wilderness Preserve
- Or repeat favorite (Barton Springs, kayaking)

**For Relaxation:**
- Spa day (Milk + Honey)
- Hotel pool time
- Shopping at 2nd Street District

---

## Seasonal Adjustments

### Summer (Jun-Sep)
- Start outdoor activities before 10am
- Heavy focus on swimming (Barton Springs, pools)
- Indoor activities 12pm-5pm (museums, malls, movies)
- Evening activities when it cools slightly

### Spring (Mar-May) & Fall (Oct-Nov)
- Perfect weather for all outdoor activities
- No timing restrictions
- Best time for Hill Country drives
- SXSW (mid-March) — avoid unless attending

### Winter (Dec-Feb)
- Cedar fever warning (Dec-Feb allergies severe)
- Most activities still available
- Great time for BBQ (no heat while waiting in line)
- Trail of Lights in December

### visitor-lodging.md

# Where to Stay — Austin

## Best Areas by Traveler Type

| Type | Best Area | Why | Budget/Night |
|------|-----------|-----|--------------|
| First-timer | Downtown | Walking distance to everything | $200-400 |
| Nightlife focus | East Austin / Rainey | Bars, music, scene | $150-300 |
| Boutique/trendy | South Congress | Unique hotels, shopping | $250-450 |
| Budget | North Austin / Domain | Chain hotels, still accessible | $100-180 |
| Families | Round Rock / Cedar Park | Space, pools, lower prices | $120-200 |
| Business | Domain / Downtown | Near tech campuses, convention center | $180-350 |
| Romantic getaway | Lake Austin / Dripping Springs | Hill Country vibes | $300-600+ |

---

## Downtown Austin

### Luxury ($350+)
- **The Line Austin** — Lakefront, pool scene, excellent restaurant
- **Four Seasons Austin** — Classic luxury, lake views, best service
- **Fairmont Austin** — Massive, modern, rooftop pool
- **Hotel Van Zandt** — Music-themed, Rainey Street location

### Mid-Range ($180-350)
- **The Driskill** — Historic, haunted (supposedly), iconic Texas
- **Kimpton Hotel Van Zandt** — Good location, pet-friendly
- **JW Marriott Austin** — Convention center adjacent, reliable

### Budget ($100-180)
- **Hyatt Place Downtown** — Clean, central, no frills
- **Holiday Inn Austin Town Lake** — Lake views at chain prices
- **HI Austin Hostel** — Dorm beds from $40, private rooms available

---

## South Congress (SoCo)

### Boutique Picks
- **Hotel San Jose** — Minimalist icon, celebrity sightings, small rooms
- **Austin Motel** — Retro vibes, pool scene, "so close yet so far out"
- **South Congress Hotel** — Modern, excellent restaurant (Cafe No Se)

### Notes
- Walking distance to SoCo shops and food
- Quieter than downtown
- Uber to 6th Street is 5-10 min
- Book early — limited inventory

---

## East Austin

### Best Options
- **Hotel & Hostel** — Design-forward, young crowd
- **East Austin Hotel** — Modern, rooftop bar
- **Airbnb dominates** — Many converted bungalows

### Notes
- Best food scene in city
- More local, less touristy
- Some areas still gentrifying (check specific street)
- Uber to downtown is 5-10 min

---

## The Domain (North Austin)

### Why Consider
- Near Apple, Facebook, Indeed campuses
- Upscale shopping attached
- Easier parking
- 20-30 min Uber to downtown

### Options
- **Archer Hotel** — Boutique feel in the suburbs
- **Westin Domain** — Business reliable
- **Aloft** — Younger, modern, affordable

---

## Lake Austin / Dripping Springs

### Splurge Options
- **Lake Austin Spa Resort** — All-inclusive spa retreat
- **Miraval Austin** — Wellness resort, world-class
- **Camp Lucy** — Hill Country wedding venue with lodging

### Notes
- Need a car
- 30-45 min from downtown
- Worth it for special occasions or decompression

---

## Budget Strategies

### Cheapest Options
1. **Stay in Round Rock** — 20 min north, half the price
2. **HI Austin Hostel** — Downtown location, dorm beds $35-50
3. **Extended Stay hotels** — Weekly rates significantly cheaper
4. **Airbnb in East Austin** — Converted garages and bungalows

### Money-Saving Tips
- **Avoid SXSW** (mid-March) — Prices triple
- **Avoid ACL weekend** (early October) — Same
- **Avoid F1 weekend** (late October) — Even worse
- **Weekdays** are significantly cheaper than weekends
- **Book 4+ weeks out** for best rates

---

## Parking Considerations

| Area | Hotel Parking | Street Parking |
|------|---------------|----------------|
| Downtown | $30-50/night | Very limited |
| SoCo | $15-30/night | Possible but competitive |
| East Austin | Often free | Usually fine |
| Domain | Usually free | Easy |
| Suburbs | Always free | Always easy |

**If you're driving:** Factor parking costs into downtown hotels. It can add $200+ to a 5-night stay.

**If you're not driving:** Downtown or SoCo are walkable. Uber/Lyft everywhere else.

---

## Airbnb Notes

### Pros
- Often cheaper than hotels
- Kitchen access (eat breakfast tacos at home)
- More space, especially for groups
- Local neighborhood feel

### Cons
- Quality varies wildly
- No daily housekeeping
- Check-in can be complicated
- Some "Austin" listings are actually in suburbs

### Best Airbnb Areas
- East Austin (bungalows)
- South Lamar (apartments)
- Mueller (newer construction)
- Avoid: listings that say "Austin" but are in Pflugerville/Manor

---

## Event-Specific Advice

### SXSW (March)
- Book 6+ months out
- Expect $400+ for basic rooms
- Consider staying in San Marcos (30 min) or Round Rock
- Downtown hotels book year in advance

### ACL Festival (October)
- Book 3+ months out
- Zilker Park area hotels premium
- Downtown still accessible
- Consider South Austin Airbnbs

### F1 (Circuit of the Americas)
- Highest hotel prices of the year
- COTA is 15 miles from downtown
- Consider Southeast Austin hotels
- Shuttles available from various locations

### visitor-tips.md

# Visitor Tips — Austin

## Before You Arrive

### Best Time to Visit
| Season | Weather | Crowds | Prices | Verdict |
|--------|---------|--------|--------|---------|
| Spring (Mar-May) | Perfect 20-28C | High (SXSW in March) | High | Best weather, worst if SXSW week |
| Summer (Jun-Sep) | Brutal 38-42C | Lower | Lower | Only if you love AC and pools |
| Fall (Oct-Nov) | Perfect 18-28C | High (ACL, F1) | High | Best overall, watch event dates |
| Winter (Dec-Feb) | Mild 5-18C | Low | Lowest | Great value, cedar allergies |

### What to Pack
- **Sunscreen** — Even in winter, Texas sun is strong
- **Comfortable walking shoes** — SoCo and East Side are walkable
- **Layers** — AC is aggressive indoors (dress for 18C inside)
- **Hat/sunglasses** — Essential May-September
- **Allergy meds** — If visiting Dec-April, seriously

### Money
- **Credit cards accepted everywhere** — Cash rarely needed
- **Tipping expected:**
  - Restaurants: 18-22%
  - Bars: $1-2/drink or 18-20%
  - Rideshare: 15-20%
  - BBQ counter service: 15-20% (they work hard)

---

## Getting Around

### From the Airport (AUS)
- **Uber/Lyft**: $25-40 to downtown, 15-25 min
- **Airport Flyer (Bus 20)**: $1.25, 30-40 min to downtown
- **Rental car**: Available but often not needed for first visit

### Within Austin
- **Rideshare is dominant** — Most visitors don't need a car
- **Scooters everywhere** — Download Bird, Lime, Lyft apps
- **Walking** — Good in SoCo, Downtown, East Side
- **Biking** — Great along Lady Bird Lake trail
- **Public transit** — Exists but not efficient for tourists

### When You Need a Car
- Day trips (Hill Country, San Antonio)
- North Austin/Domain visits
- Staying in suburbs
- 4+ person groups (cheaper than Uber)

---

## Food & Drink Tips

### Breakfast Tacos
- **Yes, they're that good** — Start every day with them
- **Order with green salsa** — It's the local way
- **Best chains**: Tacodeli, Torchy's (accessible), Veracruz (best)
- **Don't sleep on gas station tacos** — Some are legendary

### BBQ Strategy
- **Don't wait at Franklin** unless you commit fully (8am arrival, 3-4 hour wait)
- **Alternatives equally good**: la Barbecue, Micklethwait, Interstellar
- **Terry Black's and Stiles Switch** have no lines and are excellent
- **Order**: Brisket (always), ribs, sausage. Sides are secondary.

### Happy Hour Culture
- **Common hours**: 4-7pm
- **Best deals**: Half-price apps, $5-7 drinks
- **Many restaurants participate** — Ask

### Late Night Eats
- **24 Diner** — Elevated diner food, 24 hours
- **Magnolia Cafe** — Austin institution, 24 hours
- **Kerbey Lane** — Pancakes at 3am
- **P. Terry's** — Fast food burgers, open late

---

## Live Music Tips

### Finding Shows
- **Do512.com** — Best event calendar
- **Austin Chronicle** — Weekly picks
- **Bandsintown** — If following specific artists

### Free Music
- **Most bars on East 6th** — Free before 10pm
- **Continental Club** — Often free early shows
- **C-Boy's Heart & Soul** — Blues/soul, accessible
- **Saxon Pub** — Songwriters, low/no cover

### Genres by Venue
| Genre | Go Here |
|-------|---------|
| Country/Honky Tonk | White Horse, Broken Spoke |
| Indie/Rock | Mohawk, Stubb's, Parish |
| Blues/Soul | Antone's, C-Boy's |
| Singer-Songwriter | Saxon Pub, Cactus Cafe |
| Electronic | Kingdom, Lanai |
| Jazz | Elephant Room, Parker Jazz Club |

### Tips
- Shows start earlier than you'd expect (often 8-9pm openers)
- Two-drink minimum at some seated venues
- Outdoor venues close early (noise ordinances)
- Always bring ID, even if you're clearly over 21

---

## Day Trips from Austin

### 1 Hour or Less
| Destination | Drive Time | Why Go |
|-------------|------------|--------|
| San Marcos | 35 min | Outlets, tubing on San Marcos River |
| Lockhart | 35 min | BBQ capital of Texas (Kreuz, Black's) |
| Wimberley | 50 min | Hill Country charm, weekend market |
| Dripping Springs | 35 min | Wineries, breweries, Salt Lick |

### 1-2 Hours
| Destination | Drive Time | Why Go |
|-------------|------------|--------|
| San Antonio | 80 min | Alamo, River Walk, Pearl District |
| Fredericksburg | 80 min | German heritage, wine country |
| Gruene | 60 min | Gruene Hall (oldest dance hall in Texas) |
| Enchanted Rock | 90 min | Iconic hike, reservations needed |

### Day Trip Tips
- **Rent a car** — Uber doesn't work outside Austin
- **Leave early** — Beat the heat (summer) or crowds (weekends)
- **Enchanted Rock requires reservations** — Book online 2+ weeks ahead
- **Wine country (290)** — Designate a driver or book a tour

---

## Common Mistakes

### Don't...
- **Schedule too much outdoors in summer** — Heat exhaustion is real
- **Underestimate distances** — Austin is sprawling
- **Skip breakfast tacos** — It's a cultural experience
- **Only go to Dirty 6th** — East 6th and Rainey are better
- **Drive I-35 at rush hour** — Plan around it
- **Assume everything is close** — Check distances before walking

### Do...
- **Bring a reusable water bottle** — Hydration is survival
- **Make BBQ reservations** — Or commit to the line experience
- **Check event calendars** — SXSW/ACL/F1 change everything
- **Talk to locals** — Austinites are friendly and proud of their city
- **Tip well** — Service industry is the backbone of Austin

---

## Useful Apps

| App | Purpose |
|-----|---------|
| Do512 | Event calendar, shows, festivals |
| Uber/Lyft | Getting around |
| Bird/Lime | Scooter rentals |
| CapMetro | Bus and rail (if needed) |
| Yelp | Restaurant discovery |
| Google Maps | Traffic, walking directions |

---

## Safety Notes

- **Austin is generally safe** — Use normal city awareness
- **6th Street late night** — Petty crime increases after midnight
- **Heat is the biggest danger** — Take it seriously in summer
- **Flash floods** — If it rains hard, don't cross flooded roads
- **Cedar Park, Round Rock, Pflugerville** — Suburbs are very safe
- **East Austin** — Most areas fine, some blocks still rough


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "austin",
  "displayName": "Austin",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771634710700,
    "commit": "https://github.com/openclaw/skills/commit/3a314225716f735a46f6260e4d006b0777f2e470"
  },
  "history": []
}
```

