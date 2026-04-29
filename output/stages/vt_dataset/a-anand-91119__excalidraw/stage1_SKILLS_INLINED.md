---
name: excalidraw
description: Generate hand-drawn style diagrams, flowcharts, and architecture diagrams as PNG images from Excalidraw JSON
---

# Excalidraw Diagram Generator

Generate beautiful hand-drawn style diagrams rendered as PNG images.

## Workflow

1. **Generate JSON** — Write Excalidraw element array based on what the user wants
2. **Save to file** — Write JSON to `/tmp/<name>.excalidraw`
3. **Render** — `node <skill_dir>/scripts/render.js /tmp/<name>.excalidraw /tmp/<name>.png`
4. **Send** — Send the PNG via message tool with `filePath`

## Quick Reference

```bash
node <skill_dir>/scripts/render.js input.excalidraw output.png
```

## Element Types

| Type | Shape | Key Props |
|------|-------|-----------|
| `rectangle` | Box | x, y, width, height |
| `ellipse` | Oval | x, y, width, height |
| `diamond` | Decision | x, y, width, height |
| `arrow` | Arrow | connects shapes (see Arrow Binding below) |
| `line` | Line | x, y, points: [[0,0],[dx,dy]] |
| `text` | Label | x, y, text, fontSize, fontFamily (1=hand, 2=sans, 3=code) |

### Styling (all shapes)

```json
{
  "strokeColor": "#1e1e1e",
  "backgroundColor": "#a5d8ff",
  "fillStyle": "hachure",
  "strokeWidth": 2,
  "roughness": 1,
  "strokeStyle": "solid"
}
```

**fillStyle**: `hachure` (diagonal lines), `cross-hatch`, `solid`
**roughness**: 0=clean, 1=hand-drawn (default), 2=very sketchy

## Arrow Binding (IMPORTANT)

**Always use `from`/`to` bindings for arrows.** The renderer auto-calculates edge intersection points — no manual coordinate math needed.

### Simple arrow (straight, between two shapes)
```json
{"type":"arrow","id":"a1","from":"box1","to":"box2","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1}
```
That's it. No x, y, or points needed. The renderer computes start/end at shape edges.

### Multi-segment arrow (routed path with waypoints)
For arrows that need to go around obstacles, use `absolutePoints` with intermediate waypoints:
```json
{
  "type":"arrow","id":"a2","from":"box3","to":"box1",
  "absolutePoints": true,
  "points": [[375,500],[30,500],[30,127],[60,127]],
  "strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1
}
```
- First point = near source shape edge (will snap to actual edge)
- Last point = near target shape edge (will snap to actual edge)
- Middle points = absolute waypoint coordinates for routing

### Arrow labels
Place a separate text element near the arrow midpoint:
```json
{"type":"text","id":"label","x":215,"y":98,"width":85,"height":16,"text":"sends data","fontSize":10,"fontFamily":1,"strokeColor":"#868e96"}
```

### Arrow styles
- `"strokeStyle":"dashed"` — dashed line
- `"startArrowhead": true` — bidirectional arrow

## Template: Flowchart with Bindings

```json
{
  "type": "excalidraw",
  "version": 2,
  "elements": [
    {"type":"rectangle","id":"start","x":150,"y":50,"width":180,"height":60,"strokeColor":"#1e1e1e","backgroundColor":"#b2f2bb","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t1","x":200,"y":65,"width":80,"height":30,"text":"Start","fontSize":20,"fontFamily":1,"strokeColor":"#1e1e1e"},

    {"type":"arrow","id":"a1","from":"start","to":"decision","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1},

    {"type":"diamond","id":"decision","x":140,"y":170,"width":200,"height":120,"strokeColor":"#1e1e1e","backgroundColor":"#ffec99","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t2","x":185,"y":215,"width":110,"height":30,"text":"Condition?","fontSize":18,"fontFamily":1,"strokeColor":"#1e1e1e","textAlign":"center"},

    {"type":"arrow","id":"a2","from":"decision","to":"process","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1},

    {"type":"rectangle","id":"process","x":150,"y":350,"width":180,"height":60,"strokeColor":"#1e1e1e","backgroundColor":"#a5d8ff","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t3","x":190,"y":365,"width":100,"height":30,"text":"Process","fontSize":20,"fontFamily":1,"strokeColor":"#1e1e1e"}
  ]
}
```

