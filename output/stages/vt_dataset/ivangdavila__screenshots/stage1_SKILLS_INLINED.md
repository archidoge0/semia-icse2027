---
name: Screenshots
slug: screenshots
version: 1.0.1
description: Create professional App Store and Google Play screenshots with automatic sizing, device frames, marketing copy, and iterative visual learning.
changelog: Preferences now persist across skill updates
metadata: {"clawdbot":{"emoji":"📱","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Context | File |
|---------|------|
| Store dimensions and specs | `specs.md` |
| Marketing text overlays | `text-style.md` |
| Visual templates by category | `templates.md` |
| Full creation workflow | `workflow.md` |
| Learning from feedback | `feedback.md` |

## Memory Storage

User preferences stored at `~/screenshots/memory.md`. Read on activation.

**Format:**
```markdown
# Screenshots Memory

## Style Preferences
- style: dominant-color | gradient | minimal | dark | light
- fonts: preferred headline fonts
- frames: with-frame | frameless | floating
- tone: punchy | descriptive | minimal

## Learned Patterns
- templates that converted well
- font/size combinations that worked
```

Create folder on first use: `mkdir -p ~/screenshots`

## Workspace Structure

```
~/screenshots/
├── memory.md              # Style preferences (persistent)
├── {app-slug}/
│   ├── config.md          # Brand: colors, fonts, style
│   ├── raw/               # Raw simulator/device captures
│   ├── v1/, v2/           # Version exports
│   └── latest -> v2/      # Symlink to current
└── templates/             # Reusable visual templates
```

## Core Workflow

1. **Intake** — Get raw screenshots + app icon + brand colors
2. **Size** — Generate all required dimensions per `specs.md`
3. **Style** — Apply backgrounds, device frames, text overlays
4. **Review** — Use vision to verify quality before sending
5. **Iterate** — Adjust based on user feedback
6. **Export** — Organize by store/device/language

## Quality Checklist

Use vision model to verify EVERY screenshot set:
- [ ] Text readable at thumbnail size?
- [ ] No text in unsafe zones (corners, notch area)?
- [ ] Consistent style across all screenshots?
- [ ] Device frames match the target size?
- [ ] Colors harmonious with app branding?

**If ANY check fails** → fix before presenting to user.

## Versioning Rules

- **Never overwrite** — each batch goes in `v{n}/`
- **Symlink `latest`** to current approved version
- **config.md** stores brand decisions for regeneration
- **Compare versions** when user says "go back to the old style"

## [Additional Markdown]

### feedback.md

# Screenshot Learning System

## What to Track

### Successful Patterns
When user approves or gives positive feedback:
- Template used (gradient style, device frame)
- Text style (punchy/descriptive, position)
- Color approach (extracted from app, custom)
- Layout pattern

### Failed Patterns
When user rejects or requests major changes:
- What didn't work
- Why (if stated)
- What was changed to fix it

### User Corrections
When user overrides agent judgment:
- Agent's original choice
- User's correction
- Reasoning (ask if not stated)

---

## Storage Format

Update `~/screenshots/learnings.md`:

```markdown
# Screenshot Learnings

## Templates That Work
- [Fitness apps] Vibrant gradient + floating frame = high approval
- [Finance apps] Dark minimal + frameless = professional feel
- [Date] What worked for {app}

## Templates That Failed
- [Date] {app}: tried X, user wanted Y because Z

## Text Patterns
- Punchy 2-3 word headlines > long descriptive ones
- Bottom text position works for most categories
- German translations need 20% more space

## Color Patterns  
- Extracting from app icon: good starting point
- Gradient from primary→darker: safe choice
- User {name} prefers minimal/subtle backgrounds

## Device Frames
- 2024+ use iPhone 15 Pro frames (no notch visible)
- Frameless trending for productivity apps

## Per-User Notes
### {user-name}
- Prefers: {style notes}
- Avoid: {what they don't like}
```

---

## Learning Loop

### After Each Project
1. Was it approved first try? → Note what worked
2. Required iterations? → Note what was changed
3. Any explicit feedback? → Record verbatim

### Before New Projects
1. Check `learnings.md` for same app category
2. Check for this user's preferences
3. Apply successful patterns as starting point

### Quarterly Review
1. What patterns keep working?
2. What assumptions proved wrong?
3. Update default templates based on data

---

## Feedback Questions

Ask after completion:
- "Did the hero screenshot capture the right message?"
- "Any style adjustments for next time?"
- "Which screenshot(s) do you think will convert best?"

Don't ask:
- Generic "how did I do?"
- Too many questions (keep it short)

---

## Pattern Evolution

### Track Trends
App store screenshot styles evolve:
- 2023: Gradient backgrounds everywhere
- 2024: Cleaner, more minimal
- Track what current top apps are doing

### Update Defaults
When patterns shift:
1. Note new trend in learnings
2. Test with next project
3. If positive response, update `templates.md`

---

## Vision Model Self-Check

After generating screenshots, ask vision model:
1. "Rate this screenshot set 1-10 for professionalism"
2. "What's the weakest screenshot and why?"
3. "Does this match the quality of top App Store apps?"

If score < 7 or clear issues identified → iterate before showing user.

Record vision feedback in learnings:
- "Vision caught: text too small on screenshot 3"
- "Vision suggested: stronger contrast needed"

### specs.md

# Screenshot Specifications

## Apple App Store

### Required iPhone Sizes
| Display | Devices | Dimensions (px) | Aspect |
|---------|---------|-----------------|--------|
| 6.7" | iPhone 15 Pro Max, 14 Pro Max | 1290 × 2796 | 9:19.5 |
| 6.5" | iPhone 14 Plus, 11 Pro Max, XS Max | 1242 × 2688 | 9:19.5 |
| 5.5" | iPhone 8 Plus, 7 Plus, 6s Plus | 1242 × 2208 | 9:16 |

### Required iPad Sizes
| Display | Devices | Dimensions (px) |
|---------|---------|-----------------|
| 12.9" (3rd gen+) | iPad Pro 12.9" | 2048 × 2732 |
| 12.9" (2nd gen) | iPad Pro 12.9" 2017 | 2048 × 2732 |
| 11" | iPad Pro 11", Air (5th gen) | 1668 × 2388 |

### Format Requirements
- **Format:** PNG or JPEG (PNG preferred)
- **Color space:** sRGB or P3
- **Max file size:** 500 KB per screenshot (compressed)
- **Quantity:** 1-10 screenshots per localization
- **No alpha/transparency** — will be rejected

### Safe Zones
- **Top:** 44px (status bar area)
- **Bottom:** 34px (home indicator on notched devices)
- **Corners:** Avoid placing critical text in corners (rounded displays)

---

## Google Play Store

### Phone Screenshots
| Type | Dimensions | Notes |
|------|------------|-------|
| Phone | 1080 × 1920 to 1080 × 2400 | 16:9 to 9:20 aspect |
| Minimum | 320px shortest side | |
| Maximum | 3840px any side | |

### Tablet Screenshots
| Type | Dimensions | Notes |
|------|------------|-------|
| 7" tablet | 1200 × 1920 | Optional |
| 10" tablet | 1600 × 2560 | Optional |

### Feature Graphic
- **Required:** 1024 × 500 px
- **Used in:** Play Store header, promotional spots
- **No text in edges** — may be cropped

### Format Requirements
- **Format:** PNG or JPEG
- **Max file size:** 8 MB per image
- **Quantity:** 2-8 screenshots (minimum 2)

---

## Generation Strategy

### From Raw Captures

1. **Capture at highest resolution** (iPhone 15 Pro Max simulator)
2. **Generate smaller sizes by scaling down:**
   - 6.7" → source
   - 6.5" → scale + adjust margins
   - 5.5" → scale + center crop (different aspect ratio)

### Aspect Ratio Handling

When source aspect ≠ target aspect:
- **Letterbox:** Add background bars (preserves full content)
- **Center crop:** Cut edges (loses content, looks cleaner)
- **Scale + reframe:** Adjust text overlay positions per size

Default: letterbox with gradient background matching app colors.

---

## Pre-Upload Validation

Check before upload:
- [ ] All required sizes present
- [ ] No transparency
- [ ] File sizes under limits
- [ ] No placeholder/debug text visible
- [ ] No status bar with wrong time/carrier
- [ ] Device frame matches target device

### templates.md

# Visual Templates

## Template Categories

### By App Type

| Category | Background Style | Device Frame | Text Position |
|----------|------------------|--------------|---------------|
| Productivity | Clean gradient | Modern iPhone | Top |
| Finance | Dark, minimal | Frameless | Bottom |
| Health/Fitness | Vibrant gradient | Floating angle | Top |
| Social | Colorful, playful | With frame | Overlay |
| Utilities | Solid or subtle | Frameless | Top or none |
| Games | Dynamic, themed | None (full bleed) | Integrated |
| Kids | Bright, illustrated | Fun frame | Large text |

---

## Background Styles

### Gradient Types
```
Linear: Top-to-bottom, brand primary → darker
Radial: Center light, edges dark
Mesh: Multi-color organic gradients (trending)
```

### Color Extraction
1. Get dominant color from app icon
2. Create complementary or analogous palette
3. Light version = pastel/tinted white
4. Dark version = deep/rich tones

### Patterns
- **Subtle:** Noise texture, light geometric
- **Bold:** Abstract shapes, brand patterns
- **Photo:** Blurred app screenshot as background

---

## Device Frame Styles

### With Frame
- Real device mockup (iPhone 15 Pro, Pixel 8)
- Shows device as object
- Good for: premium apps, showcasing hardware integration

### Frameless
- Just the screen, rounded corners
- Clean, modern look
- Good for: productivity, utilities, minimal brands

### Floating Angle
- Device tilted 5-15 degrees
- Drop shadow for depth
- Good for: fitness, lifestyle, dynamic apps

### Full Bleed
- Screenshot fills entire image
- No visible device
- Good for: games, immersive experiences

---

## Layout Templates

### Centered Portrait
```
┌─────────────────┐
│                 │
│    HEADLINE     │
│                 │
│   ┌─────────┐   │
│   │         │   │
│   │  DEVICE │   │
│   │         │   │
│   └─────────┘   │
│                 │
└─────────────────┘
```

### Bottom Text
```
┌─────────────────┐
│   ┌─────────┐   │
│   │         │   │
│   │  DEVICE │   │
│   │         │   │
│   └─────────┘   │
│                 │
│    HEADLINE     │
│    subtext      │
└─────────────────┘
```

### Split Feature
```
┌─────────────────┐
│  HEADLINE       │
│                 │
│ ┌─────┐ ┌─────┐ │
│ │ OLD │ │ NEW │ │
│ └─────┘ └─────┘ │
│  Before   After │
└─────────────────┘
```

### Multi-Screen
```
┌─────────────────┐
│    HEADLINE     │
│                 │
│ ┌───┐ ┌───┐ ┌───┐│
│ │ 1 │ │ 2 │ │ 3 ││
│ └───┘ └───┘ └───┘│
│                 │
└─────────────────┘
```

---

## What Converts

Based on industry patterns:
1. **Show the app, not just talk about it** — real UI beats abstract
2. **One message per screenshot** — don't cram features
3. **Social proof on later screenshots** — ratings, reviews
4. **Consistent visual story** — feels like one brand
5. **Hero screenshot = make or break** — spend extra time here

## Anti-Patterns

Avoid:
- Stock photo backgrounds (looks cheap)
- Too much text (people don't read)
- Inconsistent styles between screenshots
- Outdated device frames (iPhone X in 2026)
- Competitor mentions (against store policies)

### text-style.md

# Screenshot Text Style

## Headline Principles

### Structure
- **Short:** 2-5 words per headline
- **Benefit-focused:** What user GETS, not what app DOES
- **Action verbs:** Start with action when possible

### Examples by Tone

**Punchy:**
- "Track effortlessly."
- "Never forget."
- "Inbox zero. Finally."

**Descriptive:**
- "See your progress at a glance"
- "Smart reminders that actually work"
- "Every receipt, organized"

**Minimal:**
- "Simple."
- "Focus."
- "Track. Plan. Done."

---

## Text Placement

### Positions
- **Top third:** Headline above screenshot
- **Bottom third:** Headline below screenshot  
- **Overlay:** Text on top of screenshot (needs contrast)

### Safe Zones
Never place text:
- Within 44px of top edge (status bar)
- Within 34px of bottom (home indicator)
- In corners (rounded display clips)

### Readability at Thumbnail Size
Test: Can you read the headline when screenshot is 150px wide?
- If no → increase font size
- If no → reduce word count
- If still no → simplify message

---

## Typography

### Font Pairing
- **Headline:** Bold sans-serif (SF Pro Display, Inter, Poppins)
- **Subheadline:** Regular weight, smaller size
- **Avoid:** More than 2 fonts per screenshot set

### Minimum Sizes
- Headlines: 60px minimum (for thumbnail readability)
- Subheadlines: 36px minimum
- Captions: 24px minimum (optional, often unnecessary)

### Contrast Requirements
- Light text on dark: Use white or very light
- Dark text on light: Use black or very dark
- Never: Gray text, low contrast combinations

---

## Per-Screenshot Structure

### Screenshot 1 (Hero)
- Strongest value proposition
- Most polished visual
- Often: "What is this app?"

### Screenshots 2-4 (Features)
- One key feature per screenshot
- Show the feature in action
- Connect to user benefit

### Screenshots 5-6 (Proof/Polish)
- Social proof, reviews, awards
- Unique differentiators
- "Why us vs competitors"

---

## Localization Notes

When translating:
- **German:** Tends to be 30% longer — may need smaller font
- **Japanese/Chinese:** May need different line height
- **RTL (Arabic/Hebrew):** Mirror layout AND text direction
- **Cultural:** Some imagery/colors have different meanings

Use native speaker review when possible. Machine translation is starting point only.

### workflow.md

# Screenshot Creation Workflow

## Phase 1: Project Setup

### Create Project Folder
```
mkdir -p ~/screenshots/{app-slug}/raw
cd ~/screenshots/{app-slug}
```

### Create Config
Write `config.md`:
```markdown
# {App Name} Screenshots

## Brand
- **Primary color:** #XXXXXX
- **Secondary color:** #XXXXXX
- **Font:** {Font name}

## Style
- **Background:** gradient | solid | image
- **Device frame:** with-frame | frameless | floating
- **Text position:** top | bottom | overlay

## Target Stores
- [ ] App Store
- [ ] Google Play

## Languages
- [ ] English
- [ ] Spanish
- [ ] ...
```

---

## Phase 2: Raw Capture

### Simulator Screenshots (Recommended)
1. Run app in iPhone 15 Pro Max simulator (highest res)
2. Capture key screens: `Cmd + S` or `xcrun simctl io booted screenshot`
3. Name clearly: `01-home.png`, `02-feature-x.png`

### Device Screenshots
1. Use highest-resolution device available
2. Clear notifications, use clean status bar
3. Use fake time (Settings > Developer > Status Bar)

### What to Capture
- Home/main screen
- 3-4 key features in action
- Empty states (if compelling)
- Onboarding highlights
- Any "wow" moments

---

## Phase 3: Size Generation

### Process
1. Start with highest resolution raw capture
2. For each target size (per `specs.md`):
   - Scale proportionally
   - Handle aspect ratio difference (letterbox or crop)
   - Verify text remains readable

### Output Structure
```
~/screenshots/{app-slug}/v1/
├── ios/
│   ├── 6.7/
│   │   ├── en/
│   │   │   ├── 01-home.png
│   │   │   └── ...
│   │   └── es/
│   │       └── ...
│   ├── 6.5/
│   └── 5.5/
└── android/
    └── phone/
```

---

## Phase 4: Visual Polish

### Apply Template
1. Select template from `templates.md` based on app category
2. Create background using brand colors
3. Add device frame if specified in config
4. Position text overlays

### Add Marketing Elements
1. Write headlines per `text-style.md`
2. Position in safe zones
3. Ensure thumbnail readability

### Consistency Pass
- Same font across all screenshots
- Same text position pattern
- Same device frame style
- Color palette matches throughout

---

## Phase 5: Quality Review

### Vision Model Check
Before presenting to user, verify with vision:
1. "Is all text readable at 150px width?"
2. "Are there any visual inconsistencies?"
3. "Does anything look unprofessional?"

### Manual Checklist
- [ ] No debug/placeholder text visible
- [ ] Status bar looks realistic
- [ ] No sensitive data visible
- [ ] All required sizes generated
- [ ] Localized versions match layout

---

## Phase 6: User Review

### Presentation
Show all screenshots in context:
- "Here's your App Store set"
- Side-by-side comparison if requested
- Note any concerns proactively

### Iteration Handling
When user requests changes:
1. Clarify scope: "Just this screenshot or all?"
2. Make changes
3. Regenerate affected sizes
4. Re-run quality checks

### Approval
Once approved:
- Symlink `latest` to current version
- Note in version log what was approved

---

## Phase 7: Export & Delivery

### File Naming
App Store Connect expects:
- Sequential or descriptive names
- Uploaded in order shown in store

Play Console:
- Less strict, but consistent naming helps

### Packaging
Create delivery folder:
```
delivery-YYYY-MM-DD/
├── app-store/
│   ├── 6.7-inch/
│   ├── 6.5-inch/
│   └── ipad-12.9/
└── play-store/
    └── phone/
```

### Handoff
Provide user with:
1. Organized folders ready for upload
2. Preview HTML/PDF if multiple variants
3. Notes on which is which (for A/B tests)

---

## Ongoing: Updates

When app UI changes:
1. Get new raw captures
2. Reuse existing `config.md` and templates
3. Create new version folder `v{n+1}`
4. Run same pipeline
5. Compare to previous version

Keep old versions for rollback.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "screenshots",
  "displayName": "Screenshots",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771180664768,
    "commit": "https://github.com/openclaw/skills/commit/6af665e384e31f7118a61b924ba616e7e0da7082"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770936161917,
      "commit": "https://github.com/openclaw/skills/commit/ff01d735ff6be792c826047ae474d84a3be4b577"
    }
  ]
}
```

