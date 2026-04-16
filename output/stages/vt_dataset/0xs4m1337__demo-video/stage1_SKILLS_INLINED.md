---
name: demo-video
description: Create product demo videos by automating browser interactions and capturing frames. Use when the user wants to record a demo, walkthrough, product showcase, or interactive video of a web application. Supports Playwright CDP screencast for high-quality capture and FFmpeg for video encoding.
---

# Demo Video Creator

Create polished product demo videos by automating browser interactions.

## Overview

1. **Plan** the demo sequence (pages, interactions, timing)
2. **Record** frames using Playwright CDP screencast
3. **Encode** to video with FFmpeg

## Quick Start

### Prerequisites

- Clawdbot browser running (`browser action=start profile=clawd`)
- App accessible via browser (localhost or remote)
- FFmpeg installed for encoding

### Recording Workflow

1. Start the Clawdbot browser if not running
2. Navigate to the app manually or via `browser action=open`
3. Customize `scripts/record-demo.js` for the target app
4. Run: `node scripts/record-demo.js`
5. Encode: `bash scripts/frames-to-video.sh`

## Planning a Demo

See `references/demo-planning.md` for guidance on:
- Structuring demo sequences
- Timing and pacing
- Interaction patterns
- What makes demos compelling

## Scripts

### `scripts/record-demo.js`

Template Playwright script that:
- Connects to Clawdbot browser via CDP
- Starts screencast capture (JPEG frames)
- Executes demo sequence (navigation, clicks, hovers, typing)
- Saves frames to output directory

**Customize for each demo:**
- `DEMO_SEQUENCES` array - define pages and interactions
- `OUTPUT_DIR` - where to save frames
- `FRAME_SKIP` - skip every Nth frame (lower = more frames)

### `scripts/frames-to-video.sh`

FFmpeg encoding script with presets:
- `mp4` - H.264, good quality/size balance (default)
- `gif` - Animated GIF for embedding
- `webm` - VP9, smaller files

Usage: `./frames-to-video.sh [input_dir] [output_name] [format]`

## Interaction Patterns

```javascript
// Navigation
await page.goto('http://localhost/dashboard');
await page.waitForTimeout(2000);

// Click element
await page.locator('button:has-text("Create")').click();
await page.waitForTimeout(500);

// Hover (show tooltips, hover states)
await page.locator('.card').first().hover();
await page.waitForTimeout(1000);

// Type text
await page.locator('input[placeholder="Search"]').fill('query');
await page.waitForTimeout(500);

// Press key
await page.keyboard.press('Enter');
await page.keyboard.press('Escape');

// Scroll
await page.evaluate(() => window.scrollBy(0, 300));
```

## Tips

- **Timing**: 2s on page load, 0.5-1s between interactions, 1.5s to show results
- **Frame skip**: Use 3-5 for smooth video, 8-10 for smaller files
- **Quality**: 85-90 JPEG quality balances size and clarity
- **Resolution**: Browser window size determines output resolution
- **Loops**: GIFs should loop seamlessly - end where you started

## [Additional Markdown]

### references/demo-planning.md

# Demo Planning Guide

How to plan and structure effective product demos.

## Demo Structure

### 1. Hook (5-10 seconds)
Start with the most impressive or valuable feature. Grab attention immediately.

### 2. Core Flow (30-60 seconds)
Show the primary use case end-to-end:
- User action → System response → Value delivered
- Keep it focused on ONE workflow

### 3. Key Features (15-30 seconds each)
Highlight 2-3 differentiating features:
- Show, don't tell
- Each feature gets its own mini-sequence

### 4. Polish Moments (throughout)
Sprinkle micro-interactions that show quality:
- Hover states, transitions, animations
- Loading states, feedback
- Keyboard shortcuts

## Timing Guidelines

| Action | Duration |
|--------|----------|
| Page load | 2-3 seconds |
| Read content | 1.5-2 seconds |
| Button click | 0.5 seconds |
| Dropdown open | 1-1.5 seconds |
| Form filling | 0.5s per field |
| Show result | 2-3 seconds |
| Transition | 0.5 seconds |

**Total demo length:**
- Quick teaser: 15-30 seconds
- Feature highlight: 45-60 seconds  
- Full walkthrough: 2-3 minutes max

## Interaction Patterns

### Show Interactivity
```javascript
// Hover to reveal tooltips/states
await element.hover();
await page.waitForTimeout(1000);

// Click to expand/show more
await element.click();
await page.waitForTimeout(1500);
```

### Natural Text Input
```javascript
// Type slowly for readability
await input.type('search query', { delay: 100 });
```