## Layout Guidelines

- **Node size**: 140-200 × 50-70 px
- **Diamond**: 180-200 × 100-120 px (taller for text)
- **Vertical spacing**: 60-100 px between nodes
- **Horizontal spacing**: 80-120 px between nodes
- **Text**: Position inside shape manually (offset ~15-30px from top-left of shape)
- **Arrow labels**: Place as separate text elements near midpoint of arrow path

## Color Palette

**Fills**: `#a5d8ff` (blue), `#b2f2bb` (green), `#ffec99` (yellow), `#ffc9c9` (red), `#d0bfff` (purple), `#f3d9fa` (pink), `#fff4e6` (cream)
**Strokes**: `#1e1e1e` (dark), `#1971c2` (blue), `#2f9e44` (green), `#e8590c` (orange), `#862e9c` (purple)
**Labels**: `#868e96` (gray, for annotations)

## Tips

- Every element needs a unique `id` (required for binding!)
- Use `from`/`to` on arrows — don't calculate coordinates manually
- `roughness:0` for clean diagrams, `1` for sketchy feel
- Text `fontFamily:1` for hand-drawn, `3` for code
- Group related elements spatially, color-code by type
- For nested layouts, use a large background rectangle as a container

## [Additional Markdown]

### references/element-schema.md

# Excalidraw Element Schema Reference

## Common Properties (all elements)

| Property | Type | Required | Default | Notes |
|----------|------|----------|---------|-------|
| `id` | string | yes | — | Unique identifier |
| `type` | string | yes | — | Element type (see below) |
| `x` | number | yes | — | X position (top-left) |
| `y` | number | yes | — | Y position (top-left) |
| `width` | number | yes* | — | *Not for arrow/line |
| `height` | number | yes* | — | *Not for arrow/line |
| `strokeColor` | string | no | `"#1e1e1e"` | CSS color |
| `backgroundColor` | string | no | `"transparent"` | Fill color |
| `fillStyle` | string | no | `"hachure"` | `hachure`, `cross-hatch`, `solid` |
| `strokeWidth` | number | no | `2` | Line thickness |
| `strokeStyle` | string | no | `"solid"` | `solid`, `dashed`, `dotted` |
| `roughness` | number | no | `1` | 0=smooth, 1=normal, 2=very rough |
| `opacity` | number | no | `100` | 0-100 |
| `angle` | number | no | `0` | Rotation in radians |
| `seed` | number | no | random | Roughjs seed for consistent look |

## Element Types

### `rectangle`
Standard box. Use `width` and `height`.

### `ellipse`
Oval/circle. `width`/`height` define the bounding box.

### `diamond`
Diamond/rhombus shape (for decision nodes). `width`/`height` define bounding box.

### `text`
| Property | Type | Default | Notes |
|----------|------|---------|-------|
| `text` | string | — | The text content (use `\n` for multiline) |
| `fontSize` | number | `20` | Font size in px |
| `fontFamily` | number | `1` | 1=Virgil (hand), 2=Helvetica, 3=Cascadia (code) |
| `textAlign` | string | `"left"` | `left`, `center`, `right` |
| `verticalAlign` | string | `"top"` | `top`, `middle` |

### `arrow`
| Property | Type | Notes |
|----------|------|-------|
| `points` | `[[x,y],...]` | Array of [dx,dy] offsets from element x,y |
| `startArrowhead` | string\|null | `"arrow"` or null |
| `endArrowhead` | string\|null | Default: `"arrow"` for type arrow |

Arrow points are **relative** to the element's `x,y`. Example: an arrow from (100,100) going right 200px and down 50px:
```json
{"type":"arrow","x":100,"y":100,"points":[[0,0],[200,50]]}
```

### `line`
Same as arrow but no arrowheads. Uses `points` array.

### `freedraw`
Freehand drawing. Uses `points` array of [dx,dy] offsets.

## Colors Cheat Sheet

### Stroke Colors
- `#1e1e1e` — Black (default)
- `#e03131` — Red
- `#2f9e44` — Green
- `#1971c2` — Blue
- `#f08c00` — Orange
- `#6741d9` — Purple

### Background Colors
- `#a5d8ff` — Light blue
- `#b2f2bb` — Light green
- `#ffec99` — Light yellow
- `#ffc9c9` — Light red/pink
- `#d0bfff` — Light purple
- `#ffd8a8` — Light orange
- `#e9ecef` — Light gray
- `"transparent"` — No fill

