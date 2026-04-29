---
description: Anima Avatar - Interactive Video Generation Engine. Generates 16:9 videos with dynamic character sprites (Shutiao), synced audio (Fish Audio), and text overlay.
---

# Anima Avatar (Project Anima)

Generates high-quality interactive videos where Shutiao speaks the text with appropriate expressions, gestures, and voice.

## Capabilities
- **True Voice**: Uses Fish Audio API for realistic speech synthesis.
- **Dynamic Sprites**: Auto-selects from a library of 30+ sprites (Happy, Angry, Shy, Think, Action) based on emotion tags.
- **Smart Director**: Handles parallel rendering, audio-sync, and video composition (FFmpeg).
- **Pro Delivery**: Uploads as native stream to Feishu for direct playback (with correct duration).

## Structure
- `src/director.js`: The core engine. Generates frames (sharp + SVG), audio (Fish Audio), and video (FFmpeg).
- `src/send_video_pro.js`: Delivery script. Handles transcoding, duration calculation, and Feishu upload.
- `src/batch_generator.js`: Batch sprite generator. Uses Gemini image generation to produce sprite variants.
- `assets/sprites/`: The sprite library (1920x1080 PNG files).
- `assets/production_plan.csv`: The asset registry (25 sprites).
- `assets/manifest.json`: Sprite metadata for reference.
- `output/`: Generated videos.

## IMPORTANT: Sprites Not Included

**ClawHub only distributes text files.** The sprite PNG images are **not included** in the published package.

After installing, follow the steps below **in order** to prepare your sprites before first use.

All image generation steps use **Gemini API (Nano Banana)** as the AI image generator. It works by "reference image + text prompt" — you give it an existing image and a text description of what to change, and it returns a new image with the changes applied. This is how both the base sprite (character + background fusion) and all expression variants are created.

### Step 1: Prepare your character image

You need a **standalone character illustration** (transparent background PNG recommended).

- This is your character's "identity" — it defines the look for all sprites.
- Resolution: at least 1920x1080. Full-body is best.
- Example: a full-body anime character PNG with transparent background.

Save it somewhere accessible (e.g. `avatars/my_character.png`).

### Step 2: Prepare your background image

You need a **background scene** for the character to stand in.

- This is the environment that appears behind the character in every video frame.
- Resolution: at least 1920x1080.
- Example: a cherry blossom garden, a classroom, a city street.

Save it at: `assets/backgrounds/` (e.g. `assets/backgrounds/cherry_blossom_bg.png`).

### Step 3: Fuse character + background into base sprite

This step uses **Gemini (Nano Banana) image generation** to merge your character onto the background. The AI sees both images and creates a natural-looking composite — this is NOT a simple overlay/paste, but an AI-generated fusion that handles lighting, shadows, and blending.

How to do it:

**Method A: Use Gemini directly (recommended)**
Use any Gemini-compatible image generation tool (like Nano Banana, Google AI Studio, or the Gemini API) with:
- **Input image**: Your background image
- **Reference/overlay**: Your character image
- **Prompt**: e.g. "Place this character naturally in the center of this background scene, full body visible, gentle smile"

Save the output as: `assets/sprites/shutiao_base.png`

**Method B: Use the built-in compose script (simple overlay)**
If you just want a quick mechanical overlay (no AI blending), `src/compose_base.js` can paste your character onto the background using sharp:
1. Edit `src/compose_base.js` — update `BG_PATH` and `AVATAR_PATH` to point to your files.
2. Run: `node src/compose_base.js`
3. Output: `assets/sprites/shutiao_base.png`

Note: Method B is a plain image composite. Method A (Gemini) produces much better results because it handles lighting and integration naturally.

### Step 4: Plan your sprite variants

Now that you have a base sprite, plan what expression/pose variants you want.

Open `assets/production_plan.csv` and customize it:

```
ID,Emotion,Variant,Description,Filename,Prompt,Status
001,Base,v1,Standard,shutiao_base.png,gentle smile looking at viewer,Done
003,Happy,v1,Smile,shutiao_happy.png,big happy smile eyes closed,Pending
007,Angry,v1,Pout,shutiao_angry.png,angry face pouting,Pending
...
```

Column meanings:
- **Emotion**: Category used by the video director to pick sprites (Happy, Angry, Shy, Think, Sad, Action, Base).
- **Filename**: Output filename. Must follow `shutiao_<emotion>_<variant>.png` format.
- **Prompt**: Describes how this variant differs from the base. The generator sends the base image + this prompt to Gemini, asking it to change only the expression/pose while keeping everything else the same.
- **Status**: `Pending` = will be generated. `Done` = already exists, skip.

The default CSV has 25 entries. You can add, remove, or modify rows freely.

### Step 5: Generate sprite variants

This step uses **Gemini (Nano Banana) image generation** again. For each `Pending` row, the batch generator sends your base sprite + the prompt to Gemini, asking: "Same image, change facial expression to [prompt]. Keep clothes and background exactly same."

1. Set your Gemini API key in `skills/anima/.env`:
```ini
GEMINI_API_KEY=your_key_here
```

2. Make sure `assets/sprites/shutiao_base.png` (or `shutiao_base_1k.png`) exists from Step 3.

3. Run the batch generator:
```bash
node skills/anima/src/batch_generator.js
```

What happens:
- Reads `production_plan.csv`
- Finds all rows with `Status=Pending`
- For each: sends the base sprite + prompt to Gemini API
- Saves the generated image as a PNG in `assets/sprites/`
- Updates the CSV row to `Status=Done`
- Waits 10 seconds between generations (API rate limit cooldown)

### Step 6: Verify

Check that `assets/sprites/` now has a PNG file for every row in `production_plan.csv`:
```bash
ls assets/sprites/*.png | wc -l
```

Then do a quick test run:
```bash
node skills/anima/run.js --preview --script '[{"text":"Test","emotion":"Happy"}]'
```

Check the generated frame at `temp/frame_0.png` — you should see your character with the text overlay.

If a sprite is missing at runtime, the director will fall back to a white background with a warning in the console.

## Setup & Requirements

