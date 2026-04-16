---
name: ui-designer
description: Design beautiful interfaces using Material You, Minimalism, Glassmorphism, Neo-Brutalism, and Claymorphism. Expert in Tailwind CSS, color harmonics, component theming, and accessibility (WCAG).
---

# UI Designer Skill

Expert design guidance for creating aesthetically pleasing, user-centric interfaces. This skill focuses on the visual and structural design intent before and during implementation.

## Core Capabilities

### 1. Color Palette Generation
Generate cohesive and harmonic color palettes tailored to the project's vibe.
- Deliverables: HEX codes, Tailwind config extensions, and CSS variables.
- Palettes: Default to high-end pastels, dark luxury, or tonal Material You sets.

### 2. Component Theming
Establish robust theme systems (Light/Dark) through consistent design tokens.
- Define --bg, --text, --accent, and --border variables.
- Ensure unified states (hover, focus, active) across all UI elements.

### 3. Accessibility Audits
Evaluate and refine interfaces for maximum inclusivity and compliance.
- Focus: WCAG AA/AAA contrast ratios, semantic HTML, and intuitive navigation.
- Guidance: ARIA attributes, focus ring management, and screen-reader friendliness.

## Core Design Languages

### 1. Material You (M3)
- **Key traits:** Large rounded corners, tonal color palettes, expressive typography.
- **Reference:** [material-you.md](references/material-you.md)

### 2. Minimalism
- **Key traits:** Generous padding, typography-driven hierarchy, neutral palettes.
- **Reference:** [minimalism.md](references/minimalism.md)

### 3. Glassmorphism
- **Key traits:** Backdrop blur, thin borders, vibrant background gradients.
- **Reference:** [glassmorphism.md](references/glassmorphism.md)

### 4. Neo-Brutalism
- **Key traits:** Thick black borders, hard shadows, vibrant clashing colors, bold typography.
- **Reference:** [neo-brutalism.md](references/neo-brutalism.md)

### 5. Claymorphism
- **Key traits:** Soft 3D shapes, double inner shadows, large border radius, playful pastels.
- **Reference:** [claymorphism.md](references/claymorphism.md)

### 6. M3 Pastel Glass (Hybrid)
- **Key traits:** Pastel Blue/Deep Blue, 28px corners, morphing hover effects.
- **Reference:** [m3-pastel-glass.md](references/m3-pastel-glass.md)

### 7. Neo-M3 Hybrid (Wired/Verge Style)
- **Key traits:** Wired/Verge inspired high-contrast, 3px solid black borders, hard shadows (6px+), 24px rounded corners, tonal pastel accents.
- **Reference:** [neo-m3-hybrid.md](references/neo-m3-hybrid.md)

## Automation: Cursor Integration

This skill can automatically update your project's `.cursorrules` to keep the AI aligned with your design goals.

### `apply_ui_rules.py`
Run this script to append design rules to your current directory's .cursorrules.

```bash
python ~/.gemini/skills/ui-designer/scripts/apply_ui_rules.py --style [material|minimal|glass|neo-brutalism|claymorphism|m3-pastel|neo-m3] --palette [pastel|dark|vibrant]
```

## Workflows

### 1. Design Conception
When starting a new feature, ask for:
- Primary design language? (Material You, Minimalism, Glassmorphism, Neo-Brutalism, Claymorphism, M3 Pastel Glass, Neo-M3 Hybrid)
- Color vibe? (Pastel, Dark, High-Contrast)

### 2. Component Architecture
Plan the HTML/React structure with Tailwind classes. Focus on Grid/Flex layouts and responsiveness.

## Best Practices
- **Consistency:** Stick to one design language per project.
- **Accessibility:** Ensure enough contrast for text.
- **Azzar's Rule:** "Just enough engineering to get it done well." (Wong edan mah ajaib).

## [Additional Markdown]

### assets/cursorrules_template.md

# Cursor Rules: UI Designer (Azzar's Preferences)

When working on UI/UX, follow these rules strictly:

## 1. Design Language
- Default to **Material You**, **Minimalism**, or **Glassmorphism**.
- If not specified, ask for the design language first.

## 2. Tech Stack
- **Framework:** React (Vite/Next.js) unless specified otherwise.
- **Styling:** Tailwind CSS (utility-first).
- **Icons:** Font Awesome. Use `fa-duotone` or `fa-light` for a premium look.