## Layout Tips

- Standard node size: 160-200w × 60-80h
- Spacing between nodes: 80-120px
- Arrow length: matches spacing
- Diamond decisions: 180-200w × 100-120h (needs more height)
- Text inside shapes: offset x+20~40, y+15~25 from shape origin
- For centered text in a shape: set `textAlign:"center"` and position text at shape center


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "a-anand-91119",
  "slug": "excalidraw",
  "displayName": "Excalidraw Diagram Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769889062452,
    "commit": "https://github.com/clawdbot/skills/commit/809cbbb5c5fe9a8b8c02eff360ce1ae65aa9b2de"
  },
  "history": []
}
```

### scripts/package.json

```json
{
  "name": "excalidraw-render",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "dependencies": {
    "@resvg/resvg-js": "^2.6.2",
    "jsdom": "^25.0.1",
    "roughjs": "^4.6.6"
  }
}
```

### scripts/render.js

```javascript
#!/usr/bin/env node
/**
 * Excalidraw JSON → PNG renderer
 * Uses roughjs for hand-drawn style + resvg-js for SVG→PNG
 *
 * Features:
 *   - Auto-binding: arrows with startBinding/endBinding auto-connect to element edges
 *   - Simplified arrows: just specify "from" and "to" element IDs
 *   - All Excalidraw shape types: rectangle, ellipse, diamond, arrow, line, text, freedraw
 *
 * Usage:
 *   node render.js input.excalidraw output.png
 *   cat input.json | node render.js - output.png
 *   node render.js input.excalidraw  # outputs to input.png
 */

import { readFileSync } from "fs";
import { writeFileSync } from "fs";
import { resolve, basename, dirname, join } from "path";
import { JSDOM } from "jsdom";
import rough from "roughjs";
import { Resvg } from "@resvg/resvg-js";

// ── Config ──────────────────────────────────────────────
const SCALE = 2;
const PADDING = 50;
const ARROW_GAP = 8; // gap between arrow tip and element edge
const FONT_DIR = join(dirname(new URL(import.meta.url).pathname), "fonts");

// ── Font embedding ──────────────────────────────────────
function loadFontBase64(name) {
  try {
    const buf = readFileSync(join(FONT_DIR, name));
    return buf.toString("base64");
  } catch {
    return null;
  }
}

function fontFaceCSS() {
  const fonts = [];
  const virgil = loadFontBase64("Virgil.woff2");
  if (virgil) {
    fonts.push(`@font-face { font-family: "Virgil"; src: url("data:font/woff2;base64,${virgil}") format("woff2"); }`);
  }
  const cascadia = loadFontBase64("CascadiaCode.woff2");
  if (cascadia) {
    fonts.push(`@font-face { font-family: "Cascadia"; src: url("data:font/woff2;base64,${cascadia}") format("woff2"); }`);
  }
  return fonts.join("\n");
}

// ── Font family mapping ─────────────────────────────────
function getFontFamily(ff) {
  switch (ff) {
    case 1: return '"Virgil", "Segoe UI Emoji", sans-serif';
    case 2: return '"Helvetica", "Arial", sans-serif';
    case 3: return '"Cascadia", "Fira Code", monospace';
    default: return '"Virgil", sans-serif';
  }
}

// ── Parse input ─────────────────────────────────────────
function parseInput(inputPath) {
  let raw;
  if (inputPath === "-") {
    raw = readFileSync(0, "utf-8");
  } else {
    raw = readFileSync(resolve(inputPath), "utf-8");
  }
  const data = JSON.parse(raw);
  if (Array.isArray(data)) return { elements: data };
  return data;
}

// ── Element geometry helpers ────────────────────────────

/** Get the bounding box of a shape element */
function getElementBBox(el) {
  const x = el.x ?? 0;
  const y = el.y ?? 0;
  const w = el.width ?? 0;
  const h = el.height ?? 0;
  return { x, y, w, h, cx: x + w / 2, cy: y + h / 2 };
}

/**
 * Find the intersection point where a line from center to an external point
 * crosses the element's boundary. Works for rectangles, ellipses, and diamonds.
 */
