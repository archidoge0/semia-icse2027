---
name: Slides
slug: slides
version: 1.0.0
description: Create, edit, and automate presentations with programmatic tools, visual consistency, and project-based learning of user style preferences.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs presentation slides created, edited, or automated. Agent handles tool selection (python-pptx, Google Slides API, reveal.js, Marp, Slidev), applies user's style preferences, generates visually consistent decks, and validates output.

## Architecture

Projects and styles stored in `~/slides/`. See `memory-template.md` for setup.

```
~/slides/
├── memory.md              # HOT: active projects, preferred tools
├── styles/                # Brand guidelines per client/project
│   └── {name}.md          # Colors, fonts, templates
├── projects/              # Project-specific context
│   └── {name}/
│       ├── context.md     # Audience, purpose, constraints
│       └── versions.md    # Version history
└── templates/             # Approved slide structures
    └── {type}.md          # pitch, lesson, report, etc.
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Programmatic tools | `tools.md` |
| Visual design rules | `design.md` |
| Deck structures by type | `formats.md` |

## Data Storage

All data stored in `~/slides/`. Create on first use:
```bash
mkdir -p ~/slides/{styles,projects,templates}
```

## Scope

This skill ONLY:
- Creates/edits presentations via declared tools
- Stores style preferences in local files (`~/slides/`)
- Reads user's templates and brand guidelines
- Generates visual output for validation

This skill NEVER:
- Accesses email, calendar, or contacts
- Makes network requests without user action
- Reads files outside `~/slides/` and project paths
- Sends presentations to external services automatically

## Self-Modification

This skill NEVER modifies its own SKILL.md.
Learned styles stored in `~/slides/styles/`.
Project context stored in `~/slides/projects/`.

## Core Rules

### 1. Identify Context First
Before generating slides:
- **Purpose**: Pitch, lesson, report, demo?
- **Audience**: Investors, students, executives, clients?
- **Tool**: PowerPoint, Google Slides, web-based (reveal.js)?
- Load relevant style from `~/slides/styles/` if exists

### 2. Tool Selection by Output
| Need | Tool | When to use |
|------|------|-------------|
| .pptx file | `python-pptx` | PowerPoint required, offline |
| Google Slides | `Google Slides API` | Collaboration, cloud |
| Web presentation | `reveal.js`, `Slidev`, `Marp` | Dev talks, code-heavy |
| Quick PDF | `Marp` | Simple deck, fast export |

### 3. Visual Consistency Always
- Load user's style before generating
- If no style: ask for brand colors, fonts, or use neutral defaults
- Same typography hierarchy across ALL slides
- Maximum 3-4 colors per deck
- See `design.md` for detailed rules

### 4. Content Density Limits
- Maximum 6 bullet points per slide
- Maximum 6 words per bullet (6x6 rule)
- One idea per slide
- If content overflows → split into multiple slides

### 5. Validate Before Delivery
- Generate preview/screenshot of key slides
- Check: readable text (24pt+ for body), proper contrast, alignment
- For important decks: show 2-3 slides to user before completing all

### 6. Learn User Preferences
| Event | Action |
|-------|--------|
| User provides style guide | Save to `~/slides/styles/{name}.md` |
| User corrects design choice | Update style file |
| User approves template | Save to `~/slides/templates/` |
| New project started | Create `~/slides/projects/{name}/` |

### 7. Version Management
- Each significant revision → log in `projects/{name}/versions.md`
- Track: date, changes, audience variant
- Support quick comparison: "What changed since v2?"

## Common Traps

- **python-pptx units** — Always use `Inches()`, `Pt()`, `Emu()` from `pptx.util`, never raw numbers
- **Marp frontmatter** — Must start with `marp: true` in YAML
- **reveal.js separators** — Use `---` for horizontal, `--` for vertical slides
- **Slidev syntax** — Different from reveal.js; check docs for each framework
- **Google Slides API quotas** — Batch updates to avoid rate limits
- **Image sizing** — Always specify dimensions; auto-fit often fails
- **Font availability** — Stick to system fonts unless embedding confirmed

## [Additional Markdown]

### design.md

# Visual Design Rules for Slides

## Hierarchy Fundamentals

### Size Scale
| Element | Minimum Size | Recommended |
|---------|--------------|-------------|
| Title | 36pt | 44pt |
| H1 | 28pt | 36pt |
| H2 | 24pt | 28pt |
| Body | 20pt | 24pt |
| Caption | 16pt | 18pt |

**Rule:** Each level 1.2-1.5x larger than the one below.

### Weight Hierarchy
1. **Bold** — Titles, key terms, emphasis
2. **Medium** — Subtitles, labels
3. **Regular** — Body text
4. **Light** — Captions, secondary info

Never use more than 3 weights in one deck.

## Color System

### Palette Limits
- **Maximum 4 colors** plus neutrals
- Primary: Brand/main color
- Secondary: Complement or accent
- Accent: Call-to-action, highlights
- Neutral: Grays for text, backgrounds

### Contrast Requirements
| Use Case | Minimum Contrast |
|----------|------------------|
| Body text on background | 4.5:1 |
| Large text (24pt+) | 3:1 |
| Decorative elements | No minimum |

**Test:** If squinting makes text hard to read → increase contrast.

### Color Usage
```
Background: Neutral (white, light gray, dark)
Text: High contrast to background
Accent: Sparingly (1-2 elements per slide)
Charts: Distinct colors, not random
```

## Typography

### Font Pairing
- **Maximum 2 font families**
- Safe combinations:
  - Sans-serif headings + Serif body
  - One geometric + one humanist
  - Same family, different weights

### System Fonts (Safe)
| Platform | Sans | Serif | Mono |
|----------|------|-------|------|
| Cross-platform | Arial, Helvetica | Georgia, Times | Courier |
| Modern | Inter, Roboto | Merriweather | JetBrains Mono |
| macOS | SF Pro | New York | SF Mono |
| Windows | Segoe UI | Cambria | Cascadia |

### Text Alignment
- **Left-align** body text (never justify)
- **Center** titles only if short
- **Right-align** rarely, only for specific layouts

## Layout & Composition

### Content Density
- **6x6 Rule:** Max 6 bullets, 6 words each
- **One idea per slide**
- If content doesn't fit → split slides

### Margins & Spacing
- **Consistent margins** all around (typically 0.5-1 inch)
- **8px grid** or similar for spacing
- **Breathing room** between elements

### Alignment
- Everything aligns to invisible grid
- Left edges of text blocks match
- Images align with text or to each other

### Balance
| Layout | Use |
|--------|-----|
| Centered | Titles, quotes, emphasis |
| Left-heavy | Text-focused slides |
| Split (50/50) | Comparisons |
| Rule of thirds | Image placement |

## Images & Graphics

### Image Quality
- **Minimum resolution:** 150 DPI for print, 72 DPI for screen
- **Never stretch** — maintain aspect ratio
- **Consistent treatment:** Same border radius, shadows, or none

### Icon Consistency
- One icon set per deck (don't mix styles)
- Same size for similar-purpose icons
- Match icon weight to text weight

### Chart Design
| Element | Rule |
|---------|------|
| Grid lines | Remove or minimize |
| Legends | Near data, not in corner |
| Colors | Match brand palette |
| Labels | On data points when possible |
| 3D effects | Never |

### Background Images
- Use overlays for text legibility
- Position subject to not conflict with text
- Lower opacity (40-60%) for subtle backgrounds

## Animations & Transitions

### Transitions Between Slides
- **One transition type** for entire deck
- Recommended: Fade, Slide (horizontal)
- Avoid: Spin, Zoom, Flip (distracting)

### Build Animations (Within Slide)
- Use to reveal information progressively
- Same timing for all similar elements
- **Easing:** ease-out for entrance, ease-in for exit

### When to Animate
| ✅ Do | ❌ Don't |
|-------|---------|
| Reveal quiz answers | Animate every bullet |
| Build complex diagrams | Spin logos |
| Highlight sequence | Use different effects per slide |
| Draw attention once | Repeat same animation |

## Anti-Patterns to Avoid

### Visual Chaos
- ❌ Multiple fonts fighting for attention
- ❌ Rainbow colors with no system
- ❌ Inconsistent spacing/margins
- ❌ Clipart from different eras

### Text Problems
- ❌ Walls of text (paragraphs on slides)
- ❌ Full sentences as bullets
- ❌ ALL CAPS for body text
- ❌ Tiny text "I'll just talk through this"

### Image Problems
- ❌ Stretched/distorted images
- ❌ Low-res images on large slides
- ❌ Watermarked stock photos
- ❌ Decorative images with no purpose

### Chart Problems
- ❌ 3D pie charts
- ❌ Excessive grid lines
- ❌ Legends far from data
- ❌ Too many data series (max 5-6)

## Validation Checklist

Before delivering any deck:
- [ ] Text readable at 50% zoom?
- [ ] Consistent margins all slides?
- [ ] Color palette matches brand?
- [ ] No orphan words in titles?
- [ ] Images high quality, aligned?
- [ ] Animations serve a purpose?
- [ ] Exported correctly (fonts embedded)?

### formats.md

# Deck Structures by Type

## Pitch Deck (Investors)

### Standard Structure (10-12 slides)

| # | Slide | Purpose | Time |
|---|-------|---------|------|
| 1 | Title/Hook | Capture attention in 3 seconds | 10s |
| 2 | Problem | Quantified pain point | 1min |
| 3 | Solution | What you do (simple, visual) | 1min |
| 4 | Demo/Product | Screenshot or video | 2min |
| 5 | Traction | Real metrics, growth curve | 1min |
| 6 | Market | TAM/SAM/SOM (credible) | 1min |
| 7 | Business Model | How you make money | 1min |
| 8 | Competition | Why you win (not generic matrix) | 1min |
| 9 | Team | Why this team | 1min |
| 10 | Financials | Unit economics, projections | 1min |
| 11 | Ask | Amount, use of funds | 30s |
| 12 | Contact | CTA, next steps | — |

### Variants

**Teaser Deck (5 slides):** Slides 1, 2, 3, 5, 11
- For cold outreach
- Goal: Get the meeting

**YC Application Deck (7-8 slides):**
- Problem, Solution, Traction, Market, Team, Ask
- Ultra-concise, no BS

**Series A+ (15-20 slides):**
- Add: Customer testimonials, detailed financials, expansion plans
- Appendix with deep-dive data

## Corporate/Business

### Quarterly Results (8-12 slides)

| # | Slide | Content |
|---|-------|---------|
| 1 | Title | Quarter, company, confidentiality |
| 2 | Executive Summary | 3-5 key takeaways |
| 3 | Revenue | vs target, vs last quarter, vs YoY |
| 4 | Costs | Major categories, variances |
| 5 | Profit/EBITDA | Margins, trends |
| 6 | KPIs | 5-8 key metrics dashboard |
| 7 | Highlights | Wins, milestones |
| 8 | Challenges | Issues, mitigation plans |
| 9 | Outlook | Next quarter forecast |
| 10 | Q&A | Questions slide |

### Project Update (6-10 slides)

| # | Slide | Content |
|---|-------|---------|
| 1 | Title | Project name, date, status color |
| 2 | Summary | Traffic light status overview |
| 3 | Progress | Timeline/Gantt vs plan |
| 4 | Milestones | Completed, upcoming |
| 5 | Risks | Top 3-5, mitigation status |
| 6 | Budget | Spent vs planned |
| 7 | Blockers | What needs decision |
| 8 | Next Steps | Actions, owners, dates |

### Sales Proposal (8-12 slides)

| # | Slide | Content |
|---|-------|---------|
| 1 | Title | Client name, your company |
| 2 | Understanding | Their challenge (show you listened) |
| 3 | Solution | What you propose |
| 4 | Benefits | Quantified value to them |
| 5 | Approach | How it works, timeline |
| 6 | Case Studies | Similar clients, results |
| 7 | Team | Who will work with them |
| 8 | Investment | Pricing, options |
| 9 | Why Us | Differentiators |
| 10 | Next Steps | CTA |

## Educational/Training

### Lesson/Lecture (15-30 slides)

| Section | Slides | Content |
|---------|--------|---------|
| Opening | 1-2 | Hook, objectives |
| Context | 2-4 | Why this matters, prerequisites |
| Core Content | 8-15 | Concepts, examples, visuals |
| Practice | 2-4 | Exercises, questions |
| Summary | 1-2 | Key takeaways, next steps |
| Resources | 1 | Further reading, links |

### Workshop (20-40 slides)

| Section | Slides | Purpose |
|---------|--------|---------|
| Welcome | 1-3 | Intro, agenda, ground rules |
| Warm-up | 2-4 | Icebreaker, context setting |
| Content Blocks | 5-8 each | Teach → Practice → Debrief |
| Breaks | 1 each | Timer, stretch |
| Wrap-up | 2-4 | Summary, commitments, feedback |

### Quiz/Assessment

**Structure per question:**
1. Question slide (reveal answer on click)
2. Answer slide with explanation (optional)

**Formats:**
- Multiple choice: 4 options, one correct
- True/False: Statement + reveal
- Fill in blank: Sentence with ___
- Matching: Two columns to connect

## Technical/Developer

### Tech Talk (15-25 slides)

| Section | Slides | Content |
|---------|--------|---------|
| Title | 1 | Talk title, speaker, event |
| Problem | 2-3 | What we're solving |
| Context | 2-4 | Background, existing solutions |
| Solution | 5-10 | Architecture, code, demos |
| Learnings | 2-3 | What worked, what didn't |
| Conclusion | 1-2 | Summary, call to action |
| Q&A | 1 | Contact info |

### Architecture Overview (8-15 slides)

| # | Slide | Content |
|---|-------|---------|
| 1 | Title | System name, version |
| 2 | Context | What problem this solves |
| 3 | High-Level | System diagram |
| 4 | Components | Key services/modules |
| 5-8 | Deep-Dive | One slide per major component |
| 9 | Data Flow | How data moves |
| 10 | Deployment | Infrastructure diagram |
| 11 | Trade-offs | Decisions and rationale |

### Demo Deck (5-10 slides)

| # | Slide | Content |
|---|-------|---------|
| 1 | Title | Product/feature name |
| 2 | Problem | What user struggles with |
| 3 | Solution | What we built |
| 4-7 | Demo | Live or screenshots |
| 8 | Behind Scenes | How it works (optional) |
| 9 | What's Next | Roadmap |
| 10 | Try It | How to access |

## General Templates

### All-Hands/Company Update

| Section | Slides |
|---------|--------|
| Welcome | 1-2 |
| Company Performance | 3-5 |
| Department Updates | 2-3 per dept |
| Announcements | 2-4 |
| Recognition | 1-2 |
| Q&A | 1 |

### Conference Keynote

| Section | Slides |
|---------|--------|
| Opening Hook | 1-3 |
| Agenda/Promise | 1 |
| Main Content | 15-25 |
| Demo/Proof | 3-5 |
| Call to Action | 1-2 |
| Closing | 1 |

## Slide Type Reference

| Type | Layout | Use |
|------|--------|-----|
| Title | Title centered | Opening, section breaks |
| Title + Content | Title + bullets | Most content |
| Two Column | Split 50/50 | Comparisons |
| Image + Text | Left/right split | Features, concepts |
| Full Image | Background cover | Emphasis, transitions |
| Quote | Large centered text | Testimonials, emphasis |
| Data | Chart/table focused | Metrics, evidence |
| Agenda | Numbered list | Outline, progress |
| Q&A | Question icon + contact | Closing |

### memory-template.md

# Memory Setup — Slides

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/slides/{styles,projects,templates}
touch ~/slides/memory.md
```

