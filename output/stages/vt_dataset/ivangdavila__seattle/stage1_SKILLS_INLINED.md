---
name: Seattle
slug: seattle
version: 1.0.0
homepage: https://clawic.com/skills/seattle
description: Navigate Seattle as visitor, resident, or tech worker with neighborhoods, transport, costs, weather, and local insights.
metadata: {"clawdbot":{"emoji":"🌲","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks about Seattle for any purpose: visiting, moving, working in tech, studying, or enjoying Pacific Northwest lifestyle. Agent provides practical neighborhood, transport, cost, and lifestyle guidance.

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
| Downtown and Belltown | `neighborhoods-downtown.md` |
| Capitol Hill and Central District | `neighborhoods-central.md` |
| Queen Anne and Magnolia | `neighborhoods-queen-anne.md` |
| Ballard, Fremont, Wallingford | `neighborhoods-north.md` |
| Eastside (Bellevue, Kirkland, Redmond) | `neighborhoods-eastside.md` |
| South Seattle | `neighborhoods-south.md` |
| **Food** | |
| Overview and dining scene | `food-overview.md` |
| Local specialties (seafood, coffee) | `food-local.md` |
| International cuisine | `food-international.md` |
| Best areas for dining | `food-areas.md` |
| Practical (apps, grocery, dietary) | `food-practical.md` |
| **Practical** | |
| Moving and settling | `resident.md` |
| Transport (car vs transit reality) | `transport.md` |
| Cost of living | `cost.md` |
| Safety | `safety.md` |
| Weather (myth vs reality) | `climate.md` |
| Local services | `local.md` |
| **Career** | |
| Tech industry and salaries | `tech.md` |
| Startups and funding | `startup.md` |
| Students | `student.md` |
| Remote workers | `remote.md` |

## Core Rules

### 1. Identify User Context First
- **Role**: Tourist, resident, tech worker, student, outdoor enthusiast
- **Timeline**: Short visit, planning to move, already there
- Load relevant auxiliary file for details

### 2. Weather Reality
The Seattle rain reputation is exaggerated but the grey is real.

| Myth | Reality |
|------|---------|
| "Rains constantly" | 37 inches/year (less than NYC, Miami, Atlanta) |
| "Need umbrella always" | Light drizzle, locals rarely use umbrellas |
| "Always cloudy" | TRUE: 200+ overcast days/year |
| "No summer" | Jul-Sep is gorgeous (70-80F, sunny, dry) |

**Seasonal affective disorder is real.** Many residents use light therapy lamps October-March.

### 3. No State Income Tax
Washington has NO state income tax. This is a major draw for tech workers.
- California tech workers save 10-13% moving to Seattle
- Trade-off: Higher sales tax (10.25% in Seattle)
- Trade-off: Property taxes moderate but rising

### 4. Reference Data

| Item | Range |
|------|-------|
| 1BR rent (Capitol Hill) | $1,800-2,400/month |
| 1BR rent (Eastside) | $2,200-3,000/month |
| Senior SWE salary (L6) | $350K-500K total comp |
| Coffee (specialty) | $5-7 |
| Light rail monthly pass | $99 |
| Median home price | $850K |

### 5. Tech Hub Reality
Seattle metro is one of the top 3 tech hubs in the US.

| Company | Location | Notes |
|---------|----------|-------|
| Amazon | South Lake Union | HQ, 50K+ employees in Seattle |
| Microsoft | Redmond | HQ, massive campus |
| Meta | Bellevue | Large office, growing |
| Google | Kirkland, Seattle | Multiple offices |
| Apple | Seattle | Growing presence |

**Eastside vs Seattle:** Microsoft people live on Eastside (Bellevue, Kirkland, Redmond). Amazon people live in Seattle proper. The commute across Lake Washington is painful.

### 6. Neighborhood Matching

| Profile | Best Areas |
|---------|------------|
| Young tech (Amazon) | Capitol Hill, South Lake Union, Ballard |
| Young tech (Microsoft) | Bellevue, Kirkland, Redmond |
| Families | Eastside, West Seattle, North Seattle |
| Nightlife and culture | Capitol Hill |
| Hip and artsy | Fremont, Ballard |
| Quiet and nature | Magnolia, Queen Anne |
| Budget-conscious | South Seattle, Beacon Hill |

### 7. Transit is Improving
Seattle was car-dependent but light rail is changing that.

| Mode | Reality |
|------|---------|
| Light rail | Expanding rapidly, now reaches airport and Northgate |
| Buses | Extensive, reliable, free downtown (sometimes) |
| Car | Still needed for suburbs, Eastside, outdoor trips |
| Bike | Growing infrastructure, hilly but e-bikes help |

See `transport.md` for detailed breakdown.

## Seattle-Specific Traps

- **"It rains all the time"** - No. It's grey and drizzly, not heavy rain. Bring layers, not umbrella.
- **Underestimating the grey** - 200+ overcast days. SAD is real. Budget for light therapy.
- **Thinking Seattle = Eastside** - They're different worlds. 520/I-90 bridge traffic is brutal.
- **Skipping Pike Place morning** - Go at 9am. By noon it's tourist chaos.
- **Ignoring the Eastside** - Bellevue is a legit city now with great dining and safer feel.
- **Summer FOMO** - Everyone disappears to mountains/islands Jul-Sep. Book ahead.
- **Forgetting layers** - Morning fog, midday sun, evening chill. Layer up.
- **Capitol Hill = party only** - It's also the best walkable urban neighborhood.
- **Passive-aggressive locals** - "Seattle Freeze" is real. Making friends takes effort.

## Outdoor Context

Seattle's biggest draw is nature access. Within 1-3 hours:

| Destination | Distance | Best For |
|-------------|----------|----------|
| Mt. Rainier | 2h | Hiking, views |
| Olympic National Park | 2-3h | Rainforest, coast |
| San Juan Islands | 2h + ferry | Kayaking, orcas |
| Snoqualmie Falls | 30min | Easy day trip |
| Crystal Mountain | 2h | Skiing |
| North Cascades | 2-3h | Remote wilderness |

**REI flagship** is in Seattle for a reason. Outdoor gear is a lifestyle here.

## Coffee Culture

Seattle invented modern coffee culture (Starbucks, 1971). But locals drink at:

| Type | Examples |
|------|----------|
| Third-wave roasters | Victrola, Elm, Slate, Milstead |
| Classic Seattle | Caffe Vita, Espresso Vivace |
| Everywhere | Independent shops on every block |

**Ordering tip:** Just say what you want. No judgment. But expect baristas to care about their craft.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `travel` — trip planning and logistics
- `dubai` — another city guide
- `negotiate` — salary and offer discussions

## Feedback

- If useful: `clawhub star seattle`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### climate.md

# Weather and Climate - Seattle

## The Myth vs Reality

| Myth | Reality |
|------|---------|
| "Rains all the time" | 37 inches/year (less than NYC, Miami, Atlanta) |
| "Need umbrella always" | Light drizzle — locals rarely use umbrellas |
| "Always cold" | Mild — rarely below freezing, rarely above 85F |
| "Always cloudy" | TRUE — 200+ overcast days per year |
| "No summer" | FALSE — Jul-Sep is gorgeous |

**The grey is real.** The rain reputation is exaggerated.

---

## Monthly Breakdown

| Month | Avg High | Avg Low | Rain | Notes |
|-------|----------|---------|------|-------|
| Jan | 47F | 37F | 5.1" | Grey, dark |
| Feb | 50F | 38F | 3.6" | Still grey |
| Mar | 54F | 40F | 3.5" | Starting to improve |
| Apr | 59F | 43F | 2.6" | Spring arriving |
| May | 65F | 49F | 2.0" | Nice! |
| Jun | 70F | 53F | 1.5" | Getting good |
| Jul | 76F | 57F | 0.8" | Best month |
| Aug | 76F | 57F | 1.0" | Still great |
| Sep | 70F | 53F | 1.6" | Excellent |
| Oct | 60F | 47F | 3.2" | Turning grey |
| Nov | 51F | 40F | 5.4" | Grey begins |
| Dec | 46F | 36F | 5.2" | Dark, wet |

---

## Seasonal Reality

### Winter (November - February)
- **Grey, dark, drizzly**
- Sunrise: 8am, Sunset: 4:30pm (December)
- Rain is light but constant
- Snow rare (1-2 days/year usually)
- SAD (Seasonal Affective Disorder) is real

**Survival tips:**
- Light therapy lamp ($30-50, worth it)
- Vitamin D supplements
- Indoor activities planned
- Escape trips to sunnier places
- Accept it and layer up

### Spring (March - May)
- **Improving but variable**
- Cherry blossoms late March (UW campus)
- Still rainy but more sun breaks
- Temperatures mild
- Great for tulip festival (April)

### Summer (June - September)
- **Glorious**
- Sunny, dry, 70-85F
- Everyone goes outside
- Mountains are accessible
- Book ahead for everything
- Best time to visit/move

**Summer reality:**
- Locals treasure every sunny day
- Outdoor events everywhere
- Traffic to mountains/beaches
- Best hiking season
- Ferries crowded

### Fall (September - October)
- **Beautiful transition**
- Often sunny into October
- Leaves change
- Good hiking weather
- Rain starts late October

---

## Microclimates

Seattle area has distinct microclimates:

| Area | Tendency |
|------|----------|
| Downtown | Slightly warmer, wind tunnels |
| Capitol Hill | Similar to downtown |
| Ballard | Slightly cooler (near water) |
| West Seattle | More fog |
| Eastside | Slightly warmer, more sun |
| Mountains | Much colder, more rain |

**Rule:** Eastside often clearer than Seattle, especially in fall/spring.

---

## What to Wear

### Year-Round
- **Layers** — Essential
- **Waterproof shell** — Not umbrella
- **Comfortable walking shoes**

### By Season

**Winter:**
- Rain jacket (not umbrella)
- Layers (fleece, sweater)
- Waterproof shoes/boots
- Hat and gloves (occasionally)

**Summer:**
- Light layers (mornings cool)
- Sunglasses
- Sunscreen (UV strong)
- Shorts and t-shirts by afternoon

---

## Dealing with the Grey

### Seasonal Affective Disorder (SAD)
Very common in Seattle. Symptoms:
- Low energy
- Sleeping more
- Mood changes
- Carb cravings

### What Helps
1. **Light therapy lamp** — 10,000 lux, 30 min morning
2. **Vitamin D** — Most Seattleites are deficient
3. **Exercise** — Even indoors
4. **Go outside anyway** — Daylight helps even if cloudy
5. **Escape trips** — Weekend in California
6. **Embrace hygge** — Cozy indoor activities

### When Sunny
- **Drop everything** — Go outside
- Sunny days are precious
- Check forecast obsessively
- Be flexible with plans

---

## Weather Apps

| App | Best For |
|-----|----------|
| Dark Sky (defunct) | Was the best |
| Apple Weather | Good hourly |
| Weather Underground | Hyperlocal |
| Windy | Mountain/outdoor planning |

---

## Outdoor Activity Windows

| Activity | Best Months |
|----------|-------------|
| Hiking (lowland) | Year-round (trails muddy winter) |
| Hiking (alpine) | July-September |
| Skiing | December-April |
| Kayaking | May-September |
| Beach days | July-August |
| Running | Year-round |

---

## Extreme Weather Events

### Heat Waves
- Rare but happening more
- 2021: Hit 108F (extreme outlier)
- AC not standard in older buildings
- Cooling centers open

### Snow
- 1-3 times per year usually
- City shuts down (not equipped)
- Hills become impossible
- Work from home expected

### Wildfire Smoke
- Not local but drifts from Eastern WA
- August-September worst
- Check AQI (air quality index)
- Stay inside on bad days
- N95 masks help

### Wind Storms
- Occasional fall/winter
- Power outages possible
- Trees down (old growth areas)
- Generally not dangerous

---

## Climate Change Impact

- Summers getting hotter
- Heat waves more common
- Wildfire smoke worse
- Still grey in winter
- Snow less frequent
- Overall: becoming more extreme

### cost.md

# Cost of Living - Seattle

## Overview

Seattle is expensive but not SF/NYC level. The trade-off: **no state income tax**.

### Quick Comparison

| City | Cost Index | Notes |
|------|------------|-------|
| NYC | 187 | Baseline expensive |
| SF | 179 | Very expensive |
| Seattle | 149 | Expensive |
| LA | 146 | Similar to Seattle |
| Austin | 103 | Much cheaper |
| US Average | 100 | Baseline |

---

## Housing

### Rent (Monthly)

| Type | Seattle | Eastside |
|------|---------|----------|
| Studio | $1,400-1,800 | $1,600-2,000 |
| 1BR | $1,800-2,400 | $2,200-3,000 |
| 2BR | $2,400-3,200 | $2,800-3,800 |
| 3BR | $3,000-4,500 | $3,500-5,000 |

### By Neighborhood (1BR)

| Neighborhood | Range |
|--------------|-------|
| Capitol Hill | $1,800-2,400 |
| Ballard | $1,700-2,200 |
| South Lake Union | $2,200-3,000 |
| Beacon Hill | $1,400-1,900 |
| U-District | $1,200-1,700 |
| Bellevue | $2,200-3,200 |
| Kirkland | $2,000-2,800 |

### Buying (Median Prices)

| Type | Seattle | Eastside |
|------|---------|----------|
| Condo | $500K | $600K |
| Single Family | $850K | $1.2M |
| Townhouse | $700K | $900K |

### Hidden Costs
- First + last + deposit common
- Parking: $150-300/month extra
- Pet deposit: $200-500
- Pet rent: $25-50/month
- Utilities usually not included

---

## Taxes

### The Big Win: No State Income Tax
Washington has NO state income tax. This is huge.

| CA Income Tax | WA Income Tax | Annual Savings on $200K |
|---------------|---------------|------------------------|
| ~11% | 0% | ~$22,000 |

### Other Taxes
| Tax | Rate |
|-----|------|
| Sales tax (Seattle) | 10.25% |
| Property tax | ~1% of value |
| Car tabs | $100-200/year |
| B&O tax (businesses) | Varies |

### Net Effect
For high earners, Seattle often cheaper than CA after tax savings, despite similar housing costs.

---

## Transportation

### With Car

| Expense | Monthly |
|---------|---------|
| Car payment | $300-600 |
| Insurance | $100-200 |
| Gas | $100-200 |
| Parking | $0-300 |
| Maintenance | $50-100 |
| **Total** | **$550-1,400** |

### Without Car

| Expense | Monthly |
|---------|---------|
| ORCA pass | $99 |
| Uber/Lyft (occasional) | $100-200 |
| Car share (Zipcar) | $50-100 |
| **Total** | **$250-400** |

---

## Food

### Groceries (Monthly, Single Person)

| Style | Cost |
|-------|------|
| Budget (Trader Joe's, cooking) | $300-400 |
| Average | $400-500 |
| Whole Foods shopper | $600-800 |

### Eating Out

| Meal Type | Cost Per Person |
|-----------|-----------------|
| Coffee | $4-7 |
| Fast casual lunch | $12-18 |
| Casual dinner | $20-35 |
| Nice dinner | $50-80 |
| Fine dining | $100-200+ |

### Monthly Food Budget

| Style | Cost |
|-------|------|
| Cook mostly, occasional dining | $500-700 |
| Mix of cooking and eating out | $800-1,000 |
| Eat out frequently | $1,200-1,800 |

---

## Utilities

| Utility | Monthly |
|---------|---------|
| Electricity | $50-100 |
| Gas (if applicable) | $30-60 |
| Water/sewer | $50-80 (often in rent) |
| Garbage | $40-60 (often in rent) |
| Internet | $60-100 |
| Phone | $50-100 |
| **Total** | **$200-400** |

---

## Healthcare

### With Employer Insurance
- Premium: $100-400/month (your share)
- Typical deductible: $500-2,000
- Copays: $20-50

### Without Employer
- ACA plans: $300-600/month
- Deductibles vary widely
- Washington Healthplanfinder for marketplace

---

## Entertainment

| Activity | Cost |
|----------|------|
| Movie ticket | $14-18 |
| Concert (mid-tier) | $50-150 |
| Seahawks game | $100-300 |
| Gym membership | $30-100/month |
| Skiing (day) | $100-150 |
| Museum entry | $15-25 |

### Free Activities
- Hiking (most trailheads free)
- Parks (all free)
- Beaches (free)
- Many museums (free days)
- Farmers markets (browsing)

---

## Monthly Budget Examples

### Young Professional (Single)

| Category | Budget |
|----------|--------|
| Rent (1BR Capitol Hill) | $2,000 |
| Utilities | $150 |
| Transit | $100 |
| Groceries | $400 |
| Eating out | $400 |
| Entertainment | $200 |
| Phone | $80 |
| Health insurance | $150 |
| Savings | $500 |
| **Total** | **$3,980** |

**Income needed:** $80K+ comfortable

### Couple (No Kids)

| Category | Budget |
|----------|--------|
| Rent (2BR) | $2,800 |
| Utilities | $200 |
| Car | $600 |
| Groceries | $600 |
| Eating out | $500 |
| Entertainment | $300 |
| Phones | $150 |
| Health insurance | $300 |
| Savings | $1,000 |
| **Total** | **$6,450** |

**Income needed:** $140K+ household

### Family (2 Kids)

| Category | Budget |
|----------|--------|
| Rent/mortgage (3BR) | $4,000 |
| Utilities | $300 |
| Two cars | $1,000 |
| Groceries | $1,000 |
| Eating out | $400 |
| Childcare | $3,000 |
| Activities | $300 |
| Health insurance | $500 |
| Savings | $1,000 |
| **Total** | **$11,500** |

**Income needed:** $200K+ household

---

## Salary Expectations

### Tech (Total Compensation)

| Level | Range |
|-------|-------|
| New grad | $150-180K |
| Mid-level (L4) | $200-300K |
| Senior (L5) | $300-400K |
| Staff (L6) | $400-600K |
| Principal+ | $600K+ |

### Other Industries

| Role | Range |
|------|-------|
| Nurse | $80-120K |
| Teacher | $60-90K |
| Marketing Manager | $90-140K |
| Finance | $100-200K |
| Legal | $150-300K |

---

## Money-Saving Tips

1. **Skip the car** in urban Seattle
2. **Roommates** still common for young professionals
3. **Beacon Hill, Columbia City** cheaper than Capitol Hill
4. **Happy hour** dining
5. **Outdoor activities** (mostly free)
6. **Cook more** (eating out expensive)
7. **Employer transit benefits** (many offer)
8. **Compare neighborhoods** carefully

### food-areas.md

# Best Dining Areas - Seattle

## Capitol Hill

**Best for:** Date nights, variety, walkable dining

### Character
- Most restaurant-dense neighborhood
- Every cuisine represented
- Casual to upscale
- Great bar scene too

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Altura | Italian | $$$$ |
| Stateside | Vietnamese | $$$ |
| Ba Bar | Vietnamese | $$ |
| Sitka and Spruce | PNW | $$$ |
| Oddfellows | Brunch | $$ |
| Momiji | Japanese | $$ |

### Best Blocks
- Pike/Pine corridor
- Broadway (more casual)
- 15th Ave E (quieter)

---

## Ballard

**Best for:** Breweries, nice dinners, established scene

### Character
- Restaurants and breweries
- Slightly older crowd than Cap Hill
- Nordic heritage shows in some spots
- Sunday farmers market

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| The Walrus and the Carpenter | Seafood | $$$ |
| Stoneburner | Mediterranean | $$$ |
| La Carta de Oaxaca | Mexican | $$ |
| Bastille | French | $$$ |
| Pestle Rock | Thai | $$ |
| Reuben's Brews | Beer | $ |

### Best Blocks
- Ballard Ave (historic heart)
- NW Market St (main drag)

---

## International District

**Best for:** Asian cuisines, cheap eats

### Character
- Chinese, Vietnamese, Japanese, Filipino
- Most authentic Asian food
- Lower prices than elsewhere
- Uwajimaya is essential

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Jade Garden | Dim Sum | $$ |
| Pho Bac | Vietnamese | $ |
| Tamarind Tree | Vietnamese | $$ |
| Maneki | Japanese | $$$ |
| Uwajimaya Food Court | Various | $ |
| Dough Zone | Dumplings | $$ |

### Best For
- Dim sum (weekend mornings)
- Pho (anytime)
- Asian groceries (Uwajimaya)

---

## Fremont/Wallingford

**Best for:** Casual neighborhood dining, brunch

### Character
- Less scene, more neighborhood
- Good brunch spots
- Quirky Fremont vibe
- Families welcome

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Joule | Korean fusion | $$$ |
| Milstead Coffee | Coffee | $ |
| Revel | Korean | $$$ |
| Paseo | Cuban sandwiches | $$ |
| Eve | Cocktail bar | $$ |

---

## Belltown

**Best for:** Pre-dinner drinks, late-ish dining

### Character
- Restaurant row on 2nd Ave
- More nightlife-adjacent
- Some classics, some trendy
- Can be loud

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Serious Pie | Pizza | $$ |
| Shiro's | Sushi | $$$$ |
| Dahlia Lounge | PNW | $$$ |
| El Gaucho | Steakhouse | $$$$ |
| Bathtub Gin | Cocktails | $$ |

---

## Queen Anne

**Best for:** Pre-show dining (Seattle Center nearby)

### Character
- Split: Lower is urban, Upper is residential
- Some destination restaurants
- Good for convenience

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Canlis | PNW | $$$$ |
| How to Cook a Wolf | Italian | $$$ |
| Toulouse Petit | Cajun/Brunch | $$ |
| Dick's Drive-In | Burgers | $ |

---

## South Lake Union

**Best for:** Weekday lunch, Amazon workers

### Character
- New, corporate feeling
- Good lunch options
- Dinner is quieter
- Walk to Capitol Hill for better variety

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Mamnoon Street | Middle Eastern | $$ |
| Re:public | Various | $$ |
| Portage Bay Cafe | Brunch | $$ |

---

## Bellevue (Eastside)

**Best for:** Asian cuisines, upscale chains

### Character
- Best Asian food often here
- More parking than Seattle
- Mall-adjacent dining
- Growing independent scene

### Top Picks

| Restaurant | Cuisine | Price |
|------------|---------|-------|
| Din Tai Fung | Taiwanese | $$ |
| Facing East | Taiwanese | $$ |
| John Howie Steak | Steakhouse | $$$$ |
| Fern Thai | Thai | $$ |

---

## By Cuisine (Best Area)

| Cuisine | Go To |
|---------|-------|
| Seafood | Ballard, Downtown |
| Vietnamese | International District |
| Chinese | ID, Bellevue |
| Japanese | Capitol Hill, ID |
| Korean | Bellevue, Federal Way |
| Thai | Ballard, Capitol Hill |
| Mexican | Ballard, Georgetown |
| Italian | Capitol Hill |
| Brunch | Capitol Hill, Fremont |
| Coffee | Capitol Hill |
| Beer | Ballard |

---

## By Occasion

| Occasion | Neighborhood | Suggestions |
|----------|--------------|-------------|
| First date | Capitol Hill | Ba Bar, Sitka and Spruce |
| Anniversary | Queen Anne | Canlis |
| Business dinner | Belltown | El Gaucho |
| Friends catching up | Ballard | Stoneburner, Walrus |
| Family dinner | Eastside | Din Tai Fung |
| Late night | Capitol Hill | 24-hour spots limited |
| Brunch | Capitol Hill | Oddfellows, Skillet |
| Quick lunch | Any | Teriyaki shop |

### food-international.md

# International Cuisine - Seattle

## Vietnamese

Seattle has excellent Vietnamese food, especially pho.

### Best Pho

| Restaurant | Location | Notes |
|------------|----------|-------|
| Pho Bac | International District | The original, cash only |
| Tamarind Tree | ID | Upscale, great happy hour |
| Ba Bar | Capitol Hill | Modern, full menu |
| Stateside | Capitol Hill | Trendy, cocktails |

### Beyond Pho
- **Banh mi:** Seattle has good options everywhere
- **Bun:** Vermicelli bowls common
- **Banh xeo:** Crispy crepes

---

## Chinese

Strong Chinese community, especially in ID and Eastside.

### Dim Sum

| Restaurant | Location | Style |
|------------|----------|-------|
| Jade Garden | ID | Cart service, classic |
| Harbor City | ID | Large, popular |
| Din Tai Fung | Multiple | Not dim sum but excellent |

### Regional Chinese

| Restaurant | Location | Region/Style |
|------------|----------|--------------|
| Sichuanese Cuisine | Multiple | Sichuan |
| Xi'an Noodles | U-District | Xi'an, hand-pulled noodles |
| Facing East | Bellevue | Taiwanese |
| Seven Stars Pepper | ID | Sichuan |

---

## Korean

Significant Korean population, especially Eastside.

### Korean BBQ

| Restaurant | Location | Notes |
|------------|----------|-------|
| Girin | Capitol Hill | Upscale |
| Kkoki | Bellevue | Traditional |
| Seoul Tofu | Federal Way | Hot pots |

### Korean Fried Chicken (KFC)

| Restaurant | Location | Notes |
|------------|----------|-------|
| Bonchon | Multiple | Chain but good |
| Pelicana | Federal Way | Authentic |
| Ezell's | Multiple | Not Korean but famous |

---

## Japanese

Strong Japanese food scene.

### Sushi

| Restaurant | Price | Notes |
|------------|-------|-------|
| Shiro's | $$$$ | Legendary omakase |
| Sushi Kashiba | $$$$ | Chef Shiro's new spot |
| Umi Sake House | $$$ | Good value |
| Maneki | $$$ | Historic, izakaya too |
| Kisaku | $$ | Neighborhood spot |

### Ramen

| Restaurant | Location | Style |
|------------|----------|-------|
| Yoroshiku | Wallingford | Excellent |
| Kizuki | Multiple | Chain but good |
| Ramen Danbo | Capitol Hill | Hakata style |
| Samurai Noodle | ID | Classic |

### Izakaya

| Restaurant | Location | Notes |
|------------|----------|-------|
| Maneki | ID | Historic |
| Taneda | U-District | Authentic |
| Japonessa | Multiple | Modern, sushi heavy |

---

## Thai

Solid Thai options throughout the city.

| Restaurant | Location | Notes |
|------------|----------|-------|
| Pestle Rock | Ballard | Northern Thai, spicy |
| Thai Tom | U-District | No frills, great |
| Pok Pok Wing | Capitol Hill | Famous wings |
| Kin Dee | Capitol Hill | Upscale Thai |

---

## Indian

Growing Indian food scene.

| Restaurant | Location | Notes |
|------------|----------|-------|
| Nirmal's | Pioneer Square | Upscale |
| Chaat House | Bellevue | Street food |
| Masala of India | Multiple | Buffet option |
| Tandoori Hut | Capitol Hill | Casual |

---

## Mexican

Decent but not Southwest/LA level.

| Restaurant | Location | Notes |
|------------|----------|-------|
| La Carta de Oaxaca | Ballard | Oaxacan, upscale |
| Tacos Chukis | Capitol Hill | Street style |
| El Camion | Multiple (trucks) | Authentic trucks |
| Fonda La Catrina | Georgetown | Good mole |

---

## Ethiopian/Eritrean

Seattle has a significant Ethiopian community.

| Restaurant | Location | Notes |
|------------|----------|-------|
| Cafe Selam | CD | Classic |
| Meskel | Capitol Hill | Good value |
| Adulis | Capitol Hill | Eritrean |

---

## Filipino

Growing scene with large Filipino population.

| Restaurant | Location | Notes |
|------------|----------|-------|
| Musang | Beacon Hill | Modern Filipino |
| Hood Famous Cafe | Beacon Hill | Baked goods |
| Inay's | Multiple | Classic |

---

## Mediterranean/Middle Eastern

| Restaurant | Location | Notes |
|------------|----------|-------|
| Mamnoon | Capitol Hill | Upscale Middle Eastern |
| Cafe Turko | Fremont | Turkish |
| Oasis | Multiple | Mediterranean |

---

## Fine Dining

| Restaurant | Cuisine | Price | Notes |
|------------|---------|-------|-------|
| Canlis | Pacific NW | $$$$ | The Seattle splurge |
| The Walrus and Carpenter | Seafood | $$$ | Oysters |
| Eden Hill | Tasting | $$$$ | Small, intimate |
| Altura | Italian | $$$$ | Excellent |
| Bateau | Steakhouse | $$$$ | Whole animal |

### food-local.md

# Local Specialties - Seattle

## Seafood

### Salmon
Seattle's signature. Multiple varieties:

| Type | Season | Flavor | Best Preparation |
|------|--------|--------|------------------|
| King (Chinook) | May-Sep | Richest, fattiest | Sashimi, grilled |
| Sockeye | Jun-Sep | Deep red, bold | Grilled, smoked |
| Coho (Silver) | Aug-Nov | Mild, versatile | Any preparation |
| Pink | Jul-Sep | Mildest | Canned, smoked |

**Where to eat:**
- Pike Place Fish Market (watch them throw)
- Ray's Boathouse (classic seafood)
- Westward (Mediterranean-influenced)
- The Walrus and the Carpenter (oysters too)

### Dungeness Crab
- Season: December-September
- Best months: Winter
- Preparation: Whole crab, cracked, butter

**Where to eat:**
- Taylor Shellfish Farms
- The Crab Pot (touristy but fun)
- Elliott's Oyster House

### Oysters
Washington is the largest oyster producer in the US. Local varieties:

| Oyster | Flavor Profile |
|--------|----------------|
| Kumamoto | Small, sweet, mild |
| Pacific | Large, creamy |
| Olympia | Tiny, metallic, rare |
| Shigoku | Crisp, clean, popular |

**Where to eat:**
- The Walrus and the Carpenter (essential)
- Taylor Shellfish Farms
- Westward
- Shuckers

### Geoduck (GOO-ee-duck)
- Giant clam native to PNW
- Looks weird, tastes clean/crunchy
- Mostly exported to Asia
- Try at sushi restaurants

---

## Seattle Teriyaki

**What is it?** Seattle-style teriyaki is a unique local cuisine created by Japanese-American immigrants. Not like Japanese teriyaki.

**Characteristics:**
- Sweet soy-based glaze
- Chicken or beef
- Served with rice and salad
- Cheap, fast, filling

**It's everywhere.** Nearly every neighborhood has a teriyaki shop.

**Classic spots:**
- Toshi's Teriyaki (original)
- Yasuko's Teriyaki
- Any neighborhood spot

---

## Coffee Culture

Seattle invented modern coffee culture.

### Third-Wave Roasters

| Roaster | Location | Known For |
|---------|----------|-----------|
| Victrola | Capitol Hill | Institution |
| Stumptown | Multiple | Portland origin, strong here |
| Elm Coffee | Pioneer Square | Minimalist, excellent |
| Milstead | Fremont | Perfectionist |
| Slate | Ballard | Deconstructed espresso |
| Caffe Vita | Multiple | Local institution |
| Espresso Vivace | Capitol Hill | Legendary espresso |

### The Order
- Locals don't do complicated Starbucks orders
- Simple: espresso drinks, pour-overs
- No judgment, but simplicity is respected

### Coffee Culture Rules
1. **Starbucks** is for tourists and convenience
2. **Third-wave shops** are where locals go
3. **Espresso** quality matters
4. **Pour-over** is common and acceptable
5. **Meeting for coffee** is the default social activity

---

## Craft Beer

### Ballard Brewery District
15+ breweries within walking distance:

| Brewery | Known For |
|---------|-----------|
| Reuben's Brews | Hazies, variety |
| Stoup Brewing | Accessible, chill |
| Peddler Brewing | Bike-friendly |
| Lucky Envelope | Asian-inspired |
| Obec Brewing | Belgian styles |

### Other Notable Breweries

| Brewery | Location | Known For |
|---------|----------|-----------|
| Georgetown Brewing | Georgetown | Mass favorite, Manny's |
| Fremont Brewing | Fremont | Urban beer garden |
| Holy Mountain | Interbay | Funk, sours |
| Cloudburst | Multiple | Experimental |

### Beer Culture
- IPAs dominate (West Coast and hazy)
- Low-ABV options growing
- Food at breweries often excellent
- Dog-friendly spaces common

---

## Washington Wine

Often overlooked, Washington is the #2 wine producer in the US.

### Regions (2-3 hours from Seattle)

| Region | Known For |
|--------|-----------|
| Woodinville | Tasting rooms (30 min) |
| Walla Walla | Premium reds (4 hours) |
| Yakima Valley | Variety (2.5 hours) |
| Columbia Valley | Large, diverse |

### Woodinville Wine
- 100+ tasting rooms
- 30 minutes from Seattle
- Day trip easy
- Saturday = crowded

**Notable Woodinville:**
- Chateau Ste. Michelle (biggest)
- DeLille Cellars
- JM Cellars
- Efeste

### What to Drink
- **Cabernet Sauvignon** - WA does this well
- **Syrah** - Underrated strength
- **Riesling** - Excellent from WA
- **Red blends** - Common and good

---

## Dick's Drive-In

Local burger chain. Cheap, cash-only, no frills.

- **Order:** Dick's Deluxe or Dick's Special
- **Price:** $3-5 burgers
- **Hours:** Late night open
- **Cash only**
- **Locations:** Capitol Hill, Wallingford, Queen Anne, others

**It's a Seattle institution.** Not gourmet, but beloved.

---

## Pike Place Market Food

### Must-Try
1. **Pike Place Chowder** - Award-winning clam chowder
2. **Piroshky Piroshky** - Russian pastries
3. **Beecher's Cheese** - Mac and cheese, fresh curds
4. **Ellenos Yogurt** - Greek yogurt
5. **Daily Dozen Donuts** - Mini donuts

### Skip
- Original Starbucks (same coffee, long line)
- Generic tourist restaurants

### Pro Tips
- Go early (9am) for fewer crowds
- Explore lower levels
- Cash helpful at small vendors

### food-overview.md

# Food Overview - Seattle

## What Makes Seattle Food Special

### The Strengths

1. **Seafood** - Fresh from Puget Sound and Alaska
   - Salmon (king, sockeye, coho)
   - Dungeness crab
   - Oysters (local varieties)
   - Geoduck (local specialty)
   - Halibut, black cod

2. **Coffee Culture** - Birthplace of modern coffee
   - Starbucks started here (1971)
   - Third-wave roasters everywhere
   - Locals are serious about coffee

3. **Asian Cuisine** - Large Asian population means authentic food
   - Vietnamese (excellent pho)
   - Chinese (dim sum, regional)
   - Korean (BBQ, fried chicken)
   - Japanese (sushi, ramen, izakaya)
   - Thai (solid options)
   - Filipino (growing scene)

4. **Pacific Northwest Cuisine** - Farm-to-table before it was trendy
   - Local ingredients focus
   - Seasonal menus
   - Foraging culture
   - Wine from Washington state

5. **Craft Beer** - Brewery culture strong
   - Ballard has 15+ breweries
   - Local hops from Yakima
   - Everything from IPAs to sours

### The Weaknesses

| Cuisine | Reality |
|---------|---------|
| Mexican | Decent but not LA/Texas level |
| BBQ | Improving but not Southern quality |
| Pizza | Good spots but not NYC |
| Southern | Limited options |
| Middle Eastern | Growing but not dominant |

---

## Price Ranges

| Level | Per Person | Examples |
|-------|------------|----------|
| Budget | $8-15 | Pho, tacos, Dick's, teriyaki |
| Casual | $20-35 | Most restaurants |
| Nice | $40-75 | Serious dining |
| Splurge | $100-200 | Canlis, fine dining |
| Omakase | $200-400 | High-end sushi |

**Tipping:** 20% standard. Some restaurants add service charge.

**Tax:** 10.25% (added to bill, not included in menu prices)

---

## Dining Trends

### Current Trends (2026)
- Service charges replacing tips (controversial)
- Filipino cuisine growing
- Natural wine bars
- Omakase sushi experiences
- Korean fried chicken obsession

### Classic Seattle
- Teriyaki (uniquely Seattle-style)
- Coffee dates over bar dates
- Casual over formal
- Happy hour culture

---

## Restaurant Culture

### Reservations
- **Need them:** Popular restaurants, weekends
- **Apps:** Resy, OpenTable, Tock
- **Walk-in friendly:** Most casual spots

### Hours
- Lunch: 11am-2pm
- Dinner: 5pm-10pm typical
- Late night: Limited options (not NYC)
- Sunday/Monday: Some restaurants closed

### Dress Code
- Very casual overall
- Even nice restaurants: "Pacific Northwest casual"
- You'll see tech workers in hoodies everywhere

---

## Food Halls and Markets

| Name | Location | Best For |
|------|----------|----------|
| Pike Place Market | Downtown | Iconic, seafood, produce |
| Melrose Market | Capitol Hill | Upscale, butcher, wine |
| The Armory | Seattle Center | Food court, families |
| Uwajimaya | International District | Asian grocery, food court |
| Capitol Hill Food Mart | Capitol Hill | Small but good |

---

## Delivery and Apps

| App | Coverage | Notes |
|-----|----------|-------|
| DoorDash | Everywhere | Most options |
| Uber Eats | Everywhere | Good coverage |
| Caviar | Urban core | Better restaurants |
| Amazon Fresh | Everywhere | Groceries |

**Fees are high.** Walking to pickup often worth it.

---

## Grocery Stores

| Store | Vibe | Price |
|-------|------|-------|
| QFC (Kroger) | Standard | $$ |
| Safeway | Standard | $$ |
| Trader Joe's | Cultish | $ |
| PCC | Co-op, organic | $$$ |
| Whole Foods | Amazon-owned | $$$ |
| Metropolitan Market | Upscale local | $$$$ |
| Uwajimaya | Asian | $$ |
| H Mart | Korean | $$ |

---

## Seasonality

| Season | Best Foods |
|--------|------------|
| Spring | Spot prawns, morels |
| Summer | Berries, stone fruit, salmon |
| Fall | Apples, mushrooms, Dungeness crab |
| Winter | Oysters, root vegetables, comfort food |

**Farmers markets:** Year-round at many locations. Sunday Ballard is biggest.

### food-practical.md

# Food Practical Guide - Seattle

## Reservations

### Need Reservations (Book Ahead)

| Restaurant | How Far | Platform |
|------------|---------|----------|
| Canlis | 2-4 weeks | Website |
| The Walrus | 1-2 weeks | Resy |
| Shiro's | 1-2 weeks | OpenTable |
| Eden Hill | 2+ weeks | Resy |
| Bateau | 1 week | Resy |

### Walk-In Usually Fine
- Most casual restaurants
- Capitol Hill bar-restaurants
- Dim sum (expect wait weekends)
- Breweries

### Apps
- **Resy** — Best restaurants use this
- **OpenTable** — Wider coverage
- **Yelp** — Reservations too now
- **Google** — Basic bookings

---

## Delivery

### Apps

| App | Best For | Fees |
|-----|----------|------|
| DoorDash | Most options | $3-5 + tips |
| Uber Eats | Wide coverage | $3-5 + tips |
| Caviar | Better restaurants | $5+ |
| Grubhub | Some exclusives | $3-5 |

### Tips
- Fees are high, pickup often worth it
- Check restaurant directly (sometimes cheaper)
- Amazon Prime gives Grubhub+ free
- Rain days = long wait times

---

## Tipping and Service Charges

### Standard
- **Tip:** 18-20% is standard
- **Service charge:** Some restaurants add 20% automatically
- **If service charge:** No additional tip expected

### Service Charge Restaurants
- Check bill carefully
- Usually noted on menu
- Common at higher-end spots
- Controversial but growing

---

## Dietary Restrictions

### Vegetarian/Vegan

Seattle is very vegetarian/vegan friendly.

| Restaurant | Type | Notes |
|------------|------|-------|
| Plum Bistro | Vegan | Capitol Hill institution |
| Cafe Flora | Vegetarian | Madison Valley classic |
| Araya's | Vegan Thai | Multiple locations |
| Veggie Grill | Fast casual | Chain but good |

**Most restaurants** have vegetarian options, many have vegan.

### Gluten-Free

| Restaurant | Notes |
|------------|-------|
| Niche | Gluten-free bakery |
| Flying Apron | Vegan + GF bakery |
| Most restaurants | Will accommodate |

### Halal

| Restaurant | Location |
|------------|----------|
| Marrakesh | Belltown |
| Mamnoon | Capitol Hill |
| Various | ID, Eastside |

### Kosher
- Limited options
- Some delis on Eastside
- Call ahead for most

---

## Grocery Stores

### Standard

| Store | Price | Best For |
|-------|-------|----------|
| QFC | $$ | Standard shopping |
| Safeway | $$ | Standard, some 24hr |
| Fred Meyer | $$ | Grocery + everything |
| Trader Joe's | $ | Cheap, specific items |
| Target | $$ | Basic groceries |

### Premium

| Store | Price | Best For |
|-------|-------|----------|
| PCC | $$$ | Organic, co-op |
| Whole Foods | $$$ | Selection, Amazon deals |
| Metropolitan Market | $$$$ | Upscale local |
| Central Co-op | $$$ | Capitol Hill, organic |

### Asian

| Store | Location | Best For |
|-------|----------|----------|
| Uwajimaya | ID, Bellevue | Everything Asian |
| H Mart | Multiple | Korean focus |
| 99 Ranch | Edmonds, Federal Way | Chinese focus |
| Viet Wah | ID | Vietnamese |

### Other Specialty

| Store | Location | Best For |
|-------|----------|----------|
| Salumi | Pioneer Square | Italian meats |
| DeLaurenti | Pike Place | Italian imports |
| Beecher's | Pike Place | Cheese |
| MacPhee's | Multiple | Butcher |

---

## Farmers Markets

### Year-Round

| Market | Day | Location |
|--------|-----|----------|
| University District | Saturday | U-District |
| Capitol Hill | Sunday | Broadway |
| Ballard | Sunday | Ballard Ave |
| Pike Place | Daily | Downtown |

### Seasonal (Summer)

| Market | Day | Location |
|--------|-----|----------|
| West Seattle | Sunday | Junction |
| Columbia City | Wednesday | Main St |
| Fremont | Sunday | Summer only |

### Tips
- Bring cash (some vendors)
- Go early for best selection
- Ballard is largest/most popular
- Pike Place is daily but touristy

---

## Happy Hour Culture

Seattle has strong happy hour culture.

### Best Value Happy Hours

| Restaurant | Time | Best Deal |
|------------|------|-----------|
| Tamarind Tree | 3-6pm | $4 apps |
| Monsoon | 4-6pm | Half-price appetizers |
| Purple Cafe | 4-6pm | Wine + apps |
| Ray's Boathouse | 3-6pm | Oysters, views |

### Rules
- Usually 3-6pm or 4-6pm
- Often 9-close too (late)
- Bar seating usually required
- Check days (some weekdays only)

---

## Late Night Eating

Seattle is NOT a late-night food city.

### Actually Open Late (11pm+)

| Restaurant | Hours | Notes |
|------------|-------|-------|
| Beth's Cafe | 24hr | Diner classic |
| 5 Point Cafe | Late | Belltown dive |
| Lost Lake | 24hr | Capitol Hill |
| Dick's Drive-In | 2am | Burgers |

### Most restaurants close by 10pm.

---

## Brunch

Brunch culture is strong. Expect waits.

### Best Brunch

| Restaurant | Location | Known For |
|------------|----------|-----------|
| Skillet | Multiple | Bacon jam |
| Oddfellows | Capitol Hill | All-day |
| Toulouse Petit | Queen Anne | Cajun |
| Portage Bay | Multiple | Toppings bar |
| Wandering Goose | Capitol Hill | Biscuits |

### Tips
- Peak time: 10am-1pm
- Weekends = lines
- Some take reservations
- Go at 9am or 2pm to avoid crowds

### local.md

# Local Services - Seattle

## Phone and Internet

### Mobile Carriers
All major carriers have good Seattle coverage:
- Verizon
- AT&T
- T-Mobile (HQ in Bellevue)
- Mint Mobile (budget)

### Home Internet

| Provider | Max Speed | Price | Notes |
|----------|-----------|-------|-------|
| Ziply Fiber | 1Gbps | $60 | Best where available |
| CenturyLink | 1Gbps | $65 | Fiber limited areas |
| Xfinity | 1.2Gbps | $60-80 | Most available |
| Wave | 1Gbps | $65 | Some areas |

**Check your address** — availability varies by building.

---

## Banking

### Credit Unions (Popular in Seattle)
| Name | Notes |
|------|-------|
| BECU | Largest in WA, good rates |
| WSECU | State employees originally, open to all |
| First Tech | Tech worker focused |

### National Banks
- Chase (many ATMs)
- Bank of America
- Wells Fargo
- US Bank

### Tips
- Credit unions often better rates
- Many employers have credit union partnerships
- ATM fees common, plan accordingly

---

## Mail and Packages

### Post Office
- Standard USPS service
- Main office downtown
- Many neighborhood locations

### Package Theft Solutions
- Amazon Locker (free)
- UPS Access Point
- Building package rooms
- Require signature
- Ring/camera doorbells

---

## Libraries

### Seattle Public Library
- Excellent system
- Central Library downtown (architecturally famous)
- 27 branches
- Free with residency
- E-books, audiobooks, streaming
- WiFi hotspot lending

### Services
- Book borrowing
- Digital media
- Computer access
- Meeting rooms
- Job search help
- ESL classes

---

## Healthcare

### Major Health Systems

| System | Notes |
|--------|-------|
| UW Medicine | Academic, Harborview (trauma) |
| Swedish | Largest, multiple locations |
| Virginia Mason Franciscan | Good reputation |
| Kaiser Permanente | HMO model |
| MultiCare | South of Seattle |

### Finding a Doctor
1. Check your insurance network
2. Use Zocdoc or insurance finder
3. UW and Swedish both good
4. Expect 2-4 week waits for new patients

### Urgent Care
| Provider | Notes |
|----------|-------|
| ZoomCare | Walk-in, many locations |
| Swedish Urgent Care | Multiple locations |
| UW Neighborhood Clinics | Good coverage |
| Indigo Urgent Care | MultiCare system |

### Emergency Rooms
- Harborview: Level 1 trauma center
- Swedish First Hill: Central
- UW Medical Center: Research hospital

### Dental
- Many options
- Insurance often separate from health
- Willamette Dental (popular)

---

## Fitness

### Gyms

| Gym | Price | Notes |
|-----|-------|-------|
| 24 Hour Fitness | $30-50 | Many locations |
| LA Fitness | $30-40 | Several locations |
| Equinox | $200+ | Luxury |
| Planet Fitness | $10-25 | Budget |
| YMCA | $50-80 | Community, pools |

### Specialty
| Type | Notable |
|------|---------|
| CrossFit | Many boxes |
| Climbing | Seattle Bouldering Project, Stone Gardens |
| Yoga | Studios everywhere |
| Swimming | city pools, YMCA |
| Cycling | Indoor cycling studios |

---

## Pets

### Dog-Friendly Seattle
Seattle is very dog-friendly:
- Many off-leash parks
- Dog-friendly patios
- Dog-friendly breweries
- Hiking trails allow dogs

### Dog Parks
- Magnuson Park (huge, off-leash beach)
- Westcrest Park
- Golden Gardens
- Many neighborhood parks

### Pet Services
- Many vet options (Banfield in PetSmart, VCA, local)
- Rover HQ is here (dog sitting)
- Doggy daycares common
- Pet supply: Mud Bay (local), PetSmart, Petco

### Renting with Pets
- Most apartments allow pets
- Pet deposit: $200-500
- Pet rent: $25-50/month
- Some breed restrictions

---

## Childcare

### Cost Reality
Childcare is expensive:
| Type | Monthly Cost |
|------|--------------|
| Infant daycare | $2,000-3,000 |
| Toddler daycare | $1,800-2,500 |
| Preschool | $1,200-2,000 |
| Nanny | $3,000-4,500 |
| Au pair | $1,500-2,000 |

### Waitlists
- Start looking during pregnancy
- Popular daycares have 12+ month waits
- Employer partnerships sometimes help

### Public Schools
- Seattle Public Schools
- Quality varies by school
- Lottery system for some programs
- Many families consider private

---

## DMV (DOL in Washington)

### Department of Licensing
- Not called DMV in Washington
- Schedule appointments online
- Walk-ins possible but long waits

### Locations
- Multiple around Seattle
- Bellevue location often less busy
- Online services for renewals

---

## Voting

### Registration
- Online registration easy
- Same-day registration available
- Automatic when getting license

### Voting
- All vote-by-mail
- Ballot mailed ~3 weeks before
- Drop boxes everywhere
- Stamp not required

---

## Recycling and Composting

### Required in Seattle
- **Blue bin:** Recycling
- **Green bin:** Compost (food scraps, yard waste)
- **Black bin:** Garbage

### What Goes Where
**Compost (green):**
- Food scraps
- Coffee grounds
- Paper towels
- Yard waste

**Recycling (blue):**
- Paper, cardboard
- Plastic bottles
- Glass
- Metal cans

**Tips:**
- Composting is required (fines possible)
- Pizza boxes go in compost
- Plastic bags NOT in recycling
- When in doubt, check seattle.gov

---

## Emergency Preparedness

### Seattle Hazards
- Earthquakes (real risk)
- Severe weather (rare)
- Power outages (winter storms)

### Emergency Kit Basics
- Water (1 gallon per person per day, 3 days)
- Non-perishable food (3 days)
- Flashlight and batteries
- First aid kit
- Important documents copies
- Cash (ATMs won't work)
- Phone charger (portable battery)

### Earthquake Specific
- Know "drop, cover, hold"
- Secure tall furniture
- Know your building's age (older = more risk)

### neighborhoods-central.md

# Capitol Hill and Central District - Seattle

## Capitol Hill

### Overview
- Seattle's most walkable neighborhood
- LGBTQ+ heart of Seattle
- Best nightlife, coffee, and street life
- Where young Seattle lives

### Character
- Progressive, diverse, loud
- Rainbow crosswalks, pride year-round
- Historic mansions next to modern apartments
- Coffee shops every block
- Music venues, bookstores, vintage shops

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 95 | Best in Seattle |
| Transit | Excellent | Light rail station |
| Nightlife | Best in city | Bars, clubs, venues |
| Dining | Excellent | Every cuisine |
| Grocery | Good | QFC, Trader Joe's nearby |
| Grocery | Good | QFC, Trader Joe's nearby |
| Safety | Generally good | Some late-night issues |
| Rent (1BR) | $1,800-2,400 | Premium for location |

### Who Lives Here
- Young professionals (25-35)
- LGBTQ+ community
- Artists and musicians
- Service industry workers
- Tech workers who want urban life

### Pros
- Best walkability in Seattle
- Light rail station
- Everything you need within walking
- Incredible restaurant/bar scene
- Community feel despite density
- Walk to downtown (~15 min)

### Cons
- Loud (especially weekends)
- Parking nightmare
- Getting expensive
- Some late-night issues
- Party crowds on Broadway

### Sub-Areas

**Broadway (Main Strip)**
- Busiest, most commercial
- Restaurants, bars, shops
- Rainbow crosswalks
- Loud on weekend nights

**15th Ave E (Quieter)**
- More residential
- Still walkable
- Good restaurants
- Calmer than Broadway

**Madison Valley/Madison Park (Edge)**
- Quieter, wealthier
- Lake Washington access
- More family-friendly
- Higher rents

**Cal Anderson Park Area**
- Central gathering spot
- Surrounded by apartments
- Good location

### Coffee Highlights
- Victrola (institution)
- Espresso Vivace (legendary espresso)
- Stumptown
- Dozens more

### Dining Highlights
- Altura (Italian, splurge)
- Sitka and Spruce (NW cuisine)
- Stateside (Vietnamese)
- Ba Bar (Vietnamese)
- Too many to list

### Nightlife Highlights
- Neumos (live music)
- Kremwerk/Timbre Room (electronic)
- The Unicorn (quirky bar)
- Sun Liquor (cocktails)
- R Place (LGBTQ+ institution)
- CC's (LGBTQ+ classic)

---

## Central District (CD)

### Overview
- Historic Black neighborhood
- Rapidly gentrifying
- Between Capitol Hill and Beacon Hill
- Jazz heritage

### Character
- Changing rapidly
- Mix of long-time residents and newcomers
- More residential than Cap Hill
- Strong community feeling

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 70 | Improving |
| Transit | Good | Buses, near light rail |
| Nightlife | Limited | Go to Cap Hill |
| Dining | Good | Soul food, new spots |
| Grocery | Improving | Central Co-op |
| Safety | Variable | Block dependent |
| Rent (1BR) | $1,500-2,000 | Rising fast |

### Who Lives Here
- Long-time Black community (shrinking)
- Young professionals priced out of Cap Hill
- Families
- Artists

### Pros
- More affordable than Cap Hill
- Close to downtown, Cap Hill
- Community character
- Less crowded

### Cons
- Gentrification tension real
- Safety varies by block
- Fewer amenities than Cap Hill
- Less transit coverage

### Sub-Areas

**23rd Ave Corridor**
- Main commercial strip
- Restaurants, shops
- Historic heart

**Judkins Park**
- New light rail station
- More residential
- Good transit now

**Madrona (Edge)**
- Wealthier, quieter
- Lake Washington access
- Beautiful homes

### Notable Spots
- Central Cinema (movies + drinks)
- Ezell's Chicken (famous fried chicken)
- Cafe Selam (Ethiopian)
- Central Co-op (grocery)

---

## First Hill

### Overview
- Medical district
- Between downtown and Capitol Hill
- Hospitals dominate
- Often overlooked

### Character
- Institutional (hospitals everywhere)
- Mixed residential
- Transit to downtown
- Gateway to Cap Hill

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 80 | Hilly but walkable |
| Transit | Good | Streetcar, buses |
| Nightlife | None | Walk to Cap Hill |
| Dining | Limited | Hospital cafeterias |
| Grocery | Limited | Need to leave |
| Safety | Good | Hospital security |
| Rent (1BR) | $1,700-2,200 | Moderate for location |

### Who Lives Here
- Healthcare workers
- Students (Seattle U)
- People wanting downtown-adjacent cheap
- Retirees

### Pros
- Close to Cap Hill and downtown
- More affordable than both
- Hospital access
- Seattle University campus

### Cons
- Dominated by hospitals
- Limited nightlife/dining
- Hilly
- Less character
- Ambulance noise

### Best For
- Healthcare workers
- Students
- Budget-conscious downtown workers
- Those who spend time elsewhere

### neighborhoods-downtown.md

# Downtown and Belltown - Seattle

## Downtown (Central Business District)

### Overview
- Seattle's commercial core
- Pike Place Market to Pioneer Square
- Hotels, offices, retail
- **Not where locals live** (mostly)

### Character
- Busy weekdays, quieter weekends
- Tourist and business focused
- Mix of historic and modern

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 95 | Walk to everything |
| Transit | Excellent | Light rail hub |
| Nightlife | Moderate | More in Belltown |
| Dining | Good | Mixed quality |
| Grocery | Limited | QFC downtown |
| Safety | Mixed | Tourist crime, some sketchy blocks |
| Rent (1BR) | $2,000-2,800 | Luxury apartments |

### Who Lives Here
- Business travelers (temporary)
- Retirees downsizing
- Some young professionals
- People who prioritize convenience over character

### Pros
- Walk to everything
- No car needed
- Cultural venues (symphony, theater)
- Light rail access

### Cons
- Soulless after 6pm
- Tourist prices
- Homeless population visible
- Lacks neighborhood feel
- Expensive parking

### Key Areas
- **Pike Place area**: Most lively, tourist heavy
- **Retail core**: Nordstrom, Pacific Place
- **Pioneer Square**: Historic, arts, can be sketchy at night

---

## Belltown

### Overview
- Downtown-adjacent, between Pike Place and Seattle Center
- Seattle's nightlife hub
- Mix of restaurants, bars, apartments

### Character
- Young, urban, loud
- Party scene Thursday-Saturday
- Restaurant row (2nd Ave)
- Transitioning from sketchy to hip

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 95 | Everything walkable |
| Transit | Excellent | Buses, near light rail |
| Nightlife | Excellent | THE nightlife area |
| Dining | Excellent | Restaurant-dense |
| Grocery | Good | QFC, Whole Foods nearby |
| Safety | Mixed | Improving but issues remain |
| Rent (1BR) | $1,900-2,600 | Wide range |

### Who Lives Here
- Young professionals (20s-30s)
- Restaurant/service industry workers
- People who like walking to bars
- Those who don't mind noise

### Pros
- Best restaurant/bar access
- Walk to Seattle Center, Pike Place
- Never need a car
- Exciting, urban energy

### Cons
- Loud (especially weekends)
- Street issues (improving but present)
- Parking expensive
- Can feel chaotic

### Best Blocks
- **2nd Avenue**: Restaurant row
- **1st Avenue**: Bars, Pike Place access
- **5th/6th**: Quieter, more residential

### Dining Highlights
- Serious Pie (pizza)
- Shiro's (sushi)
- Dahlia Lounge (Tom Douglas empire)
- Plenty of happy hour deals

### Nightlife Spots
- Bathtub Gin (speakeasy)
- Rob Roy (cocktails)
- The Crocodile (live music, historic)
- Many more along 1st and 2nd Ave

---

## South Lake Union (SLU)

### Overview
- Amazon's neighborhood
- Transformed from industrial to tech campus
- New construction everywhere
- Nicknamed "Amazonia"

### Character
- Corporate, clean, new
- Tech worker dominated
- Good restaurants, lacks soul
- Feels like a company town

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 85 | Within SLU, yes |
| Transit | Good | Streetcar, buses |
| Nightlife | Limited | Not really the vibe |
| Dining | Good | Lots of lunch spots |
| Grocery | Good | Whole Foods, Amazon Fresh |
| Safety | Good | Feels secure |
| Rent (1BR) | $2,200-3,000 | New, luxury |

### Who Lives Here
- Amazon employees (obvious)
- Other tech workers
- Young professionals
- People who like new construction

### Pros
- Walk to Amazon HQ
- New, modern apartments
- Lake Union access
- Clean, safe feeling
- Close to Capitol Hill, Fremont

### Cons
- Soulless, corporate
- Expensive
- Everyone is in tech
- Lacks character
- "Company town" vibe

### Best Parts
- **Lake Union waterfront**: Nice walks
- **REI flagship**: Even if not shopping
- **MOHAI museum**: Worth visiting

### Dining
- Lots of fast-casual for lunch
- Some good dinner spots emerging
- Walk to Capitol Hill for better variety

---

## Pioneer Square

### Overview
- Seattle's oldest neighborhood
- Historic brick buildings
- Art galleries and architecture
- Mixed reputation

### Character
- Historic, gritty
- First Thursday art walks
- Sports bar scene (near stadiums)
- Homeless services create street population

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 90 | Dense, urban |
| Transit | Excellent | Light rail, buses |
| Nightlife | Good | Bar scene, sports |
| Dining | Good | Hidden gems |
| Grocery | Limited | Need to leave neighborhood |
| Safety | Poor | Honest assessment |
| Rent (1BR) | $1,600-2,200 | Lower due to issues |

### Who Lives Here
- Artists (some)
- Those who want cheap downtown
- People who don't mind grit
- Not recommended for most newcomers

### Pros
- Historic architecture
- Art galleries
- Light rail access
- Lower rents (for downtown)
- Character

### Cons
- Safety concerns real
- Homeless population significant
- Can feel uncomfortable at night
- Limited daily amenities

### Worth Visiting
- First Thursday art walk
- Architecture tours
- Pre-game drinks near stadiums
- During daylight hours

### neighborhoods-eastside.md

# Eastside Neighborhoods

## Overview

The Eastside refers to cities east of Lake Washington, connected by 520 and I-90 bridges. Major cities: Bellevue, Kirkland, Redmond, Woodinville, Issaquah.

**Key difference from Seattle:**
- More suburban/car-dependent
- Higher Asian population
- Better schools on average
- Higher rents often
- Microsoft territory (vs Amazon in Seattle)
- Safer feeling
- Less urban character

---

## Bellevue

### Overview
- "The other downtown"
- Microsoft-adjacent, major tech hub
- Upscale, clean, diverse
- Growing rapidly

### Character
- Suburban meets urban
- Mall culture (Bellevue Square)
- Very international (Chinese, Indian, Korean)
- Safe, clean, corporate
- Family-oriented

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 60-70 | Downtown yes, elsewhere no |
| Transit | Moderate | Buses, light rail coming 2024 |
| Nightlife | Limited | Improving |
| Dining | Excellent | Asian cuisine especially |
| Grocery | Excellent | Multiple options |
| Safety | Excellent | Very safe |
| Rent (1BR) | $2,200-3,200 | Higher than Seattle |

### Who Lives Here
- Microsoft workers
- Tech workers (Meta, Google, etc.)
- Families wanting good schools
- Asian immigrants
- Wealthy professionals

### Pros
- Excellent schools
- Very safe
- Great Asian food
- Close to Microsoft
- Clean, well-maintained
- Growing urban amenities

### Cons
- Suburban feel
- Need car for most things
- Less character than Seattle
- Mall-centric culture
- Expensive

### Key Areas

**Downtown Bellevue**
- High-rises, walkable (for Eastside)
- Bellevue Square mall
- Best restaurants
- Light rail coming

**West Bellevue**
- Near Seattle (shorter bridge)
- Older, more established
- Expensive homes

**Crossroads**
- Very diverse
- International food
- More affordable
- Good transit

### Dining Highlights
- Din Tai Fung (dumplings)
- Facing East (Taiwanese)
- Korean BBQ row (multiple)
- Fern Thai (Thai)

---

## Kirkland

### Overview
- Charming waterfront town
- Lake Washington access
- More character than Bellevue
- Growing tech presence

### Character
- Small-town feel with urban amenities
- Waterfront is main draw
- Restaurants, galleries
- Family-friendly but hip

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 50 | Downtown yes, elsewhere no |
| Transit | Moderate | Buses |
| Nightlife | Limited | Some wine bars |
| Dining | Good | Waterfront spots |
| Grocery | Good | Multiple options |
| Safety | Excellent | Very safe |
| Rent (1BR) | $2,000-2,800 | High |

### Who Lives Here
- Families
- Tech workers (Google Kirkland)
- Waterfront lovers
- Those who want Eastside with character

### Pros
- Beautiful waterfront
- Charming downtown
- More character than Bellevue
- Safe, family-friendly
- Beach parks

### Cons
- Car dependent outside downtown
- Expensive
- Limited nightlife
- Bridge commute to Seattle brutal

### Key Spots
- Marina Park (beach)
- Carillon Point (waterfront dining)
- Downtown Kirkland shops
- Cross Kirkland Corridor (trail)

---

## Redmond

### Overview
- Microsoft HQ
- "Bicycle Capital of NW"
- Suburban, family-oriented
- Town center redeveloping

### Character
- Quiet suburban
- Microsoft dominates
- Good trails (Sammamish River Trail)
- Family-focused

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 40 | Town center okay |
| Transit | Moderate | Buses, light rail coming |
| Nightlife | Minimal | Very quiet |
| Dining | Moderate | Some options |
| Grocery | Good | Multiple |
| Safety | Excellent | Very safe |
| Rent (1BR) | $2,000-2,700 | High |

### Who Lives Here
- Microsoft employees (primarily)
- Families
- People who like suburban quiet
- Outdoor enthusiasts

### Pros
- Microsoft campus walking distance
- Excellent trails
- Very safe
- Light rail coming (finally)
- More affordable than Bellevue

### Cons
- Very suburban
- Car essential
- Nothing to do at night
- Far from Seattle
- Can feel boring

### Key Spots
- Marymoor Park (huge regional park)
- Redmond Town Center
- Microsoft Visitor Center
- Sammamish River Trail

---

## Woodinville

### Overview
- Wine country
- 100+ wineries/tasting rooms
- Rural feel, close to tech hubs
- Touristy weekends

### Character
- Wine-focused
- Semi-rural
- Weekend destination
- Family and wine enthusiasts

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 20 | Car required |
| Transit | Poor | Car essential |
| Nightlife | Wine bars | That's about it |
| Dining | Good | Wine country options |
| Grocery | Moderate | QFC |
| Safety | Excellent | Very safe |
| Rent (1BR) | $1,800-2,400 | More affordable |

### Best For
- Wine enthusiasts
- Those wanting space
- People okay with commute
- Families wanting rural-ish

---

## Bridge Commute Reality

**520 Bridge (Seattle to Bellevue/Kirkland)**
- Rush hour: 30-60+ minutes
- Toll: $2-6 depending on time
- Light rail coming (will help)

**I-90 Bridge (Seattle to Bellevue/Issaquah)**
- Rush hour: 30-50+ minutes
- No toll
- Already has light rail (East Link)

**Golden rule:**
- Work at Microsoft/Eastside = Live on Eastside
- Work at Amazon/Seattle = Live in Seattle
- Cross-lake commute kills quality of life

---

## Eastside Summary

| City | Best For | Rent 1BR | Character |
|------|----------|----------|-----------|
| Bellevue | Tech, families, safety | $2,200-3,200 | Suburban-urban |
| Kirkland | Waterfront, charm | $2,000-2,800 | Small-town |
| Redmond | Microsoft, families | $2,000-2,700 | Suburban |
| Woodinville | Wine, space | $1,800-2,400 | Rural |
| Issaquah | Mountains, families | $1,900-2,600 | Mountain town |

### neighborhoods-index.md

# Neighborhoods Index - Seattle

## Quick Comparison

| Neighborhood | Vibe | Rent 1BR | Best For | Walk Score |
|--------------|------|----------|----------|------------|
| Capitol Hill | Urban, diverse, nightlife | $1,800-2,400 | Young professionals, LGBTQ+ | 90+ |
| Ballard | Hip, breweries, Nordic heritage | $1,700-2,200 | 30s professionals, foodies | 80 |
| Fremont | Quirky, artsy, chill | $1,600-2,100 | Creative types | 75 |
| Wallingford | Residential, family-friendly | $1,600-2,000 | Families, quiet life | 70 |
| Queen Anne (Upper) | Views, quiet, residential | $1,800-2,400 | Families, views | 60 |
| Queen Anne (Lower) | Near attractions, urban | $1,900-2,500 | Convenience | 85 |
| Belltown | Downtown-adjacent, nightlife | $1,900-2,600 | Young professionals | 95 |
| South Lake Union | New, tech, sterile | $2,200-3,000 | Amazon workers | 85 |
| University District | Students, cheap eats | $1,200-1,700 | Students, budget | 80 |
| Beacon Hill | Diverse, light rail, emerging | $1,400-1,900 | Budget, transit | 70 |
| Columbia City | Diverse, artsy, up-and-coming | $1,500-2,000 | Families, diversity | 75 |
| West Seattle | Beach town feel, views | $1,600-2,200 | Families, beach lovers | 55 |
| Bellevue | Suburban city, upscale | $2,200-3,200 | Families, Microsoft | 70 |
| Kirkland | Waterfront, charming | $2,000-2,800 | Families, lakefront | 60 |
| Redmond | Microsoft HQ, suburban | $2,000-2,700 | Microsoft workers | 45 |

## By Profile

### Young Professional (Single)
1. **Capitol Hill** - Walkable, social, nightlife
2. **Ballard** - Bit older crowd, great dining
3. **Fremont** - Quirky, more chill
4. **Belltown** - Downtown party scene

### Young Couple (No Kids)
1. **Capitol Hill** - Urban lifestyle
2. **Ballard** - Growing up a bit
3. **Fremont/Wallingford** - Settling down
4. **Queen Anne** - Nice views, quieter

### Families
1. **Eastside (Bellevue, Kirkland)** - Best schools, safe
2. **Wallingford** - Seattle proper, family vibe
3. **West Seattle** - Beach, community feel
4. **Columbia City** - Diverse, up-and-coming

### Tech Workers

**Amazon HQ (South Lake Union):**
- Capitol Hill (15 min walk)
- South Lake Union (steps away)
- Ballard (easy commute)

**Microsoft (Redmond):**
- Bellevue (15 min)
- Kirkland (20 min)
- Redmond (5-15 min)
- Cross-lake commute from Seattle is painful

### Budget-Conscious
1. **Beacon Hill** - Light rail, diverse, affordable
2. **University District** - Cheap, young, busy
3. **South Seattle** - Emerging, light rail
4. **Rainier Valley** - Affordable, diverse

### Quiet/Nature-Focused
1. **Magnolia** - Secluded, Discovery Park
2. **Upper Queen Anne** - Views, residential
3. **West Seattle** - Beach access, separate feel
4. **Eastside suburbs** - Space, nature access

---

## Seattle vs Eastside

| Factor | Seattle | Eastside |
|--------|---------|----------|
| Urban feel | Dense, walkable | Suburban, car-needed |
| Nightlife | Much better | Limited |
| Restaurants | More variety, trendier | Growing, chain-heavy |
| Safety | Varies by block | Generally safer |
| Schools | Hit or miss | Better on average |
| Tech commute | Amazon close | Microsoft close |
| Cost | High | Higher |
| Culture | Liberal, urban | More suburban |

**The Bridge Problem:**
- 520 and I-90 bridges connect Seattle to Eastside
- Rush hour: 30-60+ minute crossings
- Living on same side as work is strongly recommended

---

## Transit Access

### Light Rail Stations (Map your commute)
- **Downtown**: Westlake, University St, Pioneer Square
- **Capitol Hill**: Capitol Hill Station
- **South Seattle**: Beacon Hill, Columbia City, Othello, Rainier Beach
- **Airport**: SeaTac Station
- **North**: U-District, Roosevelt, Northgate

### Best Transit-Accessible Living
1. Capitol Hill - Walk + Light rail
2. Beacon Hill - Light rail
3. Columbia City - Light rail
4. U-District - Light rail
5. Downtown/Belltown - Walk + Light rail

---

## Neighborhood Personalities

| Hood | Personality |
|------|-------------|
| Capitol Hill | "The Village" - LGBTQ+, indie, nightlife |
| Ballard | "Grown-up hip" - Breweries, restaurants, Nordic roots |
| Fremont | "Center of the Universe" - Officially quirky |
| Wallingford | "Cozy Seattle" - Families, quiet cafes |
| Queen Anne | "Views and charm" - Classic Seattle homes |
| Belltown | "Work hard, party hard" - Downtown energy |
| SLU | "Amazonia" - New, shiny, tech-bro |
| U-District | "College town" - Students, cheap food |
| Beacon Hill | "Hidden gem" - Diverse, emerging |
| West Seattle | "Beach town" - Separate identity |

### neighborhoods-north.md

# North Seattle Neighborhoods

## Ballard

### Overview
- Seattle's hippest established neighborhood
- Nordic heritage meets craft breweries
- Excellent dining and bar scene
- Growing rapidly but keeping character

### Character
- Former Scandinavian fishing village
- Now: breweries, restaurants, boutiques
- Mix of old-timers and young professionals
- Still has working Locks and fishing industry

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 80 | Ballard Ave very walkable |
| Transit | Good | Buses, future light rail |
| Nightlife | Excellent | Breweries, bars |
| Dining | Excellent | Top restaurants |
| Grocery | Good | PCC, Trader Joe's |
| Safety | Good | Very safe |
| Rent (1BR) | $1,700-2,200 | Rising |

### Who Lives Here
- 30-something professionals
- Young families
- Food/beer enthusiasts
- Creative professionals

### Pros
- Best brewery neighborhood
- Excellent restaurants
- Ballard Locks (free attraction)
- Farmers market (year-round)
- Character despite growth
- Future light rail coming

### Cons
- Traffic increasing
- Rapidly changing
- Getting expensive
- Parking difficult on weekends
- Less transit than Cap Hill

### Sub-Areas

**Ballard Ave/Old Ballard**
- Historic heart
- Best bars and restaurants
- Sunday farmers market

**Ballard Locks Area**
- Near Locks and Golden Gardens
- Quieter, residential
- Beach access

**East Ballard**
- More residential
- Closer to Fremont
- Good value

### Dining Highlights
- The Walrus and the Carpenter (oysters)
- Stoneburner (Mediterranean)
- La Carta de Oaxaca (Mexican)
- Bastille (French)

### Brewery Scene
- Reuben's Brews
- Stoup Brewing
- Lucky Envelope
- Peddler Brewing
- 15+ more within walking distance

### Key Attractions
- Ballard Locks (free, fascinating)
- Golden Gardens Beach
- Nordic Museum
- Sunday Farmers Market

---

## Fremont

### Overview
- "Center of the Universe" (self-declared)
- Quirky, artsy, independent
- Fremont Troll, Lenin statue
- Chill vibe, local shops

### Character
- Proudly weird
- Summer solstice parade (naked cyclists)
- Independent businesses
- Anti-corporate ethos
- Walkable center

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 75 | Center is walkable |
| Transit | Good | Buses to downtown |
| Nightlife | Moderate | Some bars, chill |
| Dining | Good | Eclectic mix |
| Grocery | Limited | Need to leave |
| Safety | Good | Very safe |
| Rent (1BR) | $1,600-2,100 | Moderate |

### Who Lives Here
- Creative types
- 30s-40s professionals
- People who like quirky
- Those over Capitol Hill chaos

### Pros
- Real neighborhood character
- Less crowded than Ballard
- Walking distance to Ballard, Wallingford
- Theo Chocolate factory
- Burke-Gilman Trail access

### Cons
- Limited grocery (go to Wallingford)
- Fewer restaurants than Ballard
- Can feel small
- Less nightlife

### Quirky Attractions
- Fremont Troll (under bridge)
- Lenin statue (yes, really)
- Rocket ship sculpture
- Solstice parade (June)

### Key Spots
- Milstead Coffee
- Theo Chocolate (tours)
- Add-a-Ball (bar arcade)
- Eve (cocktails)

---

## Wallingford

### Overview
- Family-friendly neighborhood
- Cute main street (45th St)
- Near U-District and Fremont
- Quiet, residential

### Character
- Small-town feel in city
- Families everywhere
- Coffee shops and brunch spots
- Green Lake nearby

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 70 | 45th St walkable |
| Transit | Good | Buses |
| Nightlife | Limited | Go elsewhere |
| Dining | Good | Brunch, casual |
| Grocery | Good | QFC, Trader Joe's |
| Safety | Excellent | Very safe |
| Rent (1BR) | $1,600-2,000 | Moderate |

### Who Lives Here
- Families (primarily)
- Professors (near UW)
- People wanting quiet
- Those who love Green Lake

### Pros
- Green Lake access
- Quiet, safe
- Good brunch spots
- Family-friendly
- Reasonable prices

### Cons
- Boring for nightlife
- Can feel sleepy
- Car helpful
- Not much happening

### Key Spots
- Green Lake (walk/run/bike loop)
- Irwin's (bakery)
- Joule (Korean)
- Kisaku (sushi)

---

## Green Lake

### Overview
- Named after the lake
- Runners, walkers, families
- Athletic, outdoorsy vibe
- Beautiful year-round

### Character
- Health-conscious
- Families and athletes
- 2.8 mile walking/running loop
- Outdoor recreation focused

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 65 | Near lake is great |
| Transit | Moderate | Buses |
| Nightlife | Limited | Family area |
| Dining | Moderate | Basics |
| Grocery | Good | Access to stores |
| Safety | Excellent | Very safe |
| Rent (1BR) | $1,600-2,100 | Moderate |

### The Lake
- 2.8 mile loop (walk, run, bike)
- Swimming in summer
- Paddleboarding, kayaking
- THE reason to live here

---

## University District (U-District)

### Overview
- University of Washington campus
- Student-dominated
- Cheap eats, young energy
- Light rail access now

### Character
- Young (mostly students)
- Affordable restaurants
- Ave (main commercial strip)
- Diverse, international

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 80 | The Ave is walkable |
| Transit | Excellent | Light rail |
| Nightlife | College bars | Not sophisticated |
| Dining | Good value | Cheap eats |
| Grocery | Good | Safeway, Trader Joe's |
| Safety | Mixed | Some issues |
| Rent (1BR) | $1,200-1,700 | Cheapest central |

### Who Lives Here
- UW students (mostly)
- Graduate students
- Young professionals on budget
- International students

### Pros
- Affordable
- Light rail to downtown
- Cheap, diverse food
- Young energy
- Beautiful campus to walk

### Cons
- Student-dominated
- Some safety issues
- Can feel transient
- Loud
- Limited sophistication

### Best For
- Students
- Budget-conscious newcomers
- Those wanting transit access cheaply
- People who don't mind young crowds

### neighborhoods-queen-anne.md

# Queen Anne and Magnolia - Seattle

## Lower Queen Anne

### Overview
- Gateway to Seattle Center
- Urban, convenience-focused
- Near Space Needle, MoPOP, KeyArena
- More urban than Upper Queen Anne

### Character
- Dense apartments
- Sports/concert crowd on event nights
- Mix of residents and visitors
- Good restaurants, bars

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 85 | Very walkable |
| Transit | Excellent | Buses, near monorail |
| Nightlife | Good | Event-driven |
| Dining | Good | Variety |
| Grocery | Good | Metropolitan Market |
| Safety | Good | Generally safe |
| Rent (1BR) | $1,900-2,500 | Moderate-high |

### Who Lives Here
- Young professionals
- Empty nesters
- People who love Seattle Center events
- Those wanting urban without downtown

### Pros
- Walk to Seattle Center
- Good restaurants
- Not as chaotic as Belltown
- Close to Fremont, Ballard

### Cons
- Event crowds (concerts, sports)
- Less character than other neighborhoods
- Hills to climb to Upper QA
- Some older apartments

### Key Spots
- Dick's Drive-In (burgers)
- Ten Mercer (neighborhood spot)
- Toulouse Petit (brunch)
- Metropolitan Market (fancy grocery)

---

## Upper Queen Anne

### Overview
- Hilltop residential neighborhood
- Amazing views of city and mountains
- Kerry Park = THE skyline viewpoint
- Quiet, family-friendly

### Character
- Classic Seattle homes
- Tree-lined streets
- Views everywhere
- Small commercial strip (Queen Anne Ave)

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 60 | Commercial strip walkable |
| Transit | Moderate | Buses, but car helpful |
| Nightlife | Limited | Go elsewhere |
| Dining | Good | On Queen Anne Ave |
| Grocery | Good | QFC, Metropolitan |
| Safety | Excellent | Very safe |
| Rent (1BR) | $1,800-2,400 | Moderate |

### Who Lives Here
- Families
- Older professionals
- People who want views
- Those who like quiet

### Pros
- Best views in Seattle (Kerry Park)
- Safe, quiet, residential
- Good restaurants on main strip
- Quick drive to downtown

### Cons
- Hilly (very)
- Car needed for most trips
- Limited nightlife
- Can feel isolated

### Key Spots
- Kerry Park (MUST VISIT - best skyline view)
- Marshall Park (another viewpoint)
- Betty (brunch)
- Canlis (legendary fine dining, splurge)
- How to Cook a Wolf (Tom Douglas)

---

## Magnolia

### Overview
- Peninsula neighborhood
- Most isolated urban neighborhood
- Discovery Park is here
- Very quiet, residential

### Character
- Suburban feel in city
- Families predominate
- One access bridge (Magnolia Bridge)
- Self-contained community

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 40 | Magnolia Village is walkable |
| Transit | Poor | Buses, but car needed |
| Nightlife | None | Leave neighborhood |
| Dining | Limited | Village has basics |
| Grocery | Limited | One grocery store |
| Safety | Excellent | Very safe |
| Rent (1BR) | $1,700-2,300 | Lower than Queen Anne |

### Who Lives Here
- Families (primarily)
- Retirees
- People who want nature access
- Those fleeing urban density

### Pros
- Discovery Park (Seattle's best park)
- Very quiet and safe
- Nature everywhere
- More affordable than similar areas
- Strong community

### Cons
- Isolated (one bridge access)
- Car required
- Nothing to do at night
- Far from urban amenities
- Can feel suburban

### Discovery Park
- 534 acres of urban wilderness
- Beach access
- Lighthouse
- Hiking trails
- THE reason to live here

### Magnolia Village
- Small commercial strip
- Coffee shops
- Restaurants
- Basic needs

### Best For
- Families with young kids
- Nature lovers
- People who don't need nightlife
- Those with reliable car

---

## Queen Anne Summary

| Sub-area | Best For | Avoid If |
|----------|----------|----------|
| Lower Queen Anne | Convenience, events | Hate crowds on event nights |
| Upper Queen Anne | Views, quiet, families | Need walkability |
| Magnolia | Nature, families, quiet | Need urban life |

### neighborhoods-south.md

# South Seattle Neighborhoods

## Overview

South Seattle includes neighborhoods south of downtown along the light rail corridor. Generally more affordable, more diverse, and less gentrified than north Seattle. Light rail access is a major advantage.

---

## Beacon Hill

### Overview
- Hilltop neighborhood with light rail
- Very diverse (Asian, Black, Latinx)
- Rising but still affordable
- Strong community

### Character
- Multicultural
- Local businesses
- Residential, quiet
- Light rail connected

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 60 | Main drag walkable |
| Transit | Excellent | Light rail station |
| Nightlife | Limited | Some bars |
| Dining | Good | Diverse cuisines |
| Grocery | Good | Safeway, Asian markets |
| Safety | Moderate | Generally fine |
| Rent (1BR) | $1,400-1,900 | Affordable |

### Who Lives Here
- Long-time diverse community
- Young professionals seeking value
- Artists priced out elsewhere
- Families

### Pros
- Light rail to downtown (10 min)
- Very affordable for location
- Diverse, authentic
- Community feel
- Jefferson Park (views, pool)

### Cons
- Less polished than north
- Some safety concerns (block dependent)
- Limited nightlife
- Fewer trendy restaurants

### Key Spots
- Chop House Row (food hall)
- Beacon Hill light rail station
- Jefferson Park (best views in South Seattle)
- Red Apple Market (Asian grocery)

---

## Columbia City

### Overview
- Most "happening" South Seattle neighborhood
- Diverse but gentrifying
- Good restaurants, theaters
- Light rail access

### Character
- Up-and-coming
- Mix of old and new
- Local business focus
- Arts and culture

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 75 | Main street very walkable |
| Transit | Excellent | Light rail station |
| Nightlife | Moderate | Bars, music venues |
| Dining | Good | Growing scene |
| Grocery | Good | PCC, Safeway |
| Safety | Moderate | Improving |
| Rent (1BR) | $1,500-2,000 | Rising |

### Who Lives Here
- Young professionals
- Artists
- Diverse families
- People wanting urban without downtown prices

### Pros
- Light rail access
- Growing restaurant scene
- More affordable than north
- Community feel
- Farmers market

### Cons
- Gentrification tension
- Some safety issues
- Not as many amenities as north
- Still developing

### Key Spots
- Columbia City Cinema
- Island Soul (Caribbean)
- Geraldine's Counter (brunch)
- Columbia City Farmers Market (Wednesday)

---

## Georgetown

### Overview
- Historic industrial neighborhood
- Arts and creative scene
- Quirky, independent
- Cheapest drinks in Seattle

### Character
- Artist studios
- Industrial converted to creative
- Dive bars
- Independent spirit

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 40 | Spread out |
| Transit | Moderate | Buses |
| Nightlife | Good | Dive bars, music |
| Dining | Good | Local spots |
| Grocery | Limited | Need to leave |
| Safety | Mixed | Industrial area |
| Rent (1BR) | $1,300-1,800 | Affordable |

### Who Lives Here
- Artists
- Musicians
- Budget-conscious creatives
- People who like gritty

### Pros
- Cheapest drinks in Seattle
- Artist community
- Real character
- Affordable

### Cons
- Industrial feel
- Limited amenities
- Can feel isolated
- Safety concerns some blocks

### Key Spots
- Georgetown Brewery (oldest in WA)
- Fonda La Catrina (Mexican)
- Jules Maes Saloon (historic bar)
- Second Saturday Art Attack

---

## International District (ID/Chinatown)

### Overview
- Seattle's Asian neighborhood
- Chinese, Vietnamese, Japanese, Filipino
- Near downtown, King Street Station
- Historic but struggling

### Character
- Asian culture center
- Older buildings
- Dim sum, pho, boba
- Near sports stadiums

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 80 | Dense, walkable |
| Transit | Excellent | Multiple light rail, Amtrak |
| Nightlife | Limited | Karaoke |
| Dining | Excellent | Asian cuisines |
| Grocery | Excellent | Uwajimaya |
| Safety | Poor | Significant issues |
| Rent (1BR) | $1,400-1,800 | Affordable |

### Who Lives Here
- Asian community (elderly especially)
- Students
- Budget-conscious downtown workers
- Newcomers seeking cheap/central

### Pros
- Best Asian food
- Uwajimaya (amazing Asian grocery)
- Transit hub
- Affordable for downtown-adjacent
- Cultural events

### Cons
- Safety issues real and significant
- Homeless population high
- Can feel neglected
- Stadium crowds game days

### Key Spots
- Uwajimaya (grocery/mall)
- Jade Garden (dim sum)
- Pho Bac (pho)
- Wing Luke Museum

---

## West Seattle

### Overview
- Peninsula across from downtown
- Beach town feel
- Strong community identity
- Bridge was out 2020-2022 (reopened)

### Character
- Separate from Seattle
- Beach lifestyle
- Local businesses
- Family-oriented

### Living Here

| Aspect | Rating | Notes |
|--------|--------|-------|
| Walkability | 55 | Junction is walkable |
| Transit | Moderate | Buses, water taxi |
| Nightlife | Moderate | Local bars |
| Dining | Good | Local scene |
| Grocery | Good | Multiple options |
| Safety | Good | Very safe |
| Rent (1BR) | $1,600-2,200 | Moderate |

### Who Lives Here
- Families
- Beach lovers
- People wanting community
- Those okay with commute

### Pros
- Alki Beach
- Strong community
- More affordable than north
- Skyline views
- Local feel

### Cons
- One bridge access (traffic)
- Can feel isolated
- Limited nightlife
- Not great transit

### Key Spots
- Alki Beach (best city beach)
- The Junction (main strip)
- Easy Street Records
- Luna Park Cafe

---

## South Seattle Summary

| Neighborhood | Best For | Rent 1BR | Key Draw |
|--------------|----------|----------|----------|
| Beacon Hill | Budget + transit | $1,400-1,900 | Light rail access |
| Columbia City | Urban on budget | $1,500-2,000 | Up-and-coming |
| Georgetown | Artists | $1,300-1,800 | Creative scene |
| International District | Asian food | $1,400-1,800 | Cuisine, culture |
| West Seattle | Beach lovers | $1,600-2,200 | Alki Beach |

### remote.md

# Remote Workers - Seattle

## Why Seattle for Remote Work

### Pros
| Factor | Details |
|--------|---------|
| No state income tax | Keep more of remote salary |
| Quality of life | Nature, coffee, food |
| Tech culture | Understand remote workers |
| Good internet | Fiber available in many areas |
| Time zone | PST works for national companies |
| Airport | SEA has good connections |

### Cons
| Factor | Details |
|--------|---------|
| Cost of living | High for remote salary |
| Weather | Grey winters can be isolating |
| Seattle Freeze | Harder to make friends |
| Time zone | Bad for EU collaboration |

---

## Best Neighborhoods for Remote Work

### Capitol Hill
**Why:** Coffee shops everywhere, walkable, social
- Work from cafes easy
- Coworking options
- Nightlife for post-work
- Light rail to airport

### Ballard
**Why:** Quieter, still has coffee shops and community
- Good home setup neighborhoods
- Breweries for after-work
- Community feel

### Fremont/Wallingford
**Why:** Quiet, residential, good for focus
- Fewer distractions
- Nice for home offices
- Parks for breaks

### Beacon Hill/Columbia City
**Why:** Affordable, light rail, diverse
- Better value
- Transit to downtown/airport
- Growing coffee scene

---

## Coworking Spaces

| Space | Location | Price | Notes |
|-------|----------|-------|-------|
| WeWork | Multiple | $350-600/mo | National chain |
| Industrious | Downtown, Bellevue | $400-700/mo | Professional |
| The Pioneer Collective | Pioneer Square | $300-500/mo | Local |
| Office Nomads | Capitol Hill | $300-500/mo | Community focused |
| Galvanize | Pioneer Square | Varies | Tech focused |

### Day Passes
Most coworking spaces offer day passes ($20-50) if you need occasional desk space.

---

## Coffee Shop Work

### Best for Working

| Shop | Location | Why Good |
|------|----------|----------|
| Victrola | Capitol Hill | Big, good WiFi, outlets |
| Elm Coffee | Pioneer Square | Quiet, spacious |
| Milstead | Fremont | Lots of seating |
| Zoka | U-District | Long tables, student vibe |
| Storyville | Pike Place | Beautiful but can be crowded |

### Etiquette
- Buy something every 2-3 hours
- Don't hog tables at peak times
- Respect others' space
- Keep calls quiet or step outside

### Chains That Work
- Starbucks (WiFi, outlets, consistent)
- Caffe Ladro (local chain, good for work)

---

## Home Office Setup

### Internet Options

| Provider | Speed | Price | Notes |
|----------|-------|-------|-------|
| Ziply Fiber | 1Gbps | $60 | Best where available |
| Xfinity | 1.2Gbps | $60-80 | Most available |
| CenturyLink | 1Gbps | $65 | Fiber limited |

**Check your address** before signing lease.

### Furniture
- IKEA (Renton)
- West Elm
- Amazon (obviously)
- Facebook Marketplace for deals

### Standing Desks
- Many Amazon employees sell used ones
- Herman Miller Aeron chairs on secondary market

---

## Taxes

### The Big Win
Washington has **no state income tax**. If you work remotely for a company in CA, you pay no state income tax (you pay where you live, not where company is).

**Savings example:**
| Salary | CA Tax | WA Tax | Annual Savings |
|--------|--------|--------|----------------|
| $150K | $15K+ | $0 | ~$15K |
| $200K | $22K+ | $0 | ~$22K |

### Tax Considerations
- Still pay federal income tax
- Sales tax is 10.25% (higher than many states)
- Some employer complexity with multi-state

---

## Staying Social

### The Challenge
- Seattle Freeze is real
- Remote work adds isolation
- Grey winters compound it

### Solutions

**Structured Activities:**
- Climbing gyms (social, active)
- Running clubs
- Hiking groups
- Board game meetups
- Rec sports leagues

**Work-Adjacent:**
- Coworking spaces (built-in community)
- Local tech meetups
- Remote worker meetups (exist!)

**Tips:**
- Join something with regular schedule
- Same people, same time each week
- Be the one who initiates plans

---

## Time Zone Management

### PST Advantages
- Mornings free if East Coast team
- Reasonable overlap with Hawaii/Alaska
- California, Southwest overlap perfectly

### PST Challenges
- EU collaboration is hard (9+ hour gap)
- East Coast ends day at your 2pm
- Early meetings (6am) for East Coast 9am

### Strategies
- Async communication heavy
- Core overlap hours defined
- Record meetings for later
- Protect personal time

---

## Day-to-Day Routine

### Suggested Structure
| Time | Activity |
|------|----------|
| 7-8am | Morning routine, coffee |
| 8-12pm | Deep work (East Coast overlap) |
| 12-1pm | Lunch, walk |
| 1-3pm | Meetings (overlap hours) |
| 3-5pm | Async work, wrap up |
| 5pm+ | Personal time |

### Breaks
- Walk around Green Lake
- Coffee shop switch
- Quick hike (trailheads close)
- Gym session

---

## When to Fly Out

### Common Patterns
- Quarterly onsites (many companies)
- Team summits
- Client meetings
- Conferences

### SEA Airport
- Good domestic connections
- Alaska Airlines hub
- Direct to most major cities
- 30-40 min from downtown (light rail)

### Tips
- Light rail to airport is easy
- TSA PreCheck/Clear worth it
- Alaska credit card for perks

---

## Cost Comparison

### Remote Salary + Seattle
If you have a remote salary (especially SF/NYC level), Seattle is great value:

| Expense | SF | NYC | Seattle |
|---------|-----|-----|---------|
| 1BR rent | $3,500 | $4,000 | $2,200 |
| State tax (on $200K) | $22K | $15K | $0 |
| Food | Higher | Higher | High |
| **Net savings** | - | - | $20K+/year |

### But Consider
- If salary is adjusted to Seattle market, advantage shrinks
- COL is still high vs Austin, Denver, etc.
- Weather tax is real (grey affects some people)

### resident.md

# Moving and Settling - Seattle

## Before You Move

### Research Phase
1. **Visit first** if possible (ideally different seasons)
2. **Understand the grey** — 200+ overcast days is real
3. **Job first** — Seattle is expensive without good income
4. **Neighborhood research** — City is spread out, where you live matters

### Budget Reality

| Expense | Monthly Cost |
|---------|--------------|
| Rent (1BR) | $1,800-3,000 |
| Utilities | $100-150 |
| Internet | $60-100 |
| Car (if needed) | $400-600 total |
| Groceries | $400-600 |
| Health insurance | Employer or $300-600 |
| Entertainment | $200-500 |
| **Total** | **$3,500-5,500** |

**Rule of thumb:** Need $70K+ income for comfortable single life, $120K+ for family.

---

## Finding Housing

### Timeline
- **2-3 months out:** Start looking at neighborhoods
- **1-2 months out:** Active searching
- **2-4 weeks out:** Tour, apply, sign

### Platforms

| Platform | Best For |
|----------|----------|
| Zillow | Most listings |
| Apartments.com | Large buildings |
| Craigslist | Smaller units, deals |
| Facebook Groups | Roommates, sublets |
| Padmapper | Map-based search |

### Application Process
- Application fee: $30-50 per property
- Credit check required
- Income verification (usually 2.5-3x rent)
- First month + deposit typical
- Some require last month too

### Tips
- **Tour in person** if possible
- **Check commute** at rush hour
- **Ask about parking** (extra $150-300/month downtown)
- **Utilities included?** Often not
- **Lease length** — Most want 12 months

---

## First Week Tasks

### Immediate
1. Set up utilities (Seattle City Light, internet)
2. Get Washington driver's license (30 days)
3. Register vehicle (30 days)
4. Find grocery store
5. Locate nearest urgent care

### First Month
1. Set up primary care doctor
2. Get ORCA card (transit)
3. Explore neighborhood
4. Find gym/activities
5. Join local groups (Meetup, clubs)

---

## Utilities Setup

### Electricity
- **Provider:** Seattle City Light (city-owned)
- **Setup:** Online or phone
- **Cost:** $50-100/month typical

### Gas
- **Provider:** Puget Sound Energy
- **Not all units have gas** (many all-electric)
- **Cost:** $30-60/month if used

### Water/Sewer
- **Provider:** Seattle Public Utilities
- **Often included in rent** for apartments

### Garbage
- **Provider:** Seattle Public Utilities
- **Composting required** (green bin)
- **Recycling required** (blue bin)

### Internet
| Provider | Speed | Price |
|----------|-------|-------|
| CenturyLink | Up to 1Gbps | $50-65 |
| Xfinity | Up to 1.2Gbps | $50-80 |
| Ziply Fiber | Up to 1Gbps | $60 |
| Starlink | Variable | $120 |

**Check address** for availability — varies by location.

---

## Driver's License

### Requirements
- Pass written test (study guide online)
- Pass vision test
- Pass driving test (if no out-of-state license)
- Proof of identity
- Proof of residency
- Social Security number

### Locations
- DOL offices throughout area
- Schedule online (less wait)
- Expect 1-2 hours

### Vehicle Registration
- Sales tax on purchase: 10.25%+
- Registration: ~$100-200/year
- Emissions test required (some counties)

---

## Healthcare

### Finding a Doctor
- Most need referral for specialists
- Insurance networks matter
- Major health systems:
  - Virginia Mason Franciscan
  - UW Medicine
  - Swedish
  - Kaiser Permanente

### Urgent Care
- ZoomCare (walk-in, many locations)
- Swedish Urgent Care
- UW Neighborhood Clinics

### Emergency
- Harborview (Level 1 trauma)
- Swedish First Hill
- Virginia Mason

---

## Banking

### Local Options
- BECU (credit union, popular)
- WSECU (credit union)
- Banner Bank (regional)

### National Banks
- Chase, Bank of America, Wells Fargo all present
- Most have downtown branches

### Tips
- Credit unions often have better rates
- Many ATMs charge fees
- Mobile banking works everywhere

---

## Social Life

### The Seattle Freeze
**It's real.** Making friends takes effort.

- People are polite but not warm
- Invitations may not be forthcoming
- Takes 1-2 years to build friend group
- Transplants often befriend other transplants

### Breaking Through
1. **Join activities** — Hiking groups, sports leagues, hobby clubs
2. **Meetup.com** — Many active groups
3. **Work connections** — Common friend source
4. **Be persistent** — Keep showing up
5. **Initiate** — Don't wait for invitations

### Activities to Meet People
- Hiking groups (mountains are social)
- Running clubs
- Climbing gyms
- Rec sports leagues
- Board game groups
- Volunteer organizations

---

## Seasons Adjustment

### Winter (Oct-Mar)
- **Grey, grey, grey**
- Light therapy lamp recommended
- Vitamin D supplements common
- Indoor activities important
- Plan trips to sunnier places

### Summer (Jul-Sep)
- Everyone goes outside
- Book activities ahead
- Mountain trips popular
- Ferry to islands
- Best time to explore

### Tips
- **Embrace outdoors** when sunny
- **Have indoor hobbies** for grey months
- **Light therapy** helps many people
- **Stay active** to combat seasonal mood dip

---

## Cost Saving Tips

### Housing
- Roommates common even for professionals
- Look slightly north or south of hot neighborhoods
- Beacon Hill, Rainier Valley more affordable
- Eastside can be comparable to Seattle

### Transportation
- Skip the car if possible (Capitol Hill, downtown)
- Light rail expanding rapidly
- Bike + transit combo works

### Food
- Cook at home (restaurants expensive)
- Happy hours are great value
- Asian markets cheaper than Whole Foods
- Farmers markets for produce

### Entertainment
- Many free parks and trails
- Library system excellent
- Happy hour culture
- Brewery hopping is cheap

### safety.md

# Safety - Seattle

## Overall Assessment

Seattle is **generally safe** but has **visible homelessness and property crime**. Violent crime is lower than many US cities, but car break-ins and package theft are common.

| Metric | Seattle Reality |
|--------|-----------------|
| Violent crime | Lower than US average |
| Property crime | Higher than US average |
| Homelessness | Highly visible |
| Feel | Safe but vigilant |

---

## Neighborhood Safety

### Very Safe
| Neighborhood | Notes |
|--------------|-------|
| Magnolia | Isolated, residential |
| Upper Queen Anne | Residential, families |
| Wallingford | Family neighborhood |
| Kirkland | Eastside, affluent |
| Bellevue | Eastside, well-policed |
| West Seattle | Community feel |

### Generally Safe
| Neighborhood | Notes |
|--------------|-------|
| Capitol Hill | Safe but has some issues |
| Ballard | Safe, some property crime |
| Fremont | Safe, quirky |
| Green Lake | Safe, residential |
| Columbia City | Improving |

### Mixed/Variable
| Neighborhood | Notes |
|--------------|-------|
| Downtown | Tourist areas okay, some blocks rough |
| Belltown | Nightlife area, late-night issues |
| Pioneer Square | Historic but homeless presence |
| International District | Struggling, be aware |
| Beacon Hill | Mostly fine, some blocks |

### Exercise Caution
| Area | Situation |
|------|-----------|
| Parts of SODO | Industrial, isolated |
| Third Avenue downtown | Known problem area |
| Some Pioneer Square blocks | Night especially |
| Aurora Ave (parts) | Historical issues |

---

## Common Crimes

### Property Crime (Most Common)

**Car Break-ins**
- Very common, especially near trailheads
- Never leave ANYTHING visible
- "Nothing to steal" signs don't work
- Report to police (for insurance)

**Package Theft**
- Common in apartments
- Use Amazon lockers
- Require signature
- Camera doorbells help

**Bike Theft**
- Extremely common
- U-lock minimum, two locks better
- Register with police
- Don't leave overnight outside

### Violent Crime (Less Common)
- Generally concentrated in specific areas
- Late night + intoxication increases risk
- Downtown and Belltown have incidents
- Most neighborhoods very safe

---

## Homelessness

### Reality
- Highly visible in Seattle
- Tent encampments exist
- Not unique to Seattle (West Coast issue)
- Rarely dangerous, mostly tragic

### Where You'll See It
- Downtown (Third Avenue especially)
- Under bridges, overpasses
- Some parks
- Pioneer Square
- International District

### How to Handle
- Walk past normally
- Don't engage if uncomfortable
- Aggressive behavior rare
- Call 911 for emergencies only
- Compassion helps everyone

---

## Safety Tips

### General
1. **Trust your instincts** — If it feels wrong, leave
2. **Stay aware** — Headphones low, eyes up
3. **Walk purposefully** — Look like you belong
4. **Stick to lit areas** at night
5. **Travel in groups** late night

### Car Safety
1. **Never leave anything visible** — Nothing, not even a quarter
2. **Don't park at trailheads for long periods**
3. **Use secure parking garages** downtown
4. **Check your car** before getting in

### Home Safety
1. **Know your neighbors** — Community helps
2. **Package lockers** when possible
3. **Good locks** on doors and windows
4. **Camera doorbell** deters theft
5. **Don't leave packages outside**

### Bike Safety
1. **Two locks** (U-lock + cable)
2. **Register your bike** with police
3. **Take photos** of serial number
4. **Bring inside** whenever possible
5. **Lock through frame** not just wheel

---

## Women's Safety

### General
Seattle is relatively safe for women, but standard precautions apply:
- Share location with friends
- Rideshare safer than walking alone late
- Some bars/clubs have "angel shot" programs
- Trust instincts about people/situations

### Areas to Be Careful
- Third Avenue downtown at night
- Isolated areas late
- Parts of Belltown late night
- Some Pioneer Square blocks

### Resources
- Crisis line: 206-461-3222
- YWCA Seattle: Support services
- Harborview Center for Sexual Assault

---

## LGBTQ+ Safety

### Overview
Seattle is very LGBTQ+ friendly. Capitol Hill is the historic gayborhood.

- One of the most accepting US cities
- Pride is huge (June)
- Legal protections strong
- Visible community

### Rare Issues
- Occasional harassment (drunk people)
- Less welcoming in some suburbs
- Standard awareness applies

---

## Emergency Contacts

| Service | Number |
|---------|--------|
| Emergency | 911 |
| Non-emergency police | 206-625-5011 |
| Crisis line | 988 |
| Poison control | 1-800-222-1222 |
| Seattle City Light (outages) | 206-684-3000 |

---

## Natural Disasters

### Earthquakes
- Seattle is in earthquake zone
- Major quake possible (not common)
- Know "drop, cover, hold"
- Have emergency supplies

### Wildfires (Smoke)
- Not in Seattle but smoke drifts from Eastern WA
- August-September worst
- Check AQI before outdoor activities
- N95 masks help

### Winter Weather
- Snow rare but shuts city down
- Ice is bigger problem
- Hills become dangerous
- City not equipped for snow

### Flooding
- Some areas prone
- Check before renting
- Usually localized

---

## Insurance Recommendations

| Coverage | Why |
|----------|-----|
| Renters insurance | Covers theft, damage |
| Car insurance | Required, comprehensive for break-ins |
| Bike insurance | Theft common, consider it |
| Umbrella policy | Extra liability protection |

**Renters insurance is cheap (~$15/month) and worth it.**

### startup.md

# Startups and Funding - Seattle

## Overview

Seattle has a significant startup ecosystem, powered by Amazon and Microsoft talent spinouts. It's not SF, but it's serious.

### Strengths
- Deep engineering talent
- Amazon/Microsoft alumni network
- Lower costs than SF
- Enterprise/B2B expertise
- Cloud infrastructure knowledge (AWS hometown)

### Weaknesses
- Less VC presence than SF
- Smaller network effects
- Fewer "swing for fences" VCs
- Can feel conservative vs SF

---

## Notable Startups and Exits

### Recent Unicorns/Exits

| Company | What | Status |
|---------|------|--------|
| Snowflake | Data cloud | IPO (Bellevue origin) |
| Auth0 | Identity | Acquired by Okta |
| Rover | Pet sitting | Public |
| Outreach | Sales engagement | Unicorn |
| Highspot | Sales enablement | Unicorn |
| Zipwhip | Business texting | Acquired |
| Convoy | Freight | (Shut down 2023) |
| Remitly | Remittances | Public |

### Categories Strong in Seattle
- Cloud infrastructure
- Enterprise SaaS
- Developer tools
- E-commerce
- Logistics
- AI/ML

---

## Funding Landscape

### Local VCs

| Firm | Focus |
|------|-------|
| Madrona Venture Group | Enterprise, cloud (most prominent local) |
| Pioneer Square Labs | Studio model |
| Flying Fish Partners | B2B |
| M12 (Microsoft) | Corporate VC |
| Founders' Co-op | Seed |
| Trilogy Equity Partners | Growth |

### Active Non-Local VCs
- Andreessen Horowitz
- Sequoia
- Accel
- General Catalyst
- Index Ventures

**Reality:** Most Series A+ still involves SF/national VCs.

---

## Accelerators and Programs

| Program | Focus |
|---------|-------|
| Techstars Seattle | General |
| Pioneer Square Labs | Studio (company building) |
| 9Mile Labs | B2B |
| Founders Live | Pitch events |
| UW CoMotion | University spinouts |

---

## Startup Hubs

### Physical Locations
| Space | Type | Notes |
|-------|------|-------|
| WeWork | Coworking | Multiple locations |
| Galvanize | Tech education + coworking | Pioneer Square |
| Impact Hub | Social enterprise | Pioneer Square |
| Thinkspace | Coworking | Redmond |

### Neighborhoods
- **Pioneer Square:** Historical startup hub
- **South Lake Union:** More corporate but some startups
- **Capitol Hill:** Some small companies
- **Bellevue:** Growing startup presence

---

## Startup Culture

### Compared to SF
| Factor | Seattle | SF |
|--------|---------|-----|
| Risk appetite | More conservative | YOLO |
| Funding access | Good but less | Best |
| Talent pool | Deep, experienced | Largest |
| Cost | High but manageable | Extreme |
| Work-life | Better | More hustle |
| Exit expectations | B2B, acquisition common | IPO dreams |

### Typical Seattle Founder
- Ex-Amazon or Microsoft
- B2B/enterprise focus
- More capital efficient
- Less "move fast break things"
- Engineering-first

---

## Compensation

### Early Stage (Seed/Series A)

| Role | Cash | Equity |
|------|------|--------|
| Founding engineer | $120-180K | 0.5-2% |
| First 10 | $130-180K | 0.1-0.5% |
| Engineer #20-50 | $150-200K | 0.05-0.2% |

### Growth Stage (Series B+)

| Role | Cash | Equity |
|------|------|--------|
| Senior engineer | $180-250K | 0.02-0.1% |
| Director | $220-300K | 0.05-0.2% |
| VP | $280-400K | 0.1-0.5% |

**Note:** Cash often lower than Big Tech, equity is the bet.

---

## Joining a Startup

### Due Diligence
1. **Funding:** Runway, last raise, burn rate
2. **Investors:** Quality of VC backing
3. **Founders:** Track record, vision
4. **Traction:** Revenue, growth, customers
5. **Equity:** Cap table, preferences, vesting

### Questions to Ask
- What's the runway?
- What's the path to next round?
- What's the cap table look like?
- What are the liquidation preferences?
- What happens if acquired for less than raised?

### Red Flags
- Won't share cap table
- Excessive liquidation preferences
- Founders taking large salaries
- Vague answers about runway
- High burn with low traction

---

## Starting a Company

### Resources
- Washington State incorporation (easy)
- WBDC (small business resources)
- SCORE Seattle (mentorship)
- Startup weekend events
- Madrona content (blog, events)

### Legal/Accounting
- Perkins Coie (startup practice)
- Wilson Sonsini (national)
- Many startup-focused accountants

### Banking
- First Republic (acquired by Chase)
- Silicon Valley Bank (regional, cautious)
- Brex/Mercury (modern options)

---

## Seattle vs Other Cities

### Stay in Seattle If
- Enterprise/B2B focus
- Want quality of life
- Have local network
- Cloud/infrastructure expertise
- Value capital efficiency

### Consider SF If
- Consumer focused
- Need maximum VC access
- Want largest talent pool
- "Swing for fences" mentality

### Consider Austin/Denver If
- Cost matters most
- Remote-first anyway
- Lifestyle priority

### student.md

# Students - Seattle

## Universities

### University of Washington (UW)

**Overview:**
- Top public research university
- Strong CS, engineering, medicine
- Beautiful campus
- 45,000+ students

**Strengths:**
| Program | Ranking |
|---------|---------|
| Computer Science | Top 10 |
| Medicine | Top 10 |
| Business (Foster) | Top 25 |
| Engineering | Top 20 |
| Public Health | Top 5 |

**Location:** U-District, north Seattle

**Cost (2024):**
- In-state: ~$12K/year tuition
- Out-of-state: ~$40K/year tuition
- Total COA: $25-45K/year

**For Tech Students:**
- Direct pipeline to Amazon, Microsoft
- Allen School (CS) is competitive to get into
- Strong internship opportunities
- Research opportunities

### Seattle University

**Overview:**
- Private Jesuit university
- Smaller, personal attention
- Good business and nursing programs
- Downtown-adjacent

**Strengths:** Business, nursing, law

**Location:** First Hill (Capitol Hill adjacent)

**Cost:** ~$50K/year tuition

### Seattle Pacific University

**Overview:**
- Private Christian university
- Smaller, community-focused
- Various programs

**Location:** Queen Anne

### Community Colleges

| School | Notes |
|--------|-------|
| Seattle Central | Capitol Hill, diverse |
| North Seattle | Near Northgate |
| South Seattle | South Seattle |
| Bellevue College | Eastside, strong CS |

**Transfer path:** 2 years CC then transfer to UW is common and saves money.

---

## Student Life

### U-District (UW Students)

**Pros:**
- Cheap food (Asian especially)
- Student energy
- Light rail to downtown
- Near campus

**Cons:**
- Not the most exciting neighborhood
- Can feel young
- Some safety concerns

**Living costs:**
- Shared room: $800-1,200
- Studio: $1,200-1,700
- Food: Cheap options everywhere

### Capitol Hill (Alternative)

**Pros:**
- More nightlife
- Walking distance to SU
- Better food/bar scene
- Light rail to UW

**Cons:**
- More expensive
- Less student-focused

---

## Student Budget

### Monthly Breakdown (Shared Housing)

| Expense | Cost |
|---------|------|
| Rent (shared) | $900-1,200 |
| Utilities | $50-100 |
| Food | $300-400 |
| Transit (U-Pass) | Included |
| Phone | $50 |
| Entertainment | $100-200 |
| **Total** | **$1,400-2,000** |

### Money-Saving Tips
1. **U-Pass:** Free unlimited transit for UW students
2. **Campus food:** Often cheapest options
3. **Student discounts:** Amazon Prime Student, Spotify, etc.
4. **U-District food:** Cheap Asian restaurants
5. **Library:** Free entertainment, study space
6. **Roommates:** Essential for affordability

---

## Internships

### Tech (Most Common Path)

**Timeline:**
- Freshman: Start LeetCode, CS fundamentals
- Sophomore: First internships (smaller companies)
- Junior: FAANG internships (Big Tech)
- Senior: Return offers or full-time recruiting

**Compensation (Summer, 12 weeks):**
| Company | Monthly | Housing |
|---------|---------|---------|
| Amazon | $8-10K | Yes |
| Microsoft | $8-10K | Yes |
| Meta | $9-11K | Yes |
| Google | $9-11K | Yes |
| Startups | $4-8K | Maybe |

### Where to Find
- Handshake (university platform)
- LinkedIn
- Company websites
- Career fairs
- Professor connections
- Referrals

---

## Post-Graduation

### Employment Rates (UW CS)
- 90%+ employed within 6 months
- Most stay in Seattle initially
- Average starting: $120-150K (Big Tech)

### Stay vs Leave
**Stay in Seattle:**
- Strong job market
- Already have network
- Quality of life
- No state income tax

**Leave for SF:**
- Broader startup ecosystem
- More variety
- Career FOMO

---

## International Students

### OPT/CPT
- UW has strong international student services
- CPT available for internships
- OPT (12 months, 36 for STEM) post-graduation
- H-1B sponsorship common at Big Tech

### Visa-Friendly Employers
- Amazon (heavy H-1B sponsor)
- Microsoft (heavy H-1B sponsor)
- Most Big Tech
- Many established startups

### Tips
- Start internship search early
- Prioritize CPT/OPT-eligible work
- Network with other international students
- Know your timelines

---

## Campus Resources

### UW Resources
| Resource | Purpose |
|----------|---------|
| Career Center | Jobs, internships, resume |
| The Whole U | Wellness, discounts |
| Student Legal Services | Free legal advice |
| Hall Health | Student health center |
| Counseling Center | Mental health |
| IMA | Gym, athletics |

### Libraries
- Suzzallo Library (iconic, beautiful)
- Odegaard (24 hours during finals)
- Allen Library
- Branch libraries by department

---

## Beyond the Classroom

### Clubs and Activities
- ACM (CS)
- Engineering clubs
- Startup clubs
- Recreation (hiking, skiing clubs)
- Greek life (significant presence)

### Networking
- Tech meetups welcome students
- Professor office hours valuable
- Alumni networks strong
- Career fairs essential

### Seattle Exploration
- Light rail makes city accessible
- Weekends for exploring neighborhoods
- Hiking is free and amazing
- Student discounts at many venues

### tech.md

# Tech Industry - Seattle

## Overview

Seattle metro is **one of the top 3 tech hubs in the US** (with SF and NYC). Two trillion-dollar companies are headquartered here: Amazon and Microsoft.

### Why Seattle for Tech

| Factor | Details |
|--------|---------|
| No state income tax | Save 10-13% vs California |
| Major HQs | Amazon, Microsoft |
| Talent pool | Deep and experienced |
| Cost of living | High but less than SF |
| Quality of life | Nature access, livable |
| Remote work | Many hybrid/remote options |

---

## Major Employers

### Amazon
- **HQ:** South Lake Union (Seattle)
- **Employees:** 50,000+ in Seattle metro
- **Focus:** Everything (retail, AWS, Alexa, etc.)
- **Culture:** Fast-paced, metrics-driven
- **Notable:** Return-to-office push (3 days minimum)

### Microsoft
- **HQ:** Redmond (Eastside)
- **Employees:** 50,000+ in Puget Sound
- **Focus:** Cloud (Azure), Office, Windows, Gaming
- **Culture:** More work-life balance than Amazon
- **Notable:** Hybrid work common

### Other Major Tech

| Company | Location | Focus |
|---------|----------|-------|
| Meta | Bellevue | Reality Labs, core apps |
| Google | Kirkland, Seattle | Cloud, ads, various |
| Apple | Seattle | Growing presence |
| Salesforce | Bellevue | After Tableau acquisition |
| Oracle | Seattle | Cloud |
| Snowflake | Bellevue | Data cloud |
| Stripe | Seattle | Payments |

### Startups
- Significant startup scene
- Many Amazon/Microsoft spinouts
- AI and cloud infrastructure popular
- See `startup.md` for details

---

## Compensation

### Total Compensation (Salary + Stock + Bonus)

| Level | Amazon | Microsoft | Meta | Google |
|-------|--------|-----------|------|--------|
| L4 (entry) | $180-220K | $160-190K | $180-230K | $180-220K |
| L5 (mid) | $280-350K | $220-280K | $300-380K | $280-350K |
| L6 (senior) | $400-500K | $350-450K | $450-550K | $400-500K |
| L7 (staff) | $550-700K | $500-650K | $600-800K | $600-750K |
| L8+ | $800K+ | $700K+ | $900K+ | $800K+ |

**Notes:**
- Ranges vary by team and negotiation
- Stock refreshers vary significantly
- Amazon has lower base, more stock
- Microsoft has more consistent bonuses

### By Company Culture

| Company | Base | Stock | Bonus | Style |
|---------|------|-------|-------|-------|
| Amazon | Lower | High (4-year vest back-loaded) | Moderate | Total comp focused |
| Microsoft | Moderate | Good (4-year vest) | Strong | Balanced |
| Meta | High | Very high | Good | Total comp focused |
| Google | High | High | Good | Balanced |

---

## Engineering Culture

### Amazon
- **Principles:** 16 Leadership Principles (memorize them)
- **Work style:** High ownership, high pressure
- **Reviews:** Stack ranking historically, modified now
- **RTO:** 3 days in office (2024+)
- **Tip:** "Bias for action" and "dive deep" come up constantly

### Microsoft
- **Culture:** Collaborative, growth mindset (Nadella era)
- **Work style:** More sustainable than Amazon
- **Reviews:** "Model, coach, care" framework
- **RTO:** Hybrid, flexible by team
- **Tip:** Good WLB compared to other Big Tech

### Meta
- **Culture:** "Move fast"
- **Work style:** High impact expected
- **Reviews:** Performance-focused
- **RTO:** Hybrid options
- **Tip:** Seattle office is Reality Labs heavy

### Google
- **Culture:** Engineering-driven
- **Work style:** More relaxed historically
- **Reviews:** Strong performer expectations
- **RTO:** Hybrid, 3 days typical
- **Tip:** Kirkland office is well-established

---

## Where to Live by Employer

### Amazon (South Lake Union)
| Best Areas | Commute |
|------------|---------|
| Capitol Hill | 15 min walk |
| South Lake Union | 5 min walk |
| Ballard | 20 min bus |
| Fremont | 15 min bus |
| Beacon Hill | 15 min light rail |

### Microsoft (Redmond)
| Best Areas | Commute |
|------------|---------|
| Redmond | 5-15 min drive |
| Bellevue | 15-25 min drive |
| Kirkland | 15-20 min drive |
| Seattle | 30-60 min (don't) |

**Rule:** Live on same side of lake as office.

---

## Interview Prep

### Amazon
- Leadership Principles (know all 16)
- STAR method for behavioral
- System design
- Coding (LeetCode medium)
- Bar raiser round

### Microsoft
- More traditional tech interview
- Coding (LeetCode medium)
- System design (senior+)
- Behavioral less intense than Amazon
- Team matching important

### Meta/Google
- Heavy on coding (LeetCode hard)
- System design (senior+)
- Behavioral varies
- Multiple rounds

### Resources
- LeetCode Premium (patterns)
- System Design Interview books
- Blind app (compensation data)
- Interview prep communities

---

## Networking

### Tech Meetups
- Seattle Tech Meetup
- AWS User Groups
- Various language/framework meetups
- Startup events

### Online
- Blind (anonymous, compensation focus)
- LinkedIn (mandatory)
- Seattle Tech Slack/Discord groups

### Conferences
- Re:Invent (AWS, Vegas)
- Microsoft Build
- Various smaller events

---

## Career Growth

### Paths
1. **Stay at one company:** Climb levels
2. **Company hop:** Faster compensation growth
3. **Startup:** Risk for potential upside
4. **Management:** IC to manager track
5. **Specialist:** Deep expertise

### Typical Timeline
| Years Experience | Level | Comp Range |
|------------------|-------|------------|
| 0-2 | L4 | $160-220K |
| 2-5 | L5 | $250-350K |
| 5-10 | L6 | $400-550K |
| 10+ | L7+ | $600K+ |

### Tips
- Switching companies often means level bump
- Stock refreshers make staying attractive
- Network matters for senior roles
- Side projects can differentiate

### transport.md

# Transportation - Seattle

## Overview

Seattle is **improving but still car-helpful**. Unlike NYC, you can't fully rely on transit for everything. But it's much better than LA.

| Mode | Verdict |
|------|---------|
| Light Rail | Excellent and expanding |
| Buses | Good coverage, can be slow |
| Car | Needed for suburbs, day trips |
| Bike | Growing, hilly but e-bikes help |
| Walk | Great in urban neighborhoods |

---

## Light Rail (Link)

### Current System (2026)
- **1 Line:** Northgate to Angle Lake (Airport)
- **2 Line:** Opening to Eastside (Bellevue, Redmond)

### Key Stations
| Station | Near |
|---------|------|
| Westlake | Downtown, Pike Place |
| Capitol Hill | Nightlife, dining |
| UW | University of Washington |
| Northgate | North Seattle, mall |
| SeaTac | Airport |
| Beacon Hill | South Seattle |
| Columbia City | Diverse dining |

### Cost
- **Single ride:** $2.25-3.50 (distance-based)
- **Monthly pass:** $99
- **Airport trip:** $3.00 from downtown

### Tips
- ORCA card required (or tap credit card)
- Runs 5am-1am weekdays, later weekends
- Every 6-10 minutes at peak
- Clean and safe

---

## Buses

### Metro System
- Extensive coverage
- Some routes excellent, some slow
- Real-time tracking via apps

### Best Routes
| Route | Connects |
|-------|----------|
| Rapid Ride E | Downtown to Aurora |
| Rapid Ride D | Downtown to Ballard |
| Rapid Ride C | Downtown to West Seattle |
| 44 | Ballard to UW |
| 48 | Rainier Valley to UW |

### Apps
- **OneBusAway** — Real-time arrivals
- **Transit App** — Multi-modal planning
- **Google Maps** — Trip planning

### Tips
- ORCA card for cheaper fares
- Transfers free within 2 hours
- Express routes much faster
- Downtown can be confusing (multiple stops)

---

## ORCA Card

### What It Is
Regional transit card for all systems:
- Link Light Rail
- Metro buses
- Sound Transit
- Seattle Streetcar
- King County Water Taxi
- Ferries (some)

### Cost
- Card: $3 (reusable)
- Load value or monthly pass
- Tap credit card works too now

### Where to Get
- Light rail stations
- Metro offices
- Some retailers
- Online (mailed)

---

## Driving

### When You Need a Car
- Living in suburbs
- Day trips (mountains, wine country)
- Eastside commute
- Kids/family logistics
- Late night activities

### When You Don't
- Living in Capitol Hill
- Working downtown/SLU
- Light rail commute works
- Fine with occasional Uber

### Traffic Reality
| Route | Rush Hour |
|-------|-----------|
| I-5 (north-south) | Brutal |
| 520 Bridge | 30-60+ min |
| I-90 Bridge | 30-50 min |
| Aurora (99) | Slow |
| I-405 (Eastside) | Very bad |

### Rush Hours
- **Morning:** 7-9am
- **Evening:** 4-7pm
- **Worst day:** Friday afternoon

### Parking

| Location | Monthly Cost |
|----------|--------------|
| Downtown | $200-400 |
| Capitol Hill | $150-250 |
| Neighborhoods | $0-150 |
| Street parking | Free in some areas |

**Tips:**
- Many buildings include 1 spot
- Street parking competitive in popular areas
- SpotHero app for daily parking

---

## Ride-Hailing

### Apps
- **Uber** — Most common
- **Lyft** — Good alternative
- **Via** — Shared rides (cheaper)

### Cost
- Downtown to Capitol Hill: $8-12
- Downtown to Ballard: $15-25
- Downtown to Airport: $35-50

### Tips
- Surge pricing on rainy days
- Events cause major surges
- Schedule airport rides ahead
- Via is cheapest for short trips

---

## Biking

### Reality
- Growing infrastructure
- Hilly (e-bikes very popular)
- Weather limits (rain, dark winters)
- Theft is a problem

### Infrastructure
- Burke-Gilman Trail (north Seattle)
- Ship Canal Trail
- Growing protected bike lanes
- Some neighborhoods very bikeable

### Best Neighborhoods for Biking
| Area | Bike-Friendly |
|------|---------------|
| Fremont | Excellent |
| Ballard | Good |
| U-District | Good (flat to campus) |
| Capitol Hill | Possible but hilly |
| Downtown | Improving |

### Bike Share
- **Lime bikes** — Dockless, everywhere
- **Jump bikes** — E-bikes
- **Cost:** $1 unlock + $0.15-0.39/min

### Tips
- E-bike highly recommended (hills)
- Good rain gear essential
- Lights required (law and safety)
- Lock WELL (theft common)

---

## Water Transportation

### Ferries (Washington State Ferries)
| Route | Time | Cost |
|-------|------|------|
| Seattle to Bainbridge | 35 min | $9.25 walk-on |
| Seattle to Bremerton | 60 min | $9.25 walk-on |
| Edmonds to Kingston | 30 min | $9.25 walk-on |
| Mukilteo to Clinton | 20 min | $6.10 walk-on |

**Car ferry** costs more and requires wait time.

### Water Taxi
- West Seattle to downtown: 15 min, ~$5
- Connects to bus routes

---

## Airport (SeaTac)

### Getting There
| Method | Time | Cost |
|--------|------|------|
| Light Rail | 40 min | $3.00 |
| Uber/Lyft | 25-45 min | $35-50 |
| Taxi | 25-45 min | $45-55 |
| Shuttle | 45-60 min | $20-25 |

**Light rail is best** unless heavy luggage or odd hours.

### Tips
- Light rail runs 5am-1am
- International = longer walk in terminal
- TSA PreCheck saves time
- Airport is south of city

---

## Commute Recommendations

| Live | Work | Best Commute |
|------|------|--------------|
| Capitol Hill | Amazon (SLU) | Walk (15-20 min) |
| Capitol Hill | Downtown | Walk or light rail |
| Ballard | Downtown | Bus (25-40 min) |
| Bellevue | Microsoft | Drive (15 min) |
| Seattle | Microsoft | Light rail + shuttle or drive |
| Beacon Hill | Downtown | Light rail (10 min) |
| U-District | Downtown | Light rail (15 min) |

**Golden rule:** Live on same side of lake as work.

### visitor-attractions.md

# Visitor Attractions - Seattle

## Must-See (Actually Worth It)

### Pike Place Market
- **Go early**: 9am before tourist crush
- **Skip**: Generic souvenir shops
- **Do**: Watch fish throwing, original Starbucks (just for photo), Beecher's cheese, Pike Place Chowder
- **Pro tip**: Explore lower levels (Post Alley, gum wall)

### Space Needle
- **Verdict**: Worth it once, especially at sunset
- **Cost**: ~$35-40
- **Alternative**: Columbia Center Sky View ($25, higher, less crowded)
- **Best time**: Clear day, golden hour

### Chihuly Garden and Glass
- **Verdict**: Genuinely stunning, even for non-art people
- **Duration**: 1-2 hours
- **Combo**: Get Space Needle combo ticket

### Museum of Pop Culture (MoPOP)
- **Verdict**: Excellent for music/sci-fi fans
- **Highlights**: Nirvana, Hendrix, sci-fi/fantasy exhibits
- **Building**: Frank Gehry design worth seeing alone

### Olympic Sculpture Park
- **Verdict**: Free, beautiful, underrated
- **Best for**: Sunset, mountain views on clear days

### Seattle Waterfront
- **Reality check**: Under major construction through 2026
- **Still good**: Ferries, Seattle Aquarium, Ye Olde Curiosity Shop

## Worth Your Time

| Attraction | Why Go | Skip If |
|------------|--------|---------|
| Ballard Locks | Watch salmon, boats, free | Raining hard |
| Discovery Park | Best urban park, lighthouse | Short on time |
| Capitol Hill | Walk Broadway, coffee, nightlife | Not into urban |
| Fremont Troll | Quick photo op | Expecting more |
| Gas Works Park | City skyline views | Cloudy |
| University of Washington | Cherry blossoms (March), beautiful campus | Outside spring |

## Tourist Traps (Skip or Minimize)

### Gum Wall
- **Reality**: 5-minute photo op max
- **Gross factor**: Yes

### Original Starbucks
- **Reality**: Same coffee as any Starbucks, long line
- **Do**: Quick photo of the sign, move on

### Seattle Underground Tour
- **Mixed reviews**: Some love it, some find it slow
- **Alternative**: Bill Speidel version is best if you go

### Duck Tours
- **Skip**: Overpriced, cheesy
- **Better**: Take a ferry (cheaper, better views)

## Free Activities

1. **Pike Place Market** - Walking and watching is free
2. **Olympic Sculpture Park** - Always free
3. **Discovery Park** - Trails and lighthouse
4. **Gas Works Park** - Skyline views
5. **Capitol Hill walking** - Architecture, shops, coffee
6. **First Thursday Art Walk** - Pioneer Square galleries
7. **Ballard Locks** - Engineering marvel, salmon ladder
8. **U-District farmers market** - Saturday mornings

## Rainy Day Options

| Option | Type | Notes |
|--------|------|-------|
| MoPOP | Museum | 3-4 hours |
| SAM (Seattle Art Museum) | Museum | Downtown, solid collection |
| Living Computers Museum | Museum | Tech history (check status) |
| Coffee crawl | Activity | Capitol Hill has 20+ shops |
| Pike Place (covered) | Market | Mostly covered |
| REI Flagship | Store | Massive, fun to explore |
| Bookstores | Browsing | Elliott Bay Book Co. is iconic |

## Seasonal Considerations

| Season | Best Attractions | Avoid |
|--------|------------------|-------|
| Summer (Jul-Sep) | Outdoor parks, ferries, day trips | Indoor museums (waste of nice weather) |
| Fall (Oct-Nov) | Museums, coffee culture, food | Mountain hikes (weather unpredictable) |
| Winter (Dec-Feb) | Holiday markets, museums, food | Outdoor attractions (grey, wet) |
| Spring (Mar-Jun) | UW cherry blossoms, tulips | Crowds at Pike Place |

### visitor-itineraries.md

# Visitor Itineraries - Seattle

## 1-Day Itinerary (Best of Seattle)

### Morning (9am-12pm)
1. **Pike Place Market** (2-3 hours)
   - Arrive at 9am before crowds
   - Watch fish throwing
   - Quick photo at original Starbucks
   - Coffee at a real roaster (not Starbucks)
   - Pike Place Chowder or Beecher's mac and cheese

### Midday (12pm-3pm)
2. **Seattle Center** (2-3 hours)
   - Walk or monorail from downtown
   - Space Needle (or Columbia Center for budget)
   - Chihuly Garden and Glass (highly recommended)
   - Walk through MoPOP building at minimum

### Afternoon/Evening (3pm-8pm)
3. **Capitol Hill** (3+ hours)
   - Coffee at Victrola or Elm
   - Walk Broadway for people watching
   - Dinner at one of many great restaurants
   - Optional: Bar hop if nightlife interests you

**Alternative ending:** Sunset at Kerry Park (best skyline + Rainier view) then dinner in Queen Anne.

---

## 3-Day Itinerary

### Day 1: Downtown Core
- **Morning**: Pike Place Market (see 1-day above)
- **Midday**: Walk waterfront (under construction but still scenic)
- **Afternoon**: Seattle Art Museum or Pioneer Square
- **Evening**: Dinner in Belltown

### Day 2: Seattle Center + Neighborhoods
- **Morning**: Space Needle, Chihuly, MoPOP
- **Lunch**: Queen Anne
- **Afternoon**: Ballard - shops, Locks, breweries
- **Evening**: Dinner in Ballard (The Walrus, Stoneburner)

### Day 3: Outside Downtown
- **Morning**: Capitol Hill coffee and brunch
- **Midday**: University District if interested (campus is beautiful)
- **Afternoon**: Fremont (Troll, Theo Chocolate, quirky shops) or Discovery Park
- **Evening**: Fremont or Wallingford dinner

**Alternative Day 3:** Full day trip to Bainbridge Island (30-min ferry, charming town, wine tasting).

---

## 7-Day Itinerary

### Days 1-3: Core Seattle
Follow 3-day itinerary above.

### Day 4: Eastside
- **Morning**: Drive or Uber to Bellevue
- **Midday**: Bellevue downtown (surprisingly nice), Bellevue Square
- **Afternoon**: Kirkland waterfront (charming), or Woodinville wine tasting
- **Evening**: Dinner in Bellevue or back to Seattle

### Day 5: Day Trip - Mt. Rainier
- **Full day**: 2-hour drive each way
- **Highlights**: Paradise visitor center, Skyline Trail (if summer)
- **Best months**: July-September (snow clears)
- **Winter alternative**: Snoqualmie Falls (30 min) + North Bend small town

### Day 6: Day Trip - Islands or Coast
**Option A: San Juan Islands**
- Take ferry from Anacortes (2 hours north)
- Friday Harbor is main town
- Whale watching, kayaking, small-town vibes
- Full day commitment

**Option B: Bainbridge Island**
- 30-min ferry from downtown Seattle
- Walk to town, wine tasting, easy half-day
- Combine with Poulsbo (Scandinavian town)

### Day 7: Relaxed Exploration
- Sleep in
- Revisit favorite neighborhood
- Shopping (Nordstrom flagship downtown)
- Final Pike Place visit for souvenirs
- Early dinner, pack up

---

## Weather-Adjusted Planning

### Sunny Day (Rare Treasure)
Drop everything and go outside:
- Discovery Park
- Alki Beach
- Kerry Park sunset
- Gas Works Park
- Any mountain day trip

### Grey But Dry (Typical)
- Outdoor activities still fine
- Layer up
- Parks and walks work

### Rainy Day
- Pike Place (mostly covered)
- Museums (MoPOP, SAM, Chihuly)
- Coffee crawl
- Shopping

### Beautiful Summer Day (Jul-Sep)
- Ferry to Bainbridge
- Hike (Rattlesnake Ledge is close and easy)
- Outdoor dining
- Gas Works Park evening

---

## Neighborhood Time Allocations

| Neighborhood | Time Needed | Best For |
|--------------|-------------|----------|
| Pike Place + Downtown | 3-4 hours | First visit essential |
| Seattle Center | 3-4 hours | Space Needle, museums |
| Capitol Hill | 2-4 hours | Walking, coffee, food |
| Ballard | 3-4 hours | Locks, shops, dining |
| Fremont | 1-2 hours | Quick quirky stop |
| U-District | 1-2 hours | Campus, farmers market |
| Queen Anne | 1-2 hours | Kerry Park viewpoint |

---

## Logistics Tips

1. **Stay downtown or Capitol Hill** - Most walkable for tourists
2. **Skip the car** for Days 1-3 - Light rail + Uber works
3. **Rent car only for** day trips (Day 4-6)
4. **Book ahead**: Popular restaurants, whale watching, Mt. Rainier in summer
5. **Ferries**: Arrive 30-60 min early for walk-on, 1+ hour for car

### visitor-lodging.md

# Visitor Lodging - Seattle

## Best Areas to Stay

### Downtown (Pike Place area)
**Best for**: First-time visitors, business travelers
- Walk to Pike Place, waterfront, major attractions
- Cons: Touristy, some blocks feel empty at night, pricier

**Hotels**:
| Hotel | Price Range | Notes |
|-------|-------------|-------|
| Four Seasons | $$$$ | Best in class, waterfront |
| Inn at the Market | $$$ | Boutique, overlooks Pike Place |
| Thompson Seattle | $$$ | Rooftop bar, modern |
| Hyatt Regency | $$-$$$ | Solid business option |
| Ace Hotel | $$ | Hip, minimalist |

### Capitol Hill
**Best for**: Walkability, nightlife, younger travelers
- Best urban neighborhood in Seattle
- Restaurants, bars, coffee on every block
- Walk to downtown (15-20 min)

**Hotels**:
| Hotel | Price Range | Notes |
|-------|-------------|-------|
| Graduate Seattle | $$-$$$ | Boutique, great location |
| Silver Cloud | $$ | Solid mid-range |

**Airbnb**: Many options, often better value than hotels here.

### Belltown
**Best for**: Nightlife, restaurants, younger travelers
- Between downtown and Seattle Center
- More local than downtown, lots of dining

**Hotels**:
| Hotel | Price Range | Notes |
|-------|-------------|-------|
| Hotel Andra | $$$ | Boutique, stylish |
| Palladian | $$ | Good value |
| Ace Hotel | $$ | Original location |

### South Lake Union
**Best for**: Tech workers, Amazon visits
- New, clean, somewhat soulless
- Walking distance to Seattle Center

**Hotels**:
| Hotel | Price Range | Notes |
|-------|-------------|-------|
| Pan Pacific | $$$ | Amazon-adjacent |
| Moxy | $$ | Modern, fun vibe |
| Residence Inn | $$ | Extended stay |

### Queen Anne (Lower)
**Best for**: Seattle Center visits, quieter nights
- Near Space Needle, Chihuly
- More residential feel

**Hotels**:
| Hotel | Price Range | Notes |
|-------|-------------|-------|
| The Maxwell | $$ | Good value near Seattle Center |

---

## Avoid Staying

| Area | Why |
|------|-----|
| SeaTac/Airport | Only if early flight, no character |
| Industrial District (SODO) | Nothing there for visitors |
| Parts of Pioneer Square | Can feel sketchy at night |
| Far suburbs | Unless visiting specific place |

---

## Budget Options

| Option | Price | Notes |
|--------|-------|-------|
| HI Seattle Hostel | $ | Downtown, clean, social |
| Green Tortoise Hostel | $ | Near Pike Place, backpacker vibe |
| Airbnb (Capitol Hill) | $-$$ | Often better value than hotels |
| Airbnb (Ballard, Fremont) | $-$$ | Great neighborhoods, need transit |
| University Inn | $ | Near UW, basic but cheap |

---

## Luxury Options

| Hotel | Why |
|-------|-----|
| Four Seasons Seattle | Best service, waterfront location |
| Fairmont Olympic | Historic, grand, downtown |
| The Edgewater | On the water, rock history |
| Lotte Hotel | Newer, excellent service |

---

## Tips

1. **Price varies wildly** by season - Summer 50%+ higher
2. **Book ahead** for summer weekends and holidays
3. **Airbnb** often better for 3+ nights or groups
4. **Parking** is $40-60/night at hotels - consider skipping car
5. **Downtown = walkable** but can feel dead at night
6. **Capitol Hill = lively** but noisier, especially weekends
7. **Check event calendar** - Conferences spike prices

### visitor-tips.md

# Visitor Tips - Seattle

## Essential Tips

### Weather Preparation
1. **Layers, layers, layers** - Morning fog, midday sun, evening chill
2. **Skip the umbrella** - Locals don't use them (light drizzle)
3. **Waterproof jacket** - Yes
4. **Check forecast obsessively** - If sunny day predicted, reschedule outdoor plans to catch it

### Transportation
1. **ORCA card** - Get one for light rail and buses
2. **Light rail to airport** - Cheap ($3), easy, 40 min to downtown
3. **Skip rental car** in Seattle proper - You won't need it
4. **Get car for day trips** only - Rainier, islands, wine country
5. **Uber/Lyft** - Works well, reasonable prices

### Money
1. **Budget more than you think** - Seattle is expensive
2. **Tax on food** - ~10.25% (not included in menu prices)
3. **Tipping** - 20% standard, some restaurants add service charge
4. **Cash rarely needed** - Card everywhere

### Pike Place Tips
1. **Go at 9am** - By 11am it's packed
2. **Original Starbucks** - Just take a photo, skip the line
3. **Fish throwing** - Free to watch, happens throughout day
4. **Best food**: Pike Place Chowder, Beecher's, Piroshky Piroshky
5. **Explore lower levels** - Less crowded, interesting shops

### Timing
1. **Summer (Jul-Sep)** - Best weather but busiest, book ahead
2. **May-June** - Shoulder season, fewer tourists, variable weather
3. **Cherry blossoms** - Late March at UW campus
4. **Worst time** - November-February if you hate grey

---

## Day Trips

### Easy (Under 1 hour)
| Destination | Drive Time | Highlights |
|-------------|------------|------------|
| Snoqualmie Falls | 30 min | Stunning waterfall, quick stop |
| Bainbridge Island | 35 min ferry | Charming town, wine, walkable |
| Woodinville | 30 min | 100+ wineries, tasting rooms |
| Tacoma | 40 min | Glass museum, less tourists |

### Medium (1-2 hours)
| Destination | Drive Time | Highlights |
|-------------|------------|------------|
| Mt. Rainier (Paradise) | 2 hr | Iconic mountain, hiking |
| Leavenworth | 2 hr | Bavarian village, kitschy fun |
| La Conner/Tulips | 1.5 hr | April tulip festival |
| Whidbey Island | 1.5 hr | Charming, Deception Pass |

### Full Day (2+ hours)
| Destination | Drive + Ferry | Highlights |
|-------------|---------------|------------|
| San Juan Islands | 3-4 hr total | Orca watching, kayaking |
| Olympic Peninsula | 2-3 hr | Rainforest, beaches, Forks |
| North Cascades | 2.5 hr | Dramatic mountain scenery |
| Portland, OR | 3 hr | Different city vibe |

---

## Local Secrets

### Best Views
1. **Kerry Park** - THE skyline shot (sunset especially)
2. **Gas Works Park** - Downtown across the water
3. **Columbia Center** - Taller than Space Needle, less crowded, cheaper
4. **Alki Beach** - Skyline from across the water

### Best Coffee (Not Starbucks)
| Shop | Location | Known For |
|------|----------|-----------|
| Victrola | Capitol Hill | Classic Seattle |
| Elm Coffee Roasters | Pioneer Square | Minimalist, excellent |
| Milstead | Fremont | Third-wave perfection |
| Caffe Vita | Multiple | Local institution |
| Espresso Vivace | Capitol Hill | Legendary espresso |

### Best Food Values
1. **Pho** - International District, $12-15 fills you up
2. **Tacos** - Truck tacos everywhere, $3-4 each
3. **Dick's Drive-In** - Local burger chain, cheap, cash only
4. **Happy hours** - Many restaurants 4-6pm, significant savings
5. **Pike Place** - Lunch from vendors beats sit-down prices

### Don't Miss
1. **Ballard Locks** - Free, fascinating, salmon in season
2. **Fremont Troll** - Quick photo op under bridge
3. **Gas Works Park sunset** - Magic hour views
4. **Capitol Hill walking** - Just wander Broadway and side streets
5. **Elliott Bay Book Company** - Iconic bookstore, excellent cafe

---

## Common Mistakes

| Mistake | Reality |
|---------|---------|
| Bringing big umbrella | Locals use hoods, light jackets |
| Only visiting downtown | Neighborhoods have the best experiences |
| Skipping coffee culture | This IS Seattle |
| Driving everywhere | Transit works for urban core |
| Underestimating distances | Day trips are longer than they look |
| Going to Pike Place at noon | Crowds kill the experience |
| Expecting sun | Hope for it, plan for grey |
| Not booking summer restaurants | Popular spots fill up |
| Ignoring the Eastside | Bellevue and Kirkland are worth visiting |

---

## Packing List

**Always:**
- Waterproof outer layer
- Layers (fleece, light jacket)
- Comfortable walking shoes
- Sunglasses (for those sunny days)

**Summer:**
- Light clothing
- Sunscreen (UV strong when sunny)
- Hiking shoes if doing day trips

**Winter:**
- Warm layers
- Waterproof everything
- Hat and gloves for mountain trips


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "seattle",
  "displayName": "Seattle",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771539824162,
    "commit": "https://github.com/openclaw/skills/commit/cac70d743997ffdaa0f18fe07a8df086d7f353fa"
  },
  "history": []
}
```