function getEdgePoint(el, targetX, targetY) {
  const { x, y, w, h, cx, cy } = getElementBBox(el);
  const dx = targetX - cx;
  const dy = targetY - cy;

  if (dx === 0 && dy === 0) return { x: cx, y: cy };

  const type = el.type || "rectangle";

  if (type === "ellipse") {
    // Ellipse intersection: parametric
    const a = w / 2;
    const b = h / 2;
    const angle = Math.atan2(dy, dx);
    return {
      x: cx + a * Math.cos(angle),
      y: cy + b * Math.sin(angle),
    };
  }

  if (type === "diamond") {
    // Diamond (rhombus) intersection
    const a = w / 2;
    const b = h / 2;
    const adx = Math.abs(dx);
    const ady = Math.abs(dy);
    // Line from center to edge of diamond
    const t = 1 / (adx / a + ady / b);
    return {
      x: cx + dx * t,
      y: cy + dy * t,
    };
  }

  // Rectangle intersection
  const a = w / 2;
  const b = h / 2;
  const adx = Math.abs(dx);
  const ady = Math.abs(dy);

  let scale;
  if (adx * b > ady * a) {
    // Hits left or right edge
    scale = a / adx;
  } else {
    // Hits top or bottom edge
    scale = b / ady;
  }

  return {
    x: cx + dx * scale,
    y: cy + dy * scale,
  };
}

// ── Arrow binding resolution ────────────────────────────

/**
 * Pre-process elements: resolve arrow bindings.
 * 
 * Supports two binding formats:
 * 
 * 1. Excalidraw-native: startBinding: { elementId: "id" }, endBinding: { elementId: "id" }
 * 2. Simplified: "from": "elementId", "to": "elementId" (we add as a convenience)
 * 
 * When binding is present, the arrow's x/y and points are recalculated to connect
 * the edges of the source and target elements.
 */
function resolveBindings(elements) {
  // Build element lookup by id
  const byId = new Map();
  for (const el of elements) {
    if (el.id) byId.set(el.id, el);
  }

  for (const el of elements) {
    if (el.type !== "arrow" && el.type !== "line") continue;

    // Get binding element IDs from either format
    const startId = el.from || el.startBinding?.elementId || null;
    const endId = el.to || el.endBinding?.elementId || null;

    if (!startId && !endId) continue;

    const startEl = startId ? byId.get(startId) : null;
    const endEl = endId ? byId.get(endId) : null;

    // We need at least one binding to recalculate
    if (!startEl && !endEl) continue;

    // Get centers
    const startBBox = startEl ? getElementBBox(startEl) : null;
    const endBBox = endEl ? getElementBBox(endEl) : null;

    // Determine start and end points
    let sx, sy, ex, ey;

    if (startEl && endEl) {
      // Both bound: arrow goes from edge of start to edge of end
      // First get centers for direction calculation
      const sCx = startBBox.cx;
      const sCy = startBBox.cy;
      const eCx = endBBox.cx;
      const eCy = endBBox.cy;

      // Get edge points
      const sEdge = getEdgePoint(startEl, eCx, eCy);
      const eEdge = getEdgePoint(endEl, sCx, sCy);

      // Apply gap
      const angle = Math.atan2(eCy - sCy, eCx - sCx);
      sx = sEdge.x + ARROW_GAP * Math.cos(angle);
      sy = sEdge.y + ARROW_GAP * Math.sin(angle);
      ex = eEdge.x - ARROW_GAP * Math.cos(angle);
      ey = eEdge.y - ARROW_GAP * Math.sin(angle);
    } else if (startEl) {
      // Only start bound: use existing end point
      const pts = el.points || [[0, 0], [100, 0]];
      const lastPt = pts[pts.length - 1];
      ex = (el.x ?? 0) + lastPt[0];
      ey = (el.y ?? 0) + lastPt[1];
      const sEdge = getEdgePoint(startEl, ex, ey);
      const angle = Math.atan2(ey - startBBox.cy, ex - startBBox.cx);
      sx = sEdge.x + ARROW_GAP * Math.cos(angle);
      sy = sEdge.y + ARROW_GAP * Math.sin(angle);
    } else {
      // Only end bound: use existing start point
      sx = el.x ?? 0;
      sy = el.y ?? 0;
      const eEdge = getEdgePoint(endEl, sx, sy);
      const angle = Math.atan2(endBBox.cy - sy, endBBox.cx - sx);
      ex = eEdge.x - ARROW_GAP * Math.cos(angle);
      ey = eEdge.y - ARROW_GAP * Math.sin(angle);
    }

    // Check for waypoints (intermediate points beyond simple start/end)
    if (el.points && el.points.length > 2) {
      // Multi-segment arrow with waypoints.
      // Waypoints can be specified as:
      //   a) Relative to arrow's x,y (Excalidraw native format)
      //   b) Absolute positions if "absolutePoints" flag is set (convenience)
      const pts = el.points;
      const oldX = el.x ?? 0;
      const oldY = el.y ?? 0;

      let absPoints;
      if (el.absolutePoints) {
        // Points are already absolute coordinates
        absPoints = pts.map(([px, py]) => [px, py]);
      } else {
        // Convert relative points to absolute
        absPoints = pts.map(([px, py]) => [oldX + px, oldY + py]);
      }

      // Replace first/last with bound edge points
      if (startEl) {
        // Recalculate start edge toward the second waypoint (not the end element)
        const nextPt = absPoints[1];
        const sEdge2 = getEdgePoint(startEl, nextPt[0], nextPt[1]);
        const angle2 = Math.atan2(nextPt[1] - startBBox.cy, nextPt[0] - startBBox.cx);
        absPoints[0] = [sEdge2.x + ARROW_GAP * Math.cos(angle2), sEdge2.y + ARROW_GAP * Math.sin(angle2)];
      }
      if (endEl) {
        // Recalculate end edge from the second-to-last waypoint
        const prevPt = absPoints[absPoints.length - 2];
        const eEdge2 = getEdgePoint(endEl, prevPt[0], prevPt[1]);
        const angle2 = Math.atan2(endBBox.cy - prevPt[1], endBBox.cx - prevPt[0]);
        absPoints[absPoints.length - 1] = [eEdge2.x - ARROW_GAP * Math.cos(angle2), eEdge2.y - ARROW_GAP * Math.sin(angle2)];
      }

      // New origin is first point, rest relative
      el.x = absPoints[0][0];
      el.y = absPoints[0][1];
      el.points = absPoints.map(([ax, ay]) => [ax - el.x, ay - el.y]);
    } else {
      // Simple two-point arrow
      el.x = sx;
      el.y = sy;
      el.points = [[0, 0], [ex - sx, ey - sy]];
    }
  }

  return elements;
}