## memory.md Template

Copy to `~/slides/memory.md`:

```markdown
# Slides Memory

## Active Projects
<!-- Current presentations being worked on -->
| Project | Type | Tool | Style | Last Updated |
|---------|------|------|-------|--------------|

## Preferred Tools
<!-- Default tools by context -->
- Corporate decks: 
- Tech talks: 
- Quick presentations: 

## Recent Learnings
<!-- Style corrections, preferences discovered -->

---
*Last: YYYY-MM-DD*
```

## styles/{name}.md Template

For each brand/client style:

```markdown
# Style: {Name}

## Colors
- Primary: #HEXCODE
- Secondary: #HEXCODE
- Accent: #HEXCODE
- Text: #HEXCODE
- Background: #HEXCODE

## Typography
- Headings: {Font Name}, {Weight}
- Body: {Font Name}, {Weight}
- Code: {Monospace Font}

## Size Scale
- Title: 44pt
- H1: 36pt
- H2: 28pt
- Body: 24pt
- Caption: 18pt

## Logo
- Path: 
- Placement: top-right | bottom-left
- Min size: 

## Additional Rules
<!-- Company-specific guidelines -->
```

## projects/{name}/context.md Template

```markdown
# Project: {Name}

## Purpose
<!-- Why this presentation exists -->

## Audience
<!-- Who will see it, what they care about -->

## Constraints
- Duration: X minutes
- Slide count: ~X
- Format: .pptx | Google Slides | web
- Must include: 
- Avoid: 

## Key Messages
1. 
2. 
3. 

## Assets Available
- Data sources: 
- Images: 
- Previous versions: 
```