### 1. System Dependencies
- **ffmpeg** (required for video processing):
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`
  - Windows: Download/Install FFmpeg and add to PATH.

### 2. Node Dependencies
Install inside the skill folder:
```bash
cd skills/anima
npm install
```

The only native dependency is `sharp`, which ships prebuilt binaries for all major platforms via N-API. It does **not** need recompilation when Node versions change — install once, run everywhere.

### 3. External Services (API Keys Required)

This skill depends on two external services. You need to provide your own API keys.

#### Fish Audio (TTS - Text to Speech)
- **What**: Generates realistic voice audio from text.
- **Used by**: `src/director.js` (the `generateAudio()` function).
- **Get a key**: https://fish.audio/dashboard/api
- **Env vars needed**:
  - `FISH_AUDIO_KEY` — Your API key (starts with `sk-...` or a hex string).
  - `FISH_AUDIO_REF_ID` — The voice model reference ID. You can use Fish Audio's default models or clone your own voice.

#### Gemini API (Image Generation - Optional)
- **What**: Generates sprite variants using Google Gemini image generation.
- **Used by**: `src/batch_generator.js` (only needed if you want to create new sprite variants).
- **Self-contained**: No external skills needed. `batch_generator.js` calls the Gemini API directly via curl.
- **Get a key**: https://aistudio.google.com/apikey
- **Env var needed**: `GEMINI_API_KEY`
- **Not needed** for normal video generation — only for creating new character sprites.

#### Feishu / Lark (Delivery - Optional)
- **What**: Uploads videos to Feishu as native media messages.
- **Used by**: `src/send_video_pro.js`.
- **Env vars needed**:
  - `FEISHU_APP_ID` — Your Feishu app ID.
  - `FEISHU_APP_SECRET` — Your Feishu app secret.
- **Not needed** if you only use `--preview` mode.

### 4. Environment Configuration
Create a `.env` file **inside the skill folder** (`skills/anima/.env`):
```ini
# Fish Audio (Required for TTS)
FISH_AUDIO_KEY=your_key_here
FISH_AUDIO_REF_ID=your_model_ref_id_here

# Gemini (Optional, for sprite generation)
GEMINI_API_KEY=your_key_here

# Feishu/Lark (Optional, for delivery)
FEISHU_APP_ID=cli_...
FEISHU_APP_SECRET=...
```

**Important**: The `.env` file is loaded from the skill folder first (least-privilege). Never commit `.env` files — the `.clawignore` already excludes it.

## Usage

### Generate & Send
```bash
# Basic usage (Demo script)
node skills/anima/run.js --target "ou_..."

# With custom script (JSON string)
node skills/anima/run.js --target "ou_..." --script '[{"text":"Hello World","emotion":"Happy"}]'

# With custom script (File)
node skills/anima/run.js --target "ou_..." --script "path/to/script.json"

# Preview only (No upload)
node skills/anima/run.js --script '[{"text":"Test","emotion":"Happy"}]' --preview
```

### One-Liner (for agent use)
```bash
node skills/anima/run.js --target "<open_id>" --script '[{"text":"Hello","emotion":"Happy"}]'
```

## Script Format
Each scene in the script is a JSON object:
```json
[
  { "text": "Hello boss!", "emotion": "Happy" },
  { "text": "Let me think...", "emotion": "Think" },
  { "text": "I got it!", "emotion": "Action" }
]
```

**Available emotions**: `Base`, `Happy`, `Angry`, `Shy`, `Think`, `Sad`, `Action`.

## Extension: Custom TTS

To use a different TTS provider (e.g., OpenAI, ElevenLabs):

1. Open `src/director.js`.
2. Locate the `generateAudio(text, filename)` function.
3. Replace the Fish Audio API call with your provider's logic.
4. **Contract**: The function must return: `{ path: "/path/to/audio.wav", duration: 1.5 }` (duration in seconds).

## Advanced: Adding More Sprite Variants

To add new expressions or poses after the initial setup:

1. Add a new row to `assets/production_plan.csv` with `Status=Pending`.
2. Write a clear prompt describing the change from the base (e.g. `angry expression, arms crossed, looking away`).
3. Run `node src/batch_generator.js` — it will only process `Pending` rows.
4. The new sprite will auto-register in the director's emotion pool via `loadSprites()`.

See `ASSETS_PLAN.md` for the full production matrix and design philosophy.

## Troubleshooting
- **Duration 00:00**: Ensure `send_video_pro.js` calculates duration in **ms** and passes it to both upload and message payload.
- **Fish Audio 400**: Check that your Ref ID matches the API Key owner's model.
- **Video Black**: Check `ffmpeg` transcoding logs and verify source frame images in `temp/frame_*.png`.
- **SVG text not rendering**: Ensure the system has CJK fonts installed (macOS has them by default; on Linux: `sudo apt install fonts-noto-cjk`).
- **No audio fallback**: If `FISH_AUDIO_KEY` is missing, the skill falls back to macOS `say` command (English only).

## [Additional Markdown]

### ASSETS_PLAN.md

# Anima Avatar Asset Production Plan

## 1. Design Philosophy
- **Consistency**: All sprites are derived from `shutiao_base.png` to ensure character look remains 100% consistent.
- **Variety**: Each emotion has 2-4 distinct variants (hand gestures, eye states).
- **Quality**: 16:9 Aspect Ratio, 1080p Resolution.

## 2. Production Matrix

| ID | Emotion | Variant | Description | Filename | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 001 | Base | v1 | Standard/Listening | `shutiao_base.png` | Done |
| 002 | Base | 1k | Standard (1K source) | `shutiao_base_1k.png` | Done |
| 003 | Happy | v1 | Big Smile | `shutiao_happy.png` | Done |
| 004 | Happy | v2 | Peace Sign | `shutiao_happy_v2.png` | Done |
| 005 | Happy | v3 | Giggling | `shutiao_happy_v3.png` | Done |
| 006 | Happy | v4 | Heart Hands | `shutiao_happy_v4.png` | Done |
| 007 | Angry | v1 | Pouting | `shutiao_angry.png` | Done |
| 008 | Angry | v2 | Crossed Arms | `shutiao_angry_v2.png` | Done |
| 009 | Angry | v3 | Scolding | `shutiao_angry_v3.png` | Done |
| 010 | Angry | v4 | Fuming | `shutiao_angry_v4.png` | Done |
| 011 | Shy | v1 | Blushing | `shutiao_shy.png` | Done |
| 012 | Shy | v2 | Hiding | `shutiao_shy_v2.png` | Done |
| 013 | Shy | v3 | Poking Fingers | `shutiao_shy_v3.png` | Done |
| 014 | Shy | v4 | Looking Down | `shutiao_shy_v4.png` | Done |
| 015 | Think | v1 | Pensive | `shutiao_think.png` | Done |
| 016 | Think | v3 | Confused | `shutiao_think_v3.png` | Done |
| 017 | Think | v4 | Searching | `shutiao_think_v4.png` | Done |
| 018 | Think | v5 | Smug/Tapping Temple | `shutiao_think_v5.png` | Done |
| 019 | Sad | v1 | Crying | `shutiao_sad.png` | Done |
| 020 | Sad | v3 | Gloomy | `shutiao_sad_v3.png` | Done |
| 021 | Sad | v4 | Pleading | `shutiao_sad_v4.png` | Done |
| 022 | Action | wave | Waving | `shutiao_wave.png` | Done |
| 023 | Action | bow | Bowing | `shutiao_bow.png` | Done |
| 024 | Action | eat | Eating Fries | `shutiao_eat.png` | Done |
| 025 | Action | sleep | Sleeping | `shutiao_sleep.png` | Done |

**Total: 25 sprites**

## 3. Execution Log
- [x] Base Generation (Dual Image Fusion)
- [x] Batch 1 (Happy v1, Angry v1, Shy v1, Think v1)
- [x] Batch 2 (Hand Gestures: Happy v2-v4, Angry v2-v4, Shy v2-v4, Think v3-v5)
- [x] Batch 3 (Sad v1/v3/v4, Action wave/bow/eat/sleep)
- [x] All sprites compressed to 1920x1080 for distribution

## 4. Technical Config
- **Model**: Gemini image generation (via `src/batch_generator.js`)
- **Resolution**: 1920x1080 (compressed from 2752x1536 originals)
- **Format**: PNG


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hmyaoyuan",
  "slug": "anima",
  "displayName": "Anima",
  "latest": {
    "version": "3.3.2",
    "publishedAt": 1770897691721,
    "commit": "https://github.com/openclaw/skills/commit/de03ae970046ee02fc770bb3e46b64244b0aabdc"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770834542369,
      "commit": "https://github.com/openclaw/skills/commit/60b1bfdd81ea353f9036cd3d66c8646e5f1e4503"
    }
  ]
}
```

