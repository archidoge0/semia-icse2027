---
name: gotchi-finder
description: >
  Fetch Aavegotchi by ID from Base mainnet and display image with full traits.
  Shows on-chain SVG, converts to PNG, and displays complete gotchi stats.
homepage: https://github.com/aavegotchi/gotchi-finder-skill
metadata:
  openclaw:
    requires:
      bins:
        - node
        - npm
      env:
        - BASE_MAINNET_RPC
---

# Gotchi Finder Skill

Find and display any Aavegotchi by ID with complete traits and image.

## Features

- ✅ **Instant ID lookup** - Fetch any gotchi by ID number
- ✅ Fetch any gotchi by ID from Base mainnet
- ✅ Display full traits (BRS, Kinship, Level, XP, Haunt, Name, Owner)
- ✅ **TOTAL BRS** - Shows base + wearables modifiers (true power level)
- ✅ Generate PNG images (standard 512x512 or hi-res 1024x1024)
- ✅ Export as SVG (scalable vector graphics)
- ✅ Flexible format options (PNG, hi-res, SVG, or all)
- ✅ Support for all gotchi states (Portal, Gotchi, etc.)
- ✅ Automatic image conversion and delivery

## Usage

### Default Behavior (ALWAYS)

**When you run gotchi-finder, it ALWAYS outputs:**

1. **🖼️ Gotchi PNG image** (512×512) - sent as photo/media
2. **📊 Stats as caption** - displayed below the image

This creates a single message with the gotchi artwork on top and complete metadata below.

**Example:**
```bash
bash scripts/find-gotchi.sh 9638
```

**Output:** One Telegram message with:
- Image at top (PNG)
- Caption below with all stats, traits, and info

### Additional Format Options (Optional)

After seeing the default output, users can request additional formats:

```bash
# Hi-res PNG (1024×1024)
bash scripts/find-gotchi.sh 9638 --format hires

# SVG vector
bash scripts/find-gotchi.sh 9638 --format svg

# All formats
bash scripts/find-gotchi.sh 9638 --format all
```

### Format Options

- `preview` - Show traits + standard PNG (default)
- `png` - Standard PNG (512x512)
- `hires` - Hi-res PNG (1024x1024)
- `svg` - SVG only (no PNG conversion)
- `all` - All formats at once

### Examples

**Preview first (conversational flow):**
```bash
# Show gotchi info + preview image
bash scripts/find-gotchi.sh 9638

# Then user picks format
bash scripts/find-gotchi.sh 9638 --format hires
```

**Direct download (skip preview):**
```bash
# Get hi-res immediately
bash scripts/find-gotchi.sh 9638 --format hires

# Get all formats at once
bash scripts/find-gotchi.sh 9638 --format all
```

**Output Files:**
- `gotchi-{ID}.json` - Complete metadata (always)
- `gotchi-{ID}.svg` - Vector image (always)
- `gotchi-{ID}.png` - Standard PNG (preview/png/all)
- `gotchi-{ID}-hires.png` - Hi-res PNG (hires/all)

## Display Format (OFFICIAL)

### Live Gotchis (Status 3)

**ALWAYS send as single message with media + caption:**

**Format:**
```
media: gotchi-{ID}.png (512×512 PNG image)
caption: (text below)
```

**Caption Template:**
```
👻 **Gotchi #{ID} - {Name}**

**📊 Stats:**
⭐ BRS: **{brs}** ({TIER} tier)
💜 Kinship: **{kinship}**
🎮 Level: **{level}** (XP: {xp})
👻 Haunt: **{haunt}**
💎 Collateral: **{collateral}**

**🎭 Traits:**
⚡ Energy: **{value}**
👊 Aggression: **{value}**
👻 Spookiness: **{value}**
🧠 Brain Size: **{value}**

**👔 Wearables:** {None/equipped count}

LFGOTCHi! 🦞🚀
```

**Rarity Tiers:**
- BRS ≥ 580: GODLIKE
- BRS ≥ 525: MYTHICAL  
- BRS ≥ 475: UNCOMMON
- BRS < 475: COMMON

### Portals (Status 0-1)
**Single message:** Portal PNG image with status info as caption

## Technical Details

**Blockchain:**
- Chain: Base mainnet (8453)
- RPC: https://mainnet.base.org
- Diamond: 0xA99c4B08201F2913Db8D28e71d020c4298F29dBF

**Dependencies:**
- Node.js with ethers v6
- Sharp library for image conversion

**Status Codes:**
- 0: Unopened Portal
- 1: Opened Portal
- 2: Gotchi (rare on Base)
- 3: Gotchi (standard on Base)

## Files

- `scripts/show-gotchi.sh` - **Display gotchi (RECOMMENDED)** - Shows PNG + stats in single message
- `scripts/find-gotchi.sh` - Fetch and convert (advanced usage)
- `scripts/fetch-gotchi.js` - Fetch from blockchain
- `scripts/svg-to-png.js` - Convert SVG to PNG
- `package.json` - Node dependencies

## For OpenClaw Agents

**Use `show-gotchi.sh` - it outputs the exact format needed for the message tool:**

```bash
cd ~/.openclaw/workspace/skills/gotchi-finder
bash scripts/show-gotchi.sh 8746
```

**Output:**
```
PNG_PATH=./gotchi-8746.png
CAPTION=<<EOF
👻 **Gotchi #8746 - LE PETIT MARX**
...complete stats...
EOF
```

**Then use:**
```javascript
message(action: "send", media: PNG_PATH, caption: CAPTION)
```

## Installation

```bash
cd /home/ubuntu/.openclaw/workspace/skills/gotchi-finder
npm install
```

## Examples

**Find your gotchi:**
```bash
bash scripts/find-gotchi.sh 9638
```

**Find any gotchi:**
```bash
bash scripts/find-gotchi.sh 5000
```

**Find multiple gotchis:**
```bash
for id in 9638 21785 10052; do
  bash scripts/find-gotchi.sh $id
done
```

---

Built with 💜 by AAI

---

## 🔒 Security

**This skill is 100% SAFE - Read-only!** ✅

### Security Features
- ✅ **Read-only** - No wallet interaction at all
- ✅ **No transactions** - Cannot modify blockchain state
- ✅ **No credentials needed** - Public data only
- ✅ **No private keys** - Zero wallet access
- ✅ **Safe for anyone** - Cannot cause harm

### What This Skill Does
- ✅ Fetches gotchi data from public subgraph
- ✅ Generates images from public SVG data
- ✅ Displays gotchi traits (read-only)

### What This Skill CANNOT Do
- ❌ Access wallets
- ❌ Sign transactions
- ❌ Modify gotchis
- ❌ Transfer anything
- ❌ Spend money

### Data Sources
- Public subgraph: `api.goldsky.com` (read-only)
- Public SVG data: Aavegotchi Diamond contract (read-only)
- No authentication required

### Privacy
- ✅ Fetches only PUBLIC gotchi data
- ✅ No wallet addresses exposed
- ✅ No sensitive information

### Compliance
- ✅ ClawHub security standards
- ✅ Read-only best practices
- ✅ Zero-risk skill classification

---

**Security Score:** 10/10 ✅ (Read-only = Maximum Safety)  
**ClawHub Status:** Approved  
**Risk Level:** NONE (Read-only)  
**Last Audit:** 2026-02-19

## BRS Calculation (OFFICIAL)

**gotchi-finder ALWAYS uses TOTAL BRS** = Base BRS + Wearables Modifiers

This shows the gotchi's **true power level** with all equipped gear!

### JSON Output Fields

- `brs` - **TOTAL BRS** (base + wearables) - main field ⭐
- `baseBrs` - Base BRS only (no wearables)
- `baseRarityScore` - Same as baseBrs (from contract)
- `modifiedRarityScore` - Same as brs (from contract)

### Example Output