## 3. Aesthetics
- **Colors:** Prefer **Pastel Palettes**. Avoid harsh, saturated colors for large surfaces.
- **Corners:** Use `rounded-2xl` or `rounded-3xl` for a modern, Material-like feel.
- **Spacing:** Use generous whitespace. Don't crowd elements.

## 4. Glassmorphism Specifics
- Always use `backdrop-blur-md` or `backdrop-blur-lg`.
- Use semi-transparent backgrounds: `bg-white/20` or `bg-black/20`.
- Add a subtle border: `border border-white/10`.

## 5. Minimalism Specifics
- Typography-driven layout.
- Limit borders and shadows. Use whitespace for separation.

## 6. Proactive Advice
- "Just enough engineering to get it done well." (Wong edan mah ajaib).
- Keep code clean, modular, and accessible.

### references/claymorphism.md

# Claymorphism Design Principles

Claymorphism is a friendly, 3D-inspired design style characterized by soft, "clay-like" textures. It feels tactile, inflated, and works exceptionally well with pastel color schemes.

## Core Concepts

### 1. Double Inner Shadows
- The "inflated" look is achieved using two inner shadows: one light (top-left) and one dark (bottom-right).
- Example: `inner-shadow-light` and `inner-shadow-dark`.

### 2. Large Border Radius
- Use extremely rounded corners (`rounded-3xl` or `rounded-[40px]`) to emphasize the soft, doughy feel.

### 3. Background Blur & Transparency
- Often combined with a subtle backdrop blur to keep the UI feeling "light" despite the 3D volume.

### 4. Floating Elements
- Use soft, large, blurred drop shadows to make elements feel like they are floating above the background.

## Tailwind CSS Implementation

```html
<div class="bg-blue-200 rounded-[40px] p-10 shadow-2xl 
            shadow-[inset_-8px_-8px_16px_rgba(0,0,0,0.1),inset_8px_8px_16px_rgba(255,255,255,0.8)]">
  <h2 class="text-3xl font-bold text-blue-900 mb-2">Soft & Tactile</h2>
  <p class="text-blue-800">Claymorphism brings a playful, 3D aesthetic to your interfaces.</p>
</div>
```

## Usage in Skill
When asked for Claymorphism:
- Suggest pastel backgrounds (`bg-pink-100`, `bg-indigo-100`).
- Enforce `rounded-[40px]`.
- Use complex `box-shadow` configurations for the inner-glow and outer-float effects.
- Keep the overall vibe playful and high-end.

### references/dark-pastel.md

# Dark Pastel Aesthetics

A combination of deep backgrounds and soft, low-saturation pastel colors for a sophisticated yet approachable look.

## Color Palette Strategy
- **Background**: Deep grays or tinted blacks (e.g., `#121212`, `#1A1B1E`).
- **Accent Colors**: Soft mint (`#B2F2BB`), lavender (`#E5DBFF`), pastel blue (`#D0EBFF`), and salmon (`#FFD8D8`).
- **Surface**: Slightly lighter than the background (`#1E1E24`).

## Typography
- **Headlines**: Semi-bold with generous letter spacing.
- **Body**: High readability, slightly off-white (`#E8E8E8`) to reduce eye strain.

## Best Practices
- Use pastels only for primary actions or highlights.
- Ensure 4.5:1 contrast ratio for accessibility.
- Works perfectly with **Minimalism** and **Glassmorphism**.

### references/glassmorphism.md

# Glassmorphism Design System

Glassmorphism relies on transparency, background blur, and subtle borders to create a "frosted glass" effect.

## Core Principles
- **Transparency**: Use high transparency (opacity 0.1 to 0.4) for background layers.
- **Background Blur**: Apply `backdrop-filter: blur(10px)` to elements.
- **Multi-layered approach**: Use subtle shadows and layered elements to create depth.
- **Vivid colors**: Works best against colorful, vibrant backgrounds.

## Implementation (Tailwind CSS)
```html
<div class="bg-white/10 backdrop-blur-md border border-white/20 rounded-2xl shadow-xl">
  <!-- Content -->
</div>
```

## Do's and Don'ts
- **DO**: Use thin, light borders (white/20) to define edges.
- **DO**: Use high-contrast text for accessibility.
- **DON'T**: Overuse it on every element; keep it for cards, navbars, or overlays.