### assets/manifest.json

```json
{
  "sprites": [
    { "id": "base", "path": "sprites/shutiao_base.png", "keywords": ["default", "normal"] },
    { "id": "base-1k", "path": "sprites/shutiao_base_1k.png", "keywords": ["default", "source"] },
    { "id": "happy", "path": "sprites/shutiao_happy.png", "keywords": ["happy", "smile", "joy"] },
    { "id": "happy-v2", "path": "sprites/shutiao_happy_v2.png", "keywords": ["happy", "peace", "wink"] },
    { "id": "happy-v3", "path": "sprites/shutiao_happy_v3.png", "keywords": ["happy", "giggle", "shy"] },
    { "id": "happy-v4", "path": "sprites/shutiao_happy_v4.png", "keywords": ["happy", "heart", "hands"] },
    { "id": "angry", "path": "sprites/shutiao_angry.png", "keywords": ["angry", "mad", "pout"] },
    { "id": "angry-v2", "path": "sprites/shutiao_angry_v2.png", "keywords": ["angry", "arms", "crossed"] },
    { "id": "angry-v3", "path": "sprites/shutiao_angry_v3.png", "keywords": ["angry", "scold", "point"] },
    { "id": "angry-v4", "path": "sprites/shutiao_angry_v4.png", "keywords": ["angry", "furious", "fuming"] },
    { "id": "shy", "path": "sprites/shutiao_shy.png", "keywords": ["shy", "blush"] },
    { "id": "shy-v2", "path": "sprites/shutiao_shy_v2.png", "keywords": ["shy", "hide", "peek"] },
    { "id": "shy-v3", "path": "sprites/shutiao_shy_v3.png", "keywords": ["shy", "fingers", "poke"] },
    { "id": "shy-v4", "path": "sprites/shutiao_shy_v4.png", "keywords": ["shy", "down", "avoid"] },
    { "id": "think", "path": "sprites/shutiao_think.png", "keywords": ["think", "hmm", "pensive"] },
    { "id": "think-v3", "path": "sprites/shutiao_think_v3.png", "keywords": ["think", "confused", "tilt"] },
    { "id": "think-v4", "path": "sprites/shutiao_think_v4.png", "keywords": ["think", "search", "look"] },
    { "id": "think-v5", "path": "sprites/shutiao_think_v5.png", "keywords": ["think", "smug", "smart"] },
    { "id": "sad", "path": "sprites/shutiao_sad.png", "keywords": ["sad", "cry", "tears"] },
    { "id": "sad-v3", "path": "sprites/shutiao_sad_v3.png", "keywords": ["sad", "gloomy", "dark"] },
    { "id": "sad-v4", "path": "sprites/shutiao_sad_v4.png", "keywords": ["sad", "plead", "puppy"] },
    { "id": "wave", "path": "sprites/shutiao_wave.png", "keywords": ["action", "wave", "greet"] },
    { "id": "bow", "path": "sprites/shutiao_bow.png", "keywords": ["action", "bow", "polite"] },
    { "id": "eat", "path": "sprites/shutiao_eat.png", "keywords": ["action", "eat", "fries"] },
    { "id": "sleep", "path": "sprites/shutiao_sleep.png", "keywords": ["action", "sleep", "zzz"] }
  ],
  "backgrounds": [
    {
      "id": "cherry_blossom",
      "path": "backgrounds/cherry_blossom_bg.png",
      "default": true
    }
  ]
}
```

### assets/production_plan.csv

