---
name: visual-prompt-engine
description: "Generate diverse, non-repetitive image prompts powered by real visual references from Dribbble and design platforms. USE WHEN: user wants an image prompt, needs creative visual inspiration, asks for design-informed prompts, wants to avoid repetitive AI image generation, or says 'generate a prompt for an image', 'give me a creative image idea', 'make me a unique visual prompt'. DON'T USE WHEN: user wants to generate the image itself (use an image generation tool), wants to edit an existing image, or needs text-only content. EDGE CASES: 'make me an image' → use image generation tool, then optionally this skill for the prompt. 'improve this image prompt' → this skill. 'I keep getting similar AI images' → this skill (solves repetition)."
---

# Visual Prompt Engine

Generate high-quality, diverse image prompts by feeding real visual references into a structured prompt pipeline.

## Problem

AI agents reuse the same visual patterns and clichés when writing image prompts. This skill breaks that cycle by grounding prompts in real, trending design work.

## Architecture

```
Dribbble Scraper → Style Cards → Prompt Generator → Quality Reviewer → Final Prompt
```

## Quick Start

### 1. Collect Visual References

**Recommended: Browser-based collection** (Dribbble blocks automated requests)

Browse `https://dribbble.com/shots/popular` with a browser tool (Camofox, Playwright, etc.), collect shot URLs, titles, and image URLs, then save as JSON:

```bash
python3 scripts/scrape_dribbble.py --method import --import-file manual_shots.json --output data/references.json
```

**Alternative: RSS/HTML** (may be blocked by WAF)

```bash
python3 scripts/scrape_dribbble.py --output data/references.json --count 20
```

The import JSON format: `[{"title": "...", "url": "https://dribbble.com/shots/...", "image_url": "..."}]`

### 2. Build Style Cards

Convert raw references into style cards:

```bash
python3 scripts/style_card.py build --input data/references.json --output data/style_cards.json
```

### 3. Generate Prompts

When the user requests an image prompt:

1. Read `data/style_cards.json` for available visual references
2. Select 1-3 cards relevant to the user's goal
3. Read `references/prompt-patterns.md` for diverse prompt structures
4. Read `references/visual-vocabulary.md` for precise design terminology
5. Compose a prompt combining: user goal + style card elements + varied pattern
6. Check against recent prompts in `data/prompt_history.json` to prevent repetition
7. Append the new prompt to history

### 4. Review and Deliver

Before delivering, verify the prompt:
- Uses specific visual language (not generic adjectives)
- References concrete design elements from the style card
- Follows a pattern different from the last 5 prompts
- Includes composition, lighting, color palette, and mood

## Style Card Schema

See `references/style-card-schema.md` for the full schema. A style card contains:

| Field | Description |
|-------|-------------|
| `palette` | Hex colors extracted from the design |
| `composition` | Layout structure (grid, asymmetric, centered, etc.) |
| `typography` | Font style and weight characteristics |
| `mood` | Emotional tone (bold, minimal, playful, etc.) |
| `textures` | Surface qualities (glass, grain, matte, etc.) |
| `lighting` | Light direction and quality |
| `source_url` | Original Dribbble shot URL |
| `tags` | Design categories |

## Prompt Patterns

See `references/prompt-patterns.md` for 12+ distinct prompt structures that prevent repetition. Rotate through patterns to keep outputs fresh.

## Visual Vocabulary

See `references/visual-vocabulary.md` for precise design terminology covering color, composition, lighting, texture, and typography. Use these terms instead of generic words like "beautiful" or "nice".

## Automation (Optional)

Set up a daily cron to refresh visual references:

```bash
# Run daily to keep references current
python3 scripts/scrape_dribbble.py --output data/references.json --count 20
python3 scripts/style_card.py build --input data/references.json --output data/style_cards.json
```

## Data Directory

The skill stores working data in `data/`:

```
data/
├── references.json      # Raw Dribbble scrape results
├── style_cards.json     # Processed style cards
└── prompt_history.json  # Generated prompts (for deduplication)
```

Create the `data/` directory on first run if it does not exist.

## Dependencies

Python 3.9+ with standard library only. Optional: `requests`, `beautifulsoup4` for live scraping (falls back to Dribbble RSS if not installed).

Install optional dependencies:

```bash
pip install requests beautifulsoup4
```

## [Additional Markdown]

### README.md

# Visual Prompt Engine

Generate diverse, non-repetitive image prompts powered by real visual references from Dribbble.

AI agents tend to reuse the same visual patterns when writing image prompts. This skill breaks that cycle by grounding prompts in real, trending design work collected from Dribbble.

## How It Works

```
Dribbble Scraper → Style Cards → Prompt Generator → Quality Reviewer → Final Prompt
```

1. **Scrape** trending designs from Dribbble (RSS or HTML)
2. **Analyze** each design into a structured style card (colors, composition, mood, textures, lighting)
3. **Generate** image prompts using 12+ distinct patterns to prevent repetition
4. **Review** prompts against history to ensure diversity

## Installation

### ClawHub (OpenClaw)

```bash
clawhub install visual-prompt-engine
```

### OpenClaw (Manual)

Copy the skill folder to your OpenClaw skills directory:

```bash
cp -r visual-prompt-engine ~/.openclaw/skills/
```

### Codex CLI