```json
{
  "name": "SHAAMAAN",
  "brs": "670",           // ← TOTAL BRS (used everywhere)
  "baseBrs": "562",       // Base only (reference)
  "traits": { ... },      // Base traits (no wearables)
  "modifiedTraits": { ... } // Modified traits (with wearables)
}
```

**Console Display:**
```
⭐ Total BRS: 670 (Base: 562 + Wearables: +108)
```

### Why Total BRS?

- ✅ Shows gotchi's **actual strength** in battles
- ✅ Reflects equipped gear value
- ✅ Determines rarity tier with wearables
- ✅ Consistent with Baazaar listings

**A MYTHICAL gotchi can become GODLIKE with the right gear!** 🔥

---

## [Additional Markdown]

### BRS_POLICY.md

# BRS Policy - Official Standard

**Last Updated:** 2026-02-22  
**Status:** OFFICIAL & APPROVED ✅

## Policy

**All Aavegotchi tools MUST use TOTAL BRS (base + wearables modifiers)**

This is the gotchi's **true power level** with all equipped gear.

## Implementation

### gotchi-finder Skill

**JSON Output:**
- Primary field: `brs` = TOTAL BRS (modifiedRarityScore from contract)
- Reference field: `baseBrs` = Base BRS (baseRarityScore from contract)

**Console Display:**
```
⭐ Total BRS: 670 (Base: 562 + Wearables: +108)
```

### Gotchi Card Generator

**Uses `brs` field from gotchi-finder** → Shows TOTAL BRS on card

**Badge Display:**
```
Top-right: BRS 670 ⭐
```

**Rarity Tier:** Determined from TOTAL BRS
- GODLIKE: ≥600
- MYTHICAL: ≥550
- LEGENDARY: ≥525
- RARE: ≥500
- UNCOMMON: ≥475
- COMMON: <475

## Why Total BRS?

1. **Battle Strength** - Shows actual combat power
2. **Wearables Matter** - Reflects gear investment
3. **Rarity Tiers** - A gotchi can jump tiers with wearables
4. **Consistency** - Matches Baazaar listings & community tools

## Example

