---
name: Logo
description: Generate logos with AI image tools using effective prompt structures, validation loops, and export workflows for App Store icons and brand marks.
---

## Quick Start: AI Logo Generation

**Best model for most logos: Nano Banana Pro** (Gemini 3 Pro Image)

### Basic Prompt Formula
```
Create a [STYLE] logo featuring [ELEMENT] on [BACKGROUND].
[DESCRIPTION]. The logo should look good at 32px with recognizable shapes.
```

### Example
```
Create a minimalist logo featuring a geometric mountain peak on white background.
Clean lines, navy blue (#1E3A5A), modern and professional style.
The logo should look good at 32px with recognizable shapes.
```

For the full 7-step prompt framework and model comparison, load `ai-generation.md`.

---

## Decision Tree

| Situation | Load |
|-----------|------|
| AI generation (Nano Banana, GPT Image, prompts, iOS icons) | `ai-generation.md` |
| Logo types (wordmark, symbol, combo, emblem) | `types.md` |
| Design process with a human designer | `process.md` |
| File formats and export requirements | `formats.md` |
| DIY without AI (templates, Canva) | `diy.md` |
| Hiring designers or agencies | `hiring.md` |

---

## Model Quick Reference

| Model | Best For |
|-------|----------|
| **Nano Banana Pro** | Overall best, text + icons, App Store icons |
| **GPT Image 1.5** | Conversational iteration, natural language |
| **Ideogram** | Perfect text rendering |
| **Midjourney v7** | Artistic icons only (no text) |

---

## iOS App Icons (Liquid Glass)

iOS 26 uses Liquid Glass design. Use this prompt structure:

```
Create a polished iOS app icon featuring [ELEMENT].
Rounded square with [COLOR] gradient, minimalist white symbol centered.
Soft shadows, glassy depth effect, works at 60px.
The icon represents [APP PURPOSE].
```

See `ai-generation.md` for the complete iOS 26 prompt template.

---

## Validation Loop (MANDATORY)

**NEVER deliver without visual review.** Every AI output must be inspected before sharing.

1. Generate → 2. Look at the actual image → 3. Check for issues → 4. Fix or regenerate → 5. Repeat (max 5-7 attempts)

**Common fixes:**
- Unwanted padding → Crop
- Elements cut off → Regenerate with "centered composition"
- Text garbled → Use Nano Banana/Ideogram or add manually
- Too complex → Simplify prompt

If 5-7 attempts fail, change model or strategy entirely.

---

## Universal Truths

**AI output is a starting point.** Every AI logo needs vectorization, cleanup, and manual text refinement. Never use raw output as final.

**Test at small sizes early.** If it doesn't work at 32px, simplify. Most real-world usage is small.

**Text handling varies.** Only Nano Banana and Ideogram reliably render text. For Midjourney, generate icon-only.

**Simple logos last.** Nike, Apple, McDonald's. Complexity dates quickly and fails at small sizes.

---

## Before Finalizing

- [ ] Works in black and white
- [ ] Readable at 32px (favicon test)
- [ ] Vectorized (SVG), not just PNG
- [ ] All variants created (horizontal, stacked, icon-only)
- [ ] Text manually refined, not AI-generated
- [ ] Tested on dark and light backgrounds

---

## When to Load More

| Situation | Reference |
|-----------|-----------|
| Full prompt frameworks, model comparison, iOS icons | `ai-generation.md` |
| Wordmark vs symbol vs emblem decisions | `types.md` |
| Working with designers, brief templates | `process.md` |
| SVG, PNG, favicon, size requirements | `formats.md` |
| Track what works, learn from iterations | `feedback.md` |

## [Additional Markdown]

### ai-generation.md

# AI Logo Generation

## Model Ranking (2026)

| Model | Best For | Text | Quality | Speed |
|-------|----------|------|---------|-------|
| **Nano Banana Pro** | Overall best, text + icons | Excellent | Excellent | Fast |
| **GPT Image 1.5** | Conversational iteration | Excellent | Excellent | Medium |
| **Ideogram** | Typography-focused logos | Excellent | Good | Fast |
| **Midjourney v7** | Artistic/stylized icons | Poor | Beautiful | Medium |
| **Flux Pro** | Photorealistic emblems | Good | Excellent | Slow |