// ── Bounding box ────────────────────────────────────────
function computeBounds(elements) {
  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
  for (const el of elements) {
    if (el.isDeleted) continue;
    const x = el.x ?? 0;
    const y = el.y ?? 0;
    const w = el.width ?? 0;
    const h = el.height ?? 0;

    if (el.points && el.points.length) {
      for (const [px, py] of el.points) {
        minX = Math.min(minX, x + px);
        minY = Math.min(minY, y + py);
        maxX = Math.max(maxX, x + px);
        maxY = Math.max(maxY, y + py);
      }
    } else {
      minX = Math.min(minX, x);
      minY = Math.min(minY, y);
      maxX = Math.max(maxX, x + w);
      maxY = Math.max(maxY, y + h);
    }
  }
  return { minX, minY, maxX, maxY };
}

// ── Roughjs options from element ────────────────────────
function roughOpts(el) {
  const opts = {
    stroke: el.strokeColor || "#1e1e1e",
    strokeWidth: el.strokeWidth ?? 2,
    roughness: el.roughness ?? 1,
    seed: el.seed ?? Math.floor(Math.random() * 2 ** 31),
    bowing: 1,
  };

  if (el.backgroundColor && el.backgroundColor !== "transparent") {
    opts.fill = el.backgroundColor;
    opts.fillStyle = el.fillStyle || "hachure";
    opts.fillWeight = (el.strokeWidth ?? 2) / 2;
    opts.hachureGap = 4;
  }

  if (el.strokeStyle === "dashed") {
    opts.strokeLineDash = [8, 6];
  } else if (el.strokeStyle === "dotted") {
    opts.strokeLineDash = [2, 4];
  }

  if (el.roughness === 0) opts.roughness = 0;
  return opts;
}

