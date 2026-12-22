---
name: birdfolio
description: >
  Bird identification, life list tracking, and trading card generation.
  Use this skill when the user: sends a bird photo to identify, says "set up
  my Birdfolio" or "set my region", asks "how's my checklist", asks "Birdfolio
  progress", asks "how many birds have I found", asks "show my Birdfolio" or
  "show my life list", asks "what's my rarest bird", or asks "tell me about
  [bird species]". Handles everything from first-time setup through ongoing
  life list tracking and visual trading card generation.
---

# Birdfolio

Birdfolio turns bird photos into a personal life list. Users photograph birds in the wild, send the photo to you, and you identify the species with Vision. You.com provides real-time rarity and regional data. Each sighting is logged to a life list with a Pokémon-inspired rarity tier (Common / Rare / Super Rare) and gets a visual trading card sent back via Telegram.

**Data lives in:** Railway PostgreSQL (via API) + local `birdfolio/` folder (cards, birds, config)
**Scripts live in:** `{baseDir}/scripts/`
**API:** `https://api-production-d0e2.up.railway.app` (also saved to `birdfolio/config.json` after init)
**Schema reference:** `{baseDir}/references/data-schema.md`
**Search queries:** `{baseDir}/references/you-search-queries.md`

> **Note on --workspace & --api-url:** Every data script accepts `--workspace` (absolute path to `birdfolio/`) and `--api-url` (API base URL). After `init_birdfolio.py` runs, both the API URL and Telegram ID are saved to `birdfolio/config.json` and read automatically — subsequent scripts only need `--workspace`.
>
> **Telegram ID:** Read from the inbound message metadata (`sender_id`). Pass as `--telegram-id` to `init_birdfolio.py` on first setup.

---

## 1. Setup Flow

**Trigger:** User says "Set up my Birdfolio", "set my region", or sends a photo before setup exists.

**Check first:** If `birdfolio/config.json` exists in your workspace, setup is already done — skip to the relevant flow.

**Steps:**

1. Ask: *"What's your home region? (e.g. California, Texas, United Kingdom)"*

2. Run to create the workspace folder structure and register the user in the API:
   ```
   exec: python {baseDir}/scripts/init_birdfolio.py \
     --telegram-id {senderTelegramId} \
     --region "{region}" \
     --api-url "https://api-production-d0e2.up.railway.app" \
     --workspace <absolute path to birdfolio/ in your workspace>
   ```

3. Search You.com (run all three):
   ```
   "{region} most common backyard birds eBird species list"
   "{region} uncommon seasonal rare birds eBird checklist"
   "{region} rare vagrant endangered birds eBird"
   ```

4. From results, build a checklist with **10 common, 5 rare, 1 super rare** species. Use classification signals from `{baseDir}/references/you-search-queries.md`.

5. Write the populated checklist to `birdfolio/checklist.json` in your workspace:
   ```json
   {
     "{region}": {
       "common": [
         { "species": "American Robin", "slug": "american-robin", "found": false, "dateFound": null }
       ],
       "rare": [...],
       "superRare": [...]
     }
   }
   ```

6. Reply with a welcome message and checklist preview:
   ```
   🦅 Birdfolio is set up for {region}!

   Your checklist:
   Common (10):  American Robin, House Sparrow, ...
   Rare (5):     Great Blue Heron, ...
   Super Rare:   California Condor

   Send me a bird photo to start collecting!
   ```

---

## 2. Bird Identification Flow

**Trigger:** User sends a photo.

> **Getting the photo file path:** When a user sends a photo via Telegram, OpenClaw downloads it and makes the local file path available in the message attachment metadata. Capture this path — you'll need it for card generation in Step 5. If OpenClaw provides the image inline without a path, use `exec` to find the most recently downloaded file in OpenClaw's temp/media folder, or check `%APPDATA%\openclaw\media\` on Windows. Save the photo to `birdfolio/birds/{slug}-{timestamp}.jpg` for permanent storage:
> ```
> exec: copy "<attachment path>" "birdfolio/birds/<slug>-<timestamp>.jpg"
> ```

### Step 1 — Identify with Vision

The submitted photo is directly visible in your context. Analyze it (or use the `image` tool if it's not inline):
```
Identify the bird species in this photo. Return JSON only:
{
  "commonName": "...",
  "scientificName": "...",
  "confidence": "high|medium|low",
  "features": ["visible feature 1", "visible feature 2"]
}
```

**Rarity rules:**
- Bird IS on the checklist → use its tier: `common`, `rare`, or `superRare`
- Bird is NOT on the checklist → use `bonus` (shows a neutral "Bonus Find" badge, no rarity assigned)

**Confidence rules:**
- `"high"` → proceed automatically, no confirmation needed
- `"medium"` → ask: *"I think this might be a [species] — based on [features]. Does that look right to you?"* → wait for confirmation before continuing
- `"low"` → reply: *"This photo isn't clear enough for me to be confident. Could you send a clearer shot?"* → stop, do not log anything

### Step 2 — Rarity lookup

Search You.com:
```
"{commonName} {homeRegion} eBird frequency how common rare"
```

Classify using these signals:
| Tier | Script value | Signals |
|------|-------------|---------|
| Common 🟢 | `common` | "abundant", "widespread", "year-round resident", >50% of checklists |
| Rare 🟡 | `rare` | "uncommon", "seasonal", "migratory", "occasional", 5–50% of checklists |
| Super Rare 🔴 | `superRare` | "rare", "vagrant", "accidental", "endangered", <5% of checklists |

When unsure → default to **`rare`**. Always use the script value (e.g. `superRare`, not `Super Rare`) when passing `--rarity` to any script.

### Step 3 — Get a fun fact

Search You.com:
```
"{commonName} bird interesting facts habitat behavior"
```

Extract one punchy fact (1–2 sentences).

### Step 4 — Log the sighting

Save the sighting to `birdfolio/lifeList.json` in your workspace:
```
exec: python {baseDir}/scripts/log_sighting.py \
  --species "{commonName}" \
  --scientific-name "{scientificName}" \
  --rarity "{rarity}" \
  --region "{homeRegion}" \
  --notes "" \
  --workspace <absolute path to birdfolio/ in your workspace>
```

Capture from output: `isLifer`, `totalSightings`, `totalSpecies`.

### Step 5 — Update checklist

Mark the species as found in `birdfolio/checklist.json`:
```
exec: python {baseDir}/scripts/update_checklist.py \
  --species "{commonName}" \
  --region "{homeRegion}" \
  --workspace <absolute path to birdfolio/ in your workspace>