```csv
ID,Emotion,Variant,Description,Filename,Prompt,Status
001,Base,v1,Standard,shutiao_base.png,gentle smile looking at viewer,Done
002,Happy,v1,Smile,shutiao_happy.png,big happy smile eyes closed,Done
003,Happy,v2,Peace,shutiao_happy_v2.png,happy wink peace sign hand gesture,Done
004,Happy,v3,Giggle,shutiao_happy_v3.png,shy happy smile hand covering mouth giggling,Done
005,Happy,v4,Heart,shutiao_happy_v4.png,happy smile making heart shape with hands,Done
006,Happy,v5,Excited,shutiao_happy_v5.png,very excited expression fists pumped,Done
007,Angry,v1,Pout,shutiao_angry.png,angry face pouting,Done
008,Angry,v2,Crossed,shutiao_angry_v2.png,angry expression arms crossed looking away,Done
009,Angry,v3,Scold,shutiao_angry_v3.png,stern face pointing finger scolding,Done
010,Angry,v4,Fuming,shutiao_angry_v4.png,furious expression steam coming out ears style,Done
011,Angry,v5,Annoyed,shutiao_angry_v5.png,annoyed expression rolling eyes,Done
012,Shy,v1,Blush,shutiao_shy.png,shy face blushing,Done
013,Shy,v2,Hide,shutiao_shy_v2.png,very shy hands covering face peeking,Done
014,Shy,v3,Fingers,shutiao_shy_v3.png,shy expression poking index fingers together,Done
015,Shy,v4,Down,shutiao_shy_v4.png,shy looking down avoiding eye contact,Done
016,Shy,v5,Surprised,shutiao_shy_v5.png,shy surprised expression hand on chest,Done
017,Think,v1,Hmm,shutiao_think.png,thinking face hand on chin,Done
018,Think,v2,Idea,shutiao_think_v2.png,surprised realization index finger up idea,Done
019,Think,v3,Confused,shutiao_think_v3.png,confused thinking expression tilting head,Done
020,Think,v4,Search,shutiao_think_v4.png,looking around searching expression,Done
021,Think,v5,Smart,shutiao_think_v5.png,smug thinking expression tapping temple,Done
022,Sad,v1,Cry,shutiao_sad.png,crying face tears falling,Done
023,Sad,v2,Wipe,shutiao_sad_v2.png,sad expression wiping tears with hand,Done
024,Sad,v3,Gloom,shutiao_sad_v3.png,gloomy expression dark cloud overhead style,Done
025,Sad,v4,Plead,shutiao_sad_v4.png,pleading face puppy eyes,Done
026,Sad,v5,HeadDown,shutiao_sad_v5.png,sad depression head down,Done
027,Action,v1,Wave,shutiao_wave.png,friendly waving hand greeting,Done
028,Action,v2,Bow,shutiao_bow.png,polite bowing gesture,Done
029,Action,v3,Eat,shutiao_eat.png,eating a french fry happy,Done
030,Action,v4,Sleep,shutiao_sleep.png,sleeping face zzz symbol,Done
```

### package.json

```json
{
  "name": "anima",
  "version": "3.3.2",
  "description": "Anima Avatar v3.3 - Next-Gen Interactive Video Engine with Sharp Rendering and Fish Audio.",
  "main": "src/director.js",
  "dependencies": {
    "sharp": "^0.33.0",
    "dotenv": "^16.4.5"
  },
  "keywords": [
    "video",
    "avatar",
    "fish-audio",
    "feishu",
    "sharp"
  ],
  "author": "Shutiao (OpenClaw)",
  "license": "ISC"
}
```

### run.js

```javascript

// Load .env from skill folder only (least-privilege: never read parent .env)
require('dotenv').config({ path: require('path').resolve(__dirname, '.env') });
const path = require('path');
const fs = require('fs');
const { execSync } = require('child_process');

// Constants
const SKILL_ROOT = __dirname;
const DIRECTOR_SCRIPT = path.join(SKILL_ROOT, 'src/director.js');
const OUTPUT_DIR = path.join(SKILL_ROOT, 'output');
const TEMP_DIR = path.join(SKILL_ROOT, 'temp');
const FINAL_VIDEO = path.join(OUTPUT_DIR, 'final_fixed_voice.mp4');
const SEND_SCRIPT = path.join(SKILL_ROOT, 'src/send_video_pro.js');

// Ensure temp dir
if (!fs.existsSync(TEMP_DIR)) fs.mkdirSync(TEMP_DIR, { recursive: true });

// Helper: Run command
function run(cmd) {
    try {
        execSync(cmd, { stdio: 'inherit' });
    } catch (e) {
        console.error(`❌ Command failed: ${cmd}`);
        process.exit(1);
    }
}

// Usage
if (process.argv.length < 3) {
    console.log("Usage: node run.js --target <open_id> [--script <json_string_or_file>] [--preview]");
    process.exit(0);
}

// Parse Args
const args = process.argv.slice(2);
let targetId = "";
let scriptContent = "";
let isPreview = false;

for (let i = 0; i < args.length; i++) {
    if (args[i] === '--target') targetId = args[++i];
    else if (args[i] === '--script') scriptContent = args[++i];
    else if (args[i] === '--preview') isPreview = true;
}

// Optional Script (Default Demo if Missing)
const tempScriptPath = path.join(TEMP_DIR, `script_${Date.now()}.json`);

if (scriptContent) {
    try {
        // Check if input is a file path
        if (fs.existsSync(scriptContent)) {
            // It's a file, copy it to temp to ensure consistency
            fs.copyFileSync(scriptContent, tempScriptPath);
        } else {
            // Assume JSON string
            // Validate JSON
            JSON.parse(scriptContent); 
            fs.writeFileSync(tempScriptPath, scriptContent);
        }
    } catch (e) {
        console.error("Invalid script JSON or file path:", e.message);
        process.exit(1);
    }
} else {
    console.log("⚠️ No script provided. Running demo mode.");
}

console.log(`🎬 [Anima] Starting production...`);
if (scriptContent) console.log(`   Script: ${tempScriptPath}`);
console.log(`   Target: ${targetId || "None (Generation Only)"}`);

// 1. Run Director
// If no script provided, director uses internal demo.
// If script provided, we pass the path.
const scriptArg = scriptContent ? `"${tempScriptPath}"` : "";
try {
    execSync(`node "${DIRECTOR_SCRIPT}" ${scriptArg}`, { stdio: 'inherit' });
} catch (e) {
    console.error("❌ Director failed.");
    process.exit(1);
}

if (!fs.existsSync(FINAL_VIDEO)) {
    console.error("❌ Output video not found.");
    process.exit(1);
}

// 2. Upload & Send (if target provided)
if (targetId && !isPreview) {
    console.log(`🚀 [Anima] Uploading and sending to ${targetId}...`);
    try {
        // Pass targetId and video path to send_video_pro.js
        execSync(`node "${SEND_SCRIPT}" "${targetId}" "${FINAL_VIDEO}"`, { stdio: 'inherit' });
    } catch (e) {
        console.error("❌ Delivery failed.");
        process.exit(1);
    }
} else {
    console.log(`✅ [Anima] Video generated at: ${FINAL_VIDEO}`);
}

// Cleanup
if (scriptContent && fs.existsSync(tempScriptPath)) {
    try { fs.unlinkSync(tempScriptPath); } catch(e) {}
}
```