// ── Arrow head ──────────────────────────────────────────
function drawArrowHead(svgEl, doc, tipX, tipY, fromX, fromY, color, strokeWidth) {
  const angle = Math.atan2(tipY - fromY, tipX - fromX);
  const headLen = 12 + strokeWidth * 2;
  const headAngle = Math.PI / 6;

  const x1 = tipX - headLen * Math.cos(angle - headAngle);
  const y1 = tipY - headLen * Math.sin(angle - headAngle);
  const x2 = tipX - headLen * Math.cos(angle + headAngle);
  const y2 = tipY - headLen * Math.sin(angle + headAngle);

  const path = doc.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("d", `M ${x1} ${y1} L ${tipX} ${tipY} L ${x2} ${y2}`);
  path.setAttribute("stroke", color);
  path.setAttribute("stroke-width", String(strokeWidth));
  path.setAttribute("fill", "none");
  path.setAttribute("stroke-linecap", "round");
  path.setAttribute("stroke-linejoin", "round");
  svgEl.appendChild(path);
}

// ── Render elements ─────────────────────────────────────
function renderElements(elements, svgEl, rc, doc, offsetX, offsetY) {
  const sorted = [...elements].filter(e => !e.isDeleted);

  for (const el of sorted) {
    const x = (el.x ?? 0) + offsetX;
    const y = (el.y ?? 0) + offsetY;
    const w = el.width ?? 0;
    const h = el.height ?? 0;
    const opts = roughOpts(el);

    const g = doc.createElementNS("http://www.w3.org/2000/svg", "g");
    if (el.opacity != null && el.opacity !== 100) {
      g.setAttribute("opacity", String(el.opacity / 100));
    }
    if (el.angle) {
      const cx = x + w / 2;
      const cy = y + h / 2;
      g.setAttribute("transform", `rotate(${(el.angle * 180) / Math.PI} ${cx} ${cy})`);
    }

    switch (el.type) {
      case "rectangle": {
        const rOpts = { ...opts };
        if (el.roundness) {
          // roughjs doesn't support rounded rect natively, approximate with slightly lower roughness
          rOpts.roughness = Math.max(0, (rOpts.roughness ?? 1) - 0.3);
        }
        const node = rc.rectangle(x, y, w, h, rOpts);
        g.appendChild(node);
        break;
      }
      case "ellipse": {
        const cx = x + w / 2;
        const cy = y + h / 2;
        const node = rc.ellipse(cx, cy, w, h, opts);
        g.appendChild(node);
        break;
      }
      case "diamond": {
        const cx = x + w / 2;
        const cy = y + h / 2;
        const points = [[cx, y], [x + w, cy], [cx, y + h], [x, cy]];
        const node = rc.polygon(points, opts);
        g.appendChild(node);
        break;
      }
      case "line":
      case "arrow": {
        const pts = el.points || [[0, 0]];
        if (pts.length >= 2) {
          const absPoints = pts.map(([px, py]) => [x + px, y + py]);
          const lineOpts = { ...opts };
          delete lineOpts.fill;
          delete lineOpts.fillStyle;

          if (pts.length === 2) {
            const node = rc.line(absPoints[0][0], absPoints[0][1], absPoints[1][0], absPoints[1][1], lineOpts);
            g.appendChild(node);
          } else {
            const node = rc.linearPath(absPoints, lineOpts);
            g.appendChild(node);
          }

          if (el.type === "arrow") {
            const last = absPoints[absPoints.length - 1];
            const prev = absPoints[absPoints.length - 2];
            drawArrowHead(g, doc, last[0], last[1], prev[0], prev[1], opts.stroke, opts.strokeWidth);

            if (el.startArrowhead) {
              const first = absPoints[0];
              const next = absPoints[1];
              drawArrowHead(g, doc, first[0], first[1], next[0], next[1], opts.stroke, opts.strokeWidth);
            }
          }
        }
        break;
      }
      case "freedraw": {
        if (el.points && el.points.length > 1) {
          let d = `M ${x + el.points[0][0]} ${y + el.points[0][1]}`;
          for (let i = 1; i < el.points.length; i++) {
            d += ` L ${x + el.points[i][0]} ${y + el.points[i][1]}`;
          }
          const path = doc.createElementNS("http://www.w3.org/2000/svg", "path");
          path.setAttribute("d", d);
          path.setAttribute("stroke", el.strokeColor || "#1e1e1e");
          path.setAttribute("stroke-width", String(el.strokeWidth ?? 2));
          path.setAttribute("fill", "none");
          path.setAttribute("stroke-linecap", "round");
          path.setAttribute("stroke-linejoin", "round");
          g.appendChild(path);
        }
        break;
      }
      case "text": {
        const textEl = doc.createElementNS("http://www.w3.org/2000/svg", "text");
        textEl.setAttribute("x", String(x));
        textEl.setAttribute("fill", el.strokeColor || "#1e1e1e");
        textEl.setAttribute("font-family", getFontFamily(el.fontFamily));
        textEl.setAttribute("font-size", String(el.fontSize || 20));
        textEl.setAttribute("dominant-baseline", "text-before-edge");

        const align = el.textAlign || "left";
        if (align === "center") {
          textEl.setAttribute("x", String(x + w / 2));
          textEl.setAttribute("text-anchor", "middle");
        } else if (align === "right") {
          textEl.setAttribute("x", String(x + w));
          textEl.setAttribute("text-anchor", "end");
        }

        const lines = (el.text || "").split("\n");
        const lineHeight = (el.fontSize || 20) * 1.25;
        const totalHeight = lines.length * lineHeight;
        const vAlign = el.verticalAlign || "top";
        let startY = y;
        if (vAlign === "middle") {
          startY = y + (h - totalHeight) / 2;
        }

        lines.forEach((line, i) => {
          const tspan = doc.createElementNS("http://www.w3.org/2000/svg", "tspan");
          tspan.setAttribute("x", textEl.getAttribute("x"));
          tspan.setAttribute("dy", i === 0 ? String(startY - y) : String(lineHeight));
          tspan.setAttribute("y", i === 0 ? String(startY) : "");
          if (i > 0) tspan.removeAttribute("y");
          tspan.textContent = line;
          textEl.appendChild(tspan);
        });

        g.appendChild(textEl);
        break;
      }
      case "image": {
        const rect = rc.rectangle(x, y, w, h, { ...opts, fill: "#f0f0f0", fillStyle: "solid" });
        g.appendChild(rect);
        const txt = doc.createElementNS("http://www.w3.org/2000/svg", "text");
        txt.setAttribute("x", String(x + w / 2));
        txt.setAttribute("y", String(y + h / 2));
        txt.setAttribute("text-anchor", "middle");
        txt.setAttribute("dominant-baseline", "central");
        txt.setAttribute("font-size", "14");
        txt.setAttribute("fill", "#999");
        txt.textContent = "[image]";
        g.appendChild(txt);
        break;
      }
    }

    svgEl.appendChild(g);
  }
}