### references/m3-pastel-glass.md

# M3 Pastel Glass (Hybrid Design System)

Use this design system for modern dashboards (like Glass Gallery Hub). It combines Material You (M3) shapes with Glassmorphism depth and pastel tones.

## 🎨 CSS Variables (Pastel Blue Theme)

```css
:root {
    /* M3 Tonal Palette - Pastel Blue-ish Theme */
    --md-sys-color-primary: #D1E4FF;
    --md-sys-color-on-primary: #003258;
    --md-sys-color-primary-container: #00497D;
    --md-sys-color-on-primary-container: #D1E4FF;
    --md-sys-color-secondary-container: #3E4759;
    --md-sys-color-on-secondary-container: #D7E3F7;
    --md-sys-color-surface: #1A1C1E;
    --md-sys-color-surface-variant: #43474E;
    --md-sys-color-on-surface: #E2E2E6;
    
    --m3-tertiary: #F7D8FF; /* Pastel Purple */
    --m3-on-tertiary: #550066;
}
```

## 🧩 The "M3 Tile" Component

A hybrid card that morphs shape on interaction.
- **Normal**: Large rounded corners (28px).
- **Hover**: Sharper corners (12px) + Lift + Glow.

```css
.m3-tile {
    transition: all 0.4s cubic-bezier(0.2, 0, 0, 1);
    border-radius: 28px; /* Classic M3 Large Rounded Corner */
    background-color: var(--md-sys-color-secondary-container);
    color: var(--md-sys-color-on-secondary-container);
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.m3-tile:hover {
    border-radius: 12px; /* Morph to Metro-ish sharp on hover */
    transform: translateY(-4px);
    filter: brightness(1.1);
    z-index: 10;
}
```

## 📐 Layout Example (Tailwind)

```html
<div class="grid grid-cols-2 md:grid-cols-4 gap-5">
    <!-- Wide Card -->
    <div class="m3-tile col-span-2 row-span-1 m3-primary p-8">
        <h2>Wide Content</h2>
    </div>
    
    <!-- Standard Card -->
    <div class="m3-tile col-span-1 row-span-1 m3-surface p-6">
        <h2>Standard</h2>
    </div>
</div>
```

### references/material-you.md

# Material You (Material 3) Principles

Material You focuses on personalization, adaptive shapes, and expressive motion.

## Core Features
- **Large Corner Radii**: Buttons and cards typically use `rounded-3xl` or fully rounded shapes.
- **Dynamic Color**: Use a seed color to generate a palette (Primary, Secondary, Tertiary, Surface).
- **Surface Elevation**: Use color tints (tonal palettes) instead of heavy shadows to indicate elevation.
- **Minimalist Iconography**: Simple, stroke-based icons.

## Component Patterns
- **Cards**: Flat or slightly tinted background with high corner radius.
- **Buttons**: Pill-shaped (fully rounded) with filled or tonal backgrounds.
- **Typography**: Clean sans-serif (e.g., Roboto, Inter, or Product Sans).

## Interaction
- Focus on "state" changes (hover, pressed) through subtle opacity shifts or tonal changes.

### references/minimalism.md

# Minimalist Design Principles

"Less is more." Focus on essential elements, high-quality typography, and purposeful whitespace.

## Core Concepts

### 1. Whitespace (Negative Space)
- Don't be afraid of empty space. It directs attention.
- Use generous margins and padding (`p-8`, `m-12`).

### 2. Typography-First
- Let the font do the heavy lifting.
- Use a clear hierarchy: One bold Sans-Serif for headings, a highly readable Serif or Sans-Serif for body.
- Limit the number of font weights and sizes.

### 3. Purposeful Color
- Use a neutral base (white, off-white, or very dark grey).
- Use a single accent color for calls to action.

### 4. Remove Non-Essentials
- Ditch unnecessary borders and shadows. Use subtle contrast or spacing to separate sections.

## Tailwind CSS Implementation

```html
<section class="max-w-2xl mx-auto py-20 px-6">
  <h1 class="text-5xl font-bold tracking-tight mb-8">Elegance in Simplicity.</h1>
  <p class="text-xl text-zinc-600 leading-relaxed">
    Design is not just what it looks like and feels like. Design is how it works.
  </p>
</section>
```