```

### Step 6 — Generate trading card

The card is a two-column design: the user's photo fills the left panel (280px), a solid dark info panel sits on the right. **Always use the user's actual submitted photo** — not a stock image.

**Step 6a — Detect bird position with Vision:**
Use the `image` tool on the submitted photo:
> "Where is the bird positioned horizontally in this photo? Give me approximately what percentage from the left edge the bird's center is (0–100)."

Convert the answer to a CSS value: `"40% center"`, `"60% center"`, `"center center"`, etc. Use this as `--object-position`.

**Step 6b — Generate the card HTML with the embedded photo:**
```
exec: python {baseDir}/scripts/generate_card.py \
  --species "{commonName}" \
  --scientific-name "{scientificName}" \
  --rarity "{rarity}" \
  --region "{homeRegion}" \
  --date "{YYYY-MM-DD}" \
  --fun-fact "{funFact}" \
  --image-path "<absolute path to submitted photo>" \
  --object-position "{objectPosition}" \
  --life-count {totalSpecies} \
  --workspace <absolute path to birdfolio/ in your workspace>
```

`--image-path` embeds the user's actual photo as base64 directly into the HTML. No separate embed step needed.

**Fallback if photo path is unavailable:** omit `--image-path` and pass `--image-url "<stock photo URL>"` instead (find a URL via You.com: `"{commonName} bird photo wildlife"`).

Capture `cardPath` from output.

**Step 6c — Screenshot, save, upload, and send:**
Run the screenshot script to render the card at 600×400 and save a PNG:
```
exec: node {baseDir}/scripts/screenshot_card.js "<cardPath>"
```
Capture `pngPath` from output.

Upload to Cloudflare R2 and get a public URL:
```
exec: python {baseDir}/scripts/upload_card.py "<pngPath>"
```
Capture `url` from output.

Update the sighting's card URL in the API (use the `id` from the log_sighting output):
```
PATCH /users/{telegram_id}/sightings/{sighting_id}/card
Body: {"card_png_url": "<url>"}
```

Send the PNG via Telegram:
```
message(action="send", media="<pngPath>")
```

### Step 7 — Reply

- If `isLifer` is true:
  *"🎉 New lifer! That's your first ever [commonName]! Bird #[totalSpecies] in your Birdfolio."*

  **If `totalSpecies == 1` (this is their very first bird ever):** also send their personal PWA link:
  *"🦅 Your Birdfolio is live! Bookmark this link to see your life list:
  https://birdfolio.tonbistudio.com/app/[telegram_id]"*

  The `telegram_id` is the sender's Telegram ID from the inbound message metadata (`sender_id`). This is also stored in `birdfolio/config.json` after init.

- Otherwise:
  *"[commonName] spotted! You've now seen [N] species in your Birdfolio."*

Include: rarity badge emoji, the fun fact, checklist status (if species was on checklist, mention it).

**Fallback if screenshot fails:** Send a formatted text card:
```
🦅 [RARITY_EMOJI] [Common Name]
Scientific: [Scientific Name]
Region: [Region] | Spotted: [Date]
Rarity: [Rarity]
💡 [Fun Fact]
Bird #[N] in your Birdfolio
```

---

## 3. Checklist & Stats

**Trigger:** "How's my checklist?", "Birdfolio progress", "How many birds have I found?"

```
exec: python {baseDir}/scripts/get_stats.py \
  --workspace <absolute path to birdfolio/ in your workspace>
```

Format response using `checklistProgress` from output:

```
📋 {region} Checklist

Common     ✅✅✅⬜⬜⬜⬜⬜⬜⬜  3/10
Rare       ✅⬜⬜⬜⬜              1/5
Super Rare ⬜                      0/1

🐦 {totalSpecies} species | {totalSightings} total sightings
📍 Last spotted: {mostRecentSighting.commonName} on {date}
🏆 Rarest find: {rarestBird.commonName} ({rarity})
```

Use ✅ for found, ⬜ for not found. One box per species.

**Optional visual checklist card:** Generate a visual HTML checklist card and screenshot it:
```
exec: python {baseDir}/scripts/generate_checklist_card.py \
  --workspace <absolute path to birdfolio/ in your workspace>
```
Then screenshot with `screenshot_card.js` and send the PNG.

---

## 4. Life List View

**Trigger:** "Show my Birdfolio", "Show my life list"

Read `birdfolio/lifeList.json` from your workspace.

Group lifers by rarity (Super Rare first, then Rare, then Common). Format as a text list or generate an HTML gallery, save it to `birdfolio/my-birdfolio.html` in your workspace, and screenshot it.

---

## 5. Species Lookup (no logging)

**Trigger:** "Tell me about [species]"

Search You.com:
```
"{species} bird facts habitat range behavior diet"
"{species} bird {homeRegion} eBird frequency resident or migratory"
```

Return a conversational summary. Do **not** log a sighting or generate a card.

---

## 6. Rarest Bird

**Trigger:** "What's my rarest bird?", "Show my best find"

```
exec: python {baseDir}/scripts/get_stats.py \
  --workspace <absolute path to birdfolio/ in your workspace>