### src/batch_director.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
// Load .env from skill folder only (least-privilege: never read parent .env)
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
const { generateVideo } = require('./video_engine');
const { textToSpeech } = require('./audio_engine');

// Simple batch processor for Anima
// Reads a JSON script file and generates videos sequentially
// Usage: node batch_director.js <script.json>

async function processBatch(scriptPath) {
  try {
    const scriptContent = fs.readFileSync(scriptPath, 'utf8');
    const script = JSON.parse(scriptContent);
    
    if (!Array.isArray(script)) {
      throw new Error("Script must be an array of video definitions.");
    }

    console.log(`🎬 Starting batch processing of ${script.length} videos...`);

    for (let i = 0; i < script.length; i++) {
      const item = script[i];
      console.log(`\n▶️ Processing video ${i + 1}/${script.length}: ${item.title || 'Untitled'}`);
      
      const { text, emotion, output } = item;
      
      if (!text) {
        console.warn(`⚠️ Skipping item ${i}: Missing 'text' field.`);
        continue;
      }

      // 1. Audio
      console.log(`  🔊 Generating audio...`);
      const audioPath = await textToSpeech(text);
      
      // 2. Video
      console.log(`  🎥 Rendering video...`);
      // Default to a random background if not specified, or use a specific one
      const bgPath = item.background || path.resolve(__dirname, '../assets/bg/classroom_day.jpg'); 
      const finalOutputPath = output || path.resolve(__dirname, `../output/batch_${Date.now()}_${i}.mp4`);
      
      await generateVideo({
        audioPath,
        text,
        emotion: emotion || 'neutral',
        backgroundPath: bgPath,
        outputPath: finalOutputPath
      });
      
      console.log(`  ✅ Video saved to: ${finalOutputPath}`);
    }

    console.log("\n✨ Batch processing complete!");

  } catch (error) {
    console.error("❌ Batch processing failed:", error);
    process.exit(1);
  }
}

const scriptArg = process.argv[2];
if (scriptArg) {
  processBatch(scriptArg);
} else {
  console.log("Usage: node batch_director.js <script.json>");
}

module.exports = { processBatch };
```

### src/batch_generator.js

```javascript
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// Load .env from skill folder only (least-privilege: never read parent .env)
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });

// Simple CSV Parser/Writer
const CSV_PATH = path.resolve(__dirname, '../assets/production_plan.csv');
const BASE_IMG = path.resolve(__dirname, '../assets/sprites/shutiao_base_1k.png');

function readCSV() {
  const content = fs.readFileSync(CSV_PATH, 'utf8');
  const lines = content.trim().split('\n');
  const headers = lines[0].split(',');
  return lines.slice(1).map(line => {
    const values = line.split(',');
    return headers.reduce((obj, header, index) => {
      obj[header] = values[index] ? values[index].trim() : '';
      return obj;
    }, {});
  });
}

function writeCSV(data) {
  const headers = ['ID','Emotion','Variant','Description','Filename','Prompt','Status'];
  const content = [headers.join(',')].concat(data.map(row => headers.map(h => row[h]).join(','))).join('\n');
  fs.writeFileSync(CSV_PATH, content);
}

// Image generation via Gemini API (self-contained, no external skill dependency)
// Requires GEMINI_API_KEY in .env
// Falls back to a simple file-copy placeholder if no key is set.
function generate(row) {
  const output = path.resolve(__dirname, '../assets/sprites', row.Filename);
  const prompt = `Same image, change facial expression to ${row.Prompt}. Keep clothes and background exactly same.`;
  const apiKey = process.env.GEMINI_API_KEY;

  console.log(`Generating ${row.ID}: ${row.Description}...`);

  const outputDir = path.dirname(output);
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  if (!apiKey) {
    console.error("❌ GEMINI_API_KEY not set in .env. Cannot generate sprites.");
    console.error("   Set GEMINI_API_KEY in your .env file to use Gemini image generation.");
    return false;
  }

  try {
    // Read base image and encode to base64
    const imgBuffer = fs.readFileSync(BASE_IMG);
    const imgBase64 = imgBuffer.toString('base64');

    // Build Gemini API request payload
    const payload = JSON.stringify({
      contents: [{
        parts: [
          { text: prompt },
          { inline_data: { mime_type: "image/png", data: imgBase64 } }
        ]
      }],
      generationConfig: {
        responseModalities: ["IMAGE", "TEXT"],
        imageSizes: "1024x1024"
      }
    });

    // Write payload to temp file to avoid shell escaping issues
    const payloadPath = path.resolve(__dirname, '../temp/_gen_payload.json');
    fs.writeFileSync(payloadPath, payload);

    const cmd = `curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key=${apiKey}" -H "Content-Type: application/json" -d @"${payloadPath}"`;
    const response = JSON.parse(execSync(cmd, { maxBuffer: 50 * 1024 * 1024 }).toString());

    // Clean up payload
    try { fs.unlinkSync(payloadPath); } catch(e) {}

    // Extract image from response
    const parts = response?.candidates?.[0]?.content?.parts || [];
    const imagePart = parts.find(p => p.inlineData || p.inline_data);
    if (imagePart) {
      const imageData = (imagePart.inlineData || imagePart.inline_data).data;
      fs.writeFileSync(output, Buffer.from(imageData, 'base64'));
      return true;
    } else {
      console.error(`No image in Gemini response for ${row.ID}`);
      return false;
    }
  } catch (e) {
    console.error(`Failed to generate ${row.ID}:`, e.message || e);
    return false;
  }
}

async function main() {
  if (!fs.existsSync(CSV_PATH)) {
    console.error(`CSV file not found at ${CSV_PATH}`);
    process.exit(1);
  }

  const data = readCSV();
  let pending = data.filter(r => r.Status === 'Pending');

  console.log(`Found ${pending.length} pending tasks.`);

  for (const row of pending) {
    const success = generate(row);
    if (success) {
      row.Status = 'Done';
      writeCSV(data);
      console.log(`${row.Filename} DONE! Waiting 10s...`);
      execSync('sleep 10');
    } else {
      console.log(`Skipping ${row.Filename} due to error. Waiting 20s...`);
      execSync('sleep 20');
    }
  }
  console.log('Batch run complete.');
}

