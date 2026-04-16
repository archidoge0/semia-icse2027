---
name: motion
version: 1.0.0
description: Complete Motion.dev documentation - modern animation library for React, JavaScript, and Vue (formerly Framer Motion)
author: Leonardo Balland
tags:
  - motion
  - animation
  - react
  - javascript
  - vue
  - framer-motion
  - transitions
  - gestures
  - scroll
  - spring
  - keyframes
read_when:
  - Working with Motion animations or Framer Motion
  - Implementing animations in React, Vue, or vanilla JavaScript
  - Creating scroll-linked or scroll-triggered animations
  - Building gesture-based interactions
  - Optimizing animation performance
  - Migrating from Framer Motion to Motion
---

# Motion.dev Documentation

Motion is a modern animation library for React, JavaScript, and Vue. It's the evolution of Framer Motion, offering:

- **Tiny size**: Just 2.3kb for the mini HTML/SVG version
- **High performance**: Hardware-accelerated animations
- **Flexible**: Animate HTML, SVG, WebGL, and JavaScript objects
- **Easy to use**: Intuitive API with smart defaults
- **Spring physics**: Natural, kinetic animations
- **Scroll animations**: Link values to scroll position
- **Gestures**: Drag, hover, tap, and more

## Quick Reference

### Installation

```bash
npm install motion
```

### Basic Animation

```javascript
import { animate } from "motion"

// Animate elements
animate(".box", { rotate: 360, scale: 1.2 })

// Spring animation
animate(element, { x: 100 }, { type: "spring", stiffness: 300 })

// Stagger multiple elements
animate("li", { opacity: 1 }, { delay: stagger(0.1) })
```

### React

```jsx
import { motion } from "motion/react"

<motion.div
  animate={{ rotate: 360 }}
  transition={{ duration: 2 }}
/>
```

### Scroll Animations

```javascript
import { scroll } from "motion"

scroll(animate(".box", { scale: [1, 2, 1] }))
```

## Documentation Structure

- `quick-start.md` - Installation and first animation
- More docs to be added...

## When to Use This Skill

Use this skill when:
- Implementing animations in web applications
- Optimizing animation performance
- Creating scroll-based effects
- Building interactive UI with gestures
- Migrating from Framer Motion to Motion

## External Resources

- Official site: https://motion.dev
- GitHub: https://github.com/motiondivision/motion
- Examples: https://motion.dev/examples

## [Additional Markdown]

### README.md

# Motion.dev Documentation Skill

Complete documentation for Motion.dev (formerly Framer Motion) - a modern animation library for React, JavaScript, and Vue.

## What is Motion?

Motion is a powerful animation library that combines:
- **Performance**: Hardware-accelerated animations
- **Size**: Just 2.3kb for core functionality
- **Flexibility**: Animate HTML, SVG, WebGL, and JavaScript objects
- **Ease of use**: Intuitive API with smart defaults

## Installation

```bash
npm install motion
```

## Quick Examples

### Vanilla JavaScript

```javascript
import { animate } from "motion"

animate(".box", {
  rotate: 360,
  scale: 1.2
})
```

### React

```jsx
import { motion } from "motion/react"

<motion.div
  animate={{ x: 100 }}
  transition={{ type: "spring" }}
/>
```

### Scroll Animations

```javascript
import { scroll } from "motion"

scroll(animate(".parallax", {
  transform: ["translateY(0px)", "translateY(200px)"]
}))
```

## Key Features

- ✅ Spring physics for natural motion
- ✅ Scroll-linked and scroll-triggered animations
- ✅ Gesture support (drag, hover, tap)
- ✅ Layout animations
- ✅ SVG path animations
- ✅ Stagger effects
- ✅ Timeline sequences
- ✅ Performance optimizations

## Documentation

See `docs/` folder for comprehensive guides:
- `quick-start.md` - Getting started guide
- More coming soon...

## External Resources

- 🌐 Official site: https://motion.dev
- 📦 GitHub: https://github.com/motiondivision/motion
- 📚 Examples: https://motion.dev/examples
- 💬 Discord: https://discord.gg/motion

## Version

Motion Documentation Skill v1.0.0

### docs/quick-start.md

# Get started with Motion

Motion is an animation library that's easy to start and fun to master.

Its unique hybrid engine combines the performance of the browser with the limitless potential of a JavaScript engine. This means you can animate anything, like:

- HTML/CSS
- SVG (like path drawing animations)
- WebGL (3D graphics)

The best part? It's also tiny, with a mini HTML/SVG version of the animate() function that's just 2.3kb!

## Install

### Package manager

Motion can be installed via the "motion" package.

```bash
npm install motion
```

Then imported in your JavaScript:

```javascript
import { animate, scroll } from "motion"
```

### Script tag

Import using the modern import syntax:

```html
<script type="module">
  import { animate, scroll } from "https://cdn.jsdelivr.net/npm/motion@latest/+esm"
</script>
```

Or you can add Motion as a global variable:

```html
<script src="https://cdn.jsdelivr.net/npm/motion@latest/dist/motion.js"></script>
<script>
  const { animate, scroll } = Motion
</script>
```

## Create an animation

The "Hello world!" of any animation library is a simple transform animation.

```javascript
import { animate } from "motion"

// CSS selector
animate(".box", { rotate: 360 })

// Elements
const boxes = document.querySelectorAll(".box")
animate(boxes, { rotate: 360 })
```

## What can be animated?

Motion lets you animate anything:

- CSS properties (like opacity, transform and filter)
- SVG attributes and paths
- Independent transforms (x, rotateY etc)
- JavaScript objects (containing strings/colors/numbers)

With Motion, you don't have to worry about achieving the best performance available. When a value can be hardware accelerated, like opacity, filter or transform, it will be.

animate isn't limited to HTML. It can animate single values or any kind of object. For example, the rotation of a Three.js object:

```javascript
animate(
  cube.rotation,
  { y: rad(360), z: rad(360) },
  { duration: 10, repeat: Infinity, ease: "linear" }
)
```

## Customising animations

Motion comes with smart defaults, so your animations should look and feel great out of the box. But you can further tweak options like:

- Duration (how long the animation lasts)
- Delay (how long it waits before starting)
- Easing (how it speeds up and slows down)
- Repeat (how it repeats, how many times, etc)

```javascript
animate(
  element,
  { scale: [0.4, 1] },
  { ease: "circInOut", duration: 1.2 }
);
```

Motion also has amazing spring animations for natural, kinetic animations:

```javascript
animate(
  element,
  { rotate: 90 },
  { type: "spring", stiffness: 300 }
);
```

## Stagger animations

When animating multiple elements, it can feel more natural or lively to offset the animations of each. This is called staggering.

Motion provides a stagger function that can be used to dynamically set delay:

```javascript
import { animate, stagger } from "motion"

animate(
  "li",
  { y: 0, opacity: 1 },
  { delay: stagger(0.1) }
)
```

## What's next?

- Keyframes and sequences: Create more complex animations
- Controls: Pause, resume or change animations
- Scroll-linked animations: Link values to scroll position
- Scroll-triggered animations: Trigger animations when elements enter the viewport


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leonaaardob",
  "slug": "lb-motion-skill",
  "displayName": "Motion.dev Complete Documentation",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770476240984,
    "commit": "https://github.com/openclaw/skills/commit/eb0fac8f9ec566f117e057176b1a0ee23f53e2fe"
  },
  "history": []
}
```