```

Read `rarestBird` from output and reply with species name, rarity, date spotted, and region.

---

## Quick Reference

| Script | Key args | Returns |
|--------|----------|---------|
| `init_birdfolio.py` | `--telegram-id`, `--region`, `--api-url`, `--workspace` | `{status, workspace, files_created, next}` |
| `log_sighting.py` | `--species`, `--scientific-name`, `--rarity`, `--region`, `--date`, `--workspace` | `{status, sighting, isLifer, totalSightings, totalSpecies}` |
| `update_checklist.py` | `--species`, `--region`, `--workspace` | `{status, tier, dateFound}` or `{status: not_on_checklist}` |
| `get_stats.py` | `--workspace` | `{totalSightings, totalSpecies, checklistProgress, mostRecentSighting, rarestBird}` |
| `generate_card.py` | `--species`, `--scientific-name`, `--rarity`, `--region`, `--date`, `--fun-fact`, `--image-path` (preferred) OR `--image-url`, `--object-position`, `--life-count`, `--workspace` | `{status, cardPath, filename}` |
| `generate_checklist_card.py` | `--workspace` | `{status, cardPath}` — visual HTML checklist card |
| `screenshot_card.js` | `<cardPath>` `[outputPath]` | `{status, pngPath}` — saves PNG to `birdfolio/cards/` |
| `upload_card.py` | `<pngPath>` `[--secrets path]` | `{status, url}` — uploads to R2, returns public URL |

All Python scripts output JSON to stdout. Always pass absolute `--workspace` path.
`screenshot_card.js` uses OpenClaw's bundled `playwright-core` + system Chrome/Edge (no separate install needed).


## [Additional Markdown]

### references/data-schema.md

# Birdfolio — Data Schemas

All data lives in `{workspace}/birdfolio/`. File paths below are relative to that directory.

---

## config.json

Created by `init_birdfolio.py`. Updated by `log_sighting.py`.

```json
{
  "version": 1,
  "setupDate": "2026-02-20",
  "homeRegion": "California",
  "regions": ["California"],
  "totalSightings": 12,
  "totalSpecies": 8
}
```

| Field | Type | Description |
|-------|------|-------------|
| `version` | int | Schema version (always 1 for v1) |
| `setupDate` | string | ISO date when Birdfolio was set up |
| `homeRegion` | string | User's primary region |
| `regions` | string[] | All regions (v1: single-element array) |
| `totalSightings` | int | Running count of all logged sightings |
| `totalSpecies` | int | Count of unique species (lifers only) |

---

## checklist.json

Created by `init_birdfolio.py` (empty stubs). **Populated by the agent** using `write_file` after You.com search.
Updated by `update_checklist.py` when a sighting is logged.

```json
{
  "California": {
    "common": [
      { "species": "American Robin",  "slug": "american-robin",  "found": false, "dateFound": null },
      { "species": "House Sparrow",   "slug": "house-sparrow",   "found": true,  "dateFound": "2026-02-20" },
      { "species": "Anna's Hummingbird", "slug": "annas-hummingbird", "found": false, "dateFound": null }
    ],
    "rare": [
      { "species": "Great Blue Heron", "slug": "great-blue-heron", "found": false, "dateFound": null }
    ],
    "superRare": [
      { "species": "California Condor", "slug": "california-condor", "found": false, "dateFound": null }
    ]
  }
}
```

**Checklist counts per region:**
- `common`: 10 species
- `rare`: 5 species
- `superRare`: 1 species

| Field | Type | Description |
|-------|------|-------------|
| `species` | string | Common name (must match exactly for `update_checklist.py`) |
| `slug` | string | Lowercase hyphenated name for file paths |
| `found` | bool | Whether the user has spotted this species |
| `dateFound` | string\|null | ISO date when found, or null |

---

## lifeList.json

Appended by `log_sighting.py`. Read by `get_stats.py`.

```json
[
  {
    "id": "sighting-001",
    "commonName": "American Robin",
    "scientificName": "Turdus migratorius",
    "slug": "american-robin",
    "rarity": "common",
    "region": "California",
    "date": "2026-02-20T14:32:00+00:00",
    "isLifer": true,
    "notes": "Spotted in backyard eating berries",
    "cardSent": false
  }
]
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Sequential ID (`sighting-001`, `sighting-002`, …) |
| `commonName` | string | Common name of the species |
| `scientificName` | string | Latin binomial |
| `slug` | string | Lowercase hyphenated name |
| `rarity` | string | `"common"`, `"rare"`, or `"superRare"` |
| `region` | string | Region where spotted |
| `date` | string | ISO 8601 datetime (UTC) |
| `isLifer` | bool | `true` if first ever sighting of this species |
| `notes` | string | Optional observer notes |
| `cardSent` | bool | Whether a trading card was generated (agent can update) |

---

## birds/{slug}.json  *(optional)*

The agent may write per-species detail files here for caching You.com results.

```json
{
  "commonName": "American Robin",
  "scientificName": "Turdus migratorius",
  "slug": "american-robin",
  "rarity": "common",
  "region": "California",
  "funFact": "American Robins can produce up to three broods per year.",
  "habitat": "Gardens, parks, woodlands",
  "range": "Year-round across most of North America",
  "imageUrl": "https://example.com/robin.jpg",
  "lastUpdated": "2026-02-20"
}
```

---

## cards/{slug}-{timestamp}.png

Screenshot of the card, saved automatically by `screenshot_card.js` alongside the HTML.
Path format: `{workspace}/birdfolio/cards/american-robin-20260220143200.png`

---

## cards/{slug}-{timestamp}.html

Generated by `generate_card.py`. Self-contained HTML with embedded base64 image.
Path format: `{workspace}/birdfolio/cards/american-robin-20260220143200.html`

The agent screenshots this file via `screenshot_card.js`, which saves a PNG alongside the HTML and returns `{pngPath}`. Send the PNG via the `message` tool.

### references/you-search-queries.md

# Birdfolio — You.com Search Query Templates

These query patterns are proven to return useful results from You.com for bird data.
Replace `[REGION]`, `[SPECIES]`, and `[SEASON]` with actual values.

---

## Setup — Building the Regional Checklist

Use these queries when setting up Birdfolio to fetch 10 common + 5 rare + 1 super rare species.

```
[REGION] most common backyard birds eBird species list
[REGION] common birds year-round residents eBird checklist
[REGION] top 10 birds beginners eBird frequency
[REGION] uncommon seasonal birds eBird rare sightings
[REGION] rare vagrant endangered birds [REGION] eBird
```

**Parsing guidance:**
- Common: species listed as "abundant", "widespread", "year-round resident"
- Rare: species listed as "seasonal", "migratory", "uncommon"
- Super Rare: species listed as "endangered", "vagrant", "accidental", "rarely seen"

**Target counts:** 10 common, 5 rare, 1 super rare per region.

---

## Bird Identification — Rarity Lookup

After Vision identifies the species, use this to classify rarity:

```
[SPECIES] [REGION] eBird frequency how common rare
[SPECIES] bird [REGION] rarity sighting frequency
```

**Classification signals:**

| Signal words | Tier |
|---|---|
| "abundant", "widespread", "year-round", "common resident", >50% of checklists | Common 🟢 |
| "uncommon", "seasonal", "migratory", "occasional", 5–50% of checklists | Rare 🟡 |
| "rare", "vagrant", "accidental", "endangered", "rarely seen", <5% of checklists | Super Rare 🔴 |

When ambiguous → default to **Rare**.

---

## Species Facts

Fetch 1–2 interesting facts for the trading card fun fact field:

```
[SPECIES] bird interesting facts habitat behavior
[SPECIES] bird facts range diet lifespan
```

**Extract:** One punchy fact, 1–2 sentences max. Avoid generic facts like "it is a bird."

---

## Bird Image Search

Fetch a photo URL for the trading card:

```
[SPECIES] bird photo wildlife
[SPECIES] bird Audubon photo
```

**Use:** The first usable image URL. Prefer naturalistic photos over cartoons/illustrations.
The `generate_card.py` script will download and embed the image as base64.

---

## Species Lookup (no logging)

When user asks "Tell me about [species]" without sending a photo:

```
[SPECIES] bird facts habitat range behavior diet
[SPECIES] bird [REGION] eBird frequency resident or migratory
```

Return a conversational summary — do not log or generate a card.

---

## Rarest Bird Alert (optional)

```
rare bird sightings [REGION] this week eBird alerts
```

