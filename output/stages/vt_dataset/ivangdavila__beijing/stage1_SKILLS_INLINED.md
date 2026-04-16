---
name: Beijing
slug: beijing
version: 1.0.0
homepage: https://clawic.com/skills/beijing
description: Navigate Beijing as visitor, resident, tech worker, student, or entrepreneur with neighborhoods, transport, costs, visas, and local insights.
metadata: {"clawdbot":{"emoji":"🏯","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User asks about Beijing for any purpose: visiting, moving, working, studying, or starting a business. Agent provides practical guidance with current data.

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
| Chaoyang, CBD, Sanlitun | `neighborhoods-downtown.md` |
| Haidian, Zhongguancun | `neighborhoods-tech.md` |
| Dongcheng, Xicheng (Historic) | `neighborhoods-historic.md` |
| Shunyi, Changping, Tongzhou | `neighborhoods-suburban.md` |
| Choosing guide | `neighborhoods-choosing.md` |
| **Food** | |
| Overview & dining scene | `food-overview.md` |
| Beijing & Northern Chinese | `food-local.md` |
| International & fine dining | `food-international.md` |
| Best areas for dining | `food-areas.md` |
| Dietary, alcohol, practicalities | `food-practical.md` |
| **Practical** | |
| Moving & settling | `resident.md` |
| Transport (subway, DiDi, bikes) | `transport.md` |
| Cost of living | `cost.md` |
| Safety & laws | `safety.md` |
| Weather & AQI tips | `climate.md` |
| Local services (banking, SIM) | `local.md` |
| **Career** | |
| Tech industry & salaries | `tech.md` |
| Business setup & WFOE | `business.md` |
| Visas (Z, X, M, residence permit) | `visas.md` |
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

### 2. The Great Firewall Reality
China operates the world's most sophisticated internet censorship system:
- **Blocked:** Google, YouTube, Facebook, Instagram, Twitter, WhatsApp, most Western news
- **Essential:** VPN before arrival (cannot download inside China)
- **Super Apps:** WeChat (微信) is EVERYTHING — messaging, payments, food, transport, social
- **Alternative Apps:** Baidu (search), Amap/Gaode (maps), Alipay (payments), Taobao (shopping)
See `local.md` for comprehensive app ecosystem.

### 3. Language Barrier
Beijing is NOT English-friendly like Singapore or Hong Kong:
- **Mandarin essential:** 90%+ of daily interactions require Chinese
- **Even expat-heavy areas:** Limited English compared to Shanghai
- **Apps help:** Translation apps, DiDi has English mode, some menus have pictures
- **Pinyin:** Learn basic tones and phrases — it matters
See `culture.md` for language survival guide.

### 4. Weather Reality
Beijing has extreme continental climate:
- **Winter (Nov-Mar):** -10°C to 5°C, bone-dry, occasional snow
- **Summer (Jun-Aug):** 30-40°C+ with high humidity
- **Spring (Mar-May):** Sandstorms possible, pleasant otherwise
- **Autumn (Sep-Nov):** Best season, crisp and clear
- **AQI:** Air quality varies dramatically — check daily, mask recommended
See `climate.md` for monthly breakdown and AQI survival strategies.

### 5. Current Data (Feb 2026)

| Item | Range |
|------|-------|
| 1BR rent (CBD/Chaoyang) | ¥8,000-15,000/month (~$1,100-2,100) |
| 1BR rent (Haidian) | ¥6,000-12,000/month (~$830-1,650) |
| Senior SWE salary (local) | ¥40,000-80,000/month (~$5,500-11,000) |
| Senior SWE salary (foreign) | ¥60,000-120,000/month (~$8,300-16,500) |
| Subway single ride | ¥3-10 (distance-based) |
| Hotpot dinner (mid-range) | ¥100-200/person |
| International school fees | ¥150,000-350,000/year |

### 6. Registration & Compliance
All foreigners must register with police within 24 hours of arrival:
- **Hotels:** Register automatically
- **Private residence:** YOU must register at local PSB (Public Security Bureau)
- **Penalty:** Fines, visa issues, potential deportation
- **Every move:** Re-register if you change address
See `visas.md` and `safety.md` for compliance details.

### 7. Transit Excellence
Beijing has world-class public transport (but traffic is horrific):
- **Subway:** 27 lines, 800+ km — largest network globally
- **Buses:** Extensive but complex for non-Chinese speakers
- **DiDi:** Chinese Uber equivalent — essential for non-subway trips
- **Bikes:** Dockless bikes everywhere (Meituan, Hello, Didi)
- **Driving:** Restricted by license plate lottery, not recommended
Most expats use subway + DiDi. See `transport.md` and `driving.md`.

### 8. Neighborhood Matching

| Profile | Best Areas |
|---------|------------|
| Young professionals | Sanlitun, CBD, Guomao |
| Families (expat) | Shunyi, Chaoyang Park area |
| Tech workers | Zhongguancun, Wudaokou, Haidian |
| Students | Wudaokou, Haidian university area |
| Budget-conscious | Tongzhou, outer Chaoyang |
| History/culture lovers | Dongcheng, Xicheng (hutongs) |
| Luxury seekers | Sanlitun, CBD penthouses, Shunyi villas |

## Hukou & Work Permit Context

Beijing has unique residency restrictions:
- **Hukou (户口):** Chinese household registration system
- **Beijing hukou:** Extremely hard to get even for Chinese citizens
- **Impact:** Access to schools, healthcare, property purchase differs by hukou status
- **Foreigners:** Not affected by hukou directly, but work permits are tier-based
- **Work Permit Tiers:** A (top talent), B (professional), C (temporary/intern)

See `visas.md` for work permit details and `education.md` for school implications.

## Beijing-Specific Traps

- **No VPN = no Western internet** — Must install BEFORE entering China. Cannot download inside.
- **WeChat dependency** — Without WeChat Pay, daily life is extremely difficult. Link bank card ASAP.
- **24-hour registration** — Forgetting to register at PSB is a serious offense. Hotels do it automatically.
- **License plate lottery** — Cannot just buy a car and drive. Beijing plates require years of waiting.
- **AQI underestimation** — Heavy pollution days (200+ AQI) happen. Have N95 masks and air purifier.
- **Cash almost useless** — China is nearly 100% mobile payment. Carry ¥500 max as backup.
- **Taxis without DiDi** — Flagging taxis is hard; most drivers use DiDi exclusively.
- **Saturday/Sunday schools** — Kids often have weekend classes (tutoring culture).
- **Noise levels** — Beijing is LOUD. Traffic, construction, people — expect it.
- **Spitting and smoking** — Common in public, including restaurants. Improving but still present.

## Legal Awareness

Key laws visitors/residents must know:
- **VPN:** Legal gray area. Personal use tolerated, selling/promoting is illegal.
- **Registration:** 24-hour PSB registration MANDATORY for all foreigners.
- **Work permit:** Working without proper Z visa + work permit = deportation + ban.
- **Drugs:** Zero tolerance. Death penalty possible for trafficking. Any amount is serious.
- **Photography:** No photos of military, police, government buildings.
- **Political speech:** Criticizing government/Party is risky. Avoid completely.
- **Social media posts:** WeChat is monitored. Be careful what you share.
- **LGBTQ+:** Not illegal, but no legal recognition. Discretion advised.

See `safety.md` for comprehensive legal guidance.

## Related Skills

Install with `clawhub install <slug>` if user confirms:

*No related skills published yet.*

## Feedback

- If useful: `clawhub star beijing`
- Stay updated: `clawhub sync`
- [Report issues](https://clawhub.com/openclaw/beijing/issues)

## [Additional Markdown]

### business.md

# Beijing Business Setup Guide

> Comprehensive guide to starting and running a business in Beijing: structures, requirements, and practicalities.

## Overview

Beijing offers enormous market potential but significant bureaucratic complexity. Business setup requires patience, local partners (for some structures), and understanding of Chinese regulatory environment.

---

## 🏢 Business Structure Options

### Structure Comparison

| Structure | Foreign Ownership | Complexity | Best For |
|-----------|------------------|------------|----------|
| **WFOE** | 100% | High | Most foreign businesses |
| **Rep Office** | N/A | Medium | Sales support, no revenue |
| **Joint Venture** | Varies | Very High | Regulated industries |
| **FIPE** | 100% | Medium | Partnership structure |
| **VIE** | Indirect | Very High | Restricted sectors |

---

## 🏭 WFOE (Wholly Foreign-Owned Enterprise)

### What Is It?

A WFOE (外商独资企业) is a limited liability company 100% owned by foreign investors. Most common structure for foreign businesses in China.

### Types

| Type | Purpose | Notes |
|------|---------|-------|
| **Trading WFOE** | Import/export | Requires additional licenses |
| **Service WFOE** | Consulting, services | Most common |
| **Manufacturing WFOE** | Production | Requires location in industrial zone |
| **Tech WFOE** | Software, R&D | Popular for tech companies |

### Setup Requirements

| Requirement | Details |
|-------------|---------|
| **Registered capital** | Industry-specific, ¥100,000-1,000,000+ typical |
| **Business scope** | Must be precisely defined |
| **Registered address** | Commercial office required |
| **Legal representative** | Individual responsible for company |
| **Articles of association** | Company bylaws |
| **Feasibility study** | For some industries |

### Setup Process

| Step | Timeline | Notes |
|------|----------|-------|
| 1. Company name approval | 1-3 days | Chinese name required |
| 2. Business license application | 5-10 days | SAMR (市场监督管理局) |
| 3. Company seal carving | 1-2 days | Multiple official seals |
| 4. Bank account opening | 2-4 weeks | Basic + capital account |
| 5. Tax registration | 1-2 weeks | National + local tax |
| 6. Foreign exchange registration | 1-2 weeks | For capital injection |
| 7. Capital injection | Ongoing | Within 5 years typically |

**Total Timeline:** 2-4 months (with experienced agent)

### Costs

| Item | Cost (¥) | Notes |
|------|----------|-------|
| **Government fees** | 1,000-5,000 | Registration, stamps |
| **Agent fees** | 10,000-50,000 | Depends on complexity |
| **Registered address** | 3,000-20,000/year | Virtual office option |
| **Legal review** | 5,000-30,000 | Recommended |
| **Accounting setup** | 2,000-10,000 | Initial setup |
| **Annual compliance** | 20,000-50,000/year | Accounting, audit, filing |

### WFOE Pros & Cons

**Pros:**
- Full control (100% ownership)
- Protect intellectual property
- Hire employees directly
- Invoice in RMB
- Standard corporate structure

**Cons:**
- Complex setup
- Higher costs
- Full compliance burden
- Cannot access some sectors

---

## 📋 Representative Office

### What Is It?

A Rep Office (代表处) is a liaison office that cannot engage in profit-making activities. Used for market research, coordination, and relationship building.

### Limitations

| Can Do | Cannot Do |
|--------|-----------|
| Market research | Sign contracts |
| Coordinate activities | Generate revenue |
| Build relationships | Hire non-clerical staff |
| Promote parent company | Import/export directly |
| Attend trade shows | Invoice customers |

### Requirements

| Requirement | Details |
|-------------|---------|
| **Parent company** | Must exist 2+ years |
| **Representative** | Appointed chief representative |
| **Office address** | Must lease approved space |
| **Bank account** | For expenses only |

### Costs

| Item | Cost (¥/year) |
|------|---------------|
| **Registration** | 3,000-5,000 |
| **Agent fees** | 5,000-15,000 |
| **Office space** | 50,000-200,000+ |
| **Compliance** | 15,000-30,000 |

### Rep Office → WFOE

Common path: Start with Rep Office to test market, then convert to WFOE when ready to operate fully.

---

## 🤝 Joint Venture (JV)

### When Required

| Sector | Requirement |
|--------|-------------|
| **Automotive** | JV with local partner |
| **Media/Publishing** | Prohibited or JV only |
| **Telecom** | Restricted |
| **Finance** | Special licenses |
| **Education** | Complex regulations |

### JV Considerations

| Factor | Reality |
|--------|---------|
| **Partner selection** | Critical — do thorough due diligence |
| **Control** | Often contentious |
| **IP protection** | Major concern |
| **Exit options** | Plan ahead |
| **Dispute resolution** | Specify mechanism |

**Recommendation:** Avoid JV unless legally required. WFOE preferred when possible.

---

## 📍 Registered Address

### Options

| Type | Cost (¥/year) | Pros | Cons |
|------|---------------|------|------|
| **Virtual address** | 5,000-15,000 | Cheapest | Not all districts allow |
| **Serviced office** | 30,000-80,000 | Flexible | Higher cost |
| **Full office** | 100,000+ | Full operations | Expensive, commitment |

### District Considerations

| District | Notes |
|----------|-------|
| **Chaoyang** | Most foreign companies, easier process |
| **Haidian** | Tech focus, incentives available |
| **CBD** | Premium address, higher costs |
| **Economic zones** | Tax incentives, specific requirements |

---

## 💼 Hiring Employees

### Employment Basics

| Requirement | Details |
|-------------|---------|
| **Written contract** | Mandatory, Chinese required |
| **Probation** | 1-6 months depending on contract length |
| **Social insurance** | Mandatory 5 insurances + 1 fund |
| **Termination** | Complex rules, severance required |

### Social Insurance Contributions (Beijing 2025)

| Insurance | Employer | Employee |
|-----------|----------|----------|
| Pension | 16% | 8% |
| Medical | 9.8% | 2% |
| Unemployment | 0.5% | 0.5% |
| Work injury | 0.2-1.9% | — |
| Maternity | 0.8% | — |
| Housing fund | 5-12% | 5-12% |
| **Total** | **~32-40%** | **~15-22%** |

### Hiring Foreigners

| Requirement | Details |
|-------------|---------|
| **Work permit** | Company sponsors, see `visas.md` |
| **Quota** | Some companies have limits |
| **Cost** | ¥5,000-15,000 processing |
| **Timeline** | 4-8 weeks |

---

## 💰 Taxation

### Corporate Taxes

| Tax | Rate | Notes |
|-----|------|-------|
| **Corporate Income Tax** | 25% | Standard rate |
| **CIT (small/tech)** | 15-20% | Qualifying businesses |
| **VAT** | 6-13% | Depends on activity |
| **Withholding tax** | 10% | Dividends to foreign shareholder |

### VAT Rates

| Activity | Rate |
|----------|------|
| **Services** | 6% |
| **Transportation** | 9% |
| **Manufacturing** | 13% |
| **Small taxpayer** | 3% (simplified) |

### Tax Incentives

| Incentive | Benefit |
|-----------|---------|
| **High-tech enterprise** | 15% CIT rate |
| **R&D deduction** | 175% super-deduction |
| **Economic zones** | Various benefits |
| **Double tax treaties** | Reduced withholding |

---

## 📊 Annual Compliance

### Required Filings

| Filing | Deadline | Notes |
|--------|----------|-------|
| **Annual audit** | April 30 | CPA firm required |
| **Corporate tax filing** | May 31 | Annual reconciliation |
| **Annual inspection** | June 30 | SAMR online system |
| **Statistics report** | Various | Industry-specific |
| **SAFE report** | December | Foreign exchange |

### Ongoing Requirements

| Requirement | Frequency |
|-------------|-----------|
| Monthly tax filing | Monthly |
| Social insurance | Monthly |
| Book keeping | Ongoing |
| Invoice management | Ongoing |
| Bank reconciliation | Monthly |

### Estimated Annual Compliance Costs

| Company Size | Cost (¥/year) |
|--------------|---------------|
| Small (1-5 employees) | 30,000-60,000 |
| Medium (5-20 employees) | 60,000-150,000 |
| Large (20+ employees) | 150,000+ |

---

## 🏦 Banking

### Corporate Bank Account

**Required documents:**
- Business license
- Organization code certificate
- Tax registration
- Company seal
- Legal representative ID
- Articles of association

**Account types:**
- Basic account (daily operations)
- Capital account (foreign investment)
- Special accounts (as needed)

### Foreign Exchange

| Activity | Requirements |
|----------|--------------|
| **Capital injection** | SAFE registration |
| **Profit repatriation** | Tax clearance, audit |
| **Payment for services** | Tax withholding proof |
| **Import/export** | Trade license |

---

## 🌐 E-Commerce & ICP

### ICP License

Required for any website hosted in China.

| Type | Purpose | Notes |
|------|---------|-------|
| **ICP Bei'an** | Basic registration | All websites need |
| **ICP License** | Commercial websites | E-commerce, paid services |
| **EDI License** | E-commerce platforms | Marketplace operations |

### E-Commerce Setup

| Option | Complexity | Notes |
|--------|------------|-------|
| **Cross-border e-commerce** | Medium | Via bonded zones |
| **Tmall/JD store** | Medium | Platform fees, requirements |
| **Own website** | High | ICP, payment integration |
| **WeChat store** | Medium | WeChat mini-program |

---

## 🎯 Sector-Specific Notes

### Technology

| Type | Considerations |
|------|----------------|
| **Software** | WFOE works, IP registration important |
| **AI** | Government interest, potential support |
| **Data** | Data localization requirements |
| **Cloud** | Must partner with licensed provider |

### Consulting/Services

| Type | Considerations |
|------|----------------|
| **Management consulting** | WFOE straightforward |
| **Legal services** | Restricted, rep office only |
| **Accounting** | Must be licensed CPA |
| **Education** | Complex regulations |

### Trading/Import-Export

| Type | Considerations |
|------|----------------|
| **General trading** | Need import/export license |
| **Food/cosmetics** | CFDA registration required |
| **Medical devices** | NMPA approval required |
| **Dangerous goods** | Special permits |

---

## 🚨 Common Pitfalls

1. **Underestimating timeline** — Plan for 3-6 months, not 3-6 weeks
2. **Wrong structure** — Get advice before committing
3. **Inadequate registered capital** — Affects credibility and operations
4. **IP not protected** — Register trademarks/patents early
5. **Non-compliant hiring** — Social insurance is mandatory
6. **Cash flow planning** — Capital injection rules are strict
7. **Partner due diligence** — For JVs, verify everything
8. **Ignoring compliance** — Fines and operational issues

---

## 📞 Getting Help

### Professional Services

| Service | Purpose |
|---------|---------|
| **Incorporation agents** | Company setup |
| **Law firms** | Contracts, compliance, disputes |
| **Accounting firms** | Books, audit, tax |
| **HR agencies** | Hiring, payroll |
| **PR/Marketing** | Market entry |

### Recommended Approach

1. **Consult lawyer** — Before any commitment
2. **Use experienced agent** — For setup efficiency
3. **Hire local accountant** — Ongoing compliance
4. **Build relationships** — Government relations matter

---

*Last updated: February 2026*

### climate.md

# Beijing Climate & Air Quality Guide

> Last updated: February 2026 | Essential survival information for Beijing's extreme weather

## Overview

Beijing has a **humid continental climate** with extreme variations: bitter cold winters (-15°C), scorching summers (40°C+), dusty springs, and crisp autumns. Combined with air quality issues, climate preparation is essential.

---

## 🌡️ Monthly Breakdown

| Month | Avg High (°C) | Avg Low (°C) | Rain (mm) | Conditions |
|-------|---------------|--------------|-----------|------------|
| January | 2 | -9 | 3 | Cold, dry, clear |
| February | 5 | -6 | 6 | Cold, warming |
| March | 12 | 1 | 9 | Sandstorms possible |
| April | 21 | 8 | 21 | Pleasant but dusty |
| May | 27 | 14 | 34 | Warm, pleasant |
| June | 31 | 19 | 78 | Hot, humid, rain starts |
| July | 31 | 23 | 185 | Hottest, heavy rain |
| August | 30 | 22 | 160 | Hot, humid, monsoon |
| September | 26 | 15 | 49 | Cooling, beautiful |
| October | 19 | 7 | 19 | Perfect weather |
| November | 10 | -1 | 6 | Cold arriving |
| December | 3 | -7 | 2 | Cold, very dry |

---

## ❄️ Winter (November – March)

### What to Expect

- **Temperature:** -5°C to 5°C average, can drop to -15°C
- **Humidity:** Very low (20-40%) — dry skin, nosebleeds
- **Precipitation:** Minimal snow, mostly clear
- **Heating:** Central heating runs Nov 15 – Mar 15
- **Daylight:** Shortest days, dark by 5:00 PM

### Winter Survival Guide

| Challenge | Solution |
|-----------|----------|
| **Extreme cold** | Quality down jacket, thermal layers |
| **Dry skin** | Humidifier (essential), heavy moisturizer |
| **Nosebleeds** | Humidifier, saline spray |
| **Indoor/outdoor gap** | Layer up to adjust (hot inside, freezing outside) |
| **Frozen fingers** | Good gloves, hand warmers |

### Essential Winter Gear

- Down jacket (fill power 600+)
- Thermal base layers
- Wool sweater/fleece mid-layer
- Warm hat covering ears
- Quality gloves
- Scarf
- Warm boots (insulated)
- Humidifier for apartment

### Indoor Heating

- **Central heating:** Government-controlled, Nov 15 – Mar 15
- **Quality:** Varies by building (new = better)
- **Temperature:** Usually 20-24°C inside
- **Old buildings:** May be inadequate — check before renting
- **Supplemental:** Electric heaters if needed

### Winter Activities

- Houhai Lake ice skating (when frozen)
- Hot springs (many around Beijing)
- Ski resorts (Nanshan, 1-2h from city)
- Indoor activities — malls, museums, theaters

---

## ☀️ Summer (June – August)

### What to Expect

- **Temperature:** 30-38°C average, can hit 40°C+
- **Humidity:** Very high (60-80%)
- **Rain:** Monsoon season, sudden heavy storms
- **Heat index:** Often feels like 40°C+

### Summer Survival Guide

| Challenge | Solution |
|-----------|----------|
| **Extreme heat** | Stay in AC, avoid midday outdoors |
| **Humidity** | Light, breathable clothing |
| **Sudden rain** | Always carry compact umbrella |
| **AC blast** | Light jacket for over-AC'd spaces |
| **Hydration** | Drink constantly, electrolytes |

### Essential Summer Gear

- Breathable clothing (cotton, linen)
- Light cardigan (for AC)
- Umbrella (sun/rain)
- Sunscreen (SPF 50+)
- Sunglasses
- Refillable water bottle
- Portable fan (battery-powered)

### Air Conditioning

- **Ubiquitous:** Every building, subway, mall has AC
- **Too cold:** Chinese tend to set AC very cold (18-22°C)
- **Keep layer:** Light jacket for indoors

### Summer Tips

- **Schedule around heat:** 6-10 AM, after 6 PM for outdoor activities
- **Midday:** Indoor activities only
- **Great Wall:** Go early morning or skip until autumn
- **Food safety:** Extra careful with street food (heat + humidity)

---

## 🌸 Spring (March – May)

### What to Expect

- **Temperature:** 10-25°C, rapidly warming
- **Sandstorms:** March-April, dust from Gobi Desert
- **Pollen:** April-May can be bad for allergies
- **Rainfall:** Increasing, occasional

### Spring Survival

| Challenge | Solution |
|-----------|----------|
| **Sandstorms** | N95 mask, stay indoors on bad days |
| **Pollen/allergies** | Antihistamines, mask |
| **Unpredictable weather** | Layers, check forecast |
| **Dry wind** | Moisturizer, lip balm |

### Sandstorm Reality

- **Frequency:** 5-10 significant events per spring
- **Warning signs:** Yellow sky, visibility dropping
- **AQI:** Can spike to 500+ (hazardous)
- **Duration:** Usually 1-2 days
- **Action:** Stay indoors, seal windows, run air purifier

### Cherry Blossoms

- **Where:** Yuyuantan Park, PKU, Yuanmingyuan
- **When:** Late March to mid-April
- **Tip:** Weekdays less crowded

---

## 🍂 Autumn (September – November)

### What to Expect

- **Temperature:** 15-25°C cooling to 5-15°C
- **Humidity:** Lower, comfortable
- **Rainfall:** Decreasing
- **Air quality:** Often better (less humidity traps pollution)

### Why Autumn is Best

- Perfect weather for outdoor activities
- Great Wall trips ideal
- Clear skies for photography
- Fragrant Hills fall colors (October)
- Comfortable temperatures

### What to Wear

- Layers (mornings cool, afternoons warm)
- Light jacket
- Long pants
- Comfortable walking shoes

---

## 😷 Air Quality (AQI)

### Understanding AQI

| AQI | Level | Color | Health Implications |
|-----|-------|-------|---------------------|
| 0-50 | Good | Green | Enjoy outdoor activities |
| 51-100 | Moderate | Yellow | Sensitive people may notice |
| 101-150 | Unhealthy for sensitive | Orange | Limit prolonged outdoor |
| 151-200 | Unhealthy | Red | Everyone should limit outdoor |
| 201-300 | Very unhealthy | Purple | Avoid outdoor activity |
| 300+ | Hazardous | Maroon | Stay indoors, air purifier |

### Beijing AQI Reality (2025)

- **Average AQI:** ~70-100 (moderate to unhealthy for sensitive)
- **Good days:** 150-200 days/year with AQI <100
- **Bad days:** 50-100 days/year with AQI >150
- **Hazardous days:** 10-20 days/year with AQI >300
- **Trend:** Improving but still problematic

### Seasonal Patterns

| Season | Typical AQI | Reason |
|--------|-------------|--------|
| Winter | Higher (150-250+) | Coal heating, cold traps pollution |
| Summer | Lower (50-100) | Rain washes air, wind disperses |
| Spring | Variable | Sandstorms spike AQI |
| Autumn | Best (40-80) | Lower humidity, clear skies |

### After Rain

- **Best time:** Day after heavy rain
- **AQI:** Often 20-40 (excellent)
- **Duration:** Usually 1-3 days before pollution rebuilds

### Monitoring Apps

| App | Notes |
|-----|-------|
| **Air Matters** | Multiple city comparison |
| **AirVisual** | Forecasts |
| **WeChat mini-programs** | Various |
| **Government app** | Official (sometimes criticized as underreporting) |

### US Embassy vs Chinese Readings

- **US Embassy:** Often 20-30% higher readings
- **Why:** Different measurement standards
- **Recommendation:** Trust US Embassy readings (more conservative)

### Air Purifiers

**Essential for every apartment:**

| Brand | Price Range (¥) | Notes |
|-------|-----------------|-------|
| Xiaomi | 600-2,000 | Good value |
| Blueair | 2,000-5,000 | High-end |
| IQAir | 4,000-10,000+ | Premium |
| Philips | 1,500-4,000 | Reliable |

**Tips:**
- Run continuously during bad days
- Check filter replacement schedule
- Get appropriate size for room (check CADR rating)
- Some compounds provide purifiers

### Masks

| Type | Protection | Use |
|------|------------|-----|
| Surgical mask | Low | Not effective for PM2.5 |
| KN95/N95 | High | Recommended for bad AQI days |
| KN90 | Good | Budget option |
| Cloth mask | Minimal | Fashion only |

**Fit is critical:** Masks only work if sealed properly

---

## 🗓️ Best Times to Visit

### Ideal

| Activity | Best Months |
|----------|-------------|
| General tourism | September, October |
| Great Wall | September-November, April-May |
| Forbidden City | October, April |
| Outdoor activities | September-October |
| Photography | Autumn (clear skies) |

### Avoid

| Time | Why |
|------|-----|
| Golden Week (Oct 1-7) | Extreme crowds |
| Chinese New Year | Many places closed |
| July-August | Hot, humid, rain |
| December-February | Freezing |
| Mid-March | Sandstorms |

---

## 🏠 Home Preparation

### Winter Checklist

- [ ] Humidifier (running 24/7)
- [ ] Air purifier
- [ ] Check heating works (before Nov 15)
- [ ] Draft stoppers for doors/windows
- [ ] Electric blanket or heater backup
- [ ] Heavy curtains for insulation

### Summer Checklist

- [ ] AC maintenance/cleaning
- [ ] Dehumidifier (for closets)
- [ ] Mosquito repellent/nets
- [ ] Umbrella by door
- [ ] Water bottles filled in fridge

### Year-Round

- [ ] Air purifier filters stocked
- [ ] AQI monitoring app installed
- [ ] N95 masks supply
- [ ] Allergy medication (spring)

---

## Weather Apps

| App | Use |
|-----|-----|
| **Weather 中国天气** | Official Chinese |
| **WeChat weather** | Built-in, convenient |
| **Apple Weather** | Decent for Beijing |
| **Windy** | Detailed forecasts, AQI maps |

---

*Last updated: February 2026*

### cost.md

# Beijing Cost of Living Guide 2025-2026

> Last updated: February 2026 | Currency: ¥1 CNY ≈ $0.14 USD

## Overview

Beijing is China's most expensive city alongside Shanghai, but still significantly cheaper than London, NYC, or Singapore. Your experience varies dramatically based on lifestyle — live local and it's cheap; live expat and costs approach Western levels.

### Quick Summary

| Profile | Monthly Cost (¥) | Monthly (USD) |
|---------|-----------------|---------------|
| **Single (budget)** | 8,000-12,000 | $1,100-1,700 |
| **Single (comfortable)** | 15,000-25,000 | $2,100-3,500 |
| **Couple (comfortable)** | 20,000-35,000 | $2,800-4,900 |
| **Family of 4 (expat)** | 50,000-100,000+ | $7,000-14,000+ |
| **Family (Shunyi, int'l school)** | 80,000-150,000+ | $11,000-21,000+ |

---

## 🏠 Housing (Biggest Expense: 30-50% of budget)

### Rental Prices (Monthly)

| Area | Studio (¥) | 1BR (¥) | 2BR (¥) | 3BR (¥) |
|------|------------|---------|---------|---------|
| **CBD** | 7,000-10,000 | 10,000-18,000 | 15,000-30,000 | 25,000-45,000 |
| **Sanlitun** | 6,000-9,000 | 9,000-15,000 | 14,000-25,000 | 22,000-40,000 |
| **Zhongguancun** | 4,500-7,000 | 6,000-10,000 | 9,000-16,000 | 12,000-22,000 |
| **Dongcheng** | 4,000-6,500 | 6,000-10,000 | 9,000-16,000 | 14,000-25,000 |
| **Wudaokou** | 3,500-5,500 | 5,000-8,000 | 7,000-12,000 | 10,000-18,000 |
| **Tongzhou** | 3,000-4,500 | 4,000-6,500 | 5,500-9,000 | 7,000-12,000 |
| **Shunyi villa** | — | — | 18,000-30,000 | 35,000-80,000+ |

### Additional Housing Costs

| Expense | Cost | Notes |
|---------|------|-------|
| **Agency fee** | 1 month rent | Negotiable, sometimes 0.5 |
| **Deposit** | 1-3 months | Usually 2 months |
| **Property management** | ¥200-500/month | Included in some buildings |
| **Key money** | Rare | Not common in Beijing |

### Utilities (Monthly)

| Utility | Cost (¥) | Notes |
|---------|----------|-------|
| **Electricity** | 100-300 | AC usage in summer/winter |
| **Gas** | 50-100 | Cooking, water heating |
| **Water** | 30-80 | Cheap |
| **Internet** | 100-200 | China Unicom, China Mobile |
| **Central heating** | 1,800-3,000/season | Northern China has heating fee |
| **Total** | 300-700 | Excluding heating season |

**Heating season:** Mid-November to mid-March. Fee charged by sq meter.

---

## 🍽️ Food & Groceries

### Grocery Prices

| Item | Price (¥) | USD |
|------|-----------|-----|
| Milk (1L) | 12-20 | $1.70-2.80 |
| Bread (loaf) | 10-25 | $1.40-3.50 |
| Eggs (12) | 12-20 | $1.70-2.80 |
| Rice (5kg) | 40-80 | $5.60-11.20 |
| Chicken breast (500g) | 15-25 | $2.10-3.50 |
| Beef (500g) | 40-80 | $5.60-11.20 |
| Vegetables (kg) | 5-15 | $0.70-2.10 |
| Fruit (seasonal, kg) | 10-30 | $1.40-4.20 |
| Imported cheese (200g) | 40-80 | $5.60-11.20 |
| Wine (decent bottle) | 80-200 | $11.20-28.00 |
| Beer (local, 6-pack) | 20-40 | $2.80-5.60 |
| Coffee beans (250g) | 50-150 | $7.00-21.00 |

### Monthly Grocery Budget

| Style | Budget (¥) | Notes |
|-------|------------|-------|
| Local markets only | 800-1,500 | Chinese cooking |
| Mix local + imported | 1,500-3,000 | Balanced |
| Mostly imported | 3,000-5,000+ | Western products |
| Family of 4 | 3,000-6,000 | Varies by diet |

### Supermarket Tiers

| Tier | Stores | Price Level |
|------|--------|-------------|
| Budget | Local wet markets, Wumart | Cheapest |
| Mid-range | Carrefour, Walmart, Jingkelong | Standard |
| Premium | Jenny Lou's, April Gourmet, BHG | Imported goods |
| Organic | Organic shops, online | Most expensive |

### Dining Out

| Type | Cost per person (¥) | USD |
|------|---------------------|-----|
| Street food (jianbing, etc.) | 10-25 | $1.40-3.50 |
| Local restaurant | 30-60 | $4.20-8.40 |
| Mid-range restaurant | 80-150 | $11.20-21.00 |
| Hotpot (Haidilao type) | 100-200 | $14.00-28.00 |
| Western casual | 80-150 | $11.20-21.00 |
| Fine dining | 300-800+ | $42-112+ |
| Coffee (specialty) | 30-50 | $4.20-7.00 |
| Beer (bar) | 30-60 | $4.20-8.40 |
| Cocktail (bar) | 60-100 | $8.40-14.00 |

---

## 🚗 Transportation

### Monthly Costs

| Mode | Cost (¥/month) | Notes |
|------|----------------|-------|
| Subway only | 150-300 | Most trips ¥3-7 |
| Subway + DiDi | 400-800 | Typical commuter |
| Heavy DiDi | 1,500-3,000 | Daily use |
| Car ownership | 2,500-5,000 | Insurance, gas, parking |
| Driver service | 8,000-12,000 | Shunyi families |

### Specific Costs

| Item | Cost (¥) |
|------|----------|
| Subway single ride | 3-10 |
| DiDi short trip (3km) | 15-25 |
| DiDi airport | 100-180 |
| Bike share (monthly) | 15-25 |
| Gasoline (liter) | 7.5-9 |
| Parking (hour, CBD) | 10-30 |
| Parking (month, compound) | 500-2,000 |

---

## 👨‍👩‍👧‍👦 Education

### International Schools (Annual)

| Type | Fee Range (¥/year) | USD |
|------|-------------------|-----|
| Top-tier (ISB, WAB, BSB) | 250,000-350,000 | $35,000-49,000 |
| Upper tier (Dulwich, CISB) | 180,000-280,000 | $25,000-39,000 |
| Bilingual | 120,000-200,000 | $17,000-28,000 |
| Local international dept | 80,000-150,000 | $11,000-21,000 |

### Additional School Costs (Annual)

| Item | Cost (¥) |
|------|----------|
| School bus | 8,000-20,000 |
| Uniforms | 2,000-5,000 |
| Books/materials | 2,000-8,000 |
| Extracurriculars | 5,000-20,000 |
| Field trips | 2,000-10,000 |

### Preschool/Kindergarten (Monthly)

| Type | Cost (¥/month) |
|------|----------------|
| Local Chinese | 2,000-5,000 |
| Bilingual | 8,000-15,000 |
| International | 12,000-25,000 |

### Tutoring/After-school

| Type | Cost (¥/hour) |
|------|---------------|
| Local tutor | 100-300 |
| International tutor | 300-800 |
| SAT/college prep | 500-1,500 |
| Music lessons | 200-500 |

---

## 🏥 Healthcare

### Insurance

| Type | Annual Cost (¥) | USD |
|------|-----------------|-----|
| Basic local insurance | 3,000-8,000 | $420-1,120 |
| International (individual) | 15,000-40,000 | $2,100-5,600 |
| International (family) | 40,000-100,000+ | $5,600-14,000+ |
| Company-provided | Usually included | — |

### Out-of-Pocket (Without Insurance)

| Service | Cost (¥) |
|---------|----------|
| GP visit (public) | 50-200 |
| GP visit (private/international) | 500-1,500 |
| Specialist (public) | 100-500 |
| Specialist (private) | 800-2,000 |
| Dental cleaning | 300-800 |
| Emergency room | 500-5,000+ |

### Hospitals

| Type | Examples | Prices |
|------|----------|--------|
| Public | Beijing Hospital, Peking Union | Cheap but crowded |
| VIP public | International depts of above | Mid-range |
| Private/International | United Family, Raffles | Expensive |

---

## 🏋️ Lifestyle & Entertainment

### Monthly Averages

| Item | Cost (¥) | USD |
|------|----------|-----|
| Gym membership | 200-800 | $28-112 |
| Yoga class (drop-in) | 100-200 | $14-28 |
| Movie ticket | 50-100 | $7-14 |
| Netflix (VPN) | 80-100 | $11-14 |
| Spotify/music | 15-30 | $2-4 |
| Mobile phone plan | 50-200 | $7-28 |

### Other Costs

| Item | Cost (¥) |
|------|----------|
| Haircut (men, budget) | 30-80 |
| Haircut (men, expat salon) | 150-400 |
| Haircut (women, basic) | 80-200 |
| Haircut (women, expat salon) | 300-800 |
| Massage (1 hour) | 150-400 |
| Domestic helper (monthly) | 5,000-8,000 |
| Driver (monthly) | 7,000-12,000 |

---

## 📊 Monthly Budget Breakdowns

### Single Professional (Comfortable)

| Category | Budget (¥) | Notes |
|----------|------------|-------|
| Rent (1BR Sanlitun) | 10,000 | Mid-range |
| Utilities | 400 | Including internet |
| Groceries | 1,500 | Mix local/imported |
| Dining out | 2,000 | ~15 meals out |
| Transport | 600 | Subway + DiDi |
| Entertainment | 1,000 | Movies, drinks, etc. |
| Phone | 100 | Basic plan |
| Gym | 300 | Monthly |
| Misc | 1,000 | Buffer |
| **Total** | **~17,000** | **~$2,400** |

### Couple (No Kids)

| Category | Budget (¥) | Notes |
|----------|------------|-------|
| Rent (2BR Chaoyang) | 15,000 | Good area |
| Utilities | 600 | |
| Groceries | 2,500 | |
| Dining out | 3,500 | Restaurants, delivery |
| Transport | 1,000 | |
| Entertainment | 2,000 | |
| Phone (2) | 200 | |
| Gym (2) | 600 | |
| Misc | 2,000 | |
| **Total** | **~27,000** | **~$3,800** |

### Family of 4 (Expat Package)

| Category | Budget (¥) | Notes |
|----------|------------|-------|
| Rent (3BR Shunyi villa) | 45,000 | Good compound |
| Utilities | 2,000 | Including heating |
| Groceries | 5,000 | Family size |
| Dining out | 4,000 | |
| School fees (2 kids) | 45,000 | Averaged monthly |
| School extras | 3,000 | Bus, activities |
| Transport (car + driver) | 10,000 | |
| Healthcare | 3,000 | Insurance portion |
| Entertainment | 3,000 | |
| Domestic help | 6,000 | |
| Misc | 5,000 | |
| **Total** | **~130,000** | **~$18,000** |

---

## 💰 Salary Reference

### Local Companies

| Role | Monthly (¥) | Annual (¥) |
|------|-------------|------------|
| Fresh graduate | 8,000-15,000 | 96,000-180,000 |
| Mid-level professional | 20,000-40,000 | 240,000-480,000 |
| Senior professional | 40,000-80,000 | 480,000-960,000 |
| Director level | 60,000-120,000 | 720,000-1,440,000 |
| Tech engineer (mid) | 25,000-50,000 | 300,000-600,000 |
| Tech engineer (senior) | 50,000-100,000 | 600,000-1,200,000 |

### Expat Packages

| Level | Monthly (¥) | Includes |
|-------|-------------|----------|
| Junior expat | 30,000-50,000 | Basic |
| Professional | 50,000-100,000 | + housing allowance |
| Senior/Director | 100,000-200,000 | + school, flights |
| Executive | 200,000+ | Full package |

---

## 🌍 Beijing vs Other Cities

### Cost Comparison

| Item | Beijing | Shanghai | Singapore | London |
|------|---------|----------|-----------|--------|
| 1BR rent (central) | ¥10,000 | ¥12,000 | ¥20,000 | ¥25,000 |
| Meal (local) | ¥40 | ¥45 | ¥70 | ¥100 |
| Meal (Western) | ¥100 | ¥120 | ¥150 | ¥180 |
| Subway | ¥3-7 | ¥3-7 | ¥15-30 | ¥30-50 |
| DiDi/Taxi 5km | ¥25 | ¥30 | ¥100 | ¥150 |
| Beer (bar) | ¥40 | ¥50 | ¥80 | ¥60 |

### Cost Index (Beijing = 100)

| City | Index |
|------|-------|
| Beijing | 100 |
| Shanghai | 110 |
| Singapore | 160 |
| Hong Kong | 170 |
| London | 180 |
| New York | 200 |

---

## 💡 Money-Saving Tips

1. **Live near work:** Saves transport time and money
2. **Cook at home:** Local ingredients are very cheap
3. **Shop at wet markets:** 50% cheaper than supermarkets
4. **Use bike sharing:** ¥1-2 per trip
5. **Avoid Sanlitun prices:** Same food cheaper elsewhere
6. **Negotiate rent:** Especially for long-term leases
7. **Learn some Chinese:** Access cheaper local options
8. **Use Meituan/Eleme:** Restaurant coupons and deals

---

*Last updated: February 2026*

### culture.md

# Beijing Culture & Customs Guide

> Understanding Chinese culture, social norms, and daily etiquette for life in Beijing.

## Overview

Beijing is China's political and cultural heart, with 3,000+ years of history. Understanding cultural context makes life smoother and relationships deeper. This guide covers essential cultural knowledge for expats.

---

## 🗣️ Language

### The Reality

| Situation | English Level |
|-----------|---------------|
| International hotels/restaurants | Good |
| Sanlitun area | Moderate |
| Subway/public transport | Signs yes, staff minimal |
| Local restaurants | Very limited |
| Hospitals | VIP sections only |
| Government offices | Almost none |
| Taxi drivers | None |

### Mandarin Basics

Beijing speaks Mandarin (普通话 Pǔtōnghuà) with a distinctive "Beijing accent" — adding "r" sounds (儿化 érhuà).

| English | Standard | Beijing Accent |
|---------|----------|----------------|
| Where? | 哪里 nǎlǐ | 哪儿 nǎr |
| A little | 一点 yīdiǎn | 一点儿 yīdiǎnr |
| Here | 这里 zhèlǐ | 这儿 zhèr |

### Essential Phrases

| English | Chinese | Pinyin |
|---------|---------|--------|
| Hello | 你好 | nǐ hǎo |
| Thank you | 谢谢 | xiè xie |
| Sorry/Excuse me | 不好意思 | bù hǎo yì si |
| I don't understand | 我不懂 | wǒ bù dǒng |
| How much? | 多少钱？ | duō shao qián? |
| Too expensive | 太贵了 | tài guì le |
| Where is...? | ...在哪儿？ | ...zài nǎr? |
| I want this | 我要这个 | wǒ yào zhè ge |
| No need | 不用了 | bù yòng le |
| Can you help me? | 你能帮我吗？ | nǐ néng bāng wǒ ma? |

### Learning Resources

| Resource | Notes |
|----------|-------|
| **HelloChinese** | App, gamified |
| **Du Chinese** | Reading practice |
| **ChineseClass101** | Audio lessons |
| **Pleco** | Dictionary (essential) |
| **Language exchange** | WeChat groups, Tandem |
| **Local tutors** | ¥100-300/hour |
| **University courses** | BLCU, Tsinghua |

---

## 🤝 Social Etiquette

### Face (面子 Miànzi)

The most important cultural concept:

| Concept | Meaning |
|---------|---------|
| **Give face** | Show respect, praise publicly |
| **Lose face** | Public embarrassment, criticism |
| **Save face** | Allow graceful exit from awkward situations |

**Do:**
- Praise publicly, criticize privately
- Accept small gifts graciously
- Let others save face in disagreements

**Don't:**
- Publicly correct or criticize
- Argue aggressively in public
- Force yes/no answers (allow ambiguity)

### Relationships (关系 Guānxi)

Relationships drive Chinese business and social life:

| Principle | Application |
|-----------|-------------|
| **Build trust slowly** | Multiple meetings before business |
| **Reciprocity** | Favors create obligations |
| **Network matters** | Introductions carry weight |
| **Long-term view** | Relationships outlast transactions |

### Gift Giving

| Situation | Appropriate Gift | Avoid |
|-----------|------------------|-------|
| Business meeting | Quality items from home country | Clocks (death symbol) |
| Home visit | Fruit, wine, chocolate | Sharp objects (cut ties) |
| Chinese New Year | Red envelopes (money) | White/black wrapping |
| Thank you | Tea, specialty foods | Green hats (infidelity) |

**Gift Etiquette:**
- Offer with two hands
- May be refused initially (offer 2-3 times)
- Don't open in front of giver (unless asked)
- Red/gold wrapping preferred

### Business Cards

Still important in Chinese business:

| Rule | Why |
|------|-----|
| Offer with two hands | Shows respect |
| Receive with two hands | Acknowledgment |
| Study it briefly | Shows interest |
| Don't write on it | Disrespectful |
| Place carefully | Not in back pocket |

---

## 🍽️ Dining Etiquette

### Table Manners

| Do | Don't |
|----|-------|
| Wait to be seated | Sit at head of table (reserved for host/elder) |
| Let host order | Order most expensive dish |
| Toast with two hands | Start drinking before host |
| Try everything offered | Refuse food completely |
| Leave some food | Finish everything (implies not enough) |

### Drinking Culture

| Custom | Meaning |
|--------|---------|
| **干杯 (gān bēi)** | "Empty glass" — finish your drink |
| **随意 (suí yì)** | "As you wish" — sip is OK |
| **Toast lower** | Your glass rim below elder's = respect |
| **Refill others** | Before filling your own |

**Dealing with Pressure:**
- Say you're driving (开车)
- Health reasons (身体不好)
- Toast with tea or soda (accepted)
- Take small sips (don't drain every time)

### Chopstick Rules

| Don't | Why |
|-------|-----|
| Stick chopsticks upright | Resembles funeral incense |
| Point with chopsticks | Rude |
| Spear food | Shows poor skill |
| Pass food chopstick-to-chopstick | Funeral ritual |

---

## 📱 Digital Culture

### WeChat (微信) Is Everything

| Use | Notes |
|-----|-------|
| Messaging | Default communication |
| Payments | Pay for everything |
| Moments | Social media feed |
| Mini-programs | Apps within app |
| Groups | Social and professional |
| Business | Contacts, networking |

### WeChat Etiquette

| Do | Don't |
|----|-------|
| Respond to messages | Leave voice messages for strangers |
| Share Moments appropriately | Spam with sales |
| Use appropriate emoji | Over-use Western sarcasm |
| Add contacts properly | Add without introduction |

### Online Communication

| Platform | Tone |
|----------|------|
| **WeChat work** | More formal |
| **WeChat personal** | Casual, emoji OK |
| **Email** | Formal, often CC everyone |
| **Phone** | Direct, quick decisions |

---

## 🎌 Cultural Calendar

### Major Holidays

| Holiday | When | Notes |
|---------|------|-------|
| **Chinese New Year (春节)** | Jan/Feb (lunar) | 7-15 days off, travel chaos |
| **Qingming (清明)** | Early April | Tomb sweeping, 3 days |
| **Labor Day (劳动节)** | May 1-5 | 5 days off |
| **Dragon Boat (端午)** | June (lunar) | 3 days |
| **Mid-Autumn (中秋)** | Sept/Oct (lunar) | 3 days, mooncakes |
| **National Day (国庆)** | Oct 1-7 | 7 days, "Golden Week" |

### Holiday Impacts

| Holiday | Impact |
|---------|--------|
| Chinese New Year | Everything closed 1-2 weeks, travel impossible |
| Golden Week | Tourist sites packed, prices up |
| Other holidays | Some closures, manageable |

### Lucky/Unlucky Numbers

| Number | Meaning | Because |
|--------|---------|---------|
| **8** | Very lucky | Sounds like "wealth" (发) |
| **6** | Lucky | Sounds like "smooth" (顺) |
| **9** | Lucky | Sounds like "long-lasting" (久) |
| **4** | Unlucky | Sounds like "death" (死) |
| **7** | Neutral/unlucky | Associated with ghosts |

---

## 🏛️ Social Hierarchy

### Age and Seniority

| Principle | Application |
|-----------|-------------|
| **Respect elders** | Defer to older people |
| **Titles matter** | Use professional titles |
| **Seniority in business** | Acknowledge rank |

### Addressing People

| Relationship | Term |
|--------------|------|
| Older man | 大哥 (dà gē) - big brother |
| Older woman | 大姐 (dà jiě) - big sister |
| Much older | 叔叔/阿姨 (shūshu/āyí) - uncle/auntie |
| Business (male) | [Name] 先生 (xiānsheng) - Mr. |
| Business (female) | [Name] 女士 (nǚshì) - Ms. |
| Boss | [Title] 总 (zǒng) - Director/General |

---

## 🚫 Sensitive Topics

### Topics to Avoid

| Topic | Why |
|-------|-----|
| Taiwan | Politically sensitive |
| Tibet | Politically sensitive |
| Tiananmen | Censored, risky |
| Xinjiang | Politically sensitive |
| Hong Kong protests | Sensitive |
| Political criticism | Can have consequences |
| Comparing to Japan | Historical tensions |

### Safe Conversations

| Topic | Notes |
|-------|-------|
| Food | Always welcome |
| Travel in China | Show interest in culture |
| Technology | Chinese tech achievements |
| Family | Appropriate, shows warmth |
| Hobbies | Common ground |

---

## 🎭 Social Norms

### Public Behavior

| Acceptable | Surprising to Westerners |
|------------|-------------------------|
| Spitting | Common (decreasing) |
| Smoking indoors | Still happens |
| Loud conversations | Normal volume |
| Staring at foreigners | Curiosity, not hostility |
| Cutting lines | Happens, frustrating |
| Asking personal questions | Age, salary, marriage status |

### Personal Questions

Chinese people may ask:
- How old are you?
- Are you married?
- Do you have children?
- How much do you earn?
- Why don't you have children?

**These are friendly, not intrusive. Brief, vague answers are fine.**

---

## 🏠 Daily Life Culture

### Service Culture

| Aspect | Reality |
|--------|---------|
| Customer service | Variable, improving |
| Delivery speed | Incredibly fast |
| Convenience | Everything delivered |
| Flexibility | Rules can be negotiated |

### Time Culture

| Aspect | Expectation |
|--------|-------------|
| Business meetings | On time or early |
| Social events | Slight lateness OK |
| Dinner invitations | 10-15 min late common |
| Government offices | Arrive early, expect waits |

---

## 💡 Cultural Tips

1. **Learn to say "差不多" (chà bù duō)** — "more or less" — embraces Chinese ambiguity
2. **Accept that "no" is rarely direct** — Read context
3. **Join activities** — Colleagues appreciate inclusion
4. **Show interest in Chinese culture** — Genuine curiosity is valued
5. **Be patient with bureaucracy** — Frustration doesn't help
6. **Understand indirect communication** — What's not said matters
7. **Reciprocate hospitality** — If hosted, host back
8. **Learn about Chinese history** — Shows respect and opens conversations

---

*Last updated: February 2026*

### driving.md

# Beijing Driving & Car Ownership Guide

> Everything you need to know about driving in Beijing — spoiler: most expats don't.

## Overview

Driving in Beijing is challenging due to:
- **License plate lottery** — Can take years to get Beijing plates
- **Horrific traffic** — Some of the worst in Asia
- **Aggressive driving culture** — Different rules than the West
- **Excellent alternatives** — Subway + DiDi work well

**Recommendation:** Unless you live in Shunyi or outer suburbs, don't drive.

---

## 🚗 The License Plate System

### Beijing Plate Lottery

Beijing restricts vehicle registration through a lottery system:

| Aspect | Reality |
|--------|---------|
| **Odds** | ~1 in 3,000+ per application |
| **Waiting time** | 5-10+ years for many |
| **Applications** | Monthly, online |
| **Requirements** | Beijing residence permit, valid driver's license |

### Electric Vehicles (EV)

| Aspect | Reality |
|--------|---------|
| **Separate lottery** | Better odds (~1 in 50-100) |
| **No driving restrictions** | Can drive any day |
| **Incentives** | Government subsidies |
| **Charging** | Infrastructure growing |

### New Energy Vehicles (NEV)

| Type | Plate Color | Restrictions |
|------|-------------|--------------|
| Pure electric (EV) | Green | None |
| Plug-in hybrid | Green | None |
| Regular gas/diesel | Blue | Day restrictions |

### Provincial Plates

Using out-of-province plates in Beijing:

| Restriction | Details |
|-------------|---------|
| **5th Ring Road+** | Banned 7AM-8PM weekdays |
| **Some roads** | Additional restrictions |
| **Fine** | ¥100 + 3 points per violation |
| **Workaround** | Some expats use, but inconvenient |

---

## 🪪 Getting a Driver's License

### Who Needs One?

| Situation | License Needed |
|-----------|----------------|
| Driving in China | Chinese driver's license |
| Renting a car | Chinese license |
| DiDi driver (not recommended) | Chinese license |
| Hiring a driver | Not you, driver has license |

### License Exchange (Foreign → Chinese)

**Eligible Countries (No Driving Test):**
- Most EU countries
- USA (some states)
- Japan, Korea
- Australia, New Zealand
- Many others

**Process:**

| Step | Details | Time |
|------|---------|------|
| 1. Medical exam | Eye test, basic physical | ¥50-100 |
| 2. Translate license | Official translation | ¥100-200 |
| 3. Theory test | Chinese traffic rules | 1 hour |
| 4. Apply at DMV | Vehicle Management Office | 2-4 hours |
| 5. Receive license | Issued same day | — |

**Required Documents:**
- Passport + residence permit
- Original foreign license
- Official translation
- Medical certificate
- Photos (white background)
- Temporary residence proof

### Theory Test

| Aspect | Details |
|--------|---------|
| **Questions** | 100 multiple choice |
| **Passing score** | 90/100 |
| **Language** | Chinese or English |
| **Content** | Traffic rules, signs, laws |
| **Tips** | Download practice apps |

**Practice Apps:**
- 驾考宝典 (Chinese)
- Various English apps available

### If Test Required

Some nationalities must take full driving test:

| Test | Cost | Notes |
|------|------|-------|
| Theory | Included | Same as above |
| Road test | ¥200-500 | Course driving |
| Total time | 1-3 months | Multiple attempts may be needed |

---

## 🚦 Traffic Rules & Culture

### Key Rules

| Rule | Details |
|------|---------|
| **Driving side** | Right side |
| **Speed limits** | City: 40-60 km/h, Highways: 100-120 km/h |
| **Alcohol** | 0.02% BAC (very strict) |
| **Red lights** | Absolutely stop (cameras everywhere) |
| **Right on red** | Generally allowed, but yield |
| **Seat belts** | Required front, technically all |
| **Phone use** | Illegal, fines |

### Reality vs Rules

| Rule | Reality |
|------|---------|
| Speed limits | Commonly exceeded |
| Lane discipline | Fluid interpretation |
| Turn signals | Optional for many |
| Pedestrian right of way | Don't count on it |
| Honking | Constant communication |

### Driving Hazards

| Hazard | Notes |
|--------|-------|
| **Electric scooters** | Everywhere, unpredictable |
| **Pedestrians** | May cross unexpectedly |
| **Buses** | Pull out suddenly |
| **Aggressive merging** | Normal here |
| **Tailgating** | Very common |
| **Wrong-way driving** | On side roads, happens |

### Safety Tips

1. **Assume everyone will cut you off**
2. **Watch for scooters** — Silent and fast
3. **Be aggressive but not angry**
4. **Use horn liberally** — It's communication, not aggression
5. **Dashcam essential** — For disputes
6. **GPS always** — Roads change frequently

---

## 🅿️ Parking

### Costs

| Location | Cost |
|----------|------|
| **Street parking** | ¥2-10/hour |
| **Mall parking** | ¥2-10/hour (often free with purchase) |
| **Office building** | ¥500-2,000/month |
| **Residential** | ¥300-1,500/month |
| **CBD premium** | ¥2,000-5,000/month |

### Finding Parking

| App | Notes |
|-----|-------|
| **Amap (高德)** | Shows parking lots |
| **Baidu Maps** | Parking info |
| **ETCP** | Parking payment app |

### Parking Tips

- Always pay via app or machine
- Residential spots often sold separately from rent
- CBD parking is nightmare
- Some malls validate with purchase

---

## 💰 Car Ownership Costs

### Purchase

| Type | Price Range (¥) |
|------|-----------------|
| **Economy** | 80,000-150,000 |
| **Mid-range** | 150,000-300,000 |
| **Luxury** | 300,000-800,000+ |
| **Electric** | 150,000-500,000 |
| **Used** | 50,000-200,000 |

### Annual Costs

| Expense | Annual Cost (¥) |
|---------|-----------------|
| **Insurance** | 3,000-10,000 |
| **Road tax** | 300-660 |
| **Maintenance** | 2,000-5,000 |
| **Gas/charging** | 6,000-15,000 |
| **Parking** | 6,000-24,000 |
| **Tolls** | 1,000-5,000 |
| **Total** | **18,000-60,000+** |

### Electric vs Gas

| Factor | EV | Gas |
|--------|-------|-----|
| Plate lottery | Better odds | Terrible odds |
| Driving restrictions | None | One day/week banned |
| Fuel cost | ¥0.5-1/km | ¥0.8-1.5/km |
| Charging | Growing network | Gas everywhere |
| Resale value | Uncertain | Stable |

---

## 🚐 Alternatives to Driving

### DiDi

**Why DiDi often beats driving:**
- No parking hassle
- No plate lottery
- Cost comparable to car ownership
- Someone else deals with traffic

**Monthly DiDi budget:** ¥1,000-3,000 for regular use

### Hiring a Driver

| Arrangement | Monthly (¥) | Notes |
|-------------|-------------|-------|
| **Full-time personal** | 7,000-12,000 | Your car |
| **Driver + car rental** | 12,000-20,000 | Everything included |
| **Part-time** | 4,000-7,000 | Limited hours |

**Common in:** Shunyi expat families, executives

### Car Rental

| Type | Daily (¥) | Notes |
|------|-----------|-------|
| Economy | 150-250 | Basic sedan |
| Mid-range | 250-400 | Better cars |
| Luxury | 500-1,500 | Executive vehicles |
| SUV | 300-600 | For trips |

**Rental companies:** 神州租车, 一嗨租车, Avis, Hertz

---

## 🗺️ Navigation

### Apps

| App | Notes |
|-----|-------|
| **Amap (高德地图)** | Best real-time traffic |
| **Baidu Maps** | Good alternative |
| **Apple Maps** | Limited in China |
| **Google Maps** | Doesn't work properly |

### GPS Tips

- Always check traffic before departing
- Alternative routes often better
- Real-time updates essential
- Construction changes routes frequently

---

## 🚗 Road Trips from Beijing

### Popular Destinations

| Destination | Distance | Time | Notes |
|-------------|----------|------|-------|
| **Great Wall (Mutianyu)** | 70km | 1.5h | Good day trip |
| **Tianjin** | 130km | 1.5h | Coastal city |
| **Chengde** | 230km | 3h | Imperial resort |
| **Pingyao** | 500km | 5h | Ancient city |
| **Qingdao** | 700km | 7h | Beach, beer |
| **Inner Mongolia** | 400km | 5h | Grasslands |

### Highway Driving

| Aspect | Details |
|--------|---------|
| **Tolls** | Electronic (ETC) or manual |
| **Service areas** | Every 50-100km |
| **Speed** | 100-120 km/h limit |
| **Fuel** | Petrol stations common |
| **EV charging** | Growing network |

### ETC (Electronic Toll Collection)

- Get ETC device from bank
- Links to bank account
- 5% discount typically
- Much faster than cash lanes

---

## 📊 Should You Drive in Beijing?

### Drive If:

- ✅ Live in Shunyi or outer suburbs
- ✅ Family with kids in different locations
- ✅ Already have Beijing plates
- ✅ Frequent trips outside city
- ✅ Company provides car + driver

### Don't Drive If:

- ❌ Live in central Beijing
- ❌ Work near subway
- ❌ Don't have Beijing plates
- ❌ Low frustration tolerance
- ❌ Not confident in aggressive traffic

### The Math

| Scenario | Monthly Cost |
|----------|--------------|
| Own car (central) | ¥3,500-6,000 (+ stress + time) |
| DiDi heavy use | ¥2,000-4,000 (no hassle) |
| Subway + DiDi | ¥500-1,500 (most efficient) |

---

## 💡 Key Takeaways

1. **License plate lottery makes car ownership difficult**
2. **Consider EV for better odds and no restrictions**
3. **DiDi + subway works for most expats**
4. **If you must drive, expect stress**
5. **Shunyi residents often need cars**
6. **Hiring a driver is common for families**
7. **Road trips require planning (tolls, plates, traffic)**
8. **Dashcam is essential**

---

*Last updated: February 2026*

### education.md

# Beijing Education Guide

> Schools, universities, and education options for expat families.

## Overview

Beijing has extensive education options from international schools to bilingual programs. Choice depends on budget, child's age, language goals, and length of stay.

---

## 🏫 School Types

### Categories

| Type | Language | Curriculum | Cost (¥/year) | For Whom |
|------|----------|------------|---------------|----------|
| **International** | English | IB/US/UK | 200,000-350,000 | Expat families |
| **Bilingual** | Chinese+English | Mixed | 100,000-250,000 | Long-term expats |
| **Local International Dept** | English+Chinese | Chinese core | 80,000-150,000 | Budget-conscious |
| **Local Public** | Chinese | Chinese | Free-20,000 | Permanent residents |
| **Local Private** | Chinese | Chinese | 30,000-100,000 | Local families |

---

## 🌍 International Schools

### Top-Tier International Schools

| School | Curriculum | Location | Fees (¥/year) | Notes |
|--------|------------|----------|---------------|-------|
| **International School of Beijing (ISB)** | IB, US | Shunyi | 260,000-320,000 | Top choice, huge campus |
| **Western Academy of Beijing (WAB)** | IB | Chaoyang | 250,000-310,000 | Strong IB, established |
| **British School of Beijing (BSB)** | UK, IGCSE, IB | Shunyi | 230,000-300,000 | British curriculum |
| **Dulwich College Beijing** | UK, IGCSE, IB | Shunyi | 240,000-290,000 | Arts, drama strong |
| **Canadian International School (CISB)** | Canadian, IB | Chaoyang | 180,000-240,000 | Good value |
| **Beijing City International School (BCIS)** | IB | Chaoyang | 200,000-260,000 | Central location |

### Application Process

| Step | Timeline |
|------|----------|
| Research schools | 12+ months before |
| School visits/tours | 6-12 months before |
| Application submission | 6-9 months before |
| Assessments/interviews | 4-6 months before |
| Offer/acceptance | 3-6 months before |
| Enrollment | Summer before |

### What Schools Look For

| Factor | Notes |
|--------|-------|
| **Academic records** | Transcripts, report cards |
| **Assessments** | Entry tests (varies by age) |
| **English proficiency** | Critical for most |
| **References** | From current school |
| **Passport** | Foreign passport required for most |

### Additional Costs

| Item | Cost (¥/year) |
|------|---------------|
| School bus | 10,000-25,000 |
| Lunch program | 5,000-15,000 |
| Uniforms | 3,000-8,000 |
| Books/materials | 2,000-8,000 |
| Field trips | 3,000-10,000 |
| Extracurriculars | 5,000-30,000 |
| **Total additional** | **25,000-90,000** |

---

## 🌐 Bilingual Schools

### Top Bilingual Options

| School | Style | Location | Fees (¥/year) |
|--------|-------|----------|---------------|
| **Keystone Academy** | Boarding option, Chinese values | Shunyi | 280,000-320,000 |
| **Daystar Academy** | Progressive, bilingual | Multiple | 150,000-200,000 |
| **YCIS Beijing** | Hong Kong style | Haidian | 180,000-250,000 |
| **Ivy Academy** | Bilingual, arts | Chaoyang | 140,000-180,000 |
| **3e International** | Early years focus | Chaoyang | 180,000-220,000 |
| **House of Knowledge** | Reggio approach | Sanlitun | 170,000-210,000 |

### Bilingual Considerations

| Pro | Con |
|-----|-----|
| Child learns Chinese | May not reach native level in either |
| Local integration | Can be academically challenging |
| Usually cheaper | Curriculum may differ from home |
| Cultural understanding | Less recognized internationally |

---

## 👶 Early Childhood (0-6)

### Types

| Type | Age | Cost (¥/month) |
|------|-----|----------------|
| **Ayi (nanny)** | 0-3 | 5,000-10,000 |
| **Chinese kindergarten** | 3-6 | 2,000-5,000 |
| **Bilingual kindergarten** | 2-6 | 8,000-15,000 |
| **International preschool** | 2-6 | 12,000-25,000 |

### Recommended Early Years

| School | Age | Notes |
|--------|-----|-------|
| **3e International** | 2-6 | Strong program |
| **House of Knowledge** | 2-6 | Reggio, creative |
| **Montessori schools** | 2-6 | Various options |
| **International school EY** | 3-5 | ISB, WAB, etc. |

---

## 🎓 Higher Education

### International Students in China

| Type | Program | Notes |
|------|---------|-------|
| **Degree programs** | Chinese universities | Increasing quality |
| **Chinese language** | Language programs | Very common |
| **Study abroad** | Home country program | Semester/year |

### Top Beijing Universities

| University | Ranking | Notes |
|------------|---------|-------|
| **Tsinghua** | #1 China | "MIT of China" |
| **Peking University (PKU)** | #2 China | Liberal arts, social science |
| **Renmin University** | Top 10 | Social sciences |
| **BLCU** | — | Chinese language learning |
| **Beihang** | Top 20 | Aerospace, engineering |

### Tuition (International Students)

| Program | Cost (¥/year) |
|---------|---------------|
| Chinese language | 20,000-35,000 |
| Undergraduate | 25,000-50,000 |
| Graduate | 30,000-60,000 |
| MBA programs | 100,000-300,000 |

### Scholarships

| Scholarship | Coverage |
|-------------|----------|
| **CSC (Chinese Government)** | Full tuition + stipend |
| **Confucius Institute** | Various levels |
| **University-specific** | Partial to full |
| **Beijing Municipal** | Various programs |

---

## 📚 Curriculum Comparison

### International Baccalaureate (IB)

| Stage | Age | Focus |
|-------|-----|-------|
| PYP | 3-12 | Inquiry-based learning |
| MYP | 11-16 | Interdisciplinary |
| DP | 16-19 | University preparation |

**Pros:** Globally recognized, critical thinking
**Cons:** Rigorous, may not suit all students

### British Curriculum

| Stage | Age | Exams |
|-------|-----|-------|
| Primary | 5-11 | Key Stage assessments |
| Secondary | 11-16 | IGCSEs |
| Sixth Form | 16-18 | A-Levels or IB |

**Pros:** Structured, globally recognized
**Cons:** Exam-focused, less flexibility

### American Curriculum

| Stage | Age | Features |
|-------|-----|----------|
| Elementary | 5-11 | Foundational |
| Middle School | 11-14 | Exploratory |
| High School | 14-18 | AP courses, college prep |

**Pros:** Flexibility, extracurricular focus
**Cons:** Less internationally recognized than IB

---

## 🏠 School Location Considerations

### Shunyi Schools (Most International)

| School | Drive from Shunyi center |
|--------|------------------------|
| ISB | 10-15 min |
| BSB | 10-15 min |
| Dulwich | 15-20 min |
| WAB | 20-25 min |

### Central Beijing Schools

| School | Location |
|--------|----------|
| WAB | Chaoyang (near Lido) |
| BCIS | Chaoyang Park area |
| CISB | Chaoyang |
| 3e | Chaoyang |

### Commute Considerations

- Most international schools in Shunyi
- Central living = long school commute
- Shunyi living = long city commute
- School buses available (¥10,000-25,000/year)
- Many families choose home location based on school

---

## 📊 Decision Framework

### By Budget

| Budget (¥/year) | Options |
|-----------------|---------|
| 100,000-150,000 | Bilingual, local international dept |
| 150,000-250,000 | Mid-tier international, good bilingual |
| 250,000+ | Top-tier international |

### By Length of Stay

| Duration | Recommendation |
|----------|----------------|
| 1-2 years | International school (smooth transition) |
| 3-5 years | International or bilingual (Chinese exposure) |
| 5+ years | Consider bilingual (deeper integration) |

### By Age

| Age | Considerations |
|-----|----------------|
| 0-5 | Bilingual easier, language acquisition natural |
| 6-10 | Can adapt to either |
| 11+ | International usually better (curriculum continuity) |
| 15+ | Critical for university prep, stick with known curriculum |

---

## 📝 Application Tips

1. **Start early** — 12+ months for top schools
2. **Visit in person** — Tours reveal a lot
3. **Check accreditation** — WASC, CIS, NEASC
4. **Talk to current parents** — Unfiltered perspective
5. **Understand waitlists** — Popular schools have them
6. **Consider siblings** — Priority policies vary
7. **Budget realistically** — Include all costs
8. **Think about transition** — Leaving Beijing eventually

---

## 🔗 Resources

| Resource | Use |
|----------|-----|
| **The Beijinger School Guide** | Annual directory |
| **Beijing Kids Magazine** | Family resources |
| **School websites** | Direct information |
| **Expat parent groups** | WeChat, Facebook |

---

## 💡 Common Mistakes

1. **Choosing only by name** — Fit matters more than prestige
2. **Ignoring location** — Commute affects family life
3. **Underestimating costs** — Budget for extras
4. **Late applications** — Waitlists are real
5. **Not considering transitions** — Where will child go next?
6. **Ignoring child's input** — Especially for older kids

---

*Last updated: February 2026*

### food-areas.md

# Beijing's Best Dining Areas

## Overview

Beijing is too spread out to have one "restaurant district." Instead, dining clusters around key neighborhoods. This guide helps you navigate where to eat based on location and what you're craving.

---

## 🎉 Sanlitun (三里屯)

### Character
Beijing's most international dining hub. Everything from street tacos to Michelin stars. Expat central. English menus common. Best for variety and Western options.

### Best For
- International cuisine
- Late night options
- Date nights
- Meeting people
- Western breakfast/brunch

### Top Restaurants by Type

| Type | Restaurants | Price |
|------|-------------|-------|
| **Italian** | Bottega, Mercante | ¥200-500 |
| **Japanese** | Hatsune, Sake Manzo | ¥200-600 |
| **Mexican** | Taco Bar, Q Mex | ¥100-200 |
| **American** | Blue Frog, Plan B | ¥100-200 |
| **Spanish** | Migas (rooftop) | ¥200-400 |
| **Chinese** | Din Tai Fung (dumplings) | ¥100-200 |
| **Bars** | First Floor, Mesh | ¥60-150/drink |

### Key Locations

| Spot | What's There |
|------|--------------|
| **Taikoo Li South** | Shopping + cafes, Apple Store area |
| **Taikoo Li North** | Higher-end restaurants |
| **Nali Patio** | Trendy restaurants, rooftops |
| **3.3 Building** | Mix of restaurants, bars |
| **Gongti (Workers' Stadium)** | Late-night, clubs |

### Tips
- **Reservations:** Needed for popular spots on weekends
- **Prices:** 20-30% higher than elsewhere
- **Hours:** Restaurants open later, bars until 2-4 AM
- **Crowds:** Busiest Friday-Saturday 7-10 PM

---

## 🏛️ Dongcheng — Gulou/Nanluoguxiang (鼓楼/南锣鼓巷)

### Character
Historic hutong dining meets hipster cafes. Mix of traditional Beijing, trendy concept restaurants, and tourist traps. Beautiful atmosphere.

### Best For
- Traditional Beijing food
- Unique atmosphere
- Hutong cafes
- Local experience

### Top Restaurants by Type

| Type | Restaurants | Price |
|------|-------------|-------|
| **Peking Duck** | Siji Minfu, Liqun | ¥100-200/person |
| **Beijing Traditional** | Zhang Mama, Yao Ji Chaogan | ¥40-80 |
| **Hutong Fine Dining** | TRB Hutong | ¥600-1,200 |
| **Cafes** | Plastered 8, Café Zarah | ¥40-80 |
| **Dumplings** | Mr. Shi's | ¥50-100 |

### Key Areas

| Area | Character |
|------|-----------|
| **Nanluoguxiang main** | Touristy, snacks, crowds |
| **Side hutongs** | Hidden gems, fewer tourists |
| **Gulou (Drum Tower)** | More local, trendy bars |
| **Wudaoying Hutong** | Quiet, cafes, boutiques |
| **Baochao Hutong** | Bars, late night |

### Tips
- **Avoid:** Main Nanluoguxiang street for food (tourist prices)
- **Explore:** Side alleys for better restaurants
- **Evening:** Gulou area more atmospheric after dark
- **Weekend warning:** Extremely crowded Saturdays

---

## 🌊 Houhai / Shichahai (后海/什刹海)

### Character
Lake-side dining, romantic bars, traditional teahouses. Beautiful scenery but many tourist traps. Best at night with lakeside lights.

### Best For
- Romantic dinners
- Drinks with views
- Traditional atmosphere
- Evening strolls

### Top Options

| Type | Recommendations | Price |
|------|-----------------|-------|
| **Lakeside bars** | Various rooftops | ¥50-100/drink |
| **Beijing food** | Kaorouji (lamb BBQ) | ¥80-150 |
| **Teahouses** | Traditional options | ¥80-200 |
| **Fine dining** | Kong Yiji | ¥200-400 |

### Tips
- **Tourist traps:** Many restaurants overpriced for mediocre food
- **Strategy:** Drink at lakeside, eat elsewhere
- **Avoid:** Aggressive touts pulling you into bars
- **Best time:** Sunset → evening

---

## 🔥 Gui Jie / Ghost Street (簋街)

### Character
Beijing's most famous 24-hour food street. 1km of restaurants, mostly spicy crayfish and Sichuan. Neon-lit, chaotic, authentic late-night experience.

### Best For
- Late-night eating
- Crayfish (小龙虾)
- Spicy food
- Local atmosphere

### Top Dishes

| Dish | What | Price |
|------|------|-------|
| **Mala xiaolongxia** | Spicy crayfish | ¥100-200/jin |
| **Chuan'r** | Lamb skewers | ¥3-5 each |
| **Shuizhu yu** | Boiled fish in chili oil | ¥80-150 |
| **Hotpot** | Various styles | ¥60-120/person |

### Top Restaurants

| Restaurant | Specialty | Notes |
|------------|-----------|-------|
| **Hu Da** | Crayfish | Most famous |
| **Huajia Yiyuan** | Crayfish, varied | Large venue |
| **Various BBQ** | Skewers | Pick busy ones |

### Tips
- **Hours:** Most places 5 PM - 5 AM
- **Peak time:** 10 PM - 2 AM
- **Expect:** Noise, crowds, spills, chaos
- **Beer:** Yanjing by the case
- **Hygiene:** Variable — stick to busy places

---

## 💼 CBD / Guomao (国贸)

### Character
Business district dining. Hotel restaurants, expense account lunches, upscale chains. Less character but reliable quality.

### Best For
- Business meals
- Hotel dining
- Reliable international
- Convenience

### Top Options

| Type | Restaurant | Price |
|------|------------|-------|
| **Steakhouse** | Morton's, Wolfgang's | ¥400-800 |
| **Japanese** | Nobu, hotel Japanese | ¥300-600 |
| **Chinese upscale** | Various hotel | ¥300-600 |
| **Casual** | China World Mall food court | ¥50-150 |

### Key Locations

| Location | What's There |
|----------|--------------|
| **China World Mall** | Everything, multiple levels |
| **SKP** | Premium food hall |
| **Hotel lobbies** | Power breakfasts |

### Tips
- **Lunch deals:** Many restaurants have business lunch sets
- **Reservations:** Needed for dinner at popular spots
- **Prices:** Higher than average, expense account territory

---

## 🖥️ Zhongguancun / Haidian (中关村/海淀)

### Character
Tech worker fuel. Fast, cheap, convenient. Less fine dining, more functional eating. Good for noodles, dumplings, fast casual.

### Best For
- Quick meals
- Budget eating
- Regional Chinese
- Late-night coding fuel

### Top Options

| Type | Options | Price |
|------|---------|-------|
| **Noodles** | Various regional shops | ¥20-40 |
| **Fast casual** | Meituan picks | ¥30-60 |
| **Korean** | Wudaokou area | ¥50-150 |
| **Tech canteens** | Company cafeterias | ¥20-50 |

### Tips
- **Best area:** Wudaokou for variety and atmosphere
- **Late night:** Options around tech parks
- **Value:** Much cheaper than Sanlitun

---

## 🍗 Wangjing (望京)

### Character
Little Korea + expat families. Best Korean food in Beijing. Growing restaurant scene.

### Best For
- Korean BBQ
- Korean fried chicken
- Family dining
- Authentic Asian

### Top Korean

| Restaurant | Type | Price |
|------------|------|-------|
| **Various BBQ** | Korean BBQ | ¥100-200 |
| **BHC Chicken** | Fried chicken | ¥80-150 |
| **Korean bakeries** | Pastries | ¥20-40 |

### Tips
- **Area:** Near Korean businesses and schools
- **Authenticity:** High — Korean expat community
- **Language:** Korean menus common

---

## 🕌 Niujie (牛街)

### Character
Beijing's Muslim (Hui) quarter. Best halal food in the city. Lamb, beef, breads, authentic flavors.

### Best For
- Halal food
- Lamb dishes
- Traditional Beijing Muslim cuisine
- Cheap eats

### Top Dishes

| Dish | What | Price |
|------|------|-------|
| **Shuan yangrou** | Lamb hotpot | ¥60-100 |
| **Yangrou chuan'r** | Lamb skewers | ¥3-5 each |
| **Niangao** | Rice cakes | ¥10-20 |
| **Sesame bread** | Naan-like bread | ¥5-10 |

### Top Spots

| Restaurant | Specialty |
|------------|-----------|
| **Baodu Feng** | Tripe, Bib Gourmand |
| **Hongbinlou** | Classic Beijing Muslim |
| **Street vendors** | Quick bites |

### Tips
- **Best:** Early evening, especially Fridays
- **Atmosphere:** More local, less English
- **Mosque:** Visit Niujie Mosque while there

---

## 📍 Area Quick Reference

| What You Want | Go To |
|---------------|-------|
| Best variety (international) | Sanlitun |
| Traditional Beijing | Dongcheng hutongs |
| Romantic lakeside | Houhai |
| Late night / 24h | Gui Jie |
| Business dining | CBD |
| Tech/fast casual | Zhongguancun |
| Korean food | Wangjing |
| Halal / Lamb | Niujie |
| Fine dining views | Hotel rooftops |
| Budget eats | Wudaokou |

---

## Distance Reference (Subway Times)

| From | To | Time |
|------|-----|------|
| Sanlitun | Dongcheng/Gulou | 20 min |
| Sanlitun | CBD | 15 min |
| CBD | Gui Jie | 15 min |
| Zhongguancun | Sanlitun | 35 min |
| Houhai | Sanlitun | 25 min |

---

*Last updated: February 2026*

### food-international.md

# Beijing International & Fine Dining Guide

## Overview

Beijing's international dining scene has matured significantly. While not yet at Shanghai's level, the capital now offers excellent options across cuisines. Best international restaurants cluster in Sanlitun, CBD, and the embassy area.

---

## Fine Dining

### Michelin-Starred International

| Restaurant | Cuisine | Stars | Price (¥/person) | Location |
|------------|---------|-------|------------------|----------|
| **Opera Bombana** | Italian | ⭐ | 800-1,500 | Parkview Green |
| **TRB Hutong** | French | ⭐ | 600-1,200 | Dongcheng |
| **TRB Forbidden City** | French | — | 800-1,500 | Dongcheng |
| **Mio** | Italian | ⭐ | 700-1,200 | Four Seasons |
| **Jing** | French-Asian | ⭐ | 600-1,000 | The Peninsula |
| **Maison Flo** | French | — | 400-800 | Chaoyang |

### High-End Western

| Restaurant | Cuisine | Price (¥/person) | Notes |
|------------|---------|------------------|-------|
| **Hulu by Cerutti** | Italian | 500-1,000 | Wine focus |
| **Bottega** | Italian | 400-700 | Pasta specialist |
| **Migas** | Spanish | 300-500 | Tapas, rooftop |
| **Chez Gérard** | French | 400-700 | Classic French |
| **Brasserie FLO** | French | 300-500 | Beijing institution |
| **Morton's** | Steakhouse | 600-1,200 | American steaks |
| **Wolfgang's** | Steakhouse | 500-1,000 | Dry-aged beef |

---

## By Cuisine

### Japanese

Beijing has excellent Japanese food, from izakayas to omakase.

| Restaurant | Type | Price (¥/person) | Notes |
|------------|------|------------------|-------|
| **Nobu** | Japanese-Peruvian | 500-1,000 | Hotel Four Seasons |
| **Hatsune** | Sushi | 400-800 | Best sushi in Beijing |
| **Sake Manzo** | Izakaya | 200-400 | Japanese expat favorite |
| **Takahashi** | Sushi | 300-600 | Authentic |
| **Okura** | Japanese | 300-500 | Hotel, kaiseki |
| **Izakaya** | Various | 100-250 | Many options in Sanlitun |

### Korean

Large Korean community means authentic options.

| Restaurant | Type | Price (¥/person) | Notes |
|------------|------|------------------|-------|
| **Wangjing area** | Everything | Varies | Korean town |
| **Gogi Brothers** | BBQ | 150-300 | Sanlitun |
| **Palms LA BBQ** | Modern BBQ | 200-400 | Trendy |
| **Wudaokou Korean** | Authentic | 50-150 | Student area, cheap |
| **BHC Chicken** | Fried chicken | 80-150 | Korean chain |

### Thai

| Restaurant | Price (¥/person) | Notes |
|------------|------------------|-------|
| **Purple Haze** | 100-200 | Long-standing favorite |
| **Mango Tree** | 150-250 | Thai chain |
| **Amazing Thai** | 80-150 | Casual, authentic |
| **Thai Express** | 60-100 | Food court quality |

### Indian

| Restaurant | Price (¥/person) | Notes |
|------------|------------------|-------|
| **Ganges** | 100-200 | Best Indian in Beijing |
| **Taj Pavilion** | 150-250 | Hotel-quality |
| **Punjabi** | 80-150 | Casual |
| **Dakshin** | 100-180 | South Indian |

### Italian

| Restaurant | Price (¥/person) | Notes |
|------------|------------------|-------|
| **Opera Bombana** | 800-1,500 | Michelin starred |
| **Bottega** | 400-700 | Fresh pasta |
| **Mercante** | 200-350 | Tuscan |
| **Annie's** | 150-250 | Casual Italian |
| **Gung Ho!** | 100-200 | Pizza, casual |

### Mexican/Latin

| Restaurant | Price (¥/person) | Notes |
|------------|------------------|-------|
| **Taco Bar** | 80-150 | Sanlitun, casual |
| **Modo Urban Deli** | 100-180 | Modern Mexican |
| **Q Mex** | 120-200 | Tex-Mex |
| **Luga's** | 80-150 | Late-night burritos |

### American/Burgers

| Restaurant | Price (¥/person) | Notes |
|------------|------------------|-------|
| **Blue Frog** | 100-180 | Reliable chain |
| **Great Leap Brewing** | 80-150 | Craft beer + food |
| **Slow Boat** | 80-150 | Brewery taproom |
| **Plan B** | 60-120 | Casual American |
| **Morton's** | 500-1,000 | Upscale steakhouse |

### Mediterranean/Middle Eastern

| Restaurant | Price (¥/person) | Notes |
|------------|------------------|-------|
| **Rumi** | 100-200 | Persian |
| **1001 Nights** | 150-250 | Lebanese |
| **Assaggi** | 200-350 | Mediterranean |
| **Niujie area** | 50-100 | Muslim/Halal |

---

## Brunch Culture

Beijing's brunch scene has exploded. Weekend brunch is social institution.

### Best Brunches

| Restaurant | Price | Style | Notes |
|------------|-------|-------|-------|
| **Mercante** | ¥200-350 | Italian | Eggs, pasta |
| **Migas** | ¥250-400 | Spanish | Rooftop, Bloody Marys |
| **Hulu** | ¥300-500 | Italian | Elegant |
| **Kerry Hotel** | ¥400-600 | Buffet | Premium buffet |
| **Aria (China World)** | ¥500-800 | Luxury buffet | Weekend splurge |
| **Great Leap** | ¥150-250 | American | Casual, beer |
| **Tribe** | ¥100-180 | Healthy | Organic, acai |

### Brunch Tips
- **Book ahead:** Popular spots fill by 11 AM Saturdays
- **Timing:** 10 AM-3 PM typical
- **Free-flow:** Some offer unlimited drinks for fixed price
- **Best days:** Saturday (locals), Sunday (calmer)

---

## Rooftop & View Dining

| Restaurant | View | Cuisine | Price |
|------------|------|---------|-------|
| **Atmosphere (China World)** | City skyline | Western | ¥400-800 |
| **Jing (Peninsula)** | Forbidden City | French-Asian | ¥500-1,000 |
| **Migas Rooftop** | Sanlitun | Tapas | ¥200-400 |
| **Mesh (W Hotel)** | CBD skyline | Bar/small plates | ¥200-400 |

---

## Hotel Dining

Beijing's best international restaurants are often in hotels.

### Top Hotel Restaurants

| Hotel | Restaurant | Cuisine | Price |
|-------|------------|---------|-------|
| **Four Seasons** | Mio | Italian | ¥500-1,000 |
| **Peninsula** | Jing | French-Asian | ¥500-1,000 |
| **Rosewood** | Country Kitchen | Chinese | ¥400-800 |
| **Opposite House** | Sureño | Mediterranean | ¥300-500 |
| **Waldorf** | Peacock Alley | Continental | ¥300-600 |
| **Park Hyatt** | China Grill | Steakhouse | ¥400-800 |

### Hotel Buffets

| Hotel | Day | Price | Notes |
|-------|-----|-------|-------|
| **Kerry Hotel** | Weekend | ¥400-600 | Best overall |
| **Shangri-La** | Weekend | ¥350-550 | Family favorite |
| **China World** | Weekend | ¥500-800 | Most extensive |
| **Westin** | Weekend | ¥300-450 | Good value |

---

## Vegetarian/Vegan

| Restaurant | Type | Price | Notes |
|------------|------|-------|-------|
| **King's Joy (京兆尹)** | Buddhist vegetarian | ¥400-800 | Michelin 2-star, stunning |
| **Veggie Table** | Vegan | ¥60-120 | Casual, healthy |
| **Pure & Whole** | Health food | ¥80-150 | Salads, bowls |
| **Tribe** | Organic café | ¥60-120 | Expat favorite |
| **Susu** | Vietnamese vegetarian | ¥60-100 | Plant-based |

### Buddhist Vegetarian Restaurants
Look for 素食 (sù shí) — these serve elaborate meatless versions of Chinese dishes using tofu, wheat gluten, and mushrooms.

---

## Bakeries & Cafes

### Western Bakeries

| Bakery | Specialty | Price | Notes |
|--------|----------|-------|-------|
| **Comptoirs de France** | French pastries | ¥30-60 | Excellent croissants |
| **Boulangerie Nanda** | Artisan bread | ¥25-50 | French baker |
| **Woke** | Café | ¥30-60 | Brunch, coffee |
| **Metal Hands** | Coffee, pastries | ¥25-50 | Specialty coffee |
| **Paris Baguette** | Korean bakery chain | ¥20-40 | Convenient |

### Specialty Coffee

| Café | Style | Notes |
|------|-------|-------|
| **Metal Hands** | Third-wave | Multiple locations |
| **Soloist** | Specialty | Dongcheng |
| **Voyage Coffee** | Modern | Sanlitun |
| **% Arabica** | Japanese chain | Multiple |
| **Manner Coffee** | Value specialty | Expanding chain |

---

## Late Night Options

Most restaurants close by 10 PM, but options exist:

| Restaurant | Hours | Type | Location |
|------------|-------|------|----------|
| **Gui Jie (簋街)** | 24h | Chinese, crayfish | Dongzhimen |
| **McDonald's/KFC** | 24h | Fast food | Everywhere |
| **Luga's** | Late | Burritos | Sanlitun |
| **Coyote Ugly** | Late | American bar food | Sanlitun |
| **7-Eleven** | 24h | Snacks | Everywhere |

---

## Delivery Apps

When you don't want to go out:

| App | Notes |
|-----|-------|
| **Meituan (美团)** | Biggest selection |
| **Eleme (饿了么)** | Alibaba-owned |
| **Sherpa's** | English interface, premium |

### Delivery Tips
- Most restaurants deliver via apps
- Delivery fee: ¥3-10
- Tips not expected
- WeChat/Alipay payment integrated
- English interface limited — use translate function

---

## Price Comparison: Beijing vs World

| Item | Beijing (¥) | London | NYC |
|------|-------------|--------|-----|
| Fine dining tasting | 800-1,500 | $150-300 | $200-400 |
| Casual Western meal | 100-200 | $30-50 | $30-60 |
| Good coffee | 30-50 | $5-7 | $5-8 |
| Wine bottle (restaurant) | 200-500 | $40-80 | $50-100 |
| Cocktail | 60-100 | $15-20 | $18-25 |

**Verdict:** Fine dining in Beijing is excellent value. Casual Western is comparable to other cities.

---

*Last updated: February 2026*

### food-local.md

# Beijing & Northern Chinese Cuisine Guide

## Peking Duck (北京烤鸭)

### The Signature Dish

Beijing's most famous dish, perfected over 600 years. Whole duck is roasted until skin is crispy, then carved tableside and served with thin pancakes, scallion, cucumber, and sweet bean sauce.

### The Experience

1. Watch the chef carve (skill display)
2. Take a thin pancake
3. Add duck skin/meat
4. Add scallion, cucumber, sauce
5. Roll and eat

### Where to Eat

| Restaurant | Style | Price (whole duck) | Notes |
|------------|-------|-------------------|-------|
| **Da Dong** | Modern, lean | ¥298-398 | Michelin, lean meat style |
| **Siji Minfu (四季民福)** | Traditional | ¥198-298 | Michelin, crispy skin |
| **Quanjude (全聚德)** | Historic | ¥268-368 | 1864 original, touristy |
| **Bianyifang (便宜坊)** | Oldest | ¥228-328 | 1416, closed oven style |
| **Dadong (大董)** | Innovation | ¥368-468 | Art presentation |
| **Jing Yaa Tang** | Fine dining | ¥500-800 | Michelin 2-star |
| **Liqun** | Hole-in-wall | ¥200-280 | Hutong authentic |

### Duck Styles

| Style | Description | Restaurants |
|-------|-------------|-------------|
| **Hanging roast** | Open fire, crispier | Da Dong, Siji Minfu |
| **Closed oven** | Retained heat, juicier | Bianyifang |
| **Lean/modern** | Less fat rendered | Da Dong |
| **Traditional** | More fat, richer | Quanjude |

### Pro Tips
- **Book ahead** for popular restaurants (especially Da Dong, Siji Minfu)
- **Half duck** available at most places if dining alone/small group
- **Full experience:** Skin course → meat course → soup from bones
- **Best value:** Siji Minfu (quality + price)
- **Skip:** Wangfujing "street" duck (tourist trap)

---

## Traditional Beijing Dishes

### Zhajiangmian (炸酱面)
**What:** Beijing's signature noodle — thick wheat noodles with fermented bean paste sauce, minced pork, and julienned vegetables.

**Where:** 
- Old Beijing Noodle King (老北京炸酱面大王)
- Hai Wan Ju (海碗居)
- Any restaurant with "老北京" (Old Beijing) in name

**Price:** ¥25-50

### Jingjiang Rousi (京酱肉丝)
**What:** Shredded pork with sweet bean sauce, served with thin pancakes (like duck).

**Where:** Most Beijing restaurants
**Price:** ¥40-80

### Luzhu Huoshao (卤煮火烧)
**What:** Stewed pork offal (intestines, lung) with bread in rich soup. VERY local.

**Where:**
- Beixinqiao Luzhu (北新桥卤煮)
- Chen's Luzhu (陈记卤煮)

**Price:** ¥30-50
**Note:** Acquired taste — offal and strong flavors

### Douzhi (豆汁)
**What:** Fermented mung bean juice. Sour, pungent, controversial. True Beijing breakfast.

**Where:** Old Beijing breakfast shops, Niujie area
**Price:** ¥5-10
**Note:** Most foreigners hate it. Try once for experience.

### Baodu (爆肚)
**What:** Quick-fried tripe (beef/lamb stomach), dipped in sesame sauce.

**Where:**
- Baodu Feng (爆肚冯) — Michelin Bib Gourmand
- Baodu Man (爆肚满)

**Price:** ¥50-100

### Jianbing (煎饼)
**What:** Beijing breakfast crepe — egg, crispy cracker, scallions, cilantro, sauce, folded.

**Where:** Street vendors, every morning
**Price:** ¥8-15
**Best time:** 7-9 AM (freshest)

### Baozi (包子)
**What:** Steamed filled buns. Beijing style often with pork and scallion.

**Where:**
- Qing Feng Baozi (庆丰包子) — famous chain
- Street vendors
- Any breakfast spot

**Price:** ¥10-25 for portion

---

## Northern Chinese Regional

### Dongbei (Northeastern) 东北菜

**Flavors:** Heavy, hearty, garlic, soy, pickled vegetables

| Dish | Description | Price |
|------|-------------|-------|
| **Guobaorou (锅包肉)** | Sweet-sour crispy pork | ¥50-80 |
| **Disanxian (地三鲜)** | Potato, eggplant, pepper stir-fry | ¥30-50 |
| **Suan cai (酸菜)** | Pickled cabbage with pork | ¥40-60 |
| **Jiaozi (饺子)** | Dongbei-style big dumplings | ¥25-45 |

**Where:** Dongbei restaurants are everywhere in Beijing

### Inner Mongolia (蒙古) Style

**Specialties:** Lamb, lamb, and more lamb

| Dish | Description | Price |
|------|-------------|-------|
| **Shuan yangrou (涮羊肉)** | Beijing lamb hotpot | ¥60-100/person |
| **Kao yangrou (烤羊肉)** | Roasted lamb | ¥80-150 |
| **Lamb skewers** | Street style | ¥3-8 each |

**Where:** Many Mongolian restaurants, especially near Niujie

### Shanxi (山西) Noodles

**Famous for:** Knife-cut noodles, vinegar

| Dish | Description |
|------|-------------|
| **Daoxiaomian (刀削面)** | Knife-shaved noodles |
| **Youmian (莜面)** | Oat noodles |
| **Shanxi vinegar** | Aged black vinegar |

**Where:** Jiumaojiu (九毛九), various Shanxi restaurants

---

## Hotpot Culture

### Beijing Copper Pot (老北京铜锅)

Traditional Beijing hotpot uses:
- Copper pot with chimney
- Sesame paste dipping sauce
- Thin-sliced lamb
- Vegetables, tofu

**Key experience:** Different from Sichuan — not spicy, focused on lamb quality

### Where to Eat Beijing Hotpot

| Restaurant | Style | Price/person | Notes |
|------------|-------|--------------|-------|
| **Dong Lai Shun (东来顺)** | Classic | ¥80-150 | 1903 original |
| **Nan Men Shuan Rou (南门涮肉)** | Traditional | ¥70-120 | Authentic |
| **Ju Bao Yuan (聚宝源)** | Local | ¥60-100 | Always packed |

### Sichuan Hotpot in Beijing

| Restaurant | Style | Price/person | Notes |
|------------|-------|--------------|-------|
| **Haidilao (海底捞)** | Service legend | ¥100-200 | Free services, long waits |
| **Xiaolongkan (小龙坎)** | Traditional | ¥80-150 | Chengdu original |
| **Shoo Loong Kan** | Modern | ¥100-180 | Trendy |

### Haidilao Experience

Famous for:
- Free snacks, drinks while waiting
- Nail services, phone covers
- Hand-pulled noodle show at table
- Birthday celebrations
- Extreme service attention

**Tip:** Download Haidilao app to queue remotely

---

## Street Food Guide

### Essential Beijing Street Foods

| Food | What | Where | Price |
|------|------|-------|-------|
| **Jianbing** | Breakfast crepe | Morning vendors | ¥8-15 |
| **Chuan'r (串儿)** | Skewers (lamb, beef, vegetables) | Night markets, Gui Jie | ¥3-10/skewer |
| **Bingtanghulu (冰糖葫芦)** | Candied hawthorn | Winter street vendors | ¥10-15 |
| **Roujiamo (肉夹馍)** | "Chinese hamburger" | Xi'an food shops | ¥10-20 |
| **Malatang (麻辣烫)** | Spicy broth with self-selected items | Everywhere | ¥20-50 |
| **Liangpi (凉皮)** | Cold noodle salad | Shaanxi shops | ¥12-25 |

### Night Food Streets

| Street | What | Location |
|--------|------|----------|
| **Gui Jie (簋街)** | 24-hour crayfish, skewers | Dongzhimen |
| **Donghuamen** | Tourist snacks (skip the scorpions) | Near Wangfujing |
| **Niujie (牛街)** | Halal street food | Xicheng |
| **Wangjing Korean** | Korean fried chicken, BBQ | Wangjing |

### Street Food Tips

- **Morning:** Best time for jianbing (7-9 AM)
- **Night:** Skewers and BBQ come alive after 9 PM
- **WeChat/Alipay:** Most street vendors accept mobile payment
- **Hygiene:** Start with busy stalls (high turnover = fresher)
- **Stomach adjustment:** Give yourself 2-3 days for local bacteria

---

## Traditional Beijing Breakfast

### The Classics

| Item | What | Price |
|------|------|-------|
| **Jianbing** | Savory crepe | ¥8-15 |
| **Youtiao (油条)** | Fried dough stick | ¥2-5 |
| **Doujiang (豆浆)** | Soy milk (sweet or savory) | ¥3-6 |
| **Douzhi (豆汁)** | Fermented mung bean juice | ¥5-10 |
| **Jiaoquan (焦圈)** | Crispy fried ring | ¥2-5 |
| **Zhou (粥)** | Congee/porridge | ¥5-15 |

### Where to Find

- **Hotel breakfast:** Usually have Chinese options
- **Street vendors:** 6-9 AM, look for steam
- **Yonghe Dawang (永和大王):** Chain, reliable
- **Local breakfast shops:** Follow the crowds

---

## Dining Customs

### At the Table

- **Communal eating:** Dishes in center, everyone shares
- **Lazy Susan:** Spin to access dishes
- **Rice comes last:** It's filler, not main course
- **Bones on table:** Normal to put bones on plate or table
- **Toast with "干杯" (gān bēi):** Means "empty glass" — finish your drink!
- **Never stick chopsticks upright:** Resembles funeral incense

### Ordering Tips

- **Order for the table:** Not individual plates
- **Balance:** Mix of meat, vegetables, starches
- **Rice/noodles:** Order at end if still hungry
- **Over-ordering:** Normal and hospitable
- **Leftovers:** Take home is common

---

*Last updated: February 2026*

### food-overview.md

# Beijing Food & Dining Overview

## The Scene

Beijing's culinary landscape is vast: from imperial palace cuisine and street jianbing to Michelin-starred fine dining and every regional Chinese cuisine. The city is the political and cultural capital, which means it attracts chefs and restaurants from across China's 30+ provinces.

**Key characteristics:**
- Northern Chinese flavors dominate (wheat, lamb, hearty, less spicy than South)
- Every regional cuisine represented (Sichuan, Cantonese, Yunnan, etc.)
- Street food culture strong (despite government crackdowns)
- International dining scene growing rapidly
- Dining out is extremely affordable compared to Western cities
- Hotpot is a way of life

## Price Ranges (¥ per person)

| Category | Per Person | Notes |
|----------|------------|-------|
| **Street food** | 10-30 | Jianbing, baozi, chuan'r |
| **Local restaurants** | 30-80 | Noodles, dumplings, basic meals |
| **Mid-range** | 80-200 | Nice sit-down, hotpot |
| **Upscale** | 200-500 | Quality restaurants, good ambiance |
| **Fine dining** | 500-2,000+ | Michelin, celebrity chef |

**Typical meal costs:**
- Jianbing (breakfast crepe): ¥8-15
- Bowl of noodles: ¥20-40
- Dumplings (portion): ¥25-50
- Hotpot for 2: ¥150-300
- Peking Duck (whole duck): ¥200-400
- Fine dining tasting menu: ¥800-2,000+

## What to Expect

### Strengths
- **Peking Duck** — Beijing's signature dish, perfected over 600 years
- **Street food** — Jianbing, chuan'r (skewers), baozi (buns)
- **Northern Chinese** — Dumplings, noodles, lamb
- **Regional Chinese** — Excellent Sichuan, Hunan, Yunnan, Cantonese
- **Hotpot** — Obsession-level culture, especially Haidilao
- **Value** — Incredible meals for ¥50-100

### Weaknesses
- **Vegetarian options** — Limited, "vegetable" dishes often cooked with meat
- **International cuisine** — Improving but hit-or-miss outside expat areas
- **Hygiene concerns** — Street food requires stomach adjustment
- **Language barrier** — Menus often Chinese-only outside tourist areas
- **Smoking** — Still common in restaurants (improving)

## Michelin Guide Beijing 2025

Beijing has **37 Michelin-recognized restaurants** including:

### Three Stars ⭐⭐⭐
| Restaurant | Cuisine | Location |
|------------|---------|----------|
| **Xin Rong Ji** | Cantonese | Multiple |

### Two Stars ⭐⭐
| Restaurant | Cuisine | Location |
|------------|---------|----------|
| **Jing Yaa Tang** | Peking Duck | The Opposite House |
| **King's Joy (京兆尹)** | Vegetarian | Dongcheng |
| **Sheng Yong Xing** | Beijing | Dongcheng |

### One Star ⭐
Notable selections:
- **Da Dong** (Peking Duck) — Multiple locations
- **Siji Minfu** (Peking Duck) — Multiple locations
- **Cai Yi Xuan** (Cantonese) — Four Seasons
- **Opera Bombana** (Italian) — Parkview Green
- **TRB Hutong** (French) — Dongcheng
- Plus 25+ more

### Bib Gourmand
Quality affordable options:
- **Zhang Mama** — Home-style Beijing
- **Baodu Feng** — Traditional Beijing
- **Mr. Shi's Dumplings** — Dumplings
- Many more focusing on local specialties

## When to Visit

| Season | Weather | Dining Notes |
|--------|---------|--------------|
| **Spring (Mar-May)** | Warming | Outdoor seating opens, sandstorm risk |
| **Summer (Jun-Aug)** | Hot, humid | Cold noodles season, late-night BBQ |
| **Autumn (Sep-Nov)** | Perfect | Best dining season, outdoor patios |
| **Winter (Dec-Feb)** | Cold, dry | Hotpot season, lamb stews |

## Reservation Tips

| Venue Type | Book Ahead |
|------------|------------|
| Michelin 2-3 star | 2-4 weeks |
| Celebrity duck restaurants | 1-2 days (weekends: 1 week) |
| Popular hotpot (Haidilao) | Same day via app or expect wait |
| Local restaurants | Walk-in usually OK |
| Fine dining | 1-2 weeks |

**Booking methods:**
- **Dianping (大众点评)** — "Chinese Yelp," booking integrated
- **WeChat** — Mini-programs for many restaurants
- **Call directly** — Chinese language helpful
- **Walk-in** — Common for most non-fancy places

## Payment & Tipping

- **Mobile payment:** WeChat Pay and Alipay everywhere, including street food
- **Cash:** Increasingly rare, some places struggle with change
- **Credit cards:** Major restaurants only
- **Tipping:** NOT expected or customary in China
- **Service charge:** Very rare (5-star hotels sometimes add)

## Useful Apps

| App | Use |
|-----|-----|
| **Dianping (大众点评)** | Reviews, booking, discounts |
| **Meituan (美团)** | Delivery, deals, booking |
| **Eleme (饿了么)** | Delivery |
| **WeChat** | Booking mini-programs |

## Dietary Considerations

### Vegetarian/Vegan
- **Challenge:** "Vegetable" dishes often use oyster sauce, chicken stock, or pork fat
- **Solution:** Say "全素" (quán sù = fully vegetarian) and specify "不要肉" (bú yào ròu = no meat)
- **Best options:** Buddhist vegetarian restaurants (素食), Indian restaurants
- **Specific:** King's Joy (Michelin-starred vegetarian)

### Halal
- **Availability:** Strong Muslim food culture in Beijing (Hui minority)
- **Look for:** 清真 (qīng zhēn = halal) signs
- **Areas:** Niujie (Ox Street), various Muslim noodle shops
- **Note:** Muslim Quarter has excellent lamb and beef dishes

### Allergies
- **Difficult:** Concept of food allergies less understood
- **Nuts:** Common in many dishes, hard to avoid
- **Gluten:** Very difficult (soy sauce, wheat noodles everywhere)
- **Shellfish:** Easier to avoid, but cross-contamination common
- **Tip:** Write allergy in Chinese characters, show to restaurant

---

*Last updated: February 2026*

### food-practical.md

# Beijing Food Practicalities

## Dining Hours

### Typical Restaurant Hours

| Meal | Time | Notes |
|------|------|-------|
| **Breakfast** | 6:00-10:00 | Street food peaks 7-9 AM |
| **Lunch** | 11:00-14:00 | Busy 12:00-13:00 |
| **Dinner** | 17:00-21:00 | Peak 18:00-20:00 |
| **Late night** | 21:00+ | Limited options except Gui Jie |

### Opening/Closing

- **Most restaurants:** Open 10:30/11:00, close 21:00-22:00
- **Last order:** Usually 30-60 min before closing
- **Lunch break:** Some smaller places close 14:00-17:00
- **24-hour:** Gui Jie, some convenience stores, fast food

### Holiday Hours

- **Chinese New Year:** Many restaurants closed 1-2 weeks
- **National Day (Oct 1-7):** Tourist areas packed, some local places closed
- **Sunday:** Some family restaurants close or limited hours

---

## Alcohol in Beijing

### Drinking Culture

- **Legal age:** 18 (rarely enforced)
- **Availability:** Everywhere — restaurants, bars, convenience stores
- **Pricing:** Much cheaper than Western countries
- **Culture:** Drinking with meals is common, especially business dinners

### Beer

| Brand | Type | Price (¥) | Notes |
|-------|------|----------|-------|
| **Yanjing (燕京)** | Local lager | 5-15 | Beijing's beer |
| **Tsingtao (青岛)** | National brand | 5-15 | Most famous |
| **Snow (雪花)** | Mass market | 3-10 | Cheapest |
| **Craft beers** | Various | 40-80 | Growing scene |

### Craft Beer Scene

| Brewery | Location | Notes |
|---------|----------|-------|
| **Great Leap Brewing** | Multiple | Beijing pioneer |
| **Slow Boat** | Sanlitun | Great taproom |
| **Jing-A** | Multiple | Local favorite |
| **Arrow Factory** | Sanlitun | Cozy |
| **京A (Jing-A)** | Multiple | Bilingual |

### Wine

- **Restaurant markup:** 200-300% typical
- **Bring your own:** Some restaurants allow for corkage fee (¥50-150)
- **Best selection:** Fine dining, hotel restaurants, wine bars
- **Local wine:** Improving but still limited quality

### Baijiu (白酒)

Chinese liquor — very strong (40-60% ABV), acquired taste.

| Type | Notes | When |
|------|-------|------|
| **Maotai (茅台)** | Premium, expensive | Business banquets |
| **Wuliangye (五粮液)** | Top quality | Special occasions |
| **Erguotou (二锅头)** | Local Beijing, cheap | Casual drinking |
| **Red Star (红星)** | Budget | Street food pairing |

**Drinking etiquette:**
- "干杯" (gān bēi) = "empty glass" — finish your drink
- Don't refuse toasts from elders/hosts
- Use both hands when toasting seniors
- It's OK to sip if you explain you can't handle it

---

## Dietary Restrictions

### Vegetarian/Vegan

**Challenge level:** Moderate to difficult

**Problems:**
- "Vegetable" dishes often cooked in meat fat/stock
- Oyster sauce in most stir-fries
- Hidden meat in sauces
- Language barrier in explaining needs

**Solutions:**

| Phrase | Pinyin | Meaning |
|--------|--------|---------|
| 我吃素 | wǒ chī sù | I'm vegetarian |
| 全素 | quán sù | Completely vegetarian |
| 不要肉 | bú yào ròu | No meat |
| 不要鸡蛋 | bú yào jī dàn | No eggs |
| 不要海鲜 | bú yào hǎi xiān | No seafood |
| 纯素/严格素食 | chún sù | Vegan |

**Best options:**
1. Buddhist vegetarian restaurants (素食)
2. Indian restaurants
3. Tribe, Veggie Table (expat vegetarian)
4. King's Joy (Michelin vegetarian)
5. DIY at hot pot (vegetable broth)

### Halal (清真)

**Availability:** Good — large Muslim (Hui) community

**Look for:** 清真 (qīng zhēn) signs
**Best area:** Niujie (Ox Street)
**Common:** Lamb and beef noodle shops, BBQ

### Gluten-Free

**Challenge level:** Very difficult

**Problems:**
- Soy sauce in almost everything
- Wheat noodles are staple
- Cross-contamination common
- Concept less understood

**Solutions:**
- Rice dishes (but check for soy sauce)
- Hot pot (separate broth, careful with sauces)
- Western restaurants more accommodating
- Communicate in writing with Chinese characters

**Phrase:** 我对麸质过敏 (wǒ duì fū zhì guò mǐn) = I'm allergic to gluten

### Common Allergies

| Allergy | Chinese | Pinyin | Challenge |
|---------|---------|--------|-----------|
| Peanuts | 花生 | huā shēng | Common in dishes |
| Tree nuts | 坚果 | jiān guǒ | Moderate |
| Shellfish | 贝类 | bèi lèi | Easier to avoid |
| Soy | 大豆 | dà dòu | Very difficult |
| Eggs | 鸡蛋 | jī dàn | Moderate |

**Tip:** Write your allergy in Chinese characters and show to restaurant staff

---

## Restaurant Etiquette

### Arrival

- **Reservations:** Only needed for popular/fine dining
- **Seating:** Often assigned, especially at popular places
- **Private rooms:** Available at most mid-range+ (for groups)

### Ordering

- **Order for the table:** Not individual portions
- **Tea:** Usually provided free or ¥5-20 per pot
- **Cold dishes (凉菜):** Order first, arrive first
- **Hot dishes (热菜):** Main courses
- **Rice/noodles:** Order at end if needed (filler)
- **Over-ordering:** Normal, shows hospitality

### During the Meal

- **Lazy Susan:** Spin to share dishes
- **Chopstick etiquette:**
  - Don't stick upright in rice (funeral imagery)
  - Don't point with chopsticks
  - Don't cross chopsticks when resting
- **Noise:** Acceptable, shows enjoyment
- **Bones/shells:** Put on plate or table, not back in dish

### Paying

- **Bill request:** "买单" (mǎi dān) or "结账" (jié zhàng)
- **Fighting for bill:** Cultural norm — host should insist
- **Payment:** WeChat/Alipay preferred
- **Tipping:** NOT expected or required
- **Service charge:** Very rare (some hotels add)
- **Splitting:** Becoming common among young people

### Group Dining

- **Host pays:** Traditional — whoever invites pays
- **Business dinners:** Company pays, lots of drinking
- **Family dinners:** Eldest usually pays
- **Friends:** Increasingly common to split

---

## Food Safety

### General Tips

- **Tap water:** DO NOT drink — bottled only
- **Ice:** Usually safe in established restaurants
- **Street food:** Start slow, build tolerance
- **Busy stalls:** High turnover = fresher food
- **Meat:** Make sure it's cooked through
- **Seafood:** Stick to reputable restaurants

### Stomach Adjustment

**First week tips:**
1. Start with milder foods (rice, noodles)
2. Avoid street food first 3-4 days
3. Keep Imodium on hand
4. Stay hydrated
5. Introduce street food gradually

### Food Poisoning Signs

- Symptoms usually appear 2-6 hours after eating
- Most cases are mild and resolve in 24-48 hours
- Seek medical help if: severe symptoms, high fever, blood, dehydration

### Medicine to Have

| Item | Chinese Name | Use |
|------|--------------|-----|
| Imodium | 止泻药 | Diarrhea |
| Pepto-Bismol | 胃药 | Stomach upset |
| Rehydration salts | 口服补液盐 | Dehydration |
| Activated charcoal | 活性炭 | Food poisoning |

---

## Useful Dining Phrases

### Basic

| English | Chinese | Pinyin |
|---------|---------|--------|
| Menu please | 菜单 | cài dān |
| Bill please | 买单/结账 | mǎi dān / jié zhàng |
| I want this | 我要这个 | wǒ yào zhè ge |
| How much? | 多少钱？ | duō shao qián? |
| Delicious! | 好吃！ | hǎo chī! |
| Too spicy | 太辣了 | tài là le |
| Not spicy please | 不要辣 | bú yào là |
| A little spicy OK | 微辣 | wēi là |

### Ordering

| English | Chinese | Pinyin |
|---------|---------|--------|
| Cold dishes | 凉菜 | liáng cài |
| Hot dishes | 热菜 | rè cài |
| Rice | 米饭 | mǐ fàn |
| Noodles | 面条 | miàn tiáo |
| Beer | 啤酒 | pí jiǔ |
| Water | 水 | shuǐ |
| Hot water | 热水 | rè shuǐ |
| Tea | 茶 | chá |

### Dietary

| English | Chinese | Pinyin |
|---------|---------|--------|
| Vegetarian | 我吃素 | wǒ chī sù |
| No meat | 不要肉 | bú yào ròu |
| No pork | 不要猪肉 | bú yào zhū ròu |
| No MSG | 不要味精 | bú yào wèi jīng |
| Allergic to... | 我对...过敏 | wǒ duì...guò mǐn |
| Halal | 清真 | qīng zhēn |

---

## Delivery

### Apps

| App | Notes |
|-----|-------|
| **Meituan (美团)** | Biggest selection |
| **Eleme (饿了么)** | Alibaba-owned, similar |
| **Sherpa's** | English interface, premium |

### How It Works

1. Open app (WeChat/Alipay linked)
2. Browse restaurants (mostly Chinese)
3. Select items, pay via app
4. Delivery: 20-45 minutes typically
5. Driver calls when arriving

### Tips

- **Minimum order:** Often ¥20-30
- **Delivery fee:** ¥3-10
- **Tipping:** Not expected
- **Peak times:** Lunch 11:30-13:00, Dinner 18:00-20:00 (longer waits)
- **Weather:** Rain/snow = long delays
- **Address:** Have Chinese address ready
- **Phone call:** Driver may call — have translation ready

---

## Special Occasions

### Birthday Dinners

- **Noodles:** Traditional — long noodles = long life
- **Cakes:** Western-style now common
- **No candle blowing:** Less common tradition in China

### Business Dining

- **Venue:** Private room (包间 bāo jiān) preferred
- **Seating:** Host faces door, guest of honor to right
- **Toasting:** Expect many toasts, pace yourself
- **Payment:** Host company pays
- **Gifts:** Not food — give before/after meal

### Chinese New Year

- **Dumplings:** Must eat (shape like ancient money)
- **Fish:** Must have, not finish (余 yú = surplus)
- **Restaurant bookings:** Many closed, others packed

---

*Last updated: February 2026*

### healthcare.md

# Beijing Healthcare Guide

> Navigating hospitals, insurance, and medical care in Beijing.

## Overview

Beijing has excellent medical facilities ranging from crowded public hospitals to world-class international clinics. Understanding the system and having proper insurance are essential.

---

## 🏥 Hospital Types

### Public Hospitals

| Level | Quality | Cost | English | Wait Time |
|-------|---------|------|---------|-----------|
| **Grade 3A (三甲)** | Highest | Low | Limited | Long (hours) |
| **Grade 3** | Good | Low | Minimal | Long |
| **Grade 2** | Decent | Very low | None | Moderate |
| **Community** | Basic | Minimal | None | Short |

### Private/International Hospitals

| Type | Quality | Cost | English | Wait Time |
|------|---------|------|---------|-----------|
| **International** | Excellent | Very high | Excellent | Short |
| **Private Chinese** | Good | High | Some | Short |
| **VIP wards (public)** | Good | Medium | Some | Moderate |

---

## 🌟 Recommended Hospitals

### International Hospitals (English-Speaking)

| Hospital | Location | Specialty | Notes |
|----------|----------|-----------|-------|
| **United Family** | Chaoyang, Shunyi | All | Top choice for expats |
| **Beijing United Family** | Jianguomen | Full-service | Central location |
| **Shunyi United Family** | Shunyi | Family focus | Near international schools |
| **Raffles Medical** | Multiple | General | Good for minor issues |
| **International SOS** | Sanlitun area | Emergency, general | 24-hour |
| **Vista Clinic** | Multiple | General | Walk-in friendly |

### Top Public Hospitals

| Hospital | Specialty | Location |
|----------|-----------|----------|
| **Peking Union (协和)** | Overall best | Dongcheng |
| **Beijing Hospital** | General, government | Dongcheng |
| **301 Hospital (军总)** | Military, VIP | Haidian |
| **Chaoyang Hospital** | Emergency | Chaoyang |
| **Tiantan Hospital** | Neurology | Fengtai |
| **Anzhen Hospital** | Cardiac | Chaoyang |
| **Tumor Hospital** | Oncology | Haidian |

### VIP/International Departments

Many top public hospitals have VIP or international wings:

| Hospital | VIP Wing | Notes |
|----------|----------|-------|
| **Peking Union** | International Medical | English, shorter waits |
| **Beijing Hospital** | VIP department | Better facilities |
| **Chaoyang Hospital** | International unit | 24h emergency |

---

## 💉 Common Medical Needs

### General Practice/Family Doctor

| Option | Cost per visit | Notes |
|--------|----------------|-------|
| International clinic | ¥1,000-2,500 | Full service |
| VIP public hospital | ¥300-800 | Good compromise |
| Regular public | ¥50-200 | Long waits, no English |

### Specialist Consultations

| Option | Cost | Booking |
|--------|------|---------|
| International | ¥1,500-3,000 | Direct booking |
| Public VIP | ¥500-1,200 | Online/phone |
| Public regular | ¥100-500 | Very difficult |

### Dental Care

| Clinic Type | Cleaning | Filling | Crown |
|-------------|----------|---------|-------|
| International | ¥800-1,500 | ¥1,000-2,500 | ¥5,000-12,000 |
| Private Chinese | ¥300-600 | ¥500-1,000 | ¥2,000-5,000 |
| Public | ¥100-300 | ¥200-500 | ¥1,000-3,000 |

**Recommended Dental:**
- SDM Dental (international)
- Arrail Dental (good quality)
- United Family Dental

### Eye Care

| Service | Cost Range |
|---------|------------|
| Eye exam (international) | ¥400-800 |
| Eye exam (optical shop) | ¥100-200 |
| Glasses | ¥500-3,000 |
| Contacts (monthly) | ¥200-500 |
| LASIK | ¥15,000-30,000 |

**Recommended:**
- Beijing Tongren Hospital (public, eye specialty)
- C-MER Eye Center (private)

---

## 🏨 Emergency Care

### Emergency Numbers

| Service | Number |
|---------|--------|
| Ambulance | 120 |
| Police | 110 |
| Fire | 119 |

**Note:** 120 operators speak limited English

### Emergency Hospitals

| Hospital | Notes |
|----------|-------|
| **United Family** | 24h, English, expensive |
| **International SOS** | 24h, expat-focused |
| **Chaoyang Hospital** | Good public ER |
| **Peking Union** | Best public, very busy |

### Emergency Protocol

1. **Minor:** Go to international clinic
2. **Serious:** Call 120 or taxi to nearest hospital
3. **Life-threatening:** Call 120, specify English if possible
4. **Contact embassy** if needed

---

## 💊 Pharmacies

### Types

| Type | Hours | English | Prescription |
|------|-------|---------|--------------|
| Chain pharmacies | 8am-10pm | No | Required for Rx |
| 24-hour pharmacies | 24h | No | Required for Rx |
| Hospital pharmacies | Business hours | Some | Best for Rx |
| International clinics | Varies | Yes | Convenient |

### Common Chains

| Chain | Notes |
|-------|-------|
| **Guoda (国大)** | Largest chain |
| **Yifeng (一丰)** | Common |
| **Tongrentang (同仁堂)** | Traditional medicine |

### Medicine Notes

- Many Western medications available
- Prescription rules stricter now
- Some medications (esp. controlled) unavailable
- Bring prescriptions from home with doctor's letter
- Check regulations before bringing medicine into China

---

## 🛡️ Health Insurance

### Types

| Type | Annual Cost | Coverage | Best For |
|------|-------------|----------|----------|
| **International** | ¥30,000-80,000 | Comprehensive | Long-term expats |
| **Local premium** | ¥10,000-30,000 | Good | Cost-conscious expats |
| **Basic local** | ¥3,000-8,000 | Limited | Budget option |
| **Travel insurance** | ¥2,000-5,000 | Short-term | Visitors |

### Major International Insurers

| Insurer | Notes |
|---------|-------|
| **Cigna** | Good network |
| **Bupa** | Global coverage |
| **Allianz** | Comprehensive |
| **Aetna** | Strong US connection |
| **MSH** | Popular in China |

### What to Look For

| Factor | Why Important |
|--------|---------------|
| **Direct billing** | Avoid upfront payment |
| **International hospitals** | United Family coverage |
| **Evacuation coverage** | Critical situations |
| **Pre-existing conditions** | Common exclusion |
| **Maternity** | Often separate rider |
| **Dental/vision** | Usually extra |

### Employer Insurance

Most employers provide:
- Basic coverage
- May only cover public hospitals
- Upgrade options usually available
- Check international clinic coverage

---

## 🤰 Maternity Care

### Options

| Facility | Cost (delivery) | Notes |
|----------|-----------------|-------|
| United Family | ¥80,000-150,000 | Top choice, English |
| American Hospital | ¥60,000-100,000 | Good option |
| Public VIP | ¥20,000-50,000 | Quality varies |
| Public regular | ¥5,000-15,000 | Crowded, no English |

### Prenatal Care

| Service | International | Public VIP |
|---------|---------------|------------|
| Standard checkup | ¥1,500-2,500 | ¥500-1,000 |
| Ultrasound | ¥500-1,000 | ¥200-400 |
| Blood tests | ¥500-1,500 | ¥200-500 |

### What to Expect

- Many expats choose international hospitals
- Book delivery room early (especially United Family)
- Epidural available but not universal
- C-section rates higher in China
- Confinement (坐月子) tradition common

---

## 🧠 Mental Health

### Services Available

| Service | Provider | Cost |
|---------|----------|------|
| Counseling | International clinics | ¥800-1,500/session |
| Psychiatry | International/public | ¥1,000-2,000+ |
| Online therapy | Various platforms | ¥300-800/session |

### Recommended Providers

| Provider | Notes |
|----------|-------|
| United Family | Comprehensive mental health |
| Beijing United Wellness | Psychiatry, therapy |
| Oasis International | Psychology services |
| Various expat therapists | WeChat/private practice |

### Cultural Considerations

- Mental health stigma still exists
- Therapy less common culturally
- Confidentiality important
- Expat-focused providers understand cross-cultural issues

---

## 💊 Traditional Chinese Medicine (TCM)

### Overview

TCM is widely practiced and officially supported:

| Treatment | What It Is |
|-----------|------------|
| **Acupuncture** | Needle therapy |
| **Cupping** | Suction cup therapy |
| **Moxibustion** | Heat therapy |
| **Herbal medicine** | Herbal prescriptions |
| **Tui na** | Medical massage |

### Where to Go

| Type | Notes |
|------|-------|
| **Tongrentang (同仁堂)** | Famous chain, herbal medicine |
| **Hospital TCM depts** | Combined with Western |
| **Private TCM clinics** | Varies in quality |

### Expat Experience

- Many expats find TCM helpful
- Especially for chronic conditions
- Quality varies significantly
- Consider reputable hospitals or referrals

---

## 📋 Navigating Public Hospitals

### Registration Process

1. **Arrive early** — 6-7 AM for popular hospitals
2. **Get registration number** — Machine or window (预约挂号)
3. **Pay registration fee** — ¥50-300 depending on doctor level
4. **Wait to be called** — Follow screen displays
5. **See doctor** — Brief consultation
6. **Get tests/prescriptions** — Pay, then do
7. **Return with results** — Same or next day

### Using Apps

| App | Function |
|-----|----------|
| **114 Guahao (挂号)** | Book appointments |
| **Hospital WeChat** | Individual hospital booking |
| **Alipay/WeChat** | Pay hospital bills |

### Tips

- Expert doctors (专家号) book out fast
- Morning slots are busiest
- Bring someone who speaks Chinese
- Be prepared for direct communication style
- Keep all receipts for insurance

---

## 📱 Health Apps

| App | Use |
|-----|-----|
| **Ping An Good Doctor** | Online consultations |
| **JD Health** | Pharmacy delivery |
| **WeDoctor** | Appointments, consultations |
| **Hospital WeChat accounts** | Booking, results |

---

## 💡 Healthcare Tips

1. **Get insurance first** — Before you need it
2. **Find your hospital** — Know where you'd go in emergency
3. **Keep records** — Medical history, prescriptions
4. **Register with clinic** — Establish relationship
5. **Learn basic medical Chinese** — Or keep phrases saved
6. **Bring medications** — With prescription documentation
7. **International clinic for serious** — Worth the cost
8. **Public for simple issues** — If language not barrier

---

*Last updated: February 2026*

### lifestyle.md

# Beijing Expat Lifestyle Guide

> Social life, entertainment, fitness, and quality of life in Beijing.

## Overview

Beijing offers rich cultural experiences, vibrant nightlife, and growing expat communities. Quality of life depends heavily on neighborhood choice, Chinese language ability, and willingness to adapt.

---

## 🎭 Entertainment & Culture

### Museums & Galleries

| Venue | Type | Cost | Notes |
|-------|------|------|-------|
| **National Museum** | History | Free | World-class Chinese history |
| **Capital Museum** | History | Free | Beijing-focused |
| **798 Art District** | Contemporary | Free/varies | Many galleries |
| **UCCA** | Contemporary | ¥100 | Top art center |
| **Palace Museum (Forbidden City)** | Imperial | ¥60 | Book ahead |
| **National Art Museum** | Fine art | ¥20 | Chinese art |

### Performing Arts

| Venue | Type | Notes |
|-------|------|-------|
| **NCPA (Egg)** | Opera, symphony | World-class venue |
| **Liyuan Theatre** | Peking Opera | Tourist-friendly |
| **Chaoyang Theatre** | Acrobatics | Impressive shows |
| **Beijing Concert Hall** | Classical | Good acoustics |
| **Various hutong venues** | Jazz, indie | Intimate settings |

### Cinema

| Type | Notes |
|------|-------|
| **Chinese films** | Local releases |
| **International (dubbed)** | Usually in Chinese |
| **IMAX** | Multiple locations |
| **Expat screenings** | Occasional English events |

---

## 🍺 Nightlife

### Bar Scene

| Area | Vibe | Best For |
|------|------|----------|
| **Sanlitun** | International, upscale | Expats, professionals |
| **Wudaokou** | Student, cheap | Young crowd, students |
| **Gulou** | Hipster, dive bars | Alternative scene |
| **Houhai** | Touristy, lakeside | Date nights, views |
| **CBD** | Hotel bars | Business entertaining |

### Notable Bars

| Bar | Style | Location |
|-----|-------|----------|
| **Janes + Hooch** | Speakeasy | Sanlitun |
| **Great Leap Brewing** | Craft beer | Multiple |
| **Slow Boat** | Craft beer | Sanlitun |
| **D Lounge** | Cocktails | Sanlitun |
| **Mesh (W Hotel)** | Rooftop | CBD |

### Clubs

| Club | Style | Notes |
|------|-------|-------|
| **Vics** | Mainstream | Gongti area |
| **Lantern** | Electronic | Sanlitun |
| **Dada** | Underground | Gulou |
| **Mix** | Mainstream | Gongti |

### Nightlife Tips

- Peak time: 11 PM – 3 AM
- Dress codes at upscale venues
- Cover charges: ¥50-200 (includes drinks sometimes)
- Drinks: ¥30-80 beer, ¥60-120 cocktails
- WeChat/Alipay for payment

---

## 💪 Fitness & Sports

### Gyms

| Type | Cost (¥/month) | Notes |
|------|----------------|-------|
| Chain gyms | 200-500 | Will Gym, Liking Fit |
| Mid-range | 500-1,000 | Better equipment |
| Premium | 1,000-3,000 | Equinox-level |
| Hotel gyms | 5,000-15,000/year | Kerry, Ritz |

### Popular Activities

| Activity | Where | Cost |
|----------|-------|------|
| Running | Olympic Forest Park, parks | Free |
| Cycling | Bike lanes, parks | Bike share ¥1-2 |
| Swimming | Hotel pools, public pools | ¥50-150/session |
| Yoga | Studios throughout | ¥100-200/class |
| CrossFit | Several boxes | ¥500-1,000/month |
| Tennis | Various courts | ¥100-300/hour |
| Golf | Courses outside city | ¥500-2,000/round |
| Skiing | Nearby resorts (winter) | ¥300-500/day |

### Sports Leagues

| Sport | Organization |
|-------|--------------|
| **Ultimate Frisbee** | Beijing Ultimate |
| **Rugby** | Beijing Devils, etc. |
| **Football (Soccer)** | Various leagues |
| **Basketball** | Pickup and leagues |
| **Hash House Harriers** | Running + social |

### Outdoor Activities

| Activity | Where |
|----------|-------|
| **Hiking** | Western Hills, Great Wall |
| **Camping** | Outside Beijing |
| **Rock climbing** | Indoor + outdoor |
| **Winter sports** | Nanshan, Wanlong |

---

## 👥 Social Life & Community

### Expat Organizations

| Group | Focus |
|-------|-------|
| **InterNations** | Professional networking |
| **Internations Beijing** | Events, groups |
| **Various chambers of commerce** | Business networking |
| **Country-specific clubs** | National communities |
| **University alumni** | School networks |

### Where to Meet People

| Venue/Activity | Type |
|----------------|------|
| **Workplace** | Natural network |
| **Sports leagues** | Active community |
| **Language exchange** | Meet locals |
| **Hobby groups** | Shared interests |
| **Expat events** | The Beijinger, etc. |
| **Volunteer organizations** | Give back |

### Common Expat Activities

| Activity | Notes |
|----------|-------|
| **Brunch** | Weekend social ritual |
| **Happy hours** | Weekday networking |
| **Trivia nights** | Regular at various bars |
| **Cultural events** | Museums, performances |
| **Travel** | Weekend trips |
| **Festivals** | Local and international |

### Dating

| App | Notes |
|-----|-------|
| **Tantan** | Chinese Tinder |
| **Momo** | Social/dating |
| **Tinder** | Needs VPN, fewer locals |
| **Bumble** | Needs VPN, expat-heavy |
| **The Beijinger** | Dating events |

---

## 🛍️ Shopping

### Malls

| Mall | Location | Type |
|------|----------|------|
| **Taikoo Li Sanlitun** | Sanlitun | Lifestyle, fashion |
| **China World Mall** | CBD | Luxury |
| **SKP** | CBD | Luxury (biggest in China) |
| **Parkview Green** | Sanlitun | Art + shopping |
| **Solana** | Chaoyang | Family, entertainment |
| **Indigo** | Jiuxianqiao | Mid-range |

### Markets

| Market | What | Notes |
|--------|------|-------|
| **Silk Market (秀水街)** | Clothes, souvenirs | Bargaining required |
| **Pearl Market (红桥)** | Pearls, electronics | Bargaining required |
| **Panjiayuan** | Antiques, crafts | Weekend best |
| **Sanyuanli Market** | Food, local goods | Authentic |

### Online Shopping

| Platform | Best For |
|----------|----------|
| **Taobao** | Everything |
| **JD.com** | Electronics, authentic |
| **Tmall** | Brands |
| **Pinduoduo** | Deals |

---

## 🌳 Parks & Green Space

### Major Parks

| Park | Features | Cost |
|------|----------|------|
| **Olympic Forest Park** | Running, cycling | Free |
| **Chaoyang Park** | Events, boating | ¥5 |
| **Beihai Park** | Historic, boat | ¥10-20 |
| **Ritan Park** | Embassy area, morning exercise | Free |
| **Temple of Heaven Park** | Morning activities | ¥15-35 |
| **Summer Palace** | Imperial garden | ¥30-60 |
| **Fragrant Hills** | Hiking, fall colors | ¥10 |

### Escape from the City

| Destination | Distance | Activity |
|-------------|----------|----------|
| **Great Wall sections** | 1-2h | Hiking |
| **Miyun Reservoir** | 1.5h | Water activities |
| **Huairou** | 1.5h | Mountains |
| **Chengde** | 3h | Imperial resort |
| **Grasslands** | 4h | Mongolia feel |

---

## 🐕 Pet Ownership

### Dogs

| Aspect | Reality |
|--------|---------|
| **Registration** | Required, size limits in some areas |
| **Breed restrictions** | Some breeds banned in central Beijing |
| **Apartments** | Check building rules |
| **Walking** | Leash laws, designated times |
| **Vets** | International and local available |

### Recommended Vets

| Clinic | Location | Notes |
|--------|----------|-------|
| **ICVS** | Multiple | International standard |
| **Pet Animal Hospital** | Multiple | Reliable |
| **New Century** | Chaoyang | Good reputation |

### Pet Services

| Service | Cost |
|---------|------|
| Dog walking | ¥30-80/walk |
| Grooming | ¥100-300 |
| Boarding | ¥100-300/night |
| Training | ¥200-500/session |

---

## 🍳 Domestic Help

### Types

| Role | Monthly (¥) | Notes |
|------|-------------|-------|
| **Full-time ayi (helper)** | 5,000-8,000 | Live-out |
| **Live-in ayi** | 4,000-7,000 | + room/board |
| **Part-time cleaning** | 40-80/hour | Flexible |
| **Nanny (yuesao)** | 8,000-20,000 | Newborn specialist |
| **Driver** | 6,000-10,000 | Full-time |

### Finding Help

| Source | Notes |
|--------|-------|
| **Word of mouth** | Best quality |
| **Agencies** | Vetted, higher fees |
| **58.com** | Direct hiring |
| **WeChat groups** | Expat recommendations |

### Employment Tips

- Written contract recommended
- Social insurance technically required
- Clear expectations on duties
- Language may be a barrier
- References important

---

## 🧘 Work-Life Balance

### Reality Check

| Aspect | Reality |
|--------|---------|
| **Work culture** | Long hours common |
| **Commute** | Can be significant |
| **Pollution days** | Affects outdoor activities |
| **Winter darkness** | Early sunset |
| **Social pressure** | 996 culture exists |

### Maintaining Balance

| Strategy | Notes |
|----------|-------|
| **Live near work** | Reduce commute stress |
| **Air purifier** | Essential for home |
| **Indoor activities** | For bad air days |
| **Regular exercise** | Gyms, home workouts |
| **Social commitments** | Schedule intentionally |
| **Travel** | Regular escapes |

---

## 💡 Quality of Life Tips

1. **Learn Chinese** — Opens up so much more
2. **Find your neighborhood** — Where you live matters
3. **Build routines** — Gym, activities, social
4. **Embrace chaos** — Beijing is intense
5. **Get out of expat bubble** — Sometimes
6. **Maintain outside connections** — VPN for video calls
7. **Plan indoor activities** — For pollution days
8. **Take breaks** — Visit other cities, home
9. **Find your people** — Community matters
10. **Stay curious** — Always more to discover

---

*Last updated: February 2026*

### local.md

# Beijing Local Services Guide

> Last updated: February 2026 | Banking, SIM cards, apps, and daily life essentials

## Overview

Setting up daily life in Beijing requires navigating a parallel digital ecosystem. Google, Facebook, and Western apps don't work. WeChat is EVERYTHING. This guide covers essential setup for daily life.

---

## 📱 Mobile/SIM Cards

### Carriers

| Carrier | Coverage | Expat-Friendly | Notes |
|---------|----------|----------------|-------|
| **China Mobile** | Best | Medium | Largest network |
| **China Unicom** | Good | Best | Better for foreigners |
| **China Telecom** | Good | Medium | Third option |

### Getting a SIM Card

**Requirements:**
- Passport
- Local address (hotel OK initially)
- Sometimes proof of residence

**Where:**
- Official carrier stores (recommended)
- Airport arrival halls
- Electronics stores

**Process:**
1. Go to carrier store with passport
2. Choose plan
3. Biometric registration (face scan)
4. Pay and activate
5. Takes 15-30 minutes

### Typical Plans

| Plan Type | Data | Cost (¥/month) | Notes |
|-----------|------|----------------|-------|
| Basic | 5GB | 50-80 | Enough for light use |
| Standard | 10-20GB | 80-150 | Most common |
| Heavy use | 30-50GB | 150-250 | Video streaming |
| Unlimited* | "Unlimited" | 200-400 | Throttled after limit |

*"Unlimited" usually means speed throttled after 20-40GB

### eSIM Options

- Some phones support eSIM
- Can pre-order before arrival
- Airalo, Holafly offer China eSIMs
- Coverage may be limited

---

## 💰 Banking

### Opening a Bank Account

**Required Documents:**
- Passport
- Valid visa (work visa for some features)
- Local phone number
- Proof of address (rental contract)
- Some banks require employment proof

**Recommended Banks:**

| Bank | English Support | Mobile App | ATM Network |
|------|-----------------|------------|-------------|
| **Bank of China** | Best | Good | Excellent |
| **ICBC** | Good | Good | Excellent |
| **China Merchants** | Medium | Excellent | Good |
| **HSBC (Expat)** | Excellent | Good | Limited |

### Bank Account Process

1. Go to main branch (not sub-branch)
2. Take a queue number
3. Fill forms (bring Chinese speaker if possible)
4. Submit documents
5. Receive debit card same day or wait 1-2 weeks
6. Set up mobile banking

### Mobile Banking Setup

1. Download bank's app
2. Link to your account
3. Set up passwords/PINs
4. Verify via SMS
5. Link to WeChat/Alipay

**Note:** Some apps are Chinese-only, use translation

### ATM Tips

- Most ATMs accept international cards
- Bank of China/ICBC best for foreign cards
- Daily withdrawal limit: ~¥10,000-20,000
- Notify home bank before arrival
- Fees: ¥15-30 per withdrawal + home bank fees

---

## 💳 Mobile Payment

### WeChat Pay Setup

**For Foreigners (2024+ updates):**

1. Download WeChat
2. Verify with phone number (any country)
3. Go to "Me" → "Services" → "Wallet"
4. Add international credit card (Visa/Mastercard)
5. Complete identity verification (passport photo)
6. May need to verify via video call

**Limitations:**
- Daily limits lower than Chinese users
- Some features restricted
- Must re-verify periodically

### Alipay Tour Pass

**For short-term visitors:**

1. Download Alipay
2. Use "Tour Pass" feature (prominent on home)
3. Load money from international card
4. Valid for 90 days
5. Maximum ¥10,000 balance

### Which to Use?

| Use Case | Recommendation |
|----------|----------------|
| Restaurants | Either |
| Street vendors | WeChat more common |
| Online shopping | Alipay |
| Utilities | Either |
| Mini-programs | WeChat |
| Social features | WeChat |

### Payment Reality

- 99% of merchants accept mobile payment
- Cash increasingly difficult (some refuse)
- Cards only at major hotels/malls
- Always keep backup payment method

---

## 📲 Essential Apps

### Must-Have Apps

| App | Chinese | Purpose | English? |
|-----|---------|---------|----------|
| **WeChat** | 微信 | Everything — chat, pay, life | Yes |
| **Alipay** | 支付宝 | Payments, services | Yes |
| **DiDi** | 滴滴 | Ride-hailing | Yes |
| **Baidu Maps** | 百度地图 | Navigation | Limited |
| **Amap** | 高德地图 | Navigation | Yes |
| **Meituan** | 美团 | Food delivery, services | Limited |
| **Eleme** | 饿了么 | Food delivery | Limited |
| **Taobao** | 淘宝 | Online shopping | Limited |
| **JD.com** | 京东 | Online shopping | Yes |
| **Dianping** | 大众点评 | Restaurant reviews | Limited |

### VPN Apps (Download BEFORE Arrival)

| VPN | Notes |
|-----|-------|
| **ExpressVPN** | Reliable, pricey |
| **Astrill** | Good for China |
| **NordVPN** | Sometimes blocked |
| **Surfshark** | Budget option |

**Critical:** Cannot download most VPNs inside China

### Communication (Behind the Wall)

| Blocked | Alternative |
|---------|-------------|
| WhatsApp | WeChat |
| Google | Baidu |
| Gmail | WeChat, Chinese email |
| Google Maps | Baidu Maps, Amap |
| YouTube | Bilibili, Youku |
| Facebook | Weibo |
| Instagram | Xiaohongshu (RED) |
| Twitter | Weibo |

---

## 🏠 Housing Apps

### Finding Apartments

| Platform | Type | English | Notes |
|----------|------|---------|-------|
| **Lianjia (贝壳)** | All | No | Largest, most listings |
| **Ziroom (自如)** | Managed rentals | No | Quality controlled |
| **SmartShanghai Beijing** | Expat listings | Yes | Fewer options |
| **The Beijinger classifieds** | Expat | Yes | Good for shared housing |
| **WeChat groups** | Peer-to-peer | Mixed | Ask expat community |

### Rental Agents

- Agents are common and expected
- Fee: Usually 1 month rent
- Always verify apartment matches listing
- Check heating, water pressure, internet

---

## 🍽️ Food & Delivery Apps

### Food Delivery

| App | Coverage | Speed | English |
|-----|----------|-------|---------|
| **Meituan (美团)** | Best | Fast | Limited |
| **Eleme (饿了么)** | Good | Fast | Limited |
| **Sherpa's** | Expat areas | Medium | Yes |

### Groceries

| App | Type | Notes |
|-----|------|-------|
| **Meituan Maicai** | Groceries | Next-day delivery |
| **Dingdong Maicai** | Groceries | Same-day |
| **Freshippo (盒马)** | Premium groceries | Alibaba's supermarket |
| **JD Fresh** | Groceries | Good quality |
| **Taobao** | Everything | Longer delivery |

### Restaurant Discovery

| App | Use |
|-----|-----|
| **Dianping (大众点评)** | Chinese Yelp — reviews, booking |
| **WeChat mini-programs** | Many restaurants have own |
| **The Beijinger** | Expat restaurant guides |
| **Tripadvisor** | Tourist-focused (needs VPN) |

---

## 🏥 Healthcare Apps

### Hospital Appointment Booking

| App | Use |
|-----|-----|
| **114 (挂号)** | Public hospital appointments |
| **Hospital WeChat accounts** | Individual hospital booking |
| **Ping An Good Doctor** | Online consultation |

### Pharmacy

- Pharmacies everywhere, often 24-hour
- Basic medicines available without prescription
- Prescription drugs require hospital prescription
- Apps: Meituan, JD Health for delivery

---

## 💼 Work & Business

### Office Tools (China Alternatives)

| Blocked | China Alternative |
|---------|-------------------|
| Google Workspace | WPS Office, Feishu |
| Slack | Feishu, DingTalk |
| Zoom | Tencent Meeting, VooV |
| Dropbox | Baidu Pan, WeTransfer |
| Notion | Wolai, Feishu Docs |

### Business Registration

For business setup, see `business.md`

---

## 📫 Mail & Shipping

### Receiving Packages

- **Address format:** Province → City → District → Street → Building → Apt
- **Chinese address:** Essential for delivery
- **Phone number:** Courier will call
- **Timing:** Usually same-day to 2 days within China

### International Shipping

| Service | Speed | Cost | Notes |
|---------|-------|------|-------|
| **China Post** | Slow | Cheap | Track via 17track |
| **SF Express** | Fast | Medium | Best domestic |
| **DHL/FedEx/UPS** | Fast | Expensive | Documents |
| **Taobao logistics** | Varies | Cheap | For purchases |

### Receiving International Mail

- Can take 2-4 weeks
- Customs inspection possible
- Some items restricted (books, electronics may be inspected)
- Track via China Post

---

## 🔌 Utilities

### Electricity & Gas

- Pre-paid system
- Top up via WeChat/Alipay
- Scan meter → WeChat mini-program → Pay
- Keep topped up — electricity cuts off when empty

### Water

- Usually included in rent or building fee
- If separate, same pre-paid system

### Internet

| Provider | Notes |
|----------|-------|
| **China Telecom** | Reliable |
| **China Unicom** | Good for gaming |
| **China Mobile** | Good coverage |

**Setup:**
1. Choose provider
2. Technician visits (1-3 days)
3. Router installed
4. Pay monthly via app

**Speed:** 100-500 Mbps common, ¥100-200/month

---

## 🧹 Home Services

### Cleaning

| Service | Cost | Notes |
|---------|------|-------|
| **Hourly cleaner** | ¥40-80/hour | Book via Meituan, 58.com |
| **Deep clean** | ¥200-500 | Occasional |
| **Ayi (monthly)** | ¥3,000-6,000 | Regular helper |

### Repairs

| Service | Where | Notes |
|---------|-------|-------|
| **Plumber** | Building management, Meituan | ¥50-200 |
| **Electrician** | Building management | ¥50-200 |
| **Locksmith** | Street, Meituan | ¥50-150 |
| **AC repair** | Brand service, Meituan | ¥100-300 |

### Laundry

- Most apartments have washing machines
- Laundry services: Meituan, building services
- Dry cleaning: ¥20-50 per item

---

## 🛒 Online Shopping

### Major Platforms

| Platform | Best For | Speed | Price |
|----------|----------|-------|-------|
| **Taobao** | Everything | 2-5 days | Cheapest |
| **JD.com** | Electronics, quality | 1-2 days | Medium |
| **Pinduoduo** | Deals, budget | 3-7 days | Cheapest |
| **Tmall** | Brands, quality | 2-4 days | Medium |
| **Xiaohongshu** | Fashion, beauty | 2-5 days | Premium |

### Shopping Tips

- Use translation apps for Taobao
- Check reviews (星 = stars)
- 7-day return policy standard
- Payment via Alipay (Taobao) or WeChat

---

## 📞 Communication Tips

### Calling Home

| Method | Notes |
|--------|-------|
| **VPN + WhatsApp/FaceTime** | Free, needs VPN |
| **WeChat voice/video** | Free, works without VPN |
| **Local SIM international** | Expensive |
| **Google Voice + VPN** | Cheap calls |

### Local Communication

- **WeChat:** Everyone uses it
- **Phone calls:** Increasingly rare
- **Email:** Not common for personal use
- **SMS:** Only for verification codes

---

*Last updated: February 2026*

### neighborhoods-choosing.md

# How to Choose Your Beijing Neighborhood

> Last updated: February 2026 | A decision framework for finding the right area

---

## Step 1: What's Your Priority?

### The Big Trade-offs

| If You Want... | Accept... | Best Areas |
|----------------|-----------|------------|
| **Nightlife/Social** | Small apartments, higher rent | Sanlitun, Wudaokou |
| **Space/Villa** | Long commute, car needed | Shunyi |
| **Tech jobs nearby** | Far from center | Zhongguancun, Shangdi |
| **History/Culture** | Old buildings, less convenient | Dongcheng, Xicheng |
| **Budget** | Long commute | Tongzhou, Changping |
| **International schools** | Isolation, car needed | Shunyi |
| **Everything central** | High rent, small space | Sanlitun, CBD |

---

## Step 2: Who Are You?

### Single Professional

**Priorities:** Social life, convenience, networking
**Budget:** ¥6,000-15,000/month

| Recommendation | Why |
|---------------|-----|
| **Sanlitun** (first choice) | Best nightlife, international, easy to make friends |
| **Zhongguancun** (tech) | If working in tech, save money, tech networking |
| **Dongcheng** (culture) | Unique experience, hutong cafes, cheaper than Sanlitun |
| **Wudaokou** (budget) | Cheapest with social scene, young crowd |

**Avoid:** Shunyi (boring), Changping (too far)

### Couple (No Kids)

**Priorities:** Balance of lifestyle and space
**Budget:** ¥10,000-25,000/month

| Recommendation | Why |
|---------------|-----|
| **Sanlitun** | Great restaurants, social scene, modern apartments |
| **Chaoyang Park** | Green space, more room, still convenient |
| **Houhai/Xicheng** | Romantic, lakeside, unique character |
| **CBD perimeter** | Modern buildings, good transit, date-night options |

**Avoid:** Wudaokou (too young), Changping (isolated)

### Family (Young Children)

**Priorities:** Space, schools, safety, parks
**Budget:** ¥20,000-50,000/month

| Recommendation | Why |
|---------------|-----|
| **Shunyi** (first choice) | Best international schools, villas, family community |
| **Chaoyang Park** | Balance of central and family-friendly |
| **Tongzhou** (budget) | New apartments, space, lower cost |

**Avoid:** Dongcheng/hutongs (small), Sanlitun (noisy), Wudaokou (students)

### Family (Teenagers)

**Priorities:** Schools, some independence for kids, activities
**Budget:** ¥25,000-60,000/month

| Recommendation | Why |
|---------------|-----|
| **Shunyi** | High school options, sports facilities |
| **Chaoyang** (near schools) | Some central international schools |

**Note:** Teenagers in Shunyi often feel isolated — consider if they need city access

### Student

**Priorities:** Budget, proximity to university, social life
**Budget:** ¥3,000-8,000/month

| Recommendation | Why |
|---------------|-----|
| **Wudaokou** | Heart of student life, cheap, fun |
| **Near your university** | Obvious |
| **Zhongguancun** | If PKU/Tsinghua area |

### Remote Worker

**Priorities:** Good internet, cafes, quality of life
**Budget:** Varies

| If You Want... | Choose... |
|----------------|-----------|
| Social + cafes | Sanlitun, Nanluoguxiang |
| Budget + nature | Western Hills, outer Changping |
| Tech scene | Zhongguancun |
| Unique experience | Hutong, courtyard living |

### Retiree

**Priorities:** Calm, parks, healthcare access, budget
**Budget:** Varies

| Recommendation | Why |
|---------------|-----|
| **Chaoyang Park area** | Parks, hospital access, quiet |
| **Houhai/Xicheng** | Beautiful, peaceful, traditional |
| **Shunyi** (with family) | Space, clean air |

---

## Step 3: Match Your Work Location

### Where Do You Work?

| Work Area | Live In | Commute |
|-----------|---------|---------|
| **CBD (Guomao)** | CBD, Sanlitun, Dongzhimen | <30 min |
| **Sanlitun area** | Sanlitun, Liangmaqiao | Walking |
| **Zhongguancun/Tech** | Zhongguancun, Wudaokou | <30 min |
| **Shangdi (ByteDance)** | Xierqi, Zhongguancun | <30 min |
| **Shunyi (schools)** | Shunyi | In area |
| **Anywhere (remote)** | Your preference | N/A |

### Commute Time Matrix

| From/To | CBD | Sanlitun | Zhongguancun | Shunyi |
|---------|-----|----------|--------------|--------|
| **CBD** | — | 20 min | 45 min | 60 min |
| **Sanlitun** | 20 min | — | 40 min | 45 min |
| **Zhongguancun** | 45 min | 40 min | — | 60 min |
| **Dongcheng** | 15 min | 25 min | 35 min | 70 min |
| **Tongzhou** | 50 min | 55 min | 70 min | 80 min |
| **Shunyi** | 60 min | 45 min | 60 min | — |

*Times are by metro during normal hours. Rush hour adds 20-50%.*

---

## Step 4: Budget Reality Check

### What You Get for Your Money

| Monthly Rent | What You Get |
|--------------|--------------|
| **¥4,000-6,000** | Studio or shared apartment, outer areas or Wudaokou |
| **¥6,000-10,000** | 1BR in decent area, or 2BR in budget area |
| **¥10,000-15,000** | Good 1BR in prime area, or 2BR in good area |
| **¥15,000-25,000** | Nice 2BR central, or 3BR in good area |
| **¥25,000-40,000** | Luxury apartment or small villa (Shunyi) |
| **¥40,000+** | Premium villa or courtyard home |

### Hidden Costs

| Item | Cost |
|------|------|
| Agent fee | 1 month rent |
| Deposit | 2-3 months rent |
| Utilities | ¥300-800/month |
| Internet | ¥100-200/month |
| Parking | ¥500-2,000/month |
| Community fee | ¥200-500/month |

---

## Step 5: Quality of Life Factors

### Air Quality by Area

| Area | AQI Rating | Notes |
|------|-----------|-------|
| Shunyi | Better | More suburban |
| Western Hills | Best | Mountains, trees |
| Chaoyang Park | Better | Park effect |
| CBD | Average | Traffic pollution |
| Dongcheng | Average | Central |
| Tongzhou | Better | Less traffic |

**Reality:** AQI varies day-to-day regardless of area. Air purifier essential everywhere.

### Walkability

| Area | Score | Notes |
|------|-------|-------|
| Dongcheng hutongs | ⭐⭐⭐⭐⭐ | Car-free alleys |
| Sanlitun | ⭐⭐⭐⭐⭐ | Everything nearby |
| Houhai | ⭐⭐⭐⭐⭐ | Lakeside walking |
| CBD | ⭐⭐⭐⭐ | Connected but car-heavy |
| Zhongguancun | ⭐⭐⭐⭐ | Near metro |
| Shunyi | ⭐ | Car required |

### English Support

| Area | Level | Notes |
|------|-------|-------|
| Sanlitun | High | Expat hub |
| Shunyi | High | International community |
| CBD | Medium-High | Business English |
| Wudaokou | Medium | Student English |
| Dongcheng | Low-Medium | Tourist English only |
| Tongzhou | Low | Local community |

---

## Step 6: Final Checklist

Before deciding, visit the area and check:

### Must Check
- [ ] Commute to work (do a test run at rush hour)
- [ ] Metro stations (walk to nearest one)
- [ ] Supermarkets (where will you shop?)
- [ ] Restaurants (what's nearby for lazy nights?)
- [ ] Building condition (heating, water pressure, noise)
- [ ] Internet speed (test with VPN on)

### Nice to Check
- [ ] Hospitals/clinics nearby
- [ ] Parks/exercise options
- [ ] Community vibe (walk around different times)
- [ ] Foreigner-friendly restaurants
- [ ] Laundry options
- [ ] Delivery coverage (Meituan, Eleme)

---

## Common Mistakes

### 1. Choosing Shunyi When You're Single
Unless you have kids in school, Shunyi is isolating for singles/couples. You'll spend ¥200+ DiDi to go anywhere fun.

### 2. Underestimating Commute
"45 minutes" becomes 90 during rush hour or rain. Test your commute at 8:30 AM.

### 3. Picking Based on Price Only
Cheapest rent + 2 hours commuting = expensive in time and mental health.

### 4. Not Visiting First
Photos lie. Buildings differ floor-to-floor. Always visit in person.

### 5. Ignoring Heating
Old buildings in Dongcheng can be freezing in winter. Check heating type before signing.

### 6. Expat Bubble Trap
Living only in Sanlitun/Shunyi means missing the real Beijing. Consider balance.

---

## Quick Decision Tree

```
Do you have school-age children?
├── YES → Shunyi (or Chaoyang if want central)
└── NO
    └── Do you work in tech (Haidian)?
        ├── YES → Zhongguancun or Wudaokou
        └── NO
            └── Do you prioritize nightlife/social?
                ├── YES → Sanlitun
                └── NO
                    └── Do you prioritize culture/history?
                        ├── YES → Dongcheng or Xicheng
                        └── NO
                            └── Do you prioritize budget?
                                ├── YES → Tongzhou or Changping
                                └── NO → CBD or Chaoyang Park
```

---

## Summary Recommendations

| Profile | First Choice | Second Choice |
|---------|--------------|---------------|
| Single professional | Sanlitun | Zhongguancun |
| Young couple | Sanlitun | Chaoyang Park |
| Family (int'l school) | Shunyi | — |
| Family (budget) | Tongzhou | Chaoyang outer |
| Student | Wudaokou | Near university |
| Tech worker | Zhongguancun | Wudaokou |
| Culture lover | Dongcheng | Houhai |
| Remote worker | Sanlitun | Dongcheng |
| Budget max | Changping | Tongzhou |

---

*Last updated: February 2026*

### neighborhoods-downtown.md

# Beijing Downtown Districts: CBD, Sanlitun & Chaoyang

> Last updated: February 2026 | Currency: ¥1 CNY ≈ $0.14 USD

---

## Overview

Chaoyang District is Beijing's largest and most international district, home to most embassies, multinational companies, and the expat social scene. This guide covers the main areas where professionals and families live.

---

## 🏢 CBD (Central Business District / Guomao)

### Character
The financial and business heart of Beijing. Skyscrapers, corporate headquarters, luxury malls (China World), and the iconic CCTV building. Modern, efficient, but somewhat sterile.

### Who Lives Here
- Business executives
- Finance professionals
- Short-term corporate assignees
- Young professionals in new towers

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 7,000-10,000 | Rare, mostly in older buildings |
| 1BR | 10,000-18,000 | Standard expat apartment |
| 2BR | 15,000-30,000 | Family-sized, varies by tower |
| 3BR | 25,000-45,000 | Luxury apartments |
| Serviced | 25,000-60,000 | Oakwood, Ascott, etc. |

### Key Compounds/Buildings

| Building | Type | Price Range | Notes |
|----------|------|-------------|-------|
| **Central Park** | Luxury | 15,000-40,000 | Prime location, best facilities |
| **Park Avenue** | High-end | 12,000-35,000 | Close to Ritan Park |
| **Fortune Heights** | Luxury | 18,000-50,000 | Near embassies |
| **Jianwai SOHO** | Modern | 8,000-18,000 | Younger crowd, trendy |
| **Twin Towers** | Mid-range | 7,000-15,000 | Affordable for CBD |

### Pros ✅
- Best metro connectivity (Lines 1, 10, 14)
- Walking distance to major offices
- Luxury shopping (China World, SKP)
- Modern apartments, good management
- Many restaurants and conveniences

### Cons ❌
- Expensive
- Soulless, no neighborhood character
- Terrible traffic (especially Guomao intersection)
- Can feel isolating — more "living in a mall"
- Limited green space

### Best For
- Business travelers on corporate packages
- Professionals who work in CBD
- Those who value convenience over character

### Transport
- **Metro:** Lines 1, 10, 14 (Guomao, Dawang Road, Jintaixizhao)
- **Airport:** 40 min by car/DiDi, Airport Express nearby (Dongzhimen)
- **Walking:** Very walkable within CBD, connected via underground

---

## 🎉 Sanlitun

### Character
Beijing's most international, vibrant neighborhood. Taikoo Li shopping complex, embassy area, bars, clubs, restaurants of every cuisine. This is where expats socialize, shop, and party. Can feel like you're not in China.

### Who Lives Here
- Young expat professionals
- Embassy staff
- Creative industry workers
- Lifestyle-focused residents
- International school teachers

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 6,000-9,000 | Limited stock |
| 1BR | 9,000-15,000 | Standard range |
| 2BR | 14,000-25,000 | Couples, small families |
| 3BR | 22,000-40,000 | Larger families |
| Courtyard | 30,000-80,000 | Rare, renovated siheyuan |

### Key Compounds/Buildings

| Building | Type | Price Range | Notes |
|----------|------|-------------|-------|
| **Sanlitun SOHO** | Modern | 8,000-20,000 | Heart of action, noisy |
| **Gongti North apartments** | Varied | 10,000-25,000 | Near Workers' Stadium |
| **The First** | Luxury | 18,000-45,000 | High-end, central |
| **Ocean Express** | Mid-range | 8,000-15,000 | Good value |
| **Sanlitun diplomatic** | High-end | 15,000-35,000 | Embassy area, secure |

### Pros ✅
- Best nightlife in Beijing
- Incredible dining variety (every cuisine)
- Most English-friendly area
- Great shopping (Taikoo Li, The Place)
- Active expat community, easy to make friends
- Good metro access (Line 10, Airport Express nearby)

### Cons ❌
- Expensive
- Can be noisy (especially near bars)
- Tourist crowds on weekends
- "Expat bubble" — less authentically Chinese
- Some older buildings with inconsistent quality

### Best For
- Single professionals
- Couples without kids
- Those who want active social life
- First-time expats adjusting to Beijing

### Nightlife Zones

| Area | Vibe | Notes |
|------|------|-------|
| **Taikoo Li** | Upscale, shopping | Apple Store area, cafes |
| **Bar Street (South)** | Clubs, late night | Loud, younger crowd |
| **Gongti (Workers' Stadium)** | Super clubs | Beijing's biggest clubs |
| **North Sanlitun** | Chill bars, restaurants | More relaxed scene |

### Transport
- **Metro:** Line 10 (Tuanjiehu), Airport Express at Sanyuanqiao
- **Walking:** Very walkable neighborhood
- **Buses:** Many options, but DiDi usually easier

---

## 🌳 Chaoyang Park Area

### Character
A greener alternative to CBD with Beijing's largest park. Mix of local Chinese and expats, more residential feel, good for families who want urban convenience with outdoor space.

### Who Lives Here
- Expat families (younger children)
- Professionals wanting park lifestyle
- Mixed local/international community
- Pet owners

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| 1BR | 8,000-14,000 | Good apartments available |
| 2BR | 12,000-22,000 | Family-friendly |
| 3BR | 18,000-35,000 | Larger families |
| Villa/House | 35,000-80,000 | Rare in this area |

### Key Compounds

| Building | Type | Price Range | Notes |
|----------|------|-------------|-------|
| **Palm Springs** | Family | 15,000-30,000 | International school buses |
| **Park No. 1** | Luxury | 20,000-45,000 | Direct park access |
| **Shine City** | Mid-range | 10,000-20,000 | Good value |
| **Seasons Park** | Family | 12,000-25,000 | Popular with expats |
| **Upper East Side** | High-end | 15,000-35,000 | American-style campus |

### Chaoyang Park

- **Size:** 288 hectares (largest in central Beijing)
- **Entry:** ¥5
- **Features:** Boating lake, playgrounds, running paths, inline skating, beach volleyball
- **Events:** Concerts, festivals (Strawberry Music Festival)

### Pros ✅
- Green space, outdoor lifestyle
- Family-friendly
- Good balance of local/international
- Less hectic than Sanlitun
- Good for dogs/pets
- Several good schools nearby

### Cons ❌
- Slightly less convenient metro access
- Fewer restaurants than Sanlitun/CBD
- Traffic to/from can be bad
- Some compounds showing age

### Best For
- Families with young children
- Pet owners
- Those wanting outdoor lifestyle
- People seeking balance of convenience and livability

### Transport
- **Metro:** Line 14 (Chaoyang Park), Line 10 (Jintaixizhao)
- **Buses:** Multiple routes around park
- **Cycling:** Park is excellent for bikes

---

## 📍 Liangmaqiao / Embassy Area

### Character
Beijing's diplomatic quarter. Quiet, tree-lined streets, embassy compounds, upscale restaurants. More mature and sophisticated than Sanlitun but still international.

### Who Lives Here
- Diplomats and embassy staff
- Senior executives
- Affluent Chinese families
- International school teachers (some schools nearby)

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| 1BR | 8,000-13,000 | Apartments |
| 2BR | 12,000-22,000 | Common for couples |
| 3BR | 18,000-35,000 | Families |
| 4BR+ | 30,000-60,000 | Villas/large apartments |

### Key Areas

| Area | Type | Notes |
|------|------|-------|
| **Lufthansa Center area** | Mixed | Shopping, hotels, offices |
| **Liangmaqiao diplomatic** | High-end | Near embassies |
| **Maizidian** | Emerging | New developments |
| **Lady Street (女人街)** | Markets | Clothing, knock-offs |

### Pros ✅
- Quiet, leafy streets
- Close to embassies (useful for visas)
- Good international restaurants
- International feel without Sanlitun chaos
- Several good hospitals nearby

### Cons ❌
- Expensive
- Less lively nightlife
- Older building stock in some areas
- Can feel quiet/boring

### Transport
- **Metro:** Line 10 (Liangmaqiao, Sanyuanqiao)
- **Airport Express:** Sanyuanqiao station (direct to airport)
- **Excellent for:** Airport access

---

## 📍 Dongzhimen / Sanyuanqiao

### Character
Transportation hub area with mix of old Beijing and modern development. Great connectivity but less neighborhood character.

### Who Lives Here
- Young professionals
- Frequent travelers (near Airport Express)
- Budget-conscious central living

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| 1BR | 7,500-12,000 | Good value |
| 2BR | 10,000-18,000 | Families |
| 3BR | 15,000-28,000 | Larger units |

### Pros ✅
- Airport Express terminal (direct to PEK)
- Excellent metro hub
- Reasonable prices for central location
- Mix of old and new Beijing

### Cons ❌
- Busy, congested area
- Less character than other areas
- Transit hub means transient feel

### Transport
- **Metro:** Lines 2, 13, Airport Express
- **Airport:** 25 min direct
- **Buses:** Major hub

---

## 📊 Comparison Summary

| Factor | CBD | Sanlitun | Chaoyang Park | Liangmaqiao |
|--------|-----|----------|---------------|-------------|
| Price | $$$$$ | $$$$ | $$$ | $$$$ |
| Nightlife | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| Families | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Green Space | ⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Transit | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| English | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Authentic | ⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |

---

*Last updated: February 2026*

### neighborhoods-historic.md

# Beijing Historic Districts: Dongcheng & Xicheng

> Last updated: February 2026 | Currency: ¥1 CNY ≈ $0.14 USD

---

## Overview

Dongcheng (东城) and Xicheng (西城) are Beijing's historic core districts, home to the Forbidden City, Temple of Heaven, hutong alleyways, and traditional Beijing culture. Living here means immersion in old Beijing — narrow lanes, courtyard houses, temples, and a slower pace than the CBD.

---

## 🏛️ Dongcheng District (东城区)

### Character
Beijing's cultural and political heart. Contains Tiananmen Square, the Forbidden City, and most of the historic hutongs. Mix of government buildings, tourist areas, and authentic old Beijing residential neighborhoods. More "real Beijing" than Chaoyang.

### Sub-Areas

#### Wangfujing / Dongdan
- Main shopping street (touristy)
- Near Forbidden City
- High-end hotels
- Limited residential

**Rent:** 1BR ¥8,000-14,000

#### Nanluoguxiang / Gulou (Drum Tower)
- Trendy hutong area
- Cafes, bars, boutiques
- Young creative types
- Tourist crowds during day

**Rent:** 1BR ¥6,000-12,000

#### Dongsi / Chaoyangmen
- More residential
- Good metro access
- Mix of old and new
- Less touristy

**Rent:** 1BR ¥5,500-9,000

#### Beixinqiao / Yonghegong
- Near Lama Temple
- More local feel
- Good food streets
- Student spillover

**Rent:** 1BR ¥5,000-8,500

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 4,000-6,500 | Limited in old buildings |
| 1BR | 6,000-10,000 | Apartments |
| 2BR | 9,000-16,000 | Larger units |
| 3BR | 14,000-25,000 | Rare in historic areas |
| Hutong room | 3,000-6,000 | Basic, shared facilities |
| Renovated courtyard | 15,000-50,000+ | Luxury, rare |

### Hutong Living

**Types of Hutong Housing:**

| Type | Price | Pros | Cons |
|------|-------|------|------|
| **Traditional room** | ¥3,000-6,000 | Authentic, cheap | No bathroom, heating issues |
| **Renovated apartment** | ¥6,000-12,000 | Modern inside, historic outside | Limited space |
| **Full courtyard (siheyuan)** | ¥20,000-80,000 | Incredible experience | Rare, expensive |

**Hutong Reality Check:**
- ❄️ **Winter:** Many old buildings have poor heating — check before signing
- 🚿 **Bathrooms:** Some traditional units share public bathrooms
- 🚗 **Parking:** Basically impossible
- 🏍️ **Delivery:** Bikes can access, cars cannot
- 🔇 **Noise:** Surprisingly quiet (no cars) but neighbor proximity

### What's Nearby

| Attraction | Distance from Nanluoguxiang |
|------------|---------------------------|
| Forbidden City | 15 min walk |
| Temple of Heaven | 20 min subway |
| Lama Temple | 10 min walk |
| Drum/Bell Towers | 5 min walk |
| Houhai Lake | 15 min walk |

### Pros ✅
- Living in historic Beijing
- Walking distance to major attractions
- Cultural immersion
- Great food scene (local Beijing cuisine)
- Excellent metro (Lines 2, 5, 6)
- Character that modern areas lack

### Cons ❌
- Old buildings with potential heating/plumbing issues
- Limited parking (car ownership impractical)
- Tourist crowds in popular hutongs
- Fewer modern conveniences
- Far from Sanlitun nightlife (25-30 min)
- Government restrictions on renovations

### Best For
- History/culture enthusiasts
- Writers, artists, creatives
- Those wanting authentic Beijing experience
- Couples without kids (space is limited)
- Short-term expats wanting unique experience

### Transport
- **Metro:** Lines 2, 5, 6, 8 (excellent coverage)
- **Walking:** Highly walkable
- **Cycling:** Perfect for bikes
- **Car:** Don't bother

---

## 🌊 Xicheng District (西城区)

### Character
The "other half" of old Beijing, west of Dongcheng. Contains Houhai lakes, Beihai Park, historic temples, and older residential areas. Slightly more local/residential feel than touristy Dongcheng.

### Sub-Areas

#### Houhai / Shichahai
- Lake area with bars and cafes
- Most scenic hutong area
- Mix of tourists and locals
- Evening nightlife (calmer than Sanlitun)

**Rent:** 1BR ¥6,500-11,000

#### Xidan
- Major shopping area
- Government buildings nearby
- More modern
- Good metro hub

**Rent:** 1BR ¥7,000-12,000

#### Financial Street (金融街)
- Beijing's Wall Street
- Bank headquarters
- Corporate housing
- Less character

**Rent:** 1BR ¥9,000-16,000

#### Deshengmen / Northern Xicheng
- Residential hutongs
- More local, fewer tourists
- Good value

**Rent:** 1BR ¥5,000-8,000

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 4,500-7,000 | Varies by area |
| 1BR | 6,500-11,000 | Standard |
| 2BR | 10,000-18,000 | Families |
| 3BR | 15,000-28,000 | Larger units |
| Courtyard | 20,000-60,000 | Rare |

### Houhai Nightlife

Unlike Sanlitun's clubs, Houhai offers:
- Lakeside bars with live music
- Rooftop terraces
- Calmer, more mature crowd
- Traditional music venues
- Date-night atmosphere

| Venue Type | Vibe | Price |
|------------|------|-------|
| Lakeside bars | Relaxed, live music | Beer ¥30-50 |
| Rooftop bars | Romantic, views | Cocktails ¥60-100 |
| Traditional tea houses | Cultural | Tea ¥50-150 |
| Jazz clubs | Sophisticated | Cocktails ¥80-120 |

### Pros ✅
- Beautiful lake scenery
- Less touristy than Dongcheng (except Houhai main strip)
- Beihai Park access
- Good local food
- Historic character
- Metro Lines 2, 4, 6, 19

### Cons ❌
- Houhai bar street can be cheesy/tourist-trap
- Some areas very old/run-down
- Far from CBD/tech areas
- Limited modern shopping
- Parking impossible

### Best For
- Those wanting peaceful historic living
- Couples seeking romantic area
- Nature lovers (lakes, parks)
- Those who dislike Sanlitun scene

### Transport
- **Metro:** Lines 2, 4, 6, 19
- **Walking:** Very walkable
- **Cycling:** Excellent
- **Boat:** Houhai boat tours

---

## 🏘️ Hutong Living Deep Dive

### Finding Hutong Housing

**Platforms:**
| Platform | Notes |
|----------|-------|
| **Lianjia (链家)** | Main platform, some hutong listings |
| **Ziroom (自如)** | Modern rooms, some in hutong areas |
| **Word of mouth** | Best for traditional housing |
| **WeChat groups** | Expat Beijing housing groups |
| **Agents** | Specialize in courtyard homes |

**What to Check:**
1. ✅ Heating system (central heating? electric? coal?)
2. ✅ Private bathroom or shared?
3. ✅ Hot water source
4. ✅ Internet connection quality
5. ✅ Noise from neighbors (thin walls)
6. ✅ Flooding risk (some hutongs flood)

### Renovated Courtyard (Siheyuan) Living

For those with budget (¥20,000-80,000/month):

**What You Get:**
- Traditional architecture, modern amenities
- Private courtyard garden
- Multiple rooms around central space
- Status symbol in Beijing
- Incredible for entertaining

**Finding Them:**
- High-end agents (Savills, JLL)
- Word of mouth in expat community
- Some on Airbnb long-term
- Extremely limited supply

### Hutong Etiquette

- **Greet neighbors:** 早上好 (zǎo shang hǎo) — Good morning
- **Deliveries:** Share with neighbors if building trust
- **Noise:** Keep TV/music low — walls are thin
- **Trash:** Separate recyclables, check local rules
- **Shared spaces:** Keep common areas clean

---

## 📊 Comparison: Dongcheng vs Xicheng

| Factor | Dongcheng | Xicheng |
|--------|-----------|---------|
| Price | $$$ | $$$ |
| Historic sites | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Lake/Water | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| Tourists | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Nightlife | ⭐⭐⭐ (Nanluoguxiang) | ⭐⭐⭐⭐ (Houhai) |
| Local feel | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Transit | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

---

## 🍜 Food in Historic Districts

These areas have Beijing's BEST traditional food:

### Must-Try Local Foods

| Food | What | Where to Find |
|------|------|---------------|
| **Beijing Duck** | The famous roast duck | Da Dong, Siji Minfu, Bianyifang |
| **Jianbing** | Breakfast crepe | Street stalls, mornings |
| **Zhajiangmian** | Fried sauce noodles | Old Beijing restaurants |
| **Douzhir** | Fermented mung bean juice | Acquired taste, local breakfast |
| **Luzhu huoshao** | Stewed offal with bread | Old Beijing specialty |
| **Aiwowo** | Sticky rice balls | Snack shops |
| **Mahua** | Fried dough twists | Street vendors |

### Recommended Restaurants

| Restaurant | Specialty | Area |
|------------|-----------|------|
| **Siji Minfu** | Peking Duck | Multiple, Nanluoguxiang |
| **Zhang Mama** | Home cooking | Dongsi |
| **Yao Ji Chaogan** | Beijing breakfast | Gulou |
| **Baodu Feng** | Tripe dishes | Niujie |
| **Mr. Shi's Dumplings** | Dumplings | Nanluoguxiang |

---

## ⚠️ Warnings

1. **Heating:** CHECK heating before winter rental. Some old buildings are freezing.
2. **Flooding:** Some hutongs flood during summer rain. Check history.
3. **Renovation restrictions:** Government limits what you can change in historic areas.
4. **Noise policy:** Hutong neighbors will complain about loud parties.
5. **Tourist season:** Spring/autumn can be very crowded in popular hutongs.
6. **Demolition risk:** Some hutong areas still being "redeveloped" — check status.

---

*Last updated: February 2026*

### neighborhoods-index.md

# Beijing Neighborhoods — Quick Comparison Index

> **Data Sources:** Lianjia (Dec 2025), Beijing Real Estate, Expat forums, local research (2026)  
> **Currency:** CNY/RMB (¥1 CNY ≈ $0.14 USD ≈ €0.13 EUR)

---

## 📊 Rental Price Comparison (Monthly ¥ — 2025-2026)

| Neighborhood | Studio | 1-Bedroom | 2-Bedroom | 3-Bedroom | Notes |
|-------------|--------|-----------|-----------|-----------|-------|
| **CBD (Guomao)** | 7,000-10,000 | 10,000-18,000 | 15,000-30,000 | 25,000-45,000 | Business hub, towers |
| **Sanlitun** | 6,000-9,000 | 9,000-15,000 | 14,000-25,000 | 22,000-40,000 | Expat central, nightlife |
| **Chaoyang Park area** | 6,000-9,000 | 8,000-14,000 | 12,000-22,000 | 18,000-35,000 | Families, green space |
| **Dongzhimen/Sanyuanqiao** | 5,500-8,000 | 7,500-12,000 | 10,000-18,000 | 15,000-28,000 | Convenient, Airport Express |
| **Zhongguancun** | 4,500-7,000 | 6,000-10,000 | 9,000-16,000 | 12,000-22,000 | Tech hub, Haidian |
| **Wudaokou** | 3,500-5,500 | 5,000-8,000 | 7,000-12,000 | 10,000-18,000 | Students, Korean food |
| **Dongcheng (Hutong area)** | 4,000-6,500 | 6,000-10,000 | 9,000-16,000 | 14,000-25,000 | Historic, character |
| **Xicheng (Houhai)** | 4,500-7,000 | 6,500-11,000 | 10,000-18,000 | 15,000-28,000 | Historic west, lakes |
| **Shunyi (Central Villa)** | — | — | 18,000-30,000 | 25,000-50,000+ | Expat villas, schools |
| **Tongzhou** | 3,000-4,500 | 4,000-6,500 | 5,500-9,000 | 7,000-12,000 | New sub-center, budget |
| **Changping** | 2,500-4,000 | 3,500-5,500 | 4,500-7,500 | 6,000-10,000 | Far suburbs, affordable |

---

## 🎯 Quick Profile Matching

### 💼 Single Professionals (Budget: 6,000-12,000/month)
| Priority | Best Choice | Why |
|----------|-------------|-----|
| Nightlife + Social | **Sanlitun** | Bars, restaurants, expat scene |
| Tech/Startup | **Zhongguancun** | Near tech companies, universities |
| Convenience | **Dongzhimen** | Airport Express, central |
| Budget + Central | **Dongcheng (outer)** | Historic, affordable, subway |

### 💑 Couples / DINKs (Budget: 10,000-20,000/month)
| Priority | Best Choice | Why |
|----------|-------------|-----|
| Lifestyle | **Sanlitun** | Best dining, nightlife, shopping |
| Parks + Space | **Chaoyang Park area** | Green space, good apartments |
| Culture | **Dongcheng/Xicheng** | Hutongs, temples, history |
| Modern + Value | **CBD perimeter** | New buildings, good transit |

### 👨‍👩‍👧‍👦 Expat Families (Budget: 20,000-50,000/month)
| Priority | Best Choice | Why |
|----------|-------------|-----|
| International Schools | **Shunyi** | ISB, WAB, BSB, Dulwich |
| Chinese Integration | **Chaoyang Park area** | Mix of local and expat |
| Space + Value | **Shunyi outer** | Large villas, compounds |
| Central + Schools | **Sanlitun/Liangmaqiao** | Some international schools nearby |

### 🎓 Students (Budget: 3,000-6,000/month)
| Priority | Best Choice | Why |
|----------|-------------|-----|
| University Area | **Wudaokou** | PKU, Tsinghua nearby |
| Budget | **Changping/Shahe** | Cheap, near university towns |
| Central + Budget | **Dongcheng outer** | Historic, subway access |

### 💎 Luxury / No Budget Limit
| Priority | Best Choice | Why |
|----------|-------------|-----|
| Ultimate Prestige | **Shunyi compounds** | Riviera, Yosemite, villas |
| Central Luxury | **CBD penthouses** | Skyline views, China World |
| Historic Luxury | **Courtyard homes** | Restored siheyuan |

---

## 🚇 Metro Access Score

| Neighborhood | Metro Access | Walkability | Car Dependency |
|--------------|--------------|-------------|----------------|
| CBD (Guomao) | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Low |
| Sanlitun | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Low |
| Dongcheng | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Low |
| Zhongguancun | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Low |
| Wudaokou | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Low |
| Chaoyang Park | ⭐⭐⭐⭐ | ⭐⭐⭐ | Medium |
| Houhai/Xicheng | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Low |
| Shunyi | ⭐⭐ (Line 15 only) | ⭐⭐ | Very High |
| Tongzhou | ⭐⭐⭐⭐ | ⭐⭐⭐ | Medium |
| Changping | ⭐⭐⭐ | ⭐⭐ | High |

---

## 🏫 International School Proximity

| Neighborhood | Schools Nearby | Notes |
|--------------|---------------|-------|
| **Shunyi** | ISB, WAB, BSB, Dulwich, CISB | Primary expat school zone |
| **Chaoyang Park** | BCIS, Ivy Academy, 3e | Some bilingual options |
| **Sanlitun/Liangmaqiao** | Canadian IS, House of Knowledge | Limited but central |
| **Haidian** | SMIC, Keystone | Tech family options |
| **CBD** | Yew Chung, Harrow | Central options |

---

## 🌿 Air Quality by Area

| Area | AQI Tendency | Notes |
|------|--------------|-------|
| **Shunyi** | ⭐⭐⭐⭐ Better | More suburban, some green |
| **Olympic Forest** | ⭐⭐⭐⭐ Better | Park nearby helps |
| **CBD** | ⭐⭐⭐ Average | Traffic pollution |
| **Haidian/Universities** | ⭐⭐⭐ Average | Less industrial |
| **Dongcheng** | ⭐⭐⭐ Average | Historic but central |
| **Tongzhou** | ⭐⭐⭐⭐ Better | Newer development, less traffic |

**Note:** AQI varies dramatically day-to-day regardless of neighborhood. Air purifiers essential everywhere.

---

## 🌐 Expat Density

| Neighborhood | Expat % | English Friendliness |
|--------------|---------|---------------------|
| **Sanlitun** | Very High | ⭐⭐⭐⭐⭐ |
| **Shunyi** | Very High | ⭐⭐⭐⭐⭐ |
| **CBD** | High | ⭐⭐⭐⭐ |
| **Chaoyang Park** | High | ⭐⭐⭐⭐ |
| **Wudaokou** | High (students) | ⭐⭐⭐⭐ |
| **Dongcheng** | Medium | ⭐⭐⭐ |
| **Zhongguancun** | Medium (tech) | ⭐⭐⭐ |
| **Tongzhou** | Low | ⭐⭐ |
| **Changping** | Very Low | ⭐ |

---

## ⚠️ Key Warnings

1. **Shunyi Isolation** — Beautiful villas but 1+ hour to downtown, car mandatory
2. **CBD Traffic** — Gridlocked 8-10 AM, 5-8 PM. Walking or metro often faster
3. **Sanlitun Noise** — Bar street area can be very loud weekends
4. **Hutong Heating** — Old buildings may have poor insulation
5. **Wudaokou Crowds** — Very busy, student nightlife
6. **Tongzhou Distance** — 40-60 min subway to CBD
7. **Changping** — Far from everything, minimal English support

---

## 🔗 Detailed Guides

- [CBD, Sanlitun, Chaoyang →](neighborhoods-downtown.md)
- [Zhongguancun, Wudaokou, Haidian Tech →](neighborhoods-tech.md)  
- [Dongcheng, Xicheng, Historic Districts →](neighborhoods-historic.md)
- [Shunyi, Changping, Tongzhou →](neighborhoods-suburban.md)
- [How to Choose Your Neighborhood →](neighborhoods-choosing.md)

### neighborhoods-suburban.md

# Beijing Suburban Districts: Shunyi, Changping, Tongzhou

> Last updated: February 2026 | Currency: ¥1 CNY ≈ $0.14 USD

---

## Overview

Beijing's suburbs offer space, cleaner air, and family-friendly living at the cost of commute time. Shunyi is the expat villa zone, Tongzhou is the new sub-center, and Changping offers budget options. All require cars or long commutes.

---

## 🏡 Shunyi (顺义区)

### Character
Beijing's expat family heartland. Home to international schools, villa compounds, and a lifestyle that feels more like suburban America than China. Golf courses, large houses, Western restaurants, and English-speaking communities. The trade-off: isolation from Beijing proper.

### Who Lives Here
- Expat families with children
- International school employees
- Embassy families
- Executives on relocation packages
- Anyone wanting space and international community

### Sub-Areas

#### Central Villa District (后沙峪 area)
- International schools zone
- Most expat compounds
- Western restaurants and services
- "Little America" feeling

**Rent:** 2BR apartment ¥15,000-25,000, Villa ¥30,000-80,000

#### Yosemite / Riviera
- Premium villa compounds
- Lakefront properties
- Golf course access
- Highest-end expat living

**Rent:** Villa ¥45,000-100,000+

#### Beijing Capital Airport area
- Near airport (convenient for travelers)
- More industrial
- Fewer expat services
- Cheaper

**Rent:** 2BR apartment ¥8,000-14,000

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| 2BR apartment | 15,000-25,000 | Modern compounds |
| 3BR apartment | 20,000-35,000 | Family size |
| 3BR townhouse | 25,000-45,000 | With garden |
| 4BR villa | 35,000-60,000 | Standard expat |
| 5BR+ villa | 50,000-100,000+ | Premium compounds |

### Key Compounds

| Compound | Type | Price Range | Notes |
|----------|------|-------------|-------|
| **Yosemite** | Luxury villa | 50,000-100,000 | Lake views, club |
| **Riviera** | Premium villa | 45,000-90,000 | Golf, international |
| **Dragon Bay** | Mid-range | 25,000-45,000 | Family-friendly |
| **Cathay View** | Mid-range | 20,000-40,000 | Near ISB |
| **Merlin Champagne** | Premium | 35,000-70,000 | French style |
| **Gahood Villa** | Mid-range | 20,000-40,000 | Established |
| **Capital Paradise** | Value | 15,000-30,000 | Budget option |

### International Schools

This is WHY families choose Shunyi:

| School | Curriculum | Fees (¥/year) | Notes |
|--------|------------|---------------|-------|
| **ISB (International School of Beijing)** | IB, American | 250,000-320,000 | Top-tier |
| **WAB (Western Academy of Beijing)** | IB | 250,000-310,000 | Excellent |
| **BSB (British School of Beijing)** | British, IGCSE | 230,000-300,000 | Strong British |
| **Dulwich** | British, IB | 240,000-290,000 | Arts focus |
| **CISB (Canadian)** | Canadian, IB | 180,000-240,000 | Good value |
| **Daystar Academy** | Bilingual | 150,000-200,000 | Chinese/English |

### Shunyi Lifestyle

**What's Available:**
- Western supermarkets (April Gourmet, Jenny Lou's)
- International restaurants (Italian, American, Mexican)
- Sports clubs (golf, tennis, swimming)
- Horse riding schools
- English-speaking doctors
- Expat social clubs

**What's Missing:**
- Authentic Beijing experience
- Public transport
- Nightlife
- Walking anywhere

### Pros ✅
- Best international schools
- Space, gardens, pools
- Clean(er) air
- Family-friendly
- English-speaking community
- Safe, quiet
- Near airport

### Cons ❌
- CAR MANDATORY
- 60-90 min to downtown (traffic dependent)
- Expensive
- "Expat bubble" — not real China experience
- Boring for young/single people
- Limited metro (Line 15 only touches edge)

### Best For
- Families with school-age children
- Those on corporate packages
- People prioritizing space over convenience
- Anyone needing frequent airport access

### Transport
- **Metro:** Line 15 (limited, doesn't reach villa areas)
- **Car:** ESSENTIAL
- **DiDi:** Expensive to/from city (¥100-200)
- **School buses:** Most schools provide
- **To CBD:** 60-90 min by car (depending on traffic)

---

## 🆕 Tongzhou (通州区)

### Character
Beijing's designated "sub-center" with massive government investment. New buildings, expanding metro, government offices relocating here. Still developing, but increasingly viable for budget-conscious residents who want modern housing without Shunyi prices.

### Who Lives Here
- Young professionals seeking value
- Families wanting new apartments
- Government workers
- Commuters willing to trade time for space
- Artists (Songzhuang area)

### Sub-Areas

#### Tongzhou Core (运河 area)
- New CBD-style development
- Government buildings
- Modern apartments
- Canal views

**Rent:** 1BR ¥4,000-7,000, 2BR ¥5,500-9,000

#### Guoyuan / Jiukeshu
- Metro accessible
- More established
- Mix of old and new

**Rent:** 1BR ¥3,500-5,500, 2BR ¥4,500-7,500

#### Songzhuang
- Artist village
- Studios, galleries
- Bohemian vibe
- Very far out

**Rent:** Studio ¥2,000-4,000, House ¥5,000-12,000

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 3,000-4,500 | Near metro |
| 1BR | 4,000-6,500 | Standard |
| 2BR | 5,500-9,000 | Families |
| 3BR | 7,000-12,000 | Larger |

### Pros ✅
- Modern apartments, new buildings
- 40-50% cheaper than CBD
- Improving metro connections
- Government investment
- Canal parks, green space
- Good for families wanting value

### Cons ❌
- 40-60 min subway to CBD
- Still developing (construction everywhere)
- Limited nightlife/dining
- Feels disconnected from "Beijing"
- Few expat services/English

### Best For
- Budget-conscious professionals
- Families wanting new buildings
- Artists (Songzhuang)
- Long-term residents willing to commute

### Transport
- **Metro:** Lines 1, 6, Batong Line
- **To CBD:** 45-60 min
- **Car:** Rush hour traffic heavy
- **Development:** More lines coming

---

## 🏔️ Changping (昌平区)

### Character
Northern suburbs, home to Ming Tombs, universities, and budget living. Far from central Beijing but connected by metro. Popular with students and those seeking maximum value.

### Who Lives Here
- Students at northern universities
- Budget seekers
- Tech workers at northern campuses
- Families wanting space cheaply

### Sub-Areas

#### Huilongguan / Tiantongyuan
- Infamous "super blocks"
- Extremely crowded metro
- Cheapest in Beijing
- "Northern city within city"

**Rent:** 1BR ¥3,000-5,000

#### Changping Center
- More suburban
- Near Ming Tombs
- Quieter

**Rent:** 1BR ¥3,500-5,500

#### Shahe (University Town)
- Universities relocated here
- Student population
- Very far but cheap

**Rent:** 1BR ¥2,500-4,000

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 2,500-4,000 | Budget |
| 1BR | 3,500-5,500 | Standard |
| 2BR | 4,500-7,500 | Families |
| 3BR | 6,000-10,000 | Space |

### Pros ✅
- Cheapest area with metro
- Space, newer buildings
- Nature access (mountains)
- Ming Tombs nearby
- Good for families on budget

### Cons ❌
- 60-90 min to CBD
- Metro overcrowding (Line 13 infamous)
- Limited services
- Very few English speakers
- Feels like different city

### Best For
- Maximum budget stretching
- Students in northern universities
- Nature lovers with car
- Those rarely going to central Beijing

### Transport
- **Metro:** Lines 5, 8, 13, Changping Line
- **To CBD:** 60-90 min
- **Warning:** Line 13 is EXTREMELY crowded rush hour

---

## 📊 Suburban Comparison

| Factor | Shunyi | Tongzhou | Changping |
|--------|--------|----------|-----------|
| Price | $$$$$ | $$ | $ |
| Space | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Schools (Int'l) | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐ |
| Metro | ⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Car needed | Yes | Helpful | Yes |
| Expat services | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐ |
| To CBD | 60-90 min | 45-60 min | 60-90 min |
| New buildings | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |

---

## 🚗 Car Ownership in Suburbs

Living in suburbs (especially Shunyi) basically requires a car:

### Getting a Beijing Plate

**The Problem:** Beijing has a license plate lottery system

**Options:**
1. **Lottery:** Apply monthly, odds ~1/3000+ (years of waiting)
2. **Electric vehicle:** Separate lottery, better odds (~1/100)
3. **Company car:** Some companies have plates
4. **Rent:** Long-term rental with plates included
5. **Drive without:** Out-of-province plates restricted on some roads

### Plate Restrictions

| Plate Type | Weekday Restriction | Notes |
|------------|-------------------|-------|
| Beijing plates | 1 day/week (rotating) | Can't drive on 5th Ring+ certain day |
| Provincial plates | 7AM-8PM on 5th Ring+ | Severely limited |
| Electric (green) | None | Best option |

### Alternative: DiDi / Driver

Many Shunyi expats don't drive themselves:
- **Full-time driver:** ¥6,000-10,000/month
- **DiDi costs:** ¥100-200 per city trip
- **Car + driver rental:** Available through companies

---

## ⚠️ Suburb Warnings

1. **Shunyi traffic:** Beijing-Capital Expressway is parking lot during rush hour
2. **Tongzhou construction:** Still heavy development, noise and dust
3. **Changping overcrowding:** Line 13 morning rush is brutal
4. **Isolation:** Suburbs are genuinely far — social life suffers
5. **Services:** Medical, shopping more limited outside Shunyi
6. **Winter:** Suburbs can be 2-3°C colder than city center

---

*Last updated: February 2026*

### neighborhoods-tech.md

# Beijing Tech Districts: Zhongguancun, Wudaokou & Haidian

> Last updated: February 2026 | Currency: ¥1 CNY ≈ $0.14 USD

---

## Overview

Haidian District is Beijing's education and technology hub, home to China's top universities (Peking University, Tsinghua) and the Zhongguancun tech cluster often called "China's Silicon Valley." Different vibe from Chaoyang — more intellectual, techy, and student-oriented.

---

## 🖥️ Zhongguancun (中关村)

### Character
The heart of China's tech industry. ByteDance, Baidu, Lenovo, Xiaomi, JD.com and hundreds of startups are headquartered here. Mix of corporate campuses, university spillover, and tech retail. More Chinese than Chaoyang, younger and more entrepreneurial.

### Who Lives Here
- Tech workers (Chinese and foreign)
- Startup founders
- University staff/researchers
- Programmers, engineers, data scientists

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 4,500-7,000 | Popular with singles |
| 1BR | 6,000-10,000 | Standard for tech workers |
| 2BR | 9,000-16,000 | Couples, young families |
| 3BR | 12,000-22,000 | Larger families |

### Key Areas

| Area | Character | Price Range |
|------|-----------|-------------|
| **Zhongguancun Inno Way** | Startup hub | 6,000-12,000 |
| **Wanliu** | Residential, near PKU | 8,000-15,000 |
| **Zhichunlu** | Metro hub, convenient | 5,000-10,000 |
| **Shangdi** | Tech campuses (ByteDance, Baidu) | 5,000-9,000 |
| **Xierqi** | Newer, outer area | 4,000-8,000 |

### Major Tech Companies

| Company | HQ/Office | Notes |
|---------|-----------|-------|
| **ByteDance** | Shangdi | TikTok parent, massive campus |
| **Baidu** | Shangdi | China's Google |
| **Lenovo** | Zhongguancun | Global HQ |
| **Xiaomi** | Wangjing/Haidian | Multiple locations |
| **JD.com** | Yizhuang/Haidian | E-commerce giant |
| **Meituan** | Wangjing | Delivery super-app |
| **Kuaishou** | Shangdi | TikTok competitor |
| **Didi** | Haidian | Ride-hailing |
| **SenseTime** | Haidian | AI giant |

### Pros ✅
- Best area for tech jobs/networking
- 10-30% cheaper than Chaoyang
- Young, energetic atmosphere
- Good metro access (Lines 4, 10, 13, 16)
- University amenities (lectures, libraries, sports)
- 24-hour convenience (programmers work late)

### Cons ❌
- Far from main tourist/expat areas (45+ min to CBD)
- Less English spoken than Sanlitun
- Limited nightlife compared to Chaoyang
- Building quality varies widely
- Traffic terrible around tech campuses (5-7 PM)

### Best For
- Tech workers in Haidian-based companies
- Startup founders (cheaper office space)
- Those wanting to immerse in Chinese tech scene
- Budget-conscious professionals

### Transport
- **Metro:** Lines 4, 10, 13, 16 (extensive coverage)
- **Zhongguancun Station:** Central hub
- **To CBD:** 45-60 min by subway
- **Cycling:** Excellent bike infrastructure

---

## 🎓 Wudaokou (五道口)

### Character
"The center of the universe" for students and young foreigners. Home to Tsinghua, Peking University, and language schools. Cheap food, crazy nightlife, international student community. Very young, very energetic, sometimes chaotic.

### Who Lives Here
- International students
- Language school students
- Young professionals (budget)
- Korean community (large)
- University staff

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Shared room | 2,000-3,500 | Very common |
| Studio | 3,500-5,500 | Limited stock |
| 1BR | 5,000-8,000 | Good for couples |
| 2BR | 7,000-12,000 | Shared or families |

### Key Areas

| Area | Notes |
|------|-------|
| **Wudaokou proper** | Bars, restaurants, student life |
| **Near PKU East Gate** | Cafes, bookstores, cheaper |
| **Near Tsinghua** | Quieter, academic |
| **Chengfu Road** | Main commercial strip |

### Universities Nearby

| University | Ranking | Notes |
|------------|---------|-------|
| **Tsinghua (清华)** | #1 China | "MIT of China" |
| **Peking University (北大)** | #2 China | "Harvard of China" |
| **Renmin University** | Top 10 | Social sciences |
| **BLCU (北语)** | — | Language learning hub |

### Student Life

- **Language Partners:** Easy to find Chinese students wanting English practice
- **Libraries:** PKU and Tsinghua libraries accessible with arrangements
- **Sports:** University facilities, basketball everywhere
- **Food:** Cheapest in Beijing — ¥15-30 meals

### Nightlife

| Venue | Type | Notes |
|-------|------|-------|
| **Wudaokou** | Student bars | Cheap drinks, young crowd |
| **Pyro** | Live music | Rock/metal scene |
| **Lush** | Club | Famous student club |
| **KTVs** | Karaoke | Korean-style, many options |

### Pros ✅
- Cheapest central area in Beijing
- Incredible student energy
- International community
- Amazing Korean food (huge Korean population)
- University amenities accessible
- Good subway (Line 13, 15)

### Cons ❌
- Can feel juvenile/transient
- Very crowded
- Limited high-quality housing
- Far from CBD (50+ min)
- Noise issues (student parties)
- Some areas run-down

### Best For
- Students (obviously)
- Young budget travelers
- Those learning Chinese
- Anyone wanting vibrant social scene
- Korean culture enthusiasts

### Transport
- **Metro:** Lines 13, 15 (Wudaokou station)
- **To CBD:** 50-60 min subway
- **To Summer Palace:** 15 min
- **Cycling:** University campuses are bikeable

---

## 🏔️ Western Hills / Fragrant Hills Area

### Character
Far western Haidian, near Fragrant Hills park. Quieter, more nature-oriented. Some tech workers choose to live here for air quality and space, accepting longer commute.

### Who Lives Here
- Nature lovers
- Tech workers with remote flexibility
- Families seeking space
- Retirees

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| 1BR | 4,000-7,000 | Apartments |
| 2BR | 5,500-10,000 | Family |
| 3BR | 8,000-15,000 | Houses/villas |
| Villa | 12,000-30,000 | Near hills |

### Pros ✅
- Better air quality
- Nature access (Fragrant Hills, Botanical Garden)
- Quieter, less congested
- Larger units, gardens

### Cons ❌
- 60-90 min to CBD
- Limited metro (Line 西郊)
- Car usually needed
- Fewer amenities

### Best For
- Remote workers
- Nature enthusiasts
- Those prioritizing air quality
- Families with cars

---

## 📍 Shangdi / Xierqi

### Character
Newer tech campus area north of Zhongguancun. ByteDance, Baidu, and other major tech companies have massive campuses here. Very corporate, very modern, but lacking neighborhood character.

### Who Lives Here
- Tech workers at nearby companies
- Young professionals
- Mostly Chinese (few expats)

### Rental Prices (Monthly ¥)

| Type | Range | Notes |
|------|-------|-------|
| Studio | 4,000-6,000 | Near metro |
| 1BR | 5,000-8,000 | Good value |
| 2BR | 6,500-11,000 | Families |
| 3BR | 9,000-16,000 | Larger units |

### Pros ✅
- Walking distance to major tech companies
- Newest apartments/buildings
- Good metro (Line 13, Changping Line)
- Lower prices than Zhongguancun core

### Cons ❌
- Far from everything except tech
- Soulless, no character
- Limited dining/entertainment
- Very corporate/residential only

### Best For
- Tech workers at ByteDance, Baidu, etc.
- Those prioritizing commute over lifestyle

### Transport
- **Metro:** Line 13, Line 8, Changping Line
- **Shuttle:** Many companies run shuttles
- **To CBD:** 60-75 min

---

## 📊 Comparison Summary

| Factor | Zhongguancun | Wudaokou | Shangdi | West Hills |
|--------|--------------|----------|---------|------------|
| Price | $$$ | $$ | $$ | $$ |
| Tech Jobs | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |
| Nightlife | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ | ⭐ |
| Students | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ | ⭐ |
| Transit | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| English | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ | ⭐ |
| Air Quality | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## Tech Worker Specific Advice

### If Working at ByteDance/Baidu (Shangdi)
- Live in **Xierqi** or **Shangdi** (15-20 min walk)
- Alternative: **Zhongguancun** (20 min metro) for more lifestyle

### If Working at Xiaomi/Meituan (Wangjing)
- Consider **Wangjing** in Chaoyang (not covered here)
- Metro Line 14, 15 connect well

### If Working at Any Haidian Tech
- **Zhongguancun** is best balance of convenience and lifestyle
- **Wudaokou** if young and social
- **Chaoyang** if willing to commute 45+ min for better lifestyle

### Networking Events

| Event | Location | Frequency |
|-------|----------|-----------|
| **TechNode events** | Various | Monthly |
| **Startup Grind Beijing** | Haidian | Monthly |
| **GDG Beijing** | Various | Monthly |
| **Women in Tech** | Various | Bi-monthly |

---

*Last updated: February 2026*

### resident.md

# Moving to Beijing: Resident Guide

> Last updated: February 2026 | Complete guide to settling in Beijing as an expat

## Overview

Moving to Beijing is a significant undertaking. This guide covers the practical steps from arrival to feeling settled.

---

## 📋 Pre-Arrival Checklist

### 4-8 Weeks Before

| Task | Notes |
|------|-------|
| ✅ Visa sorted | Z visa for work, see `visas.md` |
| ✅ VPN downloaded | Cannot download inside China |
| ✅ WeChat installed | Verify phone number works |
| ✅ Essential documents copied | Passport, visa, diplomas |
| ✅ Bank notified | International usage alerts |
| ✅ International health insurance | Until local kicks in |
| ✅ Vaccinations | Optional but consider hepatitis A/B |
| ✅ Prescriptions | Bring supply + doctor's letter |

### 1 Week Before

| Task | Notes |
|------|-------|
| ✅ Temporary accommodation | Hotel or Airbnb for first weeks |
| ✅ Airport transfer arranged | DiDi or company pickup |
| ✅ Cash | ¥2,000-3,000 for initial needs |
| ✅ Contact list | HR, agent, emergency numbers |
| ✅ Chinese phrases | Basic survival phrases |
| ✅ Offline maps | Download Beijing area |

---

## 🛬 First 72 Hours

### Day 1: Arrival

| Time | Task |
|------|------|
| Arrival | Clear immigration, collect bags |
| Airport | Get SIM card at arrival hall |
| Transfer | DiDi or arranged pickup |
| Hotel | Check in, rest |
| Evening | Light exploration, find food |

### Day 2: Essentials

| Task | Location | Time |
|------|----------|------|
| Register with police | Hotel does automatically | — |
| Get Yikatong (metro card) | Subway station | 10 min |
| Buy essentials | Convenience store, supermarket | 1 hour |
| Set up WeChat Pay | On phone | 30 min |
| Explore neighborhood | Walking | 2 hours |

### Day 3: Work Setup

| Task | Notes |
|------|-------|
| Meet HR/employer | Documents, paperwork |
| Begin work permit process | Employer handles |
| Get local phone plan | If not done at airport |
| Start apartment search | Agent or online |

---

## 🏠 Finding Housing

### Process Overview

1. **Temporary housing** (1-4 weeks)
2. **Research areas** (see `neighborhoods-*.md`)
3. **Contact agents or search online**
4. **View apartments** (at least 5-10)
5. **Negotiate and sign**
6. **Move in**
7. **Register with police** (within 24 hours)

### Apartment Hunting

**Platforms:**
- Lianjia (链家) — largest, Chinese only
- Ziroom (自如) — managed apartments
- WeChat groups — expat communities
- SmartShanghai/The Beijinger — expat listings

**Working with Agents:**
- Agents are standard and expected
- Fee: 1 month rent (sometimes negotiable)
- Good agent helps with landlord communication
- Bad agent wastes time with unsuitable places

### What to Check

| Item | Why |
|------|-----|
| **Heating system** | Old buildings can be cold |
| **Hot water type** | Gas instant vs tank |
| **Internet speed** | Test if possible |
| **Building age** | Newer = better maintenance |
| **Landlord responsiveness** | Will they fix things? |
| **Neighborhood noise** | Construction, traffic |
| **Metro distance** | Walk it yourself |
| **Elevator** | Especially if high floor |

### Contract Essentials

| Term | Standard |
|------|----------|
| **Duration** | 1 year minimum |
| **Deposit** | 2 months (3 for nice places) |
| **Payment** | Quarterly or semi-annual |
| **Notice period** | 1-2 months |
| **Utilities** | Confirm who pays what |
| **Repairs** | Landlord responsibility |

**Red Flags:**
- No written contract
- Cash-only payments
- Landlord refuses photos
- Significantly below market rate
- Pressure to sign immediately

### Move-in Day

1. **Document everything** — photos of existing damage
2. **Test everything** — AC, heating, appliances, water
3. **Get landlord contact** — WeChat, phone
4. **Utility accounts** — transfer or set up
5. **Internet** — schedule installation
6. **Keys** — get all copies

---

## 📝 Registration & Documentation

### Police Registration (Mandatory)

**Within 24 hours of moving to ANY new address:**

| Item | What to Bring |
|------|---------------|
| Passport | Original |
| Rental contract | Copy OK |
| Landlord ID | Copy (landlord provides) |
| Your photo | Some stations require |

**Process:**
1. Find local PSB (派出所) — ask landlord or search map
2. Take a number, wait
3. Fill form (staff helps)
4. Submit documents
5. Receive registration slip
6. **Keep this slip** — needed for visa extensions

### Work Permit Process

**Your employer handles most of this:**

| Step | Timeline | Who Does It |
|------|----------|-------------|
| Work permit notification | 2-4 weeks | Employer |
| Z visa application | 1-2 weeks | You (at consulate) |
| Entry to China | — | You |
| Work permit | 2-4 weeks | Employer |
| Residence permit | 1-2 weeks | You + Employer |
| Health check | 1 day | You |

### Health Check

**Required for work permit:**

| Location | Notes |
|----------|-------|
| **International Travel Healthcare Center** | Multiple in Beijing |
| **Bring:** Passport, 2 photos | Morning, fasting recommended |
| **Tests:** Blood, X-ray, ECG, basic physical | 2-3 hours |
| **Cost:** ~¥600-800 | |
| **Results:** 3-5 business days | |

---

## 🏦 Financial Setup

### Bank Account (See `local.md` for details)

**Recommended:** Bank of China or ICBC

**For full banking:**
- Work permit required (not just visa)
- Employment proof helpful
- Can do basic account with visa

### Salary Payment

| Method | Notes |
|--------|-------|
| **Chinese bank account** | Most common for local contracts |
| **Home country account** | Some international companies |
| **Split** | Part local, part home |

### Transferring Money Home

| Method | Speed | Cost | Limit |
|--------|-------|------|-------|
| **Bank wire** | 2-5 days | ¥100-300 + fees | $50k/year limit |
| **Wise (TransferWise)** | 1-2 days | Low | $50k/year limit |
| **Western Union** | Fast | High | Limited |
| **Carrying cash** | Instant | None | $5,000 limit |

**$50k annual limit:** Foreigners can legally convert and transfer up to $50,000 equivalent per year with proper documentation.

---

## 🏥 Healthcare Setup

### Health Insurance

| Type | Source | Coverage |
|------|--------|----------|
| **Employer-provided** | Company | Basic to comprehensive |
| **Private international** | Cigna, Bupa, Allianz | Comprehensive |
| **Local Chinese** | Chinese insurers | Basic, in Chinese |
| **Travel insurance** | Home country | Short-term only |

### Register with Doctor

**Recommended:** Establish relationship with international clinic for routine care

| Hospital Type | Best For | Cost |
|---------------|----------|------|
| **International (United Family)** | Routine care, English | High |
| **Public VIP** | Specialists, serious issues | Medium |
| **Public general** | Budget, minor issues | Low |

---

## 🎒 Settling In

### First Month Checklist

| Week | Tasks |
|------|-------|
| **Week 1** | SIM card, temporary housing, registration, basics |
| **Week 2** | Apartment search, work permit process begins |
| **Week 3** | Sign apartment, health check, bank account |
| **Week 4** | Move in, register new address, settle |

### Making Friends

| How | Notes |
|-----|-------|
| **Work colleagues** | Natural social circle |
| **Expat groups** | Beijing Expats Facebook, WeChat groups |
| **Sports/hobbies** | Hash House Harriers, Ultimate Frisbee, etc. |
| **Language exchange** | Meet locals wanting English practice |
| **Apps** | Meetup (needs VPN), WeChat groups |

### Finding Community

| Group | Focus |
|-------|-------|
| **The Beijinger** | Expat events, forums |
| **InterNations** | Professional expats |
| **WeChat groups** | Neighborhood-specific |
| **Embassy events** | National community |
| **Religious groups** | If applicable |

---

## 📦 Shipping Belongings

### Options

| Method | Time | Cost | Best For |
|--------|------|------|----------|
| **Air freight** | 1-2 weeks | $$$$$ | Urgent items |
| **Sea freight** | 6-10 weeks | $$ | Large shipments |
| **Checked luggage** | Instant | $$$ | Personal items |
| **Buy in China** | N/A | Varies | Most things |

### What to Bring vs Buy

**Bring:**
- Medications (with prescriptions)
- Electronics (phone, laptop)
- Specialty clothing (large sizes)
- Sentimental items
- Professional equipment

**Buy in China:**
- Furniture
- Kitchen items
- Bedding
- Basic electronics
- Most clothing

### Customs Considerations

- Used electronics: OK for personal use
- Books: May be inspected
- Food: Limited, processed OK
- Restricted: Political materials, weapons

---

## 🚸 If Bringing Family

### Schools

See `education.md` for details. Start process 6-12 months ahead for international schools.

### Spouse Employment

| Situation | Options |
|-----------|---------|
| **Dependent visa** | Cannot work legally |
| **Own work permit** | Full employment rights |
| **Freelance visa** | Self-employment option |
| **Remote work** | Gray area, technically illegal |

### Kids' Adjustment

| Age | Challenge | Solution |
|-----|-----------|----------|
| **0-5** | Minimal | Adapts easily |
| **6-12** | Social adjustment | International school community |
| **13+** | Significant | May resist, needs support |

---

## ⏰ Timelines

### Minimum Setup Time

| Task | Minimum Time |
|------|--------------|
| Work permit process | 4-8 weeks |
| Apartment finding | 1-2 weeks |
| Bank account | 1-3 days |
| Internet installation | 1-5 days |
| Feeling settled | 3-6 months |

### If Children (International School)

| Task | Timeline |
|------|----------|
| Research schools | 12+ months before |
| Applications | 6-12 months before |
| Interviews | 4-8 months before |
| Acceptance | 2-6 months before |
| Preparation | Summer before arrival |

---

## 💡 Tips from Long-Term Expats

1. **Learn some Chinese** — Even basics help enormously
2. **Embrace WeChat** — Resistance is futile
3. **Get a VPN that works** — Test before arrival
4. **Don't compare to home** — Beijing is different, not worse
5. **Make local friends** — Expat bubble limits experience
6. **Explore beyond Sanlitun** — Real Beijing is elsewhere
7. **Prepare for bureaucracy** — Patience required
8. **Keep sense of humor** — Things will go wrong
9. **Document everything** — Receipts, contracts, registrations
10. **Have exit plan** — Know what you'd need to leave quickly

---

*Last updated: February 2026*

### safety.md

# Beijing Safety & Legal Guide

> Last updated: February 2026 | Essential information on laws, regulations, and staying safe

## Overview

Beijing is generally very safe for visitors and residents. Violent crime against foreigners is rare. The main risks are: petty scams, traffic, air pollution, and unknowingly violating local laws. Understanding China's legal system is crucial.

---

## 🚨 Crime & Personal Safety

### Crime Level

| Type | Risk Level | Notes |
|------|------------|-------|
| Violent crime | Very Low | Rare against foreigners |
| Petty theft | Low-Medium | Pickpocketing at tourist spots |
| Scams | Medium | Tourist areas, see below |
| Traffic accidents | Medium | Dangerous driving culture |
| Assault | Very Low | Extremely rare |

### Safety by Area

| Area | Safety Level | Notes |
|------|--------------|-------|
| Sanlitun | Safe | Well-policed, night activity |
| CBD | Very Safe | Business district, cameras |
| Hutongs | Safe | Some dark alleys at night |
| Train stations | Medium | Pickpockets, watch belongings |
| Tourist sites | Safe | Scams more than crime |
| Outer suburbs | Safe | Less English support |

### Women's Safety

- Generally safe to walk alone, including at night
- Public transport safe but very crowded during rush hour
- Harassment rare but can happen in crowded spaces
- Women-only subway waiting areas available
- Trust your instincts

---

## 🎭 Common Scams

### Tea Ceremony Scam 🚨

**How it works:**
1. Young woman approaches, "practices English"
2. Invites you to "tea ceremony" or "art exhibition"
3. Bill arrives: ¥500-2,000+

**Prevention:** Never go anywhere with strangers who approach you

### Art Student Scam

**How it works:**
1. "Art student" invites you to gallery
2. Pressure to buy overpriced art

**Prevention:** Politely decline

### Fake Monks

**How it works:**
1. Person in monk robes asks for donation
2. Aggressive if refused

**Reality:** Real monks don't solicit on streets
**Prevention:** Politely decline and walk away

### Black Taxi/Unlicensed Drivers

**How it works:**
1. "Taxi? Taxi?" at airports/stations
2. No meter, inflated price
3. Sometimes dangerous routes

**Prevention:** Use DiDi or official taxi queue only

### Restaurant Scams

**How it works:**
1. Menu shows one price
2. Bill shows different price
3. "Service charge" or "special tea" added

**Prevention:** Photograph menu, check bill carefully

### Money Changing

**How it works:**
1. Better exchange rate offered
2. Fake bills given

**Prevention:** Use banks or ATMs only

---

## ⚖️ Legal System

### Key Points

- **Civil law system** — different from common law
- **Presumption of guilt** — prove innocence, not prosecution proving guilt
- **Detention:** Can be held 37 days before charges
- **Embassy access:** Right to contact embassy, but limited assistance
- **Lawyers:** Recommended for any legal issue

### Foreigners and the Law

- Laws apply equally to foreigners
- No special treatment (may be worse in political matters)
- "Cultural misunderstanding" is not a valid defense
- Fines and deportation common for minor offenses
- Prison sentences for serious violations

---

## 🔐 Mandatory Requirements

### 24-Hour Registration

**THE MOST IMPORTANT RULE:**

All foreigners must register with police within **24 hours** of arrival at any address.

| Situation | Who Registers |
|-----------|---------------|
| Hotel | Hotel does it automatically |
| Airbnb | Host should register (many don't) |
| Friend's home | YOU must go to PSB |
| Rental apartment | YOU must go to PSB |
| Moving apartments | Re-register within 24 hours |

**How to Register:**

1. Go to local PSB (Public Security Bureau / 派出所)
2. Bring: Passport, rental contract, landlord ID copy
3. Fill forms (Chinese, staff usually helps)
4. Receive registration slip
5. **Keep this slip** — needed for visa extensions

**Consequences of Not Registering:**
- Warning and fine (¥500-2,000 first offense)
- Detention for repeated violations
- Visa problems
- Deportation possible

### Work Permit Requirements

**Working illegally = serious offense**

| Situation | Legal Status |
|-----------|--------------|
| Tourist visa (L) | NO work allowed |
| Business visa (M) | NO work allowed |
| Work permit (Z visa + permit) | Legal to work |
| Student visa (X) | Limited work with approval |

**Consequences of Illegal Work:**
- Fine: ¥5,000-20,000
- Detention: 5-15 days
- Deportation
- 5-year entry ban

---

## 🚫 Prohibited Activities

### Drugs

**Zero tolerance policy:**

| Offense | Consequence |
|---------|-------------|
| Possession (any amount) | 5-15 years |
| Trafficking | 15 years to death penalty |
| Use (even marijuana) | Detention + forced treatment |
| Positive drug test | Same as possession |

**Note:** Testing positive can result in charges, even if consumed elsewhere

### Photography Restrictions

**Do NOT photograph:**
- Military installations
- Government buildings
- Police/security personnel
- Airports (security areas)
- Border crossings
- "No photography" signs

**Consequences:** Camera/phone confiscation, detention, espionage accusations

### Political Activities

**Avoid:**
- Protests or demonstrations
- Political organizing
- Distributing political material
- Discussing "sensitive topics" publicly (Tiananmen, Tibet, Taiwan, Uyghurs)
- Criticizing government/Party online

**Note:** Social media is monitored. WeChat messages can be used as evidence.

### Religious Activities

- Personal worship: Generally OK
- Proselytizing: Illegal
- Unauthorized religious gatherings: Illegal
- Religious materials distribution: Illegal

### VPN Usage

**Gray area:**

| Use | Legal Status |
|-----|--------------|
| Personal use (accessing Google) | Technically illegal but tolerated |
| Business VPN (authorized) | Legal |
| Selling/promoting VPN | Illegal, arrests made |
| Using VPN for illegal content | Illegal |

**Practical reality:** Millions use VPNs daily. Enforcement targets Chinese citizens and businesses, not tourists using Gmail.

---

## 🚗 Traffic Safety

### Pedestrian Dangers

| Hazard | Notes |
|--------|-------|
| **Electric scooters** | Silent, fast, ignore traffic rules |
| **Right turns on red** | Cars turn while you have green |
| **Red light running** | Common, always look both ways |
| **Bike lanes** | Shared with scooters, can be chaotic |

### Safety Tips

- **Always look both ways** even on one-way streets
- **Don't assume green = safe** — cars may still turn
- **Watch for electric scooters** — silent and fast
- **Use pedestrian bridges** when available
- **Cross with groups** when possible

### Driving Safety

See `driving.md` for full details, but:
- Driving culture is aggressive
- Rules frequently ignored
- Accidents common
- If possible, use DiDi rather than driving

---

## 📱 Digital Safety

### Internet Monitoring

**Assume all internet activity is monitored:**

| Platform | Status |
|----------|--------|
| WeChat | Monitored, censored |
| Weibo | Monitored, censored |
| Email (Chinese services) | Monitored |
| VPN traffic | Blocked but accessible |
| Foreign services | Blocked without VPN |

### Sensitive Topics Online

**Avoid discussing or sharing:**
- Tiananmen Square events
- Tibet independence
- Taiwan status
- Xinjiang/Uyghurs
- Hong Kong protests
- Criticism of leadership
- "Winnie the Pooh" (blocked as political meme)

### WeChat Caution

- Assume messages are read
- Don't share sensitive content
- Don't join political groups
- Be careful with forwarding
- Account can be banned

### VPN Best Practices

- Download before arriving in China
- Have multiple VPN options (they get blocked)
- Don't discuss VPN use on Chinese platforms
- Don't sell or promote VPN services

---

## 🏥 Health & Emergency

### Emergency Numbers

| Service | Number | Notes |
|---------|--------|-------|
| Police | 110 | Limited English |
| Ambulance | 120 | Limited English |
| Fire | 119 | |
| Traffic accident | 122 | |
| Tourist hotline | 12301 | English available |

### Hospitals for Foreigners

| Hospital | Type | Notes |
|----------|------|-------|
| United Family | International | English, expensive |
| Raffles Medical | International | Good for minor issues |
| Beijing Hospital (VIP) | Public + international wing | Cheaper than private |
| Peking Union Hospital | Public | Best for serious issues, crowded |

### If Arrested or Detained

1. **Request to contact embassy** — This is your right
2. **Do not sign anything** you don't understand
3. **Request interpreter**
4. **Do not resist** — cooperate physically
5. **Request lawyer** (embassy can provide list)
6. **Document everything** mentally

### Embassy Contact

| Country | Beijing Embassy Phone |
|---------|---------------------|
| USA | +86-10-8531-4000 |
| UK | +86-10-5192-4000 |
| Canada | +86-10-5139-4000 |
| Australia | +86-10-5140-4111 |
| EU states | Varies |

---

## 🔒 Protecting Your Belongings

### Hotel Safety

- Use safe for valuables
- Don't leave electronics visible
- Keep passport secure but accessible

### Street Safety

- Front pockets for wallet
- Bag across body, not on shoulder
- Phone secure, not sticking out of pocket
- Be aware in crowded areas

### Digital Security

- VPN for sensitive activities
- Don't use public WiFi for banking
- Two-factor authentication
- Phone pin/face lock

---

## ⚠️ Know Your Rights (and Limits)

### You Have Rights To:

- Contact your embassy
- Interpreter during questioning
- Refuse to answer (but may not help)
- Lawyer (after certain periods)
- Medical care if needed
- Know charges against you

### You Do NOT Have Rights To:

- Remain silent (no Miranda rights)
- Phone call immediately
- Release on bail automatically
- Trial by jury
- Public trial necessarily

---

## Quick Reference: What NOT To Do

1. ❌ Work on tourist/business visa
2. ❌ Forget to register with police
3. ❌ Carry or use any drugs
4. ❌ Photograph military/government
5. ❌ Discuss sensitive politics publicly
6. ❌ Join protests or demonstrations
7. ❌ Overstay your visa (even one day)
8. ❌ Drive without Chinese license
9. ❌ Sign documents you don't understand
10. ❌ Assume laws don't apply to foreigners

---

*Last updated: February 2026*

### startup.md

# Beijing Startup Guide 2025-2026

> Launching and growing a startup in China's capital: funding, ecosystem, and practical considerations.

## Overview

Beijing is China's startup capital, home to the country's largest concentration of tech companies, VCs, and entrepreneurial talent. The ecosystem centers on Zhongguancun, with government support and deep talent pools from top universities.

---

## 🌟 Why Beijing for Startups

### Advantages

| Factor | Details |
|--------|---------|
| **Talent pool** | Tsinghua, Peking University, top engineers |
| **VC concentration** | Most major China VCs headquartered here |
| **Government support** | Zhongguancun policies, subsidies |
| **Tech giants** | ByteDance, Baidu spin-offs, alumni network |
| **Market access** | 22 million local population |
| **Political center** | Government relationships matter |

### Challenges

| Factor | Reality |
|--------|---------|
| **Competition** | Fierce for talent, funding, customers |
| **Costs** | Higher than other cities |
| **Bureaucracy** | Complex regulations |
| **Language** | Most business in Chinese |
| **Work culture** | 996 expectations common |

---

## 💰 Funding Landscape

### Stage Overview (2025)

| Stage | Typical Range (¥) | Typical Range (USD) |
|-------|-------------------|---------------------|
| Angel/Pre-seed | 500K-5M | $70K-700K |
| Seed | 5M-20M | $700K-2.8M |
| Series A | 20M-100M | $2.8M-14M |
| Series B | 50M-300M | $7M-42M |
| Series C+ | 200M+ | $28M+ |

### Top Beijing VCs

| Firm | Stage Focus | Notable Investments |
|------|-------------|---------------------|
| **Sequoia China** | All stages | ByteDance, Meituan, JD |
| **Hillhouse** | Growth | Tencent, JD |
| **Source Code** | Early | ByteDance, Bilibili |
| **ZhenFund** | Seed | Many unicorns |
| **Matrix Partners** | Early/Growth | Broad portfolio |
| **Sinovation** | AI-focused | AI startups |
| **IDG Capital** | Multi-stage | Baidu, Tencent |
| **Gaorong Capital** | Growth | ByteDance, Meituan |
| **GGV Capital** | Cross-border | Global expansion |
| **Northern Light** | Early | Tech focus |

### Government Funding

| Program | Type | Amount |
|---------|------|--------|
| **Zhongguancun Fund** | Matching | Up to ¥10M match |
| **Beijing Innovation Fund** | Grant | ¥500K-2M |
| **High-tech Enterprise** | Tax break | 15% CIT rate |
| **R&D Subsidies** | Grant | Varies |
| **Talent Programs** | Support | Housing, incentives |

### Fundraising Reality

| Aspect | Reality |
|--------|---------|
| **Timeline** | 3-9 months typical |
| **Due diligence** | Thorough, relationship-based |
| **Terms** | More founder-friendly than before |
| **Language** | Pitch decks often in Chinese |
| **Relationships** | Warm intros matter enormously |

---

## 🏢 Company Setup

### Structure Options

| Structure | Ownership | Use Case |
|-----------|-----------|----------|
| **Chinese company** | 100% local | Chinese founders |
| **WFOE** | 100% foreign | Foreign founders, most cases |
| **VIE** | Indirect | Restricted sectors, complex |
| **Cayman + WFOE** | Offshore + China | VC-backed, standard structure |

### "Cayman Sandwich" Structure

Standard for VC-backed startups:

```
Cayman Holding Company (Investors invest here)
    ↓
Hong Kong Company (Intermediate)
    ↓
WFOE in Beijing (Operations)
```

**Why:** Allows foreign investment, familiar to VCs, clean exit path

### Setup Timeline

| Step | Timeline |
|------|----------|
| Offshore structure | 4-8 weeks |
| WFOE in Beijing | 6-10 weeks |
| Bank accounts | 2-4 weeks |
| Operational | 3-4 months total |

### Costs

| Item | Cost |
|------|------|
| Cayman setup | $3,000-8,000 |
| HK company | $1,000-3,000 |
| WFOE setup | ¥20,000-50,000 |
| Legal fees | $10,000-30,000 |
| Annual compliance | $15,000-30,000 |

---

## 🎯 Accelerators & Incubators

### Top Programs

| Program | Focus | Benefits |
|---------|-------|----------|
| **Tsinghua x-lab** | University spinoffs | Resources, mentorship |
| **Zhongguancun Inno Way** | All startups | Space, events, connections |
| **Sinovation Ventures** | AI | Funding + support |
| **Techstars** | Cross-border | Global network |
| **Plug and Play** | Corporate partnerships | Enterprise connections |
| **Microsoft Accelerator** | Tech | Azure credits, mentorship |
| **HAX** | Hardware | Shenzhen connection |

### Government Programs

| Program | Benefits |
|---------|----------|
| **Zhongguancun High-tech Enterprise** | Tax incentives, grants |
| **Beijing "Golden Seed"** | Early-stage support |
| **Haidian Innovation District** | Subsidized space, services |

### Incubator Space

| Type | Cost (¥/month) | Notes |
|------|----------------|-------|
| Hot desk | 500-1,500 | Flexible |
| Dedicated desk | 1,500-3,000 | More privacy |
| Private office | 3,000-10,000+ | Team space |
| Subsidized | Free-1,000 | Government programs |

---

## 👥 Building Teams

### Hiring Challenges

| Challenge | Reality |
|-----------|---------|
| **Competition** | ByteDance, Alibaba, etc. poach talent |
| **Salary expectations** | Tech talent expensive |
| **Equity understanding** | Varies, education needed |
| **Work culture** | 996 expectations |

### Salary Benchmarks (Startup)

| Role | Monthly (¥) | Notes |
|------|-------------|-------|
| Junior engineer | 15,000-25,000 | Fresh grad |
| Mid engineer | 30,000-50,000 | 3-5 years |
| Senior engineer | 50,000-80,000 | 5+ years |
| Tech lead | 60,000-100,000 | Management |
| Product manager | 25,000-60,000 | Varies by experience |

### Equity Compensation

| Role | Typical Range |
|------|---------------|
| Early employee (#1-5) | 0.5-2% |
| Employee #5-10 | 0.1-0.5% |
| Employee #10-30 | 0.05-0.2% |
| Later employees | 0.01-0.1% |

**Note:** ESOP pool typically 10-20% at seed stage

### Where to Find Talent

| Source | Best For |
|--------|----------|
| **Boss直聘** | All levels |
| **Liepin** | Mid/senior |
| **Maimai** | Referrals, networking |
| **Tsinghua/PKU** | New grads |
| **LinkedIn** | Expats, returnees |
| **ByteDance alumni** | Top talent |

---

## 🎪 Ecosystem Events

### Major Events

| Event | When | Focus |
|-------|------|-------|
| **GMIC** | Spring | Mobile/internet |
| **Startup Grind Beijing** | Monthly | Networking |
| **TechNode events** | Ongoing | Tech news |
| **Demo Day events** | Quarterly | Accelerator showcases |
| **36Kr events** | Ongoing | Media/industry |

### Where to Network

| Venue | Notes |
|-------|-------|
| **Zhongguancun Inno Way** | Startup hub |
| **WeWork Zhongguancun** | Coworking |
| **Tsinghua campus events** | University connection |
| **VC office hours** | Some funds offer |

### Online Communities

| Platform | Use |
|----------|-----|
| **36Kr (36氪)** | News, analysis |
| **PEdaily (投资界)** | Investment news |
| **IT桔子** | Company database |
| **WeChat groups** | Founders, investors |

---

## 🌏 For Foreign Founders

### Visa Considerations

| Path | Notes |
|------|-------|
| **Work permit via own company** | Possible but complex |
| **Startup visa** | Limited availability |
| **Investment visa** | If meeting thresholds |
| **Co-founder arrangement** | Chinese co-founder holds permit |

### Practical Considerations

| Factor | Reality |
|--------|---------|
| **Bank accounts** | Personal and company challenging |
| **Signing authority** | Need Chinese co-founder for many things |
| **Government relations** | Chinese speaker essential |
| **Local partnerships** | Critical for many industries |

### Recommended Approach

1. **Chinese co-founder** — If possible, essential for many functions
2. **Strong local team** — Operations, finance, HR
3. **Legal counsel** — China-experienced lawyers
4. **Patient capital** — China takes time

### Success Stories (Foreign Founders)

| Company | Founder | Notes |
|---------|---------|-------|
| **Xiaoju Kuaizhi** | Multiple | Didi early team included foreigners |
| **Various** | Y Combinator China | Some cross-border success |
| **Many** | — | Often with Chinese co-founders |

---

## 📊 Sector Landscape (2025)

### Hot Sectors

| Sector | Investment Level | Government Support |
|--------|-----------------|-------------------|
| **AI/LLM** | Very High | High |
| **Robotics** | High | High |
| **Biotech/Pharma** | High | High |
| **Clean Energy/EV** | High | Very High |
| **Semiconductor** | Very High | Very High |
| **Enterprise SaaS** | Medium | Medium |

### Cooling Sectors

| Sector | Status | Notes |
|--------|--------|-------|
| **Consumer Internet** | Mature | Hard to differentiate |
| **Crypto** | Banned | Not viable in China |
| **EdTech** | Regulated | Heavy restrictions |
| **Gaming** | Regulated | License requirements |

### Government Priority Industries

| Industry | Why |
|----------|-----|
| **Semiconductors** | Self-sufficiency |
| **AI** | Global competition |
| **New Energy** | Environmental goals |
| **Biotech** | Healthcare modernization |
| **Advanced Manufacturing** | Industrial upgrade |

---

## ⚠️ Common Pitfalls

1. **Underestimating complexity** — China is hard, takes longer than expected
2. **Wrong structure** — Get legal advice before setting up
3. **Ignoring regulations** — Rules change, stay compliant
4. **Over-relying on guanxi** — Relationships matter but product too
5. **Not localizing** — What works elsewhere may not work here
6. **Burning cash** — Runway matters, be efficient
7. **Talent mistakes** — Equity, culture, expectations
8. **IP protection** — Register early, protect assets

---

## 💡 Success Factors

| Factor | Why Important |
|--------|---------------|
| **Local insight** | Understanding Chinese users/market |
| **Speed** | Competition moves fast |
| **Capital efficiency** | Funding environment changing |
| **Government relations** | Increasingly important |
| **Talent retention** | Key people are everything |
| **Regulatory awareness** | Stay ahead of changes |

---

## 🛠️ Resources

### Essential Services

| Service | Providers |
|---------|-----------|
| **Legal** | Han Kun, Fangda, AllBright |
| **Accounting** | Big 4, local firms |
| **Incorporation** | CorpHub, Innoport |
| **Banking** | Bank of China, CMB |
| **Coworking** | WeWork, Kr Space, Ucommune |

### Information Sources

| Source | Use |
|--------|-----|
| **36Kr** | News, analysis |
| **TechNode** | English coverage |
| **IT桔子** | Company database |
| **PitchBook/CB Insights** | Data (paid) |
| **Crunchbase** | Company data |

---

*Last updated: February 2026*

### tech.md

# Beijing Tech Scene Guide 2025-2026

> Comprehensive guide to working in tech in Beijing: companies, salaries, ecosystem, and career advice.

## Overview

Beijing is China's tech capital, home to the country's largest tech companies (ByteDance, Baidu, JD.com, Xiaomi, Meituan, Didi) and a massive startup ecosystem centered around Zhongguancun — China's Silicon Valley.

---

## 💰 Tech Salaries in Beijing (2025-2026)

### Software Engineering

| Level | Monthly (¥) | Annual (¥) | Annual (USD) |
|-------|-------------|------------|--------------|
| Junior (0-2 yrs) | 15,000-25,000 | 180,000-300,000 | $25,000-42,000 |
| Mid-Level (3-5 yrs) | 30,000-50,000 | 360,000-600,000 | $50,000-84,000 |
| Senior (5-8 yrs) | 50,000-80,000 | 600,000-960,000 | $84,000-135,000 |
| Staff/Principal (8+ yrs) | 80,000-150,000 | 960,000-1,800,000 | $135,000-252,000 |

### Data Science & AI/ML

| Level | Monthly (¥) | Annual (¥) | Notes |
|-------|-------------|------------|-------|
| Data Scientist (Mid) | 35,000-55,000 | 420,000-660,000 | |
| Senior Data Scientist | 55,000-90,000 | 660,000-1,080,000 | |
| ML Engineer | 40,000-70,000 | 480,000-840,000 | |
| AI Lead | 80,000-150,000+ | 960,000-1,800,000+ | Hot market |

### Other Tech Roles

| Role | Annual Range (¥) | Annual Range (USD) |
|------|------------------|-------------------|
| Product Manager | 300,000-800,000 | $42,000-112,000 |
| DevOps/SRE | 300,000-700,000 | $42,000-98,000 |
| Engineering Manager | 600,000-1,500,000 | $84,000-210,000 |
| CTO (startup) | 1,000,000-3,000,000+ | $140,000-420,000+ |

### Foreigner Premium

| Context | Premium |
|---------|---------|
| Similar skills, no Chinese | +0-20% |
| Chinese language ability | +20-40% |
| Specific expertise (AI, etc.) | +30-50% |
| Executive/leadership | +50-100% |

**Note:** Premium shrinking as local talent improves

### Work Culture Context

| Factor | Reality |
|--------|---------|
| **996** | 9am-9pm, 6 days/week — declining but still common at startups |
| **Overtime** | Expected at many companies |
| **Work-life balance** | Improving at large companies |
| **Vacation** | Often 10-15 days + Chinese holidays |

---

## 🏢 Major Tech Companies in Beijing

### Big Tech (大厂)

| Company | Focus | Employees | Notes |
|---------|-------|-----------|-------|
| **ByteDance** | TikTok, content | 150,000+ | Highest salaries |
| **Baidu** | Search, AI | 40,000+ | AI leader |
| **JD.com** | E-commerce | 500,000+ | Logistics focus |
| **Xiaomi** | Hardware, IoT | 30,000+ | Consumer tech |
| **Meituan** | Local services | 100,000+ | Delivery super-app |
| **Didi** | Mobility | 15,000+ | Ride-hailing |
| **Kuaishou** | Short video | 30,000+ | TikTok competitor |
| **Sina/Weibo** | Social media | 5,000+ | "Chinese Twitter" |

### ByteDance Deep Dive

**The most desired employer in China tech:**

| Fact | Details |
|------|---------|
| **HQ** | Shangdi, Haidian |
| **Products** | TikTok, Douyin, Toutiao, Feishu |
| **Culture** | Flat, fast-paced, intense |
| **Compensation** | Top of market + equity |
| **Work hours** | Demanding but improving |
| **For foreigners** | Global roles available |

### Baidu

| Fact | Details |
|------|---------|
| **HQ** | Shangdi, Haidian |
| **Focus** | Search, AI, autonomous driving |
| **Culture** | More traditional, research-oriented |
| **For AI talent** | Apollo (autonomous), Ernie (LLM) |

### Internet Giants with Beijing Presence

| Company | Beijing Role |
|---------|--------------|
| **Alibaba** | Cloud, enterprise (smaller presence) |
| **Tencent** | Games, enterprise (smaller presence) |
| **NetEase** | Games |
| **Pinduoduo** | Growing presence |

### Global Companies

| Company | Beijing Focus | Notes |
|---------|---------------|-------|
| **Microsoft** | MSRA (research), sales | World-class research |
| **Google** | Limited | Engineering left after exit |
| **Amazon AWS** | China cloud | Growing |
| **Apple** | R&D presence | Secretive |
| **IBM** | Enterprise | Consulting focus |
| **Intel** | R&D | Hardware |

---

## 🚀 Startup Ecosystem

### Zhongguancun — China's Silicon Valley

**Key Stats:**
- 20,000+ tech companies
- $100B+ total investment historically
- Home to major VCs and accelerators
- Government support and incentives

### Investment Landscape (2025)

| Stage | Typical Range (¥) | Notes |
|-------|-------------------|-------|
| Angel | 1-5M | Individual investors, small funds |
| Seed | 5-20M | VC funds |
| Series A | 20-80M | Growth funding |
| Series B | 50-200M | Scaling |
| Series C+ | 200M+ | Late stage |

### Top Beijing VCs

| VC | Focus | Notable Investments |
|----|-------|---------------------|
| **Sequoia China** | All stages | ByteDance, Meituan |
| **Hillhouse Capital** | Growth | JD.com, Tencent |
| **Source Code** | Early stage | ByteDance seed |
| **ZhenFund** | Seed | Many unicorns |
| **Matrix Partners China** | Early/growth | — |
| **GGV Capital** | Cross-border | — |
| **IDG Capital** | Multi-stage | Baidu, Tencent |
| **Sinovation Ventures** | AI-focused | Kai-Fu Lee's fund |

### Hot Sectors (2025-2026)

| Sector | Investment Level | Notes |
|--------|-----------------|-------|
| **AI/LLM** | Very High | Government priority |
| **Robotics** | High | Manufacturing automation |
| **Biotech** | High | Healthcare focus |
| **Clean energy** | High | EV, solar, batteries |
| **Enterprise SaaS** | Medium | Growing market |
| **Consumer internet** | Lower | Mature market |
| **Crypto** | Banned | No legal path |

---

## 💼 Finding Tech Jobs

### Job Platforms

| Platform | Type | Best For |
|----------|------|----------|
| **Boss直聘 (BOSS Zhipin)** | Chinese | Most listings, all levels |
| **Liepin (猎聘)** | Chinese | Mid/senior roles |
| **LinkedIn** | International | Expat-friendly companies |
| **Maimai (脉脉)** | Chinese | Networking, referrals |
| **牛客 (Nowcoder)** | Chinese | New grads, tech |
| **V2EX** | Chinese | Developer community |

### For Foreigners

| Source | Notes |
|--------|-------|
| **Company career pages** | Direct apply to ByteDance, etc. |
| **LinkedIn** | Global roles |
| **Recruiters** | Executive search firms |
| **Referrals** | Best success rate |
| **The Beijinger/SmartShanghai** | Expat job boards |

### Interview Process

| Stage | What to Expect |
|-------|----------------|
| **Phone screen** | HR, basic qualification |
| **Technical 1** | Coding, algorithms |
| **Technical 2-3** | System design, domain knowledge |
| **Behavioral** | Culture fit, leadership |
| **Final** | Director/VP level |

**Note:** Chinese companies often have more interview rounds than Western counterparts

### Visa Sponsorship

| Company Type | Visa Support |
|--------------|--------------|
| Big tech | Good support, experienced |
| MNCs | Excellent support |
| Funded startups | Usually possible |
| Small startups | Hit or miss |

---

## 🖥️ Tech Hubs & Coworking

### Zhongguancun Area

| Location | Character |
|----------|-----------|
| **Inno Way (创业大街)** | Startup street, accelerators |
| **Tsinghua Science Park** | University spinoffs |
| **Zhongguancun Software Park** | Tech campuses |
| **Dongsheng Science Park** | Established companies |

### Coworking Spaces

| Space | Location | Price (¥/month) | Notes |
|-------|----------|-----------------|-------|
| **WeWork** | Multiple | 2,000-5,000 | International standard |
| **Ucommune** | Multiple | 1,500-4,000 | Chinese leader |
| **Soho 3Q** | Multiple | 1,500-3,500 | SOHO brand |
| **Kr Space** | Multiple | 1,200-3,000 | 36Kr affiliated |
| **Tencent WeSpace** | Limited | Varies | For portfolio companies |

---

## 🌐 Tech Community

### Events & Conferences

| Event | When | Focus |
|-------|------|-------|
| **GMIC (Global Mobile Internet Conference)** | Spring | Mobile, tech trends |
| **中国互联网大会** | Summer | Industry-wide |
| **QCon Beijing** | Various | Developer conference |
| **CSDN events** | Ongoing | Developer community |
| **ByteDance Tech Day** | Various | Internal but influential |

### Meetups & Groups

| Group | Focus |
|-------|-------|
| **GDG Beijing** | Google technologies |
| **Beijing JS** | JavaScript |
| **PyBeijing** | Python |
| **Startup Grind Beijing** | Entrepreneurs |
| **AWS User Group** | Cloud |
| **AI meetups** | ML/AI |

### Online Communities

| Platform | Community |
|----------|-----------|
| **V2EX** | Developer discussion |
| **CSDN** | Tutorials, blogs |
| **Juejin (掘金)** | Tech articles |
| **Zhihu (知乎)** | Q&A (tech topics) |
| **GitHub** | Open source |

---

## 📊 Foreigner in Chinese Tech

### Advantages

| Factor | Why |
|--------|-----|
| **English skills** | Global products need native speakers |
| **International perspective** | Valuable for expansion |
| **Different approach** | Fresh thinking valued |
| **Network** | Connections to global tech |

### Challenges

| Factor | Reality |
|--------|---------|
| **Language barrier** | Most meetings in Chinese |
| **Culture fit** | Different work norms |
| **Career ceiling** | Senior roles harder |
| **Competition** | Local talent very strong |
| **Work-life balance** | Cultural expectations |

### Best Roles for Foreigners

| Role | Why |
|------|-----|
| **International product** | TikTok global, etc. |
| **Research** | Microsoft Research, university labs |
| **Business development** | Cross-border deals |
| **Localization** | Language expertise |
| **Executive** | Strategic roles |

### Language Requirements

| Role Type | Chinese Needed |
|-----------|---------------|
| Global-facing | Minimal |
| Local team | Conversational minimum |
| Management | Professional level |
| Sales/BD | Fluent |

---

## 🎓 Upgrading Skills

### Local Learning

| Resource | Focus |
|----------|-------|
| **MOOCs (MOOC中国)** | Chinese courses |
| **极客时间** | Tech courses |
| **Coursera/edX** | Needs VPN |
| **University courses** | Part-time programs |

### Certifications Valued

| Cert | Weight |
|------|--------|
| **Alibaba Cloud** | High in China |
| **AWS** | Good internationally |
| **Google Cloud** | Moderate |
| **PMP** | Management roles |

---

## 💡 Career Advice

### For New Arrivals

1. **Learn survival Chinese** — Even basics help
2. **Build WeChat network** — Professional networking happens here
3. **Start with MNC or big tech** — Better visa support, easier adjustment
4. **Join communities** — Meetups, online groups
5. **Be patient** — Takes 6-12 months to understand market

### For Career Growth

1. **Learn professional Chinese** — Opens more doors
2. **Understand local business** — Not just tech
3. **Build mixed network** — Chinese and international
4. **Consider startup later** — After understanding ecosystem
5. **Stay current** — China tech moves fast

### Red Flags

- Company can't explain visa sponsorship
- Salary paid in cash or offshore
- "We'll fix the visa later"
- No HR department
- Unlicensed "consulting" arrangement

---

*Last updated: February 2026*

### transport.md

# Beijing Transportation Guide 2025-2026

> Last updated: February 2026 | Currency: ¥1 CNY ≈ $0.14 USD

## Overview

Beijing has world-class public transportation. The subway system is the largest globally by length, and costs are incredibly low. The city is designed for metro + DiDi combination. Most expats don't need cars.

---

## 🚇 Beijing Subway (地铁)

### Network Overview

| Stat | Data |
|------|------|
| **Lines** | 27 operating lines |
| **Stations** | 470+ stations |
| **Length** | 800+ km (world's longest) |
| **Daily riders** | 10+ million |
| **Hours** | ~5:00 AM – 11:00 PM |

### Key Lines for Expats

| Line | Color | Key Stops | Notes |
|------|-------|-----------|-------|
| **Line 1** | Red | Tiananmen, Wangfujing, Guomao, Sihui | Main east-west, always crowded |
| **Line 2** | Blue loop | Dongzhimen, Jianguomen, Fuxingmen | Ring around city center |
| **Line 10** | Light blue loop | Sanlitun, CBD, Zhongguancun, Olympic Park | Expat favorite, long loop |
| **Line 4** | Teal | Zoo, Summer Palace, PKU, Zhongguancun | University line |
| **Line 5** | Purple | Temple of Heaven, Lama Temple, Tiantongyuan | North-south central |
| **Line 6** | Gold | Chaoyang, Tongzhou | East-west express |
| **Line 13** | Yellow | Wudaokou, Huilongguan | Tech area, very crowded |
| **Line 14** | Pink | CBD, Chaoyang Park, 798 | Newer, convenient |
| **Line 15** | Purple | Shunyi, Wangjing | To expat suburbs |
| **Airport Express** | Gray | Dongzhimen → T2 → T3 | Direct to airport |

### Fare System

**Distance-based pricing:**

| Distance | Fare (¥) |
|----------|----------|
| 0-6 km | 3 |
| 6-12 km | 4 |
| 12-22 km | 5 |
| 22-32 km | 6 |
| 32+ km | +1 per 20 km |

**Examples:**
- Sanlitun → Guomao: ¥3
- Sanlitun → Wudaokou: ¥5
- CBD → Capital Airport: ¥25 (Airport Express)

### Payment Methods

| Method | How | Notes |
|--------|-----|-------|
| **Yikatong Card** | Tap card | ¥20 deposit, reloadable |
| **WeChat/Alipay** | QR code scan | Most convenient |
| **Apple Pay** | NFC | Supported on newer gates |
| **Single ticket** | Machine | Cash or mobile payment |

### Getting a Yikatong

1. **Purchase:** Any subway station, ¥20 deposit + credit
2. **Top up:** Stations, convenience stores, WeChat
3. **Refund:** Return card for deposit at service center
4. **Tip:** WeChat/Alipay transit codes work just as well

### Subway Tips

- ✅ **Peak hours:** 7:30-9:00 AM, 5:30-7:30 PM (avoid if possible)
- ✅ **AC stations:** All stations air-conditioned
- ✅ **English announcements:** All lines
- ✅ **Signage:** Chinese and English
- ❌ **Security:** Bag X-ray at EVERY station (add 3-5 minutes)
- ❌ **Crowding:** Lines 1, 13, 10 extremely crowded rush hour
- 📱 **Apps:** Beijing Subway app, Baidu Maps, Amap

### Women's Safety

- Dedicated women-only waiting areas on some platforms
- Report harassment to staff or police
- Generally safe, but stay aware during rush hour crowding

---

## 🚗 DiDi (滴滴) — Ride-Hailing

### Overview

DiDi is China's Uber (actually bought Uber China). Essential for Beijing life.

### Service Types

| Type | Chinese | Use | Price |
|------|---------|-----|-------|
| **Express (快车)** | kuài chē | Standard, most common | Base rate |
| **Premier (专车)** | zhuān chē | Nicer cars | +30-50% |
| **Luxury (豪华车)** | háo huá chē | Mercedes, BMW | +100-200% |
| **Taxi (出租车)** | chū zū chē | Hail official taxi | Metered |
| **Carpool (拼车)** | pīn chē | Shared ride | -30-40% |

### Typical Prices

| Route | Express (¥) | Time |
|-------|-------------|------|
| Sanlitun → CBD | 25-40 | 15-25 min |
| Sanlitun → Airport | 100-150 | 40-60 min |
| CBD → Wudaokou | 50-80 | 30-45 min |
| Short trip (3km) | 15-25 | 10-15 min |
| Shunyi → CBD | 80-150 | 60-90 min |

### Setting Up DiDi

1. Download DiDi app (English version available)
2. Register with phone number
3. Link WeChat Pay or Alipay
4. Set language to English in settings
5. Save common addresses (home, office)

### DiDi Tips

- 📍 **Pin location:** Double-check pickup point on map
- 📞 **Driver calls:** Have destination in Chinese ready
- 🚗 **Plate number:** Verify plate before getting in
- ⏰ **Peak times:** +1.5-2x surge pricing
- 🌧️ **Rain:** Extremely hard to get cars, prices spike
- 💬 **Translation:** App has built-in translation feature
- ⭐ **Rating:** Drivers rate passengers too

### Surge Pricing Times

| Time | Surge |
|------|-------|
| Weekday 8-9 AM | 1.2-1.5x |
| Weekday 5-7 PM | 1.3-1.8x |
| Friday night 10 PM+ | 1.5-2.0x |
| Rain (any time) | 2.0-3.0x |
| Holiday periods | 1.5-2.5x |

---

## 🚕 Taxis (出租车)

### Overview

Traditional taxis still exist but increasingly hard to hail. Most drivers use DiDi.

### Metered Rates

| Component | Rate |
|-----------|------|
| **Flag fall** | ¥13 (first 3 km) |
| **Per km** | ¥2.3 |
| **Night surcharge (11 PM-5 AM)** | +20% |
| **Fuel surcharge** | ¥1-3 |

### Hailing a Taxi

- **Street hail:** Possible but harder than before
- **Taxi stands:** At malls, hotels, hospitals
- **DiDi taxi:** Easier to get via app
- **Airport queue:** Official taxi line at arrivals

### Taxi Tips

- ✅ Always use meter — refuse "flat rate" offers
- ✅ Get receipt (发票 fāpiào) if needed for expense
- ❌ Don't expect English — have destination in Chinese
- ❌ Avoid "black" taxis (unlicensed) at train/airport

---

## 🚌 Buses

### Overview

Extensive but complex network. Mostly used by locals. Not recommended for newcomers due to language barrier and complexity.

### Basics

- **Fare:** ¥2 (flat rate most routes)
- **Payment:** Yikatong or cash
- **Hours:** ~5:30 AM – 10:00 PM
- **Frequency:** 5-20 min depending on route

### When Useful

- Metro doesn't reach your destination
- Scenic routes (through hutongs)
- Very cheap long-distance within city

### Not Recommended Because

- No English announcements (most routes)
- Complex route system
- Slow in traffic
- Hard to know when to get off

---

## 🚴 Bike Sharing

### Available Services

| Service | Color | Notes |
|---------|-------|-------|
| **Meituan** | Yellow | Most common |
| **Hello Bike** | Blue | Good coverage |
| **Didi Bike** | Green | DiDi's bikes |

### How It Works

1. Download app (WeChat/Alipay also work)
2. Scan QR code on bike
3. Ride
4. Lock bike at destination (designated areas)
5. Payment automatically deducted

### Pricing

| Service | Rate |
|---------|------|
| **Per ride** | ¥1.5 per 30 min |
| **Monthly pass** | ¥10-25 |
| **Deposit** | Usually ¥0 via Zhima Credit |

### Bike Tips

- 🚲 **Check bike first:** Brakes, tires, seat
- 📍 **Parking zones:** Must park in designated areas or fined
- 🚦 **Rules:** Bikes allowed on most roads, use bike lanes
- ❄️ **Winter:** Riding in -10°C is brutal
- 😷 **Pollution:** N95 mask recommended on high AQI days

---

## ✈️ Airport Transport

### Beijing Capital Airport (PEK)

| Option | Time | Cost (¥) | Notes |
|--------|------|----------|-------|
| **Airport Express** | 25 min to Dongzhimen | 25 | Best option, no traffic |
| **DiDi/Taxi** | 40-90 min (traffic) | 100-180 | Door-to-door |
| **Airport Bus** | 60-90 min | 25-30 | Multiple routes |

**Airport Express route:**
Terminal 3 → Terminal 2 → Sanyuanqiao → Dongzhimen

**Hours:** 6:00 AM – 11:00 PM

### Beijing Daxing Airport (PKX)

| Option | Time | Cost (¥) | Notes |
|--------|------|----------|-------|
| **Daxing Airport Express** | 19 min to Caoqiao | 35 | New line |
| **DiDi/Taxi** | 45-90 min | 150-250 | Far south of city |
| **High-speed train** | 35 min to Beijing West | 35 | Limited service |

### Which Airport?

| Airline | Typical Airport |
|---------|-----------------|
| Air China | PEK |
| China Eastern | Both |
| China Southern | PKX (main hub) |
| International carriers | Mostly PEK |
| Budget carriers | PKX |

---

## 🚄 High-Speed Rail

### Beijing Stations

| Station | Location | Lines | Notes |
|---------|----------|-------|-------|
| **Beijing South (北京南)** | South city | Shanghai, Tianjin | Major |
| **Beijing West (北京西)** | West city | Xi'an, Shenzhen | Major |
| **Beijing (北京站)** | East city | Older routes | Central |
| **Beijing North (北京北)** | Xicheng | Badaling, Zhangjiakou | Great Wall train |

### Sample Journey Times

| Route | Time | Price (¥) |
|-------|------|----------|
| Beijing → Shanghai | 4.5h | 550-1,750 |
| Beijing → Tianjin | 30 min | 55-95 |
| Beijing → Xi'an | 4.5h | 525-1,600 |
| Beijing → Great Wall (Badaling) | 25 min | 35 |

### Booking

- **12306.cn:** Official site (Chinese)
- **Trip.com/Ctrip:** English interface, slight markup
- **ID required:** Passport for foreigners

---

## 📊 Cost Comparison

### Monthly Transport Costs

| Profile | Mode | Cost (¥/month) |
|---------|------|----------------|
| Metro commuter | Subway only | 150-300 |
| Subway + occasional DiDi | Mixed | 300-600 |
| Heavy DiDi user | Mostly DiDi | 1,000-2,500 |
| Car owner | Own vehicle | 2,000-5,000+ |
| Shunyi with driver | Driver service | 8,000-12,000 |

### Beijing vs Other Cities

| Item | Beijing (¥) | Shanghai | London | NYC |
|------|-------------|----------|--------|-----|
| Subway ticket | 3-10 | 3-10 | ¥40+ | ¥25+ |
| Monthly pass | ~500* | ~500* | ¥1,200+ | ¥950 |
| Taxi per km | 2.3 | 2.5 | ¥15+ | ¥20+ |
| DiDi 5km | 20-35 | 20-35 | N/A | N/A |

*Beijing/Shanghai have no unlimited monthly passes — this is estimated spending

---

## 🚗 Driving (See also driving.md)

### Quick Summary

| Issue | Reality |
|-------|---------|
| **License plate** | Lottery system — years of waiting |
| **Traffic** | Horrific (worst in China) |
| **Parking** | Expensive, hard to find |
| **Recommendation** | Don't drive unless in Shunyi |

### Plate Restrictions

| Plate | Restriction |
|-------|-------------|
| **Beijing plates** | One day/week banned (rotating) |
| **Provincial plates** | Banned 7AM-8PM on 5th Ring+ |
| **Electric (green)** | No restrictions |

---

## Essential Apps

| App | Purpose | English |
|-----|---------|---------|
| **DiDi** | Ride-hailing | Yes |
| **Baidu Maps** | Navigation | Limited |
| **Amap (高德)** | Navigation | Yes |
| **Beijing Subway** | Metro routes | Yes |
| **Meituan** | Bike sharing | Limited |
| **12306** | Train tickets | No |
| **Ctrip/Trip.com** | Train/flight | Yes |

---

## Pro Tips

1. **Subway + DiDi:** Best combo for 90% of trips
2. **Rush hour:** Avoid 8-9 AM, 5:30-7:30 PM if possible
3. **Rain:** DiDi becomes impossible — use subway
4. **Airport Express:** Always faster than taxi during rush hour
5. **Save addresses in Chinese:** Screenshot or keep in notes
6. **Bike share for last mile:** Perfect metro → destination connection
7. **Yikatong for buses too:** If you take occasional buses

---

*Last updated: February 2026*

### visas.md

# Beijing Visa Guide 2025-2026

> Complete guide to Chinese visa options: work, study, business, and residence permits.

## 📋 Visa Types Overview

| Visa Type | Letter | Purpose | Duration | Work Allowed |
|-----------|--------|---------|----------|--------------|
| **Tourist** | L | Tourism | 30-90 days | ❌ No |
| **Business** | M | Business activities | 30-180 days | ❌ No |
| **Work** | Z | Employment | 30 days (then permit) | ✅ Yes |
| **Student** | X1/X2 | Study | Varies | Limited |
| **Family** | S1/S2 | Family reunion | Varies | ❌ No |
| **Private** | Q1/Q2 | Visit Chinese relatives | Varies | ❌ No |
| **Journalist** | J | Media work | Varies | ✅ Yes (media only) |
| **Crew** | C | Transit crew | Short | ❌ No |
| **Transit** | G | Transit | 72-144h | ❌ No |

---

## 👔 Work Visa (Z Visa) & Work Permit

### Overview

Working legally in China requires:
1. **Z Visa** — Entry visa (valid 30 days)
2. **Work Permit** — Authorization to work
3. **Residence Permit** — Long-term stay

### Work Permit Categories (2025)

| Category | Who Qualifies | Benefits |
|----------|---------------|----------|
| **A (Top Talent)** | High-level talent, specialists | Streamlined process, 5-year permit |
| **B (Professional)** | Bachelor's + 2 years experience | Standard process, 1-2 year permit |
| **C (Temporary)** | Interns, seasonal | Limited, shorter permit |

### Category A Requirements

- **Option 1:** High-level talent (recognized awards, significant contributions)
- **Option 2:** Points system score 85+
- **Option 3:** Urgently needed talent list

### Category B Requirements

| Requirement | Details |
|-------------|---------|
| **Age** | Under 60 (extendable) |
| **Health** | Pass health examination |
| **Education** | Bachelor's or higher |
| **Experience** | 2+ years relevant work |
| **No criminal record** | Police certificate |
| **Employer** | Legitimate China employer |

### Points System

| Factor | Points |
|--------|--------|
| **Education** | PhD: 20, Master: 15, Bachelor: 10 |
| **Work experience** | Up to 15 points (2+ years in field) |
| **Annual salary** | Up to 20 points (higher = more) |
| **Mandarin HSK** | HSK 4+: 5 points |
| **Age** | Under 55: 15, 55-60: 10 |
| **Location** | Varies by city |
| **Field** | Bonus for priority industries |

**Scoring:** A category = 85+, B category = 60-84, C category = below 60

### Application Process

**Step 1: Work Permit Notification (Employer)**

| Task | Timeline |
|------|----------|
| Employer applies to SAFEA | 5-15 business days |
| Documents: Offer letter, employer license, your documents | — |
| Receive notification letter | — |

**Step 2: Z Visa (You)**

| Task | Timeline |
|------|----------|
| Apply at Chinese embassy/consulate | 4-10 business days |
| Documents: Passport, notification letter, photos | — |
| Z visa valid 30 days from issue | — |

**Step 3: Entry & Work Permit (In China)**

| Task | Timeline |
|------|----------|
| Enter China on Z visa | Within validity |
| Health examination | 1-3 days |
| Apply for work permit | 15-20 business days |
| Receive work permit card | — |

**Step 4: Residence Permit**

| Task | Timeline |
|------|----------|
| Apply at PSB Exit-Entry | 10-15 business days |
| Documents: Work permit, passport, photos, lease | — |
| Receive residence permit (1-5 years) | — |

**Total Timeline:** 6-12 weeks (from start to residence permit)

### Required Documents

**For Work Permit Notification:**
- Passport copy
- Photo (white background)
- Educational certificates (authenticated)
- Work experience proof (authenticated)
- Police clearance (authenticated)
- Health certificate
- Employment contract
- Employer business license

**Authentication:**
- Documents must be notarized and authenticated
- Process: Notary → State authentication → Chinese embassy authentication
- OR: Use Hague Apostille if applicable

### Costs

| Item | Cost | Notes |
|------|------|-------|
| **Authentication (home country)** | $200-500 | Varies by country |
| **Z visa** | $140-200 | Varies by nationality |
| **Health exam** | ¥600-800 | In China |
| **Work permit** | ¥0-1,000 | Employer usually pays |
| **Residence permit** | ¥400-800 | Based on duration |
| **Agent fees** | ¥5,000-15,000 | If using agent |

---

## 📚 Student Visa (X1/X2)

### Types

| Visa | Duration | Purpose |
|------|----------|---------|
| **X1** | Long-term (6+ months) | Degree programs, long study |
| **X2** | Short-term (<6 months) | Language course, short programs |

### Requirements

| Requirement | Details |
|-------------|---------|
| **Admission letter** | From accredited institution |
| **JW201/JW202 form** | Visa application form from school |
| **Financial proof** | Sufficient funds for study |
| **Health check** | May be required |
| **Valid passport** | 6+ months validity |

### X1 → Residence Permit

Students on X1 must convert to residence permit within 30 days of entry.

### Student Work Rules

| Activity | Allowed |
|----------|---------|
| **Full-time study** | ✅ Yes |
| **Internship (approved)** | ✅ With permission |
| **Part-time work** | ❌ Generally no |
| **Full-time work** | ❌ No |

---

## 💼 Business Visa (M)

### What You CAN Do

- Attend meetings
- Negotiate contracts
- Inspect facilities
- Attend trade fairs
- Market research

### What You CANNOT Do

- Work for Chinese company
- Receive Chinese salary
- Sign contracts as employee
- Provide services for pay

### Entry Options

| Type | Duration | Notes |
|------|----------|-------|
| **Single entry** | 30-90 days | One entry |
| **Double entry** | 30-90 days each | Two entries |
| **Multiple entry** | 6-12 months | Many entries, 30-90 days each stay |

### Requirements

| Document | Details |
|----------|---------|
| Invitation letter | From Chinese company |
| Business license copy | Of inviting company |
| Itinerary | Flight, hotel bookings |
| Company letter | From your employer |
| Passport | 6+ months validity |

---

## 👨‍👩‍👧 Family/Dependent Visa (S1/S2)

### For Family of Work Permit Holders

| Visa | Duration | Notes |
|------|----------|-------|
| **S1** | Long-term (180+ days) | Needs residence permit |
| **S2** | Short-term (<180 days) | Visit only |

### Requirements

| Document | Details |
|----------|---------|
| Sponsor's work permit | Copy |
| Sponsor's residence permit | Copy |
| Relationship proof | Marriage cert, birth cert |
| Invitation letter | From sponsor |
| Accommodation proof | Lease or hotel |

### S1 → Residence Permit

Family members on S1 must apply for residence permit within 30 days.

### Work Rights

| Status | Can Work? |
|--------|-----------|
| **S1 residence permit** | ❌ No (must get own work permit) |
| **S2** | ❌ No |

---

## 🏠 Residence Permit

### Types by Purpose

| Purpose | Base Visa | Duration |
|---------|-----------|----------|
| **Work** | Z | 1-5 years |
| **Study** | X1 | Up to study duration |
| **Family** | S1 | Up to sponsor's permit |
| **Journalist** | J1 | 1 year |

### Renewal

| Timeline | Action |
|----------|--------|
| **30 days before expiry** | Start renewal process |
| **Documents** | Similar to initial application |
| **Processing** | 10-15 business days |

### Address Changes

Must update residence permit within 10 days of moving.

---

## 🌟 Permanent Residence (Green Card)

### Who Qualifies

| Category | Requirements |
|----------|--------------|
| **Work-based** | 4+ years continuous work, 3+ years tax payment above threshold |
| **Investment** | Stable investment of $500,000+ for 3 years |
| **Family-based** | Marriage to Chinese citizen for 5+ years |
| **High-level talent** | Recognized contributions to China |

### Benefits

- No work permit needed
- Open bank accounts easily
- Buy property freely
- Re-enter without visa

### Reality

- Very difficult to obtain
- Few approved annually
- Long processing time
- Extensive documentation

---

## ⏱️ Visa Processing Times

| Visa Type | Normal | Express |
|-----------|--------|---------|
| Tourist (L) | 4 business days | 2-3 days |
| Business (M) | 4 business days | 2-3 days |
| Work (Z) | 4-5 business days | 2-3 days |
| Student (X) | 4-5 business days | 2-3 days |

**Note:** Times vary by consulate and nationality

---

## 🚨 Important Rules

### Registration

- Register with police within 24 hours
- Hotels do this automatically
- Private residence = you must go to PSB

### No Overstay

| Overstay | Consequence |
|----------|-------------|
| 1-10 days | ¥500/day fine |
| 10+ days | Fine + detention possible |
| Significant | 5-year entry ban |

### No Illegal Work

| Violation | Consequence |
|-----------|-------------|
| Working without permit | ¥5,000-20,000 fine |
| Repeat offense | Detention + deportation |
| Severe cases | 5-10 year ban |

### Visa-Free Transit

| Hours | Eligibility | Notes |
|-------|-------------|-------|
| **144-hour** | 54 countries | Must transit to third country |
| **24-hour** | Most countries | Stay in airport area |

---

## 📊 Decision Guide

| Situation | Visa Type |
|-----------|-----------|
| Job offer in Beijing | Z visa → Work permit |
| Short business trip | M visa |
| Tourism only | L visa |
| University degree | X1 visa |
| Language study (<6 months) | X2 visa |
| Spouse has work permit | S1 visa |
| Visit Chinese family | Q1/Q2 visa |
| Transit through Beijing | G visa or visa-free |

---

## 💡 Tips

1. **Start early** — Process takes 2-3 months minimum
2. **Use agent** — First-time applicants benefit from help
3. **Authenticate documents** — Don't underestimate this step
4. **Keep copies** — Of everything, everywhere
5. **Know your category** — A/B/C affects your process
6. **Health check in China** — Even if done abroad, China may require again
7. **Employer matters** — Good employer makes process smooth
8. **Don't overstay** — Even 1 day creates problems

---

*Last updated: February 2026*

### visitor-attractions.md

# Beijing Visitor Guide: Attractions (2025-2026)

## Must-See Attractions

### Truly Worth It ✅

| Attraction | Why It's Worth It | Price (¥) | Time Needed | Best Time |
|------------|-------------------|-----------|-------------|-----------|
| **The Great Wall (Mutianyu)** | Iconic, well-restored, cable car available, fewer crowds | 45 (entry) + 120 (cable car round trip) | Full day | Morning, avoid holidays |
| **Forbidden City (故宫)** | Largest palace complex in world, imperial history | 60 (Apr-Oct), 40 (Nov-Mar) | 4-6h | Book online 10 days ahead |
| **Temple of Heaven (天坛)** | Stunning architecture, park with locals doing tai chi | 15-35 | 3-4h | Early morning for local activities |
| **Summer Palace (颐和园)** | Beautiful gardens, lake, imperial retreat | 30 (Apr-Oct), 20 (Nov-Mar) | 4-5h | Spring or autumn |
| **798 Art District** | Contemporary art, galleries, cafes, photography heaven | FREE (galleries vary) | 3-5h | Afternoon/evening |
| **Jingshan Park** | Best panoramic view of Forbidden City | 2 | 1-2h | Sunset |
| **Hutongs (Nanluoguxiang area)** | Historic alleyways, authentic Beijing life | FREE | 2-4h | Morning or evening |
| **Lama Temple (雍和宫)** | Active Tibetan Buddhist temple, stunning | 25 | 1-2h | Morning |
| **National Museum of China** | World-class, comprehensive Chinese history | FREE (book online) | 3-4h | Avoid weekends |

### Worth It With Caveats ⚠️

| Attraction | Caveat | Recommendation |
|------------|--------|----------------|
| **Great Wall (Badaling)** | Extremely crowded, touristy | Go to **Mutianyu** or **Jinshanling** instead |
| **Tiananmen Square** | Security checks, early closing | Worth seeing once, but don't expect much |
| **Bird's Nest/Water Cube** | Exterior more impressive than interior | Just walk around Olympic Park, skip interior tickets |
| **Panjiayuan Antique Market** | 90% fake "antiques" | Fun for browsing/bargaining, don't expect real antiques |
| **Wangfujing Street** | Tourist trap shopping | Skip the "snack street" (scorpions are for tourists) |

---

## Tourist Traps to AVOID ❌

### 1. **Badaling Great Wall**
- **Problem**: 70% of all Great Wall visitors go here — packed shoulder-to-shoulder
- **Reality**: Cable car queues can be 2+ hours on holidays
- **Alternative**: Mutianyu (40% less crowded, cable car + toboggan), Jinshanling (wild section), Huanghuacheng (lakeside)

### 2. **"Tea Ceremony" Scams**
- **Problem**: Young women approach foreigners to "practice English," invite to "tea ceremony"
- **Reality**: Bill arrives: ¥500-2,000+ for tea. Classic Beijing scam.
- **Rule**: Never accept invitations from strangers approaching you on the street

### 3. **Wangfujing Snack Street**
- **Problem**: Scorpions, starfish, etc. are "for tourists" — no local eats this
- **Reality**: Prices 5-10x higher than real street food
- **Alternative**: Gui Jie (Ghost Street) for authentic late-night food

### 4. **Rickshaw Tours in Hutongs**
- **Problem**: Often ¥200-500 for 30-minute ride
- **Reality**: Worth ¥50-80 maximum
- **Alternative**: Walk, rent a bike, or book through reputable tour company

### 5. **Unlicensed Taxi Drivers at Airport/Train Stations**
- **Problem**: "Taxi? Taxi?" — unlicensed drivers charge 3-5x normal rates
- **Reality**: Can be unsafe, no recourse if problems
- **Alternative**: Use DiDi app or official taxi queue ONLY

### 6. **"Art Students" Near Tourist Sites**
- **Problem**: Claim to be art students, invite you to "gallery exhibition"
- **Reality**: Hard-sell for overpriced, low-quality artwork
- **Rule**: Politely decline and walk away

---

## Free/Cheap Experiences Worth Your Time

### Best Free Experiences

| Experience | Location | Notes |
|------------|----------|-------|
| **Olympic Forest Park** | North of Bird's Nest | Huge park, locals exercising, free entry |
| **Houhai Lake Walking** | Xicheng | Evening lights, bars, historic area |
| **Ritan Park Morning** | Chaoyang | Tai chi, sword dancing, traditional exercises |
| **CCTV Building (exterior)** | CBD | Iconic architecture, night photography |
| **Sanlitun People-Watching** | Chaoyang | Beijing's trendy scene |
| **Qianmen Street** | South of Tiananmen | Historic commercial street, free walking |
| **Ditan Park** | Dongcheng | Altar of Earth, peaceful |
| **Liulichang Cultural Street** | Xicheng | Calligraphy, art supplies, antiques atmosphere |

### Best Value Experiences

| Experience | Cost (¥) | Why It's Worth It |
|------------|----------|-------------------|
| **Jingshan Park** | 2 | Best Forbidden City views |
| **Beihai Park** | 10 | Imperial garden, white dagoba, boating |
| **Public bike rental** | 1-2/30min | Explore hutongs freely |
| **Local breakfast stall** | 10-20 | Jianbing (crepe), doujiang (soy milk), youtiao |
| **Temple of Heaven morning pass** | 15 | Park only, see locals exercising |

---

## Attraction Prices Reference (2025-2026)

| Attraction | Standard Price (¥) | Notes |
|------------|-------------------|-------|
| Forbidden City | 60 (summer) / 40 (winter) | Book 10 days ahead on WeChat |
| Great Wall - Mutianyu | 45 + 120 (cable) | Total ¥165 with round-trip cable |
| Great Wall - Badaling | 45 (summer) / 35 (winter) | Cable car extra ¥140 |
| Summer Palace | 30 / 20 | Combined ticket ¥60/50 |
| Temple of Heaven | 15 (park) / 35 (buildings) | Morning entry ¥15 for park activities |
| Lama Temple | 25 | |
| National Museum | FREE | Book online, passport required |
| Capital Museum | FREE | Book online |
| 798 Art District | FREE entry | Individual galleries may charge |
| Jingshan Park | 2 | Best value in Beijing |
| Beihai Park | 10 (winter) / 20 (summer) | Boating ¥60-100/hour |
| Ming Tombs | 45-65 | Changling most impressive |
| National Centre for Performing Arts | 30 (tour) | "Egg" building |
| Beijing Zoo + Panda House | 15 + 5 | Budget option for pandas |

**Currency note**: ¥1 CNY ≈ $0.14 USD ≈ €0.13 EUR

---

## Great Wall Section Comparison

| Section | Distance | Crowds | Difficulty | Best For |
|---------|----------|--------|------------|----------|
| **Mutianyu** | 70km (1.5h) | Medium | Easy-Medium | First-timers, families |
| **Badaling** | 60km (1h) | VERY HIGH | Easy | Disabled access, skip if possible |
| **Jinshanling** | 130km (2h) | Low | Medium-Hard | Hikers, photographers |
| **Simatai** | 120km (2h) | Low | Hard | Night tours (unique!) |
| **Huanghuacheng** | 80km (1.5h) | Low | Medium | Lakeside views, swimming nearby |
| **Jiankou** | 90km (2h) | Very Low | HARD | Wild wall enthusiasts (unrestored) |

**Recommendation:** 
- First visit → **Mutianyu** (best balance)
- Photography → **Jinshanling** (dramatic, fewer people)
- Unique experience → **Simatai Night** (only section open at night)

---

## Booking Tips

### Online Reservations (REQUIRED)

Many attractions require advance booking:

| Attraction | How to Book | When to Book |
|------------|-------------|--------------|
| Forbidden City | WeChat mini-program "故宫博物院" | 10 days ahead (sells out!) |
| National Museum | Website or WeChat | 1-7 days ahead |
| Great Wall (Mutianyu) | WeChat "慕田峪长城" | Day before usually OK |
| Summer Palace | WeChat mini-program | 1-3 days ahead |
| Temple of Heaven | WeChat or Meituan | Day before OK |

**CRITICAL:** Bring your passport — required for entry at ALL attractions.

### Best Apps for Booking

| App | Use For |
|-----|---------|
| **WeChat** | Most attraction bookings |
| **Meituan (美团)** | Discounted tickets, bundles |
| **Ctrip/Trip.com** | English interface, slight markup |
| **Klook** | English, easy cancellation |

---

## Pro Tips from Expats

1. **Book Forbidden City 10 days ahead** — It WILL sell out, especially weekends
2. **Go to Mutianyu, not Badaling** — Trust every guidebook on this
3. **Early morning Temple of Heaven** — See locals doing tai chi, fan dancing, choir singing
4. **Avoid Golden Week** — Oct 1-7 is nightmare level crowds everywhere
5. **798 on weekdays** — Weekends packed with Instagram crowds
6. **Jingshan sunset** — ¥2 for the best view in Beijing
7. **Download WeChat BEFORE arrival** — Many bookings require WeChat mini-programs
8. **Carry passport always** — Required for every major attraction

---

## Seasonal Considerations

| Season | Best Attractions | Avoid |
|--------|------------------|-------|
| **Spring (Mar-May)** | Summer Palace (flowers), parks | Great Wall (sandstorm risk) |
| **Summer (Jun-Aug)** | Evening activities, hutongs | Midday outdoor sites (35°C+) |
| **Autumn (Sep-Nov)** | Everything! Best season | Nothing — perfect time |
| **Winter (Dec-Feb)** | Forbidden City (snow photos), hot springs | Great Wall (icy, cold) |

---

*Last updated: February 2026. Prices are approximate and may vary by season.*

### visitor-itineraries.md

# Beijing Visitor Itineraries (2025-2026)

## Overview

Beijing is massive (16,400 km²) with spread-out attractions. Plan strategically by area to minimize transit time.

**Key Principles:**
- Book Forbidden City 10 days ahead (mandatory)
- Cluster attractions by district
- Start early (8am) to beat crowds
- Great Wall needs a full day
- Allow buffer for security checks

---

## 1-Day Itinerary: "Essential Beijing"

**Best for:** Layover or extremely limited time

### Schedule

| Time | Activity | Area | Notes |
|------|----------|------|-------|
| 6:00 | Wake up | — | Early start essential |
| 7:00-7:30 | Local breakfast | Near hotel | Jianbing + soy milk |
| 8:00-8:30 | Tiananmen Square | Dongcheng | Security takes 20-30 min |
| 8:30-12:30 | Forbidden City | Dongcheng | 4 hours minimum, enter south exit north |
| 12:30-13:00 | Jingshan Park | Dongcheng | ¥2, climb for Forbidden City panorama |
| 13:00-14:00 | Lunch | Nanluoguxiang | Walk from Jingshan, hutong dining |
| 14:00-15:30 | Hutong walking | Nanluoguxiang | Explore alleys, shops, cafes |
| 16:00-18:00 | Temple of Heaven | Dongcheng | Park activities, iconic architecture |
| 18:30-20:00 | Dinner | Qianmen or Wangfujing | Beijing duck recommended |
| 20:00+ | Evening walk | Houhai or Sanlitun | Nightlife, bars if desired |

**Total Cost:** ~¥150-250 (excluding meals)
- Forbidden City: ¥60
- Jingshan: ¥2
- Temple of Heaven: ¥35
- Transport: ¥30-50

---

## 3-Day Itinerary: "Classic Beijing"

### Day 1: Imperial Beijing

| Time | Activity | Details |
|------|----------|---------|
| 7:30 | Breakfast | Hotel or local jianbing stall |
| 8:30-12:30 | Forbidden City | Enter Meridian Gate, exit north |
| 12:30-13:30 | Jingshan Park + Lunch | Climb hill, eat at nearby hutong |
| 14:00-16:00 | Beihai Park | Imperial garden, boating optional |
| 16:30-18:30 | Houhai Lake area | Walk around lake, old Beijing vibe |
| 19:00 | Dinner | Kao Rou Ji (grilled meat) or duck |

### Day 2: Great Wall Day

| Time | Activity | Details |
|------|----------|---------|
| 6:00 | Wake up | — |
| 7:00 | Depart hotel | DiDi or organized tour |
| 9:00-14:00 | Mutianyu Great Wall | Cable car up, walk/toboggan down |
| 15:30 | Return to Beijing | Traffic can be heavy |
| 17:00 | Rest at hotel | You'll be tired |
| 19:00 | Dinner | Hot pot or Gui Jie night food street |
| 21:00 | Optional | Sanlitun for nightlife |

### Day 3: Culture & Temples

| Time | Activity | Details |
|------|----------|---------|
| 6:00-8:00 | Temple of Heaven Park | Morning exercises with locals |
| 8:00-10:00 | Temple buildings | Echo Wall, Hall of Prayer |
| 10:30-12:00 | Lama Temple | Active Buddhist temple |
| 12:00-13:00 | Lunch | Wudaokou or Guijie area |
| 14:00-17:00 | 798 Art District | Contemporary art, galleries |
| 17:30-19:00 | Dinner | Modern Chinese at 798 or CBD |
| 19:30 | Optional | Acrobatics show or Peking Opera |

**3-Day Cost:** ~¥600-800 (excluding meals, accommodation)
- Attractions: ¥300-350
- Great Wall trip: ¥200-300 (transport + entry + cable)
- Local transport: ¥100-150

---

## 7-Day Itinerary: "Comprehensive Beijing"

### Day 1: Arrival & Orientation

| Time | Activity | Notes |
|------|----------|-------|
| Arrival | Airport transfer | Airport Express or DiDi |
| Afternoon | Hotel check-in | Rest if jetlagged |
| Evening | Sanlitun exploration | Get bearings, dinner, SIM card |
| Night | Early sleep | Adjust to timezone |

### Day 2: Imperial Center

| Time | Activity |
|------|----------|
| 8:00-12:30 | Forbidden City (full exploration) |
| 12:30-14:00 | Jingshan Park + lunch |
| 14:30-17:00 | Beihai Park |
| 17:30-19:30 | Qianmen Street walking |
| 20:00 | Peking Duck dinner (Dadong or Siji Minfu) |

### Day 3: Great Wall (Mutianyu)

| Time | Activity |
|------|----------|
| 7:00 | Depart Beijing |
| 9:30-15:00 | Great Wall exploration |
| 17:00 | Return to city |
| 19:00 | Casual dinner, rest |

### Day 4: Temples & Hutongs

| Time | Activity |
|------|----------|
| 6:30-9:00 | Temple of Heaven (morning activities) |
| 9:30-11:30 | Lama Temple |
| 12:00-14:00 | Lunch & Confucius Temple |
| 14:30-18:00 | Hutong bike tour (Nanluoguxiang/Drum Tower area) |
| 18:00 | Drum Tower sunset view |
| 19:00 | Hutong dinner |

### Day 5: Modern Beijing

| Time | Activity |
|------|----------|
| 10:00-14:00 | 798 Art District |
| 14:30-16:30 | Olympic Park (Bird's Nest exterior, Olympic Forest Park) |
| 17:00-19:00 | CBD exploration (CCTV Building, China World) |
| 20:00 | Fine dining in CBD or Sanlitun |

### Day 6: Day Trip - Summer Palace

| Time | Activity |
|------|----------|
| 8:30 | Depart for Summer Palace |
| 9:00-14:00 | Summer Palace (full exploration) |
| 14:30-16:30 | Old Summer Palace (Yuanmingyuan) ruins |
| 17:00-19:00 | Wudaokou area (university district, Korean food) |
| 20:00 | Houhai evening bars |

### Day 7: Flexible / Shopping / Departure

**Option A: More Sightseeing**
- National Museum of China (free, 3-4h)
- Capital Museum
- Prince Gong's Mansion

**Option B: Shopping**
- Silk Market (bargaining required)
- Sanlitun Taikoo Li
- SKP (luxury)

**Option C: Day Trip**
- Ming Tombs + Changling
- Fragrant Hills (autumn colors)
- Jinshanling Great Wall (quieter section)

---

## Themed Itineraries

### History Buff (4 Days)

| Day | Focus | Sites |
|-----|-------|-------|
| 1 | Imperial | Forbidden City, Jingshan, National Museum |
| 2 | Imperial II | Summer Palace, Old Summer Palace |
| 3 | Ming Dynasty | Ming Tombs, Great Wall |
| 4 | Religious | Temple of Heaven, Lama Temple, Confucius Temple, Bell/Drum Towers |

### Photography Focus (5 Days)

| Day | Focus | Best Times |
|-----|-------|------------|
| 1 | Forbidden City | Golden hour morning, 8:00 AM |
| 2 | Great Wall (Jinshanling) | Sunrise, golden hour |
| 3 | Hutongs + Houhai | Blue hour, night |
| 4 | 798 + CBD skyline | Afternoon + night |
| 5 | Temple of Heaven + parks | Sunrise with locals |

### Family with Kids (5 Days)

| Day | Activities |
|-----|------------|
| 1 | Forbidden City (keep moving), Jingshan climb |
| 2 | Great Wall Mutianyu (toboggan!) |
| 3 | Beijing Zoo + Pandas, Olympic Park |
| 4 | Science & Technology Museum, Shichahai boat |
| 5 | Happy Valley theme park OR Badaling Safari World |

### Art & Culture (4 Days)

| Day | Focus |
|-----|-------|
| 1 | 798 Art District (full day) |
| 2 | National Art Museum, Liulichang antique street |
| 3 | Hutong galleries, M Woods, Red Gate Gallery |
| 4 | Peking Opera, tea ceremony, calligraphy class |

---

## Seasonal Adjustments

### Summer (June-August)
- Start EARLY (6-7 AM) to avoid heat
- Great Wall by 9 AM, leave by 1 PM
- Schedule indoor activities (museums) for midday
- Evening activities: Houhai, rooftop bars

### Winter (December-February)
- Forbidden City in snow is magical (if lucky)
- Shorter days — plan for 5 PM darkness
- Indoor activities: National Museum, shopping, hot pot
- Hot springs day trip option

### Autumn (September-November)
- Best season — do everything
- Fragrant Hills for fall colors
- Great Wall photography optimal
- Book everything further ahead (peak season)

### Spring (March-May)
- April sandstorms possible — check forecast
- Cherry blossoms at Yuyuantan Park (late March-April)
- Summer Palace beautiful
- Book Forbidden City 10+ days ahead

---

## Logistics Tips

### Transport Between Sites

| Route | Best Option | Time | Cost |
|-------|-------------|------|------|
| Hotel → Forbidden City | Subway + walk | Varies | ¥5-10 |
| Forbidden City → Temple of Heaven | Subway Line 2 → Line 5 | 30 min | ¥4 |
| City → Mutianyu | DiDi or tour bus | 1.5-2h | ¥200-400 DiDi |
| City → 798 | Subway Line 14 | 45 min | ¥5-8 |
| Temple of Heaven → Lama Temple | Subway Line 5 | 30 min | ¥4 |

### Daily Budget Estimates

| Style | Per Day (¥) | USD |
|-------|-------------|-----|
| Budget | 300-500 | $42-70 |
| Mid-range | 600-1,000 | $84-140 |
| Comfortable | 1,000-2,000 | $140-280 |
| Luxury | 2,000+ | $280+ |

Excludes accommodation.

---

## Avoid These Days

| Period | Why | Impact |
|--------|-----|--------|
| **Oct 1-7 (Golden Week)** | National Day holiday | 10x crowds, 2x prices |
| **Chinese New Year (Jan/Feb)** | Lunar New Year | Some things closed, huge crowds |
| **May 1-5 (Labor Day)** | Public holiday | Very crowded |
| **Tomb Sweeping (Apr)** | 3-day holiday | Busy but manageable |

---

*Last updated: February 2026*

### visitor-lodging.md

# Beijing Visitor Lodging Guide (2025-2026)

## Overview

Beijing accommodation ranges from ¥100/night hostels to ¥5,000+ luxury hotels. Location is CRITICAL due to the city's size — a wrong choice means 1-2 hours extra commuting daily.

**Key Decision:** 
- Tourists → **Dongcheng** (near Forbidden City) or **Sanlitun/Chaoyang** (modern, convenient)
- Business → **CBD** (Guomao area)
- Budget → **Wudaokou** or outer **Dongcheng**

---

## Area Guide

### 🏆 Dongcheng District (Best for Sightseeing)

**Pros:**
- Walking distance to Forbidden City, Tiananmen
- Historic hutong atmosphere
- Best for first-time visitors
- Temple of Heaven, Lama Temple nearby

**Cons:**
- Limited nightlife
- Fewer international restaurants
- Older hotel stock (except boutiques)

| Budget | Examples | Price/Night (¥) |
|--------|----------|-----------------|
| Budget | Peking Youth Hostel, Leo Hostel | 100-250 |
| Mid-range | Hotel Kapok, Novotel Xinqiao | 500-900 |
| Boutique | Orchid Hotel, The Emperor | 800-1,500 |
| Luxury | Waldorf Astoria, Mandarin Oriental Wangfujing | 2,000-5,000 |

**Best Streets:** Wangfujing, Dongsi, Nanluoguxiang area

### 🌟 Sanlitun / Chaoyang (Best for Lifestyle)

**Pros:**
- Best dining and nightlife
- International atmosphere
- Easy subway access
- Near embassies (good for visa runs)

**Cons:**
- 30-45 min to Forbidden City
- Can be noisy
- More expensive

| Budget | Examples | Price/Night (¥) |
|--------|----------|-----------------|
| Mid-range | Holiday Inn Express, Home Inn Plus | 400-700 |
| Upscale | CHAO Hotel, Intercontinental Sanlitun | 900-1,800 |
| Luxury | Opposite House, Rosewood Beijing | 2,000-4,500 |

**Best Spot:** Within walking distance of Taikoo Li

### 💼 CBD / Guomao (Best for Business)

**Pros:**
- Business hub, conference centers
- Excellent luxury hotels
- Near CCTV building, China World Mall
- Line 1 & 10 intersection

**Cons:**
- Soulless corporate area
- Not walkable for sightseeing
- Expensive

| Budget | Examples | Price/Night (¥) |
|--------|----------|-----------------|
| Mid-range | Courtyard by Marriott, Holiday Inn Express | 500-800 |
| Business | JW Marriott, Shangri-La CBD | 1,200-2,000 |
| Luxury | Park Hyatt, China World Summit Wing | 2,500-5,000+ |

### 🏛️ Xicheng (Historic West)

**Pros:**
- Near Houhai lakes, hutongs
- Historic character
- Beihai Park nearby
- More local feel

**Cons:**
- Older infrastructure
- Fewer modern hotels
- Taxi/DiDi needed for some attractions

| Budget | Examples | Price/Night (¥) |
|--------|----------|-----------------|
| Budget | Various hostels | 80-200 |
| Boutique | Houhai area B&Bs | 400-800 |
| Mid-range | Doubletree Xicheng | 600-1,000 |

### 🎓 Wudaokou / Haidian (Budget & Students)

**Pros:**
- Cheapest area with decent quality
- University atmosphere
- Good Korean food
- Near Summer Palace

**Cons:**
- Far from city center (45+ min)
- Less tourist-friendly
- Few high-end options

| Budget | Examples | Price/Night (¥) |
|--------|----------|-----------------|
| Budget | University area hostels | 80-150 |
| Mid-range | Hanting, Home Inn | 200-400 |
| Upscale | Aman Summer Palace | 5,000+ (splurge) |

---

## Hotel Types

### International Luxury Chains

| Hotel | Location | Price/Night (¥) | Best For |
|-------|----------|-----------------|----------|
| Park Hyatt Beijing | CBD | 2,500-4,500 | Business, skyline views |
| Rosewood Beijing | Sanlitun | 2,500-4,000 | Design lovers, lifestyle |
| Waldorf Astoria | Wangfujing | 2,500-4,500 | Classic luxury, location |
| Aman Summer Palace | Haidian | 5,000-10,000+ | Ultimate splurge, unique |
| Four Seasons | Chaoyang | 2,000-3,500 | Families, consistent quality |
| Mandarin Oriental | Wangfujing | 2,500-4,000 | Service, sightseeing base |
| The Peninsula | Wangfujing | 2,800-4,500 | Classic luxury, Rolls Royce fleet |

### Boutique & Unique

| Hotel | Style | Price/Night (¥) | Notes |
|-------|-------|-----------------|-------|
| The Opposite House | Design | 2,000-3,500 | Best design hotel, Sanlitun |
| CHAO Hotel | Modern Chinese | 1,000-2,000 | Art-focused, Sanlitun |
| Orchid Hotel | Hutong boutique | 800-1,500 | Authentic courtyard experience |
| The Emperor | Luxury hutong | 1,500-2,500 | Imperial design |
| Hotel Côté Cour | Courtyard | 1,200-2,000 | Romantic, peaceful |
| Grace Beijing | Art hotel | 800-1,500 | 798 Art District |

### Value International Brands

| Chain | Typical Price (¥) | Quality | Notes |
|-------|------------------|---------|-------|
| Courtyard by Marriott | 500-900 | Good | Consistent, Bonvoy points |
| Holiday Inn Express | 400-700 | Good | Breakfast included |
| Novotel | 500-900 | Good | Good locations |
| Ibis | 300-500 | Basic+ | Budget reliable |
| Hampton by Hilton | 400-700 | Good | Hilton points |

### Chinese Domestic Chains

| Chain | Price (¥) | Quality | English Support |
|-------|----------|---------|-----------------|
| Atour (亚朵) | 400-800 | Very Good | Limited |
| Orange Hotel | 300-500 | Good | Limited |
| Ji Hotel (全季) | 300-500 | Good | Limited |
| Home Inn Plus | 250-400 | Decent | Minimal |
| Hanting | 200-350 | Basic | Minimal |

**Tip:** Chinese chains offer better value but expect language barriers.

### Hostels

| Hostel | Area | Dorm (¥) | Private (¥) | Vibe |
|--------|------|----------|-------------|------|
| Peking International YH | Dongcheng | 80-120 | 250-400 | Social, central |
| Leo Hostel | Wangfujing | 80-150 | 300-450 | Party, rooftop bar |
| Sunrise Hostel | Houhai | 70-100 | 200-350 | Relaxed, lakeside |
| Great Wall Box House | Badaling | 100-150 | 300-400 | Near wall |

---

## Booking Platforms

### Best Platforms for Beijing

| Platform | Best For | Notes |
|----------|----------|-------|
| **Ctrip/Trip.com** | All hotels, Chinese chains | Best prices, English app |
| **Booking.com** | International chains | Good but often blocked in China |
| **Agoda** | Budget options | Good for Asia |
| **Hotel Direct** | Luxury | Best rates often direct |
| **Meituan** | Chinese hotels | Cheapest but Chinese only |
| **Airbnb** | Limited | Heavily regulated, use with caution |

**Pro Tips:**
1. Book via Ctrip for Chinese chains — much cheaper than international sites
2. Check hotel website for packages (spa, dining credits)
3. Booking.com may require VPN to access in China
4. WeChat mini-programs often have exclusive deals

### Airbnb Warning ⚠️

Airbnb in Beijing is **heavily regulated**:
- Host must have license (most don't)
- Foreigners must register at PSB (hosts rarely help)
- Risk of booking being cancelled
- **Recommendation:** Use hotels or licensed serviced apartments

---

## Accommodation by Traveler Type

### First-Time Tourist

**Best Choice:** Dongcheng, near Wangfujing or Qianmen

**Recommendations:**
| Budget | Hotel | Why |
|--------|-------|-----|
| Budget | Leo Hostel | Central, social, rooftop |
| Mid | Hotel Kapok | Hutong feel, modern comfort |
| Upscale | Waldorf Astoria | Location + quality |

### Business Traveler

**Best Choice:** CBD (Guomao) or Lufthansa area

**Recommendations:**
| Budget | Hotel | Why |
|--------|-------|-----|
| Mid | Courtyard CBD | Reliable, good location |
| Business | JW Marriott | Conference facilities |
| Luxury | Park Hyatt | Best views, executive floors |

### Family with Kids

**Best Choice:** Chaoyang (space) or Dongcheng (convenience)

**Recommendations:**
| Budget | Hotel | Why |
|--------|-------|-----|
| Mid | Holiday Inn Express | Breakfast, family rooms |
| Upscale | Four Seasons | Kids programs, pools |
| Luxury | Kerry Hotel | Large rooms, great pool |

### Couple / Romantic

**Best Choice:** Hutong boutique or Sanlitun design hotel

**Recommendations:**
| Budget | Hotel | Why |
|--------|-------|-----|
| Mid | Orchid Hotel | Courtyard romance |
| Upscale | The Opposite House | Stunning design, rooftop |
| Luxury | Rosewood | Spa, dining, intimacy |

### Long Stay (1+ month)

**Best Choice:** Serviced apartment in Chaoyang

**Options:**
| Type | Price/Month (¥) | Examples |
|------|-----------------|----------|
| Budget | 5,000-8,000 | Local apartments (Lianjia) |
| Mid | 10,000-18,000 | Ascott, Somerset |
| Luxury | 20,000-40,000 | Oakwood, East Beijing residences |

---

## Seasonal Pricing

| Season | Price Impact | Notes |
|--------|--------------|-------|
| Peak (Apr-May, Sep-Oct) | +30-50% | Book 1-2 months ahead |
| Golden Week (Oct 1-7) | +100-200% | Book 3+ months ahead |
| Chinese New Year | Variable | Some hotels closed |
| Summer (Jun-Aug) | Normal | Hot but not peak |
| Winter (Nov-Feb) | -20-30% | Best deals |

---

## Practical Tips

### What to Expect

- **Check-in:** Usually 2-3 PM
- **Passport:** Required at check-in, copied
- **Registration:** Hotel registers you with PSB (automatic)
- **Deposits:** Many hotels require ¥200-500 cash or card hold
- **Internet:** Most hotels have WiFi, but VPN needed for Western sites
- **Breakfast:** Usually included at mid-range+

### Red Flags

- ❌ No passport mentioned = may not accept foreigners
- ❌ "No foreign guests" — some budget hotels can't register foreigners
- ❌ Unlicensed Airbnbs — registration problems
- ❌ Way below market rate — likely scam or terrible quality

### Must-Ask Before Booking

1. "Do you accept foreign guests?" (for budget hotels)
2. "Is VPN/internet fast?" (for business travelers)
3. "Airport transfer available?" (luxury hotels usually include)
4. "Is breakfast included?"

---

## Transport from Hotels to Key Sites

| Area | → Forbidden City | → Great Wall | → Airport |
|------|------------------|--------------|-----------|
| Dongcheng | 15 min subway | 2h by car | 1h (Airport Express) |
| Sanlitun | 30 min subway | 1.5h by car | 45 min (car) |
| CBD | 20 min subway | 2h by car | 40 min (car) |
| Wudaokou | 45 min subway | 1.5h by car | 1h+ (subway) |

---

## Price Summary (Per Night)

| Category | Range (¥) | Range (USD) |
|----------|-----------|-------------|
| Hostel dorm | 70-150 | $10-21 |
| Hostel private | 200-400 | $28-56 |
| Budget hotel | 200-400 | $28-56 |
| Mid-range | 400-900 | $56-125 |
| Upscale | 900-2,000 | $125-280 |
| Luxury | 2,000-5,000+ | $280-700+ |

---

*Last updated: February 2026. Prices fluctuate by season and booking platform.*

### visitor-tips.md

# Beijing Visitor Tips & Day Trips (2025-2026)

## Essential Pre-Arrival Checklist

### Before You Leave Home

| Priority | Task | Why |
|----------|------|-----|
| 🔴 CRITICAL | Download VPN | Cannot download inside China |
| 🔴 CRITICAL | Download WeChat + verify phone | Everything runs on WeChat |
| 🔴 CRITICAL | Get Alipay (Tour Pass for foreigners) | Mobile payment is essential |
| 🟡 Important | Download Baidu Maps or Amap | Google Maps doesn't work |
| 🟡 Important | Book Forbidden City | Sells out 10 days ahead |
| 🟡 Important | Download offline translator | Google Translate works offline |
| 🟢 Helpful | Get Didi app | Chinese Uber |
| 🟢 Helpful | Book Great Wall transport | Tours or DiDi in advance |

### Essential Apps

| App | Purpose | English? |
|-----|---------|----------|
| **VPN (ExpressVPN, Astrill)** | Access Google, Instagram, etc. | Yes |
| **WeChat (微信)** | Everything — chat, pay, book tickets | Yes |
| **Alipay (支付宝)** | Backup payment | Yes |
| **Didi (滴滴)** | Ride-hailing | Yes |
| **Baidu Maps / Amap** | Navigation | Amap has English |
| **Pleco** | Chinese dictionary | Yes |
| **Google Translate** | Camera translation, offline | Yes |
| **Meituan (美团)** | Food delivery, tickets | Limited |
| **Ctrip/Trip.com** | Train/flight/hotel | Yes |

**VPN CRITICAL:** Install and TEST before arriving. Cannot download inside China. Recommended: ExpressVPN, Astrill, NordVPN (some work better than others - changes frequently).

---

## Money & Payments

### Cash vs Mobile

| Method | Acceptance | Notes |
|--------|------------|-------|
| **WeChat Pay** | 99% | Most common |
| **Alipay** | 99% | Equally common |
| **Cash** | 60% | Declining, some places refuse |
| **Credit Card** | 30% | Only big hotels/malls |

### Setting Up Mobile Payment (Foreigners)

**WeChat Pay:**
1. Download WeChat
2. Verify with non-Chinese phone number
3. Link international credit card (Visa/Mastercard work since 2023)
4. May need to verify passport in-app

**Alipay Tour Pass:**
1. Download Alipay
2. Use "Tour Pass" feature
3. Load money from international card
4. Works for 90 days, up to ¥10,000

**Pro Tips:**
- Link BOTH apps — some vendors only take one
- Carry ¥500-1,000 cash as backup
- Small vendors, street food often require mobile payment
- ATMs: Bank of China has best foreign card acceptance

### Budget Reference

| Expense | Low | Mid | High |
|---------|-----|-----|------|
| Hostel | ¥80 | ¥150 | ¥300 |
| Hotel | ¥300 | ¥700 | ¥2,000+ |
| Meal (local) | ¥25 | ¥50 | ¥100 |
| Meal (nice) | ¥100 | ¥200 | ¥500+ |
| Subway | ¥3 | ¥5 | ¥10 |
| DiDi ride | ¥20 | ¥50 | ¥100 |
| Attraction | ¥0 | ¥40 | ¥150 |

---

## Communication

### Language Survival

**Reality check:** English is NOT widely spoken in Beijing. Even in tourist areas, expect communication challenges.

**Essential Phrases (with pinyin):**

| English | Chinese | Pinyin |
|---------|---------|--------|
| Hello | 你好 | nǐ hǎo |
| Thank you | 谢谢 | xiè xie |
| How much? | 多少钱？ | duō shao qián? |
| Too expensive | 太贵了 | tài guì le |
| I don't understand | 我不懂 | wǒ bù dǒng |
| Where is...? | ...在哪里？ | ...zài nǎ lǐ? |
| Toilet | 厕所/洗手间 | cè suǒ / xǐ shǒu jiān |
| I want this | 我要这个 | wǒ yào zhè ge |
| Check please | 买单/结账 | mǎi dān / jié zhàng |
| No spicy | 不要辣 | bú yào là |

**Communication Strategies:**
1. **Screenshots:** Save address in Chinese characters
2. **Translation apps:** Point camera at menus/signs
3. **Show pictures:** Of food, attractions, etc.
4. **Hotel card:** Keep hotel business card with Chinese address

### SIM Cards

| Option | Cost (¥) | Data | Notes |
|--------|----------|------|-------|
| China Mobile | 50-100 | 5-10GB/month | Best coverage |
| China Unicom | 50-100 | 5-10GB/month | Better for foreigners |
| Airport SIM | 100-200 | 1-2GB | Convenient but expensive |
| eSIM (Airalo) | $15-30 | 1-3GB | Pre-arrival option |

**Buy at:** Airport arrival hall, or China Unicom store (bring passport)

---

## Health & Safety

### Medical Kit

| Item | Why |
|------|-----|
| N95/KN95 masks | Air pollution (AQI 150+) |
| Hand sanitizer | Public hygiene |
| Basic medicines | Pharmacies require Chinese |
| Prescription copies | For customs if needed |
| Travel insurance docs | Hospital may need upfront payment |

### Air Quality (AQI)

| AQI | Level | Action |
|-----|-------|--------|
| 0-50 | Good | Enjoy outdoor activities |
| 51-100 | Moderate | Sensitive people be aware |
| 101-150 | Unhealthy (sensitive) | Limit prolonged outdoor |
| 151-200 | Unhealthy | Mask recommended, limit outside |
| 201-300 | Very unhealthy | Stay indoors, N95 required outside |
| 300+ | Hazardous | Avoid going out |

**Apps to check:** WeChat AQI mini-programs, aqicn.org, Air Matters app

**Best AQI:** Autumn (Sep-Nov), after rain
**Worst AQI:** Winter heating season (Nov-Feb)

### Emergency Numbers

| Service | Number | Notes |
|---------|--------|-------|
| Police | 110 | Limited English |
| Ambulance | 120 | Limited English |
| Fire | 119 | — |
| Tourist Hotline | 12301 | English available |

---

## Cultural Etiquette

### Do's ✅

- **Accept things with both hands** — Business cards, gifts, money
- **Toast lower** — When clinking glasses, keep yours lower than elders/seniors
- **Try everything offered** — Refusing food is impolite
- **Carry tissues** — Public toilets often don't have paper
- **Learn basic Chinese** — Even "hello" and "thank you" appreciated
- **Be patient with crowds** — Personal space concept is different
- **Respect photography rules** — Many temples ban photos inside

### Don'ts ❌

- **Don't tip** — Not expected, can be awkward
- **Don't discuss politics** — Taiwan, Tibet, Tiananmen — avoid completely
- **Don't stick chopsticks upright** — Resembles funeral incense
- **Don't give clocks as gifts** — "Giving clock" sounds like "attending funeral"
- **Don't write names in red** — Associated with death
- **Don't expect queuing** — Pushing is normal (improving but still...)
- **Don't be surprised by staring** — Foreigners attract attention outside tourist areas

### Restaurant Culture

- **Sharing:** Dishes are communal, placed in center
- **Lazy Susan:** Spin to share dishes
- **Rice:** Often comes at the END (it's a filler)
- **Bones/shells:** Spit onto plate or table — normal
- **Fighting for the bill:** Host pays, guests fight to pay = respect
- **Tipping:** Not expected, not necessary

---

## Getting Around

### Subway Tips

- **Hours:** ~5:30 AM - 11:00 PM
- **Peak:** 7:30-9:00 AM, 5:30-7:00 PM — avoid if possible
- **Buy:** Yikatong card (¥20 deposit) or use WeChat/Alipay to scan
- **Security:** Every station has bag X-ray, add 5 minutes
- **English:** Announcements and signage in English
- **Connections:** Some interchanges are 10+ minute walks

### DiDi Tips

- **App language:** Can be set to English
- **Payment:** Link WeChat Pay or Alipay
- **Options:** Express (standard), Select (nicer car), Taxi (local taxi)
- **Surge:** During rain, rush hour — up to 1.5x
- **Driver English:** None — have destination in Chinese ready
- **Screenshots:** Save driver plate number before getting in

### Taxi Tips

- **Hailing:** Hard without DiDi, most drivers use app
- **Payment:** Mobile payment preferred, some refuse cash
- **Meter:** Always insist, start at ¥13
- **Receipt:** Can request "fapiao" receipt
- **Night:** After 11 PM, add ¥2-3 surcharge

---

## Day Trips from Beijing

### Great Wall Options (Detailed)

| Section | Distance | Crowds | Transport | Experience |
|---------|----------|--------|-----------|------------|
| **Mutianyu** | 70km | Medium | DiDi ¥300 RT / Bus 916 + shuttle | Best overall |
| **Badaling** | 60km | PACKED | Subway + shuttle | Avoid |
| **Jinshanling** | 130km | Low | Tour or private car | Hiking, photography |
| **Simatai** | 120km | Low | Tour or car | Night tours! |
| **Huanghuacheng** | 80km | Low | DiDi | Lakeside, unique |

**Recommended:** Mutianyu for first-timers, Jinshanling for photographers/hikers

### Tianjin (30 min by train)

**What:** Coastal city, colonial architecture, food scene

| Attraction | Notes |
|------------|-------|
| Five Great Avenues | European colonial architecture |
| Ancient Culture Street | Temples, traditional shops |
| Tianjin Eye | Ferris wheel on bridge |
| Italian Style Town | Historic Italian concession |
| Goubuli Baozi | Famous stuffed buns |

**Getting There:**
- High-speed train: 30-35 min, ¥55-95
- Trains every 10-15 min from Beijing South Station

**Recommended:** Full day trip, or overnight for food exploration

### Chengde (3h by train)

**What:** Imperial summer resort, UNESCO site

| Attraction | Notes |
|------------|-------|
| Mountain Resort | Largest imperial garden in China |
| Eight Outer Temples | Tibetan Buddhist temples |
| Putuo Zongcheng Temple | Mini Potala Palace |

**Getting There:** D-train ~2h, regular train ~3.5h
**Best Season:** Summer (imperial escape from Beijing heat)

### Pingyao (4h by train)

**What:** Best-preserved ancient Chinese city, UNESCO

| Attraction | Notes |
|------------|-------|
| City Walls | Complete Ming-era walls, walkable |
| Ancient Streets | Traditional architecture |
| Banks | China's first banks were here |
| Courtyard Hotels | Stay in traditional compounds |

**Getting There:** High-speed to Pingyao Gucheng, 4h
**Recommended:** 1-2 nights minimum

### Shanhaiguan (3h by train)

**What:** Where Great Wall meets the sea

| Attraction | Notes |
|------------|-------|
| First Pass Under Heaven | Dramatic gate and walls |
| Old Dragon's Head | Wall meets ocean |
| Jiaoshan Great Wall | Less restored section |

**Getting There:** High-speed train ~3h to Shanhaiguan
**Combine with:** Beidaihe beach resort (30 min away)

---

## Shopping Guide

### What to Buy

| Item | Where | Price Range |
|------|-------|-------------|
| Tea | Maliandao Tea City | ¥50-500+/100g |
| Silk | Silk Market, Ruifuxiang | ¥200-2,000+ |
| Pearls | Pearl Market (Hongqiao) | ¥50-500+ |
| Antiques/Crafts | Panjiayuan Market | ¥50-5,000+ |
| Calligraphy supplies | Liulichang Street | ¥20-500+ |
| Peking Opera masks | Wangfujing, Nanluoguxiang | ¥30-300 |
| Electronics | Zhongguancun (tech) | Market rate |

### Bargaining

| Location | Bargain? | Strategy |
|----------|----------|----------|
| Markets (Silk, Pearl) | YES | Start at 20-30% of asking |
| Panjiayuan | YES | Walk away if too high |
| Street vendors | YES | Gentle negotiation |
| Malls | NO | Fixed prices |
| Supermarkets | NO | Fixed prices |
| Tea shops | MAYBE | Depends on relationship |

**Bargaining phrases:**
- 太贵了 (tài guì le) — Too expensive
- 便宜一点 (pián yi yī diǎn) — A little cheaper
- 最低多少？(zuì dī duō shao) — What's the lowest?

---

## Common Scams to Avoid

| Scam | How It Works | Prevention |
|------|--------------|------------|
| **Tea ceremony** | Stranger invites you, ¥500+ bill | Never go with strangers |
| **Art student** | "See my gallery," pressure sales | Decline politely |
| **Black taxi** | Unlicensed, overcharge | Use DiDi only |
| **Fake monks** | Request donation for blessing | Real monks don't solicit |
| **Bait and switch** | Different item than shown | Check before paying |
| **Restaurant switch** | Menu prices change | Photograph menu first |

**General rule:** If a stranger approaches YOU with an offer, it's likely a scam.

---

## Packing Essentials

### Must Have
- [ ] Passport (keep copy separate)
- [ ] VPN app (downloaded and tested)
- [ ] WeChat/Alipay set up
- [ ] N95 masks (for pollution)
- [ ] Power adapter (Type A/C/I - Type A most common)
- [ ] Portable charger (phone dies = no payment)
- [ ] Tissues (public toilets!)
- [ ] Hand sanitizer
- [ ] Hotel address in Chinese characters
- [ ] Offline translator app

### By Season

**Winter (Nov-Feb):**
- Heavy coat
- Layers (indoor heating is strong)
- Hand warmers
- Lip balm (very dry)

**Summer (Jun-Aug):**
- Light breathable clothes
- Umbrella (sudden rain)
- Sunscreen
- Cooling towel

**Spring/Autumn:**
- Layers (temperatures vary)
- Light jacket
- Sunglasses

---

## Final Tips from Expats

1. **VPN is non-negotiable** — Install before arrival
2. **Learn to love WeChat** — Resistance is futile
3. **Carry your passport** — Random police checks happen
4. **Don't drink tap water** — Bottled only
5. **Squat toilets are common** — Tissues and hand sanitizer essential
6. **Prepare for crowds** — Personal space doesn't exist
7. **Be flexible** — Things work differently here, adapt
8. **Smile and point** — When language fails
9. **Take photos of addresses** — Show to taxi/DiDi drivers
10. **Enjoy the chaos** — Beijing is intense but incredible

---

*Last updated: February 2026*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "beijing",
  "displayName": "Beijing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771851165536,
    "commit": "https://github.com/openclaw/skills/commit/4798c62cd1fe46320c1dc5e0c4af2d41dd4f62b3"
  },
  "history": []
}
```