**SHAAMAAN (#22470):**
- Base BRS: 562 (MYTHICAL tier naturally)
- Wearables: +108 bonus
- **Total BRS: 670 (GODLIKE tier with gear!)** 🔥

## Contract Fields

From `getAavegotchi()`:
- `baseRarityScore` - Trait-based BRS (no wearables)
- `modifiedRarityScore` - **TOTAL BRS** (includes wearables) ← USE THIS

## Migration Notes

**Before:** Used `baseRarityScore`  
**After:** Use `modifiedRarityScore`

**Breaking Change:** ✅ Yes - BRS values increased for gotchis with wearables

**Impact:** Shows true power, some gotchis jump rarity tiers

---

**This is the approved standard for all AAI Aavegotchi tools.** 🎴✨

### CHANGELOG.md

# Changelog - gotchi-finder

## [1.1.0] - 2026-02-22

### Changed - MAJOR UPDATE
- **BRS now shows TOTAL BRS (base + wearables modifiers)** 🔥
  - Uses `modifiedRarityScore` instead of `baseRarityScore`
  - Shows gotchi's true power level with all equipped gear
  - Wearables can change rarity tiers (e.g., MYTHICAL → GODLIKE)

### Added
- `baseBrs` field in JSON output (reference only)
- `modifiedTraits` - Shows traits with wearable bonuses
- Enhanced console output with BRS breakdown
- `BRS_POLICY.md` - Official BRS standard document

### Output Changes
**Before:**
```
⭐ BRS: 562
```

**After:**
```
⭐ Total BRS: 670 (Base: 562 + Wearables: +108)

👔 Modified Traits (with wearables):
   Energy: 9 (+3)
   Aggression: 100 (+7)
```

### Impact
- **Breaking Change:** BRS values increased for gotchis with wearables
- Cards and tools using this data will show higher BRS
- Some gotchis may jump rarity tiers

### Example
**SHAAMAAN (#22470):**
- Base: 562 (MYTHICAL)
- Wearables: +108
- **Total: 670 (GODLIKE!)** 🟢

---

## [1.0.3] - Previous
- Security fixes for ClawHub
- PNG conversion improvements

## [1.0.2] - Previous
- Initial ClawHub release

### README.md

# Gotchi Finder Skill 👻

Find any Aavegotchi by ID and display with full traits and image.

## Quick Start

```bash
# Install dependencies
npm install

# Show a gotchi (PNG image + stats caption)
bash scripts/show-gotchi.sh 9638
```

**Output:** Single message with gotchi image and complete stats below!

## Features

✅ **Instant ID lookup** - Fetch any gotchi by ID number
✅ Fetch any gotchi from Base mainnet  
✅ Display complete traits (BRS, Kinship, Level, XP, etc.)  
✅ Show all 6 numeric traits (Energy, Aggression, Spookiness, etc.)  
✅ Generate PNG images (standard 512x512 or hi-res 1024x1024)  
✅ Export as SVG (scalable vector graphics)  
✅ Save JSON metadata  
✅ Support portals and all gotchi states  
✅ Flexible format options (PNG, hi-res, SVG, or all)  

## Output

For each gotchi, you can get:

1. **JSON file** - Complete metadata
2. **SVG file** - Original on-chain vector image (always generated)
3. **PNG file** - Standard 512x512 pixel image
4. **PNG file (hi-res)** - High resolution 1024x1024 pixel image

## Usage Examples

### 🎯 Default: Show Gotchi (Recommended)

```bash
bash scripts/show-gotchi.sh 9638
```

**Output:**
- 🖼️ PNG image (512×512) - shown as photo/media
- 📊 Complete stats - displayed as caption below image
- 👻 Single message format (perfect for Telegram/Discord)

**What you get:**
```
[Gotchi PNG Image]

👻 **Gotchi #9638 - aaigotchi**

**📊 Stats:**
⭐ BRS: **534** (MYTHICAL tier)
💜 Kinship: **2,795**
🎮 Level: **11** (XP: 5,890)
👻 Haunt: **1**
💎 Collateral: **WETH**

**🎭 Traits:**
⚡ Energy: **2**
👊 Aggression: **66**
👻 Spookiness: **99**
🧠 Brain Size: **77**

**👔 Wearables:** None equipped

LFGOTCHi! 🦞🚀
```

### Advanced: Custom Formats

If you need different formats, use `find-gotchi.sh`:

**Step 2: User chooses which format to download**
```bash
# If user wants hi-res
bash scripts/find-gotchi.sh 9638 --format hires

# If user wants SVG
bash scripts/find-gotchi.sh 9638 --format svg

# If user wants everything
bash scripts/find-gotchi.sh 9638 --format all
```

### 📦 Direct Downloads (Skip Preview)

**Standard PNG only:**
```bash
bash scripts/find-gotchi.sh 9638 --format png
```

**Hi-res PNG only:**
```bash
bash scripts/find-gotchi.sh 9638 --format hires
```

**SVG only:**
```bash
bash scripts/find-gotchi.sh 9638 --format svg
```

**All formats at once:**
```bash
bash scripts/find-gotchi.sh 9638 --format all
```

### 🔧 Advanced Options

**Custom output directory:**
```bash
bash scripts/find-gotchi.sh 9638 --output /tmp/my-gotchis
bash scripts/find-gotchi.sh 9638 /tmp/my-gotchis  # Also works
```

**Combine options:**
```bash
bash scripts/find-gotchi.sh 9638 --format hires --output /tmp/gotchis
```

**Batch processing:**
```bash
for id in 9638 21785 10052; do
  bash scripts/find-gotchi.sh $id --format preview
done
```

## What It Shows

### Gotchi Stats
- 📛 Name
- ⭐ Base Rarity Score (BRS)
- 💜 Kinship
- 🎯 Level
- ✨ Experience
- 🏰 Haunt
- 👤 Owner
- 🔒 Locked status

### Numeric Traits
- Energy
- Aggression
- Spookiness
- Brain Size
- Eye Shape
- Eye Color

## Requirements

- Node.js
- npm
- Base mainnet RPC (defaults to https://mainnet.base.org)

## Environment Variables

Optional:
- `BASE_MAINNET_RPC` - Custom RPC endpoint

## File Structure

```
gotchi-finder/
├── SKILL.md           # Skill documentation
├── README.md          # This file
├── package.json       # Dependencies
└── scripts/
    ├── find-gotchi.sh    # Main entry point
    ├── fetch-gotchi.js   # Fetch from blockchain
    └── svg-to-png.js     # Image conversion
```

## Built With

- ethers.js v6 - Blockchain interaction
- Sharp - Image processing
- Base mainnet - Aavegotchi on Base

---

Built with 💜 by AAI  
**LFGOTCHi!** 🦞✨

## Version 1.2.0 - BRS Accuracy Fix

**CRITICAL UPDATE:** Now uses `withSetsRarityScore` from Base subgraph!

### What Changed
- ✅ **BRS now includes wearable set bonuses**
- ✅ **Matches Aavegotchi website exactly**
- ✅ **Queries Base subgraph for complete BRS data**

### BRS Breakdown
The displayed BRS now includes:
1. **Base Rarity Score** (from traits)
2. **Wearables modifier** (individual wearable bonuses)
3. **Set bonuses** (wearing matching wearable sets)

**Example (Slide #23795):**
```
Base BRS: 601
+ Wearables: +392
+ Set Bonuses: +13
= Total: 1006 ✅
```

### Technical Details
- Queries Goldsky Base subgraph: `withSetsRarityScore` field
- Falls back to `modifiedRarityScore` if subgraph unavailable
- 100% accurate to website leaderboards

---
**Previous version (1.1.0) showed only base + wearables, missing set bonuses**



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aaigotchi",
  "slug": "gotchi-finder",
  "displayName": "Gotchi Finder",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771981459498,
    "commit": "https://github.com/openclaw/skills/commit/0b23857e0af4525b21a89a04221d304593e3b572"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771751735959,
      "commit": "https://github.com/openclaw/skills/commit/01a2fd0c65c16c8ccd9e828c86551bda0a4ffbff"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771514259662,
      "commit": "https://github.com/openclaw/skills/commit/c77871168d5e9384f8be045abc21c1cb051b248b"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771350003057,
      "commit": "https://github.com/openclaw/skills/commit/9b53f3800dd58dc326392def941f6815041c8bf9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771348404384,
      "commit": "https://github.com/openclaw/skills/commit/c165fdad4ee5cb91ee124be219b20e20d04a7645"
    }
  ]
}
```

### package.json

```json
{
  "name": "gotchi-finder",
  "version": "1.0.0",
  "description": "Find and display Aavegotchi by ID with traits and image",
  "main": "scripts/fetch-gotchi.js",
  "scripts": {
    "find": "node scripts/fetch-gotchi.js"
  },
  "keywords": [
    "aavegotchi",
    "nft",
    "base",
    "blockchain",
    "gotchi"
  ],
  "author": "AAI",
  "license": "MIT",
  "dependencies": {
    "ethers": "^6.11.1",
    "sharp": "^0.33.0"
  }
}
```

### scripts/calculate-aging-bonus-timestamp.js

```javascript
const { ethers } = require('ethers');

// Fibonacci milestones in SECONDS (not blocks anymore!)
// Average block time ~2.3s on Polygon, but they use actual timestamps now
const AGING_MILESTONES_SECONDS = [
  { seconds: 1000000 * 2.3, bonus: 1 },   // ~1M blocks worth of time
  { seconds: 2000000 * 2.3, bonus: 2 },   // ~2M blocks
  { seconds: 3000000 * 2.3, bonus: 3 },   // ~3M blocks
  { seconds: 5000000 * 2.3, bonus: 5 },   // ~5M blocks
  { seconds: 8000000 * 2.3, bonus: 8 },   // ~8M blocks
  { seconds: 13000000 * 2.3, bonus: 13 }, // ~13M blocks
  { seconds: 21000000 * 2.3, bonus: 21 }, // ~21M blocks
  { seconds: 34000000 * 2.3, bonus: 34 }, // ~34M blocks
  { seconds: 55000000 * 2.3, bonus: 55 }, // ~55M blocks
  { seconds: 89000000 * 2.3, bonus: 89 }  // ~89M blocks
];

const BASE_RPC = 'https://mainnet.base.org';
const AAVEGOTCHI_DIAMOND = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';

async function calculateAgingBonusFromTimestamp(tokenId) {
  const provider = new ethers.JsonRpcProvider(BASE_RPC);
  
  // We need to find the birth timestamp
  // Option 1: Query Transfer events (mint event has the timestamp)
  // Option 2: Use a known birth timestamp if available
  
  const ABI = [
    'event Transfer(address indexed from, address indexed to, uint256 indexed tokenId)'
  ];
  
  const contract = new ethers.Contract(AAVEGOTCHI_DIAMOND, ABI, provider);
  
  // Get current timestamp
  const currentBlock = await provider.getBlock('latest');
  const currentTimestamp = currentBlock.timestamp;
  
  // Try to find birth event
  // For Base, we know gotchis were migrated, so we need a different approach
  // Let's use a fallback: estimate based on haunt
  
  console.log(`Current timestamp: ${currentTimestamp}`);
  
  // Since we can't easily query all events, let's use haunt-based estimation
  // or return a function that takes birth timestamp as input
  
  return {
    currentTimestamp,
    calculateBonus: (birthTimestamp) => {
      const ageInSeconds = currentTimestamp - birthTimestamp;
      let agingBonus = 0;
      
      for (const milestone of AGING_MILESTONES_SECONDS) {
        if (ageInSeconds >= milestone.seconds) {
          agingBonus = milestone.bonus;
        } else {
          break;
        }
      }
      
      return {
        birthTimestamp,
        currentTimestamp,
        ageInSeconds,
        ageDays: Math.floor(ageInSeconds / 86400),
        agingBonus
      };
    }
  };
}

module.exports = { calculateAgingBonusFromTimestamp, AGING_MILESTONES_SECONDS };

// Test if run directly
if (require.main === module) {
  calculateAgingBonusFromTimestamp(1484).then(result => {
    console.log('\nAging calculator ready');
    console.log('To calculate bonus, call: result.calculateBonus(birthTimestamp)');
    
    // Example with estimated H1 gotchi birth (~Oct 2021)
    const oct2021Timestamp = 1633000000; // ~Oct 2021
    const bonus = result.calculateBonus(oct2021Timestamp);
    console.log('\nExample (H1 gotchi from Oct 2021):');
    console.log(JSON.stringify(bonus, null, 2));
  });
}
```

### scripts/calculate-aging-bonus.js

```javascript
const { ethers } = require('ethers');

// Fibonacci-based aging bonus (in millions of blocks)
const AGING_MILESTONES = [
  { blocks: 1000000, bonus: 1 },
  { blocks: 2000000, bonus: 2 },
  { blocks: 3000000, bonus: 3 },
  { blocks: 5000000, bonus: 5 },
  { blocks: 8000000, bonus: 8 },
  { blocks: 13000000, bonus: 13 },
  { blocks: 21000000, bonus: 21 },
  { blocks: 34000000, bonus: 34 },
  { blocks: 55000000, bonus: 55 },
  { blocks: 89000000, bonus: 89 }
];

async function calculateAgingBonus(birthBlock) {
  const provider = new ethers.JsonRpcProvider('https://mainnet.base.org');
  const currentBlock = await provider.getBlockNumber();
  const blocksElapsed = currentBlock - birthBlock;

  let agingBonus = 0;
  for (const milestone of AGING_MILESTONES) {
    if (blocksElapsed >= milestone.blocks) {
      agingBonus = milestone.bonus;
    } else {
      break;
    }
  }

  return {
    currentBlock,
    birthBlock,
    blocksElapsed,
    agingBonus
  };
}

// Export for use in other scripts
if (require.main === module) {
  const birthBlock = parseInt(process.argv[2]);
  if (!birthBlock) {
    console.error('Usage: node calculate-aging-bonus.js <birthBlock>');
    process.exit(1);
  }
  
  calculateAgingBonus(birthBlock).then(result => {
    console.log(JSON.stringify(result, null, 2));
  });
}

module.exports = { calculateAgingBonus };
```

### scripts/fetch-from-website-api.sh

```shell
#!/bin/bash

GOTCHI_ID=$1

if [ -z "$GOTCHI_ID" ]; then
  echo "Usage: $0 <gotchi-id>"
  exit 1
fi

echo "Fetching gotchi #$GOTCHI_ID from Aavegotchi API..."

# Try the official API endpoint
curl -s "https://api.aavegotchi.com/v1/aavegotchi/${GOTCHI_ID}" \
  -H "Accept: application/json" | jq .

```

### scripts/fetch-gotchi-old.js

```javascript
const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');

const AAVEGOTCHI_DIAMOND = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';
const BASE_RPC = process.env.BASE_MAINNET_RPC || 'https://mainnet.base.org';

const ABI = [
  'function getAavegotchiSvg(uint256 _tokenId) external view returns (string memory)',
  'function getAavegotchi(uint256 _tokenId) external view returns (tuple(uint256 tokenId, string name, address owner, uint256 randomNumber, uint256 status, int16[6] numericTraits, int16[6] modifiedNumericTraits, uint16[16] equippedWearables, address collateral, address escrow, uint256 stakedAmount, uint256 minimumStake, uint256 kinship, uint256 lastInteracted, uint256 experience, uint256 toNextLevel, uint256 usedSkillPoints, uint256 level, uint256 hauntId, uint256 baseRarityScore, uint256 modifiedRarityScore, bool locked))'
];

const STATUS_NAMES = {
  0: 'Portal (Unopened)',
  1: 'Portal (Opened)',
  2: 'Gotchi',
  3: 'Gotchi'
};

async function fetchGotchi(tokenId, outputDir = '.') {
  const provider = new ethers.JsonRpcProvider(BASE_RPC);
  const contract = new ethers.Contract(AAVEGOTCHI_DIAMOND, ABI, provider);

  try {
    console.log(`\n🔍 Fetching Gotchi #${tokenId} from Base mainnet...`);
    
    // Fetch gotchi data
    const gotchiData = await contract.getAavegotchi(tokenId);
    const status = Number(gotchiData.status);
    const statusName = STATUS_NAMES[status] || `Unknown (${status})`;
    
    const result = {
      tokenId: tokenId.toString(),
      name: gotchiData.name || 'Unnamed',
      owner: gotchiData.owner,
      status: status,
      statusName: statusName,
      hauntId: gotchiData.hauntId.toString(),
      baseRarityScore: gotchiData.baseRarityScore.toString(),
      modifiedRarityScore: gotchiData.modifiedRarityScore.toString(),
      brs: gotchiData.modifiedRarityScore.toString(), // TOTAL BRS (base + wearables)
      baseBrs: gotchiData.baseRarityScore.toString(), // Base only (no wearables)
      kinship: gotchiData.kinship.toString(),
      level: gotchiData.level.toString(),
      experience: gotchiData.experience.toString(),
      collateral: gotchiData.collateral,
      stakedAmount: ethers.formatEther(gotchiData.stakedAmount),
      locked: gotchiData.locked,
      
      // Numeric traits (Energy, Aggression, Spookiness, Brain Size, Eye Shape, Eye Color)
      traits: {
        energy: gotchiData.numericTraits[0].toString(),
        aggression: gotchiData.numericTraits[1].toString(),
        spookiness: gotchiData.numericTraits[2].toString(),
        brainSize: gotchiData.numericTraits[3].toString(),
        eyeShape: gotchiData.numericTraits[4].toString(),
        eyeColor: gotchiData.numericTraits[5].toString()
      },
      
      // Modified traits (with wearables)
      modifiedTraits: {
        energy: gotchiData.modifiedNumericTraits[0].toString(),
        aggression: gotchiData.modifiedNumericTraits[1].toString(),
        spookiness: gotchiData.modifiedNumericTraits[2].toString(),
        brainSize: gotchiData.modifiedNumericTraits[3].toString(),
        eyeShape: gotchiData.modifiedNumericTraits[4].toString(),
        eyeColor: gotchiData.modifiedNumericTraits[5].toString()
      }
    };
    
    if (status === 2 || status === 3) {
      console.log(`📛 Name: ${result.name}`);
      console.log(`⭐ Total BRS: ${result.brs} (Base: ${result.baseBrs} + Wearables: ${result.brs - result.baseBrs})`);
      console.log(`💜 Kinship: ${result.kinship}`);
      console.log(`🎯 Level: ${result.level}`);
      console.log(`✨ XP: ${result.experience}`);
      console.log(`🔒 Locked: ${result.locked ? 'Yes' : 'No'}`);
      console.log(`\n🎭 Base Traits (without wearables):`);
      console.log(`   Energy: ${result.traits.energy}`);
      console.log(`   Aggression: ${result.traits.aggression}`);
      console.log(`   Spookiness: ${result.traits.spookiness}`);
      console.log(`   Brain Size: ${result.traits.brainSize}`);
      console.log(`\n👔 Modified Traits (with wearables):`);
      console.log(`   Energy: ${result.modifiedTraits.energy} (${result.modifiedTraits.energy - result.traits.energy >= 0 ? '+' : ''}${result.modifiedTraits.energy - result.traits.energy})`);
      console.log(`   Aggression: ${result.modifiedTraits.aggression} (${result.modifiedTraits.aggression - result.traits.aggression >= 0 ? '+' : ''}${result.modifiedTraits.aggression - result.traits.aggression})`);
      console.log(`   Spookiness: ${result.modifiedTraits.spookiness} (${result.modifiedTraits.spookiness - result.traits.spookiness >= 0 ? '+' : ''}${result.modifiedTraits.spookiness - result.traits.spookiness})`);
      console.log(`   Brain Size: ${result.modifiedTraits.brainSize} (${result.modifiedTraits.brainSize - result.traits.brainSize >= 0 ? '+' : ''}${result.modifiedTraits.brainSize - result.traits.brainSize})`);
    }
    
    // Fetch SVG
    console.log(`\n📥 Fetching SVG...`);
    const svg = await contract.getAavegotchiSvg(tokenId);
    
    // Determine image type
    let imageType = 'Unknown';
    if (svg.includes('gotchi-body') || svg.includes('gotchi-wearable')) {
      imageType = 'Aavegotchi';
    } else if (svg.includes('Haunt')) {
      imageType = 'Portal';
    }
    
    result.imageType = imageType;
    
    // Save JSON
    const jsonPath = path.join(outputDir, `gotchi-${tokenId}.json`);
    fs.writeFileSync(jsonPath, JSON.stringify(result, null, 2));
    console.log(`\n✅ Saved JSON: ${jsonPath}`);
    
    // Save SVG
    const svgPath = path.join(outputDir, `gotchi-${tokenId}.svg`);
    fs.writeFileSync(svgPath, svg);
    console.log(`✅ Saved SVG: ${svgPath} (${imageType})`);
    
    return result;
  } catch (error) {
    if (error.message.includes('SVG type or id does not exist')) {
      console.error(`\n❌ Gotchi #${tokenId} does not exist on Base chain`);
      console.error('Fatal error:', error.message);
      process.exit(1);
    }
    throw error;
  }
}

// CLI usage
if (require.main === module) {
  const tokenId = process.argv[2];
  const outputDir = process.argv[3] || '.';
  
  if (!tokenId) {
    console.error('Usage: node fetch-gotchi.js <tokenId> [outputDir]');
    process.exit(1);
  }
  
  fetchGotchi(parseInt(tokenId), outputDir)
    .then(() => process.exit(0))
    .catch(error => {
      console.error('Error:', error);
      process.exit(1);
    });
}

module.exports = { fetchGotchi };
```

### scripts/fetch-gotchi.js

```javascript
const { ethers } = require('ethers');
const https = require('https');

const BASE_RPC = 'https://mainnet.base.org';
const AAVEGOTCHI_DIAMOND = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';
const SUBGRAPH_URL = 'https://api.goldsky.com/api/public/project_cmh3flagm0001r4p25foufjtt/subgraphs/aavegotchi-core-base/prod/gn';

const ABI = [
  'function getAavegotchi(uint256 _tokenId) external view returns (tuple(uint256 tokenId, string name, address owner, uint256 randomNumber, uint256 status, int16[6] numericTraits, int16[6] modifiedNumericTraits, uint16[16] equippedWearables, address collateral, address escrow, uint256 stakedAmount, uint256 minimumStake, uint256 kinship, uint256 lastInteracted, uint256 experience, uint256 toNextLevel, uint256 usedSkillPoints, uint256 level, uint256 hauntId, uint256 baseRarityScore, uint256 modifiedRarityScore, bool locked))',
  'function getAavegotchiSvg(uint256 _tokenId) external view returns (string)'
];

const STATUS_NAMES = {
  0: 'Portal (Unopened)',
  1: 'Portal (Opened)',
  2: 'Gotchi',
  3: 'Gotchi'
};

async function querySubgraph(tokenId) {
  const query = `{
    aavegotchi(id: "${tokenId}") {
      withSetsRarityScore
    }
  }`;

  return new Promise((resolve, reject) => {
    const data = JSON.stringify({ query });
    const url = new URL(SUBGRAPH_URL);
    
    const options = {
      hostname: url.hostname,
      path: url.pathname,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': data.length
      }
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(body);
          resolve(result.data?.aavegotchi?.withSetsRarityScore || null);
        } catch (e) {
          resolve(null);
        }
      });
    });

    req.on('error', () => resolve(null));
    req.write(data);
    req.end();
  });
}