Use for proactive rare bird mentions if implementing v2 rarity alerts.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tonbistudio",
  "slug": "birdfolio",
  "displayName": "Birdfolio",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771462962922,
    "commit": "https://github.com/openclaw/skills/commit/e1b46381e0a4388175575ff9eeecc31d3963cb87"
  },
  "history": []
}
```

### assets/card-template.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=600">
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      width: 600px;
      height: 400px;
      background: #0a0f1e;
      font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
      overflow: hidden;
    }

    .card {
      width: 600px;
      height: 400px;
      display: flex;
      position: relative;
      overflow: hidden;
    }

    /* ── Left image panel ── */
    .image-panel {
      width: 280px;
      height: 400px;
      flex-shrink: 0;
      position: relative;
      overflow: hidden;
    }

    .bird-image {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: {{OBJECT_POSITION}};
    }

    /* Rarity glow at bottom of image */
    .image-glow {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      height: 80px;
      background: linear-gradient(to top, {{RARITY_COLOR}}30, transparent);
      pointer-events: none;
    }

    /* ── Right info panel — solid dark background ── */
    .info-panel {
      flex: 1;
      background: #0a0f1e;
      padding: 26px 24px 20px 20px;
      display: flex;
      flex-direction: column;
      position: relative;
      z-index: 1;
      border-left: 1px solid rgba(255,255,255,0.05);
    }

    /* Decorative dots on info panel */
    .info-panel::before {
      content: '';
      position: absolute;
      inset: 0;
      background-image: radial-gradient(circle, rgba(255,255,255,0.03) 1px, transparent 1px);
      background-size: 20px 20px;
      pointer-events: none;
    }

    /* ── Rarity badge ── */
    .rarity-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: {{RARITY_COLOR}};
      color: #fff;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 2px;
      text-transform: uppercase;
      padding: 4px 10px 4px 8px;
      border-radius: 3px;
      margin-bottom: 12px;
      width: fit-content;
      box-shadow: 0 2px 12px {{RARITY_COLOR}}60;
    }

    /* ── Species names ── */
    .common-name {
      font-size: 24px;
      font-weight: 900;
      color: #f1f5f9;
      line-height: 1.05;
      margin-bottom: 4px;
      letter-spacing: -0.5px;
    }

    .scientific-name {
      font-size: 11px;
      color: #64748b;
      font-style: italic;
      margin-bottom: 14px;
    }

    /* ── Accent line ── */
    .accent-line {
      width: 36px;
      height: 3px;
      background: {{RARITY_COLOR}};
      border-radius: 2px;
      margin-bottom: 14px;
      box-shadow: 0 0 8px {{RARITY_COLOR}}80;
    }

    /* ── Meta grid ── */
    .meta {
      display: flex;
      flex-direction: column;
      gap: 7px;
      margin-bottom: 14px;
    }

    .meta-row {
      display: flex;
      align-items: baseline;
      gap: 8px;
    }

    .meta-label {
      font-size: 9px;
      font-weight: 700;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: #334155;
      min-width: 52px;
    }

    .meta-value {
      font-size: 13px;
      font-weight: 500;
      color: #94a3b8;
    }

    /* ── Fun fact box ── */
    .fun-fact {
      flex: 1;
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-left: 3px solid {{RARITY_COLOR}};
      padding: 9px 12px;
      font-size: 11px;
      line-height: 1.55;
      color: #64748b;
      border-radius: 0 4px 4px 0;
    }

    /* ── Footer ── */
    .footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 14px;
      padding-top: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
    }

    .life-count {
      font-size: 10px;
      color: #334155;
      font-weight: 500;
      letter-spacing: 0.3px;
    }

    .birdfolio-logo {
      display: flex;
      align-items: center;
      gap: 5px;
      font-size: 11px;
      font-weight: 800;
      color: #334155;
      letter-spacing: 1.5px;
      text-transform: uppercase;
    }

    .logo-bird {
      font-size: 13px;
    }
  </style>
</head>
<body>
  <div class="card">

    <div class="image-panel">
      <img class="bird-image" src="{{BIRD_IMAGE_SRC}}" alt="{{COMMON_NAME}}">
      <div class="image-glow"></div>
    </div>

    <div class="info-panel">
      <div class="rarity-badge">{{RARITY_EMOJI}} {{RARITY}}</div>
      <div class="common-name">{{COMMON_NAME}}</div>
      <div class="scientific-name">{{SCIENTIFIC_NAME}}</div>
      <div class="accent-line"></div>

      <div class="meta">
        <div class="meta-row">
          <span class="meta-label">Region</span>
          <span class="meta-value">{{REGION}}</span>
        </div>
        <div class="meta-row">
          <span class="meta-label">Spotted</span>
          <span class="meta-value">{{DATE}}</span>
        </div>
      </div>

      <div class="fun-fact">{{FUN_FACT}}</div>

      <div class="footer">
        <span class="life-count">Bird #{{LIFE_COUNT}} in your collection</span>
        <span class="birdfolio-logo">
          <span class="logo-bird">&#x1F985;</span>
          Birdfolio
        </span>
      </div>
    </div>

  </div>
</body>
</html>
```

### scripts/generate_card.py