Copy the skill folder to your Codex skills directory:

```bash
cp -r visual-prompt-engine ~/.codex/skills/
```

### Other AI Agent Tools

This skill follows the standard AgentSkill format (SKILL.md + scripts + references). Copy the folder to wherever your agent tool loads skills from. The `SKILL.md` frontmatter provides the trigger description; the body provides the workflow instructions.

### GitHub

```bash
git clone https://github.com/Abdullah4AI/visual-prompt-engine.git
```

## Quick Start

### 1. Install Dependencies (Optional)

The scraper works with Python standard library via RSS. For HTML scraping:

```bash
pip install requests beautifulsoup4
```

### 2. Collect Visual References

```bash
python3 scripts/scrape_dribbble.py --output data/references.json --count 20
```

### 3. Build Style Cards

```bash
python3 scripts/style_card.py build --input data/references.json --output data/style_cards.json
```

### 4. Ask Your Agent

Tell your AI agent: "Generate an image prompt for [your goal]" and it will use the style cards and prompt patterns to create a unique, design-informed prompt.

## Skill Structure

```
visual-prompt-engine/
├── SKILL.md                          # Agent instructions (trigger + workflow)
├── README.md                         # This file (human documentation)
├── scripts/
│   ├── scrape_dribbble.py            # Collect designs from Dribbble
│   └── style_card.py                 # Build and manage style cards
├── references/
│   ├── prompt-patterns.md            # 12+ diverse prompt structures
│   ├── visual-vocabulary.md          # Precise design terminology
│   └── style-card-schema.md          # Style card JSON schema
└── data/                             # Created at runtime
    ├── references.json               # Raw scrape results
    ├── style_cards.json              # Processed style cards
    └── prompt_history.json           # Prompt dedup history
```

## Scripts

### scrape_dribbble.py

```
Usage: scrape_dribbble.py [--output PATH] [--count N] [--feed popular|recent|animated] [--method rss|html] [--append]

Options:
  --output, -o    Output JSON path (default: data/references.json)
  --count, -c     Number of designs to fetch (default: 20)
  --feed          RSS feed type: popular, recent, animated (default: popular)
  --method        Scraping method: rss (no deps) or html (needs requests+bs4)
  --append        Append to existing file instead of overwriting
```

### style_card.py

```
Commands:
  build    Build style cards from references
  select   Select relevant cards for a prompt goal
  prompt   Generate AI analysis prompt for a card
  stats    Show style card statistics

Examples:
  style_card.py build --input data/references.json --output data/style_cards.json
  style_card.py select --goal "futuristic dashboard" --count 3
  style_card.py prompt --id sc_0001
  style_card.py stats
```

## Automation

Set up a daily cron to keep references fresh:

```bash
# Daily refresh
python3 scripts/scrape_dribbble.py --output data/references.json --count 20 --append
python3 scripts/style_card.py build --input data/references.json --output data/style_cards.json --append
```

## Compatibility

- **Python**: 3.9+
- **Dependencies**: Standard library only (optional: requests, beautifulsoup4)
- **Agent tools**: Any tool supporting the AgentSkill format (OpenClaw, Codex CLI, or custom)
- **Platforms**: macOS, Linux, Windows

## License

MIT

### references/prompt-patterns.md

# Prompt Patterns

Rotate through these patterns to generate diverse, non-repetitive image prompts. Never use the same pattern twice in a row. Track the last pattern used in `data/prompt_history.json`.

## Pattern 1: Color-First

Lead with the color palette, let it define the entire mood.

```
A [composition] scene dominated by [hex colors from palette]. 
[Subject] rendered in [texture] with [lighting]. 
The overall feel is [mood].
```

## Pattern 2: Emotion-Driven

Start from the emotional target, work backward to visuals.

```
Capture the feeling of [mood] through [subject].
Use [composition] framing with [contrast] contrast.
Color palette: [palette]. Surface: [texture].
```

## Pattern 3: Material Study

Focus on textures and materials as the hero.

```
[Subject] crafted from [texture/material].
Shot in [lighting] light, [composition] layout.
Palette restricted to [2-3 colors from palette].
[Depth] perspective with [contrast] tonal range.
```

## Pattern 4: Negative Space

Define what is NOT in the image as much as what is.

```
[Subject] isolated in [negative space description].
Minimal palette: [1-2 colors]. [Composition] alignment.
[Lighting] creates [mood]. No [explicitly exclude common cliches].
```

## Pattern 5: Cinematic Frame

Treat the image as a film still.

```
Film still: [subject] in [setting].
Shot on [camera/lens description]. [Lighting] lighting.
Color graded with [palette] tones. [Mood] atmosphere.
[Depth] with [bokeh/focus description].
```

## Pattern 6: Typography-Informed

Let typographic principles guide the visual structure.

```
[Subject] arranged with [typography-inspired] rhythm.
Visual weight distributed [composition description].
[Palette] with [contrast] contrast between elements.
[Texture] surfaces under [lighting].
```

## Pattern 7: Opposing Forces

Build tension through contrasting elements.

```
[Element A] meets [Element B]: [subject].
[Warm color] against [cool color]. [Organic texture] on [geometric form].
[Lighting] emphasizes the boundary. [Mood A] clashing with [Mood B].
```

## Pattern 8: Time of Day

Anchor the entire visual in a specific moment.