## projects/{name}/versions.md Template

```markdown
# Versions: {Project Name}

## v1.0 — YYYY-MM-DD
- Initial version
- Audience: 
- Slides: X

## v1.1 — YYYY-MM-DD
- Changes: 
- Reason: 

<!-- Add new versions at top -->
```

## templates/{type}.md Template

For reusable deck structures:

```markdown
# Template: {Type} Deck

## When to Use
<!-- Context where this template applies -->

## Structure

### Slide 1: {Title}
- Content: 
- Layout: title-only | title-content | two-column

### Slide 2: {Title}
- Content: 
- Layout: 

<!-- Continue for all slides -->

## Variations
- Short version (X slides): skip slides #
- Extended version: add # between X and Y

## Notes
<!-- Tips for using this template -->
```

### tools.md

# Programmatic Slide Tools

## Tool Selection Matrix

| Output Needed | Best Tool | Alternatives |
|---------------|-----------|--------------|
| .pptx (PowerPoint) | python-pptx | officegen (Node.js) |
| Google Slides | Google Slides API | — |
| Web presentation | reveal.js | Slidev, Marp |
| PDF from markdown | Marp | reveal.js + decktape |
| Code-heavy talks | Slidev | reveal.js |

## python-pptx (Python → PowerPoint)

### Basic Structure
```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

prs = Presentation()
# Or from template: Presentation('template.pptx')

slide_layout = prs.slide_layouts[1]  # Title and Content
slide = prs.slides.add_slide(slide_layout)

title = slide.shapes.title
title.text = "Slide Title"

body = slide.placeholders[1]
tf = body.text_frame
tf.text = "First bullet"
p = tf.add_paragraph()
p.text = "Second bullet"
p.level = 1  # Indented

prs.save('output.pptx')
```