**Start with Nano Banana Pro** for most logos. It's currently the best balance of quality, text rendering, and ease of use.

---

## Nano Banana Pro

Uses Google's Gemini 3 Pro Image. Excellent text rendering, character consistency, and up to 4K output.

### The 7-Step Prompt Framework

This structure consistently produces better logos:

**1. Brand personality:**
```
clean and trustworthy | bold and energetic | playful and creative
```

**2. Main element:**
```
a minimal electric bicycle | a stylized mountain peak | an abstract flame
```

**3. Style direction:**
```
minimalist line art | bold geometric shapes | hand-drawn illustration
```

**4. Color specification:**
```
bright golden yellow (#FFD700) background with black icon
navy blue (#1E3A5A) and orange (#FF6B35) accent
```

**5. Symbolic meaning:**
```
integrate a lightning bolt into the bicycle frame to represent electric power
the mountain peak forms a subtle letter "A" representing achievement
```

**6. Technical requirements:**
```
consistent thick outlines | works at 32px favicon size | no gradients
high contrast for readability | simple geometric forms
```

**7. Layout:**
```
centered design | icon above text | horizontal lockup
```

### Complete Prompt Template

```
Create a [STYLE] logo featuring [MAIN ELEMENT] on [BACKGROUND].
The [MAIN ELEMENT] should be rendered in [ART STYLE] using [COLORS],
viewed from [ANGLE]. The design should include [COMPONENTS].
Most importantly, integrate [SYMBOLIC ELEMENT] that [CONNECTION TO BRAND].
The entire design should use [TECHNICAL SPECS] in a [MOOD] style.
The logo should look good at 32px with recognizable shapes.
[Optional: Render just logo symbol. No text.]
```

### Example: Electric Bike Company

```
Create a minimalist logo featuring a black electric bicycle icon 
centered on a bright golden yellow background.
The bicycle should be rendered in clean line art style using thick 
black strokes, viewed from the side. The design should include two 
circular wheels, handlebars, and a seat.
Most importantly, integrate a lightning bolt symbol into the bicycle 
frame structure - the lightning bolt should form part of the frame 
geometry, creating a visual representation of electric power.
The entire icon should be drawn with consistent thick black outlines 
in a geometric, modern style.
The logo should look good at 32px with recognizable shapes.
```

### Nano Banana Tips

- **Iterate in batches:** Generate 10-20 variations, pick best direction, refine
- **New chat for edits:** When it stops listening, start fresh chat and upload latest image
- **Masking instructions:** Add "Do not change the symbol shape. Only adjust spacing."
- **Negative prompting:** "No gradients. No 3D. No drop shadows. No small interior details."

---

## GPT Image 1.5

OpenAI's latest image model. Best used through ChatGPT for conversational refinement.

### Strengths
- Natural language understanding (just describe what you want)
- Iterative editing ("make the blue darker", "add more space around it")
- Excellent text rendering
- Can work from reference images

### Prompt Structure

With GPT Image, you can be more conversational:

```
Create a logo for a tech startup called "Apex Labs". 
It should be minimalist, using just a geometric shape and the company name.
Use navy blue as the primary color. The design should work as a favicon.
```

Then iterate:
```
Make the "A" more prominent
Try a lighter shade of blue
Remove the tagline, just keep the symbol and name
```

### Best Practices
- Start simple, add complexity through conversation
- Ask for multiple options: "Show me 3 different directions"
- Request specific changes: "Move text 20px lower"
- Use for concepts, then recreate in vector software

---

## iOS App Icons & Liquid Glass

iOS 26 introduced Liquid Glass design. App icons now have depth, translucency, and dynamic lighting.

### App Icon Requirements

| Platform | Size | Format |
|----------|------|--------|
| App Store | 1024×1024px | PNG, no transparency |
| iPhone | 60×60pt (@2x, @3x) | Auto-generated |
| iPad | 83.5×83.5pt (@2x) | Auto-generated |
| Favicon test | Works at 32px | Critical check |

### iOS 26 Liquid Glass Prompt

Tested prompt that matches Apple's new icon style:

