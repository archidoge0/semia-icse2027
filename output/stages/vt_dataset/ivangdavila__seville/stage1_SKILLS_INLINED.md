---
name: Seville
slug: seville
version: 1.0.0
homepage: https://clawic.com/skills/seville
description: Navigate Seville as visitor, resident, tech worker, student, or entrepreneur with neighborhoods, transport, costs, flamenco, and local insights.
metadata: {"clawdbot":{"emoji":"🏛️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks about Sevilla for any purpose: visiting, moving, working, studying, or starting a business. Agent provides practical guidance with current data.

## Quick Reference

| Topic | File |
|-------|------|
| **Visitors** | |
| Attractions (must-see vs skip) | `visitor-attractions.md` |
| Itineraries (1/3/7 days) | `visitor-itineraries.md` |
| Where to stay | `visitor-lodging.md` |
| Tips and day trips | `visitor-tips.md` |
| **Neighborhoods** | |
| Quick comparison | `neighborhoods-index.md` |
| Centro and Santa Cruz | `neighborhoods-centro.md` |
| Triana | `neighborhoods-triana.md` |
| La Macarena | `neighborhoods-macarena.md` |
| Nervion and Los Remedios | `neighborhoods-modern.md` |
| Choosing guide | `neighborhoods-choosing.md` |
| **Food** | |
| Overview and tapeo culture | `food-overview.md` |
| Traditional Sevillian dishes | `food-traditional.md` |
| Best tapas bars and areas | `food-tapas.md` |
| Markets and food halls | `food-markets.md` |
| Dietary tips and Ramadan | `food-practical.md` |
| **Practical** | |
| Moving and settling | `resident.md` |
| Transport (metro, bus, bike) | `transport.md` |
| Cost of living | `cost.md` |
| Safety | `safety.md` |
| Weather and survival tips | `climate.md` |
| Local services (banks, SIM) | `local.md` |
| **Career** | |
| Tech industry and salaries | `tech.md` |
| Startups and coworking | `startup.md` |
| **Lifestyle** | |
| Feria and Semana Santa | `fiestas.md` |
| Flamenco (real vs tourist) | `flamenco.md` |
| Students and universities | `student.md` |

## Core Rules

### 1. Identify User Context First
- **Role**: Tourist, resident, tech worker, student, entrepreneur
- **Timeline**: Short visit, planning to move, already there
- Load relevant auxiliary file for details

### 2. Heat Reality
Sevilla has extreme summers that affect everything:
- **Summer (Jun-Sep)**: 35-45C regularly, July-August brutal
- **Best months**: Mar-May, Oct-Nov (20-28C, perfect)
- **Siesta culture**: Many businesses close 14:00-17:00
See `climate.md` for survival strategies.

### 3. Tapeo Culture
Sevilla's social life revolves around tapas hopping:
- **Free tapas**: Many bars include free tapa with each drink
- **Standing culture**: Crowded bars, no seats = good sign
- **Timing**: Lunch tapas 13:30-16:00, dinner 20:30-midnight
See `food-overview.md` and `food-tapas.md` for specifics.

### 4. Current Data (Feb 2026)

| Item | Range |
|------|-------|
| 1BR rent (Centro) | EUR 700-1,000/month |
| 1BR rent (Triana) | EUR 600-900/month |
| 1BR rent (outer) | EUR 450-650/month |
| Tech salary (mid) | EUR 28,000-42,000/year |
| Tapa + beer | EUR 2.50-4.00 |
| Monthly transport | EUR 40 (Tarjeta Multiviaje) |
| Cerveza (cana) | EUR 1.50-2.50 |

### 5. Semana Santa and Feria Impact
Two events transform the city annually:
- **Semana Santa** (Easter week): Processions, crowds, emotional atmosphere
- **Feria de Abril** (2 weeks after): Week-long party, casetas, flamenco dress
These are NOT tourist shows — they're core Sevillian identity. Planning around them is essential.
See `fiestas.md` for complete guide.

### 6. Spanish Schedule
Sevilla runs on late Spanish time:
- **Lunch**: 14:00-16:00 (restaurants don't open earlier)
- **Dinner**: 21:00-23:00 (earlier = tourist places)
- **Nightlife**: Starts 01:00+
- **Siesta**: 14:00-17:00, many shops closed
Adjust expectations or suffer closed doors.

### 7. Neighborhood Matching

| Profile | Best Areas |
|---------|------------|
| Young professionals | Alameda, Feria, Centro |
| Families | Nervion, Los Remedios, Porvenir |
| Budget-conscious | Macarena, Cerro del Aguila, San Pablo |
| Students | Macarena, Nervion (near universities) |
| Beach lifestyle | N/A (beach is 1h+ away) |
| Remote workers | Alameda, Triana, Centro |
| Short-term visitors | Santa Cruz, Centro, Arenal |

### 8. Language Context
- **Spanish**: Everyone speaks it, Sevillian accent is strong
- **English**: Limited outside tourist areas and tech companies
- **Accent**: Sevillanos "eat" consonants (s, d at end of words)
- **Key phrases**: "Quillo" (mate), "mi arma" (endearment), "vamo a ve" (let's see)
Learn basic Spanish — it transforms the experience.

## Sevilla-Specific Traps

- **Summer heat underestimation** — 45C is real. July-August visitors must plan indoor activities.
- **Siesta timing** — Shops close 14:00-17:00. Plan morning and evening activities.
- **Eating too early** — Restaurant at 19:00 = empty tourist trap. Real places fill at 21:30+.
- **Flamenco tourist shows** — Tablao in Santa Cruz = expensive mediocrity. Real flamenco is in Triana bars.
- **Feria without caseta** — Feria casetas are private. Without local invite, limited access.
- **Semana Santa weekend trip** — Book hotels 6+ months ahead. Everything triples in price.
- **Street parking Centro** — Don't. ZBE zone, constant tickets, risk of theft.
- **Cash assumptions** — Many tapas bars are card-only now, but smaller places still cash-only.
- **Beach expectations** — Nearest beach is Matalascanas (1h+). Sevilla is NOT coastal.
- **AC in old buildings** — Historic center apartments often lack proper AC. Verify before renting.

## Comparing with Other Spanish Cities

| Aspect | Sevilla | Madrid | Barcelona |
|--------|---------|--------|-----------|
| Cost | Lower | Highest | High |
| Heat | Extreme summers | Hot but manageable | Mediterranean |
| Beach | 1h+ away | None | In city |
| Tech scene | Growing | Largest | Second |
| English | Limited | Good | Good |
| Nightlife | 01:00+ start | 01:00+ start | Earlier |
| Character | Traditional, festive | Cosmopolitan | Catalan, modern |

Sevilla is cheaper, more traditional, and has the strongest local identity of major Spanish cities.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `dubai` — Expat-heavy city guide with neighborhoods, costs, visas
- `travel` — General travel planning and trip organization
- `spanish` — Spanish language learning and practice

## Feedback

- If useful: `clawhub star seville`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### climate.md

# Weather and Climate — Sevilla

> Sevilla has the hottest summers of any major European city. This is not an exaggeration.

## Monthly Breakdown

| Month | Avg High | Avg Low | Rain Days | Verdict |
|-------|----------|---------|-----------|---------|
| January | 16C | 6C | 6 | Mild, occasional rain |
| February | 18C | 7C | 5 | Warming up |
| March | 21C | 9C | 5 | ★★★★★ Perfect |
| April | 23C | 11C | 6 | ★★★★★ Excellent |
| May | 27C | 14C | 3 | ★★★★★ Warm but great |
| June | 33C | 18C | 1 | Getting hot |
| July | 36C | 20C | 0 | ★☆☆☆☆ Brutal |
| August | 36C | 20C | 0 | ★☆☆☆☆ Peak brutal |
| September | 32C | 19C | 2 | Still very hot |
| October | 26C | 15C | 6 | ★★★★★ Recovery |
| November | 20C | 10C | 6 | ★★★★☆ Pleasant |
| December | 16C | 7C | 7 | Mild, Christmas vibe |

## The Summer Reality

**July-August facts:**
- Regular highs of 40-45C (104-113F)
- Heat starts at 10:00, unbearable by 14:00
- Evening relief only after 21:00
- Some days don't drop below 30C at night
- 2023 saw 12 consecutive days above 40C

**What this means:**
- Outdoor sightseeing: 08:00-11:00 only
- Siesta is survival, not laziness
- AC is mandatory, not luxury
- Locals leave the city if they can
- Tourist numbers drop significantly

## Surviving Summer

### Daily Schedule
```
07:00-11:00 — Outdoor activities (before it gets deadly)
11:00-14:00 — Museums, indoor attractions
14:00-18:00 — Siesta, AC, pool, rest
18:00-21:00 — Still hot but survivable
21:00+      — Life resumes, terraces open
```

### Survival Essentials
- **Hydration**: 3+ liters water/day minimum
- **Sunscreen**: Factor 50, reapply constantly
- **Hat**: Non-negotiable
- **Light clothing**: Linen, cotton, light colors
- **AC verification**: Before booking any accommodation
- **Portable fan**: Many locals carry small ones
- **Cold drinks**: Ice coffee (cafe con hielo) culture

### Where to Escape Heat
- **Museums**: All air-conditioned (CAAC, Bellas Artes, Alcazar)
- **Shopping centers**: Nervion Plaza, Torre Sevilla
- **Rooftop pools**: Hotel pool day passes
- **River**: Paddle boats on Guadalquivir
- **Day trips**: Beach (Matalascanas 1h), mountains (Sierra Norte)

## Best Times to Visit

| Priority | Best Period | Why |
|----------|-------------|-----|
| 1st | Late March - Early May | Perfect weather, Semana Santa, Feria |
| 2nd | October - Early November | Warm but comfortable, fewer tourists |
| 3rd | February - Early March | Mild, cheap, authentic |
| Avoid | July - August | Unless you love suffering |

## Seasonal Events Impact

| Event | When | Weather | Crowds |
|-------|------|---------|--------|
| Semana Santa | Easter week | Usually perfect (20-25C) | Extreme |
| Feria de Abril | 2 weeks after Easter | Warm (22-28C) | Extreme |
| Summer | Jul-Aug | Hell | Low (smart people leave) |
| Christmas | Dec | Mild (15-18C) | Moderate |

## Rain Patterns

- Rain is infrequent but intense when it comes
- Winter months (Nov-Feb) see most rainfall
- Summer is essentially rainless (June-September)
- Flash floods can happen in autumn
- Umbrella useful Oct-Mar, unnecessary Apr-Sep

## What to Pack

### Spring/Autumn (Best seasons)
- Light layers
- One warm layer for evenings
- Comfortable walking shoes
- Sunglasses, light hat
- Small umbrella (just in case)

### Summer (Survival mode)
- Lightest clothes possible
- Multiple changes (you will sweat)
- Good sunscreen
- Hat (essential)
- Refillable water bottle
- Portable fan
- Sunglasses

### Winter
- Light jacket
- Sweater
- Normal shoes (rarely wet)
- Maybe an umbrella
- No heavy winter gear needed

## Comparison with Other Cities

| City | Summer High | Winter Low | Annual Rain Days |
|------|-------------|------------|------------------|
| Sevilla | 36C | 6C | 50 |
| Madrid | 32C | 2C | 60 |
| Barcelona | 28C | 6C | 55 |
| Malaga | 30C | 8C | 45 |

Sevilla is significantly hotter than all other major Spanish cities in summer.

### cost.md

# Cost of Living — Sevilla

> Sevilla is significantly cheaper than Madrid and Barcelona, making it attractive for remote workers and students.

## Quick Summary

| Category | Monthly Cost |
|----------|--------------|
| **Rent (1BR Centro)** | EUR 700-1,000 |
| **Rent (1BR outer)** | EUR 450-650 |
| **Utilities** | EUR 80-120 |
| **Food (cooking)** | EUR 200-300 |
| **Eating out** | EUR 200-400 |
| **Transport** | EUR 0-50 |
| **Phone + Internet** | EUR 50-70 |
| **TOTAL (modest)** | EUR 1,200-1,600 |
| **TOTAL (comfortable)** | EUR 1,800-2,500 |

---

## Rent (February 2026)

### By Neighborhood

| Area | Studio | 1BR | 2BR |
|------|--------|-----|-----|
| Santa Cruz | EUR 700-900 | EUR 900-1,200 | EUR 1,200-1,600 |
| Centro | EUR 600-800 | EUR 750-1,000 | EUR 1,000-1,400 |
| Alameda | EUR 550-750 | EUR 700-950 | EUR 950-1,300 |
| Triana | EUR 500-700 | EUR 650-900 | EUR 900-1,200 |
| Macarena | EUR 400-550 | EUR 500-700 | EUR 650-900 |
| Nervion | EUR 450-600 | EUR 550-800 | EUR 800-1,100 |
| Los Remedios | EUR 500-650 | EUR 650-850 | EUR 850-1,100 |

### What Affects Price
- **AC** — Essential in summer, adds EUR 50-100/month
- **Furnished** — Usually included in rentals
- **Terrace** — Premium of 10-20%
- **Building age** — Historic = charm but worse insulation
- **Floor** — Higher = quieter, often more expensive

### Finding Apartments

| Platform | Best For |
|----------|----------|
| **Idealista** | Main listing site |
| **Fotocasa** | Second option |
| **Milanuncios** | Cheaper, riskier |
| **Facebook groups** | Expat/student rooms |
| **Badi** | Room shares |

### Rental Warnings
- **Agencies charge 1 month fee** — Negotiate or find direct
- **Deposit** — Usually 2 months
- **Photos can lie** — Always visit in person
- **Scams exist** — Never pay before seeing
- **Short-term premium** — Under 1 year costs more
- **No AC in old buildings** — Check before summer

---

## Utilities

| Utility | Monthly |
|---------|---------|
| **Electricity** | EUR 50-80 (spikes in summer with AC) |
| **Water** | EUR 20-30 |
| **Gas** | EUR 20-40 (heating, cooking) |
| **Internet** | EUR 35-50 |
| **Phone** | EUR 15-25 |
| **TOTAL** | EUR 80-150 |

### Summer Warning
AC can double electricity bills. Budget EUR 150+ for summer electricity.

### Providers
- **Electricity:** Iberdrola, Endesa, Naturgy
- **Internet:** Movistar, Vodafone, Orange, Digi (cheapest)
- **Phone:** Digi, Pepephone (budget); Movistar, Vodafone (main)

---

## Food

### Groceries

| Item | Price |
|------|-------|
| Milk (1L) | EUR 1.00 |
| Bread (loaf) | EUR 1.20 |
| Eggs (12) | EUR 2.50 |
| Chicken breast (kg) | EUR 7.00 |
| Rice (kg) | EUR 1.50 |
| Tomatoes (kg) | EUR 2.00 |
| Beer (6-pack) | EUR 4.00 |
| Wine (bottle) | EUR 3.00-10.00 |
| Olive oil (L) | EUR 8.00-12.00 |

**Monthly grocery budget:** EUR 200-350/person

### Supermarkets

| Chain | Level | Notes |
|-------|-------|-------|
| **Mercadona** | Mid | Best value, everywhere |
| **Carrefour** | Mid-high | Good selection |
| **Dia** | Budget | Cheapest basics |
| **Lidl** | Budget | Good value |
| **Aldi** | Budget | Limited locations |
| **El Corte Ingles** | Premium | Expensive but quality |

### Eating Out

| Meal Type | Cost |
|-----------|------|
| Cana (small beer) | EUR 1.50-2.50 |
| Tapa | EUR 2.00-4.00 (often free with drink) |
| Media racion | EUR 5.00-10.00 |
| Menu del dia | EUR 10.00-15.00 |
| Casual restaurant | EUR 15.00-25.00 |
| Nice restaurant | EUR 35.00-60.00 |
| Fast food meal | EUR 8.00-12.00 |
| Coffee | EUR 1.20-2.50 |

**Budget tapas night:** EUR 15-25 (3-4 bars, drinks + tapas)
**Tourist tapas night:** EUR 40-60 (paid tapas, tourist areas)

---

## Transport

| Item | Cost |
|------|------|
| Metro/bus single | EUR 1.35-1.40 |
| 10-trip card | EUR 8.70 |
| Monthly pass | EUR 40 |
| Sevici annual | EUR 33 |
| Taxi Centro-Nervion | EUR 8-10 |
| Taxi to airport | EUR 23 |
| Gas (L) | EUR 1.60-1.80 |

**Reality:** Many people walk and spend EUR 0-30/month on transport.

---

## Healthcare

### Public (Seguridad Social)
- Free if employed or self-employed (autonomo)
- Good quality
- Wait times for specialists

### Private Insurance

| Type | Monthly |
|------|---------|
| Basic (Sanitas, Adeslas) | EUR 40-60 |
| Full coverage | EUR 80-120 |
| Expat plans | EUR 100-200 |

### Common Costs (Private)

| Service | Price |
|---------|-------|
| GP visit | EUR 30-50 |
| Specialist | EUR 60-120 |
| Dental cleaning | EUR 60-100 |

---

## Entertainment

| Activity | Cost |
|----------|------|
| Cinema | EUR 7-10 |
| Gym membership | EUR 25-50 |
| Football match (Betis/Sevilla) | EUR 30-100 |
| Flamenco show (tourist) | EUR 25-40 |
| Flamenco bar (authentic) | EUR 10-20 |
| Club entry | EUR 10-15 |
| Museum | EUR 3-15 |

---

## Sample Budgets

### Student (Shared Apartment)

| Category | Monthly |
|----------|---------|
| Room in shared flat | EUR 350-450 |
| Utilities (split) | EUR 40-60 |
| Groceries | EUR 150-200 |
| Eating out | EUR 100-150 |
| Transport | EUR 20-40 |
| Phone | EUR 15 |
| Entertainment | EUR 100 |
| **TOTAL** | EUR 775-1,015 |

### Young Professional (Solo)

| Category | Monthly |
|----------|---------|
| 1BR apartment | EUR 700-900 |
| Utilities | EUR 100 |
| Groceries | EUR 250 |
| Eating out | EUR 200 |
| Transport | EUR 40 |
| Phone + Internet | EUR 60 |
| Entertainment | EUR 150 |
| Savings/misc | EUR 200 |
| **TOTAL** | EUR 1,700-1,900 |

### Couple (Comfortable)

| Category | Monthly |
|----------|---------|
| 2BR apartment | EUR 1,000-1,300 |
| Utilities | EUR 150 |
| Groceries | EUR 400 |
| Eating out | EUR 400 |
| Transport | EUR 80 |
| Phone + Internet | EUR 70 |
| Entertainment | EUR 250 |
| Healthcare | EUR 100 |
| **TOTAL** | EUR 2,450-2,750 |

---

## Comparison

| City | 1BR Rent | Beer | Meal |
|------|----------|------|------|
| **Sevilla** | EUR 800 | EUR 2.00 | EUR 12 |
| **Madrid** | EUR 1,200 | EUR 3.00 | EUR 15 |
| **Barcelona** | EUR 1,400 | EUR 3.50 | EUR 16 |
| **Malaga** | EUR 900 | EUR 2.50 | EUR 13 |
| **Valencia** | EUR 850 | EUR 2.50 | EUR 12 |

Sevilla is 30-40% cheaper than Madrid/Barcelona for rent, 20% cheaper overall.

---

## Salary Context

| Role | Annual (Gross) | Monthly (Net) |
|------|----------------|---------------|
| Entry tech | EUR 22,000-28,000 | EUR 1,500-1,900 |
| Mid tech | EUR 30,000-42,000 | EUR 2,000-2,700 |
| Senior tech | EUR 45,000-60,000 | EUR 2,800-3,600 |
| Hospitality | EUR 18,000-24,000 | EUR 1,300-1,700 |
| Teaching (English) | EUR 15,000-22,000 | EUR 1,100-1,500 |
| Remote (US/UK company) | EUR 50,000-100,000+ | EUR 3,200-5,500+ |

Remote workers with foreign salaries live very well in Sevilla.

### fiestas.md

# Fiestas — Semana Santa and Feria de Abril

> These two events are NOT tourist attractions. They are Sevilla's soul.

## Semana Santa (Holy Week)

### What It Is
- Week before Easter (Palm Sunday → Easter Sunday)
- Religious processions through the city
- Brotherhoods (cofradias) carry floats (pasos)
- Deeply emotional, centuries-old tradition
- The most important week in Sevillian calendar

### 2026 Dates
Check annually — moves with Easter. Usually late March or April.

### Key Elements

| Element | Description |
|---------|-------------|
| **Pasos** | Ornate floats with religious figures |
| **Nazarenos** | Hooded penitents walking alongside |
| **Costaleros** | Men carrying the paso underneath |
| **Saetas** | Spontaneous flamenco singing |
| **Silencio** | Some processions in complete silence |

### Major Processions

| Day | Notable |
|-----|---------|
| **Palm Sunday** | La Paz, opening processions |
| **Holy Tuesday** | El Cachorro |
| **Holy Wednesday** | La Sed, El Baratillo |
| **Madruga (Thu night)** | Most famous: El Silencio, Gran Poder, Macarena, Esperanza de Triana, Los Gitanos, El Calvario |
| **Good Friday** | El Santo Entierro (funeral procession) |
| **Easter Sunday** | El Resucitado (joyful) |

### La Madrugada
The famous all-night procession Thursday into Friday. 

- Starts ~midnight, ends ~14:00 Friday
- Six most important brotherhoods
- Massive crowds, incredible atmosphere
- Not for claustrophobics
- Sevillanos stay up all night

### Practical Tips

**Booking:**
- Hotels: 6+ months ahead
- Prices: 3-4x normal
- Don't even try last minute

**Viewing:**
- Best spots along routes (marked in papers)
- Paid seating (sillas) available
- Standing is authentic but crowded
- Arrive 1-2 hours early

**Etiquette:**
- Silence during processions
- No applause (usually)
- Remove hats when paso passes
- This is religious, treat it so

**Weather:**
- Rain can cancel processions
- Sevillanos pray for good weather
- Cancelled procession = collective sadness

### Routes
Every brotherhood has set route. Published in:
- El Correo de Andalucia newspaper
- Local apps
- Posted throughout city

---

## Feria de Abril (April Fair)

### What It Is
- Week-long party, 2 weeks after Easter
- Takes place in fairgrounds (Real de la Feria)
- Private tents (casetas) with music, food, dancing
- Traditional dress (traje de flamenca)
- Horse parades by day, dancing by night

### 2026 Dates
Usually April/May. Check annually.

### Structure

**Daily Schedule:**

| Time | Activity |
|------|----------|
| 13:00-20:00 | Horse parade (paseo de caballos) |
| 14:00-17:00 | Lunch in casetas |
| 17:00-20:00 | Evening paseo |
| 21:00-03:00 | Dancing and drinking |
| 03:00-07:00 | Hardcore partying |

### Casetas (Tents)

**The problem:** Most casetas are PRIVATE.

- Family/business-owned
- Need invitation to enter
- Public casetas exist but are few
- Without local connections, access is limited

**How to get in:**
1. Know someone (ideal)
2. Hotel concierge connections
3. Day-trip tours (touristy but work)
4. Public municipal casetas (crowded)
5. Wander and get lucky (rare)

### What to Wear

**Women:**
- Traje de flamenca (traditional dress)
- Bought or rented (EUR 100-500 to buy)
- Polka dots, ruffles, bright colors
- Flower in hair, shawl

**Men:**
- Traje corto (short jacket, high-waisted pants)
- Or: nice shirt, dress pants
- Formal but festive

**Reality:** Many women wear normal clothes. But flamenca dress is encouraged and celebrated.

### Food and Drink

| Item | What |
|------|------|
| **Rebujito** | Fino sherry + 7UP (THE Feria drink) |
| **Pescaito frito** | Fried fish |
| **Jamon** | Always |
| **Tortilla** | Classic |

### Beyond Casetas

Even without caseta access:
- Walk the fairgrounds (beautiful lights, atmosphere)
- Watch horse parades
- Eat at public food stands
- Amusement park (Calle del Infierno)
- People-watching is half the fun

### Important Notes

- **Sevilla shuts down** — locals at Feria, businesses closed
- **Expensive week** — accommodation premium
- **Exhausting** — pace yourself
- **Emotional** — Sevillanos LOVE this week
- **Sunday/Monday** — "resaca" recovery days

---

## Other Notable Events

### Corpus Christi (June)
- Religious procession
- Thursday 60 days after Easter
- Traditional but smaller than Semana Santa

### Velada de Santa Ana (July)
- Triana's local festival
- July 26th area
- River fireworks
- Local, not touristy

### Bienal de Flamenco (Even years, Sep)
- World's most important flamenco festival
- Every 2 years
- Book shows in advance

### Christmas (December)
- Belen (nativity scene) displays
- Shopping on Sierpes
- Mild weather
- Lower key than northern Spain

### Dia de Reyes (January 6)
- Three Kings parade
- Children's gift day (not Christmas)
- Evening of January 5th parade

---

## Planning Around Fiestas

### If Visiting During:

| Event | Book Ahead | Budget Impact |
|-------|------------|---------------|
| Semana Santa | 6 months | 3-4x hotels |
| Feria | 4 months | 2-3x hotels |
| Bienal | 2 months | +30% shows |
| Christmas | 1 month | Moderate |

### If Avoiding:
- Week before/after Semana Santa: great time
- Week before Feria: quieter
- June/July: locals, no events
- September-October: ideal

### Working Around Events
- Many businesses close during Feria
- Offices have reduced hours Semana Santa
- Banks/government: limited during both
- Restaurants: operating but busy

### flamenco.md

# Flamenco — Sevilla

> Sevilla is flamenco's spiritual home. But most tourists see mediocre shows.

## Understanding Flamenco

### What It Is
- Art form: singing (cante), guitar (toque), dance (baile)
- Emotional expression, often pain, longing, joy
- Andalusian origin, Roma (gitano) roots
- UNESCO Intangible Cultural Heritage

### Key Elements

| Element | Role |
|---------|------|
| **Cante** (singing) | Core of flamenco, most important |
| **Toque** (guitar) | Accompaniment, virtuosic |
| **Baile** (dance) | What tourists focus on |
| **Palmas** (clapping) | Complex rhythmic patterns |
| **Jaleo** (shouts) | Encouragement: "Ole!", "Eso es!" |

### Styles (Palos)

| Palo | Character |
|------|-----------|
| **Soleares** | Deep, serious, foundational |
| **Alegrias** | Happy, from Cadiz |
| **Bulerias** | Fast, festive, party vibe |
| **Siguiriyas** | Dark, intense, tragedy |
| **Tangos** | Upbeat, accessible |
| **Fandangos** | Varied, regional styles |

---

## Tourist Shows (Tablaos)

### What to Expect
- Scheduled show (1-1.5 hours)
- Professional dancers
- Set routines
- Drink included
- EUR 25-45 per person
- Often dinner option (EUR 60-80)

### Recommended Tablaos

| Venue | Location | Price | Notes |
|-------|----------|-------|-------|
| **La Casa del Flamenco** | Santa Cruz | EUR 25 | Intimate, good quality |
| **Museo del Baile Flamenco** | Centro | EUR 25-30 | Good venue, context |
| **Los Gallos** | Santa Cruz | EUR 35 | Historic, established |
| **Casa de la Memoria** | Centro | EUR 22 | Small, authentic feel |
| **El Arenal** | Centro | EUR 40 | Dinner show option |

### Tourist Show Warnings
- Dinner shows often mediocre food at high price
- Large group venues = worse intimacy
- Earlier shows (19:00) less energetic
- Book direct, not through hotels (markup)

---

## Authentic Flamenco (Peñas and Bars)

### The Real Experience
- Spontaneous or semi-organized
- Local audience
- Raw emotion over polish
- Late night (after midnight)
- Often in bars, not theaters
- Difficult to access as tourist

### Where to Find Real Flamenco

**Triana (flamenco's heart):**

| Venue | Type | Notes |
|-------|------|-------|
| **La Carboneria** | Bar | Free entry, tourist-accessible authentic |
| **Casa Anselma** | Bar | After midnight, no cameras, real |
| **Lola de los Reyes** | Bar | Late night, local crowd |
| **T de Triana** | Bar | Modern flamenco scene |

**Alameda:**

| Venue | Type | Notes |
|-------|------|-------|
| **Casa Latina** | Bar | Free shows sometimes |
| **Fun Club** | Club | Late night flamenco |

### Tips for Authentic Venues

1. **Go late** — Real flamenco starts after midnight
2. **Don't photograph** — Turn off camera, live the moment
3. **Be quiet** — Never talk during performance
4. **Show appreciation** — "Ole!" at right moments (follow locals)
5. **Don't request songs** — Let it flow naturally
6. **Buy drinks** — Support the venue
7. **Be patient** — May wait 1-2 hours for spontaneous cante

---

## Free/Budget Flamenco

| Option | Details |
|--------|---------|
| **Street performers** | Plaza de Espana, Santa Cruz (variable quality) |
| **La Carboneria** | Free entry bar, tips to artists |
| **Local fiestas** | Feria, Velada Santa Ana |
| **YouTube deep dive** | Watch Camaron, Paco de Lucia, etc. |

---

## Flamenco Calendar

| Event | When | What |
|-------|------|------|
| **Bienal de Flamenco** | Sep (even years) | World's top flamenco festival |
| **Feria de Abril** | April | Sevillanas dancing everywhere |
| **Semana Santa** | Easter | Saetas (improvised flamenco singing) |
| **Noche de San Juan** | June 23 | Beach celebrations, some flamenco |

### Bienal de Flamenco
Every 2 years (2024, 2026...), September:
- 3 weeks of shows
- World's best artists
- Theater and street performances
- Book months ahead
- bienal-flamenco.org

---

## Learning Flamenco

### Dance Classes

| School | Location | Notes |
|--------|----------|-------|
| **Museo del Baile Flamenco** | Centro | Tourist-friendly intro classes |
| **Fundacion Cristina Heeren** | Centro | Serious students, multi-week |
| **Taller Flamenco** | Centro | Various levels |
| **Academia Manuela Carrasco** | Triana | Traditional |

### What to Expect
- Drop-in classes: EUR 15-25
- Weekly: EUR 60-100/month
- Intensive: EUR 200-500/week
- Footwear: proper shoes needed

---

## Flamenco Fashion

### Traditional Elements

| Item | What |
|------|------|
| **Bata de cola** | Long-trained dress for dance |
| **Mantón** | Embroidered shawl |
| **Peineta** | High comb |
| **Flores** | Flowers in hair |
| **Zapatos** | Flamenco shoes (nailed heels) |

### Where to Buy

| Shop | Location | What |
|------|----------|------|
| **El Rocio** | Centro | Complete outfits |
| **Taller de Diseño** | Various | Custom dresses |
| **Maty** | Centro | Shoes, accessories |
| **Mercado** | Various | Shawls, fans |

---

## Flamenco vs Sevillanas

| Flamenco | Sevillanas |
|----------|------------|
| Art form, complex | Social dance, structured |
| Solo or small group | Pairs |
| Improvised | 4 set parts (coplas) |
| Years to master | Learn basics in weeks |
| Any time | Mainly Feria |

**Sevillanas** is what you see at Feria — everyone dancing. Easier to learn, great entry point.

### Learning Sevillanas
- Many academies offer short courses
- Feria prep classes start March
- 4-8 classes to learn basics
- Social and fun

---

## Quick Recommendations

### First Timer
1. Start with tablao show (La Casa del Flamenco)
2. Watch documentary "Flamenco Flamenco" (Carlos Saura)
3. Late night at La Carboneria
4. Feria if timing works

### Serious Enthusiast
1. Bienal de Flamenco (even years)
2. Peña flamenca membership
3. Week of classes
4. Triana bars after midnight

### Budget
1. La Carboneria (free)
2. Street performances
3. Watch/listen to recordings
4. Local fiestas

### food-markets.md

# Markets and Food Halls — Sevilla

## Traditional Markets

### Mercado de Triana
**Best market in Sevilla**

| Info | Details |
|------|---------|
| **Location** | Plaza del Altozano, Triana |
| **Hours** | 09:00-15:00, some stalls evening |
| **Vibe** | Mix of traditional and modern |
| **Best for** | Fresh food, tapas, breakfast |

**What's inside:**
- Fresh produce
- Fish stalls
- Meat/charcuteria
- Cheese
- Prepared food stalls
- Tapas bars (several inside)

**Recommended:**
- **Breakfast**: Tostada con tomate at any bar
- **Tapas**: Multiple bars inside, quality varies
- **Shopping**: Fresh fish, vegetables, olives

---

### Mercado del Arenal
**Tourist-local mix, near bullring**

| Info | Details |
|------|---------|
| **Location** | Calle Pastor y Landero, Arenal |
| **Hours** | 09:00-15:00 |
| **Vibe** | Traditional with some tourist stalls |
| **Best for** | Quick food, local experience |

**Inside:**
- Traditional stalls (produce, fish)
- Some prepared food
- More tourist presence than Triana

---

### Mercado de la Feria
**Most local, least touristy**

| Info | Details |
|------|---------|
| **Location** | Calle Feria, Feria |
| **Hours** | 09:00-14:00 |
| **Vibe** | Purely local |
| **Best for** | Authentic experience, cheap prices |

**Note:** Not gourmet food hall — real neighborhood market.

---

### Mercado de la Encarnacion
**Inside Setas (Metropol Parasol)**

| Info | Details |
|------|---------|
| **Location** | Plaza de la Encarnacion |
| **Hours** | 09:00-15:00 |
| **Vibe** | Renovated, tourist-friendly |
| **Best for** | Convenient snack, produce |

**Inside:**
- Fresh produce
- Some prepared food
- Smaller than Triana

---

## Gourmet Food Halls

### Lonja del Barranco
**Upscale food hall**

| Info | Details |
|------|---------|
| **Location** | Calle Arjona 28, Arenal |
| **Hours** | 12:00-00:00 (varies by stall) |
| **Vibe** | Modern gastro market |
| **Price** | EUR EUR EUR |

**What's inside:**
- Gourmet stalls
- Quality sit-down options
- Wine bars
- International options
- Air-conditioned (summer plus)

**Best for:** Tourists wanting variety without committing to one restaurant.

---

### Mercado San Lorenzo
**Smaller gourmet option**

| Info | Details |
|------|---------|
| **Location** | Calle Peris Mencheta, Centro |
| **Hours** | 12:00-00:00 |
| **Vibe** | Neighborhood gastro |
| **Price** | EUR EUR |

---

## Street Markets

### Mercadillo de la Calle Feria
**Sunday flea market**

| Info | Details |
|------|---------|
| **When** | Sunday mornings |
| **Where** | Calle Feria, extending north |
| **What** | Everything: antiques, clothes, junk |
| **Vibe** | Chaotic, authentic |

**Tips:**
- Go early (09:00) for best finds
- Bargain expected
- Watch belongings
- Great people-watching

### El Jueves
**Thursday market**

| Info | Details |
|------|---------|
| **When** | Thursday mornings |
| **Where** | Calle Feria area |
| **What** | Second-hand, antiques |

### Mercado de Artesania
**Craft markets**

Various plazas host artisan markets:
- Plaza del Salvador (sometimes)
- Special occasions
- Christmas markets (December)

---

## Specialty Food Shops

### Jamon

| Shop | Location | Notes |
|------|----------|-------|
| **Mantequerias las Coloniales** | Centro | Quality charcuteria |
| **Casa Morales** | Arenal | Also a bar |
| **Market stalls** | Any market | Good quality, good prices |

### Cheese

| Shop | Location | Notes |
|------|----------|-------|
| **Market stalls** | All markets | Best variety |
| **El Corte Ingles** | Various | Gourmet section |

### Olive Oil

| Shop | Location | Notes |
|------|----------|-------|
| **Oleoteca** | Various | Speciality shops |
| **Markets** | Any | Good quality |
| **Supermarkets** | Any | Excellent oils cheap |

**Tip:** Spanish supermarket olive oil is better quality than most countries' specialty shops.

### Wine/Sherry

| Shop | Location | Notes |
|------|----------|-------|
| **Vinos selectos** | Various | Wine shops |
| **Supermarkets** | Any | Great value |
| **Bodegas** | Various | Some sell retail |

**Tip:** Fino, Manzanilla, and other sherries are LOCAL and cheap.

### Pastries

| Shop | Location | Notes |
|------|----------|-------|
| **La Campana** | Centro | Famous pastry shop |
| **Horno San Buenaventura** | Centro | Traditional |
| **Confiterias** | Throughout | Local pastries |

---

## When to Visit Markets

### Best Times
- **Traditional markets**: 09:00-12:00 (freshest, busiest)
- **Gourmet halls**: 13:00-15:00 or 20:00-22:00
- **Sunday flea market**: 09:00-12:00

### Avoid
- **Mondays**: Some stalls closed
- **After 14:00**: Traditional markets closing
- **August**: Reduced hours/closures

---

## Market Eating Tips

### How to Eat at Markets

**Traditional markets:**
1. Find the bar area inside
2. Order at bar (standing)
3. Point at what looks good
4. Pay when leaving

**Gourmet halls:**
1. Walk around, choose stall
2. Order at counter
3. Find seat
4. Return for more if hungry

### What to Order

| Market Type | Good Choices |
|-------------|--------------|
| **Traditional** | Tortilla, fried fish, jamon |
| **Gourmet** | Depends on stall — quality varies |

---

## Practical Information

### Payment
- **Traditional markets**: Cash often preferred, cards sometimes
- **Gourmet halls**: Cards accepted everywhere

### Language
- **Traditional markets**: Spanish essential
- **Gourmet halls**: Some English

### Bags
- **Bring your own**: Plastic bags less common now
- **Baskets**: Some markets provide

---

## Recommended Experiences

### For Foodies
1. **Mercado de Triana** breakfast
2. **Lonja del Barranco** evening tapas
3. **Sunday flea market** (Feria) atmosphere

### For Tourists
1. **Mercado de Triana** (accessible, quality)
2. **Lonja del Barranco** (comfortable)
3. **Mercado Encarnacion** + Setas combo

### For Locals/Long-term
1. **Mercado de la Feria** (cheapest, realest)
2. **Any neighborhood market** for daily shopping
3. **Sunday flea market** for treasures

### food-overview.md

# Food Culture — Sevilla

## The Tapeo: Core Social Ritual

**Tapeo** = hopping from bar to bar, eating small plates, standing, socializing.

This is not dining. It's a social ritual:
- 1-2 tapas per bar, then move
- Standing at the bar or on the street
- Often free tapa with each drink
- Conversation is half the experience
- Same bars, same faces, daily routine for locals

### Timing

| Meal | Time | What |
|------|------|------|
| Desayuno | 08:00-10:00 | Coffee + tostada (toast with tomato/oil) |
| Cervecita | 12:00-14:00 | Pre-lunch tapas + beer |
| Almuerzo | 14:00-16:00 | Main meal (or extended tapeo) |
| Merienda | 18:00-19:00 | Coffee/snack |
| Tapas | 20:30-23:00 | Evening tapeo |
| Cena | 22:00-00:00 | If eating proper dinner |

**Key insight:** Sevillanos don't eat dinner at restaurants the way tourists do. They do tapeo instead.

### Free Tapas Culture

Many bars give a free tapa with each drink. This is dying in tourist areas but alive in local bars.

**Where free tapas still exist:**
- Macarena neighborhood (most bars)
- Parts of Triana
- Working-class areas
- NOT: Santa Cruz, tourist Centro

**How it works:**
1. Order a cana (small beer) or wine
2. Bartender brings a small tapa automatically
3. Second drink = different tapa
4. No choosing, just accept what comes

### Vocabulary

| Term | Meaning | Serving Size |
|------|---------|--------------|
| **Tapa** | Small plate | 1-2 bites, often free |
| **Media racion** | Half portion | Good for 1-2 people |
| **Racion** | Full portion | Sharing plate for 2-4 |
| **Cana** | Small beer (20cl) | Standard order |
| **Tubo** | Tall beer | Bigger but less common |
| **Tinto de verano** | Red wine + lemon soda | Summer essential |
| **Rebujito** | Fino sherry + 7UP | Feria drink |
| **Montadito** | Small sandwich/toast | Common tapa format |

## Price Guide

| Item | Tourist Area | Local Bar |
|------|--------------|-----------|
| Cana (beer) | EUR 2.50-3.50 | EUR 1.50-2.00 |
| Tapa | EUR 3.00-5.00 | Often free or EUR 2.00 |
| Media racion | EUR 6.00-10.00 | EUR 4.00-7.00 |
| Racion | EUR 10.00-18.00 | EUR 7.00-12.00 |
| Menu del dia | EUR 12.00-18.00 | EUR 10.00-13.00 |

**Budget tapeo:** EUR 15-20 for full evening (local bars, free tapas)
**Tourist tapeo:** EUR 35-50 (paid tapas, tourist areas)

## Menu del Dia (Weekday Lunch)

The Spanish lunch special. Usually weekdays only, 13:00-16:00.

**Typical format:**
- Starter (2-3 options)
- Main (2-3 options)
- Dessert or coffee
- Bread + drink included
- EUR 10-15 at local places

**Best value meal in Spain.** Look for "Menu del dia" signs.

## Dining Culture Notes

### Where to Sit
- **Barra (bar)**: Standing, fastest service, most authentic
- **Mesa (table)**: More expensive, slower, fine for groups
- **Terraza (terrace)**: Premium price (10-20% more), nice weather

### Ordering Style
- Order drink first, tapas come after
- No rush — meal can last hours
- Bread often charged (EUR 0.50-1.00)
- No tipping required (round up if excellent)
- Ask for "la cuenta" to get the bill

### Restaurant Quality Signals
- **Crowded 22:00** = good sign
- **Empty 22:00** = tourist trap
- **Chalkboard specials** = fresh
- **Photos on menu** = avoid
- **Near major monuments** = probably bad

## Best Food Areas

| Area | Known For | Price Level |
|------|-----------|-------------|
| Triana | Authentic tapas, flamenco bars | EUR EUR |
| Alameda | Hip, diverse, international | EUR EUR EUR |
| Feria | Traditional, free tapas | EUR |
| Santa Cruz | Tourist, pretty, overpriced | EUR EUR EUR EUR |
| Centro | Mixed, depends on bar | EUR EUR EUR |
| Macarena | Cheap, local, free tapas | EUR |
| Nervion | Mall food, chains | EUR EUR |

See `food-tapas.md` for specific bar recommendations.

## Dietary Considerations

### Vegetarian
- Challenging but doable
- Safe choices: gazpacho, salmorejo, tortilla, espinacas con garbanzos
- Say "soy vegetariano/a" clearly
- Watch for ham in "everything"

### Vegan
- Difficult. Most things have jamon or dairy.
- Look for specifically vegan restaurants (Alameda area has some)
- Markets are your friend

### Gluten-Free
- Improving but still limited
- "Sin gluten" is understood
- Many traditional dishes are naturally GF
- Cross-contamination is common — be specific

### Halal
- Growing options in Macarena (immigrant community)
- Otherwise difficult
- Seafood is safe option

### Kosher
- Very limited
- Self-catering recommended

## Seasonal Eating

| Season | What's Good |
|--------|-------------|
| Spring | Gazpacho appears, Feria food |
| Summer | Cold soups (gazpacho, salmorejo), seafood |
| Autumn | Mushrooms, game meats |
| Winter | Stews (cocido), heavier dishes |
| Year-round | Jamon, pescaito frito, tortilla |

## Where NOT to Eat

| Avoid | Why |
|-------|-----|
| Restaurants on Calle Sierpes | Tourist markup |
| Plaza Nueva terraces | 3x price for view |
| Anywhere with laminated photo menus | Tourist trap signal |
| Beachfront Matalascanas restaurants | Overpriced, mediocre |
| Fast food in tourist zones | Same price as real tapas |

**Rule:** Walk 2 blocks from any major attraction. Quality up, prices down.

### food-practical.md

# Practical Food Guide — Sevilla

## Dining Schedule

### Spanish Timing (Adjust Expectations)

| Meal | Time | Notes |
|------|------|-------|
| **Breakfast** | 08:00-10:30 | Coffee + tostada |
| **Mid-morning** | 11:00-12:00 | Optional coffee |
| **Aperitivo** | 12:30-14:00 | Pre-lunch tapas |
| **Lunch** | 14:00-16:00 | Main meal |
| **Merienda** | 18:00-19:00 | Coffee/snack |
| **Tapas** | 20:30-23:00 | Evening eating |
| **Dinner** | 21:30-23:30 | If eating properly |

### What This Means
- **19:00 dinner** = tourist restaurant
- **20:30 tapas** = starting to get local
- **22:00 restaurant** = normal
- **Empty at 21:00** = probably bad

---

## Dietary Needs

### Vegetarian

**Challenges:**
- Ham is in EVERYTHING
- "Vegetarian" may still have fish
- Stock often meat-based
- Limited dedicated options

**Safe Choices:**
- Gazpacho / Salmorejo (usually veg)
- Tortilla espanola
- Espinacas con garbanzos (ASK — sometimes has ham)
- Pimientos de padron
- Patatas bravas
- Ensaladas (salads)
- Queso (cheese)
- Pan con tomate

**How to Communicate:**
- "Soy vegetariano/a" (I'm vegetarian)
- "¿Esto tiene carne o jamón?" (Does this have meat or ham?)
- "Sin jamón, por favor" (Without ham, please)

**Vegetarian-Friendly Restaurants:**
- Alameda area has most options
- Look for "opciones vegetarianas" signs
- Indian/Middle Eastern restaurants

### Vegan

**Much harder than vegetarian.**

**Challenges:**
- Dairy in many dishes
- Eggs everywhere (tortilla, etc.)
- Fewer dedicated options

**Safe Choices:**
- Gazpacho (usually vegan)
- Grilled vegetables (verduras a la plancha)
- Olives
- Pan con tomate (verify no butter)
- Ensaladas (no cheese, check dressing)

**Vegan Restaurants:**
- Growing in Alameda
- Search "restaurante vegano sevilla"
- Not many, but they exist

### Gluten-Free

**Better Than Expected:**

**Naturally GF:**
- Most tapas (not breaded)
- Meats, fish
- Cheese, jamon
- Tortilla
- Gazpacho, salmorejo

**Watch Out:**
- Fried items (batter may have flour)
- Cross-contamination
- Bread served with everything

**How to Communicate:**
- "Soy celiaco/a" (I have celiac)
- "¿Tiene gluten?" (Does it have gluten?)
- "Sin gluten" is understood

### Allergies

**Communication:**
- "Soy alérgico/a a..." (I'm allergic to...)
- Nuts = frutos secos
- Shellfish = mariscos
- Dairy = lácteos
- Eggs = huevos

**Be Specific:**
Spanish speakers may not automatically think of cross-contamination. Be clear.

### Halal

**Options:**
- Macarena has immigrant communities with halal options
- Some Middle Eastern restaurants
- Seafood is always halal
- Ask "¿Es halal?" if uncertain

### Kosher

**Very Limited:**
- No dedicated kosher restaurants in Sevilla
- Self-catering recommended
- Some supermarkets have kosher sections

---

## Alcohol Guide

### Beer

| Type | What |
|------|------|
| **Caña** | Small beer (20cl) — standard order |
| **Tubo** | Taller glass |
| **Jarra** | Half liter |
| **Cerveza sin alcohol** | Non-alcoholic (common, good quality) |

**Local Brands:**
- **Cruzcampo** — Sevillian, most common
- **Alhambra** — Granadan, popular
- **Mahou** — Madrid, everywhere

### Wine

| Type | What |
|------|------|
| **Tinto** | Red wine |
| **Blanco** | White wine |
| **Rosado** | Rosé |
| **Tinto de verano** | Red wine + lemon soda (summer essential) |

**House wine** (vino de la casa) is usually fine and cheap.

### Sherry

Jerez (Sherry) is 30 minutes away. This is THE local drink.

| Type | Taste |
|------|-------|
| **Fino** | Dry, crisp, cold |
| **Manzanilla** | Like fino, from Sanlúcar |
| **Amontillado** | Darker, nuttier |
| **Oloroso** | Rich, dark |
| **Pedro Ximénez (PX)** | Sweet, dessert |

**Must-try:** Fino or Manzanilla with tapas. Cold, from barrel if possible.

### Other Drinks

| Drink | What |
|-------|------|
| **Rebujito** | Fino + 7UP (Feria drink) |
| **Clara** | Beer + lemon soda |
| **Vermut** | Vermouth, pre-meal |
| **Café con hielo** | Espresso + glass of ice |
| **Agua con gas** | Sparkling water |

---

## Tipping

### The Rule
**Not expected. Round up if excellent.**

### In Practice
- **Tapas bars**: Leave coins, maybe EUR 0.50-1
- **Restaurants**: Round up 5-10% if great
- **Coffee**: Leave change
- **Tour guides**: EUR 5-10 if group tour

### Don't
- Feel guilty not tipping
- Tip like Americans (15-20%)
- Hand tip to server (leave on table/bar)

---

## Reservations

### When Needed
- **Eslava**: Recommended
- **Weekend dinners**: Popular places
- **Semana Santa/Feria**: Essential
- **Groups (5+)**: Always helpful

### When Not Needed
- **Tapas bars**: Almost never
- **Weekday lunches**: Usually fine
- **Standing at bar**: Never

### How to Book
- Phone (Spanish helpful)
- Google Maps "Reserve a table"
- TripAdvisor
- Walk in and ask

---

## Payment

### Cash vs Card
- **Cards**: Most places now accept
- **Cash**: Some traditional bars prefer
- **Small bars**: May be cash-only
- **Markets**: Often cash-only

### How to Pay
- "La cuenta, por favor" (The bill, please)
- Bill brought to table
- Pay at register or table (varies)
- No check splitting typically (pay together, settle outside)

---

## Ramadan

### Context
Growing Muslim population. Ramadan affects:
- Some halal restaurants adjust hours
- Macarena area more visible
- Fasting locals appreciated

### For Tourists
- No restrictions on non-Muslims
- Normal restaurant operation
- Be respectful if among fasting people

---

## Water

### Tap Water
- Safe to drink in Sevilla
- Can taste chlorinated
- Restaurants may push bottled

### At Restaurants
- "Agua del grifo" (tap water) — free, may get looks
- "Agua mineral" (bottled) — usual order
- "Con gas" / "Sin gas" — sparkling/still

### Summer
- Hydrate constantly
- 3+ liters per day
- Public fountains exist, safe

---

## Coffee Culture

### Types

| Coffee | What |
|--------|------|
| **Café solo** | Espresso |
| **Cortado** | Espresso + splash of milk |
| **Café con leche** | Coffee with milk (50/50) |
| **Café con hielo** | Espresso + separate glass of ice |
| **Descafeinado** | Decaf |

### How to Order
1. "Un café..." followed by type
2. "Con leche" is most common
3. "Para llevar" if takeaway (rare)

### Where
- Any bar
- Dedicated cafes (less common than bars)
- Morning: any bar with "desayuno" signs

### Price
- EUR 1.20-2.50 depending on place
- Standing at bar often cheaper

---

## Bread

### At Restaurants
- Often charged (EUR 0.50-1.50)
- Comes automatically
- Can decline: "Sin pan, gracias"

### Quality
- Industrial bread common
- Better restaurants have better bread
- Pa amb tomàquet style common

---

## Menu Vocabulary

| Spanish | English |
|---------|---------|
| **Carta** | Menu |
| **Menu del día** | Fixed lunch menu |
| **Entrantes** | Starters |
| **Principales** | Mains |
| **Postres** | Desserts |
| **Casero/a** | Homemade |
| **Del día** | Of the day |
| **A la plancha** | Grilled |
| **Frito/a** | Fried |
| **Al horno** | Baked |
| **Crudo/a** | Raw |
| **Guiso** | Stew |

### food-tapas.md

# Best Tapas Bars — Sevilla

## The Essentials (Must-Visit)

### El Rinconcillo
**The oldest bar in Sevilla (1670)**

| Info | Details |
|------|---------|
| **Location** | Calle Gerona 40, Centro |
| **Known for** | Espinacas con garbanzos, jamon, history |
| **Vibe** | Standing at bar, traditional tiles |
| **Price** | EUR EUR |

**Order:** Espinacas con garbanzos, any jamon, wine

---

### Bodeguita Romero
**Perfect tortilla**

| Info | Details |
|------|---------|
| **Location** | Calle Harinas 10, Centro |
| **Known for** | Tortilla espanola (jugosa) |
| **Vibe** | Cramped, local, standing |
| **Price** | EUR |

**Order:** Tortilla (no brainer), montaditos

---

### Casa Morales
**Sherry and jamon institution**

| Info | Details |
|------|---------|
| **Location** | Calle Garcia de Vinuesa 11, Arenal |
| **Known for** | Sherry from barrel, jamon |
| **Vibe** | Old wine barrels, traditional |
| **Price** | EUR EUR |

**Order:** Fino from barrel, jamon iberico

---

### Bar Las Teresas
**Hanging hams, Santa Cruz character**

| Info | Details |
|------|---------|
| **Location** | Calle Santa Teresa 2, Santa Cruz |
| **Known for** | Hams hanging from ceiling, atmosphere |
| **Vibe** | Touristy but genuine |
| **Price** | EUR EUR |

**Order:** Jamon, queso, salmorejo

---

### Casa Cuesta
**Best all-around Triana**

| Info | Details |
|------|---------|
| **Location** | Calle Castilla 1, Triana |
| **Known for** | Variety, quality, reliability |
| **Vibe** | Traditional, standing/tables |
| **Price** | EUR EUR |

**Order:** Whatever's on special

---

## By Neighborhood

### Centro

| Bar | Known For | Price |
|-----|-----------|-------|
| **El Rinconcillo** | Oldest bar, spinach/chickpeas | EUR EUR |
| **Bodeguita Romero** | Best tortilla | EUR |
| **Casa Morales** | Sherry, jamon | EUR EUR |
| **Bodega Santa Cruz** | Tourist-accessible quality | EUR EUR |
| **Bar Alfalfa** | Local scene | EUR |
| **La Fresquita** | Cheap tapas | EUR |

### Santa Cruz

| Bar | Known For | Price |
|-----|-----------|-------|
| **Bar Las Teresas** | Hanging hams, atmosphere | EUR EUR |
| **El Modesto** | Seafood | EUR EUR EUR |
| **Vineria San Telmo** | Modern tapas | EUR EUR |

### Triana

| Bar | Known For | Price |
|-----|-----------|-------|
| **Casa Cuesta** | Variety, classic | EUR EUR |
| **Bar Santa Ana** | Fish, tortilla | EUR EUR |
| **Las Golondrinas** | Traditional | EUR EUR |
| **Sol y Sombra** | Old school, cheap | EUR |
| **La Primera del Puente** | Fish, views | EUR EUR |
| **Kiosco de las Flores** | Fritura | EUR EUR |

### Alameda

| Bar | Known For | Price |
|-----|-----------|-------|
| **Eslava** | Modern tapas, famous | EUR EUR EUR |
| **Duo Tapas** | Creative | EUR EUR |
| **La Taberna** | Traditional in hip area | EUR EUR |
| **El Buzo** | Cocktails + tapas | EUR EUR |

### Feria/Macarena

| Bar | Known For | Price |
|-----|-----------|-------|
| **Bar El Tremendo** | Free tapas | EUR |
| **Various on Calle Feria** | Free tapas tradition | EUR |

---

## Free Tapas Bars

Yes, they still exist. Order a drink, get a free tapa.

| Bar | Area | Quality |
|-----|------|---------|
| **Various Macarena bars** | Macarena | Basic but free |
| **Calle Feria bars** | Feria | Good |
| **Some Triana backstreets** | Triana | Varies |

**How it works:**
1. Order cana or wine
2. Bartender brings small tapa
3. No choosing — you get what they have
4. Each drink = new tapa
5. Move to next bar

---

## Fried Fish Specialists

| Bar | Location | Notes |
|-----|----------|-------|
| **Freiduria La Isla** | Triana | Takeaway legend |
| **Kiosco de las Flores** | Triana | Riverside |
| **Casa Manolo** | Triana | Classic fritura |
| **La Primera del Puente** | Centro | Fish + views |

**What to order:** Boquerones, chocos, cazón, puntillitas

---

## Modern/Creative Tapas

| Bar | Location | Notes |
|-----|----------|-------|
| **Eslava** | Alameda | Most famous, book ahead |
| **Vineria San Telmo** | Santa Cruz | Innovative |
| **Duo Tapas** | Alameda | Creative |
| **Contenedor** | Various | Contemporary |

---

## Best by Dish

| Dish | Go To |
|------|-------|
| **Tortilla** | Bodeguita Romero |
| **Espinacas con garbanzos** | El Rinconcillo |
| **Jamon** | Casa Morales, Las Teresas |
| **Fried fish** | Freiduria La Isla, Casa Manolo |
| **Salmorejo** | Anywhere (it's hard to mess up) |
| **Carrillada** | Casa Cuesta |
| **Solomillo al whisky** | Traditional bars |
| **Serranito** | Bar Europa (Triana) |

---

## Tapas Route Suggestions

### Tourist-Friendly Route (Centro/Santa Cruz)
1. **Bar Las Teresas** — Start with jamon
2. **Bodega Santa Cruz** — Mixed tapas
3. **El Rinconcillo** — Historic finish

### Local Route (Triana)
1. **Casa Cuesta** — Variety starter
2. **Bar Santa Ana** — Fish
3. **Sol y Sombra** — Cheap finish

### Hip Route (Alameda)
1. **Eslava** — Creative (book or queue)
2. **Duo Tapas** — Continue creative
3. **Any terrace** — Drinks to finish

### Budget Route (Feria/Macarena)
1. **Free tapas bar 1** — Drink = free tapa
2. **Free tapas bar 2** — Repeat
3. **Free tapas bar 3** — You're full

---

## Tapas Etiquette

### Ordering
- "Una caña" (small beer) standard
- "Quiero..." (I want...) + point if needed
- No need to order everything at once
- Pay at end

### Standing vs Sitting
- **Barra (bar)**: Faster, often cheaper, authentic
- **Mesa (table)**: More space, sometimes more expensive
- **Terraza**: Premium pricing (10-20% more)

### Sharing
- **Raciones** meant for sharing
- Point at what others have if you want it
- No one will judge

### When to Go
- **13:30-15:00**: Pre-lunch tapas
- **20:30-22:30**: Prime time
- **Empty at 21:00**: Probably tourist trap

---

## Avoiding Tourist Traps

### Red Flags
- Photos of food outside
- "Tourist menu" signs
- Empty at 22:00
- Located directly at major monument
- Hawkers pulling you in
- Prices not posted

### Green Flags
- Crowded at 21:30+
- Standing locals at bar
- Handwritten specials
- TV showing football
- Old decor
- No English menu (or bad translation)

---

## Practical Tips

### How Much to Eat
- 3-4 tapas/person for light meal
- 5-6 tapas/person if hungry
- 2-3 bars per night typical

### Timing
- Kitchen closes: varies (23:00-00:00 typical)
- Peak crowding: 21:00-22:30
- Beat crowds: go at 20:30

### Reservations
- Most tapas bars: not needed
- Eslava: recommended
- Weekend dinner: helpful at popular spots

### food-traditional.md

# Traditional Sevillian Food

## Cold Soups (Summer Essentials)

### Gazpacho
Cold tomato soup. The original Spanish summer staple.

**Ingredients:** Tomatoes, cucumber, pepper, garlic, bread, olive oil, vinegar
**Served:** Cold, often with diced vegetable garnish
**When:** Summer (Apr-Oct), but available year-round

| Where | Location | Notes |
|-------|----------|-------|
| Most restaurants | Everywhere | Standard menu item |
| Mercado de Triana | Triana | Fresh, cheap |
| Taberna del Alabardero | Centro | Upscale version |

**Sevillian style:** Thinner than Cordoba, more vinegar tang.

---

### Salmorejo
Thicker, creamier than gazpacho. Cordoban origin but beloved in Sevilla.

**Ingredients:** Tomatoes, bread, garlic, olive oil (no cucumber, pepper)
**Served:** Cold, topped with chopped jamon and boiled egg
**When:** Summer primarily

| Where | Location | Notes |
|-------|----------|-------|
| Bar Las Teresas | Santa Cruz | Classic version |
| El Rinconcillo | Centro | Historic bar |
| Most tapas bars | Everywhere | Standard summer tapa |

---

## Fried Fish (Pescaito Frito)

Sevilla's most popular tapa category.

### Essential Fried Fish

| Fish | What | Notes |
|------|------|-------|
| **Boquerones fritos** | Fried anchovies | Most common, eaten whole |
| **Chocos fritos** | Fried cuttlefish | Tender, mild, popular |
| **Cazón en adobo** | Marinated shark | Cubed, fried, iconic |
| **Puntillitas** | Baby squid | Crispy, pile of tentacles |
| **Gambas al ajillo** | Garlic prawns | Not fried but essential |
| **Fritura mixta** | Mixed fry | Best sampler |

### Best Fried Fish Places

| Bar | Location | Known For |
|-----|----------|-----------|
| **Freiduria La Isla** | Triana | Takeaway fish legends |
| **Casa Manolo** | Triana | Classic fritura |
| **La Primera del Puente** | Centro | River views + fish |
| **El Kiosco de las Flores** | Triana | Riverside fritura |

**Eating style:** Squeeze lemon, eat with fingers, small fork optional.

---

## Pork and Jamon

Jamon (cured ham) is religion here.

### Jamon Types

| Type | Quality | Price |
|------|---------|-------|
| **Jamon serrano** | Standard cured ham | EUR 3-5/tapa |
| **Jamon iberico** | Iberian pig, acorn-fed | EUR 8-15/tapa |
| **Jamon de bellota** | Top grade iberico | EUR 15-25/tapa |

### Pork Dishes

| Dish | What | Where |
|------|------|-------|
| **Carrillada** | Pork cheeks, slow braised | Most tapas bars |
| **Solomillo al whisky** | Pork loin in whisky sauce | Classic Sevillian |
| **Presa iberica** | Iberian pork shoulder | Upscale bars |
| **Secreto iberico** | Fatty pork cut, grilled | Meat-focused bars |
| **Pringa** | Slow-cooked meat mix | Traditional sandwich |

### Jamon Experience

For quality jamon sliced fresh:
| Place | Location | Notes |
|-------|----------|-------|
| **El Rinconcillo** | Centro | Historic, great jamon |
| **Casa Morales** | Centro | Classic bar |
| **Mercado de Triana** | Triana | Multiple vendors |

---

## Eggs and Tortilla

### Tortilla Espanola
Potato omelette. The most ordered tapa in Spain.

**Versions:**
- **Jugosa** (runny center) — Traditional Sevilla style
- **Cuajada** (fully cooked) — Safer, drier
- **Con cebolla** (with onion) — Most common

| Where | Location | Notes |
|-------|----------|-------|
| **Bar Alfalfa** | Centro | Famous tortilla |
| **Bodeguita Romero** | Centro | Classic |
| **Most neighborhood bars** | Everywhere | Daily staple |

### Huevos Rotos
Fried eggs over fried potatoes, runny yolk breaks over everything. Often with jamon or chorizo.

---

## Stews and Heavy Dishes

### Espinacas con Garbanzos
Spinach with chickpeas. Arabic-influenced Sevillian classic.

**Note:** Vegetarian but check — some versions have ham.

| Where | Location |
|-------|----------|
| **El Rinconcillo** | Centro |
| **Bodega Santa Cruz** | Santa Cruz |
| **Casa Roman** | Centro |

### Rabo de Toro
Oxtail stew. Rich, gelatinous, deeply flavored.

**Best in autumn/winter.**

### Cocido
Chickpea stew with meats and vegetables. Winter comfort food.

### Callos
Tripe stew. Not for everyone but traditional.

---

## Seafood Beyond Fried

| Dish | What |
|------|------|
| **Gambas al ajillo** | Prawns in garlic oil |
| **Pulpo a la gallega** | Galician octopus (not local but popular) |
| **Almejas a la marinera** | Clams in white wine |
| **Solomillo de atun** | Tuna loin, often rare |
| **Bacalao (various)** | Salt cod, many preparations |

---

## Street Food and Quick Bites

### Montaditos
Small toasts with various toppings. Chain 100 Montaditos made them famous but traditional ones are better.

### Serranito
THE Sevillian sandwich:
- Grilled pork loin
- Serrano ham
- Green pepper (fried)
- Tomato
- Bread roll

**Essential after a night out or during Feria.**

| Where | Location |
|-------|----------|
| **Bar Europa** | Triana |
| **Pali Pali** | Centro |
| **Most neighborhood bars** | Everywhere |

### Flamenquin
Rolled pork loin wrapped in jamon, breaded and fried. Cordoban but everywhere.

---

## Desserts

### Tocino de Cielo
Sevillian egg yolk caramel custard. Intensely sweet, rich.

### Torrijas
Spanish french toast. Lent/Easter specialty.

### Pestiños
Fried dough with honey. Arabic influence.

### Polvorones and Mantecados
Crumbly shortbread cookies. Christmas specialty, available year-round.

| Where | Location |
|-------|----------|
| **La Campana** | Centro | Famous pastry shop |
| **Horno San Buenaventura** | Centro | Traditional bakery |

---

## Drinks

### Beer
- **Cruzcampo** — Local Sevillian beer, most common
- **Alhambra** — Granadan alternative, popular
- **Mahou** — Madrid beer, also everywhere
- **Order:** "Una cana" for small beer

### Wine
- **Fino** — Dry sherry from Jerez (30 min away)
- **Manzanilla** — Lighter sherry from Sanlucar
- **Tinto** — Red wine, often from Rioja
- **Tinto de verano** — Red wine + lemon soda (summer standard)

### Other
- **Rebujito** — Fino + 7UP (Feria drink)
- **Cerveza con limon** — Beer + lemon soda (Clara)
- **Cafe con hielo** — Iced coffee (espresso + ice glass)
- **Vermut** — Growing trend, pre-meal

---

## Seasonal Specials

| Season | Dishes |
|--------|--------|
| **Spring (Feria)** | Rebujito, pescaito, jamon, everything festive |
| **Summer** | Gazpacho, salmorejo, cold soups, lots of fish |
| **Autumn** | Stews return, mushrooms (setas), game |
| **Winter** | Cocido, rabo de toro, heavy meats |
| **Semana Santa** | Torrijas, bacalao, no meat on certain days |

### local.md

# Local Services — Sevilla

## Banking

### Opening an Account

**For EU Citizens:**
- NIE required (foreigner ID)
- Passport
- Proof of address (utility bill, rental contract)
- Some banks accept hotel confirmation short-term

**For Non-EU:**
- Same as above
- Valid visa/residence permit
- May be harder at some branches

### Major Banks

| Bank | Notes |
|------|-------|
| **Santander** | Largest, good network |
| **BBVA** | Major, good app |
| **CaixaBank** | Regional but large |
| **ING** | Online, no fees |
| **N26/Revolut** | Digital, easy signup, EU only |

### Digital Options
- **N26**: German neobank, free basic account
- **Revolut**: Multi-currency, easy
- **Wise**: Good for transfers

### Recommendation
**N26 or Revolut** for digital nomads/short stays.
**Santander/BBVA** for long-term residents (needed for direct debits).

---

## Phone and Internet

### Mobile Providers

| Provider | Notes | Price |
|----------|-------|-------|
| **Digi** | Cheapest, good coverage | EUR 10/month unlimited |
| **Lycamobile** | Prepaid, cheap | EUR 10-15/month |
| **Pepephone** | Budget, Orange network | EUR 15-20/month |
| **Movistar** | Main carrier, expensive | EUR 30+/month |
| **Vodafone** | Main carrier | EUR 25+/month |
| **Orange** | Main carrier | EUR 25+/month |

### Getting a SIM
- **Prepaid**: Any phone shop, passport required
- **Contract**: NIE required
- **Tourist SIM**: Airport, not great value

### Home Internet

| Provider | Speed | Price |
|----------|-------|-------|
| **Digi** | 1Gbps | EUR 30/month |
| **Movistar** | Various | EUR 40-60/month |
| **Vodafone** | Various | EUR 40-55/month |
| **Orange** | Various | EUR 35-50/month |

**Best value**: Digi (if available in building)
**Most reliable**: Movistar

### Installation
- Takes 1-2 weeks typically
- Technician visit required
- Some buildings pre-wired

---

## Healthcare

### Public System (Seguridad Social)

**Who's Covered:**
- Employees (through work contributions)
- Self-employed (autonomos)
- EU citizens (EHIC card)
- Residents (through registration)

**Quality**: Good, but wait times for specialists

### Getting Care

| Need | Where |
|------|-------|
| Minor issues | Centro de Salud (assigned by address) |
| Pharmacy | Any Farmacia |
| Urgent (not emergency) | Urgencias in Centro de Salud |
| Emergency | Hospital Urgencias |

### Private Healthcare

| Provider | Notes |
|----------|-------|
| **Sanitas** | Major insurer |
| **Adeslas** | Major insurer |
| **Cigna** | International |
| **DKV** | Good coverage |

**Costs**: EUR 40-120/month depending on coverage and age

### Pharmacies (Farmacias)
- Green cross sign
- Can advise on minor issues
- Some medications OTC that require prescription elsewhere
- 24h pharmacies exist (rotating)

### Emergency
- **112**: All emergencies
- **061**: Medical emergency
- **Hospital Virgen del Rocio**: Largest hospital

---

## Government and Bureaucracy

### NIE (Foreigner ID Number)

**What it is**: Tax/ID number for foreigners
**Who needs it**: Anyone working, banking, signing contracts

**How to get it:**
1. Book appointment (Sede Electronica)
2. Go to Oficina de Extranjeria
3. Bring: passport, form EX-15, proof of reason
4. Pay fee (around EUR 12)
5. Receive certificate

**Reality**: Frustrating, prepare for multiple attempts

### Empadronamiento (Registration)

**What**: Registering your address with local government
**Why**: Required for many services, voting, some discounts

**How**:
1. Go to your district Registro Civil
2. Bring: passport/ID, rental contract, utility bill
3. Fill form
4. Receive certificate

### Appointments (Cita Previa)

Most government services require prior appointment:
- **sede.administracion.gob.es**: National services
- **Local websites**: Municipal services
- **Call centers**: Alternative but slow

**Tips**:
- Check early morning (new slots released)
- Try different offices
- Spanish language usually required

---

## Mail and Packages

### Correos (National Post)
- Yellow signs
- Reasonable for national
- Slow for international
- Post office locations throughout city

### Package Delivery
| Carrier | Notes |
|---------|-------|
| **Amazon** | Usually reliable |
| **SEUR** | National carrier |
| **MRW** | Common |
| **GLS** | European |
| **DHL** | International |

### Receiving Packages
- Building porters (porteros) help
- Neighbor delivery common
- Pickup points (Amazon lockers, Correos)
- Some buildings have lockers

---

## Housing Practicalities

### Utilities Setup

| Utility | Main Providers |
|---------|----------------|
| **Electricity** | Iberdrola, Endesa, Naturgy |
| **Gas** | Naturgy, Endesa |
| **Water** | EMASESA (municipal) |

### Changing Name on Bills
- NIE required
- Visit provider office or online
- May need deposit
- Landlord should help with transfer

### Garbage
- Street bins (containers)
- Recycling: yellow (plastic), blue (paper), green (glass)
- Organic: brown (some areas)
- Collection: evening/night usually

### Building Communities
- **Comunidad de vecinos**: Building association
- Monthly fees for common areas
- Meetings for decisions
- President elected among owners

---

## Transportation Cards

### Bus/Metro
- **Tarjeta Multiviaje**: Rechargeable card
- Buy at: metro stations, estancos (tobacco shops)
- Recharge at: metro machines, estancos
- Monthly pass: EUR 40

### Sevici (Bikes)
- Annual: EUR 33
- Register: sevici.es
- App: Sevici for station availability

---

## Shopping

### Supermarkets

| Store | Vibe |
|-------|------|
| **Mercadona** | Best value, everywhere |
| **Carrefour** | Large selection |
| **Dia** | Cheapest basics |
| **Lidl** | Good deals, limited selection |
| **El Corte Ingles** | Upscale, expensive |

### Markets
- **Mercado de Triana**: Fresh food, tapas
- **Mercado de Feria**: Local
- **Mercado del Arenal**: Tourist-local mix

### Opening Hours
- **Supermarkets**: 09:00-21:30 (most)
- **Small shops**: 10:00-14:00, 17:00-20:30
- **Sundays**: Most closed except Mercadona/Carrefour

---

## Services

### Laundry
- **Launderettes**: Rare, exist in some areas
- **Dry cleaners (Tintorerias)**: Throughout city
- **Home machines**: Standard in apartments

### Hair/Beauty
- **Peluquerias**: Everywhere
- Prices: EUR 15-30 for basic cut
- Walk-in usually possible

### Gyms

| Type | Price |
|------|-------|
| **Basic chains** | EUR 25-35/month |
| **Mid-range** | EUR 40-60/month |
| **Premium** | EUR 80+/month |
| **Municipal pools** | EUR 30-50/month |

Popular: Altafit, McFit, O2 Centro Wellness

---

## Language

### Learning Spanish

| Option | Notes |
|--------|-------|
| **CLIC** | Private school, good reputation |
| **Universidad de Sevilla** | Official courses |
| **Instituto Cervantes** | Official exams |
| **Private tutors** | EUR 15-30/hour |
| **Language exchanges** | Free, bars, apps |

### Sevillano Accent
- S's disappear ("Sevilla" sounds like "Seviya")
- Fast pace
- Distinctive vocabulary
- Don't worry if you don't understand initially

---

## Expat Resources

### Online Communities
- **Facebook groups**: "Expats in Seville", "Americans in Seville"
- **Internations**: Events, networking
- **Meetup**: Various groups

### English Services
- **English-speaking doctors**: Private clinics
- **International schools**: For families
- **Expat accountants**: For tax help

### Consulates
- **US**: Madrid (handles Seville)
- **UK**: Madrid/Malaga
- **Germany**: Seville office
- **France**: Seville office

---

## Tips for New Residents

### First Month
1. Get NIE (start process immediately)
2. Get empadronamiento
3. Get SIM card
4. Open bank account
5. Learn neighborhood
6. Find your supermarket
7. Locate pharmacy and health center

### First Year
1. Build routine
2. Learn Spanish (seriously)
3. Make local friends
4. Understand fiestas calendar
5. Survive first summer
6. File taxes correctly

### neighborhoods-centro.md

# Centro, Santa Cruz, Arenal & Alameda — Sevilla

The historic core of Sevilla, each with distinct character.

---

## 1. Santa Cruz (Barrio de Santa Cruz)

### The Vibe
Postcard Sevilla. Former Jewish quarter. White walls, flower pots, narrow labyrinthine streets, hidden plazas. Tourist-heavy but genuinely beautiful.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 700-900 |
| 1BR | EUR 900-1,200 |
| 2BR | EUR 1,200-1,600 |

### Who Lives Here
- Short-term visitors (Airbnb heavy)
- Wealthy retirees
- Some long-term expats
- Very few young professionals (too expensive)

### Pros
- Most beautiful neighborhood
- Walking distance to everything
- Safe, quiet at night
- Historic atmosphere

### Cons
- Expensive
- Tourist crowds 10:00-22:00
- Few real neighbors (lots of Airbnb)
- Limited grocery options
- No local nightlife

### Transit
- No metro nearby
- Bus C5, C4
- Everything walkable

### Best For
- Short visits (1-2 weeks)
- Those who prioritize beauty over authenticity
- Romance seekers
- Anyone willing to pay premium

### Skip For
- Budget travelers
- Those wanting "real" Sevilla
- Nightlife seekers
- Long-term residents (boring after 1 month)

---

## 2. Centro (Casco Antiguo)

### The Vibe
The commercial and civic heart. Mix of shops, offices, restaurants, and residential. Where Sevillanos actually go to do things.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 600-800 |
| 1BR | EUR 750-1,000 |
| 2BR | EUR 1,000-1,400 |

### Sub-Areas

**Calle Sierpes Zone:**
- Main shopping street
- Pedestrian, busy
- Tourist-facing

**Alfalfa:**
- Plaza with bars
- Young local crowd
- Good tapas scene

**Plaza Nueva / Ayuntamiento:**
- Government buildings
- Banks, offices
- Less residential

**Encarnacion (near Setas):**
- Hip, improving
- Local feel with tourists
- Near Metropol Parasol

### Who Lives Here
- Mix of everything
- Young professionals
- Students
- Some families

### Pros
- Central to everything
- Mix of tourist and local
- Good tapas bars
- Transit connections

### Cons
- Can be noisy
- Parking impossible
- Some tourist trap restaurants
- Buildings vary in quality

### Transit
- Tram through center
- Buses everywhere
- Metro at Puerta Jerez (edge)

### Best For
- First-time visitors wanting access
- People who want variety
- Those working in Centro

---

## 3. Arenal

### The Vibe
Between Centro and river. Historic (bullfighting area), now mostly hotels and restaurants. Gateway to Triana bridge.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 600-750 |
| 1BR | EUR 750-950 |
| 2BR | EUR 950-1,300 |

### Key Landmarks
- Plaza de Toros (bullring)
- Torre del Oro
- Guadalquivir riverside

### Who Lives Here
- Mix of locals and tourists
- Hotel workers
- Some long-term residents

### Pros
- Beautiful riverside walks
- Close to Triana
- Historic feel
- Good restaurant options

### Cons
- Tourist-heavy
- Can be noisy (events at bullring)
- Less authentic than Triana

### Best For
- Riverside lovers
- Those wanting Centro proximity
- Bullfighting enthusiasts (if that's a thing)

---

## 4. Alameda de Hercules

### The Vibe
Sevilla's hippest neighborhood. Large rectangular plaza with Roman columns, surrounded by bars, restaurants, cultural spaces. LGBTQ+ friendly, alternative, creative.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 550-750 |
| 1BR | EUR 700-950 |
| 2BR | EUR 950-1,300 |

### Character
- Progressive, diverse
- Nightlife center
- Outdoor lifestyle (terrace culture)
- Mix of bohemian and gentrified
- Some edge remaining

### Who Lives Here
- Young professionals
- Artists, creatives
- LGBTQ+ community
- International workers
- Some students

### Nightlife
- Bars open til 03:00+
- Clubs nearby
- Outdoor drinking common
- LGBTQ+ venues concentrated here
- Weekend crowds

### Pros
- Best nightlife in Sevilla
- Diverse, welcoming
- Good value for central location
- Character and energy
- Near Feria (markets, local shops)

### Cons
- Noisy (especially weekends)
- Some drug presence (minor)
- Gentrifying fast
- Can feel gritty to some

### Transit
- Bus connections good
- No metro
- Walkable to Centro (10 min)

### Best For
- Young professionals
- Nightlife lovers
- LGBTQ+ community
- Creative types
- Those wanting "real" city feel

### Skip For
- Families with kids
- Early sleepers
- Those wanting quiet
- Conservative visitors

---

## 5. Feria

### The Vibe
Extension of Alameda, more local. Traditional Sevillian neighborhood with markets, local shops, older residents. Less gentrified than Alameda.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 450-600 |
| 1BR | EUR 550-750 |
| 2BR | EUR 700-1,000 |

### Key Features
- Calle Feria (Thursday flea market)
- Local shops
- Traditional bars (free tapas!)
- Real neighborhood feel

### Who Lives Here
- Long-time Sevillanos
- Students
- Budget-conscious expats
- Artists priced out of Alameda

### Pros
- Authentic
- Cheap
- Great free tapas bars
- Local markets
- Character

### Cons
- Less polished
- Some rough edges
- Tourist infrastructure minimal
- Buildings older

### Best For
- Budget seekers
- Those wanting authenticity
- Spanish speakers
- Long-term residents

---

## Comparison Table

| Factor | Santa Cruz | Centro | Arenal | Alameda | Feria |
|--------|------------|--------|--------|---------|-------|
| **Beauty** | ★★★★★ | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ |
| **Authenticity** | ★★☆☆☆ | ★★★☆☆ | ★★★☆☆ | ★★★★☆ | ★★★★★ |
| **Nightlife** | ★☆☆☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★★★★ | ★★★☆☆ |
| **Value** | ★★☆☆☆ | ★★★☆☆ | ★★★☆☆ | ★★★★☆ | ★★★★★ |
| **Safety** | ★★★★★ | ★★★★★ | ★★★★★ | ★★★★☆ | ★★★★☆ |
| **For Tourists** | ★★★★★ | ★★★★★ | ★★★★☆ | ★★★☆☆ | ★★☆☆☆ |
| **For Living** | ★★☆☆☆ | ★★★★☆ | ★★★☆☆ | ★★★★★ | ★★★★☆ |

---

## Best Bars/Restaurants by Area

### Santa Cruz
- Bar Las Teresas (traditional)
- Bodega Santa Cruz (tourist-ok tapas)
- El Modesto (seafood)

### Centro
- El Rinconcillo (oldest bar in Sevilla)
- Bodeguita Romero (tortilla)
- Casa Morales (sherry, jamon)
- Bar Alfalfa (local scene)

### Arenal
- La Primera del Puente (fish, views)
- Various riverside terraces

### Alameda
- Eslava (modern tapas, famous)
- El Buzo (cocktails)
- Countless terrace bars on the plaza
- Late-night everything

### Feria
- Free tapas bars (El Tremendo, others)
- Calle Feria for authentic scene

### neighborhoods-choosing.md

# Choosing a Neighborhood — Sevilla

## Quick Decision Tree

```
┌─ Visiting short-term (1-2 weeks)?
│  └─ Yes → Santa Cruz, Centro, or Triana
│  └─ No (moving/long-term) ↓
│
├─ Priority is budget?
│  └─ Yes → Macarena or outer Nervion
│  └─ No ↓
│
├─ Priority is authenticity?
│  └─ Yes → Triana or Alameda
│  └─ No ↓
│
├─ Priority is nightlife?
│  └─ Yes → Alameda
│  └─ No ↓
│
├─ Priority is family/safety?
│  └─ Yes → Nervion or Los Remedios
│  └─ No ↓
│
├─ Priority is beauty/charm?
│  └─ Yes → Santa Cruz or Triana
│  └─ No ↓
│
└─ Default → Centro (balance of everything)
```

---

## By Profile

### Tourist (Short Stay)

| Priority | Best Choice |
|----------|-------------|
| Romance/beauty | Santa Cruz |
| Authentic tapas | Triana |
| Balance | Centro |
| Budget | Macarena |
| Nightlife access | Alameda |

### Young Professional

| Priority | Best Choice |
|----------|-------------|
| Social/nightlife | Alameda |
| Food scene | Triana |
| Central/convenient | Centro |
| Budget | Macarena, Feria |
| Modern amenities | Nervion |

### Family

| Priority | Best Choice |
|----------|-------------|
| Safety + schools | Nervion |
| Quieter | Los Remedios |
| Traditional feel | Triana |
| Budget | Macarena (careful block) |

### Student

| Priority | Best Choice |
|----------|-------------|
| Cheapest | Macarena |
| Near university | Macarena, San Bernardo |
| Social | Alameda |
| Balance | Feria |

### Remote Worker

| Priority | Best Choice |
|----------|-------------|
| Cafes + coworking | Alameda |
| Charming | Triana |
| Central | Centro |
| Budget | Feria, Macarena |

### Digital Nomad

| Priority | Best Choice |
|----------|-------------|
| Social + networking | Alameda |
| Authentic + food | Triana |
| Short-term pretty | Santa Cruz |
| Value | Feria |

### Retiree

| Priority | Best Choice |
|----------|-------------|
| Beautiful + quiet | Santa Cruz |
| Community | Triana |
| Practical | Nervion |
| Safe + calm | Los Remedios |

---

## Comparison Table

| Neighborhood | Rent 1BR | Safety | Character | Nightlife | Transit | Food |
|--------------|----------|--------|-----------|-----------|---------|------|
| Santa Cruz | EUR 900-1,200 | ★★★★★ | Historic | ★☆☆☆☆ | Bus | Tourist |
| Centro | EUR 750-1,000 | ★★★★★ | Mixed | ★★★☆☆ | Tram/Bus | Mixed |
| Alameda | EUR 700-950 | ★★★★☆ | Hip | ★★★★★ | Bus | Great |
| Triana | EUR 650-900 | ★★★★★ | Authentic | ★★★☆☆ | Bus | Best |
| Feria | EUR 550-750 | ★★★★☆ | Local | ★★★☆☆ | Bus | Authentic |
| Macarena | EUR 500-700 | ★★★☆☆ | Working | ★★☆☆☆ | Metro | Free tapas |
| Nervion | EUR 550-800 | ★★★★★ | Modern | ★☆☆☆☆ | Metro | Chain |
| Los Remedios | EUR 650-850 | ★★★★★ | Residential | ★☆☆☆☆ | Bus | Local |
| San Bernardo | EUR 500-750 | ★★★★☆ | Practical | ★☆☆☆☆ | Metro/Train | Basic |

---

## Trade-offs

### Beauty vs Budget
- **Beautiful + expensive**: Santa Cruz
- **Beautiful + reasonable**: Triana
- **Cheap + ugly**: Macarena
- **Balance**: Alameda, Centro

### Central vs Quiet
- **Central + lively**: Centro, Alameda
- **Central + quiet**: Santa Cruz
- **Quiet + far**: Los Remedios, Nervion
- **Balance**: Triana

### Tourist vs Local
- **Full tourist**: Santa Cruz
- **Tourist-local mix**: Centro
- **Local with some tourists**: Triana
- **Pure local**: Macarena, Nervion, Los Remedios

---

## Common Mistakes

### Tourist Mistakes
1. **Booking Santa Cruz for 2+ weeks** — Gets boring, overpriced
2. **Staying in Nervion** — No reason unless specific purpose
3. **Ignoring Triana** — Many skip it, they're wrong

### Resident Mistakes
1. **Macarena without visiting first** — Some blocks rough
2. **Santa Cruz long-term** — Beautiful but soulless
3. **Far from work** — Traffic and heat make commutes painful

### Budget Mistakes
1. **Cheapest available** — Usually a reason it's cheap
2. **No AC in summer** — False economy
3. **Ground floor Centro** — Noise issues

---

## Questions to Ask Yourself

### Before Deciding
1. How long am I staying?
2. Do I need to work from here?
3. Do I speak Spanish?
4. What's my actual budget?
5. Do I have kids?
6. Do I want nightlife?
7. Do I need car/parking?

### Visiting an Apartment
1. Does AC work? (Check in summer)
2. What floor? (Ground = noise)
3. Neighbors above/below?
4. Closest supermarket?
5. Can I see it at night?

---

## Month-by-Month Considerations

### Summer (Jun-Sep)
- **AC is non-negotiable**
- Avoid top floors (heat rises)
- Cross-ventilation important
- River proximity nice for walks

### Winter (Nov-Feb)
- Heating less critical (mild)
- Natural light valuable
- Any neighborhood works

### Semana Santa / Feria
- **Santa Cruz**: Crowded, loud, expensive
- **Centro**: Same
- **Los Remedios**: Chaos during Feria
- **Triana**: Active but manageable
- **Macarena**: Business as usual

---

## Final Recommendations

### If I Had to Choose One...

**For tourists:** Triana
- Authentic, beautiful, great food, safe
- Walking distance to monuments
- Not overpriced

**For expats/residents:** Alameda
- Young, social, good value
- Central but not touristy
- Nightlife and cafes
- Coworking friendly

**For families:** Nervion
- Safe, schools, practical
- Not exciting but reliable
- Modern amenities

**For students:** Macarena (near metro)
- Cheapest central option
- Metro access
- University proximity
- Free tapas tradition

**For romantics:** Santa Cruz
- If money no object
- Short-term only
- Pure beauty

### neighborhoods-index.md

# Neighborhoods Quick Comparison — Sevilla

## Overview Map

```
          [MACARENA]
              |
[TRIANA] -- [CENTRO] -- [NERVION]
              |
         [SANTA CRUZ]
              |
        [LOS REMEDIOS]
```

## Quick Comparison

| Barrio | Vibe | Rent 1BR | Safety | Walkability | Best For |
|--------|------|----------|--------|-------------|----------|
| Santa Cruz | Postcard Sevilla, tourist-heavy | EUR 800-1,100 | ★★★★★ | ★★★★★ | Short visits, Airbnb |
| Centro/Arenal | Heart of city, mixed use | EUR 700-1,000 | ★★★★☆ | ★★★★★ | Young professionals |
| Alameda | Hip, nightlife, LGBTQ+ friendly | EUR 650-900 | ★★★★☆ | ★★★★★ | Creatives, remote workers |
| Triana | Authentic, flamenco roots | EUR 600-900 | ★★★★★ | ★★★★★ | Locals vibe, foodies |
| Macarena | Working class, universities | EUR 450-650 | ★★★☆☆ | ★★★★☆ | Students, budget |
| Nervion | Modern, commercial | EUR 550-800 | ★★★★★ | ★★★★☆ | Families, shopping |
| Los Remedios | Residential, Feria grounds | EUR 600-850 | ★★★★★ | ★★★☆☆ | Families, calm |
| San Bernardo | Near station, practical | EUR 500-750 | ★★★★☆ | ★★★★☆ | Commuters, value |

## Detailed Guides

- `neighborhoods-centro.md` — Centro, Santa Cruz, Arenal, Alameda
- `neighborhoods-triana.md` — Triana (across the river)
- `neighborhoods-macarena.md` — Macarena, San Luis, Feria
- `neighborhoods-modern.md` — Nervion, Los Remedios, San Bernardo
- `neighborhoods-choosing.md` — Decision guide by profile

## Tourist vs Living

| Tourist Stay | Living Long-term |
|--------------|------------------|
| Santa Cruz ★★★★★ | Triana ★★★★★ |
| Centro ★★★★☆ | Alameda ★★★★★ |
| Triana ★★★★☆ | Centro ★★★★☆ |
| Skip: Nervion | Nervion ★★★★☆ |
| Skip: Macarena | Macarena ★★★☆☆ (budget) |

## Transport Connectivity

| Barrio | Metro | Bus | Bike | Walk to Centro |
|--------|-------|-----|------|----------------|
| Santa Cruz | ❌ | ★★★★★ | ★★★★☆ | 5 min |
| Centro | ❌ | ★★★★★ | ★★★★★ | 0 min |
| Alameda | ❌ | ★★★★★ | ★★★★★ | 10 min |
| Triana | ❌ | ★★★★★ | ★★★★★ | 10 min (bridge) |
| Macarena | L1 | ★★★★☆ | ★★★★☆ | 15 min |
| Nervion | L1 | ★★★★★ | ★★★☆☆ | 20 min |
| Los Remedios | ❌ | ★★★★☆ | ★★★☆☆ | 15 min |

**Note:** Sevilla Metro has only Line 1. Most transport is bus + bike.

### neighborhoods-macarena.md

# La Macarena — Sevilla

> Working-class, multicultural, affordable. The "real" Sevilla that tourists rarely see.

---

## Overview

North of Centro, beyond the old walls. Historically working-class, now home to immigrants and students. Less polished but genuinely Sevillano.

### The Vibe
Local, diverse, practical. No pretense. Where people live, work, shop for less. Increasingly multicultural.

---

## Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 400-550 |
| 1BR | EUR 500-700 |
| 2BR | EUR 650-900 |

**Cheapest central option** in Sevilla proper.

---

## Sub-Areas

### Near Basilica de la Macarena
- Historic walls
- Tourist landmark (the basilica)
- Mix of old and new
- Better maintained

### San Luis
- Main artery
- Commercial activity
- Some rougher blocks
- Improving

### Feria (Northern Part)
- Borders Alameda
- More gentrified
- Better bars
- Higher prices

### Northern Macarena
- University proximity
- Student housing
- Budget options
- Less character

### Hospital Area
- Near main hospital
- Practical
- Less residential feel

---

## Who Lives Here

- Working-class Sevillano families
- Immigrants (Latin American, African, Chinese)
- Students (budget)
- Young professionals on tight budgets
- Some bohemian types

---

## The Basilica

**Basilica de la Macarena** houses the Virgen de la Esperanza Macarena, one of Sevilla's most venerated images.

- Visited by locals constantly
- Emotional, not just tourist site
- Museum attached
- Most important during Semana Santa

The Macarena procession during Semana Santa is one of the most famous and emotional.

---

## Daily Life

### Grocery
- Multiple Mercadonas
- Dia, Lidl
- Chinese shops (cheap)
- Traditional market

### Services
- Banks
- Pharmacies
- Hospital nearby
- Public health center

### Shopping
- Calle San Luis (local shops)
- Chinese bazaars
- No fancy boutiques
- Practical over pretty

---

## Food Scene

### Free Tapas Zone
Macarena is one of the last places with genuine free tapas:
- Order a cana (EUR 1.50-2)
- Get a tapa automatically
- No menu, just what they have

### Key Bars

| Bar | Notes |
|-----|-------|
| **Bar El Tremendo** | Free tapas legend |
| **La Cata Ciega** | Wine focused |
| **Various on San Luis** | Mix of quality |

### Restaurants
- More kebab/international than traditional
- Some good spots exist
- Less foodie destination than Triana

---

## Pros

- ✅ Cheapest rents in central Sevilla
- ✅ Authentic, no tourists
- ✅ Multicultural (good for some)
- ✅ Metro Line 1 access
- ✅ Near university
- ✅ Free tapas bars
- ✅ Real neighborhood life

---

## Cons

- ❌ Some blocks feel rough
- ❌ Less pretty than Centro/Triana
- ❌ Safety varies by block
- ❌ Fewer international options
- ❌ Some areas feel neglected
- ❌ Not for tourists seeking beauty
- ❌ Nightlife limited

---

## Transit

- **Metro**: Line 1 (Alameda, Ronda)
- **Bus**: Many lines
- **Walk**: 15 min to Centro
- **Bike**: Flat, easy

**Metro advantage**: Only central area with metro access.

---

## Safety

| Area | Day | Night |
|------|-----|-------|
| Near Basilica | ★★★★★ | ★★★★☆ |
| San Luis | ★★★★☆ | ★★★☆☆ |
| Northern parts | ★★★☆☆ | ★★★☆☆ |

**Reality**: It's working-class, not dangerous. But some blocks require more awareness than Santa Cruz. Petty crime exists. Don't be naive, don't be paranoid.

### Specific Notes
- Avoid empty streets late at night
- Main streets fine
- Drug dealing visible in some corners
- Not violent, mostly petty

---

## For Students

### Why Students Live Here
- Cheapest rooms (EUR 250-350)
- Near university campus
- Metro to other areas
- Practical living

### Student Areas
- Near Ronda de Capuchinos
- Hospital area
- Northern Macarena

### Nightlife
- Not here — go to Alameda (10 min)
- Local bars exist but limited

---

## For Long-Term

### Why Choose Macarena
- Budget constraints
- Don't need prettiness
- Value authenticity
- Near university/hospital work
- Want Metro access

### Why Avoid
- You want tourists areas
- Safety concerns (even if manageable)
- You don't speak Spanish
- You prioritize aesthetics

---

## Comparison

| Factor | Macarena | Triana | Centro |
|--------|----------|--------|--------|
| **Rent** | EUR 500-700 | EUR 650-900 | EUR 750-1,000 |
| **Safety** | ★★★☆☆ | ★★★★★ | ★★★★★ |
| **Character** | Working-class | Traditional | Tourist-mixed |
| **Food** | Free tapas | Best tapas | Tourist traps |
| **Transit** | Metro ✅ | None | Tram/Bus |
| **Tourists** | None | Few | Many |

---

## Hidden Gems

| Place | What |
|-------|------|
| **Basilica de la Macarena** | Beyond tourist — emotional for locals |
| **Old city walls** | Walk along ancient murallas |
| **Free tapas bars** | Disappearing tradition, still here |
| **Sunday morning market** | Calle Feria area |
| **La Alameda (border)** | 10 min walk to nightlife |

---

## Summary

Macarena is for people who prioritize budget and authenticity over aesthetics and safety perception. It's "real" Sevilla in ways that Centro isn't — but that reality includes some rough edges.

**Ideal for:**
- Students
- Budget-conscious long-term
- Those comfortable with grittier areas
- Spanish speakers

**Not ideal for:**
- Tourists
- Families
- Those wanting polish
- Non-Spanish speakers

### neighborhoods-modern.md

# Nervion, Los Remedios & San Bernardo — Sevilla

> Modern, safe, convenient — but less character than historic center.

---

## 1. Nervion

### Overview
Sevilla's commercial and business district. Shopping centers, offices, football stadium. Modern, practical, safe.

### The Vibe
Suburban-urban. Families, professionals, comfort over charm. Where Sevillanos go to shop, not where tourists go to explore.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 450-600 |
| 1BR | EUR 550-800 |
| 2BR | EUR 800-1,100 |

### Key Landmarks
- **Estadio Ramon Sanchez-Pizjuan** (Sevilla FC)
- **Nervion Plaza** (shopping mall)
- **El Corte Ingles** (major department store)
- **Metro Line 1 stations**

### Who Lives Here
- Families with children
- Young professionals
- Office workers
- Local middle class

### Pros
- ✅ Very safe
- ✅ Modern amenities
- ✅ Metro access (Line 1)
- ✅ Shopping convenient
- ✅ Parking easier
- ✅ Good schools nearby
- ✅ Less tourist density
- ✅ Reasonable rents

### Cons
- ❌ No historic character
- ❌ Feels generic
- ❌ Not walkable to monuments
- ❌ Boring for visitors
- ❌ Chain restaurants dominate
- ❌ Football match day chaos

### Transit
- Metro Line 1 (Nervion, Gran Plaza)
- Buses extensive
- 20-25 min walk to Centro
- Good car access

### Best For
- Families
- Long-term expats wanting comfort
- Those working in business district
- Football fans (Sevilla FC)

---

## 2. Los Remedios

### Overview
Residential neighborhood west of Triana. Home to Feria de Abril fairgrounds. Safe, quiet, family-oriented.

### The Vibe
Comfortable suburban feel within the city. Wide streets, apartment blocks, local shops. Where middle-class Sevillanos raise families.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 500-650 |
| 1BR | EUR 650-850 |
| 2BR | EUR 850-1,100 |

### Key Features
- **Feria fairgrounds** (empty 50 weeks/year, chaos during Feria)
- **Parque de los Principes** (park)
- **Wide avenues**
- **Local shops, not tourist businesses**

### Who Lives Here
- Established Sevillano families
- Middle-class professionals
- Some retirees
- Few tourists/expats

### Pros
- ✅ Very safe
- ✅ Family-friendly
- ✅ Good schools
- ✅ Quiet
- ✅ Parks nearby
- ✅ Real neighborhood feel
- ✅ Walking distance to Triana

### Cons
- ❌ Boring for young people
- ❌ No nightlife
- ❌ No tourist attractions
- ❌ No metro
- ❌ Feels suburban
- ❌ Feria week = chaos

### Transit
- Bus (several lines)
- No metro
- 15 min walk to Triana, 25 to Centro
- Parking available

### Feria Impact
During Feria de Abril, Los Remedios transforms:
- Fairgrounds active
- Crowds everywhere
- Noise until late
- Amazing if participating
- Terrible if just living there

### Best For
- Families with children
- Those wanting quiet
- Long-term residents
- People who hate Centro crowds

---

## 3. San Bernardo

### Overview
Working-class neighborhood between Centro and train station. Practical, transit-oriented, improving.

### The Vibe
Utilitarian. Near train station, some university presence. Mix of old Sevilla and new development.

### Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 400-550 |
| 1BR | EUR 500-750 |
| 2BR | EUR 700-1,000 |

### Key Features
- **Santa Justa train station** nearby
- **Metro Line 1**
- **University of Sevilla** proximity
- **Improving infrastructure**

### Who Lives Here
- Students
- Transit workers
- Some families
- Budget seekers

### Pros
- ✅ Very well connected
- ✅ Metro + train station
- ✅ Affordable
- ✅ Near university
- ✅ Improving rapidly
- ✅ Walk to Centro (20 min)

### Cons
- ❌ Not pretty
- ❌ Some industrial feel
- ❌ Less character
- ❌ Not a destination
- ❌ Variable block quality

### Transit
- Metro Line 1 (San Bernardo)
- Santa Justa train station
- Multiple bus lines
- Best-connected neighborhood for travel

### Best For
- Frequent travelers
- Students
- Budget seekers
- Those working at university

---

## Comparison

| Factor | Nervion | Los Remedios | San Bernardo |
|--------|---------|--------------|--------------|
| **Rent (1BR)** | EUR 550-800 | EUR 650-850 | EUR 500-750 |
| **Character** | Modern/commercial | Residential | Practical |
| **Safety** | ★★★★★ | ★★★★★ | ★★★★☆ |
| **Transit** | Metro | Bus only | Metro + train |
| **Nightlife** | None | None | None |
| **For families** | ★★★★★ | ★★★★★ | ★★★☆☆ |
| **For tourists** | ★☆☆☆☆ | ★☆☆☆☆ | ★☆☆☆☆ |

---

## For Tourists

**Skip all three** unless you have specific business:
- Football match at Nervion
- Need train station proximity
- Shopping at Nervion Plaza

Stay in Centro, Santa Cruz, or Triana instead.

---

## For Residents

### Choose Nervion If:
- You want modern amenities
- Family with kids
- Work in business district
- Value safety and convenience
- Don't care about "charming streets"

### Choose Los Remedios If:
- Family-focused
- Want quiet
- Plan to participate in Feria (you're THERE)
- Walking distance to Triana appeals
- Established, safe neighborhood

### Choose San Bernardo If:
- Budget is priority
- Travel frequently (train station)
- Student
- Value transit over aesthetics
- Transitional stay

---

## Football Note

### Nervion and Sevilla FC
- Estadio Ramon Sanchez-Pizjuan is HERE
- Match days (usually Sunday) = traffic chaos
- Great if you're a fan
- Annoying if you're not
- Season: Aug-May

### Getting Tickets
- sevilla.com official
- Resale for big matches
- La Liga matches usually available
- Derbies (vs Betis) sell out fast

---

## Summary

These neighborhoods are for LIVING, not VISITING. No tourist would choose them, but residents value them for:
- Safety
- Practical amenities
- Reasonable prices
- Real neighborhood life
- Distance from tourist chaos

They're modern Sevilla — functional, safe, but lacking the romance of the historic center.

### neighborhoods-triana.md

# Triana — Sevilla

> Triana is Sevilla's soul. If Centro is the postcard, Triana is the heartbeat.

---

## Overview

Across the Guadalquivir river from Centro. Historically working-class, home of flamenco, ceramics, and sailors. Now gentrifying but retains authentic character.

### The Vibe
Real Sevillano life. Neighbors know each other. Traditional bars. Ceramic shops. Flamenco roots. Best tapas in the city.

---

## Rent (Monthly)

| Type | Range |
|------|-------|
| Studio | EUR 500-700 |
| 1BR | EUR 650-900 |
| 2BR | EUR 900-1,200 |

**Value proposition:** Same quality of life as Centro, 20-30% cheaper, more authentic.

---

## Sub-Areas

### Calle Betis (Riverfront)
- Beautiful views of Torre del Oro
- Terrace restaurants
- Tourist-facing
- More expensive
- Great for drinks, not living

### Calle Pureza / San Jacinto
- Main streets through Triana
- Local shops, banks, pharmacies
- Mix of tourist and local
- Heart of daily life

### Calle Alfareria
- Ceramic workshops
- Traditional artisans
- Quieter, residential
- Historic feel

### Plaza del Altozano
- Entry point from bridge
- Active, sometimes crowded
- Good bars nearby

### Interior Triana
- Quieter residential streets
- Best value
- Fewer tourists
- Real neighborhood

---

## Who Lives Here

- Multi-generational Sevillano families
- Young professionals seeking authenticity
- Artists and flamenco people
- Some expats who "discovered" it
- Fewer students than Macarena

---

## Flamenco Connection

Triana is flamenco's spiritual home:
- Many famous artists born here
- Traditional peñas (flamenco clubs)
- Bars with spontaneous cante
- Annual flamenco events

**Key venues:**
- Casa Anselma (legendary, no cameras)
- Lola de los Reyes
- Centro Ceramica Triana (history)

---

## Ceramics

Triana's traditional craft. Azulejos (tiles) you see everywhere in Sevilla? Made here.

**Where to see/buy:**
- Calle Alfareria workshops
- Ceramica Santa Ana (since 1870)
- Centro Ceramica Triana (museum)
- Many small shops

---

## Mercado de Triana

Located under the bridge plaza. Modern market with:
- Fresh produce
- Fish
- Prepared food stalls
- Tapas bars inside
- Best visited morning

---

## Tapas Scene

Triana has Sevilla's best tapas. Period.

### Essential Bars

| Bar | Known For | Vibe |
|-----|-----------|------|
| **Casa Cuesta** | Classic, all-around | Traditional |
| **Bar Santa Ana** | Tortilla, fish | Local crowd |
| **La Primera del Puente** | Fish, views | Tourist-ok |
| **Kiosco de las Flores** | Fritura | Riverside |
| **Sol y Sombra** | Historic, cheap | Old school |
| **Las Golondrinas** | Variety | Classic |

### Free Tapas Survival
Some bars still give free tapa with drink:
- Order cana
- Get small tapa
- Move to next bar
- Repeat

---

## Daily Life

### Grocery
- Mercadona (Calle Pages del Corro)
- Mercado de Triana
- Small local shops

### Services
- Banks on San Jacinto
- Pharmacies throughout
- Post office
- Centro de salud (health center)

### Culture
- Churches (Capilla de los Marineros)
- Ceramics museum
- Traditional festivals

---

## Pros

- ✅ Most authentic Sevillano experience
- ✅ Best tapas scene
- ✅ Real community (neighbors talk)
- ✅ Good value
- ✅ Safe, day and night
- ✅ Flamenco heritage
- ✅ Beautiful (ceramics, river, streets)
- ✅ Walkable to Centro (10 min)

---

## Cons

- ❌ Fewer international options
- ❌ Gentrifying (prices rising)
- ❌ No metro
- ❌ Parking difficult
- ❌ Can feel insular if you don't speak Spanish
- ❌ Nightlife limited (Alameda better)

---

## Transit

- **Bus**: Lines 5, 6, 43 cross bridge
- **Metro**: None (closest is Plaza de Cuba, edge)
- **Bike**: Great riverside paths
- **Walk**: 10 min to Centro
- **Tram**: None

---

## Safety

| Time | Rating |
|------|--------|
| Day | ★★★★★ |
| Night | ★★★★★ |

Very safe. Working-class doesn't mean dangerous. Neighbors watch out for each other.

---

## For Tourists

### Why Stay in Triana
- Authentic experience
- Better food
- Slightly cheaper hotels
- Evening walk across bridge is magical
- Less crowded than Santa Cruz

### Why Not
- Slightly farther from monuments
- Fewer hotels
- Need to cross bridge daily

### Best Lodging
- Boutique hotels along river
- Airbnb in interior (not riverfront)
- Hotel Triana (good value)

---

## For Residents

### Why Live in Triana
- Best quality of life in Sevilla
- Real community
- Excellent food options daily
- River lifestyle
- Manageable rent (still)

### Why Not
- If you need metro
- If you don't speak Spanish (harder to integrate)
- If you prefer modern over traditional

---

## Triana Calendar

| Event | When | What |
|-------|------|------|
| **Velada de Santa Ana** | Late July | Local fiesta, fireworks |
| **Semana Santa** | Easter | Processions from Triana churches |
| **Feria** | April | Many Triana casetas |
| **Corpus Christi** | June | Triana church participation |

---

## The Bridge

**Puente de Isabel II (Puente de Triana)**
- Iconic iron bridge
- Beautiful at sunset
- Walk from Centro takes 5 min
- Photo opportunity

**Puente de San Telmo**
- Newer, further south
- Less scenic
- Practical alternative

---

## Hidden Gems

| Place | What |
|-------|------|
| **Capilla de los Marineros** | Sailors' chapel, Esperanza de Triana |
| **Callejon de la Inquisicion** | Narrow historic alley |
| **Ceramica Santa Ana** | Working ceramic factory |
| **Casa Anselma** | Midnight+ flamenco (no cameras!) |
| **Riverside path south** | Walking/cycling, fewer tourists |

---

## Summary

If you want tourist-postcard Sevilla, stay in Santa Cruz.
If you want to understand what makes Sevilla special, live in Triana.

**Ideal for:**
- Long-term residents
- Foodies
- Flamenco lovers
- Those who value authenticity over convenience
- Anyone learning Spanish

**Not ideal for:**
- First-time tourists with limited time
- Those needing metro access
- Non-Spanish speakers (short term ok, long term challenging)

### resident.md

# Moving and Settling — Sevilla

## Before You Arrive

### Documents to Prepare
- Passport (valid 6+ months)
- Visa (if non-EU)
- Birth certificate (apostilled for some processes)
- Education certificates (apostilled if working)
- Marriage certificate (if applicable)
- Bank statements
- Employment contract or proof of income

### Visa Categories (Non-EU)

| Visa | For | Duration |
|------|-----|----------|
| **Work visa** | Employed by Spanish company | 1-2 years, renewable |
| **Digital nomad** | Remote workers | 1 year, renewable |
| **Student** | Studying | Duration of studies |
| **Non-lucrative** | Retirees, wealthy | 1 year, renewable |
| **Golden visa** | EUR 500K+ property | 2 years |

### EU Citizens
- No visa needed
- Must register after 3 months
- NIE required for work/banking

---

## First Weeks

### Priority Order

**Week 1:**
1. Find temporary accommodation (Airbnb/hotel)
2. Get SIM card (Digi cheapest)
3. Learn neighborhood basics
4. Open bank account (N26/Revolut easiest)

**Week 2:**
5. Start apartment search
6. Get empadronamiento (if possible with temp address)
7. NIE appointment (book immediately — can take weeks)

**Week 3-4:**
8. Sign lease
9. Empadronamiento with real address
10. Set up utilities (or transfer from landlord)
11. Register with health center

---

## Finding an Apartment

### Where to Search

| Platform | Notes |
|----------|-------|
| **Idealista** | Primary platform |
| **Fotocasa** | Second option |
| **Milanuncios** | Cheaper but riskier |
| **Facebook groups** | Expat shares, rooms |
| **Word of mouth** | Best deals sometimes |

### What to Expect
- **Deposit**: 1-2 months rent
- **Agency fee**: 1 month (if through agency)
- **Contract**: Usually 1 year minimum
- **Furnished**: Standard for foreigners

### Red Flags
- No in-person viewing before payment
- Prices too good to be true
- Pressure to pay quickly
- No proper contract

### Viewing Checklist
- [ ] AC working? (Essential for summer)
- [ ] Water pressure OK?
- [ ] Internet available?
- [ ] Building condition?
- [ ] Noise levels?
- [ ] Natural light?
- [ ] Distance to metro/bus?
- [ ] Neighborhood at night?

### Negotiation
- Rent is sometimes negotiable
- Longer lease = more leverage
- Cash payment sometimes gets discount
- Ask about included utilities

---

## NIE (Foreigner ID Number)

### What It Is
Tax ID number for foreigners. Required for:
- Working
- Banking (Spanish banks)
- Buying property
- Signing contracts
- Many government processes

### How to Get It

**Step 1:** Book appointment
- Website: sede.administracionespublicas.gob.es
- Select: "Policia - Certificados y Asignacion NIE"
- Location: Various police stations
- **Tip:** Check early morning, slots release then

**Step 2:** Gather documents
- Form EX-15 (downloaded, completed)
- Passport + copy
- Photo
- Proof of reason (employment contract, property, etc.)
- Fee payment (Modelo 790, ~EUR 12)

**Step 3:** Attend appointment
- Arrive early
- Expect bureaucracy
- May receive immediately or collect later

### Frustration Warning
- Appointments can be weeks out
- Website often has no slots
- Some people try multiple offices
- Gestors can help (for a fee)

---

## Empadronamiento (Registration)

### What It Is
Registration of your address with local government.

### Why You Need It
- Healthcare access
- Some discounts
- Voting (EU citizens)
- Proof of residence
- Required for many processes

### How to Get It
1. Go to Registro Civil for your district
2. Bring: ID, rental contract, utility bill (or landlord's)
3. Fill form
4. Receive certificate immediately

### Tips
- Some landlords reluctant (tax implications)
- Temporary addresses sometimes accepted
- Renewal needed if you move

---

## Healthcare

### Public System (Seguridad Social)

**Who's Eligible:**
- Employees (through work)
- Self-employed (autonomos)
- EU citizens (with EHIC or registration)
- Legal residents

**How to Register:**
1. Get social security number (if working)
2. Go to Centro de Salud in your area
3. Bring NIE, empadronamiento, Seguridad Social card
4. Get assigned doctor

**What You Get:**
- GP (médico de cabecera)
- Specialists (with referral)
- Hospital care
- Prescriptions (subsidized)

### Private Insurance

| Provider | Monthly | Notes |
|----------|---------|-------|
| **Sanitas** | EUR 40-80 | Major player |
| **Adeslas** | EUR 40-80 | Major player |
| **DKV** | EUR 50-90 | Good coverage |
| **Cigna** | EUR 60-120 | International |

**Why Private:**
- Faster specialist access
- English-speaking doctors
- Some employers provide

---

## Banking

### Digital Banks (Easiest)
- **N26**: EU residents, free basic
- **Revolut**: Easy signup, multi-currency
- **Wise**: Good for transfers

### Spanish Banks (For Direct Debits)
- **Santander**: Largest network
- **BBVA**: Good app
- **CaixaBank**: Regional giant
- **ING**: No fees, online-first

### Requirements for Spanish Banks
- NIE
- Proof of address
- Passport
- Some income proof

---

## Phone and Internet

### Mobile
- **Digi**: Cheapest (EUR 10/unlimited)
- **Lycamobile**: Prepaid, cheap
- **Movistar/Vodafone/Orange**: Expensive but reliable

### Home Internet
- **Digi**: EUR 30, 1Gbps (best value)
- **Movistar**: EUR 45+, reliable
- **Orange/Vodafone**: Similar to Movistar

### Getting Connected
- NIE needed for contracts
- Prepaid: passport only
- Installation: 1-2 weeks

---

## Work

### If Employed by Spanish Company
- Company handles most paperwork
- Contract required before work visa
- Seguridad Social through employer
- Tax withheld automatically

### If Self-Employed (Autónomo)
1. Get NIE
2. Register with Hacienda (tax)
3. Register with Seguridad Social
4. Start paying monthly (~EUR 300)
5. Quarterly tax declarations

### If Remote for Foreign Company
- Digital nomad visa (if non-EU)
- Autónomo registration required
- Tax situation complex — get advice
- EUR 2,646/month minimum for DNV

---

## Taxes

### Income Tax (IRPF)
Progressive rates: 19% to 47%
- Withheld from salary if employed
- Declared annually (April-June)

### Beckham Law
- Special tax regime for new residents
- 24% flat rate (instead of progressive)
- 5-year limit
- Specific requirements

### Tax Residency
- 183+ days = Spanish tax resident
- Worldwide income taxed
- Get professional advice

---

## Daily Life Setup

### Utilities
- Electricity: Iberdrola, Endesa
- Gas: Naturgy
- Water: EMASESA (municipal)
- Often transfer from landlord

### Grocery
- Mercadona: best value
- Carrefour: large selection
- Dia/Lidl: budget

### Transport
- Tarjeta Multiviaje: rechargeable bus/metro
- Sevici: bike share (annual EUR 33)

---

## Social Integration

### Language
- Spanish essential
- Sevillano accent challenging
- Classes: CLIC, Universidad de Sevilla, private tutors
- Language exchanges: bars, apps

### Meeting People
- Coworking spaces
- Sports clubs
- Language exchanges
- Expat groups (InterNations, Facebook)
- Hobby groups

### Cultural Adjustment
- Expect late schedule
- Siesta is real
- Bureaucracy slow
- Relationships matter
- Embrace the pace

---

## Checklist Summary

### Month 1
- [ ] NIE application started
- [ ] Empadronamiento done
- [ ] Bank account opened
- [ ] Phone/internet setup
- [ ] Apartment signed
- [ ] Healthcare registered

### Month 2-3
- [ ] NIE received
- [ ] Utilities in your name
- [ ] Routine established
- [ ] Spanish classes started
- [ ] Social connections forming

### First Year
- [ ] Tax declaration filed
- [ ] Fiestas experienced (Feria, Semana Santa)
- [ ] Summer survived
- [ ] Community built
- [ ] Spanish improving

### safety.md

# Safety — Sevilla

> Sevilla is generally very safe. The main concerns are petty theft and summer heat, not violent crime.

## Overall Safety

| Concern | Level | Notes |
|---------|-------|-------|
| **Violent crime** | Very low | Rare, not tourist-targeted |
| **Pickpocketing** | Moderate | Tourist areas, less than Barcelona |
| **Scams** | Low-moderate | Tourist traps more than scams |
| **Night safety** | High | Safe to walk late |
| **Heat danger** | HIGH (summer) | Serious health risk Jul-Aug |

---

## Pickpocketing

### Hot Spots

| Area | Risk Level |
|------|------------|
| Santa Cruz (narrow streets) | Moderate |
| Cathedral queue | Moderate |
| La Giralda area | Moderate |
| Calle Sierpes (crowded) | Moderate |
| Metro/bus (packed) | Moderate |
| Macarena (some areas) | Moderate |
| Feria crowds | Higher |
| Semana Santa crowds | Higher |

### Prevention

1. **Front pocket or cross-body bag**
2. **No backpack in crowds** (or wear it front)
3. **Phone in front pocket, hand on it**
4. **Don't flash valuables**
5. **Beware distraction techniques**
6. **Terrace tables: bag on lap or leg through strap**

### Common Techniques
- **Distraction:** Someone asks question while partner picks
- **Bump:** Crowded area jostle
- **Spill:** "Accidental" drink/ketchup on you
- **Fake petition:** Clipboard distraction
- **Terrace grab:** Bag snatched from chair back

---

## Scams

### Tourist Traps (Not Scams, Just Bad Value)

| Trap | What |
|------|------|
| **Restaurant touts** | Pulling tourists into bad places |
| **Flamenco hawkers** | Selling overpriced shows |
| **Las Ramblas-style restaurants** | 3x price, mediocre |
| **Rose sellers** | Aggressive, overpriced |
| **"Free" anything** | Walking tours with pressure tips |

### Actual Scams (Rare)

| Scam | How |
|------|-----|
| **Rental fraud** | Online listing, pay deposit, no apartment |
| **Fake tickets** | Football/events from unofficial sellers |
| **Card skimming** | Rare, use chip always |
| **Taxi meter off** | Insist on meter |

### Rental Scam Prevention
- Never pay before viewing
- Use known platforms (Idealista, Fotocasa)
- Meet landlord in person
- Check property registration
- Too good to be true = scam

---

## Neighborhood Safety

### Day vs Night

| Area | Day | Night |
|------|-----|-------|
| Santa Cruz | ★★★★★ | ★★★★★ |
| Centro | ★★★★★ | ★★★★★ |
| Triana | ★★★★★ | ★★★★★ |
| Alameda | ★★★★★ | ★★★★☆ |
| Nervion | ★★★★★ | ★★★★★ |
| Los Remedios | ★★★★★ | ★★★★★ |
| Macarena (north) | ★★★★☆ | ★★★☆☆ |
| Poligono Sur | ★★☆☆☆ | ★☆☆☆☆ |
| Tres Mil Viviendas | ★☆☆☆☆ | ★☆☆☆☆ |

### Areas to Avoid

| Area | Why |
|------|-----|
| **Poligono Sur** | High crime, drugs |
| **Tres Mil Viviendas** | Same |
| **Parts of Cerro del Aguila** | Some blocks |
| **Las Vegas (Macarena)** | Rougher area |

**Note:** You won't accidentally wander into these — they're far from tourist areas.

### Late Night Zones

**Safe and active:**
- Alameda (party zone)
- Triana riverfront
- Centro (main streets)
- Feria street

**Quieter but safe:**
- Santa Cruz
- Nervion

---

## Women's Safety

### General Reality
- Street harassment: occasional cat-calling
- Violent risk: very low
- Night walking: generally safe in central areas
- Solo female travelers: common and comfortable

### Recommendations
- Normal city awareness
- Well-lit streets at night
- Group taxi late night if preferred
- Trust instincts as anywhere

---

## LGBTQ+ Safety

### Sevilla
- Generally tolerant
- Not as visible as Madrid/Barcelona
- Alameda area most welcoming
- Pride events (June)
- PDA: same as straight couples (modest public)

### Venues
- Concentrated around Alameda
- Small but active scene
- Mix of bars, not massive clubs

---

## Heat Safety (Serious)

### Summer Danger

Sevilla's heat is a genuine health hazard.

| Temperature | Risk |
|-------------|------|
| 35-38C | Uncomfortable |
| 38-42C | Dangerous without precautions |
| 42-46C | Life-threatening for vulnerable |

### Heat-Related Illness Signs
- Dizziness
- Nausea
- Headache
- Confusion
- Excessive sweating then NO sweating (emergency)

### Prevention
1. **Hydrate constantly** — 3+ liters/day
2. **Avoid 12:00-18:00 outdoors**
3. **Stay in AC during peak heat**
4. **Sunscreen and hat always**
5. **Know your limits**

### Emergency
- Call 112 (EU emergency number)
- Get to shade/AC immediately
- Cool body with wet clothes
- Drink water (slowly if conscious)

---

## Drug Policy

### Cannabis
- Decriminalized for personal use (private)
- Public consumption = fine
- Not openly smoked like Amsterdam
- Don't buy on street

### Other Drugs
- Cocaine, etc: illegal
- Personal use = fine
- Dealing = serious charges

### Clubs/Nightlife
- Drug use exists (like everywhere)
- Not especially open about it
- Standard awareness applies

---

## Alcohol

### Legal
- Drinking age: 18
- No public drinking law (technically illegal but rarely enforced in normal contexts)
- Street drinking (botellon) traditional among youth

### Driving
- Limit: 0.5 mg/ml (0.3 for new drivers)
- Enforcement: checkpoints exist
- Penalties: serious

---

## Emergency Numbers

| Service | Number |
|---------|--------|
| **All emergencies** | 112 |
| **Police (local)** | 092 |
| **Police (national)** | 091 |
| **Ambulance** | 061 |
| **Fire** | 080 |

### Police Stations

| Station | Address | For |
|---------|---------|-----|
| **Policia Nacional** | Avda Blas Infante | Passport/theft reports |
| **Policia Local** | Various | Local issues |

### Lost/Stolen Passport
1. Police report (denuncia) at Policia Nacional
2. Contact embassy
3. Embassy issues emergency travel document

### Embassies/Consulates

| Country | In Sevilla? |
|---------|-------------|
| USA | Madrid (Madrid consulate handles) |
| UK | Madrid (consulate assistance) |
| Australia | Madrid |
| Canada | Madrid |
| Germany | Sevilla consulate exists |
| France | Sevilla consulate exists |

---

## COVID/Health Emergencies

### Current Status (2026)
- No restrictions
- Masks: optional
- Testing: available at pharmacies

### If You Get Sick
- **Farmacia** (pharmacy): for minor issues
- **Centro de salud**: public clinic
- **Hospital**: Virgen del Rocio (largest)
- **Private**: Quironsalud, Vithas

### Travel Insurance
- Recommended for non-EU visitors
- EU citizens: European Health Insurance Card (EHIC)

### startup.md

# Startups and Entrepreneurship — Sevilla

## Ecosystem Overview

| Factor | Status |
|--------|--------|
| **Maturity** | Developing |
| **Funding** | Limited locally |
| **Talent** | Available, growing |
| **Cost** | Low (advantage) |
| **Community** | Small but tight |

### Reality Check
- Not Madrid or Barcelona level
- Fewer VCs, fewer exits
- But: much cheaper, good quality of life
- Growing especially since COVID

---

## Starting a Business

### Legal Structures

| Type | What | Good For |
|------|------|----------|
| **Autónomo** | Self-employed | Freelancers, solo consultants |
| **SL (Sociedad Limitada)** | LLC equivalent | Most startups |
| **SLU** | Single-person SL | Solo founder formal |
| **SA** | Corporation | Larger companies |

### Autónomo

**Requirements:**
- Register with Seguridad Social
- Register with Hacienda (tax authority)
- Monthly social security: EUR 230-400
- Quarterly tax declarations

**Pros:**
- Simple to set up
- Can bill immediately
- Low initial cost

**Cons:**
- Personal liability
- High social security even if not earning
- Less professional perception

### SL (Most Common for Startups)

**Requirements:**
- EUR 3,000 minimum capital
- Notary, registry fees
- Lawyer/gestor recommended
- Bank account

**Costs:**
- Setup: EUR 500-1,500 (with gestor)
- Monthly gestor: EUR 100-200
- Annual accounts filing

**Timeline:** 2-4 weeks with gestor

---

## Getting Help

### Gestorías (Essential)
Administrative agency handling paperwork:
- Company formation
- Tax filings
- Payroll
- Regulatory compliance

**Expect:** EUR 100-200/month for small company

### Lawyers
- Contracts
- Employment law
- IP protection
- Funding documents

**Expect:** EUR 100-300/hour

### Accountants
- Beyond gestor basics
- Financial planning
- Complex tax situations

---

## Workspace

### Coworking Spaces

| Space | Location | Price | Notes |
|-------|----------|-------|-------|
| **Betacowork** | Alameda | EUR 150-200 | Startup-focused |
| **Arenal** | Centro | EUR 180-250 | Professional |
| **The Shed** | Nervion | EUR 150-200 | Modern |
| **Workincompany** | Various | EUR 120-180 | Budget |
| **La Noria** | Cartuja | EUR 200 | Social focus |

### Working from Cafes
- Alameda most tolerant
- Buy drinks regularly
- Morning hours best
- WiFi quality varies

### Office Space
- Cheaper than Madrid/Barcelona (30-40% less)
- Nervion: business district
- Centro: prestige address
- Cartuja: tech park, cheaper

---

## Funding

### Local Options

| Source | Stage | Amount |
|--------|-------|--------|
| **Andalucia Emprende** | Pre-seed | Grants, support |
| **ENISA** | Seed-Series A | EUR 25K-1.5M (loans) |
| **CDTI** | R&D focused | Grants, loans |
| **University programs** | Very early | Small grants |

### National VC

Most Spanish VCs are Madrid-based:
- Kibo Ventures
- JME Ventures
- Samaipata
- Axon Partners

**Strategy:** Build in Sevilla, fundraise in Madrid

### International
- Y Combinator: Remote OK
- European VCs: Accessible
- Angels: Growing network

### Angel Investors
- Growing but small network
- Events/meetups best way to find
- Often ex-entrepreneurs

---

## Support Organizations

### Andalucia Emprende
Government-backed incubation:
- Free workspace (some programs)
- Mentorship
- Workshops
- Regional network

**Website:** andaluciaemprende.es

### La Noria
Social innovation focus:
- Impact startups
- European funding expertise
- Cartuja location

### EOI (Escuela de Organización Industrial)
Business school with startup programs:
- Accelerator programs
- Training
- Network

### University Programs
- Universidad de Sevilla entrepreneurship
- Pablo de Olavide programs
- Technology transfer offices

---

## Community and Events

### Regular Meetups
- **Betabeers Sevilla**: Monthly drinks
- **Startup Grind Sevilla**: Occasional
- **Tech meetups**: Various

### Finding Community
- LinkedIn groups
- Coworking events
- Slack communities
- Andalucia Emprende network

### Annual Events
- **South Summit** (Madrid, but accessible)
- **Local hackathons**: Occasional
- **University events**: Throughout year

---

## Hiring

### Finding Talent

| Platform | Best For |
|----------|----------|
| **LinkedIn** | All roles |
| **InfoJobs** | Spanish talent |
| **Tecnoempleo** | Tech |
| **University job boards** | Junior talent |
| **Coworking word of mouth** | Startup-minded |

### Salary Expectations

| Role | Annual (Gross) |
|------|----------------|
| Junior developer | EUR 22,000-28,000 |
| Mid developer | EUR 28,000-38,000 |
| Senior developer | EUR 38,000-50,000 |
| Junior marketing | EUR 18,000-24,000 |
| Interns | EUR 600-1,000/month |

**Note:** Significantly lower than Madrid. Adjust if competing for talent.

### Employment Types
- **Indefinido**: Permanent (standard)
- **Temporal**: Fixed-term
- **Autónomo dependiente**: Contractor (careful with regulations)

### Social Security
Employer pays ~30% on top of gross salary.
Employee pays ~6.5% from gross.

---

## Taxes

### Corporate Tax (Impuesto de Sociedades)
- 15% first 2 years (new companies)
- 25% standard rate after

### VAT (IVA)
- 21% standard
- 10% reduced (food, hotels)
- 4% super-reduced (basics)
- Quarterly declarations

### Other Considerations
- Payroll taxes
- Modelo 303 (VAT quarterly)
- Modelo 200 (annual corporate)
- **Get a good gestor**

---

## Advantages of Sevilla

### Cost Arbitrage
- Rent: 40% cheaper than Madrid
- Salaries: 20-30% lower
- Lifestyle: cheaper across board
- Quality talent available

### Quality of Life
- Weather
- Food/culture
- Pace of life
- Community feel

### Growing Ecosystem
- More attention post-COVID
- Remote work acceptance
- European funding accessible
- Improving infrastructure

---

## Challenges

### Limited Local Funding
- Most VCs in Madrid
- Less angel network
- Smaller exits = fewer recycled founders

### Brain Drain
- Ambitious talent often moves to Madrid/Barcelona
- Competition for best people

### Network Size
- Smaller community
- Fewer serial entrepreneurs
- Less startup knowledge density

### Infrastructure
- Limited direct international flights
- Sometimes slower bureaucracy
- Less English in government

---

## Strategy for Success

### If Building in Sevilla
1. **Use cost advantage**: Longer runway, lower burn
2. **Remote-first team**: Access national/international talent
3. **Madrid/Barcelona for fundraising**: Travel for investor meetings
4. **International customers**: Don't limit to Andalucia
5. **Build local community**: Small pond, be a big fish

### Model Companies
- **Freepik** (Malaga): Built in Andalucia, global success
- **Various consultancies**: Service businesses work well locally
- **Digital nomad serving**: Leverage foreign purchasing power

### student.md

# Student Life — Sevilla

> Sevilla is one of Spain's top university cities, with a massive Erasmus population and excellent student life.

---

## Universities

### Universidad de Sevilla (US)
- Largest in Andalucia
- 65,000+ students
- Multiple campuses across city
- Wide range of programs
- Strong Erasmus presence

**Main Campuses:**
- **Rectorado** (Centro) — Admin, some faculties
- **Reina Mercedes** — Sciences, engineering
- **Cartuja** — Some faculties
- **Pirotecnia** — Various

### Pablo de Olavide (UPO)
- Newer university (1997)
- Outside city (bus/metro access)
- More compact campus
- Strong in social sciences, business
- American campus feel

### Other Institutions
- **EUSA** — Private, communications
- **CEU San Pablo** — Private, various
- **ESIC** — Business school
- **Language schools** — Many

---

## Erasmus Experience

### Why Sevilla is Popular
- #1 or #2 Erasmus destination in Spain
- Weather
- Cost of living
- Party scene
- Spanish + culture immersion
- Friendly locals

### Erasmus Numbers
- 3,000+ incoming Erasmus students/year
- Large international community
- Well-organized programs
- ESN Sevilla active

### Erasmus Life
- Intensive first weeks (orientation, parties)
- International friend groups
- Tapas + cheap drinks culture
- Travel on weekends
- Spanish improves... eventually

---

## Cost of Living

### Monthly Budget

| Category | Range |
|----------|-------|
| **Room (shared flat)** | EUR 300-450 |
| **Food (cooking)** | EUR 150-200 |
| **Eating out** | EUR 100-150 |
| **Transport** | EUR 0-40 |
| **Phone** | EUR 15-20 |
| **Entertainment** | EUR 100-150 |
| **Total** | EUR 665-1,010 |

### Realistic Budgets

| Lifestyle | Monthly |
|-----------|---------|
| **Very tight** | EUR 650-750 |
| **Normal** | EUR 850-1,000 |
| **Comfortable** | EUR 1,100-1,400 |

### Scholarships and Support
- Erasmus grant: ~EUR 300-400/month
- Spanish government: varies
- University scholarships: limited

---

## Housing

### Finding a Room

| Platform | Notes |
|----------|-------|
| **Idealista** | Main platform |
| **Fotocasa** | Second option |
| **Badi** | Room shares |
| **Facebook groups** | "Erasmus Sevilla", "Piso Sevilla" |
| **University boards** | Check uni websites |
| **Word of mouth** | Ask arriving students |

### Best Neighborhoods

| Area | Price | Why |
|------|-------|-----|
| **Macarena** | EUR 280-350 | Cheapest central |
| **Feria/Alameda** | EUR 320-400 | Social, central |
| **Nervion** | EUR 300-380 | Near campus (some) |
| **Triana** | EUR 350-420 | Character, pricier |
| **Centro** | EUR 350-450 | Central but tourist |

### Avoid
- **Santa Cruz** — Too expensive, touristy
- **Far from university** — Transport adds up
- **Scams** — Never pay before seeing

### Tips
1. Visit in person before paying
2. Check contract details
3. Shared flats > residencias (usually)
4. September = peak demand
5. Start searching July-August

---

## Daily Life

### University Cafeterias
- Cheap (EUR 4-6 for menu)
- Quality varies
- Crowded at peak times

### Studying
- University libraries
- Public libraries
- Cafes (Alameda tolerant)
- Home (if quiet)

### Food Shopping
- **Mercadona** — Best value
- **Dia** — Cheapest
- **Lidl** — Good deals
- **Markets** — Fresh produce

### Cooking Reality
- Shared kitchens vary
- Spanish housemates may not cook much
- Learn to make basic tapas
- Pasta is universal student food

---

## Social Life

### Going Out

| Night | What |
|-------|------|
| **Monday** | Dead |
| **Tuesday** | Some activity |
| **Wednesday** | Student night (Erasmus parties) |
| **Thursday** | Buildup to weekend |
| **Friday** | Peak |
| **Saturday** | Peak |
| **Sunday** | Recovery, Alameda afternoon |

### Areas

| Zone | Vibe |
|------|------|
| **Alameda** | Main nightlife, mixed |
| **Alfalfa** | More local, younger |
| **Betis** | Riverside, summer |
| **Feria** | After hours |

### Prices
- **Beer (cana)**: EUR 1.50-2.50
- **Cocktail**: EUR 6-8
- **Club entry**: EUR 5-10 (often free before midnight)
- **Botellon**: EUR 3-5 (supermarket drinks)

### Botellon Culture
Outdoor drinking in plazas/parks:
- Technically illegal but tolerated
- Common pre-going-out activity
- Alameda, river areas
- Cheaper than bars
- Social gathering

---

## Erasmus Network

### ESN Sevilla
- Erasmus Student Network
- Events, trips, support
- Facebook group essential
- Card for discounts

### Events
- Welcome week
- Language exchanges (intercambios)
- Day trips
- Parties
- Cultural activities

### Making Friends
- Other Erasmus (easy, international bubble)
- Spanish students (harder but rewarding)
- Tandem language exchange
- Clubs and activities
- Shared housing

---

## Learning Spanish

### Reality Check
- Many Erasmus students DON'T learn much Spanish
- International bubble is real
- Sevillano accent is challenging
- Effort required to break out

### How to Actually Learn
1. Live with Spanish students
2. Tandem exchanges
3. University courses
4. Force yourself out of comfort zone
5. Apps + Netflix in Spanish

### Language Exchanges
- University organized
- Bar intercambios (Alameda)
- Online apps (Tandem, etc.)
- Library programs

---

## Travel

### From Sevilla

| Destination | How | Time | Cost |
|-------------|-----|------|------|
| **Madrid** | Train (AVE) | 2h 20m | EUR 20-50 |
| **Barcelona** | Train/plane | 5h/1.5h | EUR 40-80 |
| **Lisbon** | Bus | 5h | EUR 20-35 |
| **Morocco** | Ferry from Tarifa | 3h total | EUR 40-60 |
| **Granada** | Train/bus | 2.5h | EUR 15-25 |
| **Malaga** | Train | 2h | EUR 15-30 |

### Budget Travel Tips
- **Blablacar** — Cheap rides
- **Ryanair** — Sevilla airport limited but growing
- **Renfe** — Book early for AVE
- **ALSA buses** — Budget but slow
- **Group trips** — ESN organized

---

## Practical

### Opening a Bank Account
- **N26** or **Revolut** — Easiest, digital
- **Spanish banks** — Need NIE, harder

### Phone
- **Digi** — Cheapest (EUR 10/month unlimited)
- **Lycamobile** — Prepaid, cheap
- **Spanish contracts** — Need NIE

### Health
- **European Health Insurance Card** — For EU students
- **Private insurance** — Non-EU or extra coverage
- **University health services** — Basic

### NIE (Foreigner ID Number)
- Required for many things
- Non-EU: as part of visa
- EU: register at Oficina de Extranjeria
- Takes time, frustrating

---

## Academic Life

### Class Culture
- Less formal than northern Europe
- Attendance varies by professor
- Final exams often weighted heavily
- Group work common
- Spanish language challenges

### Academic Calendar
- Start: September
- End: June
- Exams: January + June
- Breaks: Christmas, Semana Santa

### Passing
- 5/10 minimum to pass
- Curves rare
- Exams can be oral or written
- Group projects common

---

## Advice

### Before Arriving
1. Start searching housing July-August
2. Join Facebook groups
3. Don't expect to be fluent immediately
4. Budget properly
5. Bring documents (NIE, insurance, etc.)

### During Semester
1. Balance Erasmus bubble with local friends
2. Actually go to class
3. Travel but also stay in Sevilla
4. Learn tapas culture
5. Survive summer (if staying)

### Common Mistakes
1. **Only hanging with compatriots** — Defeats purpose
2. **Not learning Spanish** — Regret later
3. **Spending too much first month** — Pace yourself
4. **Missing local culture** — It's not just parties
5. **Terrible housing choice** — Visit before signing

### tech.md

# Tech Industry — Sevilla

> Sevilla's tech scene is small but growing. Not Madrid or Barcelona level, but increasingly viable.

---

## Overview

| Factor | Status |
|--------|--------|
| **Scene size** | Small-medium |
| **Growth** | Strong, especially since COVID |
| **Remote work** | Common, especially foreign companies |
| **Salaries** | Lower than Madrid/BCN, but so is COL |
| **Talent** | Available, competing with Madrid brain drain |

---

## Companies

### Notable Tech Companies in Sevilla

| Company | What | Notes |
|---------|------|-------|
| **Freepik** | Design resources | HQ in Malaga, office in Sevilla |
| **Aertec** | Aerospace engineering | Growing |
| **Ayesa** | Engineering/consulting | Large local player |
| **NTT Data** | IT consulting | Major office |
| **Emergya** | Digital transformation | Local |
| **Novayre** | Mobility/ticketing | Local startup success |
| **Procengine** | Industrial | Engineering focus |

### Remote-Friendly Companies
Many Sevillanos work remotely for:
- Madrid tech companies
- Barcelona startups
- US/UK companies
- European distributed teams

---

## Salaries (2026)

### Local Companies

| Role | Annual (Gross) | Monthly (Net) |
|------|----------------|---------------|
| Junior Developer | EUR 22,000-28,000 | EUR 1,500-1,900 |
| Mid Developer | EUR 30,000-40,000 | EUR 2,000-2,600 |
| Senior Developer | EUR 42,000-55,000 | EUR 2,700-3,400 |
| Tech Lead | EUR 50,000-65,000 | EUR 3,200-4,000 |
| Engineering Manager | EUR 60,000-80,000 | EUR 3,700-4,800 |

### Remote (Foreign Companies)

| Role | Annual (Gross) | Notes |
|------|----------------|-------|
| Senior Developer | EUR 55,000-80,000 | EU companies |
| Staff/Principal | EUR 80,000-120,000 | US companies |
| Contractor | EUR 80,000-150,000 | Varies wildly |

**Reality:** Remote workers for US/UK companies earn 2-3x local salaries while paying local costs.

---

## Coworking Spaces

| Space | Location | Price | Vibe |
|-------|----------|-------|------|
| **Arenal** | Centro | EUR 180-250/month | Professional |
| **Betacowork** | Alameda | EUR 150-200/month | Startup |
| **The Shed** | Nervion | EUR 150-200/month | Modern |
| **Workincompany** | Various | EUR 120-180/month | Budget |
| **La Noria** | Cartuja | EUR 200/month | Social enterprise |

### Day Passes
Most offer day passes EUR 15-25.

### Cafe Working
Many cafes tolerate laptop workers:
- **Alameda area**: Most tolerant
- **Centro**: Less accepted, more tourist cafes
- **Triana**: Mixed

---

## Tech Hubs

### Cartuja
Former Expo '92 site, now tech/science park:
- Universities
- Research centers
- Some tech companies
- Isolated feeling

### Nervion
- Corporate offices
- NTT Data, larger companies
- Not startup vibe

### Alameda
- Informal tech community
- Coworking spaces
- Networking events
- Startup energy

---

## Community

### Meetups

| Group | What | Frequency |
|-------|------|-----------|
| **Sevilla Tech** | General tech | Monthly |
| **Python Sevilla** | Python | Monthly |
| **WordPress Sevilla** | WP | Monthly |
| **Agile Sur** | Agile/Scrum | Regular |
| **Various JS groups** | Frontend | Sporadic |

### Events
- **SevillaJS** — JavaScript community
- **Various hackatons** — Occasional
- **University events** — Open to public sometimes

### Finding Community
- Meetup.com
- LinkedIn groups
- Coworking space events
- Betabeers Sevilla (startup drinks)

---

## For Job Seekers

### Where to Find Jobs

| Platform | Best For |
|----------|----------|
| **LinkedIn** | All levels |
| **InfoJobs** | Spanish companies |
| **Tecnoempleo** | Tech specific |
| **Glassdoor** | International |
| **Company websites** | Direct applications |
| **Coworking boards** | Startups |

### Visa/Work Considerations

| Situation | What You Need |
|-----------|---------------|
| EU citizen | Nothing, just work |
| Non-EU, hired by Spanish company | Work visa sponsorship |
| Non-EU, remote for foreign company | Digital nomad visa |
| Non-EU, freelance | Autonomo + legal status |

### Digital Nomad Visa (Spain)
Since 2023:
- Non-EU remote workers
- 3+ years experience
- EUR 2,646/month minimum income
- Foreign employer (or own company)
- 1 year, renewable

---

## For Entrepreneurs

### Starting a Company

| Option | What |
|--------|------|
| **Autonomo** | Freelancer status |
| **SL** | Spanish LLC equivalent |
| **Branch office** | If foreign company |

### Autonomo Costs
- Social security: EUR 230-400/month
- Income tax: progressive
- Quarterly declarations
- Accountant: EUR 50-150/month

### Startup Support

| Organization | What |
|--------------|------|
| **Andalucia Emprende** | Government incubation |
| **La Noria** | Social innovation |
| **EOI** | Business school programs |
| **Wayra** | Telefonica accelerator (Madrid mainly) |

---

## Remote Work Culture

### Sevilla as Remote Base

**Pros:**
- Low cost of living
- Good weather 9 months/year
- Lifestyle quality
- Growing expat community
- International airport (limited but improving)

**Cons:**
- Limited direct flights (vs Madrid/Barcelona)
- Smaller tech community
- Fewer in-person networking options
- Summer heat (July-August rough)

### Typical Remote Worker
- Works for Madrid/Barcelona/foreign company
- Lives in Alameda or Triana
- Uses coworking or home office
- Earns EUR 50,000-100,000
- Spends EUR 1,500-2,000/month
- High quality of life

---

## Comparison

| Factor | Sevilla | Madrid | Barcelona |
|--------|---------|--------|-----------|
| **Jobs available** | Few | Many | Many |
| **Salaries** | Lower | High | High |
| **Cost of living** | Low | High | Higher |
| **Quality of life** | High | Medium | High |
| **Networking** | Limited | Excellent | Excellent |
| **Remote work base** | Great | Good | Great |

---

## Advice

### If You're Job Seeking
1. Be open to remote positions
2. Network through coworking spaces
3. Consider Madrid roles with remote options
4. Join local tech meetups
5. LinkedIn is essential

### If You're Remote Working
1. Try Alameda for social scene
2. Get coworking membership for structure
3. Join local tech community anyway
4. Budget for proper home AC
5. Travel during July-August

### If You're Starting a Company
1. Consider Malaga (more startup activity)
2. Use Madrid for fundraising
3. Hire remotely, live in Sevilla
4. Connect with Andalucia Emprende
5. Bootstrap if possible (limited local VC)

### transport.md

# Transport — Sevilla

## Overview

Sevilla is very walkable for a Spanish city. Most attractions are within 30 minutes walking of Centro.

| Mode | Coverage | Best For |
|------|----------|----------|
| **Walking** | Historic center | Primary transport |
| **Bus** | All areas | Main public transit |
| **Metro** | Limited (1 line) | Nervion, Macarena |
| **Bike** | Growing network | Locals, short trips |
| **Tram** | Centro only | Limited use |
| **Taxi/Uber** | Everywhere | Night, heavy bags |

---

## Walking

### Distances from Centro

| To | Time |
|----|------|
| Santa Cruz | 5 min |
| Triana | 10 min |
| Alameda | 10 min |
| Plaza de Espana | 15 min |
| Macarena | 15 min |
| Nervion | 25 min |

**Reality:** Most visitors never need transport within the historic center.

### Pedestrian Zones
- Centro historic core (Sierpes, Constitucion)
- Santa Cruz entirely
- Much of Triana
- Alameda area

---

## Metro

### Line 1 (Only Line)

```
Olivar de Quintos (south) → Ciudad Expo → Condequinto → 
Montequinto → Pablo de Olavide → Cavaleri → Guadaira → 
Blas Infante → Parque de los Principes → Plaza de Cuba → 
San Bernardo → Nervion → Gran Plaza → 1º de Mayo → 
Ronda de Triana → Puerta Jerez → Prado → San Sebastian → 
San Bernardo → Nervion → Gran Plaza → 1º de Mayo
```

### Useful Stops

| Stop | Near |
|------|------|
| **Puerta Jerez** | Cathedral, Centro (closest) |
| **San Bernardo** | Train station (Santa Justa) |
| **Nervion** | Shopping, stadium |
| **Gran Plaza** | Nervion commercial area |

### Tickets

| Type | Price | Notes |
|------|-------|-------|
| Single | EUR 1.35 | One ride |
| Tarjeta Multiviaje | EUR 8.70 (10 trips) | Best value |
| Monthly | EUR 40 | Unlimited |

**Hours:** 06:30-23:00 (til 02:00 weekends)

### Limitations
- Only 1 line
- Doesn't reach Santa Cruz, Triana, Alameda directly
- Better for Nervion/Macarena residents

---

## Bus (TUSSAM)

### Key Lines

| Line | Route | Useful For |
|------|-------|------------|
| **C1/C2** | Circular historic center | Getting around Centro |
| **C3/C4** | Larger circular | Outer neighborhoods |
| **5** | Santa Justa → Centro | Airport connection bus |
| **21** | Centro → Triana | Cross-river |
| **C5** | Night circular | Late night Centro |

### Tickets

| Type | Price |
|------|-------|
| Single (cash) | EUR 1.40 |
| Single (card) | EUR 0.75 |
| Tarjeta Multiviaje | EUR 8.70 (10 trips) |
| Monthly | EUR 40 |

**Tip:** Get a rechargeable card at metro stations or estancos.

### Night Buses
- Lines N1-N8
- Operate Fri/Sat nights til 03:00
- Useful for Alameda nightlife

### App
**TUSSAM app** — Real-time arrivals, route planning.

---

## Tram

Short line through Centro:

```
Plaza Nueva → Archivo de Indias → Puerta Jerez → San Sebastian
```

**Not very useful** — covers area easily walked. Same tickets as bus/metro.

---

## Bike

### Sevici (Public Bikes)

| Type | Price |
|------|-------|
| 7-day pass | EUR 13.33 |
| Annual | EUR 33.33 |
| First 30 min | Free |
| 31-60 min | EUR 1.03 |
| 60+ min | EUR 2.04/hour |

**How it works:**
1. Register at sevici.es or app
2. Pick up bike at any station
3. Return to any station
4. First 30 min free (reset by docking)

**Tip:** Dock every 25 minutes to reset free timer.

### Bike Infrastructure
- Growing network of bike lanes
- Centro largely bikeable
- River paths excellent
- Triana ↔ Centro easy
- Summer: only viable morning/evening

### Private Rental
Many shops around Centro rent bikes EUR 10-15/day.

---

## Taxi

### Fares

| Type | Price |
|------|-------|
| Base fare | EUR 1.50 |
| Per km (day) | EUR 1.10 |
| Per km (night) | EUR 1.34 |
| Airport fixed | EUR 23 |
| Typical Centro-Nervion | EUR 8-10 |

### Apps
- **FreeNow** — Best coverage
- **Uber** — Available but fewer cars
- **Cabify** — Good alternative

### Airport Taxi
Fixed rate EUR 23 from airport to Centro. Don't pay more.

---

## Airport (SVQ)

### Location
10 km northeast of Centro. Small, efficient airport.

### To Centro

| Option | Time | Cost |
|--------|------|------|
| **Taxi** | 20 min | EUR 23 (fixed) |
| **EA Bus** | 35 min | EUR 4 |
| **Uber/Cabify** | 20 min | EUR 18-22 |

**EA Bus:** Every 15-30 min, stops at Santa Justa station and Puerta Jerez.

### From Centro to Airport
- Allow 45 min buffer
- Taxi most reliable
- Book FreeNow ahead

---

## Train (RENFE)

### Santa Justa Station
Main train station, 1.5 km northeast of Centro.

### To Santa Justa from Centro
- Metro: Puerta Jerez → San Bernardo (5 min)
- Bus: Lines 21, 32, C1
- Taxi: EUR 6-8
- Walk: 20-25 min

### Key Routes

| To | Time | Frequency | Price |
|----|------|-----------|-------|
| **Madrid** | 2h 20min (AVE) | Every 30 min | EUR 45-70 |
| **Cordoba** | 45 min (AVE) | Hourly | EUR 15-30 |
| **Malaga** | 2h | Every 2h | EUR 25-45 |
| **Granada** | 2h 30min | 6/day | EUR 25-35 |
| **Cadiz** | 1h 40min | Hourly | EUR 15-25 |

**Book AVE early** for best prices at renfe.com.

---

## Car

### Don't Drive in Centro
- ZBE (Low Emission Zone) restrictions
- No parking
- Narrow streets
- Locals use motorbikes/scooters

### When You Need a Car
- Day trips to villages
- Beach access (Matalascanas)
- Ronda, Sierra Norte

### Rental
- Airport: all major companies
- Centro: Nervion area has some
- Expect EUR 30-50/day

### Parking
- Street: Difficult, expensive, tickets
- Public garages: EUR 15-20/day
- Hotel parking: Often EUR 15-20/day extra

---

## Tips

### For Tourists
1. Walk Centro — no transport needed
2. Get Tarjeta Multiviaje if using bus/metro
3. Sevici good for 3+ days
4. Taxi for airport and heavy bags
5. Download TUSSAM and FreeNow apps

### For Residents
1. Bike or walk for most trips
2. Monthly pass if commuting to Nervion
3. Car only if living in outer areas
4. Motorbike popular option

### Summer Specifics
- Morning transport only
- Buses have AC
- Bikes only early AM or night
- Taxi/Uber for midday

### visitor-attractions.md

# Attractions — Sevilla

## Must-See (Essential)

### 1. Real Alcazar
Moorish palace complex. Stunning gardens and architecture.

| Info | Details |
|------|---------|
| **Why** | Arguably Spain's most beautiful palace |
| **Time** | 2-3 hours |
| **Book** | REQUIRED — book 2+ weeks ahead |
| **Cost** | EUR 14.50 (general), EUR 6 (students) |
| **When** | Morning to avoid heat and crowds |
| **Tip** | Skip the Royal Apartments add-on |

**Warning:** Without advance booking, expect 2-3 hour queue. Book at alcazarsevilla.org.

---

### 2. Catedral and Giralda
World's largest Gothic cathedral. Columbus's tomb. Iconic bell tower.

| Info | Details |
|------|---------|
| **Why** | UNESCO site, Giralda views |
| **Time** | 1.5-2 hours |
| **Book** | Recommended (skip line) |
| **Cost** | EUR 12 |
| **When** | Early morning or late afternoon |
| **Tip** | Free Monday 16:30-18:00 (queue early) |

**The Giralda:** 35 ramps (not stairs) to the top. Easy climb, best city views.

---

### 3. Plaza de Espana
1929 Expo pavilion. Stunning semi-circular plaza with tiled alcoves.

| Info | Details |
|------|---------|
| **Why** | Iconic, photogenic, free |
| **Time** | 30-60 minutes |
| **Book** | Not needed |
| **Cost** | FREE |
| **When** | Sunset or morning |
| **Tip** | Row boats on the canal (EUR 6/35 min) |

**Hidden feature:** Each alcove represents a Spanish province with historical tiles.

---

### 4. Barrio Santa Cruz
Medieval Jewish quarter. White walls, narrow streets, hidden plazas.

| Info | Details |
|------|---------|
| **Why** | Atmosphere, getting lost |
| **Time** | 1-2 hours wandering |
| **Book** | N/A |
| **Cost** | FREE |
| **When** | Morning or evening |
| **Tip** | Skip the tourist restaurants |

**Best spots:** Plaza de los Venerables, Callejon del Agua, Plaza de Dona Elvira.

---

### 5. Metropol Parasol (Setas)
Modern wooden structure. Rooftop walkway with city views.

| Info | Details |
|------|---------|
| **Why** | Modern architecture, views |
| **Time** | 30-45 minutes |
| **Book** | Optional (skip line) |
| **Cost** | EUR 5 (includes drink) |
| **When** | Sunset |
| **Tip** | Free from below, only pay for rooftop |

**Underground:** Roman ruins in basement (Antiquarium, EUR 4).

---

## Highly Recommended

### Triana Bridge and Neighborhood
Cross the river, explore authentic Sevilla.

| Info | Details |
|------|---------|
| **Why** | Real neighborhood, ceramics, flamenco roots |
| **Time** | 2-3 hours |
| **Cost** | FREE |
| **Tip** | Visit the ceramic shops on Calle Alfareria |

---

### Centro de Flamenco (Museo del Baile Flamenco)
Small museum about flamenco history.

| Info | Details |
|------|---------|
| **Cost** | EUR 10 |
| **Why** | Context before seeing live flamenco |
| **Skip if** | Not interested in flamenco history |

---

### Archivo de Indias
Colonial-era documents archive. UNESCO site.

| Info | Details |
|------|---------|
| **Cost** | FREE |
| **Why** | Original documents from conquest era |
| **Time** | 30-45 minutes |

---

### Museo de Bellas Artes
Spain's second-best art museum after Prado.

| Info | Details |
|------|---------|
| **Cost** | EUR 1.50 (free for EU citizens) |
| **Why** | Murillo, Zurbaran, Spanish masters |
| **Time** | 1.5-2 hours |

---

### Casa de Pilatos
Lesser-known palace with stunning tiles and patios.

| Info | Details |
|------|---------|
| **Cost** | EUR 10 (ground floor) / EUR 12 (full) |
| **Why** | Beautiful, less crowded than Alcazar |
| **Time** | 1 hour |
| **Tip** | Great alternative if Alcazar sold out |

---

## Worth It If You Have Time

| Attraction | Why | Time | Cost |
|------------|-----|------|------|
| **Parque Maria Luisa** | Beautiful park near Plaza Espana | 1h | Free |
| **Torre del Oro** | Maritime museum, river views | 30m | EUR 3 |
| **Alameda de Hercules** | Hip plaza, nightlife starting point | 1h | Free |
| **Palacio de las Duenas** | Alba family palace | 1h | EUR 10 |
| **Hospital de los Venerables** | Baroque church, Velazquez center | 1h | EUR 8 |

---

## Skip (Tourist Traps)

| Attraction | Why Skip |
|------------|----------|
| **Bullring Museum** | Unless specifically interested in bullfighting |
| **Flamenco tourist shows in Santa Cruz** | Overpriced, inauthentic |
| **River cruises** | Not much to see, overpriced |
| **Aquarium** | Small, not worth EUR 17 |
| **Isla Magica** | Unless traveling with kids |

---

## Timing Tips

### Best Order (1 Day)
1. **08:00** — Alcazar (first slot, least crowded)
2. **11:00** — Cathedral and Giralda
3. **13:00** — Lunch tapas in Santa Cruz or Centro
4. **15:00** — Rest (siesta time, things close)
5. **18:00** — Plaza de Espana
6. **20:00** — Sunset at Setas or Triana bridge
7. **21:00** — Tapas dinner in Triana

### Booking Priority
1. **Alcazar** — Book 2+ weeks ahead (sells out)
2. **Cathedral** — Book 2-3 days ahead (skip line)
3. **Setas** — Same day usually fine

### Free Days
- **Cathedral**: Monday 16:30-18:00
- **Alcazar**: Monday 18:00-19:00 (Apr-Sep), 16:00-17:00 (Oct-Mar)
- **Museo de Bellas Artes**: Free for EU citizens always

---

## By Interest

### Architecture Lovers
1. Alcazar
2. Plaza de Espana
3. Casa de Pilatos
4. Hospital de los Venerables
5. Metropol Parasol

### History Buffs
1. Alcazar
2. Cathedral
3. Archivo de Indias
4. Casa de Pilatos
5. Santa Cruz Jewish Quarter

### Photography
1. Plaza de Espana (sunrise/sunset)
2. Alcazar gardens
3. Santa Cruz streets
4. Setas at sunset
5. Triana bridge at dusk

### Kids
1. Row boats at Plaza de Espana
2. Setas walkway
3. Parque Maria Luisa (playgrounds)
4. Isla Magica (theme park)
5. Aquarium (if desperate)

---

## Hidden Gems

| Place | Why |
|-------|-----|
| **Jardines de Murillo** | Quiet gardens near Alcazar |
| **Palacio de la Condesa de Lebrija** | Roman mosaics, uncrowded |
| **Centro Ceramica Triana** | Triana's ceramic history |
| **Calle Feria (Sunday market)** | Flea market, local scene |
| **Basilica de la Macarena** | Emotional, important to locals |

### visitor-itineraries.md

# Itineraries — Sevilla

## 1 Day (Essential Sevilla)

### Schedule

| Time | Activity | Notes |
|------|----------|-------|
| **08:30** | Alcazar | First entry slot, book ahead |
| **11:00** | Cathedral + Giralda | Walk from Alcazar |
| **13:00** | Tapas lunch | El Rinconcillo or Bodega Santa Cruz |
| **14:30** | Walk Santa Cruz | Get lost in narrow streets |
| **16:00** | Rest/coffee | Siesta time, things close |
| **18:00** | Plaza de Espana | Golden hour photos |
| **19:30** | Walk to Triana | Cross bridge at sunset |
| **20:30** | Tapas in Triana | Bar hopping |
| **23:00** | Optional: flamenco | If energy remains |

### Key Bookings
- Alcazar: REQUIRED (book 2 weeks ahead)
- Cathedral: recommended (skip line)
- Flamenco: book same day

---

## 3 Days (Complete Experience)

### Day 1: Historic Core

| Time | Activity |
|------|----------|
| **08:30** | Alcazar (2.5h) |
| **11:00** | Cathedral + Giralda (1.5h) |
| **13:00** | Lunch near Santa Cruz |
| **15:00** | Siesta/rest |
| **18:00** | Plaza de Espana + Parque Maria Luisa |
| **20:30** | Tapas dinner in Centro |

### Day 2: Beyond the Monuments

| Time | Activity |
|------|----------|
| **09:00** | Casa de Pilatos (1h) |
| **10:30** | Walk to Alameda, coffee |
| **12:00** | Museo de Bellas Artes (1.5h) |
| **14:00** | Lunch in Feria neighborhood |
| **16:00** | Basilica de la Macarena |
| **18:00** | Setas at sunset |
| **20:30** | Tapas dinner in Alameda |
| **23:00** | Drinks and nightlife Alameda |

### Day 3: Triana and Local Life

| Time | Activity |
|------|----------|
| **09:00** | Mercado de Triana (breakfast) |
| **10:00** | Explore Triana (ceramic shops, streets) |
| **12:00** | Centro Ceramica Triana |
| **13:30** | Lunch in Triana |
| **15:00** | Siesta or Guadalquivir walk |
| **17:00** | Last shopping/sights |
| **19:00** | Flamenco show in Triana |
| **21:30** | Final tapas dinner |

---

## 5 Days (Deep Dive)

### Days 1-3: As above

### Day 4: Day Trip

**Option A: Cordoba (1h train)**
- Mezquita
- Jewish quarter
- Return evening

**Option B: Jerez + Cadiz**
- Sherry bodegas in Jerez
- Beach + old town in Cadiz
- Full day trip

**Option C: Ronda**
- Dramatic gorge town
- White villages (pueblos blancos)
- Full day trip

### Day 5: Relaxed Final Day

| Time | Activity |
|------|----------|
| **10:00** | Revisit favorite spots |
| **12:00** | Last-minute shopping |
| **14:00** | Long leisurely lunch |
| **17:00** | Palacio de las Duenas |
| **19:00** | Sunset walk |
| **21:00** | Special dinner |

---

## 7 Days (Complete + Day Trips)

### Days 1-3: Main city (as above)

### Day 4: Cordoba
- Fast train 45 min
- Mezquita-Catedral (2h)
- Jewish quarter (1h)
- Lunch (patios)
- Alcazar de los Reyes (optional)
- Return 18:00

### Day 5: Jerez + Beach
- Morning: Sherry bodega tour (book ahead)
- Lunch: Seafood in Jerez
- Afternoon: Beach in Cadiz or Sanlucar
- Return evening

### Day 6: Ronda + White Villages
- Drive or tour to Ronda
- Puente Nuevo (gorge bridge)
- Old town
- Optional: Zahara de la Sierra
- Return evening

### Day 7: Slow Sevilla
- No agenda
- Revisit favorites
- Long meals
- Shopping
- Sunset ritual

---

## Themed Itineraries

### Food Lover's Day
| Time | Activity |
|------|----------|
| 09:00 | Coffee + tostada at local bar |
| 10:30 | Mercado de Triana tour |
| 12:00 | Tapas class or food tour |
| 14:30 | Long lunch (menu del dia) |
| 18:00 | Wine tasting |
| 20:30 | Tapas crawl (4-5 bars) |
| 00:00 | Late night churros |

### Flamenco Focus Day
| Time | Activity |
|------|----------|
| 10:00 | Museo del Baile Flamenco |
| 12:00 | Triana walking (flamenco roots) |
| 14:00 | Lunch in Triana |
| 17:00 | Flamenco dress/fan shopping |
| 20:00 | Early flamenco show (tourist-ok) |
| 23:00 | Real flamenco bar in Triana (late shows) |

### Architecture Day
| Time | Activity |
|------|----------|
| 08:30 | Alcazar |
| 11:00 | Cathedral |
| 13:00 | Casa de Pilatos |
| 15:00 | Hospital de los Venerables |
| 17:00 | Palacio de la Condesa de Lebrija |
| 18:30 | Plaza de Espana |
| 20:00 | Setas (modern contrast) |

---

## Seasonal Adjustments

### Summer (Jul-Aug)
- Start at 08:00 (museums open)
- Indoor activities 12:00-18:00
- Evening focus 20:00+
- Pool time mid-afternoon
- Expect some closures

### Winter (Dec-Feb)
- Start later (09:30)
- More indoor time
- Earlier dinners possible
- Christmas markets (Dec)

### Semana Santa (Easter)
- Book EVERYTHING 6+ months ahead
- Follow procession schedules
- Emotional, intense atmosphere
- 3-4x accommodation prices
- Worth it if planned

### Feria de Abril (2 weeks after Easter)
- Feria grounds essential
- Day activities still possible
- Evening = Feria
- Book months ahead
- Flamenco dress encouraged

---

## Day Trip Options

| Destination | Transport | Time | Highlights |
|-------------|-----------|------|------------|
| **Cordoba** | Train 45m | Full day | Mezquita, Jewish quarter |
| **Granada** | Train 2.5h | Full/overnight | Alhambra (book ahead!) |
| **Ronda** | Car 1.5h | Full day | Gorge, white village |
| **Cadiz** | Train 1.5h | Full day | Beach, old town |
| **Jerez** | Train 1h | Half/full | Sherry bodegas |
| **Matalascanas** | Car 1h | Half day | Beach |
| **Italica** | Bus 30m | Half day | Roman ruins |
| **Carmona** | Bus 40m | Half day | Historic town |

**Must book ahead:**
- Granada Alhambra (months!)
- Jerez bodega tours (days)

### visitor-lodging.md

# Where to Stay — Sevilla

## Best Areas by Purpose

| Purpose | Best Area | Why |
|---------|-----------|-----|
| First visit | Centro/Santa Cruz | Central, walkable to everything |
| Food focus | Triana | Best tapas, authentic |
| Nightlife | Alameda | Bars, scene |
| Romance | Santa Cruz | Beautiful, quiet |
| Budget | Macarena | Cheapest central |
| Family | Nervion | Safe, practical |
| Long stay | Triana/Alameda | Community feel |

---

## Hotel Tiers

### Luxury (EUR 200-400/night)

| Hotel | Area | Notes |
|-------|------|-------|
| **Hotel Alfonso XIII** | Centro | Iconic, historic |
| **Gran Melia Colon** | Centro | Business luxury |
| **Hotel Palacio de Villapanes** | Centro | Boutique palace |
| **Mercer Sevilla** | Santa Cruz | Design hotel |
| **Casa 1800** | Santa Cruz | Rooftop views |

### Mid-Range (EUR 100-200/night)

| Hotel | Area | Notes |
|-------|------|-------|
| **Hotel Amadeus** | Santa Cruz | Music themed |
| **Hotel Casa del Poeta** | Santa Cruz | Charming |
| **Hotel Becquer** | Centro | Good value |
| **Hotel Alminar** | Centro | Modern, central |
| **Hotel Triana** | Triana | Authentic area |
| **Petit Palace Santa Cruz** | Santa Cruz | Good chain |

### Budget (EUR 50-100/night)

| Hotel | Area | Notes |
|-------|------|-------|
| **Hotel Simon** | Centro | Basic, central |
| **Hotel Murillo** | Santa Cruz | Budget historic |
| **Hotel Europa** | Centro | No frills |
| **Ibis Sevilla** | Various | Reliable chain |
| **Various hostals** | Centro | Simple rooms |

### Hostels (EUR 15-35/night)

| Hostel | Area | Notes |
|--------|------|-------|
| **Oasis Backpackers** | Centro | Pool, social |
| **La Banda Rooftop** | Centro | Great terrace |
| **TOC Hostel** | Centro | Modern |
| **Sevilla Central Suites** | Centro | Apartment-style |

---

## Airbnb Reality

### Legal Status (2026)
- Regulated heavily
- License required
- Many unlicensed (risk for both)
- Best in Triana, Alameda (less regulated)
- Avoid Centro/Santa Cruz (enforcement higher)

### When Airbnb Works
- Groups (split costs)
- Long stays (discounts)
- Wanting kitchen
- Seeking neighborhood feel

### When Hotels Win
- Short stays
- Peak seasons (pricing)
- Service expectations
- Last-minute booking

### Typical Prices
| Type | Night | Notes |
|------|-------|-------|
| Room | EUR 40-70 | Shared apartment |
| Studio | EUR 60-100 | Central |
| 1BR | EUR 80-150 | Depends on area |
| 2BR | EUR 120-200 | Good for families |

---

## Seasonal Pricing

### Peak Seasons (2-4x normal)

| Event | Dates | Book Ahead |
|-------|-------|------------|
| Semana Santa | Easter week | 6+ months |
| Feria de Abril | 2 weeks after Easter | 4+ months |
| October long weekends | Various | 2 months |

### Normal Prices
- May-June (outside events)
- September-November
- January-February

### Low Season
- July-August (too hot)
- December (except Christmas)
- November weekdays

---

## By Budget

### Backpacker (EUR 30-50/day accommodation)
- Hostels
- Private room in hostel
- Shared Airbnb

**Where:** Centro hostels, Macarena rooms

### Budget Traveler (EUR 50-100/day)
- Budget hotels
- Hostals
- Budget Airbnb

**Where:** Centro/Triana hotels, any area Airbnb

### Mid-Range (EUR 100-180/day)
- 3-4 star hotels
- Quality Airbnb
- Boutique small hotels

**Where:** Santa Cruz, Centro, Triana

### Luxury (EUR 200+/day)
- 5 star hotels
- Luxury apartments
- Palacio conversions

**Where:** Alfonso XIII, boutique Santa Cruz

---

## Room Considerations

### AC
- **Essential May-September**
- Verify before booking (older buildings may lack)
- Some Airbnbs have portable units only

### Noise
- Santa Cruz: quiet (no nightlife)
- Centro: varies by street
- Alameda: loud weekends
- Triana: generally quiet

### Views
- Giralda views: premium pricing
- River views: Arenal/Triana worth it
- Rooftop access: increasingly common

### Parking
- Centro: very difficult
- Most hotels: EUR 15-25/day extra
- Better to not have car

---

## Location Trade-offs

### Santa Cruz
✅ Beautiful, quiet, safe, walkable to monuments
❌ Tourist bubble, expensive, no nightlife, limited food

### Centro
✅ Central, variety, transit access
❌ Can be noisy, tourist traps, generic

### Triana
✅ Authentic, best food, character, safe
❌ Walk across bridge to monuments, fewer hotels

### Alameda
✅ Hip, nightlife, cafes, local feel
❌ Loud weekends, not "pretty", farther from monuments

### Macarena
✅ Cheap, metro access, local
❌ Rougher edges, no tourism infrastructure

### Nervion
✅ Safe, practical, cheaper
❌ Boring, no character, requires transport

---

## Booking Tips

### When to Book

| Season | Book Ahead |
|--------|------------|
| Semana Santa | 6+ months |
| Feria | 4+ months |
| Other peak weekends | 1-2 months |
| Normal season | 2-4 weeks |
| Low season | Last minute OK |

### Best Platforms
- **Booking.com**: Hotels, wide selection
- **Hotels.com**: Good for loyalty points
- **Direct booking**: Sometimes better rates
- **Airbnb**: Apartments
- **Hostelworld**: Hostels

### Price Comparison
Always check:
1. Hotel website directly
2. Booking.com
3. Google Hotels
Some hotels offer better direct rates.

---

## Special Circumstances

### Families with Kids
- **Nervion**: Safe, parks, space
- **Triana**: Character but practical
- **Avoid**: Alameda (nightlife), Santa Cruz (narrow streets with strollers)

### Romantic Trip
- **Santa Cruz**: Classic choice
- **Boutique hotels**: Casa del Poeta, Casa 1800
- **With terrace**: Premium but worth it

### Group Trip
- **Airbnb apartment**: Split costs
- **Alameda area**: Nightlife access
- **Multiple hostel rooms**: Budget option

### Business
- **Centro/Nervion**: Business hotels
- **Near Santa Justa**: Train access
- **WiFi verification**: Check reviews

### Long Stay (1+ month)
- **Airbnb monthly rates**: Significant discounts
- **Triana/Alameda**: Best for living
- **Avoid Santa Cruz**: Gets old fast

---

## What to Avoid

| Red Flag | Why |
|----------|-----|
| "Perfect location!" on Las Ramblas equivalent | Tourist trap zone |
| No AC listed (summer) | Misery |
| Ground floor Centro | Noise issues |
| Too-cheap Macarena | Location within area matters |
| Beautiful photos, no reviews | Risky |
| Price too good to be true | Scam risk |

---

## Recommendations

### First Visit (3-5 nights)
**Where:** Centro near Plaza Nueva or edge of Santa Cruz
**Why:** Balance of location and value
**Stay:** Hotel Becquer, Petit Palace, or similar

### Second Visit (Want Authentic)
**Where:** Triana
**Why:** Real Sevilla, best food
**Stay:** Hotel Triana or Airbnb in interior Triana

### Week+ Stay
**Where:** Alameda or Triana Airbnb
**Why:** Kitchen, neighborhood feel, value
**Budget:** EUR 60-100/night for nice 1BR

### Budget Backpacker
**Where:** Centro hostel
**Stay:** Oasis, La Banda
**Budget:** EUR 20-30/night

### Splurge
**Where:** Santa Cruz boutique or Alfonso XIII
**Why:** Once in a lifetime
**Budget:** EUR 250-400/night

### visitor-tips.md

# Visitor Tips & Day Trips — Sevilla

## Essential First-Timer Tips

### Before You Go
1. **Book Alcazar** — 2+ weeks ahead, essential
2. **Check Semana Santa/Feria dates** — Affects everything
3. **Summer = brutal** — Seriously reconsider July-August
4. **Download apps** — TUSSAM (bus), FreeNow (taxi)
5. **Learn basic Spanish** — "Hola", "Gracias", "Una caña por favor"

### On Arrival
1. **Get cash** — Some tapas bars cash-only
2. **Adjust clock mentally** — Lunch 14:00, dinner 21:00+
3. **Siesta is real** — 14:00-17:00 many things close
4. **Book flamenco** — Same day usually OK

### Daily Rhythm
| Time | What's Happening |
|------|------------------|
| 08:00-10:00 | Breakfast, early sights |
| 10:00-14:00 | Main sightseeing |
| 14:00-17:00 | Siesta, lunch, rest |
| 17:00-21:00 | Second sightseeing wave |
| 21:00-00:00 | Tapas, dinner |
| 00:00+ | Nightlife (if inclined) |

---

## Money-Saving Tips

### Free Things
- **Plaza de Espana** — All day
- **Walking Santa Cruz** — Endless
- **Cathedral** — Monday 16:30-18:00
- **Alcazar** — Limited free slots (check schedule)
- **Museo de Bellas Artes** — Free for EU citizens
- **Parks** — All free
- **River walk** — Beautiful, free
- **Markets** — Browsing free, buying cheap

### Budget Hacks
- **Menu del dia** — EUR 10-15 lunch deal
- **Free tapas bars** — Macarena area
- **Supermarket wine** — EUR 3-5 excellent bottles
- **Walking** — No transport costs needed
- **Water fountains** — Refill bottles, safe water
- **Vermouth hour** — Cheaper than evening drinks
- **Morning attractions** — Avoid afternoon heat costs (AC cafes)

### Things That Feel Expensive But Aren't
- **Good jamon** — EUR 8-12 for quality tapa
- **Flamenco** — EUR 20-35 for decent show
- **Sherry** — EUR 2-3 for excellent fino

---

## Tourist Traps

### Avoid

| Trap | Why | Alternative |
|------|-----|-------------|
| Las Ramblas-style restaurants | 3x price, bad food | Walk 2 blocks away |
| Cathedral area restaurants | Tourist menus | Alfalfa, El Rinconcillo |
| Flamenco with dinner | Overpriced, rushed | Show only, eat elsewhere |
| Horse carriage | EUR 50+, not worth it | Walk (better) |
| Tour bus | Limited value | Walking tour or self-guide |
| Airport taxi negotiation | Should be EUR 23 fixed | Use meter or FreeNow |

### How to Spot a Tourist Trap
- Photos of food outside
- "Tourist menu" sign
- Hawkers pulling you in
- Empty at 22:00
- Reviews mentioning "disappointed"

---

## Cultural Notes

### Greetings
- **Two kisses** — Standard greeting (cheeks, not lips)
- **"Hola"** — Start every interaction
- **Eye contact** — More than northern Europe
- **Don't rush** — Pace is slower

### Eating Culture
- **Lunch is main meal** — Often 3 courses
- **Dinner is lighter** — Or just tapas
- **Sharing** — Raciones meant for table
- **Standing at bar** — Totally normal, often cheaper
- **No tipping required** — Round up if excellent

### Social Norms
- **Late everything** — Adjust expectations
- **Loud conversation** — Normal, not rude
- **Physical closeness** — More than Anglo cultures
- **Dress sense** — Smart casual, no gym clothes for dinner

---

## Practical Survival

### Phone/Internet
- **EU roaming** — Works if you have EU SIM
- **Local SIM** — Digi, Lycamobile cheap
- **WiFi** — Hotels, cafes, plazas

### Water
- **Tap water** — Safe to drink
- **Hot tap water in summer** — Let it run first
- **Fountains** — Throughout city, use them

### Toilets
- **Bars** — Buy small drink, use toilet
- **Shopping centers** — Free
- **Museums** — Free with entry
- **Public** — Rare, use bar strategy

### Electricity
- **220V, Type C/F plugs**
- **Adaptor** — UK/US visitors need one

### Language
- **English** — Limited outside tourist core
- **Spanish basics** — Essential
- **Google Translate** — Very helpful
- **Sevillano accent** — Don't worry if you don't understand, they speak fast

---

## Health and Safety

### Heat (Summer)
- **Hydrate constantly**
- **Sunscreen mandatory**
- **Indoor 12:00-18:00**
- **Hat essential**
- **Know heat exhaustion signs**

### Pickpockets
- **Front pocket/crossbody bag**
- **Beware crowds** — Cathedral, metro
- **Terrace bags** — On lap, not chair
- **Phone awareness** — Don't flash it

### Medical
- **Pharmacy (Farmacia)** — For minor issues
- **112** — Emergency number
- **Travel insurance** — Recommended
- **EHIC** — EU citizens bring card

---

## Day Trips

### Close (1 Hour)

| Destination | Transport | Time | Highlights |
|-------------|-----------|------|------------|
| **Italica** | Bus | 30 min | Roman ruins, amphitheater |
| **Carmona** | Bus | 40 min | Historic town, parador |
| **Jerez** | Train | 1h | Sherry bodegas, horses |
| **Cadiz** | Train | 1.5h | Beach, old town, seafood |

### Medium (1.5-2.5 Hours)

| Destination | Transport | Time | Highlights |
|-------------|-----------|------|------------|
| **Cordoba** | Train (AVE) | 45 min | Mezquita (book ahead) |
| **Ronda** | Car/bus | 1.5h | Gorge, white village |
| **Granada** | Train | 2.5h | Alhambra (book months ahead!) |
| **Malaga** | Train | 2h | Picasso, beach |

### Beaches

| Beach | Distance | Notes |
|-------|----------|-------|
| **Matalascanas** | 1h drive | Closest, can be crowded |
| **Mazagon** | 1.5h | Quieter option |
| **Cadiz beaches** | 1.5h train | Worth the trip |
| **Tarifa** | 2h | Wind, kiting, Morocco ferry |

---

## Day Trip Details

### Cordoba (Must-Do)
- **Train**: 45 min AVE, EUR 20-40
- **Mezquita**: Book ahead (not as bad as Alhambra)
- **Jewish Quarter**: Walking around
- **Patios**: May festival, otherwise still pretty
- **Day trip**: Easy, leave morning, back evening

### Ronda (Dramatic)
- **Best by car**: 1.5h, scenic drive
- **Bus**: Longer, less flexible
- **Puente Nuevo**: The famous bridge
- **Combine with**: White villages (Zahara, Grazalema)
- **Day trip**: Full day needed

### Granada (Plan Ahead)
- **Train**: 2.5h, EUR 25-40
- **Alhambra**: Book 2-3 MONTHS ahead
- **Day trip possible**: Tiring but doable
- **Overnight better**: More relaxed
- **Without Alhambra tickets**: Don't go specifically for Granada

### Jerez (Easy Half-Day)
- **Train**: 1h, EUR 15-25
- **Bodega tour**: Book ahead (Tio Pepe, Gonzalez Byass)
- **Sherry tasting**: The point of visiting
- **Horses**: Royal Andalusian School (shows certain days)
- **Combine with**: Cadiz afternoon

### Cadiz (Beach Day)
- **Train**: 1.5h, EUR 15-25
- **Old town**: Beautiful, walkable
- **Beaches**: La Caleta, others
- **Seafood**: Fresh, excellent
- **Full day**: Leave early, return late

---

## Packing Tips

### All Year
- Comfortable walking shoes
- Layers (AC vs outside)
- Sunglasses
- Day bag

### Summer (Essential)
- Lightest clothes possible
- Multiple outfit changes (sweat)
- Hat
- Sunscreen
- Refillable water bottle
- Portable fan

### Winter
- Light jacket
- Sweater
- Normal shoes
- Optional umbrella

### Events
- **Semana Santa**: Dark/respectful clothing
- **Feria**: Flamenco dress (women) or nice clothes

---

## Photography Tips

### Best Light
- **Morning**: 07:30-09:30 (monuments without crowds)
- **Golden hour**: 18:30-20:30 (varies by season)
- **Blue hour**: Just after sunset (Plaza Espana)

### Best Spots
- Plaza de Espana (any time, sunset best)
- Alcazar gardens
- Santa Cruz streets (morning)
- Triana bridge (sunset)
- Setas rooftop (sunset)
- Giralda views from rooftop bars

### Drone
- Illegal in city center
- Legal outside populated areas
- Don't risk it


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "seville",
  "displayName": "Seville",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771762010799,
    "commit": "https://github.com/openclaw/skills/commit/53a7b6adb855356fa916dfdf9868e538dfa0e655"
  },
  "history": []
}
```