### Scroll to Reveal
```javascript
// Smooth scroll
await page.evaluate(() => {
  window.scrollBy({ top: 300, behavior: 'smooth' });
});
await page.waitForTimeout(1000);
```

### Drag and Drop
```javascript
// Simulate drag
await page.locator('.draggable').dragTo(page.locator('.dropzone'));
```

## What Makes Demos Compelling

### Do
- Start at a meaningful state (data pre-populated)
- Show real-looking data, not "Test User" and "Lorem ipsum"
- Capture hover states, micro-interactions
- End on a satisfying completion (success toast, result)
- Match the rhythm users would actually experience

### Don't
- Rush through complex features
- Show error states (unless that's the point)
- Include loading spinners longer than 1 second
- Record empty states or onboarding flows (unless relevant)
- Leave dropdowns/modals open when moving to next section

## Demo Checklist

Before recording:
- [ ] App in demo-ready state (good data, clean UI)
- [ ] Browser window sized appropriately (1280x720 or 1920x1080)
- [ ] No notifications, popups, or dev tools visible
- [ ] Sequences written and tested manually first

After recording:
- [ ] Watch full playback at 1x speed
- [ ] Check for timing issues (too fast/slow)
- [ ] Verify all interactions are visible
- [ ] Trim any dead time at start/end


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xs4m1337",
  "slug": "demo-video",
  "displayName": "Demo Video Creator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769608277393,
    "commit": "https://github.com/openclaw/skills/commit/a9a35a790b40b4ede99f271a3c753c10b5867609"
  },
  "history": []
}
```

### scripts/frames-to-video.sh

```shell
#!/bin/bash
#
# Convert captured frames to video
#
# Usage: ./frames-to-video.sh [input_dir] [output_name] [format]
#
# Arguments:
#   input_dir   - Directory containing frame_*.jpg files (default: ./demo-frames)
#   output_name - Output filename without extension (default: demo)
#   format      - mp4, gif, or webm (default: mp4)
#
# Examples:
#   ./frames-to-video.sh
#   ./frames-to-video.sh ./demo-frames my-demo mp4
#   ./frames-to-video.sh ./frames product-tour gif

set -e

INPUT_DIR="${1:-./demo-frames}"
OUTPUT_NAME="${2:-demo}"
FORMAT="${3:-mp4}"

# Validate input
if [ ! -d "$INPUT_DIR" ]; then
    echo "❌ Error: Input directory not found: $INPUT_DIR"
    exit 1
fi

FRAME_COUNT=$(ls -1 "$INPUT_DIR"/frame_*.jpg 2>/dev/null | wc -l)
if [ "$FRAME_COUNT" -eq 0 ]; then
    echo "❌ Error: No frame_*.jpg files found in $INPUT_DIR"
    exit 1
fi

echo "🎬 Converting $FRAME_COUNT frames to $FORMAT..."
echo "   Input:  $INPUT_DIR"
echo "   Output: ${OUTPUT_NAME}.${FORMAT}"
echo ""

case "$FORMAT" in
    mp4)
        # H.264 MP4 - Good quality, widely compatible
        ffmpeg -y -framerate 30 \
            -pattern_type glob -i "$INPUT_DIR/frame_*.jpg" \
            -c:v libx264 \
            -preset medium \
            -crf 23 \
            -pix_fmt yuv420p \
            -movflags +faststart \
            "${OUTPUT_NAME}.mp4"
        echo "✅ Created ${OUTPUT_NAME}.mp4"
        ;;
        
    gif)
        # Animated GIF - Good for embedding, larger files
        # Two-pass for better quality: generate palette, then encode
        ffmpeg -y -framerate 15 \
            -pattern_type glob -i "$INPUT_DIR/frame_*.jpg" \
            -vf "fps=15,scale=800:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=256:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=5" \
            "${OUTPUT_NAME}.gif"
        echo "✅ Created ${OUTPUT_NAME}.gif"
        ;;
        
    webm)
        # VP9 WebM - Smaller files, good quality
        ffmpeg -y -framerate 30 \
            -pattern_type glob -i "$INPUT_DIR/frame_*.jpg" \
            -c:v libvpx-vp9 \
            -crf 30 \
            -b:v 0 \
            -pix_fmt yuv420p \
            "${OUTPUT_NAME}.webm"
        echo "✅ Created ${OUTPUT_NAME}.webm"
        ;;
        
    *)
        echo "❌ Error: Unknown format '$FORMAT'. Use: mp4, gif, or webm"
        exit 1
        ;;
esac

