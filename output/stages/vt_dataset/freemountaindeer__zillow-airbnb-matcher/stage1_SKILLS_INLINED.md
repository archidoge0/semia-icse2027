---
name: zillow-airbnb-matcher
version: 3.1.0
description: Find properties for sale that are already generating Airbnb income. Cross-references Zillow listings with active Airbnb rentals using geo-matching and calculates investment metrics.
author: em8.io
metadata:
  openclaw:
    requires:
      bins: [node]
    install:
      - id: deps
        kind: shell
        command: bash scripts/install.sh
        label: Install dependencies and configure RapidAPI key
    env:
      - name: RAPIDAPI_KEY
        required: true
        description: Free RapidAPI key (rapidapi.com — subscribe to airbnb13 + us-property-market1)
requires:
  - RAPIDAPI_KEY (get free at rapidapi.com — 100+ free requests/month)
commands:
  - trigger: "search airbnb"
    script: scripts/search.js
    description: Search by ZIP code or city
  - trigger: "check properties"
    script: scripts/search.js
    description: Find STR investment properties
  - trigger: "airbnb demo"
    script: scripts/search.js --demo
    description: Run demo with Austin TX sample data (no API needed)
tags:
  - real-estate
  - airbnb
  - investment
  - short-term-rental
  - zillow
---

# Zillow × Airbnb Matcher Skill

This skill finds for-sale properties that **already have an active Airbnb listing** nearby — using GPS-based geo-matching to cross-reference Zillow and Airbnb data.

## How to Use (Chat Commands)

Send any of these messages:

| Message | What Happens |
|---------|-------------|
| `search airbnb 78704` | Search Austin TX zip code |
| `search airbnb Nashville TN` | Search by city |
| `check properties 33139` | Miami Beach STR check |
| `airbnb demo` | Run demo (no API needed) |
| `search airbnb 78704 max 800000` | Filter by max price |
| `search airbnb 78704 min 3 beds` | Filter by bedrooms |

## How It Works

1. **Zillow search** — Finds all for-sale properties in the ZIP code (~2 seconds)
2. **Airbnb search** — Finds all active Airbnb listings in the same area (~3 seconds)
3. **Geo-matching** — Matches properties within 100-200 meters using GPS coordinates
4. **Investment analysis** — Calculates cap rate, cash flow, mortgage, and break-even occupancy

⏱️ **Total runtime: ~5-10 seconds per search** (RapidAPI is fast)

## Important Notes

- **Revenue estimates** are based on nightly rate × 70% occupancy. For precise data, use AirDNA ($100+/mo)
- **Geo-matching** means the Airbnb may be a neighbor's property, not the exact same house — always verify
- **Free tier** gives 100 Airbnb + 600 Zillow searches per month (RapidAPI free plan)
- **Cost per search: $0** on free plan

## Setup

1. Get free RapidAPI key: https://rapidapi.com → Sign up (free, no credit card)
2. Subscribe to these 2 APIs (both free):
   - Airbnb: https://rapidapi.com/3b-data-3b-data-default/api/airbnb13
   - Zillow: https://rapidapi.com/SwongF/api/us-property-market1
3. Add to your .env: `RAPIDAPI_KEY=your_key_here`
4. Test: `airbnb demo` (no API needed)
5. Live test: `search airbnb 78704`

See GUIDE.md for step-by-step setup instructions.

## Investment Metrics

The tool calculates (with 20% down, 7.25% rate, 30yr fixed):
- **Cap Rate** — annual return on full purchase price
- **Cash-on-Cash** — return on your actual cash invested
- **Monthly Cash Flow** — what's left after ALL expenses
- **GRM** — how many years of revenue to pay back purchase price
- **Break-even occupancy** — minimum % booked to not lose money

## Investment Grades

- 🟢 A (Excellent) — Cap ≥6%, CoC ≥10%, occupancy ≥85%
- 🟡 B (Good) — Solid returns, normal market risk
- 🟠 C (Fair) — Works but thin margins
- 🔴 D (Weak) — Avoid unless value-add opportunity

## [Additional Markdown]

### GUIDE.md

# 🏠 Zillow × Airbnb Matcher — Setup Guide

## What This Does

Ask your bot to search any US ZIP code. It instantly finds properties for sale that already have active Airbnb listings nearby — and calculates the investment numbers (cap rate, cash flow, mortgage, etc).

**Cost: $0** (uses RapidAPI free tier — 100 Airbnb + 600 Zillow searches/month)

---

## Setup (5 minutes)

### Step 1: Get Your Free RapidAPI Key

1. Go to **https://rapidapi.com** → Sign up (free, no credit card needed)
2. Subscribe to these 2 APIs (click "Subscribe" → choose **Basic/Free** plan):
   - **Airbnb:** https://rapidapi.com/3b-data-3b-data-default/api/airbnb13
   - **Zillow:** https://rapidapi.com/SwongF/api/us-property-market1