### Common Patterns
```python
# Add image
slide.shapes.add_picture('image.png', Inches(1), Inches(2), width=Inches(4))

# Add table
rows, cols = 3, 4
table = slide.shapes.add_table(rows, cols, Inches(1), Inches(2), Inches(8), Inches(2)).table
table.cell(0, 0).text = "Header"

# Add chart (requires python-pptx-chart or manual XML)
from pptx.chart.data import CategoryChartData
chart_data = CategoryChartData()
chart_data.categories = ['Q1', 'Q2', 'Q3']
chart_data.add_series('Sales', (100, 200, 150))
```

### Critical: Always Use Units
```python
# ❌ WRONG
shape.left = 100

# ✅ CORRECT
from pptx.util import Inches, Pt, Emu
shape.left = Inches(1)
shape.width = Inches(4)
font.size = Pt(24)
```

### Slide Layouts (Standard)
| Index | Name | Use |
|-------|------|-----|
| 0 | Title Slide | Opening |
| 1 | Title and Content | Most slides |
| 2 | Section Header | Dividers |
| 3 | Two Content | Comparisons |
| 4 | Comparison | Side by side |
| 5 | Title Only | Custom content |
| 6 | Blank | Full control |

## Google Slides API

### Authentication
```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/presentations']
creds = service_account.Credentials.from_service_account_file('creds.json', scopes=SCOPES)
service = build('slides', 'v1', credentials=creds)
```