# Show file info
echo ""
ls -lh "${OUTPUT_NAME}.${FORMAT}"
```

### scripts/record-demo.js

```javascript
#!/usr/bin/env node
/**
 * Demo Video Recorder
 * 
 * Records browser interactions as frames using Playwright CDP screencast.
 * Customize DEMO_SEQUENCES for your app.
 * 
 * Usage: node record-demo.js
 * 
 * Prerequisites:
 * - Clawdbot browser running (browser action=start profile=clawd)
 * - App accessible in browser
 */

const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

// ============== CONFIGURATION ==============

const CONFIG = {
  // CDP endpoint for Clawdbot browser
  cdpEndpoint: 'http://127.0.0.1:18800',
  
  // Output settings
  outputDir: './demo-frames',
  frameSkip: 5,           // Keep every Nth frame (lower = more frames, smoother video)
  jpegQuality: 90,        // 1-100, higher = better quality, larger files
  
  // URL pattern to find the target page (or null to use first page)
  targetUrlPattern: 'localhost',
};

// ============== DEMO SEQUENCES ==============
// Customize this array for your app

const DEMO_SEQUENCES = [
  {
    name: 'Dashboard Overview',
    steps: async (page) => {
      await page.goto('http://localhost/dashboard');
      await page.waitForTimeout(2000);
      
      // Hover over a metric card
      const card = page.locator('[class*="card"]').first();
      if (await card.isVisible()) {
        await card.hover();
        await page.waitForTimeout(1000);
      }
      await page.waitForTimeout(1500);
    }
  },
  
  {
    name: 'Feature Interaction',
    steps: async (page) => {
      // Example: Click a button, show dropdown
      const button = page.locator('button:has-text("Create")').first();
      if (await button.isVisible()) {
        await button.click();
        await page.waitForTimeout(1500);
        await page.keyboard.press('Escape');
      }
      await page.waitForTimeout(1000);
    }
  },
  
  {
    name: 'Form Input',
    steps: async (page) => {
      // Example: Type in a search box
      const input = page.locator('input[placeholder*="Search"]').first();
      if (await input.isVisible()) {
        await input.fill('example query');
        await page.waitForTimeout(500);
        await page.keyboard.press('Enter');
        await page.waitForTimeout(2000);
      }
    }
  },
];

// ============== RECORDING ENGINE ==============

async function recordDemo() {
  console.log('🎬 Starting demo recording...\n');
  
  // Connect to browser
  const browser = await chromium.connectOverCDP(CONFIG.cdpEndpoint);
  const context = browser.contexts()[0];
  const pages = context.pages();
  
  // Find target page
  let page = CONFIG.targetUrlPattern
    ? pages.find(p => p.url().includes(CONFIG.targetUrlPattern)) || pages[0]
    : pages[0];
  
  console.log(`📍 Recording page: ${page.url()}\n`);
  
  // Start screencast
  const client = await page.context().newCDPSession(page);
  await client.send('Page.startScreencast', {
    format: 'jpeg',
    quality: CONFIG.jpegQuality,
    everyNthFrame: 1
  });
  
  const frames = [];
  client.on('Page.screencastFrame', async (event) => {
    frames.push(Buffer.from(event.data, 'base64'));
    await client.send('Page.screencastFrameAck', { sessionId: event.sessionId });
  });
  
  // Execute demo sequences
  for (const sequence of DEMO_SEQUENCES) {
    console.log(`▶️  ${sequence.name}...`);
    try {
      await sequence.steps(page);
    } catch (err) {
      console.warn(`   ⚠️  Error: ${err.message}`);
    }
  }
  
  // Stop recording
  await client.send('Page.stopScreencast');
  console.log(`\n📸 Captured ${frames.length} raw frames`);
  
  // Save frames (with skip)
  const outputDir = path.resolve(CONFIG.outputDir);
  if (fs.existsSync(outputDir)) {
    fs.rmSync(outputDir, { recursive: true });
  }
  fs.mkdirSync(outputDir, { recursive: true });
  
  let savedCount = 0;
  for (let i = 0; i < frames.length; i += CONFIG.frameSkip) {
    const filename = `frame_${String(savedCount).padStart(5, '0')}.jpg`;
    fs.writeFileSync(path.join(outputDir, filename), frames[i]);
    savedCount++;
  }
  
  console.log(`💾 Saved ${savedCount} frames to ${outputDir}`);
  console.log('\n✅ Recording complete!');
  console.log(`\nNext: Run frames-to-video.sh to encode:\n  ./scripts/frames-to-video.sh ${CONFIG.outputDir} demo mp4`);
}

recordDemo().catch(console.error);
```