```
[Time of day]: [subject] bathed in [time-appropriate lighting].
[Palette adjusted to time]. [Composition] framing.
The air feels [texture/atmosphere]. [Mood] pervades.
```

## Pattern 9: Scale Play

Manipulate scale to create interest.

```
[Macro/micro] view of [subject].
[Tiny/massive] details reveal [texture].
[Palette] at this scale. [Lighting] from [unexpected direction].
[Composition] emphasizes the [scale relationship].
```

## Pattern 10: Cultural Reference

Root the visual in a specific design movement or era.

```
In the style of [design movement]: [subject].
[Era-appropriate palette]. [Movement-typical composition].
[Texture] reminiscent of [historical reference].
Modern interpretation with [contemporary element].
```

## Pattern 11: Sensory Crossover

Describe non-visual senses to inspire the visual.

```
[Subject] that looks like it [sounds/feels/tastes/smells] like [sensory description].
[Texture] surface. [Palette] evoking [sensation].
[Lighting] as [sensory metaphor]. [Composition] arrangement.
```

## Pattern 12: Deconstructed

Break the subject into abstract components.

```
[Subject] deconstructed into [abstract elements].
[Palette] fragments. [Composition] scattered/arranged.
[Texture] on individual pieces. [Lighting] reveals structure.
[Mood] through [arrangement pattern].
```

## Anti-Patterns (Avoid)

- Generic superlatives: "beautiful", "stunning", "amazing", "gorgeous"
- Vague atmosphere: "ethereal", "dreamy" without specifics
- Overused combos: "neon + cyberpunk", "sunset + silhouette", "bokeh + portrait"
- Empty modifiers: "hyper-realistic", "ultra-detailed", "8K" (unless specifically needed)
- Repetitive structures: starting every prompt with "A [adjective] [noun]"

### references/style-card-schema.md

# Style Card Schema

A style card captures the visual DNA of a design reference. Each field provides specific, actionable information for prompt generation.

## Schema (JSON)

```json
{
  "id": "sc_0001",
  "title": "Design title from source",
  "source_url": "https://dribbble.com/shots/...",
  "image_url": "https://cdn.dribbble.com/...",
  "palette": ["#1A1A2E", "#16213E", "#0F3460", "#E94560"],
  "composition": "asymmetric",
  "typography": "bold geometric sans",
  "mood": ["bold", "energetic"],
  "textures": ["glassmorphism", "grain"],
  "lighting": "neon rim light with dark ambient",
  "depth": "layered with parallax",
  "contrast": "high",
  "style_tags": ["futuristic", "dark-mode", "ui-design"],
  "description": "Brief description of the design",
  "created_at": "2026-01-15T10:30:00Z",
  "analyzed": true
}
```

## Field Descriptions

### id (string, required)
Unique identifier. Format: `sc_NNNN` (zero-padded).

### title (string, required)
Original title from the source platform.

### source_url (string, required)
Link back to the original design on Dribbble or other platform.

### image_url (string)
Direct link to the design image. Used for AI visual analysis.

### palette (array of strings)
3-6 dominant hex colors extracted from the design. Order by visual prominence.

### composition (string)
Layout structure. Values: `centered`, `asymmetric`, `grid`, `split`, `diagonal`, `layered`, `radial`, `scattered`, `stacked`, `bleeding-edge`, `z-pattern`, `f-pattern`, `rule-of-thirds`, `golden-ratio`, `unknown`.

### typography (string)
Font characteristics as a brief description. Examples: "bold geometric sans", "thin serif with wide tracking", "handwritten script", "condensed slab serif".

### mood (array of strings)
2-3 precise emotional descriptors. Use terms from visual-vocabulary.md mood section. Avoid generic words like "beautiful" or "nice".

### textures (array of strings)
Surface qualities present in the design. Values from visual-vocabulary.md texture section.

### lighting (string)
Description of light sources and quality. Combine terms: "[type] from [direction] with [quality]". Example: "soft diffused overhead with warm rim accent".

### depth (string)
Spatial quality. Values: `flat`, `layered`, `isometric`, `parallax`, `deep-field`, `shallow-field`, `atmospheric`, `overlapping`, `unknown`.

### contrast (string)
Tonal range. Values: `high`, `medium`, `low`.

### style_tags (array of strings)
Design style categories. Extracted automatically from title/description, refined by visual analysis.

### description (string)
Brief text description of the design content and notable elements.

### created_at (string, ISO 8601)
Timestamp when the style card was created.

### analyzed (boolean)
Whether an AI agent has visually analyzed the design image and filled in detailed fields. Cards start as `false` and become `true` after visual analysis.

## Analysis Workflow

1. `scrape_dribbble.py` creates raw references
2. `style_card.py build` creates skeleton cards (`analyzed: false`)
3. AI agent views each card's `image_url` and fills in visual fields
4. Agent sets `analyzed: true` after completing analysis
5. Only analyzed cards are used for high-quality prompt generation

### references/visual-vocabulary.md

# Visual Vocabulary

Use precise design terminology instead of generic words. This reference helps generate prompts with professional visual language.

## Color

