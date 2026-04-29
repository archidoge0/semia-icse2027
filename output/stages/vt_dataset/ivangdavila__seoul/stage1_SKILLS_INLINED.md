---
name: Seoul
slug: seoul
version: 1.0.0
homepage: https://clawic.com/skills/seoul
description: Navigate Seoul as visitor, resident, tech worker, student, or entrepreneur with neighborhoods, transport, costs, visas, and local insights.
metadata: {"clawdbot":{"emoji":"🏙️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks about Seoul for any purpose: visiting, moving, working, studying, or starting a business. Agent provides practical guidance with current data.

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
| Gangnam, Seocho, Samsung | `neighborhoods-gangnam.md` |
| Hongdae, Mapo, Yeonnam | `neighborhoods-hongdae.md` |
| Itaewon, Hannam, Yongsan | `neighborhoods-itaewon.md` |
| Jongno, Bukchon, Insadong | `neighborhoods-traditional.md` |
| Choosing guide | `neighborhoods-choosing.md` |
| **Food** | |
| Overview & dining scene | `food-overview.md` |
| Korean cuisine essentials | `food-korean.md` |
| International & fine dining | `food-international.md` |
| Best areas for dining | `food-areas.md` |
| Dietary, alcohol, etiquette | `food-practical.md` |
| **Practical** | |
| Moving & settling | `resident.md` |
| Transport (metro, buses, T-money) | `transport.md` |
| Cost of living | `cost.md` |
| Safety & laws | `safety.md` |
| Weather & survival tips | `climate.md` |
| Local services (banking, phone) | `local.md` |
| **Career** | |
| Tech industry & salaries | `tech.md` |
| Business setup & regulations | `business.md` |
| Visas (work, D-10, startup) | `visas.md` |
| Startups & funding | `startup.md` |
| **Lifestyle** | |
| Culture & customs | `culture.md` |
| Healthcare & insurance | `healthcare.md` |
| Schools & education | `education.md` |
| Expat lifestyle & social | `lifestyle.md` |
| Driving & car ownership | `driving.md` |

## Core Rules

### 1. Identify User Context First
- **Role**: Tourist, resident, tech worker, student, entrepreneur
- **Timeline**: Short visit, planning to move, already there
- Load relevant auxiliary file for details

### 2. Housing System (Unique to Korea)
Korean rental system differs fundamentally from Western models:
- **Jeonse (전세)**: Large deposit (50-80% of home value), no monthly rent
- **Wolse (월세)**: Smaller deposit + monthly rent (closer to Western model)
- **Banjiha (반지하)**: Semi-basement units — cheap but humidity issues
- Deposits are refundable but require significant upfront capital
See `cost.md` and `resident.md` for current requirements.

### 3. Cultural Context
Korea has distinct social expectations:
- **Hierarchy**: Age and seniority matter in all interactions
- **Drinking culture**: Refusing drinks from seniors can be awkward
- **Work culture**: Long hours common; "눈치" (nunchi) — reading social cues essential
- **Confucian roots**: Respect for elders, education highly valued
See `culture.md` for detailed guidance.

### 4. Weather Reality
- **Summer (Jun-Aug)**: 25-35°C with monsoon season (장마) — high humidity, heavy rain
- **Winter (Dec-Feb)**: -10 to 5°C — dry, cold, yellow dust (황사) from China
- **Spring/Fall**: Best seasons (April-May, Sep-Oct) — mild and pleasant
See `climate.md` for monthly breakdown and survival strategies.

### 5. Current Data (Feb 2026)

| Item | Range |
|------|-------|
| Studio jeonse (Gangnam) | ₩150-250M (~$110K-185K deposit) |
| Studio wolse (Gangnam) | ₩10M deposit + ₩800K-1.2M/month |
| Studio wolse (Mapo/Hongdae) | ₩5M deposit + ₩600K-900K/month |
| Senior SWE salary | ₩70-120M/year (~$52K-89K) |
| Metro single ride | ₩1,400 (~$1) |
| Dinner (Korean BBQ) | ₩15,000-25,000/person |
| International school | ₩25-40M/year |

### 6. Cost Reality
Seoul is moderately expensive with some surprises:
- **Housing**: Jeonse requires huge capital; wolse more accessible
- **Food**: Cheap Korean food ($5-8), expensive imports/Western
- **Healthcare**: Excellent and affordable (national insurance)
- **Transport**: Very cheap (metro + bus integrated)
- **Hidden costs**: Key money (보증금), maintenance fees (관리비)

### 7. Transit Excellence
Unlike car-centric cities, Seoul has world-class public transit:
- **Metro**: 23 lines, 700+ stations, covers entire metropolitan area
- **Buses**: Comprehensive network, color-coded by distance
- **T-money card**: Essential — works on all transport, convenience stores
- **KTX**: High-speed rail to other cities (Busan: 2.5 hours)
- **Taxis**: Cheap by Western standards, Kakao T app for ride-hailing
Most residents don't need cars. See `transport.md`.

### 8. Neighborhood Matching

| Profile | Best Areas |
|---------|------------|
| Young professionals | Gangnam, Seocho, Yeoksam |
| Creatives & nightlife | Hongdae, Yeonnam-dong, Itaewon |
| Families (Korean schools) | Apgujeong, Bundang, Songpa |
| Families (International schools) | Hannam, Yongsan, Pangyo |
| Budget-conscious | Sinchon, Noryangjin, outer Mapo |
| Traditional vibes | Bukchon, Samcheong-dong, Jongno |
| Tech workers | Pangyo (Korea's Silicon Valley), Gangnam |

## Visa Overview

Korea has multiple pathways for foreigners:
- **E-7**: Skilled worker visa (employer sponsorship required)
- **E-7-1**: IT specialist visa (points-based, easier)
- **D-10**: Job-seeking visa (up to 2 years)
- **D-8**: Corporate investment visa (startup founders)
- **F-2-7**: Points-based residency (long-term)
- **F-5**: Permanent residency (after 5+ years)
- **K-ETA**: Visa-free entry for most Western countries (tourism)

See `visas.md` for current requirements and processes.

## Tech Industry Context

Seoul + Pangyo form Korea's tech hub:
- **Chaebols**: Samsung, LG, SK, Hyundai — stable but rigid
- **Naver/Kakao**: Internet giants, more startup-like culture
- **Startups**: Growing ecosystem, especially fintech and gaming
- **Work culture**: Long hours, hierarchy, but changing in tech
- **English**: Limited outside international companies

Salaries lower than US/Europe but:
- Lower taxes (income tax ~15-20% typical)
- National health insurance (3-4% of salary)
- Lower cost of living for daily expenses

See `tech.md` for detailed comparison and job hunting strategies.

## Seoul-Specific Traps

- **Jeonse scams** — Always use certified real estate agents (공인중개사). Verify ownership.
- **No tipping** — Tipping is not expected and can be awkward.
- **Cash still matters** — Many small shops don't take foreign cards. Get Korean bank account.
- **Apartment numbering** — Buildings count ground floor as 1F. "5th floor" = 6th floor Western.
- **Age calculation** — Korea uses "Korean age" (+1-2 years). Being phased out but still used socially.
- **Sunday closures** — Some traditional markets and restaurants close Sundays.
- **Phone addiction** — Everyone uses KakaoTalk. No Kakao = social isolation.
- **Noise complaints** — Apartments have thin walls. Neighbor conflicts common.
- **Yellow dust season** — March-May, check air quality (미세먼지) before going out.
- **Work dinner expectations** — Declining 회식 (hweshik) can hurt career. Know when it's optional.

## Legal Awareness

Key laws visitors/residents must know:
- **Drugs**: Zero tolerance. Cannabis = prison. Even prior use detected = deportation.
- **Photography**: Illegal to photograph people without consent (strict enforcement)
- **Noise**: Noise after 10 PM can result in fines
- **Alcohol**: Legal at 19 (Korean age). Public drinking is legal.
- **Smoking**: Banned in most public places. Designated areas only.
- **National Service**: Korean male citizens must serve ~18 months military
- **Defamation**: Truth is NOT a defense. Accurate criticism can be prosecuted.

See `safety.md` for comprehensive legal guidance.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `dubai` — Similar city guide for Dubai with neighborhoods, visas, and expat life
- `korean` — Learn Korean language with structured lessons and practice
- `travel` — Plan trips with itineraries, packing lists, and logistics
- `food` — Explore cuisines, recipes, and dining recommendations
- `money` — Personal finance, budgeting, and expense tracking

## Feedback

- If useful: `clawhub star seoul`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### business.md

# Seoul Business Setup Guide

## Company Types

### Corporation (주식회사 / 유한회사)

**주식회사 (Jusik Hoesa)** — Stock Company
- Most common for larger businesses
- Shareholders, board of directors
- Minimum capital: ₩100M for foreign investment
- Can issue stock

**유한회사 (Yuhan Hoesa)** — Limited Liability Company
- Simpler structure
- Fewer reporting requirements
- Good for small businesses
- No stock issuance

### Branch Office vs Subsidiary

| Type | Description | Liability |
|------|-------------|-----------|
| **Branch** | Extension of foreign parent | Parent liable |
| **Subsidiary** | Separate Korean entity | Limited to Korean entity |
| **Liaison** | Non-commercial activities only | Parent liable |

---

## Registration Process

### Steps to Register

1. **Reserve company name** — Korean + English name
2. **Draft articles of incorporation**
3. **Open bank account** — Deposit capital
4. **Register with court** — Company registry
5. **Tax registration** — National Tax Service
6. **Business license** — If required for industry

### Timeline
- Basic registration: 2-4 weeks
- With visa processing: 4-8 weeks

### Costs

| Item | Cost |
|------|------|
| Registration tax | ~1% of capital |
| Legal fees | ₩3-10M |
| Accounting setup | ₩1-3M |
| Bank account | Free |
| Address (virtual) | ₩500K-2M/year |

---

## Foreign Investment

### KOTRA (Korea Trade-Investment Promotion Agency)

**Services**
- Investment consulting (free)
- Market research
- Partner matching
- Visa support

**Website**: investkorea.org

### Foreign Investment Zones

**Benefits** for qualifying investments:
- Tax reductions (corporate, income)
- Reduced rent on industrial land
- Cash grants (sometimes)
- Regulatory support

### Minimum Investment (D-8 Visa)

**Standard**: ₩100M (~$74K)

**Reduced options**:
- TIPS program participants
- Tech startups with government support
- Partnership with Korean entity

---

## Taxes

### Corporate Tax

| Taxable Income | Rate |
|----------------|------|
| Up to ₩200M | 9% |
| ₩200M - 20B | 19% |
| ₩20B - 300B | 21% |
| Over ₩300B | 24% |

**Local tax**: Additional 1-2.4%
**Effective rate**: ~25% for most businesses

### VAT (부가가치세)

- **Rate**: 10%
- **Filing**: Quarterly
- **Some exemptions**: Education, medical, financial services

### Withholding Tax

| Payment Type | Rate |
|--------------|------|
| Dividends to foreign shareholder | 20% |
| Interest | 14% |
| Royalties | 20% |
| Service fees | Varies |

**Tax treaties** may reduce rates.

---

## Accounting & Compliance

### Requirements

**Bookkeeping**: Required for all companies
**Audit**: Required for companies over ₩12B revenue
**Filing**: Annual corporate tax return

### Fiscal Year
- Can choose any 12-month period
- December 31 most common

### Penalties
- Late filing: 20% surcharge
- Underreporting: Up to 40%
- Criminal penalties for fraud

### Finding Accountants

**Big 4** (expensive but comprehensive):
- Samil PwC, Samjong KPMG, Ernst & Young, Deloitte Anjin

**Local firms** (more affordable):
- Many specialize in foreign clients
- KOTRA can recommend

---

## Banking

### Business Account Requirements

- Company registration certificate
- Business license
- Representative's ID (passport + ARC)
- Articles of incorporation
- Board resolution (if applicable)

### Recommended Banks

| Bank | Notes |
|------|-------|
| **KEB Hana** | Good for foreign companies |
| **Shinhan** | Large network |
| **Woori** | Government-connected |
| **Citibank Korea** | International banking |

### Multi-Currency Accounts
- Available at major banks
- Useful for international transactions
- Some restrictions on foreign exchange

---

## Hiring Employees

### Employment Law Basics

**Probation**: Up to 3 months typical
**Working hours**: 40 hours/week standard
**Overtime**: Premium pay required (150%)
**Minimum wage (2026)**: ~₩10,000/hour

### Mandatory Benefits

| Benefit | Employer Share |
|---------|----------------|
| National Pension | 4.5% |
| Health Insurance | 3.5% |
| Employment Insurance | ~1% |
| Industrial Accident | ~1% |
| **Total** | ~10% |

### Severance (퇴직금)

**Legally required**: 1 month salary per year worked
- Accrues continuously
- Paid upon termination
- Tax-advantaged for employee

### Termination

**Difficult in Korea**
- Just cause required
- 30 days notice
- Severance must be paid
- Wrongful termination lawsuits common

---

## Office Space

### Options

| Type | Monthly Cost | Best For |
|------|--------------|----------|
| Virtual office | ₩500K-1M | Registration only |
| Coworking desk | ₩500K-1M | Solo/small team |
| Coworking office | ₩1-3M | Small team |
| Serviced office | ₩3-10M | Established team |
| Traditional lease | Varies | Long-term |

### Popular Areas

**Gangnam/Seocho**: Premium, expensive
**Yeouido**: Financial district
**Mapo/Hongdae**: Startups, creative
**Pangyo**: Tech companies
**Seoul Station/Yongsan**: Emerging, central

### Lease Terms

**Traditional Office**
- Jeonse (key money) or monthly rent
- 2-5 year terms typical
- Maintenance fees additional
- Interior fit-out often required

---

## Government Support

### Startup Support Programs

**TIPS (Tech Incubator Program for Startup)**
- Up to ₩500M funding
- Mentorship
- Visa support
- No equity taken

**K-Startup Grand Challenge**
- For foreign startups
- Visa + funding + office
- Annual program

**Born2Global**
- Helps Korean startups go global
- Resources for foreign founders too

### Resources

| Organization | Service |
|--------------|---------|
| **KOTRA** | Investment consulting |
| **KISED** | Startup support |
| **Seoul Business Agency** | Seoul-focused support |
| **D.Camp** | Startup ecosystem |
| **SparkLabs** | Accelerator |

---

## Industry Regulations

### Regulated Industries

**Heavy Regulation**
- Finance (banking, insurance, securities)
- Healthcare
- Telecommunications
- Broadcasting
- Defense

**Some Regulation**
- Food service
- Education
- Real estate
- Transportation

### Foreign Ownership Restrictions

Some industries have limits:
- Broadcasting: 49% max
- Airlines: 49% max
- Agriculture: Various restrictions
- Defense: Restricted

---

## Practical Tips

### Cultural Business Practices

**Meetings**
- Hierarchy matters — senior person leads
- Business cards exchanged formally
- Relationship building before business
- Decisions may take time

**Communication**
- Indirect communication common
- "We'll consider it" may mean no
- Korean language helps significantly

**Entertainment**
- Business dinners common
- Drinking expected (but manageable)
- Golf popular for relationship building

### Success Factors

✅ Local partner or advisor
✅ Korean language capability
✅ Patience with process
✅ Strong relationships (인맥)
✅ Understanding of hierarchy

### climate.md

# Seoul Weather & Climate Guide

## Overview

Seoul has four distinct seasons with hot, humid summers and cold, dry winters. Best times to visit are spring (April-May) and fall (September-October).

### Annual Overview

| Season | Months | Temperature | Character |
|--------|--------|-------------|-----------|
| **Spring** | Mar-May | 5-20°C | Mild, cherry blossoms, yellow dust |
| **Summer** | Jun-Aug | 25-35°C | Hot, humid, monsoon (장마) |
| **Fall** | Sep-Nov | 10-25°C | Crisp, fall foliage, clear skies |
| **Winter** | Dec-Feb | -10 to 5°C | Cold, dry, occasional snow |

---

## Month by Month

### January
- **Temp**: -6 to 1°C
- **Conditions**: Cold, dry, occasional snow
- **What to pack**: Heavy coat, thermal layers, hand warmers
- **Events**: New Year celebrations

### February
- **Temp**: -4 to 4°C
- **Conditions**: Cold but slightly warming
- **What to pack**: Winter coat, layers
- **Events**: Lunar New Year (설날) — many closures

### March
- **Temp**: 2 to 12°C
- **Conditions**: Warming but yellow dust begins
- **What to pack**: Layers, KF94 masks for dust
- **Events**: Independence Movement Day (3/1)

### April
- **Temp**: 8 to 18°C
- **Conditions**: Cherry blossom season! Yellow dust continues
- **What to pack**: Light jacket, allergy meds
- **Events**: Cherry Blossom Festival (Yeouido)

### May
- **Temp**: 14 to 24°C
- **Conditions**: Beautiful weather, pre-monsoon
- **What to pack**: Light clothes, light jacket for evenings
- **Events**: Children's Day, Buddha's Birthday

### June
- **Temp**: 20 to 28°C
- **Conditions**: Humid, monsoon (장마) begins late June
- **What to pack**: Umbrella, rain jacket, breathable clothes
- **Events**: Memorial Day (6/6)

### July
- **Temp**: 24 to 30°C
- **Conditions**: Peak monsoon, heavy rain, very humid
- **What to pack**: Waterproof everything, portable fan
- **Events**: Indoor activities recommended

### August
- **Temp**: 24 to 31°C
- **Conditions**: Hot, humid, monsoon ending
- **What to pack**: Lightest clothes, umbrella still useful
- **Events**: Liberation Day (8/15)

### September
- **Temp**: 18 to 26°C
- **Conditions**: Beautiful, cooling, clear skies
- **What to pack**: Light clothes, jacket for evening
- **Events**: Chuseok (추석) — major holiday, closures

### October
- **Temp**: 10 to 20°C
- **Conditions**: Peak fall foliage, perfect weather
- **What to pack**: Layers, light jacket
- **Events**: Hangeul Day (10/9)

### November
- **Temp**: 3 to 12°C
- **Conditions**: Getting cold, clear skies
- **What to pack**: Medium coat, scarf
- **Events**: —

### December
- **Temp**: -4 to 4°C
- **Conditions**: Cold, dry, festive atmosphere
- **What to pack**: Heavy coat, winter accessories
- **Events**: Christmas, New Year preparations

---

## Monsoon Season (장마)

### What to Expect

**Timing**: Late June to late July (varies yearly)

**Characteristics**:
- Heavy, continuous rain (not brief showers)
- High humidity (90%+)
- Flooding in some areas
- Occasional landslide warnings

### Survival Tips

**Gear**
- Waterproof shoes (not canvas)
- Quality umbrella (compact for metro)
- Waterproof bag for electronics
- Spare clothes at work

**Behavior**
- Check weather before going out
- Avoid basement apartments during heavy rain
- Indoor activities: Museums, shopping, cafés
- Embrace 치맥 (chicken + beer) indoors

**Transportation**
- Metro unaffected
- Buses can be delayed
- Taxis harder to find
- Avoid driving if possible

---

## Yellow Dust (황사) & Fine Dust (미세먼지)

### What Is It?

**Yellow Dust (황사)**
- Seasonal dust storms from China/Mongolia deserts
- Season: March-May
- Natural phenomenon

**Fine Dust (미세먼지)**
- Year-round air pollution
- Worst: Winter and spring
- Mix of local and Chinese sources

### Health Impact

| Level | Action |
|-------|--------|
| Good (좋음) | Normal activity |
| Moderate (보통) | Sensitive groups careful |
| Unhealthy (나쁨) | Limit outdoor activity |
| Very Unhealthy (매우 나쁨) | Stay indoors, mask outside |

### Protection

**Masks**
- KF94 (Korean standard) = N95 equivalent
- Available everywhere (convenience stores, pharmacies)
- Wear when AQI exceeds 100

**Apps**
- 에어코리아 (official Korean)
- AirVisual
- Check daily before outdoor activities

**Indoor**
- Air purifiers common in Korean homes
- Most buildings have filtered air
- Consider buying purifier if staying long-term

---

## Winter Survival

### Temperatures

**Range**: -15°C to 5°C

**Feels Like**: Colder due to wind chill

### Heating

**Ondol (온돌)** — Floor heating
- Traditional Korean heating
- Very warm floors
- Sleep on floor = warmest spot

**Modern Apartments**
- Central heating
- Electric or gas
- Adjust thermostat

**Costs**
- Heating bills: ₩100,000-300,000/month in winter
- Keep doors closed
- Thermal curtains help

### What to Wear

**Essential**
- Padded coat (패딩) — Everyone wears them
- Thermal underwear
- Scarf, gloves, hat
- Warm boots (waterproof for snow)
- Hand warmers (핫팩) — Available everywhere

**Layering**
1. Thermal base layer
2. Sweater/fleece
3. Down jacket or padded coat
4. Adjust for indoor heating (often hot)

### Indoor vs Outdoor

**The challenge**: Indoor spaces are VERY warm

**Solution**:
- Layer up for outside
- Expect to strip down inside
- Carry items in bag

---

## Summer Survival

### Temperatures

**Range**: 28-35°C
**Humidity**: 80-90%
**Feels Like**: Much hotter (heat index 40°C+)

### Staying Cool

**Outdoors**
- Portable fan (손풍기) — Everyone has one
- UV umbrella (양산)
- Light, breathable clothing
- Stay hydrated (water, sports drinks)

**Schedule**
- Outdoor activities: Early morning or evening
- Peak heat: 12-4 PM — Stay indoors

**Indoor Options**
- Cafés (air-conditioned, unlimited time)
- Shopping malls (air-conditioned paradise)
- Museums
- Jjimjilbang (saunas — hot rooms, but cold rooms too)

### Summer Drinks

| Drink | Korean | What It Is |
|-------|--------|------------|
| Iced Americano | 아아 (ah-ah) | Essential |
| Sikhye | 식혜 | Sweet rice drink |
| Boricha | 보리차 | Cold barley tea |
| Sujeonggwa | 수정과 | Cinnamon punch |
| Bingsu | 빙수 | Shaved ice dessert |

### Summer Foods

**Cooling dishes**:
- **Naengmyeon** (냉면) — Cold buckwheat noodles
- **Kongguksu** (콩국수) — Cold soy milk noodles
- **Samgyetang** (삼계탕) — Hot chicken soup (fight heat with heat!)
- **Patbingsu** (팥빙수) — Red bean shaved ice

---

## Best Times to Visit

### Peak Seasons

**Spring (April-May)**
- ✅ Cherry blossoms (early April)
- ✅ Perfect temperatures
- ✅ Outdoor activities
- ❌ Yellow dust
- ❌ Crowded parks
- ❌ Higher prices

**Fall (September-October)**
- ✅ Best weather overall
- ✅ Fall foliage (late October)
- ✅ Clear skies
- ❌ Chuseok closures (September)
- ❌ Peak tourist season
- ❌ Higher prices

### Off-Seasons

**Winter (December-February)**
- ✅ Fewer tourists
- ✅ Lower prices
- ✅ Christmas atmosphere
- ✅ Korean BBQ season
- ❌ Very cold
- ❌ Seollal closures (January/February)

**Summer (June-August)**
- ✅ Festivals, events
- ✅ Han River activities
- ❌ Monsoon rain
- ❌ Extreme humidity
- ❌ School vacation = crowds

### Recommendation

| Priority | Best Time |
|----------|-----------|
| First visit | Late September - October |
| Cherry blossoms | Early April (check forecast) |
| Budget travel | November or early December |
| Indoor focus | July (accept the rain) |
| Skiing | January-February (+ day trip) |

### cost.md

# Seoul Cost of Living

## Overview

Seoul is moderately expensive — cheaper than Tokyo or Singapore, comparable to Barcelona, more expensive than Bangkok.

### Monthly Budget Estimates

| Lifestyle | Single | Couple |
|-----------|--------|--------|
| **Survival** | ₩1,500,000 | ₩2,500,000 |
| **Comfortable** | ₩2,500,000 | ₩4,000,000 |
| **Very Comfortable** | ₩4,000,000+ | ₩6,000,000+ |

**Exchange rate reference**: ₩1,350 ≈ $1 USD (Feb 2026)

---

## Housing

### Rental Systems

**Jeonse (전세)** — Key Money System
- Large deposit (50-80% of property value)
- No monthly rent
- Deposit returned when leaving
- Landlord invests your deposit

| Area | Studio Jeonse |
|------|---------------|
| Gangnam | ₩180-280M |
| Hongdae | ₩80-150M |
| Itaewon | ₩100-180M |
| Jongno | ₩70-130M |

**Wolse (월세)** — Monthly Rent
- Smaller deposit (1-20 months rent)
- Regular monthly payment
- More accessible for foreigners

| Area | Studio Deposit | Studio Monthly |
|------|----------------|----------------|
| Gangnam | ₩10-30M | ₩800K-1.5M |
| Hongdae | ₩3-8M | ₩400K-700K |
| Itaewon | ₩5-12M | ₩500K-900K |
| Jongno | ₩3-10M | ₩350K-600K |

### Additional Housing Costs

| Item | Cost |
|------|------|
| **관리비** (Maintenance fee) | ₩50,000-150,000/month |
| **Agent fee** | Half month rent (one-time) |
| **Key money (권리금)** | Sometimes required |
| **Utilities** | ₩100,000-200,000/month |

### Utility Breakdown

| Utility | Monthly |
|---------|---------|
| Electricity | ₩30,000-80,000 |
| Gas | ₩20,000-60,000 |
| Water | ₩10,000-30,000 |
| Internet | ₩30,000-50,000 |
| Phone | ₩50,000-80,000 |

---

## Food

### Budget Food

| Item | Cost |
|------|------|
| Convenience store meal | ₩3,000-5,000 |
| Kimbap shop | ₩3,500-5,000 |
| University area meal | ₩5,000-7,000 |
| Street food snack | ₩2,000-4,000 |
| Supermarket ramyeon (5 pack) | ₩3,000-4,000 |

### Mid-Range Food

| Item | Cost |
|------|------|
| Korean BBQ (per person) | ₩15,000-25,000 |
| Nice restaurant lunch | ₩10,000-15,000 |
| Coffee shop | ₩4,500-7,000 |
| Chicken delivery | ₩18,000-25,000 |
| Pizza delivery | ₩20,000-35,000 |

### Upscale Food

| Item | Cost |
|------|------|
| Fine dining | ₩100,000-200,000+ |
| Premium Korean BBQ | ₩50,000-100,000 |
| Wine at restaurant | ₩50,000-100,000+ |
| Hotel brunch | ₩80,000-120,000 |

### Monthly Food Budgets

| Style | Monthly |
|-------|---------|
| Extreme budget (cooking only) | ₩300,000-400,000 |
| Mostly cooking, some eating out | ₩500,000-700,000 |
| Regular eating out | ₩800,000-1,200,000 |
| Frequent dining, delivery | ₩1,500,000+ |

### Groceries

| Item | Price |
|------|-------|
| Rice (10kg) | ₩30,000-50,000 |
| Eggs (30) | ₩6,000-9,000 |
| Milk (1L) | ₩2,500-3,500 |
| Chicken breast (100g) | ₩1,500-2,500 |
| Pork belly (100g) | ₩2,000-3,000 |
| Korean beef (100g) | ₩5,000-15,000+ |
| Imported cheese | ₩8,000-15,000 |
| Wine (bottle) | ₩15,000-50,000+ |

**Where to Shop**
| Store | Type |
|-------|------|
| E-Mart, Homeplus | Big box |
| E-Mart Everyday | Smaller convenience |
| Costco | Bulk (membership) |
| Traditional markets | Produce, meat |
| Coupang | Online delivery |

---

## Transportation

### Monthly Estimates

| Method | Monthly |
|--------|---------|
| Metro/bus only | ₩50,000-80,000 |
| Metro + occasional taxi | ₩100,000-150,000 |
| Taxi-heavy | ₩300,000+ |
| Car ownership | ₩500,000-1,000,000 |

### Single Ride Costs

| Method | Cost |
|--------|------|
| Metro (basic) | ₩1,400 |
| Bus | ₩1,200 |
| Taxi (base) | ₩4,800 |
| Taxi (typical trip) | ₩8,000-15,000 |

---

## Healthcare

### National Health Insurance (NHI)

**Cost**: ~3.5% of income (split with employer)

**Coverage**:
- Hospital visits: 20-40% copay
- Prescriptions: 30% copay
- Emergency: Covered
- Dental: Partially covered

### Out-of-Pocket Examples

| Service | Cost (with NHI) |
|---------|-----------------|
| Doctor visit (clinic) | ₩5,000-20,000 |
| Specialist visit | ₩15,000-40,000 |
| Dental cleaning | ₩30,000-50,000 |
| Dental filling | ₩30,000-80,000 |
| Hospital day | ₩50,000-100,000 |
| MRI scan | ₩100,000-200,000 |

### Private Insurance
- Optional supplemental coverage
- ₩50,000-200,000/month depending on coverage
- Covers extras: private rooms, non-covered treatments

---

## Entertainment

### Going Out

| Activity | Cost |
|----------|------|
| Movie ticket | ₩12,000-15,000 |
| Beer at bar | ₩6,000-10,000 |
| Cocktail | ₩15,000-25,000 |
| Club entry | ₩10,000-30,000 |
| Karaoke (노래방) per hour | ₩15,000-25,000 |
| Gym membership | ₩80,000-150,000/month |
| Yoga class | ₩100,000-200,000/month |

### Cultural Activities

| Activity | Cost |
|----------|------|
| Palace entry | ₩3,000 (free with hanbok) |
| Museum (major) | ₩10,000-15,000 |
| National Museum | Free |
| Concert tickets | ₩50,000-200,000 |
| K-pop concert | ₩100,000-300,000+ |
| Temple stay | ₩50,000-100,000 |

---

## Comparison with Other Cities

| City | Rent (1BR center) | Meal (mid-range) | Metro |
|------|-------------------|------------------|-------|
| Seoul | ₩1,200,000 ($890) | ₩15,000 ($11) | ₩1,400 ($1) |
| Tokyo | ¥180,000 ($1,200) | ¥1,500 ($10) | ¥200 ($1.30) |
| Singapore | S$2,500 ($1,900) | S$15 ($11) | S$2 ($1.50) |
| Barcelona | €1,200 ($1,300) | €15 ($16) | €2.40 ($2.60) |
| Bangkok | ฿15,000 ($420) | ฿150 ($4) | ฿40 ($1.10) |

---

## Tax Considerations

### Income Tax

| Annual Income | Rate |
|---------------|------|
| Up to ₩14M | 6% |
| ₩14M-50M | 15% |
| ₩50M-88M | 24% |
| ₩88M-150M | 35% |
| ₩150M-300M | 38% |
| ₩300M-500M | 40% |
| Over ₩500M | 42% |

**Effective rates much lower** due to deductions:
- Typical employee pays 10-20% effective rate
- Social insurance contributions additional ~9%

### What's Deducted

| Deduction | Rate |
|-----------|------|
| National Pension | 4.5% |
| Health Insurance | 3.5% |
| Employment Insurance | 0.9% |
| Long-term Care | 0.5% |
| **Total Social** | ~9% |

### Foreigners
- Same tax rates as Koreans
- Some tax treaties for reduced rates
- Exit interview required before leaving (tax clearance)

---

## Budget Templates

### Student/Entry-Level (₩1,800,000/month)

| Category | Amount |
|----------|--------|
| Room (goshiwon/shared) | ₩500,000 |
| Utilities | ₩50,000 |
| Food (mostly cooking) | ₩400,000 |
| Transport | ₩60,000 |
| Phone | ₩50,000 |
| Personal | ₩200,000 |
| Savings | ₩540,000 |

### Young Professional (₩3,000,000/month)

| Category | Amount |
|----------|--------|
| Studio (wolse) | ₩800,000 |
| Utilities + management | ₩150,000 |
| Food | ₩600,000 |
| Transport | ₩100,000 |
| Phone/internet | ₩80,000 |
| Entertainment | ₩300,000 |
| Personal | ₩200,000 |
| Savings | ₩770,000 |

### Comfortable Single (₩5,000,000/month)

| Category | Amount |
|----------|--------|
| 1BR apartment | ₩1,500,000 |
| Utilities + management | ₩200,000 |
| Food (eating out often) | ₩1,000,000 |
| Transport (inc. taxi) | ₩200,000 |
| Phone/internet | ₩100,000 |
| Entertainment | ₩500,000 |
| Personal/shopping | ₩400,000 |
| Savings | ₩1,100,000 |

### culture.md

# Seoul Culture & Customs Guide

## Core Cultural Values

### Confucian Foundations

Korean society is built on Confucian principles:

**효 (Hyo)** — Filial Piety
- Respect for parents, elders
- Children care for aging parents
- Family decisions often collective

**예 (Ye)** — Propriety/Etiquette
- Proper behavior in social situations
- Formal speech with elders
- Bowing, honorifics

**충 (Chung)** — Loyalty
- To company, school, country
- Strong group identity
- Alumni networks matter

### Hierarchy (서열)

**Age matters — a lot**
- Koreans ask age early to establish hierarchy
- Older person eats first, drinks first
- Language changes based on age/status

**How to navigate**
- Learn basic honorifics (요 endings)
- Follow others' lead
- Err on side of formality

### Nunchi (눈치)

**Reading the room**
- Unspoken social awareness
- Understanding context and cues
- Knowing what's appropriate without being told

**Why it matters**
- Direct refusal is rare
- Silence can mean disagreement
- Watch for non-verbal cues

---

## Social Etiquette

### Meeting People

**Greetings**
- Bow slightly (15-30 degrees)
- Handshake common in business
- Both acceptable together
- Say "안녕하세요" (annyeonghaseyo)

**Business Cards**
- Still important in Korea
- Offer/receive with both hands
- Look at it before putting away
- Don't write on it

**Names**
- Family name first (Kim Min-jun = Kim is surname)
- Use title + surname (Kim-bujang-nim = Director Kim)
- First names only with close friends/permission

### Dining

**Before Eating**
- Wait for eldest to start
- "잘 먹겠습니다" (jal meokgesseumnida) — I will eat well
- Hold rice bowl, don't lift soup bowl

**During Meal**
- Don't pour your own drink
- Receive drinks with both hands (from elders)
- Turn away from elders when drinking
- Slurping noodles is okay

**Paying**
- Fighting over bill is common (let them win sometimes)
- Eldest often pays
- Dutch treat (각자) growing but not default
- No tipping

### Drinking

**Drinking Culture**
- Heavy drinking is social norm
- Refusing first drink is awkward
- After first drink, can decline or sip slowly
- 회식 (hoeshik) = work drinking dinners

**Drinking Etiquette**
- Pour for others, they pour for you
- Don't fill own glass
- Two hands when receiving from senior
- Turn away from senior when drinking

**How to Handle**
- Pace yourself
- Eat while drinking (안주)
- Acceptable excuses: health, religion, designated driver
- Nobody forces — but declining has social cost

---

## Communication Style

### Indirect Communication

**What They Say vs. Mean**

| What They Say | What It Often Means |
|---------------|---------------------|
| "We'll consider it" | Probably no |
| "It's a bit difficult" | No |
| "Let's discuss later" | I don't want to |
| "I'll try" | Low commitment |
| "It's interesting" | I don't like it |

**Why**
- Direct refusal causes loss of face (체면)
- Maintaining harmony (조화) is priority
- Relationships more important than transactions

### Saving Face (체면)

**Critical concept**
- Public criticism is serious insult
- Don't point out errors publicly
- Praise in public, correct in private
- Self-deprecation is polite

**For you**
- Accept compliments humbly
- Don't brag
- Acknowledge others' contributions

---

## Gender & Relationships

### Traditional vs Modern

**Traditional Expectations**
- Men as providers
- Women managing home
- Confucian gender roles

**Modern Reality**
- High female education and employment
- Gender equality improving but gaps remain
- Younger generation more progressive

### Dating

**Dating Culture**
- Couples often match (same clothes, accessories)
- 100-day anniversaries celebrated
- 14th of each month = different "day" (White Day, etc.)
- Parents' approval still matters for marriage

**For Foreigners**
- Dating Koreans is common
- Language can be barrier
- Cultural differences around family, expectations

### LGBTQ+

**Legal Status**
- Not illegal, but not protected
- Same-sex marriage not recognized

**Social Reality**
- Conservative overall
- Youth more accepting
- Itaewon = most open area
- Workplace: Coming out is risky

---

## Religion

### Religious Landscape

| Religion | % Population |
|----------|--------------|
| No religion | ~55% |
| Protestant Christianity | ~20% |
| Buddhism | ~15% |
| Catholicism | ~8% |
| Other | ~2% |

### Religious Practice

**Christianity**
- Highly active (Sunday services, Wednesday prayers)
- Strong church communities
- Evangelical presence strong
- Megachurches (Yoido Full Gospel)

**Buddhism**
- Temple stays popular
- Less daily practice for most
- Traditional holidays observed

### For Visitors

**Temple Etiquette**
- Remove shoes
- Bow to Buddha statues (optional)
- No photography of worshippers
- Quiet, respectful

**Church Visits**
- Dress modestly
- Stand/sit when others do
- You may be enthusiastically welcomed

---

## National Identity

### Historical Context

**Important Dates**
- **1910-1945**: Japanese occupation
- **1945**: Liberation
- **1950-1953**: Korean War
- **1953-present**: Division of Korea

**Japan Relations**
- Still sensitive topic
- Comfort women, forced labor — unresolved
- Avoid comparing Korea to Japan
- Don't praise Japan excessively

### National Pride

**Points of Pride**
- Economic miracle (한강의 기적)
- Samsung, K-pop, Korean Wave
- Democracy movement (1987)
- Educational achievement

**Korean Wave (한류)**
- K-pop (BTS, BLACKPINK)
- K-dramas
- Korean food
- Korean beauty

---

## Holidays & Festivals

### Major Holidays

| Holiday | When | What |
|---------|------|------|
| **설날** (Seollal) | Lunar New Year (Jan/Feb) | Family, ancestral rites, 3-day holiday |
| **추석** (Chuseok) | Mid-Autumn (Sep/Oct) | Korean Thanksgiving, 3-day holiday |
| **어린이날** | May 5 | Children's Day |
| **현충일** | June 6 | Memorial Day |
| **광복절** | August 15 | Liberation Day |

### Impact on Visitors

**Seollal & Chuseok**
- Many businesses closed
- Heavy traffic (everyone goes home)
- Book travel far in advance
- Good time to see traditional activities

**Other Holidays**
- National attractions busy
- Schools closed = family outings

---

## Superstitions & Beliefs

### Common Superstitions

| Belief | Meaning |
|--------|---------|
| **Fan death** | Sleeping with fan on in closed room = death (myth) |
| **Number 4** | 사 sounds like death (四) — avoided in buildings |
| **Red ink names** | Writing name in red = death wish |
| **Whistling at night** | Attracts ghosts/snakes |
| **Shoes as gift** | Person will walk away from you |

### Naming

**돌림자 (Dollimja)**
- Generation name — one character shared by siblings/cousins
- Traditional, still practiced by some families

**Korean Age**
- Born = 1 year old
- Everyone ages on New Year's Day
- Being phased out officially but still used socially

---

## Gift Giving

### When to Give

- First meeting with important contact
- Visiting someone's home
- Holidays (Chuseok, Seollal)
- Thank you gestures

### Good Gifts

✅ Quality fruit (expensive in Korea)
✅ Premium food sets
✅ Alcohol (for drinkers)
✅ Items from your home country
✅ Cash in white envelope (for weddings, funerals)

### Avoid

❌ Sets of 4 items (death number)
❌ Shoes (they'll walk away)
❌ Knives (cutting relationship)
❌ Cheap items (insulting)

### Gift Etiquette

- Give/receive with both hands
- Don't open immediately (unless asked)
- Nicely wrapped matters
- Reciprocity expected

### driving.md

# Driving in Seoul Guide

## Do You Need a Car?

### Probably Not

**Seoul has excellent public transit:**
- Metro covers most areas
- Buses fill gaps
- Taxis are cheap
- Most residents don't own cars

### Maybe If...

- You have children (school runs)
- You live in suburbs (Bundang, Pangyo)
- You travel outside Seoul frequently
- Your company provides parking
- You have mobility needs

---

## Getting Licensed

### International Driving Permit (IDP)

**Valid for**: 1 year from entry
**Requirements**:
- IDP from home country
- Valid home country license
- Passport

**Notes**:
- Get IDP before leaving home
- Some rental companies accept without IDP (varies)
- After 1 year, must get Korean license

### Korean Driver's License

**Paths**:

| Your Situation | Process |
|----------------|---------|
| Have IDP + 1 year residence | Written test only |
| From treaty country | License exchange |
| Other | Full process (written + practical) |

### License Exchange Countries

Direct exchange (no test):
- USA (some states)
- UK
- Canada
- Australia
- EU countries
- Japan
- Others

### Full License Process

**If No Exchange Available**

1. **Written Test**
   - Available in English
   - 40 questions, need 60%
   - Study materials online

2. **Practical Test**
   - Driving course test
   - Relatively easy
   - Can take at test centers

3. **Road Test**
   - Actual road driving
   - With examiner

**Costs**: ~₩50,000-100,000 total

**Location**: Driver's License Test Centers (면허시험장)

---

## Car Ownership

### Buying a Car

**New Cars**
| Brand | Starting Price |
|-------|----------------|
| Hyundai | ₩20M+ |
| Kia | ₩18M+ |
| Genesis | ₩50M+ |
| BMW/Mercedes | ₩60M+ |

**Used Cars**
- K Car, Encar — Major platforms
- Dealer lots
- Private sales

**Documents Needed**
- ARC
- Korean bank account
- Residence proof

### Leasing

**Long-term Lease**
- 2-4 year terms typical
- Monthly: ₩500,000-1,500,000
- Insurance often included
- Popular for expats

**Short-term Rental**
- Daily: ₩50,000-150,000
- Monthly: ₩1,000,000-2,000,000
- Good for testing

### Registration

**Process**
1. Purchase car
2. Insurance (mandatory)
3. Register at Vehicle Registration Office
4. Get plates

**Costs**
| Item | Amount |
|------|--------|
| Registration tax | ~5% of value |
| Acquisition tax | ~7% of value |
| Plate fees | ~₩50,000 |

---

## Insurance

### Types

**Mandatory**
- Liability insurance (책임보험)
- Required by law

**Comprehensive**
- Collision
- Theft
- Injury
- Recommended

### Costs

| Coverage | Annual |
|----------|--------|
| Basic liability | ₩200,000-400,000 |
| Comprehensive | ₩800,000-2,000,000 |

**Factors**
- Age (young = expensive)
- Driving history
- Car value
- Coverage level

### Companies

- Samsung Fire & Marine
- Hyundai Marine & Fire
- DB Insurance
- KB Insurance

---

## Driving Rules

### Key Rules

| Rule | Details |
|------|---------|
| **Side** | Right side of road |
| **Speed limits** | City: 50-60 km/h, Highway: 100-120 km/h |
| **Alcohol** | 0.03% BAC limit (very strict) |
| **Seatbelts** | Mandatory all passengers |
| **Phone** | Hands-free only |
| **Children** | Car seats required under 6 |

### Speed Cameras

- Everywhere
- Fines mailed to registration address
- Points on license

### DUI Penalties

**VERY STRICT**
| BAC | Penalty |
|-----|---------|
| 0.03-0.08% | License suspension, fine |
| 0.08%+ | License revocation, potential jail |
| Repeat offense | Criminal charges |

**Never drink and drive in Korea.**

---

## Parking

### Finding Parking

**Types**
| Type | Cost |
|------|------|
| Street (metered) | ₩600-1,000/10 min |
| Public lot | ₩2,000-5,000/hour |
| Building parking | ₩3,000-8,000/hour |
| Residential (monthly) | ₩100,000-300,000 |

**Apps**
- 파킹박 (ParkingPark)
- 모두의주차장
- Naver Map (shows parking)

### Parking Tips

- First 30 min often free in buildings
- Validate at shops
- Double-parking common (leave number on dash)
- Parking attendants manage flow

### Parking Challenges

- Very limited in popular areas
- Expensive in Gangnam, Myeongdong
- Building parking often tight spaces
- Valet common at nice restaurants

---

## Navigation

### Apps

| App | Notes |
|-----|-------|
| **Naver Map** | Best for Korea, updated |
| **KakaoNavi** | Good alternative |
| **T-Map** | SK's option, reliable |
| **Google Maps** | Works but less accurate |

### Tips

- Use Korean apps (more accurate)
- Real-time traffic updates
- Voice navigation in English (some apps)
- Download offline maps

---

## Tolls & Highways

### Toll System

**Hi-Pass**
- Electronic toll collection
- Purchase device: ₩30,000-50,000
- Link to card for payment
- Speeds up toll gates

**Without Hi-Pass**
- Cash lanes available
- Much slower

### Highway Costs

| Route | Approximate Toll |
|-------|------------------|
| Seoul → Busan | ₩35,000-40,000 |
| Seoul → Incheon Airport | ₩9,000 |
| Seoul → Pyeongchang | ₩15,000 |

### Service Areas (휴게소)

- Rest stops every 30-50 km
- Food, gas, restrooms
- Clean and well-maintained
- Some have good local food

---

## Fuel

### Types

| Type | Korean | Price/L |
|------|--------|---------|
| Gasoline | 휘발유 | ₩1,600-1,800 |
| Diesel | 경유 | ₩1,400-1,600 |
| LPG | LPG | ₩900-1,100 |

### Electric Vehicles

- Growing infrastructure
- Charging stations in parking lots
- Government incentives
- Hyundai/Kia have good EVs

### Gas Stations

- Full service common
- Self-service (셀프) cheaper
- Credit cards accepted everywhere
- Many 24 hours

---

## Traffic

### Reality

**Seoul traffic is bad**
- Rush hours: 7-9 AM, 6-9 PM
- Friday evenings worst
- Holiday weekends = nightmare

### Avoiding Traffic

- Use metro for central Seoul
- Drive during off-peak
- Check real-time traffic (apps)
- Consider living near work

### Road Quality

- Excellent overall
- Highways well-maintained
- Clear signage (Korean + English)
- Construction areas well-marked

---

## Accidents

### What to Do

1. **Stop and check** for injuries
2. **Call 112** (police) if injuries
3. **Call 119** for ambulance if needed
4. **Take photos** of damage, positions
5. **Exchange information**
6. **Contact insurance**

### Insurance Claim Process

1. Report to insurance company
2. They send adjuster
3. Damage assessment
4. Repair at designated shop
5. Settlement

### Minor Accidents

- Often settled on-spot
- Exchange insurance info
- Insurance handles rest
- Don't admit fault

---

## Renting a Car

### Rental Companies

| Company | Notes |
|---------|-------|
| **Lotte Rent-a-Car** | Major chain |
| **SK Rent-a-Car** | Major chain |
| **Hertz** | International |
| **SoCar** | Car sharing app |
| **Green Car** | Car sharing app |

### Requirements

- IDP or Korean license
- ARC or passport
- Credit card
- Age 21+ (usually)

### Costs

| Duration | Small Car | SUV |
|----------|-----------|-----|
| Daily | ₩50,000-80,000 | ₩80,000-150,000 |
| Weekly | ₩280,000-400,000 | ₩500,000-800,000 |

**Insurance**: Usually included or add ₩10,000-20,000/day

### education.md

# Seoul Education Guide

## Education System Overview

Korea has one of the world's most competitive education systems. Academic achievement is highly valued, and education spending is among the highest globally.

### System Structure

| Level | Ages | Korean |
|-------|------|--------|
| Kindergarten | 3-6 | 유치원 |
| Elementary | 7-12 | 초등학교 |
| Middle School | 13-15 | 중학교 |
| High School | 16-18 | 고등학교 |
| University | 19+ | 대학교 |

**Compulsory**: Elementary through Middle School (9 years)

---

## For Expat Families

### School Options

| Type | Language | Cost | Best For |
|------|----------|------|----------|
| **International School** | English | ₩25-45M/year | Expat families, temporary stays |
| **Foreign School** | Various | ₩20-35M/year | Specific nationalities |
| **Korean Public** | Korean | Free | Long-term, immersion |
| **Korean Private** | Korean | ₩10-20M/year | Better facilities |

### International Schools

**Top Schools in Seoul**

| School | Curriculum | Annual Fee | Area |
|--------|------------|------------|------|
| **Seoul Foreign School** | American/IB | ₩35-45M | Yeonhui |
| **Korea International School** | American/IB | ₩30-40M | Pangyo |
| **Dulwich College Seoul** | British | ₩35-45M | Seocho |
| **Chadwick International** | American/IB | ₩35-40M | Songdo |
| **Seoul International School** | American | ₩30-38M | Seongnam |
| **Yongsan International School** | American | ₩25-35M | Yongsan |

**Other Options**
- British School of Seoul
- Deutsche Schule Seoul
- Lycée Français de Séoul
- Chinese schools

### Enrollment Process

**Typical Requirements**
1. Application form
2. Previous school records
3. Recommendation letters
4. English proficiency test (if applicable)
5. Student/parent interview
6. Application fee (₩200,000-500,000)

**Timeline**
- Apply 6-12 months ahead
- Waiting lists common for top schools
- Rolling admissions at some schools

### Location Considerations

**Near International Schools**
- Hannam/Yongsan — YISS, many schools accessible
- Pangyo/Bundang — KIS, newer schools
- Songdo — Chadwick, growing area

---

## Korean Public Schools

### For Expat Children

**Pros**
- Free tuition
- Full immersion
- Cultural integration
- No commute (neighborhood schools)

**Cons**
- Korean language required
- Intense academic pressure
- Different educational style
- May need additional tutoring

### Enrollment

**Requirements**
- Proof of residence in district
- ARC for child
- Vaccination records
- Previous school records (translated)

**Process**
- Contact local Office of Education
- Assigned to neighborhood school
- Some districts have special programs for foreigners

---

## Hagwon (학원) — Private Academies

### What They Are

After-school tutoring centers for every subject. A massive industry in Korea.

### Types

| Type | Purpose |
|------|---------|
| **Academic** | Math, science, English |
| **English** | Language learning |
| **Arts** | Music, art, dance |
| **Sports** | Taekwondo, swimming |
| **Test prep** | SAT, TOEFL, university entrance |

### Costs

| Subject | Monthly |
|---------|---------|
| English (native teacher) | ₩200,000-500,000 |
| Math | ₩200,000-400,000 |
| Music (piano, etc.) | ₩150,000-300,000 |
| SAT prep | ₩500,000-1,000,000 |

### For Expat Kids

**English Maintenance**
- Many hagwons focus on English
- Native speaker teachers common
- Can help maintain English skills

**Korean Language**
- Helpful for public school integration
- Many options available

---

## Universities

### For International Students

**Top Universities**

| University | Type | Notes |
|------------|------|-------|
| **Seoul National University** | Public | Korea's top, very competitive |
| **KAIST** | Public | Tech/engineering focus |
| **Yonsei University** | Private | Top private, good international programs |
| **Korea University** | Private | Top private, strong business |
| **POSTECH** | Private | Science/engineering |
| **Sogang University** | Private | Strong humanities, language |
| **Ewha Womans University** | Private | Women's university, open to foreign men for some programs |

### English-Taught Programs

**Growing options**
- Business (MBA, undergrad)
- Engineering
- Korean studies
- International relations
- Many graduate programs

### Tuition

| Type | Per Semester |
|------|--------------|
| Public university | ₩3-5M |
| Private university | ₩5-10M |
| MBA programs | ₩10-25M |

### Scholarships

**Korean Government Scholarship (KGSP)**
- Full tuition + stipend
- Korean language training
- Apply through Korean embassies

**University Scholarships**
- Merit-based
- Need-based
- Nationality-specific

---

## Korean Language Learning

### Options in Seoul

| Type | Cost | Best For |
|------|------|----------|
| **University programs** | ₩1.5-2M/semester | Serious study, visa |
| **Hagwon** | ₩300,000-800,000/month | Flexible schedule |
| **Private tutors** | ₩40,000-80,000/hour | Personalized |
| **Free classes** | Free | Budget learners |

### University Korean Programs

| University | Notes |
|------------|-------|
| **Yonsei KLI** | Most famous, intensive |
| **Sogang** | Known for speaking focus |
| **Seoul National** | Prestigious |
| **Ehwa** | Good reputation |
| **Korea University** | Solid program |

### Free/Low-Cost Options

- **King Sejong Institute** — Government-run, free or cheap
- **Community centers** — District-run classes
- **Online** — Talk to Me in Korean, YouTube

---

## Education Culture

### The Reality

**Intensity**
- Long school days (8 AM - 4 PM + hagwon until 10 PM)
- Heavy homework
- Extreme competition
- Suneung (수능) — University entrance exam

**Pressure**
- Mental health concerns among students
- High teen suicide rates
- Recent reforms trying to reduce pressure

### For Expat Parents

**Considerations**
- International schools insulate from intensity
- Korean schools offer immersion but pressure
- Balance cultural experience with child's wellbeing

---

## Childcare & Preschool

### Options

| Type | Korean | Ages | Cost |
|------|--------|------|------|
| **Daycare** | 어린이집 | 0-5 | Government subsidized |
| **Kindergarten** | 유치원 | 3-6 | ₩200,000-800,000/month |
| **International preschool** | — | 2-6 | ₩1-3M/month |

### Government Support

**Childcare Subsidy (보육료)**
- Income-based support
- Applies to citizens and residents
- Check eligibility at local office

### English Preschools/Kindergartens

| School | Area | Notes |
|--------|------|-------|
| Apple Tree | Multiple | Chain, popular |
| Little America | Gangnam | American curriculum |
| Various international schools | — | Preschool programs |

---

## Special Education

### Availability

- Public schools have some programs
- International schools vary in offerings
- Private specialists available

### Resources

- Seoul Metropolitan Office of Education
- International schools' learning support
- Private therapy centers

---

## Practical Tips

### Choosing a School

1. **Define priorities** — Language, curriculum, location
2. **Visit schools** — During open days or by appointment
3. **Talk to current parents** — Expat communities helpful
4. **Consider commute** — Seoul traffic is real
5. **Check waitlists** — Popular schools fill quickly

### Budget Planning

| Item | Annual Cost |
|------|-------------|
| International school tuition | ₩25-45M |
| School bus | ₩2-4M |
| Uniforms | ₩500,000-1M |
| Supplies, activities | ₩1-3M |
| Hagwon (if any) | ₩3-6M |
| **Total** | ₩32-60M |

### Resources

| Resource | Use |
|----------|-----|
| **School websites** | Official info |
| **Expat forums** | Parent experiences |
| **Seoul Education Office** | Public school info |
| **Relocation companies** | School placement help |

### food-areas.md

# Best Dining Areas in Seoul

## By Cuisine Type

### Korean BBQ

| Area | Vibe | Price | Best For |
|------|------|-------|----------|
| **Majang-dong** | Wholesale meat market | $-$$ | Quality beef, authentic |
| **Gangnam Station** | Upscale chains | $$-$$$ | Convenience, groups |
| **Sinsa/Apgujeong** | Premium brands | $$$ | Special occasions |
| **Hongdae** | Budget-friendly | $ | Students, late night |
| **Jongno 3-ga** | Old-school | $$ | Traditional atmosphere |

**Majang-dong Tip**: Buy meat at market, take to restaurant upstairs. They cook it, you pay service fee.

### Traditional Korean

| Area | Specialty | Vibe |
|------|-----------|------|
| **Gwangjang Market** | Bindaetteok, mayak kimbap, yukhoe | Crowded, chaotic, authentic |
| **Tongin Market** | Dosirak (lunchbox) with coins | Unique experience |
| **Jongno** | Samgyetang, seolleongtang, jjigae | Classic Seoul |
| **Insadong** | Temple food, traditional tea | Tourist-friendly |
| **Euljiro** | Naengmyeon, old restaurants | Historic establishments |

### International

| Area | Best For | Notes |
|------|----------|-------|
| **Itaewon** | All international | Most diverse in Seoul |
| **Hannam-dong** | Upscale international | Quality > quantity |
| **Gangnam/Cheongdam** | Fine dining | Michelin territory |
| **Hongdae** | Casual international | Budget-friendly fusion |
| **Yongsan** | Emerging scene | New restaurants opening |

### Late Night

| Area | What's Open | Until When |
|------|-------------|------------|
| **Jongno 3-ga** | Pojangmacha, fried chicken | 2-4 AM |
| **Hongdae** | Everything | 24/7 on weekends |
| **Dongdaemun** | Food court, street food | 24/7 |
| **Sinchon** | University area eats | 2-3 AM |
| **Itaewon** | Bars with food | 4-5 AM |

---

## Neighborhood Deep Dives

### Gwangjang Market (광장시장)

**Getting there**: Line 1, Jongno 5-ga Station Exit 8

**Must-try stalls**:
1. **Bindaetteok** (mung bean pancake) — Look for the busy ajumma
2. **Mayak kimbap** — "Drug" kimbap (addictively good mini rolls)
3. **Yukhoe** — Raw beef tartare
4. **Tteokbokki** — Vintage-style
5. **Soju + anju** — Pick any stall

**Tips**:
- Go at lunch or early evening
- Point at what looks good
- Share tables with strangers (normal)
- Cash preferred at some stalls

### Jongno 3-ga (종로 3가)

**The vibe**: Working-class, slightly rough, very authentic Seoul

**Famous for**:
- **Pojangmacha alleys** — Tent bars with grilled fish, soju
- **Nagwon-dong** — Musicians' alley, instrument shops
- **24-hour restaurants** — Seolleongtang, gukbap

**Best spots**:
- **골목집** (Golmokjip) — Classic pojangmacha vibe
- Any place packed with Korean salarymen

### Myeongdong (명동)

**Reality check**: Very touristy, but street food is legitimately good

**Worth it**:
- Street food walk (especially evening)
- Quick K-beauty shopping breaks
- Chain restaurants (consistent quality)

**Skip**:
- Overpriced sit-down restaurants
- "Authentic Korean BBQ" targeting tourists

**Best street foods here**:
- Egg bread (계란빵)
- Tornado potato (회오리감자)
- Hotteok
- Giant squid grilled whole

### Hongdae (홍대)

**Character**: Young, trendy, Instagram-friendly

**Food scenes**:
- **Yeonnam-dong** — Hipster cafés, brunch
- **Main Hongdae** — Fast food, chains, late-night
- **Sangsu** — Chill restaurants, wine bars

**Best for**:
- Group dinners before clubbing
- Café hopping
- Budget Korean food
- Fusion experiments

### Itaewon (이태원)

**Reality**: Best international food in Korea, period

**Sub-areas**:
- **Main street** — Mix of everything
- **HBC (Haebangchon)** — Craft beer, indie restaurants
- **Gyeongnidan-gil** — Upscale international
- **Usadan-ro** — Emerging, trendy

**What to eat**:
- BBQ (American, not Korean)
- Middle Eastern
- Mexican
- Indian
- Brunch

### Gangnam/Cheongdam (강남/청담)

**Character**: Expensive, business-oriented, special occasions

**Best for**:
- Michelin-starred restaurants
- Business dinners
- Premium Korean BBQ
- Designer food experiences

**Tips**:
- Reservations essential for upscale spots
- Dress code: smart casual minimum
- Expense account territory

### Seongsu (성수)

**Character**: Brooklyn vibes, converted warehouses, hipster heaven

**Famous for**:
- **Café Onion** — Industrial bakery in old factory
- Concept stores with attached cafés
- Instagrammable everything

**Food scene**:
- Brunch spots
- Coffee roasters
- Craft bakeries
- New restaurant openings weekly

---

## Food Tours

### Self-Guided Routes

**Route 1: Traditional (4 hours)**
1. Tongin Market (dosirak with coins)
2. Walk to Seochon (café break)
3. Gwangjang Market (bindaetteok, soju)
4. Walk to Jongno 3-ga (pojangmacha finish)

**Route 2: Modern (3 hours)**
1. Seongsu (Café Onion)
2. Metro to Itaewon
3. HBC walk (Magpie Brewing)
4. Gyeongnidan-gil dinner

**Route 3: Night Food (4 hours)**
1. Korean BBQ dinner (anywhere)
2. Walk it off
3. Chimaek (chicken + beer)
4. Pojangmacha nightcap
5. Convenience store ramyeon (2 AM)

### Guided Tours
- **O'ngo Food Communications** — Cooking classes + tours
- **Seoul Eats** — Market tours
- **Airbnb Experiences** — Various options
- Typical cost: ₩50,000-100,000/person

---

## Market Guide

| Market | Known For | Hours |
|--------|-----------|-------|
| **Gwangjang** | Traditional food, fabric | 8 AM - 10 PM |
| **Noryangjin Fish** | Fresh seafood | 24 hours |
| **Namdaemun** | Everything, street food | 6 AM - 11 PM |
| **Dongdaemun** | Fashion, late-night food | 10 AM - 5 AM |
| **Tongin** | Coin dosirak | 7 AM - 9 PM |
| **Mangwon** | Local produce, hipster food | 7 AM - 9 PM |

### food-international.md

# International & Fine Dining in Seoul

## International Cuisine

### Western

**American**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Linus' BBQ** | Texas BBQ | Itaewon | $$$ |
| **Manimal Smokehouse** | American BBQ | Itaewon | $$$ |
| **Shake Shack** | Burgers | Multiple | $$ |
| **Burger B** | Korean-style burgers | Itaewon | $$ |
| **Wolfhound** | Irish pub food | Itaewon | $$ |

**Italian**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Pascucci** | Coffee, pasta | Multiple | $$ |
| **Trattoria Presso** | Traditional Italian | Hannam | $$$ |
| **Il Tartufo** | Truffle dishes | Gangnam | $$$$ |
| **Eataly** | Italian market + dining | Cheongdam | $$-$$$ |

**French**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Le Saint-Ex** | Bistro | Itaewon | $$$ |
| **Bistro de Yountville** | French bistro | Gangnam | $$$ |
| **L'Amant Secret** | Fine dining | Cheongdam | $$$$ |

### Asian

**Japanese**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Sushi Cho** | Omakase sushi | Cheongdam | $$$$ |
| **Kojimaya** | Traditional Japanese | Itaewon | $$$ |
| **Ramen Nagi** | Ramen | Hongdae | $$ |
| **Ichiran** | Ramen (solo booths) | Multiple | $$ |
| **Kura Sushi** | Conveyor belt sushi | Multiple | $ |

**Chinese**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Jingfugong** | Dim sum | Multiple | $$$ |
| **Din Tai Fung** | Dumplings | Multiple | $$ |
| **Incheon Chinatown** | Jjajangmyeon origins | Incheon | $ |

**Southeast Asian**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **타이키친** (Thai Kitchen) | Thai | Multiple | $$ |
| **Soi** | Vietnamese pho | Itaewon | $$ |
| **Banh Mi 362** | Vietnamese sandwiches | Itaewon | $ |

**Indian/Middle Eastern**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Pasha** | Turkish | Itaewon | $$$ |
| **Casablanca** | Middle Eastern | Itaewon | $$ |
| **Ganga** | Indian | Itaewon | $$ |
| **Kervan** | Turkish | Itaewon | $$ |

**Mexican**
| Restaurant | Specialty | Area | Price |
|------------|-----------|------|-------|
| **Vatos** | Korean-Mexican fusion | Itaewon | $$ |
| **Tomatillo** | Mexican | Itaewon | $$ |
| **On the Border** | Tex-Mex | Multiple | $$ |

---

## Fine Dining

### Michelin Stars (2024/2025)

**Three Stars ⭐⭐⭐**
| Restaurant | Cuisine | Price | Notes |
|------------|---------|-------|-------|
| **Mosu** | Contemporary Korean | ₩250,000+ | Chef Sung Anh |
| **The Born** | Traditional Korean | ₩200,000+ | Temple food inspired |

**Two Stars ⭐⭐**
| Restaurant | Cuisine | Price | Notes |
|------------|---------|-------|-------|
| **Mingles** | Modern Korean | ₩180,000+ | Most accessible |
| **Jungsik** | Contemporary Korean | ₩200,000+ | Also NYC location |
| **Kojima** | Japanese kaiseki | ₩250,000+ | Omakase |
| **Gaon** | Traditional Korean | ₩180,000+ | Royal cuisine |

**One Star ⭐**
| Restaurant | Cuisine | Price |
|------------|---------|-------|
| **Poom** | Contemporary Korean | ₩120,000+ |
| **La Yeon** (Shilla Hotel) | Korean fine dining | ₩200,000+ |
| **Kwonsooksoo** | Modern Korean | ₩120,000+ |
| **Evett** | Contemporary Australian | ₩150,000+ |
| **Joo Ok** | Traditional Korean | ₩100,000+ |

### Reservations
- Book 2-4 weeks in advance for starred restaurants
- Use: Catch Table, Naver Booking, or direct call
- Cancellation fees common (₩50,000-100,000)
- Dress code: Smart casual minimum

---

## Brunch Scene

### Popular Spots

| Restaurant | Known For | Area |
|------------|-----------|------|
| **Eggs'n Things** | Hawaiian pancakes | Multiple |
| **Sarr** | French brunch | Hannam |
| **Baker's Table** | Bakery + brunch | Multiple |
| **Flying Pan** | American breakfast | Itaewon |
| **Passion 5** | Bakery, dessert | Hannam |

### Korean Brunch Alternatives
- **Tosokchon** — Samgyetang (soup counts as brunch)
- **Isaac Toast** — Korean toast sandwiches (budget)
- **Paris Baguette** — Bakery chain (reliable)

---

## Cafés & Dessert

### Coffee Culture
Seoul has more coffee shops per capita than almost anywhere. Expect:
- Premium prices (₩5,000-8,000 per drink)
- Beautiful interiors (Instagram-ready)
- Unlimited stay time (usually)

### Top Cafés

**Third Wave Coffee**
| Café | Known For | Area |
|------|-----------|------|
| **Anthracite** | Industrial roastery | Hapjeong |
| **Fritz** | Specialty coffee | Multiple |
| **Coffee Libre** | Single origin | Multiple |
| **Felt** | Minimal aesthetic | Seongsu |
| **Center Coffee** | Local favorite | Samcheong |

**Aesthetic Cafés**
| Café | Known For | Area |
|------|-----------|------|
| **Dore Dore** | Colorful cakes | Multiple |
| **Cafe Onion** | Bakery in old factory | Seongsu |
| **Zapangi** | Pink vending machine entrance | Hapjeong |
| **Peach Grey** | Sunset views | Hannam |

### Desserts

| Dessert | Description | Where |
|---------|-------------|-------|
| **빙수** (Bingsu) | Shaved ice with toppings | Sulbing (chain), local cafés |
| **마카롱** (Macaron) | French macarons (huge in Korea) | Tout Les Jours, Laduree |
| **호떡** (Hotteok) | Sweet street pancake | Street vendors |
| **약과** (Yakgwa) | Traditional honey pastry | Insadong, traditional shops |

---

## Late Night Eats

### After Midnight Options

| Type | What to Expect |
|------|----------------|
| **편의점** (Convenience stores) | Instant ramyeon, kimbap, triangle gimbap |
| **치킨집** (Chicken shops) | Delivery until 2-4 AM |
| **포장마차** (Tent bars) | Street food, soju until late |
| **해장국집** (Hangover soup) | Some open 24 hours |
| **동대문** (Dongdaemun) | Late-night food court areas |

### 24-Hour Restaurants
- **Seolleongtang shops** — Some are 24/7
- **Convenience stores** — Always open
- **특별시** — Some jjimjilbang (saunas) have food 24/7

---

## Dietary Restrictions

### Vegetarian/Vegan
Challenging but improving:
- **Temple food** (사찰음식) — Buddhist, naturally vegan
- **Bibimbap** — Request no meat (고기 빼주세요)
- **Plant Café** — Vegan café, Itaewon
- **Osegye Hyang** — Vegan Korean, Insadong

### Halal
- **Itaewon mosque area** — Multiple halal restaurants
- **Busan-style halal** — Limited but exists
- **Masjid Al-Madinah area** — Halal Korean

### Gluten-Free
Difficult — soy sauce (contains wheat) is everywhere
- **Rice-based dishes** — Safer options
- **Korean BBQ** — Plain meat is usually safe
- Communicate clearly: "밀가루 알레르기" (wheat allergy)

### Allergies
- Sesame, nuts, shellfish common in Korean cuisine
- English allergen info rare outside international restaurants
- Learn your allergen in Korean and show written note

### food-korean.md

# Korean Cuisine Essentials

## BBQ (고기)

### Pork (돼지고기)

| Cut | Korean | Notes |
|-----|--------|-------|
| **Pork belly** | 삼겹살 (samgyeopsal) | Most popular, fatty |
| **Pork neck** | 목살 (moksal) | Leaner, flavorful |
| **Pork jowl** | 항정살 (hangjeongsal) | Premium, chewy |
| **Pork shoulder** | 앞다리살 (apdarisal) | Budget option |
| **Marinated pork** | 양념삼겹살 | Sweet/spicy marinade |

### Beef (소고기)

| Cut | Korean | Notes |
|-----|--------|-------|
| **Short ribs** | 갈비 (galbi) | Classic, bone-in |
| **Ribeye** | 꽃등심 (kkotdeungsim) | Premium, marbled |
| **Sirloin** | 등심 (deungsim) | Lean, tender |
| **Brisket** | 차돌박이 (chadolbagi) | Thin-sliced, quick cook |
| **Bulgogi** | 불고기 | Marinated, sweet |
| **Korean beef** | 한우 (hanwoo) | Premium Korean cattle, expensive |

### How to BBQ
1. Grill meat until edges brown
2. Cut with scissors into bite-sized pieces
3. Wrap in lettuce (상추) with:
   - Grilled garlic (마늘)
   - Ssamjang (쌈장) — thick paste
   - Sliced raw garlic
   - Grilled kimchi (optional)
4. Eat in one bite (쌈)
5. Chase with soju shot (optional but encouraged)

### Where to Go
- **Budget**: Any 고기집 near universities
- **Quality**: Majang-dong (meat market district)
- **Premium**: Maple Tree House, Byeokje Galbi

---

## Soups & Stews (국/찌개)

### Jjigae (찌개) — Thick Stews

| Dish | What's In It | Spice Level |
|------|--------------|-------------|
| **김치찌개** (Kimchi-jjigae) | Aged kimchi, pork, tofu | Medium-hot |
| **된장찌개** (Doenjang-jjigae) | Fermented soybean paste, vegetables | Mild |
| **순두부찌개** (Sundubu-jjigae) | Soft tofu, seafood/pork, egg | Medium-hot |
| **부대찌개** (Budae-jjigae) | "Army stew" — spam, sausage, ramyeon | Medium |
| **청국장** (Cheonggukjang) | Strong fermented soybean | Mild (but pungent) |

### Guk (국) — Lighter Soups

| Dish | What's In It |
|------|--------------|
| **미역국** (Miyeok-guk) | Seaweed soup (birthday tradition) |
| **갈비탕** (Galbitang) | Short rib soup |
| **설렁탕** (Seolleongtang) | Ox bone soup (white, milky) |
| **삼계탕** (Samgyetang) | Ginseng chicken soup |
| **해장국** (Haejangguk) | Hangover soup (various styles) |

### Where to Go
- **Kimchi-jjigae**: Ojang-dong Hamheung Naengmyeon (yes, they have both)
- **Samgyetang**: Tosokchon (near Gyeongbokgung)
- **Seolleongtang**: Imun Seolleongtang (oldest in Seoul)

---

## Noodles (면)

### Hot Noodles

| Dish | Description |
|------|-------------|
| **칼국수** (Kalguksu) | Hand-cut wheat noodles in broth |
| **수제비** (Sujebi) | Hand-torn dough soup |
| **잔치국수** (Janchi-guksu) | Banquet noodles, simple anchovy broth |
| **짜장면** (Jjajangmyeon) | Black bean sauce noodles (Korean-Chinese) |
| **짬뽕** (Jjamppong) | Spicy seafood noodle soup (Korean-Chinese) |

### Cold Noodles

| Dish | Description |
|------|-------------|
| **물냉면** (Mul-naengmyeon) | Buckwheat noodles in cold broth |
| **비빔냉면** (Bibim-naengmyeon) | Spicy mixed cold noodles |
| **막국수** (Makguksu) | Buckwheat noodles, Gangwon style |
| **콩국수** (Kongguksu) | Noodles in cold soy milk |

### Where to Go
- **Naengmyeon**: Woo Lae Oak (classic), Eulji Myeonok
- **Jjajangmyeon**: Incheon Chinatown
- **Kalguksu**: Myeongdong Kyoja

---

## Rice Dishes (밥)

| Dish | Description |
|------|-------------|
| **비빔밥** (Bibimbap) | Mixed rice with vegetables, meat, egg, gochujang |
| **돌솥비빔밥** (Dolsot-bibimbap) | Bibimbap in hot stone pot (crispy rice) |
| **볶음밥** (Bokkeumbap) | Fried rice (often made from leftover BBQ) |
| **김밥** (Kimbap) | Korean rice rolls (like sushi rolls) |
| **덮밥** (Deopbap) | Rice bowl with toppings |
| **국밥** (Gukbap) | Rice served in soup |

### Specialty Rice

| Dish | Description |
|------|-------------|
| **전주비빔밥** | Jeonju-style bibimbap (premium) |
| **회덮밥** (Hoedeopbap) | Raw fish rice bowl |
| **제육덮밥** | Spicy pork rice bowl |
| **오징어덮밥** | Spicy squid rice bowl |

---

## Street Food (길거리음식)

### Savory

| Item | Description | Price |
|------|-------------|-------|
| **떡볶이** (Tteokbokki) | Spicy rice cakes | ₩3,000-5,000 |
| **순대** (Sundae) | Blood sausage | ₩3,000-4,000 |
| **튀김** (Twigim) | Fried vegetables, seafood | ₩500-1,000 each |
| **오뎅/어묵** (Odeng) | Fish cake skewers in broth | ₩1,000-2,000 |
| **김밥** (Kimbap) | Rice rolls | ₩2,500-4,000 |
| **계란빵** (Gyeran-ppang) | Egg bread | ₩2,000-3,000 |
| **핫도그** (Hotdog) | Korean corn dog (cheese-filled) | ₩3,000-5,000 |

### Sweet

| Item | Description | Price |
|------|-------------|-------|
| **호떡** (Hotteok) | Sweet pancake with filling | ₩1,500-2,000 |
| **붕어빵** (Bungeoppang) | Fish-shaped pastry (red bean) | ₩1,000-2,000 |
| **타코야끼** (Takoyaki) | Octopus balls | ₩4,000-5,000 |
| **솜사탕** (Cotton candy) | Giant rainbow cotton candy | ₩5,000 |

### Best Street Food Areas
- **Myeongdong**: Tourist-friendly, varied
- **Gwangjang Market**: Traditional, authentic
- **Hongdae**: Youth-oriented, creative
- **Dongdaemun**: Late-night options
- **Sindang**: Tteokbokki town

---

## Fried Chicken (치킨)

### A National Obsession

Fried chicken + beer = 치맥 (chimaek). Korea's unofficial national dish combination.

### Styles

| Style | Description |
|-------|-------------|
| **후라이드** (Fried) | Classic crispy |
| **양념** (Yangnyeom) | Sweet-spicy glazed |
| **간장** (Ganjang) | Soy garlic glazed |
| **파닭** (Padak) | Topped with green onions |
| **반반** (Banban) | Half and half (two styles) |
| **뿌링클** (Bburinkle) | Cheese powder coated (BHC) |

### Top Chains
1. **BBQ Chicken** — Original gangster
2. **Kyochon** — Crispy, consistent
3. **BHC** — Creative flavors
4. **Pelicana** — Old-school classic
5. **Nene** — Good value
6. **Goobne** — Oven-roasted (healthier?)

### Delivery
- Order via 배달의민족 (Baedal) or Coupang Eats
- Minimum usually ₩15,000-20,000
- Delivery fee ₩0-3,000
- Arrives in 30-40 minutes

### food-overview.md

# Seoul Food Overview

## The Korean Dining Experience

Korean food is designed for sharing. Most dishes come with banchan (반찬) — small side dishes that are free and refillable. Eating alone is becoming more accepted, but traditionally meals are communal.

### Meal Structure
- **Banchan**: Free side dishes (kimchi, pickled vegetables, etc.)
- **Main dish**: Ordered per person or to share
- **Rice**: Usually served separately
- **Soup**: Often included or ordered separately

### Price Tiers (Per Person)

| Tier | Price Range | What You Get |
|------|-------------|--------------|
| Budget | ₩5,000-10,000 | Kimbap, ramyeon, basic rice dishes |
| Mid-range | ₩10,000-20,000 | Korean BBQ (lunch), jjigae, most restaurants |
| Upscale | ₩20,000-50,000 | Premium BBQ, seafood, nicer restaurants |
| Fine dining | ₩50,000-200,000+ | Michelin stars, omakase, course meals |

---

## Essential Korean Dishes

### Must-Try

| Dish | What It Is | Where to Try |
|------|------------|--------------|
| **삼겹살 (Samgyeopsal)** | Grilled pork belly | Any 고기집 (BBQ restaurant) |
| **비빔밥 (Bibimbap)** | Mixed rice with vegetables, egg, gochujang | Jeonju-style restaurants |
| **김치찌개 (Kimchi-jjigae)** | Spicy kimchi stew | Any 백반 (home-style) restaurant |
| **불고기 (Bulgogi)** | Marinated beef | BBQ restaurants |
| **냉면 (Naengmyeon)** | Cold buckwheat noodles | Euljiro, traditional restaurants |
| **삼계탕 (Samgyetang)** | Ginseng chicken soup | Tosokchon, Baeknyeon Samgyetang |
| **떡볶이 (Tteokbokki)** | Spicy rice cakes | Street food, Sindang |
| **순두부찌개 (Sundubu-jjigae)** | Soft tofu stew | Any restaurant |
| **갈비 (Galbi)** | Grilled short ribs | Majang-dong, high-end BBQ |

### Beyond the Basics

| Dish | What It Is | Notes |
|------|------------|-------|
| **족발 (Jokbal)** | Braised pig's feet | Popular with soju |
| **보쌈 (Bossam)** | Boiled pork belly wraps | Wrapping meat in lettuce/kimchi |
| **칼국수 (Kalguksu)** | Hand-cut noodle soup | Comfort food |
| **해장국 (Haejangguk)** | Hangover soup | Morning after drinking |
| **순대 (Sundae)** | Korean blood sausage | Acquired taste, delicious |
| **치맥 (Chimaek)** | Fried chicken + beer | National pastime |

---

## Dining Culture

### What to Expect

**Banchan (반찬)**
- Free side dishes, always included
- Refillable — just ask "반찬 더 주세요"
- Usually 3-8 dishes
- Don't feel obligated to finish everything

**Table Setup**
- Metal chopsticks (harder than wooden)
- Spoons for rice and soup
- Often scissors for cutting meat
- Tongs at BBQ places

**Water/Drinks**
- Water is self-serve (물셀프)
- Look for the water dispenser
- Tea often free, sometimes costs

**Ordering**
- Call server: "저기요!" (jeogiyo!) or press button
- Many places have tablet ordering
- Some have Korean-only menus — use Papago/Google Lens

### Social Customs

**Drinking Etiquette**
- Pour for others, not yourself
- Receive drinks with both hands from elders
- Turn away from elders when drinking
- Saying no to soju is awkward (but manageable)

**Age/Hierarchy**
- Eldest person starts eating first
- Eldest person orders/pays (usually)
- Don't start eating until everyone is served

**Paying**
- Usually one person pays (not split)
- Offer to pay, but accept graciously if refused
- Dutch treat (각자) becoming more common among young people

---

## Restaurant Types

### 고기집 (Gogi-jip) — BBQ Restaurants
- Grill at your table
- Order by portion (인분)
- Typically 2+ person minimum
- Wrapping meat in lettuce = ssam (쌈)

### 백반집 (Baekban-jip) — Home-style
- Simple meals with multiple banchan
- Like Korean home cooking
- Usually very affordable

### 분식집 (Bunsik-jip) — Snack Restaurants
- Tteokbokki, kimbap, ramyeon
- Fast, cheap, casual
- Perfect for quick meals

### 포장마차 (Pojangmacha) — Tent Bars
- Street food stalls
- Tteokbokki, odeng (fish cake), soju
- Classic Korean experience
- Famous at Jongno 3-ga, Euljiro

### 술집 (Suljip) — Drinking Places
- Focus on anju (drinking food)
- Chicken, jokbal, dried snacks
- Go after dinner, not for meals

### 카페 (Cafe)
- Not just coffee — extensive dessert menus
- Study/work spots (공부카페)
- Stay as long as you want (usually)

---

## Finding Good Food

### Apps
| App | Best For |
|-----|----------|
| **MangoPlate** | Reviews (Korean Yelp) |
| **Naver Map** | Restaurant search + reviews |
| **KakaoMap** | Same, alternative |
| **배달의민족** | Delivery |
| **Coupang Eats** | Delivery alternative |

### Signs of Good Restaurants
- Long lines at meal times
- Koreans eating there (not just tourists)
- Simple, focused menu (specialists > generalists)
- Ajeossi (older men) eating alone at lunch
- Featured on TV (look for celebrity photos)

### Tourist Trap Signs
- English menu prominently displayed outside
- Hawkers calling tourists in
- Myeongdong/Insadong main streets
- "Authentic Korean BBQ" signs in English

---

## Quick Glossary

| Korean | Meaning |
|--------|---------|
| 맛있어요 (mashisseoyo) | It's delicious |
| 메뉴판 (menupan) | Menu |
| 주문할게요 (jumunhalgeyo) | I'd like to order |
| 계산이요 (gyesaniyo) | Bill please |
| 반찬 더 주세요 | More banchan please |
| 덜 맵게 해주세요 | Less spicy please |
| 포장 (pojang) | Takeout |
| 1인분 (il-inbun) | One portion |
| 2인분 이상 (2 inbun isang) | Minimum 2 portions |

### food-practical.md

# Practical Dining in Seoul

## Dietary Considerations

### Vegetarian & Vegan

**The Challenge**
- Meat/fish stock in most soups and sauces
- Hidden anchovy/shrimp in banchan
- Animal products assumed default

**What Works**
| Dish | Notes |
|------|-------|
| **비빔밥** (Bibimbap) | Request no meat (고기 빼주세요) |
| **순두부** (Sundubu) | Some versions vegetarian |
| **잡채** (Japchae) | Glass noodles, can be meatless |
| **김치전** (Kimchi pancake) | Often vegetarian |
| **템플푸드** (Temple food) | Always vegan |

**Vegan-Friendly Restaurants**
| Restaurant | Area | Notes |
|------------|------|-------|
| **Osegye Hyang** | Insadong | Vegan Korean |
| **Plant Café** | Itaewon | Western + Korean vegan |
| **Loving Hut** | Multiple | Chain, Buddhist-run |
| **Balwoo Gongyang** | Jongno | Michelin temple food |

**Useful Phrases**
- 채식주의자예요 (I'm vegetarian)
- 고기 안 먹어요 (I don't eat meat)
- 생선도 안 먹어요 (I don't eat fish either)
- 육수에 고기 들어가요? (Does the broth have meat?)

### Halal

**Certified Halal**
| Restaurant | Area | Cuisine |
|------------|------|---------|
| **Makan** | Itaewon | Malaysian |
| **Kervan** | Itaewon | Turkish |
| **Busan Sikdang** | Itaewon | Korean |
| **Halal Guys** | Itaewon | American |

**Itaewon Mosque Area**
- Multiple halal restaurants nearby
- Seoul's main halal district
- Korean Muslim community center

**Tips**
- Look for "HALAL" certification signs
- Avoid Korean BBQ unless specifically halal
- Seafood-focused restaurants safer
- HalalKorea.com for directory

### Gluten-Free

**The Challenge**
- Soy sauce (간장) contains wheat
- Gochujang (고추장) often has wheat
- Most sauces cross-contaminated

**Safer Options**
| Dish | Notes |
|------|-------|
| **Plain grilled meat** | With salt only, no sauce |
| **Rice dishes** | Check sauce ingredients |
| **Samgyetang** | Usually gluten-free |
| **Fresh seafood** | Sashimi, raw preparations |

**Communication**
- 밀가루 알레르기 있어요 (I have wheat allergy)
- 간장 들어가요? (Does it have soy sauce?)
- Written card in Korean recommended

### Common Allergies

**How to communicate**:
1. Learn your allergen in Korean
2. Write it on phone/card
3. Show before ordering
4. Ask specifically

| Allergen | Korean |
|----------|--------|
| Peanut | 땅콩 (ttangkong) |
| Tree nuts | 견과류 (gyeongwaryu) |
| Shellfish | 조개류 (jogaeryu) |
| Shrimp | 새우 (saewu) |
| Sesame | 참깨 (chamkkae) |
| Egg | 계란 (gyeran) |
| Soy | 콩 (kong) |
| Wheat | 밀 (mil) |

---

## Alcohol Culture

### Drinking Etiquette

**The Rules**
1. **Never pour your own drink** — Others pour for you
2. **Use two hands** — When receiving from/pouring for elders
3. **Turn away from elders** — When drinking
4. **Don't refuse the first drink** — Accept, then pace yourself
5. **Match drinking pace** — Don't drink alone while others wait

**Business Drinking**
- 회식 (hoeshik) = work dinner with drinking
- Declining can hurt career (changing slowly)
- 2차, 3차 = "second round, third round"
- Know when you can leave (usually after 2차)

### What to Drink

| Drink | What It Is | ABV | Notes |
|-------|------------|-----|-------|
| **소주** (Soju) | Rice spirit | 16-20% | National drink, goes with everything |
| **맥주** (Maekju) | Beer | 4-5% | Cass, Hite, Terra (local), craft growing |
| **막걸리** (Makgeolli) | Rice wine | 6-8% | Milky, slightly sweet |
| **복분자주** | Berry wine | 15% | Sweet, for non-soju drinkers |
| **양주** (Yangju) | Whiskey | 40% | For occasions, expensive |

### Soju Variations

| Type | Notes |
|------|-------|
| **참이슬** (Chamisul) | Most popular, classic |
| **처음처럼** (Chum Churum) | Slightly sweeter |
| **좋은데이** (Good Day) | Fruit-flavored options |
| **진로** (Jinro) | Classic brand |
| **소맥** (Somaek) | Soju + beer mix |

### Drinking Spots

| Type | Korean | What to Expect |
|------|--------|----------------|
| **Hof** | 호프 | Beer hall, anju |
| **Pocha** | 포차 | Tent bar, street food |
| **Izakaya** | 이자카야 | Japanese-style, small plates |
| **Wine bar** | 와인바 | Upscale, Western style |
| **Makgeolli bar** | 막걸리집 | Traditional, pajeon (pancakes) |

---

## Practical Situations

### Making Reservations

**Apps**
- **Catch Table** — Fine dining
- **Naver Booking** — General
- **KakaoTalk** — Message restaurant directly

**Calling**
- Many restaurants prefer calls
- Staff may not speak English
- Have Korean speaker help if needed

**Walk-ins**
- Usually fine for casual restaurants
- Peak hours (12-1 PM, 7-9 PM) = wait
- Popular places = always wait

### Paying

**Methods**
| Method | Acceptance |
|--------|------------|
| Card | Most places |
| Cash | All places, sometimes required for small |
| Kakao Pay | Growing |
| Samsung Pay | Common |
| Apple Pay | Limited |

**No Tipping**
- Seriously, don't tip
- Service charge included
- Leaving money can cause confusion

**Splitting**
- Not traditional (one person pays)
- 각자 (gakja) = Dutch treat (use if needed)
- Fighting over the bill is normal

### Delivery

**Apps**
| App | Notes |
|-----|-------|
| **배달의민족** (Baedal) | Most popular, blue |
| **Coupang Eats** | Rocket delivery, fast |
| **요기요** (Yogiyo) | Alternative |

**Process**
1. Browse restaurants by area
2. Add items to cart
3. Pay via app
4. Track delivery
5. Receive at door (or building lobby)

**Minimums**
- Usually ₩10,000-15,000
- Delivery fee ₩0-4,000
- Peak hours = longer wait

### Food Safety

**General**
- Seoul food safety is excellent
- Street food is generally safe
- Tap water is drinkable (but most drink filtered)

**Concerns**
- Check expiration dates (유통기한)
- Avoid old seafood stands (trust your nose)
- Summer heat = faster spoilage

---

## Ramadan & Special Occasions

### Ramadan

**Iftar options**
- Itaewon halal restaurants
- Mosque area community iftars
- Some restaurants do special Ramadan menus

**Considerations**
- Most restaurants don't understand fasting
- Takeout/delivery for suhoor
- Seoul Central Mosque community support

### Chuseok (추석)

**Korean Thanksgiving (September/October)**
- Many restaurants closed
- Stock up on groceries
- Chain restaurants/hotels open
- Tourist areas operational

### Seollal (설날)

**Korean New Year (January/February)**
- Similar closures to Chuseok
- Traditional markets may close
- Plan meals in advance

---

## Useful Phrases for Dining

### Ordering
| English | Korean |
|---------|--------|
| Menu please | 메뉴판 주세요 |
| Water please | 물 주세요 |
| I'll have this | 이거 주세요 |
| One portion | 일인분 |
| Two portions | 이인분 |
| More banchan please | 반찬 더 주세요 |

### Preferences
| English | Korean |
|---------|--------|
| Less spicy please | 덜 맵게 해주세요 |
| No meat please | 고기 빼주세요 |
| Is this spicy? | 이거 매워요? |
| Delicious! | 맛있어요! |

### Finishing
| English | Korean |
|---------|--------|
| Check please | 계산이요 |
| Can I have a receipt? | 영수증 주세요 |
| Card payment | 카드 결제 |
| Cash payment | 현금 결제 |
| Takeout | 포장해 주세요 |

### healthcare.md

# Seoul Healthcare Guide

## Healthcare System Overview

Korea has universal healthcare through National Health Insurance (NHI). Quality is excellent, costs are low, and wait times are short.

### System Strengths

| Factor | Korea | US/UK Comparison |
|--------|-------|------------------|
| Quality | Excellent | Comparable to top systems |
| Cost | Low | Much cheaper |
| Wait times | Short | Much shorter |
| Technology | Advanced | On par or better |
| Accessibility | High | Very accessible |

---

## National Health Insurance (NHI)

### Who's Covered

**Mandatory enrollment**:
- All Korean citizens
- All foreigners staying 6+ months with eligible visa
- Dependents

### How to Enroll

**Employees**: Automatic through employer
**Self-employed/Others**: Register at NHIS within 14 days of ARC

**Registration**
- Location: Local NHIS office
- Documents: ARC, passport, visa
- Website: nhis.or.kr

### Cost

**Employees**
| Income | Total | Employee Share |
|--------|-------|----------------|
| Based on salary | ~7% | ~3.5% |

**Self-employed**
| Based on | Rate |
|----------|------|
| Income + assets | Varies, minimum ~₩100,000/month |

### What's Covered

| Coverage | Copay |
|----------|-------|
| Hospital outpatient | 30-50% |
| Hospital inpatient | 20% |
| Clinic visits | 30% |
| Prescriptions | 30% |
| Emergency | Varies |
| Preventive care | Free or low |

### What's NOT Covered (or Partial)

- Cosmetic procedures
- Some dental (implants, orthodontics)
- Non-essential treatments
- Single rooms (standard wards covered)
- Some advanced treatments

---

## Finding Healthcare

### Hospital Types

| Type | Korean | Use For |
|------|--------|---------|
| **Clinic** | 의원 | Basic care, specialists |
| **Hospital** | 병원 | More serious issues |
| **General Hospital** | 종합병원 | Complex care, multiple departments |
| **University Hospital** | 대학병원 | Most complex cases, research |

### Major Hospitals (English-Friendly)

| Hospital | Area | Notes |
|----------|------|-------|
| **Severance Hospital** | Sinchon | Excellent English service |
| **Samsung Medical Center** | Gangnam | Premium, good English |
| **Asan Medical Center** | Songpa | Largest, excellent |
| **Seoul National University Hospital** | Jongno | Top research hospital |
| **International Clinic** | Itaewon | Expat-focused |
| **Yonsei University Health System** | Multiple | International clinic |

### Finding Doctors

**Apps/Websites**
- **Naver/KakaoMap**: Search 병원 or specialty
- **Goodoc**: Book appointments
- **Hospital websites**: Many have English

**Search Terms**
| Specialty | Korean |
|-----------|--------|
| General/Internal | 내과 |
| Dental | 치과 |
| Eye | 안과 |
| ENT | 이비인후과 |
| Dermatology | 피부과 |
| Orthopedics | 정형외과 |
| OB/GYN | 산부인과 |
| Pediatrics | 소아과 |
| Psychiatry | 정신과 |

---

## Emergency Care

### Emergency Numbers

| Service | Number |
|---------|--------|
| **Emergency** | 119 |
| **Police** | 112 |
| **Tourist Help** | 1330 |

### Emergency Rooms

**Where to Go**
- 응급실 (eunggeupsil) = Emergency room
- Major hospitals have 24/7 ER
- Call 119 for ambulance

**Process**
1. Arrive or call 119
2. Triage assessment
3. Treatment
4. Pay before or after (depending on situation)
5. Insurance claim later if needed

**Cost**
- ER visit: ₩50,000-100,000 copay typical
- Ambulance: Free

---

## Pharmacies (약국)

### Finding Pharmacies

**Look for**: 약국 sign (green cross)
**Hours**: Most 9 AM - 9 PM, some 24-hour
**Near hospitals**: Always nearby

### What You Can Buy

**Over-the-Counter**
- Pain relievers (Tylenol = 타이레놀)
- Cold medicine
- Stomach medicine
- Vitamins
- Bandages, first aid

**Prescription Required**
- Antibiotics (mostly)
- Sleep aids
- Controlled substances
- Many medications that are OTC elsewhere

### Process

1. Get prescription from doctor
2. Take to any pharmacy
3. Pharmacist dispenses
4. Pay copay (usually 30%)

---

## Dental Care

### Coverage

**NHI Covers**
- Basic checkups
- Fillings
- Extractions
- Scaling (once/year)

**NHI Doesn't Cover (or Limited)**
- Implants
- Orthodontics
- Cosmetic dentistry
- Whitening

### Costs (With NHI)

| Treatment | Cost |
|-----------|------|
| Checkup | ₩10,000-20,000 |
| Cleaning/scaling | ₩15,000-30,000 |
| Filling | ₩30,000-80,000 |
| Root canal | ₩100,000-300,000 |
| Extraction | ₩30,000-100,000 |

### Costs (Not Covered)

| Treatment | Cost |
|-----------|------|
| Implant (one) | ₩1-2M |
| Orthodontics | ₩3-6M |
| Whitening | ₩200,000-500,000 |

### Finding Dentists

- Search 치과 on maps
- Many speak basic English
- No appointments needed for simple issues

---

## Mental Health

### Seeking Help

**Options**
| Type | Korean | Notes |
|------|--------|-------|
| Psychiatrist | 정신과 | Medical doctor, can prescribe |
| Psychologist | 심리상담사 | Therapy, no prescriptions |
| Counseling center | 상담센터 | General counseling |

### Coverage

- Psychiatry visits covered by NHI
- Therapy/counseling: Limited coverage
- Many expats use private therapists

### English-Speaking Options

| Provider | Notes |
|----------|-------|
| **Seoul Counseling Center** | Expat-focused |
| **The Mindbridge** | English therapy |
| **International Mental Health Korea** | Various services |
| **Online platforms** | BetterHelp works in Korea |

### Cultural Notes

- Mental health stigma exists (improving)
- Younger generation more accepting
- Workplace support growing

---

## Pregnancy & Childbirth

### Prenatal Care

**Coverage**: Well covered by NHI
**Process**: Register with OB/GYN, regular checkups
**Hospitals**: Most major hospitals have maternity wards

### Birth

**Costs (With NHI)**
| Type | Cost |
|------|------|
| Natural birth | ₩500,000-1M copay |
| C-section | ₩1-2M copay |
| Premium room | ₩100,000-500,000/night extra |

### Maternity Leave

- **Mother**: 90 days paid (60 days employer, 30 days government)
- **Father**: 10 days paid
- Both can take additional unpaid leave

---

## Health Checkups

### Annual Checkups (건강검진)

**NHI-Covered Checkups**
- Free every 2 years (40+)
- Free for employees (annual)
- Basic tests: Blood, urine, chest X-ray, etc.

**Premium Checkups**
- ₩500,000-2,000,000
- Comprehensive screening
- Popular at Samsung, Asan, etc.
- Same-day or next-day results

---

## Vaccinations

### Routine Vaccines

Available at:
- Public health centers (보건소) — cheapest
- Clinics
- Hospital

### Travel Vaccines

| Vaccine | Where |
|---------|-------|
| COVID-19 | Health centers, pharmacies |
| Flu | Clinics, pharmacies |
| Hepatitis | Travel clinics |
| Others | International clinics |

---

## Medical Tourism

### Why Korea?

- High quality, low cost
- Advanced plastic surgery
- Excellent dermatology
- Short wait times

### Popular Procedures

| Procedure | Cost (vs US) |
|-----------|--------------|
| LASIK | 50-70% cheaper |
| Dental implants | 50-70% cheaper |
| Plastic surgery | 30-50% cheaper |
| Health checkup | 50% cheaper |

### Areas

- **Gangnam**: Plastic surgery capital
- **Sinchon**: Severance medical complex
- **Songpa**: Asan Medical Center

---

## Private Insurance

### Do You Need It?

**NHI covers most needs**, but private insurance helps with:
- Single hospital rooms
- Non-covered treatments
- Lost income during illness
- Cancer treatment extras

### Options

| Type | Cost |
|------|------|
| Basic supplemental | ₩50,000-100,000/month |
| Comprehensive | ₩100,000-300,000/month |
| International plans | Varies |

### Providers

- Samsung Life, Hanwha, Kyobo (Korean)
- Cigna Global, Allianz (International)

### lifestyle.md

# Seoul Expat Lifestyle Guide

## Expat Community

### Demographics

Seoul has a diverse expat community:
- **English teachers** — Large, active community
- **Tech workers** — Growing with startup scene
- **Corporate transferees** — Established networks
- **Students** — University programs
- **Military-affiliated** — Near Yongsan, Pyeongtaek

### Expat Hubs

| Area | Community |
|------|-----------|
| **Itaewon** | Most diverse, international food |
| **Hannam** | Upscale expats, diplomatic |
| **Hongdae** | Young expats, English teachers |
| **Pangyo/Bundang** | Tech workers, families |
| **Yongsan** | Military-connected, international schools |

### Finding Community

**Facebook Groups**
- Seoul Expats
- Seoul Foodies
- Hiking in Korea
- Seoul Tech Meetup
- Various nationality groups

**Apps/Platforms**
- Meetup.com — Various interest groups
- InterNations — Professional networking
- Bumble BFF — Finding friends

**Regular Events**
- Language exchange meetups
- Sports leagues (soccer, basketball, etc.)
- Professional networking events
- Cultural workshops

---

## Social Life

### Making Friends

**Korean Friends**
- Language exchange — Very popular
- Hobby groups — Hiking, sports, gaming
- Work colleagues — 회식 (work dinners)
- Dating apps — Some use for friendship

**Expat Friends**
- Easier initially (shared experience)
- Facebook groups, Meetup
- Sports leagues
- Church communities (large)

**Reality**
- Korean friendships take time
- Surface-level socializing is easy
- Deep friendships require investment
- Language helps significantly

### Dating

**Dating Apps**
| App | Users |
|-----|-------|
| **Tinder** | Mixed, tourists |
| **Bumble** | More serious |
| **Noondate** | Korean-focused |
| **Amanda** | Appearance-verified |
| **Hinge** | Growing |

**Korean Dating Culture**
- "Couple culture" is strong
- Matching outfits common
- 100-day anniversaries
- Meeting parents = serious

**For Foreigners**
- Language can be barrier
- Cultural differences exist
- Some fetishization (goes both ways)
- Serious relationships work

### Nightlife

**By Style**

| Scene | Area |
|-------|------|
| Clubbing | Hongdae, Gangnam |
| Bars, pubs | Itaewon, Hongdae |
| Jazz, live music | Hongdae, Itaewon |
| LGBTQ+ | Itaewon (Homo Hill) |
| Upscale | Cheongdam, Hannam |

**Club Entry**
- ID required (passport/ARC)
- Cover: ₩10,000-30,000
- Dress code at upscale venues
- Goes until 6 AM+

---

## Sports & Fitness

### Gyms

**Options**
| Type | Monthly |
|------|---------|
| Local gym | ₩50,000-80,000 |
| Chain (Fitness First, etc.) | ₩80,000-150,000 |
| Premium | ₩150,000-300,000 |
| Hotel gym (non-member) | ₩30,000/visit |

**Finding Gyms**
- Search 헬스장 on Naver Map
- Most neighborhoods have options
- English limited at local gyms

### Popular Sports

| Sport | Where |
|-------|-------|
| **Hiking** | Bukhansan, Gwanaksan, many more |
| **Running** | Han River paths |
| **Cycling** | Han River, dedicated paths |
| **Golf** | Driving ranges, courses outside Seoul |
| **Soccer** | Expat leagues, local teams |
| **Basketball** | YMCA, pickup games |
| **Climbing** | Indoor gyms popular |

### Hiking Culture

- Koreans love hiking (등산)
- Proper gear expected (full hiking outfits)
- Many accessible peaks near Seoul
- Makgeolli at summit is tradition

**Near Seoul**
| Mountain | Difficulty | Access |
|----------|------------|--------|
| Bukhansan | Moderate | Metro + bus |
| Gwanaksan | Moderate | Metro |
| Namsan | Easy | Walk from city |
| Achasan | Easy | Metro Line 5 |
| Inwangsan | Moderate | Bus |

---

## Wellness

### Jjimjilbang (찜질방)

**What it is**: Public bathhouse + sauna + sleeping area

**Experience**
1. Pay entry (₩12,000-20,000)
2. Get locker, change clothes
3. Bathe (naked, gender-separated)
4. Sauna rooms (various temperatures)
5. Common area (clothed, mixed)
6. Sleep overnight (optional)

**Famous Jjimjilbangs**
- Dragon Hill Spa (Yongsan) — Huge, foreigner-friendly
- Siloam Sauna (Seoul Station)
- Various local options

### Spas & Massage

| Type | Price |
|------|-------|
| Korean massage (안마) | ₩60,000-100,000/hour |
| Thai massage | ₩50,000-80,000/hour |
| Spa package | ₩100,000-300,000 |
| Hotel spa | ₩200,000+ |

### Yoga & Pilates

- Very popular in Korea
- ₩100,000-200,000/month typical
- Many studios in every neighborhood
- Some English-speaking options

---

## Entertainment

### K-Pop & Korean Entertainment

**Concert Tickets**
- Book through Interpark, Yes24
- Expensive and competitive
- Fan clubs get priority

**K-Pop Related**
- HYBE Insight (BTS museum)
- SM Entertainment area (Apgujeong)
- Music shows (live audience)
- Fan events

### Arts & Culture

| Venue | Type |
|-------|------|
| **Seoul Arts Center** | Performances, exhibitions |
| **National Museum** | Free, excellent |
| **Leeum Museum** | Modern art |
| **MMCA** | Contemporary art |
| **Theater district** | Korean musicals (Daehak-ro) |

### Movies

- CGV, Lotte Cinema, Megabox — Major chains
- ₩12,000-15,000 per ticket
- Many Hollywood films (subtitled)
- Korean cinema excellent

### Gaming

- PC방 (PC rooms) — Gaming cafés
- ₩1,000-2,000/hour
- E-sports events and venues
- Strong gaming culture

---

## Dining Culture

### Eating Alone (혼밥)

**Changing attitudes**
- Once stigmatized, now accepted
- 혼밥 (honbap) = eating alone
- Many restaurants accommodate solo diners
- Some still require 2+ people (BBQ)

### Delivery Culture

- Delivery everything
- Chicken, pizza, Korean food
- 배달의민족, Coupang Eats
- Free or cheap delivery
- To parks, anywhere

### Coffee Culture

- More cafés per capita than almost anywhere
- Café as workspace/social space
- Premium coffee prices (₩5,000-7,000)
- Stay as long as you want

---

## Pets

### Dog Ownership

**Considerations**
- Many apartments don't allow
- Small dogs more common
- Dog cafés popular
- Vet care available and good

**Costs**
| Item | Cost |
|------|------|
| Adoption | ₩0-500,000 |
| Purchase (breeds) | ₩500,000-3,000,000 |
| Vet visit | ₩30,000-100,000 |
| Monthly costs | ₩100,000-200,000 |

### Cat Ownership

- Similar considerations
- Cat cafés popular
- More accepted in apartments

### Importing Pets

- Microchip required
- Rabies vaccination
- Health certificate
- Quarantine possible (depends on origin)

---

## Religion

### Communities

**Christianity**
- Very active, many expat-friendly churches
- English services available
- Strong social communities

**Buddhism**
- Temple stays popular
- Open to foreigners
- Peaceful practice

**Islam**
- Seoul Central Mosque (Itaewon)
- Growing community
- Halal food in Itaewon

**Judaism**
- Chabad of Korea (Hannam)
- Small community

---

## Quality of Life

### Pros

✅ Safe (very low crime)
✅ Clean, organized
✅ Excellent public transit
✅ Amazing food scene
✅ Fast internet
✅ Healthcare quality
✅ Shopping convenience
✅ Four seasons

### Cons

❌ Language barrier
❌ Air quality issues
❌ Work culture (if employed locally)
❌ Homogeneous society
❌ Housing can be complex
❌ Cultural adjustment

### Adjustment Tips

1. **Learn Korean** — Even basics help hugely
2. **Find community** — Don't isolate
3. **Embrace culture** — Try everything
4. **Keep perspective** — Different ≠ wrong
5. **Stay healthy** — Physical and mental

### local.md

# Seoul Local Services Guide

## Banking

### Opening a Bank Account

**Requirements**
- ARC (Alien Registration Card) — Essential
- Passport
- Proof of address (utility bill, lease)
- Phone number (Korean)

**Major Banks**

| Bank | Notes |
|------|-------|
| **KEB Hana** | Good for foreigners, English service |
| **Shinhan** | Large network, reasonable service |
| **Woori** | Government-connected |
| **KB Kookmin** | Largest, sometimes difficult for foreigners |
| **NH (Nonghyup)** | Agricultural bank, widely available |

**Best for Foreigners**: KEB Hana or Shinhan — More experience with non-Korean customers

### Account Types

| Type | Korean | Use For |
|------|--------|---------|
| Savings | 저축예금 | Daily use, debit card |
| Salary | 급여계좌 | Receiving salary |
| Fixed deposit | 정기예금 | Higher interest |

### Banking Apps

- **Toss**: Modern banking app, works with multiple banks
- **KakaoBank**: Online-only bank, easy signup
- **Bank apps**: Each bank has own app

### ATMs

**Withdrawal Fees**
- Same bank: Free
- Different bank: ₩1,000-1,500
- International cards: ₩3,000-5,000

**Where to Find English ATMs**
- Convenience stores (7-Eleven, CU) — "Global ATM"
- Major bank branches
- Airports

### International Transfers

**Options**
| Service | Speed | Fee |
|---------|-------|-----|
| Bank wire | 2-3 days | ₩15,000-30,000 |
| Wise (TransferWise) | 1-2 days | ~1% |
| Remitly | 1-2 days | Varies |
| PayPal | Instant | 3-4% |

---

## Phone & Internet

### Getting a Korean Phone Number

**Options**

| Type | Requires | Best For |
|------|----------|----------|
| Prepaid SIM | Passport only | Tourists |
| Postpaid plan | ARC + bank account | Residents |
| MVNO (budget) | ARC | Budget-conscious |

**Major Carriers**
- **SK Telecom**: Largest, best coverage
- **KT (Korea Telecom)**: Good coverage, competitive pricing
- **LG U+**: Third largest, often cheapest

**Budget MVNOs**
- **Helloworld**: Budget-friendly
- **TWORLD**: SK's budget brand
- **U+ Prepaid**: LG's budget option

### Phone Plans

| Type | Data | Price |
|------|------|-------|
| Basic | 3-5 GB | ₩30,000-40,000 |
| Standard | 10-15 GB | ₩50,000-60,000 |
| Unlimited | Unlimited | ₩70,000-100,000 |

**What's included**: Usually unlimited calls/texts + data

### Home Internet

**Speed**: Korea has world's fastest internet

| Speed | Price |
|-------|-------|
| 100 Mbps | ₩20,000-30,000 |
| 500 Mbps | ₩30,000-40,000 |
| 1 Gbps | ₩40,000-50,000 |

**Providers**: KT, SK Broadband, LG U+

**Setup**: Usually same-day installation

---

## Postal Services

### Korea Post (우체국)

**Services**
- Domestic mail
- International shipping
- Banking services
- Bill payment

**Locations**: Every neighborhood has a post office

### Sending Mail

| Type | Domestic | International |
|------|----------|---------------|
| Letter | ₩380 | ₩500-700 |
| Package (1kg) | ₩3,000-5,000 | ₩15,000-30,000 |
| EMS (express) | ₩5,000+ | ₩25,000+ |

### Receiving Packages

**Delivery Companies**
- CJ Logistics (대한통운)
- Hanjin
- Lotte Global Logistics
- Coupang Rocket (fastest)

**Tracking**: All have apps/websites with tracking

**Delivery Notes**: Can request delivery to security desk, convenience store pickup, etc.

---

## Government Services

### Immigration Office

**Seoul Immigration Office**
- Location: Omokgyo Station (Line 5)
- Hours: 9 AM - 6 PM (Mon-Fri)
- Services: Visa extension, ARC, residence permit

**Online Services**: Hi Korea (hikorea.go.kr)
- Appointment booking
- Application status
- Some document submission

### Gu Office (구청) — District Office

**What you can do**:
- Resident registration
- Various certificates
- Tax payments
- Civil complaints

**Find yours**: Search "[Your neighborhood] 구청"

### Getting Documents

| Document | Where | Cost |
|----------|-------|------|
| Residence certificate | Gu office | ₩500 |
| Tax certificate | Gu office/NTS | ₩1,000 |
| ARC copy | Immigration | ₩10,000 |
| Police clearance | Police station | ₩2,000 |

---

## Healthcare Registration

### National Health Insurance

**Who's Covered**
- Employees: Automatic (employer registers)
- Self-employed: Must register within 14 days
- Students: Must register within 6 months

**Cost**: ~7% of income (split with employer if employed)

**Card**: NHIS card issued after registration

### Finding Doctors

**Apps/Websites**
- **Naver/KakaoMap**: Search 병원 (hospital) or 의원 (clinic)
- **Goodoc**: Book appointments
- **Hospital websites**: Many have English pages

**Types of Facilities**
| Type | Korean | For |
|------|--------|-----|
| Clinic | 의원 | Basic care, specialists |
| Hospital | 병원 | More serious issues |
| University hospital | 대학병원 | Complex cases |
| ER | 응급실 | Emergencies |

### Pharmacies (약국)

**Finding one**: Look for 약국 sign (green cross)
**Hours**: Most 9 AM - 9 PM, some 24-hour
**What you can buy**: Many medications require prescription

---

## Utilities Setup

### Electricity (전기)

**Provider**: KEPCO (Korea Electric Power)
**Setup**: Automatic with lease, call to transfer name
**Bill**: Monthly, ₩30,000-100,000 depending on usage
**Payment**: Auto-debit, convenience store, app

### Gas (가스)

**Provider**: City gas or propane (depends on building)
**Setup**: Call provider or landlord handles
**Bill**: Monthly, ₩20,000-80,000
**Winter warning**: Bills spike significantly

### Water (수도)

**Provider**: Seoul Waterworks
**Setup**: Usually included in management fee or separate
**Bill**: Bimonthly, ₩10,000-30,000

### Garbage/Recycling

**System**
- **General waste**: Special paid bags (종량제 봉투)
- **Recycling**: Separated by type (plastic, paper, glass)
- **Food waste**: Food waste bags (음식물쓰레기)

**Where to buy bags**: Convenience stores, supermarkets
**Bag costs**: ₩300-1,500 depending on size

**Recycling schedule**: Check your building or district website

---

## Daily Conveniences

### Convenience Stores (편의점)

**Chains**: CU, GS25, 7-Eleven, Ministop, Emart24

**What you can do**:
- Buy food, drinks, snacks
- Pay bills (유틸리티 요금)
- Send packages
- Print documents
- Charge T-money
- ATM (Global ATM for foreigners)
- Buy event tickets

**Hours**: Most 24/7

### Laundry

**Options**

| Type | Cost | Best For |
|------|------|----------|
| In-unit | — | Most apartments have washers |
| Coin laundry | ₩3,000-5,000/load | No washer, large items |
| Dry cleaning | ₩3,000-10,000/item | Suits, special items |
| Laundry service | ₩10,000-20,000/bag | Convenience |

**Note**: Dryers less common — hanging dry is normal

### Delivery Services

**Same-Day/Next-Day**
- **Coupang Rocket**: Often within hours
- **SSG**: Same-day in Seoul
- **Market Kurly**: Fresh food, overnight

**Regular**
- **GMarket/11st/Naver Shopping**: 1-3 days
- **Coupang**: 1-2 days

---

## Emergency Contacts Summary

| Service | Number |
|---------|--------|
| Police | 112 |
| Fire/Ambulance | 119 |
| Tourist Helpline | 1330 |
| Immigration | 1345 |
| NHIS (Health Insurance) | 1577-1000 |
| Electricity (KEPCO) | 123 |
| Gas Emergency | 1544-4500 |
| Water Emergency | 120 |

### neighborhoods-choosing.md

# Choosing a Neighborhood in Seoul

## Decision Framework

### Step 1: What's Your Priority?

| If You Value... | Consider |
|-----------------|----------|
| Career networking | Gangnam, Seocho |
| Nightlife/social life | Hongdae, Itaewon |
| International comfort | Itaewon, Hannam |
| Budget-conscious living | Sinchon, Mapo, outer Jongno |
| Families (international schools) | Hannam, Yongsan, Pangyo |
| Families (Korean schools) | Songpa, Bundang, Seocho |
| Traditional atmosphere | Jongno, Bukchon |
| Tech industry (Pangyo commute) | Seocho, Bundang, Gangnam |
| Creative/artistic scene | Hongdae, Yeonnam, Seochon |
| Quiet residential | Seocho, Bundang, Hannam |

### Step 2: What's Your Budget?

**Monthly total budget (rent + living):**

| Budget (₩M/month) | Realistic Areas |
|-------------------|-----------------|
| <1.5M | Sinchon, Noryangjin, outer Mapo, older Jongno |
| 1.5-2.5M | Hongdae, Yeonnam, Mapo, Yongsan, standard apartments |
| 2.5-4M | Gangnam, Seocho, Itaewon, newer apartments |
| 4M+ | Hannam, Cheongdam, premium anywhere |

### Step 3: Commute Reality

Where do you need to go daily?

**If working in Gangnam/Seocho:**
- Live: Gangnam, Seocho (walk), Bundang (Sinbundang Line), Songpa
- Avoid: Jongno (long), Hongdae (30+ min)

**If working in Pangyo (tech):**
- Live: Seocho (Sinbundang), Bundang (local), Gangnam
- Commute: 20-40 minutes reasonable

**If working remotely:**
- Flexibility! Choose by lifestyle preference
- Consider: Yeonnam (cafés), Mapo (affordable), Seochon (peaceful)

**If studying (university):**
- Hongik/Yonsei/Ewha → Hongdae, Sinchon
- SNU → Nakseongdae, Sillim
- Korea University → Anam, Cheongnyangni

---

## Lifestyle Profiles

### The Young Professional (Single, 25-35)
**Priority**: Social life, career, value
**Best**: Hongdae, Gangnam, Itaewon
**Budget tip**: Hongdae/Mapo for nightlife without Gangnam prices

### The Expat Family
**Priority**: Schools, safety, community
**Best**: Hannam, Yongsan (near international schools)
**Alternative**: Pangyo, Bundang (suburban feel, good schools)

### The Digital Nomad (3-6 months)
**Priority**: Cafés, flexibility, budget
**Best**: Yeonnam, Mapo, Hongdae
**Tip**: Airbnb or officetel with short-term lease

### The Tech Worker
**Priority**: Commute to Pangyo, modern amenities
**Best**: Seocho, Bundang, Gangnam
**Tip**: Sinbundang Line = game changer

### The Culture Seeker
**Priority**: Traditional Korea, history, arts
**Best**: Jongno, Samcheong, Seochon
**Trade-off**: Older buildings, less nightlife

### The LGBTQ+ Community
**Priority**: Safety, community
**Best**: Itaewon (most open)
**Alternative**: Hongdae (youth-friendly)

### The Budget Student
**Priority**: Minimum spend, functional
**Best**: Near your university, Sinchon, outer areas
**Option**: Goshiwon (tiny but cheap)

---

## Common Mistakes

### 1. Choosing by Instagram
**Mistake**: Picking Bukchon because photos are beautiful
**Reality**: Tourist crowds, limited housing, old amenities
**Fix**: Visit at night, talk to residents, check availability

### 2. Underestimating Commute
**Mistake**: Cheap rent far from work
**Reality**: Seoul metro is great, but 1+ hour commutes drain you
**Rule**: Max 40-45 minutes door-to-door

### 3. Ignoring Hill Factor
**Mistake**: Not realizing Itaewon/HBC/Hannam are HILLY
**Reality**: Daily steep walks, hard in summer/winter
**Fix**: Walk the neighborhood before signing

### 4. Weekend vs Weekday Vibe
**Mistake**: Visiting Hongdae on Sunday, thinking it's calm
**Reality**: Friday/Saturday = chaos
**Fix**: Visit at multiple times

### 5. Jeonse Without Capital
**Mistake**: Planning jeonse without ₩150M+ ready
**Reality**: Jeonse requires huge upfront deposit
**Fix**: Budget for wolse or save for years

---

## Rent Negotiation Tips

### For Wolse
1. Ask about reducing deposit to increase monthly
2. Multi-year contracts = possible discount
3. Move-in during off-season (winter) = better deals
4. New buildings offer incentives (free months)

### For Jeonse
1. Larger deposit = possible rent reduction
2. Verify ownership (등기부등본) before paying
3. Use official 공인중개사 (licensed agent)
4. Jeonse insurance available (전세보증보험)

### Red Flags
- Agent pressuring quick decision
- No proper contract (계약서)
- Can't verify ownership
- Deposit to personal account (not escrow)

---

## Quick Recommendation Table

| Profile | Area | Monthly Budget |
|---------|------|----------------|
| Young professional, social | Hongdae | ₩1.5-2M |
| Young professional, career | Gangnam | ₩2-3M |
| Expat family | Hannam/Yongsan | ₩3-5M |
| Tech worker (Pangyo) | Seocho/Bundang | ₩2-3M |
| Digital nomad | Yeonnam/Mapo | ₩1-1.5M |
| Culture/art lover | Seochon/Samcheong | ₩1.5-2M |
| Budget student | Sinchon/university area | ₩0.8-1.2M |
| LGBTQ+ priority | Itaewon | ₩1.5-2.5M |

---

## Apartment Hunting Process

### Where to Search
1. **Zigbang (직방)** — Most popular app
2. **Dabang (다방)** — Alternative app
3. **Naver Real Estate** — Good for research
4. **Facebook groups** — "Seoul Housing" for expats
5. **Your office HR** — Some companies help

### The Process
1. **Research online** — Get price ranges
2. **Contact 공인중개사** (agents) — Free to use
3. **Visit 3-5 places** — Compare
4. **Negotiate terms** — Deposit vs monthly
5. **Check ownership** — 등기부등본 document
6. **Sign contract** — Get official copy
7. **Pay deposit** — To official account
8. **Move-in inspection** — Document condition

### Documents Needed
- Passport + ARC (Alien Registration Card)
- Proof of employment/enrollment
- Bank statements (sometimes)
- Deposit ready in Korean bank account

---

## Seasonal Considerations

| Moving in... | Notes |
|--------------|-------|
| Spring (Mar-May) | High demand, university start |
| Summer (Jun-Aug) | Monsoon, harder moving |
| Fall (Sep-Nov) | Second high demand |
| Winter (Dec-Feb) | Best deals, fewer options |

**Tip**: March and September = peak moving season (학기 starts). Prices higher, competition fierce.

### neighborhoods-gangnam.md

# Seoul Neighborhoods — Gangnam, Seocho, Samsung

## Gangnam (강남)

### The Vibe
The famous "Gangnam Style" district. Modern, wealthy, and business-oriented. South of the Han River (강남 literally means "south of the river"). This is corporate Seoul — Samsung HQ, major banks, luxury shopping. Think Manhattan's Midtown.

### Sub-Areas

**Gangnam Station Area (강남역)**
- Commercial heart, restaurants, bars, shopping
- Young professional crowd
- Busy, sometimes overwhelming
- Best for: Nightlife, dining, shopping

**Yeoksam (역삼)**
- Office buildings, startups, co-working spaces
- More residential than Gangnam Station
- Growing food scene
- Best for: Working professionals, startups

**Samsung/Samseong (삼성)**
- COEX Mall, Lotte World Tower
- Convention area, business hotels
- Best for: Business travelers, shoppers

**Apgujeong (압구정)**
- Old money, luxury boutiques, plastic surgery clinics
- K-pop entertainment companies nearby
- Best for: Luxury shopping, K-pop fans, food

**Cheongdam (청담)**
- Ultra-luxury, designer flagship stores
- Celebrity sightings, exclusive clubs
- Best for: High-end shopping, special occasions

### Living in Gangnam

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩10-20M | ₩800K-1.2M |
| 1BR | ₩20-40M | ₩1-1.8M |
| 2BR | ₩40-80M | ₩1.5-2.5M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩180-280M |
| 1BR | ₩280-450M |
| 2BR | ₩450-800M |

### Pros
- Best metro connectivity (Line 2, Sinbundang)
- Premium everything: gyms, cafés, restaurants
- Safe, clean, modern
- Easy Pangyo commute (Sinbundang Line)
- Career networking opportunities

### Cons
- Expensive — both rent and daily expenses
- Can feel corporate/soulless
- Less "authentic" Korean experience
- Competitive, status-conscious vibe
- Parking nightmare

### Best For
- Business professionals
- High earners
- People who want premium convenience
- Those working in Gangnam/Seocho offices

---

## Seocho (서초)

### The Vibe
Quieter, more residential version of Gangnam. Still wealthy but more family-oriented. Major courts, law firms, and some tech companies. Think upper-middle-class suburb within the city.

### Sub-Areas

**Seocho Station Area (서초역)**
- Law firms, government offices
- More residential than Gangnam Station
- Good restaurants, less nightlife

**Express Bus Terminal (고속터미널)**
- Underground shopping mall (Goto Mall)
- Transportation hub
- Department stores

**Banpo (반포)**
- Han River access, Banpo Hangang Park
- Luxury apartments
- Quieter, family-friendly
- Famous rainbow fountain

### Living in Seocho

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩10-18M | ₩700K-1.1M |
| 1BR | ₩15-35M | ₩900K-1.5M |
| 2BR | ₩35-70M | ₩1.3-2.2M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩150-250M |
| 1BR | ₩250-400M |
| 2BR | ₩400-700M |

### Pros
- Quieter than Gangnam, still convenient
- Good schools (public and private)
- Han River parks nearby
- More reasonable than Gangnam
- Easy Pangyo commute

### Cons
- Less nightlife
- Can feel suburban/boring
- Still expensive by Seoul standards
- Fewer expat-focused amenities

### Best For
- Families with older children
- Professionals wanting quiet
- Those working in Seocho/Pangyo
- Han River lifestyle lovers

---

## Samsung/Samseong (삼성/삼성동)

### The Vibe
Business and convention district. COEX Mall, Lotte World Tower, major hotels. Less residential, more commercial. Many businesspeople stay here temporarily.

### Key Features

**COEX Complex**
- Massive underground mall
- Starfield Library (Instagram famous)
- Aquarium, movie theaters
- Convention center

**Lotte World Tower**
- Tallest building in Korea (555m)
- Observation deck
- Luxury shopping
- Lotte World Mall

### Living in Samsung

Less common for long-term living due to commercial nature, but serviced apartments exist.

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩15-25M | ₩900K-1.5M |
| 1BR | ₩25-50M | ₩1.2-2M |

### Pros
- Walking distance to COEX
- Major metro hub (Line 2, 9)
- Business amenities
- Hotel-quality living options

### Cons
- Expensive
- Not very residential
- Weekend crowds at COEX
- Lacks neighborhood feel

### Best For
- Business travelers on long assignments
- Those who prioritize convenience over community
- COEX/convention regulars

---

## Transit

### Metro Lines

| Line | Key Stations |
|------|-------------|
| Line 2 (Green) | Gangnam, Samseong, Jamsil, Sadang |
| Line 3 (Orange) | Apgujeong, Express Bus Terminal |
| Line 7 (Olive) | Cheongdam, Express Bus Terminal |
| Line 9 (Gold) | Sinnonhyeon, Express Bus Terminal |
| Sinbundang (Red) | Gangnam, Sinsa, to Pangyo |
| Bundang (Yellow) | Apgujeong-Rodeo, to Bundang |

### Commute Times

| From Gangnam | To | Time |
|--------------|-----|------|
| Gangnam | Seoul Station | 25-30 min |
| Gangnam | Hongdae | 30-35 min |
| Gangnam | Pangyo | 20-25 min (Sinbundang) |
| Gangnam | Jamsil | 15 min |
| Seocho | Gwanghwamun | 20-25 min |

---

## Food & Nightlife

### Gangnam Station
- **Gogung** — Best bibimbap chain
- **Maple Tree House** — Premium Korean BBQ
- **Clubbing**: Octagon, Arena (mega clubs)

### Apgujeong/Cheongdam
- **Mingles** — Michelin-starred modern Korean
- **Jungsik** — Fine dining Korean
- **Luxury bars**: speakeasies, hotel bars

### Seocho/Express Bus Terminal
- **Goto Mall** — Underground food court
- **Banpo Han River** — Convenience store chicken + beer (치맥)

---

## Schools Nearby

### International
- **Korea International School (KIS)** — Pangyo campus
- **Seoul International School (SIS)** — Seongnam
- **Dulwich College Seoul** — Seocho

### Korean Elite
- Multiple well-regarded 학원 (hagwon) districts
- Competitive private schools

### neighborhoods-hongdae.md

# Seoul Neighborhoods — Hongdae, Mapo, Yeonnam

## Hongdae (홍대)

### The Vibe
Seoul's youth culture epicenter. Named after Hongik University (art/design school), the area is creative, loud, and always alive. Street performers, indie music venues, clubs, vintage shops. Think Brooklyn's Williamsburg meets Tokyo's Harajuku.

### Sub-Areas

**Hongdae Main (홍대입구역)**
- Highest foot traffic, most commercial
- Street performers on weekends (Hongdae Free Market)
- Chain stores mixed with indie shops
- Best for: Nightlife, shopping, people-watching

**Hongdae Backstreets**
- Less crowded, more local
- Independent cafés, boutiques
- Better for actual living
- Best for: Residents, those avoiding crowds

**Sangsu (상수)**
- Quieter extension of Hongdae
- Trendy cafés, vintage stores
- Growing food scene
- Best for: Those who want Hongdae-adjacent without the chaos

### Living in Hongdae

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩3-8M | ₩400K-700K |
| 1BR | ₩8-15M | ₩550K-900K |
| 2BR | ₩15-30M | ₩800K-1.3M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩80-150M |
| 1BR | ₩150-250M |
| 2BR | ₩250-400M |

### Pros
- Best nightlife in Seoul
- Young, creative energy
- Affordable compared to Gangnam
- Excellent metro (Line 2, Airport Express)
- Diverse food scene

### Cons
- LOUD at night (especially weekends)
- Crowded (especially weekends)
- Can feel chaotic
- Not family-friendly
- Lower-quality apartments (older buildings)

### Best For
- Young professionals
- Students
- Creatives
- Night owls
- Those who value social life

---

## Mapo (마포)

### The Vibe
Broader district containing Hongdae but also quieter residential areas. Great balance of convenience and livability. Home to major media companies (MBC, YTN) and growing startup scene.

### Sub-Areas

**Mapo-gu Office Area (마포구청)**
- More residential, local feel
- Good restaurants, less tourist
- Affordable groceries

**Ahyeon (아현)**
- Developing area near Ewha
- Budget-friendly
- Good metro access

**Mangwon (망원)**
- Trendy, gentrifying
- Cute cafés, brunch spots
- Mangwon Market (traditional + modern)
- Best for: Foodies, Instagram lovers

### Living in Mapo

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩3-7M | ₩350K-600K |
| 1BR | ₩7-12M | ₩500K-800K |
| 2BR | ₩12-25M | ₩700K-1.1M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩70-130M |
| 1BR | ₩130-220M |
| 2BR | ₩220-380M |

### Pros
- Balance of lively and livable
- Mangwon Market is excellent
- Good value for money
- Easy Gimpo Airport access
- Strong local community

### Cons
- Less English-friendly than Itaewon
- Fewer international options
- Some areas feel dated

### Best For
- Those wanting Korean immersion
- Budget-conscious young professionals
- Foodies
- Digital nomads

---

## Yeonnam-dong (연남동)

### The Vibe
Former quiet residential area transformed into one of Seoul's trendiest neighborhoods. Called "Yeontral Park" for its long linear park (Gyeongui Line Forest Park). Instagrammable cafés, boutiques, small restaurants.

### Character
- Pedestrian-friendly (park runs through it)
- Independent businesses (less chain stores)
- Popular date spot
- Peak crowded on weekends

### Living in Yeonnam

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩5-10M | ₩450K-750K |
| 1BR | ₩10-18M | ₩600K-1M |
| 2BR | ₩18-35M | ₩900K-1.4M |

### Pros
- Beautiful park setting
- Trendy but not overwhelming
- Walking distance to Hongdae
- Young professional crowd
- Good cafés and restaurants

### Cons
- Gentrifying (prices rising)
- Can be crowded weekends
- Limited big grocery stores
- Parking difficult

### Best For
- Design/creative professionals
- Couples
- Those who appreciate aesthetics
- Park lovers

---

## Transit

### Metro Lines

| Line | Key Stations |
|------|-------------|
| Line 2 (Green) | Hongik University, Hapjeong |
| Line 6 (Brown) | Sangsu, Hapjeong, Digital Media City |
| AREX (Airport) | Hongik University (direct to Incheon) |
| Gyeongui-Jungang (Blue) | Hongik University, to Paju/DMC |

### Commute Times

| From Hongdae | To | Time |
|--------------|-----|------|
| Hongdae | Gangnam | 30-35 min |
| Hongdae | Seoul Station | 15-20 min |
| Hongdae | Itaewon | 20-25 min |
| Hongdae | Incheon Airport | 45-55 min (AREX) |
| Hongdae | Gimpo Airport | 15-20 min |

---

## Food & Nightlife

### Must-Try

**Korean**
- **고기마을 (Gogi Maeul)** — Affordable Korean BBQ
- **신마포 갈매기** — Charcoal pork belly
- **경양식** — Korean-style Western (돈까스, 오므라이스)

**International**
- **Vatos** — Korean-Mexican fusion tacos
- Multiple burger joints, pizza places

**Cafés**
- **연남 카페골목** — Café alley in Yeonnam
- **Anthracite** — Industrial coffee roastery

**Nightlife**
- **Club FF** — Indie music venue
- **Club Evans** — Jazz
- **Thursday Party** — Hip-hop club
- **Pocha (포차)** — Street drinking tents

### Drinking Culture
- **Makgeolli bars** — Traditional rice wine
- **Craft beer** — Multiple craft breweries
- **Soju tents** — Cheap, authentic experience

---

## Practical Info

### Groceries
- **E-Mart Everyday** — Mini mart, essentials
- **Mangwon Market** — Fresh produce, street food
- **No Costco nearby** — Go to Sangam for larger stores

### Gym
- **Limited big chains** — Local gyms around ₩80,000/month
- **Crossfit Loco, etc.** — Boutique fitness

### Coworking
- **WeWork Yeouido** — Nearby (10 min metro)
- **Multiple small cowork spaces** — Search "코워킹 홍대"

### Healthcare
- **Mapo-gu Health Center** — Public clinic
- **Severance Hospital (Sinchon)** — Major hospital nearby

---

## Who Lives Here

- University students (Hongik, Yonsei, Ewha nearby)
- Young Korean professionals
- Creatives (designers, artists, musicians)
- English teachers
- Digital nomads (short-term)

**Expat Density**: Moderate — less than Itaewon, more than Gangnam
**English-Friendly**: Moderate — cafés and bars usually okay, local restaurants less so

### neighborhoods-index.md

# Seoul Neighborhoods — Quick Comparison

## Overview Map

Seoul is divided into 25 districts (구, "gu"). Key areas for expats and visitors:

| Area | Vibe | Best For | Metro Access |
|------|------|----------|--------------|
| **Gangnam** | Business, modern, wealthy | Professionals, K-pop fans | Excellent |
| **Seocho** | Upscale residential, quiet | Families, professionals | Good |
| **Hongdae** | Youth, nightlife, creative | Young people, nightlife | Excellent |
| **Itaewon** | International, diverse | Expats, LGBTQ+, foodies | Good |
| **Hannam** | Upscale expat, quiet | International families | Moderate |
| **Yongsan** | Developing, central | Tech workers, central access | Excellent |
| **Jongno** | Traditional, historic | Culture lovers, tourists | Excellent |
| **Mapo** | Hip, creative | Young professionals | Good |
| **Songpa** | Family, modern | Korean families, Lotte Tower | Good |
| **Pangyo** | Tech hub | Tech workers | Moderate |

---

## Rent Comparison (2026)

### Jeonse (Large Deposit, No Monthly Rent)

| Area | Studio | 1BR | 2BR |
|------|--------|-----|-----|
| Gangnam | ₩180-280M | ₩250-400M | ₩400-700M |
| Seocho | ₩150-250M | ₩220-350M | ₩350-600M |
| Hongdae/Mapo | ₩100-180M | ₩180-280M | ₩280-450M |
| Itaewon/Hannam | ₩120-200M | ₩200-350M | ₩350-550M |
| Yongsan | ₩100-170M | ₩170-280M | ₩280-450M |
| Jongno | ₩80-150M | ₩150-250M | ₩250-400M |
| Songpa | ₩130-220M | ₩200-350M | ₩350-550M |

### Wolse (Small Deposit + Monthly Rent)

| Area | Deposit | Monthly Rent |
|------|---------|--------------|
| Gangnam | ₩10-30M | ₩800K-1.5M |
| Seocho | ₩10-25M | ₩700K-1.3M |
| Hongdae/Mapo | ₩5-15M | ₩500K-1M |
| Itaewon/Hannam | ₩10-20M | ₩700K-1.4M |
| Yongsan | ₩5-15M | ₩500K-1M |
| Jongno | ₩5-10M | ₩400K-800K |
| Songpa | ₩10-20M | ₩600K-1.2M |

---

## Commute Times to Key Areas

### To Gangnam Station

| From | Metro Time |
|------|------------|
| Seocho | 5-10 min |
| Hongdae | 25-30 min |
| Itaewon | 15-20 min |
| Yongsan | 15-20 min |
| Jongno | 25-30 min |
| Songpa (Jamsil) | 15-20 min |

### To Seoul Station

| From | Metro Time |
|------|------------|
| Gangnam | 25-30 min |
| Hongdae | 15-20 min |
| Itaewon | 10-15 min |
| Yongsan | 3-5 min |
| Jongno | 5-10 min |

---

## Lifestyle Comparison

| Factor | Gangnam | Hongdae | Itaewon | Jongno |
|--------|---------|---------|---------|--------|
| Nightlife | ★★★★ | ★★★★★ | ★★★★★ | ★★ |
| Food diversity | ★★★★ | ★★★ | ★★★★★ | ★★★ |
| Traditional culture | ★ | ★ | ★★ | ★★★★★ |
| Expat community | ★★★ | ★★★ | ★★★★★ | ★★ |
| Family-friendly | ★★★ | ★ | ★★ | ★★★ |
| Safety | ★★★★★ | ★★★★ | ★★★★ | ★★★★★ |
| Cost | $$$$$ | $$$ | $$$$ | $$$ |

---

## Quick Decision Tree

**What's your priority?**

→ **Career/Networking**: Gangnam, Seocho
→ **Nightlife/Social**: Hongdae, Itaewon
→ **International schools**: Hannam, Yongsan
→ **Budget-conscious**: Sinchon, Mapo, Noryangjin
→ **Traditional Korea**: Jongno, Bukchon
→ **Families (Korean schools)**: Songpa, Bundang
→ **Tech workers (Pangyo commute)**: Seocho, Bundang
→ **Beach vibes**: ...you're in the wrong city (try Busan)

### neighborhoods-itaewon.md

# Seoul Neighborhoods — Itaewon, Hannam, Yongsan

## Itaewon (이태원)

### The Vibe
Seoul's international district. Historically tied to the nearby US military base (Yongsan Garrison), Itaewon became the city's most diverse neighborhood. International restaurants, LGBTQ+ scene, expat bars, and increasingly, Korean young professionals seeking a different vibe. Think New York's East Village.

### Sub-Areas

**Main Itaewon (이태원역)**
- International restaurants everywhere
- Expat bars, clubs
- Busy main street (Itaewon-ro)
- Can feel touristy

**Haebangchon/HBC (해방촌)**
- Hillside neighborhood above Itaewon
- Indie cafés, craft beer, community feel
- More residential, artsy
- "Hipster Itaewon"

**Gyeongnidan-gil (경리단길)**
- Trendy street above Itaewon
- Upscale restaurants, boutiques
- Mix of Korean and international

**Homo Hill**
- LGBTQ+ district
- Bars, clubs, community
- Most openly LGBTQ+ area in Seoul

### Living in Itaewon

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩5-12M | ₩500K-900K |
| 1BR | ₩12-25M | ₩700K-1.3M |
| 2BR | ₩25-50M | ₩1-1.8M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩100-180M |
| 1BR | ₩180-300M |
| 2BR | ₩300-500M |

### Pros
- Best international food scene
- English everywhere
- Diverse community
- LGBTQ+-friendly
- Near Yongsan (major development)

### Cons
- Hilly (steep walks)
- Bar noise (Hamilton Hotel area)
- Gentrifying (prices rising)
- US military association (mixed feelings)
- Less "authentic Korean" experience

### Best For
- Expats wanting comfort
- LGBTQ+ community
- International food lovers
- Those who value diversity

---

## Hannam-dong (한남동)

### The Vibe
Upscale residential area adjacent to Itaewon. Diplomatic area (many embassies), international school families, wealthy Koreans. Quieter and more refined than Itaewon. Beautiful river-adjacent locations.

### Character
- Tree-lined streets
- Luxury apartments, villas
- Embassies and ambassador residences
- Boutique shops, galleries
- Home to HYBE (BTS's company) building

### Living in Hannam

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩10-20M | ₩700K-1.2M |
| 1BR | ₩20-40M | ₩1-1.8M |
| 2BR | ₩50-100M | ₩1.5-3M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| 1BR | ₩200-350M |
| 2BR | ₩400-700M |
| 3BR+ | ₩700M-1.5B |

### Pros
- Quiet, safe, beautiful
- International school access
- Embassies nearby (good for visa stuff)
- River views available
- High-quality apartments

### Cons
- Expensive
- Can feel isolated
- Limited nightlife
- Requires car or taxi often
- Hills everywhere

### Best For
- Diplomatic families
- International school families
- High earners wanting quiet
- Those prioritizing quality of life

---

## Yongsan (용산)

### The Vibe
Major transformation underway. Former US military base land is being developed into massive mixed-use district. Yongsan Station is a major hub. Electronics markets (Yongsan Electronics Market) and growing tech presence. Think "up and coming" with huge potential.

### Sub-Areas

**Yongsan Station Area**
- Transportation hub (KTX to Busan)
- I'Park Mall
- Major development ongoing

**Yongsan Electronics Market**
- Multiple buildings of electronics
- Declining but still functional
- Cheaper phones, parts, repairs

**Ichon-dong (이촌동)**
- Residential, river views
- Japanese expat community
- Quieter, family-friendly

**National Museum Area**
- Large park, National Museum of Korea
- Spacious, green
- Good for families

### Living in Yongsan

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩5-10M | ₩450K-800K |
| 1BR | ₩10-20M | ₩600K-1.1M |
| 2BR | ₩20-40M | ₩900K-1.5M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩90-160M |
| 1BR | ₩160-280M |
| 2BR | ₩280-480M |

### Pros
- Central location
- Major transportation hub
- Affordable for central Seoul
- Future development = appreciation
- Han River access

### Cons
- Currently construction chaos
- Some areas feel empty
- Fewer dining/entertainment options (for now)
- US military base legacy (mixed)

### Best For
- People betting on appreciation
- Those who value central location
- Commuters (KTX access)
- Budget-conscious professionals

---

## Transit

### Metro Lines

| Line | Key Stations |
|------|-------------|
| Line 1 (Dark Blue) | Yongsan, Namyeong |
| Line 4 (Light Blue) | Sookmyung, Samgakji |
| Line 6 (Brown) | Itaewon, Hangangjin, Noksapyeong |
| Gyeongui-Jungang | Yongsan, Ichon |
| KTX | Yongsan Station |

### Commute Times

| From Itaewon | To | Time |
|--------------|-----|------|
| Itaewon | Gangnam | 15-20 min |
| Itaewon | Seoul Station | 10-15 min |
| Itaewon | Hongdae | 20-25 min |
| Yongsan | Busan | 2.5 hours (KTX) |

---

## Food & Nightlife

### Itaewon

**International**
- **Linus' BBQ** — American BBQ
- **Wolfhound** — Irish pub
- **Pasha** — Turkish/Mediterranean
- **Taco Bell** — Yes, the only one in Korea
- **Le Saint-Ex** — French bistro
- **Casablanca Sandwicherie** — Middle Eastern

**Korean**
- **Maple Tree House** — Korean BBQ (upscale)
- Multiple local joints in backstreets

**Nightlife**
- **Fountain** — Dance club
- **Contra** — Cocktail bar
- **Booth** — DJ bar
- **Queen, Why Not, Trance** — LGBTQ+ bars

### HBC/Gyeongnidan

- **Braai Republic** — South African BBQ
- **Magpie Brewing** — Craft beer pioneer
- **Passion 5** — Famous bakery/café
- **Tartine** — Brunch

### Hannam

- **Viva Polo** — Italian
- **Poom** — Contemporary Korean
- **Blue Bottle Coffee** — Famous location
- **HYBE Insight** — BTS museum/café

---

## Practical Info

### Groceries
- **High Street Market** — Imported goods (expensive)
- **Foreign Food Mart** — International groceries
- **E-Mart Yongsan** — Standard Korean mart
- **Costco** — Drive to Yangjae

### Healthcare
- **International Clinic** — English-speaking doctors
- **Severance Hospital** — Major hospital (Sinchon)

### Coworking
- **WeWork T Tower** — Yongsan
- **HEYGROUND** — Social impact focus
- **SparkPlus** — Multiple locations

### International Schools
- **Yongsan International School (YISS)**
- **Hannam/Itaewon area** — Close to multiple schools

---

## Community

**Expat Density**: Highest in Seoul

**Groups**
- **Seoul Expats** — Facebook group
- **InterNations Seoul** — Professional networking
- **Seoul LGBTQ+** — Community groups

**English-Friendly**: High — most restaurants, shops speak English

**Warning**: COVID-19 Itaewon cluster (2020) led to some stigma. Area recovered but some Koreans still associate it with that event.

### neighborhoods-traditional.md

# Seoul Neighborhoods — Jongno, Bukchon, Insadong

## Jongno (종로)

### The Vibe
Historic heart of Seoul. Joseon Dynasty palaces, traditional markets, and government offices. This is where Seoul began 600+ years ago. Mix of ancient and modern — palace walls next to office buildings. Think London's Westminster with more history.

### Sub-Areas

**Gwanghwamun (광화문)**
- Gyeongbokgung Palace main gate
- Government district
- Office workers by day
- Protests/events on Gwanghwamun Square

**Jongno 1-4 ga (종로 1,2,3,4가)**
- Main street, numbered sections
- Jongno 3-ga: famous for pojangmacha (tent bars)
- Mix of old and new

**Cheonggyecheon (청계천)**
- Restored stream running through downtown
- Night walks, seasonal decorations
- Modern urban renewal

**Seochon (서촌)**
- West of Gyeongbokgung
- Artists, writers, cafés
- Quieter than Bukchon
- Traditional houses + modern cafés

### Living in Jongno

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩3-8M | ₩350K-600K |
| 1BR | ₩8-15M | ₩500K-850K |
| 2BR | ₩15-30M | ₩700K-1.2M |

**Rent (Jeonse)**
| Type | Deposit |
|------|---------|
| Studio | ₩70-130M |
| 1BR | ₩130-220M |
| 2BR | ₩220-380M |

### Pros
- Rich history everywhere
- Affordable for central location
- Great food (especially traditional)
- Excellent metro access
- Unique atmosphere

### Cons
- Older buildings, less modern amenities
- Fewer gyms, modern cafés
- Government workers = suit culture
- Some areas quiet at night

### Best For
- History buffs
- Those wanting central location cheaply
- Traditional food lovers
- Photographers

---

## Bukchon Hanok Village (북촌한옥마을)

### The Vibe
600-year-old neighborhood of traditional Korean houses (hanok). Between Gyeongbokgung and Changdeokgung palaces. UNESCO-adjacent, absolutely beautiful. **Important**: Real people live here — not a museum.

### Character
- Narrow alleyways
- Tiled roofs, wooden structures
- Tourist crowds (especially daytime)
- Strict quiet zones (residents need peace)
- High-end hanok stays and galleries

### Living in Bukchon

**Reality check**: Very limited housing. Most hanok are protected or tourist accommodations.

**If available (rare):**
| Type | Monthly Rent |
|------|--------------|
| Hanok room | ₩500K-1M |
| Small hanok house | ₩1-2M |

**Jeonse essentially unavailable** — most are owner-occupied or commercial.

### Pros
- Unique living experience
- Beautiful daily surroundings
- Walking to palaces
- Cultural immersion
- Instagram paradise

### Cons
- Tourist crowds (daytime)
- Strict quiet rules
- Limited modern amenities
- Old plumbing, heating (ondol)
- Very limited availability

### Best For
- Cultural experience seekers
- Short-term unique stays
- Artists/writers
- Those who don't need modern amenities

---

## Insadong (인사동)

### The Vibe
Traditional arts and crafts district. Galleries, antique shops, tea houses, and souvenir stores. More commercial than Bukchon but still cultural. Popular with tourists AND Koreans.

### Key Features

**Insa-dong Main Street**
- Pedestrian-only (weekends)
- Galleries, craft shops
- Traditional tea houses
- Tourist-friendly

**Ssamziegil**
- Spiral-design shopping complex
- Independent artists and craftspeople
- Unique architecture

**Surrounding Alleys**
- Quieter, local feel
- Hidden tea houses
- Antique dealers

### Living in Insadong

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩5-10M | ₩400K-700K |
| 1BR | ₩10-18M | ₩600K-1M |

### Pros
- Cultural activities nearby
- Good tea houses, traditional restaurants
- Central location
- Easy palace access
- Unique shopping

### Cons
- Very commercial/touristy
- Limited residential options
- Crowded weekends
- Restaurants can be tourist-priced

### Best For
- Art collectors
- Traditional culture enthusiasts
- Short-term stays
- Those who want palace access

---

## Samcheong-dong (삼청동)

### The Vibe
Elegant street north of Gyeongbokgung. Galleries, boutiques, cafés. More refined than Insadong. Popular date spot. Tree-lined streets, traditional meets modern.

### Character
- Art galleries
- Designer boutiques
- Stylish cafés
- Well-maintained streets
- Less touristy than Insadong

### Living in Samcheong

**Rent (Wolse)**
| Type | Deposit | Monthly |
|------|---------|---------|
| Studio | ₩5-12M | ₩500K-900K |
| 1BR | ₩12-25M | ₩700K-1.3M |

### Pros
- Beautiful, stylish area
- Quality cafés and restaurants
- Walking to Bukchon, palaces
- Less crowded than Insadong
- Culturally rich

### Cons
- Hilly
- Limited practical amenities
- Can feel quiet at night
- Expensive relative to amenities

### Best For
- Design/art professionals
- Couples
- Those who prioritize aesthetics
- Gallery-goers

---

## Transit

### Metro Lines

| Line | Key Stations |
|------|-------------|
| Line 1 (Dark Blue) | Jongno 3-ga, Jonggak, Seoul Station |
| Line 3 (Orange) | Gyeongbokgung, Anguk, Jongno 3-ga |
| Line 5 (Purple) | Gwanghwamun, Jongno 3-ga |

### Commute Times

| From Jongno | To | Time |
|-------------|-----|------|
| Anguk | Gangnam | 25-30 min |
| Jonggak | Seoul Station | 5 min |
| Gwanghwamun | Hongdae | 25 min |

---

## Food & Culture

### Traditional Korean

**Restaurants**
- **Tosokchon** — Samgyetang (ginseng chicken)
- **Jaha Sonmandu** — Handmade dumplings
- **Jihwaja** — Royal court cuisine
- **Gwangjang Market** — Traditional market food

**Tea Houses**
- **Yetcha** — Traditional tea, Insadong
- **Suyeonsanbang** — Historic hanok tea house
- **Dawon** — Garden setting

### Modern Cafés

- **Seochon** — Hipster café alley
- **Samcheong-dong** — Designer cafés
- **Tongui-dong** — Quiet residential cafés

### Cultural Activities

- **Gyeongbokgung Palace** — Night openings (seasonal)
- **National Palace Museum** — Free entry
- **Changdeokgung Secret Garden** — Guided tours
- **Bukchon Traditional Craft Center** — Classes

---

## Practical Info

### Groceries
- **Traditional markets** — Gwangjang, Tongin
- **E-Mart Cheonggyecheon** — Modern mart
- Limited international options

### Who Lives Here
- Government workers (Gwanghwamun)
- Artists, gallery owners
- Elderly Koreans (longtime residents)
- Some expats seeking culture

### English-Friendly
- **Insadong**: Moderate (tourist shops yes, local restaurants no)
- **Bukchon**: Low (residential)
- **Samcheong**: Moderate (cafés often)
- **Jongno proper**: Low (local offices)

---

## Best Time to Visit

| Season | Why |
|--------|-----|
| Spring | Cherry blossoms along palace walls |
| Summer | Night palace openings (avoid midday heat) |
| Fall | Fall foliage, best photography |
| Winter | Snow on palaces (rare but stunning) |

### resident.md

# Moving to Seoul — Resident Guide

## Before You Arrive

### Documents to Bring

**Essential**
- Passport (valid 6+ months)
- Visa (if required)
- Employment contract
- University acceptance (students)
- Marriage certificate (if applicable)
- Degree certificates (authenticated/apostilled)

**Recommended**
- International Driving Permit
- Medical records
- Vaccination records
- Police clearance (some visas)
- Passport photos (bring many)

### Research Before Arrival

- Temporary accommodation (1-2 weeks)
- Neighborhood preferences
- Budget for deposits
- School options (if applicable)

---

## First Week Checklist

### Day 1-3

**Immediate Needs**
- [ ] Temporary accommodation check-in
- [ ] Buy SIM card or pocket WiFi
- [ ] Get T-money card (transportation)
- [ ] Exchange some cash
- [ ] Download essential apps (Naver Map, Papago, KakaoTalk)

### Day 4-7

**Essential Setup**
- [ ] Apply for ARC (Alien Registration Card)
- [ ] Open bank account (need ARC)
- [ ] Get phone plan (need ARC + bank)
- [ ] Start apartment hunting
- [ ] Register for health insurance

---

## Alien Registration Card (ARC)

### What It Is

Your Korean ID — essential for daily life.

### How to Get It

**Where**: Immigration office (Seoul: Omokgyo, Line 5)
**When**: Within 90 days of arrival
**Time**: 2-3 weeks processing

**Documents**
- Passport
- Application form
- Photo
- Proof of residence
- Visa-specific documents

**Cost**: ₩30,000

### What You Can Do With ARC

✅ Open bank account
✅ Get phone plan
✅ Rent apartment
✅ Register for health insurance
✅ Use online services
✅ Verify identity

---

## Finding an Apartment

### The Korean Rental System

**Jeonse (전세)**
- Large deposit (50-80% of home value)
- No monthly rent
- Deposit returned when you leave
- Requires significant capital

**Wolse (월세)**
- Smaller deposit (1-20 months rent)
- Monthly rent payment
- More accessible for foreigners
- More common for short-term

### Apartment Types

| Type | Description |
|------|-------------|
| **오피스텔** (Officetel) | Studio/1BR, building amenities |
| **아파트** (Apartment) | Korean-style condo, complexes |
| **빌라** (Villa) | Low-rise apartment building |
| **원룸** (One-room) | Studio apartment |
| **고시원** (Goshiwon) | Tiny rooms, very cheap |

### Finding Apartments

**Apps**
- 직방 (Zigbang) — Most popular
- 다방 (Dabang) — Alternative
- Naver Real Estate — Research

**Agents**
- 공인중개사 — Licensed real estate agents
- Commission: 0.3-0.5% of transaction

### Costs

**Upfront**
| Cost | Amount |
|------|--------|
| Deposit | 1-24 months rent |
| Agent fee | 0.5 month rent |
| Moving | ₩200,000-500,000 |

**Monthly**
| Cost | Amount |
|------|--------|
| Rent | Varies by area |
| 관리비 (Maintenance) | ₩50,000-200,000 |
| Utilities | ₩100,000-200,000 |

### Tips for Foreigners

- Some landlords hesitant with foreigners
- Agent can help negotiate
- Company sponsorship helps
- Short lease terms may be possible (premium)

---

## Banking

### Opening an Account

**Requirements**
- ARC
- Passport
- Proof of address
- Phone number

**Recommended Banks**
- KEB Hana — Best for foreigners
- Shinhan — Good network
- Woori — Government-connected

### Setting Up

1. Visit branch with documents
2. Create account (30-60 minutes)
3. Get debit card
4. Set up online banking
5. Download bank app

### Important

- Internet banking needs security tokens
- Apps require Korean ID verification
- International transfers possible but cumbersome

---

## Phone & Internet

### Phone Plan

**After ARC**
1. Visit carrier store (SK, KT, LG)
2. Choose plan
3. Need ARC, bank account
4. Contract typically 2 years

**Typical Plans**
| Data | Monthly |
|------|---------|
| 5GB | ₩40,000-50,000 |
| 15GB | ₩60,000-70,000 |
| Unlimited | ₩80,000-100,000 |

### Home Internet

**Setup**
- Call provider or visit store
- Same-day installation common
- ₩30,000-50,000/month
- Incredibly fast (world's fastest)

---

## Health Insurance

### National Health Insurance (NHI)

**Enrollment**
- Employees: Automatic through employer
- Self-employed: Register within 14 days of ARC
- Students: Register within 6 months

**Cost**
- ~7% of income (split with employer)
- Self-employed: varies, minimum ~₩100,000/month

**Coverage**
- Most medical services
- 20-50% copay typical
- Prescriptions covered

### Getting Started

1. Employer registers you, OR
2. Visit local NHIS office
3. Get NHIS card
4. Use at any hospital/clinic

---

## Settling In

### Things to Buy

**Essentials**
- Bedding (many apartments unfurnished)
- Kitchen basics
- Cleaning supplies
- Hangers, storage

**Where to Shop**
| Store | For |
|-------|-----|
| Daiso | Cheap basics |
| E-Mart/Homeplus | Groceries, household |
| IKEA | Furniture (Gwangmyeong) |
| Coupang | Online everything |

### Utilities Setup

**Usually automatic**:
- Electricity (KEPCO)
- Gas
- Water

**Transfer to your name**:
- Call providers or ask landlord
- Keep meter readings

### Address Registration

**Important**:
- Register address at immigration (within 14 days of moving)
- Update bank, phone, etc.
- Korean addresses: Building name + unit number

---

## Cultural Adjustment

### Expect

**Different**
- Social hierarchy
- Indirect communication
- Group-oriented culture
- Drinking culture
- Long work hours (if employed locally)

**Challenging**
- Language barrier
- Homogeneous society
- Bureaucracy
- Feeling like an outsider

### Tips

1. **Learn Korean** — Even basics help immensely
2. **Join communities** — Expat groups, sports, hobbies
3. **Be patient** — Adjustment takes 6-12 months
4. **Stay open** — Different ≠ wrong
5. **Take breaks** — Travel outside Korea occasionally

### Resources

- **Expat Facebook groups** — Advice, community
- **Korean classes** — Immersion helps
- **Counseling** — Available in English
- **Embassy events** — Networking

---

## Important Contacts

| Service | Number/Contact |
|---------|---------------|
| Emergency | 112 (police), 119 (fire/ambulance) |
| Immigration | 1345 |
| Tourist help | 1330 |
| NHIS | 1577-1000 |
| Your embassy | Check before arrival |

---

## Long-Term Planning

### Visa Renewal

- Track expiration dates
- Apply 2-4 months early
- Hi Korea for appointments

### Residency Path

**F-2 (Points-based)**
- After years of work
- No employer sponsorship needed
- More freedom

**F-5 (Permanent Residence)**
- After 5+ years
- Investment options
- Marriage route

### Exit Planning

**Before Leaving Korea**
- Tax clearance certificate
- Pension refund (if eligible)
- Cancel services
- Close bank accounts
- Notify immigration
- Get documents (employment proof, etc.)

### safety.md

# Seoul Safety Guide

## Overall Safety

Seoul is one of the safest major cities in the world. Violent crime is rare, and you can walk most neighborhoods at any hour.

### Crime Statistics

| Crime Type | Seoul vs Western Cities |
|------------|------------------------|
| Violent crime | Much lower |
| Petty theft | Lower |
| Pickpocketing | Rare |
| Scams | Rare |
| Drug crime | Very rare (harsh penalties) |

### General Safety Tips
- **Late night**: Safe to walk in most areas
- **Belongings**: Can leave bags at cafés (though not recommended)
- **Public transit**: Very safe, even late
- **Solo female travelers**: Generally very safe

---

## Legal Considerations

### Laws to Know

**Drug Laws — Zero Tolerance**
- **ANY drug use = crime** (including marijuana)
- **Trace amounts** in system = possible prosecution
- **Using abroad** and returning = still prosecutable
- **Penalties**: 4+ years prison, deportation
- **Reality**: Random testing exists for foreigners

**Photography Laws**
- **Illegal**: Photographing people without consent
- **Illegal**: Taking photos in restricted areas (military, airports, government)
- **Illegal**: Upskirt/hidden camera photos (몰카) — severe penalties
- **Phones**: Shutter sound cannot be disabled (anti-molka measure)

**Defamation**
- **Truth is NOT a defense** — Stating true facts can be defamation
- **Online posts** about individuals/companies can result in lawsuits
- **Social media criticism** of Korea can cause problems
- **Advice**: Be careful what you post publicly

**Public Behavior**
- **Public intoxication**: Tolerated but not protected
- **Public urination**: Illegal, fines
- **Noise after 10 PM**: Can result in complaints/fines
- **Fighting**: Zero tolerance, both parties often arrested

### LGBTQ+ Considerations

**Legal Status**
- Not illegal (no anti-gay law)
- Not protected (no anti-discrimination law)
- Same-sex marriage not recognized

**Social Reality**
- Conservative society overall
- Young people more accepting
- Open LGBTQ+ scene in Itaewon (Homo Hill)
- Workplace: Coming out can be risky
- PDA: Avoid in public (same-sex)

**Advice**
- Itaewon = most open area
- Dating apps work (careful with privacy)
- Foreign communities more accepting
- Discretion recommended in professional settings

---

## Emergency Services

### Numbers to Know

| Service | Number | Notes |
|---------|--------|-------|
| **Police** | 112 | 24/7 |
| **Fire/Ambulance** | 119 | 24/7 |
| **Tourist Police** | 1330 | English available |
| **Immigration** | 1345 | Visa questions |

### Tourist Police
- **Locations**: Myeongdong, Itaewon, Hongdae, Dongdaemun
- **Languages**: English, Chinese, Japanese
- **Help with**: Translation, directions, minor issues

### If You're a Victim
1. **Go to police station** (파출소)
2. **Request translator** — Immigration can help
3. **Get incident report** (for insurance)
4. **Contact embassy** if serious

---

## Health Emergencies

### Hospitals with English Service

| Hospital | Area | Notes |
|----------|------|-------|
| **Severance Hospital** | Sinchon | Major, excellent English |
| **Samsung Medical Center** | Gangnam | Premium, good English |
| **Asan Medical Center** | Songpa | Large, English available |
| **International Clinic** | Itaewon | Expat-focused |
| **SNU Hospital** | Jongno | Research hospital |

### Pharmacies
- Called 약국 (yakguk)
- Many medications require prescription
- Pharmacists often speak some English
- Common medications available OTC:
  - Pain relievers (타이레놀)
  - Cold medicine
  - Basic antibiotics (some)

### Insurance
- **National Health Insurance**: If employed, automatic
- **Travel insurance**: Highly recommended for visitors
- **Hospital payment**: Often upfront, claim later

---

## Natural Disasters

### Earthquakes
- Korea has earthquakes but major ones rare
- Buildings are earthquake-resistant
- No special preparation needed for visitors

### Typhoons (Summer)
- Season: July-September
- Warnings through Emergency Alert System (loud phone alerts)
- Stay indoors during severe storms
- Check news for school/work closures

### Yellow Dust (황사)
- Season: March-May
- Fine dust from China/Mongolia
- Check 미세먼지 (fine dust) levels daily
- Wear KF94 masks when levels high
- Apps: 에어코리아, Airvisual

### Air Quality
- Seoul has air quality issues
- Worst: Winter and spring
- Check: AQI apps before outdoor activities
- Masks: KF94 widely available

---

## Specific Concerns

### Scams (Rare but Exist)

**Tea Ceremony Scam**
- "Students" invite you to "practice English"
- Take you to tea house
- Bill comes: ₩100,000+
- **Avoid**: Decline random invitations

**Bar Overcharging**
- Check prices before ordering
- Be cautious in foreigner-heavy nightlife areas
- Know your bill before paying

**Taxi Issues**
- Long routes (rare)
- Refusal to use meter (illegal)
- **Solution**: Use Kakao T app

### Women's Safety

**Generally Very Safe**
- Walk alone at night: Usually fine
- Public transit: Safe even late

**Concerns**
- **Molka (hidden cameras)**: Check for holes in bathrooms
- **Groping on transit**: Rare but happens (report immediately)
- **Drink spiking**: Extremely rare but be cautious

**Tips**
- Trust your instincts
- Women-only subway cars available (rush hour)
- Panic buttons on streets (blue pillars)

### Alcohol-Related Safety

**Drinking Culture**
- Heavy drinking normalized
- Know your limits
- Uber/Kakao T for getting home

**If Intoxicated**
- Passing out in public = not uncommon to see
- Police generally help, not harass
- Don't drive (zero tolerance DUI)

---

## Neighborhood Safety

### Very Safe (Anytime)
- Gangnam
- Seocho
- Jongno (palace areas)
- Bukchon
- Yeouido

### Safe (Normal Precautions)
- Hongdae
- Itaewon
- Sinchon
- Myeongdong

### Caution (Late Night)
- Jongno 3-ga (drunk crowds)
- Itaewon club areas (very late)
- Anywhere with lots of drunk people

### Notes
- Even "caution" areas are safer than most Western city nightlife
- No neighborhoods are truly dangerous
- Common sense applies

---

## Documentation

### Always Carry
- **ARC (Alien Registration Card)** — If resident
- **Passport copy** — If tourist
- **Insurance info** — Emergency access
- **Emergency contact** — Written down

### Digital Backups
- Photo of passport
- Insurance policy numbers
- Embassy contact info
- Emergency Korean phrases

---

## Embassy Information

| Country | Phone | Location |
|---------|-------|----------|
| **USA** | 02-397-4114 | Gwanghwamun |
| **UK** | 02-3210-5500 | Jeong-dong |
| **Canada** | 02-3783-6000 | Jung-gu |
| **Australia** | 02-2003-0100 | Gwanghwamun |
| **Germany** | 02-748-4114 | Hannam |

### What Embassies Help With
- Lost/stolen passports
- Arrest notification
- Emergency contacts home
- Major emergencies

### What They DON'T Help With
- Paying bills
- Legal representation
- Immigration issues
- Minor disputes

### startup.md

# Seoul Startup Guide

## Startup Ecosystem Overview

Korea's startup ecosystem has grown significantly, with Seoul and Pangyo as the main hubs.

### By the Numbers (2026)

| Metric | Value |
|--------|-------|
| Unicorns | 20+ |
| Annual VC investment | ~$10B |
| Startups registered | 70,000+ |
| Accelerators | 100+ |

### Notable Korean Startups

| Company | Sector | Status |
|---------|--------|--------|
| **Coupang** | E-commerce | Public (NYSE) |
| **Krafton** | Gaming | Public |
| **Toss** | Fintech | Decacorn |
| **Yanolja** | Travel | Unicorn |
| **Kurly** | Grocery | Unicorn |
| **Ridi** | Publishing | Unicorn |

---

## Starting Up in Seoul

### Legal Structure

**Most Common**: 주식회사 (Stock Company)

**Why**
- Required for most VC investment
- Familiar to investors
- Can issue stock options
- Clear governance structure

### Minimum Capital

**For Koreans**: ₩0 (technically)
**For foreigners (D-8 visa)**: ₩100M or qualify for exemption

**Exemptions**
- TIPS program
- Government accelerator programs
- Special partnerships

### Registration Time

| Step | Duration |
|------|----------|
| Name reservation | 1-2 days |
| Bank account | 1-3 days |
| Company registration | 3-5 days |
| Tax registration | 1-2 days |
| **Total** | 1-2 weeks |

---

## Funding

### Funding Stages

| Stage | Amount (₩) | Amount ($) |
|-------|------------|------------|
| Pre-seed | 100M-500M | $74K-370K |
| Seed | 500M-2B | $370K-1.5M |
| Series A | 2B-10B | $1.5M-7.4M |
| Series B | 10B-50B | $7.4M-37M |
| Series C+ | 50B+ | $37M+ |

### Major VCs

**Local**
| VC | Focus |
|----|-------|
| **Kakao Ventures** | Consumer, tech |
| **Naver D2SF** | Tech, AI |
| **SoftBank Ventures** | Growth stage |
| **Strong Ventures** | Tech, SaaS |
| **Primer** | Early stage |
| **Mashup Ventures** | Early stage |

**International (Active in Korea)**
- Sequoia (via scouts)
- Altos Ventures
- DST Global
- Tiger Global

### Government Funding

**Non-dilutive options**

| Program | Amount | Notes |
|---------|--------|-------|
| TIPS | Up to ₩500M | Matching fund |
| R&D grants | ₩100M-1B | Tech development |
| Seoul Business Agency | ₩50M-200M | Various programs |
| Export vouchers | ₩30M-100M | Global expansion |

---

## Accelerators & Incubators

### Top Programs

| Program | Stage | Notes |
|---------|-------|-------|
| **SparkLabs** | Seed | Tech focused, strong network |
| **Primer** | Pre-seed/Seed | Consumer, fintech |
| **D.Camp** | Early | Ecosystem hub |
| **Google for Startups** | Various | International |
| **K-Startup GC** | Early | For foreign startups |
| **Born2Global** | Growth | Global expansion |

### What You Get

**Typical Package**
- Office space (3-6 months)
- Mentorship
- ₩30M-100M investment
- Demo day access
- Network introductions

### K-Startup Grand Challenge

**For foreign startups**
- 3-month program
- Visa support (D-8)
- ₩50M+ funding potential
- Office in Seoul
- Government connections

**Apply**: k-startupgc.org

---

## Startup Hubs

### Pangyo (판교)

**Korea's Silicon Valley**
- Location: South of Seoul, Sinbundang Line
- Home to: Naver, Kakao, NCSoft, Nexon
- Vibe: Campus-style, modern
- Best for: Tech, gaming, AI

### Gangnam (강남)

- Traditional VC center
- Many startup offices
- Networking central
- More expensive

### Seongsu (성수)

- Creative startups
- D2C brands
- Younger, hipper
- Lower cost than Gangnam

### Coworking Spaces

| Space | Cost | Area |
|-------|------|------|
| WeWork | ₩500K+/desk | Multiple |
| Fast Five | ₩400K+/desk | Multiple |
| SparkPlus | ₩400K+/desk | Multiple |
| D.Camp | Free (accepted startups) | Gangnam |
| Maru 180 | Varies | Gangnam |

---

## Hiring

### Where to Find Talent

**Platforms**
- Wanted (tech-focused)
- Rocket Punch (startups)
- LinkedIn (international)
- Campus recruiting (top universities)

### Talent Pools

**Universities**
- KAIST, POSTECH (engineering)
- Seoul National University
- Yonsei, Korea University
- UNIST (AI, tech)

**From Corporations**
- Ex-Samsung, Naver, Kakao
- Often looking for startup culture
- Higher salary expectations

### Compensation

**Typical Startup Range**

| Role | Annual (₩) |
|------|------------|
| Junior developer | 40-55M |
| Senior developer | 70-100M |
| Product manager | 50-80M |
| Designer | 45-70M |
| Marketer | 40-65M |

**Stock Options**
- Growing acceptance
- Tax-advantaged framework exists
- Vest over 4 years typical

---

## Support Programs

### Government Programs

| Program | What You Get |
|---------|--------------|
| **TIPS** | ₩500M + mentoring |
| **K-Startup GC** | Visa + funding + office |
| **KISED** | Various support programs |
| **Seoul Business Agency** | Seoul-focused support |
| **Born2Global** | Global expansion |

### How to Apply

1. Check eligibility (sector, stage, nationality)
2. Prepare business plan (Korean often required)
3. Apply online
4. Interview/pitch
5. Due diligence
6. Funding decision

### Success Tips

✅ Korean co-founder helps
✅ Government connections matter
✅ Persistence — apply to multiple programs
✅ Show traction and metrics
✅ Local references valuable

---

## Challenges

### Common Difficulties

**For Foreign Founders**
- Language barrier
- Cultural differences
- Limited networks
- Visa complications
- Understanding regulations

**General**
- Intense competition
- High talent costs
- Long sales cycles (B2B)
- Conglomerate dominance in some sectors

### Mitigation

1. **Find local co-founder** — Invaluable
2. **Learn Korean** — Even basics help
3. **Join accelerator** — Built-in network
4. **Use KOTRA** — Free consulting
5. **Connect with expat founders** — Learn from experience

---

## Exit Paths

### IPO

**KOSDAQ** — Korean tech exchange
- More accessible than KOSPI
- Many tech IPOs
- Strong retail investor participation

**NYSE/NASDAQ**
- Coupang path
- Requires scale

### M&A

**Active Acquirers**
- Naver, Kakao (strategic)
- PE firms (financial)
- Korean conglomerates (strategic)
- Foreign tech companies

**Reality**
- M&A less common than US
- Strategic value often drives deals
- Cultural fit important

---

## Resources

### Communities

| Platform | Purpose |
|----------|---------|
| **Seoul Startups (FB)** | General community |
| **K-Startup Network** | Networking |
| **Startup Grind Seoul** | Events |
| **D.Camp events** | Ecosystem events |
| **SparkLabs network** | Alumni |

### Learning

- **Primer Academy** — Startup education (Korean)
- **Startup Alliance** — Reports, events
- **Seoul Business Agency** — Workshops

### Media

- **Platum** — Korean startup news
- **BeSUCCESS** — English startup news
- **Tech in Asia** — Regional coverage

### tech.md

# Seoul Tech Industry Guide

## Overview

Korea is a tech powerhouse — Samsung, LG, SK, Hyundai, plus internet giants Naver and Kakao. Seoul and nearby Pangyo form the tech hub.

### Tech Ecosystem

| Sector | Major Players |
|--------|---------------|
| **Hardware** | Samsung, LG, SK Hynix |
| **Internet** | Naver, Kakao |
| **Gaming** | Nexon, NCSoft, Krafton, Netmarble |
| **Fintech** | Toss, Kakao Pay, Naver Pay |
| **E-commerce** | Coupang, Naver Shopping, Gmarket |
| **Automotive** | Hyundai, Kia (mobility/EV) |

---

## Working in Korean Tech

### Company Types

**Chaebols (재벌)** — Large conglomerates
- Samsung, LG, SK, Hyundai
- Stable, hierarchical, traditional
- Long hours, rigid culture
- Good benefits, job security
- Korean language often required

**Internet Giants**
- Naver, Kakao
- More startup-like culture
- Better work-life balance than chaebols
- Some English-speaking roles

**Startups**
- Growing ecosystem
- More flexible culture
- Variable compensation
- Higher risk/reward

**International Companies**
- Google, Meta, Amazon, Microsoft
- Best for foreigners
- English-speaking environment
- Competitive packages

### Work Culture

**The Reality**
- Long hours still common (improving)
- Hierarchy matters (seniority-based)
- 회식 (hoeshik) — Work dinners with drinking
- 눈치 (nunchi) — Reading social cues essential
- Job hopping less accepted than in US

**Changing Trends**
- Younger companies more flexible
- Remote work growing (post-COVID)
- Work-life balance improving in tech
- MZ generation (밀레니얼+Z세대) pushing change

---

## Salaries

### Software Engineering

| Level | Annual (₩) | Monthly (₩) | USD Equivalent |
|-------|------------|-------------|----------------|
| Junior (0-2 yrs) | 40-55M | 3.3-4.5M | $30-41K |
| Mid (3-5 yrs) | 55-80M | 4.5-6.5M | $41-59K |
| Senior (6-10 yrs) | 80-120M | 6.5-10M | $59-89K |
| Principal/Staff | 120-180M | 10-15M | $89-133K |
| Director+ | 180M+ | 15M+ | $133K+ |

### By Company Type

| Company Type | Salary Range | Notes |
|--------------|--------------|-------|
| Samsung/LG | High base + bonus | 6-12 month bonus possible |
| Naver/Kakao | Competitive | RSUs, good benefits |
| Foreign tech | Highest | Best packages overall |
| Startups | Variable | Equity potential, lower base |
| Small companies | Lower | 40-60M typical |

### Compensation Components

**Base Salary** — 기본급
**Bonus** — 성과급 (0-12 months depending on company)
**Severance** — 퇴직금 (legally required, ~1 month/year)
**Stock/RSU** — Growing in tech companies
**Benefits** — Health insurance, pension, meals

---

## Tech Hubs

### Pangyo (판교)

**Korea's Silicon Valley**
- Location: 30 min south of Gangnam (Sinbundang Line)
- Companies: Naver, Kakao, NCSoft, Nexon, many startups
- Vibe: Modern campus-style offices
- Living: Bundang nearby, some live in Gangnam/Seocho

### Gangnam (강남)

- More traditional offices
- Many startups, VCs
- Good for networking
- Expensive but central

### Yongsan/Seoul Station

- Emerging tech area
- Government investment in development
- More affordable than Gangnam

### Incheon/Songdo

- International business district
- Some tech presence
- Free economic zone benefits

---

## Finding Jobs

### Job Boards

| Platform | Best For |
|----------|----------|
| **Wanted** | Tech jobs, startups |
| **Saramin** | All jobs (Korean-focused) |
| **JobKorea** | All jobs (Korean-focused) |
| **LinkedIn** | International companies |
| **Rocket Punch** | Startups |
| **People & Jobs** | Foreign workers |

### Strategies for Foreigners

**Best Path**
1. Target international companies (Google, Meta, etc.)
2. Target Korean companies with global teams
3. Network through tech meetups
4. Korean language helps significantly

**English-Only Roles**
- Exist but limited
- More common in: Gaming, international-facing roles
- Naver/Kakao have some English positions
- Startups with global focus

### Interview Process

**Typical Flow**
1. Resume screening
2. Coding test (often online)
3. Technical interviews (2-4 rounds)
4. Cultural fit interview
5. Offer negotiation

**Korean Company Specifics**
- May include personality tests
- Group interviews possible
- Background checks common
- Reference checks

---

## Visa for Tech Workers

### E-7 (Skilled Worker)

**Requirements**
- Bachelor's degree in relevant field
- Job offer from Korean company
- Company sponsors visa
- Salary meets minimum threshold

**Duration**: 1-3 years, renewable

### E-7-1 (IT Specialist)

**Points-based system** — Easier for tech workers
- Age, education, experience, Korean ability
- Minimum 60 points (out of 120)
- Faster processing
- More flexibility

### D-10 (Job Seeking)

**For**: Recent graduates, job hunters
- Up to 2 years to find work
- Can do part-time work
- Good for landing first job

### F-2-7 (Points Residency)

**Long-term option**
- Points-based
- No employer sponsorship needed
- Can change jobs freely
- Path to F-5 (permanent residence)

---

## Tech Community

### Meetups & Events

| Event | Focus |
|-------|-------|
| **Seoul Tech Meetup** | General tech networking |
| **Google Developer Group** | Google technologies |
| **AWS User Group** | Cloud |
| **Python Korea** | Python |
| **React Korea** | Frontend |
| **Startup Grind Seoul** | Startups |

### Coworking Spaces

| Space | Area | Notes |
|-------|------|-------|
| **WeWork** | Multiple | International standard |
| **Fast Five** | Multiple | Korean chain |
| **SparkPlus** | Multiple | Modern, popular |
| **HEYGROUND** | Seongsu | Social impact focus |
| **Maru 180** | Gangnam | Startup focused |

### Online Communities

- **Facebook groups**: Seoul Startups, Korea Tech Jobs
- **Slack**: Various tech Slack communities
- **Reddit**: r/korea, r/Living_in_Korea

---

## Starting a Company

### Startup Ecosystem

**Funding Landscape**
- Pre-seed: ₩100M-500M
- Seed: ₩500M-2B
- Series A: ₩2B-10B
- Growing VC presence

**Major VCs**
- SoftBank Ventures
- Kakao Ventures
- Naver D2SF
- Strong Ventures
- Primer

**Accelerators**
- SparkLabs
- Primer
- D.Camp
- Google for Startups

### Company Registration

**D-8 Visa** (Corporate Investment)
- Minimum investment: ₩100M (~$74K)
- Can be lower with certain conditions
- Allows you to work for your own company

**TIPS Program**
- Government support for startups
- Funding + mentorship
- Visa support included

---

## Pros & Cons

### Why Work in Korean Tech

✅ Lower taxes than US/Europe
✅ National health insurance (excellent)
✅ Low cost of living relative to salary
✅ Safe, clean city
✅ Excellent infrastructure
✅ Growing startup ecosystem
✅ Gateway to Asian market

### Challenges

❌ Language barrier (many roles require Korean)
❌ Work culture can be intense
❌ Hierarchy in traditional companies
❌ Lower absolute salaries than US
❌ Limited senior roles for foreigners
❌ Social integration can be difficult

### transport.md

# Seoul Transportation Guide

## Overview

Seoul has one of the world's best public transit systems. Cheap, clean, extensive, and efficient. Most residents don't need cars.

### Transit Comparison

| Mode | Coverage | Cost | Best For |
|------|----------|------|----------|
| **Metro** | Excellent | ₩1,400-2,400 | Most travel |
| **Bus** | Excellent | ₩1,200-2,400 | Areas without metro |
| **Taxi** | Excellent | ₩4,800+ | Late night, groups, convenience |
| **Bike** | Good | ₩1,000/hour | Short trips, Han River |
| **Car** | Not needed | Expensive | Families, suburbs |

---

## T-money Card (교통카드)

**Essential for all transit.** Buy at any convenience store.

### Getting Started
1. Buy T-money card (₩2,500-5,000 for card)
2. Load money (충전) at convenience store or machine
3. Tap on/tap off all transit
4. Refund unused balance when leaving

### Benefits
- **Discounts**: Transfer discounts between metro/bus
- **Convenience**: Works at convenience stores, vending machines
- **Speed**: Skip ticket lines

### Where to Buy
- **Convenience stores**: CU, GS25, 7-Eleven
- **Metro stations**: Vending machines
- **Airport**: Information desks

### Loading Money
- **Convenience store**: Tell cashier "충전해 주세요" + amount
- **Machine**: Insert card, select amount, pay cash
- **Amounts**: ₩1,000-500,000

---

## Metro (지하철)

### System Overview

| Stat | Number |
|------|--------|
| Lines | 23+ (including suburbs) |
| Stations | 700+ |
| Daily riders | 8+ million |
| Operating hours | 5:30 AM - midnight |
| Frequency | 2-6 minutes (peak), 5-10 minutes (off-peak) |

### Main Lines

| Line | Color | Key Stations |
|------|-------|--------------|
| **1** | Dark Blue | Seoul Station, Jongno, Dongdaemun |
| **2** | Green | Gangnam, Hongdae, Jamsil, City Hall |
| **3** | Orange | Gyeongbokgung, Apgujeong, Express Terminal |
| **4** | Light Blue | Myeongdong, Seoul Station, Dongdaemun |
| **5** | Purple | Gwanghwamun, Yeouido |
| **6** | Brown | Itaewon, World Cup Stadium |
| **7** | Olive | Gangnam, Express Terminal, Cheongdam |
| **9** | Gold | Express (강남-김포공항) |
| **Sinbundang** | Red | Gangnam to Pangyo (express) |
| **AREX** | Blue | Airport Express |

### Fares

| Distance | Price |
|----------|-------|
| 0-10 km | ₩1,400 |
| 10-50 km | +₩100 per 5 km |
| 50+ km | +₩100 per 8 km |

**Airport Express (AREX)**
- All-stop to Incheon: ₩4,750
- Express to Incheon: ₩9,500

### Tips
- **Rush hour**: 8-9 AM, 6-7 PM — extremely crowded
- **Women-only cars**: Pink marked areas during rush hour (optional)
- **End cars**: Usually less crowded
- **Phone service**: WiFi and cellular work in stations
- **Charging**: USB ports on many trains

### Navigation Apps
- **Naver Map**: Best for Korean transit
- **KakaoMap**: Alternative, also good
- **Google Maps**: Works but less accurate
- **Seoul Metro app**: Official, schedule info

---

## Buses (버스)

### Color Coding

| Color | Type | Use For |
|-------|------|---------|
| **Blue** | Trunk | Long distances across city |
| **Green** | Branch | Neighborhood connections to metro |
| **Yellow** | Circulation | Small areas, downtown loops |
| **Red** | Express | Suburbs, intercity |
| **Airport** | Airport | Direct airport routes |

### Fares
- **Blue/Green**: ₩1,200 (T-money), ₩1,400 (cash)
- **Red (Express)**: ₩2,400
- **Transfer discount**: Free within 30 min

### Using Buses
1. Enter front door
2. Tap T-money (or pay cash to driver)
3. Exit back door (some buses: any door)
4. Tap T-money on exit (important for transfers!)

### Tips
- **Naver Map**: Real-time bus tracking
- **Bus stop displays**: Show arrival times
- **Announce your stop**: Press button before stop
- **Cash**: Have exact change ready

---

## Taxis (택시)

### Types

| Type | Color | Base Fare | Notes |
|------|-------|-----------|-------|
| **Regular** | Orange/Silver | ₩4,800 | Most common |
| **Deluxe (모범)** | Black | ₩7,000 | Nicer, no bargaining |
| **Jumbo** | Black van | ₩7,000 | 6+ passengers |
| **International** | Orange | ₩4,800 | English-speaking (limited) |

### Fare Structure
- **Base**: ₩4,800 (first 1.6 km)
- **Distance**: ₩100 per 131 meters
- **Time**: ₩100 per 30 seconds (traffic)
- **Night surcharge**: +20% (midnight-4 AM)

### Typical Fares

| Route | Approximate Cost |
|-------|------------------|
| Gangnam → Hongdae | ₩15,000-20,000 |
| Itaewon → Gangnam | ₩8,000-12,000 |
| Seoul Station → Myeongdong | ₩5,000-7,000 |
| Incheon Airport → Seoul | ₩65,000-85,000 |

### Apps
- **Kakao T**: Most popular, reliable
- **Uber**: Works but less common
- **TADA**: Premium service
- **UT**: Budget alternative

### Tips
- **Use apps**: Easier than street hailing
- **Address in Korean**: Screenshot or Naver Map link
- **Payment**: Card usually works (some cash-only at night)
- **Receipts**: Press button for receipt (영수증)
- **Tipping**: Not expected

### Problems
- **Refusals**: Illegal but happens (use app instead)
- **Long route**: Use Naver Map to verify
- **No change**: Carry small bills

---

## Intercity Transportation

### KTX (High-Speed Rail)

| Destination | Time | Price |
|-------------|------|-------|
| Busan | 2h 30m | ₩59,800 |
| Daegu | 1h 40m | ₩43,500 |
| Gwangju | 1h 50m | ₩47,500 |
| Jeonju | 1h 30m | ₩34,600 |

**Departures**: Seoul Station, Yongsan Station
**Book**: Korail app, SRT app, or station

### Express Buses

| Terminal | Location | Destinations |
|----------|----------|--------------|
| **Express Bus Terminal** | Seocho | Most cities |
| **Dong Seoul** | Gangbyeon | East coast |
| **Sangbong** | Northeast | North regions |

**Book**: KobusTik app or terminal

### Domestic Flights

| Destination | Time | From |
|-------------|------|------|
| Jeju | 1h 10m | Gimpo |
| Busan | 55m | Gimpo |
| Daegu | 50m | Gimpo |

**Airlines**: Korean Air, Asiana, Jin Air, T'way, Jeju Air

---

## Bicycles (자전거)

### Ttareungi (따릉이) — Public Bike Share

**How to use**:
1. Download 따릉이 app
2. Register + pay
3. Find station on map
4. Scan QR code to unlock
5. Ride
6. Return to any station

**Pricing**
- 1 hour: ₩1,000
- 2 hours: ₩2,000
- Day pass: ₩5,000
- Monthly: ₩30,000 (unlimited 1-hour rides)

**Stations**: 2,500+ across Seoul

### Where to Ride
- **Han River parks**: Best cycling, flat paths
- **Cheonggyecheon**: Stream path through downtown
- **Seoul Forest**: Park area
- **City streets**: Bike lanes exist but traffic can be dangerous

---

## Driving

### Should You Drive?

**Probably not, because:**
- Traffic is severe
- Parking is expensive (₩3,000-5,000/hour in popular areas)
- Metro/taxi cheaper and easier
- Navigation confusing

**Maybe, if:**
- You have kids
- You live in suburbs
- You travel outside Seoul frequently
- Your company provides parking

### If You Must Drive

**License**
- International Driving Permit (IDP) + home license: Valid 1 year
- Korean license: Required for residents after 1 year

**Getting Korean License**
1. IDP holders: Simple written test
2. No IDP: Full process (written + practical)
3. Some countries: License exchange agreements

**Costs**
| Item | Monthly |
|------|---------|
| Car payment/lease | ₩300,000-700,000 |
| Insurance | ₩100,000-200,000 |
| Parking (monthly) | ₩100,000-300,000 |
| Gas | ₩150,000-300,000 |
| Tolls (if commuting) | ₩50,000-150,000 |

### Parking

**Types**
- **Building parking**: Usually first 30 min free
- **Public lots**: ₩2,000-5,000/hour
- **Street parking**: Blue lines, metered
- **Residential**: Monthly contracts ₩100,000-300,000

**Apps**
- **Kakao Navi**: Navigation
- **T-map**: Alternative navigation
- **Parking apps**: 파킹박, 모두의주차장

---

## Getting to/from Airports

### Incheon Airport (ICN)

| Method | Time | Cost | Notes |
|--------|------|------|-------|
| **AREX Express** | 43 min | ₩9,500 | To Seoul Station, no stops |
| **AREX All-stop** | 66 min | ₩4,750 | To Seoul Station |
| **Airport Bus** | 60-90 min | ₩15,000-17,000 | Direct to hotels/areas |
| **Taxi** | 60-90 min | ₩65,000-85,000 | Door to door |
| **KTX** | 1h 50m | ₩35,000 | To Busan directly from airport |

**Recommendation**: AREX to Seoul Station, then metro/taxi

### Gimpo Airport (GMP)

| Method | Time | Cost | Notes |
|--------|------|------|-------|
| **Metro Line 5/9** | 30-45 min | ₩1,400-2,400 | Direct to central Seoul |
| **AREX** | 20 min | ₩1,400 | To Seoul Station |
| **Taxi** | 30-50 min | ₩25,000-35,000 | Door to door |

**Recommendation**: Metro (much more convenient than ICN)

### visas.md

# Seoul Visa Guide

## Visa-Free Entry (K-ETA)

### K-ETA Countries
Most Western countries can enter visa-free with K-ETA:
- **Duration**: Up to 90 days
- **Purpose**: Tourism, business meetings
- **Cost**: ₩10,000 (~$7)
- **Processing**: 24-72 hours (apply before travel)

**K-ETA Required Countries** (partial list):
USA, UK, Canada, Australia, EU countries, Japan

**Apply**: k-eta.go.kr

### Visa-Free (No K-ETA Needed)
Some countries have bilateral agreements requiring no K-ETA.

---

## Work Visas

### E-7 (Skilled Worker)

**The standard work visa for professionals**

**Requirements**
- Bachelor's degree (or equivalent experience)
- Job offer from Korean company
- Employer sponsorship
- Salary meeting minimum thresholds

**Documents**
- Passport
- Degree certificate + apostille
- Employment contract
- Company registration documents
- Career certificates

**Duration**: 1-3 years, renewable
**Processing**: 2-4 weeks

### E-7-1 (IT Points-Based)

**Easier path for tech workers**

**Points System** (need 60/120)

| Category | Points |
|----------|--------|
| Age (25-35) | 15-20 |
| Master's degree | 15-20 |
| Bachelor's | 10-15 |
| Korean ability (TOPIK) | 5-20 |
| Years of experience | 5-25 |
| Salary level | 5-20 |
| Special achievements | Varies |

**Benefits**
- Faster processing
- More flexibility
- Can apply directly

### E-7-4 (Points System for Non-Professional)

For skilled workers without degrees — construction, manufacturing, etc.

---

## Other Visa Types

### D-2 (Student)

**For**: Full-time university/language students
- Can work part-time (20 hrs/week during semester)
- Must maintain enrollment
- Popular pathway to work visa

### D-4 (Language Training)

**For**: Korean language program students
- 6 months - 2 years
- Limited work rights
- Good for learning Korean before job hunting

### D-10 (Job Seeking)

**For**: Recent graduates or career changers

**Eligibility**
- D-2 holders graduating from Korean university
- Former E-7 holders
- Foreign degree + 1 year experience

**Duration**: Up to 2 years
**Work**: Part-time allowed (max 20 hrs/week)

### D-8 (Corporate Investment)

**For**: Starting a business

**Requirements**
- Minimum investment: ₩100M (~$74K)
- Can be less with TIPS or other programs
- Business plan required

### F-2-7 (Points Residency)

**For**: Long-term residence without employer sponsorship

**Points System** (need 80/120)

| Category | Points |
|----------|--------|
| Age | 0-25 |
| Education | 0-25 |
| Korean ability (TOPIK) | 0-25 |
| Income | 0-25 |
| Time in Korea | 0-20 |

**Benefits**
- No employer sponsorship needed
- Can change jobs freely
- Path to F-5

### F-5 (Permanent Residence)

**For**: Long-term commitment to Korea

**Pathways**
- 5+ years on F-2 with income requirements
- Investment immigration (₩500M+)
- Special contribution to Korea
- Marriage to Korean citizen (certain conditions)

### F-6 (Marriage)

**For**: Spouses of Korean citizens
- Work rights included
- Path to F-5 after 2 years
- Divorce can affect status (varies by situation)

---

## Golden Visa / Investment

### Investment Immigration

**Option 1**: ₩500M+ in designated funds
- 5-year investment
- F-2 visa → F-5 after 5 years
- Family included

**Option 2**: Real estate investment (limited)
- Previously available, currently restricted
- Check current policies

---

## Alien Registration Card (ARC)

### What It Is
Your Korean ID card — essential for daily life

### Getting Your ARC

**Timeline**: Apply within 90 days of arrival
**Where**: Local immigration office
**Processing**: 2-3 weeks

**Required For**
- Opening bank account
- Phone contract
- Apartment rental
- Many online services

### ARC Details
- 13-digit number (residence number)
- Valid until visa expires
- Must carry at all times (legally)
- Update address within 14 days of moving

---

## Visa Renewal & Change

### Renewal Process

**When**: 2-4 months before expiration
**Where**: Hi Korea (hikorea.go.kr) or immigration office
**Documents**: Updated employment, passport, ARC

**Processing Time**: 2-4 weeks

### Changing Status

**Common Changes**
- D-2 (student) → D-10 (job seeking) → E-7 (work)
- E-7 → F-2-7 (points residency)
- Any → F-6 (marriage)

**Process**
1. Apply for status change at immigration
2. Submit required documents
3. Interview (sometimes)
4. Receive new visa/ARC

---

## Practical Tips

### Immigration Offices

**Seoul Immigration Office**
- Location: Omokgyo Station (Line 5)
- Hours: 9 AM - 6 PM (Mon-Fri)
- Very busy — go early or book online

**Regional Offices**
- Incheon, Suwon, Sejong, etc.
- Often less crowded

### Online Services (Hi Korea)

**hikorea.go.kr**
- Book appointments
- Check application status
- Submit some applications online
- Renew ARC

### Tips

**Do**
- Apply early (2+ months before expiration)
- Keep all documents organized
- Notify of address changes
- Carry ARC always

**Don't**
- Overstay (serious consequences)
- Work outside visa permissions
- Let passport expire with valid visa
- Ignore immigration notices

### Exit Requirements

**Before Leaving Korea Permanently**
- Tax clearance certificate (for work visa holders)
- Close bank accounts
- Cancel phone contract
- Return ARC (or it expires automatically)

---

## Digital Nomad / Remote Work

### Current Status (2026)

**No official digital nomad visa yet**, but:

**Options**
1. **Tourist entry** — 90 days max, technically can't work
2. **D-10 visa** — If you qualify, allows part-time work
3. **F-2 visa** — If you have points, freelance possible
4. **Business visa discussions** — In progress

**Reality**
- Many remote workers use tourist visa
- Technically gray area
- Tax implications unclear
- No enforcement history for remote workers

**Future**
- Digital nomad visa under discussion
- May launch similar to other Asian countries

### visitor-attractions.md

# Seoul Attractions — Must-See vs Skip

## Must-See (Absolutely Worth It)

### Gyeongbokgung Palace (경복궁)
- **Why**: Largest and most iconic of the Five Grand Palaces
- **Time**: 2-3 hours minimum
- **Pro tip**: Wear hanbok (free rental nearby) for free entry and photos
- **Best time**: Opening ceremony at 10 AM, guard changing at 10 AM and 2 PM
- **Skip**: Weekends — extremely crowded

### Bukchon Hanok Village (북촌한옥마을)
- **Why**: 600-year-old traditional houses, still inhabited
- **Time**: 2-3 hours wandering
- **Pro tip**: Go early morning (before 9 AM) for empty streets and photos
- **Caution**: Be quiet — residents live here. Signs ask for silence.

### Namsan Tower / N Seoul Tower (남산타워)
- **Why**: Best 360° view of Seoul
- **Time**: 1-2 hours
- **Pro tip**: Take cable car up, walk down through the forest
- **Best time**: Sunset — watch city lights come on

### Hongdae (홍대)
- **Why**: Youth culture, street performers, nightlife, indie music
- **Time**: Evening onwards (after 6 PM)
- **Pro tip**: Friday/Saturday nights have the best street performances
- **Skip**: Daytime — just another shopping area

### Myeongdong (명동)
- **Why**: K-beauty shopping mecca, street food
- **Time**: 3-4 hours
- **Pro tip**: Go for shopping AND street food. Sample everything.
- **Skip**: If you don't care about skincare/cosmetics

### Changdeokgung Palace + Secret Garden (창덕궁)
- **Why**: Most beautiful palace, UNESCO World Heritage
- **Time**: 2-3 hours (Secret Garden requires guided tour)
- **Pro tip**: Book Secret Garden tour in advance (limited spots)

### Gwangjang Market (광장시장)
- **Why**: Oldest traditional market, best bindaetteok, mayak kimbap
- **Time**: 1-2 hours
- **Pro tip**: Go hungry. Eat at the stalls, not restaurants.
- **Best time**: Lunch or early dinner

### Lotte World Tower Observatory (롯데월드타워)
- **Why**: Tallest building in Korea, glass floor at 500m
- **Time**: 1-2 hours
- **Pro tip**: Book sunset time slot, includes night views
- **Skip**: If you've been to Namsan Tower and budget is tight

### DMZ (Demilitarized Zone)
- **Why**: Unique historical site, glimpse into North Korea
- **Time**: Full day tour required
- **Pro tip**: Book USO or Koridoor tours (best access)
- **Note**: Bring passport. Dress code enforced.

## Worth It If Time Allows

### Insadong (인사동)
- Traditional arts, antiques, tea houses
- Good for: Souvenirs, galleries, traditional tea
- Time: 2-3 hours

### Itaewon
- International food, diverse nightlife, LGBTQ+-friendly area
- Good for: Western food cravings, diverse crowd
- Time: Evening onwards

### War Memorial of Korea
- Extensive Korean War history, free entry
- Good for: History buffs, families
- Time: 2-4 hours

### COEX Mall + Starfield Library
- Massive underground mall, Instagram-famous library
- Good for: Rainy days, shopping, photo ops
- Time: 2-3 hours

### Jamsil (Lotte World)
- Indoor/outdoor theme park
- Good for: Families, K-drama fans (filming location)
- Time: Full day

### Noryangjin Fish Market
- Wholesale fish market, pick and eat
- Good for: Seafood lovers, authentic experience
- Time: 2-3 hours (go for lunch)

## Tourist Traps — Skip Unless Specific Interest

### Gangnam Style Statue
- **Reality**: Underwhelming photo op in a random plaza
- **Alternative**: Just walk around Gangnam for the vibe

### Line Friends Store (multiple locations)
- **Reality**: Overpriced character merchandise
- **Alternative**: Photos outside are free

### Trick Eye Museum
- **Reality**: Generic 3D illusion museum, nothing Korean-specific
- **Alternative**: Leeum Museum for actual art

### Generic "Traditional Village" performances
- **Reality**: Touristy, staged performances
- **Alternative**: Free street performances in Hongdae

### Lotte World (for solo adults)
- **Reality**: Long lines, better theme parks elsewhere
- **When to go**: With kids, or big K-drama/K-pop fan

## Seasonal Must-Sees

### Spring (April-May)
- **Yeouido Cherry Blossom Festival** — Pink tunnels of cherry blossoms
- **Changgyeonggung Night Opening** — Palace lit up at night

### Summer (June-August)
- **Han River Parks** — Evening picnics, chicken and beer
- **Boryeong Mud Festival** — Day trip to beach festival

### Fall (September-November)
- **Namsan Tower** — Fall foliage views
- **Nami Island** — Peak autumn colors, famous from K-dramas

### Winter (December-February)
- **Myeongdong Christmas lights** — Festive shopping
- **Ice skating at COEX** — Indoor rink
- **Ski resorts** — Day trips to Yongpyong, Phoenix Park

### visitor-itineraries.md

# Seoul Itineraries

## 1-Day Itinerary (Highlights Sprint)

### Morning (9 AM - 12 PM)
**Gyeongbokgung Palace Area**
1. Arrive at Gyeongbokgung (Line 3, Gyeongbokgung Station Exit 5)
2. Rent hanbok nearby (₩15,000-25,000) for free palace entry
3. Watch guard changing ceremony (10 AM)
4. Walk to Bukchon Hanok Village (15 min walk)
5. Wander traditional alleyways, photos

### Lunch (12 PM - 1:30 PM)
**Insadong**
- Walk south to Insadong (10 min)
- Try: Traditional Korean lunch (bibimbap, samgyetang)
- Browse: Tea houses, craft shops

### Afternoon (1:30 PM - 5 PM)
**Namsan Tower**
- Take taxi or bus to Namsan cable car station
- Cable car up (₩11,000 round trip)
- Explore observation deck
- Walk down through the park (40 min) or cable car

### Evening (5 PM - 10 PM)
**Myeongdong → Hongdae**
1. Myeongdong for street food dinner (tteokbokki, hotteok)
2. K-beauty shopping if interested
3. Metro to Hongdae (Line 2, 20 min)
4. Night scene: bars, clubs, street performers

---

## 3-Day Itinerary (Essential Seoul)

### Day 1: Traditional Seoul

**Morning**
- Gyeongbokgung Palace + Bukchon (see 1-day)
- National Folk Museum (inside palace grounds, free)

**Lunch**
- Tosokchon Samgyetang near palace (famous ginseng chicken soup)

**Afternoon**
- Walk through Samcheong-dong (cafes, galleries)
- Changdeokgung Palace + Secret Garden (book tour in advance)

**Evening**
- Gwangjang Market for dinner (bindaetteok, mayak kimbap, soju)
- Cheonggyecheon Stream night walk

### Day 2: Modern Seoul

**Morning**
- COEX Mall + Starfield Library (opens 10:30 AM)
- Gangnam neighborhood walk

**Lunch**
- Korean BBQ in Gangnam (any 고기집)

**Afternoon**
- Lotte World Tower observation deck (book sunset slot)
- Seokchon Lake walk (next to tower)

**Evening**
- Jamsil for dinner options
- Banpo Bridge Rainbow Fountain (April-October, 7:30 PM shows)
- Or: Itaewon for international food + bars

### Day 3: Hip Seoul + Day Trip Option

**Option A: Full DMZ Day**
- Book full-day DMZ tour (USO or Koridoor)
- Returns around 4-5 PM
- Evening: Hongdae for farewell dinner + nightlife

**Option B: Art + Culture**

**Morning**
- Leeum Museum (Samsung art museum)
- Hannam-dong boutiques and cafes

**Lunch**
- Itaewon for international cuisine

**Afternoon**
- War Memorial of Korea (free, 2-3 hours)
- Yongsan Electronics Market (if interested)

**Evening**
- Hongdae street performances (start 6-7 PM)
- Dinner: Korean fried chicken + beer
- Nightlife: clubs, karaoke (노래방)

---

## 7-Day Itinerary (Complete Experience)

### Days 1-3
Follow 3-day itinerary above

### Day 4: Markets + Local Life

**Morning**
- Noryangjin Fish Market
- Pick your fish, have it prepared upstairs
- Sashimi breakfast/brunch

**Afternoon**
- Express Bus Terminal Underground Shopping
- Banpo Hangang Park (rent bikes, picnic)

**Evening**
- Apgujeong Rodeo Street (upscale shopping, people watching)
- Dinner in Garosu-gil (trendy restaurants)

### Day 5: Day Trip — Nami Island + Petite France

**Full Day**
- Book tour or DIY via ITX train to Gapyeong
- Nami Island: famous from K-dramas, beautiful nature
- Petite France: quirky French village (optional)
- Garden of Morning Calm (optional, beautiful gardens)
- Return to Seoul evening

### Day 6: Off the Beaten Path

**Morning**
- Ikseon-dong Hanok Village (hipster traditional area)
- Trendy cafes in renovated hanok houses
- Vintage shopping

**Lunch**
- Jongno 3-ga pojangmacha alley (tent bars)

**Afternoon**
- Dongdaemun Design Plaza (DDP) — Zaha Hadid architecture
- Dongdaemun Market (fabric, fashion wholesale)

**Evening**
- Naksan Park sunset views
- Daehak-ro theater district (if interested in performances)

### Day 7: Your Choice + Departure

**Options based on interests:**

**K-Pop fans**
- HYBE Insight (BTS museum)
- SM Entertainment building in Apgujeong
- K-Star Road in Gangnam

**Foodies**
- Cooking class (Korean BBQ or temple food)
- Food tour of specific neighborhood

**Nature**
- Bukhansan National Park hike (half day)
- Seonyudo Park (island park, Instagrammable)

**Shopping**
- Dongdaemun night shopping (opens 10 PM, goes until 5 AM)
- Final souvenir run in Myeongdong

---

## Practical Notes

### Getting Around
- Buy T-money card at any convenience store (₩4,000 card + load money)
- Download Naver Maps or KakaoMap (Google Maps doesn't work well in Korea)
- Metro runs 5:30 AM - midnight

### Booking Required
- DMZ tours: Book 3-5 days ahead
- Changdeokgung Secret Garden: Book same day online, limited spots
- Popular restaurants: Reserve via Naver/Kakao or call

### Money Tips
- Most places take cards, but keep ₩50,000-100,000 cash
- ATMs: Look for "Global ATM" signs (7-Eleven, CU)
- No tipping anywhere

### Weather Adjustments
- Summer: Indoor activities midday, outdoor morning/evening
- Winter: Layer up, activities still accessible
- Monsoon (July): Have indoor backup plans

### visitor-lodging.md

# Seoul Lodging Guide

## Best Areas to Stay

### Myeongdong (명동)
**Best for**: First-time visitors, shopping lovers, central location

| Pros | Cons |
|------|------|
| Walking distance to palaces | Tourist prices |
| Best K-beauty shopping | Crowded, noisy |
| Excellent metro connections | Generic hotel area |
| Street food paradise | Limited local vibe |

**Budget**: ₩60,000-100,000/night (guesthouses)
**Mid-range**: ₩150,000-250,000/night (business hotels)
**Luxury**: ₩300,000-500,000/night (Lotte, Shilla)

**Recommended**:
- *Budget*: Myeongdong Guesthouse, K-POP Hotel
- *Mid-range*: Nine Tree Premier Myeongdong, L7 Myeongdong
- *Luxury*: Lotte Hotel Seoul, The Plaza

---

### Hongdae (홍대)
**Best for**: Young travelers, nightlife, indie culture, budget-conscious

| Pros | Cons |
|------|------|
| Best nightlife area | Loud at night |
| Youth culture, street art | Far from traditional sites |
| Budget-friendly options | Weekend crowds intense |
| Great food scene | Party reputation |

**Budget**: ₩30,000-50,000/night (hostels)
**Mid-range**: ₩80,000-150,000/night (boutique hotels)
**Luxury**: ₩200,000-300,000/night (design hotels)

**Recommended**:
- *Budget*: Zzzip Guesthouse, Hongdae Family Housetel
- *Mid-range*: Ryse Autograph Collection, L7 Hongdae
- *Luxury*: Ryse Autograph Collection (top tier for area)

---

### Gangnam (강남)
**Best for**: Business travelers, modern Seoul, K-pop fans

| Pros | Cons |
|------|------|
| Business hotels | Far from historic sites |
| Modern, clean area | Less "tourist" attractions |
| Great restaurants | More expensive |
| Near COEX, Lotte Tower | Requires more metro time |

**Budget**: ₩70,000-100,000/night
**Mid-range**: ₩150,000-250,000/night
**Luxury**: ₩300,000-600,000/night

**Recommended**:
- *Mid-range*: Glad Live Gangnam, Novotel Ambassador
- *Luxury*: Park Hyatt Seoul, InterContinental COEX

---

### Itaewon (이태원)
**Best for**: International food lovers, LGBTQ+ travelers, diverse scene

| Pros | Cons |
|------|------|
| International atmosphere | Bar noise (Hamilton area) |
| Best Western food | Gentrifying rapidly |
| LGBTQ+-friendly | Steep hills |
| Near War Memorial | Tourist-focused dining |

**Budget**: ₩50,000-80,000/night
**Mid-range**: ₩120,000-200,000/night
**Luxury**: ₩350,000-700,000/night (Grand Hyatt)

**Recommended**:
- *Budget*: Itaewon G Guesthouse
- *Mid-range*: Hamilton Hotel, Ibis Styles
- *Luxury*: Grand Hyatt Seoul (hilltop views)

---

### Jongno/Insadong (종로/인사동)
**Best for**: Traditional Seoul, temple stays, cultural immersion

| Pros | Cons |
|------|------|
| Near all major palaces | Older hotel stock |
| Traditional atmosphere | Fewer modern amenities |
| Temple stay options | Quiet at night |
| Authentic hanok stays | Can feel dated |

**Budget**: ₩40,000-70,000/night (guesthouses)
**Mid-range**: ₩100,000-180,000/night (hanok stays)
**Luxury**: ₩250,000-400,000/night

**Recommended**:
- *Budget*: Sophia Guesthouse
- *Mid-range*: Hotel Gaon Jongno, Bukchon Hanok stays
- *Luxury*: Four Seasons Seoul

---

## Accommodation Types

### Hotels
- **5-star chains**: Park Hyatt, Four Seasons, Shilla, Lotte
- **Business hotels**: Novotel, Ibis, L7 series
- **Korean chains**: Best Western, Glad, Nine Tree

### Hanok Stays (한옥)
Traditional Korean houses converted to guesthouses
- **Experience**: Sleeping on floor (ondol heating), paper doors
- **Best areas**: Bukchon, Jongno, Insadong
- **Price**: ₩80,000-200,000/night
- **Book on**: Airbnb, Booking.com, or direct

### Goshiwon (고시원)
Small study rooms, originally for exam students
- **Reality**: Tiny rooms (2-3 pyeong), shared bathrooms
- **Price**: ₩300,000-500,000/month, ₩20,000-30,000/day
- **Good for**: Ultra-budget long stays
- **Note**: Claustrophobic, not for everyone

### Hostels
- Concentrated in Hongdae, Myeongdong
- Dorm beds: ₩15,000-30,000/night
- Private rooms: ₩40,000-70,000/night

### Airbnb/Officetel
- Common in all areas
- Studio apartments with kitchen
- ₩50,000-150,000/night depending on area
- **Note**: Some buildings don't allow short-term rentals

---

## Booking Tips

### Where to Book
1. **Booking.com** — Best for hotels, free cancellation
2. **Agoda** — Good prices for Asia
3. **Airbnb** — Apartments and hanok stays
4. **Yanolja/Yeogi** — Korean apps (Korean language, but cheaper)

### Price Patterns
- **Peak seasons**: Cherry blossom (April), fall foliage (October), holidays
- **Cheap periods**: Winter (Jan-Feb), monsoon (July)
- **Weekends**: 20-50% more expensive than weekdays

### Red Flags
- "Love motels" (모텔) are hourly hotels — fine for sleeping but often themed/garish
- Check reviews for noise (especially Hongdae, Itaewon)
- Verify Airbnb hosts are responsive (language barrier)

---

## Airport Connections

### Incheon Airport (ICN) — Main International
- **AREX Express**: 43 min to Seoul Station (₩9,500)
- **AREX All-stop**: 66 min to Seoul Station (₩4,750)
- **Airport bus**: Direct to major hotels/areas (₩15,000-17,000)
- **Taxi**: ₩65,000-80,000 to Seoul center (60-90 min)

### Gimpo Airport (GMP) — Domestic + Some International
- **Metro Line 5/9**: Direct to central Seoul (30-45 min)
- **AREX**: Connection to Seoul Station
- **Taxi**: ₩25,000-35,000 to Seoul center

### Recommended
- **Budget**: AREX All-stop + metro transfer
- **Convenience**: Airport bus to hotel area
- **Groups/Late night**: Taxi (split cost)
- **Pro tip**: Buy T-money at airport convenience store

### visitor-tips.md

# Seoul Visitor Tips

## Essential Apps

### Must-Have
| App | Purpose |
|-----|---------|
| **Naver Map** | Navigation — Google Maps doesn't work well in Korea |
| **KakaoMap** | Alternative navigation + bus tracking |
| **KakaoTalk** | Messaging — everyone uses it, some businesses only respond here |
| **Papago** | Translation — better than Google for Korean |
| **T-money** | Transport card balance, recharge locations |

### Useful
| App | Purpose |
|-----|---------|
| **Kakao T** | Taxi/ride-hailing |
| **Coupang** | E-commerce (Korea's Amazon) |
| **배달의민족 (Baedal)** | Food delivery |
| **MangoPlate** | Restaurant reviews (Korea's Yelp) |
| **Naver Booking** | Restaurant reservations |

---

## Money Matters

### Cash vs Card
- **Cards accepted**: Most places, but Visa/Mastercard can fail at small shops
- **Keep cash**: ₩50,000-100,000 for markets, small restaurants, street food
- **ATMs**: 7-Eleven and CU "Global ATM" machines work with foreign cards
- **Currency exchange**: Best rates at Myeongdong exchange booths

### No Tipping
- **Restaurants**: No tip expected. Service charge included.
- **Taxis**: Round up at most, not required
- **Hotels**: Only bellhops at luxury hotels might expect tips
- **Bars**: No tipping. Really.

### Prices to Expect
| Item | Price |
|------|-------|
| Street food snack | ₩3,000-5,000 |
| Convenience store meal | ₩3,000-6,000 |
| Local restaurant meal | ₩8,000-15,000 |
| Korean BBQ (per person) | ₩15,000-25,000 |
| Coffee (café) | ₩4,500-7,000 |
| Soju bottle | ₩4,000-5,000 |
| Metro single ride | ₩1,400 |
| Taxi base fare | ₩4,800 |

---

## Cultural Tips

### Dining Etiquette
- **Wait for eldest**: Don't start eating before the oldest person
- **Pour for others**: Fill others' glasses, not your own
- **Both hands**: Receive items (especially from elders) with both hands
- **Chopsticks**: Don't stick them upright in rice (funeral symbolism)
- **Finishing food**: Empty plate is complimentary; leaving food is okay too

### General Behavior
- **Bowing**: Slight bow when greeting, especially elders or in formal settings
- **Shoes off**: Remove shoes in homes, some traditional restaurants, temples
- **Volume**: Koreans can be loud in restaurants/bars, but quiet on public transit
- **Queuing**: Lines are respected. Don't cut.
- **Eye contact**: Less direct than Western cultures when speaking with elders

### What NOT to Do
- Don't write names in red ink (associated with death)
- Don't blow your nose at the table
- Don't tip (it's awkward)
- Don't be overly affectionate in public
- Don't disrespect national symbols or mention the Japan-Korea tensions carelessly

---

## Practical Survival

### WiFi & Connectivity
- **Free WiFi**: Cafés, restaurants, metro stations, public areas
- **Pocket WiFi**: Rent at Incheon Airport (₩5,000-10,000/day)
- **SIM cards**: Available at airport (KT, SK, LG U+) — ₩30,000+ for tourist SIMs
- **Tip**: Most Airbnbs include pocket WiFi

### Bathrooms
- **Public restrooms**: Clean, free, often with bidets
- **Toilet paper**: Sometimes located OUTSIDE the stall (check first)
- **Trash cans**: Used toilet paper goes in trash can (older buildings) or toilet (newer)
- **Subway stations**: Always have restrooms

### Weather Prep
| Season | Pack |
|--------|------|
| Spring | Layers, allergy meds (yellow dust), light jacket |
| Summer | Umbrella (monsoon), light clothes, portable fan |
| Fall | Light jacket, comfortable walking shoes |
| Winter | Heavy coat, thermal layers, hand warmers |

### Safety
- **Overall**: Extremely safe, even at night
- **Crime**: Very low violent crime. Petty theft rare.
- **Solo female travelers**: Generally very safe
- **LGBTQ+**: Legal but conservative. Itaewon is most open area.
- **Emergency**: 112 (police), 119 (fire/ambulance)

---

## Day Trips from Seoul

### Nami Island + Petite France
- **Distance**: 1.5 hours by train
- **Best for**: Nature, K-drama fans (Winter Sonata filmed here)
- **How**: ITX train to Gapyeong, then ferry/zipline to island
- **Time**: Full day

### DMZ Tour
- **Distance**: 1 hour north
- **Best for**: History, unique experience
- **How**: Must book tour (USO, Koridoor recommended)
- **Time**: Half day or full day
- **Note**: Bring passport, dress code enforced

### Suwon Hwaseong Fortress
- **Distance**: 1 hour by metro
- **Best for**: UNESCO site, Korean history
- **How**: Line 1 to Suwon Station
- **Time**: Half day

### Incheon Chinatown + Songdo
- **Distance**: 1 hour by metro
- **Best for**: Chinese-Korean food (jjajangmyeon), modern architecture
- **How**: Line 1 to Incheon Station
- **Time**: Half day

### Korean Folk Village (Yongin)
- **Distance**: 1 hour by bus
- **Best for**: Traditional Korea, families
- **How**: Shuttle bus from Suwon
- **Time**: Half day to full day

### Bukhansan National Park
- **Distance**: 40 min by metro
- **Best for**: Hiking, views of Seoul
- **How**: Line 3 to Gupabal, then bus
- **Time**: Half day to full day (multiple trail difficulties)

---

## Common Scams & Annoyances

### Rare but Possible
- **Tea ceremony scam**: "Students" invite you to traditional tea, charge ₩100,000+
- **Club overcharging**: Check prices before ordering in clubs
- **Taxi long routes**: Use Kakao T or insist on meter

### More Common Annoyances
- **Aggressive skincare shop staff** (Myeongdong) — just say "괜찮아요" (I'm okay)
- **Persistent street promoters** — ignore or polite decline
- **Fake "monks"** asking for donations — not real monks

### Generally Safe
Seoul is extremely safe. Most tourists encounter zero problems. Just use common sense.

---

## Packing Checklist

### Must-Have
- [ ] Passport (and copy stored separately)
- [ ] Power adapter (Type C/F, 220V)
- [ ] Comfortable walking shoes
- [ ] T-money card (buy at airport)
- [ ] Portable charger
- [ ] Small daypack

### Seasonal
- [ ] Umbrella (essential May-August)
- [ ] Sunscreen (summer)
- [ ] Hand warmers (winter)
- [ ] Face mask (yellow dust season, crowded areas)

### Helpful
- [ ] Offline Naver Map downloads
- [ ] Korean phrase card / translation app
- [ ] Motion sickness pills (windy mountain roads)
- [ ] Earplugs (if staying in Hongdae)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "seoul",
  "displayName": "Seoul",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771841076704,
    "commit": "https://github.com/openclaw/skills/commit/7598be522392f9995da8a4e2925c579ac09a1bd4"
  },
  "history": []
}
```

