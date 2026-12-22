# UI/UX Design

**Name:** ui-ux-design  
**Description:** Modern UI/UX design principles, patterns, and best practices for web and mobile applications. Use when building user interfaces, designing layouts, choosing color palettes, implementing responsive design, ensuring accessibility (WCAG), or creating beautiful modern applications. Includes 2026 design trends, Tailwind CSS patterns, Shadcn/ui integration, micro-interactions, and mobile-first responsive design.

---

## When to Use This Skill

Activate this skill when:
- Building or designing web/mobile interfaces
- Choosing colors, typography, or layout systems
- Implementing responsive design (mobile-first)
- Ensuring accessibility compliance (WCAG 2.2)
- Setting up Shadcn/ui + Tailwind CSS projects
- Creating micro-interactions and animations
- Reviewing UI/UX decisions before coding

---

## Core Design Principles

### 1. Mobile-First Always
- Start with 320px width (smallest phone)
- Breakpoints: 576px (phone), 768px (tablet), 992px (laptop), 1200px (desktop)
- Single-column default, expand only when space allows

### 2. Visual Hierarchy
Guide user attention using:
- **Size:** Larger = more important
- **Color:** Bright/contrasting = attention
- **Whitespace:** More space = emphasis
- **Proximity:** Related items grouped together
- **Contrast:** Dark on light or light on dark (4.5:1 minimum for text)

### 3. Whitespace is Your Weapon
- Space elements in multiples of 8px (8, 16, 24, 32, 48, 64)
- Breathing room between sections: 48-64px minimum
- Padding inside cards: 24-32px

---

## Quick Reference

### Color System
Build a primary color scale (50-900):
- **Primary:** Brand color (CTAs, links, active states)
- **Neutrals:** Grays 50-900 (text, backgrounds, borders)
- **Semantic:** Success (green), Error (red), Warning (yellow/orange)

Tools: Huevy.app, Coolors.co, Adobe Color

### Typography Scale (8px baseline)
```
text-xs:   12px / 16px line-height
text-sm:   14px / 20px
text-base: 16px / 24px (body default)
text-lg:   18px / 28px
text-xl:   20px / 28px
text-2xl:  24px / 32px
text-3xl:  30px / 36px (section headers)
text-4xl:  36px / 40px
text-5xl:  48px / 1 (hero titles)
```

**Font pairing:** 2 fonts max (sans-serif for UI, optional serif for headings)

### Layout Patterns
- **CSS Grid:** 2D layouts (page structure)
- **Flexbox:** 1D layouts (component internals)
- **Auto-fit grid:** `repeat(auto-fit, minmax(280px, 1fr))` (no media queries!)

### Micro-Interactions
- **Hover:** Scale 1.05x (buttons feel clickable)
- **Click:** Scale 0.95x (tactile feedback)
- **Duration:** 0.2-0.3s max (keep it subtle)
- **Animate only:** `transform` and `opacity` (GPU accelerated)

### Accessibility (WCAG 2.2)
- **Text contrast:** 4.5:1 minimum (normal text), 3:1 (large text)
- **UI components:** 3:1 contrast minimum
- **Keyboard navigation:** Tab order logical, focus states visible (3:1 contrast)
- **ARIA labels:** Always provide for buttons, images, interactive elements

---

## Shadcn/ui + Tailwind Stack

### Setup (Next.js)
```bash
npx create-next-app@latest project-name --typescript --tailwind --app
cd project-name
npx shadcn@latest init
```

Choose: Style (Default), Base color (Blue or custom), CSS variables (Yes)

### Adding Components
```bash
npx shadcn@latest add button
npx shadcn@latest add card
npx shadcn@latest add dialog
npx shadcn@latest add calendar
```

Components appear in `components/ui/` — you own the code, customize freely.

### Tailwind Best Practices
- Use design tokens (not arbitrary values): `p-4` not `p-[17px]`
- Responsive utilities: `w-full md:w-1/2 lg:w-1/3`
- Dark mode: `dark:bg-gray-900 dark:text-white`

---

## Pre-Build Checklist

Before writing code, confirm:
- [ ] Color palette defined (primary + neutrals + semantic colors)
- [ ] Typography scale chosen (6-8 sizes)
- [ ] Component library picked (Shadcn + Tailwind)
- [ ] Mobile breakpoints planned (576px, 768px, 992px)
- [ ] Accessibility contrast ratios checked (4.5:1 text, 3:1 UI)
- [ ] Micro-interaction list (hover, click, success states)
- [ ] Grid layout sketched (mobile → desktop progression)

---

## Inspiration Sources

**Study these products:**
- Linear (linear.app) — Best keyboard-first UI, subtle animations
- Stripe Dashboard — Clean data visualization, perfect spacing
- Vercel — Minimalist, fast, modern gradients
- Notion — Intuitive drag-and-drop, clear hierarchy

**Tools:**
- Figma (mockups before coding)
- WebAIM Contrast Checker (accessibility)
- Coolors/Huevy (color palettes)

---

## The 5 Laws of Beautiful UI

1. **Contrast creates hierarchy** (big vs small, dark vs light)
2. **Whitespace creates calm** (never fear empty space)
3. **Consistency builds trust** (same patterns repeated)
4. **Feedback confirms action** (animations, success messages)
5. **Accessibility includes everyone** (contrast, keyboard, screen readers)

---

## Full Reference

For comprehensive deep-dives (component patterns, animation examples, responsive grid techniques), see `UI_UX_MASTER_GUIDE.md` in this skill directory.

---

**Last Updated:** 2026-02-05

## [Additional Markdown]

### UI_UX_MASTER_GUIDE.md

# 🎨 UI/UX Design Mastery Guide for QuickPost
**Compiled:** 2026-02-05  
**Purpose:** Build beautiful, modern web designs before starting MVP

---

## 📐 CORE DESIGN PRINCIPLES (2026)

### 1. **Mobile-First, Always**
- Start with 320px width (smallest phone)
- Progressive enhancement for larger screens
- Breakpoints: 576px (phone), 768px (tablet), 992px (laptop), 1200px (desktop)
- Single-column layout default, expand only when space allows

### 2. **Visual Hierarchy**
**The Goal:** Guide user attention to what matters most

**Techniques:**
- **Size:** Larger = more important (H1 > H2 > body text)
- **Color:** Bright/contrasting = attention (CTAs should pop)
- **Whitespace:** More space around = more emphasis
- **Proximity:** Related items grouped together
- **Contrast:** Dark on light or light on dark (never low contrast)

**Reading Patterns:**
- **Z-pattern:** Logo (top-left) → CTA (top-right) → Content (middle-left) → Final CTA (bottom-right)
- **F-pattern:** Scan headline, then first line of each section

### 3. **Whitespace is Your Weapon**
**Never fear empty space.** It's not wasted—it's intentional.

**Rules:**
- More whitespace = premium feel (Apple, Stripe vibes)
- Crowded design = stress, cheap, overwhelming
- Space elements in multiples of 8px (8, 16, 24, 32, 48, 64)
- Breathing room between sections: 48-64px minimum
- Padding inside cards: 24-32px

**Hick's Law:** More choices = slower decisions. Use whitespace to limit visual noise.

---

## 🎨 COLOR SYSTEM

### The Formula
Build a **primary color scale** (50-900) for consistency:

**Example: Blue Primary**
```
blue-50:  #eff6ff (lightest, backgrounds)
blue-100: #dbeafe
blue-200: #bfdbfe
blue-300: #93c5fd
blue-400: #60a5fa
blue-500: #3b82f6 (base brand color)
blue-600: #2563eb
blue-700: #1d4ed8
blue-800: #1e40af
blue-900: #1e3a8a (darkest, text on light backgrounds)
```

**Palette Structure:**
1. **Primary:** Your brand color (CTAs, links, active states)
2. **Neutrals:** Grays 50-900 (text, backgrounds, borders)
3. **Success:** Green (confirmations, checkmarks)
4. **Error:** Red (warnings, destructive actions)
5. **Warning:** Yellow/Orange (alerts)

**Modern 2026 Trends:**
- **Soft gradients** as backgrounds (not loud 2015 gradients, subtle ambient color shifts)
- **Cinematic color fields** (inspired by lighting/fog effects)
- **High saturation for CTAs** (makes them unmissable)

**Tools:**
- Huevy.app (generates complete palettes)
- Coolors.co (palette generator)
- Adobe Color (harmony rules)

---

## 📝 TYPOGRAPHY

### Scale (8px baseline)
Use a **modular scale** for consistent hierarchy:

```
text-xs:   12px / 16px line-height
text-sm:   14px / 20px
text-base: 16px / 24px (body text default)
text-lg:   18px / 28px
text-xl:   20px / 28px
text-2xl:  24px / 32px
text-3xl:  30px / 36px (section headers)
text-4xl:  36px / 40px
text-5xl:  48px / 1 (hero titles)
```

### Font Pairing
**2 fonts max:**
1. **Sans-serif** for UI (buttons, labels, body) — Inter, SF Pro, Geist
2. **Serif** (optional) for headings if premium feel — Playfair, Merriweather

**Safe System Stack (no web fonts, blazing fast):**
```css
font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", 
             Roboto, "Helvetica Neue", Arial, sans-serif;
```

### Readability Rules
- **Line length:** 50-75 characters per line (anything longer = hard to read)
- **Line height:** 1.5x for body text, 1.2x for headings
- **Letter spacing:** Tight for headings (-0.02em), normal for body

---

## 🏗️ LAYOUT PATTERNS

### CSS Grid (Page Structure)
Use for **2D layouts** (header, sidebar, main, footer):

```css
.dashboard {
  display: grid;
  gap: 1rem;
  
  /* Mobile: stack everything */
  grid-template-areas:
    "header"
    "nav"
    "main";
    
  /* Tablet: side nav */
  @media (min-width: 768px) {
    grid-template-areas:
      "header header"
      "nav main";
    grid-template-columns: 250px 1fr;
  }
  
  /* Desktop: three columns */
  @media (min-width: 1024px) {
    grid-template-areas:
      "header header header"
      "nav main sidebar";
    grid-template-columns: 250px 1fr 300px;
  }
}
```

### Flexbox (Components)
Use for **1D layouts** (rows/columns within cards):

```css
/* Card with image + content side-by-side */
.card {
  display: flex;
  gap: 1rem;
  align-items: center; /* vertically center */
}

/* Responsive: stack on mobile */
@media (max-width: 576px) {
  .card {
    flex-direction: column;
  }
}
```

### Responsive Grid (Auto-fit)
**No media queries needed** for simple grids:

```css
.grid {
  display: grid;
  gap: 1.5rem;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
}
```
Auto-wraps when items don't fit!

---

## ⚡ MICRO-INTERACTIONS

Subtle animations that make UI feel alive (not distracting).

### When to Use
- **Hover:** Buttons scale up 1.05x (feels clickable)
- **Click:** Buttons scale down to 0.95x (tactile feedback)
- **Loading:** Skeleton screens or pulse animations
- **Success:** Checkmark fade-in, confetti (for big wins)
- **Error:** Shake animation (subtle, 2px left-right)

### Framer Motion (React)
```jsx
<motion.button
  whileHover={{ scale: 1.05 }}
  whileTap={{ scale: 0.95 }}
  transition={{ type: "spring", stiffness: 300 }}
>
  Schedule Post
</motion.button>
```

### CSS Transitions (Simple)
```css
.button {
  transition: all 0.2s ease-in-out;
}

.button:hover {
  transform: scale(1.05);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}
```

### Best Practices
- **Keep it subtle:** 0.2-0.3s duration max
- **Spring physics > linear:** Feels more natural
- **Avoid animation overload:** Only animate meaningful interactions
- **Performance:** Animate `transform` and `opacity` only (GPU accelerated)

---

## ♿ ACCESSIBILITY (WCAG 2.2)

### Contrast Ratios (MANDATORY)
Test every color combination:
- **Normal text (16px):** 4.5:1 minimum
- **Large text (24px or 19px bold):** 3:1 minimum
- **UI components (buttons, inputs):** 3:1 minimum