| Instead of | Use |
|-----------|-----|
| red | crimson, vermillion, scarlet, carmine, ruby, burgundy, coral |
| blue | cobalt, cerulean, navy, indigo, azure, slate, teal, prussian |
| green | emerald, sage, olive, chartreuse, forest, mint, jade, viridian |
| yellow | amber, gold, saffron, marigold, ochre, canary, mustard |
| purple | violet, plum, amethyst, lavender, mauve, aubergine, lilac |
| white | ivory, pearl, cream, bone, chalk, snow, alabaster |
| black | onyx, obsidian, charcoal, jet, ink, ebony, pitch |
| gray | slate, ash, pewter, graphite, smoke, silver, stone |

### Color Relationships
- **Monochromatic**: Single hue, varying saturation and value
- **Complementary**: Opposing hues on the color wheel
- **Analogous**: Adjacent hues, harmonious
- **Triadic**: Three equidistant hues, vibrant
- **Split-complementary**: Base + two adjacent to complement
- **Muted**: Desaturated, grayed tones
- **Saturated**: Pure, vivid, high-chroma

## Composition

| Term | Description |
|------|-------------|
| Rule of thirds | Subject at intersection points |
| Golden ratio | Spiral-based placement |
| Centered/symmetrical | Subject dead center, balanced |
| Asymmetric balance | Unequal weight, visual tension |
| Leading lines | Lines guide eye to subject |
| Frame within frame | Natural borders around subject |
| Negative space | Empty area as design element |
| Bleeding edge | Elements extend beyond canvas |
| Stacked | Vertical layering of elements |
| Grid | Structured rows and columns |
| Scattered | Intentionally dispersed elements |
| Radial | Elements emanate from center |
| Diagonal | Dynamic angled arrangement |
| Z-pattern | Eye follows Z across canvas |
| F-pattern | Eye follows F (top-heavy) |

## Lighting

| Term | Description |
|------|-------------|
| Rembrandt | Triangle of light on shadowed cheek |
| Chiaroscuro | Strong light-dark contrast |
| Rim light | Edge lighting from behind |
| Diffused | Soft, even, no harsh shadows |
| Directional | Single clear light source |
| Ambient | Surrounding environmental light |
| Backlit | Light behind subject (silhouette potential) |
| Top-down | Overhead light source |
| Under-lit | Light from below (dramatic/unnatural) |
| Volumetric | Visible light rays through atmosphere |
| Neon | Colored artificial light sources |
| Golden hour | Warm, low-angle natural light |
| Overcast | Flat, cool, shadowless |
| High-key | Predominantly bright, few shadows |
| Low-key | Predominantly dark, selective highlights |
| Caustics | Light refracted through transparent objects |

## Texture

| Term | Description |
|------|-------------|
| Glassmorphism | Frosted glass, blur, transparency |
| Grain/noise | Film-like granular texture |
| Matte | Non-reflective, flat surface |
| Glossy | Reflective, shiny surface |
| Metallic | Chrome, brushed metal, foil |
| Paper/fiber | Organic, tactile, handmade feel |
| Concrete/stone | Raw, industrial, mineral |
| Liquid | Fluid, flowing, mercury-like |
| Fabric | Woven, knit, draped textile |
| Wood grain | Natural, warm, organic pattern |
| Embossed | Raised surface pattern |
| Debossed | Indented surface pattern |
| Halftone | Dot-based printing pattern |
| Stippled | Point-based texture |
| Weathered | Aged, worn, patinated |
| Crystalline | Faceted, prismatic, gem-like |

## Typography (as visual element)

| Term | Description |
|------|-------------|
| Condensed | Narrow letter width |
| Extended | Wide letter width |
| Slab serif | Thick, blocky serifs |
| Hairline | Ultra-thin strokes |
| Display | Decorative, attention-grabbing |
| Monospace | Fixed-width, technical feel |
| Script | Handwritten, flowing |
| Blackletter | Gothic, medieval |
| Geometric sans | Clean, circle/square based (Futura, Avenir) |
| Humanist sans | Warm, calligraphic influence (Gill Sans) |
| Stencil | Cut-out letter forms |
| Variable weight | Transitioning thickness |

## Depth and Space

| Term | Description |
|------|-------------|
| Flat | No depth, 2D plane |
| Layered | Multiple z-depth planes |
| Isometric | 3D without perspective convergence |
| Parallax | Layers move at different speeds |
| Tilt-shift | Selective focus simulating miniature |
| Forced perspective | Scale manipulation through angle |
| Atmospheric perspective | Distant objects fade/blue |
| Deep field | Everything in sharp focus |
| Shallow field | Narrow focus plane, bokeh |
| Overlapping | Elements stacked in z-space |

## Mood Descriptors (Precise)