// ── Main ────────────────────────────────────────────────
function main() {
  const args = process.argv.slice(2);
  if (args.length < 1) {
    console.error("Usage: render.js <input.excalidraw|-> [output.png]");
    process.exit(1);
  }

  const inputPath = args[0];
  let outputPath = args[1];

  if (!outputPath) {
    if (inputPath === "-") {
      outputPath = "output.png";
    } else {
      outputPath = resolve(dirname(inputPath), basename(inputPath).replace(/\.[^.]+$/, "") + ".png");
    }
  }

  let data;
  try {
    data = parseInput(inputPath);
  } catch (err) {
    console.error(`Failed to parse input: ${err.message}`);
    process.exit(1);
  }

  let elements = data.elements || [];
  if (elements.length === 0) {
    console.error("No elements found in input");
    process.exit(1);
  }

  // ── Resolve arrow bindings ──────────────────────────
  elements = resolveBindings(elements);

  // ── Compute bounds ──────────────────────────────────
  const bounds = computeBounds(elements);
  const width = bounds.maxX - bounds.minX + PADDING * 2;
  const height = bounds.maxY - bounds.minY + PADDING * 2;
  const offsetX = -bounds.minX + PADDING;
  const offsetY = -bounds.minY + PADDING;

  // ── Create SVG ──────────────────────────────────────
  const dom = new JSDOM("<!DOCTYPE html><html><body></body></html>");
  const doc = dom.window.document;

  const svgEl = doc.createElementNS("http://www.w3.org/2000/svg", "svg");
  svgEl.setAttribute("xmlns", "http://www.w3.org/2000/svg");
  svgEl.setAttribute("width", String(Math.ceil(width)));
  svgEl.setAttribute("height", String(Math.ceil(height)));
  svgEl.setAttribute("viewBox", `0 0 ${Math.ceil(width)} ${Math.ceil(height)}`);

  const bgColor = data.appState?.viewBackgroundColor || "#ffffff";
  const bgRect = doc.createElementNS("http://www.w3.org/2000/svg", "rect");
  bgRect.setAttribute("width", "100%");
  bgRect.setAttribute("height", "100%");
  bgRect.setAttribute("fill", bgColor);
  svgEl.appendChild(bgRect);

  const style = doc.createElementNS("http://www.w3.org/2000/svg", "style");
  style.textContent = fontFaceCSS();
  svgEl.appendChild(style);

  const rc = rough.svg(svgEl);
  renderElements(elements, svgEl, rc, doc, offsetX, offsetY);

  const svgString = svgEl.outerHTML;

  // ── Render PNG ──────────────────────────────────────
  const fontFiles = [];
  try { fontFiles.push(join(FONT_DIR, "Virgil.ttf")); } catch {}
  try { fontFiles.push(join(FONT_DIR, "CascadiaCode.ttf")); } catch {}

  const resvgOpts = {
    fitTo: { mode: "zoom", value: SCALE },
    font: {
      fontFiles,
      loadSystemFonts: true,
      defaultFontFamily: "Virgil",
    },
    logLevel: "off",
  };

  try {
    const resvg = new Resvg(svgString, resvgOpts);
    const pngData = resvg.render();
    const pngBuffer = pngData.asPng();
    writeFileSync(resolve(outputPath), pngBuffer);
    console.log(`✓ Rendered ${elements.length} elements → ${outputPath} (${Math.ceil(width * SCALE)}×${Math.ceil(height * SCALE)}px)`);
  } catch (err) {
    console.error(`Failed to render PNG: ${err.message}`);
    process.exit(1);
  }
}