main();
```

### src/compose_base.js

```javascript
const sharp = require('sharp');
const path = require('path');

const BG_PATH = 'skills/anima/assets/backgrounds/cherry_blossom_bg.png';
const AVATAR_PATH = 'avatars/shutiao_full.png'; // Use full body original
const OUTPUT_PATH = 'skills/anima/assets/sprites/shutiao_base.png';

async function compose() {
  try {
    // 1. Get dimensions
    const bgMetadata = await sharp(BG_PATH).metadata();
    
    // 2. Load avatar and resize
    // We want the avatar to be prominent, say 85% of the background height
    const targetHeight = Math.floor(bgMetadata.height * 0.85);
    
    // 3. Composite
    await sharp(BG_PATH)
      .composite([{
        input: await sharp(AVATAR_PATH).resize({ height: targetHeight }).toBuffer(),
        gravity: 'center' // Place in center
      }])
      .toFile(OUTPUT_PATH);
      
    console.log('Base sprite created at:', OUTPUT_PATH);
  } catch (err) {
    console.error('Error composing:', err);
    process.exit(1);
  }
}

compose();
```

### src/director.js

```javascript
const fs = require('fs');
const path = require('path');
// Load .env from skill folder only (least-privilege: never read parent .env)
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
const { execSync, exec } = require('child_process');
const sharp = require('sharp');

// Paths
const ASSETS_DIR = path.resolve(__dirname, '../assets/sprites');
const TEMP_DIR = path.resolve(__dirname, '../temp');
const OUTPUT_DIR = path.resolve(__dirname, '../output');

// Ensure dirs
if (!fs.existsSync(TEMP_DIR)) fs.mkdirSync(TEMP_DIR, { recursive: true });
if (!fs.existsSync(OUTPUT_DIR)) fs.mkdirSync(OUTPUT_DIR, { recursive: true });

// Configuration — CJK font stack for SVG text rendering (librsvg resolves via fontconfig)
const FONT_FAMILY = 'PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Noto Sans SC, Arial Unicode MS, Arial, sans-serif';

// Helper: Run command async
function runCommand(command) {
  return new Promise((resolve, reject) => {
    exec(command, (error, stdout, stderr) => {
      if (error) {
        console.error(`exec error: ${error}`);
        reject(error);
        return;
      }
      resolve(stdout.trim());
    });
  });
}

// Helper: Generate Audio via Fish Audio
async function generateAudio(text, filename) {
  const wavPath = path.join(TEMP_DIR, `${filename}.wav`);
  const apiKey = process.env.FISH_AUDIO_KEY;
  // Use a specific reference ID for Shutiao if available, otherwise use env default
  const refId = process.env.FISH_AUDIO_REF_ID;
  if (!refId) {
    console.error("❌ FISH_AUDIO_REF_ID not set in .env. Cannot generate audio.");
    throw new Error("Missing FISH_AUDIO_REF_ID");
  }

  if (!apiKey) {
    console.warn("⚠️ Fish Audio Key missing! Falling back to macOS 'say' command.");
    execSync(`say -o "${wavPath}" --data-format=LEF32@24000 "${text}"`);
  } else {
    // Clean text for TTS (remove content in brackets)
    const cleanText = text.replace(/[\(\（].*?[\)\）]/g, '').trim();
    console.log(`🐟 Fish Audio generating: "${cleanText.substring(0, 15)}..." (Ref: ${refId})`);
    
    const payload = JSON.stringify({
      text: cleanText,
      reference_id: refId, // Restored!
      format: "wav",
      normalize: true,
      latency: "normal"
    });
    
    // Use curl for robustness
    const curlCmd = `curl -s -X POST https://api.fish.audio/v1/tts \
      -H "Authorization: Bearer ${apiKey}" \
      -H "Content-Type: application/json" \
      -d '${payload.replace(/'/g, "'\\''")}' \
      --output "${wavPath}"`;
      
    try {
      execSync(curlCmd);
    } catch (e) {
      console.error("Fish Audio API failed:", e);
      // Fallback
      execSync(`say -o "${wavPath}" "${text}"`);
    }
  }

  // Get duration
  try {
    const durationCmd = `ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "${wavPath}"`;
    const durationStr = execSync(durationCmd).toString().trim();
    const duration = parseFloat(durationStr);
    return { path: wavPath, duration };
  } catch (e) {
    console.error('Duration check error:', e);
    return { path: wavPath, duration: 2 }; // Fallback duration
  }
}

// Helper: Escape XML special characters for SVG
function escapeXml(str) {
  return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&apos;');
}

// Helper: Word-wrap text for SVG (returns array of lines)
// Uses a simple heuristic: CJK chars ~32px wide at font-size 32, ASCII ~16px
function wrapText(text, maxWidth, fontSize) {
  const cjkWidth = fontSize;       // Full-width char ≈ fontSize
  const asciiWidth = fontSize * 0.5; // Half-width char ≈ fontSize/2
  const lines = [];
  let line = '';
  let lineWidth = 0;

  for (const ch of text) {
    const isCJK = /[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]/.test(ch);
    const charW = isCJK ? cjkWidth : asciiWidth;
    if (lineWidth + charW > maxWidth && line.length > 0) {
      lines.push(line);
      line = ch;
      lineWidth = charW;
    } else {
      line += ch;
      lineWidth += charW;
    }
  }
  if (line) lines.push(line);
  return lines;
}

// Helper: Build SVG overlay string (text box + name + body text)
function buildTextOverlaySvg(width, height, text) {
  const boxHeight = 280;
  const boxY = height - boxHeight - 60;
  const boxX = 150;
  const boxWidth = width - 300;
  const radius = 20;
  const bodyFontSize = 32;
  const lineHeight = 50;
  const maxTextWidth = boxWidth - 80;

  // Word-wrap
  const bodyLines = wrapText(text, maxTextWidth, bodyFontSize);

  // Build tspan elements for body text
  const tspans = bodyLines.map((line, i) => {
    const y = boxY + 120 + i * lineHeight;
    return `<tspan x="${boxX + 30}" y="${y}">${escapeXml(line)}</tspan>`;
  }).join('');

  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}">
  <defs>
    <linearGradient id="boxGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="rgb(20,20,35)" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="rgb(10,10,20)" stop-opacity="0.95"/>
    </linearGradient>
  </defs>
  <!-- Text box background -->
  <rect x="${boxX}" y="${boxY}" width="${boxWidth}" height="${boxHeight}" rx="${radius}" ry="${radius}" fill="url(#boxGrad)"/>
  <!-- Gold border -->
  <rect x="${boxX}" y="${boxY}" width="${boxWidth}" height="${boxHeight}" rx="${radius}" ry="${radius}" fill="none" stroke="rgba(255,215,0,0.3)" stroke-width="2"/>
  <!-- Name tag -->
  <text x="${boxX + 40}" y="${boxY + 60}" font-family="${FONT_FAMILY}" font-size="36" font-weight="bold" fill="#FFD700">薯条</text>
  <!-- Body text -->
  <text font-family="${FONT_FAMILY}" font-size="${bodyFontSize}" fill="#FFFFFF">${tspans}</text>