| Generic (avoid) | Precise alternatives |
|-----------------|---------------------|
| Beautiful | Refined, polished, harmonious, elegant |
| Cool | Detached, icy, clinical, austere |
| Warm | Inviting, intimate, cozy, amber-toned |
| Dark | Brooding, noir, somber, ominous |
| Light | Airy, buoyant, weightless, luminous |
| Modern | Stripped-back, functional, current, sleek |
| Old | Weathered, nostalgic, patinated, archival |
| Fun | Whimsical, irreverent, bouncy, saturated |
| Serious | Austere, restrained, monumental, grave |
| Calm | Still, meditative, hushed, serene |
| Energetic | Kinetic, charged, pulsing, explosive |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abdullah4ai",
  "slug": "visual-prompt-engine",
  "displayName": "Visual Prompt Engine",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771343400969,
    "commit": "https://github.com/openclaw/skills/commit/f3d28acc3716bba8e8086098da68485f7873bdba"
  },
  "history": []
}
```

### data/references.json

```json
[
  {
    "title": "Finance Dashboard - Dark Mode",
    "url": "https://dribbble.com/shots/example-1",
    "image_url": "https://cdn.dribbble.com/example-1.png",
    "description": "Modern dark mode finance dashboard with glassmorphism cards and gradient accents",
    "published": "2026-02-15",
    "source": "manual_import",
    "scraped_at": "2026-02-17T12:00:00Z"
  },
  {
    "title": "Organic Skincare Brand Identity",
    "url": "https://dribbble.com/shots/example-2",
    "image_url": "https://cdn.dribbble.com/example-2.png",
    "description": "Minimal branding with earth tones, botanical illustrations, and thin serif typography",
    "published": "2026-02-14",
    "source": "manual_import",
    "scraped_at": "2026-02-17T12:00:00Z"
  },
  {
    "title": "Retro Gaming UI Kit",
    "url": "https://dribbble.com/shots/example-3",
    "image_url": "https://cdn.dribbble.com/example-3.png",
    "description": "80s retro neon gaming interface with pixel art elements and CRT scanline effects",
    "published": "2026-02-13",
    "source": "manual_import",
    "scraped_at": "2026-02-17T12:00:00Z"
  },
  {
    "title": "3D Abstract Composition",
    "url": "https://dribbble.com/shots/example-4",
    "image_url": "https://cdn.dribbble.com/example-4.png",
    "description": "Colorful 3D geometric shapes floating in space with soft shadows and pastel gradients",
    "published": "2026-02-12",
    "source": "manual_import",
    "scraped_at": "2026-02-17T12:00:00Z"
  },
  {
    "title": "Brutalist Architecture Portfolio",
    "url": "https://dribbble.com/shots/example-5",
    "image_url": "https://cdn.dribbble.com/example-5.png",
    "description": "Raw concrete brutalist website with bold typography, monochrome palette, and grid layout",
    "published": "2026-02-11",
    "source": "manual_import",
    "scraped_at": "2026-02-17T12:00:00Z"
  }
]
```

### data/style_cards.json

```json
[
  {
    "id": "sc_0001",
    "title": "Finance Dashboard - Dark Mode",
    "source_url": "https://dribbble.com/shots/example-1",
    "image_url": "https://cdn.dribbble.com/example-1.png",
    "palette": [],
    "composition": "unknown",
    "typography": "unknown",
    "mood": [],
    "textures": [],
    "lighting": "unknown",
    "depth": "unknown",
    "contrast": "medium",
    "style_tags": [
      "gradient",
      "glassmorphism",
      "dark-mode",
      "ui-design"
    ],
    "description": "Modern dark mode finance dashboard with glassmorphism cards and gradient accents",
    "created_at": "2026-02-17T15:49:05.911628+00:00",
    "analyzed": false
  },
  {
    "id": "sc_0002",
    "title": "Organic Skincare Brand Identity",
    "source_url": "https://dribbble.com/shots/example-2",
    "image_url": "https://cdn.dribbble.com/example-2.png",
    "palette": [],
    "composition": "unknown",
    "typography": "unknown",
    "mood": [],
    "textures": [],
    "lighting": "unknown",
    "depth": "unknown",
    "contrast": "medium",
    "style_tags": [
      "minimal",
      "organic",
      "illustration",
      "typography",
      "branding"
    ],
    "description": "Minimal branding with earth tones, botanical illustrations, and thin serif typography",
    "created_at": "2026-02-17T15:49:05.911823+00:00",
    "analyzed": false
  },
  {
    "id": "sc_0003",
    "title": "Retro Gaming UI Kit",
    "source_url": "https://dribbble.com/shots/example-3",
    "image_url": "https://cdn.dribbble.com/example-3.png",
    "palette": [],
    "composition": "unknown",
    "typography": "unknown",
    "mood": [],
    "textures": [],
    "lighting": "unknown",
    "depth": "unknown",
    "contrast": "medium",
    "style_tags": [
      "retro",
      "futuristic",
      "ui-design"
    ],
    "description": "80s retro neon gaming interface with pixel art elements and CRT scanline effects",
    "created_at": "2026-02-17T15:49:05.911839+00:00",
    "analyzed": false
  },
  {
    "id": "sc_0004",
    "title": "3D Abstract Composition",
    "source_url": "https://dribbble.com/shots/example-4",
    "image_url": "https://cdn.dribbble.com/example-4.png",
    "palette": [],
    "composition": "unknown",
    "typography": "unknown",
    "mood": [],
    "textures": [],
    "lighting": "unknown",
    "depth": "unknown",
    "contrast": "medium",
    "style_tags": [
      "geometric",
      "gradient",
      "3d"
    ],
    "description": "Colorful 3D geometric shapes floating in space with soft shadows and pastel gradients",
    "created_at": "2026-02-17T15:49:05.911853+00:00",
    "analyzed": false
  },
  {
    "id": "sc_0005",
    "title": "Brutalist Architecture Portfolio",
    "source_url": "https://dribbble.com/shots/example-5",
    "image_url": "https://cdn.dribbble.com/example-5.png",
    "palette": [],
    "composition": "unknown",
    "typography": "unknown",
    "mood": [],
    "textures": [],
    "lighting": "unknown",
    "depth": "unknown",
    "contrast": "medium",
    "style_tags": [
      "bold",
      "brutalist",
      "typography",
      "ui-design"
    ],
    "description": "Raw concrete brutalist website with bold typography, monochrome palette, and grid layout",
    "created_at": "2026-02-17T15:49:05.911868+00:00",
    "analyzed": false
  }
]
```

### scripts/scrape_dribbble.py

```python
#!/usr/bin/env python3
"""
Scrape trending designs from Dribbble for visual reference.
Supports RSS feed (no dependencies) and HTML scraping (requires requests + bs4).
"""