3. Copy your API key (it's the same key for both — find it on any API page, top right under "X-RapidAPI-Key")

### Step 2: Install the Skill

Tell your bot:
```
install zillow-airbnb-matcher
```

Or install manually via CLI:
```bash
clawhub install zillow-airbnb-matcher
cd ~/clawd/skills/zillow-airbnb-matcher
npm install
```

### Step 3: Add Your API Key

Add your RapidAPI key to the skill's `.env` file:

```bash
echo "RAPIDAPI_KEY=your_key_here" > ~/clawd/skills/zillow-airbnb-matcher/.env
```

Or run the install script which does it for you:
```bash
bash ~/clawd/skills/zillow-airbnb-matcher/scripts/install.sh --rapidapi-key YOUR_KEY_HERE
```

Then restart OpenClaw:
```bash
openclaw gateway restart
```

### Step 4: Test It

Send your bot any of these messages:

- `airbnb demo` → Demo mode (no API needed)
- `search airbnb 78704` → Austin TX
- `search airbnb 33139` → Miami Beach
- `search airbnb Nashville TN` → Nashville

---

## What You'll See

Your bot will return a full investment report like this:

```
🏠 Property Match Report — ZIP 78704
📅 Feb 19, 2026

✅ Found 5 matches out of 41 listings
💰 3 positive cash flow | ⭐ 2 Grade A

-------------------------

🟢 #1 EXCELLENT — 1234 S Congress Ave
📍 Austin TX 78704 | Single Family
💰 $650,000 | 3bd/2ba | 1,800 sqft
📅 45 days on market | Built 2005

🌙 Airbnb: $4,200/mo avg | ⭐ 4.8 (92 reviews)
📊 Occupancy: 78% | Superhost | 24 months of history

📈 Cap Rate: 7.2% | CoC: 12.1% | GRM: 12.9x
💵 Cash Flow: +$1,180/mo | Annual: +$14,160/yr
🏦 Mortgage: $3,548/mo | Down: $130,000
🎯 Break-even occupancy: 62% (currently at 78%)

🔗 Zillow: https://www.zillow.com/...
🔗 Airbnb: https://www.airbnb.com/rooms/...
```

### Investment Grades
- 🟢 **A (Excellent)** — Cap ≥6%, Cash-on-Cash ≥10%, high occupancy
- 🟡 **B (Good)** — Solid returns, normal risk
- 🟠 **C (Fair)** — Works but thin margins
- 🔴 **D (Weak)** — Avoid unless value-add play

---

## How the Matching Works

The tool uses **GPS-based geo-matching**, NOT exact address matching:

1. Zillow API returns all for-sale properties in your ZIP with GPS coordinates
2. Airbnb API returns all active listings in the same area with GPS coordinates
3. The tool calculates the distance between every pair using the Haversine formula
4. Properties within 100m get a 92% match confidence, within 200m = 82%
5. Each Airbnb listing only matches with ONE Zillow property (best match wins)

**Important:** A matched Airbnb listing is NOT necessarily the same property that's for sale. It's a nearby property (within ~150 meters) that shows there's active short-term rental demand AND revenue data in that immediate area.

Think of it as: *"There's a property for sale HERE, and someone RIGHT NEXT DOOR is making $X/month on Airbnb."*

---

## Tips

- **Compare ZIP codes**: `78704` vs `78745` — prices and returns vary a lot within the same city
- **Check STR permits**: Always google "[city] short term rental rules" before buying
- **Revenue estimates** assume 70% occupancy — conservative but realistic
- **Geo-matching** finds Airbnbs within ~150m of the for-sale property — it may be a neighbor's, not the exact same house
- **Popular STR markets**: 78704 (Austin), 33139 (Miami Beach), 37203 (Nashville), 92109 (San Diego), 32819 (Orlando)

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "Dependencies not installed" | Run `npm install` in the skill folder |
| "RAPIDAPI_KEY not configured" | Add `RAPIDAPI_KEY=xxx` to the skill's `.env` file |
| "RapidAPI rate limit hit" | Free tier = 100 Airbnb + 600 Zillow/month. Wait for reset or upgrade ($10/mo) |
| "0 matches found" | Normal! Not every ZIP has overlapping for-sale + Airbnb. Try a popular STR market |
| Bot doesn't respond | Restart OpenClaw: `openclaw gateway restart` |

---

## Free Tier Limits

| API | Free Requests/Month | Cost to Upgrade |
|-----|---------------------|-----------------|
| Airbnb (airbnb13) | 100 | $10/mo for 1,000 |
| Zillow (us-property-market1) | 600 | $10/mo for 5,000 |

At 100 searches/month you can check ~3 ZIP codes per day. Plenty for research.

---

*Built by em8.io*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "freemountaindeer",
  "slug": "zillow-airbnb-matcher",
  "displayName": "Zillow × Airbnb Matcher",
  "latest": {
    "version": "3.1.0",
    "publishedAt": 1771508002463,
    "commit": "https://github.com/openclaw/skills/commit/aea765baa605f3e0d75295a15351ecc46ccd8c38"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1771506070669,
      "commit": "https://github.com/openclaw/skills/commit/ee2c7f39b4c7dc2ea90d15c27c808c2cbd0a716e"
    },
    {
      "version": "2.0.1",
      "publishedAt": 1771502182360,
      "commit": "https://github.com/openclaw/skills/commit/ae3c6c8673740df3b8f1395fe61366704ee5aa09"
    }
  ]
}
```

### package.json

```json
{
  "name": "zillow-airbnb-skill",
  "version": "1.0.0",
  "description": "OpenClaw skill: find for-sale properties with active Airbnb income history",
  "main": "scripts/search.js",
  "scripts": {
    "demo": "node scripts/search.js --demo",
    "demo:commercial": "node scripts/search.js --demo --commercial",
    "test": "node scripts/search.js --demo && node scripts/search.js --demo --commercial"
  },
  "dependencies": {
    "axios": "^1.6.0",
    "dotenv": "^16.3.1",
    "fuse.js": "^7.0.0",
    "yargs": "^17.7.2"
  },
  "engines": {
    "node": ">=16.0.0"
  },
  "keywords": [
    "openclawskill",
    "real-estate",
    "airbnb",
    "zillow",
    "investment",
    "short-term-rental"
  ],
  "author": "em8.io",
  "license": "UNLICENSED"
}
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
# Zillow × Airbnb Matcher — OpenClaw Skill Installer
# Run this once to set up the skill on your OpenClaw instance
#
# Usage:
#   bash scripts/install.sh
#   bash scripts/install.sh --rapidapi-key YOUR_KEY_HERE
#
# What it does:
#   1. Checks Node.js is installed (requires v16+)
#   2. Installs npm dependencies
#   3. Sets up your RapidAPI key
#   4. Runs the demo to confirm everything works
# ─────────────────────────────────────────────────────────────────────────────

set -e

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$SKILL_DIR/.env"
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

echo ""
echo -e "${BLUE}=====================================================${NC}"
echo -e "${BLUE}   🏠 Zillow × Airbnb Matcher — Skill Installer      ${NC}"
echo -e "${BLUE}=====================================================${NC}"
echo ""

# ─── Step 1: Check Node.js ────────────────────────────────────────────────────

echo -e "${YELLOW}Step 1: Checking Node.js...${NC}"

if ! command -v node &> /dev/null; then
    echo -e "${RED}❌ Node.js is not installed.${NC}"
    echo "   Install it from: https://nodejs.org (choose 'LTS' version)"
    exit 1
fi

NODE_VERSION=$(node -e "process.stdout.write(process.version.slice(1).split('.')[0])")
if [ "$NODE_VERSION" -lt 16 ]; then
    echo -e "${RED}❌ Node.js v$NODE_VERSION found, but v16+ is required.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Node.js $(node --version) found${NC}"

# ─── Step 2: Install dependencies ────────────────────────────────────────────

echo ""
echo -e "${YELLOW}Step 2: Installing dependencies...${NC}"

cd "$SKILL_DIR"
npm install --silent 2>&1 | tail -5

echo -e "${GREEN}✅ Dependencies installed${NC}"

# ─── Step 3: RapidAPI Key setup ──────────────────────────────────────────────

echo ""
echo -e "${YELLOW}Step 3: RapidAPI key setup...${NC}"

# Parse --rapidapi-key argument
RAPIDAPI_KEY=""
while [[ $# -gt 0 ]]; do
    case $1 in
        --rapidapi-key) RAPIDAPI_KEY="$2"; shift 2 ;;
        *) shift ;;
    esac
done

# Check for existing key
EXISTING_KEY=""
if [ -f "$ENV_FILE" ]; then
    EXISTING_KEY=$(grep "^RAPIDAPI_KEY=" "$ENV_FILE" 2>/dev/null | cut -d'=' -f2 | tr -d '"')
fi

if [ -n "$RAPIDAPI_KEY" ]; then
    if [ -f "$ENV_FILE" ]; then
        if grep -q "^RAPIDAPI_KEY=" "$ENV_FILE"; then
            sed -i "s/^RAPIDAPI_KEY=.*/RAPIDAPI_KEY=$RAPIDAPI_KEY/" "$ENV_FILE"
        else
            echo "RAPIDAPI_KEY=$RAPIDAPI_KEY" >> "$ENV_FILE"
        fi
    else
        echo "RAPIDAPI_KEY=$RAPIDAPI_KEY" > "$ENV_FILE"
    fi
    echo -e "${GREEN}✅ RapidAPI key saved to .env${NC}"
elif [ -n "$EXISTING_KEY" ]; then
    echo -e "${GREEN}✅ RapidAPI key found in existing .env${NC}"
else
    echo -e "${YELLOW}ℹ️  No RapidAPI key provided.${NC}"
    echo ""
    echo "   To get your FREE key (takes 2 minutes):"
    echo "   1. Go to https://rapidapi.com → Sign up (free, no credit card)"
    echo "   2. Subscribe to these 2 APIs (both have free tiers):"
    echo "      - Airbnb: https://rapidapi.com/3b-data-3b-data-default/api/airbnb13"
    echo "      - Zillow: https://rapidapi.com/apimaker/api/zillow-com1"
    echo "   3. Copy your API key from any API page (top right)"
    echo "   4. Run again: bash scripts/install.sh --rapidapi-key YOUR_KEY"
    echo ""
    echo "   Demo mode works without a key!"
fi

# ─── Step 4: Run demo test ────────────────────────────────────────────────────

echo ""
echo -e "${YELLOW}Step 4: Running demo test...${NC}"
echo ""

node "$SKILL_DIR/scripts/search.js" --demo

echo ""
echo -e "${GREEN}=====================================================${NC}"
echo -e "${GREEN}  ✅ Installation complete!${NC}"
echo -e "${GREEN}=====================================================${NC}"
echo ""
echo "Chat commands (send to your bot):"
echo "  \"search airbnb 78704\"          → Live search Austin TX"
echo "  \"check properties 33139\"       → Miami Beach"
echo "  \"search airbnb Nashville TN\"   → Search by city"
echo "  \"airbnb demo\"                  → Demo (no API needed)"
echo ""
echo "CLI commands:"
echo "  node scripts/search.js --demo"
echo "  node scripts/search.js --zip 78704"
echo "  node scripts/search.js --zip 78704 --max-price 800000"
echo ""
```

### scripts/search.js

```javascript
#!/usr/bin/env node
/**
 * Zillow × Airbnb Matcher — Chat Output Script
 * Designed for Alfred (OpenClaw) → Telegram/chat output
 *
 * Usage:
 *   node scripts/search.js --demo
 *   node scripts/search.js --zip 78704
 *   node scripts/search.js --city "Nashville, TN"
 *   node scripts/search.js --demo --commercial
 *   node scripts/search.js --zip 78704 --max-price 800000
 *
 * OUTPUT: Plain text, emoji-friendly, NO box-drawing chars, safe for Telegram
 */