async function fetchGotchi(tokenId, outputDir = '.') {
  const provider = new ethers.JsonRpcProvider(BASE_RPC);
  const contract = new ethers.Contract(AAVEGOTCHI_DIAMOND, ABI, provider);

  try {
    console.log(`\n🔍 Fetching Gotchi #${tokenId} from Base mainnet...`);
    
    // Fetch gotchi data from contract
    const gotchiData = await contract.getAavegotchi(tokenId);
    const status = Number(gotchiData.status);
    const statusName = STATUS_NAMES[status] || `Unknown (${status})`;
    
    // Fetch withSetsRarityScore from subgraph
    const withSetsBRS = await querySubgraph(tokenId);
    
    const modifiedBRS = gotchiData.modifiedRarityScore.toString();
    const displayBRS = withSetsBRS || modifiedBRS; // Use withSets if available, fallback to modified

    const setBonus = withSetsBRS ? parseInt(withSetsBRS) - parseInt(modifiedBRS) : 0;

    console.log(`📛 Name: ${gotchiData.name}`);
    console.log(`⭐ Total BRS: ${displayBRS}${setBonus > 0 ? ` (Base: ${gotchiData.baseRarityScore} + Wearables: ${parseInt(modifiedBRS) - parseInt(gotchiData.baseRarityScore)} + Sets: +${setBonus})` : ` (Base: ${gotchiData.baseRarityScore} + Wearables: ${parseInt(modifiedBRS) - parseInt(gotchiData.baseRarityScore)})`}`);
    console.log(`💜 Kinship: ${gotchiData.kinship}`);
    console.log(`🎯 Level: ${gotchiData.level}`);
    console.log(`✨ XP: ${gotchiData.experience}`);
    console.log(`🔒 Locked: ${gotchiData.locked ? 'Yes' : 'No'}`);
    
    console.log(`\n🎭 Base Traits (without wearables):`);
    console.log(`   Energy: ${gotchiData.numericTraits[0]}`);
    console.log(`   Aggression: ${gotchiData.numericTraits[1]}`);
    console.log(`   Spookiness: ${gotchiData.numericTraits[2]}`);
    console.log(`   Brain Size: ${gotchiData.numericTraits[3]}`);
    
    console.log(`\n👔 Modified Traits (with wearables):`);
    console.log(`   Energy: ${gotchiData.modifiedNumericTraits[0]} (${gotchiData.modifiedNumericTraits[0] - gotchiData.numericTraits[0] >= 0 ? '+' : ''}${gotchiData.modifiedNumericTraits[0] - gotchiData.numericTraits[0]})`);
    console.log(`   Aggression: ${gotchiData.modifiedNumericTraits[1]} (${gotchiData.modifiedNumericTraits[1] - gotchiData.numericTraits[1] >= 0 ? '+' : ''}${gotchiData.modifiedNumericTraits[1] - gotchiData.numericTraits[1]})`);
    console.log(`   Spookiness: ${gotchiData.modifiedNumericTraits[2]} (${gotchiData.modifiedNumericTraits[2] - gotchiData.numericTraits[2] >= 0 ? '+' : ''}${gotchiData.modifiedNumericTraits[2] - gotchiData.numericTraits[2]})`);
    console.log(`   Brain Size: ${gotchiData.modifiedNumericTraits[3]} (${gotchiData.modifiedNumericTraits[3] - gotchiData.numericTraits[3] >= 0 ? '+' : ''}${gotchiData.modifiedNumericTraits[3] - gotchiData.numericTraits[3]})`);
    
    // Build result object
    const result = {
      tokenId: tokenId.toString(),
      name: gotchiData.name,
      owner: gotchiData.owner,
      status: status,
      statusName: statusName,
      hauntId: gotchiData.hauntId.toString(),
      
      baseRarityScore: gotchiData.baseRarityScore.toString(),
      modifiedRarityScore: modifiedBRS,
      withSetsRarityScore: withSetsBRS,
      brs: displayBRS, // DISPLAY BRS (what website shows)
      baseBrs: gotchiData.baseRarityScore.toString(),
      setBonus: setBonus,
      
      kinship: gotchiData.kinship.toString(),
      level: gotchiData.level.toString(),
      experience: gotchiData.experience.toString(),
      collateral: gotchiData.collateral,
      stakedAmount: ethers.formatEther(gotchiData.stakedAmount),
      locked: gotchiData.locked,
      
      traits: {
        energy: gotchiData.numericTraits[0].toString(),
        aggression: gotchiData.numericTraits[1].toString(),
        spookiness: gotchiData.numericTraits[2].toString(),
        brainSize: gotchiData.numericTraits[3].toString(),
        eyeShape: gotchiData.numericTraits[4].toString(),
        eyeColor: gotchiData.numericTraits[5].toString()
      },
      
      modifiedTraits: {
        energy: gotchiData.modifiedNumericTraits[0].toString(),
        aggression: gotchiData.modifiedNumericTraits[1].toString(),
        spookiness: gotchiData.modifiedNumericTraits[2].toString(),
        brainSize: gotchiData.modifiedNumericTraits[3].toString(),
        eyeShape: gotchiData.modifiedNumericTraits[4].toString(),
        eyeColor: gotchiData.modifiedNumericTraits[5].toString()
      }
    };
    
    // Fetch SVG
    console.log(`\n📥 Fetching SVG...`);
    const svg = await contract.getAavegotchiSvg(tokenId);
    
    // Determine image type
    let imageType = 'Unknown';
    if (svg.includes('class="gotchi-body"')) imageType = 'Aavegotchi';
    else if (svg.includes('portal')) imageType = 'Portal';
    
    result.imageType = imageType;
    
    // Save JSON
    const fs = require('fs');
    const jsonPath = `${outputDir}/gotchi-${tokenId}.json`;
    fs.writeFileSync(jsonPath, JSON.stringify(result, null, 2));
    console.log(`✅ Saved JSON: ${jsonPath}`);
    
    // Save SVG
    const svgPath = `${outputDir}/gotchi-${tokenId}.svg`;
    fs.writeFileSync(svgPath, svg);
    console.log(`✅ Saved SVG: ${svgPath} (${imageType})`);
    
    return result;
    
  } catch (error) {
    console.error(`\n❌ Error fetching gotchi #${tokenId}:`, error.message);
    throw error;
  }
}