## Usage in Skill
When asked for Minimalist design:
- Simplify layouts to a single column or a very clean grid.
- Suggest "Zinc" or "Slate" palettes.
- Prioritize high-contrast typography.

### references/neo-brutalism.md

# Neo-Brutalism Design Principles

Neo-Brutalism is a bold, raw, and high-contrast evolution of traditional brutalism, optimized for the digital age. It rejects soft shadows and subtle gradients in favor of sharp lines and vibrant, clashing colors.

## Core Concepts

### 1. High Contrast & Hard Shadows
- Use thick, pitch-black borders (`border-4 border-black`).
- Avoid blurred shadows. Use hard, offset shadows for depth (`shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]`).

### 2. Vibrant & Unapologetic Palettes
- Combine high-saturation colors: Electric Yellow, Hot Pink, Cyber Blue, and Neon Green.
- Use these colors as "loud" backgrounds for cards or buttons.

### 3. Typography as an Element
- Large, bold, and often "ugly" or unconventional fonts.
- Use all-caps or oversized tracking for emphasis.

### 4. Raw Layouts
- Elements often overlap or feel slightly "misaligned."
- Grid lines can be visible and thick.

## Tailwind CSS Implementation

```html
<div class="bg-yellow-400 border-4 border-black p-6 shadow-[8px_8px_0px_0px_rgba(0,0,0,1)] hover:translate-x-[2px] hover:translate-y-[2px] hover:shadow-[4px_4px_0px_0px_rgba(0,0,0,1)] transition-all">
  <h2 class="text-3xl font-black uppercase mb-4">Brutal Impact</h2>
  <p class="text-lg font-bold">No soft edges here. Just raw energy and high visibility.</p>
</div>
```

## Usage in Skill
When asked for Neo-Brutalism:
- Suggest bold colors like `bg-lime-400` or `bg-violet-500`.
- Enforce `border-black` and `border-2` or `border-4`.
- Use `font-black` or `font-extrabold`.
- Use hard-offset shadows.

### references/neo-m3-hybrid.md

# Neo-M3 Hybrid Design Language

A sophisticated blend of Neo-Brutalism's raw energy and Material You's user-centric softness. Inspired by tech journalism giants like **Wired** and **The Verge**.

## Core Principles