```python
#!/usr/bin/env python3
"""
generate_card.py — Generate an HTML bird trading card from the card template.

Fetches the bird image and embeds it as base64 for a fully self-contained card.
Saves card to {workspace}/cards/{slug}-{timestamp}.html and prints the path.

Usage:
  python generate_card.py \
    --species "American Robin" \
    --scientific-name "Turdus migratorius" \
    --rarity "common" \
    --region "California" \
    --date "2026-02-20" \
    --fun-fact "American Robins can produce up to three broods per year." \
    --image-url "https://example.com/robin.jpg" \
    --life-count 12 \
    [--slug "american-robin"] \
    [--workspace "./birdfolio"]

Output (JSON to stdout):
  {"status": "ok", "cardPath": "...", "slug": "...", "filename": "..."}
"""
import argparse
import base64
import json
import os
import sys
from datetime import datetime, timezone
from urllib.request import urlopen, Request
from urllib.error import URLError


RARITY_COLORS = {
    "common":    "#16a34a",
    "rare":      "#b45309",
    "superRare": "#dc2626",
    "bonus":     "#475569"
}
RARITY_LABELS = {
    "common":    "Common",
    "rare":      "Rare",
    "superRare": "Super Rare",
    "bonus":     "Bonus Find"
}
RARITY_EMOJIS = {
    "common":    "\U0001f7e2",   # 🟢
    "rare":      "\U0001f7e1",   # 🟡
    "superRare": "\U0001f534",   # 🔴
    "bonus":     "\u2728"        # ✨
}


def slugify(name):
    return name.lower().replace(" ", "-").replace("'", "").replace(".", "")


def fetch_image_as_data_uri(url):
    """Download image and return as data URI for embedding in HTML."""
    if not url:
        return ""
    try:
        req = Request(url, headers={"User-Agent": "Birdfolio/1.0"})
        with urlopen(req, timeout=10) as response:
            data = response.read()
            content_type = response.headers.get("Content-Type", "image/jpeg").split(";")[0].strip()
            b64 = base64.b64encode(data).decode("ascii")
            return f"data:{content_type};base64,{b64}"
    except (URLError, Exception):
        # Fall back to URL directly — canvas may still load it
        return url


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--species", required=True, help="Common name")
    parser.add_argument("--scientific-name", required=True, help="Scientific name")
    parser.add_argument("--rarity", required=True, choices=["common", "rare", "superRare", "bonus"])
    parser.add_argument("--region", required=True, help="Region where spotted")
    parser.add_argument("--date", required=True, help="Date spotted YYYY-MM-DD")
    parser.add_argument("--fun-fact", default="", help="One interesting fact about the species")
    parser.add_argument("--image-url", default="", help="Bird photo URL (use --image-path for local files)")
    parser.add_argument("--image-path", default="", help="Local path to bird photo (base64-embeds automatically)")
    parser.add_argument("--life-count", type=int, default=1, help="Bird number in life list")
    parser.add_argument("--object-position", default="center center", help="CSS object-position for bird photo (e.g. 40%% center)")
    parser.add_argument("--slug", default=None, help="URL slug (auto-generated if omitted)")
    parser.add_argument("--workspace", default="./birdfolio", help="Workspace directory")
    args = parser.parse_args()

    workspace = os.path.abspath(args.workspace)
    slug = args.slug or slugify(args.species)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")

    cards_dir = os.path.join(workspace, "cards")
    os.makedirs(cards_dir, exist_ok=True)

    # Locate template relative to this script: ../assets/card-template.html
    skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    template_path = os.path.join(skill_dir, "assets", "card-template.html")

    if not os.path.exists(template_path):
        print(json.dumps({"status": "error", "message": f"Template not found at {template_path}"}))
        sys.exit(1)

    with open(template_path, encoding="utf-8") as f:
        template = f.read()

    # Prefer local image path over URL
    if args.image_path and os.path.exists(args.image_path):
        with open(args.image_path, "rb") as f:
            data = f.read()
        import mimetypes
        mime = mimetypes.guess_type(args.image_path)[0] or "image/jpeg"
        b64 = base64.b64encode(data).decode("ascii")
        image_src = f"data:{mime};base64,{b64}"
    else:
        image_src = fetch_image_as_data_uri(args.image_url)

    replacements = {
        "{{COMMON_NAME}}":     args.species,
        "{{SCIENTIFIC_NAME}}": args.scientific_name,
        "{{RARITY}}":          RARITY_LABELS.get(args.rarity, "Common"),
        "{{RARITY_COLOR}}":    RARITY_COLORS.get(args.rarity, "#16a34a"),
        "{{RARITY_EMOJI}}":    RARITY_EMOJIS.get(args.rarity, "\U0001f7e2"),
        "{{REGION}}":          args.region,
        "{{DATE}}":            args.date,
        "{{FUN_FACT}}":        args.fun_fact,
        "{{BIRD_IMAGE_SRC}}":  image_src,
        "{{LIFE_COUNT}}":      str(args.life_count),
        "{{OBJECT_POSITION}}": args.object_position,
    }

    card_html = template
    for key, value in replacements.items():
        card_html = card_html.replace(key, value)

    card_filename = f"{slug}-{timestamp}.html"
    card_path = os.path.join(cards_dir, card_filename)

    with open(card_path, "w", encoding="utf-8") as f:
        f.write(card_html)

    print(json.dumps({
        "status": "ok",
        "cardPath": card_path,
        "slug": slug,
        "filename": card_filename
    }))


if __name__ == "__main__":
    main()
```

### scripts/generate_checklist_card.py

```python
#!/usr/bin/env python3
"""
generate_checklist_card.py — Generate a visual HTML checklist progress card.

Usage:
  python generate_checklist_card.py --region "Northern California" [--workspace ./birdfolio]

Output (JSON to stdout):
  {"status": "ok", "cardPath": "..."}
"""
import argparse, json, os, sys
from datetime import datetime, timezone

COMMON_COLOR   = "#16a34a"
RARE_COLOR     = "#b45309"
SUPER_RARE_COLOR = "#dc2626"

def pct(found, total):
    return int((found / total) * 100) if total else 0

def species_rows(species_list, color):
    rows = ""
    for s in species_list:
        check = "✅" if s["found"] else "⬜"
        date  = f'<span class="date">{s["dateFound"]}</span>' if s["found"] else ""
        rows += f'<div class="species-row {"found" if s["found"] else ""}">{check} {s["species"]}{date}</div>\n'
    return rows

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--region", required=True)
    parser.add_argument("--workspace", default="./birdfolio")
    args = parser.parse_args()

    workspace  = os.path.abspath(args.workspace)
    checklist_path = os.path.join(workspace, "checklist.json")
    config_path    = os.path.join(workspace, "config.json")
    cards_dir      = os.path.join(workspace, "cards")
    os.makedirs(cards_dir, exist_ok=True)

    with open(checklist_path) as f:
        checklist = json.load(f)
    with open(config_path) as f:
        config = json.load(f)

    region = args.region
    data   = checklist.get(region, {})
    common     = data.get("common", [])
    rare       = data.get("rare", [])
    super_rare = data.get("superRare", [])

    cf, ct = sum(1 for s in common if s["found"]), len(common)
    rf, rt = sum(1 for s in rare if s["found"]), len(rare)
    sf, st = sum(1 for s in super_rare if s["found"]), len(super_rare)
    total_found = cf + rf + sf
    total       = ct + rt + st

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 600px;
      background: #0a0f1e;
      font-family: 'Segoe UI', system-ui, sans-serif;
      padding: 28px;
      color: #f1f5f9;
    }}
    .header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 20px;
    }}
    .title {{ font-size: 22px; font-weight: 900; letter-spacing: -0.5px; }}
    .subtitle {{ font-size: 12px; color: #475569; margin-top: 3px; }}
    .logo {{ font-size: 11px; font-weight: 800; color: #334155; letter-spacing: 1.5px; text-transform: uppercase; }}

    .total-bar-wrap {{ margin-bottom: 24px; }}
    .total-label {{ font-size: 11px; color: #475569; margin-bottom: 6px; }}
    .total-count {{ font-size: 28px; font-weight: 900; color: #f1f5f9; }}
    .total-count span {{ font-size: 16px; color: #475569; font-weight: 400; }}
    .bar-track {{ background: #1e293b; border-radius: 4px; height: 6px; margin-top: 8px; }}
    .bar-fill {{ height: 6px; border-radius: 4px; transition: width 0.3s; }}

    .tier {{ margin-bottom: 20px; }}
    .tier-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    }}
    .tier-badge {{
      display: inline-flex; align-items: center; gap: 5px;
      font-size: 10px; font-weight: 800; letter-spacing: 2px;
      text-transform: uppercase; padding: 3px 8px;
      border-radius: 3px; color: #fff;
    }}
    .tier-progress {{ font-size: 12px; color: #475569; }}
    .species-row {{
      font-size: 12px; color: #475569;
      padding: 5px 0;
      border-bottom: 1px solid rgba(255,255,255,0.04);
      display: flex; align-items: center; gap: 6px;
    }}
    .species-row.found {{ color: #94a3b8; }}
    .date {{ font-size: 10px; color: #334155; margin-left: auto; }}

    .divider {{ border: none; border-top: 1px solid rgba(255,255,255,0.06); margin: 20px 0; }}
    .footer {{ font-size: 10px; color: #1e293b; text-align: right; margin-top: 16px; }}
  </style>
</head>
<body>
  <div class="header">
    <div>
      <div class="title">🦅 {region}</div>
      <div class="subtitle">Birdfolio Checklist · {datetime.now().strftime("%b %d, %Y")}</div>
    </div>
    <div class="logo">🦅 Birdfolio</div>
  </div>

  <div class="total-bar-wrap">
    <div class="total-label">TOTAL PROGRESS</div>
    <div class="total-count">{total_found} <span>/ {total} species</span></div>
    <div class="bar-track">
      <div class="bar-fill" style="width:{pct(total_found,total)}%; background: linear-gradient(to right, {COMMON_COLOR}, {RARE_COLOR});"></div>
    </div>
  </div>

  <hr class="divider">

  <div class="tier">
    <div class="tier-header">
      <span class="tier-badge" style="background:{COMMON_COLOR}">🟢 Common</span>
      <span class="tier-progress">{cf} / {ct}</span>
    </div>
    <div class="bar-track" style="margin-bottom:10px">
      <div class="bar-fill" style="width:{pct(cf,ct)}%; background:{COMMON_COLOR};"></div>
    </div>
    {species_rows(common, COMMON_COLOR)}
  </div>

  <div class="tier">
    <div class="tier-header">
      <span class="tier-badge" style="background:{RARE_COLOR}">🟡 Rare</span>
      <span class="tier-progress">{rf} / {rt}</span>
    </div>
    <div class="bar-track" style="margin-bottom:10px">
      <div class="bar-fill" style="width:{pct(rf,rt)}%; background:{RARE_COLOR};"></div>
    </div>
    {species_rows(rare, RARE_COLOR)}
  </div>

  <div class="tier">
    <div class="tier-header">
      <span class="tier-badge" style="background:{SUPER_RARE_COLOR}">🔴 Super Rare</span>
      <span class="tier-progress">{sf} / {st}</span>
    </div>
    <div class="bar-track" style="margin-bottom:10px">
      <div class="bar-fill" style="width:{pct(sf,st)}%; background:{SUPER_RARE_COLOR};"></div>
    </div>
    {species_rows(super_rare, SUPER_RARE_COLOR)}
  </div>

  <div class="footer">Generated by Birdfolio · {config.get("totalSpecies", 0)} lifers total</div>
</body>
</html>"""

    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    out_path = os.path.join(cards_dir, f"checklist-{ts}.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(json.dumps({"status": "ok", "cardPath": out_path}))

if __name__ == "__main__":
    main()
```