// Load dependencies (run 'npm install' or 'bash scripts/install.sh' first)
const path = require('path');
const fs = require('fs');
const skillDir = path.join(__dirname, '..');

if (!fs.existsSync(path.join(skillDir, 'node_modules', 'dotenv'))) {
  console.error('❌ Dependencies not installed. Run: bash scripts/install.sh');
  process.exit(1);
}

// Load .env ONLY from skill directory
const envPath = path.join(__dirname, '../.env');
if (fs.existsSync(envPath)) {
  require('dotenv').config({ path: envPath });
}

const yargs = require('yargs/yargs');
const { hideBin } = require('yargs/helpers');
const { matchListings } = require('../src/matcher');
const { DEMO_ZILLOW_LISTINGS, DEMO_AIRBNB_LISTINGS, DEMO_COMMERCIAL_ZILLOW } = require('../src/demo-data');

// ─── CLI --------------------------------------------------────────────────────

const argv = yargs(hideBin(process.argv))
  .option('demo', { type: 'boolean', default: false, description: 'Run with Austin TX sample data (no API needed)' })
  .option('zip', { type: 'string', description: 'ZIP code to search' })
  .option('city', { type: 'string', description: 'City to search (e.g. "Nashville, TN")' })
  .option('commercial', { type: 'boolean', default: false, description: 'Show commercial properties too' })
  .option('max-price', { type: 'number', description: 'Max purchase price filter' })
  .option('min-price', { type: 'number', description: 'Min purchase price filter' })
  .option('min-beds', { type: 'number', description: 'Minimum bedrooms' })
  .option('min-score', { type: 'number', default: 0.75, description: 'Match confidence (0-1)' })
  .argv;

// ─── Main --------------------------------------------------───────────────────

async function main() {
  const isDemo = argv.demo;
  const location = argv.zip || argv.city;

  // No args — check if setup is needed, then show help
  if (!isDemo && !location) {
    if (!process.env.RAPIDAPI_KEY) {
      printSetupGuide();
      process.exit(0);
    }
    printHelp();
    process.exit(0);
  }

  // Live search without API key — show setup guide
  if (!isDemo && !process.env.RAPIDAPI_KEY) {
    printSetupGuide();
    process.exit(1);
  }

  let zillowListings, airbnbListings;

  if (isDemo) {
    zillowListings = applyFilters(DEMO_ZILLOW_LISTINGS, argv);
    airbnbListings = DEMO_AIRBNB_LISTINGS;

  } else {
    // Live mode — requires API keys
    const { fetchZillowListings } = require('../src/zillow');
    const { fetchAirbnbListings } = require('../src/airbnb');

    try {
      process.stderr.write('Fetching Zillow listings...\n');
      zillowListings = await fetchZillowListings(location, {
        minPrice: argv['min-price'],
        maxPrice: argv['max-price'],
        beds: argv['min-beds']
      });
      zillowListings = applyFilters(zillowListings, argv);
      process.stderr.write(`Found ${zillowListings.length} Zillow listings\n`);
    } catch (err) {
      console.log(`❌ Could not fetch Zillow data: ${err.message}`);
      console.log('');
      console.log('💡 Try running with --demo to test the tool first:');
      console.log('   node scripts/search.js --demo');
      process.exit(1);
    }

    try {
      process.stderr.write('Fetching Airbnb listings...\n');
      airbnbListings = await fetchAirbnbListings(location);
      process.stderr.write(`Found ${airbnbListings.length} Airbnb listings\n`);
    } catch (err) {
      console.log(`❌ Could not fetch Airbnb data: ${err.message}`);
      console.log('');
      console.log('💡 Try running with --demo to test the tool first:');
      console.log('   node scripts/search.js --demo');
      process.exit(1);
    }
  }

  // Run matching
  const results = matchListings(zillowListings, airbnbListings, {
    minScore: argv['min-score']
  });

  // Print chat-friendly report
  const locationLabel = isDemo
    ? 'Austin TX 78704 (demo)'
    : (argv.zip ? `ZIP ${argv.zip}` : argv.city);

  printChatReport(results, locationLabel, isDemo);

  // Commercial add-on
  if (argv.commercial && isDemo) {
    printCommercialReport();
  }
}

// ─── Chat Report (Telegram-friendly) -------------------------────────────────

function printChatReport(results, location, isDemo) {
  const { matches, unmatchedZillow, summary } = results;
  const now = new Date();
  const dateStr = now.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });

  // Header
  console.log(`🏠 Property Match Report — ${location}`);
  if (isDemo) {
    console.log(`⚠️ DEMO MODE — showing Austin TX sample data`);
  }
  console.log(`📅 ${dateStr}`);
  console.log('');

  // Summary line
  const positiveCount = matches.filter(m => m.metrics.isPositiveCashFlow).length;
  const gradeACount = matches.filter(m => m.metrics.investmentGrade.grade === 'A').length;

  if (matches.length === 0) {
    console.log(`❌ No matches found out of ${summary.total_zillow} listings`);
    console.log('');
    console.log('Try a different ZIP or city with more STR activity.');
    console.log('Popular STR markets: 78704 (Austin), 33139 (Miami Beach), 37203 (Nashville)');
    return;
  }

  console.log(`✅ Found ${matches.length} match${matches.length !== 1 ? 'es' : ''} out of ${summary.total_zillow} listings`);
  console.log(`💰 ${positiveCount} positive cash flow | ⭐ ${gradeACount} Grade A`);
  console.log('');
  console.log('-------------------------');
  console.log('');

  // Sort by grade then CoC
  const sorted = [...matches].sort((a, b) => {
    const gradeOrder = { A: 0, B: 1, C: 2, D: 3 };
    const ga = gradeOrder[a.metrics.investmentGrade.grade] || 3;
    const gb = gradeOrder[b.metrics.investmentGrade.grade] || 3;
    if (ga !== gb) return ga - gb;
    return parseFloat(b.metrics.cashOnCash) - parseFloat(a.metrics.cashOnCash);
  });

  // Property cards
  sorted.forEach((match, idx) => {
    printPropertyCard(match, idx + 1);
  });

  // Summary footer
  printSummaryFooter(sorted, summary, unmatchedZillow.length);
}