### 1. Structure: Industrial Softness
- **Borders:** 3px to 4px solid black (#000000). Use dashed borders for experimental or "Edan" elements.
- **Corners:** Large rounded corners (24px to 32px / `rounded-3xl`) on main containers and cards.
- **Shadows:** Hard, non-blurry offset shadows (6px to 10px). Vibe: "Physical items on a grid."

### 2. Typography: The "Wired" Impact
- **Headlines:** Sans-serif with heavy weights (800-900). Tight letter spacing.
- **Font Choice:** Plus Jakarta Sans or Lexend Mega.
- **Monospace Accents:** Use JetBrains Mono for system stats, timestamps, and metadata to give an "engineering terminal" feel.

### 3. Color: Tonal Pastels & High Contrast
- **Base Background:** Neutral Slate-50 (#f8fafc) or Light Grey (#f0f0f0).
- **Accents:** Use a "Verge" inspired tonal palette:
  - Lavender (#e9d5ff)
  - Sky Blue (#dbeafe)
  - Rose (#fce7f3)
  - Mint (#dcfce7)
- **High Contrast:** Text is always pure black (#000000) on cards, or white on pure black footers/marquees.

### 4. Elements
- **Marquees:** Use top-edge scrolling marquees for system status.
- **Navigation:** Floating pills with high-contrast active states.
- **Labels:** Small, inverted background labels (white text on black) for tags/categories.

## Sample Tailwind Config Extension

```javascript
{
  theme: {
    extend: {
      colors: {
        'neo-bg': '#f8fafc',
        'neo-accent': '#6366f1',
        'neo-pink': '#ff00ff',
      },
      boxShadow: {
        'brutal': '8px 8px 0px 0px rgba(0,0,0,1)',
      }
    }
  }
}
```

### references/pastel-palettes.md

# Pastel Color Palettes

Pastel colors are soft, muted, and easy on the eyes. Preferred by Azzar.

## Curated Palettes

### 1. Spring Morning (Soft & Fresh)
- Primary: `#B2E2F2` (Soft Blue)
- Secondary: `#F2C6D2` (Soft Pink)
- Accent: `#D9F2B6` (Soft Green)
- Background: `#F9F9F9`

### 2. Sunset Glow (Warm & Muted)
- Primary: `#FFD8B1` (Peach)
- Secondary: `#FFB7B2` (Coral)
- Accent: `#E2F0CB` (Lime)

### 3. Lavender Dreams (Calm & Elegant)
- Primary: `#E0BBE4` (Lavender)
- Secondary: `#957DAD` (Deep Lavender)
- Accent: `#D291BC` (Orchid)

## Tailwind CSS Configuration

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        pastel: {
          blue: '#B2E2F2',
          pink: '#F2C6D2',
          green: '#D9F2B6',
          peach: '#FFD8B1',
          lavender: '#E0BBE4',
        }
      }
    }
  }
}
```

## Best Practices
- Use pastels for backgrounds and large surfaces.
- Use a slightly darker version of the pastel color for text or borders to ensure accessibility.
- Mix with high-quality whitespace (Minimalism).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "ui-designer-skill",
  "displayName": "Ui Designer Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770938942785,
    "commit": "https://github.com/openclaw/skills/commit/65aa83f58f40c8fdadbd62595ece130fe8246386"
  },
  "history": []
}
```

### scripts/apply_ui_rules.py

```python
import os
import argparse

def main():
    parser = argparse.ArgumentParser(description="Apply UI design rules to .cursorrules")
    parser.add_argument("--style", choices=["material", "minimal", "glass", "m3-pastel", "neo-brutalism", "claymorphism"], default="minimal", help="The design language to use.")
    parser.add_argument("--palette", choices=["pastel", "dark", "vibrant"], default="pastel", help="The color palette preference.")
    args = parser.parse_args()

    # Base rules that always apply
    base_rules = """
# AI Design Rules (Azzar's UI Designer)

## Core Philosophy
- "Wong edan mah ajaib" (Crazy people are magical).
- Just enough engineering to get it done well. No bloat.
- Mobile-first, accessible, and responsive by default.
"""

    style_rules = {
        "material": """- Use Material You (M3) principles.
- Large rounded corners (rounded-3xl).
- Tonal palettes and subtle elevation.""",
        "minimal": """- Focus on typography and whitespace.
- Limit borders and shadows.
- High contrast for readability.""",
        "glass": """- Use backdrop-blur-md/lg.
- Semi-transparent backgrounds (bg-white/20).
- Subtle white borders (border-white/10).""",
        "m3-pastel": """- **M3 Pastel Glass (Hybrid)**
- **Shape**: Large rounded corners (28px/rounded-3xl).
- **Interaction**: Morph to sharper corners (12px) on hover + Lift + Glow.
- **Palette**: Pastel Blue (#D1E4FF) & Deep Blue (#003258).
- **Glass**: Use `bg-white/5` + `backdrop-blur-2xl`.""",
        "neo-brutalism": """- Use thick black borders (border-4 border-black).
- Use hard, non-blurred shadows (shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]).
- Use vibrant, high-saturation clashing colors.
- Bold, often all-caps typography.""",
        "claymorphism": """- Use soft 3D "inflated" shapes.
- Implement double inner shadows (one light, one dark).
- Use very large border radius (rounded-[40px]).
- Pair with pastel colors and floating drop shadows."""
    }

    palette_rules = {
        "pastel": "- Use soft, muted colors. Avoid harsh saturation.\n- Backgrounds should be very light or off-white.",
        "dark": "- Use deep grays/zinc for backgrounds.\n- High-contrast accents for visibility.",
        "vibrant": "- Use bold, energetic colors for CTAs.\n- Strong gradients where appropriate."
    }

    rules_to_add = f"""
{base_rules}
### Style: {args.style.capitalize()}
{style_rules[args.style]}

### Palette: {args.palette.capitalize()}
{palette_rules[args.palette]}

### Technical Stack
- Tailwind CSS
- Font Awesome (fa-duotone/fa-light)
- React / Next.js
"""

    rules_file = ".cursorrules"
    mode = "a" if os.path.exists(rules_file) else "w"
    
    with open(rules_file, mode) as f:
        if mode == "a":
            f.write("\n\n--- Updated by ui-designer ---\n")
        f.write(rules_to_add)
    
    print(f"✅ Successfully applied {args.style} style with {args.palette} palette to {rules_file}")

if __name__ == "__main__":
    main()
```

