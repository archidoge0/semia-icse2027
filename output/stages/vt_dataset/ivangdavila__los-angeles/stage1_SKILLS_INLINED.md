---
name: Los Angeles
slug: los-angeles
version: 1.0.1
changelog: Minor refinements for consistency
description: Navigate Los Angeles as visitor, resident, tech worker, student, or creative with neighborhoods, transport, costs, safety, and local insights.
metadata: {"clawdbot":{"emoji":"🌴","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks about Los Angeles for any purpose: visiting, moving, working, studying, or pursuing entertainment/creative careers. Agent provides practical guidance with current data.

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
| Westside (Santa Monica, Venice, etc.) | `neighborhoods-westside.md` |
| Hollywood/Central | `neighborhoods-central.md` |
| South Bay | `neighborhoods-southbay.md` |
| Valley | `neighborhoods-valley.md` |
| East/Northeast | `neighborhoods-east.md` |
| **Food** | |
| Overview & what makes LA special | `food-overview.md` |
| Local specialties | `food-local.md` |
| By area | `food-areas.md` |
| Practical (apps, grocery, dietary) | `food-practical.md` |
| **Practical** | |
| Moving & settling | `resident.md` |
| Transport (car culture reality) | `transport.md` |
| Cost of living | `cost.md` |
| Safety | `safety.md` |
| Weather & microclimates | `climate.md` |
| Local services | `local.md` |
| **Career** | |
| Tech industry (Silicon Beach) | `tech.md` |
| Entertainment industry | `entertainment.md` |
| Students | `student.md` |
| Startups | `startup.md` |

## Core Rules

### 1. Identify User Context First
- **Role**: Tourist, resident, tech worker, student, creative/entertainment
- **Timeline**: Short visit, planning to move, already there
- Load relevant auxiliary file for details

### 2. Car Reality is Critical
LA is a car city. Period.
- 95% of life requires a car
- Metro is improving but limited
- Traffic: 405, 101, 10 are brutal at rush hour
- Budget $400-600/month for car costs
See `transport.md` for survival guide.

### 3. Weather Microclimates
| Myth | Reality |
|------|---------|
| "Always sunny" | Coastal = June Gloom (May-July fog) |
| "Same weather everywhere" | Valley is 10-15°F HOTTER than coast |
| "Never rains" | Rainy season Dec-Mar |

**Best weather:** September-November (warmest, clearest)

### 4. Current Data
| Item | Range |
|------|-------|
| 1BR rent | $2,000-3,000 (varies wildly by area) |
| Senior SWE salary | $180K-350K total comp |
| Car insurance | $150-300/month (HIGH) |
| Tacos | $2-4 each |

### 5. Tourist Traps
- Skip: Hollywood Walk of Fame (dirty, disappointing), Venice Beach boardwalk (sketchy)
- Do: Griffith Observatory (FREE, best views), Getty Center (FREE, world-class)
- Book ahead: Universal Studios, popular restaurants

### 6. Neighborhood Spread
LA is HUGE. Where you live = your lifestyle.

| Profile | Best Areas |
|---------|------------|
| Young tech workers | Santa Monica, Culver City, Playa Vista |
| Entertainment industry | West Hollywood, Los Feliz, Silver Lake |
| Families | Pasadena, South Bay, Studio City |
| Budget-conscious | Valley (Sherman Oaks, Burbank), Koreatown |
| Beach lifestyle | Santa Monica, Manhattan Beach, Venice |

### 7. Safety Varies Dramatically
- Generally safe but very block-dependent
- Areas to research carefully: parts of DTLA, Hollywood at night
- Car break-ins: less than SF but still common in tourist areas
See `safety.md` for specifics.

## LA-Specific Traps

- **"I don't need a car"** — You do. Metro is improving but not enough.
- **Hollywood glamour** — Hollywood Blvd is grimy and disappointing.
- **"Traffic isn't that bad"** — It is. Plan 1.5-2x Google Maps time.
- **Valley = undesirable** — Actually great value, more space, family-friendly.
- **Beach = best living** — Coastal fog May-July. Valley is sunnier.
- **Everything is close** — LA is 50+ miles across. Plan your life by area.
- **Universal over Disneyland** — Disneyland is better but in Anaheim (1+ hr).

## [Additional Markdown]

### climate.md

# Climate Guide — Los Angeles

LA's weather is one of its biggest draws, but it's more nuanced than "always sunny." Understanding microclimates is key to choosing where to live.

---

## The Basics

### Annual Overview

| Season | Months | Temperature | Notes |
|--------|--------|-------------|-------|
| **Spring** | Mar-May | 60-75°F | Pleasant, wildflowers |
| **Summer** | Jun-Aug | 70-90°F | Hottest, but varies by area |
| **Fall** | Sep-Nov | 70-85°F | Best weather, warmest |
| **Winter** | Dec-Feb | 50-70°F | "Rainy" season, mild |

**Annual rainfall:** ~15 inches (mostly Dec-Mar)
**Sunny days:** 280+ per year

---

## The Microclimate Reality

This is the most important thing about LA weather: **it varies DRAMATICALLY by location.**

### Temperature Zones

| Zone | Summer High | Winter High | Character |
|------|-------------|-------------|-----------|
| **Immediate coast** (Santa Monica, Venice) | 72-78°F | 60-68°F | Mild, foggy, rarely hot |
| **Coastal inland** (Culver City, West LA) | 75-85°F | 62-70°F | Moderate |
| **Central basin** (DTLA, Hollywood) | 80-95°F | 58-70°F | Heat island effect |
| **Valley** (Sherman Oaks, Burbank) | 90-105°F | 55-68°F | MUCH hotter |
| **High desert edge** (Pasadena, foothills) | 85-100°F | 55-70°F | Hot, dry |
| **South Bay** (Manhattan Beach) | 72-82°F | 60-68°F | Best beach weather |

**Key insight:** On a 100°F day in the Valley, it might be 75°F at the beach. Plan accordingly.

---

## June Gloom (May-July)

### What It Is

A marine layer (coastal fog) that blankets the immediate coast, especially mornings.

| Aspect | Reality |
|--------|---------|
| **When** | May-July, worst in June |
| **Where** | Within 5 miles of coast |
| **Time** | Morning until 11am-2pm |
| **Inland impact** | None — clear and hot |

### By Area

| Area | June Gloom? |
|------|-------------|
| **Santa Monica, Venice** | Heavy — overcast mornings |
| **Manhattan Beach, Hermosa** | Moderate — burns off by noon |
| **Malibu** | Heavy — whole days can be grey |
| **Hollywood, DTLA** | Minimal — sunny and warm |
| **Valley** | None — hot and clear |
| **Pasadena** | None — hot and dry |

**Implication for living:** If you hate grey weather, don't live right on the coast. Move a few miles inland (Culver City, Palms) for dramatically sunnier weather.

---

## Best Weather Times

### For Visiting

| Month | Weather | Notes |
|-------|---------|-------|
| **September** | ★★★★★ | Warmest, clearest, no June Gloom |
| **October** | ★★★★★ | Perfect temps, clear skies |
| **November** | ★★★★☆ | Still great, slight cooling |
| **April** | ★★★★☆ | Pre-June Gloom, pleasant |
| **March** | ★★★★☆ | Spring temps, green hills |
| **May** | ★★★☆☆ | June Gloom starting at coast |
| **June-July** | ★★★☆☆ | June Gloom (coast), hot (inland) |
| **August** | ★★★★☆ | Hottest month, but Gloom ending |
| **Dec-Feb** | ★★★☆☆ | Rainy season, but still mild |

### Worst Times

- **Early June at the beach** — Grey and cold feeling
- **Valley in August** — 105°F+ heat waves
- **Fire season (Oct-Dec)** — Smoke days, poor air quality

---

## Seasonal Specifics

### Rainy Season (December-March)

- ~15 inches annual rainfall, concentrated in winter
- "Storm" = one day of actual rain, then clear
- Angelenos drive terribly in rain
- Green hills only in winter/spring
- Flash flooding in canyons, burn areas

### Heat Waves (Typically Aug-Oct)

- Valley: 105-115°F
- Coastal: Can stay 80s
- "Santa Ana winds" = hot, dry, fire danger
- Air conditioning is essential in Valley
- Beach areas often survivable without AC

### Fire Season (June-December, Peak Sept-Nov)

- Affects hillside/canyon neighborhoods
- Smoke can blanket whole region for days
- Air quality alerts common
- Santa Ana winds = extreme fire danger
- Check fire maps before hiking

---

## Air Quality

### General

LA's air quality has improved dramatically since the 1980s but is still among worst in US.

| Season | Air Quality | Notes |
|--------|-------------|-------|
| **Summer** | Moderate-Poor | Heat = ozone issues |
| **Fire season** | Can be Hazardous | Smoke events |
| **Winter** | Good-Moderate | Rain clears air |
| **Spring** | Good | Best air quality |

### By Area

| Area | Typical Air Quality |
|------|---------------------|
| **Beach cities** | Best — ocean breeze |
| **Valley** | Worse — trapped basin |
| **DTLA** | Moderate — traffic |
| **Pasadena/foothills** | Worse — base of mountains traps smog |

### Tips

- **AirNow.gov** or app for daily AQI
- Exercise early morning (best air)
- N95 masks for bad smoke days
- Air purifier for apartments

---

## Choosing Where to Live (Climate Edition)

### Hate Heat?
→ Live near the coast (Santa Monica, South Bay)
→ Avoid the Valley

### Hate Grey Mornings?
→ Move just 3-5 miles inland (Culver City, Silver Lake)
→ Or accept June Gloom as trade-off for mild summers

### Want AC Optional?
→ Beach cities, or within 5 miles of coast
→ Valley: AC is MANDATORY

### Allergies?
→ Worst in spring (Feb-May)
→ Santa Ana winds kick up dust
→ Beach cities have cleaner air

---

## What to Pack (Visitors)

### Year-Round

| Item | Why |
|------|-----|
| **Layers** | Morning fog, warm afternoons |
| **Sunscreen** | UV is strong year-round |
| **Sunglasses** | Bright sun |
| **Light jacket** | Evenings cool (60s) |

### Summer (Jun-Aug)

| Coastal Visit | Inland Visit |
|--------------|--------------|
| Light layers | Light clothes |
| Light jacket (fog) | Hat, water |
| No heavy sunscreen | SPF 50+ |

### Winter (Dec-Feb)

- Rain jacket (just in case)
- Warm layer for evenings
- Still don't need heavy coat

---

## Summary for Living Decisions

| Priority | Best Area |
|----------|-----------|
| **Mildest year-round** | South Bay beaches |
| **Most sun (no Gloom)** | Valley, Pasadena (but HOT summer) |
| **Balance** | Culver City, Los Feliz, Silver Lake |
| **Best air quality** | Santa Monica, South Bay |
| **AC optional** | Within 5 miles of coast |
| **AC required** | Valley, Pasadena, anywhere inland |

The weather is genuinely great in LA — just pick your neighborhood based on which climate you actually want.

### cost.md

# Cost of Living — Los Angeles (2025)

LA is expensive, but cheaper than SF or NYC. Costs vary dramatically by neighborhood and lifestyle.

---

## Quick Budget Summary

| Lifestyle | Monthly Budget | Notes |
|-----------|----------------|-------|
| **Survival mode** | $3,500-4,500 | Roommates, no car, minimal fun |
| **Comfortable single** | $5,000-6,500 | Own 1BR, car, normal social life |
| **Comfortable couple** | $7,000-9,000 | 1BR, one car, comfortable |
| **Family of 4** | $10,000-15,000 | 2-3BR, car(s), kids activities |
| **Tech salary lifestyle** | $8,000-12,000 | Nice place, dining, experiences |

---

## Housing

### Rent by Area (1BR Apartment)

| Area | Range | Median |
|------|-------|--------|
| **Santa Monica** | $2,800-4,000 | $3,300 |
| **Venice** | $2,500-3,500 | $2,900 |
| **Culver City** | $2,400-3,200 | $2,700 |
| **Playa Vista** | $2,600-3,400 | $3,000 |
| **West Hollywood** | $2,400-3,500 | $2,900 |
| **Hollywood** | $2,000-2,800 | $2,300 |
| **Silver Lake** | $2,300-3,300 | $2,700 |
| **Los Feliz** | $2,200-3,200 | $2,600 |
| **DTLA** | $2,200-3,500 | $2,700 |
| **Koreatown** | $1,600-2,200 | $1,900 |
| **Manhattan Beach** | $3,000-4,500 | $3,500 |
| **Hermosa Beach** | $2,400-3,200 | $2,800 |
| **Studio City** | $2,000-2,800 | $2,400 |
| **Sherman Oaks** | $1,900-2,600 | $2,200 |
| **Burbank** | $2,000-2,600 | $2,300 |
| **Pasadena** | $2,000-2,800 | $2,400 |
| **Highland Park** | $1,800-2,500 | $2,100 |

### By Apartment Size

| Type | Westside | Hollywood Area | Valley |
|------|----------|----------------|--------|
| **Studio** | $2,000-2,800 | $1,500-2,200 | $1,500-2,000 |
| **1BR** | $2,500-3,500 | $2,000-2,800 | $1,800-2,500 |
| **2BR** | $3,500-5,000 | $2,800-3,800 | $2,300-3,200 |

### Buying (Median Prices)

| Area | Condo | Single Family |
|------|-------|---------------|
| **Santa Monica** | $900K-1.5M | $2M-4M |
| **Culver City** | $700K-1M | $1.3M-2M |
| **DTLA** | $500K-800K | N/A (mostly condos) |
| **South Bay** | $800K-1.2M | $1.5M-3M |
| **Valley** | $500K-700K | $900K-1.5M |
| **Pasadena** | $500K-700K | $1M-2M |

### Additional Housing Costs

| Item | Monthly |
|------|---------|
| **Parking (if separate)** | $100-300 |
| **Utilities (gas/electric)** | $100-200 |
| **Internet** | $60-100 |
| **Renter's insurance** | $15-30 |

---

## Transportation

### Owning a Car (Budget This!)

| Item | Monthly | Notes |
|------|---------|-------|
| **Car payment** | $300-600 | Or buy used cash |
| **Insurance** | $150-300 | CA rates are HIGH |
| **Gas** | $150-300 | At $5/gal, depends on commute |
| **Parking (home)** | $0-300 | Often included or separate |
| **Parking (work/city)** | $100-300 | If commuting |
| **Maintenance** | $50-100 | Average monthly |
| **Registration/fees** | $20-30 | Annualized |
| **TOTAL** | **$400-700** | Minimum realistic |

### Insurance Reality

CA insurance rates are among highest in US.
- Clean driving record: $150-200/month
- Under 25 or tickets: $250-400/month
- Nice car: Higher

### Without a Car (If Possible)

| Item | Monthly |
|------|---------|
| **Metro pass** | $50-100 |
| **Uber/Lyft budget** | $200-400 |
| **TOTAL** | $250-500 |

Reality: Very few LA residents can live car-free. Budget for a car.

---

## Food

### Groceries

| Store Type | Monthly (Single) | Notes |
|------------|------------------|-------|
| **Budget (Aldi, Food 4 Less)** | $250-350 | |
| **Mid-range (Ralph's, Vons)** | $350-450 | |
| **Trader Joe's** | $300-400 | Great value |
| **Whole Foods** | $450-600 | |
| **Erewhon** | $600+ | LA's $25 smoothie store |

### Dining Out

| Type | Per Person |
|------|------------|
| **Taco stand** | $3-8 |
| **Fast casual** | $12-18 |
| **Casual restaurant** | $20-35 |
| **Nice dinner** | $60-100 |
| **Special occasion** | $100-200+ |

### Monthly Food Budgets

| Style | Monthly |
|-------|---------|
| **Cook mostly, rare dining** | $400-500 |
| **Mix of cooking/dining** | $600-900 |
| **Frequent dining out** | $1,000-1,500 |
| **Foodie lifestyle** | $1,500-2,500 |

---

## Utilities

| Utility | Monthly | Notes |
|---------|---------|-------|
| **Electric** | $80-150 | More with AC in Valley |
| **Gas** | $30-60 | Heating minimal |
| **Water (if separate)** | $30-50 | Often included |
| **Trash** | $0-40 | Often included |
| **Internet** | $60-100 | |
| **Cell phone** | $60-100 | |
| **TOTAL** | **$250-400** | |

**Note:** Valley = higher electric (AC). Beach = lower.

---

## Healthcare

### With Employer Insurance

| Item | Monthly |
|------|---------|
| **Premium (employee share)** | $100-500 |
| **Copays, prescriptions** | $50-150 |

### Without Insurance

Covered California marketplace: $300-600/month for decent coverage.

### Major Hospitals

- **Cedars-Sinai** — Top hospital, Beverly Hills area
- **UCLA Medical** — Major academic center, Westwood
- **USC Keck** — Research hospital, DTLA area
- **Providence St. John's** — Santa Monica

---

## Entertainment & Lifestyle

### Monthly Averages

| Category | Budget | Moderate | High |
|----------|--------|----------|------|
| **Gym** | $20-50 | $80-150 | $200-400 |
| **Entertainment** | $50-100 | $150-300 | $400+ |
| **Clothing** | $50-100 | $150-250 | $400+ |
| **Personal care** | $50 | $100-200 | $300+ |
| **Subscriptions** | $30-50 | $50-100 | $100-200 |

### LA-Specific

| Activity | Cost |
|----------|------|
| **Beach day** | FREE |
| **Hiking** | FREE (parking $5-15) |
| **Movie ticket** | $15-22 |
| **Concert tickets** | $50-200+ |
| **Disneyland (1 day)** | $150-200 |
| **Yoga class (drop-in)** | $25-35 |
| **Coffee shop** | $5-8 |

---

## Sample Monthly Budgets

### Single, $90K Salary (Tech)

| Category | Amount |
|----------|--------|
| Gross salary | $7,500 |
| Taxes (~30%) | -$2,250 |
| **Net** | $5,250 |
| Rent (1BR Valley) | $2,200 |
| Car total | $450 |
| Utilities | $300 |
| Food | $600 |
| Entertainment | $200 |
| Savings | $500 |
| **Remainder** | $0 |

### Couple, $200K Combined

| Category | Amount |
|----------|--------|
| Net income | $12,000 |
| Rent (1BR Santa Monica) | $3,300 |
| Car (one car) | $500 |
| Utilities | $350 |
| Food | $1,000 |
| Entertainment | $500 |
| Savings | $2,000 |
| **Remainder** | $4,350 |

### Family, $180K (One Income)

| Category | Amount |
|----------|--------|
| Net income | $11,000 |
| Rent (2BR Valley) | $2,800 |
| Cars (two) | $900 |
| Utilities | $400 |
| Food | $1,200 |
| Childcare | $2,000 |
| Kids activities | $300 |
| Savings | $1,000 |
| **Remainder** | $2,400 |

---

## Cost Comparison

| City | vs LA |
|------|-------|
| **San Francisco** | 15-25% higher |
| **New York** | 10-20% higher |
| **Seattle** | 5-10% lower |
| **Austin** | 20-30% lower |
| **Denver** | 15-25% lower |

---

## Tips for Saving Money

1. **Live in Valley** — 20-30% cheaper rent, more space
2. **Get roommates** — Save $800-1,500/month
3. **Buy a used car** — Avoid payments
4. **Cook at home** — LA dining adds up fast
5. **Free beaches/hikes** — Best entertainment is free
6. **Skip Erewhon** — Trader Joe's is plenty healthy
7. **South Bay commute** — Cheaper than Westside, great quality of life

### entertainment.md

# Entertainment Industry Guide — Los Angeles

## Overview

LA is the entertainment capital of the world. If you want to work in film, TV, music, gaming, or digital media — this is where you need to be.

**Reality check:** The industry is brutally competitive. Most people don't make it. But if you're serious, LA is non-negotiable.

---

## Industry Structure

### Major Studios

| Studio | Location | Owns |
|--------|----------|------|
| **Warner Bros Discovery** | Burbank | HBO, WB, Discovery |
| **Disney** | Burbank | ABC, ESPN, Marvel, Pixar, Star Wars |
| **Universal (NBCUniversal)** | Universal City | NBC, Peacock, DreamWorks |
| **Paramount** | Hollywood | CBS, Showtime |
| **Sony Pictures** | Culver City | Columbia, TriStar |
| **Netflix** | Hollywood (HQ Los Gatos) | Original content |
| **Amazon Studios** | Culver City | Prime Video |
| **Apple TV+** | Culver City | Originals |

### Streaming vs Traditional

- **Streaming:** More jobs, faster turnaround, less stability
- **Traditional studios:** More structure, union jobs, slower pace
- **Hybrid:** Everyone is both now

### Agencies (CAA, WME, etc.)

The major agencies package talent, negotiate deals, and control access:

| Agency | Location | Notes |
|--------|----------|-------|
| **CAA** | Century City | Biggest, most corporate |
| **WME (Endeavor)** | Beverly Hills | Sports + entertainment |
| **UTA** | Beverly Hills | Tech-forward |
| **ICM** | Century City | Merged with CAA |

**Reality:** Getting an agent requires having work. Getting work requires an agent. Classic catch-22.

---

## Entry-Level Paths

### The Mailroom/Assistant Route

Traditional path into agencies and studios:

1. **Agency mailroom** → Agent assistant → Junior agent
2. **Studio PA (Production Assistant)** → Coordinator → Manager
3. **Development assistant** → Reader → Creative executive

**Pay:** $40-60K starting, 60-80hr weeks, no overtime
**Why do it:** Access, learning, networking

### Writer's Room Path

1. **Writers' PA** → Writers' assistant → Staff writer
2. **Spec scripts** → Contests/fellowships → Staffing
3. **Showrunner assistant** → Get to know what works

**Fellowships:**
- Disney ABC Writing Fellowship
- Warner Bros Writers' Workshop
- NBC Writers on the Verge
- Sundance Labs

### Production Path

| Role | Entry | Progression |
|------|-------|-------------|
| **Set PA** | Anyone | → 2nd AD → 1st AD → UPM → Line Producer |
| **Office PA** | College grad | → Coordinator → Manager → Producer |
| **Camera** | Trainee → Loader | → 2nd AC → 1st AC → DP |
| **Art Dept** | PA/Runner | → Set dresser → Art director |

### Digital/Creator Route

New path for the social media era:

1. Build audience on YouTube, TikTok, Instagram
2. Get noticed by MCNs (Multi-Channel Networks)
3. Brand deals → production deals → traditional media

---

## Salary Ranges

### Entry Level

| Role | Annual | Notes |
|------|--------|-------|
| **Agency mailroom** | $40-50K | Plus overtime (often none) |
| **Studio assistant** | $45-60K | |
| **Set PA** | $200-300/day | Non-union |
| **Writers' PA** | $3,500-4,000/week | During production |

### Mid-Level

| Role | Annual |
|------|--------|
| **Junior agent** | $100-150K + bonuses |
| **Development exec** | $80-120K |
| **Line producer** | $4,000-8,000/week |
| **TV staff writer** | $5,000-8,000/week (WGA) |

### Senior Level

| Role | Range |
|------|-------|
| **Agent (senior)** | $300K-1M+ |
| **Showrunner** | $50K-200K/episode |
| **Studio exec (VP+)** | $200-500K+ |
| **A-list writer** | $500K-2M/feature |

### Union Minimums (WGA, SAG, DGA)

- **WGA Staff Writer:** ~$5,500/week minimum
- **SAG Day Rate:** ~$1,000/day minimum
- **DGA UPM:** ~$5,000/week minimum

---

## Where to Live

### By Job Type

| Job Type | Best Areas | Why |
|----------|------------|-----|
| **Agency/management** | Beverly Hills area, West LA | Close to offices |
| **Writers** | Anywhere (work from home/room) | Writers' room varies |
| **Studio jobs** | Burbank, Studio City | Near Warner/Disney |
| **Universal** | Studio City, Hollywood | Near Universal City |
| **Sony/Amazon** | Culver City area | Near studios |
| **Music industry** | Hollywood, West Hollywood | Studios, clubs |
| **Gaming** | Santa Monica, West LA | Riot, Activision |

### Commute Considerations

- **Early call times:** Production starts 5-7am, live close
- **Agency hours:** 9am-10pm, proximity matters
- **Writers:** More flexible, but still meetings

---

## Networking Reality

### How Jobs Actually Get Filled

1. **Who you know:** 60%+ of jobs come through connections
2. **Reputation:** You're only as good as your last project
3. **Cold applications:** Work occasionally, especially for assistant jobs
4. **Online (LinkedIn, etc.):** Growing, especially for corporate roles

### Essential Networking

| Event/Venue | For |
|-------------|-----|
| **Screenings/premieres** | Building relationships |
| **Industry parties** | Everyone |
| **Panels/talks** | Learning + networking |
| **Cafes/restaurants** | Random encounters (Soho House, Chateau) |
| **Gym (certain ones)** | Industry types work out |

### Memberships

| Organization | For |
|--------------|-----|
| **Academy (AMPAS)** | Voting, events (very selective) |
| **WGA** | Writers (requires credits) |
| **SAG-AFTRA** | Actors (requires jobs) |
| **DGA** | Directors (requires credits) |
| **PGA** | Producers (requires credits) |
| **Film Independent** | Indie filmmakers |

---

## The Unions

### WGA (Writers Guild)

- Protects writers
- Minimum pay, residuals, credits
- 2023 strike changed industry

### SAG-AFTRA (Actors)

- Protects performers
- Minimum rates, residuals
- Healthcare when working

### DGA (Directors Guild)

- Directors, ADs, UPMs
- Strong minimums
- Creative control protections

### IATSE (Crew)

- Camera, lighting, grips, etc.
- Strong on-set protections
- 12-hour minimum turnaround

### Getting In

Most unions require being hired for a union job first (employer must sign union contract).

---

## Gaming Industry

### Major Studios in LA

| Studio | Location | Known For |
|--------|----------|-----------|
| **Riot Games** | West LA | League of Legends, Valorant |
| **Activision Blizzard** | Santa Monica | Call of Duty, WoW |
| **EA (satellite)** | Playa Vista | Various |
| **Sony PlayStation** | Santa Monica | PlayStation studios |
| **Treyarch** | Santa Monica | Call of Duty |
| **Naughty Dog** | Santa Monica | Last of Us |

### Gaming Culture

- **Crunch:** Industry-wide problem, improving slowly
- **Pay:** Lower than tech, higher than traditional entertainment
- **Culture:** Passionate, younger, less hierarchical

---

## Music Industry

### Record Labels (Big Three)

| Label | LA Presence | Artists |
|-------|-------------|---------|
| **Universal Music Group** | Santa Monica | Taylor Swift, Drake, etc. |
| **Sony Music** | Santa Monica | Beyoncé, Harry Styles |
| **Warner Music Group** | DTLA | Ed Sheeran, Bruno Mars |

### Recording Studios

Major studios in Hollywood, North Hollywood, Santa Monica area.

### Live Music

- **The Forum** — Major concerts (Inglewood)
- **Hollywood Bowl** — Outdoor classical + pop
- **Greek Theatre** — Outdoor, intimate
- **Troubadour, Roxy, Whisky** — Smaller, legendary venues

---

## Survival Tips

### Financial Reality

- **Have savings:** 6+ months runway
- **Have side income:** Many assistants have second jobs
- **Don't overspend:** The trappings of LA can drain you

### Career Reality

- **It takes time:** Average time to "make it" = 7-10 years
- **Rejection is constant:** Develop thick skin
- **Relationships matter:** Be nice to everyone (today's PA is tomorrow's exec)
- **Stay in touch:** Check in, don't just reach out when you need something

### When to Give Up

A personal decision. Some questions:
- Are you still passionate after 5 years?
- Are you making progress (even small)?
- Do you have backup skills?
- Can you be happy doing something else?

---

## Summary for AI Agent

For entertainment industry questions:

1. **Entry path:** Assistant jobs → relationships → advancement
2. **Where to live:** Near your likely employers (Burbank for studios, WeHo for agencies)
3. **Timeline:** Plan for 5-10 years before "making it"
4. **Union jobs:** Protected, better pay, require getting hired first
5. **Networking:** Non-negotiable, how 60%+ jobs are filled
6. **Gaming:** Different culture, Santa Monica hub, still competitive

### food-areas.md

# Food by Area — Los Angeles

Where to eat in each neighborhood.

---

## Koreatown

**The best:** Korean BBQ, 24/7 food, diversity

| Type | Best Spots |
|------|------------|
| **KBBQ Premium** | Kang Ho-dong Baekjeong, Park's BBQ |
| **KBBQ Value** | Quarters, Gen |
| **KBBQ Late** | Road to Seoul (2am) |
| **Fried chicken** | OB Bear, Kyochon |
| **Tofu stew** | BCD Tofu House |
| **Noodles** | Sun Nong Dan (bone broth) |
| **Bakery** | 85°C, Paris Baguette |
| **Cafe** | Cafe Mak, Alfred |

---

## DTLA

**The best:** Food halls, diversity, elevated options

| Type | Best Spots |
|------|------------|
| **Food hall** | Grand Central Market |
| **Tacos** | Sonoratown, Tacos 1986 |
| **Italian** | Bestia (book ahead) |
| **Japanese** | Sushi Ginza Onodera |
| **Chinese** | Howlin' Ray's (hot chicken!) |
| **Coffee** | G&B, Blue Bottle |
| **Bar** | Cole's (French dip origin) |

---

## Little Tokyo

**The best:** Japanese comfort food, ramen

| Type | Best Spots |
|------|------------|
| **Ramen** | Daikokuya (long line), Shin-Sen-Gumi |
| **Sushi** | Sushi Gen |
| **Izakaya** | Torikizoku |
| **Curry** | Hurry Curry |
| **Sweets** | Fugetsu-Do (mochi) |
| **Market** | Nijiya (grocery) |

---

## Santa Monica/Venice

**The best:** Beach casual, healthy, brunch

| Type | Best Spots |
|------|------------|
| **Seafood** | Santa Monica Seafood |
| **Italian** | Felix (Venice) |
| **Tacos** | Tacos Punta Cabras |
| **Breakfast** | Gjusta (Venice) |
| **Health food** | True Food Kitchen |
| **Burger** | Father's Office (21+) |
| **Coffee** | Blue Bottle, Philz |

---

## Silver Lake / Los Feliz

**The best:** Trendy brunch, indie coffee

| Type | Best Spots |
|------|------------|
| **Brunch** | Sqirl (the toast), Alcove |
| **Mexican** | Tacos Delta |
| **Mediterranean** | Kismet |
| **Thai** | Night + Market |
| **Pizza** | Triple Beam |
| **Coffee** | Intelligentsia, Dinosaur |
| **Wine bar** | Bar Covell |

---

## Hollywood / West Hollywood

**The best:** Nightlife dining, celeb spots

| Type | Best Spots |
|------|------------|
| **Italian** | Jon & Vinny's |
| **French** | AOC |
| **Mexican** | Gracias Madre (vegan) |
| **Sushi** | Sushi Park |
| **Late night** | Pink's Hot Dogs (tourist), Dan Tana's |
| **Brunch** | Republique |
| **Thai** | Jitlada (Thai Town) |

---

## Culver City

**The best:** Trendy new spots, tech crowd

| Type | Best Spots |
|------|------------|
| **Italian** | Pasta Sisters |
| **Filipino** | Ma'am Sir |
| **Brazilian** | A Food Affair |
| **Coffee** | Cognoscenti |
| **Food hall** | Platform |
| **Ice cream** | Coolhaus |

---

## Pasadena

**The best:** Old Town walkable, diverse Asian

| Type | Best Spots |
|------|------------|
| **Breakfast burrito** | Lucky Boy (massive) |
| **Indian** | All India Cafe |
| **Ramen** | Ramen Tatsunoya |
| **Steak** | Alexander's |
| **Dim sum** | 888 Seafood |
| **Coffee** | Jones Coffee Roasters |

---

## San Gabriel Valley

**The best:** Chinese food (best in America)

| Type | Best Spots |
|------|------------|
| **Sichuan** | Chengdu Taste |
| **Dim sum** | Sea Harbour, Elite |
| **Beef noodle** | Beijing Tasty House |
| **Dumplings** | Din Tai Fung |
| **Taiwanese** | Sinbala |
| **Hot pot** | Boiling Point |
| **Boba** | Half & Half, Sunright |

**Note:** SGV is 20-40 min east of central LA but worth the drive for Chinese food.

---

## South Bay

**The best:** Japanese (Torrance), beach casual

| Type | Best Spots |
|------|------------|
| **Japanese market** | Mitsuwa (Torrance) |
| **Sushi** | Sushi Ota style (Torrance) |
| **Ramen** | Santouka (Torrance) |
| **Seafood** | Quality Seafood (Redondo) |
| **Breakfast** | Uncle Bill's Pancake House |
| **Beach burger** | Hermosa Beach bars |

---

## Valley (Burbank/Studio City)

**The best:** Family dining, industry lunch spots

| Type | Best Spots |
|------|------------|
| **Armenian** | Carousel (Glendale) |
| **Middle Eastern** | Mini Kabob |
| **Breakfast** | Bob's Big Boy (Toluca Lake) |
| **Italian** | Miceli's |
| **Mexican** | Salsa & Beer |
| **Sushi** | Asanebo (Studio City) |
| **Coffee** | Porto's (Cuban bakery) |

---

## Quick Reference by Cuisine

| Cuisine | Best Area |
|---------|-----------|
| **Korean** | Koreatown |
| **Japanese** | Little Tokyo, Sawtelle, Torrance |
| **Chinese** | San Gabriel Valley |
| **Mexican** | Everywhere (East LA for authentic) |
| **Thai** | Thai Town (Hollywood area) |
| **Armenian** | Glendale |
| **Filipino** | Historic Filipinotown, Culver |
| **Trendy brunch** | Silver Lake, Venice |
| **Fine dining** | DTLA, Beverly Hills, WeHo |

### food-local.md

# LA Local Specialties — What to Eat

## Street Tacos (Essential)

**This is the single most important food experience in LA.**

### Styles

| Style | What It Is | Where to Try |
|-------|------------|--------------|
| **Al Pastor** | Pork on vertical spit, pineapple | Leo's Taco Truck (multiple), Tacos 1986 |
| **Birria** | Braised beef/goat, consommé | Birrieria Gonzalez, Teddy's Red Tacos |
| **Carnitas** | Braised pork | Carnitas el Momo, Sonoratown |
| **Carne Asada** | Grilled beef | Tacos 1986, King Taco |
| **Cabeza** | Beef head (tender!) | Any good truck |
| **Lengua** | Tongue (surprisingly good) | Any good truck |
| **Tripas** | Intestine (crispy) | Adventurous eaters |
| **Mariscos** | Seafood | Mariscos Jalisco, Holbox |

### How to Eat
1. Find a truck with a line (good sign)
2. Order 2-3 different tacos
3. Top with onion, cilantro, salsa
4. Squeeze lime
5. Repeat

### Best Taco Spots

| Name | Style | Location |
|------|-------|----------|
| **Leo's Taco Truck** | Al pastor | Multiple (La Brea & Sunset famous) |
| **Tacos 1986** | Tijuana style | DTLA, Hollywood |
| **Sonoratown** | Sonoran | DTLA |
| **Birrieria Gonzalez** | Birria | East LA |
| **Teddy's Red Tacos** | Birria | Compton (worth the drive) |
| **Mariscos Jalisco** | Seafood | East LA (shrimp tacos!) |
| **Guerrilla Tacos** | Elevated | Arts District |

---

## Korean BBQ (Koreatown Essential)

### How It Works
1. Order raw meat cuts
2. Cook on table grill (server often helps)
3. Wrap in lettuce with rice, banchan (side dishes)
4. Dip in ssamjang sauce
5. Drink soju

### What to Order
| Cut | Description |
|-----|-------------|
| **Galbi** | Short rib, marinated |
| **Chadolbaegi** | Thin brisket slices |
| **Samgyeopsal** | Pork belly |
| **Bulgogi** | Marinated beef |
| **Dwaeji bulgogi** | Spicy pork |

### Where to Go

| Restaurant | Level | Notes |
|------------|-------|-------|
| **Kang Ho-dong Baekjeong** | Premium | Best quality, celeb chef |
| **Park's BBQ** | Premium | Legendary, dry-aged |
| **Quarters** | Mid-range | Great value |
| **Gen Korean BBQ** | AYCE | Unlimited, decent |
| **Road to Seoul** | AYCE | Budget, late night |

### Tips
- Go with 3+ people (more variety)
- Don't flip meat too much
- Try everything in the banchan
- Soju is essential

---

## The Breakfast Burrito

LA's other essential handheld food.

### What Makes It LA
- Scrambled eggs
- Potatoes (hash browns or cubed)
- Cheese
- Choice of meat (bacon, chorizo, carne asada)
- Salsa
- Sometimes avocado

### Where to Get One

| Name | Location | Known For |
|------|----------|-----------|
| **Lucky Boy** | Pasadena | Massive size |
| **Tacos Villa Corona** | Atwater | Classic, perfect |
| **Burritos La Palma** | Mid-City | Handmade tortillas |
| **Cofax** | Fairfax | Trendy, excellent |
| **Howlin' Ray's** | Chinatown | Hot chicken burrito |

---

## In-N-Out Burger

### The Reality
It's good fast food. Not transcendent. Worth trying once.

### How to Order
| Order | What It Is |
|-------|------------|
| **Double-Double** | 2 patties, 2 cheese, standard |
| **Animal Style burger** | Grilled onions, extra sauce |
| **Animal Style fries** | Cheese, sauce, onions |
| **Protein Style** | Lettuce wrap (no bun) |
| **4x4** | 4 patties, 4 cheese |
| **Chopped chilies** | On burger, free |

### Tips
- Fries are mediocre (try Animal Style)
- Don't wait more than 20 min
- Shake is good
- It's fine, not life-changing

---

## Japanese Food

### Sushi
| Level | Where |
|-------|-------|
| **Omakase ($$$$$)** | Sushi Ginza Onodera, Q Sushi, n/naka |
| **High quality ($$$$)** | Sushi Gen, Kiriko, Sugarfish |
| **Good casual ($$$)** | Sugarfish (multiple), KazuNori |
| **Late night** | Sushi Stop |

### Ramen
| Style | Where |
|-------|-------|
| **Tsukemen (dipping)** | Tsujita |
| **Tonkotsu** | Daikokuya, Shin-Sen-Gumi |
| **Chicken** | Silverlake Ramen |
| **Spicy** | Afuri |

### Sawtelle (Japantown)
Walkable strip with Japanese food, bubble tea, boba.

Best: Tsujita (ramen), Hachioji (ramen), Sushi Roku

---

## Mexican Beyond Tacos

| Dish | Where |
|------|-------|
| **Mole** | Guelaguetza (Oaxacan) |
| **Birria de Res** | Birrieria Gonzalez |
| **Burritos** | La Azteca, El Tepeyac |
| **Tortas** | Cemitas Don Adrian |
| **Tamales** | La Mascota Bakery |
| **Seafood cocktail** | Mariscos Jalisco |

---

## Other LA Musts

### Filipino
Growing scene, excellent food.
- **Park's Finest** — BBQ fusion
- **Lasa** — Modern Filipino
- **Jollibee** — Fast food (cult following)

### Thai
| Style | Where |
|-------|-------|
| **Northern Thai** | Jitlada (intense spice!) |
| **Street food** | Night + Market |
| **Boat noodles** | Sapp Coffee Shop |

### Armenian/Middle Eastern
- **Carousel** — Armenian (Glendale)
- **Mini Kabob** — Quick, delicious
- **Zankou Chicken** — Rotisserie, garlic sauce

### Chinese (San Gabriel Valley = Best in America)
| Style | Where |
|-------|-------|
| **Sichuan** | Chengdu Taste |
| **Dim sum** | Sea Harbour, Elite |
| **Beef noodle soup** | Beijing Tasty House |
| **Dumplings** | Din Tai Fung |
| **Peking duck** | J Zhou |

---

## The Erewhon Experience

Erewhon is LA's wellness grocery store. Famous for:
- $25 smoothies
- Supplement section bigger than most pharmacies
- Celebrity sightings
- Overpriced everything

**Try it once** for the experience. Get a smoothie. Accept the $25 price. Move on.

---

## Late Night Eats

| Type | Where | Hours |
|------|-------|-------|
| **Korean BBQ** | Koreatown | Until 2-4am |
| **Tacos** | Various trucks | Until 2-3am |
| **Diner** | Canter's (Fairfax) | 24 hrs |
| **Diner** | Fred 62 (Los Feliz) | Until 2am |
| **Burgers** | The Apple Pan | Until midnight |
| **Thai** | Palms Thai | Until 2am |

### food-overview.md

# Food Guide — Los Angeles

## What Makes LA Food Special

LA is one of America's best food cities. Key strengths:

1. **Best Mexican food in America** — Not just burritos (SF-style doesn't exist here), but authentic regional Mexican
2. **Korean food capital** — Koreatown is the largest Korean community outside Korea
3. **Japanese food excellence** — Sushi rivals Tokyo, plus ramen, izakaya
4. **Global diversity** — Armenian, Thai, Ethiopian, Filipino, Persian, Vietnamese
5. **Taco culture** — Street tacos are religion, 24/7 availability
6. **Health/wellness** — Organic everything, smoothie bowls, plant-based pioneers

---

## Essential LA Food Experiences

### Street Tacos (Non-Negotiable)

You haven't experienced LA until you've had proper street tacos.

| Style | Where | What to Order |
|-------|-------|---------------|
| **Birria tacos** | Birrieria Gonzalez, Teddy's Red Tacos | Quesabirria with consommé |
| **Al Pastor** | Leo's Taco Truck (multiple), Tacos 1986 | Al pastor with piña |
| **Carnitas** | Carnitas el Momo, Sonoratown | Tacos de carnitas |
| **Mariscos** | Mariscos Jalisco, Holbox | Ceviche, shrimp tacos |
| **Tijuana style** | Tacos 1986 | Carne asada |

**Price:** $2-5 per taco

### Korean BBQ (Koreatown Essential)

| Restaurant | Level | Price | Notes |
|------------|-------|-------|-------|
| **Kang Ho-dong Baekjeong** | High-end | $$$$ | Best quality |
| **Park's BBQ** | High-end | $$$$ | Legendary |
| **Quarters Korean BBQ** | Mid-range | $$$ | Great value |
| **Road to Seoul** | AYCE | $$ | Unlimited meat |

**How it works:**
1. Order raw meat
2. Cook at table grill
3. Wrap in lettuce with banchan (sides)
4. Soju is required

### Japanese Food

| Type | Best Spots |
|------|------------|
| **Omakase sushi** | Sushi Ginza Onodera ($$$$$), Q Sushi ($$$$) |
| **High-quality sushi** | Sugarfish (multiple, $$$), Sushi Gen ($$) |
| **Ramen** | Tsujita (tsukemen), Daikokuya, Shin-Sen-Gumi |
| **Izakaya** | Ototo, Torihei, Yakitori Koshiji |
| **Curry** | Hurry Curry, Curry House CoCo |

**Areas:** Little Tokyo (DTLA), Sawtelle (West LA), Torrance (South Bay for best sushi)

---

## Food by Cuisine

### Mexican (Beyond Tacos)

| Dish | Where |
|------|-------|
| **Mole** | Guelaguetza (Oaxacan) |
| **Burritos** | La Azteca, El Tepeyac |
| **Seafood** | Mariscos Jalisco, La Guerrerense (popup) |
| **Birria** | Teddy's Red Tacos, Birria Landia |
| **Breakfast burritos** | Lucky Boy's, Tacos Villa Corona |

### Asian (Beyond Korean/Japanese)

| Cuisine | Where |
|---------|-------|
| **Thai** | Jitlada (intense), Night + Market, Sapp Coffee Shop |
| **Vietnamese** | Pho 87, Banh Mi My-Tho, Brodard (Orange County) |
| **Chinese (dim sum)** | Din Tai Fung, Sea Harbour, Elite |
| **Chinese (regional)** | Chengdu Taste (Sichuan), Beijing Pie House |
| **Filipino** | Park's Finest (BBQ), Lasa |

### Middle Eastern/Mediterranean

| Cuisine | Where |
|---------|-------|
| **Persian** | Shamshiri, Darya (Westwood) |
| **Armenian** | Carousel, Mini Kabob |
| **Israeli/Mediterranean** | Bavel, Kismet |
| **Falafel** | Ta-eem, Falafel Arax |

### Other Essentials

| Type | Best Spots |
|------|------------|
| **Ethiopian** | Meals by Genet, Nyala |
| **Indian** | Badmaash, India's Tandoori |
| **Italian (upscale)** | Bestia, Felix, Jon & Vinny's |
| **Pizza** | Pizzeria Mozza, Triple Beam, Roberta's |
| **Burgers** | Apple Pan, Cassell's, Pie 'n Burger |
| **Hot dogs** | Pink's (tourist), Dirt Dog (locals) |

---

## The In-N-Out Reality

You will hear about In-N-Out. Here's the truth:

**What to order:**
- Double-Double (standard, good)
- Animal Style (grilled onions, extra sauce)
- Fries: Animal Style or skip (they're mediocre)

**Reality:** It's good fast food. Not transcendent. Worth trying once. Don't wait 30+ min.

**Secret menu:** Animal style, protein style (lettuce wrap), 4x4, chopped chilies

---

## Food Halls

| Hall | Location | Highlights |
|------|----------|------------|
| **Grand Central Market** | DTLA | Eggslut, Tacos Tumbras, diverse |
| **Smorgasburg LA** | ROW DTLA (Sundays) | Rotating vendors |
| **The Original Farmers Market** | Fairfax | Classic, tourist-friendly |
| **Palisades Village** | Pacific Palisades | Upscale |
| **Platform** | Culver City | Hip, tech crowd |

---

## By Budget

### Under $15

| Type | Where |
|------|-------|
| **Tacos** | Any taco truck ($2-4/taco) |
| **Pho** | Pho 87, Pho So 1 |
| **Thai** | Sapp Coffee Shop |
| **Korean (AYCE)** | Road to Seoul |
| **Ramen** | Daikokuya |
| **Burritos** | El Tepeyac, La Azteca |

### $15-40

| Type | Where |
|------|-------|
| **Korean BBQ** | Quarters, Gen |
| **Sushi** | Sugarfish, Sushi Gen |
| **Tacos (elevated)** | Guerrilla Tacos, Broken Spanish |
| **Italian** | Jon & Vinny's |
| **Brunch** | Sqirl, République |

### $40+ (Splurge)

| Type | Where |
|------|-------|
| **Fine dining** | Bestia, Providence, n/naka |
| **Omakase** | Q Sushi, Sushi Ginza Onodera |
| **Korean (premium)** | Kang Ho-dong Baekjeong, Park's BBQ |
| **Japanese Kaiseki** | n/naka |

---

## Food Apps & Resources

| App | Use |
|-----|-----|
| **Resy** | Reservations (essential for hot spots) |
| **OpenTable** | More casual reservations |
| **Yelp** | Reliable for LA (unlike other cities) |
| **Eater LA** | Where to eat lists, news |
| **The Infatuation** | Reviews, neighborhood guides |
| **Instagram** | Find trending spots |

---

## Neighborhood Food Hubs

| Area | Specialty |
|------|-----------|
| **Koreatown** | Korean everything, 24/7 |
| **Little Tokyo** | Japanese, ramen |
| **Thai Town** | Thai food heaven |
| **Sawtelle** | Japanese, trendy Asian |
| **DTLA** | Food halls, upscale dining |
| **Silver Lake** | Trendy cafes, brunch |
| **Culver City** | Tech-crowd restaurants |
| **San Gabriel Valley** | Chinese (best in America) |

---

## Vegetarian/Vegan Paradise

LA is one of the best cities for plant-based:

| Restaurant | Style |
|------------|-------|
| **Crossroads** | Upscale vegan |
| **Gracias Madre** | Vegan Mexican |
| **Cafe Gratitude** | Wellness vegan |
| **Sage** | Casual vegan |
| **Monty's Good Burger** | Vegan burgers |
| **Erewhon** | $25 smoothies, healthy everything |

---

## Coffee Culture

| Type | Where |
|------|-------|
| **Specialty roasters** | Intelligentsia, Blue Bottle, Verve |
| **Third wave** | G&B, Go Get Em Tiger, Dinosaur |
| **Good vibes** | Alfred, Philz |
| **Work-friendly** | Many cafes, unlike NYC |

---

## Late Night (After 10pm)

| Spot | Location | Notes |
|------|----------|-------|
| **Koreatown** | Everywhere | KBBQ open until 2-4am |
| **Taco trucks** | Various | Best after midnight |
| **Canter's Deli** | Fairfax | 24 hours |
| **Fred 62** | Los Feliz | Diner, late |
| **The Apple Pan** | West LA | Until midnight |

### food-practical.md

# Food Practical Guide — Los Angeles

Apps, grocery, dietary options, and practical food info.

---

## Restaurant Apps

| App | Best For |
|-----|----------|
| **Resy** | Hot restaurants, reservations |
| **OpenTable** | Mainstream reservations |
| **Yelp** | Reviews (actually useful in LA) |
| **The Infatuation** | Curated recommendations |
| **Eater LA** | News, lists, new openings |
| **Instagram** | Finding trendy spots |
| **Google Maps** | Quick searches, hours |

### Resy Tips
- Book 2-4 weeks ahead for popular spots
- Day-of cancellations happen — check at 9am
- "Notify Me" for hard-to-get spots

---

## Grocery Shopping

### By Type

| Need | Best Option |
|------|-------------|
| **Budget** | Aldi, Grocery Outlet, Food 4 Less |
| **Mid-range** | Ralphs, Vons, Trader Joe's |
| **Premium** | Whole Foods, Gelson's |
| **Wellness obsession** | Erewhon ($$$) |
| **Korean** | H Mart, Hannam Chain |
| **Japanese** | Mitsuwa, Nijiya |
| **Mexican** | Vallarta, Northgate |
| **Chinese** | 99 Ranch, Great Wall |
| **Middle Eastern** | Jon's, Elat Market |

### Trader Joe's Tips
- Best value for quality
- House brand everything
- Frozen section is excellent
- Wine selection is great
- Go early to avoid crowds

### Erewhon Reality
- $25 smoothies are real
- Groceries 2-3x normal prices
- Great prepared foods
- Go once for the experience
- Don't make it your regular store

---

## Delivery Options

| Service | Best For |
|---------|----------|
| **DoorDash** | Most restaurants |
| **Uber Eats** | Wide selection |
| **Postmates** | Similar to above |
| **Grubhub** | Some exclusives |
| **Instacart** | Groceries |
| **Amazon Fresh** | Groceries |

### Delivery Tips
- Fees add up (budget extra $5-10)
- Tip your driver (min $5)
- Check restaurant directly — sometimes same price + no fee
- Pickup saves money if driving anyway

---

## Dietary Options

### Vegan/Vegetarian Paradise

LA is one of the best cities for plant-based eating.

| Type | Where |
|------|-------|
| **Fine dining** | Crossroads Kitchen |
| **Mexican** | Gracias Madre |
| **Fast casual** | Cafe Gratitude |
| **Burgers** | Monty's Good Burger |
| **Thai** | Araya's Place |
| **Everything** | Sage Plant Based Bistro |

### Gluten-Free

- Most trendy restaurants have GF options
- Thai food is naturally often GF
- Mexican corn tortillas = GF
- Ask servers — LA is accommodating

### Halal

- Many Middle Eastern restaurants
- Glendale has many options
- Zankou Chicken (chain)
- Ask at Mediterranean spots

### Kosher

- Pico-Robertson area (main hub)
- Many options in Beverly Hills area
- Jeff's Gourmet, Milky Way

---

## Tipping Guide

| Situation | Tip |
|-----------|-----|
| **Sit-down restaurant** | 18-22% (20% standard) |
| **Fast casual (counter)** | $1-2 or 10-15% |
| **Coffee shop** | $1-2 |
| **Food truck** | $1-2 or 15% |
| **Delivery** | $5 minimum, 20% for large orders |
| **Takeout** | Optional, $1-2 appreciated |

---

## Reservations vs Walk-In

### Need Reservations
- Jon & Vinny's
- Bestia
- Republique (brunch)
- Providence
- Any hot new opening

### Walk-In Usually Fine
- Most taquerias
- Ramen shops
- Korean BBQ (except weekend nights)
- Food halls
- Counter-service places

### Pro Tips
- **Bar seating:** Often no reservation needed
- **Early dinner (5pm):** Easier to get in
- **Resy notifications:** Set alerts for hard spots
- **Walk-in backup:** Have a second choice ready

---

## Food Costs

### Budget Meals
| Type | Cost |
|------|------|
| **Taco truck (2-3 tacos)** | $6-12 |
| **Pho** | $12-15 |
| **Ramen** | $15-18 |
| **Fast casual** | $12-18 |
| **KBBQ (AYCE)** | $25-35 |

### Mid-Range Meals
| Type | Cost |
|------|------|
| **Casual sit-down** | $25-40/person |
| **Sushi (good)** | $40-60/person |
| **KBBQ (premium)** | $50-70/person |
| **Italian** | $40-60/person |

### Splurge Meals
| Type | Cost |
|------|------|
| **Omakase** | $150-400/person |
| **Fine dining** | $100-200/person |
| **Special occasion** | $150-300/person |

---

## Late Night Food

### After 11pm
| Type | Where | Hours |
|------|-------|-------|
| **Korean BBQ** | Koreatown | 2-4am |
| **Taco trucks** | Various | 2-3am |
| **Canter's Deli** | Fairfax | 24 hrs |
| **Fred 62** | Los Feliz | 2am |
| **Tommy's Burgers** | Various | 24 hrs |

### After 2am
- Koreatown has options until 3-4am
- Taco trucks wind down ~3am
- Canter's = always open
- Fast food chains (Jack in the Box, etc.)

---

## Food Safety

### Street Food
- If truck has long line, it's safe
- High turnover = fresh food
- Look for cleanliness
- Meat should be hot and fresh

### Fish
- LA sushi is high quality
- Avoid cheap all-you-can-eat sushi (quality concern)
- Omakase places source excellent fish

### Allergies
- Servers generally know ingredients
- "Contains" warnings common
- Cross-contamination harder to avoid at casual spots
- Thai/Asian = often has peanuts, fish sauce

---

## Farmers Markets

| Market | Day | Location |
|--------|-----|----------|
| **Santa Monica Wednesday** | Wed 8:30am-1pm | Arizona Ave |
| **Hollywood** | Sun 8am-1pm | Ivar & Selma |
| **Silver Lake** | Sat 8am-1pm | Sunset Junction |
| **Mar Vista** | Sun 9am-2pm | Venice & Grand View |
| **Original Farmers Market** | Daily | 3rd & Fairfax |

### Tips
- Bring cash (some vendors prefer)
- Go early for best selection
- Try samples
- Great for produce, not cheap

### local.md

# Local Services Guide — Los Angeles

Practical services and resources for daily life in LA.

---

## DMV (Department of Motor Vehicles)

### Getting a License
1. **Schedule appointment:** dmv.ca.gov (book weeks ahead)
2. **Bring:** Out-of-state license, proof of residency, SSN
3. **Written test:** 36 questions, need 30 correct
4. **Driving test:** If no valid US license
5. **Cost:** $41 (REAL ID)

### Tips
- Appointments book out 2-4 weeks
- Go to smaller offices (avoid Hollywood, DTLA)
- AAA members can do some DMV services at AAA

### Best DMV Offices (Less Wait)
- Culver City
- Glendale
- El Monte
- Avoid: Hollywood, DTLA, Van Nuys

---

## Vehicle Registration

### New to California
1. **Smog check** within 20 days
2. **Register** at DMV within 20 days
3. **Cost:** ~$200-400 depending on car value

### Annual Renewal
- ~$200-400/year
- Smog every 2 years
- Online renewal: dmv.ca.gov

---

## Voter Registration

### How to Register
- Online: registertovote.ca.gov
- Same-day registration at polls
- Need: CA license or SSN

### Elections
- Primary: March (varies)
- General: November
- LA has many local elections too

---

## Healthcare

### Finding Providers

| Need | Options |
|------|---------|
| **Primary care** | Zocdoc, One Medical, insurance directory |
| **Urgent care** | CityMD, Carbon Health, CVS MinuteClinic |
| **ER** | Cedars-Sinai, UCLA, Providence |
| **Dentist** | Zocdoc, Yelp |

### Major Hospital Systems

| System | Locations | Notes |
|--------|-----------|-------|
| **Cedars-Sinai** | Beverly Hills area | Top-ranked |
| **UCLA Health** | Westwood + others | Academic, excellent |
| **Providence** | Multiple | Large network |
| **Kaiser** | Multiple | HMO model |
| **Keck/USC** | DTLA area | Academic |

### Insurance Options
- **Employer:** Most common
- **Covered California:** Marketplace (coveredca.com)
- **Medi-Cal:** Income-qualifying
- **Uninsured:** Community clinics, Planned Parenthood

---

## Banking

### Major Banks (Many Branches)
- Chase
- Bank of America
- Wells Fargo
- Citibank

### Good Online Options
- Charles Schwab (no ATM fees worldwide)
- Ally (high interest savings)
- Marcus (Goldman Sachs savings)

### Credit Unions
- LA Federal Credit Union
- First Entertainment (entertainment industry)
- Kinecta
- SchoolsFirst (educators)

---

## Postal & Shipping

### USPS
- Find locations: usps.com
- General delivery available
- Informed Delivery (see mail before delivery)

### Package Delivery Issues
- **Theft common:** Use Amazon Locker, work address, or building package room
- **UPS/FedEx:** Can redirect to pickup locations
- **Ring cameras:** Don't prevent but help identify

---

## Utilities Setup

### LADWP (LA City)
- Electric + water (usually bundled)
- ladwp.com
- Deposit may be required

### SoCalGas
- Gas service
- socalgas.com
- Usually quick setup

### Internet
| Provider | Coverage | Speed |
|----------|----------|-------|
| **Spectrum** | Widest | 200-940 Mbps |
| **AT&T Fiber** | Limited areas | 1 Gbps |
| **Frontier** | Some areas | Variable |

---

## Phone & Mobile

### Major Carriers
- Verizon (best coverage, most expensive)
- AT&T (good coverage)
- T-Mobile (good value, coverage varies)
- Mint Mobile (cheap, T-Mobile network)
- Visible (cheap, Verizon network)

### Dead Zones
- Some canyons (Malibu, etc.)
- Parts of Griffith Park
- Some buildings (concrete)

---

## Laundry

### Options
| Type | Cost |
|------|------|
| **In-unit** | Best, often included |
| **Building laundry** | $2-4/load |
| **Laundromat** | $2-4/load |
| **Wash & fold** | $1-2/lb (delivery: Rinse, Cleanly) |
| **Dry cleaning** | $10-20/item |

---

## Groceries

### Chains by Type

| Type | Stores |
|------|--------|
| **Budget** | Aldi, Food 4 Less, Grocery Outlet |
| **Mid-range** | Ralphs, Vons, Albertsons |
| **Premium** | Whole Foods, Gelson's |
| **Value + Quality** | Trader Joe's, Costco |
| **Wellness tax** | Erewhon ($25 smoothies) |

### Delivery
- Instacart (most stores)
- Amazon Fresh
- Whole Foods (Prime)
- Vons/Ralphs delivery

### Ethnic Markets
| Cuisine | Markets |
|---------|---------|
| **Korean** | H Mart, Hannam Chain |
| **Japanese** | Mitsuwa, Nijiya |
| **Mexican** | Vallarta, Northgate |
| **Chinese** | 99 Ranch, Great Wall |
| **Armenian/Middle Eastern** | Jon's, Elat Market |

---

## Gyms & Fitness

### Budget
| Gym | Price | Notes |
|-----|-------|-------|
| **Planet Fitness** | $10-25/mo | Basic |
| **24 Hour Fitness** | $30-50/mo | More equipment |
| **LA Fitness** | $30-50/mo | Standard |

### Premium
| Gym | Price | Notes |
|-----|-------|-------|
| **Equinox** | $250+/mo | Luxury |
| **SoulCycle** | Per class | Boutique |
| **Barry's** | Per class | High intensity |
| **Rise Nation** | Per class | Climbing |

### Free Options
- Beach (running, volleyball)
- Hiking trails
- Outdoor stairs (Santa Monica stairs)
- Public parks

---

## Pet Services

### Veterinary
- **VCA** (chain, multiple locations)
- **Banfield** (in PetSmart)
- **Independent vets** (often better)
- **Emergency:** VCA Emergency, ACCESS

### Dog Parks (Off-Leash)
- Runyon Canyon (parts)
- Laurel Canyon Dog Park
- Silverlake Dog Park
- Westminster Dog Park (Venice)
- Rosie's Dog Beach (Long Beach)

### Boarding/Sitting
- Rover
- Wag
- Local pet hotels

---

## Home Services

### Finding Help
| Need | Where |
|------|-------|
| **Handyman** | Yelp, Thumbtack |
| **Plumber** | Yelp, HomeAdvisor |
| **Electrician** | Yelp, licensed required |
| **Cleaning** | Handy, Yelp, TaskRabbit |
| **Moving** | Yelp, Dolly (small moves) |

### Tips
- Check license for contractors (CSLB.ca.gov)
- Get multiple quotes
- Read Yelp reviews (actually useful in LA)
- Pay with credit card (protection)

---

## Parking

### Street Parking
- Read signs CAREFULLY
- Street cleaning days = tickets
- Permit zones in residential areas
- ParkMobile app for meters

### Parking Apps
- **ParkMobile:** Street meters
- **SpotHero:** Garage deals
- **ParkWhiz:** Event parking

### Parking Costs
| Area | Street/Hour | Garage/Hour |
|------|-------------|-------------|
| **Santa Monica** | $2-4 | $3-8 |
| **DTLA** | $2-6 | $5-15 |
| **Hollywood** | $2-4 | $5-12 |
| **Residential** | Often free | N/A |

---

## Emergency Services

| Service | Number |
|---------|--------|
| **Emergency** | 911 |
| **LAPD Non-emergency** | 877-ASK-LAPD |
| **Fire (non-emergency)** | 311 |
| **Poison Control** | 1-800-222-1222 |
| **Mental Health Crisis** | 988 |
| **City Services** | 311 |

---

## Government Services

### City of LA
- 311 app for reporting issues
- lacity.org for services

### LA County
- lacounty.gov
- Social services, courts, etc.

### State of California
- DMV: dmv.ca.gov
- Covered California: coveredca.com
- EDD (unemployment): edd.ca.gov

### neighborhoods-central.md

# Central LA Neighborhoods — Hollywood & Surrounding

Central LA includes Hollywood and the eastside hipster neighborhoods. More affordable than Westside, more character, better nightlife.

---

## Hollywood

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Tourist meets residential, mixed |
| **1BR Rent** | $2,000-2,800 |
| **Safety** | ★★★☆☆ Varies significantly |
| **Transit** | B/D Line (Red/Purple) |
| **Parking** | Difficult |

### Who It's For
- Entertainment industry workers
- Budget-conscious central seekers
- Nightlife lovers
- People who don't mind grit

### Pros
- Metro access (B Line)
- Nightlife, music venues
- Entertainment industry proximity
- More affordable than Westside
- Central location

### Cons
- Tourist chaos on Hollywood Blvd
- Safety varies block to block
- Homeless presence in parts
- Noisy (helicopters, traffic)
- Hollywood Blvd itself is disappointing

### Sub-Areas
- **Beachwood Canyon:** Quiet, residential, Hollywood sign adjacent
- **Hollywood & Highland:** Tourist central, avoid living here
- **Thai Town:** Affordable, great food
- **Little Armenia:** Cultural, affordable

### Safety Note
Research exact block before renting. One block can be fine, the next sketchy.

---

## West Hollywood (WeHo)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | LGBTQ+ hub, nightlife, creative |
| **1BR Rent** | $2,400-3,500 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Buses (no Metro rail) |
| **Parking** | Difficult |

### Who It's For
- LGBTQ+ community
- Nightlife lovers
- Entertainment industry people
- Young, social professionals

### Pros
- Vibrant nightlife
- Great restaurants
- LGBTQ+-friendly
- Walkable on Santa Monica Blvd
- Safe, well-maintained

### Cons
- Expensive for what it is
- Loud (nightlife noise)
- Parking terrible
- Can feel party-focused
- No Metro rail

### Sub-Areas
- **Sunset Strip:** Music venues, clubs
- **Santa Monica Blvd:** LGBTQ+ bars, restaurants
- **Design District:** Upscale, quiet
- **Boys Town:** Gay bars, nightlife center

---

## Los Feliz

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Hipster village, leafy, artsy |
| **1BR Rent** | $2,200-3,200 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Moderate |

### Who It's For
- Creatives, writers
- People who want village feel
- Griffith Park lovers
- Independent film types

### Pros
- Beautiful, tree-lined streets
- Griffith Park access
- Great indie restaurants, bars
- Village feel (Vermont/Hillhurst)
- Character architecture

### Cons
- Limited transit
- Need car
- Hills mean walking is tough
- Gets hot (not coastal)
- Limited parking on main streets

### Sub-Areas
- **Vermont corridor:** Walkable shops, restaurants
- **Hillhurst:** More residential
- **Los Feliz Hills:** Expensive, views

---

## Silver Lake

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Peak hipster, trendy, indie |
| **1BR Rent** | $2,300-3,300 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Difficult |

### Who It's For
- Creative professionals
- Music/art scene people
- Coffee shop workers
- Instagram-lifestyle types

### Pros
- Peak trendy
- Reservoir walking/running
- Great coffee, cafes
- Independent businesses
- Music venues

### Cons
- Expensive for location
- Hilly (hard to walk)
- Limited parking
- Can feel pretentious
- Gentrification completed

### The Reservoir
- 2.2 mile loop
- Great for running, walking
- Dog-friendly
- Sunset views

---

## Echo Park

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Up-and-coming, diverse, artsy |
| **1BR Rent** | $1,900-2,600 |
| **Safety** | ★★★☆☆ Varies |
| **Transit** | Some bus access |
| **Parking** | Moderate |

### Who It's For
- Artists on budget
- Those priced out of Silver Lake
- Adventurous types
- Latin culture appreciators

### Pros
- More affordable than Silver Lake
- Echo Park Lake (paddleboats!)
- Good tacos
- Diverse, authentic
- Artist community

### Cons
- Gentrifying (displacement tension)
- Safety varies by block
- Less polish than Silver Lake
- Some sketchy areas
- Getting expensive

---

## DTLA (Downtown)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Urban loft living, mixed |
| **1BR Rent** | $2,200-3,500 |
| **Safety** | ★★★☆☆ Highly variable |
| **Transit** | Best in LA (Metro hub) |
| **Parking** | Expensive |

### Who It's For
- Urban lifestyle seekers
- Those wanting transit
- Young professionals
- Loft lovers

### Pros
- Best transit access in LA
- Loft apartments
- Arts District is cool
- Grand Central Market
- Urban density (rare in LA)

### Cons
- Skid Row nearby (homelessness crisis)
- Safety very block-dependent
- Dead at night in parts
- Parking expensive
- Can feel apocalyptic

### Sub-Areas
- **Arts District:** Coolest, galleries, converted warehouses
- **Historic Core:** Grand Central Market, old buildings
- **South Park:** Newer towers, Crypto.com Arena
- **Financial District:** Dead at night
- **Fashion District:** Wholesale, not residential

### Critical Warning
Research EXACT building location. Blocks matter enormously in DTLA. Some beautiful lofts are steps from Skid Row.

---

## Koreatown (K-Town)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Dense, diverse, 24/7, food heaven |
| **1BR Rent** | $1,600-2,200 |
| **Safety** | ★★★☆☆ Average |
| **Transit** | B/D Line access |
| **Parking** | Terrible |

### Who It's For
- Budget-conscious
- Food lovers (Korean, diverse)
- Nightlife lovers (bars open late)
- Those wanting urban density

### Pros
- Most affordable central location
- Best Korean food in America
- 24/7 dining, drinking
- Metro access
- Dense, walkable

### Cons
- Crowded
- Parking nightmare
- Some crime
- Not pretty
- Noise (dense)

### Food Note
Koreatown has the highest concentration of restaurants per capita in LA. KBBQ, cafes, bars everywhere.

---

## Central Summary

| Neighborhood | Best For | Avoid If |
|--------------|----------|----------|
| **Hollywood** | Budget central | Safety-concerned |
| **West Hollywood** | LGBTQ+, nightlife | Quiet seekers |
| **Los Feliz** | Village feel | Need transit |
| **Silver Lake** | Peak trendy | Budget-focused |
| **Echo Park** | Budget artsy | Safety-focused |
| **DTLA** | Urban lifestyle | Nervous about homelessness |
| **Koreatown** | Food + budget | Need quiet |

### neighborhoods-east.md

# East & Northeast Neighborhoods — Los Angeles

Up-and-coming areas east of DTLA. More affordable, artsy, diverse. Gentrification in progress.

---

## Highland Park

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Gentrifying, artsy, hipster |
| **1BR Rent** | $1,800-2,500 |
| **Safety** | ★★★☆☆ Improving |
| **Transit** | A Line (Gold) |
| **Parking** | Moderate |

### Who It's For
- Artists on budget
- Those priced out of Silver Lake
- Vintage/thrift shoppers
- Young creatives

### Pros
- Most affordable hipster area
- York Blvd scene (cafes, vintage)
- A Line access
- Growing, improving
- Latino culture + hipster mix

### Cons
- Gentrification tension
- Safety still varies
- Far from Westside
- Some rough blocks
- Getting more expensive

### York Boulevard
Main hip strip with coffee shops, vintage stores, restaurants.

---

## Eagle Rock

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Artsy suburb, family-friendly |
| **1BR Rent** | $1,700-2,400 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- Creatives wanting safety
- Families on budget
- Occidental College community
- Quiet artsy seekers

### Pros
- Safer than Highland Park
- Colorado Blvd walkable
- Good schools
- Affordable
- Community feel

### Cons
- Far from everything
- Need car
- Limited nightlife
- Can feel sleepy

---

## Atwater Village

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Trendy, dog-friendly, village |
| **1BR Rent** | $2,100-2,800 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Moderate |

### Who It's For
- Dog owners
- Young professionals
- Those wanting Silver Lake vibe cheaper
- Walkable village seekers

### Pros
- Dog-friendly (parks, patios)
- Walkable strip (Glendale Blvd)
- Near Griffith Park
- Safe, improving
- LA River adjacent

### Cons
- Small area
- Getting expensive
- Parking on main street
- Near Glendale freeway (noise)

---

## Glassell Park

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Affordable, hilly, quiet |
| **1BR Rent** | $1,700-2,300 |
| **Safety** | ★★★☆☆ Varies |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- Budget seekers
- Those wanting quiet
- Artists needing space
- People OK with less polish

### Pros
- Affordable
- Quiet, residential
- Some views (hills)
- Near Eagle Rock, Highland Park

### Cons
- Not much there
- Need car
- Some sketchy spots
- No walkable strip

---

## Mount Washington

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Hilly, views, artsy quiet |
| **1BR Rent** | $2,000-2,800 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | None |
| **Parking** | Limited (hills) |

### Who It's For
- View seekers
- Artists wanting quiet
- Nature lovers (close to park)
- Commuters avoiding trendy prices

### Pros
- Views (city, mountains)
- Quiet, residential
- Near Southwest Museum
- Artsy community
- Near Elyria Canyon Park

### Cons
- Hilly (hard to walk)
- No walkable area
- Need car
- Limited services nearby

---

## Boyle Heights

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Historic Latino, changing |
| **1BR Rent** | $1,400-1,900 |
| **Safety** | ★★★☆☆ Varies |
| **Transit** | A Line (Gold) |
| **Parking** | Good |

### Who It's For
- Budget seekers
- Latino culture appreciators
- Anti-gentrification stance
- DTLA adjacent seekers

### Pros
- Most affordable near DTLA
- A Line access
- Authentic tacos
- Historic community
- Near DTLA

### Cons
- Gentrification resistance (tension)
- Safety varies
- Some industrial areas
- Not trendy

### Note
Boyle Heights has actively resisted gentrification. Be aware of community dynamics.

---

## Lincoln Heights

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Emerging, diverse, changing |
| **1BR Rent** | $1,500-2,100 |
| **Safety** | ★★★☆☆ Improving |
| **Transit** | A Line nearby |
| **Parking** | Good |

### Who It's For
- Budget seekers
- Artists needing space
- Those OK with rough edges
- DTLA overflow

### Pros
- Affordable
- Near DTLA
- Improving
- Space available

### Cons
- Still rough in parts
- Limited dining/services
- Some industrial
- Far from Westside

---

## Frogtown (Elysian Valley)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | LA River, artsy, emerging |
| **1BR Rent** | $1,900-2,600 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- River enthusiasts
- Kayakers, cyclists
- Artists
- Those wanting character

### Pros
- LA River access (kayaking!)
- Unique character
- Near Silver Lake
- Improving river parks
- Small community feel

### Cons
- Small, limited services
- Industrial pockets
- Can flood
- Limited transit

---

## Cypress Park

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Emerging, affordable |
| **1BR Rent** | $1,600-2,200 |
| **Safety** | ★★★☆☆ Varies |
| **Transit** | A Line |
| **Parking** | Good |

### Who It's For
- Budget seekers
- Highland Park overflow
- A Line commuters
- Artists

### Pros
- A Line access
- More affordable
- Near Highland Park
- Improving

### Cons
- Rougher than Highland Park
- Limited services
- Still developing
- Safety varies

---

## East LA Summary

| Neighborhood | Best For | Avoid If |
|--------------|----------|----------|
| **Highland Park** | Budget hipster | Safety-worried |
| **Eagle Rock** | Safe artsy family | Need nightlife |
| **Atwater Village** | Dogs, village feel | Need lots of space |
| **Glassell Park** | Budget quiet | Need walkability |
| **Mount Washington** | Views, quiet | Need services |
| **Boyle Heights** | Ultra budget | Uncomfortable with change |
| **Lincoln Heights** | Budget, DTLA adjacent | Need polish |
| **Frogtown** | LA River, character | Need services |
| **Cypress Park** | Budget + transit | Safety-worried |

### neighborhoods-index.md

# Neighborhood Quick Reference — Los Angeles

> Match users to neighborhoods based on budget, lifestyle, and priorities.

## Comparison Table

| Neighborhood | Area | Vibe | 1BR Rent ($/mo) | Safety | Best For |
|-------------|------|------|-----------------|--------|----------|
| **Santa Monica** | Westside | Beach, upscale, walkable | $2,800–4,000 | ★★★★★ | Beach lovers, tech workers |
| **Venice** | Westside | Artsy, edgy, trendy | $2,500–3,500 | ★★★☆☆ | Creatives, young professionals |
| **Culver City** | Westside | Revitalized, hip, family | $2,400–3,200 | ★★★★☆ | Tech workers, families |
| **Playa Vista** | Westside | Modern, tech hub, new | $2,600–3,400 | ★★★★★ | Tech workers, young families |
| **Mar Vista** | Westside | Affordable beach-adjacent | $2,200–2,800 | ★★★★☆ | Budget beach lifestyle |
| **Brentwood** | Westside | Affluent, quiet, family | $3,000–4,500 | ★★★★★ | Wealthy families, executives |
| **West Hollywood** | Central | LGBTQ+, nightlife, creative | $2,400–3,500 | ★★★★☆ | LGBTQ+, entertainment industry |
| **Hollywood** | Central | Tourist, mixed, gritty | $2,000–2,800 | ★★★☆☆ | Budget central, nightlife |
| **Los Feliz** | Central | Hipster, village, artsy | $2,200–3,200 | ★★★★☆ | Creatives, young professionals |
| **Silver Lake** | Central | Trendy, indie, cafes | $2,300–3,300 | ★★★★☆ | Hipsters, creatives |
| **Echo Park** | Central | Up-and-coming, diverse | $1,900–2,600 | ★★★☆☆ | Artists on budget |
| **DTLA** | Central | Urban, lofts, arts district | $2,200–3,500 | ★★★☆☆ | Urban lifestyle, young pros |
| **Koreatown** | Central | Dense, diverse, 24/7 | $1,600–2,200 | ★★★☆☆ | Budget central, nightlife |
| **Manhattan Beach** | South Bay | Beach town, affluent | $3,000–4,500 | ★★★★★ | Families, beach lifestyle |
| **Hermosa Beach** | South Bay | Young, party, volleyball | $2,400–3,200 | ★★★★★ | Young professionals, beach |
| **Redondo Beach** | South Bay | Family, affordable beach | $2,200–3,000 | ★★★★☆ | Families, beach on budget |
| **El Segundo** | South Bay | Aerospace, tech, quiet | $2,300–3,000 | ★★★★★ | Tech workers, aerospace |
| **Studio City** | Valley | Entertainment, quiet | $2,000–2,800 | ★★★★☆ | Entertainment industry |
| **Sherman Oaks** | Valley | Family, suburban | $1,900–2,600 | ★★★★☆ | Families, value seekers |
| **Burbank** | Valley | Studios, family, safe | $2,000–2,600 | ★★★★★ | Entertainment workers, families |
| **Glendale** | Valley | Armenian community, safe | $1,900–2,500 | ★★★★★ | Families, safe suburb |
| **Pasadena** | East | Historic, college, culture | $2,000–2,800 | ★★★★☆ | Families, academics |
| **Highland Park** | Northeast | Gentrifying, arts | $1,800–2,500 | ★★★☆☆ | Hipsters, artists |
| **Eagle Rock** | Northeast | Artsy, affordable | $1,700–2,400 | ★★★★☆ | Creatives on budget |

**Safety Key**: ★★★★★ = Very Safe | ★★★★☆ = Safe | ★★★☆☆ = Varies by block

## By Profile

| Looking For | Best Areas |
|-------------|------------|
| **Beach lifestyle** | Santa Monica, Manhattan Beach, Hermosa |
| **Tech/Silicon Beach** | Playa Vista, Culver City, Santa Monica |
| **Entertainment industry** | West Hollywood, Studio City, Burbank |
| **Budget + central** | Koreatown, Echo Park, Highland Park |
| **Family-friendly** | Pasadena, South Bay, Sherman Oaks |
| **Nightlife + social** | West Hollywood, Hollywood, Silver Lake |
| **Creative community** | Silver Lake, Los Feliz, Echo Park |
| **Quiet suburban** | Glendale, Burbank, Pasadena |

## Critical Weather Note

| Area | Summer Temps | Notes |
|------|--------------|-------|
| **Westside (coast)** | 70-80°F | June Gloom fog May-July |
| **Valley** | 85-105°F | 10-15°F hotter than coast |
| **DTLA** | 80-95°F | Heat island effect |
| **South Bay** | 72-82°F | Best beach weather |
| **Pasadena** | 85-100°F | Hot, dry summers |

**Key insight:** If you hate heat, avoid the Valley. If you hate fog, avoid the immediate coast May-July.

## Detailed Profiles

| Area Type | File |
|-----------|------|
| Westside | `neighborhoods-westside.md` |
| Hollywood/Central | `neighborhoods-central.md` |
| South Bay | `neighborhoods-southbay.md` |
| Valley | `neighborhoods-valley.md` |
| East/Northeast | `neighborhoods-east.md` |

### neighborhoods-southbay.md

# South Bay Neighborhoods — Los Angeles

Beach towns south of LAX. Best actual beach weather (less June Gloom), family-friendly, aerospace hub. Commute to Westside/DTLA is real.

---

## South Bay Overview

### Why South Bay

| Pro | Con |
|-----|-----|
| Best beach weather | Far from DTLA, Hollywood |
| Very safe | Commute to most jobs |
| Beach lifestyle daily | Less nightlife |
| Family-friendly | Can feel suburban |
| Aerospace jobs (SpaceX, etc.) | Expensive beach towns |

---

## Manhattan Beach

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Affluent beach town, volleyball, families |
| **1BR Rent** | $3,000-4,500 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Limited (some buses) |
| **Parking** | Moderate |

### Who It's For
- Affluent families
- Beach lifestyle seekers
- Volleyball people
- SpaceX/aerospace workers

### Pros
- Beautiful beach
- Downtown walkable
- Great schools
- Very safe
- Best beach weather

### Cons
- Expensive
- Far from central LA
- Can feel exclusive/preppy
- Limited nightlife

### The Strand
Walking/biking path along beach. Connects South Bay beaches.

---

## Hermosa Beach

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Young, party, volleyball |
| **1BR Rent** | $2,400-3,200 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Limited |
| **Parking** | Difficult |

### Who It's For
- Young professionals
- Beach + nightlife combo
- Volleyball community
- Social, active types

### Pros
- Pier Avenue nightlife
- Young energy
- Great beach
- More affordable than Manhattan
- Volleyball culture

### Cons
- Can be loud (parties)
- Limited parking
- Far from central LA
- Gets rowdy weekends

### Pier Avenue
Main strip with bars, restaurants. Gets packed weekend nights.

---

## Redondo Beach

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Family beach town, more affordable |
| **1BR Rent** | $2,200-3,000 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | C Line nearby |
| **Parking** | Better |

### Who It's For
- Families
- Beach on budget
- Those wanting South Bay value
- Pier/harbor lovers

### Pros
- More affordable
- Redondo Pier (restaurants)
- Family-friendly
- C Line access (some areas)
- Less pretentious

### Cons
- Less prestigious
- Some older areas
- Harbor can be industrial
- Further from The Strand culture

---

## El Segundo

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Aerospace hub, small town, quiet |
| **1BR Rent** | $2,300-3,000 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | C Line |
| **Parking** | Good |

### Who It's For
- SpaceX workers
- Aerospace/defense workers
- Those wanting quiet beach adjacent
- Small town feel seekers

### Pros
- Walking distance to SpaceX
- Quiet downtown
- Near LAX (easy travel)
- Own school district
- Safe, clean

### Cons
- Flight path noise (LAX)
- Can feel sleepy
- Limited dining/nightlife
- Not on beach (beach-adjacent)

### Main Street
Small walkable downtown with restaurants, shops.

---

## Playa del Rey

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Beach town, quieter, near LAX |
| **1BR Rent** | $2,400-3,000 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | C Line nearby |
| **Parking** | Good |

### Who It's For
- Beach lovers near Westside
- Frequent flyers (LAX close)
- Quieter beach seekers
- Playa Vista overflow

### Pros
- Beach access
- Near Playa Vista tech hub
- Less crowded than Hermosa/Manhattan
- More affordable
- Wetlands nature

### Cons
- Small area
- LAX noise
- Not much nightlife
- Can feel isolated

---

## Torrance

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Suburban, Japanese community, affordable |
| **1BR Rent** | $2,000-2,600 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- Families
- Budget South Bay seekers
- Japanese culture enthusiasts
- Honda employees

### Pros
- Most affordable South Bay
- Best Japanese food (Mitsuwa!)
- Safe, family-friendly
- Del Amo mall
- More space

### Cons
- Not on beach
- Suburban sprawl
- Far from central LA
- Can feel generic

### Japanese Food
Torrance has excellent Japanese food, including Mitsuwa marketplace.

---

## South Bay Summary

| Neighborhood | Best For | Avoid If |
|--------------|----------|----------|
| **Manhattan Beach** | Affluent beach life | Budget |
| **Hermosa Beach** | Young + beach + nightlife | Need quiet |
| **Redondo Beach** | Family beach value | Want prestige |
| **El Segundo** | Aerospace workers | Need nightlife |
| **Playa del Rey** | Quiet beach near Westside | Want action |
| **Torrance** | Budget + family | Need beach daily |

---

## Commute Reality

| From South Bay To | Time (Rush) | Time (Off-Peak) |
|-------------------|-------------|-----------------|
| **Santa Monica** | 30-60 min | 20-30 min |
| **Culver City** | 25-45 min | 15-25 min |
| **DTLA** | 45-90 min | 30-45 min |
| **Hollywood** | 45-75 min | 30-40 min |
| **El Segundo** | 5-15 min | 5-10 min |

**Key insight:** If you work in South Bay (SpaceX, aerospace), living here makes sense. If commuting to Westside/DTLA daily, think carefully.

### neighborhoods-valley.md

# Valley Neighborhoods — San Fernando Valley

The Valley gets a bad rap but offers excellent value: more space, safer neighborhoods, entertainment industry proximity. Trade-off: 10-15°F hotter in summer.

---

## Valley Overview

### Why Consider the Valley

| Pro | Con |
|-----|-----|
| 20-30% cheaper rent | 10-15°F hotter |
| More space (houses, yards) | "Over the hill" stigma |
| Very safe neighborhoods | Requires car |
| Studios nearby (Warner, Disney, Universal) | Less walkable |
| Family-friendly | Less trendy |

### Temperature Reality

| Season | Coast | Valley |
|--------|-------|--------|
| Summer high | 78°F | 95°F |
| Heat wave | 85°F | 105-115°F |
| Winter | Similar | Similar |

**AC is mandatory in the Valley.** Budget extra for electricity.

---

## Studio City

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Entertainment industry, quiet, family |
| **1BR Rent** | $2,000-2,800 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | B Line terminus (North Hollywood) |
| **Parking** | Good |

### Who It's For
- Entertainment industry workers
- Families
- People wanting Valley + some walkability
- Universal Studios commuters

### Pros
- Ventura Blvd restaurants/shops
- Near Universal, CBS
- Relatively walkable (for Valley)
- Good schools
- Safe

### Cons
- Hot summers
- Over the hill from Westside
- Traffic on Ventura
- Getting expensive

### Ventura Boulevard
Main strip with restaurants, cafes, shopping. Most walkable part of Valley.

---

## Sherman Oaks

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Suburban, family, safe |
| **1BR Rent** | $1,900-2,600 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- Families
- Value seekers
- People working in Valley
- Those wanting safe suburb feel

### Pros
- Affordable for LA
- Very safe
- Good schools
- Sherman Oaks Galleria
- More space

### Cons
- Hot
- Not exciting
- Need car
- Generic suburban

---

## Burbank

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Studios + suburban, family |
| **1BR Rent** | $2,000-2,600 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Metrolink |
| **Parking** | Good |

### Who It's For
- Entertainment industry (Warner, Disney)
- Families
- Safety-focused
- Small town feel seekers

### Pros
- Warner Bros, Disney, Netflix nearby
- Very safe
- Own downtown (walkable)
- Own police/fire (well-funded)
- Burbank Airport (easy flying)

### Cons
- Hot
- Can feel boring
- Limited nightlife
- Suburban

### Media District
Area around studios. Good for entertainment workers.

---

## Glendale

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Armenian community, safe, family |
| **1BR Rent** | $1,900-2,500 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Some |
| **Parking** | Good |

### Who It's For
- Families
- Armenian community
- Safety-prioritizers
- Budget-conscious safe seekers

### Pros
- Very safe (own police)
- Affordable
- Strong community
- Good food (Armenian, Middle Eastern)
- The Americana (outdoor mall)

### Cons
- Limited nightlife
- Can feel insular
- Hot
- Not trendy

---

## North Hollywood (NoHo)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Arts district, gentrifying, young |
| **1BR Rent** | $1,800-2,400 |
| **Safety** | ★★★☆☆ Varies |
| **Transit** | B Line terminus (Red Line) |
| **Parking** | Moderate |

### Who It's For
- Young creatives
- Budget-conscious
- Theater people (NoHo Arts District)
- Those wanting Metro access in Valley

### Pros
- Metro access (B Line)
- Arts District (theaters, galleries)
- More affordable
- Growing, improving
- Young energy

### Cons
- Safety varies by block
- Still rough in parts
- Hot
- Gentrifying but not there yet

### NoHo Arts District
Walkable area with theaters, cafes, galleries. Best part of NoHo.

---

## Toluca Lake

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Affluent, village, quiet |
| **1BR Rent** | $2,400-3,200 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- Wealthy families
- Entertainment industry executives
- Those wanting Valley + quality
- Bob's Big Boy fans

### Pros
- Beautiful, tree-lined
- Walking village (small)
- Very safe
- Near studios
- Bob's Big Boy (classic diner)

### Cons
- Small area
- Expensive for Valley
- Need car
- Hot

---

## Valley Village

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Quiet residential, affordable |
| **1BR Rent** | $1,800-2,400 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Near NoHo Metro |
| **Parking** | Good |

### Who It's For
- Budget Valley seekers
- Families
- People who don't need excitement
- Quiet lifestyle

### Pros
- Affordable
- Safe
- Near NoHo (walkable sometimes)
- Residential, quiet

### Cons
- Not exciting
- Hot
- Need car
- Generic

---

## Encino

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Affluent suburban, family |
| **1BR Rent** | $2,200-2,800 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | None |
| **Parking** | Good |

### Who It's For
- Affluent families
- People wanting space + safety
- Privacy seekers

### Pros
- Very safe
- Larger homes/yards
- Good schools
- Quiet

### Cons
- Far from everything
- Need car for everything
- Hot
- Isolated feeling

---

## Pasadena (Adjacent to Valley)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Historic, college town, cultural |
| **1BR Rent** | $2,000-2,800 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | A Line (Gold) |
| **Parking** | Moderate |

### Who It's For
- Academics (CalTech, JPL)
- Families
- History/architecture lovers
- Rose Bowl fans

### Pros
- Beautiful architecture
- Old Town walkable
- CalTech, JPL nearby
- Metro access (A Line)
- Rose Bowl

### Cons
- Hot (but not as bad as deep Valley)
- Far from Westside
- Limited nightlife
- Can feel sleepy

### Old Town
Walkable downtown with restaurants, shops, movie theater.

---

## Valley Summary

| Neighborhood | Best For | Avoid If |
|--------------|----------|----------|
| **Studio City** | Entertainment + walkable Valley | Hate heat |
| **Sherman Oaks** | Family value | Need excitement |
| **Burbank** | Entertainment workers, families | Need nightlife |
| **Glendale** | Safety, budget | Need trendy |
| **North Hollywood** | Budget + Metro | Safety-focused |
| **Toluca Lake** | Affluent Valley | Budget |
| **Encino** | Space, safety | Need urban |
| **Pasadena** | Culture, academics | Need Westside access |

### neighborhoods-westside.md

# Westside Neighborhoods — Los Angeles

The Westside is LA's premium coastal zone. Beach access, tech jobs (Silicon Beach), best weather. Also most expensive.

---

## Santa Monica

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Beach town meets urban, walkable, upscale |
| **1BR Rent** | $2,800-4,000 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | E Line to DTLA, good buses |
| **Parking** | Difficult, expensive |

### Who It's For
- Tech workers (walking distance to many offices)
- Beach lovers willing to pay premium
- People who want walkability
- Fitness-focused (beach, cycling)

### Pros
- Walking/biking lifestyle possible
- Beach access daily
- Great restaurants, bars
- E Line to DTLA
- Safe, clean

### Cons
- EXPENSIVE
- Tourists everywhere (pier area)
- June Gloom (coastal fog May-July)
- Parking nightmare
- Can feel "too nice" / sterile

### Sub-Areas
- **Downtown SM:** Most walkable, most expensive
- **Ocean Park:** South SM, more residential
- **North of Montana:** Ultra-wealthy, quiet

---

## Venice

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Artsy, edgy, gentrified but gritty |
| **1BR Rent** | $2,500-3,500 |
| **Safety** | ★★★☆☆ Varies by block |
| **Transit** | Buses, bikeable |
| **Parking** | Difficult |

### Who It's For
- Creatives, artists
- Young professionals who want edge
- People who don't mind some grittiness
- Beach + nightlife combo seekers

### Pros
- Creative energy, murals, galleries
- Venice Canals (beautiful, quiet)
- Abbot Kinney (shops, food)
- Beach lifestyle
- More affordable than Santa Monica

### Cons
- Homeless presence (boardwalk especially)
- Sketchy at night in parts
- Parking terrible
- Gentrification tension
- Boardwalk can feel unsafe

### Sub-Areas
- **Canals:** Quiet, beautiful, residential
- **Abbot Kinney:** Trendy shops, expensive
- **Boardwalk area:** Tourist, sketchy at night
- **Silicon Beach edge:** Tech offices, newer

---

## Culver City

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Revitalized, hip, family-friendly |
| **1BR Rent** | $2,400-3,200 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | E Line, buses |
| **Parking** | Better than coast |

### Who It's For
- Tech workers (Sony, Amazon, Apple nearby)
- Young families
- People wanting Westside without beach prices
- Food lovers

### Pros
- Trendy restaurants, bars
- Studios (Sony, Amazon)
- E Line access
- More affordable than beach cities
- Good coffee shops, cafes

### Cons
- Getting expensive quickly
- Can be hot (no ocean breeze)
- Some industrial areas
- Traffic on main roads

### Sub-Areas
- **Downtown Culver:** Walkable, restaurants
- **Culver Studios area:** Near Sony
- **Hayden Tract:** Design district

---

## Playa Vista

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | New development, tech campus feel |
| **1BR Rent** | $2,600-3,400 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Limited (car-focused) |
| **Parking** | Good |

### Who It's For
- Tech workers (Google, Meta nearby)
- Young professionals
- People who like new/modern
- Those prioritizing safety over character

### Pros
- Modern buildings, amenities
- Near beach but not on it
- Google, Meta offices walking distance
- Very safe, clean
- Good parks, wetlands

### Cons
- Sterile, no character
- Feels like a planned development
- Limited nightlife
- Need car for most things
- Not "real LA" feeling

---

## Mar Vista

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Affordable Westside, residential |
| **1BR Rent** | $2,200-2,800 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Buses |
| **Parking** | Good |

### Who It's For
- Budget-conscious Westside seekers
- Families
- People who don't need nightlife
- Commuters to Santa Monica/Culver City

### Pros
- More affordable than neighbors
- Near beach (10-15 min drive)
- Farmer's market (Sundays)
- Quiet, residential
- Good for families

### Cons
- Not walkable
- Less exciting
- Need car
- Generic suburban feel in parts

---

## Brentwood

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Affluent, quiet, family |
| **1BR Rent** | $3,000-4,500 |
| **Safety** | ★★★★★ Very safe |
| **Transit** | Limited |
| **Parking** | Good |

### Who It's For
- Wealthy families
- Executives
- People wanting quiet + quality
- Those willing to pay for premium

### Pros
- Beautiful, safe, quiet
- Great schools
- San Vicente running path
- Near Getty Center
- Premium quality of life

### Cons
- Very expensive
- Not walkable (car required)
- Can feel isolated
- Limited nightlife/dining variety
- "Bubble" feeling

---

## Pacific Palisades

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Ultra-wealthy, beach + canyon |
| **1BR Rent** | $3,500+ (limited rentals) |
| **Safety** | ★★★★★ Very safe |
| **Transit** | None |
| **Parking** | Good |

### Who It's For
- Wealthy families
- People wanting nature + beach
- Privacy seekers
- Those with kids (great schools)

### Pros
- Beach access (Will Rogers)
- Canyon hiking
- Beautiful, quiet
- Top schools
- Celebrity enclave

### Cons
- Extremely expensive
- Far from everything
- No nightlife
- Fire risk (canyon areas)
- Need car for everything

---

## West LA

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Mixed residential, near UCLA |
| **1BR Rent** | $2,300-3,000 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Buses |
| **Parking** | Moderate |

### Who It's For
- UCLA students/staff
- Young professionals
- People wanting central Westside location
- Budget-conscious Westside seekers

### Pros
- Central location
- Near Sawtelle (Japanese food)
- Affordable for Westside
- Near UCLA

### Cons
- Generic
- Traffic heavy
- Not much character
- No distinct identity

---

## Sawtelle (Japantown)

### Overview
| Aspect | Detail |
|--------|--------|
| **Vibe** | Japanese food hub, trendy |
| **1BR Rent** | $2,400-3,000 |
| **Safety** | ★★★★☆ Safe |
| **Transit** | Limited |
| **Parking** | Moderate |

### Who It's For
- Food lovers (especially Japanese)
- Young professionals
- Those wanting walkable food scene
- Asian community

### Pros
- Best Japanese food outside Little Tokyo
- Trendy cafes, shops
- Walkable strip
- Near Westside offices

### Cons
- Small area
- Gets crowded
- Parking on Sawtelle Blvd difficult
- Not much beyond the strip

---

## Westside Summary

| Neighborhood | Best For | Avoid If |
|--------------|----------|----------|
| **Santa Monica** | Beach + walkability | Budget-conscious |
| **Venice** | Creative edge | Safety-focused |
| **Culver City** | Value + trendy | Need beach daily |
| **Playa Vista** | Tech workers | Want character |
| **Mar Vista** | Budget Westside | Need excitement |
| **Brentwood** | Wealthy families | Budget or nightlife |
| **Pacific Palisades** | Ultra-premium | Budget or urban life |
| **West LA** | Central, affordable | Want distinct character |
| **Sawtelle** | Food lovers | Need large area |

### resident.md

# Moving & Settling Guide — Los Angeles

## Before You Move

### What to Know

1. **You need a car** — Accept this and budget $400-700/month
2. **Choose neighborhood carefully** — Where you live = your lifestyle
3. **Weather varies by location** — Valley is 10-15°F hotter than coast
4. **It's expensive** — Budget $4,000-6,000/month minimum for single person
5. **Job first** — Don't move without employment or 6+ months savings

### Research Your Neighborhood

- Visit at different times of day
- Check traffic to likely workplace
- Talk to locals if possible
- Use Google Street View extensively

---

## Finding Housing

### Where to Search

| Platform | Best For |
|----------|----------|
| **Apartments.com** | Large complexes |
| **Zillow** | All types |
| **Craigslist** | Still active in LA, be careful |
| **Facebook groups** | Room shares, sublets |
| **Westside Rentals** | Premium listings |
| **PadMapper** | Good filtering |
| **Radpad** | Newer buildings |

### Application Requirements

- Proof of income (2-3x rent)
- Credit check (~$35-50 fee)
- Previous landlord references
- Employment verification
- First month + security deposit (usually one month)
- Sometimes last month too

### Common Lease Terms

- 12-month standard
- Month-to-month rare, more expensive
- Rent control: Applies to buildings pre-1979 (LA City)
- Pets: Often extra deposit ($250-500) + monthly fee

### Red Flags

- No in-person showing → probably scam
- Way below market rent → scam
- Pressure to wire money → scam
- Won't provide lease before signing → avoid

---

## Getting Set Up

### Driver's License

**Must get CA license within 10 days of establishing residency.**

| Step | Where | Cost |
|------|-------|------|
| 1. DMV appointment | dmv.ca.gov | |
| 2. REAL ID application | DMV | $41 |
| 3. Written test | DMV | Included |
| 4. Driving test (if no valid license) | DMV | Included |

**Tip:** Appointments book weeks out. Schedule immediately.

### Vehicle Registration

If bringing a car from another state:

| Step | Deadline | Cost |
|------|----------|------|
| Smog check | Before registration | $50-80 |
| Register vehicle | Within 20 days | ~$200-400 (varies by value) |
| Get CA plates | | Included |

**Note:** CA registration is expensive. Budget ~$400/year.

### Utilities

| Utility | Provider | Notes |
|---------|----------|-------|
| **Electric** | LADWP (LA City) or SCE | Automatic transfer usually |
| **Gas** | SoCalGas | |
| **Water** | LADWP (often with electric) | Sometimes included in rent |
| **Trash** | LADWP (often included) | |
| **Internet** | Spectrum (most common), AT&T | ~$60-100/month |

**LADWP:** ladwp.com — Sign up online, deposit may be required

### Internet Options

| Provider | Speed | Price | Notes |
|----------|-------|-------|-------|
| **Spectrum** | 200-940 Mbps | $50-100 | Most available |
| **AT&T Fiber** | 1 Gbps | $80-120 | Limited areas |
| **Starlink** | Variable | $120 | Good for remote areas |

---

## Getting a Car

### Buying

| Option | Pros | Cons |
|--------|------|------|
| **Dealership (new)** | Warranty, financing | More expensive |
| **Dealership (used)** | Some warranty, financing | Markup |
| **Private (Craigslist, FB)** | Cheaper | Risk, cash only |
| **CarMax** | Easy, no haggle | Premium price |
| **Carvana** | Delivered, 7-day return | Premium price |

### Leasing vs Buying

- **Lease:** Lower monthly, but high mileage area (12k/year often not enough)
- **Buy:** Higher monthly, but yours. Makes more sense in LA.

### Insurance

**CA insurance is expensive.** Budget $150-300/month.

| Factor | Impact |
|--------|--------|
| Under 25 | +50-100% |
| Tickets/accidents | +20-50% |
| Nice car | +30-50% |
| Good credit | -10-20% |

**Minimum coverage:** Liability only legal, but collision recommended.

---

## Banking

### Major Banks with LA Presence

| Bank | Notes |
|------|-------|
| **Chase** | Many branches, good app |
| **Bank of America** | Many ATMs |
| **Wells Fargo** | Widespread |
| **Charles Schwab** | No ATM fees worldwide |
| **Online (Ally, etc.)** | Good rates, limited physical |

### Credit Unions

- LA Federal Credit Union
- First Entertainment Credit Union (industry workers)
- Kinecta

---

## Healthcare

### Finding a Doctor

| Need | How |
|------|-----|
| **Primary care** | Zocdoc, insurance directory |
| **Urgent care** | CityMD, Carbon Health, CVS |
| **Emergency** | Cedars-Sinai, UCLA, Providence |

### Major Hospital Systems

| System | Locations | Notes |
|--------|-----------|-------|
| **Cedars-Sinai** | Beverly Hills area | Top-rated |
| **UCLA Health** | Westwood + others | Academic, excellent |
| **Providence** | Multiple | Catholic system |
| **Kaiser** | Multiple | If you have Kaiser |

### Health Insurance

- **Employer:** Most common
- **Covered California:** Marketplace if no employer coverage
- **Medi-Cal:** If income-qualifying

---

## Earthquake Preparedness

### Essential Kit

| Item | Quantity |
|------|----------|
| **Water** | 1 gallon per person per day × 3 days |
| **Food** | Non-perishable, 3 days |
| **Flashlight** | With batteries |
| **First aid kit** | Basic |
| **Cash** | Small bills, $100-300 |
| **Phone charger** | Battery pack |
| **Radio** | Battery or crank |
| **Shoes by bed** | For broken glass |

### Apps

| App | Purpose |
|-----|---------|
| **MyShake** | Official CA earthquake warning |
| **ShakeAlertLA** | LA-specific alerts |
| **Ready LA** | Emergency info |

### Basic Knowledge

- **Drop, cover, hold on** — Under table/desk
- **Doorways are NOT safer** — Old myth
- **Expect aftershocks** — Can continue for days
- **Check for damage** — Gas leaks, structural

---

## Fire Season Preparedness

### If You Live in Fire Zone (Hills/Canyons)

- **Know evacuation routes** — Multiple options
- **Go bag ready** — Documents, meds, essentials
- **Defensible space** — Clear brush around property
- **Sign up for alerts** — LA County Alert

### Air Quality

- **N95 masks** — Keep supply
- **Air purifier** — For home during smoke events
- **Check AirNow.gov** — Before outdoor activities

---

## Neighborhood Life

### Getting to Know Your Area

- Walk around different times
- Find your coffee shop, grocery, gym
- Introduce yourself to neighbors
- Join Nextdoor (with skepticism)
- Find local Facebook groups

### Essential Apps

| App | Purpose |
|-----|---------|
| **Waze** | Traffic navigation |
| **SpotHero** | Parking deals |
| **ParkMobile** | Street parking payment |
| **Metro TAP** | Transit |
| **Citizen** | Local incidents (use sparingly) |
| **Nextdoor** | Neighborhood (take with grain of salt) |

---

## Building Community

### Finding Your People

| Interest | Where |
|----------|-------|
| **Fitness** | Gyms, running clubs, hiking groups |
| **Creative** | Coffee shops, coworking, classes |
| **Sports** | Rec leagues, pickup games |
| **Professional** | Industry meetups, happy hours |
| **Spiritual** | Churches, temples, meditation centers |

### Meetup Categories

- Tech/startup meetups
- Hiking groups (many)
- Photography walks
- Running clubs
- Creative writing
- Industry-specific

### The Reality

LA can feel lonely at first. Everyone is busy, traffic limits spontaneous hangouts. It takes effort to build community. Give it 6-12 months before judging.

---

## Summary Checklist

### First Week
- [ ] Sign lease, get keys
- [ ] Set up utilities (LADWP, SoCalGas, internet)
- [ ] Get California driver's license (schedule DMV)
- [ ] Register car (if bringing one)
- [ ] Open local bank account (optional)

### First Month
- [ ] Find primary care doctor
- [ ] Build earthquake kit
- [ ] Learn neighborhood (grocery, coffee, gym)
- [ ] Figure out commute patterns
- [ ] Download essential apps

### First 90 Days
- [ ] Register to vote (California)
- [ ] Join something social (gym, group, class)
- [ ] Explore different neighborhoods
- [ ] Establish routines
- [ ] Find your favorite taco spot

### safety.md

# Safety Guide — Los Angeles (Honest Assessment)

## Overview

LA is generally safe, but it's a huge city with massive variation block-to-block. Most neighborhoods are quite safe. Problems are concentrated in specific areas.

**Key insight:** LA feels less "street-level dangerous" than SF or NYC. Main concerns are property crime and driving safety.

---

## Areas with Caution

### Skid Row (DTLA)

**Boundaries:** 3rd to 7th Street, Main to Alameda (DTLA)

- Largest homeless concentration in US
- Open drug use and mental health crises
- Walk around, not through
- **Day:** Avoid if possible
- **Night:** Do not enter

### Parts of Hollywood

- **Hollywood Blvd tourist area:** Pickpockets, scams, aggressive characters
- **North of Hollywood Blvd:** Gets sketchy quickly in some blocks
- **Day:** Tourist area is fine, just crowded
- **Night:** Stick to main streets, Uber if unsure

### South LA

- Higher crime in some neighborhoods
- NOT a tourist area
- Improving in some parts (Leimert Park, Hyde Park)
- Research specific blocks before renting

### MacArthur Park Area

- Historically rough, still some issues
- Near Koreatown but feels different
- Gentrification changing some blocks

---

## Generally Safe Areas

| Area | Safety Level | Notes |
|------|-------------|-------|
| **Santa Monica** | Very Safe | Tourist-friendly, police presence |
| **Beverly Hills** | Very Safe | Private security, residential |
| **Westside beaches** | Safe | Normal beach city awareness |
| **South Bay** | Very Safe | Family beach towns |
| **Pasadena** | Very Safe | Historic, residential |
| **Burbank/Glendale** | Very Safe | Suburban, low crime |
| **Studio City/Sherman Oaks** | Very Safe | Residential Valley |
| **Culver City** | Safe | Revitalized, tech hub |
| **Los Feliz/Silver Lake** | Safe | Trendy, walkable (mostly) |

---

## Safety by Activity

### Walking

| Time | Safe Areas | Caution Areas | Avoid |
|------|------------|---------------|-------|
| **Day** | Most neighborhoods | Hollywood tourist area | Skid Row |
| **Night** | Westside, South Bay, Valley | DTLA, Hollywood | Skid Row, sketchy blocks |
| **Late night** | Residential areas OK | Most commercial areas | Anywhere unfamiliar |

### Driving

| Concern | Reality |
|---------|---------|
| **Car break-ins** | Less than SF, still common at trailheads, tourist spots |
| **Road rage** | Real. Stay calm, don't engage |
| **Freeway shootings** | Rare but reported. Don't cut people off. |
| **DUI enforcement** | Aggressive. Use Uber if drinking. |

**Tips:**
- Don't leave ANYTHING visible in car
- Trailhead parking = target for break-ins
- Lock doors while driving
- Don't engage with aggressive drivers

### Public Transit

| Line | Safety |
|------|--------|
| **E Line (to beach)** | Generally fine |
| **B/D Line (Hollywood)** | Fine during day, more aware at night |
| **A Line (to Long Beach)** | More rough in South LA portions |
| **Buses** | Varies by neighborhood |

**Tips:**
- Day travel is fine
- Night: sit near driver, stay alert
- Keep phone and valuables secured

---

## Homelessness Context

### Reality
- Visible in many areas (not just Skid Row)
- DTLA, Venice Beach, Hollywood areas affected
- Most homeless people are not dangerous
- Mental health and drug issues affect some

### Areas Most Affected
- Skid Row (DTLA) — by far worst
- Venice Beach boardwalk
- Parts of Hollywood
- Some freeway underpasses
- Parks (Echo Park, MacArthur Park areas)

### How to Handle
- Walk past, don't engage if uncomfortable
- Most people will leave you alone
- Aggressive behavior is rare but call 911 if threatened
- Don't leave food in car (attracts searching)

---

## Natural Disasters

### Earthquakes

**Reality:** They happen. Usually minor. Buildings are built for it.

**What to Have:**
- 3 days water (1 gallon/person/day)
- Non-perishable food
- Flashlight, batteries
- First aid kit
- Cash (ATMs may not work)
- Phone charger
- Shoes by bed (broken glass)

**During a Quake:**
- **Inside:** Drop, cover, hold on (under table/desk)
- **Outside:** Move away from buildings, power lines
- **Driving:** Pull over, stay in car
- **After:** Expect aftershocks, check for damage

**Apps:**
- **MyShake** — Earthquake early warning (CA official)
- **ShakeAlertLA** — City warning system

### Wildfires (Fire Season: June-December)

| If You Live In | Fire Risk |
|----------------|-----------|
| **Hills/canyons** | HIGH — evacuation zones |
| **Beach cities** | LOW — ocean buffer |
| **Valley floor** | LOW-MEDIUM |
| **Malibu/Pacific Palisades** | HIGH — history of major fires |

**During Fire Season:**
- Air quality can be bad (get N95 masks)
- Follow evacuation orders immediately
- Have "go bag" ready if in fire zone
- Watch for red flag warnings

**Apps:**
- **Watch Duty** — Best fire tracking app
- **AirNow** — Air quality
- **Ready LA** — Emergency alerts

### Mudslides (Rainy Season: Dec-Mar)

- Follow fires, especially in burn areas
- Canyon and hillside homes at risk
- Obey evacuation orders

---

## Property Crime

### Car Break-ins

| Location | Risk |
|----------|------|
| **Trailhead parking** | HIGH |
| **Tourist spots (Hollywood sign area)** | HIGH |
| **Beach parking lots** | MEDIUM |
| **Residential streets** | LOW-MEDIUM |
| **Secure garages** | LOW |

**Prevention:**
- Leave NOTHING visible
- Empty trunk BEFORE arriving (they watch)
- Use garages when possible
- Don't rely on tinted windows

### Package Theft

- Common in apartment buildings
- Use Amazon Locker or office delivery
- Many buildings have package rooms now
- Ring cameras help but don't prevent

### Bike Theft

- Very common
- U-lock through frame, not just wheel
- Register bike with LAPD
- Don't leave expensive bikes outside

---

## Emergency Numbers

| Service | Number |
|---------|--------|
| **Emergency** | 911 |
| **LAPD Non-emergency** | 877-ASK-LAPD (877-275-5273) |
| **Poison Control** | 1-800-222-1222 |
| **Mental Health Crisis** | 988 (new national line) |
| **Fire/AQI Info** | 311 |

---

## The Honest Summary

**LA is safe for most people in most places.** Key points:

- **Not as street-level sketchy** as SF or parts of NYC
- **Biggest concerns:** Property crime, traffic, natural disasters
- **Block-by-block variation:** Always research specific areas
- **Skid Row:** Only area to actively avoid
- **Prepare for disasters:** Earthquake kit is non-negotiable

Don't let fear stop you from enjoying LA, but be smart about where you park, where you walk late at night, and have an earthquake kit ready.

### startup.md

# Startup Guide — Los Angeles

## LA Startup Scene Overview

LA is the #3 startup ecosystem in the US (after SF and NYC). Growing rapidly, especially in entertainment tech, gaming, consumer brands, and aerospace.

### LA vs SF Startups

| Aspect | LA | SF |
|--------|-------|-------|
| **VC density** | Growing, less saturated | Highest in world |
| **Talent pool** | Diverse, entertainment + tech | Tech-focused |
| **Cost** | 20-30% cheaper | Most expensive |
| **Culture** | More casual, entertainment overlap | Intense, tech-centric |
| **Industries** | Entertainment, consumer, aerospace | Enterprise, fintech, SaaS |

---

## Strong Industries

### Entertainment Tech
- Streaming platforms
- Content tools
- Creator economy
- Gaming
- VR/AR entertainment

**Companies:** Snap, Hulu, Pluto TV, Cameo, PatreonLA

### Gaming
- Mobile gaming
- Console studios
- Esports
- Gaming tools

**Companies:** Riot Games, Activision, Scopely, Jam City

### Aerospace/Defense
- SpaceX effect: created ecosystem
- New space companies
- Defense tech growing

**Companies:** SpaceX, Anduril, Relativity Space, Astra

### Consumer Brands (DTC)
- LA understands brands/lifestyle
- Influencer ecosystem helps
- Strong creative talent

**Companies:** Dollar Shave Club (sold), The Honest Company, Goop

### Creator Economy
- YouTube HQ in Bay Area but creators in LA
- Influencer marketing
- Creator tools

**Companies:** MrBeast operations, MCNs, creator tools

---

## Funding Landscape

### Major VC Firms with LA Presence

| Firm | Focus |
|------|-------|
| **Andreessen Horowitz (a16z)** | Games, consumer, crypto |
| **Upfront Ventures** | LA-focused, multi-stage |
| **Greycroft** | Consumer, entertainment |
| **TenOneTen** | LA seed stage |
| **M13** | Consumer brands |
| **Crosscut Ventures** | LA seed, Series A |
| **Amplify** | LA-based |
| **Science Inc** | Studio model, LA |

### Accelerators

| Program | Focus | Notes |
|--------|-------|-------|
| **Y Combinator** | General | Remote now, but SF demo day |
| **Techstars LA** | LA-specific | Multiple tracks |
| **MuckerLab** | LA seed | Very LA-focused |
| **Grid110** | Underrepresented | South LA based |
| **Launchpad LA** | Mentorship | No investment |
| **Disney Accelerator** | Entertainment | Unique access |

### Funding Amounts (Typical)

| Stage | Range | Notes |
|-------|-------|-------|
| **Pre-seed** | $250K-1M | Angels, micro-VCs |
| **Seed** | $1-4M | Seed funds, some A funds |
| **Series A** | $8-20M | Institutional |
| **Series B** | $20-60M | Growth |

---

## Coworking & Incubators

| Space | Location | Vibe |
|-------|----------|------|
| **Cross Campus** | Santa Monica, DTLA | Tech-focused |
| **WeWork** | Multiple | Corporate |
| **Second Home** | Hollywood | Creative |
| **Industrious** | Multiple | Premium |
| **Blankspaces** | Multiple | Affordable |
| **CTRL Collective** | Playa Vista | Tech hub |

### Startup-Friendly Neighborhoods

| Area | Why |
|------|-----|
| **Santa Monica** | Original Silicon Beach, VCs nearby |
| **Playa Vista** | Tech campus feel |
| **Culver City** | Growing tech hub |
| **DTLA** | Cheaper, urban |
| **Pasadena** | CalTech spinoffs |

---

## Hiring & Talent

### Where to Find Talent

| Role | Where to Look |
|------|---------------|
| **Engineering** | LinkedIn, AngelList, tech meetups |
| **Design** | Art Center grads, Dribbble, Behance |
| **Creative** | USC/UCLA grads, agencies |
| **Marketing** | Strong local talent pool |
| **Sales** | LinkedIn, referrals |

### Salary Expectations (Startup)

| Role | Seed Stage | Series A+ |
|------|------------|-----------|
| **Engineer** | $100-150K + equity | $140-200K + equity |
| **Designer** | $80-120K + equity | $120-170K + equity |
| **Marketing** | $80-120K + equity | $120-180K + equity |
| **Sales** | $80-100K + commission | $120-150K + commission |

### Equity Reality
- Early employees: 0.5-2%
- Later hires: 0.01-0.1%
- Vesting: 4 years, 1 year cliff standard

---

## Networking

### Events & Conferences

| Event | When | For |
|-------|------|-----|
| **LA Tech Week** | Annual | Whole ecosystem |
| **Upfront Summit** | January | VCs, founders |
| **Silicon Beach Fest** | Summer | Community |
| **TechCrunch Disrupt** | October (SF but many LA folks) | Startups |

### Regular Meetups
- LA Tech Happy Hour
- Silicon Beach meetups
- Various Meetup.com groups
- Industry-specific (gaming, entertainment, etc.)

### Informal Networking
- Coffee meetings (LA loves coffee)
- Running/fitness groups
- Beach volleyball pickup
- House parties, events

---

## Legal & Admin

### Entity Formation
- Delaware C-Corp standard for VC-backed
- California LLC for smaller/bootstrapped
- Get a startup lawyer (many defer fees)

### Recommended Service Providers

| Service | Options |
|---------|---------|
| **Banking** | Mercury, SVB (careful), Brex |
| **Legal** | Cooley, Goodwin, WSGR |
| **Accounting** | Early stage: Pilot, Bench |
| **HR/Payroll** | Gusto, Rippling |
| **Insurance** | Vouch |

### California Considerations
- Higher taxes than other states
- Strong employee protections
- Non-competes unenforceable (good for hiring)
- Prop 65 warnings if consumer product

---

## Raising in LA

### How LA Differs
- **Less formal:** Coffee meetings more than pitch decks initially
- **Entertainment overlap:** VCs often have entertainment connections
- **Consumer expertise:** LA understands brands, culture
- **Relationship-driven:** Network matters a lot

### Pitch Tips
- Lead with market/traction
- Entertainment angle if relevant
- Show you understand LA's strengths
- Don't pretend to be SF

### Meeting VCs
- Warm intros strongly preferred
- LinkedIn cold outreach works sometimes
- Attend events, build relationships
- Angels often bridge to VCs

---

## Bootstrapping in LA

### Why It's Viable
- Lower burn than SF
- Strong freelance talent
- Consumer revenue models work
- Agency-to-product path

### Cost Structure (Lean)

| Item | Monthly |
|------|---------|
| **2 founders, no salary** | $0 |
| **Coworking** | $600 |
| **Software** | $200 |
| **Legal/Admin** | $200 |
| **TOTAL** | **~$1,000** |

Add living expenses ($3,500-5,000/founder in LA).

---

## Success Stories (LA Origin)

| Company | Founded | Exit/Status |
|---------|---------|-------------|
| **Snap** | 2011 | Public ($15B+) |
| **Dollar Shave Club** | 2011 | Acquired $1B |
| **The Honest Company** | 2011 | Public |
| **SpaceX** | 2002 | $150B+ valuation |
| **Hulu** | 2007 | Acquired by Disney |
| **Scopely** | 2011 | Acquired $4.9B |
| **Riot Games** | 2006 | Acquired by Tencent |

---

## Summary for AI Agent

For startup questions:

1. **Ecosystem:** #3 in US, growing, less saturated than SF
2. **Strong sectors:** Entertainment tech, gaming, aerospace, consumer
3. **Funding:** Upfront, Greycroft, TenOneTen are LA-focused
4. **Cost:** 20-30% cheaper than SF
5. **Culture:** More casual, entertainment industry overlap
6. **Where:** Santa Monica/Playa Vista (tech), Pasadena (deep tech)

### student.md

# Student Guide — Los Angeles

## Major Universities

### UCLA (University of California, Los Angeles)

| Aspect | Detail |
|--------|--------|
| **Location** | Westwood |
| **Type** | Public research university |
| **Undergrad** | ~32,000 |
| **Strengths** | Film, Medicine, Engineering, Business |
| **Campus** | Beautiful, self-contained |

**Living Near UCLA:**
- **Westwood:** Walking distance, expensive ($2,500-3,500 1BR)
- **Palms/Mar Vista:** More affordable, 10-15 min drive
- **Santa Monica:** Bikeable, beach access, expensive

**Budget:** $2,000-2,500/month all-in for modest living

---

### USC (University of Southern California)

| Aspect | Detail |
|--------|--------|
| **Location** | South LA (near DTLA) |
| **Type** | Private research university |
| **Undergrad** | ~20,000 |
| **Strengths** | Film (top program), Business, Engineering |
| **Campus** | Self-contained, security |

**Living Near USC:**
- **On campus:** Required for many freshmen
- **North of campus:** Improving, still research blocks
- **DTLA:** 10-15 min, more options
- **Koreatown:** Affordable, 15-20 min

**Budget:** $2,200-3,000/month (higher due to private school area)

**Safety Note:** Campus is safe, surrounding area varies significantly.

---

### CalTech (California Institute of Technology)

| Aspect | Detail |
|--------|--------|
| **Location** | Pasadena |
| **Type** | Private, STEM focus |
| **Undergrad** | ~1,000 (tiny) |
| **Strengths** | Physics, Engineering, Science |
| **Campus** | Small, intimate |

**Living Near CalTech:**
- **Pasadena:** Safe, affordable for LA ($2,000-2,500)
- **South Pasadena:** Quieter, cute
- **Old Town:** Walkable dining/entertainment

---

### Cal State Schools

| School | Location | Notes |
|--------|----------|-------|
| **CSUN** | Northridge (Valley) | Large, diverse |
| **Cal State LA** | East LA | Commuter school |
| **CSULB** | Long Beach | Beach access |
| **Cal Poly Pomona** | Pomona | Engineering focus |

---

### Community Colleges

| School | Location | Transfer to |
|--------|----------|-------------|
| **Santa Monica College** | Santa Monica | UCLA (strong pathway) |
| **Pasadena City College** | Pasadena | Cal States, UCs |
| **LA City College** | Hollywood | Various |

---

## Art/Design Schools

| School | Focus | Location |
|--------|-------|----------|
| **Art Center** | Design, Auto design | Pasadena |
| **CalArts** | Animation, Art | Valencia |
| **Otis** | Design, Fashion | Westchester |
| **LA Film School** | Film, Audio | Hollywood |
| **AFI** | Film (grad only) | Hollywood |
| **UCLA TFT** | Film, TV, Digital | UCLA |
| **USC SCA** | Film (top ranked) | USC |

---

## Student Budgets

### Monthly Breakdown

| Category | Low | Medium | Comfortable |
|----------|-----|--------|-------------|
| **Housing** | $1,200 (roommates) | $1,800 (studio/share) | $2,500 (1BR) |
| **Food** | $300 | $450 | $600 |
| **Transport** | $100 (bus) | $300 (car share) | $500 (own car) |
| **Phone** | $50 | $80 | $100 |
| **Entertainment** | $100 | $200 | $300 |
| **Books/Supplies** | $50 | $100 | $150 |
| **TOTAL** | **$1,800** | **$2,930** | **$4,150** |

### Saving Money

- **Roommates:** Cut rent by 30-50%
- **Meal prep:** Campus dining is expensive
- **Student discounts:** Metro, museums, software
- **Used books:** Chegg, Amazon, library
- **Free entertainment:** Beaches, hiking, campus events

---

## Part-Time Work

### On-Campus
- Library, dining, recreation
- Research assistants
- TA positions (grad)
- 20 hours/week limit typically

### Off-Campus
| Type | Pay | Notes |
|------|-----|-------|
| **Tutoring** | $20-50/hr | Flexible, good pay |
| **Food service** | $16-20/hr | Tips variable |
| **Retail** | $16-18/hr | Malls, shops |
| **Gig work** | Variable | DoorDash, Uber (need car) |
| **Entertainment PA** | $150-250/day | Irregular, connections |

### Internships
- Entertainment: Competitive, often unpaid (illegal but happens)
- Tech: Well-paid, Westside focus
- Startups: Variable, equity sometimes

---

## Transportation

### Without a Car

| Option | Cost | Reality |
|--------|------|---------|
| **Metro** | $50/month student | Limited but works for some |
| **Bus** | Same | Good in Westside, DTLA |
| **Bike** | One-time | Beach areas, flat areas OK |
| **Uber/Lyft** | Variable | Expensive, emergencies |

### Schools Where No-Car Works
- **UCLA:** Westwood walkable, buses to beach
- **USC:** Metro E Line, DTLA accessible
- **CalTech:** Pasadena walkable, A Line
- **SMC:** Santa Monica very bikeable

### When You Need a Car
- Living far from campus
- Internships in different area
- Off-campus job
- Weekend exploring

---

## Housing Tips

### Finding Housing
- **University housing:** Guaranteed freshman year usually
- **Off-campus:** Facebook groups, Craigslist, Apartments.com
- **Subletting:** Summer months, study abroad students
- **Roommate matching:** School services, apps

### Red Flags
- Too cheap for area → scam
- Wire money before seeing → scam
- Can't tour in person → likely scam

### Lease Tips
- 12-month standard, ask for academic year
- Get everything in writing
- Document condition at move-in
- Understand subletting rules

---

## Student Life

### Where Students Hang Out

| School | Spots |
|--------|-------|
| **UCLA** | Westwood Village, Santa Monica |
| **USC** | DTLA, Koreatown |
| **CalTech** | Old Town Pasadena |
| **SMC** | Santa Monica, Venice |

### Free/Cheap Activities
- Beaches (free)
- Hiking (Griffith, Runyon, etc.)
- Museums (many free days)
- Campus events
- Library studying
- Beach volleyball

### Student Discounts
- Metro U-Pass (some schools)
- Museum student rates
- Amazon Prime Student
- Apple/software education pricing
- Movie theaters (some)
- Gym memberships

---

## Career Prep

### Networking in LA

| Industry | Where |
|----------|-------|
| **Entertainment** | Industry events, internships, alumni |
| **Tech** | LA Tech Week, meetups, Westside |
| **Startups** | Campus accelerators, coworking events |
| **Creative** | Portfolio shows, agency events |

### Internship Reality
- **Entertainment:** Very competitive, connections matter
- **Tech:** Merit-based, portfolio/GitHub important
- **Finance:** Less LA presence than NYC
- **Startups:** Easier access, equity potential

---

## Mental Health & Support

### Campus Resources
- Counseling centers (usually free)
- Health services
- Crisis lines
- Support groups

### LA Resources
- **988:** National suicide prevention
- **Didi Hirsch:** Mental health services
- **LA LGBT Center:** LGBTQ+ support
- **Planned Parenthood:** Health services

---

## Summary for AI Agent

For student questions:

1. **Budget:** $2,000-3,000/month realistic
2. **Housing:** Roommates essential for most
3. **Car:** Depends on school/location
4. **Work:** Entertainment PA gigs, tutoring pay best
5. **Schools:** UCLA/USC most recognized, others have strengths
6. **Film school:** USC SCA is top-ranked, AFI for grad

### tech.md

# Tech Industry Guide — Los Angeles (Silicon Beach)

## Overview

LA is California's second tech hub, growing rapidly. Known as "Silicon Beach" (Westside focus). Strong in entertainment tech, gaming, aerospace, and consumer brands.

**Not SF, and that's OK:** Lower salaries but lower cost of living, better weather, more diverse economy.

---

## Tech Hubs by Area

| Area | Character | Key Companies | Rent Impact |
|------|-----------|---------------|-------------|
| **Santa Monica** | Original Silicon Beach, startups + established | Snap, Hulu, Headspace | High ($2,800-4,000) |
| **Venice** | Creative tech, agencies | Google (small office) | High ($2,500-3,500) |
| **Playa Vista** | "Silicon Beach" campus hub | Google, Facebook Meta, YouTube | High ($2,600-3,400) |
| **Culver City** | Studios + tech convergence | Apple TV+, Amazon Studios, Sony | Moderate ($2,400-3,200) |
| **El Segundo** | Aerospace + defense tech | SpaceX, Northrop, Raytheon | Moderate ($2,300-3,000) |
| **Burbank** | Entertainment + streaming | Disney, Warner Bros, Netflix | Moderate ($2,000-2,600) |
| **DTLA** | FinTech, startups | Various startups | Mixed ($2,200-3,500) |
| **Pasadena** | JPL, CalTech startups | NASA JPL, CalTech spinoffs | Moderate ($2,000-2,800) |

---

## Major Companies

### Big Tech Presence

| Company | LA Role | Location | Headcount |
|---------|---------|----------|-----------|
| **Google** | YouTube HQ, Cloud, some engineering | Playa Vista | 5,000+ |
| **Meta** | Engineering hub | Playa Vista | 1,500+ |
| **Apple** | Apple TV+ production | Culver City | 1,000+ |
| **Amazon** | Studios, some AWS | Culver City, SM | 3,000+ |
| **Snap** | HQ | Santa Monica | 4,000+ |
| **TikTok/ByteDance** | US operations | Culver City | 1,500+ |

### Aerospace/Defense

| Company | Focus | Location |
|---------|-------|----------|
| **SpaceX** | Rockets, Starlink | Hawthorne (South Bay) |
| **Northrop Grumman** | Defense, space | El Segundo |
| **Boeing** | Defense, satellites | El Segundo |
| **Anduril** | Defense AI | Costa Mesa (OC border) |
| **Relativity Space** | 3D printed rockets | Long Beach |

### Entertainment Tech

| Company | Focus | Location |
|---------|-------|----------|
| **Netflix** | Streaming, production | Hollywood |
| **Disney** | Streaming, parks tech | Burbank |
| **Warner Bros Discovery** | Streaming, production | Burbank |
| **Sony** | PlayStation, movies | Culver City |
| **Riot Games** | Gaming (League of Legends) | West LA |
| **Activision Blizzard** | Gaming (Call of Duty) | Santa Monica |

### Notable Startups/Scale-ups

| Company | Stage | Focus |
|---------|-------|-------|
| **SpaceX** | Mega-unicorn | Aerospace |
| **Snap** | Public | Social |
| **Anduril** | Unicorn | Defense AI |
| **Scopely** | Acquired by Savvy | Mobile gaming |
| **GOAT** | Unicorn | Sneaker marketplace |
| **Tala** | Series E | FinTech, developing markets |
| **ServiceTitan** | Unicorn | SaaS for trades |
| **Sweetgreen** | Public | Food tech |

---

## Salary Ranges (Total Compensation)

### Software Engineering

| Level | Base | Total Comp | Notes |
|-------|------|------------|-------|
| **Junior (0-2 yrs)** | $100K-130K | $110K-150K | |
| **Mid (2-5 yrs)** | $130K-170K | $150K-220K | |
| **Senior (5-8 yrs)** | $170K-220K | $200K-300K | |
| **Staff/Principal** | $220K-280K | $300K-400K | Rare |
| **Engineering Manager** | $180K-250K | $250K-350K | |

### LA vs SF Comparison

| Level | SF Total Comp | LA Total Comp | Difference |
|-------|---------------|---------------|------------|
| **Senior SWE** | $350-450K | $200-300K | ~25-30% lower |
| **Staff SWE** | $450-600K | $300-400K | ~30% lower |

**BUT:** LA housing is 15-25% cheaper. Net disposable income often similar.

### Other Roles

| Role | Mid-Level | Senior |
|------|-----------|--------|
| **Product Manager** | $120K-180K | $180K-250K |
| **UX/Product Designer** | $100K-140K | $140K-200K |
| **Data Scientist** | $130K-180K | $180K-260K |
| **DevOps/SRE** | $130K-180K | $180K-250K |

### Aerospace Salaries

| Role | Range | Notes |
|------|-------|-------|
| **SpaceX SWE** | $140K-200K | Lower cash, high mission drive |
| **Defense contractors** | $110K-180K | Clearance premium |
| **JPL engineer** | $100K-160K | Federal scale |

---

## Work Culture

### Hybrid Norms (2025)

| Type | Prevalence |
|------|------------|
| **3 days office** | Most common (60%) |
| **Fully remote** | ~20%, mostly startups |
| **5 days office** | ~20%, SpaceX, some studios |

### Culture by Sector

| Sector | Culture |
|--------|---------|
| **Big Tech (Google, Snap)** | Standard tech, good WLB |
| **Entertainment tech** | Crunch around releases |
| **Gaming** | Notorious crunch culture |
| **Aerospace (SpaceX)** | Intense, mission-driven, long hours |
| **Startups** | Varies wildly |

### LA vs SF Culture

| Aspect | LA | SF |
|--------|-------|-------|
| **Networking** | More casual, entertainment overlap | More intense, VC-focused |
| **Dress** | Casual + creative | Tech casual |
| **Commute** | Drive or remote | Transit possible |
| **Scene** | Growing, less dominant | Tech is THE industry |

---

## Where to Live (By Office)

### If Working in Santa Monica/Playa Vista

| Live In | Commute | Cost |
|---------|---------|------|
| **Santa Monica** | Walk/bike | $$$$$ |
| **Venice** | Bike/short drive | $$$$ |
| **Culver City** | 15-25 min drive | $$$ |
| **Mar Vista** | 10-15 min | $$ |
| **Palms** | 10-15 min | $$ |

### If Working in Culver City

| Live In | Commute | Cost |
|---------|---------|------|
| **Culver City** | Walk/bike | $$$ |
| **Mar Vista** | 5-10 min | $$ |
| **West LA** | 10-15 min | $$$ |
| **Palms** | 5-10 min | $$ |

### If Working in El Segundo (SpaceX, Aerospace)

| Live In | Commute | Cost |
|---------|---------|------|
| **El Segundo** | Walk/bike | $$$ |
| **Manhattan Beach** | 5-10 min | $$$$ |
| **Hermosa Beach** | 10-15 min | $$$ |
| **Redondo Beach** | 10-15 min | $$ |
| **Playa del Rey** | 10 min | $$$ |

### If Working in Burbank (Entertainment)

| Live In | Commute | Cost |
|---------|---------|------|
| **Burbank** | 5-15 min | $$ |
| **Studio City** | 10-15 min | $$ |
| **Glendale** | 10 min | $$ |
| **Toluca Lake** | 5 min | $$$ |

---

## Breaking Into LA Tech

### From Outside LA

1. **Apply remotely** — Many companies hire remote-first
2. **Network at events** — LA Tech Week, meetups
3. **Target growing companies** — Easier than FAANG
4. **Consider aerospace** — Less competition than consumer tech

### Key Networking

| Event/Community | Focus |
|-----------------|-------|
| **LA Tech Week** | Annual big event |
| **Dot LA** | News + events |
| **Silicon Beach meetups** | Various Meetup groups |
| **Cross Campus** | Coworking + events |
| **WeWork events** | Networking |

### Coworking Spaces

| Space | Areas | Vibe |
|-------|-------|------|
| **WeWork** | Multiple | Corporate startup |
| **Second Home** | Hollywood | Creative |
| **Cross Campus** | Santa Monica, DTLA | Tech focused |
| **Industrious** | Multiple | Premium |

---

## Visa & Sponsorship

Most large LA tech companies sponsor H-1B visas. Aerospace companies may require US citizenship for clearance work.

| Sector | Sponsorship |
|--------|-------------|
| **Big Tech** | Standard |
| **Entertainment tech** | Common |
| **Defense (SpaceX, etc.)** | Limited (clearance issues) |
| **Startups** | Case-by-case |

---

## Summary for AI Agent

For LA tech career questions:

1. **Salary expectations:** 20-30% lower than SF, but housing cheaper too
2. **Best areas:** Playa Vista (Big Tech), El Segundo (Aerospace), Burbank (Entertainment)
3. **Industries:** Entertainment tech, gaming, aerospace are LA strengths
4. **Culture:** More casual than SF, entertainment industry overlap
5. **Growing market:** Less saturated than SF, more opportunity in some sectors

### transport.md

# Transport Guide — Los Angeles

**Reality check:** LA is a car city. Accept this and plan accordingly.

---

## The Car Reality

### Do You Need a Car?

| Situation | Need Car? | Notes |
|-----------|-----------|-------|
| **Living in LA full-time** | YES | 95% of life requires it |
| **Tourist (1 week)** | PROBABLY | Unless staying beach-only |
| **Working in tech (Westside)** | YES | Unless work/home walking distance |
| **Working DTLA only** | MAYBE | Metro improving, still limited |
| **Never leaving one neighborhood** | NO | Rare but possible |

### Monthly Car Costs (Budget This!)

| Item | Range | Notes |
|------|-------|-------|
| **Car payment** | $300-600 | Or buy used cash |
| **Insurance** | $150-300 | CA rates are HIGH |
| **Gas** | $150-300 | Depends on commute |
| **Parking (if renting)** | $100-300 | Often separate from rent |
| **Maintenance** | $50-100 | Average over time |
| **TOTAL** | $400-700/month | Minimum realistic budget |

### Traffic Realities

| Route | Rush Hour | Off-Peak | Notes |
|-------|-----------|----------|-------|
| **405 anywhere** | Brutal (1-2 hrs) | 30-45 min | "The 405" is always jammed |
| **101 through Hollywood** | Bad (45-90 min) | 20-30 min | Avoid 4-7pm |
| **10 Freeway** | Moderate-Bad | 20-40 min | East-West corridor |
| **PCH (1)** | Weekend gridlock | Beautiful drive | Beach traffic Sat/Sun |

**Best Times to Drive:**
- Early morning (before 7am)
- Late evening (after 8pm)
- Mid-day (10am-3pm usually OK)
- Avoid: 7-10am and 4-8pm on weekdays

### Parking Survival

| Situation | Tip |
|-----------|-----|
| **Street parking** | Read signs CAREFULLY (permit zones, cleaning days) |
| **Meters** | Use ParkMobile app, no coins needed |
| **Valet** | $5-15 + tip, often worth it |
| **Beach parking** | Arrive by 9am weekends or pay $15-30 lots |
| **DTLA** | Use SpotHero app for garage deals |

---

## Metro (Public Transit)

### Current Lines (2025)

| Line | Route | Useful For |
|------|-------|------------|
| **A Line (Blue)** | DTLA → Long Beach | Long Beach, South LA |
| **B/D Line (Red/Purple)** | DTLA → Hollywood → North Hollywood/Koreatown | Hollywood, K-Town, Universal |
| **C Line (Green)** | Norwalk → Redondo Beach | LAX connection, South Bay |
| **E Line (Expo)** | DTLA → Santa Monica | Beach from downtown |
| **K Line** | Expo/Crenshaw corridor | Inglewood, SoFi Stadium |
| **G Line (Orange)** | North Hollywood → Chatsworth | Valley connector (bus rapid) |

### Metro Fares

| Type | Cost |
|------|------|
| **Single ride** | $1.75 |
| **Day pass** | $5.00 |
| **Weekly** | $18.00 |
| **Monthly** | $50.00 |

**Get a TAP card** at any station ($2 card fee, reloadable).

### Metro Reality Check

**Good for:**
- DTLA ↔ Hollywood ↔ Universal Studios
- DTLA ↔ Santa Monica (E Line)
- Getting to events (SoFi, Crypto.com Arena)

**NOT good for:**
- Most commutes (limited coverage)
- Valley ↔ Westside (no direct line)
- Anywhere not near a station

**Safety:** Generally fine during day. More cautious late night.

---

## Rideshare (Uber/Lyft)

### Typical Costs

| Route | Estimate |
|-------|----------|
| LAX → Santa Monica | $25-40 |
| LAX → DTLA | $30-50 |
| Hollywood → DTLA | $15-25 |
| Santa Monica → West Hollywood | $20-30 |
| Any ride in traffic | 1.5-2x surge |

### Tips

- **Schedule rides** for airport trips (better pricing)
- **Avoid surge** around events (concerts, games)
- **Lyft often cheaper** in LA than Uber
- **Uber Reserve** for reliable airport pickups

---

## LAX Airport

### Getting There

| Option | Time | Cost | Notes |
|--------|------|------|-------|
| **Uber/Lyft** | Varies | $25-50+ | Drop-off at terminal |
| **FlyAway Bus** | 30-60 min | $8-10 | From Union Station, Van Nuys, others |
| **Metro K Line** | Opening soon | ~$2 | To Inglewood, then shuttle |
| **Driving** | Varies | Parking $15-40/day | Central lots or economy |

### LAX Tips

- **Pick-up:** LAX-it lot for Uber/Lyft (free shuttle from terminal)
- **Traffic:** Budget extra time afternoons
- **Terminal spacing:** Allow 20 min between terminals
- **Southwest:** Terminal 1 is far from rest

### Other Airports

| Airport | When to Use |
|---------|-------------|
| **Burbank (BUR)** | Best for Valley/Pasadena, easier than LAX |
| **Long Beach (LGB)** | JetBlue hub, chill small airport |
| **Ontario (ONT)** | Inland Empire, some Southwest |
| **John Wayne (SNA)** | Orange County, for south LA |

---

## Cycling & Scooters

### Biking

- **NOT a commuter city** for bikes (dangerous roads)
- **Beach bike path:** Excellent (Santa Monica ↔ Palos Verdes)
- **Metro Bike Share:** $1.75/ride, limited coverage
- **E-bikes:** Popular in beach cities

### Scooters (Bird, Lime, etc.)

| Pros | Cons |
|------|------|
| Fun for short trips | Dangerous on busy streets |
| Good in beach cities | LA roads are rough |
| Last mile from Metro | Helmets not provided |

**Best for:** Beach areas, Santa Monica, Venice boardwalk area

---

## Apps to Have

| App | Purpose |
|-----|---------|
| **Waze** | Navigation (better than Google Maps for traffic) |
| **Google Maps** | General directions, transit |
| **Metro TAP** | Transit fare and trip planning |
| **ParkMobile** | Street parking payment |
| **SpotHero** | Garage parking deals |
| **Uber/Lyft** | Rideshare |

---

## Quick Decision Rules

| Situation | Do This |
|-----------|---------|
| Living in LA | Get a car, budget $500/month |
| Tourist, beach-focused | Uber + walking OK |
| Tourist, seeing everything | Rent a car |
| Going to LAX | Uber/Lyft or FlyAway |
| Event at SoFi/Crypto | Metro if possible, parking $50-80 |
| Rush hour commute | Leave early or late, never 5-7pm |
| Weekend beach trip | Arrive before 10am or skip driving |

### visitor-attractions.md

# Attractions Guide — Los Angeles

## Worth Your Time

| Attraction | Why | Cost | Tip |
|------------|-----|------|-----|
| **Griffith Observatory** | FREE, best city views, Hollywood sign | FREE | Sunset is magical |
| **Getty Center** | World-class art, stunning architecture | FREE | Book parking ($20) ahead |
| **The Broad** | Free contemporary art, infinity room | FREE | Book timed entry weeks ahead |
| **Santa Monica Pier** | Classic beach pier, sunset | FREE | Skip the rides, just walk |
| **Getty Villa** | Roman/Greek art, Malibu setting | FREE | Requires reservation |
| **Huntington Library** | Gardens, art, architecture | $29-35 | Full day experience |
| **LACMA** | Major art museum, Urban Light | $20-25 | Free second Tue |
| **Universal Studios** | Theme park, Harry Potter | $109-200 | Weekday for smaller crowds |
| **Descanso Gardens** | Beautiful gardens, peaceful | $15 | Great for photos |
| **Natural History Museum** | Dinosaurs, kid-friendly | $18 | DTLA area |
| **Academy Museum** | Oscars history, film buffs | $25 | New, well-designed |

---

## Tourist Traps to SKIP

| Skip | Why | Instead |
|------|-----|---------|
| **Hollywood Walk of Fame** | Dirty, sketchy characters, disappointing | Griffith Observatory, Hollywood sign hike |
| **Hollywood Wax Museum** | Overpriced, tacky | The Broad (FREE, actually cool) |
| **Venice Beach Boardwalk** | Aggressive vendors, sketchy at night | Venice Canals (quiet, beautiful) |
| **Driving Lombard St equivalent** | Mulholland Drive is just... a road | Griffith Park hike instead |
| **Beverly Hills "tour"** | Just rich people houses | Walk Rodeo Drive briefly, move on |
| **Celebrity home tours** | Can't see anything, waste of time | Any free museum |
| **TMZ Hollywood Tour** | Expensive, embarrassing | Literally anything else |
| **Mann's Chinese Theatre** | Just handprints, crowded | See a movie there if you must |
| **Madame Tussauds** | $35 for wax figures | Getty Center (FREE, world-class) |
| **Hollywood Sign** | Getting to it is illegal/hard | View from Griffith Observatory |

---

## Maybe Attractions

| Attraction | Verdict | Notes |
|------------|---------|-------|
| **Disneyland** | ✅ IF you love Disney | 1+ hr from LA, full day, $150-200 |
| **Santa Monica beach** | ✅ Classic | Touristy but actually nice |
| **Runyon Canyon** | ⚠️ Crowded, overrated | Better hikes exist (Temescal, Eaton) |
| **La Brea Tar Pits** | ⚠️ Meh | Interesting once, museum extra |
| **Rodeo Drive** | ⚠️ Window shop only | See it for 20 min, done |
| **Venice Canals** | ✅ Hidden gem | Much better than boardwalk |
| **Malibu** | ✅ Beautiful drive | But far (1+ hr from central LA) |
| **Little Tokyo** | ✅ Fun food/culture | Couple hours, not a full day |
| **Grand Central Market** | ✅ Great food hall | Lunch stop, DTLA |
| **Arts District DTLA** | ✅ Cool murals, cafes | Couple hours walking |

---

## Free Attractions

| Attraction | Where | Best For |
|------------|-------|----------|
| **Griffith Observatory** | Griffith Park | Views, sunset, Hollywood sign |
| **Getty Center** | Brentwood | Art, architecture, views |
| **Getty Villa** | Malibu | Roman/Greek art, gardens |
| **The Broad** | DTLA | Contemporary art (book ahead) |
| **Venice Canals** | Venice | Quiet walk, photos |
| **Santa Monica Pier** | Santa Monica | Classic beach experience |
| **All beaches** | Everywhere | Pacific Ocean is free |
| **Griffith Park hiking** | Los Feliz | Nature, views |
| **LACMA (2nd Tue)** | Mid-Wilshire | Art museum |
| **Last Bookstore** | DTLA | Famous bookstore photo op |
| **Watts Towers** | South LA | Unique folk art |

---

## Best Views

| Spot | Cost | Time | Notes |
|------|------|------|-------|
| **Griffith Observatory** | FREE | Sunset | THE view spot |
| **Getty Center** | FREE | Afternoon | City panorama |
| **Runyon Canyon (top)** | FREE | Morning | Hike required |
| **Elysian Park** | FREE | Any | Less crowded, DTLA views |
| **Perch (rooftop bar)** | $$$ drinks | Night | DTLA, dress code |
| **Hollywood sign (from distance)** | FREE | Any | Various viewpoints |

---

## Must-Book Ahead

| Attraction | How Far Ahead | How to Book |
|------------|---------------|-------------|
| **Getty Villa** | 1+ weeks | Website |
| **The Broad** | 2-4 weeks | Website (free tix release schedule) |
| **Universal Studios** | 1 week+ for deals | Website, Costco |
| **Disneyland** | 2 weeks+ | Website, Magic Key for deals |
| **Huntington Gardens** | 1 week+ | Website |

---

## Day Trips

| Destination | Drive Time | Highlights |
|-------------|------------|------------|
| **Joshua Tree** | 2.5 hrs | Desert, rock formations, stars |
| **Palm Springs** | 2 hrs | Desert resort town, architecture |
| **Santa Barbara** | 1.5 hrs | Beach town, wine country |
| **San Diego** | 2 hrs | Zoo, Gaslamp Quarter, beaches |
| **Big Bear** | 2 hrs | Mountain escape, skiing |
| **Malibu (proper)** | 1 hr | PCH drive, beaches, wine |
| **Laguna Beach** | 1.5 hrs | Art galleries, coves |
| **Wine Country (Temecula)** | 1.5 hrs | Wine tasting |

---

## Best Itineraries

### If You Have 1 Day

**Morning:** Griffith Observatory (early, less crowded)
**Lunch:** Grand Central Market (DTLA)
**Afternoon:** The Broad or LACMA
**Sunset:** Santa Monica Pier
**Dinner:** Venice/Santa Monica

### If You Have 3 Days

**Day 1:** Griffith Observatory + Hollywood sign views + The Broad + DTLA dinner
**Day 2:** Getty Center + Santa Monica + Venice Canals + beach sunset
**Day 3:** Universal Studios OR Malibu day trip (PCH drive, beach, seafood)

### If You Have 7 Days

Add:
- Huntington Gardens (full day)
- Joshua Tree day trip
- Disneyland (if interested)
- Palm Springs day trip
- More beach time (Manhattan Beach, Malibu)
- Food exploration (Koreatown, Little Tokyo)

### visitor-itineraries.md

# Itineraries — Los Angeles

LA is huge. These itineraries minimize driving by grouping by area.

---

## 1 Day in LA (First Timer)

**Theme:** Greatest hits, minimal driving

### Morning (9am-12pm)
- **Griffith Observatory** — Arrive early, less crowded
- Hollywood sign views
- Walk around, exhibits (free)

### Lunch (12-1pm)
- **Grand Central Market** (DTLA) — Food hall, try Tacos Tumbras or Eggslut

### Afternoon (1-5pm)
- **The Broad** (DTLA) — Free museum (book ahead!)
- Walk to nearby arts district if time

### Evening (5-8pm)
- **Santa Monica Pier** — Classic sunset spot
- Dinner on/near pier or Third Street Promenade

**Total driving:** 3 locations, ~45 min between them

---

## 3 Days in LA

### Day 1: Central/Hollywood
| Time | Activity |
|------|----------|
| 9am | Griffith Observatory + Hollywood sign views |
| 12pm | Lunch in Los Feliz (Vermont corridor) |
| 2pm | Walk Hollywood Blvd (quick, see enough) |
| 3pm | The Broad (DTLA) — book ahead |
| 5pm | Walk Arts District DTLA |
| 7pm | Dinner: Grand Central Market or Little Tokyo |

### Day 2: Westside/Beach
| Time | Activity |
|------|----------|
| 9am | Getty Center — spend 3+ hours |
| 1pm | Lunch in Brentwood or Santa Monica |
| 3pm | Santa Monica beach + pier |
| 5pm | Walk Venice Canals (quiet, beautiful) |
| 6pm | Abbot Kinney (shops, coffee) |
| 7pm | Dinner on Abbot Kinney or Main St Santa Monica |
| 8pm | Sunset at beach |

### Day 3: Pick Your Adventure

**Option A: Theme Park**
- Universal Studios Hollywood (full day)
- OR Disneyland (need to drive to Anaheim, 1+ hr)

**Option B: Culture Day**
| Time | Activity |
|------|----------|
| 9am | LACMA + La Brea Tar Pits |
| 12pm | Lunch in Koreatown (KBBQ or taco truck) |
| 2pm | Huntington Library & Gardens (Pasadena) — full afternoon |
| 6pm | Old Town Pasadena dinner |

**Option C: Beach Day**
| Time | Activity |
|------|----------|
| 9am | Drive PCH to Malibu |
| 10am | Zuma Beach or Point Dume |
| 1pm | Malibu seafood lunch (Malibu Farm Pier, Neptune's Net) |
| 3pm | Getty Villa (book ahead, free) |
| 6pm | Sunset at beach, return |

---

## 7 Days in LA

### Days 1-3
Follow 3-day itinerary above

### Day 4: South Bay
| Time | Activity |
|------|----------|
| 9am | Manhattan Beach (walk The Strand) |
| 12pm | Lunch in Hermosa (Pier Avenue) |
| 2pm | SpaceX drive-by (Hawthorne) if interested |
| 4pm | Torrance: Mitsuwa Japanese market |
| 7pm | Dinner in South Bay |

### Day 5: Day Trip — Joshua Tree
| Time | Activity |
|------|----------|
| 7am | Leave early (2.5 hr drive) |
| 10am | Joshua Tree National Park (hiking, photos) |
| 1pm | Picnic lunch (bring food) |
| 3pm | More exploring or head to Palm Springs |
| 6pm | Palm Springs dinner + downtown walk |
| 9pm | Return to LA |

### Day 6: East LA + Food
| Time | Activity |
|------|----------|
| 10am | Arts District murals walk |
| 12pm | Lunch: Tacos (Guisados, Sonoratown) |
| 2pm | Last Bookstore (DTLA) |
| 3pm | Little Tokyo |
| 5pm | Koreatown spa (Wi Spa or similar) |
| 8pm | Korean BBQ dinner |

### Day 7: Your Choice
- **Disneyland** (full day)
- **Malibu/Pacific Coast Highway** road trip
- **Santa Barbara** day trip (1.5 hrs)
- **Revisit favorites** + shopping

---

## Themed Itineraries

### Film/TV Lovers
| Activity | Time |
|----------|------|
| Warner Bros Studio Tour | 3 hrs |
| Universal Studios | Full day |
| Paramount Pictures Tour | 2 hrs |
| TCL Chinese Theatre | 30 min |
| Hollywood sign hike | 2 hrs |
| See a TV taping (1iota.com) | 3-4 hrs |

### Foodies
| Activity | Notes |
|----------|-------|
| Grand Central Market | Lunch, diverse |
| Koreatown KBBQ | Dinner |
| Street tacos (Leo's, etc.) | Late night |
| Dim sum (San Gabriel Valley) | Morning |
| Sawtelle Japantown | Ramen, mochi |
| Erehwon visit | $25 smoothie experience |

### Art & Architecture
| Activity | Notes |
|----------|-------|
| Getty Center | Must |
| The Broad | Book ahead |
| LACMA | Urban Light |
| Watts Towers | Unique |
| Stahl House tour | Book ahead |
| Schindler House | West Hollywood |

### Outdoor Lovers
| Activity | Notes |
|----------|-------|
| Griffith Park | Easy-moderate hikes |
| Runyon Canyon | Popular (crowded) |
| Temescal Gateway | Better hiking |
| Santa Monica Mountains | Full day |
| Malibu beaches | El Matador gorgeous |
| Joshua Tree day trip | Desert |

### Families with Kids
| Activity | Notes |
|----------|-------|
| Disneyland | Full day, book ahead |
| Universal Studios | Harry Potter! |
| Santa Monica Pier | Rides, aquarium |
| Griffith Observatory | Free, educational |
| Natural History Museum | Dinosaurs |
| California Science Center | Free (Space Shuttle) |
| Beaches | Free entertainment |

---

## Traffic Avoidance Tips

### Best Times to Drive
- Early morning (before 7am)
- Mid-day (10am-3pm)
- Late evening (after 8pm)

### Worst Times
- 7-10am (weekdays)
- 4-8pm (weekdays)
- Weekend beach traffic (leave early)

### Area Pairings (Group These Together)
- Griffith + Los Feliz + Silver Lake
- DTLA + Arts District + Little Tokyo
- Santa Monica + Venice + Culver City
- Getty Center + Brentwood + Westwood
- South Bay (all beach towns together)
- Valley (Universal + Burbank + Studio City)

### visitor-lodging.md

# Where to Stay — Los Angeles

Location matters hugely in LA. Pick based on your priorities.

---

## Quick Decision

| Priority | Stay In |
|----------|---------|
| **Beach + walking** | Santa Monica |
| **Hollywood sights** | West Hollywood |
| **Central to everything** | DTLA or Mid-Wilshire |
| **Budget** | Koreatown |
| **Quiet/Upscale** | Beverly Hills |
| **Near Universal** | Studio City |
| **Near Disneyland** | Anaheim (not LA) |

---

## Best Areas for Tourists

### Santa Monica
**Best for:** Beach lovers, walkability, first-timers

| Pros | Cons |
|------|------|
| Beach access | Far from Hollywood/DTLA |
| Walkable | Expensive |
| Great food/shops | June Gloom (fog May-July) |
| Safe | Tourist-heavy |

**Price Range:** $200-500/night
**Hotels:** Shutters, Casa del Mar (luxury); Shore Hotel, Viceroy (mid); HI Santa Monica (hostel)

### West Hollywood
**Best for:** Nightlife, central location, LGBTQ+ travelers

| Pros | Cons |
|------|------|
| Central to Hollywood | No beach |
| Great nightlife | Can be loud |
| Walkable on Santa Monica Blvd | Traffic |
| Safe | Parking difficult |

**Price Range:** $200-450/night
**Hotels:** Sunset Marquis, Mondrian (design); Chamberlain (boutique); Best Western Plus (value)

### DTLA
**Best for:** Urban vibe, museums, foodies

| Pros | Cons |
|------|------|
| Museums nearby | Safety varies by block |
| Arts District cool | Some areas dead at night |
| Metro access | Far from beach |
| Interesting architecture | Can feel gritty |

**Price Range:** $150-400/night
**Hotels:** Ace Hotel, The Standard (hip); InterContinental (business); Freehand (budget)

### Beverly Hills
**Best for:** Luxury, quiet, older travelers

| Pros | Cons |
|------|------|
| Ultra-safe | Expensive |
| Beautiful | Need car |
| Rodeo Drive shopping | Not much nightlife |
| Great restaurants | Far from beach |

**Price Range:** $400-1,000+/night
**Hotels:** Beverly Wilshire, Peninsula, Waldorf Astoria (luxury); Sixty Beverly Hills (design)

### Mid-Wilshire (Miracle Mile)
**Best for:** Museums, central, value

| Pros | Cons |
|------|------|
| LACMA, The Broad nearby | Not walkable beyond museums |
| Central location | Nondescript |
| Good value | Need car |
| Less touristy | Limited dining walking distance |

**Price Range:** $150-300/night
**Hotels:** Kimpton La Peer, The Line (design); various chains

---

## Budget Options

### Hostels
| Name | Location | Price |
|------|----------|-------|
| **HI Santa Monica** | Santa Monica | $40-80 |
| **Samesun Venice** | Venice | $40-70 |
| **Freehand LA** | DTLA | $50-100 (private rooms higher) |
| **Banana Bungalow** | Hollywood | $35-60 |

### Motels (Basic but Cheap)
- **Hollywood:** Various on Sunset (research carefully)
- **Airport area:** Many budget options near LAX
- **Valley:** Cheaper than central LA

### Airbnb Reality
- Good value for groups
- Whole apartments often better than hotels
- Check parking situation
- Beware of party house restrictions

---

## Luxury Options

### Top Hotels
| Hotel | Area | Price |
|-------|------|-------|
| **Shutters on the Beach** | Santa Monica | $600-1,200 |
| **Beverly Wilshire** | Beverly Hills | $700-1,500 |
| **The Peninsula** | Beverly Hills | $800-1,800 |
| **Chateau Marmont** | West Hollywood | $500-1,000 |
| **Sunset Tower** | West Hollywood | $500-900 |
| **The Standard Hollywood** | West Hollywood | $300-500 |

### Unique Stays
| Hotel | Why |
|-------|-----|
| **Chateau Marmont** | Old Hollywood glamour, celebrity history |
| **The Line** | Koreatown, design-forward |
| **Ace Hotel DTLA** | Hipster landmark, rooftop pool |
| **Hotel Bel-Air** | Ultra-exclusive, nature setting |
| **Malibu Beach Inn** | On the sand, PCH escape |

---

## By Interest

### For Theme Park Visits
| Park | Stay In |
|------|---------|
| **Universal Studios** | Studio City, Burbank, Universal City |
| **Disneyland** | Anaheim (not LA proper, 1+ hr) |

**For Disneyland:** Stay in Anaheim area, not LA. Drive back and forth doesn't make sense.

### For Beach Vacation
| Priority | Area |
|----------|------|
| **Iconic beach** | Santa Monica |
| **Quieter beach** | Manhattan Beach, Hermosa |
| **Surfing** | Venice, Malibu |
| **Family beach** | Redondo, Long Beach |

### For Business
| Area | Why |
|------|-----|
| **DTLA** | Convention center, financial district |
| **Beverly Hills/Century City** | Corporate offices |
| **Santa Monica** | Tech (Westside) |
| **Burbank** | Entertainment industry |

---

## Transportation Considerations

### If You Have a Car
- Stay anywhere, parking is the issue
- Check hotel parking costs ($20-50/night)
- Valley and South Bay easier for parking

### Without a Car
| Area | Transit | Walkability |
|------|---------|-------------|
| **Santa Monica** | E Line | High |
| **DTLA** | Metro hub | Medium |
| **Hollywood** | B/D Line | Medium |
| **Koreatown** | B/D Line | Medium |
| **Beverly Hills** | Buses | Low |

**Reality:** Car is helpful but not mandatory if you stay in Santa Monica or DTLA and are OK with Uber for some trips.

---

## Booking Tips

### When to Book
- **3-6 months ahead:** Major events, holidays
- **1-2 months:** Regular travel
- **Last minute:** Can find deals if flexible

### Where to Book
| Platform | Notes |
|----------|-------|
| **Direct hotel** | Best for loyalty points, rate matching |
| **Hotels.com** | 10th night free |
| **Booking.com** | Good selection |
| **Airbnb** | Groups, longer stays |
| **HotelTonight** | Last-minute deals |

### Price Timing
- **Most expensive:** Summer, holidays, award season
- **Cheapest:** January (post-holidays), September
- **Weekends:** More expensive at beach areas
- **Weekdays:** More expensive in business areas

---

## What to Avoid

- **Hollywood Blvd motels:** Often sketchy
- **Very cheap Airbnbs:** Read reviews carefully
- **LAX airport hotels:** Only if catching early flight
- **Far-flung locations:** Don't stay in Ontario/Riverside to "save money" — you'll waste hours driving

### visitor-tips.md

# Visitor Tips — Los Angeles

Practical advice for getting the most out of LA.

---

## Before You Go

### What to Book Ahead

| Attraction | How Far Ahead |
|------------|---------------|
| **The Broad** | 2-4 weeks (free tix release schedule) |
| **Getty Villa** | 1-2 weeks |
| **Universal Studios** | 1 week (for best prices) |
| **Disneyland** | 2+ weeks (can sell out) |
| **Popular restaurants** | 1-4 weeks on Resy |
| **Warner Bros Tour** | 1 week |

### What to Download

| App | Purpose |
|-----|---------|
| **Waze** | Navigation (better than Google Maps for traffic) |
| **Google Maps** | General, transit |
| **Uber/Lyft** | Rideshare |
| **Resy/OpenTable** | Restaurant reservations |
| **SpotHero** | Parking deals |
| **Eater LA** | Food recommendations |

### What to Pack

| Item | Why |
|------|-----|
| **Layers** | Morning fog, warm afternoons |
| **Sunscreen** | UV is strong |
| **Comfortable walking shoes** | Despite driving, you'll walk |
| **Light jacket** | Evenings cool (60s) |
| **Sunglasses** | Bright sun |
| **Reusable water bottle** | Stay hydrated |

---

## Getting Around

### The Car Question

| Situation | Rent a Car? |
|-----------|-------------|
| **1-2 days, beach only** | No, Uber + walking |
| **3+ days, seeing everything** | Yes |
| **Disneyland + LA** | Yes |
| **DTLA + Santa Monica only** | Maybe (Metro E Line works) |

### Rental Tips
- Book ahead for best prices
- Get GPS or use phone
- Add all drivers to insurance
- Fill gas before returning (they charge premium)
- Take photos of car condition

### Parking Reality
- **Budget:** $10-30/day
- **Meters:** Use ParkMobile app
- **Hotel:** Often $25-50/night extra
- **Free:** Some residential areas, far from attractions

### Uber/Lyft Reality
- $20-50 for most rides
- Surge during rush hour, events
- Schedule airport pickups
- Lyft often cheaper in LA

---

## Best Times to Visit

### By Month

| Months | Weather | Crowds | Events |
|--------|---------|--------|--------|
| **Jan-Feb** | Mild, some rain | Low | Award season |
| **Mar-Apr** | Pleasant | Medium | Spring break |
| **May-Jun** | June Gloom coast | Medium | |
| **Jul-Aug** | Warm, clear | High | Summer crowds |
| **Sep-Oct** | Best weather | Medium | LA Film Fest |
| **Nov-Dec** | Mild, some rain | High (holidays) | Hollywood Christmas |

**Best overall:** September-October (warm, clear, fewer crowds)

---

## Money-Saving Tips

### Free Attractions
- All beaches
- Griffith Observatory
- Getty Center + Getty Villa
- The Broad (book ahead)
- Hiking trails
- Farmers markets (window shop)

### Museum Free Days
| Museum | Free When |
|--------|-----------|
| **LACMA** | Second Tuesday |
| **Hammer** | Always free |
| **California Science Center** | Always free |
| **Natural History** | First Tuesday |

### Food Savings
- Taco trucks > sit-down Mexican
- Grand Central Market for variety
- Avoid tourist trap restaurants
- Happy hours (common 4-7pm)
- Hotel breakfasts are overpriced

### Entertainment Savings
- TodayTix for theatre
- GroupOn for attractions (sometimes)
- Library card = free museum passes (for residents)

---

## Safety Tips

### General
- Keep valuables out of car (even trunk)
- Be aware of surroundings at night
- Stick to well-lit, populated areas
- Tourist areas are generally safe

### Car Safety
- Don't leave ANYTHING visible
- Empty trunk before parking at trailheads
- Park in well-lit areas
- Use garages when possible

### Beach Safety
- Rip currents are real
- Lifeguards = swim there
- Don't leave valuables on beach
- Apply sunscreen (you will burn)

---

## Local Etiquette

### Driving
- Use turn signals
- Don't honk excessively
- Let people merge
- Road rage is real — stay calm
- Pedestrians have right of way

### Dining
- Reservations for popular spots
- Tipping: 18-22% standard
- Casual dress is fine almost everywhere
- Outside seating = dog-friendly often

### Social
- Casual is the vibe
- Nobody cares about celebrities (don't stare)
- "The industry" = entertainment
- Traffic is an acceptable excuse for lateness

---

## Common Mistakes

### 1. Underestimating Distances
LA is 50+ miles across. You can't "pop over" to different areas.

### 2. Not Reserving Popular Attractions
The Broad, Getty Villa, popular restaurants — book ahead.

### 3. Spending Time on Hollywood Blvd
It's disappointing. See it for 20 minutes and leave.

### 4. Expecting Good Weather Always
June Gloom is real at the coast May-July.

### 5. Trying to Do Too Much
Pick an area each day, don't zigzag across the city.

### 6. Driving at Rush Hour
Avoid 7-10am and 4-8pm on freeways.

### 7. Leaving Things in Your Car
They will get stolen, especially at trailheads and tourist spots.

---

## Day Trips from LA

### 1-2 Hours

| Destination | Time | Highlights |
|-------------|------|------------|
| **Malibu** | 45-60 min | Beaches, PCH, seafood |
| **San Diego** | 2 hrs | Zoo, beaches, Gaslamp |
| **Santa Barbara** | 1.5 hrs | Wine country, beach town |
| **Big Bear** | 2 hrs | Mountain escape, skiing (winter) |
| **Laguna Beach** | 1.5 hrs | Art galleries, coves |

### Half-Day Trips

| Destination | Time | Highlights |
|-------------|------|------------|
| **Joshua Tree** | 2.5 hrs | Desert, rock formations, stars |
| **Palm Springs** | 2 hrs | Desert resort, architecture |
| **Temecula Wine Country** | 1.5 hrs | Wine tasting |

### Tips
- Leave early (beat traffic)
- Joshua Tree = bring water, food
- Palm Springs = hot in summer
- PCH to Malibu = beautiful but slow

---

## Seasonal Events

| Event | When | Notes |
|-------|------|-------|
| **Rose Parade** | Jan 1 | Pasadena, book WAY ahead |
| **Oscars** | Feb-Mar | Hollywood, road closures |
| **Coachella** | April | 2 hrs to Indio, book months ahead |
| **Pride** | June | West Hollywood |
| **Hollywood Bowl season** | Jun-Sep | Outdoor concerts |
| **LA County Fair** | Sep | Pomona |
| **Día de los Muertos** | Nov 1-2 | Olvera Street, Hollywood Forever |
| **Holiday Lights** | Dec | Various neighborhoods |

---

## If You Only Have Time For...

### One Museum
**The Broad** — Free, contemporary, infinity room

### One Hike
**Griffith Observatory** — Views + Hollywood sign

### One Beach
**Santa Monica** — Pier, walkable, classic

### One Food Experience
**Street tacos** — Any good truck, $2-4/taco

### One Neighborhood Walk
**Venice Canals** — Quiet, beautiful, free


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "los-angeles",
  "displayName": "Los Angeles",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771411879902,
    "commit": "https://github.com/openclaw/skills/commit/9d23e067f5feb2300faf3035b01e8d6fced5adce"
  },
  "history": []
}
```