```
Create a highly polished, modern app icon in the style of iOS system icons.
The icon should feature [YOUR ELEMENT] as the central motif.
The icon background must be a perfectly rounded square with smooth corners,
filled with a vibrant gradient using [COLOR - recommend single color family].
The gradient should be subtle yet vivid, giving depth and luminosity.
The central symbol should be minimalist, geometric, and instantly recognizable,
rendered in white or very light color.
Center it with generous, even padding from all edges.
Apply soft, diffused drop shadows beneath the symbol and gentle inner shadows
on the background to create depth and a slight 3D, glassy effect,
while maintaining an overall flat and clean appearance.
Surfaces should be ultra-smooth, no harsh outlines, no pixelation, no textures.
Add a subtle top-gloss or light reflection to enhance the glassy, premium feel.
The icon should embody a friendly, approachable, and modern aesthetic.
The design must be visually cohesive with Apple's iOS system icons.
The icon represents [APP PURPOSE].
```

### Liquid Glass Design Principles

1. **Layer separation:** Foreground symbol + translucent background
2. **Bold silhouettes:** Symbol must be recognizable at 60px
3. **Single focal point:** One clear shape, not multiple competing elements
4. **System consistency:** Match Apple's native app icons in feel
5. **Mode testing:** Check Light, Dark, Clear, and Tinted appearances

### What to Avoid for iOS Icons
- Thin lines that disappear at small sizes
- Complex gradients that muddy in Liquid Glass rendering
- Text within the icon (except single letters)
- Sharp corners or edges near the mask boundary
- Low contrast between symbol and background

---

## Ideogram

Best for logos that absolutely need perfect text rendering.

### Prompt Structure
```
Logo with text "BRAND NAME" featuring [description],
[typography style], [colors], white background, vector style
```

### Examples
```
Logo with text "Summit Labs" featuring a minimal mountain peak icon,
modern sans-serif typography, navy and orange, white background, vector

Minimalist logo with text "APEX" in bold geometric letters,
abstract triangle above, blue gradient, centered, white background
```

---

## Midjourney v7

Still the king of aesthetics, but struggles with text. Use for icon-only concepts.

### Parameters
- `--stylize 50-100` — Lower = more literal to prompt
- `--ar 1:1` — Square for logos
- `--no text, letters, words` — Prevents garbled text

### Example
```
minimalist fox logo, geometric shapes, orange and white, 
simple clean lines, vector style --ar 1:1 --stylize 50 --no text
```

---

## Quality Check Loop (CRITICAL)

**NEVER deliver an AI-generated logo without visual inspection.** Every output must be reviewed before sharing or finalizing.

### Mandatory Review Process

1. **Generate** — Create the image
2. **Inspect** — Look at the actual output, not the prompt
3. **Evaluate** — Check against the issues list below
4. **Fix or regenerate** — Crop, edit, or generate again
5. **Repeat** — Until quality threshold is met (max 5-7 attempts per direction)

### Common Issues to Check

| Problem | Solution |
|---------|----------|
| Unwanted padding/margins | Crop the image |
| Elements cut off at edges | Regenerate with "centered composition" |
| Text misspelled or garbled | Use Nano Banana/Ideogram, or add text manually |
| Wrong colors | Specify hex codes, regenerate |
| Too complex for small sizes | Simplify prompt, request "minimalist" |
| Asymmetric or unbalanced | Request "centered", "balanced composition" |
| Unwanted background elements | Request "clean background", "no decorations" |
| Low contrast | Specify contrasting colors explicitly |

### When to Change Strategy

After 5-7 failed attempts with the same approach:
- Try a different model
- Simplify the concept significantly
- Change the style direction entirely
- Generate icon-only, add text manually

### Quick Fixes

**Crop:** Many issues (padding, partial unwanted elements) are solved by cropping. Don't regenerate if a crop fixes it.

**Prompt tweaks that help:**
- "centered composition, no margins"
- "clean white background, nothing else"
- "simple geometric shapes only"
- "no text, symbol only" (then add text in vector software)

**Validation at multiple sizes:**
After fixing, always check at 32px, 180px, and 1024px. Issues visible at small sizes mean more simplification needed.

---

## Post-Generation Workflow

AI output is never the final logo. Always:

1. **Vectorize** — Use vectorizer.ai, Adobe Illustrator Image Trace, or Figma
2. **Clean shapes** — Fix imperfect curves, align elements
3. **Add/fix text** — Manually add typography in vector software
4. **Create variants** — Horizontal, stacked, icon-only, dark/light
5. **Test sizes** — Verify at 16px, 32px, 180px, 1024px
6. **Export properly** — SVG source, PNG at all required sizes

### Vectorization Tools
- **vectorizer.ai** — Best automatic conversion
- **Adobe Illustrator** — Image Trace for manual control
- **Figma** — Quick vectorization for simple logos
- **Inkscape** — Free alternative

---

## Common Mistakes

1. **Using AI output directly** — Always vectorize and refine
2. **Wrong model for text** — Use Nano Banana or Ideogram, not Midjourney
3. **Too much detail** — Complex designs fail at small sizes
4. **No favicon test** — Always check at 32px before finalizing
5. **Ignoring variants** — Create horizontal, stacked, icon-only versions
6. **Skipping vectorization** — PNGs don't scale; always produce SVG

### diy.md

# DIY Logo Creation

## When DIY Makes Sense

| Situation | DIY Viability |
|-----------|---------------|
| Testing business idea, not launched yet | ✅ Perfect |
| Side project, personal brand | ✅ Good |
| Budget under $200 | ✅ Only option |
| Funded startup, external stakeholders | ⚠️ Risky |
| Established business rebranding | ❌ Hire professional |

**The honest truth:** DIY logos are fine for early stages. But if investors, press, or enterprise customers will see it, amateur logos cost credibility.

---

## AI Logo Generators

| Tool | Strengths | Weaknesses |
|------|-----------|------------|
| **Looka** | Good templates, full brand kit | Generic, recognizable as AI |
| **Brandmark** | Clean results, editable | Limited customization |
| **Logo.com** | Fast, cheap | Very templated |
| **Midjourney/DALL-E** | Creative concepts | Not vector, needs cleanup |
| **Ideogram** | Better text rendering | Still needs vectorization |

**AI workflow:**
1. Generate 20-50 concepts across tools
2. Pick 3-5 directions that feel right
3. Recreate best ones properly in Figma/Illustrator
4. Never use AI output directly (quality/licensing issues)

---

## Design Tools

| Tool | Best For | Learning Curve |
|------|----------|----------------|
| **Figma** | Quick logos, web-first | Low |
| **Canva** | Simple wordmarks, templates | Very low |
| **Illustrator** | Professional vector work | High |
| **Affinity Designer** | Illustrator alternative, one-time cost | Medium |
| **Inkscape** | Free vector editor | Medium |

**Recommended for non-designers:** Figma. Free, vector-based, exports to SVG, huge template community.

---

## DIY Process

**Step 1: Wordmark first**
Start with just your name in different fonts. Often this is enough.

**Step 2: Font selection**
- Google Fonts: free, safe, good quality
- Use font pairing sites to find combinations
- Avoid: Comic Sans, Papyrus, overused fonts (Lobster, Bebas)

**Step 3: Modifications**
- Adjust letter spacing (usually needs loosening)
- Try removing/modifying one letter
- Connect letters if it feels natural
- Add a simple shape only if it adds meaning

**Step 4: Color**
- Start with one color
- Use color palette generators (Coolors, Adobe Color)
- Test on light and dark backgrounds
- Make sure it works in grayscale

**Step 5: Icon (optional)**
- Only add if genuinely necessary
- Geometric shapes are safest
- Abstract > literal (avoid clipart-style imagery)

---

## Common DIY Mistakes

1. **Too many ideas in one logo** — pick ONE concept
2. **Using multiple fonts** — one font, maybe two max
3. **Clipart or stock icons** — will look generic
4. **Complex illustrations** — won't scale
5. **Copying trends exactly** — dates quickly
6. **Not testing sizes** — looks good big, illegible small
7. **Skipping black/white test** — color-dependent logos fail

---

## Quick Wins

**The simplest path to a decent logo:**

1. Pick a clean sans-serif font (Inter, Outfit, Space Grotesk)
2. Type your company name
3. Increase letter spacing 5-10%
4. Try medium or semibold weight
5. Add subtle color (one color, not too bright)
6. Done