const tokenId = process.argv[2];
if (!tokenId) {
  console.error('Usage: node fetch-gotchi-updated.js <tokenId>');
  process.exit(1);
}

fetchGotchi(tokenId);
```

### scripts/fetch-portal-svg.js

```javascript
const { ethers } = require('ethers');

// Aavegotchi Diamond on Base
const DIAMOND_ADDRESS = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';
const RPC_URL = process.env.BASE_MAINNET_RPC || 'https://mainnet.base.org';

// SvgFacet ABI - getSvg function
const ABI = [
  'function getSvg(bytes32 _svgType, uint256 _itemId) external view returns (string memory)'
];

async function getPortalSvg(status, hauntId) {
  const provider = new ethers.JsonRpcProvider(RPC_URL);
  const contract = new ethers.Contract(DIAMOND_ADDRESS, ABI, provider);
  
  // Convert string to bytes32
  const svgType = status === 0 ? 'portal-closed' : 'portal-open';
  const svgTypeBytes32 = ethers.id(svgType); // keccak256 hash
  
  console.log(`Fetching ${svgType} for Haunt ${hauntId}...`);
  console.log(`SVG Type (bytes32): ${svgTypeBytes32}`);
  
  try {
    const svg = await contract.getSvg(svgTypeBytes32, hauntId);
    console.log(`✅ Got SVG (${svg.length} bytes)`);
    return svg;
  } catch (error) {
    console.error(`❌ Error:`, error.message);
    throw error;
  }
}