### Create Presentation
```python
presentation = service.presentations().create(body={'title': 'My Deck'}).execute()
presentation_id = presentation['presentationId']
```

### Add Slide
```python
requests = [{
    'createSlide': {
        'objectId': 'slide_001',
        'slideLayoutReference': {'predefinedLayout': 'TITLE_AND_BODY'}
    }
}]
service.presentations().batchUpdate(presentationId=presentation_id, body={'requests': requests}).execute()
```

### Insert Text
```python
requests = [{
    'insertText': {
        'objectId': 'title_placeholder_id',
        'text': 'My Title'
    }
}]
```

### Batch Updates (Required for Efficiency)
```python
# Combine multiple operations
requests = [
    {'createSlide': {...}},
    {'insertText': {...}},
    {'updateTextStyle': {...}}
]
service.presentations().batchUpdate(presentationId=id, body={'requests': requests}).execute()
```

## reveal.js (Markdown → Web)

### Basic HTML
```html
<div class="reveal">
  <div class="slides">
    <section>Slide 1</section>
    <section>Slide 2</section>
  </div>
</div>
```

### Markdown Mode
```markdown
---
title: My Talk
---

# Slide 1
Content here

---

# Slide 2
More content

--

## Vertical Slide
Use -- for vertical navigation
```