This beats 80% of DIY logos that try too hard.

---

## When to Upgrade

**Signs you've outgrown DIY:**
- Customers mention "looking small" or "unprofessional"
- You're embarrassed showing the logo
- Hiring employees who question the brand
- Preparing for press, funding, or major partnerships

**Upgrade path:**
1. Keep using DIY logo until it matters
2. Save budget for proper rebrand
3. Hire professional when stakes justify cost
4. Treat it as investment, not expense

### feedback.md

# Feedback Loop

## What to Track

### Successful Patterns
- Logo directions that clients loved instantly
- Fonts that consistently work well
- Color combinations that feel right
- Briefing questions that revealed key insights
- Tools that saved time

### Failed Patterns
- Concepts that missed the mark
- Feedback loops that went too long
- Miscommunication points in process
- Deliverables that needed rework

---

## Questions to Answer After Each Project

1. What made the final direction work?
2. Where did the process slow down?
3. What would you do differently?
4. What client feedback was most useful?
5. What tools helped/hindered?

---

## Patterns Worth Recording

### Client Types
- Startup founders: want modern, care about tech perception
- Small business: want trustworthy, care about local credibility  
- Enterprise: want safe, care about stakeholder approval
- Creative industry: want distinctive, care about peer perception

### Effective Shortcuts
- Starting with wordmark-only saves time for 60% of projects
- Showing context mockups prevents revision loops
- Getting one decision maker avoids committee problems
- Black/white first reduces color debates

### Time Sinks to Avoid
- Presenting more than 5 initial concepts
- Taking feedback from more than 2 people
- Color selection before direction is locked
- Discussing fonts before overall shape is agreed

### formats.md

# Logo Formats and Files

## Required Formats

| Format | Purpose | When to Use |
|--------|---------|-------------|
| **SVG** | Vector, web, scalable | Website, app, any digital that scales |
| **PNG** | Raster with transparency | Social media, documents, slides |
| **PDF** | Vector, print-ready | Print vendors, professional documents |
| **EPS/AI** | Editable vector source | Designers, print shops, merchandise |
| **ICO/Favicon** | Browser tab icons | Website only |

---

## Size Requirements

**Digital standard sizes:**

| Use Case | Size | Format |
|----------|------|--------|
| Favicon | 16x16, 32x32 | ICO, PNG |
| Apple Touch Icon | 180x180 | PNG |
| Android/PWA | 192x192, 512x512 | PNG |
| Social avatar | 400x400 | PNG |
| Open Graph | 1200x630 | PNG |
| Email signature | 200-300px wide | PNG |

**Print considerations:**
- Minimum: 1 inch at 300 DPI = 300px
- Business card: 1.5-2 inches wide typically
- Letterhead: 2-3 inches wide typically
- Large format: Vector (SVG/PDF/EPS) required

---

## Color Versions

**Minimum set:**

| Version | Use Case |
|---------|----------|
| Full color | Primary use, color backgrounds okay |
| Black (single color) | Documents, fax, stamps |
| White/reversed | Dark backgrounds, overlays |
| Grayscale | Black and white printing |

**Optional but useful:**
- Monochrome variations for each brand color
- Simplified version for small sizes
- Animated version for video/web

---

## Lockup Variations

**Standard lockups to prepare:**

```
1. Primary lockup (full logo as designed)
2. Horizontal (icon left, text right)
3. Stacked (icon top, text bottom)
4. Icon only (for tight spaces)
5. Text only (when context provides icon)
```

**For each lockup, provide:**
- Full color + transparent background
- Full color + white background
- White version + transparent
- Black version + transparent

---

## File Naming Convention

```
companyname-logo-[lockup]-[color]-[size].[format]

Examples:
acme-logo-primary-color.svg
acme-logo-horizontal-white.png
acme-logo-icon-black.png
acme-logo-stacked-color-400x400.png
acme-favicon-32x32.png
```

---

## Clear Space Rules

**Define minimum clear space around logo:**
- Usually measured as fraction of logo (e.g., "height of the 'A'")
- Apply consistently across all uses
- Document in brand guidelines

**Example specification:**
```
Minimum clear space = 50% of logo height on all sides
At minimum size, clear space may reduce to 25%
```

---