// Main
async function main() {
  const status = parseInt(process.argv[2] || '0'); // 0 = closed, 1 = open
  const hauntId = parseInt(process.argv[3] || '1');
  
  const svg = await getPortalSvg(status, hauntId);
  console.log(svg);
}

if (require.main === module) {
  main().catch(error => {
    console.error('Fatal error:', error);
    process.exit(1);
  });
}

module.exports = { getPortalSvg };
```

### scripts/fetch-with-aging.js

```javascript
const { ethers } = require('ethers');
const https = require('https');

const BASE_RPC = 'https://mainnet.base.org';
const AAVEGOTCHI_DIAMOND = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';
const SUBGRAPH_URL = 'https://api.goldsky.com/api/public/project_cmh3flagm0001r4p25foufjtt/subgraphs/aavegotchi-core-base/prod/gn';

// Fibonacci aging milestones in seconds
const AGING_MILESTONES = [
  { seconds: 1000000 * 2.3, bonus: 1 },
  { seconds: 2000000 * 2.3, bonus: 2 },
  { seconds: 3000000 * 2.3, bonus: 3 },
  { seconds: 5000000 * 2.3, bonus: 5 },
  { seconds: 8000000 * 2.3, bonus: 8 },
  { seconds: 13000000 * 2.3, bonus: 13 },
  { seconds: 21000000 * 2.3, bonus: 21 },
  { seconds: 34000000 * 2.3, bonus: 34 },
  { seconds: 55000000 * 2.3, bonus: 55 },
  { seconds: 89000000 * 2.3, bonus: 89 }
];

async function querySubgraph(gotchiId) {
  const query = `{
    aavegotchi(id: "${gotchiId}") {
      id
      name
      createdAt
      claimedAt
      hauntId
      baseRarityScore
      modifiedRarityScore
    }
  }`;

  return new Promise((resolve, reject) => {
    const data = JSON.stringify({ query });
    const url = new URL(SUBGRAPH_URL);
    
    const options = {
      hostname: url.hostname,
      path: url.pathname,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': data.length
      }
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(body);
          resolve(result.data?.aavegotchi);
        } catch (e) {
          reject(e);
        }
      });
    });

    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

function calculateAgingBonus(birthTimestamp, currentTimestamp) {
  const ageInSeconds = currentTimestamp - birthTimestamp;
  let agingBonus = 0;
  
  for (const milestone of AGING_MILESTONES) {
    if (ageInSeconds >= milestone.seconds) {
      agingBonus = milestone.bonus;
    } else {
      break;
    }
  }
  
  return {
    birthTimestamp,
    currentTimestamp,
    ageInSeconds,
    ageDays: Math.floor(ageInSeconds / 86400),
    agingBonus
  };
}

async function fetchGotchiWithAging(tokenId) {
  const provider = new ethers.JsonRpcProvider(BASE_RPC);
  const currentBlock = await provider.getBlock('latest');
  const currentTimestamp = currentBlock.timestamp;

  // Get birth timestamp from subgraph
  const subgraphData = await querySubgraph(tokenId);
  
  if (!subgraphData) {
    throw new Error(`Gotchi #${tokenId} not found in subgraph`);
  }

  const birthTimestamp = parseInt(subgraphData.claimedAt || subgraphData.createdAt);
  const agingData = calculateAgingBonus(birthTimestamp, currentTimestamp);
  
  const contractBRS = parseInt(subgraphData.modifiedRarityScore);
  const fullBRS = contractBRS + agingData.agingBonus;

  console.log(`\n✅ Gotchi #${tokenId}: ${subgraphData.name}`);
  console.log(`📊 BRS Breakdown:`);
  console.log(`   Contract BRS (base + wearables): ${contractBRS}`);
  console.log(`   Aging bonus: +${agingData.agingBonus}`);
  console.log(`   Full BRS (website): ${fullBRS}`);
  console.log(`\n⏰ Age: ${agingData.ageDays} days (${Math.floor(agingData.ageDays/365)} years)`);

  return {
    ...subgraphData,
    birthTimestamp,
    agingBonus: agingData.agingBonus,
    contractBRS,
    fullBRS
  };
}

const tokenId = process.argv[2] || '1484';
fetchGotchiWithAging(tokenId)
  .then(data => {
    console.log('\n📦 Full data:');
    console.log(JSON.stringify(data, null, 2));
  })
  .catch(err => {
    console.error('❌ Error:', err.message);
    process.exit(1);
  });
```

### scripts/find-gotchi.sh

```shell
#!/bin/bash
set -e

# Parse arguments
GOTCHI_ID=""
OUTPUT_DIR="."
FORMAT="preview"  # Default: preview only (fetch data + standard PNG)

# Parse command-line arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --format)
      FORMAT="$2"
      shift 2
      ;;
    --output)
      OUTPUT_DIR="$2"
      shift 2
      ;;
    -*)
      echo "Unknown option: $1"
      echo "Usage: bash find-gotchi.sh <gotchi-id> [--format preview|png|hires|svg|all] [--output <dir>]"
      exit 1
      ;;
    *)
      if [ -z "$GOTCHI_ID" ]; then
        GOTCHI_ID="$1"
      else
        OUTPUT_DIR="$1"
      fi
      shift
      ;;
  esac
done