function printPropertyCard(match, num) {
  const { zillow, airbnb, matchScore, metrics } = match;
  const grade = metrics.investmentGrade;

  // Grade label
  const gradeEmoji = grade.grade === 'A' ? '🟢' :
                     grade.grade === 'B' ? '🟡' :
                     grade.grade === 'C' ? '🟠' : '🔴';

  const gradeLabel = grade.grade === 'A' ? 'EXCELLENT' :
                     grade.grade === 'B' ? 'GOOD' :
                     grade.grade === 'C' ? 'FAIR' : 'WEAK';

  // Address cleanup
  const address = zillow.address;
  const cityState = `${zillow.city} ${zillow.state}`;

  // Handle incomplete metrics
  const hasMetrics = metrics && !metrics._incomplete && !isNaN(metrics.monthlyCashFlow);
  
  // Cash flow display
  const cfSign = hasMetrics && metrics.monthlyCashFlow >= 0 ? '+' : '-';
  const annualSign = hasMetrics && metrics.annualCashFlow >= 0 ? '+' : '-';
  const cfLabel = hasMetrics ? `${cfSign}$${Math.abs(metrics.monthlyCashFlow).toLocaleString()}/mo` : 'N/A';

  // Occupancy
  const occupancy = airbnb.occupancy_rate ? (airbnb.occupancy_rate * 100).toFixed(0) : '~70 (est)';

  console.log(`${gradeEmoji} #${num} ${gradeLabel} — ${address}`);
  console.log(`📍 ${cityState} ${zillow.zip} | ${zillow.propertyType}`);
  const priceDisplay = typeof zillow.price === 'number' ? `$${zillow.price.toLocaleString()}` : (zillow.price || 'N/A');
  console.log(`💰 ${priceDisplay} | ${zillow.beds || '?'}bd/${zillow.baths || '?'}ba | ${zillow.sqft?.toLocaleString() || '?'} sqft`);
  console.log(`📅 ${zillow.daysOnMarket} days on market | Built ${zillow.yearBuilt || 'N/A'}`);
  console.log('');
  const ratingDisplay = airbnb.avg_rating ? `⭐ ${airbnb.avg_rating}` : '⭐ N/A';
  console.log(`🌙 Airbnb: $${(airbnb.monthly_revenue_avg || 0).toLocaleString()}/mo avg | ${ratingDisplay} (${airbnb.total_reviews || 0} reviews)`);
  console.log(`📊 Occupancy: ${occupancy}% | ${airbnb.host_status || 'Regular'} | ${airbnb.active_months || '?'} months of history`);
  console.log(`📆 Peak season: ${airbnb.peak_season || 'Year-round'}`);
  console.log('');
  if (hasMetrics) {
    console.log(`📈 Cap Rate: ${metrics.capRate}% | CoC: ${metrics.cashOnCash}% | GRM: ${metrics.grm}x`);
    console.log(`💵 Cash Flow: ${cfLabel} | Annual: ${annualSign}$${Math.abs(metrics.annualCashFlow).toLocaleString()}/yr`);
    console.log(`🏦 Mortgage: $${metrics.monthlyMortgage.toLocaleString()}/mo | Down: $${metrics.downPayment.toLocaleString()}`);
    console.log(`🎯 Break-even occupancy: ${metrics.breakEvenOccupancy} (currently at ${occupancy}%)`);
  } else if (airbnb.nightly_rate) {
    console.log(`💵 Est. nightly rate: $${airbnb.nightly_rate}/night | ~$${airbnb.monthly_revenue_avg?.toLocaleString() || '?'}/mo (at 70% occ)`);
  } else {
    console.log(`💵 Revenue data unavailable — check Airbnb listing for pricing`);
  }

  // Low/high monthly range if available
  if (airbnb.lowest_month_revenue && airbnb.highest_month_revenue) {
    console.log(`📉 Revenue range: $${airbnb.lowest_month_revenue.toLocaleString()} (slow) → $${airbnb.highest_month_revenue.toLocaleString()} (peak)`);
  }

  // Links
  if (zillow.listingUrl && !zillow.listingUrl.includes('undefined')) {
    console.log(`🔗 Zillow: ${zillow.listingUrl}`);
  }
  if (airbnb.airbnbUrl && !airbnb.airbnbUrl.includes('undefined')) {
    console.log(`🔗 Airbnb: ${airbnb.airbnbUrl}`);
  }

  console.log('');
  console.log('-------------------------');
  console.log('');
}

function printSummaryFooter(sorted, summary, unmatchedCount) {
  const positiveCount = sorted.filter(m => m.metrics.isPositiveCashFlow).length;
  const gradeACount = sorted.filter(m => m.metrics.investmentGrade.grade === 'A').length;

  console.log(`📋 Summary: ${positiveCount} positive cash flow, ${gradeACount} Grade A`);

  if (unmatchedCount > 0) {
    console.log(`ℹ️ ${unmatchedCount} listing${unmatchedCount !== 1 ? 's' : ''} on Zillow with no active Airbnb match`);
  }

  // Pick best bet by: highest CoC among positive cash flow, or highest CoC overall
  const positiveCF = sorted.filter(m => m.metrics.isPositiveCashFlow);
  const best = (positiveCF.length > 0 ? positiveCF : sorted)
    .sort((a, b) => parseFloat(b.metrics.cashOnCash) - parseFloat(a.metrics.cashOnCash))[0];

  if (best) {
    const shortAddr = best.zillow.address.replace(/,.*/, ''); // trim after comma
    const annualRev = best.metrics?.annualRevenue || best.airbnb.annual_revenue_est || 0;
    const annualRevK = (annualRev / 1000).toFixed(0);
    const occ = best.airbnb.occupancy_rate ? `${(best.airbnb.occupancy_rate * 100).toFixed(0)}%` : '~70% (est)';
    const coc = best.metrics?.cashOnCash && !isNaN(best.metrics.cashOnCash) ? `${best.metrics.cashOnCash}%` : 'N/A';
    console.log('');
    console.log(`🏆 Best bet: ${shortAddr} — $${annualRevK}K/yr revenue`);
    console.log(`   ${best.airbnb.total_reviews || '?'} reviews | ${occ} occupancy | ${coc} CoC`);
  }

  console.log('');
  console.log('📌 Next steps:');
  console.log('   1. Check STR permits in this ZIP (google "short term rental rules [city]")');
  console.log('   2. Verify Airbnb revenue with host directly (message through listing)');
  console.log('   3. Run sensitivity: what if occupancy drops to 65%?');
  console.log('   4. Check HOA rules — many condos ban short-term rentals');
}

// ─── Commercial Report --------------------------------------------------──────

function printCommercialReport() {
  console.log('');
  console.log('🏢 Commercial Properties (Crexi / LoopNet)');
  console.log('⚠️ DEMO MODE — Sample commercial listings');
  console.log('');
  console.log('-------------------------');
  console.log('');

  DEMO_COMMERCIAL_ZILLOW.forEach((prop, idx) => {
    console.log(`🏢 #${idx + 1} — ${prop.address}`);
    console.log(`📍 ${prop.city}, ${prop.state} ${prop.zip}`);
    console.log(`🏗️ ${prop.propertyType} | ${prop.sqft?.toLocaleString()} sqft | Built ${prop.yearBuilt}`);
    console.log(`💰 $${prop.price.toLocaleString()}`);
    if (prop.capRate) console.log(`📈 Cap Rate: ${prop.capRate}% (seller-stated)`);
    if (prop.units) console.log(`🏠 ${prop.units} potential STR units`);
    console.log(`🗂️ Zoning: ${prop.zoning} | Source: ${prop.source}`);
    console.log(`📅 ${prop.daysOnMarket} days on market`);
    console.log(`🔗 ${prop.listingUrl}`);
    console.log('');
    console.log('-------------------------');
    console.log('');
  });

  console.log('💡 Commercial STR Tips:');
  console.log('   Multi-family (5+ units): Check unit-level Airbnb activity');
  console.log('   Mixed-use: Great for STR arbitrage (rent unit, sublet as Airbnb)');
  console.log('   Best data source: AirDNA market reports for your target city');
  console.log('   Commercial data: CoStar, Crexi, LoopNet for commercial property intel');
}

// ─── Help --------------------------------------------------───────────────────

function printSetupGuide() {
  console.log('🏠 Zillow × Airbnb Matcher — Setup Required');
  console.log('');
  console.log('You need a free RapidAPI key to search live data.');
  console.log('Takes 2 minutes, no credit card needed:');
  console.log('');
  console.log('1️⃣ Go to https://rapidapi.com and sign up (free)');
  console.log('2️⃣ Subscribe to these 2 free APIs:');
  console.log('   • Airbnb: https://rapidapi.com/3b-data-3b-data-default/api/airbnb13');
  console.log('   • Zillow: https://rapidapi.com/apimaker/api/zillow-com1');
  console.log('3️⃣ Copy your API key (find it on any API page, top right)');
  console.log('4️⃣ Add it to your .env file:');
  console.log(`   echo "RAPIDAPI_KEY=your_key_here" >> ${path.join(__dirname, '../.env')}`);
  console.log('');
  console.log('💡 While you set that up, try the demo:');
  console.log('   "airbnb demo"');
  console.log('');
  console.log('💰 Pricing:');
  console.log('   FREE: 100 Airbnb + 600 Zillow searches/month (~3 searches/day)');
  console.log('   Basic ($10/mo each): 1,000 Airbnb + 5,000 Zillow searches');
  console.log('   Each search uses 1 Airbnb + 1 Zillow request = 2 total');
}