### scripts/get_stats.py

```python
#!/usr/bin/env python3
"""
get_stats.py — Fetch life list stats and checklist progress from the API.

Usage:
  python get_stats.py \
    --api-url "https://your-api.up.railway.app" \
    --workspace "./birdfolio"

Output (JSON to stdout):
  {
    "totalSightings": 5,
    "totalSpecies": 4,
    "checklistProgress": {
      "region": "Northern California",
      "common": {"found": 2, "total": 10, "species": [...]},
      "rare": {"found": 1, "total": 5, "species": [...]},
      "superRare": {"found": 0, "total": 1, "species": [...]}
    },
    "mostRecentSighting": {"commonName": "...", "date": "..."},
    "rarestBird": {"commonName": "...", "rarity": "...", "date": "..."}
  }
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error


def read_config(workspace):
    config_path = os.path.join(workspace, "config.json")
    if os.path.exists(config_path):
        with open(config_path) as f:
            return json.load(f)
    return {}


def api_get(base_url, path):
    req = urllib.request.Request(f"{base_url}{path}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-url", required=True)
    parser.add_argument("--workspace", default="./birdfolio")
    args = parser.parse_args()

    workspace = os.path.abspath(args.workspace)
    config = read_config(workspace)
    api_url = args.api_url or config.get("apiUrl", "")
    telegram_id = config.get("telegramId")

    if not telegram_id:
        print(json.dumps({"status": "error", "message": "No telegramId in config.json."}))
        sys.exit(1)

    try:
        stats = api_get(api_url, f"/users/{telegram_id}/stats")
        checklist = api_get(api_url, f"/users/{telegram_id}/checklist")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(json.dumps({"status": "error", "message": f"API error {e.code}: {body}"}))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        sys.exit(1)

    # Build checklist progress by tier
    tiers = {"common": [], "rare": [], "superRare": []}
    for item in checklist:
        tier = item.get("rarity_tier", "common")
        if tier in tiers:
            tiers[tier].append({
                "species": item["species"],
                "found": item["found"],
                "dateFound": item.get("date_found"),
            })

    region = config.get("homeRegion", "Unknown")
    checklist_progress = {
        "region": region,
        "common":    {"found": sum(1 for s in tiers["common"] if s["found"]),    "total": len(tiers["common"]),    "species": tiers["common"]},
        "rare":      {"found": sum(1 for s in tiers["rare"] if s["found"]),      "total": len(tiers["rare"]),      "species": tiers["rare"]},
        "superRare": {"found": sum(1 for s in tiers["superRare"] if s["found"]), "total": len(tiers["superRare"]), "species": tiers["superRare"]},
    }

    rarest = stats.get("rarest_bird")
    recent = stats.get("most_recent")

    print(json.dumps({
        "status": "ok",
        "totalSightings": stats.get("total_sightings", 0),
        "totalSpecies":   stats.get("total_species", 0),
        "checklistProgress": checklist_progress,
        "mostRecentSighting": {"commonName": recent["common_name"], "date": recent["date_spotted"]} if recent else None,
        "rarestBird": {"commonName": rarest["common_name"], "rarity": rarest["rarity"], "date": rarest["date_spotted"]} if rarest else None,
    }))


if __name__ == "__main__":
    main()
```

### scripts/init_birdfolio.py