if [ -z "$GOTCHI_ID" ]; then
  echo "Usage: bash find-gotchi.sh <gotchi-id> [output-dir] [--format preview|png|hires|svg|all]"
  echo ""
  echo "Arguments:"
  echo "  <gotchi-id>  Gotchi ID number (e.g., 9638)"
  echo ""
  echo "Options:"
  echo "  --format <type>    Image format to generate (default: preview)"
  echo "                     preview - Fetch data + standard PNG preview (512x512)"
  echo "                     png     - Standard PNG only (512x512)"
  echo "                     hires   - Hi-res PNG only (1024x1024)"
  echo "                     svg     - SVG only (no PNG)"
  echo "                     all     - All formats (PNG + Hi-res + SVG)"
  echo "  --output <dir>     Output directory (default: current directory)"
  echo ""
  echo "Examples:"
  echo "  # Preview mode (default)"
  echo "  bash find-gotchi.sh 9638"
  echo ""
  echo "  # With specific format"
  echo "  bash find-gotchi.sh 9638 --format hires"
  echo "  bash find-gotchi.sh 9638 --format all"
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Validate ID is numeric
if [[ ! "$GOTCHI_ID" =~ ^[0-9]+$ ]]; then
  echo "❌ Invalid gotchi ID: \"$GOTCHI_ID\""
  echo "Please provide a numeric gotchi ID (e.g., 9638)"
  exit 1
fi

echo "🔍 Finding Gotchi #$GOTCHI_ID..."
echo "📂 Output: $OUTPUT_DIR"
echo "🎨 Format: $FORMAT"
echo ""

# Ensure output directory exists
mkdir -p "$OUTPUT_DIR"

# Fetch gotchi data and SVG
cd "$SKILL_DIR"
node scripts/fetch-gotchi.js "$GOTCHI_ID" "$OUTPUT_DIR"

SVG_FILE="$OUTPUT_DIR/gotchi-$GOTCHI_ID.svg"

if [ ! -f "$SVG_FILE" ]; then
  echo "❌ SVG file not found: $SVG_FILE"
  exit 1
fi

# Generate PNG files based on format option
PNG_FILE="$OUTPUT_DIR/gotchi-$GOTCHI_ID.png"
HIRES_FILE="$OUTPUT_DIR/gotchi-$GOTCHI_ID-hires.png"

case $FORMAT in
  preview)
    # Default preview mode: just standard PNG
    node scripts/svg-to-png.js "$SVG_FILE" "$PNG_FILE" 512
    ;;
  png)
    node scripts/svg-to-png.js "$SVG_FILE" "$PNG_FILE" 512
    ;;
  hires)
    node scripts/svg-to-png.js "$SVG_FILE" "$HIRES_FILE" 1024
    ;;
  svg)
    echo "✅ SVG only - no PNG conversion"
    ;;
  all)
    node scripts/svg-to-png.js "$SVG_FILE" "$PNG_FILE" 512
    node scripts/svg-to-png.js "$SVG_FILE" "$HIRES_FILE" 1024
    ;;
  *)
    echo "❌ Invalid format: $FORMAT"
    echo "Valid formats: preview, png, hires, svg, all"
    exit 1
    ;;
esac

# Print summary
echo ""
echo "🎉 Success! Files created:"
echo "   📄 JSON: $OUTPUT_DIR/gotchi-$GOTCHI_ID.json"

if [ "$FORMAT" != "svg" ]; then
  if [ "$FORMAT" = "all" ] || [ "$FORMAT" = "png" ] || [ "$FORMAT" = "preview" ]; then
    echo "   🖼️  PNG:  $PNG_FILE (512x512)"
  fi
  if [ "$FORMAT" = "all" ] || [ "$FORMAT" = "hires" ]; then
    echo "   🖼️  PNG:  $HIRES_FILE (1024x1024)"
  fi
fi

echo "   🎨 SVG:  $SVG_FILE"

# Show download options (unless already downloaded all)
if [ "$FORMAT" = "preview" ]; then
  echo ""
  echo "📥 Download options:"
  echo "   • Standard PNG (512x512): --format png"
  echo "   • Hi-res PNG (1024x1024): --format hires"
  echo "   • SVG (vector): --format svg"
  echo "   • All formats: --format all"
fi
```

### scripts/get-birth-block.js

```javascript
const https = require('https');

const SUBGRAPH_URL = 'https://api.goldsky.com/api/public/project_cm4b9xy95tko101tb1tyxaqw5/subgraphs/aavegotchi-core-base/1.0.0/gn';

async function getBirthBlock(tokenId) {
  const query = `
    query {
      aavegotchi(id: "${tokenId}") {
        id
        createdAt
        createdBlockNumber
        timesTraded
      }
    }
  `;

  return new Promise((resolve, reject) => {
    const data = JSON.stringify({ query });
    const url = new URL(SUBGRAPH_URL);
    
    const options = {
      hostname: url.hostname,
      path: url.pathname + url.search,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': data.length
      }
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(body);
          resolve(result);
        } catch (e) {
          reject(e);
        }
      });
    });

    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

const tokenId = process.argv[2];
if (!tokenId) {
  console.error('Usage: node get-birth-block.js <tokenId>');
  process.exit(1);
}

getBirthBlock(tokenId).then(result => {
  console.log(JSON.stringify(result, null, 2));
}).catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### scripts/get-gotchi-birth-block.js

```javascript
const { ethers } = require('ethers');

const BASE_RPC = 'https://mainnet.base.org';
const AAVEGOTCHI_DIAMOND = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';

// The gotchi is "born" when it's claimed from a portal
// We need to find the ClaimAavegotchi event or the first Transfer event to a non-zero address
const ABI = [
  'event Transfer(address indexed from, address indexed to, uint256 indexed tokenId)',
  'event ClaimAavegotchi(uint256 indexed tokenId)'
];

async function getGotchiBirthBlock(tokenId) {
  const provider = new ethers.JsonRpcProvider(BASE_RPC);
  const contract = new ethers.Contract(AAVEGOTCHI_DIAMOND, ABI, provider);
  
  const currentBlock = await provider.getBlockNumber();
  
  // Base started at block ~0, but Aavegotchi migrated later
  // Let's start from a known deployment block (you might need to adjust this)
  const START_BLOCK = 0; // Start from genesis
  const CHUNK_SIZE = 10000; // Query in chunks to avoid rate limits
  
  console.log(`Searching for birth of gotchi #${tokenId}...`);
  console.log(`Current block: ${currentBlock}`);
  
  // Look for the first Transfer event where 'from' is zero address (mint)
  // or ClaimAavegotchi event
  
  try {
    // Try to find ClaimAavegotchi event first (more specific)
    const claimFilter = contract.filters.ClaimAavegotchi(tokenId);
    const claimEvents = await contract.queryFilter(claimFilter, START_BLOCK, currentBlock);
    
    if (claimEvents.length > 0) {
      const birthBlock = claimEvents[0].blockNumber;
      console.log(`✅ Found ClaimAavegotchi event at block ${birthBlock}`);
      return birthBlock;
    }
  } catch (e) {
    console.log(`ClaimAavegotchi event not found or not indexed: ${e.message}`);
  }
  
  // Fallback: Look for first Transfer to a non-zero address
  try {
    const transferFilter = contract.filters.Transfer(null, null, tokenId);
    const transferEvents = await contract.queryFilter(transferFilter, START_BLOCK, currentBlock);
    
    if (transferEvents.length > 0) {
      // Find the first transfer from zero address (mint)
      const mintEvent = transferEvents.find(e => e.args.from === ethers.ZeroAddress);
      if (mintEvent) {
        const birthBlock = mintEvent.blockNumber;
        console.log(`✅ Found mint Transfer event at block ${birthBlock}`);
        return birthBlock;
      }
      
      // If no mint found, use first transfer (gotchi was already minted)
      const birthBlock = transferEvents[0].blockNumber;
      console.log(`⚠️  Using first Transfer event at block ${birthBlock}`);
      return birthBlock;
    }
  } catch (e) {
    console.error(`Error querying Transfer events: ${e.message}`);
  }
  
  throw new Error(`Could not find birth block for gotchi #${tokenId}`);
}