function printHelp() {
  console.log('🏠 Zillow x Airbnb Property Matcher');
  console.log('');
  console.log('Usage:');
  console.log('  node scripts/search.js --demo                    Demo with Austin TX data');
  console.log('  node scripts/search.js --zip 78704               Live search by ZIP');
  console.log('  node scripts/search.js --city "Nashville, TN"    Live search by city');
  console.log('  node scripts/search.js --demo --commercial       Include commercial');
  console.log('');
  console.log('Filters:');
  console.log('  --max-price 800000   Max purchase price');
  console.log('  --min-price 300000   Min purchase price');
  console.log('  --min-beds 2         Minimum bedrooms');
  console.log('');
  console.log('Live mode requires RAPIDAPI_KEY in .env');
  console.log('Get a free key at: https://rapidapi.com');
  console.log('');
  console.log('See GUIDE.md for full setup instructions.');
}

// ─── Helpers --------------------------------------------------────────────────

function applyFilters(listings, argv) {
  return listings.filter(l => {
    if (argv['min-price'] && l.price < argv['min-price']) return false;
    if (argv['max-price'] && l.price > argv['max-price']) return false;
    if (argv['min-beds'] && l.beds < argv['min-beds']) return false;
    return true;
  });
}

// ─── Run --------------------------------------------------────────────────────

main().catch(err => {
  console.log(`❌ Error: ${err.message}`);
  process.exit(1);
});
```

### src/airbnb.js

```javascript
/**
 * Airbnb listing data fetcher
 * Uses RapidAPI airbnb13 API (free: 100 requests/month)
 * https://rapidapi.com/3b-data-3b-data-default/api/airbnb13
 */

const axios = require('axios');

const RAPIDAPI_KEY = process.env.RAPIDAPI_KEY;

/**
 * Fetch Airbnb listings for a location
 * @param {string} location - ZIP code or city
 * @param {object} options
 * @returns {Array} Airbnb listing objects
 */
async function fetchAirbnbListings(location, options = {}) {
  const { maxResults = 50 } = options;

  if (!RAPIDAPI_KEY) {
    throw new Error(
      'RAPIDAPI_KEY not configured.\n\n' +
      'Get a free key (no credit card):\n' +
      '  1. Sign up: https://rapidapi.com\n' +
      '  2. Subscribe: https://rapidapi.com/3b-data-3b-data-default/api/airbnb13\n' +
      '  3. Add to .env: RAPIDAPI_KEY=your_key_here\n\n' +
      'Run with --demo to see the tool without API keys'
    );
  }

  const { checkIn, checkOut } = options;

  // Default dates (next available weekend)
  const today = new Date();
  const nextFriday = new Date(today);
  nextFriday.setDate(today.getDate() + (5 - today.getDay() + 7) % 7 + 7);
  const nextSunday = new Date(nextFriday);
  nextSunday.setDate(nextFriday.getDate() + 2);

  const checkinDate = checkIn || nextFriday.toISOString().split('T')[0];
  const checkoutDate = checkOut || nextSunday.toISOString().split('T')[0];

  process.stderr.write(`  📡 Fetching Airbnb listings for ${location} via RapidAPI...\n`);

  try {
    const response = await axios.get('https://airbnb13.p.rapidapi.com/search-location', {
      params: {
        location,
        checkin: checkinDate,
        checkout: checkoutDate,
        adults: 2,
        currency: 'USD',
        page: 1
      },
      headers: {
        'X-RapidAPI-Key': RAPIDAPI_KEY,
        'X-RapidAPI-Host': 'airbnb13.p.rapidapi.com'
      },
      timeout: 20000
    });

    const results = response.data?.results || [];
    process.stderr.write(`  ✅ Found ${results.length} Airbnb listings via RapidAPI\n`);

    return results.slice(0, maxResults).map(normalizeListing);

  } catch (err) {
    if (err.response?.status === 403 || err.response?.status === 429) {
      throw new Error('RapidAPI rate limit hit or subscription needed.\n' +
        'Free tier = 100 requests/month.\n' +
        'Subscribe at: https://rapidapi.com/3b-data-3b-data-default/api/airbnb13');
    }
    if (err.response?.status === 401) {
      throw new Error('Invalid RapidAPI key. Check RAPIDAPI_KEY in .env');
    }
    throw new Error(`Airbnb fetch failed: ${err.message}`);
  }
}

/**
 * Normalize a RapidAPI airbnb13 listing to standard format
 */
function normalizeListing(item) {
  const nightlyRate = item.price?.rate || item.price?.total;
  const estimatedOccupancy = 0.70;
  const monthlyRevenue = nightlyRate ? Math.round(nightlyRate * 30 * estimatedOccupancy) : null;

  return {
    id: `rapidapi-${item.id}`,
    address: item.name || item.title,
    city: item.city || '',
    state: '',
    zip: '',
    title: item.name || item.title,
    beds: item.bedrooms || item.beds,
    baths: item.bathrooms,
    maxGuests: item.persons || item.guests,
    nightly_rate: nightlyRate,
    monthly_revenue_avg: monthlyRevenue,
    annual_revenue_est: monthlyRevenue ? monthlyRevenue * 12 : null,
    occupancy_rate: estimatedOccupancy,
    total_reviews: item.reviewsCount || item.numberOfReviews,
    avg_rating: item.rating,
    host_status: item.isSuperhost ? 'Superhost' : 'Regular',
    airbnbUrl: item.url || item.deeplink || `https://airbnb.com/rooms/${item.id}`,
    lat: item.lat || item.coordinate?.latitude,
    lng: item.lng || item.coordinate?.longitude,
    roomType: item.type || item.roomType,
    _note: monthlyRevenue ? 'Revenue estimated at 70% occupancy from nightly rate' : 'Nightly rate unavailable'
  };
}

module.exports = { fetchAirbnbListings };
```

### src/demo-data.js

```javascript
/**
 * Demo data — Austin TX 78704 (SoCo district)
 * Realistic Austin TX market data (78704 = South Congress / SoCo - hot STR market)
 * These numbers reflect actual Austin STR market conditions as of 2025
 */

const DEMO_ZILLOW_LISTINGS = [
  {
    zpid: "88291847",
    address: "1847 South Congress Ave Unit 3",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 485000,
    beds: 2,
    baths: 2,
    sqft: 1150,
    yearBuilt: 2018,
    propertyType: "Condo",
    daysOnMarket: 12,
    zestimate: 491000,
    listingUrl: "https://zillow.com/homes/88291847_zpid",
    lat: 30.2411,
    lng: -97.7492,
    pricePerSqft: 422
  },
  {
    zpid: "88305512",
    address: "2203 Barton Springs Road",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 725000,
    beds: 3,
    baths: 2,
    sqft: 1680,
    yearBuilt: 1962,
    propertyType: "Single Family",
    daysOnMarket: 7,
    zestimate: 738000,
    listingUrl: "https://zillow.com/homes/88305512_zpid",
    lat: 30.2619,
    lng: -97.7701,
    pricePerSqft: 431
  },
  {
    zpid: "88317209",
    address: "912 West Annie Street",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 599000,
    beds: 2,
    baths: 1,
    sqft: 980,
    yearBuilt: 1948,
    propertyType: "Single Family",
    daysOnMarket: 21,
    zestimate: 610000,
    listingUrl: "https://zillow.com/homes/88317209_zpid",
    lat: 30.2498,
    lng: -97.7581,
    pricePerSqft: 611
  },
  {
    zpid: "88329841",
    address: "3401 South Lamar Blvd Apt 108",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 375000,
    beds: 1,
    baths: 1,
    sqft: 720,
    yearBuilt: 2021,
    propertyType: "Condo",
    daysOnMarket: 34,
    zestimate: 368000,
    listingUrl: "https://zillow.com/homes/88329841_zpid",
    lat: 30.2362,
    lng: -97.7823,
    pricePerSqft: 521
  },
  {
    zpid: "88341003",
    address: "704 East Monroe Street",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 850000,
    beds: 4,
    baths: 3,
    sqft: 2200,
    yearBuilt: 1935,
    propertyType: "Single Family",
    daysOnMarket: 5,
    zestimate: 862000,
    listingUrl: "https://zillow.com/homes/88341003_zpid",
    lat: 30.2511,
    lng: -97.7452,
    pricePerSqft: 386
  },
  {
    zpid: "88352714",
    address: "1501 Kinney Avenue",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 1150000,
    beds: 4,
    baths: 3.5,
    sqft: 2750,
    yearBuilt: 2019,
    propertyType: "Single Family",
    daysOnMarket: 18,
    zestimate: 1165000,
    listingUrl: "https://zillow.com/homes/88352714_zpid",
    lat: 30.2561,
    lng: -97.7612,
    pricePerSqft: 418
  },
  {
    zpid: "88364228",
    address: "2089 Govalle Avenue",
    city: "Austin",
    state: "TX",
    zip: "78702",
    price: 410000,
    beds: 2,
    baths: 1,
    sqft: 890,
    yearBuilt: 1955,
    propertyType: "Single Family",
    daysOnMarket: 44,
    zestimate: 405000,
    listingUrl: "https://zillow.com/homes/88364228_zpid",
    lat: 30.2612,
    lng: -97.7101,
    pricePerSqft: 461
  }
];