```python
#!/usr/bin/env python3
"""
init_birdfolio.py — Initialize Birdfolio for a user via the API.

Creates the user record and local workspace folders.
Checklist is populated separately by the agent after You.com search.

Usage:
  python init_birdfolio.py \
    --telegram-id YOUR_TELEGRAM_ID \
    --region "Northern California" \
    --api-url "https://your-api.up.railway.app" \
    [--workspace "./birdfolio"]

Output (JSON to stdout):
  {"status": "ok", "workspace": "...", "files_created": [...], "next": "..."}
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error


def api_post(base_url, path, payload):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        f"{base_url}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--telegram-id", required=True, type=int)
    parser.add_argument("--region", required=True)
    parser.add_argument("--api-url", required=True, help="Birdfolio API base URL")
    parser.add_argument("--workspace", default="./birdfolio")
    args = parser.parse_args()

    workspace = os.path.abspath(args.workspace)

    # Create local folder structure for cards and birds
    folders = [
        workspace,
        os.path.join(workspace, "cards"),
        os.path.join(workspace, "birds"),
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    # Save config locally for quick access
    config = {
        "telegramId": args.telegram_id,
        "homeRegion": args.region,
        "apiUrl": args.api_url,
    }
    config_path = os.path.join(workspace, "config.json")
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)

    # Register user via API
    try:
        api_post(args.api_url, "/users", {
            "telegram_id": args.telegram_id,
            "region": args.region,
        })
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(json.dumps({"status": "error", "message": f"API error {e.code}: {body}"}))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        sys.exit(1)

    print(json.dumps({
        "status": "ok",
        "workspace": workspace,
        "files_created": ["config.json", "cards/", "birds/"],
        "next": "Populate checklist.json with You.com search results, then write to workspace.",
    }))


if __name__ == "__main__":
    main()
```

### scripts/log_sighting.py

```python
#!/usr/bin/env python3
"""
log_sighting.py — Log a bird sighting via the Birdfolio API.

Usage:
  python log_sighting.py \
    --species "Great Blue Heron" \
    --scientific-name "Ardea herodias" \
    --rarity "rare" \
    --region "Northern California" \
    --date "2026-02-18" \
    --notes "" \
    --api-url "https://your-api.up.railway.app" \
    --workspace "./birdfolio"

Output (JSON to stdout):
  {"status": "ok", "sighting": {...}, "isLifer": true, "totalSightings": 3, "totalSpecies": 2}
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error
from datetime import date


def read_config(workspace):
    config_path = os.path.join(workspace, "config.json")
    if os.path.exists(config_path):
        with open(config_path) as f:
            return json.load(f)
    return {}


def api_post(base_url, path, payload):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        f"{base_url}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def api_get(base_url, path):
    req = urllib.request.Request(f"{base_url}{path}")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--species", required=True)
    parser.add_argument("--scientific-name", required=True)
    parser.add_argument("--rarity", required=True,
                        choices=["common", "rare", "superRare", "bonus"])
    parser.add_argument("--region", required=True)
    parser.add_argument("--date", default=str(date.today()))
    parser.add_argument("--notes", default="")
    parser.add_argument("--card-png-url", default="")
    parser.add_argument("--api-url", required=True)
    parser.add_argument("--workspace", default="./birdfolio")
    args = parser.parse_args()

    workspace = os.path.abspath(args.workspace)
    config = read_config(workspace)
    api_url = args.api_url or config.get("apiUrl", "")
    telegram_id = config.get("telegramId")

    if not telegram_id:
        print(json.dumps({"status": "error", "message": "No telegramId in config.json. Run init_birdfolio.py first."}))
        sys.exit(1)

    try:
        sighting = api_post(api_url, f"/users/{telegram_id}/sightings", {
            "common_name": args.species,
            "scientific_name": args.scientific_name,
            "rarity": args.rarity,
            "region": args.region,
            "date_spotted": args.date,
            "notes": args.notes,
            "card_png_url": args.card_png_url,
        })

        stats = api_get(api_url, f"/users/{telegram_id}/stats")

    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(json.dumps({"status": "error", "message": f"API error {e.code}: {body}"}))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        sys.exit(1)

    print(json.dumps({
        "status": "ok",
        "sighting": sighting,
        "isLifer": sighting.get("is_lifer", False),
        "totalSightings": stats.get("total_sightings", 0),
        "totalSpecies": stats.get("total_species", 0),
    }))


if __name__ == "__main__":
    main()
```

### scripts/screenshot_card.js

```javascript
#!/usr/bin/env node
/**
 * screenshot_card.js — Screenshot a card HTML file and save it as PNG.
 *
 * Uses playwright-core from OpenClaw's node_modules + its bundled Chromium.
 * No separate install required.
 *
 * Usage:
 *   node screenshot_card.js <cardPath> [outputPath]
 *
 * If outputPath is omitted, saves to the same location with .png extension.
 *
 * Output (JSON to stdout):
 *   {"status":"ok","pngPath":"..."}
 */

const path = require("path");
const fs   = require("fs");

// ── Resolve playwright-core from OpenClaw's node_modules ──────────────────────
const OPENCLAW_MODULES = path.join(
  process.env.APPDATA || "",
  "npm/node_modules/openclaw/node_modules"
);
const PW_PATH = path.join(OPENCLAW_MODULES, "playwright-core");

let pw;
try {
  pw = require(PW_PATH);
} catch (e) {
  console.log(JSON.stringify({ status: "error", message: `Cannot load playwright-core at ${PW_PATH}: ${e.message}` }));
  process.exit(1);
}

// Prefer system Chrome/Edge over playwright-managed binary (which may not be installed)
const SYSTEM_BROWSERS = [
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
];
const CHROMIUM_EXE = SYSTEM_BROWSERS.find(p => fs.existsSync(p)) || pw.chromium.executablePath();

async function run() {
  const cardPath   = process.argv[2];
  const outputPath = process.argv[3] || cardPath.replace(/\.html?$/i, ".png");

  if (!cardPath) {
    console.log(JSON.stringify({ status: "error", message: "Usage: node screenshot_card.js <cardPath> [outputPath]" }));
    process.exit(1);
  }

  if (!fs.existsSync(cardPath)) {
    console.log(JSON.stringify({ status: "error", message: `Card not found: ${cardPath}` }));
    process.exit(1);
  }

  const fileUrl = "file:///" + cardPath.replace(/\\/g, "/");

  const browser = await pw.chromium.launch({
    executablePath: CHROMIUM_EXE,
    headless: true,
  });

  try {
    const page = await browser.newPage();
    await page.setViewportSize({ width: 600, height: 400 });
    await page.goto(fileUrl, { waitUntil: "networkidle" });
    await page.screenshot({ path: outputPath, type: "png" });

    console.log(JSON.stringify({ status: "ok", pngPath: outputPath }));
  } finally {
    await browser.close();
  }
}

run().catch(e => {
  console.log(JSON.stringify({ status: "error", message: e.message }));
  process.exit(1);
});
```

### scripts/sync_checklist.py