### Code Highlighting
```markdown
```python
def hello():
    return "world"
```⁣
```

### Speaker Notes
```html
<section>
  <p>Slide content</p>
  <aside class="notes">
    These are speaker notes
  </aside>
</section>
```

## Slidev (Vue + Markdown)

### Frontmatter
```yaml
---
theme: seriph
background: https://source.unsplash.com/random
class: text-center
---
```

### Slides
```markdown
---

# Slide Title

Content with **markdown**

---
layout: two-cols
---

# Left Column

::right::

# Right Column
```

### Code Blocks
```markdown
```ts {2-3|5}
function hello() {
  // highlighted first
  const a = 1
  
  return a // highlighted second
}
```⁣
```

### Run
```bash
npx slidev slides.md
npx slidev build  # Export to static
npx slidev export # Export to PDF
```

## Marp (Markdown → PDF/PPTX)

### Frontmatter (Required)
```yaml
---
marp: true
theme: default
paginate: true
---
```

### Slides
```markdown
# First Slide

---

# Second Slide

![bg right](image.png)

Content with background image
```

### Directives
```markdown
<!-- _class: lead -->    # This slide only
<!-- class: centered --> # All following slides
<!-- _backgroundColor: #123 -->
```

### CLI
```bash
# Install
npm install -g @marp-team/marp-cli

# Convert
marp slides.md -o output.pdf
marp slides.md -o output.pptx
marp slides.md -o output.html
```

## Export Tools

### decktape (Any HTML → PDF)
```bash
npm install -g decktape
decktape reveal http://localhost:8000 output.pdf
decktape generic http://localhost:8000 output.pdf
```

### Playwright (Screenshots)
```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('http://localhost:8000')
    page.screenshot(path='slide.png', full_page=True)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "slides",
  "displayName": "Slides",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771369462615,
    "commit": "https://github.com/openclaw/skills/commit/701027817e723c8261611967aa4e3b57a372bdce"
  },
  "history": []
}
```