const DEMO_AIRBNB_LISTINGS = [
  {
    id: "airbnb-912291847",
    address: "1847 S Congress Ave, Unit 3",  // matches Zillow #1 (S vs South)
    city: "Austin",
    state: "TX",
    zip: "78704",
    title: "Stylish SoCo Condo - Walk to Everything",
    beds: 2,
    baths: 2,
    maxGuests: 4,
    nightly_rate: 189,
    monthly_revenue_avg: 4820,
    annual_revenue_est: 57840,
    occupancy_rate: 0.84,
    total_reviews: 147,
    avg_rating: 4.91,
    host_status: "Superhost",
    active_months: 18,
    airbnbUrl: "https://airbnb.com/rooms/912291847",
    lat: 30.2411,
    lng: -97.7492,
    peak_season: "Mar-May, Sep-Nov",
    lowest_month_revenue: 3200,
    highest_month_revenue: 6800
  },
  {
    id: "airbnb-783051122",
    address: "2203 Barton Springs Rd",  // matches Zillow #2 (Road vs Rd)
    city: "Austin",
    state: "TX",
    zip: "78704",
    title: "Zilker Gem - 3BR Near Barton Springs Pool",
    beds: 3,
    baths: 2,
    maxGuests: 6,
    nightly_rate: 295,
    monthly_revenue_avg: 7210,
    annual_revenue_est: 86520,
    occupancy_rate: 0.81,
    total_reviews: 89,
    avg_rating: 4.87,
    host_status: "Superhost",
    active_months: 11,
    airbnbUrl: "https://airbnb.com/rooms/783051122",
    lat: 30.2619,
    lng: -97.7701,
    peak_season: "Mar-May, Oct-Nov",
    lowest_month_revenue: 4800,
    highest_month_revenue: 9500
  },
  {
    id: "airbnb-901172091",
    address: "912 W Annie St",  // matches Zillow #3 (W vs West)
    city: "Austin",
    state: "TX",
    zip: "78704",
    title: "Bungalow Dream in the Heart of Travis Heights",
    beds: 2,
    baths: 1,
    maxGuests: 4,
    nightly_rate: 225,
    monthly_revenue_avg: 5940,
    annual_revenue_est: 71280,
    occupancy_rate: 0.88,
    total_reviews: 231,
    avg_rating: 4.95,
    host_status: "Superhost",
    active_months: 24,
    airbnbUrl: "https://airbnb.com/rooms/901172091",
    lat: 30.2498,
    lng: -97.7581,
    peak_season: "SXSW (Mar), ACL (Oct)",
    lowest_month_revenue: 3900,
    highest_month_revenue: 8200
  },
  {
    id: "airbnb-822984411",
    address: "3401 S Lamar Blvd #108",  // matches Zillow #4
    city: "Austin",
    state: "TX",
    zip: "78704",
    title: "Modern 1BR on South Lamar - Perfect Location",
    beds: 1,
    baths: 1,
    maxGuests: 2,
    nightly_rate: 155,
    monthly_revenue_avg: 3890,
    annual_revenue_est: 46680,
    occupancy_rate: 0.83,
    total_reviews: 64,
    avg_rating: 4.82,
    host_status: "Regular",
    active_months: 8,
    airbnbUrl: "https://airbnb.com/rooms/822984411",
    lat: 30.2362,
    lng: -97.7823,
    peak_season: "Mar, Oct",
    lowest_month_revenue: 2800,
    highest_month_revenue: 5100
  },
  {
    id: "airbnb-981112293",
    address: "704 E Monroe St",  // matches Zillow #5 (E vs East)
    city: "Austin",
    state: "TX",
    zip: "78704",
    title: "Historic 4BR Craftsman - Entire House, Prime SoCo",
    beds: 4,
    baths: 3,
    maxGuests: 8,
    nightly_rate: 420,
    monthly_revenue_avg: 10850,
    annual_revenue_est: 130200,
    occupancy_rate: 0.86,
    total_reviews: 178,
    avg_rating: 4.93,
    host_status: "Superhost",
    active_months: 20,
    airbnbUrl: "https://airbnb.com/rooms/981112293",
    lat: 30.2511,
    lng: -97.7452,
    peak_season: "SXSW, F1, ACL",
    lowest_month_revenue: 7200,
    highest_month_revenue: 14500
  },
  // Airbnb listing with NO Zillow match (already rented, not for sale)
  {
    id: "airbnb-741938822",
    address: "623 Bouldin Avenue",
    city: "Austin",
    state: "TX",
    zip: "78704",
    title: "Bouldin Creek Cottage - Superhost",
    beds: 2,
    baths: 1,
    maxGuests: 4,
    nightly_rate: 199,
    monthly_revenue_avg: 5100,
    annual_revenue_est: 61200,
    occupancy_rate: 0.85,
    total_reviews: 312,
    avg_rating: 4.97,
    host_status: "Superhost",
    active_months: 36,
    airbnbUrl: "https://airbnb.com/rooms/741938822",
    lat: 30.2488,
    lng: -97.7560
  }
];

const DEMO_COMMERCIAL_ZILLOW = [
  {
    zpid: "C-44812001",
    address: "2800 East 12th Street",
    city: "Austin",
    state: "TX",
    zip: "78702",
    price: 2800000,
    sqft: 8500,
    propertyType: "Mixed Use",
    capRate: null,
    daysOnMarket: 28,
    source: "Crexi",
    listingUrl: "https://crexi.com/properties/44812001",
    zoning: "CS-MU",
    units: 6,
    yearBuilt: 1978
  },
  {
    zpid: "C-44819882",
    address: "1406 South Congress Ave",
    city: "Austin",
    state: "TX",
    zip: "78704",
    price: 4200000,
    sqft: 11200,
    propertyType: "Retail/Office",
    capRate: 5.8,
    daysOnMarket: 15,
    source: "LoopNet",
    listingUrl: "https://loopnet.com/listing/44819882",
    zoning: "CS",
    units: null,
    yearBuilt: 2001
  }
];

module.exports = {
  DEMO_ZILLOW_LISTINGS,
  DEMO_AIRBNB_LISTINGS,
  DEMO_COMMERCIAL_ZILLOW
};
```

### src/matcher.js

```javascript
/**
 * Address matching engine
 * Handles the messy reality that "123 South Main St" and "123 S Main Street" are the same property
 */

const Fuse = require('fuse.js');

// Abbreviation maps for address normalization
const DIRECTION_MAP = {
  'north': 'n', 'south': 's', 'east': 'e', 'west': 'w',
  'northeast': 'ne', 'northwest': 'nw', 'southeast': 'se', 'southwest': 'sw'
};