main();
```

### scripts/setup.sh

```shell
#!/bin/bash
# Setup script for Excalidraw renderer
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
FONT_DIR="$SCRIPT_DIR/fonts"

echo "=== Excalidraw Renderer Setup ==="

# 1. Install npm dependencies
echo "→ Installing npm packages..."
cd "$SCRIPT_DIR"
npm install

# 2. Create fonts directory
mkdir -p "$FONT_DIR"

# 3. Download Virgil font (Excalidraw's handwritten font)
if [ ! -f "$FONT_DIR/Virgil.ttf" ]; then
  echo "→ Downloading Virgil font..."
  curl -sL "https://cdn.jsdelivr.net/npm/@excalidraw/excalidraw@0.17.6/dist/excalidraw-assets/Virgil.woff2" \
    -o "$FONT_DIR/Virgil.woff2"
  # Convert woff2 → ttf using fonttools (needed for resvg)
  if command -v python3 &>/dev/null && python3 -c "import fontTools" 2>/dev/null; then
    python3 -c "
from fontTools.ttLib import TTFont
font = TTFont('$FONT_DIR/Virgil.woff2')
font.flavor = None
font.save('$FONT_DIR/Virgil.ttf')
print('  Converted Virgil.woff2 → Virgil.ttf')
"
  else
    echo "  ⚠ fonttools not available. Install with: pip3 install --user fonttools brotli"
    echo "  Then run: python3 -c \"from fontTools.ttLib import TTFont; f=TTFont('$FONT_DIR/Virgil.woff2'); f.flavor=None; f.save('$FONT_DIR/Virgil.ttf')\""
  fi
fi

# 4. Download Cascadia Code (for code font)
if [ ! -f "$FONT_DIR/CascadiaCode.ttf" ]; then
  echo "→ Downloading Cascadia Code font..."
  CASCADIA_VERSION="2404.23"
  curl -sL "https://github.com/microsoft/cascadia-code/releases/download/v${CASCADIA_VERSION}/CascadiaCode-${CASCADIA_VERSION}.zip" \
    -o /tmp/cascadia.zip
  cd /tmp
  unzip -qo cascadia.zip -d cascadia_extract 2>/dev/null || true
  find cascadia_extract -name "CascadiaCode*.woff2" -not -path "*/static/*" | head -1 | xargs -I{} cp {} "$FONT_DIR/CascadiaCode.woff2" 2>/dev/null || true
  find cascadia_extract -name "CascadiaCode-Regular.ttf" | head -1 | xargs -I{} cp {} "$FONT_DIR/CascadiaCode.ttf" 2>/dev/null || true
  rm -rf cascadia.zip cascadia_extract
  cd "$SCRIPT_DIR"
fi

# 5. Make render.js executable
chmod +x "$SCRIPT_DIR/render.js"

echo "=== Setup complete ==="
echo "Usage: node $SCRIPT_DIR/render.js input.excalidraw [output.png]"
```

