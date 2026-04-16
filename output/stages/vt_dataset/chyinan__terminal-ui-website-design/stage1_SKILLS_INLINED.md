---
name: terminal-ui-design-system
description: Create terminal-inspired UI interfaces with macOS-style window decorations, monospace typography, and a warm color palette. Use this skill when building developer tools, code marketplaces, technical documentation sites, or any interface that benefits from a terminal/command-line aesthetic. Provides complete design system specifications including color palette, typography, spacing, components, and CSS implementation details.
---

# Terminal UI Design System

A comprehensive design system for creating terminal-inspired user interfaces with macOS-style window decorations, monospace typography, and a warm, developer-friendly color palette. This design system is optimized for developer tools, code marketplaces, technical documentation, and any interface that benefits from a command-line aesthetic.

## Design Philosophy

**Core Principles:**
- **Terminal Aesthetic**: Mimics macOS terminal windows with colored dots, monospace fonts, and command-line syntax
- **Developer-First**: Uses syntax highlighting colors, code-like structures, and terminal metaphors
- **Warm & Approachable**: Warm terracotta primary color (#cc7a60) creates a friendly, non-intimidating feel
- **High Contrast**: Clear visual hierarchy with distinct text colors and backgrounds
- **Functional Beauty**: Every design element serves a purpose while maintaining visual appeal

## Color System

### Primary Palette

**Main Brand Color:**
- `--primary: #cc7a60` - Warm terracotta/orange-brown, used for primary actions, accents, and highlights
- `--primary-foreground: #fff` - White text on primary backgrounds
- `--primary-dark: #b56850` - Darker shade for hover states
- `--primary-light: #d8907a` - Lighter shade for subtle accents
- `--ring: #cc7a60` - Focus ring color (same as primary)

**Warm Accent:**
- `--warm-red: #c85a3f` - Used for code block borders and warm accents

### Semantic Colors

**Backgrounds:**
- `--background: #fff` - Pure white for main backgrounds
- `--bg-main: #f8f8f8` - Light gray for page background (with subtle grid pattern)
- `--bg-card: #fff` - White for card components
- `--bg-code: #fafafa` - Very light gray for code blocks and window headers
- `--secondary: #f9fafb` - Light gray for secondary backgrounds
- `--muted: #f3f4f6` - Muted gray for subtle backgrounds

**Text Colors:**
- `--foreground: #111827` - Near-black for primary text (excellent readability)
- `--text-primary: #111827` - Primary text color
- `--text-secondary: #666666` - Medium gray for secondary text
- `--text-muted: #5b6370` - Muted gray for less important text
- `--muted-foreground: #5b6370` - Foreground on muted backgrounds

**Borders:**
- `--border: #8b929e` - Medium gray for main borders
- `--border-light: #e5e7eb` - Light gray for subtle dividers
- `--input: #8b929e` - Input border color

**Status Colors:**
- `--success: #22c55e` - Green for success states
- `--warning: #f59e0b` - Amber for warnings
- `--danger: #ef4444` - Red for errors/destructive actions
- `--accent: #f59e0b` - Amber accent color

### Syntax Highlighting Colors

**Code Syntax:**
- `--syntax-keyword: #cc7a60` - Primary color for keywords (const, export, etc.)
- `--syntax-string: #22c55e` - Green for strings
- `--syntax-number: #cc7a60` - Primary color for numbers
- `--syntax-comment: #6a9955` - Muted green for comments
- `--syntax-function: #dcdcaa` - Light yellow for function names

**Command Prefix:**
- Command prefix (`$`) uses fluorescent green: `#39ff14` - Creates terminal-like appearance

**Code Elements:**
- `--text-comment: #6a9955` - Comment text color

### macOS Window Dots

**Terminal Window Controls:**
- `--dot-red: #ff5f57` - Close button (macOS red)
- `--dot-yellow: #febc2e` - Minimize button (macOS yellow)
- `--dot-green: #28c840` - Maximize button (macOS green)

### Color Usage Guidelines

**Primary Color (#cc7a60) Usage:**
- Command keywords in navigation
- Prompt symbols (`>`)
- Active states and highlights
- Focus rings
- Hover borders
- Primary buttons when active
- Chart lines and data visualization

**Fluorescent Green (#39ff14) Usage:**
- Command prefix (`$`) - creates authentic terminal feel
- Only used for dollar signs, never for other elements

**Green (#22c55e) Usage:**
- Success indicators
- Status dots (online/ready)
- String literals in code
- Positive actions

**Blue (#3b82f6) Usage:**
- Command keywords (cd, watch, man, api)
- Code keywords (const, let, var)
- Links and interactive elements

## Typography System

### Font Families

**Primary Font Stack:**
```css
--font-mono: "JetBrains Mono", "JetBrains Mono Fallback", 'Fira Code', 'Consolas', monospace;
```
- **Primary**: JetBrains Mono (400-800 weights)
- **Fallbacks**: Fira Code, Consolas, system monospace
- Used for: All UI text, navigation, buttons, code blocks

**Sans-serif Fallback:**
```css
--font-sans: ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
```
- Used as fallback only, monospace is preferred

### Font Size Scale

**Base Unit System:**
- `--text-xs: 0.75rem` (12px) - Small labels, hints, window status
- `--text-sm: 0.875rem` (14px) - Secondary text, descriptions
- `--text-base: 1rem` (16px) - Body text, default size
- `--text-lg: 1.125rem` (18px) - Slightly emphasized text
- `--text-xl: 1.25rem` (20px) - Subheadings
- `--text-2xl: 1.5rem` (24px) - Section titles
- `--text-3xl: 1.875rem` (30px) - Large numbers, stats
- `--text-4xl: 2.25rem` (36px) - Hero numbers
- `--text-5xl: 3rem` (48px) - Large headings
- `--text-6xl: 3.75rem` (60px) - Extra large headings

**Font Weights:**
- `--font-weight-normal: 400` - Body text
- `--font-weight-medium: 500` - Medium emphasis
- `--font-weight-semibold: 600` - Semibold (keywords, labels)
- `--font-weight-bold: 700` - Bold (headings, important text)
- `--font-weight-extrabold: 800` - Extra bold (hero text)

**Line Heights:**
- `--leading-tight: 1.25` - Tight spacing for headings
- `--leading-relaxed: 1.625` - Relaxed spacing for body text

### Typography Usage

**Headings:**
- Hero titles: 3.5rem, weight 700, line-height 1.1
- Section titles: 2.5rem, weight 700
- FAQ titles: 2rem, weight 700

**Body Text:**
- Default: 1rem, weight 400, line-height 1.5
- Secondary: 0.875rem, color `--text-secondary`
- Muted: 0.75rem, color `--text-muted`

**Code/Command Text:**
- Always use monospace font
- Command prefix: fluorescent green (#39ff14)
- Keywords: primary color (#cc7a60) or blue (#3b82f6)
- Flags/arguments: default foreground color

## Spacing System

**Base Unit:** `--spacing: 0.25rem` (4px)

**Spacing Scale:**
- `--spacing-xs: 4px` (0.25rem) - Tight spacing, icon padding
- `--spacing-sm: 8px` (0.5rem) - Small gaps, button padding
- `--spacing-md: 16px` (1rem) - Standard spacing, card padding
- `--spacing-lg: 24px` (1.5rem) - Large gaps, section spacing
- `--spacing-xl: 32px` (2rem) - Extra large gaps, major sections
- `--spacing-2xl: 48px` (3rem) - Maximum spacing, page sections

**Usage Guidelines:**
- Use consistent spacing multiples (4px base)
- Card padding: `--spacing-md` to `--spacing-lg`
- Section margins: `--spacing-xl` to `--spacing-2xl`
- Button padding: `--spacing-sm` to `--spacing-md`
- Gap between related elements: `--spacing-sm` to `--spacing-md`

## Border Radius System

**Radius Scale:**
- `--radius-xs: 2px` (0.125rem) - Minimal rounding
- `--radius-sm: 4px` (0.25rem) - Small elements
- `--radius-md: 6px` (0.375rem) - Buttons, inputs
- `--radius-lg: 8px` (0.5rem) - Cards, windows (most common)
- `--radius-xl: 12px` (0.75rem) - Large cards
- `--radius-2xl: 16px` (1rem) - Extra large elements
- `--radius: 10px` (0.625rem) - Default radius

**Usage:**
- Terminal windows: `--radius-lg` (8px)
- Buttons: `--radius-lg` (8px)
- Cards: `--radius-lg` (8px)
- Inputs: `--radius-md` (6px)
- Avatar: `9999px` (fully rounded)

## Shadow System

**Shadow Scale:**
- `--shadow-sm: 0 1px 2px rgba(0,0,0,0.05)` - Subtle elevation
- `--shadow-md: 0 4px 6px rgba(0,0,0,0.07)` - Medium elevation (cards on hover)
- `--shadow-lg: 0 10px 25px rgba(0,0,0,0.1)` - Large elevation (floating buttons)

**Usage:**
- Default cards: `--shadow-sm`
- Hover states: `--shadow-md`
- Floating elements: `--shadow-lg`
- Primary-colored shadows: `rgba(204, 122, 96, 0.1)` for primary-themed elements

## Component Specifications

### Terminal Window Component

**Structure:**
```html
<div class="terminal-window">
  <div class="window-header">
    <div class="window-dots">
      <span class="dot red"></span>
      <span class="dot yellow"></span>
      <span class="dot green"></span>
    </div>
    <span class="window-title">filename.ext</span>
    <span class="window-status">ready</span>
  </div>
  <div class="window-content">
    <!-- Content -->
  </div>
</div>
```

**Styling:**
- Background: `--bg-card` (#fff)
- Border: `1px solid --border` (#8b929e)
- Border radius: `--radius-lg` (8px)
- Box shadow: `--shadow-sm`
- Header background: `--bg-code` (#fafafa)
- Header border-bottom: `1px solid --border-light` (#e5e7eb)
- Header padding: `--spacing-sm --spacing-md` (8px 16px)
- Content padding: `--spacing-lg` (24px)

**Window Dots:**
- Size: `12px × 12px`
- Gap: `6px`
- Colors: Red (#ff5f57), Yellow (#febc2e), Green (#28c840)
- Fully rounded (border-radius: 50%)

**Window Title:**
- Font size: `0.85rem`
- Color: `--text-secondary` (#666666)
- Font: Monospace

**Window Status:**
- Font size: `0.75rem`
- Color: `--text-muted` (#5b6370)
- Position: Right side of header

### Navigation Bar

**Structure:**
```html
<nav class="navbar">
  <div class="navbar-container">
    <div class="navbar-content">
      <!-- Logo, commands, actions -->
    </div>
  </div>
</nav>
```

**Styling:**
- Position: `sticky`, `top: 0`
- Background: `rgba(255, 255, 255, 0.8)` with `backdrop-filter: blur(8px)`
- Border-bottom: `1px solid --border`
- Height: `64px` (desktop), `56px` (mobile)
- Max width: `80rem` (1280px), centered

**Logo:**
- Status indicator: Green dot (8px) + "ready" text
- Path prefix: `~/` in primary color (#cc7a60)
- Path name: Bold, foreground color
- Cursor blink: 2px width, primary color, animated

**Navigation Commands:**
- Display: Flex, gap `--spacing-md`
- Button style: Monospace font, small padding (6px 12px)
- Border: `1px solid --border`
- Border radius: `--radius-lg`
- Active state: Primary border color with pulse animation
- Hover: Border color changes to primary with 50% opacity

**Command Button Structure:**
```html
<button class="nav-cmd">
  <span class="cmd-prefix">$</span>
  <span class="cmd-keyword">ai</span>
  <span class="cmd-flag">--search</span>
</button>
```

**Command Colors:**
- Prefix (`$`): Fluorescent green (#39ff14)
- Keyword: Primary color (#cc7a60) or blue (#3b82f6)
- Flag: Default foreground color

### Card Components

**Skill Card:**
- Background: `--bg-card` (#fff in light, #111 in dark)
- Border: `1px solid --border`
- Border radius: `--radius-xl` (12px)
- Height: `100%` with flex column layout
- Hover: Border changes to primary with 50% opacity, shadow increases (`0 25px 50px -12px rgba(204, 122, 96, 0.1)`), `translateY(-4px)`
- Active: `translateY(0) scale(0.99)`
- Transition: `all 0.3s ease`
- **Line Numbers**: Absolute positioned on left, `2rem` width, subtle background
- **Avatar**: 24px × 24px, bordered, scales on hover
- **Star Icon**: 10px × 10px, warning color
- **Like Button**: SVG heart icon, changes color on hover

**Category Card:**
- Same base styling as skill card
- **Color Themes**: Cyan, Blue, Purple, Amber variants
- **Folder Icon**: SVG icon, color varies by theme, scales on hover
- **Category Dot**: Small indicator dot, changes on hover
- **Arrow Icon**: Appears on hover, positioned bottom-right
- **JSON Display**: Key-value pairs with theme-colored hover effects
- **Command Line**: Footer with command-style text

**Mention Card:**
- Same base styling
- Blockquote styling with quotation marks
- Source attribution with border-top separator

### Button Components

**Primary Button (Active):**
- Background: `--primary` (#cc7a60)
- Color: `--primary-foreground` (#fff)
- Border: `1px solid --primary`
- Border radius: `--radius-lg`
- Padding: `6px 12px` (small) or `--spacing-md --spacing-lg` (medium)
- Font: Monospace, `--text-xs` or `--text-sm`

**Secondary Button:**
- Background: `--bg-card`
- Border: `1px solid --border`
- Color: `--foreground`
- Hover: Border color changes to primary with 50% opacity
- Active: `transform: scale(0.95)`

**Icon Button:**
- Square or rounded
- Padding: `6px 12px`
- Icon size: `14px` or `16px`
- Same hover/active states as secondary button

### Input Components

**Search Input:**
- Background: Transparent
- Border: None
- Font: Monospace
- Placeholder: `--text-muted` color
- Focus: No visible border (minimal design)

**Text Input:**
- Background: `--bg-card`
- Border: `1px solid --border`
- Border radius: `--radius-sm` or `--radius-md`
- Padding: `--spacing-sm`
- Font: Monospace

### Code Display Components

**Code Block:**
- Background: `rgba(255, 255, 255, 0.5)` with backdrop blur
- Border: `1px solid --border`
- Border radius: `--radius-lg`
- Padding: `--spacing-md`
- Font: Monospace
- Line height: `--leading-relaxed`

**Code Line:**
- Display: Flex, align baseline
- Gap: `--spacing-sm`
- Syntax colors applied to different elements

**Description Block (Comment Style):**
- Border-left: `4px solid rgba(204, 122, 96, 0.5)`
- Background: `rgba(204, 122, 96, 0.05)`
- Padding-left: `--spacing-md`
- Border-radius: Right side only (`--radius-lg`)
- Font: Monospace

### Grid Layouts

**Skills Grid:**
- Display: Grid
- Columns: `repeat(3, 1fr)` (desktop), `repeat(2, 1fr)` (tablet), `1fr` (mobile)
- Gap: `--spacing-lg` (24px)

**Categories Grid:**
- Display: Grid
- Columns: `repeat(4, 1fr)` (desktop), `repeat(2, 1fr)` (tablet), `1fr` (mobile)
- Gap: `--spacing-lg`

**Mentions Grid:**
- Display: Grid
- Columns: `1fr 1fr` (desktop), `1fr` (mobile)
- Gap: `--spacing-lg`

## Animation System

### Transitions

**Default Transition:**
- Duration: `0.15s` or `0.2s`
- Timing: `cubic-bezier(.4,0,.2,1)` (ease-in-out)
- Properties: `all` or specific properties

**Common Transitions:**
- Hover states: `all 0.2s ease`
- Active states: `transform 0.2s ease`
- Color changes: `color 0.2s ease` or `background-color 0.2s ease`

### Keyframe Animations

**Blink Animation (Cursor):**
```css
@keyframes blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}
```
- Duration: `1s`
- Iteration: `infinite`
- Used for: Cursor blink effect

**Pulse Border Animation:**
```css
@keyframes pulse-border {
  0%, 100% { border-color: rgba(204, 122, 96, 0.5); }
  50% { border-color: var(--ring); }
}
```
- Duration: `2s`
- Timing: `ease-in-out`
- Iteration: `infinite`
- Used for: Active navigation items

**Fade In Up Animation:**
```css
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```
- Duration: `0.5s`
- Timing: `ease`
- Used for: Card entrance animations
- Staggered delays: 0.1s increments for grid items

### Interactive States

**Hover States:**
- Buttons: Border color changes, background lightens
- Cards: Border changes to primary, shadow increases, slight lift
- Links: Color changes to primary
- Scale: No scaling on hover (maintains stability)

**Active States:**
- Buttons: `transform: scale(0.95)` - subtle press effect
- Duration: `0.2s`

**Focus States:**
- Outline: `2px solid --ring` with `2px` offset
- Used for: Accessibility, keyboard navigation

## Background Patterns

### Grid Pattern (Page Background)

```css
background-image: 
  linear-gradient(rgba(0, 0, 0, 0.02) 1px, transparent 1px),
  linear-gradient(90deg, rgba(0, 0, 0, 0.02) 1px, transparent 1px);
background-size: 20px 20px;
```

- Very subtle grid (2% opacity black)
- 20px × 20px grid cells
- Creates texture without distraction
- Applied to `body` background

### Gradient Backgrounds

**Avatar Gradient:**
```css
background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
```
- Warm peach gradient
- 135-degree angle
- Used for: User avatars

**Chart Gradient:**
```css
linearGradient: #cc7a60 with opacity stops (0%: 0.6, 100%: 0)
```
- Primary color gradient
- Used for: Area charts, data visualization

## Responsive Design

### Breakpoints

**Mobile:** `< 640px`
- Single column layouts
- Reduced font sizes
- Simplified navigation
- Stacked grids

**Tablet:** `640px - 1024px`
- Two column layouts
- Medium font sizes
- Collapsed navigation menu

**Desktop:** `1024px - 1200px`
- Three column layouts
- Full navigation visible
- Standard spacing

**Large Desktop:** `> 1200px`
- Four column layouts (where applicable)
- Maximum content width: `1400px`
- Generous spacing

### Responsive Adjustments

**Navigation:**
- Desktop (>1024px): Full command menu visible
- Tablet/Mobile: Hamburger menu, simplified layout
- Status indicator: Hidden on mobile, visible on tablet+

**Hero Section:**
- Desktop: Two column grid (text + chart)
- Mobile: Single column, stacked

**Grids:**
- Skills: 3 → 2 → 1 columns
- Categories: 4 → 2 → 1 columns
- Mentions: 2 → 1 columns

**Typography:**
- Hero title: 3.5rem → 2.5rem (mobile)
- Section titles: 2.5rem → 2rem (mobile)
- Body text: Maintains readability

## Implementation Guidelines

### CSS Variable Usage

**Always use CSS variables** for:
- Colors (never hardcode hex values)
- Spacing (use spacing scale)
- Typography (use text size scale)
- Border radius (use radius scale)
- Shadows (use shadow scale)

**Example:**
```css
.button {
  background: var(--bg-card);
  color: var(--foreground);
  padding: var(--spacing-sm) var(--spacing-md);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}
```

### Component Structure

**Terminal Window Pattern:**
1. Container with border and radius
2. Header with dots, title, status
3. Content area with padding
4. Consistent spacing throughout

**Command-Line Pattern:**
1. Prefix (`$`) in fluorescent green
2. Keyword in primary or blue
3. Flags/arguments in default color
4. Monospace font throughout

### Color Application Rules

**Primary Color (#cc7a60):**
- Use for: Active states, highlights, keywords, prompts
- Avoid: Large background areas (too intense)
- Opacity variants: Use `rgba(204, 122, 96, 0.5)` for borders, `rgba(204, 122, 96, 0.05)` for backgrounds

**Fluorescent Green (#39ff14):**
- Use ONLY for: Command prefix (`$`)
- Never use for: Other text, backgrounds, or accents

**Green (#22c55e):**
- Use for: Success states, positive indicators, string literals
- Avoid: Primary actions (use primary color instead)

### Typography Rules

**Always use monospace font** for:
- Navigation elements
- Buttons
- Code blocks
- Command-line interfaces
- Window titles
- Status text

**Font weight guidelines:**
- Body text: 400 (normal)
- Labels/keywords: 600 (semibold)
- Headings: 700 (bold)
- Hero text: 700-800 (bold-extrabold)

### Spacing Consistency

**Use spacing scale:**
- Never use arbitrary values (e.g., `13px`, `27px`)
- Stick to: 4px, 8px, 16px, 24px, 32px, 48px
- For gaps between related items: `--spacing-sm` to `--spacing-md`
- For section separation: `--spacing-xl` to `--spacing-2xl`

### Animation Best Practices

**Keep animations subtle:**
- Duration: 0.15s - 0.3s maximum
- Easing: Use provided cubic-bezier curves
- Avoid: Bouncy animations, long durations
- Prefer: Fade, translate, scale (small amounts)

**Performance:**
- Use `transform` and `opacity` for animations (GPU accelerated)
- Avoid animating `width`, `height`, `margin`, `padding`

## Common Patterns

### Terminal Window Card

```html
<div class="terminal-window">
  <div class="window-header">
    <div class="window-dots">
      <span class="dot red"></span>
      <span class="dot yellow"></span>
      <span class="dot green"></span>
    </div>
    <span class="window-title">filename.ext</span>
    <span class="window-status">ready</span>
  </div>
  <div class="window-content">
    <!-- Content here -->
  </div>
</div>
```

### Command Button

```html
<button class="nav-cmd">
  <span class="cmd-prefix">$</span>
  <span class="cmd-keyword">command</span>
  <span class="cmd-flag">--flag</span>
</button>
```

### Code Block Display

```html
<div class="stats-code-block">
  <div class="code-line">
    <span class="keyword">const</span>
    <span class="variable-name">variable</span>
    <span class="operator">=</span>
    <span class="number">123</span>
    <span class="operator">;</span>
  </div>
  <div class="code-comment">
    <span class="comment-symbol">// </span>Comment text
  </div>
</div>
```

### Description Block (Comment Style)

```html
<div class="description-block">
  <div class="comment-start">/**</div>
  <div class="comment-text">
    <span class="comment-asterisk"> * </span>Description text
  </div>
  <div class="comment-end"> */</div>
</div>
```

## Accessibility Considerations

**Color Contrast:**
- Primary text (#111827) on white: WCAG AAA compliant
- Secondary text (#666666) on white: WCAG AA compliant
- Primary color (#cc7a60) on white: WCAG AA compliant for large text

**Focus States:**
- All interactive elements have visible focus indicators
- Focus ring: 2px solid primary color with 2px offset

**Keyboard Navigation:**
- All interactive elements are keyboard accessible
- Tab order follows visual hierarchy
- Enter/Space activate buttons

**Screen Readers:**
- Semantic HTML structure
- ARIA labels where needed
- Status indicators use appropriate roles

## Dark Mode Implementation

The design system includes a complete dark mode implementation using `[data-theme="dark"]` attribute selector. Dark mode is fully integrated with smooth transitions and maintains all design principles.

### Dark Mode Color System

**Primary Colors (Dark Mode):**
- `--primary: #d99178` - Lighter terracotta for better contrast on dark backgrounds
- `--primary-foreground: #0a0a0a` - Dark text on primary backgrounds
- `--primary-dark: #c57f66` - Darker shade for hover states
- `--primary-light: #e5a890` - Lighter shade for subtle accents
- `--ring: #d99178` - Focus ring color (lighter primary)

**Backgrounds (Dark Mode):**
- `--background: #0a0a0a` - Deep black for main backgrounds
- `--bg-main: #0a0a0a` - Dark background with subtle white grid pattern
- `--bg-card: #111` - Slightly lighter black for card components
- `--bg-code: #18181b` - Dark gray for code blocks and window headers
- `--secondary: #1a1a1a` - Dark gray for secondary backgrounds
- `--muted: #262626` - Muted dark gray for subtle backgrounds

**Text Colors (Dark Mode):**
- `--foreground: #ededed` - Light gray for primary text
- `--text-primary: #ededed` - Primary text color
- `--text-secondary: #a3a3a3` - Medium gray for secondary text
- `--text-muted: #a3a3a3` - Muted gray for less important text
- `--muted-foreground: #a3a3a3` - Foreground on muted backgrounds

**Borders (Dark Mode):**
- `--border: #606068` - Lighter gray for visibility on dark backgrounds
- `--border-light: #27272a` - Subtle dark gray for dividers

**Syntax Highlighting (Dark Mode):**
- `--syntax-keyword: #d99178` - Lighter primary for keywords
- `--syntax-string: #22c55e` - Green (same as light mode)
- `--syntax-number: #d99178` - Lighter primary for numbers
- `--syntax-comment: #6a9955` - Muted green (same as light mode)
- Blue keywords: `#60a5fa` (blue-400) - Brighter blue for better contrast
- Purple keywords: `#c084fc` (purple-400) - Brighter purple for better contrast

**Shadows (Dark Mode):**
- `--shadow-sm: 0 1px 2px rgba(0,0,0,0.3)` - Stronger shadows for depth
- `--shadow-md: 0 4px 6px rgba(0,0,0,0.4)` - Medium shadows
- `--shadow-lg: 0 10px 25px rgba(0,0,0,0.5)` - Large shadows

### Dark Mode Background Pattern

Dark mode uses a subtle white grid pattern instead of black:

```css
[data-theme="dark"] body {
  background-image: 
    linear-gradient(rgba(255, 255, 255, 0.02) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
}
```

### Theme Toggle Implementation

**HTML Structure:**
```html
<button class="theme-toggle-btn theme-toggle" title="切换主题" aria-label="切换主题">
  <svg class="icon-sun theme-icon"><!-- Sun icon --></svg>
  <svg class="icon-moon theme-icon" style="display: none;"><!-- Moon icon --></svg>
</button>
```

**JavaScript Implementation:**
- Uses `localStorage` to persist theme preference
- Detects system preference on first load
- Smoothly transitions between themes
- Updates icon visibility (sun/moon)
- Listens to system theme changes (when no manual preference set)

**Key Features:**
- Automatic system preference detection
- Manual override with localStorage persistence
- Smooth CSS transitions (0.2s ease-in-out)
- Icon state management (sun for light, moon for dark)

### Dark Mode Component Adaptations

**Navigation Bar:**
- Background: `rgba(10, 10, 10, 0.8)` with backdrop blur
- Status indicator: Darker background with adjusted border

**Terminal Windows:**
- Card background: `#111` (slightly lighter than main background)
- Window headers: `rgba(38, 38, 38, 0.3)` for subtle contrast
- All borders use darker mode colors

**Skill Cards:**
- Line numbers background: `rgba(38, 38, 38, 0.2)`
- Footer background: `rgba(38, 38, 38, 0.2)`
- Hover effects maintain same behavior with adjusted colors

**Category Cards:**
- Each category has theme-specific hover colors:
  - Cyan: `#22d3ee` (dark) vs `#06b6d4` (light)
  - Blue: `#60a5fa` (dark) vs `#3b82f6` (light)
  - Purple: `#c084fc` (dark) vs `#a855f7` (light)
  - Amber: `#fbbf24` (dark) vs `#f59e0b` (light)

**Charts:**
- Grid lines: `#27272a` with 0.5 opacity
- Chart container: `rgba(17, 17, 17, 0.3)`
- All text colors adapt to dark mode

**FAB Button:**
- Light mode: Dark background `#1a1a1a` with white icon
- Dark mode: White background with dark icon (inverted)

### Dark Mode Best Practices

**Color Contrast:**
- All text maintains WCAG AA compliance in dark mode
- Primary color is lightened for better visibility
- Borders are lighter for clear definition

**Transitions:**
- All color changes use `transition: color 0.2s ease-in-out`
- Background changes use `transition: background-color 0.2s ease-in-out`
- Smooth theme switching without jarring changes

**Implementation Pattern:**
```css
/* Light mode (default) */
.component {
  background: var(--bg-card);
  color: var(--foreground);
}

/* Dark mode */
[data-theme="dark"] .component {
  background: var(--bg-card); /* Automatically uses dark value */
  color: var(--foreground); /* Automatically uses dark value */
}
```

**Maintains:**
- Same spacing system
- Same typography scale
- Same component structure
- Same animation timing
- Enhanced shadows for depth perception

## Performance Optimization

**CSS Variables:**
- All colors/spacing use CSS variables for easy theming
- Variables defined in `:root` for global access

**Animations:**
- Use `transform` and `opacity` (GPU accelerated)
- Avoid layout-triggering properties
- Keep durations short (0.15s - 0.3s)

**Font Loading:**
- Preconnect to Google Fonts
- Use `font-display: swap` for better performance
- Provide fallback fonts in stack

## Browser Support

**Modern Browsers:**
- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support (with `-webkit-` prefixes for backdrop-filter)

**Features Used:**
- CSS Grid: Full support in modern browsers
- CSS Variables: Full support
- Backdrop Filter: Requires `-webkit-` prefix for Safari
- Flexbox: Full support

## Design Tokens Summary

**Quick Reference:**

```css
/* Colors - Light Mode */
Primary: #cc7a60
Fluorescent Green: #39ff14 (command prefix only)
Success: #22c55e
Blue: #3b82f6
Foreground: #111827
Border: #8b929e

/* Colors - Dark Mode */
Primary: #d99178
Foreground: #ededed
Background: #0a0a0a
Card: #111
Border: #606068
Blue: #60a5fa (brighter for contrast)

/* Spacing */
xs: 4px, sm: 8px, md: 16px, lg: 24px, xl: 32px, 2xl: 48px

/* Typography */
Font: JetBrains Mono
Sizes: 0.75rem - 3.75rem scale
Weights: 400, 500, 600, 700, 800

/* Radius */
xs: 2px, sm: 4px, md: 6px, lg: 8px, xl: 12px, 2xl: 16px

/* Shadows - Light Mode */
sm: 0 1px 2px rgba(0,0,0,0.05)
md: 0 4px 6px rgba(0,0,0,0.07)
lg: 0 10px 25px rgba(0,0,0,0.1)

/* Shadows - Dark Mode */
sm: 0 1px 2px rgba(0,0,0,0.3)
md: 0 4px 6px rgba(0,0,0,0.4)
lg: 0 10px 25px rgba(0,0,0,0.5)
```

## Theme Toggle JavaScript Implementation

**Complete Implementation:**
```javascript
(function() {
  const themeToggles = document.querySelectorAll('.theme-toggle');
  const html = document.documentElement;
  
  // Get initial theme from localStorage or system preference
  function getInitialTheme() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) {
      return savedTheme;
    }
    // Check system preference
    if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark';
    }
    return 'light';
  }
  
  // Set theme and update icons
  function setTheme(theme) {
    if (theme === 'dark') {
      html.setAttribute('data-theme', 'dark');
      document.querySelectorAll('.icon-sun').forEach(icon => {
        icon.style.display = 'none';
      });
      document.querySelectorAll('.icon-moon').forEach(icon => {
        icon.style.display = 'block';
      });
    } else {
      html.removeAttribute('data-theme');
      document.querySelectorAll('.icon-sun').forEach(icon => {
        icon.style.display = 'block';
      });
      document.querySelectorAll('.icon-moon').forEach(icon => {
        icon.style.display = 'none';
      });
    }
    localStorage.setItem('theme', theme);
  }
  
  // Toggle theme
  function toggleTheme() {
    const currentTheme = html.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    setTheme(newTheme);
  }
  
  // Initialize
  const initialTheme = getInitialTheme();
  setTheme(initialTheme);
  
  // Add event listeners
  themeToggles.forEach(button => {
    button.addEventListener('click', toggleTheme);
  });
  
  // Listen to system theme changes (only if no manual preference)
  if (window.matchMedia) {
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
    mediaQuery.addEventListener('change', (e) => {
      if (!localStorage.getItem('theme')) {
        setTheme(e.matches ? 'dark' : 'light');
      }
    });
  }
})();
```

**Key Features:**
- Persists theme preference in localStorage
- Detects system preference on first load
- Smoothly transitions between themes
- Updates icon visibility automatically
- Listens to system theme changes (when no manual override)

## Usage Examples

When implementing this design system:

1. **Start with CSS variables** - Import or define all color/spacing variables (including dark mode)
2. **Use terminal window pattern** - Wrap content in terminal-window component
3. **Apply monospace font** - Use JetBrains Mono for all UI text
4. **Follow spacing scale** - Use defined spacing values consistently
5. **Use semantic colors** - Apply colors based on meaning, not appearance
6. **Implement theme toggle** - Add theme toggle button and JavaScript
7. **Maintain consistency** - Reuse component patterns throughout
8. **Test responsiveness** - Ensure layouts work at all breakpoints
9. **Test both themes** - Verify light and dark modes work correctly
10. **Optimize animations** - Keep transitions smooth and performant

This design system creates a cohesive, developer-friendly interface that feels both modern and familiar to users comfortable with terminal interfaces. The complete dark mode implementation ensures the interface works beautifully in any lighting condition.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chyinan",
  "slug": "terminal-ui-website-design",
  "displayName": "Terminal UI Website Design",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770007965584,
    "commit": "https://github.com/clawdbot/skills/commit/455466f9964c2a327ae370c0454b66c790b53b83"
  },
  "history": []
}
```

### references/complete-css-variables.css

```css
/* ===================================
   Terminal UI Design System
   Complete CSS Variables Reference
   =================================== */

:root {
  /* ===================================
     字体系统
     =================================== */
  --font-sans: ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
  --font-mono: "JetBrains Mono", "JetBrains Mono Fallback", 'Fira Code', 'Consolas', monospace;
  --default-font-family: var(--font-sans);
  --default-mono-font-family: var(--font-mono);
  
  /* ===================================
     基础间距系统 (基于 4px)
     =================================== */
  --spacing: 0.25rem; /* 4px - 基础单位 */
  --spacing-xs: calc(var(--spacing) * 1);   /* 4px */
  --spacing-sm: calc(var(--spacing) * 2);   /* 8px */
  --spacing-md: calc(var(--spacing) * 4);   /* 16px */
  --spacing-lg: calc(var(--spacing) * 6);   /* 24px */
  --spacing-xl: calc(var(--spacing) * 8);   /* 32px */
  --spacing-2xl: calc(var(--spacing) * 12); /* 48px */
  
  /* ===================================
     字体大小系统
     =================================== */
  --text-xs: 0.75rem;      /* 12px */
  --text-sm: 0.875rem;     /* 14px */
  --text-base: 1rem;       /* 16px */
  --text-lg: 1.125rem;     /* 18px */
  --text-xl: 1.25rem;       /* 20px */
  --text-2xl: 1.5rem;      /* 24px */
  --text-3xl: 1.875rem;    /* 30px */
  --text-4xl: 2.25rem;     /* 36px */
  --text-5xl: 3rem;        /* 48px */
  --text-6xl: 3.75rem;     /* 60px */
  
  /* ===================================
     字重系统
     =================================== */
  --font-weight-normal: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;
  --font-weight-extrabold: 800;
  
  /* ===================================
     行高系统
     =================================== */
  --leading-tight: 1.25;
  --leading-relaxed: 1.625;
  
  /* ===================================
     圆角系统
     =================================== */
  --radius-xs: 0.125rem;  /* 2px */
  --radius-sm: 0.25rem;   /* 4px */
  --radius-md: 0.375rem;  /* 6px */
  --radius-lg: 0.5rem;    /* 8px - 最常用 */
  --radius-xl: 0.75rem;   /* 12px */
  --radius-2xl: 1rem;     /* 16px */
  --radius: 0.625rem;     /* 10px - 默认 */
  
  /* ===================================
     主色调 - 暖色系
     =================================== */
  --color-black: #000;
  --color-white: #fff;
  
  /* 主品牌色 - 暖陶土色 */
  --primary: #cc7a60;
  --primary-foreground: #fff;
  --primary-dark: #b56850;
  --primary-light: #d8907a;
  --ring: #cc7a60; /* 焦点环颜色，与主色相同 */
  
  /* 暖红色 - 用于代码块边框 */
  --warm-red: #c85a3f;
  
  /* ===================================
     语义颜色系统
     =================================== */
  /* 背景色 */
  --background: #fff;
  --bg-main: #f8f8f8;
  --bg-card: var(--background);
  --bg-code: #fafafa;
  --secondary: #f9fafb;
  --muted: #f3f4f6;
  
  /* 前景色/文字色 */
  --foreground: #111827;
  --card-foreground: #111827;
  --secondary-foreground: #111827;
  --muted-foreground: #5b6370;
  --text-primary: var(--foreground);
  --text-secondary: #666666;
  --text-muted: var(--muted-foreground);
  --text-comment: #6a9955;
  
  /* 边框色 */
  --border: #8b929e;
  --border-light: #e5e7eb;
  --input: #8b929e;
  
  /* 状态色 */
  --success: #22c55e;
  --warning: #f59e0b;
  --danger: #ef4444;
  --accent: #f59e0b;
  --accent-foreground: #451a03;
  --destructive: #ef4444;
  --destructive-foreground: #fff;
  
  /* ===================================
     语法高亮颜色
     =================================== */
  --syntax-keyword: var(--primary);      /* #cc7a60 - 关键字 */
  --syntax-string: #22c55e;               /* 绿色 - 字符串 */
  --syntax-number: var(--primary);       /* #cc7a60 - 数字 */
  --syntax-comment: #6a9955;             /* 灰绿色 - 注释 */
  --syntax-function: #dcdcaa;            /* 浅黄色 - 函数名 */
  
  /* ===================================
     特殊颜色
     =================================== */
  /* 命令前缀 - 荧光绿色 (仅用于 $ 符号) */
  --cmd-prefix-color: #39ff14;
  
  /* 代码关键字 - 蓝色 */
  --code-keyword-blue: #3b82f6;
  
  /* ===================================
     macOS 窗口按钮颜色
     =================================== */
  --dot-red: #ff5f57;      /* 关闭按钮 */
  --dot-yellow: #febc2e;    /* 最小化按钮 */
  --dot-green: #28c840;    /* 最大化按钮 */
  
  /* ===================================
     阴影系统
     =================================== */
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
  --shadow-md: 0 4px 6px rgba(0,0,0,0.07);
  --shadow-lg: 0 10px 25px rgba(0,0,0,0.1);
  
  /* 主色阴影 (用于主色元素) */
  --shadow-primary: 0 20px 25px -5px rgba(204, 122, 96, 0.1), 0 10px 10px -5px rgba(204, 122, 96, 0.04);
  
  /* ===================================
     动画系统
     =================================== */
  --ease-out: cubic-bezier(0,0,.2,1);
  --ease-in-out: cubic-bezier(.4,0,.2,1);
  --default-transition-duration: 0.15s;
  --default-transition-timing-function: cubic-bezier(.4,0,.2,1);
  --animate-pulse: pulse 2s cubic-bezier(.4,0,.6,1) infinite;
}

/* ===================================
   暗色模式变量
   =================================== */
[data-theme="dark"] {
  /* 主色调 */
  --primary: #d99178;
  --primary-foreground: #0a0a0a;
  --primary-dark: #c57f66;
  --primary-light: #e5a890;
  --ring: #d99178;
  
  /* 暖红色 */
  --warm-red: #d99178;
  
  /* 语义颜色 */
  --background: #0a0a0a;
  --foreground: #ededed;
  --card: #111;
  --card-foreground: #ededed;
  --popover: #111;
  --popover-foreground: #ededed;
  --secondary: #1a1a1a;
  --secondary-foreground: #ededed;
  --muted: #262626;
  --muted-foreground: #a3a3a3;
  --accent: #f59e0b;
  --accent-foreground: #0a0a0a;
  --destructive: #ef4444;
  --destructive-foreground: #ededed;
  --border: #606068;
  --input: #606068;
  
  /* 状态色 */
  --success: #22c55e;
  --warning: #f59e0b;
  --danger: #ef4444;
  
  /* 背景色 */
  --bg-main: #0a0a0a;
  --bg-card: #111;
  --bg-code: #18181b;
  --border-light: #27272a;
  
  /* 文字色 */
  --text-primary: #ededed;
  --text-secondary: #a3a3a3;
  --text-muted: #a3a3a3;
  --text-comment: #6a9955;
  
  /* 语法高亮 */
  --syntax-keyword: #d99178;
  --syntax-string: #22c55e;
  --syntax-number: #d99178;
  --syntax-comment: #6a9955;
  --syntax-function: #dcdcaa;
  
  /* 阴影 */
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.3);
  --shadow-md: 0 4px 6px rgba(0,0,0,0.4);
  --shadow-lg: 0 10px 25px rgba(0,0,0,0.5);
  
  /* 颜色系统 */
  --color-background: #0a0a0a;
  --color-foreground: #ededed;
  --color-primary: #d99178;
  --color-primary-foreground: #0a0a0a;
  --color-primary-dark: #c57f66;
  --color-border: #606068;
  --color-muted: #262626;
  --color-muted-foreground: #a3a3a3;
}

/* ===================================
   响应式断点 (用于媒体查询)
   =================================== */
/* 
移动端: < 640px
平板: 640px - 1024px
桌面: 1024px - 1200px
大屏: > 1200px
*/

/* ===================================
   使用示例
   =================================== */

/* 终端窗口组件 */
.terminal-window {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
}

/* 按钮组件 */
.button {
  background: var(--bg-card);
  color: var(--foreground);
  padding: var(--spacing-sm) var(--spacing-md);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  font-family: var(--default-mono-font-family);
  font-size: var(--text-sm);
  transition: all var(--default-transition-duration) var(--default-transition-timing-function);
}

.button:hover {
  border-color: rgba(204, 122, 96, 0.5);
  background: rgba(249, 250, 251, 0.5);
}

.button:active {
  transform: scale(0.95);
}

/* 主色按钮 */
.button-primary {
  background: var(--primary);
  color: var(--primary-foreground);
  border-color: var(--primary);
}

/* 代码块 */
.code-block {
  background: rgba(255, 255, 255, 0.5);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: var(--spacing-md);
  font-family: var(--default-mono-font-family);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
}

/* 命令前缀样式 */
.cmd-prefix {
  color: var(--cmd-prefix-color); /* 荧光绿色 #39ff14 */
}

/* 代码关键字 */
.code-keyword {
  color: var(--code-keyword-blue); /* 蓝色 #3b82f6 */
}

/* 主色关键字 */
.code-keyword-primary {
  color: var(--primary); /* 暖陶土色 #cc7a60 */
}

/* 字符串 */
.code-string {
  color: var(--syntax-string); /* 绿色 #22c55e */
}

/* 注释 */
.code-comment {
  color: var(--syntax-comment); /* 灰绿色 #6a9955 */
}
```

### references/component-templates.html

```html
<!-- ===================================
     Terminal UI Design System
     Component Templates
     =================================== -->

<!-- ===================================
     终端窗口组件
     =================================== -->
<div class="terminal-window">
  <div class="window-header">
    <div class="window-dots">
      <span class="dot red"></span>
      <span class="dot yellow"></span>
      <span class="dot green"></span>
    </div>
    <span class="window-title">filename.ext</span>
    <span class="window-status">ready</span>
  </div>
  <div class="window-content">
    <!-- 内容区域 -->
    <p>窗口内容</p>
  </div>
</div>

<!-- ===================================
     导航命令按钮
     =================================== -->
<button class="nav-cmd">
  <span class="cmd-prefix">$</span>
  <span class="cmd-keyword">command</span>
  <span class="cmd-flag">--flag</span>
</button>

<!-- 蓝色关键字版本 -->
<a href="/path" class="nav-cmd">
  <span class="cmd-prefix">$</span>
  <span class="cmd-keyword blue">cd</span>
  <span class="cmd-flag">/path</span>
</a>

<!-- 激活状态 -->
<button class="nav-cmd nav-cmd-active">
  <span class="cmd-prefix">$</span>
  <span class="cmd-keyword">ai</span>
  <span class="cmd-flag">--search</span>
</button>

<!-- ===================================
     代码块显示
     =================================== -->
<div class="stats-code-block">
  <div class="code-line">
    <span class="keyword">const</span>
    <span class="variable-name">variable</span>
    <span class="operator">=</span>
    <span class="number">123</span>
    <span class="operator">;</span>
  </div>
  <div class="code-comment">
    <span class="comment-symbol">// </span>这是注释文本
  </div>
</div>

<!-- ===================================
     描述块 (注释风格)
     =================================== -->
<div class="description-block">
  <div class="comment-start">/**</div>
  <div class="comment-text">
    <span class="comment-asterisk"> * </span>这是多行注释的描述文本
  </div>
  <div class="comment-end"> */</div>
</div>

<!-- ===================================
     技能卡片
     =================================== -->
<div class="skill-card">
  <div class="window-header">
    <div class="window-dots">
      <span class="dot red"></span>
      <span class="dot yellow"></span>
      <span class="dot green"></span>
    </div>
    <span class="window-title">skill-name.md</span>
    <span class="skill-stars">★ 242.7k</span>
  </div>
  <div class="skill-content">
    <div class="skill-line">
      <span class="line-num">1</span>
      <span class="keyword">export</span>
      <span class="skill-name">skill-name</span>
    </div>
    <div class="skill-line">
      <span class="line-num">2</span>
      <span class="meta-icon">∞</span>
      from "<span class="string">source/repo</span>"
    </div>
    <div class="skill-line">
      <span class="line-num">3</span>
      <span class="skill-desc">技能描述文本，可以很长...</span>
    </div>
  </div>
  <div class="skill-footer">
    <span class="skill-date">2026-01-31</span>
    <button class="like-btn">♡</button>
  </div>
</div>

<!-- ===================================
     分类卡片
     =================================== -->
<div class="category-card">
  <div class="category-header">
    <span class="folder-icon">📁</span>
    <span class="category-name">category-name/</span>
    <span class="module-badge">● module</span>
  </div>
  <div class="category-content">
    <div class="json-line">"<span class="json-key">name</span>" : "<span class="json-value">Category Name</span>"</div>
    <div class="json-line">"<span class="json-key">exports</span>" : <span class="number">12345</span> <span class="code-comment">// items</span></div>
  </div>
  <div class="category-footer">
    <span class="cmd-prefix">$</span> cd category-name && ls
  </div>
</div>

<!-- ===================================
     引用卡片
     =================================== -->
<div class="mention-card">
  <blockquote>
    "这是引用文本，包含 <span class="highlight">高亮关键词</span> 的内容。"
  </blockquote>
  <div class="mention-source">
    <strong>来源名称</strong>
    <span>来源描述</span>
    <span class="external-link">↗</span>
  </div>
</div>

<!-- ===================================
     搜索框
     =================================== -->
<div class="terminal-window search-window">
  <div class="window-header">
    <div class="window-dots">
      <span class="dot red"></span>
      <span class="dot yellow"></span>
      <span class="dot green"></span>
    </div>
    <span class="window-title">search --ai</span>
    <span class="search-hint">按 <kbd>⌘</kbd> 进行 AI 搜索</span>
  </div>
  <div class="window-content search-content">
    <span class="cmd-prefix">$</span>
    <span class="cmd-keyword">find</span>
    <input type="text" class="search-input" placeholder="搜索内容...">
    <button class="execute-btn">⌕ execute</button>
  </div>
</div>

<!-- ===================================
     分页器
     =================================== -->
<div class="pagination">
  <button class="page-btn" disabled>&lt;</button>
  <button class="page-btn active">1</button>
  <button class="page-btn">2</button>
  <span class="page-ellipsis">...</span>
  <button class="page-btn">100</button>
  <button class="page-btn">&gt;</button>
  <div class="page-goto">
    <span class="cmd-prefix">$</span> goto <input type="text" class="goto-input" placeholder="page">
    <button class="go-btn">⌘ Go</button>
  </div>
  <div class="page-size">
    |
    <span class="cmd-prefix">$</span> show <span class="number">12</span> per page
  </div>
</div>

<!-- ===================================
     FAQ 项目
     =================================== -->
<button class="faq-item" aria-expanded="false">
  <div class="faq-question-left">
    <span class="faq-num">01</span>
    <h3 class="faq-question-text">
      <span class="q-label">Q:</span> 问题文本？
    </h3>
  </div>
  <div class="faq-question-right">
    <span class="faq-plus">[+]</span>
    <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="faq-chevron">
      <path d="m6 9 6 6 6-6"></path>
    </svg>
  </div>
</button>

<!-- ===================================
     Hero 区域
     =================================== -->
<section class="hero-section">
  <div class="hero-left">
    <div class="terminal-window">
      <div class="window-header">
        <div class="window-dots">
          <span class="dot red"></span>
          <span class="dot yellow"></span>
          <span class="dot green"></span>
        </div>
        <span class="window-title">main.ts</span>
      </div>
      <div class="window-content">
        <div class="code-comment">// main.ts</div>
        <h1 class="hero-title">
          <span class="prompt">&gt;</span> 主标题
          <br>副标题<span class="cursor-blink"></span>
        </h1>
        <p class="hero-subtitle">
          <span class="prompt">&gt;</span> 副标题描述
        </p>
      </div>
    </div>
    
    <div class="stats-code-block">
      <div class="code-line">
        <span class="keyword">const</span>
        <span class="variable-name">stats</span>
        <span class="operator">=</span>
        <span class="number">125420</span>
        <span class="operator">;</span>
      </div>
      <div class="code-comment">
        <span class="comment-symbol">// </span>统计说明
      </div>
    </div>
    
    <div class="description-block">
      <div class="comment-start">/**</div>
      <div class="comment-text">
        <span class="comment-asterisk"> * </span>详细描述文本
      </div>
      <div class="comment-end"> */</div>
    </div>
  </div>
  
  <div class="hero-right">
    <!-- 图表或其他内容 -->
  </div>
</section>

<!-- ===================================
     状态指示器
     =================================== -->
<div class="status-indicator">
  <div class="status-dot"></div>
  <span class="status-text">ready</span>
</div>

<!-- 在线状态 -->
<div class="footer-status">
  <span class="status-dot online"></span>
  online
  <span class="version">v0.1.0</span>
  Project Name
</div>

<!-- ===================================
     浮动按钮
     =================================== -->
<button class="fab-button">
  <span class="fab-icon">⚡</span>
  快速操作
</button>

<!-- 返回顶部 -->
<button class="back-to-top">
  <span class="cmd-prefix">$</span> cd <span class="highlight">↑</span> top
</button>

<!-- ===================================
     图标按钮
     =================================== -->
<button class="nav-icon-btn" title="操作提示">
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <!-- SVG 路径 -->
  </svg>
</button>

<!-- ===================================
     排序按钮
     =================================== -->
<div class="sort-options">
  --sort
  <button class="sort-btn active">☆stars</button>
  <button class="sort-btn">◷recent</button>
</div>

<!-- ===================================
     点赞按钮
     =================================== -->
<button class="like-btn">♡</button>

<!-- ===================================
     网格布局示例
     =================================== -->
<!-- 技能网格 -->
<div class="skills-grid">
  <div class="skill-card"><!-- 卡片内容 --></div>
  <div class="skill-card"><!-- 卡片内容 --></div>
  <div class="skill-card"><!-- 卡片内容 --></div>
</div>

<!-- 分类网格 -->
<div class="categories-grid">
  <div class="category-card"><!-- 卡片内容 --></div>
  <div class="category-card"><!-- 卡片内容 --></div>
  <div class="category-card"><!-- 卡片内容 --></div>
  <div class="category-card"><!-- 卡片内容 --></div>
</div>

<!-- 引用网格 -->
<div class="mentions-grid">
  <div class="mention-card"><!-- 卡片内容 --></div>
  <div class="mention-card"><!-- 卡片内容 --></div>
</div>
```

### references/design-tokens.json

```json
{
  "name": "Terminal UI Design System",
  "version": "1.0.0",
  "description": "Complete design tokens for terminal-inspired UI interface",
  
  "colors": {
    "primary": {
      "value": "#cc7a60",
      "description": "Warm terracotta - main brand color",
      "variants": {
        "dark": "#b56850",
        "light": "#d8907a",
        "foreground": "#ffffff"
      }
    },
    "semantic": {
      "background": {
        "main": "#f8f8f8",
        "card": "#ffffff",
        "code": "#fafafa",
        "secondary": "#f9fafb",
        "muted": "#f3f4f6"
      },
      "foreground": {
        "primary": "#111827",
        "secondary": "#666666",
        "muted": "#5b6370"
      },
      "border": {
        "default": "#8b929e",
        "light": "#e5e7eb"
      },
      "status": {
        "success": "#22c55e",
        "warning": "#f59e0b",
        "danger": "#ef4444"
      }
    },
    "syntax": {
      "keyword": "#cc7a60",
      "string": "#22c55e",
      "number": "#cc7a60",
      "comment": "#6a9955",
      "function": "#dcdcaa",
      "blue": "#3b82f6"
    },
    "special": {
      "cmdPrefix": "#39ff14",
      "warmRed": "#c85a3f"
    },
    "macOS": {
      "dotRed": "#ff5f57",
      "dotYellow": "#febc2e",
      "dotGreen": "#28c840"
    }
  },
  
  "typography": {
    "fontFamily": {
      "mono": "\"JetBrains Mono\", \"JetBrains Mono Fallback\", 'Fira Code', 'Consolas', monospace",
      "sans": "ui-sans-serif, system-ui, sans-serif"
    },
    "fontSize": {
      "xs": "0.75rem",
      "sm": "0.875rem",
      "base": "1rem",
      "lg": "1.125rem",
      "xl": "1.25rem",
      "2xl": "1.5rem",
      "3xl": "1.875rem",
      "4xl": "2.25rem",
      "5xl": "3rem",
      "6xl": "3.75rem"
    },
    "fontWeight": {
      "normal": 400,
      "medium": 500,
      "semibold": 600,
      "bold": 700,
      "extrabold": 800
    },
    "lineHeight": {
      "tight": 1.25,
      "relaxed": 1.625
    }
  },
  
  "spacing": {
    "base": "0.25rem",
    "xs": "4px",
    "sm": "8px",
    "md": "16px",
    "lg": "24px",
    "xl": "32px",
    "2xl": "48px"
  },
  
  "borderRadius": {
    "xs": "0.125rem",
    "sm": "0.25rem",
    "md": "0.375rem",
    "lg": "0.5rem",
    "xl": "0.75rem",
    "2xl": "1rem",
    "default": "0.625rem",
    "full": "9999px"
  },
  
  "shadows": {
    "sm": "0 1px 2px rgba(0,0,0,0.05)",
    "md": "0 4px 6px rgba(0,0,0,0.07)",
    "lg": "0 10px 25px rgba(0,0,0,0.1)",
    "primary": "0 20px 25px -5px rgba(204, 122, 96, 0.1), 0 10px 10px -5px rgba(204, 122, 96, 0.04)"
  },
  
  "animations": {
    "duration": {
      "fast": "0.15s",
      "default": "0.2s",
      "slow": "0.3s"
    },
    "easing": {
      "easeOut": "cubic-bezier(0,0,.2,1)",
      "easeInOut": "cubic-bezier(.4,0,.2,1)"
    }
  },
  
  "breakpoints": {
    "mobile": "640px",
    "tablet": "1024px",
    "desktop": "1200px"
  },
  
  "components": {
    "terminalWindow": {
      "borderRadius": "0.5rem",
      "borderWidth": "1px",
      "borderColor": "#8b929e",
      "headerPadding": "8px 16px",
      "contentPadding": "24px",
      "shadow": "0 1px 2px rgba(0,0,0,0.05)"
    },
    "button": {
      "padding": "6px 12px",
      "borderRadius": "0.5rem",
      "fontSize": "0.75rem",
      "transition": "all 0.2s ease"
    },
    "card": {
      "borderRadius": "0.5rem",
      "padding": "16px",
      "borderWidth": "1px",
      "borderColor": "#8b929e"
    }
  }
}
```