import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen, Request

# Dribbble RSS feeds
FEEDS = {
    "popular": "https://dribbble.com/shots/popular.rss",
    "recent": "https://dribbble.com/shots/recent.rss",
    "animated": "https://dribbble.com/shots/animated.rss",
}

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def fetch_rss(feed_url: str, count: int = 20) -> list[dict]:
    """Fetch designs from Dribbble RSS feed (no external dependencies)."""
    req = Request(feed_url, headers={"User-Agent": USER_AGENT})
    try:
        with urlopen(req, timeout=30) as resp:
            status = resp.getcode()
            xml_data = resp.read()
            if status != 200 or len(xml_data) < 100:
                print(f"RSS returned status {status} or empty body (WAF block likely)", file=sys.stderr)
                print("Tip: Use --method html with Camofox, or import references manually.", file=sys.stderr)
                return []
    except Exception as e:
        print(f"RSS fetch failed: {e}", file=sys.stderr)
        return []

    try:
        root = ET.fromstring(xml_data)
    except ET.ParseError as e:
        print(f"RSS parse failed: {e}", file=sys.stderr)
        return []

    items = root.findall(".//item")

    results = []
    for item in items[:count]:
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        desc = item.findtext("description", "")
        pub_date = item.findtext("pubDate", "")

        # Extract image URL from description HTML
        img_match = re.search(r'src="([^"]+)"', desc)
        img_url = img_match.group(1) if img_match else ""

        # Clean description text
        clean_desc = re.sub(r"<[^>]+>", "", desc).strip()

        results.append({
            "title": title,
            "url": link,
            "image_url": img_url,
            "description": clean_desc[:500],
            "published": pub_date,
            "source": "dribbble_rss",
            "scraped_at": datetime.now(timezone.utc).isoformat(),
        })

    return results


def fetch_html(url: str = "https://dribbble.com/shots/popular", count: int = 20) -> list[dict]:
    """Fetch designs via HTML scraping (requires requests + beautifulsoup4)."""
    try:
        import requests
        from bs4 import BeautifulSoup
    except ImportError:
        print("HTML scraping requires: pip install requests beautifulsoup4", file=sys.stderr)
        print("Falling back to RSS feed...", file=sys.stderr)
        return fetch_rss(FEEDS["popular"], count)

    headers = {"User-Agent": USER_AGENT}
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    shots = soup.select("li.shot-thumbnail-container, div.shot-thumbnail-container")

    if not shots:
        # Fallback: try finding shot links
        shots = soup.select("a[href*='/shots/']")

    results = []
    seen_urls = set()

    for shot in shots:
        if len(results) >= count:
            break

        # Extract link
        link_el = shot if shot.name == "a" else shot.select_one("a[href*='/shots/']")
        if not link_el or not link_el.get("href"):
            continue

        href = link_el["href"]
        if not href.startswith("http"):
            href = f"https://dribbble.com{href}"

        if href in seen_urls:
            continue
        seen_urls.add(href)

        # Extract title
        title = ""
        title_el = shot.select_one(".shot-title, [class*='title']")
        if title_el:
            title = title_el.get_text(strip=True)
        elif link_el.get("title"):
            title = link_el["title"]

        # Extract image
        img_url = ""
        img_el = shot.select_one("img")
        if img_el:
            img_url = img_el.get("src", "") or img_el.get("data-src", "")

        results.append({
            "title": title or "Untitled",
            "url": href,
            "image_url": img_url,
            "description": "",
            "published": "",
            "source": "dribbble_html",
            "scraped_at": datetime.now(timezone.utc).isoformat(),
        })

    return results