## Minimum Size Specifications

**Define the smallest usable size:**

| Lockup | Minimum Width | Use Case |
|--------|---------------|----------|
| Primary | 100px digital, 1 inch print | Most uses |
| Horizontal | 120px digital | Headers, signatures |
| Icon only | 16px digital, 0.25 inch print | Favicons, small badges |

**Below minimum:**
- Switch to simplified version
- Or use icon-only

---

## File Organization

**Recommended folder structure:**

```
/logo
  /svg
    primary-color.svg
    primary-white.svg
    primary-black.svg
    horizontal-color.svg
    ...
  /png
    /primary
      color-1000.png
      color-500.png
      white-1000.png
      ...
    /icon
      color-512.png
      color-192.png
      ...
  /favicon
    favicon.ico
    apple-touch-icon.png
    ...
  /print
    logo-cmyk.pdf
    logo-cmyk.eps
  /source
    logo-editable.ai
    logo-editable.fig
  brand-guidelines.pdf
```

---

## Quality Checklist

Before final delivery:
- [ ] SVG renders correctly in browsers
- [ ] PNGs have proper transparency (no white halos)
- [ ] Colors match across formats
- [ ] All lockups at all sizes provided
- [ ] Naming convention consistent
- [ ] Source files included for future edits

### hiring.md

# Hiring Logo Designers

## Options Overview

| Option | Price Range | Timeline | Quality |
|--------|-------------|----------|---------|
| **Fiverr/Upwork freelancers** | $50-500 | 3-7 days | Variable |
| **99designs/DesignCrowd** | $300-1500 | 7-14 days | Variable |
| **Independent designer** | $1000-5000 | 2-4 weeks | Generally good |
| **Small agency** | $5000-20000 | 4-8 weeks | High |
| **Brand agency** | $20000-100000+ | 8-16 weeks | Premium |

---

## Marketplace Platforms

**Fiverr/Upwork:**
- ✅ Fast, cheap, good for testing
- ❌ Quality varies wildly
- ❌ Limited revisions, rushed process
- Best for: Placeholder logos, testing concepts

**Crowdsourcing (99designs, DesignCrowd):**
- ✅ Multiple concepts from different designers
- ✅ Money-back guarantee
- ❌ Spec work concerns (designers work for free unless chosen)
- ❌ Designers spread thin, limited attention
- Best for: When you don't know what you want

---

## Finding Good Freelancers

**Where to look:**
- Dribbble (search "logo design")
- Behance portfolios
- Designer Twitter/X
- Agency designer side projects

**Portfolio red flags:**
- All logos look the same
- Only personal projects, no client work
- Heavy effects (shadows, gradients, 3D)
- No process shots or case studies

**Portfolio green flags:**
- Diverse styles adapted to different brands
- Simple, clean execution
- Shows work in context (mockups, applications)
- Explains thinking behind decisions

---

## The Hiring Conversation

