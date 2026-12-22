---
name: SVG
version: 1.1.0
changelog: "Restructured with auxiliary files for focused reference"
description: Create and optimize SVG graphics with proper viewBox, accessibility, and CSS styling.
metadata: {"clawdbot":{"emoji":"📐","requires":{},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File | Key Trap |
|-------|------|----------|
| viewBox & Scaling | `viewbox.md` | Missing viewBox = no scaling |
| Screen Readers | `accessibility.md` | role="img" + title as first child |
| SVGO Config | `optimization.md` | Default removes viewBox/title |
| Inline vs img | `embedding.md` | `<img>` cannot be styled with CSS |
| currentColor | `styling.md` | Hardcoded fills block theming |

## Critical Defaults

```svg
<!-- Minimum viable SVG -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
  <path d="..."/>
</svg>
```

## Common Mistakes Checklist

- [ ] viewBox present (not just width/height)
- [ ] Coordinates within viewBox bounds
- [ ] No hardcoded `fill="#000"` if theming needed
- [ ] `role="img"` + `<title>` for informative SVGs
- [ ] `aria-hidden="true"` for decorative SVGs
- [ ] Unique IDs across all inline SVGs on page
- [ ] xmlns included for external `.svg` files

## Memory Storage

User preferences persist in `~/svg/memory.md`. Create on first use.

```markdown
## User Preferences
<!-- SVG workflow defaults. Format: "setting: value" -->
<!-- Examples: default_viewbox: 0 0 24 24, prefer_inline: true -->

## Accessibility Mode
<!-- informative | decorative -->

## Optimization
<!-- Tool and settings. Format: "tool: setting" -->
<!-- Examples: svgo: preset-default, remove_metadata: true -->

## Icon Defaults
<!-- Fill and sizing preferences -->
<!-- Examples: fill: currentColor, default_size: 24x24 -->
```

*Empty sections = use skill defaults. Learns user preferences over time.*

## [Additional Markdown]

### accessibility.md

# SVG Accessibility — Real Screen Reader Traps

## Informative vs Decorative

**Informative (conveys meaning):**
```html
<svg role="img" aria-labelledby="chart-title">
  <title id="chart-title">Sales increased 25% in Q4</title>
  <!-- paths -->
</svg>
```

**Decorative (purely visual):**
```html
<svg aria-hidden="true" focusable="false">
  <!-- paths -->
</svg>
```

## Critical Rules

| Element | Requirement |
|---------|-------------|
| `role="img"` | Required — ensures AT treats as image |
| `<title>` | Must be **first child** of `<svg>` |
| `aria-labelledby` | More reliable than `aria-label` for SVG |
| `focusable="false"` | Prevents tab stops in IE/Edge |

## ID Collision Trap

IDs must be unique across **all** inline SVGs on page:

```html
<!-- ❌ Breaks when both icons on same page -->
<svg><title id="icon">Home</title>...</svg>
<svg><title id="icon">Settings</title>...</svg>

<!-- ✅ Unique IDs -->
<svg><title id="icon-home">Home</title>...</svg>
<svg><title id="icon-settings">Settings</title>...</svg>
```

## Complex Graphics

For charts/diagrams, add `<desc>` with detailed description:

```html
<svg role="img" aria-labelledby="chart-title chart-desc">
  <title id="chart-title">Q4 Revenue</title>
  <desc id="chart-desc">Bar chart showing revenue grew from $2M to $2.5M</desc>
</svg>
```

## img Tag Trap

```html
<!-- ❌ Screen readers may announce filename -->
<img src="chart.svg">

<!-- ✅ Proper alt text -->
<img src="chart.svg" alt="Sales chart showing 25% growth">
```

When using `<img>`, accessibility comes from `alt`, not internal `<title>`.

### embedding.md

# SVG Embedding Methods — Choosing Wrong = No Styling

## Method Comparison

| Method | CSS Styling | Caching | Animation | JS Access |
|--------|-------------|---------|-----------|-----------|
| Inline `<svg>` | ✅ Full | ❌ No | ✅ Yes | ✅ Yes |
| `<img src>` | ❌ No | ✅ Yes | ❌ No | ❌ No |
| `<use>` sprite | ⚠️ Partial | ✅ Yes | ⚠️ Limited | ❌ No |
| CSS background | ❌ No | ✅ Yes | ❌ No | ❌ No |
| `<object>` | ⚠️ Scoped | ✅ Yes | ✅ Yes | ⚠️ Complex |

## The Styling Trap

```html
<!-- ❌ Cannot change color with CSS -->
<img src="icon.svg" class="icon">

<!-- ❌ Cannot change color with CSS -->
<div style="background-image: url(icon.svg)"></div>

<!-- ✅ Full CSS control -->
<svg class="icon">...</svg>
```

**Rule:** If you need CSS styling → must use inline SVG or `<use>` sprites.

## xmlns Requirement

External `.svg` files **require** xmlns:

```svg
<!-- ✅ Works as external file -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">

<!-- ❌ May fail when loaded externally -->
<svg viewBox="0 0 24 24">
```

Inline SVG in HTML5 doesn't require xmlns (but doesn't hurt).

## Symbol Sprite Pattern

```html
<!-- Hidden sprite (once in page) -->
<svg style="display:none">
  <symbol id="icon-home" viewBox="0 0 24 24">
    <path d="..."/>
  </symbol>
</svg>

<!-- Use anywhere -->
<svg class="icon"><use href="#icon-home"/></svg>
```

**Trap:** `xlink:href` is deprecated. Use `href` for modern browsers.

## External Sprite CORS

```html
<!-- ❌ Fails cross-origin without CORS -->
<use href="https://cdn.example.com/sprites.svg#icon"/>
```

External sprites must be same-origin or CORS-enabled.

### optimization.md

# SVG Optimization — SVGO Traps & Performance

## SVGO Destructive Defaults

SVGO default config **breaks** functionality. Always override:

```javascript
// svgo.config.mjs
export default {
  plugins: [{
    name: 'preset-default',
    params: {
      overrides: {
        removeViewBox: false,      // NEVER remove
        removeTitle: false,        // Breaks accessibility
        removeDesc: false,         // Breaks accessibility
        cleanupIds: false,         // Breaks CSS/JS references
      }
    }
  }]
};
```

**Always verify output** — check viewBox and title exist after optimization.

## Safe to Remove

- Editor metadata (Illustrator, Sketch cruft)
- XML comments
- Empty groups `<g></g>`
- Unused `<defs>`
- Redundant attributes

Typical reduction: **50-80%** for Illustrator/Figma exports.

## Performance by Embedding Method

Benchmark (1000 icons):

| Method | Time | Use Case |
|--------|------|----------|
| `<img>` data URI | 67ms | Fastest, static |
| Inline optimized | 75ms | Dynamic styling |
| Symbol sprite | 99ms | Icon systems |
| External sprite | 126ms | Avoid in Chrome |

## Icon System Strategy

- **< 10 icons:** Inline SVG is fine
- **10-50 icons:** Symbol sprite recommended
- **> 50 icons:** Consider font icons or lazy loading

## Checking File Size

```bash
# Before
ls -la icon.svg  # 12KB

# After SVGO
npx svgo icon.svg
ls -la icon.svg  # 2KB
```

If reduction is < 30%, source was already clean.

### styling.md

# SVG CSS Styling — currentColor & Theming Traps

## currentColor Inheritance

```svg
<svg fill="currentColor">
  <path d="..."/>
</svg>
```

```css
.icon { color: blue; }
.icon:hover { color: red; }  /* SVG changes too */
```

**This only works if:**
1. SVG is inline (not `<img>` or background)
2. No hardcoded fill in paths

## Hardcoded Fill Trap

```svg
<!-- ❌ Can't theme — fill is hardcoded -->
<svg>
  <path fill="#000000" d="..."/>
</svg>

<!-- ✅ Themeable — inherits from CSS -->
<svg fill="currentColor">
  <path d="..."/>
</svg>
```

**Figma/Illustrator exports** often hardcode fills. Remove them.

## CSS Custom Properties

For multi-color icons:

```svg
<svg>
  <style>
    .primary { fill: var(--icon-primary, currentColor); }
    .secondary { fill: var(--icon-secondary, #ccc); }
  </style>
  <path class="primary" d="..."/>
  <path class="secondary" d="..."/>
</svg>
```

```css
/* Theme from outside */
.dark-mode svg {
  --icon-primary: white;
  --icon-secondary: #666;
}
```

## Stroke vs Fill

```svg
<!-- Fill-based icon -->
<svg fill="currentColor" stroke="none">

<!-- Stroke-based icon -->
<svg fill="none" stroke="currentColor" stroke-width="2">
```

**Trap:** Mixing stroke and fill on same icon with `currentColor` — both become same color.

## Important: CSS Specificity

Inline `style` or `fill` attributes beat external CSS:

```svg
<!-- ❌ CSS can't override this -->
<path style="fill: black" d="..."/>

<!-- ✅ CSS can style this -->
<path d="..."/>
```

Clean SVG exports before using in design systems.

### viewbox.md

# viewBox — Critical Scaling Traps

## viewBox vs width/height

```svg
<!-- ✅ Scales to any container size -->
<svg viewBox="0 0 24 24">
  <circle cx="12" cy="12" r="10"/>
</svg>

<!-- ❌ Fixed 24x24, never scales -->
<svg width="24" height="24">
  <circle cx="12" cy="12" r="10"/>
</svg>
```

**Rule:** Always include viewBox. Remove fixed `width`/`height` for responsive SVGs.

## Coordinates Must Match viewBox

Elements outside viewBox bounds are **invisible**:

```svg
<!-- ❌ Circle at 500,500 but viewBox only covers 0-100 -->
<svg viewBox="0 0 100 100">
  <circle cx="500" cy="500" r="40"/>  <!-- invisible -->
</svg>
```

## viewBox Is Unitless

```svg
<!-- ❌ WRONG — units break viewBox -->
<svg viewBox="0 0 100px 100px">

<!-- ✅ Correct — no units -->
<svg viewBox="0 0 100 100">
```

## preserveAspectRatio Traps

Default `xMidYMid meet` is usually correct. Only override with intent:

```svg
<!-- Stretches/distorts the SVG -->
<svg viewBox="0 0 100 50" preserveAspectRatio="none">
```

**Common trap:** Setting `none` to "fix" sizing issues instead of fixing viewBox.

## Figma/Illustrator Export Trap

Exports often include viewBox offset from artboard position:

```svg
<!-- ❌ Exported with offset -->
<svg viewBox="234 567 100 100">

<!-- ✅ Normalized -->
<svg viewBox="0 0 100 100">
```

Always normalize viewBox to `0 0 width height` unless offset is intentional.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "svg",
  "displayName": "SVG",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771184099817,
    "commit": "https://github.com/openclaw/skills/commit/493760b30865c9359444e4ca08258316e970764d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770731536663,
      "commit": "https://github.com/openclaw/skills/commit/249aec9e5eb846d9bcea6c34863d52c5fda0cb56"
    }
  ]
}
```