```python
#!/usr/bin/env python3
"""
sync_checklist.py — Push local checklist.json to the API (bulk import).

Usage:
  python sync_checklist.py [--workspace <path>] [--api-url <url>]

Reads birdfolio/config.json for telegramId and apiUrl if not passed.
"""
import sys, os, json, argparse, urllib.request, urllib.error

def load_config(workspace):
    cfg_path = os.path.join(workspace, "config.json")
    if os.path.exists(cfg_path):
        with open(cfg_path) as f:
            return json.load(f)
    return {}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", default=None)
    parser.add_argument("--api-url", default=None)
    parser.add_argument("--telegram-id", type=int, default=None)
    args = parser.parse_args()

    # Resolve workspace
    workspace = args.workspace
    if not workspace:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        workspace = os.path.abspath(os.path.join(script_dir, "..", "..", "..", "birdfolio"))

    cfg = load_config(workspace)
    api_url = (args.api_url or cfg.get("apiUrl", "")).rstrip("/")
    telegram_id = args.telegram_id or cfg.get("telegramId")

    if not api_url:
        print(json.dumps({"status": "error", "message": "No api_url. Pass --api-url or run init_birdfolio.py first."}))
        sys.exit(1)
    if not telegram_id:
        print(json.dumps({"status": "error", "message": "No telegram_id. Pass --telegram-id or run init_birdfolio.py first."}))
        sys.exit(1)

    # Load local checklist.json
    checklist_path = os.path.join(workspace, "checklist.json")
    if not os.path.exists(checklist_path):
        print(json.dumps({"status": "error", "message": f"checklist.json not found at {checklist_path}"}))
        sys.exit(1)

    with open(checklist_path) as f:
        local = json.load(f)

    # Flatten to items list
    items = []
    tier_map = {"common": "common", "rare": "rare", "superRare": "superRare"}

    for region, tiers in local.items():
        for tier_key, tier_label in tier_map.items():
            for bird in tiers.get(tier_key, []):
                items.append({
                    "species": bird["species"],
                    "slug": bird["slug"],
                    "rarity_tier": tier_label,
                    "region": region,
                    "found": bird.get("found", False),
                    "date_found": bird.get("dateFound"),
                })

    # POST to bulk import endpoint
    payload = json.dumps({"items": items}).encode()
    req = urllib.request.Request(
        f"{api_url}/users/{telegram_id}/checklist/bulk",
        data=payload,
        method="POST",
        headers={"Content-Type": "application/json"},
    )

    try:
        res = urllib.request.urlopen(req, timeout=15)
        result = json.loads(res.read().decode())
        print(json.dumps({"status": "ok", "imported": result.get("imported", len(items)), "region": list(local.keys())[0]}))
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(json.dumps({"status": "error", "code": e.code, "message": body}))
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/update_checklist.py

```python
#!/usr/bin/env python3
"""
update_checklist.py — Mark a species as found in the checklist via the API.

Usage:
  python update_checklist.py \
    --species "California Quail" \
    --region "Northern California" \
    --api-url "https://your-api.up.railway.app" \
    --workspace "./birdfolio"

Output (JSON to stdout):
  {"status": "ok", "tier": "common", "dateFound": "2026-02-18"}
  {"status": "not_on_checklist"} — if species isn't in the checklist (bonus find)
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error


def slugify(name):
    return name.lower().replace(" ", "-").replace("'", "").replace(".", "")


def read_config(workspace):
    config_path = os.path.join(workspace, "config.json")
    if os.path.exists(config_path):
        with open(config_path) as f:
            return json.load(f)
    return {}


def api_patch(base_url, path):
    req = urllib.request.Request(f"{base_url}{path}", method="PATCH")
    req.add_header("Content-Length", "0")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read()), None
    except urllib.error.HTTPError as e:
        return None, e.code


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--species", required=True)
    parser.add_argument("--region", required=True)
    parser.add_argument("--api-url", required=True)
    parser.add_argument("--workspace", default="./birdfolio")
    args = parser.parse_args()

    workspace = os.path.abspath(args.workspace)
    config = read_config(workspace)
    api_url = args.api_url or config.get("apiUrl", "")
    telegram_id = config.get("telegramId")

    if not telegram_id:
        print(json.dumps({"status": "error", "message": "No telegramId in config.json."}))
        sys.exit(1)

    slug = slugify(args.species)
    result, err_code = api_patch(api_url, f"/users/{telegram_id}/checklist/{slug}")

    if err_code == 404:
        # Species not on checklist — it's a bonus find, that's fine
        print(json.dumps({"status": "not_on_checklist"}))
        return

    if result is None:
        print(json.dumps({"status": "error", "message": f"API error {err_code}"}))
        sys.exit(1)

    print(json.dumps({
        "status": "ok",
        "tier": result.get("rarity_tier"),
        "dateFound": result.get("date_found"),
    }))


if __name__ == "__main__":
    main()
```

### scripts/upload_card.py

```python
#!/usr/bin/env python3
"""
upload_card.py — Upload a card PNG to Cloudflare R2 and return the public URL.

Usage:
  python upload_card.py <png_path> [--secrets <path to r2 secrets json>]

Output (JSON to stdout):
  {"status": "ok", "url": "https://pub-xxx.r2.dev/cards/filename.png"}
"""
import sys
import os
import json
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("png_path")
    parser.add_argument("--secrets", default=None,
                        help="Path to r2 secrets JSON. Defaults to workspace secrets/r2-birdfolio.json")
    args = parser.parse_args()

    png_path = os.path.abspath(args.png_path)
    if not os.path.exists(png_path):
        print(json.dumps({"status": "error", "message": f"File not found: {png_path}"}))
        sys.exit(1)

    # Resolve secrets file
    if args.secrets:
        secrets_path = args.secrets
    else:
        # Walk up from this script to find the workspace secrets folder
        script_dir = os.path.dirname(os.path.abspath(__file__))
        workspace = os.path.abspath(os.path.join(script_dir, "..", "..", ".."))
        secrets_path = os.path.join(workspace, "secrets", "r2-birdfolio.json")

    if not os.path.exists(secrets_path):
        print(json.dumps({"status": "error", "message": f"R2 secrets not found at {secrets_path}"}))
        sys.exit(1)

    with open(secrets_path) as f:
        cfg = json.load(f)

    try:
        import boto3
    except ImportError:
        print(json.dumps({"status": "error", "message": "boto3 not installed. Run: pip install boto3"}))
        sys.exit(1)

    s3 = boto3.client(
        "s3",
        endpoint_url=cfg["endpoint"],
        aws_access_key_id=cfg["access_key_id"],
        aws_secret_access_key=cfg["secret_access_key"],
        region_name="auto",
    )

    key = "cards/" + os.path.basename(png_path)

    with open(png_path, "rb") as f:
        s3.put_object(
            Bucket=cfg["bucket"],
            Key=key,
            Body=f,
            ContentType="image/png",
        )

    # Public URL — requires public access enabled on the bucket in Cloudflare dashboard
    public_url = cfg.get("public_url", "").rstrip("/")
    if not public_url:
        print(json.dumps({
            "status": "ok",
            "url": "",
            "note": "No public_url configured in r2-birdfolio.json. Enable public access on the bucket and add public_url to secrets."
        }))
        return

    url = f"{public_url}/{key}"
    print(json.dumps({"status": "ok", "url": url}))


if __name__ == "__main__":
    main()
```