const STREET_TYPE_MAP = {
  'avenue': 'ave', 'boulevard': 'blvd', 'circle': 'cir', 'court': 'ct',
  'drive': 'dr', 'highway': 'hwy', 'lane': 'ln', 'place': 'pl',
  'road': 'rd', 'square': 'sq', 'street': 'st', 'terrace': 'ter',
  'trail': 'trl', 'way': 'wy', 'expressway': 'expy', 'freeway': 'fwy',
  'parkway': 'pkwy', 'pike': 'pk'
};

// Unit/apt prefix normalization
const UNIT_PREFIXES = ['apt', 'apartment', 'unit', 'suite', 'ste', '#', 'no', 'num', 'number'];

/**
 * Normalize an address to a canonical form for comparison
 * e.g., "1847 South Congress Avenue, Unit 3" => "1847 s congress ave 3"
 */
function normalizeAddress(address) {
  if (!address) return '';

  let addr = address.toLowerCase().trim();

  // Remove commas, periods
  addr = addr.replace(/[.,]/g, ' ');

  // Normalize unit/apt designators
  UNIT_PREFIXES.forEach(prefix => {
    const regex = new RegExp(`\\b${prefix}\\s*`, 'g');
    addr = addr.replace(regex, '# ');
  });
  // Collapse multiple # markers
  addr = addr.replace(/#+\s*/g, '# ');

  // Expand or contract directional prefixes/suffixes
  const words = addr.split(/\s+/);
  const normalized = words.map(word => {
    const w = word.replace(/[^a-z0-9#]/g, '');
    return DIRECTION_MAP[w] || STREET_TYPE_MAP[w] || w;
  });

  addr = normalized.join(' ').trim();

  // Remove double spaces
  addr = addr.replace(/\s+/g, ' ');

  return addr;
}

/**
 * Extract the house number from an address
 */
function extractHouseNumber(address) {
  const match = address.match(/^(\d+)/);
  return match ? match[1] : null;
}

/**
 * Calculate address similarity score (0-1)
 * Weights house number match heavily (must match),
 * then fuzzy matches the rest
 */
function addressSimilarity(addr1, addr2) {
  const n1 = normalizeAddress(addr1);
  const n2 = normalizeAddress(addr2);

  if (n1 === n2) return 1.0;

  const num1 = extractHouseNumber(n1);
  const num2 = extractHouseNumber(n2);

  // House numbers MUST match for a valid address match
  if (num1 && num2 && num1 !== num2) return 0;
  if (!num1 || !num2) return 0;

  // Get the non-numeric parts for fuzzy matching
  const street1 = n1.replace(/^\d+\s*/, '').replace(/^#\s*\S+\s*/, '');
  const street2 = n2.replace(/^\d+\s*/, '').replace(/^#\s*\S+\s*/, '');

  // Levenshtein-based similarity
  const longer = street1.length > street2.length ? street1 : street2;
  const shorter = street1.length > street2.length ? street2 : street1;

  if (longer.length === 0) return 1.0;

  const editDist = levenshtein(longer, shorter);
  const similarity = (longer.length - editDist) / longer.length;

  return similarity;
}

/**
 * Haversine distance between two lat/lng points in meters
 */
function haversineDistance(lat1, lng1, lat2, lng2) {
  const R = 6371000; // Earth radius in meters
  const toRad = d => d * Math.PI / 180;
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a = Math.sin(dLat/2)**2 + Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLng/2)**2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
}

function levenshtein(s, t) {
  const m = s.length, n = t.length;
  const dp = Array.from({ length: m + 1 }, (_, i) =>
    Array.from({ length: n + 1 }, (_, j) => (i === 0 ? j : j === 0 ? i : 0))
  );
  for (let i = 1; i <= m; i++) {
    for (let j = 1; j <= n; j++) {
      dp[i][j] = s[i - 1] === t[j - 1]
        ? dp[i - 1][j - 1]
        : 1 + Math.min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]);
    }
  }
  return dp[m][n];
}

/**
 * Main matching function
 * Cross-references Zillow listings against Airbnb listings
 * Returns matched pairs with scores and investment metrics
 */
function matchListings(zillowListings, airbnbListings, options = {}) {
  const { minScore = 0.75, verbose = false } = options;

  const matches = [];
  const unmatchedZillow = [];
  const unmatchedAirbnb = [...airbnbListings]; // start with all, remove as matched

  // Build all candidate pairs with scores first
  const candidates = [];
  for (const zillow of zillowListings) {
    for (const airbnb of airbnbListings) {
      let score = addressSimilarity(zillow.address, airbnb.address);

      if (score < minScore && zillow.lat && zillow.lng && airbnb.lat && airbnb.lng) {
        const distMeters = haversineDistance(zillow.lat, zillow.lng, airbnb.lat, airbnb.lng);
        if (distMeters < 100) score = Math.max(score, 0.92);
        else if (distMeters < 200) score = Math.max(score, 0.82);
        else if (distMeters < 500) score = Math.max(score, 0.65);
      }

      if (verbose) {
        console.log(`  Comparing: "${zillow.address}" vs "${airbnb.address}" => ${(score * 100).toFixed(0)}%`);
      }

      if (score >= minScore) {
        candidates.push({ zillow, airbnb, score });
      }
    }
  }

  // Sort by score descending — best matches first
  candidates.sort((a, b) => b.score - a.score);

  // Greedy 1:1 matching — each Airbnb and each Zillow used only ONCE
  const usedZillow = new Set();
  const usedAirbnb = new Set();

  for (const { zillow, airbnb, score } of candidates) {
    const zKey = zillow.address || zillow.listingUrl;
    const aKey = airbnb.airbnbUrl || airbnb.address || airbnb.id;

    if (usedZillow.has(zKey) || usedAirbnb.has(aKey)) continue;

    usedZillow.add(zKey);
    usedAirbnb.add(aKey);

    const metrics = calculateInvestmentMetrics(zillow, airbnb);
    matches.push({ zillow, airbnb, matchScore: score, metrics });

    const idx = unmatchedAirbnb.findIndex(a => (a.airbnbUrl || a.address || a.id) === aKey);
    if (idx > -1) unmatchedAirbnb.splice(idx, 1);
  }

  // Collect unmatched Zillow listings
  for (const zillow of zillowListings) {
    const zKey = zillow.address || zillow.listingUrl;
    if (!usedZillow.has(zKey)) {
      unmatchedZillow.push(zillow);
    }
  }

  return {
    matches,
    unmatchedZillow,
    unmatchedAirbnb,
    summary: {
      total_zillow: zillowListings.length,
      total_airbnb: airbnbListings.length,
      matched: matches.length,
      match_rate: `${((matches.length / zillowListings.length) * 100).toFixed(0)}%`
    }
  };
}

/**
 * Calculate investment metrics for a matched property pair
 */
function calculateInvestmentMetrics(zillow, airbnb) {
  // Parse price if it's a string like "$824,000"
  let purchasePrice = zillow.price;
  if (typeof purchasePrice === 'string') {
    purchasePrice = parseInt(purchasePrice.replace(/[^0-9]/g, ''), 10) || 0;
  }
  const annualRevenue = airbnb.annual_revenue_est || 0;

  // If we don't have enough data, return partial metrics
  if (!purchasePrice || purchasePrice === 0) {
    return { _incomplete: true, reason: 'Missing purchase price' };
  }

  // Standard assumptions (can be configured)
  const ASSUMPTIONS = {
    downPaymentPct: 0.20,        // 20% down
    mortgageRate: 0.0725,        // 7.25% (2025 rate)
    mortgageTerm: 30,
    propertyTaxPct: 0.0185,      // 1.85% (TX average)
    insurancePct: 0.006,         // 0.6%
    maintenancePct: 0.01,        // 1% of value
    mgmtFeePct: 0.20,            // 20% property mgmt
    airbnbFeePct: 0.03,          // 3% Airbnb host fee
    vacancyReserve: 0.05,        // 5% vacancy buffer
  };

  const downPayment = purchasePrice * ASSUMPTIONS.downPaymentPct;
  const loanAmount = purchasePrice - downPayment;

  // Monthly mortgage (P&I)
  const monthlyRate = ASSUMPTIONS.mortgageRate / 12;
  const numPayments = ASSUMPTIONS.mortgageTerm * 12;
  const monthlyMortgage = loanAmount * (monthlyRate * Math.pow(1 + monthlyRate, numPayments)) /
    (Math.pow(1 + monthlyRate, numPayments) - 1);

  // Annual expenses
  const annualMortgage = monthlyMortgage * 12;
  const annualTax = purchasePrice * ASSUMPTIONS.propertyTaxPct;
  const annualInsurance = purchasePrice * ASSUMPTIONS.insurancePct;
  const annualMaintenance = purchasePrice * ASSUMPTIONS.maintenancePct;
  const annualMgmtFee = annualRevenue * ASSUMPTIONS.mgmtFeePct;
  const airbnbFees = annualRevenue * ASSUMPTIONS.airbnbFeePct;
  const vacancyReserve = annualRevenue * ASSUMPTIONS.vacancyReserve;

  const totalAnnualExpenses = annualMortgage + annualTax + annualInsurance +
    annualMaintenance + annualMgmtFee + airbnbFees + vacancyReserve;

  const annualNOI = annualRevenue - (annualTax + annualInsurance + annualMaintenance + annualMgmtFee + airbnbFees + vacancyReserve);
  const annualCashFlow = annualRevenue - totalAnnualExpenses;
  const monthlyCashFlow = annualCashFlow / 12;

  // GRM (Gross Rent Multiplier) - lower = better
  const grm = purchasePrice / annualRevenue;

  // Cap Rate (NOI / Purchase Price)
  const capRate = (annualNOI / purchasePrice) * 100;

  // Cash-on-Cash Return
  const cashOnCash = (annualCashFlow / downPayment) * 100;

  // Gross Yield
  const grossYield = (annualRevenue / purchasePrice) * 100;

  // Break-even occupancy needed to cover all expenses
  const breakEvenOccupancy = totalAnnualExpenses / (airbnb.nightly_rate * 365);

  return {
    purchasePrice,
    downPayment,
    monthlyMortgage: Math.round(monthlyMortgage),
    annualRevenue,
    monthlyRevenue: Math.round(annualRevenue / 12),
    totalAnnualExpenses: Math.round(totalAnnualExpenses),
    annualCashFlow: Math.round(annualCashFlow),
    monthlyCashFlow: Math.round(monthlyCashFlow),
    capRate: capRate.toFixed(2),
    cashOnCash: cashOnCash.toFixed(2),
    grossYield: grossYield.toFixed(2),
    grm: grm.toFixed(1),
    breakEvenOccupancy: `${(breakEvenOccupancy * 100).toFixed(0)}%`,
    currentOccupancy: `${(airbnb.occupancy_rate * 100).toFixed(0)}%`,
    isPositiveCashFlow: annualCashFlow > 0,
    investmentGrade: gradeInvestment(capRate, cashOnCash, airbnb.occupancy_rate, airbnb.avg_rating)
  };
}

function gradeInvestment(capRate, cashOnCash, occupancy, rating) {
  let score = 0;

  // Cap rate scoring (higher = better for investor)
  if (capRate >= 8) score += 3;
  else if (capRate >= 6) score += 2;
  else if (capRate >= 4) score += 1;

  // Cash-on-cash (higher = better)
  if (cashOnCash >= 10) score += 3;
  else if (cashOnCash >= 6) score += 2;
  else if (cashOnCash >= 3) score += 1;

  // Occupancy (higher = more reliable income)
  if (occupancy >= 0.85) score += 2;
  else if (occupancy >= 0.70) score += 1;

  // Track record
  if (rating >= 4.9) score += 1;
  else if (rating >= 4.7) score += 0.5;

  if (score >= 7) return { grade: 'A', label: '🟢 EXCELLENT', emoji: '🟢' };
  if (score >= 5) return { grade: 'B', label: '🟡 GOOD', emoji: '🟡' };
  if (score >= 3) return { grade: 'C', label: '🟠 FAIR', emoji: '🟠' };
  return { grade: 'D', label: '🔴 WEAK', emoji: '🔴' };
}

module.exports = { matchListings, normalizeAddress, addressSimilarity, calculateInvestmentMetrics };
```

### src/zillow.js

```javascript
/**
 * Zillow data fetcher
 * Uses RapidAPI US Property Market API (free: 600 requests/month)
 * https://rapidapi.com/SwongF/api/us-property-market1
 */

const axios = require('axios');

const RAPIDAPI_KEY = process.env.RAPIDAPI_KEY;
const RAPIDAPI_ZILLOW_HOST = 'us-property-market1.p.rapidapi.com';

/**
 * Fetch Zillow for-sale listings by ZIP code
 * @param {string} zip - ZIP code or city string
 * @param {object} options
 * @returns {Array} Zillow listing objects
 */
async function fetchZillowListings(zip, options = {}) {
  if (!RAPIDAPI_KEY) {
    throw new Error(
      'RAPIDAPI_KEY not configured.\n\n' +
      'Get a free key (no credit card):\n' +
      '  1. Sign up: https://rapidapi.com\n' +
      '  2. Subscribe: https://rapidapi.com/SwongF/api/us-property-market1\n' +
      '  3. Add to .env: RAPIDAPI_KEY=your_key_here'
    );
  }

  const { maxResults = 40 } = options;

  process.stderr.write(`  📡 Fetching Zillow listings for ${zip} via RapidAPI...\n`);

  try {
    const searchResponse = await axios.get(`https://${RAPIDAPI_ZILLOW_HOST}/search`, {
      params: {
        location: zip,
        status: 'forSale'
      },
      headers: {
        'X-RapidAPI-Key': RAPIDAPI_KEY,
        'X-RapidAPI-Host': RAPIDAPI_ZILLOW_HOST
      },
      timeout: 15000
    });

    const results = searchResponse.data?.props || searchResponse.data?.results || searchResponse.data?.data || [];
    const resultArray = Array.isArray(results) ? results : (searchResponse.data?.props ? Object.values(searchResponse.data.props) : []);
    process.stderr.write(`  ✅ Found ${resultArray.length} Zillow listings\n`);

    return resultArray.slice(0, maxResults).map(normalizeListing);

  } catch (err) {
    if (err.response?.status === 429) {
      throw new Error('RapidAPI rate limit hit. Free tier = 600 requests/month.\n' +
        'Upgrade at: https://rapidapi.com/SwongF/api/us-property-market1');
    }
    if (err.response?.status === 403 || err.response?.status === 401) {
      throw new Error('RapidAPI auth failed. Subscribe to US Property Market API (free):\n' +
        'https://rapidapi.com/SwongF/api/us-property-market1');
    }
    if (err.response?.data) {
      process.stderr.write(`  ⚠️ API response: ${JSON.stringify(err.response.data).slice(0, 200)}\n`);
    }
    throw new Error(`Zillow fetch failed: ${err.message}`);
  }
}

/**
 * Normalize a RapidAPI Zillow result to standard format
 */
function normalizeListing(item) {
  let city = item.city || '';
  let state = item.state || '';
  let zip = item.zipcode || item.zip || '';

  if (!city && item.address) {
    const parts = item.address.split(',').map(s => s.trim());
    if (parts.length >= 2) {
      city = parts[parts.length - 2] || '';
      const stateZip = (parts[parts.length - 1] || '').split(' ');
      state = stateZip[0] || '';
      zip = stateZip[1] || zip;
    }
  }

  return {
    zpid: item.zpid,
    address: item.address,
    city,
    state,
    zip,
    price: item.price,
    beds: item.bedrooms,
    baths: item.bathrooms,
    sqft: item.livingArea,
    yearBuilt: item.yearBuilt,
    propertyType: item.homeType || item.propertyType || 'Residential',
    daysOnMarket: item.daysOnZillow || item.daysOnMarket,
    zestimate: item.zestimate,
    listingUrl: item.detailUrl ? `https://zillow.com${item.detailUrl}` : `https://zillow.com/homes/${item.zpid}_zpid`,
    lat: item.latitude,
    lng: item.longitude,
    pricePerSqft: item.price && item.livingArea ? Math.round(item.price / item.livingArea) : null
  };
}

module.exports = { fetchZillowListings };
```