def import_manual(input_path: str) -> list[dict]:
    """Import manually collected references from a JSON file.
    
    Use this when automated scraping is blocked. The agent can browse Dribbble
    with a browser tool and save results in this format:
    [{"title": "...", "url": "https://dribbble.com/shots/...", "image_url": "..."}]
    """
    with open(input_path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    
    results = []
    for item in raw:
        results.append({
            "title": item.get("title", "Untitled"),
            "url": item.get("url", ""),
            "image_url": item.get("image_url", ""),
            "description": item.get("description", ""),
            "published": item.get("published", ""),
            "source": "manual_import",
            "scraped_at": datetime.now(timezone.utc).isoformat(),
        })
    return results


def main():
    parser = argparse.ArgumentParser(description="Scrape Dribbble for visual references")
    parser.add_argument("--output", "-o", default="data/references.json", help="Output JSON path")
    parser.add_argument("--count", "-c", type=int, default=20, help="Number of designs to fetch")
    parser.add_argument("--feed", choices=list(FEEDS.keys()), default="popular", help="RSS feed type")
    parser.add_argument("--method", choices=["rss", "html", "import"], default="rss", help="Scraping method (import reads from --import-file)")
    parser.add_argument("--import-file", help="JSON file to import (for --method import)")
    parser.add_argument("--append", action="store_true", help="Append to existing file instead of overwriting")
    args = parser.parse_args()

    # Ensure output directory exists
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Fetch designs
    print(f"Fetching {args.count} designs from Dribbble ({args.method})...")

    if args.method == "import":
        if not args.import_file:
            print("Error: --import-file required with --method import", file=sys.stderr)
            sys.exit(1)
        designs = import_manual(args.import_file)
    elif args.method == "html":
        designs = fetch_html(count=args.count)
    else:
        designs = fetch_rss(FEEDS[args.feed], count=args.count)
        if not designs:
            print("RSS blocked. Trying HTML fallback...", file=sys.stderr)
            designs = fetch_html(count=args.count)

    print(f"Found {len(designs)} designs")

    # Handle append mode
    if args.append and out_path.exists():
        with open(out_path, "r", encoding="utf-8") as f:
            existing = json.load(f)
        existing_urls = {d["url"] for d in existing}
        new_designs = [d for d in designs if d["url"] not in existing_urls]
        designs = existing + new_designs
        print(f"Appended {len(new_designs)} new designs (total: {len(designs)})")

    # Save
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(designs, f, indent=2, ensure_ascii=False)

    print(f"Saved to {out_path}")


if __name__ == "__main__":
    main()
```

### scripts/style_card.py

```python
#!/usr/bin/env python3
"""
Convert raw Dribbble references into structured style cards.
Each style card captures the visual DNA of a design for prompt generation.
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


# Default style analysis prompts for AI agents
ANALYSIS_PROMPT = """Analyze this design and extract a style card with these fields:

- palette: List of 3-6 dominant hex colors
- composition: Layout type (e.g., centered, asymmetric, grid, split, diagonal, layered)
- typography: Font characteristics (e.g., bold sans-serif, thin serif, handwritten, monospace)
- mood: 2-3 emotional descriptors (e.g., bold and energetic, calm and minimal, playful and warm)
- textures: Surface qualities (e.g., glass morphism, grain, matte, metallic, paper)
- lighting: Light description (e.g., soft diffused, harsh directional, neon glow, golden hour)
- depth: Spatial quality (e.g., flat, layered with shadows, 3D perspective, isometric)
- contrast: High/medium/low
- style_tags: Design style categories (e.g., brutalist, minimalist, retro, futuristic, organic)

Return as JSON."""


def build_style_cards(references: list[dict], existing_cards: list[dict] | None = None) -> list[dict]:
    """
    Build style cards from references.
    
    In automated mode (no AI), creates skeleton cards from available metadata.
    The AI agent should enhance these with visual analysis when images are available.
    """
    existing_urls = set()
    if existing_cards:
        existing_urls = {c.get("source_url", "") for c in existing_cards}

    cards = list(existing_cards) if existing_cards else []

    for ref in references:
        if ref["url"] in existing_urls:
            continue

        card = {
            "id": f"sc_{len(cards) + 1:04d}",
            "title": ref.get("title", "Untitled"),
            "source_url": ref["url"],
            "image_url": ref.get("image_url", ""),
            "palette": [],
            "composition": "unknown",
            "typography": "unknown",
            "mood": [],
            "textures": [],
            "lighting": "unknown",
            "depth": "unknown",
            "contrast": "medium",
            "style_tags": _extract_tags(ref),
            "description": ref.get("description", ""),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "analyzed": False,
        }
        cards.append(card)

    return cards


def _extract_tags(ref: dict) -> list[str]:
    """Extract basic style tags from title and description."""
    text = f"{ref.get('title', '')} {ref.get('description', '')}".lower()
    
    tag_keywords = {
        "minimal": ["minimal", "minimalist", "clean", "simple"],
        "bold": ["bold", "strong", "heavy", "thick"],
        "retro": ["retro", "vintage", "80s", "90s", "nostalgic"],
        "futuristic": ["futuristic", "future", "sci-fi", "cyber", "neon"],
        "organic": ["organic", "natural", "nature", "botanical"],
        "geometric": ["geometric", "geometry", "shapes", "angular"],
        "gradient": ["gradient", "gradients", "color transition"],
        "3d": ["3d", "three-dimensional", "isometric", "render"],
        "flat": ["flat", "flat design", "2d"],
        "brutalist": ["brutalist", "brutal", "raw"],
        "glassmorphism": ["glass", "glassmorphism", "frosted", "blur"],
        "dark-mode": ["dark", "dark mode", "dark theme", "night"],
        "illustration": ["illustration", "illustrated", "drawing", "artwork"],
        "typography": ["typography", "type", "lettering", "font"],
        "ui-design": ["ui", "ux", "interface", "app", "dashboard", "website"],
        "branding": ["brand", "branding", "logo", "identity"],
        "motion": ["motion", "animation", "animated", "kinetic"],
        "photography": ["photo", "photography", "photograph"],
    }

    found_tags = []
    for tag, keywords in tag_keywords.items():
        if any(kw in text for kw in keywords):
            found_tags.append(tag)

    return found_tags if found_tags else ["untagged"]


def enhance_card_prompt(card: dict) -> str:
    """Generate a prompt for an AI agent to analyze the design image and fill in the style card."""
    return f"""{ANALYSIS_PROMPT}

Design title: {card['title']}
Design URL: {card['source_url']}
Image URL: {card['image_url']}
Current tags: {', '.join(card['style_tags'])}

Update the style card fields based on your visual analysis."""


def select_cards(cards: list[dict], goal: str, count: int = 3) -> list[dict]:
    """Select the most relevant style cards for a given prompt goal."""
    goal_lower = goal.lower()
    
    scored = []
    for card in cards:
        score = 0
        card_text = f"{card.get('title', '')} {' '.join(card.get('style_tags', []))} {' '.join(card.get('mood', []))} {card.get('description', '')}".lower()
        
        # Score based on keyword overlap
        goal_words = set(re.findall(r'\w+', goal_lower))
        card_words = set(re.findall(r'\w+', card_text))
        overlap = goal_words & card_words
        score += len(overlap) * 2
        
        # Bonus for analyzed cards
        if card.get("analyzed"):
            score += 1
        
        # Bonus for cards with complete data
        if card.get("palette"):
            score += 1
        if card.get("mood"):
            score += 1
            
        scored.append((score, card))
    
    scored.sort(key=lambda x: x[0], reverse=True)
    return [card for _, card in scored[:count]]


def main():
    parser = argparse.ArgumentParser(description="Build and manage style cards from visual references")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Build command
    build_parser = subparsers.add_parser("build", help="Build style cards from references")
    build_parser.add_argument("--input", "-i", default="data/references.json", help="Input references JSON")
    build_parser.add_argument("--output", "-o", default="data/style_cards.json", help="Output style cards JSON")
    build_parser.add_argument("--append", action="store_true", help="Append to existing cards")

    # Select command
    select_parser = subparsers.add_parser("select", help="Select relevant cards for a goal")
    select_parser.add_argument("--cards", "-c", default="data/style_cards.json", help="Style cards JSON")
    select_parser.add_argument("--goal", "-g", required=True, help="Prompt goal description")
    select_parser.add_argument("--count", "-n", type=int, default=3, help="Number of cards to select")

    # Prompt command
    prompt_parser = subparsers.add_parser("prompt", help="Generate analysis prompt for a card")
    prompt_parser.add_argument("--cards", "-c", default="data/style_cards.json", help="Style cards JSON")
    prompt_parser.add_argument("--id", required=True, help="Style card ID to analyze")

    # Stats command
    subparsers.add_parser("stats", help="Show style card statistics")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    if args.command == "build":
        input_path = Path(args.input)
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        if not input_path.exists():
            print(f"Error: {input_path} not found. Run scrape_dribbble.py first.", file=sys.stderr)
            sys.exit(1)

        with open(input_path, "r", encoding="utf-8") as f:
            references = json.load(f)

        existing = None
        if args.append and output_path.exists():
            with open(output_path, "r", encoding="utf-8") as f:
                existing = json.load(f)

        cards = build_style_cards(references, existing)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(cards, f, indent=2, ensure_ascii=False)

        analyzed = sum(1 for c in cards if c.get("analyzed"))
        print(f"Built {len(cards)} style cards ({analyzed} analyzed)")
        print(f"Saved to {output_path}")

    elif args.command == "select":
        cards_path = Path(args.cards)
        if not cards_path.exists():
            print(f"Error: {cards_path} not found.", file=sys.stderr)
            sys.exit(1)

        with open(cards_path, "r", encoding="utf-8") as f:
            cards = json.load(f)

        selected = select_cards(cards, args.goal, args.count)
        print(f"Selected {len(selected)} cards for: {args.goal}\n")
        for card in selected:
            print(f"  [{card['id']}] {card['title']}")
            print(f"    Tags: {', '.join(card.get('style_tags', []))}")
            print(f"    URL: {card['source_url']}")
            print()

    elif args.command == "prompt":
        cards_path = Path(args.cards)
        if not cards_path.exists():
            print(f"Error: {cards_path} not found.", file=sys.stderr)
            sys.exit(1)

        with open(cards_path, "r", encoding="utf-8") as f:
            cards = json.load(f)

        card = next((c for c in cards if c["id"] == args.id), None)
        if not card:
            print(f"Error: Card {args.id} not found.", file=sys.stderr)
            sys.exit(1)

        print(enhance_card_prompt(card))

    elif args.command == "stats":
        cards_path = Path("data/style_cards.json")
        if not cards_path.exists():
            print("No style cards found. Run 'build' first.")
            return

        with open(cards_path, "r", encoding="utf-8") as f:
            cards = json.load(f)

        analyzed = sum(1 for c in cards if c.get("analyzed"))
        all_tags = {}
        for card in cards:
            for tag in card.get("style_tags", []):
                all_tags[tag] = all_tags.get(tag, 0) + 1

        print(f"Total cards: {len(cards)}")
        print(f"Analyzed: {analyzed}")
        print(f"Pending analysis: {len(cards) - analyzed}")
        print(f"\nTop tags:")
        for tag, count in sorted(all_tags.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"  {tag}: {count}")


if __name__ == "__main__":
    main()
```