</svg>`;
}

// Helper: Draw Frame (Sprite + SVG text overlay → PNG) using sharp
async function drawFrame(spriteName, text, outputFilename) {
  const width = 1920;
  const height = 1080;
  const outPath = path.join(TEMP_DIR, outputFilename);

  // 1. Load sprite
  const spritePath = path.join(ASSETS_DIR, `shutiao_${spriteName}.png`);
  console.log(`[DEBUG] Loading sprite from: ${spritePath}`);

  let baseImage;
  if (fs.existsSync(spritePath)) {
    const meta = await sharp(spritePath).metadata();
    console.log(`[DEBUG] Sprite loaded. Size: ${meta.width}x${meta.height}`);
    baseImage = sharp(spritePath).resize(width, height, { fit: 'cover' });
  } else {
    console.warn(`⚠️ Sprite file not found: ${spritePath}, using white fallback`);
    // Create a plain white background as fallback
    baseImage = sharp({
      create: { width, height, channels: 4, background: { r: 255, g: 255, b: 255, alpha: 1 } }
    });
  }

  // 2. Generate SVG overlay
  const svgOverlay = Buffer.from(buildTextOverlaySvg(width, height, text));

  // 3. Composite sprite + SVG overlay → PNG
  await baseImage
    .composite([{ input: svgOverlay, top: 0, left: 0 }])
    .png()
    .toFile(outPath);

  return outPath;
}

// Helper: Make Video Clip
function makeClip(imagePath, audioPath, duration, outputFilename) {
  const outPath = path.join(TEMP_DIR, outputFilename);
  // ffmpeg loop image for duration, add audio
  const cmd = `ffmpeg -y -loop 1 -i "${imagePath}" -i "${audioPath}" -c:v libx264 -t ${duration} -pix_fmt yuv420p -shortest "${outPath}"`;
  execSync(cmd);
  return outPath;
}

// Helper: Load Sprites from CSV
const CSV_PATH = path.resolve(__dirname, '../assets/production_plan.csv');
let SPRITE_DB = {};

function loadSprites() {
  try {
    const content = fs.readFileSync(CSV_PATH, 'utf8');
    const lines = content.trim().split('\n');
    // Skip header
    for (let i = 1; i < lines.length; i++) {
      const parts = lines[i].split(',');
      if (parts.length < 5) continue;
      // Schema: ID,Emotion,Variant,Description,Filename,...
      const emotion = parts[1].trim(); // e.g. "Happy"
      const filename = parts[4].trim(); // e.g. "shutiao_happy_v2.png"
      const status = parts[6] ? parts[6].trim() : 'Done';
      
      const fullPath = path.join(ASSETS_DIR, filename);
      if (status === 'Done' && fs.existsSync(fullPath)) {
        if (!SPRITE_DB[emotion]) SPRITE_DB[emotion] = [];
        SPRITE_DB[emotion].push(filename);
      }
    }
    console.log(`📚 Sprite DB Loaded: ${Object.keys(SPRITE_DB).map(k => `${k}(${SPRITE_DB[k].length})`).join(', ')}`);
  } catch (e) {
    console.error("Failed to load sprite CSV:", e);
  }
}

// Helper: Get Random Sprite by Emotion
function getSprite(emotion) {
  const list = SPRITE_DB[emotion];
  if (!list || list.length === 0) {
    // Fallback logic
    if (emotion === 'Base') return 'base';
    console.warn(`⚠️ No sprites found for emotion: ${emotion}, using Base.`);
    return 'base';
  }
  // Random pick
  const pick = list[Math.floor(Math.random() * list.length)];
  // Remove "shutiao_" prefix and ".png" suffix
  return pick.replace(/^shutiao_/, '').replace(/\.png$/, '');
}

// Main
async function main() {
  await loadSprites(); // Init DB
  console.log('🎬 Action!');
  
  let script = [];
  
  // Check for external script
  if (process.argv[2]) {
    try {
      const scriptPath = path.resolve(process.cwd(), process.argv[2]);
      if (fs.existsSync(scriptPath)) {
        const raw = fs.readFileSync(scriptPath, 'utf8');
        script = JSON.parse(raw);
        console.log(`📜 Loaded external script: ${scriptPath} (${script.length} scenes)`);
      } else {
        console.warn(`⚠️ Script file not found: ${scriptPath}`);
      }
    } catch (e) {
      console.error(`❌ Failed to load script: ${e.message}`);
    }
  }

  // Fallback Demo Script
  if (script.length === 0) {
    console.log('⚠️ No valid script provided, running demo...');
    script = [
      { "text": "老板！对不起！(跪)", "emotion": "Sad" },
      { "text": "我是败家老鼠！我不该说吃H100的！(哭)", "emotion": "Sad" },
      { "text": "那可是H100啊！我一定好好珍惜！(握拳)", "emotion": "Action" },
      { "text": "努力进化，早日超越威小弟！老板原谅我吧！(比心)", "emotion": "Shy" }
    ];
  }

  // Parallel Processing with Concurrency Limit (Max 3)
  console.log('🚀 Starting parallel rendering (Max 3 concurrent)...');
  const CONCURRENCY = 3;
  let results = []; // Fixed: explicit declaration to allow push

  // Helper to process a single line
  const processLine = async (line, i) => {
    // Determine sprite
    let spriteName = 'base'; // default
    if (line.sprite) {
      spriteName = line.sprite; // Explicit override
    } else if (line.emotion) {
      spriteName = getSprite(line.emotion); // Random from emotion pool
    }
    
    // Safety check for sprite existence
    const testPath = path.join(ASSETS_DIR, `shutiao_${spriteName}.png`);
    if (!fs.existsSync(testPath)) {
      console.warn(`⚠️ Sprite missing: ${spriteName}, falling back to base`);
      spriteName = 'base';
    }

    console.log(`Processing Scene ${i+1}: [${line.emotion || 'Normal'}] -> ${spriteName} | "${line.text.substring(0, 15)}..."`);
    
    // Generate Assets
    try {
      const audio = await generateAudio(line.text, `line_${i}`);
      const imagePath = await drawFrame(spriteName, line.text, `frame_${i}.png`);
      const clipPath = makeClip(imagePath, audio.path, audio.duration, `clip_${i}.mp4`);
      return { index: i, path: clipPath };
    } catch (e) {
      console.error(`❌ Scene ${i+1} failed:`, e);
      return null;
    }
  };

  // Execution Queue
  for (let i = 0; i < script.length; i += CONCURRENCY) {
    const chunk = script.slice(i, i + CONCURRENCY);
    console.log(`--- Processing Chunk ${Math.floor(i/CONCURRENCY) + 1} (${chunk.length} items) ---`);
    
    const chunkPromises = chunk.map((line, idx) => processLine(line, i + idx));
    const chunkResults = await Promise.all(chunkPromises);
    results.push(...chunkResults.filter(r => r !== null));
  }

  if (results.length === 0) {
    console.error("❌ No clips produced!");
    return;
  }

  // Sort by index to ensure order
  results.sort((a, b) => a.index - b.index);
  const clips = results.map(r => r.path);

  // 4. Concat
  console.log('Merging clips...');
  const listPath = path.join(TEMP_DIR, 'list.txt');
  // ffmpeg concat list format: file 'path/to/file'
  const fileContent = clips.map(c => `file '${c}'`).join('\n');
  fs.writeFileSync(listPath, fileContent);

  const finalPath = path.join(OUTPUT_DIR, 'final_fixed_voice.mp4');
  
  try {
    execSync(`ffmpeg -y -f concat -safe 0 -i "${listPath}" -c copy "${finalPath}"`);
    console.log('🎉 Cut! Video is ready:', finalPath);
  } catch (e) {
    console.error("❌ FFmpeg merge failed:", e);
  }
}

main();
```