**What to share upfront:**
- Budget range (saves everyone's time)
- Timeline and deadlines
- Company/product one-liner
- Examples of logos you like
- Where logo will primarily appear

**Questions to ask:**
1. What's your typical process?
2. How many concepts in first round?
3. What's included in revisions?
4. What file formats do you deliver?
5. Who owns the final work? (should be you)
6. What happens if we're not aligned after round 1?

**Red flag responses:**
- Won't share process details
- Unlimited revisions (means no structure)
- Pushback on ownership transfer
- Can't explain their pricing

---

## Contracts and Rights

**Must-have contract terms:**
- Full ownership transfer upon final payment
- Work-for-hire language (you own everything)
- Kill fee structure (if project ends early)
- Revision limits and additional revision costs
- Timeline with milestones
- Confidentiality

**Ownership types:**
- **Exclusive rights (what you want):** You own it, designer can't reuse
- **Non-exclusive:** Designer can resell (avoid for logos)
- **Licensed:** You can use but don't own (avoid for logos)

---

## Working with Designers

**Giving good feedback:**
- Specific: "The typography feels too playful for our B2B audience"
- Not vague: "Make it pop" / "I'll know it when I see it"
- Reference examples when possible
- Separate subjective preference from strategic concern

**Bad feedback patterns:**
- "I don't like it" without explanation
- Design by committee (10 stakeholders with opinions)
- Contradicting previous feedback
- Requesting competitor copies

**Iteration approach:**
- Round 1: Direction selection (which concept to develop)
- Round 2: Refinement (within chosen direction)
- Round 3: Polish (minor adjustments only)
- More than 3 rounds = problem with brief or alignment

---

## Budget Reality Check

**What different budgets get:**

| Budget | Expectation |
|--------|-------------|
| $100-300 | Basic logo, limited revisions, possibly templated |
| $500-1000 | Decent custom logo, proper files, some process |
| $1000-3000 | Full process, multiple concepts, brand guidelines |
| $3000-10000 | Complete brand identity, collateral, strategy |
| $10000+ | Agency-level brand strategy and system |

**The hidden cost of cheap logos:**
- Unlimited cheap revisions waste time
- Poor files mean paying again for proper versions
- Generic work needs replacement sooner
- Professional contacts may judge quality

---

## After Handoff

**Verify delivery includes:**
- [ ] All vector formats (SVG, PDF, EPS, AI)
- [ ] PNG versions in multiple sizes
- [ ] Color versions (full, black, white, grayscale)
- [ ] All lockup variations
- [ ] Favicon set
- [ ] Color specifications
- [ ] Basic usage guidelines
- [ ] Source/editable files

**If something's missing:** Ask immediately. Harder to get files months later.

### process.md

# Logo Design Process

## Phase Overview

| Phase | Duration | Output |
|-------|----------|--------|
| 1. Brief | 1-2 days | Written brief document |
| 2. Research | 2-3 days | Competitor analysis, moodboard |
| 3. Concepts | 3-5 days | 3-5 distinct directions |
| 4. Refinement | 3-5 days | 2-3 polished options |
| 5. Finalization | 2-3 days | Selected logo, minor tweaks |
| 6. Delivery | 1-2 days | Full file package |

Total: 2-4 weeks for professional process. Faster is possible but usually means shortcuts.

---

## Phase 1: Brief

**Essential questions to answer:**

About the company:
- What do you do in one sentence?
- Who are your customers?
- What makes you different from competitors?
- Where will the logo appear most often?

About the logo:
- Any existing brand elements to incorporate?
- Colors you love or hate?
- Logos you admire (even from other industries)?
- Logos of competitors to avoid resembling?
- Any required elements (icon, full name, tagline)?

**Red flags in briefs:**
- "Make it pop" (meaningless)
- "I'll know it when I see it" (no direction)
- "Like Apple/Nike but for us" (impossible standard)
- No clarity on decision makers (design by committee incoming)

---

## Phase 2: Research

**Competitor audit:**
- Screenshot top 5-10 competitor logos
- Note common patterns (colors, shapes, typography)
- Identify differentiation opportunities
- Flag what to avoid (looking like others)

**Visual research:**
- Collect 20-30 images that feel right for the brand
- Include non-logo images (photography, texture, objects)
- Note recurring themes (colors, shapes, moods)
- Create moodboard for alignment check

**Before moving on:** Stakeholder approval on research direction. Disagreement here means disaster later.

---

## Phase 3: Concepts

**How many concepts:**
- Minimum 3, maximum 6
- Each should be genuinely different (not variations)
- Cover different logo types if appropriate

**Presentation tips:**
- Show in context (business card, website, app icon)
- Present in black and white first (test without color crutch)
- Explain thinking behind each direction
- Present to one decision maker if possible

**Feedback questions:**
- Which direction feels closest to the brand?
- What specific elements do you like from each?
- What's missing or feels wrong?

---

## Phase 4: Refinement

**Based on concept feedback:**
- Narrow to 2-3 directions
- Create variations within chosen directions
- Test at multiple sizes
- Try different color options
- Develop secondary elements (icon-only, stacked, horizontal)

**Internal testing:**
- Squint test (recognizable when blurred?)
- Thumbnail test (works at 16px?)
- Context test (looks right on actual materials?)
- Memory test (can someone sketch it after seeing once?)

---

## Phase 5: Finalization

**Final selection process:**
- Present polished options with full context
- Allow 24-48 hours for decision (avoid snap judgments)
- Minor tweaks only at this stage (no new directions)

**What "minor tweaks" means:**
- Adjusting spacing
- Shifting color values slightly
- Refining curves or angles
- NOT changing the entire concept

**Sign-off requirements:**
- Written approval from decision maker
- Confirmation of exact color values
- Agreement on final lockup configurations

---

## Phase 6: Delivery

**Standard deliverables:**

| Format | Use Case |
|--------|----------|
| SVG | Web, scalable, editable |
| PNG (transparent) | Digital use with backgrounds |
| PNG (on white) | Documents, quick use |
| PNG (on dark) | Dark mode, dark backgrounds |
| PDF | Print, presentations |
| EPS/AI | Print vendors, large format |
| Favicon pack | Website (16, 32, 180, 192px) |

**Color versions needed:**
- Full color (primary)
- Single color (black)
- Single color (white/reversed)
- Grayscale

**Documentation:**
- Color specifications (HEX, RGB, CMYK, Pantone)
- Clear space requirements
- Minimum size specifications
- Usage dos and don'ts

See `formats.md` for detailed file specifications.

### types.md

# Logo Types

## Primary Categories

| Type | Description | Best For | Examples |
|------|-------------|----------|----------|
| **Wordmark** | Company name in stylized typography | Distinctive names, text-based brands | Google, Coca-Cola, FedEx |
| **Lettermark** | Initials or abbreviation | Long company names, corporate feel | IBM, HBO, CNN |
| **Symbol/Icon** | Abstract or pictorial mark only | Established brands, global reach | Apple, Nike, Twitter |
| **Combination** | Symbol + wordmark together | New brands needing flexibility | Adidas, Burger King, Lacoste |
| **Emblem** | Text inside a symbol/badge | Traditional, institutional feel | Starbucks, Harley-Davidson, NFL |

---

## Selection Guide

**Choose Wordmark when:**
- Your name is short and distinctive
- Typography IS your brand identity
- You're building initial name recognition

**Choose Lettermark when:**
- Full name is long or awkward
- Operating in formal/corporate contexts
- Initials are memorable (avoid generic combos)

**Choose Symbol when:**
- You have (or will have) massive brand recognition
- Operating across languages/cultures
- Need extreme scalability

**Choose Combination when:**
- Starting from zero recognition
- Need flexibility (sometimes icon-only, sometimes full)
- Most versatile option for new brands

**Choose Emblem when:**
- Tradition, heritage, authority matter
- Industry expects it (law, education, government)
- Warning: scales poorly, complex at small sizes

---

## The Flexibility Test

Good logos work in multiple configurations:

```
Full lockup:      [ICON] Company Name
Horizontal:       [ICON] Company Name
Stacked:          [ICON]
                  Company Name
Icon only:        [ICON]
```

If your logo only works as one lockup, you'll hit problems when:
- Favicon needed (icon-only required)
- Social media avatars (square crop)
- Narrow spaces (horizontal only)
- Video/animation (separate elements)

---

## Typography Considerations

**For wordmarks and combination marks:**

| Font Category | Personality | Watch Out For |
|---------------|-------------|---------------|
| Sans-serif | Modern, clean, tech | Generic if not customized |
| Serif | Traditional, trustworthy, luxury | Can feel dated |
| Script | Personal, creative, elegant | Legibility at small sizes |
| Display | Distinctive, bold, memorable | Trends date quickly |

**Modifications that make generic fonts unique:**
- Custom letter connections
- Modified terminals or curves
- Integrated symbols (FedEx arrow)
- Unique letter spacing

---

## Industry Patterns

Not rules, but common conventions:

| Industry | Common Approach |
|----------|-----------------|
| Tech/Startup | Sans-serif wordmark or abstract symbol |
| Finance | Serif wordmark or lettermark |
| Food/Restaurant | Emblem or illustrated symbol |
| Fashion/Luxury | Clean wordmark, often serif |
| Sports | Bold symbol, dynamic shapes |
| Healthcare | Abstract symbol, blue/green, trustworthy |

Breaking patterns can differentiate, but understand why they exist first.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "logo",
  "displayName": "Logo",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770930495881,
    "commit": "https://github.com/openclaw/skills/commit/aaa59042427283895a0ae651bbe273213d93af53"
  },
  "history": []
}
```