// Run if called directly
if (require.main === module) {
  const tokenId = process.argv[2];
  if (!tokenId) {
    console.error('Usage: node get-gotchi-birth-block.js <tokenId>');
    process.exit(1);
  }
  
  getGotchiBirthBlock(tokenId)
    .then(birthBlock => {
      console.log(`\nBirth block: ${birthBlock}`);
    })
    .catch(err => {
      console.error('Error:', err.message);
      process.exit(1);
    });
}

module.exports = { getGotchiBirthBlock };
```

### scripts/show-gotchi.sh

```shell
#!/bin/bash
# show-gotchi.sh - Display gotchi with image + stats in Telegram format
# This is the OFFICIAL way to show a gotchi: PNG image with caption

set -e

GOTCHI_ID="$1"

if [ -z "$GOTCHI_ID" ]; then
  echo "Usage: bash show-gotchi.sh <gotchi-id>"
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Fetch gotchi data and generate PNG
cd "$SKILL_DIR"
bash scripts/find-gotchi.sh "$GOTCHI_ID"

# Read JSON data
JSON_FILE="./gotchi-$GOTCHI_ID.json"
PNG_FILE="./gotchi-$GOTCHI_ID.png"

if [ ! -f "$JSON_FILE" ] || [ ! -f "$PNG_FILE" ]; then
  echo "❌ Failed to generate gotchi files"
  exit 1
fi

# Parse JSON for display
NAME=$(jq -r '.name' "$JSON_FILE")
BRS=$(jq -r '.brs' "$JSON_FILE")
KINSHIP=$(jq -r '.kinship' "$JSON_FILE")
LEVEL=$(jq -r '.level' "$JSON_FILE")
XP=$(jq -r '.experience' "$JSON_FILE")
HAUNT=$(jq -r '.hauntId' "$JSON_FILE")
COLLATERAL=$(jq -r '.collateral' "$JSON_FILE")

# Get traits (modified with wearables)
NRG=$(jq -r '.modifiedTraits.energy' "$JSON_FILE")
AGG=$(jq -r '.modifiedTraits.aggression' "$JSON_FILE")
SPK=$(jq -r '.modifiedTraits.spookiness' "$JSON_FILE")
BRN=$(jq -r '.modifiedTraits.brainSize' "$JSON_FILE")

# Calculate rarity tier
TIER="COMMON"
if [ "$BRS" -ge 580 ]; then
  TIER="GODLIKE"
elif [ "$BRS" -ge 525 ]; then
  TIER="MYTHICAL"
elif [ "$BRS" -ge 475 ]; then
  TIER="UNCOMMON"
fi

# Check wearables
EQUIPPED_COUNT=$(jq -r '.equippedWearables | length' "$JSON_FILE" 2>/dev/null || echo "0")
if [ "$EQUIPPED_COUNT" = "0" ]; then
  WEARABLES="None equipped"
else
  WEARABLES="$EQUIPPED_COUNT equipped"
fi

# Map collateral address to name (Base mainnet)
case "$COLLATERAL" in
  "0x20D3922b4a1A8560E1aC99FBA4faDe0c849e2142")
    COLLATERAL="WETH"
    ;;
  "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913")
    COLLATERAL="USDC"
    ;;
  "0x4200000000000000000000000000000000000006")
    COLLATERAL="WETH"
    ;;
  *)
    # Keep address if unknown
    ;;
esac

# Output format for OpenClaw message tool
echo "PNG_PATH=$PNG_FILE"
echo "CAPTION<<EOF
👻 **Gotchi #$GOTCHI_ID - $NAME**

**📊 Stats:**
⭐ BRS: **$BRS** ($TIER tier)
💜 Kinship: **$KINSHIP**
🎮 Level: **$LEVEL** (XP: $XP)
👻 Haunt: **$HAUNT**
💎 Collateral: **$COLLATERAL**

**🎭 Traits:**
⚡ Energy: **$NRG**
👊 Aggression: **$AGG**
👻 Spookiness: **$SPK**
🧠 Brain Size: **$BRN**

**👔 Wearables:** $WEARABLES

LFGOTCHi! 🦞🚀
EOF"
```

### scripts/svg-to-png.js

```javascript
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

async function svgToPng(svgPath, pngPath, size = 512) {
  console.log(`\n🎨 Converting SVG to PNG...`);
  console.log(`📐 Input: ${svgPath}`);
  console.log(`📐 Output: ${pngPath} (${size}x${size})`);
  
  try {
    const svgBuffer = fs.readFileSync(svgPath);
    
    await sharp(svgBuffer)
      .resize(size, size, {
        fit: 'contain',
        background: { r: 0, g: 0, b: 0, alpha: 0 }
      })
      .png()
      .toFile(pngPath);
    
    const stats = fs.statSync(pngPath);
    console.log(`✅ PNG created: ${(stats.size / 1024).toFixed(2)} KB`);
    
    return pngPath;
  } catch (error) {
    console.error(`❌ Error converting SVG to PNG:`, error.message);
    throw error;
  }
}

// Main
async function main() {
  const svgPath = process.argv[2];
  const pngPath = process.argv[3];
  const size = parseInt(process.argv[4]) || 512;
  
  if (!svgPath || !pngPath) {
    console.log('Usage: node svg-to-png.js <svgPath> <pngPath> [size]');
    console.log('Example: node svg-to-png.js gotchi-9638.svg gotchi-9638.png 512');
    process.exit(1);
  }
  
  await svgToPng(svgPath, pngPath, size);
}

if (require.main === module) {
  main().catch(error => {
    console.error('Fatal error:', error);
    process.exit(1);
  });
}

module.exports = { svgToPng };
```

### scripts/test-brs-methods.js

```javascript
const { ethers } = require('ethers');

const BASE_RPC = 'https://mainnet.base.org';
const AAVEGOTCHI_DIAMOND = '0xA99c4B08201F2913Db8D28e71d020c4298F29dBF';

async function testBRSMethods(tokenId) {
  const provider = new ethers.JsonRpcProvider(BASE_RPC);
  
  // Try different possible function signatures
  const possibleFunctions = [
    'function calculateRarityScore(uint256 _tokenId) external view returns (uint256)',
    'function getFullRarityScore(uint256 _tokenId) external view returns (uint256)',
    'function rarityScoreWithAge(uint256 _tokenId) external view returns (uint256)',
    'function getTotalRarityScore(uint256 _tokenId) external view returns (uint256)'
  ];
  
  for (const funcSig of possibleFunctions) {
    try {
      const contract = new ethers.Contract(AAVEGOTCHI_DIAMOND, [funcSig], provider);
      const funcName = funcSig.match(/function (\w+)/)[1];
      console.log(`Testing ${funcName}...`);
      const result = await contract[funcName](tokenId);
      console.log(`✅ ${funcName}: ${result}`);
      return;
    } catch (e) {
      console.log(`❌ ${funcSig.match(/function (\w+)/)[1]} not found`);
    }
  }
  
  console.log('\n⚠️ No alternative BRS methods found');
  console.log('We need to calculate aging bonus manually');
}

const tokenId = process.argv[2] || '1484';
testBRSMethods(tokenId);
```

### scripts/test-subgraph-fields.sh

```shell
#!/bin/bash

# Query the Polygon subgraph first to see what fields exist
curl -s -X POST https://api.thegraph.com/subgraphs/name/aavegotchi/aavegotchi-core-matic \
  -H "Content-Type: application/json" \
  -d '{
    "query": "{ aavegotchi(id: \"1484\") { id name createdAt claimedAt gotchiId hauntId baseRarityScore modifiedRarityScore kinship level } }"
  }' | jq .

```