**Tool:** WebAIM Contrast Checker (https://webaim.org/resources/contrastchecker/)

### Keyboard Navigation
**Every interactive element must be keyboard-accessible:**
- Tab through in logical order
- Focus states visible (3:1 contrast vs unfocused)
- Enter/Space activates buttons
- Escape closes modals

```css
/* Visible focus indicator */
button:focus-visible {
  outline: 3px solid #3b82f6;
  outline-offset: 2px;
}
```

### ARIA Labels
```jsx
<button aria-label="Schedule post for tomorrow at 9 AM">
  Schedule
</button>

<img src="logo.png" alt="QuickPost - Social media scheduler" />
```

### Screen Reader Testing
- Install NVDA (Windows) or VoiceOver (Mac)
- Navigate your UI with screen reader on
- Fix anything confusing or unlabeled

---

## 🎨 SHADCN/UI + TAILWIND STACK

### Why This Combo?
- **Shadcn/ui:** Pre-built, accessible components (buttons, modals, dropdowns)
- **Tailwind CSS:** Utility-first styling (no custom CSS files)
- **Radix UI:** Unstyled, accessible primitives (under the hood)

### Setup (Next.js)
```bash
npx create-next-app@latest quickpost --typescript --tailwind --app
cd quickpost
npx shadcn@latest init
```

Choose:
- **Style:** Default
- **Base color:** Blue (or custom)
- **CSS variables:** Yes

### Adding Components
```bash
npx shadcn@latest add button
npx shadcn@latest add card
npx shadcn@latest add dialog
npx shadcn@latest add calendar
```

Components appear in `components/ui/` — **you own the code, customize freely.**

### Component Structure
```
/components
  /ui              # Shadcn components (button, card, etc.)
  /layout          # Navbar, footer, sidebar
  /features        # Upload, calendar, post-preview
  /shared          # Reusable custom components
```

### Tailwind Best Practices
**Use design tokens (not arbitrary values):**
```jsx
// ❌ Bad (arbitrary)
<div className="p-[17px] text-[#3f51b5]">

// ✅ Good (system tokens)
<div className="p-4 text-blue-600">
```

**Responsive design:**
```jsx
<div className="
  w-full           /* mobile: full width */
  md:w-1/2         /* tablet: half width */
  lg:w-1/3         /* desktop: one-third width */
">
```

---

## 📦 COMPONENT LIBRARY TEMPLATES

### 1. **Mosaic (Cruip)**
- Premium Tailwind dashboard template
- Beautiful data visualizations (Chart.js)
- Dark mode built-in
- Free & Pro versions
- **Use for:** SaaS dashboards, analytics

### 2. **TailAdmin**
- 500+ components
- CRM, e-commerce, analytics layouts
- Open source
- React, Next.js, Vue, Angular support
- **Use for:** Admin panels, CRMs

### 3. **Flowbite**
- 50+ example pages
- Kanban boards, calendars, CRUD pages
- Built on Tailwind
- **Use for:** Full-stack admin UIs

### 4. **Horizon UI**
- Modern, gradient-heavy design
- Dark mode
- TypeScript + React
- **Use for:** Trendy, colorful interfaces

---

## 🎯 QUICKPOST-SPECIFIC DESIGN DECISIONS

### Design Philosophy
**"Buffer quality, but dead simple"**
- Clean, minimal UI (no bloat)
- Fast interactions (< 3 clicks to schedule)
- Visual feedback at every step
- Mobile-first (creators post from phones)

### Color Palette
```
Primary (Brand):   Purple #8b5cf6 (creative, modern)
Success:           Green #10b981 (post scheduled!)
Neutral:           Gray 50-900 (backgrounds, text)
Background:        White #ffffff / Dark #0f172a
```

### Key Screens
1. **Upload:** Drag-and-drop zone (large, obvious)
2. **Caption:** Textarea with character counter
3. **Calendar:** Visual picker (shadcn calendar component)
4. **Preview:** Show exactly how post will look
5. **Success:** Checkmark animation + confirmation

### Typography
- **Headings:** Inter 600 (semi-bold)
- **Body:** Inter 400 (regular)
- **Monospace:** Jetbrains Mono (for metadata, timestamps)

### Micro-interactions
- **Upload zone:** Pulse border on hover
- **Schedule button:** Scale 1.05 on hover, confetti on success
- **Calendar:** Smooth slide-in animation
- **Image preview:** Lazy load with blur-up effect

---

## ✅ PRE-BUILD CHECKLIST

Before writing code, confirm:
- [ ] Color palette defined (primary + 4 neutrals minimum)
- [ ] Typography scale chosen (6-8 sizes)
- [ ] Component library picked (Shadcn + Tailwind)
- [ ] Mobile breakpoints planned (576px, 768px, 992px)
- [ ] Accessibility contrast ratios checked (4.5:1 text, 3:1 UI)
- [ ] Micro-interaction list (hover, click, success states)
- [ ] Grid layout sketched (mobile → desktop progression)

---

## 🚀 INSPIRATION SOURCES

**Real Products to Study:**
- **Linear** (linear.app) — Best keyboard-first UI, subtle animations
- **Stripe Dashboard** — Clean data visualization, perfect spacing
- **Vercel** — Minimalist, fast, modern gradients
- **Notion** — Intuitive drag-and-drop, clear hierarchy
- **Loom** — Video upload flow (great for QuickPost upload UX)

**Design Systems:**
- Material Design 3 (Google)
- Human Interface Guidelines (Apple)
- Radix Themes (our base)
- Tailwind UI (paid, but worth studying)

**Dribbble Tags:**
- "social media scheduler"
- "SaaS dashboard"
- "upload interface"
- "calendar UI"

---

## 📚 FURTHER READING

**Must-Read Articles:**
1. "The Ultimate Guide to UI Design in 2026" — Web Designer Depot (Medium)
2. "Designing Overview of Scheduled Content for Buffer" — UX Collective (case study)
3. "Visual Hierarchy: Key UX Principles" — Sessions College
4. "Creating Micro-Interactions with Framer Motion" — egghead.io

**Tools:**
- **Figma:** Design mockups before coding
- **Contrast Checker:** WebAIM (accessibility)
- **Color Palette Generator:** Coolors, Huevy
- **Component Inspector:** Inspect real sites (Chrome DevTools)

---

## 🎨 FINAL DESIGN PRINCIPLES

**The 5 Laws of Beautiful UI:**
1. **Contrast creates hierarchy** (big vs small, dark vs light)
2. **Whitespace creates calm** (never fear empty space)
3. **Consistency builds trust** (same patterns repeated)
4. **Feedback confirms action** (animations, success messages)
5. **Accessibility includes everyone** (contrast, keyboard, screen readers)

---

**STATUS:** ✅ Ready to build QuickPost with world-class UI/UX

**Next Step:** Review this guide, then signal to start coding. 💥

### references/ACCESSIBILITY.md

# Accessibility (WCAG 2.2) Compliance Guide

Complete guide to building accessible web applications that meet WCAG 2.2 standards.

---

## Table of Contents

1. [WCAG Overview](#wcag-overview)
2. [Contrast Ratios](#contrast-ratios)
3. [Keyboard Navigation](#keyboard-navigation)
4. [Screen Reader Support](#screen-reader-support)
5. [Focus Management](#focus-management)
6. [ARIA Attributes](#aria-attributes)
7. [Form Accessibility](#form-accessibility)
8. [Interactive Elements](#interactive-elements)
9. [Testing Tools](#testing-tools)
10. [Quick Checklist](#quick-checklist)

---

## WCAG Overview

**WCAG 2.2** (Web Content Accessibility Guidelines) has three conformance levels:
- **Level A:** Minimum accessibility (basic)
- **Level AA:** Mid-range accessibility (target for most sites)
- **Level AAA:** Highest accessibility (specialized needs)

**Target:** WCAG 2.2 Level AA compliance for all projects.

**Four Principles (POUR):**
1. **Perceivable:** Information must be presentable to users
2. **Operable:** Interface components must be operable
3. **Understandable:** Information and UI must be understandable
4. **Robust:** Content must work with assistive technologies

---

## Contrast Ratios

### Requirements

**Text Contrast:**
- **Normal text (< 24px):** 4.5:1 minimum
- **Large text (≥ 24px or 19px bold):** 3:1 minimum

**UI Components:**
- **Buttons, inputs, icons:** 3:1 minimum vs background
- **Focus indicators:** 3:1 minimum vs unfocused state

### Testing Contrast

**Tools:**
- WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
- Chrome DevTools: Inspect element → Styles → Color picker shows contrast ratio
- Figma/Sketch: Built-in contrast checkers

**Examples:**

```css
/* ✅ Good: 7:1 ratio */
color: #000000;
background: #ffffff;

/* ✅ Good: 4.5:1 ratio */
color: #595959;
background: #ffffff;

/* ❌ Bad: 2.5:1 ratio (fails AA) */
color: #999999;
background: #ffffff;
```

### Common Failures

1. **Light gray text on white:** #999 on white = 2.9:1 (fails)
2. **Blue links on dark backgrounds:** Check contrast carefully
3. **Placeholder text:** Often too light, make it darker
4. **Disabled buttons:** Exempt from contrast rules, but should still be visible

---

## Keyboard Navigation

### Requirements

**Every interactive element must be keyboard-accessible:**
- Tab/Shift+Tab: Navigate between elements
- Enter/Space: Activate buttons and links
- Escape: Close modals and dropdowns
- Arrow keys: Navigate within components (menus, radios, tabs)

### Tab Order

**Logical tab order** matches visual layout:

```jsx
// ✅ Good: Natural DOM order
<nav>
  <a href="/">Home</a>
  <a href="/about">About</a>
  <a href="/contact">Contact</a>
</nav>

// ❌ Bad: Using tabIndex to override
<nav>
  <a href="/" tabIndex={3}>Home</a>
  <a href="/about" tabIndex={1}>About</a>
  <a href="/contact" tabIndex={2}>Contact</a>
</nav>
```

**Only use tabIndex in three cases:**
- `tabIndex={0}`: Add to tab order (for custom interactive elements)
- `tabIndex={-1}`: Remove from tab order (programmatic focus only)
- `tabIndex={1+}`: Override order (avoid unless absolutely necessary)

### Focus Indicators

**All interactive elements must have visible focus:**

```css
/* ✅ Good: Visible focus outline */
button:focus-visible {
  outline: 3px solid #3b82f6;
  outline-offset: 2px;
}

/* ❌ Bad: Removing focus without replacement */
button:focus {
  outline: none;
}

/* ✅ Good: Custom focus style */
button:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.5);
}
```

**Focus indicators must:**
- Be visible (3:1 contrast vs unfocused)
- Be consistent across site
- Not rely on color alone

### Skip Links

Provide skip links for keyboard users:

```jsx
<a 
  href="#main-content" 
  className="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:px-4 focus:py-2 focus:bg-blue-600 focus:text-white"
>
  Skip to main content
</a>

<main id="main-content">
  {/* Page content */}
</main>
```

---

## Screen Reader Support

### Semantic HTML

**Always use semantic elements:**

```jsx
// ✅ Good: Semantic HTML
<nav>
  <ul>
    <li><a href="/">Home</a></li>
  </ul>
</nav>
<main>
  <article>
    <h1>Title</h1>
    <p>Content</p>
  </article>
</main>

// ❌ Bad: Div soup
<div class="nav">
  <div class="nav-item">
    <div class="link" onclick="navigate()">Home</div>
  </div>
</div>
<div class="main">
  <div class="article">
    <div class="title">Title</div>
    <div class="content">Content</div>
  </div>
</div>
```

### Headings Hierarchy

**Use proper heading levels (h1-h6):**

```jsx
// ✅ Good: Logical hierarchy
<h1>Page Title</h1>
  <h2>Section 1</h2>
    <h3>Subsection 1.1</h3>
  <h2>Section 2</h2>
    <h3>Subsection 2.1</h3>

// ❌ Bad: Skipping levels
<h1>Page Title</h1>
  <h4>Section 1</h4>
```

**One h1 per page** (page title).

### Alt Text

**Every image must have alt text:**

```jsx
// ✅ Good: Descriptive alt text
<img src="logo.png" alt="Acme Corporation logo" />
<img src="chart.png" alt="Bar chart showing 50% increase in sales from 2024 to 2025" />

// ❌ Bad: Generic or missing alt
<img src="logo.png" alt="image" />
<img src="chart.png" />

// ✅ Good: Decorative images (empty alt)
<img src="decorative-line.png" alt="" />
```

**Alt text rules:**
- Describe content/function, not appearance
- Keep under 125 characters
- Don't start with "image of" or "picture of"
- Use empty alt (`alt=""`) for decorative images

---

## Focus Management

### Modal Dialogs

**Trap focus inside modals:**

```jsx
"use client"

import { useEffect, useRef } from "react"
import { Dialog, DialogContent } from "@/components/ui/dialog"

export function AccessibleDialog({ isOpen, onClose, children }) {
  const closeButtonRef = useRef(null)
  
  useEffect(() => {
    if (isOpen && closeButtonRef.current) {
      closeButtonRef.current.focus()
    }
  }, [isOpen])
  
  return (
    <Dialog open={isOpen} onOpenChange={onClose}>
      <DialogContent onEscapeKeyDown={onClose}>
        <button 
          ref={closeButtonRef}
          onClick={onClose}
          aria-label="Close dialog"
        >
          ×
        </button>
        {children}
      </DialogContent>
    </Dialog>
  )
}
```

### Dynamic Content

**Announce dynamic changes:**

```jsx
// Live region for status updates
<div role="status" aria-live="polite" aria-atomic="true">
  {statusMessage}
</div>

// Alert for errors
<div role="alert" aria-live="assertive">
  {errorMessage}
</div>
```

**aria-live values:**
- `polite`: Announce when screen reader is idle
- `assertive`: Interrupt immediately
- `off`: Don't announce

---

## ARIA Attributes

### Common ARIA Attributes

**Labels:**
```jsx
// aria-label: Provides label when no visible text
<button aria-label="Close menu">
  <XIcon />
</button>

// aria-labelledby: References visible label
<h2 id="dialog-title">Delete Account</h2>
<div role="dialog" aria-labelledby="dialog-title">
  ...
</div>

// aria-describedby: Additional description
<input 
  id="password" 
  aria-describedby="password-requirements"
/>
<p id="password-requirements">
  Password must be at least 8 characters
</p>
```

**States:**
```jsx
// aria-expanded: Dropdown/accordion state
<button aria-expanded={isOpen}>
  Menu
</button>

// aria-selected: Selected item
<div role="tab" aria-selected={isActive}>
  Tab 1
</div>

// aria-checked: Checkbox/radio state
<div role="checkbox" aria-checked={isChecked}>
  Accept terms
</div>

// aria-disabled: Disabled state
<button aria-disabled="true">
  Submit
</button>
```

**Relationships:**
```jsx
// aria-controls: Element controls another
<button aria-controls="menu-panel" aria-expanded={isOpen}>
  Open Menu
</button>
<div id="menu-panel">
  Menu content
</div>

// aria-owns: Parent-child relationship
<div role="listbox" aria-owns="option1 option2 option3">
  <div id="option1" role="option">Option 1</div>
  <div id="option2" role="option">Option 2</div>
  <div id="option3" role="option">Option 3</div>
</div>
```

### ARIA Roles

**Only use ARIA roles when semantic HTML isn't available:**

```jsx
// ✅ Good: Semantic HTML (no ARIA needed)
<button>Click Me</button>
<nav>...</nav>

// ⚠️ Acceptable: When no semantic option exists
<div role="button" tabIndex={0} onClick={handleClick} onKeyDown={handleKeyDown}>
  Custom Button
</div>

// ❌ Bad: Redundant ARIA
<button role="button">Click Me</button>
```

---

## Form Accessibility

### Labels

**Every input must have a label:**

```jsx
// ✅ Good: Explicit label association
<label htmlFor="email">Email Address</label>
<input id="email" type="email" />

// ✅ Good: Wrapping label
<label>
  Email Address
  <input type="email" />
</label>

// ❌ Bad: Placeholder as label
<input type="email" placeholder="Email Address" />
```

### Error Messages

**Associate errors with inputs:**

```jsx
<div>
  <label htmlFor="email">Email</label>
  <input 
    id="email"
    type="email"
    aria-invalid={hasError}
    aria-describedby={hasError ? "email-error" : undefined}
  />
  {hasError && (
    <p id="email-error" role="alert" className="text-red-600">
      Please enter a valid email address
    </p>
  )}
</div>
```

### Required Fields

**Indicate required fields:**

```jsx
<label htmlFor="name">
  Name <span aria-label="required">*</span>
</label>
<input id="name" required aria-required="true" />
```

---

## Interactive Elements

### Buttons vs Links

**Use buttons for actions, links for navigation:**

```jsx
// ✅ Good: Button for action
<button onClick={handleSubmit}>Submit Form</button>

// ✅ Good: Link for navigation
<a href="/about">About Us</a>

// ❌ Bad: Link styled as button for action
<a href="#" onClick={handleSubmit}>Submit Form</a>

// ❌ Bad: Button for navigation
<button onClick={() => navigate('/about')}>About Us</button>
```

### Custom Interactive Elements

**Make divs keyboard-accessible:**

```jsx
// ❌ Bad: Div as button (not keyboard accessible)
<div onClick={handleClick}>Click Me</div>

// ✅ Good: Proper keyboard support
<div 
  role="button"
  tabIndex={0}
  onClick={handleClick}
  onKeyDown={(e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault()
      handleClick()
    }
  }}
>
  Click Me
</div>

// ✅ Better: Just use a button
<button onClick={handleClick}>Click Me</button>
```

---

## Testing Tools

### Automated Testing

1. **axe DevTools (Chrome Extension)**
   - https://www.deque.com/axe/devtools/
   - Scans page for WCAG violations
   - Most accurate automated tool

2. **Lighthouse (Chrome DevTools)**
   - Built into Chrome
   - Run: DevTools → Lighthouse → Accessibility
   - Provides score + recommendations

3. **WAVE (WebAIM)**
   - https://wave.webaim.org/
   - Visual feedback overlay
   - Chrome extension available

### Manual Testing

1. **Keyboard Navigation**
   - Unplug mouse, navigate site with keyboard only
   - Tab through all interactive elements
   - Verify logical tab order

2. **Screen Reader**
   - **macOS:** VoiceOver (Cmd+F5)
   - **Windows:** NVDA (free) or JAWS
   - Navigate and ensure content is announced correctly

3. **Zoom Test**
   - Zoom to 200% (Cmd/Ctrl + +)
   - Verify no horizontal scrolling
   - Check text doesn't overflow containers

4. **Color Blindness Simulator**
   - Chrome DevTools → Rendering → Emulate vision deficiencies
   - Test all color combinations

---

## Quick Checklist

**Before Launch:**

- [ ] All images have alt text
- [ ] Contrast ratios meet 4.5:1 (text) and 3:1 (UI)
- [ ] Keyboard navigation works (Tab, Enter, Escape)
- [ ] Focus indicators visible on all interactive elements
- [ ] Forms have proper labels
- [ ] Error messages associated with inputs
- [ ] Headings in logical order (h1-h6)
- [ ] Skip link provided
- [ ] ARIA labels on icon-only buttons
- [ ] Screen reader tested on key flows
- [ ] Lighthouse accessibility score > 95
- [ ] axe DevTools reports 0 violations

**Common Gotchas:**

- Custom dropdowns often lack keyboard support
- Modal focus trapping frequently broken
- Icon buttons missing aria-labels
- Form validation errors not announced
- Loading states not communicated
- Color used as only indicator

---

## Resources

- **WCAG 2.2 Guidelines:** https://www.w3.org/WAI/WCAG22/quickref/
- **WebAIM Checklist:** https://webaim.org/standards/wcag/checklist
- **A11y Project:** https://www.a11yproject.com/
- **Inclusive Components:** https://inclusive-components.design/
- **Deque University:** https://dequeuniversity.com/

---

**Remember:** Accessibility is not optional. It's a legal requirement (ADA, Section 508) and ethical responsibility. 1 in 4 adults in the US has a disability.

**Test early, test often.** Don't wait until launch to check accessibility.

### references/COMPONENTS.md

# Component Patterns Library

Common UI component patterns with Tailwind CSS + Shadcn/ui examples.

---

## Table of Contents

1. [Buttons](#buttons)
2. [Cards](#cards)
3. [Forms](#forms)
4. [Navigation](#navigation)
5. [Modals & Dialogs](#modals--dialogs)
6. [Data Display](#data-display)
7. [File Upload](#file-upload)
8. [Calendar & Date Pickers](#calendar--date-pickers)
9. [Notifications & Toasts](#notifications--toasts)
10. [Loading States](#loading-states)

---

## Buttons

### Primary Button
```jsx
import { Button } from "@/components/ui/button"

<Button className="bg-blue-600 hover:bg-blue-700">
  Click Me
</Button>
```

### Button Sizes
```jsx
<Button size="sm">Small</Button>
<Button size="default">Default</Button>
<Button size="lg">Large</Button>
```

### Button Variants
```jsx
<Button variant="default">Primary</Button>
<Button variant="secondary">Secondary</Button>
<Button variant="outline">Outline</Button>
<Button variant="ghost">Ghost</Button>
<Button variant="destructive">Delete</Button>
```

### Loading Button
```jsx
<Button disabled>
  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
  Processing...
</Button>
```

---

## Cards

### Basic Card
```jsx
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"

<Card>
  <CardHeader>
    <CardTitle>Card Title</CardTitle>
    <CardDescription>Card description goes here</CardDescription>
  </CardHeader>
  <CardContent>
    <p>Card content</p>
  </CardContent>
</Card>
```

### Card with Footer
```jsx
<Card>
  <CardHeader>
    <CardTitle>Settings</CardTitle>
  </CardHeader>
  <CardContent>
    <p>Configure your preferences</p>
  </CardContent>
  <CardFooter className="flex justify-between">
    <Button variant="ghost">Cancel</Button>
    <Button>Save</Button>
  </CardFooter>
</Card>
```

### Hover Card (Interactive)
```jsx
<Card className="transition-all hover:shadow-lg hover:scale-105">
  <CardHeader>
    <CardTitle>Hover Me</CardTitle>
  </CardHeader>
  <CardContent>
    <p>This card responds to hover</p>
  </CardContent>
</Card>
```

---

## Forms

### Input Field
```jsx
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"

<div className="space-y-2">
  <Label htmlFor="email">Email</Label>
  <Input 
    id="email" 
    type="email" 
    placeholder="you@example.com"
  />
</div>
```

### Textarea
```jsx
import { Textarea } from "@/components/ui/textarea"

<div className="space-y-2">
  <Label htmlFor="message">Message</Label>
  <Textarea 
    id="message" 
    placeholder="Type your message here" 
    rows={4}
  />
</div>
```

### Select Dropdown
```jsx
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"

<Select>
  <SelectTrigger className="w-[180px]">
    <SelectValue placeholder="Select option" />
  </SelectTrigger>
  <SelectContent>
    <SelectItem value="option1">Option 1</SelectItem>
    <SelectItem value="option2">Option 2</SelectItem>
    <SelectItem value="option3">Option 3</SelectItem>
  </SelectContent>
</Select>
```

### Checkbox
```jsx
import { Checkbox } from "@/components/ui/checkbox"

<div className="flex items-center space-x-2">
  <Checkbox id="terms" />
  <Label htmlFor="terms">Accept terms and conditions</Label>
</div>
```

### Radio Group
```jsx
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"

<RadioGroup defaultValue="option1">
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="option1" id="option1" />
    <Label htmlFor="option1">Option 1</Label>
  </div>
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="option2" id="option2" />
    <Label htmlFor="option2">Option 2</Label>
  </div>
</RadioGroup>
```

---

## Navigation

### Horizontal Nav
```jsx
<nav className="flex items-center justify-between px-6 py-4 border-b">
  <div className="text-2xl font-bold">Logo</div>
  <div className="flex gap-6">
    <a href="/home" className="hover:text-blue-600 transition-colors">Home</a>
    <a href="/about" className="hover:text-blue-600 transition-colors">About</a>
    <a href="/contact" className="hover:text-blue-600 transition-colors">Contact</a>
  </div>
  <Button>Sign In</Button>
</nav>
```

### Sidebar Navigation
```jsx
<aside className="w-64 h-screen border-r p-6">
  <div className="text-xl font-bold mb-8">Dashboard</div>
  <nav className="space-y-2">
    <a href="#" className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-gray-100">
      <HomeIcon className="w-5 h-5" />
      <span>Home</span>
    </a>
    <a href="#" className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-gray-100">
      <SettingsIcon className="w-5 h-5" />
      <span>Settings</span>
    </a>
  </nav>
</aside>
```

### Tabs
```jsx
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"

<Tabs defaultValue="tab1">
  <TabsList>
    <TabsTrigger value="tab1">Tab 1</TabsTrigger>
    <TabsTrigger value="tab2">Tab 2</TabsTrigger>
    <TabsTrigger value="tab3">Tab 3</TabsTrigger>
  </TabsList>
  <TabsContent value="tab1">Tab 1 content</TabsContent>
  <TabsContent value="tab2">Tab 2 content</TabsContent>
  <TabsContent value="tab3">Tab 3 content</TabsContent>
</Tabs>
```

---

## Modals & Dialogs

### Basic Dialog
```jsx
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from "@/components/ui/dialog"

<Dialog>
  <DialogTrigger asChild>
    <Button>Open Dialog</Button>
  </DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Are you sure?</DialogTitle>
      <DialogDescription>
        This action cannot be undone.
      </DialogDescription>
    </DialogHeader>
    <div className="flex justify-end gap-2 mt-4">
      <Button variant="ghost">Cancel</Button>
      <Button variant="destructive">Confirm</Button>
    </div>
  </DialogContent>
</Dialog>
```

### Alert Dialog (Confirmation)
```jsx
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle, AlertDialogTrigger } from "@/components/ui/alert-dialog"

<AlertDialog>
  <AlertDialogTrigger asChild>
    <Button variant="destructive">Delete Account</Button>
  </AlertDialogTrigger>
  <AlertDialogContent>
    <AlertDialogHeader>
      <AlertDialogTitle>Are you absolutely sure?</AlertDialogTitle>
      <AlertDialogDescription>
        This action cannot be undone. This will permanently delete your account.
      </AlertDialogDescription>
    </AlertDialogHeader>
    <AlertDialogFooter>
      <AlertDialogCancel>Cancel</AlertDialogCancel>
      <AlertDialogAction>Continue</AlertDialogAction>
    </AlertDialogFooter>
  </AlertDialogContent>
</AlertDialog>
```

---

## Data Display

### Table
```jsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"

<Table>
  <TableHeader>
    <TableRow>
      <TableHead>Name</TableHead>
      <TableHead>Email</TableHead>
      <TableHead>Status</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>John Doe</TableCell>
      <TableCell>john@example.com</TableCell>
      <TableCell>Active</TableCell>
    </TableRow>
  </TableBody>
</Table>
```

### Badge
```jsx
import { Badge } from "@/components/ui/badge"

<Badge>New</Badge>
<Badge variant="secondary">Secondary</Badge>
<Badge variant="outline">Outline</Badge>
<Badge variant="destructive">Error</Badge>
```

### Avatar
```jsx
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"

<Avatar>
  <AvatarImage src="https://github.com/shadcn.png" />
  <AvatarFallback>CN</AvatarFallback>
</Avatar>
```

---

## File Upload

### Drag & Drop Zone
```jsx
"use client"

import { useState } from "react"
import { Upload } from "lucide-react"

export function FileUpload() {
  const [isDragging, setIsDragging] = useState(false)
  
  return (
    <div
      onDragOver={(e) => {
        e.preventDefault()
        setIsDragging(true)
      }}
      onDragLeave={() => setIsDragging(false)}
      onDrop={(e) => {
        e.preventDefault()
        setIsDragging(false)
        // Handle file drop
      }}
      className={`
        border-2 border-dashed rounded-lg p-12 text-center
        transition-colors cursor-pointer
        ${isDragging ? 'border-blue-500 bg-blue-50' : 'border-gray-300'}
      `}
    >
      <Upload className="w-12 h-12 mx-auto mb-4 text-gray-400" />
      <p className="text-lg font-medium">Drop files here or click to upload</p>
      <p className="text-sm text-gray-500 mt-2">PNG, JPG, GIF up to 10MB</p>
    </div>
  )
}
```

---

## Calendar & Date Pickers

### Calendar
```jsx
import { Calendar } from "@/components/ui/calendar"
import { useState } from "react"

const [date, setDate] = useState<Date | undefined>(new Date())

<Calendar
  mode="single"
  selected={date}
  onSelect={setDate}
  className="rounded-md border"
/>
```

### Date Picker with Popover
```jsx
import { Popover, PopoverContent, PopoverTrigger } from "@/components/ui/popover"
import { Calendar } from "@/components/ui/calendar"
import { CalendarIcon } from "lucide-react"
import { format } from "date-fns"

<Popover>
  <PopoverTrigger asChild>
    <Button variant="outline">
      <CalendarIcon className="mr-2 h-4 w-4" />
      {date ? format(date, "PPP") : "Pick a date"}
    </Button>
  </PopoverTrigger>
  <PopoverContent className="w-auto p-0">
    <Calendar
      mode="single"
      selected={date}
      onSelect={setDate}
    />
  </PopoverContent>
</Popover>
```

---

## Notifications & Toasts

### Toast Notification
```jsx
import { useToast } from "@/components/ui/use-toast"

const { toast } = useToast()

<Button
  onClick={() => {
    toast({
      title: "Success!",
      description: "Your changes have been saved.",
    })
  }}
>
  Show Toast
</Button>
```

### Toast Variants
```jsx
// Success
toast({
  title: "Success",
  description: "Operation completed successfully",
})

// Error
toast({
  variant: "destructive",
  title: "Error",
  description: "Something went wrong",
})

// With Action
toast({
  title: "Email sent",
  description: "Check your inbox",
  action: <Button size="sm">Undo</Button>,
})
```

---

## Loading States

### Skeleton Loader
```jsx
import { Skeleton } from "@/components/ui/skeleton"

<div className="space-y-4">
  <Skeleton className="h-12 w-full" />
  <Skeleton className="h-4 w-3/4" />
  <Skeleton className="h-4 w-1/2" />
</div>
```

### Spinner
```jsx
import { Loader2 } from "lucide-react"

<div className="flex items-center justify-center h-screen">
  <Loader2 className="w-8 h-8 animate-spin text-blue-600" />
</div>
```

### Progress Bar
```jsx
import { Progress } from "@/components/ui/progress"

<Progress value={60} className="w-full" />
```

---

## Responsive Patterns

### Mobile Menu Toggle
```jsx
"use client"

import { Menu, X } from "lucide-react"
import { useState } from "react"

export function MobileNav() {
  const [isOpen, setIsOpen] = useState(false)
  
  return (
    <>
      <button onClick={() => setIsOpen(!isOpen)} className="md:hidden">
        {isOpen ? <X /> : <Menu />}
      </button>
      
      {isOpen && (
        <div className="md:hidden absolute top-16 left-0 right-0 bg-white border-b p-4">
          <nav className="flex flex-col gap-4">
            <a href="#">Home</a>
            <a href="#">About</a>
            <a href="#">Contact</a>
          </nav>
        </div>
      )}
    </>
  )
}
```

### Responsive Grid
```jsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
  <Card>Item 1</Card>
  <Card>Item 2</Card>
  <Card>Item 3</Card>
</div>
```

---

## Best Practices

1. **Always use semantic HTML**: Button elements for buttons, not divs
2. **Include ARIA labels**: Especially for icon-only buttons
3. **Test keyboard navigation**: Tab through all interactive elements
4. **Mobile-first responsive**: Start mobile, enhance for desktop
5. **Loading states**: Always show feedback during async operations
6. **Error states**: Clear error messages with recovery options
7. **Empty states**: Show helpful messages when no data
8. **Consistent spacing**: Use Tailwind's spacing scale (4, 8, 12, 16, etc.)

---

**Component Library:** Shadcn/ui (https://ui.shadcn.com)  
**Styling:** Tailwind CSS (https://tailwindcss.com)  
**Icons:** Lucide React (https://lucide.dev)

### references/DESIGN_SYSTEM.md

# 🎨 UI/UX Design Mastery Guide for QuickPost
**Compiled:** 2026-02-05  
**Purpose:** Build beautiful, modern web designs before starting MVP

---

## 📐 CORE DESIGN PRINCIPLES (2026)

### 1. **Mobile-First, Always**
- Start with 320px width (smallest phone)
- Progressive enhancement for larger screens
- Breakpoints: 576px (phone), 768px (tablet), 992px (laptop), 1200px (desktop)
- Single-column layout default, expand only when space allows

### 2. **Visual Hierarchy**
**The Goal:** Guide user attention to what matters most

**Techniques:**
- **Size:** Larger = more important (H1 > H2 > body text)
- **Color:** Bright/contrasting = attention (CTAs should pop)
- **Whitespace:** More space around = more emphasis
- **Proximity:** Related items grouped together
- **Contrast:** Dark on light or light on dark (never low contrast)

**Reading Patterns:**
- **Z-pattern:** Logo (top-left) → CTA (top-right) → Content (middle-left) → Final CTA (bottom-right)
- **F-pattern:** Scan headline, then first line of each section

### 3. **Whitespace is Your Weapon**
**Never fear empty space.** It's not wasted—it's intentional.

**Rules:**
- More whitespace = premium feel (Apple, Stripe vibes)
- Crowded design = stress, cheap, overwhelming
- Space elements in multiples of 8px (8, 16, 24, 32, 48, 64)
- Breathing room between sections: 48-64px minimum
- Padding inside cards: 24-32px

**Hick's Law:** More choices = slower decisions. Use whitespace to limit visual noise.

---

## 🎨 COLOR SYSTEM

### The Formula
Build a **primary color scale** (50-900) for consistency:

**Example: Blue Primary**
```
blue-50:  #eff6ff (lightest, backgrounds)
blue-100: #dbeafe
blue-200: #bfdbfe
blue-300: #93c5fd
blue-400: #60a5fa
blue-500: #3b82f6 (base brand color)
blue-600: #2563eb
blue-700: #1d4ed8
blue-800: #1e40af
blue-900: #1e3a8a (darkest, text on light backgrounds)
```

**Palette Structure:**
1. **Primary:** Your brand color (CTAs, links, active states)
2. **Neutrals:** Grays 50-900 (text, backgrounds, borders)
3. **Success:** Green (confirmations, checkmarks)
4. **Error:** Red (warnings, destructive actions)
5. **Warning:** Yellow/Orange (alerts)

**Modern 2026 Trends:**
- **Soft gradients** as backgrounds (not loud 2015 gradients, subtle ambient color shifts)
- **Cinematic color fields** (inspired by lighting/fog effects)
- **High saturation for CTAs** (makes them unmissable)

**Tools:**
- Huevy.app (generates complete palettes)
- Coolors.co (palette generator)
- Adobe Color (harmony rules)

---

## 📝 TYPOGRAPHY

### Scale (8px baseline)
Use a **modular scale** for consistent hierarchy:

```
text-xs:   12px / 16px line-height
text-sm:   14px / 20px
text-base: 16px / 24px (body text default)
text-lg:   18px / 28px
text-xl:   20px / 28px
text-2xl:  24px / 32px
text-3xl:  30px / 36px (section headers)
text-4xl:  36px / 40px
text-5xl:  48px / 1 (hero titles)
```

### Font Pairing
**2 fonts max:**
1. **Sans-serif** for UI (buttons, labels, body) — Inter, SF Pro, Geist
2. **Serif** (optional) for headings if premium feel — Playfair, Merriweather

**Safe System Stack (no web fonts, blazing fast):**
```css
font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", 
             Roboto, "Helvetica Neue", Arial, sans-serif;
```

### Readability Rules
- **Line length:** 50-75 characters per line (anything longer = hard to read)
- **Line height:** 1.5x for body text, 1.2x for headings
- **Letter spacing:** Tight for headings (-0.02em), normal for body

---

## 🏗️ LAYOUT PATTERNS

### CSS Grid (Page Structure)
Use for **2D layouts** (header, sidebar, main, footer):

```css
.dashboard {
  display: grid;
  gap: 1rem;
  
  /* Mobile: stack everything */
  grid-template-areas:
    "header"
    "nav"
    "main";
    
  /* Tablet: side nav */
  @media (min-width: 768px) {
    grid-template-areas:
      "header header"
      "nav main";
    grid-template-columns: 250px 1fr;
  }
  
  /* Desktop: three columns */
  @media (min-width: 1024px) {
    grid-template-areas:
      "header header header"
      "nav main sidebar";
    grid-template-columns: 250px 1fr 300px;
  }
}
```

### Flexbox (Components)
Use for **1D layouts** (rows/columns within cards):

```css
/* Card with image + content side-by-side */
.card {
  display: flex;
  gap: 1rem;
  align-items: center; /* vertically center */
}

/* Responsive: stack on mobile */
@media (max-width: 576px) {
  .card {
    flex-direction: column;
  }
}
```

### Responsive Grid (Auto-fit)
**No media queries needed** for simple grids:

```css
.grid {
  display: grid;
  gap: 1.5rem;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
}
```
Auto-wraps when items don't fit!

---

## ⚡ MICRO-INTERACTIONS

Subtle animations that make UI feel alive (not distracting).

### When to Use
- **Hover:** Buttons scale up 1.05x (feels clickable)
- **Click:** Buttons scale down to 0.95x (tactile feedback)
- **Loading:** Skeleton screens or pulse animations
- **Success:** Checkmark fade-in, confetti (for big wins)
- **Error:** Shake animation (subtle, 2px left-right)

### Framer Motion (React)
```jsx
<motion.button
  whileHover={{ scale: 1.05 }}
  whileTap={{ scale: 0.95 }}
  transition={{ type: "spring", stiffness: 300 }}
>
  Schedule Post
</motion.button>
```

### CSS Transitions (Simple)
```css
.button {
  transition: all 0.2s ease-in-out;
}

.button:hover {
  transform: scale(1.05);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}
```

### Best Practices
- **Keep it subtle:** 0.2-0.3s duration max
- **Spring physics > linear:** Feels more natural
- **Avoid animation overload:** Only animate meaningful interactions
- **Performance:** Animate `transform` and `opacity` only (GPU accelerated)

---

## ♿ ACCESSIBILITY (WCAG 2.2)

### Contrast Ratios (MANDATORY)
Test every color combination:
- **Normal text (16px):** 4.5:1 minimum
- **Large text (24px or 19px bold):** 3:1 minimum
- **UI components (buttons, inputs):** 3:1 minimum

**Tool:** WebAIM Contrast Checker (https://webaim.org/resources/contrastchecker/)

### Keyboard Navigation
**Every interactive element must be keyboard-accessible:**
- Tab through in logical order
- Focus states visible (3:1 contrast vs unfocused)
- Enter/Space activates buttons
- Escape closes modals

```css
/* Visible focus indicator */
button:focus-visible {
  outline: 3px solid #3b82f6;
  outline-offset: 2px;
}
```

### ARIA Labels
```jsx
<button aria-label="Schedule post for tomorrow at 9 AM">
  Schedule
</button>

<img src="logo.png" alt="QuickPost - Social media scheduler" />
```

### Screen Reader Testing
- Install NVDA (Windows) or VoiceOver (Mac)
- Navigate your UI with screen reader on
- Fix anything confusing or unlabeled

---

## 🎨 SHADCN/UI + TAILWIND STACK

### Why This Combo?
- **Shadcn/ui:** Pre-built, accessible components (buttons, modals, dropdowns)
- **Tailwind CSS:** Utility-first styling (no custom CSS files)
- **Radix UI:** Unstyled, accessible primitives (under the hood)

### Setup (Next.js)
```bash
npx create-next-app@latest quickpost --typescript --tailwind --app
cd quickpost
npx shadcn@latest init
```

Choose:
- **Style:** Default
- **Base color:** Blue (or custom)
- **CSS variables:** Yes

### Adding Components
```bash
npx shadcn@latest add button
npx shadcn@latest add card
npx shadcn@latest add dialog
npx shadcn@latest add calendar
```

Components appear in `components/ui/` — **you own the code, customize freely.**

### Component Structure
```
/components
  /ui              # Shadcn components (button, card, etc.)
  /layout          # Navbar, footer, sidebar
  /features        # Upload, calendar, post-preview
  /shared          # Reusable custom components
```

### Tailwind Best Practices
**Use design tokens (not arbitrary values):**
```jsx
// ❌ Bad (arbitrary)
<div className="p-[17px] text-[#3f51b5]">

// ✅ Good (system tokens)
<div className="p-4 text-blue-600">
```

**Responsive design:**
```jsx
<div className="
  w-full           /* mobile: full width */
  md:w-1/2         /* tablet: half width */
  lg:w-1/3         /* desktop: one-third width */
">
```

---

## 📦 COMPONENT LIBRARY TEMPLATES

### 1. **Mosaic (Cruip)**
- Premium Tailwind dashboard template
- Beautiful data visualizations (Chart.js)
- Dark mode built-in
- Free & Pro versions
- **Use for:** SaaS dashboards, analytics

### 2. **TailAdmin**
- 500+ components
- CRM, e-commerce, analytics layouts
- Open source
- React, Next.js, Vue, Angular support
- **Use for:** Admin panels, CRMs

### 3. **Flowbite**
- 50+ example pages
- Kanban boards, calendars, CRUD pages
- Built on Tailwind
- **Use for:** Full-stack admin UIs

### 4. **Horizon UI**
- Modern, gradient-heavy design
- Dark mode
- TypeScript + React
- **Use for:** Trendy, colorful interfaces

---

## 🎯 QUICKPOST-SPECIFIC DESIGN DECISIONS

### Design Philosophy
**"Buffer quality, but dead simple"**
- Clean, minimal UI (no bloat)
- Fast interactions (< 3 clicks to schedule)
- Visual feedback at every step
- Mobile-first (creators post from phones)

### Color Palette
```
Primary (Brand):   Purple #8b5cf6 (creative, modern)
Success:           Green #10b981 (post scheduled!)
Neutral:           Gray 50-900 (backgrounds, text)
Background:        White #ffffff / Dark #0f172a
```

### Key Screens
1. **Upload:** Drag-and-drop zone (large, obvious)
2. **Caption:** Textarea with character counter
3. **Calendar:** Visual picker (shadcn calendar component)
4. **Preview:** Show exactly how post will look
5. **Success:** Checkmark animation + confirmation

### Typography
- **Headings:** Inter 600 (semi-bold)
- **Body:** Inter 400 (regular)
- **Monospace:** Jetbrains Mono (for metadata, timestamps)

### Micro-interactions
- **Upload zone:** Pulse border on hover
- **Schedule button:** Scale 1.05 on hover, confetti on success
- **Calendar:** Smooth slide-in animation
- **Image preview:** Lazy load with blur-up effect

---

## ✅ PRE-BUILD CHECKLIST

Before writing code, confirm:
- [ ] Color palette defined (primary + 4 neutrals minimum)
- [ ] Typography scale chosen (6-8 sizes)
- [ ] Component library picked (Shadcn + Tailwind)
- [ ] Mobile breakpoints planned (576px, 768px, 992px)
- [ ] Accessibility contrast ratios checked (4.5:1 text, 3:1 UI)
- [ ] Micro-interaction list (hover, click, success states)
- [ ] Grid layout sketched (mobile → desktop progression)

---

## 🚀 INSPIRATION SOURCES

**Real Products to Study:**
- **Linear** (linear.app) — Best keyboard-first UI, subtle animations
- **Stripe Dashboard** — Clean data visualization, perfect spacing
- **Vercel** — Minimalist, fast, modern gradients
- **Notion** — Intuitive drag-and-drop, clear hierarchy
- **Loom** — Video upload flow (great for QuickPost upload UX)

**Design Systems:**
- Material Design 3 (Google)
- Human Interface Guidelines (Apple)
- Radix Themes (our base)
- Tailwind UI (paid, but worth studying)

**Dribbble Tags:**
- "social media scheduler"
- "SaaS dashboard"
- "upload interface"
- "calendar UI"

---

## 📚 FURTHER READING

**Must-Read Articles:**
1. "The Ultimate Guide to UI Design in 2026" — Web Designer Depot (Medium)
2. "Designing Overview of Scheduled Content for Buffer" — UX Collective (case study)
3. "Visual Hierarchy: Key UX Principles" — Sessions College
4. "Creating Micro-Interactions with Framer Motion" — egghead.io

**Tools:**
- **Figma:** Design mockups before coding
- **Contrast Checker:** WebAIM (accessibility)
- **Color Palette Generator:** Coolors, Huevy
- **Component Inspector:** Inspect real sites (Chrome DevTools)

---

## 🎨 FINAL DESIGN PRINCIPLES

**The 5 Laws of Beautiful UI:**
1. **Contrast creates hierarchy** (big vs small, dark vs light)
2. **Whitespace creates calm** (never fear empty space)
3. **Consistency builds trust** (same patterns repeated)
4. **Feedback confirms action** (animations, success messages)
5. **Accessibility includes everyone** (contrast, keyboard, screen readers)

---

**STATUS:** ✅ Ready to build QuickPost with world-class UI/UX

**Next Step:** Review this guide, then signal to start coding. 💥


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "itsjustdri",
  "slug": "ui-ux-design",
  "displayName": "UI/UX Design Guide",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770306205964,
    "commit": "https://github.com/clawdbot/skills/commit/89491aec4ab68def3a8dedbdaf6a1119b63c2765"
  },
  "history": []
}
```

