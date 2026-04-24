---
name: Vibe Design
slug: vibe-design
version: 1.0.0
description: Create visual designs with AI tools. Covers prompting for UI/graphics, Midjourney techniques, Figma AI workflow, and iteration patterns.
metadata: {"clawdbot":{"emoji":"🎨","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## What is Vibe Design

Design where you describe what you want and let AI generate visuals, layouts, and assets. You iterate based on results rather than pixel-pushing from scratch. Same philosophy as vibe coding applied to visual design.

**Core principle:** AI handles exploration and generation. You handle curation and refinement.

## Quick Reference

| Topic | File |
|-------|------|
| Prompting for visuals | `prompting.md` |
| UI/UX design with AI | `ui-design.md` |
| Image generation tips | `image-gen.md` |
| Figma AI workflow | `figma.md` |
| Tools by use case | `tools.md` |

## Core Rules

### 1. Use Design Vocabulary, Not Art Vocabulary
AI responds differently to design vs art terms.

❌ Art words: "beautiful", "fantasy", "render", "painting", "stunning"
✅ Design words: "interface", "layout", "component", "spacing", "hierarchy"

Bad: "beautiful mobile banking product, minimal futuristic style"
Good: "mobile banking app UI in Material Design 3, clean layout, consistent spacing, data cards with financial metrics"

### 2. Anchor with Design Systems
Adding a design system name drastically improves structure:
- "Material Design 3" → balanced spacing, cards, shadows
- "Apple HIG" → soft radii, clear typography, native feel
- "IBM Carbon" → enterprise dashboard layouts
- "Atlassian" → B2B tone, crisp typography

### 3. Layer Your Prompts
Build prompts with structure:
```
[Project type] UI design for [product/audience],
[style keywords],
[layout type],
[color palette],
[design system reference],
[rendering style]
```

### 4. Aspect Ratios Matter
- Web: --ar 16:9
- Mobile: --ar 4:5 or --ar 9:16
- Square/icons: --ar 1:1
- Always specify for consistent output

### 5. Iterate, Don't Perfect First Try
Vibe design = rapid exploration.
1. Generate 4-8 variants
2. Identify elements that work
3. Remix: "Like image 2, but with the color palette from image 3"
4. Refine winner in production tool (Figma, etc.)

### 6. AI for Exploration, Tools for Production
- **AI generates**: Mood, direction, concepts, rough layouts
- **Production tools refine**: Pixel-perfect spacing, real content, responsive behavior

Don't try to get production-ready from AI. Use it for the 80% exploration, finish the 20% manually.

### 7. Reference Over Description
When possible, show don't tell:
- Attach reference images
- Link to existing designs you like
- Use "in the style of [specific designer/brand]"

### 8. Design System Consistency
For production work:
- Export AI concepts as references, not finals
- Rebuild in your design system
- Maintain your spacing, typography, and color tokens
- AI inspiration → human implementation

### 9. Know the Tool Strengths

| Tool | Best For |
|------|----------|
| Midjourney | Artistic concepts, mood exploration |
| Figma AI | UI iteration, production design |
| DALL-E/GPT | Quick mockups, image editing |
| Stable Diffusion | Custom training, open-source control |
| Canva | Marketing assets, social media |

See `tools.md` for detailed comparison.

## [Additional Markdown]

### figma.md

# Figma AI Workflow

## Figma's AI Capabilities

### Built-in Features
- **AI image generation**: Text-to-image in frames
- **Background removal**: Smart object isolation
- **Generative fill**: Expand or replace content
- **Auto-naming layers**: Contextual layer organization
- **Asset search**: AI-powered library search

### Access
Available in Actions menu or inline toolbar. No plugin needed for core features.

## Vibe Design in Figma

### Workflow Pattern
1. Create rough layout (boxes, frames)
2. Use AI to generate content for frames
3. Iterate with "regenerate" and prompts
4. Replace AI content with real assets
5. Apply design system tokens

### Frame-Based Generation
```
1. Create frame at target size
2. Select frame
3. Actions → Generate image
4. Describe what should fill the frame
5. Regenerate until good enough
6. Refine or replace manually
```

## Useful Plugins

### AI-Powered
- **Magician**: AI design assistant, multiple features
- **Wireframe Designer**: Quick wireframe generation
- **Automator**: AI-powered automation

### Workflow Enhancement
- **Content Reel**: Real placeholder content
- **Unsplash**: Stock photos in Figma
- **Iconify**: Icon library access

## Design System Integration

### Maintaining Consistency
When using AI-generated concepts:
1. Extract color values → match to your palette
2. Note spacing proportions → apply your grid
3. Identify typography style → use your type scale
4. Capture component ideas → build with your tokens

### Token Application
After AI exploration:
```
AI output: "Nice blue card with shadow"
Your implementation:
  - Background: surface.secondary
  - Shadow: elevation.md
  - Padding: space.4
  - Border-radius: radius.lg
```

## Prototype Workflow

### AI → Interactive
1. Generate screen concepts in Figma AI
2. Extract layout and flow ideas
3. Rebuild with components
4. Add interactions and transitions
5. Test and iterate

### Speed Tips
- Use AI for hero images, illustrations
- Keep UI chrome (nav, buttons) as components
- AI for placeholder content during ideation
- Replace with real content before handoff

## Collaboration

### Sharing AI Concepts
- Comment on AI-generated frames with intent
- Mark what's "direction" vs "final"
- Use sections: "AI Exploration" vs "Production"

### Developer Handoff
- Never hand off raw AI output
- Rebuild in components with proper naming
- Use Dev Mode for clean specs
- Document design decisions, not AI prompts

### image-gen.md

# Image Generation Tips

## Platform-Specific Settings

### Midjourney
```
--ar [ratio]    Aspect ratio (16:9, 4:5, 1:1)
--v [number]    Version (6, 7)
--style raw     Cleaner, less stylized output
--q 2           Higher quality (slower)
--s [0-1000]    Stylization level
--c [0-100]     Chaos/variation level
```

**For UI work**: Use `--style raw --v 7` (or v6 for flatter)
**For concept art**: Default style, higher --s

### DALL-E / GPT-4
- Natural language works well
- Be specific about style and composition
- Can edit existing images
- Good for quick iterations

### Stable Diffusion
- Negative prompts help refine
- ControlNet for structure guidance
- Custom models for specific styles
- More technical, more control

## Quality Modifiers

### Resolution/Quality
- "High resolution", "4K", "detailed"
- "Sharp focus", "crisp details"
- Avoid: "HD" (often ignored)

### Lighting
- "Soft lighting", "studio lighting"
- "Natural light", "golden hour"
- "Dramatic shadows", "rim light"

### Composition
- "Centered", "rule of thirds"
- "Close-up", "wide shot", "aerial view"
- "Negative space", "minimal background"

## Style References

### Photography Styles
- "Product photography, white background"
- "Editorial photography, magazine quality"
- "Documentary style, authentic"
- "Portrait, shallow depth of field"

### Illustration Styles
- "Flat illustration, vector style"
- "Isometric, technical illustration"
- "Hand-drawn, sketch style"
- "3D render, Blender style"

### Brand References
- "Apple product photography style"
- "Stripe website illustration style"
- "Notion clean aesthetic"
- "Linear app interface"

## Iteration Strategies

### Upscaling
After finding a good variant:
- Midjourney: U1-U4 buttons
- Run through dedicated upscaler
- Regenerate at higher resolution

### Variations
- Subtle: Request same image with minor tweaks
- Remix: Combine elements from multiple outputs
- Evolve: "More like this, but [direction]"

### Inpainting
- Regenerate specific areas
- Fix hands, faces, text (AI weaknesses)
- Blend AI output with real elements

## Common Failures and Fixes

### Text in Images
AI-generated text is usually wrong.
Fix: Generate without text, add in design tool.

### Hands/Fingers
Often malformed.
Fix: Crop out, regenerate, or fix in editing tool.

### Brand Elements
AI can't match your exact brand.
Fix: Use AI for concept, apply brand elements manually.

### Consistency Across Set
Multiple generations won't match perfectly.
Fix: Use style reference features, or establish strong prompt consistency.

### prompting.md

# Prompting for Visual Design

## The Prompt Stack

Structure prompts in layers:

```
[Subject/Type] — What you're designing
[Style] — Visual treatment
[Details] — Specific elements
[Technical] — Aspect ratio, version, quality
```

## Effective Patterns

### UI Design Prompt Template
```
[project type] UI design for [product or audience],
[style keywords],
[layout type],
[color palette],
[design system],
--ar [ratio] --style raw --v 7
```

Example:
```
Mobile app UI for fitness tracking, dark mode,
Material Design 3, vibrant accent colors,
modern data visualization, rounded cards,
motivational look --ar 4:5 --style raw
```

### Marketing/Graphic Prompt Template
```
[Format] for [brand/purpose],
[style keywords],
[color scheme],
[mood/feeling],
[composition notes]
```

### Icon/Component Prompt Template
```
[Component type] set, [style] styles,
[design system] tokens,
[organization method],
consistent [grid] grid --ar 1:1 --style raw
```

## Vocabulary Guide

### Words That Work for UI
- Interface, layout, component, module
- Hierarchy, spacing, grid, alignment
- Card, panel, dashboard, navigation
- Clean, minimal, functional, structured
- Design system, HIG, Material Design

### Words to Avoid for UI
- Beautiful, stunning, gorgeous (vague)
- Fantasy, magical, dreamy (wrong domain)
- Render, painting, illustration (art terms)
- Perfect, amazing, best (meaningless)

### Style Modifiers
- **Clean**: Minimal decoration, clear hierarchy
- **Glassmorphism**: Frosted glass, transparency, blur
- **Neumorphism**: Soft shadows, extruded feel
- **Brutalist**: Raw, bold, unconventional
- **Corporate**: Professional, trustworthy, structured

## Iteration Prompts

After first generation:
- "Like [image number] but with [specific change]"
- "Same layout, different color palette: [colors]"
- "More [adjective], less [adjective]"
- "Combine [element from A] with [element from B]"

## Common Mistakes

### Too Vague
❌ "A nice website design"
✅ "SaaS landing page for productivity app, hero section with product screenshot, feature grid, dark mode, purple accent, Inter typography"

### Too Many Styles
❌ "Minimalist but also maximalist with lots of colors but clean"
✅ Pick ONE direction. Explore variations within it.

### No Technical Specs
❌ Missing aspect ratio, version, style flags
✅ Always include --ar, --v, --style raw for UI work

### tools.md

# Vibe Design Tools

## Quick Selection Guide

| You need... | Best tool |
|-------------|-----------|
| UI mockups and prototypes | Figma AI |
| Artistic concept exploration | Midjourney |
| Quick image edits | DALL-E / GPT-4 |
| Open-source control | Stable Diffusion |
| Marketing visuals | Canva Magic Studio |
| Video content | Runway, HeyGen |
| Brand identity | Looka |

## Image Generation

### Midjourney
- **Best for:** Artistic concepts, mood boards, visual exploration
- **Strength:** High aesthetic quality, style control
- **Weakness:** Runs through Discord, learning curve
- **UI tip:** Use --style raw and design vocabulary
- **Pricing:** $10-60/month

### DALL-E 3 / GPT-4
- **Best for:** Quick iterations, image editing
- **Strength:** Natural language, integrated in ChatGPT
- **Weakness:** Less stylistic control
- **Pricing:** Included in ChatGPT Plus ($20/mo)

### Stable Diffusion
- **Best for:** Custom models, open-source needs
- **Strength:** Free, trainable, full control
- **Weakness:** Technical setup, quality varies
- **Use via:** ComfyUI, Automatic1111, or DreamStudio

### Adobe Firefly
- **Best for:** Enterprise, brand safety
- **Strength:** Adobe ecosystem, content credentials
- **Weakness:** More conservative output
- **Pricing:** Included in Creative Cloud

## UI/UX Tools

### Figma
- **Best for:** Production UI design, prototyping
- **AI features:** Image generation, background removal, auto-naming
- **Strength:** Industry standard, collaborative
- **Pricing:** Free tier, $15+/mo for teams

### Uizard
- **Best for:** Sketch-to-UI, rapid prototyping
- **Strength:** Hand-drawn → digital conversion
- **Weakness:** Output needs refinement
- **Pricing:** Free tier, $12+/mo

## Marketing/Creative

### Canva Magic Studio
- **Best for:** Social media, marketing assets
- **Strength:** Templates, brand kits, easy
- **Weakness:** Less control for custom work
- **Pricing:** Free tier, $13+/mo

### Runway
- **Best for:** Video editing, motion graphics
- **Strength:** Gen-2 video, inpainting, motion brush
- **Pricing:** Free tier, $15+/mo

### HeyGen
- **Best for:** Talking head videos, avatars
- **Strength:** Realistic AI presenters
- **Pricing:** Free tier, $29+/mo

## Workflow Stacks

### Solo Designer
```
Midjourney (explore) + Figma (build) + Canva (assets)
Cost: ~$50/mo
```

### Design Team
```
Figma Team + Midjourney + Adobe CC
Cost: ~$100+/mo per seat
```

### Non-Designer
```
Canva Magic Studio + DALL-E
Cost: ~$30/mo
```

## Integration Tips

### Midjourney → Figma
1. Generate concepts in Midjourney
2. Download selected images
3. Import as reference layer in Figma
4. Rebuild using your design system
5. Delete reference when done

### AI → Production Checklist
- [ ] Extracted color palette
- [ ] Noted spacing relationships
- [ ] Identified typography direction
- [ ] Listed component ideas
- [ ] Documented mood/feeling
- [ ] Rebuilt with real tokens
- [ ] Replaced placeholder content
- [ ] Tested responsive behavior

### ui-design.md

# UI/UX Design with AI

## The Vibe UI Workflow

1. **Explore** — Generate concepts with AI (Midjourney, Figma AI)
2. **Select** — Identify what works across variants
3. **Reference** — Import as reference, not final asset
4. **Rebuild** — Recreate in your design system
5. **Iterate** — Use AI for variations, human for polish

## Prompting for UI Screens

### Landing Pages
```
Modern SaaS landing page UI for [product type],
clean layout, hero section with [key element],
[color palette], [style blend],
minimal typography --ar 16:9 --style raw --v 7
```

### Dashboards
```
Web dashboard UI for [domain] system,
clean data visualization, [color scheme],
modular card layout, [design system] influence,
professional tone --ar 16:9 --style raw
```

### Mobile Apps
```
Mobile app UI for [purpose], [mode],
[design system], [accent colors],
modern [specific elements], rounded cards,
[mood/feeling] --ar 4:5 --style raw
```

## Design System Anchors

Reference these for consistent structure:

| System | Effect |
|--------|--------|
| Material Design 3 | Cards, elevation, spacing rhythm |
| Apple HIG | Soft corners, system fonts, native feel |
| IBM Carbon | Enterprise, data-dense, crisp |
| Atlassian | Collaborative tools, blue palette |
| Tailwind UI | Utility-first, clean components |

## Component Generation

### Buttons
```
UI design system buttons set, 
primary/secondary/ghost styles,
Material 3 tokens, Figma component sheet,
consistent 8px grid --ar 1:1 --style raw
```

### Forms
```
Form component library, 
input fields, dropdowns, checkboxes,
[design system] styling, 
states: default, hover, focus, error,
light mode --ar 16:9 --style raw
```

### Cards
```
Card component variations for [purpose],
[content type] layouts,
[visual style], consistent padding,
[design system] shadows --ar 1:1 --style raw
```

## Version Differences (Midjourney)

- **v7**: Tends toward 3D, depth, gradients
- **v6**: Flatter, more traditional UI look

Test both for UI work. v6 often better for production-style mockups.

## From AI to Production

### What to Extract
- Color palettes and relationships
- Layout structure and proportions
- Component ideas and arrangements
- Mood and visual direction

### What to Rebuild
- Exact spacing (use your grid)
- Typography (use your type scale)
- Interactive states
- Responsive behavior
- Real content

### Anti-Pattern
❌ Trying to use AI output directly in production
✅ Using AI output as detailed reference for manual rebuild


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "vibe-design",
  "displayName": "Vibe Design",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771283882531,
    "commit": "https://github.com/openclaw/skills/commit/84f30eab3301517bcc2c1cb44ecfb625ae3ce4b2"
  },
  "history": []
}
```