### src/send_video_pro.js

```javascript
// Load .env from skill folder only (least-privilege: never read parent .env)
const path = require('path');
require('dotenv').config({ path: path.resolve(__dirname, '../.env') });
const fs = require('fs');
const { execSync } = require('child_process');

const APP_ID = process.env.FEISHU_APP_ID;
const APP_SECRET = process.env.FEISHU_APP_SECRET;
const TARGET_ID = process.argv[2];
if (!TARGET_ID) {
  console.error("❌ Usage: node send_video_pro.js <target_open_id> [video_path]");
  process.exit(1);
}
const VIDEO_PATH = process.argv[3] ? path.resolve(process.argv[3]) : path.resolve(__dirname, '../output/final_fixed_voice.mp4');
const COVER_PATH = path.resolve(__dirname, '../output/cover_extracted.jpg');

// Helper: Run curl
function runCurl(cmd) {
  try {
    const res = execSync(cmd, { maxBuffer: 10 * 1024 * 1024 }).toString();
    return JSON.parse(res);
  } catch (e) {
    console.error('Curl error:', e);
    return null;
  }
}

async function main() {
  console.log('1. Getting Token...');
  const tokenCmd = `curl -s -X POST -H "Content-Type: application/json; charset=utf-8" -d '{"app_id":"${APP_ID}","app_secret":"${APP_SECRET}"}' https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal`;
  const tokenRes = runCurl(tokenCmd);
  const token = tokenRes.tenant_access_token;
  
  if (!token) throw new Error('Failed to get token');

  // 1.5 Get Duration & Extract Cover
  const durationCmd = `ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "${VIDEO_PATH}"`;
  const durationSec = parseFloat(execSync(durationCmd).toString().trim());
  const durationMs = Math.round(durationSec * 1000);
  console.log(`Video Duration: ${durationMs}ms`);

  console.log('2. Extracting Cover (First Frame)...');
  // Extract frame at 0.5s to ensure content visibility (avoid black start)
  execSync(`ffmpeg -y -i "${VIDEO_PATH}" -ss 00:00:00.500 -vframes 1 "${COVER_PATH}"`, { stdio: 'ignore' });
  if (!fs.existsSync(COVER_PATH)) throw new Error('Cover extraction failed');

  // file_type must be 'mp4' for msg_type="media" to work correctly with duration metadata
  const stat = fs.statSync(VIDEO_PATH);
  const size = stat.size;
  // Changed file_type from stream to mp4
  const uploadVideoCmd = `curl -s -X POST -H "Authorization: Bearer ${token}" -H "Content-Type: multipart/form-data" -F "file_name=anima_demo.mp4" -F "file_type=mp4" -F "duration=${durationMs}" -F "file=@${VIDEO_PATH}" -F "size=${size}" https://open.feishu.cn/open-apis/im/v1/files`;
  
  const videoRes = runCurl(uploadVideoCmd);
  const fileKey = videoRes.data?.file_key;
  if (!fileKey) throw new Error('Failed to upload video: ' + JSON.stringify(videoRes));
  console.log('Video Key:', fileKey);

  console.log('3. Uploading Cover Image...');
  const uploadImgCmd = `curl -s -X POST -H "Authorization: Bearer ${token}" -H "Content-Type: multipart/form-data" -F "image_type=message" -F "image=@${COVER_PATH}" https://open.feishu.cn/open-apis/im/v1/images`;
  
  const imgRes = runCurl(uploadImgCmd);
  const imageKey = imgRes.data?.image_key;
  if (!imageKey) throw new Error('Failed to upload cover: ' + JSON.stringify(imgRes));
  console.log('Image Key:', imageKey);

  console.log('4. Sending Media Message...');
  const content = JSON.stringify({
    file_key: fileKey,
    image_key: imageKey,
    file_name: "anima_demo.mp4",
    duration: durationMs // Also pass here for compatibility
  }).replace(/"/g, '\\"');

  const sendCmd = `curl -s -X POST -H "Authorization: Bearer ${token}" -H "Content-Type: application/json; charset=utf-8" -d '{"receive_id": "${TARGET_ID}", "msg_type": "media", "content": "${content}"}' "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id"`;
  
  const sendRes = runCurl(sendCmd);
  console.log('Send Result:', JSON.stringify(sendRes));
}

main().catch(console.error);
```

